"""Explicit offline commands for the separate, bounded proof index."""
import argparse
import hashlib
import sqlite3
from pathlib import Path

from . import proof_index as ix
from . import proof_search as search
from .verifier import encode


def options(parser):
    commands = parser.add_subparsers(dest="operation",required=True)

    def command(name, *fields):
        p = commands.add_parser(name)
        for key in fields:
            p.add_argument(key)
        return p
    command("build","index").add_argument("--private",action="store_true",
        help="create a private dataset eligible for private imports")
    command("status","index")
    command("show","index","id")
    p = command("lookup","index","text")
    p.add_argument("--kind")
    p.add_argument("--limit",type=int,default=8)
    p.add_argument("--where",action="append",default=[],metavar="FIELD=VALUE")
    command("chain","index","id").add_argument("--budget",type=int,default=128)
    command("match","index","source","target","slot")
    command("impact","index","id")
    command("forward","index","id")
    command("withdraw","index","id","reason")
    command("import","index","manifest")
    command("batch","index","queries")
    command("rank","index","id")
    p = command("search","index","adapter","spec")
    p.add_argument("--max-tasks",type=int,default=64)
    p.add_argument("--workers",type=int,default=1)
    p.add_argument("--seconds",type=int,default=600)
    p.add_argument("--memory-mib",type=int,default=768)
    command("report","index","id")
    command("jobs","index")
    command("export","index","id","file")
    command("verify","file")
    command("seal","index","file")
    command("restore","index","file","sha256")
    command("history","index")
    command("lineage","index","id")
    parser.add_argument("--human",action="store_true",help="summarize lookup and chain output")


def ranked(db, topic):
    groups = {}
    for key,obj in ix.typed(db).items():
        if topic not in obj["aliases"]:
            continue
        path = ix.chain(db,key)
        typ = obj["scope"]
        group = tuple(typ[f] for f in ("object","base","word","quantifier","clock","sign"))
        routes = groups.setdefault(group,[])
        routes.append(dict(id=key,scope=typ,statement=obj["statement"],missing=path["missing"],
                           external=path["external"],controls=obj["controls"],state=path["state"],
                           sources=obj["proofs"]))
    for routes in groups.values():
        for r in routes:
            r["dominated_by"] = sorted(q["id"] for q in routes
                if r["scope"]==q["scope"] and q["state"]==r["state"]
                and set(q["missing"]) < set(r["missing"])
                and set(q["external"]) <= set(r["external"])
                and set(q["controls"]) <= set(r["controls"]))
    return {"policy":"Strict subset of missing obligations, no extra inputs or surviving controls. "
                     "Compare identical scopes only. Keep every other route visible.",
            "state":"matched" if groups else "unindexed topic",
            "groups":[sorted(g,key=lambda r:(bool(r["dominated_by"]),len(r["missing"]),r["id"]))
                      for _,g in sorted(groups.items())]}


def query(db, op, args):
    if op=="status":
        return ix.status(db)
    if op=="show":
        return ix.get(db,args.id)
    if op=="lookup":
        filters = {}
        for item in args.where:
            k,sep,v = item.partition("=")
            ix.require(sep and v and k not in filters,"expected unique FIELD=VALUE")
            filters[k] = v
        return ix.lookup(db,args.text,args.kind,args.limit,filters)
    if op=="chain":
        return ix.chain(db,args.id,args.budget)
    if op=="rank":
        return ranked(db,args.id)
    if op=="match":
        return ix.compare(db,args.source,args.target,args.slot)
    if op=="forward":
        reachable = ix.impact(db,args.id)
        claims = ix.typed(db)
        return {"from":args.id, "reachable":[ix.chain(db,k) for k in reachable
                if k!=args.id and k in claims], "policy":"Explicit dependencies only."}
    if op=="impact":
        return {"assumption":args.id,"affected":ix.impact(db,args.id)}
    if op=="jobs":
        return {"jobs":[r[0] for r in db.execute("SELECT id FROM runs ORDER BY id")]}
    if op=="report":
        return search.report(db,args.id)
    if op=="lineage":
        from .proof_lineage import lineage
        return lineage(db,args.id)
    if op=="history":
        return {"events":[dict(row) for row in db.execute("SELECT * FROM events ORDER BY seq")]}
    raise ValueError("unsupported read-only operation: "+op)


def execute(args):
    op = args.operation
    if op=="build":
        return ix.build(args.index,args.private)
    if op=="verify":
        return search.verify(ix.exact_file(args.file))
    if op=="search":
        from .resources import memory_limit
        ix.require(256<=args.memory_mib<=2048,"memory budget outside 256..2048 MiB")
        memory_limit(args.memory_mib)
        out = search.run(args.index,args.adapter,ix.exact_file(args.spec,65536),
                         workers=args.workers,max_tasks=args.max_tasks,seconds=args.seconds,memory_mib=args.memory_mib)
        return out
    if op in {"seal","restore"}:
        if op=="restore":
            ix.require(hashlib.sha256(Path(args.index).read_bytes()).hexdigest()==args.sha256,
                       "snapshot digest mismatch")
        return ix.snapshot(args.index,args.file,restore=op=="restore")
    with ix.connection(args.index,write=op in {"import","withdraw"}) as db:
        if op=="withdraw":
            ix.require(args.reason.strip() and len(args.reason)<=1024,"withdrawal reason required")
            ix.get(db,args.id)
            ix.log(db,"withdraw",args.id,args.reason)
            return {"requires_review":ix.impact(db,args.id)}
        if op=="import":
            data = ix.exact_file(args.manifest)
            if data.get("format")=="proof-findings-v1":
                return ix.findings(db,data,Path(args.manifest).parent)
            return ix.import_rules(db,data)
        if op=="batch":
            req = ix.exact_file(args.queries,65536)
            ix.require(type(req) is list and 1<=len(req)<=32, "batch limit 32")
            results = []
            for q in req:
                ix.require(isinstance(q,dict) and "op" in q,"bad query")
                arg = argparse.Namespace(**{"limit":8,"where":[],"kind":None,"budget":128,**q})
                try:
                    results.append(query(db,q["op"],arg))
                except AttributeError as exc:
                    raise ValueError("missing batch parameter: "+str(exc)) from exc
            return results
        if op=="export":
            return search.export(db,args.id,args.file)
        return query(db,op,args)


def dispatch(args, output):
    try:
        data = execute(args)
    except (sqlite3.Error,ValueError,KeyError,TypeError,OSError,ArithmeticError,AttributeError,MemoryError,IndexError,RuntimeError) as exc:
        output({"error":str(exc),"operation":args.operation})
        return 2
    if args.human:
        import sys
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(errors="backslashreplace")
    if not args.human:
        output(data)
    else:
        if isinstance(data,dict) and ("steps" in data or "records" in data):
            print(data.get("state",""))
            for entry in data.get("steps",data.get("records",[])):
                body = entry.get("data",entry)
                print(entry["id"],body.get("statement") or body.get("title",""))
            for condition in data.get("missing",[]):
                print("OPEN",condition)
        else:
            print(encode(data))
    return 0
