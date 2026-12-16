"""A rebuildable companion to the engine. No legacy schema writes or API fallback."""
import contextlib
import hashlib
import os
from pathlib import Path
import re
import sqlite3
import tomllib

from .verifier import ROOT, decode, digest, encode, read

PIN = "f3c918df551a53ad221ca4aa9fee6b76b19eb032"
APP = 0x41455031
FORMAT = 1
DOCS = ROOT / "docs" / "engine" / "proof"
MAX_BYTES = 128 * 1024 * 1024
DDL = """
CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE records (
    id TEXT PRIMARY KEY, kind TEXT NOT NULL, data TEXT NOT NULL, terms TEXT NOT NULL,
    content TEXT NOT NULL, private INTEGER NOT NULL CHECK(private IN (0,1)));
CREATE INDEX by_kind ON records(kind,id);
CREATE TABLE links (
    parent TEXT, child TEXT, PRIMARY KEY(parent,child),
    FOREIGN KEY(parent) REFERENCES records(id), FOREIGN KEY(child) REFERENCES records(id));
CREATE TABLE events (
    seq INTEGER PRIMARY KEY, action TEXT, target TEXT, detail TEXT,
    UNIQUE(action,target,detail));
CREATE TABLE runs (id TEXT PRIMARY KEY, definition TEXT NOT NULL);
CREATE TABLE outcomes (
    job TEXT REFERENCES runs(id), task TEXT, answer TEXT NOT NULL,
    candidate TEXT, PRIMARY KEY(job,task));
CREATE INDEX candidates ON outcomes(candidate);
"""


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def exact_file(path, maximum=2**20):
    with Path(path).open("rb") as stream:
        data = stream.read(maximum + 1)
    require(len(data) <= maximum, "input byte budget exceeded")
    try:
        return decode(data.decode("utf-8-sig"))
    except RecursionError as exc:
        raise ValueError("excessive JSON nesting") from exc


def sha(path):
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def destination(path):
    p = Path(path).expanduser()
    require(not p.is_symlink(), "refuse symbolic link destination")
    p = p.resolve()
    from .config import Config
    roots = [ROOT, Path.home() / "NormalitySearch", Config.load().data_dir]
    configured = os.environ.get("ARITHMETIC_ENGINE_DATA_DIR")
    if configured:
        roots.append(Path(configured).expanduser().resolve())
    require(not any(p.is_relative_to(r.resolve()) for r in roots),
            "use a private directory outside the project and permanent data")
    return p


@contextlib.contextmanager
def connection(path, write=False, create=False):
    p = destination(path) if write or create else Path(path).resolve()
    if create:
        with p.open("xb"):
            pass
    require(p.is_file() and p.stat().st_size <= MAX_BYTES, "missing or oversized proof index")
    try:
        uri = p.as_uri() + ("?mode=rw" if (write or create) else "?mode=ro")
        with contextlib.closing(sqlite3.connect(uri, uri=True, timeout=10)) as db:
            db.row_factory = sqlite3.Row
            db.execute("PRAGMA trusted_schema=OFF")
            db.execute("PRAGMA foreign_keys=ON")
            if create:
                db.executescript(DDL)
                db.execute(f"PRAGMA application_id={APP}")
                db.execute(f"PRAGMA user_version={FORMAT}")
            require(db.execute("PRAGMA application_id").fetchone()[0] == APP,
                    "not a proof index (legacy stores are never migrated here)")
            require(db.execute("PRAGMA user_version").fetchone()[0] == FORMAT,
                    "unsupported index version")
            if write or create:
                db.execute("PRAGMA max_page_count=%d" % (MAX_BYTES // db.execute(
                    "PRAGMA page_size").fetchone()[0]))
                if not create:
                    require(meta(db, "sealed") is False, "sealed snapshot is read-only")
            else:
                db.execute("PRAGMA query_only=ON")
            with db:
                yield db
    except BaseException:
        if create:
            p.unlink(missing_ok=True)
        raise


def meta(db, key):
    row = db.execute("SELECT value FROM meta WHERE key=?", (key,)).fetchone()
    require(row, "missing index metadata: " + key)
    return decode(row[0])


def log(db, action, target, detail):
    db.execute("INSERT OR IGNORE INTO events(action,target,detail) VALUES(?,?,?)",
               (action, target, encode(detail)))


def record(db, key, kind, data, private=False):
    body = encode(data)
    address = digest(["record-v1", key, kind, private, data])
    old = db.execute("SELECT content FROM records WHERE id=?", (key,)).fetchone()
    if old:
        require(old[0] == address, "ID collision or changed source: " + key)
        return False
    terms = " ".join((key, kind, *flatten(data))).casefold()
    db.execute("INSERT INTO records VALUES (?,?,?,?,?,?)",
               (key, kind, body, terms, address, int(private)))
    return True


def flatten(obj):
    if isinstance(obj, dict):
        for k in sorted(obj):
            yield from flatten(obj[k])
    elif isinstance(obj, list):
        for val in obj:
            yield from flatten(val)
    else:
        yield str(obj)


def get(db, key):
    row = db.execute("SELECT * FROM records WHERE id=?", (key,)).fetchone()
    require(row, "missing dependency or unindexed ID: " + key)
    data = decode(row["data"])
    private = bool(row["private"])
    require(row["content"] == digest(["record-v1",key,row["kind"],private,data]),
            "record integrity failure: " + key)
    return dict(id=key, kind=row["kind"], key=row["content"], private=private, data=data)


def registry(db):
    index = read(DOCS / "sources.json")
    require(index["pin"] == PIN, "wrong source pin")
    files = index["files"]
    for name, val in files.items():
        f = ROOT / name
        require(f.is_file() and sha(f) == val, "source pin mismatch: " + name)
    broken = []
    for name in sorted(files):
        if name.endswith(".toml"):
            rows = tomllib.loads((ROOT / name).read_text("utf-8"))
            for key in ("result", "barrier", "expansion", "constant", "occurrence", "family", "problem"):
                for obj in rows.get(key, []):
                    ident = obj["id"]
                    links = {}
                    for path in obj.get("proof", []) + obj.get("sources", []) + obj.get("computation", []):
                        if not isinstance(path, str) or path.startswith(("http:", "https:")):
                            continue
                        source = path.split("#")[0]
                        if not source.startswith(("notes/","scripts/","NormalityChecker/","docs/","papers/","reviews/","assets/")):
                            continue
                        target = ROOT / source
                        if target.is_file() and target.resolve().is_relative_to(ROOT):
                            links[source] = sha(target)
                        else:
                            broken.append([ident, path])
                    record(db, ident, key, {"title":obj.get("title",obj.get("name",ident)),
                        "statement":obj.get("statement",obj.get("summary",obj.get("notes",""))),
                        "evidence":obj.get("status",obj.get("evidence_level","source metadata")),
                        "source":name, "source_hash":files[name], "links":links,
                        "raw":obj, "usage":"reading lead only"})
    notes = {}
    for path in sorted((ROOT / "notes").rglob("*.md"),key=lambda f:f.relative_to(ROOT).as_posix()):
        rel = path.relative_to(ROOT).as_posix()
        notes[rel] = sha(path)
        body = path.read_text("utf8")
        record(db, "note:" + rel, "note", {"source":rel, "source_hash":sha(path),
            "title":next((x.lstrip("# ") for x in body.splitlines() if x.startswith("#")),rel),
            "headings":[x[:180] for x in body.splitlines() if x.startswith("##")][:100],
            "usage":"reading lead only"})
    require(digest(notes) == index["notes_hash"], "notes source set differs from pin")
    decls = read(ROOT / "docs/data/declarations.json")
    for d in decls:
        record(db, "lean:"+d["name"], "declaration", {**d, "source":d["file"],
               "source_hash":files["docs/data/declarations.json"], "usage":"reading lead only"})
    for kind, expected in index["counts"].items():
        actual = db.execute("SELECT COUNT(*) FROM records WHERE kind=?", (kind,)).fetchone()[0]
        require(actual == expected, f"{kind} inventory {actual}, expected {expected}")
    for row in db.execute("SELECT id,data FROM records WHERE kind IN ('result','barrier')"):
        obj = decode(row["data"])["raw"]
        for dep in obj.get("lean", []):
            if not db.execute("SELECT 1 FROM records WHERE id=?", ("lean:"+dep,)).fetchone():
                broken.append([row["id"], "unresolved declaration: "+dep])
    return sorted(broken)


def build(path, private=False):
    with connection(path, create=True) as db:
        broken = registry(db)
        for key, value in {"sealed":False,"private":private,"pin":PIN,
                           "missing_local_references":broken}.items():
            db.execute("INSERT INTO meta VALUES(?,?)", (key,encode(value)))
        log(db, "index", PIN, digest(read(DOCS/"sources.json")))
        require(sha(DOCS/"rules.json")==read(DOCS/"sources.json")["public_manifest"],
                "changed public rulebook")
        import_rules(db, read(DOCS/"rules.json"), public=True)
        return status(db)


def status(db):
    kinds = dict(db.execute("SELECT kind,COUNT(*) FROM records GROUP BY kind"))
    return dict(pin=meta(db,"pin"), format=FORMAT, content=logical_digest(db), sealed=meta(db,"sealed"),
                private=meta(db,"private"), counts=kinds,
                untyped=sum(v for k,v in kinds.items() if k not in ("rule","premise")),
                broken=meta(db,"missing_local_references"),
                events=db.execute("SELECT COUNT(*) FROM events").fetchone()[0],
                jobs=db.execute("SELECT COUNT(*) FROM runs").fetchone()[0])


def snapshot(src, dest, restore=False):
    path = destination(dest)
    with connection(src) as db:
        require(not restore or meta(db,"sealed"),"restore requires sealed snapshot")
        require(db.execute("PRAGMA integrity_check").fetchone()[0]=="ok","integrity check")
        with path.open("xb"):
            pass
        try:
            with contextlib.closing(sqlite3.connect(path)) as copy:
                db.backup(copy)
                with copy:
                    copy.execute("UPDATE meta SET value=? WHERE key='sealed'", (encode(not restore),))
                    log(copy,"restore" if restore else "seal",PIN,hashlib.sha256(Path(src).read_bytes()).hexdigest())
                require(copy.execute("PRAGMA integrity_check").fetchone()[0]=="ok","copy damaged")
        except BaseException:
            path.unlink(missing_ok=True)
            raise
    return {"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"sealed":not restore}


FIELDS = ("object", "base", "multiplier", "word", "convention", "clock",
          "start", "quantifier", "sign", "normalization", "exception", "endpoint",
          "relation", "initialization")
EVIDENCE = {"Kernel-verified","Paper proof","Finite certificate","External input",
            "Conditional","Open","Refuted","Experiment","Superseded"}
ID = re.compile(r"[A-Za-z][A-Za-z0-9_.:-]{0,96}")


def validate_graph(items):
    """Validate *directed* links. A shared premise is not a common witness."""
    active = set()
    done = set()

    def visit(key, depth):
        require(depth <= 64, "chain too deep")
        require(key not in active, "cycle at " + key)
        if key in done:
            return
        active.add(key)
        item = items[key]
        for dep, wanted in item["requires"].items():
            require(dep in items, "missing dependency: " + dep)
            source = items[dep]
            require(item["private"] or not source["private"], "private dependency: " + dep)
            for field in FIELDS:
                require(wanted.get(field) == source["scope"][field],
                        f"incompatible {field} at {dep}")
            require(wanted == source["scope"],"unknown premise field")
            if source["scope"]["quantifier"] == "finite prefix":
                require(item["scope"]["quantifier"] == "finite prefix",
                        "finite prefix cannot imply an infinite conclusion")
            visit(dep, depth+1)
        active.remove(key)
        done.add(key)

    for key in items:
        visit(key, 0)


def typed(db):
    return {r[0]:get(db,r[0])["data"] for r in db.execute(
        "SELECT id FROM records WHERE kind IN ('rule','premise') ORDER BY id")}


def import_rules(db, manifest, public=False):
    require(isinstance(manifest,dict) and set(manifest)=={"format","pin","rules"} and manifest["format"]=="proof-rules-v1"
            and manifest["pin"]==PIN, "version mismatch or wrong pin")
    rules = manifest["rules"]
    require(type(rules) is list and 1<=len(rules)<=512, "rule budget")
    items = typed(db)
    fresh = {}
    for raw in rules:
        obj = dict(raw)
        require(set(obj)=={"id","scope","statement","requires","evidence","proofs",
                           "controls","derivation","aliases","private","missing"},
                "unexpected rule fields")
        key = obj.pop("id")
        require(ID.fullmatch(key) and key.startswith("rule:"),"invalid rule ID")
        require(obj["evidence"] in EVIDENCE and type(obj["private"]) is bool, "bad evidence or privacy")
        require(obj["private"] != public, "visibility mismatch")
        require(public or meta(db,"private"),"private manifest requires private dataset")
        require(set(obj["scope"])==set(FIELDS) and all(
            type(x) is str and x.strip() for x in obj["scope"].values()), "incomplete type")
        require(obj["scope"]["quantifier"] in {
            "all prefixes", "all intervals", "every row", "finite prefix", "finite range",
            "all shells", "arbitrarily late rows", "every block", "finite law",
            "infinitely often", "liminf", "limiting law", "unbounded common cuts", "density one",
            "one fixed background", "each background separately almost surely",
            "simultaneously on a countable list", "every path on one constructed background",
            "prescribed empty path", "all paths", "arbitrarily late occupied intervals",
            "each fixed next choice", "simultaneously over next choices",
            "one computable choice for a uniformly computable list",
            "almost every choice for a specified list", "every background one choice",
            "one adversarial background against all subsets", "one specified subset",
            "all coefficient pairs on the same split",
            "every bounded nonconstant integer pattern",
            "each frozen next tuple",
            "one active pool at a time",
            "earliest active difference",
            "all unexposed indices once",
            "actual union count every cutoff",
            "every nonempty proper union",
            "all labels including the total",
            "every fixed finite subfamily",
            "one selector on the prescribed field",
            "every all-prime prefix",
            "asymptotic original sum at moving dimension",
            "fixed joint input law before one partition",
            "almost every even pattern then every odd extension",
            "every later binary pattern",
            "computable sequence of joint laws",
            "all active permutations",
            "fixed test at fixed accuracy",
            "each late original packet",
            "infinitely many true packets",
            "one unchanged half scale",
            "all prime endpoints uniformly",
            "post-selected baseline",
            "one fixed even input before the draw"
        }, "unsupported quantifier")
        require(isinstance(obj["requires"],dict) and all(isinstance(s,dict) for s in obj["requires"].values()),
                "bad premise list")
        for name in ("aliases","controls","proofs","missing"):
            require(isinstance(obj[name],list) and all(type(x) is str and x for x in obj[name]),name)
            obj[name] = sorted(set(obj[name]))
        require(obj["proofs"] and obj["derivation"] and obj["statement"],"missing provenance or derivation")
        for source in obj["proofs"]:
            if source.startswith(("GF-","BA-","CC-","ST-","EA-","lean:","note:")):
                citation = get(db,source)
                require(obj["private"] or not citation["private"], "illegal private reference")
        if key in items:
            require(obj == items[key], "conflicting definition: " + key)
        else:
            items[key] = fresh[key] = obj
    validate_graph(items)
    # Do not silently accept a missing or changed attestation.
    if not public:
        require(all(isinstance(r,dict) and r.get("private") is True for r in rules),
                "public/private boundary")
    # Bind each version of the private rulebook, independent of row order.
    # Unknown findings can be added as reading leads, never as unchecked rules.
    if not public:
        pins = read(DOCS / "sources.json")
        authorized = [pins["private_manifest"], *pins.get("private_extensions", [])]
        require(digest({k:v for k,v in items.items() if v["private"]}) in authorized,
                "unreviewed private rulebook or changed clock, quantifier, direction or sign")
    for key, obj in sorted(fresh.items()):
        record(db,key,"rule" if obj["requires"] else "premise",obj,obj["private"])
    for key, obj in sorted(fresh.items()):
        cited = {k for k in obj["proofs"] if db.execute(
            "SELECT 1 FROM records WHERE id=? AND kind NOT IN ('rule','premise')",(k,)).fetchone()}
        for dep in sorted(cited | set(obj["requires"])):
            db.execute("INSERT INTO links VALUES (?,?)",(dep,key))
        log(db,"curate",key,digest(obj))
    return {"added":len(fresh),"typed":len(items)}


def lookup(db, text="", kind=None, limit=8, filters=None):
    filters = filters or {}
    require(1 <= limit <= 100 and len(text)<=250, "query budget")
    require(set(filters) <= set(FIELDS), "unsupported scope filter")
    require(isinstance(text,str) and type(limit) is int, "invalid lookup request")
    tokens = text.casefold().split()
    where = ["instr(terms,?)>0"] * len(tokens)
    args = list(tokens)
    if kind:
        where.append("kind=?")
        args.append(kind)
    if filters:
        where.append("kind IN ('rule','premise')")
    sql = "SELECT id FROM records"
    if where:
        sql += " WHERE " + " AND ".join(where)
    sql += " ORDER BY lower(id)=? DESC, kind IN ('rule','premise') DESC, id"
    args.append(text.casefold())
    found = []
    rejected = None
    for row in db.execute(sql,args):
        obj = get(db,row[0])
        bad = next((k for k in FIELDS if k in filters and obj["data"]["scope"][k]!=filters[k]), None)
        if bad:
            rejected = rejected or {"id":row[0],"field":bad,"expected":filters[bad],
                                   "actual":obj["data"]["scope"][bad]}
            continue
        found.append(obj)
        if len(found)>limit:
            break
    for entry in found[:limit]:
        if entry["kind"] in {"premise","rule"}:
            entry["replay"] = "proof chain INDEX "+entry["id"]
        else:
            entry["replay"] = "proof show INDEX "+entry["id"]
    return {"state":"budget cutoff" if len(found)>limit else "matched" if found else
            "empty match" if rejected else "unindexed topic",
            "first_rejection":rejected,"records":found[:limit],"pin":PIN}


def impact(db, key):
    get(db,key)
    rows = db.execute("""WITH RECURSIVE affected(id) AS (
      SELECT ? UNION SELECT child FROM links JOIN affected ON links.parent=affected.id
    ) SELECT id FROM affected ORDER BY id""",(key,))
    return [r[0] for r in rows]


def evidence_for(db,adapter,task):
    from .proof_search import verify
    for row in db.execute("SELECT answer FROM outcomes WHERE task=? ORDER BY job",
                          (digest([adapter,task]),)):
        result = decode(row["answer"])
        if result["status"] == "certified":
            doc = result["bundle"]
            require(doc["task"] == task and doc["adapter"] == adapter,"wrong witness domain")
            replay = verify(doc)
            if adapter=="filtered" and (replay["conclusion"]["coefficient"]<8087575 or
                                        replay["conclusion"]["endpoint"]>177279247):
                continue
            return replay["id"]
    return None


def chain(db, key, budget=128):
    require(1<=budget<=512, "chain budget")
    items = typed(db)
    validate_graph(items)
    require(key in items, "unindexed or prose-only conclusion: " + key)
    withdrawn = {r[0] for r in db.execute("SELECT target FROM events WHERE action='withdraw'")}
    steps = []
    seen = set()
    missing = set()
    detail = set()
    external = set()
    review = set()
    cutoff = set()
    verified = {}

    def visit(k):
        if k in seen:
            return
        if len(seen)>=budget:
            cutoff.add(k)
            return
        seen.add(k)
        rule = items[k]
        for dep in sorted(rule["requires"]):
            visit(dep)
        review.update(withdrawn.intersection(rule["proofs"]))
        for ref in rule["proofs"]:
            if ref.startswith("witness:"):
                adapter,required = {
                    "witness:graph": ("graph", {"depth":6,"prefix":3,"slope":18}),
                    "witness:multiplier": ("multiplier", {"lag":2,"multiplier":5}),
                    "witness:pair": ("multiplier", {"lag":1,"multiplier":2,"seeds":["02"]}),
                    "witness:filtered": ("filtered", {"depth":7,"alternating":4100000}),
                }[ref]
                match = evidence_for(db,adapter,required)
                if not match:
                    missing.add(ref)
                else:
                    verified[ref] = match
        if k in withdrawn or rule["evidence"] in {"Refuted","Superseded"}:
            review.add(k)
        if rule["evidence"] == "External input":
            external.add(k)
        if rule["evidence"] in {"Open","Experiment"} or (
                rule["evidence"] == "Conditional" and not rule["requires"]):
            missing.add(k)
        detail.update(rule["missing"])
        steps.append({"id":k,**rule})

    visit(key)
    state = ("budget cutoff" if cutoff else "requires review" if review else
             "open" if missing or detail else "conditional on external input" if external else "documented")
    return dict(goal=key,state=state,steps=steps,missing=sorted(missing),requirements=sorted(detail),verified=verified,external=sorted(external),
                withheld=sorted(review),unvisited=sorted(cutoff),pin=PIN,
                scope="Recorded implications only. No analytic hypothesis is inferred from a label.",
                replay=f"proof chain INDEX {key} --budget {budget}")


def compare(db, source, target, slot):
    items = typed(db)
    for key in (source,target):
        require(key in items,"unindexed rule: "+key)
    goal = items[target]
    if slot not in goal["requires"]:
        return {"ok":False,"reason":"no directed input slot (converse unavailable)"}
    supplied = items[source]
    expected = goal["requires"][slot]
    for key in FIELDS:
        if supplied["scope"][key]!=expected[key]:
            return {"ok":False,"reason":"incompatible "+key,
                    "expected":expected[key],"actual":supplied["scope"][key]}
    if source!=slot:
        return {"ok":False,"reason":"different proposition; explicit transfer required"}
    path = chain(db,source)
    return {"ok":path["state"]=="documented","reason":path["state"],"chain":path}


def findings(db, bundle, directory):
    """Private reading leads cannot silently become rules."""
    require(meta(db,"private"), "private findings require separate private database")
    require(bundle.get("format")=="proof-findings-v1", "finding version")
    count = 0
    require(isinstance(bundle["findings"],list) and len(bundle["findings"])<=512,"finding budget")
    for obj in sorted(bundle["findings"],key=lambda x:x["id"]):
        require(set(obj)=={"id","statement","evidence","missing","source","sha256","targets","controls"}
                and ID.fullmatch(obj["id"]) and re.fullmatch("[0-9a-f]{64}",obj["sha256"]),
                "invalid private record")
        require(all(isinstance(obj[k],str) and obj[k] for k in ("statement","source","evidence")) and
                all(isinstance(obj[k],list) and all(isinstance(v,str) for v in obj[k])
                    for k in ("targets","controls","missing")), "malformed reading lead")
        where = (directory / obj["source"]).resolve()
        require(where.is_relative_to(directory.resolve()) and where.is_file(),
                "missing or non-local finding source")
        require(hashlib.sha256(where.read_bytes()).hexdigest() == obj["sha256"],
                "finding source hash mismatch")
        body = {**obj,"usage":"private reading lead only"}
        for k in ("targets","controls"):
            body[k] = sorted(set(obj[k]))
        key = "lead:" + obj["id"]
        if record(db,key,"finding",body,True):
            log(db,"deposit",key,digest(body))
            count+=1
    return {"added":count}


def logical_digest(db):
    """Compare content without paths, run order, timing or physical page layout."""
    h = hashlib.sha256()
    for sql in ("SELECT id,content FROM records ORDER BY id",
                "SELECT parent,child FROM links ORDER BY parent,child",
                "SELECT id,definition FROM runs ORDER BY id",
                "SELECT job,task,answer,candidate FROM outcomes ORDER BY job,task",
                "SELECT target,detail FROM events WHERE action='withdraw' ORDER BY target,detail"):
        for row in db.execute(sql):
            h.update(encode(list(row)).encode()+bytes([10]))
    return h.hexdigest()
