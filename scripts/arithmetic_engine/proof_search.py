"""Bounded proof procedures. The verifier path never imports an optimizer."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
from pathlib import Path
import time

from .proof_index import PIN, connection, destination, log, require, sha
from .verifier import decode, digest, encode

VERSION = "arithmetic-proof-candidate-v1"
ADAPTERS = ("graph", "multiplier", "filtered", "pell", "primepower", "pairs", "readers", "split", "patterns", "sixbin", "inject")


def checker(name):
    if name == "sixbin":
        from . import proof_sixbin_check as module
    elif name == "inject":
        from . import proof_inject_check as module
    elif name == "patterns":
        from . import proof_patterns_check as module
    elif name == "pairs":
        from . import proof_pairs_check as module
    elif name == "readers":
        from . import proof_readers_check as module
    elif name == "split":
        from . import proof_split_check as module
    elif name == "pell":
        from . import proof_pell_check as module
    elif name == "primepower":
        from . import proof_primepower_check as module
    elif name == "filtered":
        from . import proof_filtered_check as module
    elif name == "graph":
        from . import proof_graph_check as module
    elif name == "multiplier":
        from . import proof_multiplier_check as module
    else:
        raise ValueError("unknown proof checker")
    return module


def generator(name):
    if name == "sixbin":
        from . import proof_sixbin as module
    elif name == "inject":
        from . import proof_inject as module
    elif name == "patterns":
        from . import proof_patterns as module
    elif name == "pairs":
        from . import proof_pairs as module
    elif name == "readers":
        from . import proof_readers as module
    elif name == "split":
        from . import proof_split as module
    elif name == "pell":
        from . import proof_pell as module
    elif name == "primepower":
        from . import proof_primepower as module
    elif name == "filtered":
        from . import proof_filtered as module
    elif name == "graph":
        from . import proof_graph as module
    elif name == "multiplier":
        from . import proof_multiplier as module
    else:
        raise ValueError("unknown proof domain")
    return module


def version(mod):
    version = {"version":mod.VERSION,"sha256":sha(Path(mod.__file__))}
    if "filtered" in mod.__name__:
        version["dependency"] = sha(Path(mod.algebra.__file__ if hasattr(mod,"algebra") else mod.flow.__file__))
    return version


def certify(adapter, task, witness):
    check = checker(adapter)
    replay = check.verify(task,witness)
    require(type(replay) is dict, "invalid replay summary")
    packed = dict(format=VERSION, pin=PIN, adapter=adapter, checker=version(check),
                  task=task, witness=witness, replay=replay)
    return {**packed,"id":digest(packed)}


def verify(bundle):
    require(isinstance(bundle,dict) and bundle.get("format")==VERSION,"candidate version mismatch")
    require(bundle.get("pin")==PIN,"wrong candidate source")
    require(bundle.get("checker")==version(checker(bundle.get("adapter"))),"checker version mismatch")
    require(len(encode(bundle)) <= 2**20,"witness size budget")
    require(digest({k:v for k,v in bundle.items() if k!="id"})==bundle.get("id"),"bad candidate hash")
    fresh = certify(bundle["adapter"],bundle["task"],bundle["witness"])
    require(encode(fresh)==encode(bundle),"candidate does not reproduce")
    return {"id":fresh["id"],"status":"verified","adapter":fresh["adapter"],
            "task":fresh["task"],"conclusion":fresh["replay"]}


def export(db, candidate, path):
    row = db.execute("SELECT answer FROM outcomes WHERE candidate=? ORDER BY job LIMIT 1",
                     (candidate,)).fetchone()
    require(row,"no exportable witness for this ID")
    bundle = decode(row[0])["bundle"]
    require(bundle["id"]==candidate,"misdirected alias")
    verify(bundle)
    body = (encode(bundle)+"\n").encode("utf8")
    with destination(path).open("xb") as out:
        out.write(body)
    return {"id":candidate,"sha256":hashlib.sha256(body).hexdigest(),
            "replay":"proof verify "+str(path)}


def evaluate(adapter, task):
    response = generator(adapter).evaluate(task)
    status = response["status"]
    require(status in ("certified","rejected","inconclusive"),"unrecognized result")
    witness = response.pop("witness")
    if witness is not None:
        bundle = certify(adapter,task,witness)
        require((adapter!="multiplier" or witness["kind"]=="forcing") == (status=="certified"),
                "inconsistent witness direction")
        response["bundle"] = bundle
    else:
        require(status!="certified","positive result without witness")
    return response


def run(path, adapter, spec, *, workers=1, max_tasks=64, seconds=600, memory_mib=768):
    require(1<=workers<=4 and 0<=max_tasks<=64 and 1<=seconds<=900,"invalid job budget")
    mod = generator(adapter)
    tasks = mod.domain(spec)
    require(1<=len(tasks)<=64, "empty or excessive domain")
    keys = [digest([adapter,t]) for t in tasks]
    require(len(set(keys)) == len(keys), "duplicate task")
    definition = dict(format="arithmetic-proof-run-v1",pin=PIN,adapter=adapter,
                      generator=version(mod),checker=version(checker(adapter)),tasks=tasks)
    job = digest(definition)
    start = time.monotonic()
    with connection(path,write=True) as db:
        db.execute("INSERT OR IGNORE INTO runs VALUES (?,?)",(job,encode(definition)))
        log(db,"domain",job,{"task_count":len(tasks)})
        done = {r[0] for r in db.execute("SELECT task FROM outcomes WHERE job=?", (job,))}
        todo = [(k,t) for k,t in zip(keys,tasks) if k not in done][:max_tasks]
        db.commit()
        with ThreadPoolExecutor(max_workers=workers) as pool:
            for offset in range(0,len(todo),workers):
                if time.monotonic()-start >= seconds:
                    break
                group = todo[offset:offset+workers]
                futures = [pool.submit(evaluate,adapter,t) for _,t in group]
                for (key,_), f in zip(group,futures):
                    ans = f.result()
                    ident = ans.get("bundle",{}).get("id")
                    db.execute("INSERT OR IGNORE INTO outcomes VALUES(?,?,?,?)",
                               (job,key,encode(ans),ident))
                    log(db,"checkpoint",job,{"task":key,"outcome":digest(ans)})
                    db.commit()
        result = report(db,job)
        # Resource observations are not part of the mathematical job identifier.
        result["execution"] = {"workers":workers,"max_tasks":max_tasks,"seconds":seconds,
                               "elapsed_ms":int(1000*(time.monotonic()-start)),
                               "before":len(done),"disk_limit_mib":128,"memory_mib":memory_mib}
        if result["state"]=="budget cutoff":
            result["execution"]["stop"] = "task budget" if result["completed"]-len(done)==max_tasks else "elapsed budget between groups"
        log(db,"execution",job,result["execution"])
        return result


def report(db, job):
    row = db.execute("SELECT definition FROM runs WHERE id=?",(job,)).fetchone()
    require(row, "unindexed job")
    d = decode(row[0])
    require(digest(d)==job,"run hash mismatch")
    completed = {k:decode(body) for k,body in db.execute(
        "SELECT task,answer FROM outcomes WHERE job=?",(job,))}
    outcomes = []
    for task in d["tasks"]:
        key = digest([d["adapter"],task])
        if key not in completed:
            continue
        item = completed[key]
        require(db.execute("SELECT 1 FROM events WHERE target=? AND action='checkpoint' AND detail=?",
                           (job,encode({"task":key,"outcome":digest(item)}))).fetchone(),
                "broken checkpoint: "+key)
        record = {k:v for k,v in item.items() if k!="bundle"}
        if "bundle" in item:
            bundle = item["bundle"]
            record["id"] = bundle["id"]
            if d["adapter"]=="filtered":
                record["metrics"]["coefficient"] = bundle["replay"]["coefficient"]
            record["bytes"] = len((encode(bundle)+"\n").encode())
            record["artifact_sha256"] = hashlib.sha256((encode(bundle)+"\n").encode()).hexdigest()
        outcomes.append(dict(task=task,**record))
    exact = len(outcomes)==len(d["tasks"])
    ok = [i for i in outcomes if i["status"]=="certified"]
    state = ("budget cutoff" if not exact else "matched" if ok else
             "verified exclusion" if all(i.get("id") and i["status"]=="rejected" for i in outcomes)
             else "inconclusive")
    # Compare graph proofs only for the same proposition. A multiplier change
    # changes the conclusion, so keep those witnesses side by side.
    frontier = []
    for i in ok:
        if d["adapter"] in ("graph","filtered"):
            def cost(o):
                if d["adapter"]=="filtered":
                    return (-o["metrics"]["coefficient"],o["metrics"]["span"],o["bytes"])
                return (o["bytes"],20*(60+o["task"]["slope"])+o["metrics"]["range_tenths"])
            rivals = [o["id"] for o in ok if cost(o)!=cost(i)
                      and all(a<=b for a,b in zip(cost(o),cost(i)))]
            if rivals:
                i["dominated_by"] = sorted(rivals)
                continue
        frontier.append(i["id"])
    return dict(id=job,state=state,domain=d,total=len(d["tasks"]),completed=len(outcomes),
                frontier=sorted(frontier),outcomes=outcomes,
                rank={"inject":"Preserve the order of the pattern, the injection and the free labels.",
                      "sixbin":"Compare signed occupancy on identical starts, scales and coordinates.",
                      "patterns":"Rank only within a fixed pattern domain, fixed next tuple and exact budget.",
                      "pairs":"One period per pair. Compare budgets only for identical test sets.",
                      "readers":"Keep every initialized clock distinct. Finite outcomes cannot fill a late-start premise.",
                      "split":"Equal coefficients preserve the original mode. Other modes require the matching background.",
                      "pell":"Distinct lifted tests stay separate unless the same initialized clock is proved.",
                      "primepower":"Keep different radices, schedules, menus and valuations separate.",
                      "graph":"All accepted profiles telescope to price 7 on the same statistic. Minimize endpoint tenths and bytes.",
                      "filtered":"Maximize the coefficient on D-A/2. Minimize endpoint loss and bytes.",
                      "multiplier":"Different multipliers or languages are separate transfer hypotheses."}[d["adapter"]],
                next="Repeat proof search with the same spec to resume. Use proof export INDEX ID FILE to replay.")
