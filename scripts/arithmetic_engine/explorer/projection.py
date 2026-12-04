"""Read-only projections supplementing the shared v1 catalogue."""
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import re
import sqlite3
from threading import Lock
import tomllib

from ..analysis import OBJECTIVES, compare_benchmarks, coverage, dimensions, exact_metrics
from ..api import APIError, check_host, request_target
from ..catalogue import (
    BAD_ROW, IDENTITY, Conflict, Unavailable, certificate_row, database_connection,
    exact, json_cell, natural, optional_rows, read_source, signature,
)
from ..migration import SCHEMA_VERSION
from ..proof_accessibility import profiles
from ..search import UNEVALUATED
from ..verifier import digest, encode

FILTERS = ("q db job target bc bf op gf ba objective adapter radix order_lower_ge exact_order_ge "
           "exact_order_eq bias_ge bias_le window_gt window_ge window_eq margin_ge denominator_le "
           "coefficient_le scope_kind evidence verification has_missing missing checker revision status "
           "incomplete single_missing").split()
FACETS = ("target", "adapter", "radix", "evidence", "scope_kind", "verification", "gf", "missing", "db", "checker")
REGISTRY_ID = re.compile(r"(?:EOP|OP|BC|BF|GF|BA|CC|LS|ST)-[0-9]+")


def records(root, relative, key):
    try:
        with (root / relative).open("rb") as source:
            return tomllib.load(source).get(key, [])
    except FileNotFoundError:
        return []


def exact_strings(value):
    """Preserve large integers across JSON.parse."""
    if type(value) is int and abs(value) > 2**53 - 1:
        return str(value)
    if isinstance(value, dict):
        return {key: exact_strings(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [exact_strings(item) for item in value]
    return value


def measure(objective, name, unit, evidence, scope, definition, direction, bounds):
    return dict(objective=objective, name=name, unit=unit, evidence=evidence, scope=scope,
                definition=definition, direction=direction,
                bounds=[str(Fraction(bound)) if bound is not None else None for bound in bounds])


def measurements(cert):
    result, spec = cert["result"], cert["input"]
    try:
        for objective, name, unit, evidence, scope, definition, direction, bounds, _ in exact_metrics(cert):
            if bounds[0] is not None and objective != OBJECTIVES[7]:
                yield measure(objective, name, unit, evidence, scope, definition, direction, bounds)
    except BAD_ROW:
        # Older checkers may omit optional arithmetic metadata.
        pass
    for profile in result.get("profiles") or []:
        name = profile["profile"]
        for key in ("off_radix_rate", "radix_depth_rate", "precision_bits", "radix_depth"):
            axis = profile["objectives"].get(key)
            if axis and axis["bounds"][0] is not None:
                scope = ("finite_measurement" if name.startswith("finite/") else
                         "certified_bound" if "upper bound" in name else "asymptotic_limsup")
                yield measure(OBJECTIVES[2], key, axis["unit"], profile["evidence"], scope,
                              name, axis["direction"], axis["bounds"])
    depth = (result.get("pre_clearing") or {}).get("unshifted_radix_depth")
    precision = result.get("actual_precision_bits")
    if spec.get("b", spec.get("base")) == 2 and depth is not None and precision and precision[0] is not None:
        definition = "finite prefix · unshifted depth and precision enclosure"
        yield measure(OBJECTIVES[2], "radix_depth", "binary digits", "Finite certificate", "certified_bound",
                      definition, "min", [depth, depth])
        yield measure(OBJECTIVES[2], "precision_bits", "binary digits", "Finite certificate", "certified_bound",
                      definition, "max", precision)


def row_metadata(indexed, cert, memberships, jobs, version):
    spec, result = cert["input"], cert["result"]
    source = cert.get("source_revision") or {}
    support, _ = dimensions(spec)
    metrics = list(measurements(cert))
    exact_order = next((m["bounds"][0] for m in metrics if m["name"] in
                        {"exact_normality_order", "exact_word_uniformity_order"}), None)
    lower_order = next((m["bounds"][0] for m in metrics if m["name"] in
                        {"normality_order_lower", "word_uniformity_order_lower"}), None)
    identifiers = {*indexed["target_constants"], *indexed["theorem_ids"], *indexed["open_problem_ids"],
                   *(result.get("barrier_ids") or []), *(result.get("bf_ids") or []), *(result.get("bc_ids") or [])}
    window = next((m for m in metrics if m["name"] == "usable_post_clearing_window"), None)
    job_ids = [job for job, _ in memberships]
    commits = [((jobs.get(job) or {}).get("last_committed_at") or 0, seq) for job, seq in memberships]
    model = {key: spec[key] for key in ("kind", "source", "family", "model", "mode", "stride", "offset",
                                        "window_cap", "precision_clock", "normalization") if key in spec}
    radix = spec.get("b", spec.get("base"))
    marginals = result.get("marginals") or []
    if radix is None and len(marginals) == 1:
        radix = marginals[0].get("base")
    return dict(indexed, schema=version, target=next(iter(indexed["target_constants"]), None),
                identifiers=sorted(item for item in identifiers if REGISTRY_ID.fullmatch(item)),
                radix=radix, label=result.get("label", spec.get("label")), metrics=metrics, model=model, support=support,
                exact_order=exact_order, lower_order=lower_order, window=window,
                first_nonuniform_width=str(int(exact_order) + 1) if exact_order is not None else None,
                bias=result.get("first_order_bias"), discrepancy=discrepancy(result), checker=source.get("checker_sha256"),
                revision=source.get("revision"), job_ids=job_ids, committed=max(commits, default=None),
                incomplete_jobs=[job for job in job_ids if job in jobs and partial_job(jobs[job])],
                missing=result.get("missing_hypotheses"), scope=result.get("scope_kind"),
                barrier_ids=result.get("barrier_ids") or [],
                verification=("replayed" if indexed["replay_verified"] else
                              "fingerprint_unavailable" if version < SCHEMA_VERSION and not source.get("checker_sha256")
                              else "not_replayed"))


def partial_job(job):
    return job["status"] not in {"complete", "completed"} or bool(job.get("incomplete_count"))


def discrepancy(result):
    raw = result.get("limiting_discrepancy")
    if not isinstance(raw, (str, int)) or type(raw) is bool:
        return None
    try:
        value = Fraction(raw)
    except (ValueError, ZeroDivisionError):
        return None
    if not 0 <= value <= 1:
        return None
    return dict(value=str(value), scope="asymptotic_limit",
                evidence=result.get("mathematical_evidence", result.get("evidence", "Open")))


def paginate(rows, params, generation):
    length = natural(params.get("limit", 50), "limit", 1, 200)
    cursor = params.get("cursor")
    start = 0
    if cursor:
        token = re.fullmatch(r"([0-9a-f]{64})\.([0-9]{1,12})", cursor)
        if token is None:
            raise ValueError("invalid cursor")
        if token[1] != generation:
            raise Conflict("Results changed. Refresh to restart pagination.")
        start = int(token[2])
    if params.get("snapshot", generation) != generation:
        raise Conflict("Results changed. Refresh to restart pagination.")
    end = start + length
    return dict(rows=rows[start:end], total=len(rows), offset=start, snapshot=generation,
                next_cursor=f"{generation}.{end}" if end < len(rows) else None)


def option_values(params, key):
    return params[key].casefold().split("|") if key in params else ()


def contains(values, filter_values, *, prefix=False):
    terms = [str(value).casefold() for value in values if value is not None]
    return any(term.startswith(value) if prefix else term == value for term in terms for value in filter_values)


def facet_values(row, key):
    if key in {"gf", "ba", "bf"}:
        field = {"gf": "theorem_ids", "ba": "barrier_ids", "bf": "identifiers"}[key]
        return [item for item in row.get(field, []) if item.startswith(key.upper() + "-")]
    if key in {"job", "op", "missing"}:
        return row.get({"job": "job_ids", "op": "open_problem_ids", "missing": "missing"}[key]) or []
    if key in {"scope_kind", "objective", "evidence"}:
        primary = {"scope_kind": row.get("scope"), "evidence": row.get("evidence")}.get(key)
        return {primary, *(m[{"scope_kind": "scope"}.get(key, key)] for m in row.get("metrics", []))} - {None}
    return [row.get({"db": "database"}.get(key, key))]


RELATIONS = {
    "window_ge": ("window", "ge"), "window_gt": ("window", "gt"), "window_eq": ("window", "eq"),
    "bias_ge": ("bias", "ge"), "bias_le": ("bias", "le"), "margin_ge": ("margin", "ge"),
    "denominator_le": ("denominator", "le"), "coefficient_le": ("coefficient_height", "le"),
    "exact_order_ge": ("exact_order", "ge"), "exact_order_eq": ("exact_order", "eq"),
    "order_lower_ge": ("lower_order", "ge"),
}


def relation(row, field, op, thresholds):
    if field in {"window", "coefficient_height"}:
        m = row.get("window") if field == "window" else next(
            (m for m in row.get("metrics", []) if m["name"] == field), None)
        raw = m["bounds"][op == "le"] if m else None
    elif field == "lower_order":
        raw = row.get(field) if row.get(field) is not None else row.get("exact_order")
    else:
        raw = row.get(field)
    if isinstance(raw, list) and len(raw) == 2:
        raw = raw[op == "le"]
    if not isinstance(raw, (str, int)):
        return False
    try:
        val = Fraction(raw)
    except (ValueError, ZeroDivisionError):
        return False
    return any({"gt": val > bound, "ge": val >= bound, "le": val <= bound, "eq": val == bound}[op]
               for bound in thresholds)


def certificate_filters(catalogue, params):
    filters = {}
    for key in FILTERS:
        values = option_values(params, key)
        if not values:
            continue
        if key in RELATIONS:
            field, op = RELATIONS[key]
            thresholds = tuple(exact(value) for value in values)
            filters[key] = lambda row, field=field, op=op, thresholds=thresholds: relation(row, field, op, thresholds)
        elif key == "q":
            filters[key] = lambda row, terms=values: any(
                term in str(value).casefold() for term in terms for value in
                [row["id"], row["certificate_id"], row.get("label"), row["adapter"],
                 *row["target_constants"], *row.get("identifiers", [])])
        elif key in {"incomplete", "has_missing", "single_missing"}:
            filters[key] = lambda row, key=key, terms=values: (
                ("1" if bool(row.get("evaluation") or row.get("incomplete_jobs")) else "0") if key == "incomplete"
                else "1" if (bool(row.get("missing")) if key == "has_missing" else len(row.get("missing") or []) == 1)
                else "0") in terms
        elif key in {"bc", "target"}:
            targets = [catalogue.constant_id(value) for value in values]
            filters[key] = lambda row, targets=targets: any(
                catalogue.constant_id(value) in targets for value in row["target_constants"])
        else:
            filters[key] = lambda row, key=key, terms=values: contains(
                facet_values(row, key), terms, prefix=key in {"checker", "revision"})
    return filters


def certificate_page(catalogue, params, rows, jobs, meta):
    if set(params) - {*FILTERS, "sort", "limit", "cursor", "snapshot", "tab", "facets"}:
        raise ValueError("unknown Explorer filter")
    tests = certificate_filters(catalogue, params)
    tab = params.get("tab")
    facets = {facet: Counter() for facet in FACETS} if params.get("facets") == "1" else {}
    selected, absent = [], 0
    for row in rows:
        if tab == "exact" and row.get("exact_order") is None:
            continue
        if tab == "lower" and (row.get("lower_order") is None or row.get("exact_order") is not None):
            continue
        failures = [key for key, test in tests.items() if not test(row)]
        if not any(key not in {"window_gt", "window_ge", "window_eq"} for key in failures):
            absent += row.get("window") is None and row["certificate_id"] is not None
        if not failures:
            selected.append(row)
        if len(failures) < 2:
            for key in (failures if failures else facets):
                if key in facets:
                    facets[key].update(str(value) for value in set(facet_values(row, key)) if value is not None)
    selected.sort(key=lambda row: row["id"])
    fields = {"id": str, "committed": tuple, "window": Fraction, "margin": Fraction, "denom": Fraction,
              "exact_order": int, "lower_order": int}
    for value in reversed(params.get("sort", "id:asc").split(",")):
        key, _, direction = value.partition(":")
        if key not in fields or direction not in {"asc", "desc"}:
            raise ValueError("unknown Explorer sort")

        def coordinate(row):
            if key == "window":
                return row["window"]["bounds"][0] if row.get("window") else None
            return row.get("denominator" if key == "denom" else key)

        known = [row for row in selected if coordinate(row) is not None]
        missing = [row for row in selected if coordinate(row) is None]
        selected = sorted(known, key=lambda row: fields[key](coordinate(row)), reverse=direction == "desc") + missing
    inputs = {key: value for key, value in params.items() if key not in {"snapshot", "cursor", "limit", "facets"}}
    page = paginate(selected, params, digest([meta["snapshot"], inputs]))
    order_groups = Counter()
    if tab in {"exact", "lower"}:
        names = ({"exact_normality_order", "exact_word_uniformity_order"} if tab == "exact" else
                 {"normality_order_lower", "word_uniformity_order_lower"})
        for row in selected:
            recorded = next((item for item in row.get("metrics", []) if item["name"] in names), None)
            if recorded and row.get("radix") is not None:
                order_groups[(str(row["radix"]), recorded["bounds"][0], recorded["scope"], str(recorded["evidence"]))] += 1
    matched_jobs = {(row["database"], job) for row in selected for job in row.get("job_ids", [])}
    return dict(meta, page=page, no_window=absent, matching_jobs=len(matched_jobs),
                incomplete_jobs=sum((job["database"], job["id"]) in matched_jobs and partial_job(job) for job in jobs),
                facets={key: counter.most_common(30) for key, counter in facets.items()},
                order_groups=[dict(radix=base, order=order, count=count, scope=scope, evidence=evidence)
                              for (base, order, scope, evidence), count in sorted(order_groups.items())])

class ExplorerData:
    def __init__(self, catalogue, root=None):
        self.catalogue = catalogue
        self.root = root if root is not None else Path(__file__).resolve().parents[3]
        self.lock = Lock()
        self.cache = {}

    def inventory(self):
        state, sources, index = self.catalogue.snapshot()
        rows, jobs, available = [], [], {}
        with self.lock:
            for source in sources:
                path = self.catalogue.config.data_dir / source["name"]
                indexed = index.get(path)
                if indexed is None:
                    continue
                try:
                    version = indexed["file_signature"]
                    with path.open("rb") as handle:
                        header = handle.read(20)
                    # A rollback-mode read probes locks. WAL reads stay on the
                    # catalogue's sidecar-safe snapshot path.
                    if header[18:20] == b"\x01\x01":
                        with database_connection(path, immutable=False) as db:
                            db.execute("SELECT name FROM sqlite_schema LIMIT 1").fetchone()
                    cached = self.cache.get(path)
                    if not cached or cached[0] != version:
                        cached = (version, *read_database(path, indexed, source))
                    available[path] = indexed
                    self.cache[path] = cached
                    source_rows, source_jobs = cached[1:]
                    source.update(job_count=len(source_jobs), legacy=source["schema_version"] < SCHEMA_VERSION)
                    rows.extend(source_rows)
                    jobs.extend(source_jobs)
                except (OSError, sqlite3.Error, Unavailable) as error:
                    busy = isinstance(error, sqlite3.Error) and getattr(error, "sqlite_errorcode", 0) & 255 in {5, 6}
                    source.update(status="locked" if busy else "unavailable",
                                  reason="Database is locked" if busy else "Database temporarily unavailable")
            self.cache = {path: self.cache[path] for path in available}
        stamp = self.catalogue.generation(available)
        return rows, jobs, dict(sources=sources, snapshot=stamp, data_root_status=state)

    def job_detail(self, params, jobs, meta, database, identity):
        job = next((row for row in jobs if row["id"] == identity and row["database"] == database), None)
        if job is None:
            if any(source["id"] == database and source["status"] != "available" for source in meta["sources"]):
                raise Unavailable("Database unavailable")
            raise KeyError(identity)
        source = next(db for db in meta["sources"] if db["id"] == database)
        path = self.catalogue.config.data_dir / source["name"]
        result = dict(job)
        if params.get("tab") == "unresolved":
            with read_source(path, signature(path)) as db:
                entries = list(receipts(db, identity, database))
            entries.sort(key=lambda item: (item["work_unit_index"], item["sub_rank"] or ""))
            result["receipts"] = paginate(entries, {"limit": 32, **params}, digest([meta["snapshot"], database, identity]))
        if params.get("tab") in (None, "coverage"):
            try:
                result["coverage"] = coverage(job["config"], job["cursor"], job["total"])
            except BAD_ROW:
                result["coverage"] = None
        del result["config"]
        return dict(meta, job=result, database_name=source["name"])

    def registry(self, rows):
        paths = "docs/benchmarks/"
        families = records(self.root, paths + "arithmetic-families.toml", "family")
        problems = records(self.root, paths + "open-problems.toml", "problem")
        counts = defaultdict(Counter)
        for row in rows:
            for identity in row.get("identifiers", row["open_problem_ids"]):
                counts[identity][row["status"]] += 1
        return dict(problems=[dict(p, counts=counts[p["id"]]) for p in problems],
                    constants=list(self.catalogue.constants.values()), families=families)

    def card_extra(self, identity, database=None):
        if database is not None:
            if not IDENTITY.fullmatch(database):
                raise ValueError("invalid database identifier")
            _, _, index = self.catalogue.snapshot()
            matching = next((item for data in index.values() for item in data["rows"]
                             if item["database"] == database and identity in (item["id"], item["certificate_id"])), None)
            if matching is None:
                raise KeyError(identity)
            identity = matching["id"]
        path, version, row = self.catalogue.lookup(identity)
        _, cert, _ = self.catalogue.record(identity)
        with read_source(path, version) as db:
            payload = db.execute("SELECT certificate FROM main.candidates WHERE id=?", (row["certificate_id"],)).fetchone()
            content_hash = sha256(payload[0].encode("utf-8")).hexdigest() if payload else None
            schema = db.execute("PRAGMA user_version").fetchone()[0]
            jobs = [item["job"] for item in optional_rows(db, "job_candidates", {"job", "candidate"})
                    if item["candidate"] == row["certificate_id"]]
        metrics = list(measurements(dict(cert, adapter=row["adapter"]))) if payload else []
        result = cert["result"]
        try:
            requirements = (result.get("proof_accessibility") or profiles(row["adapter"], cert["input"], result)) if payload else []
        except BAD_ROW:
            requirements = []
        return dict(catalogue_id=row["id"], sha256=content_hash, schema=schema, legacy=schema < SCHEMA_VERSION, database_name=path.name,
                    job_ids=jobs, metrics=metrics, requirements=requirements,
                    comparisons=reference_comparisons(row["target_constants"], metrics),
                    laws=law_widths(cert))

    def handle(self, path, params):
        if path == "/api/v1/explorer/glossary":
            return {"terms": records(self.root, "docs/data/glossary.toml", "term")}
        if match := re.fullmatch(r"/api/v1/explorer/cards/([0-9a-f]{64})/laws", path):
            _, cert, _ = self.catalogue.record(match[1])
            return law_page(cert, params, match[1])
        if match := re.fullmatch(r"/api/v1/explorer/cards/([0-9a-f]{64})", path):
            return self.card_extra(match[1], params.get("db"))
        rows, jobs, meta = self.inventory()
        if path == "/api/v1/explorer/overview":
            return dict(meta, data_directory=str(self.catalogue.config.data_dir), **overview(rows, jobs))
        if path == "/api/v1/explorer/certificates":
            return certificate_page(self.catalogue, params, rows, jobs, meta)
        if path == "/api/v1/explorer/jobs":
            selected = [job for job in jobs if job_matches(job, params)]
            query = {key: value for key, value in params.items() if key not in {"cursor", "snapshot", "limit"}}
            return dict(meta, page=paginate(selected, params, digest([meta["snapshot"], query])))
        if path == "/api/v1/explorer/problems":
            return dict(meta, **self.registry(rows))
        if path == "/api/v1/explorer/frontiers":
            filters = certificate_filters(self.catalogue, params)
            selected = [row for row in rows if all(test(row) for test in filters.values())]
            return dict(meta, **frontiers(selected, params))
        if match := re.fullmatch(r"/api/v1/explorer/jobs/([0-9a-f]{64})/([0-9a-f]{64})", path):
            return self.job_detail(params, jobs, meta, *match.groups())
        raise APIError(404, "Unknown Explorer endpoint")


def receipts(db, identity, database):
    seen = set()
    for row in optional_rows(db, "incomplete_evaluations", {"job_id", "retry_status", "input_json"}):
        if row["job_id"] != identity:
            continue
        seen.add((row["work_unit_index"], row["sub_rank"] or ""))
        if row["retry_status"] != "resolved":
            item = dict(row)
            item["input_exact"] = encode(json_cell(item.pop("input_json")))
            resources = json_cell(item.pop("required_resource_json", None))
            item["resource_exact"] = encode(resources) if resources is not None else None
            item["card_id"] = digest([database, "receipt", [identity, row["work_unit_index"], row["sub_rank"] or ""]])
            yield item
    for row in optional_rows(db, "deferred_evaluations", {"job", "work_unit", "rank", "outcome"}):
        if row["job"] == identity and (row["work_unit"], row["rank"] or "") not in seen:
            yield dict(work_unit_index=row["work_unit"], sub_rank=row["rank"], failure_reason=row["outcome"], legacy=True)


def read_database(path, indexed, source):
    database, schema = source["id"], source["schema_version"]
    with read_source(path, indexed["file_signature"]) as db:
        jobs, memberships = {}, defaultdict(list)
        runtime = {row["job"]: dict(row) for row in optional_rows(db, "job_runtime", {"job"})}
        if {"job", "candidate"} <= {col[1] for col in db.execute("PRAGMA table_info(job_candidates)")}:
            for row in db.execute("SELECT rowid, job, candidate FROM job_candidates ORDER BY rowid"):
                memberships[row["candidate"]].append((row["job"], row[0]))
        counts, adapters, positions = Counter(), defaultdict(set), set()
        for row in indexed["rows"]:
            if receipt := row.get("evaluation"):
                job = receipt["job_id"]
                counts[job] += 1
                adapters[job].add(row["adapter"])
        for row in optional_rows(db, "incomplete_evaluations", {"job_id", "work_unit_index", "sub_rank"}):
            positions.add((row["job_id"], row["work_unit_index"], row["sub_rank"] or ""))
        for row in optional_rows(db, "deferred_evaluations", {"job", "work_unit", "rank"}):
            if (row["job"], row["work_unit"], row["rank"] or "") not in positions:
                counts[row["job"]] += 1
        for row in optional_rows(db, "jobs", {"id", "status"}):
            raw = dict(row)
            job = row["id"]
            cfg = json_cell(raw.get("config"), default={}) or {}
            execution = runtime.get(job, {})
            stats = json_cell(raw.get("stats"), default={}) or {}
            status = execution.get("status", row["status"])
            enumerated = raw.get("cursor") == raw.get("total") and execution.get("sub_offset") in (None, 0, "0")
            if status in {"complete", "completed"}:
                status = ("domain_enumerated_unevaluated" if enumerated and (counts[job] or
                          any(key.startswith(UNEVALUATED) and count for key, count in stats.items())) else "completed")
            elif status == "incomplete_search":
                status = "interrupted"
            declarations = cfg.get("bounds") if isinstance(cfg.get("bounds"), list) else []
            names = adapters[job] | {item.get("adapter") for item in declarations if isinstance(item, dict)}
            names.add(cfg.get("adapter"))
            rev = json_cell(raw.get("source"))
            jobs[job] = dict(id=job, database=database, schema=schema, status=status,
                             cursor=raw.get("cursor"), total=raw.get("total"), incomplete_count=counts[job],
                             adapters=sorted(name for name in names if isinstance(name, str)), mode=cfg.get("mode"),
                             config=cfg, checker=(rev or {}).get("checker_sha256"), source=rev,
                             stop_reason=execution.get("stop_reason"), detail=json_cell(execution.get("detail", raw.get("detail"))),
                             last_committed_at=execution.get("last_committed_at"), heartbeat=execution.get("last_heartbeat_at"),
                             resources=json_cell(execution.get("resources")))
        by_id = {row["certificate_id"]: row for row in indexed["rows"] if row["certificate_id"] is not None}
        rows = []
        for raw in db.execute("SELECT id, adapter, certificate FROM main.candidates"):
            if raw["id"] not in by_id:
                continue
            item = by_id[raw["id"]]
            try:
                item = row_metadata(item, certificate_row(raw), memberships[raw["id"]], jobs, schema)
            except BAD_ROW:
                item = dict(item, schema=schema, job_ids=[job for job, _ in memberships[raw["id"]]])
            rows.append(item)
        for item in indexed["rows"]:
            if receipt := item.get("evaluation"):
                rows.append(dict(item, schema=schema, job_ids=[receipt["job_id"]], verification="not_replayed"))
    return rows, list(jobs.values())


def job_matches(job, params):
    fields = dict(db=[job["database"]], status=[job["status"]],
                  adapter=[job["mode"], *job["adapters"]], incomplete=["1" if job["incomplete_count"] else "0"])
    return all(key not in params or contains(values, option_values(params, key)) for key, values in fields.items()) and (
        "q" not in params or any(text in value.casefold() for text in option_values(params, "q")
                                for value in [job["id"], job["mode"] or "", *job["adapters"]]))


def overview(rows, jobs):
    certificates = [row for row in rows if row["certificate_id"] is not None]
    histograms, density, checkers = {}, defaultdict(Counter), Counter()
    for row in certificates:
        if row.get("checker"):
            checkers[row["checker"]] += 1
        density[row["database"]][(row.get("target"), row["adapter"], row["evidence"])] += 1
        if window := row.get("window"):
            key = dict(target=row.get("target"), radix=row.get("radix"), adapter=row["adapter"], model=row["model"],
                       **{field: window[field] for field in ("scope", "evidence", "unit", "definition")})
            histograms.setdefault(digest(key), (key, Counter()))[1][window["bounds"][0]] += 1
    return dict(
        counts=dict(active=sum(job["status"] in {"queued", "running", "paused"} for job in jobs),
                    complete=sum(job["status"] == "completed" and not partial_job(job) for job in jobs),
                    limited=sum(job["status"] in {"resource_limited", "interrupted", "stale"} for job in jobs),
                    unresolved=sum(bool(job["incomplete_count"]) for job in jobs),
                    incomplete=sum(partial_job(job) for job in jobs), jobs=len(jobs), certificates=len(certificates),
                    replayed=sum(row["replay_verified"] for row in certificates),
                    missing=sum(bool(row.get("missing")) for row in certificates),
                    unmeasured=sum(not row.get("window") for row in certificates)),
        checkers=checkers.most_common(), latest=sorted(
            (row for row in certificates if row.get("committed") is not None),
            key=lambda row: row["committed"], reverse=True)[:10],
        jobs=sorted(jobs, key=lambda job: job["last_committed_at"] or 0, reverse=True)[:20],
        windows=[dict(key, values=sorted(counts.items(), key=lambda item: Fraction(item[0])))
                 for key, counts in histograms.values()],
        density={db: [dict(target=t, adapter=a, evidence=e, count=n) for (t, a, e), n in counts.most_common(200)]
                 for db, counts in density.items()})

def reference_comparisons(targets, metrics):
    if "BC-09" not in targets:
        return []
    entries = [dict(target="BC-09", metric=m["name"], unit=m["unit"], scope_kind=m["scope"],
                    evidence_class=m["evidence"], definition=m["definition"], leaders=[dict(bounds=m["bounds"])])
               for m in metrics if m["objective"] == OBJECTIVES[2] and m["bounds"][1] is not None]
    return [dict(item, theorem=row["theorem_ids"][0], quantity=row["quantity"], bounds=row["baseline"],
                 evidence=row["evidence_class"], scope=row["scope_kind"])
            for row in compare_benchmarks(defaultdict(list, {OBJECTIVES[2]: entries}))
            if row["theorem_ids"] == ["GF-265"] and isinstance(row["baseline"], list)
            for item in row["observed_leaders"]]


def frontier_axes(metrics):
    groups = defaultdict(lambda: defaultdict(list))
    for m in metrics:
        axes = groups[m["definition"], m["scope"], m["evidence"]]
        versions = axes[m["name"], m["unit"], m["direction"]]
        if m not in versions:
            versions.append(m)
    pairs = [("pareto", "off_radix_rate", "radix_depth_rate"), ("precision", "radix_depth", "precision_bits")]
    paired_names = {name for _, x, y in pairs for name in (x, y)}
    result, ambiguous = [], False
    for group in groups.values():
        paired = defaultdict(list)
        intervals = []
        for (name, _, _), versions in group.items():
            if name in paired_names:
                paired[name].extend(versions)
            elif any(m["objective"] in {*OBJECTIVES[:4], "signed_precision_minus_clearing_margin"} for m in versions):
                if len(versions) == 1:
                    intervals.append(("interval", versions[0], None))
                else:
                    ambiguous = True
        for kind, x_name, y_name in pairs:
            if not paired[x_name] or not paired[y_name]:
                continue
            if len(paired[x_name]) != 1 or len(paired[y_name]) != 1:
                ambiguous = True
                continue
            x, y = paired[x_name][0], paired[y_name][0]
            if kind != "precision" or x["unit"] == y["unit"]:
                result.append((kind, x, y))
        result.extend(intervals)
    return result, ambiguous


def frontiers(rows, params):
    # Import the existing exact projection after dashboard initialization.
    from ..dashboard import project, segments

    groups, ambiguous_records = {}, 0
    for row in rows:
        axes, ambiguous = frontier_axes(row.get("metrics", []))
        ambiguous_records += ambiguous
        for kind, x, y in axes:
            if kind == "pareto" and (x["direction"], y["direction"]) != ("min", "min"):
                continue
            passport = dict(target=row.get("target"), radix=row.get("radix"), adapter=row["adapter"],
                            model=row["model"], x={key: x[key] for key in ("name", "unit", "direction")},
                            y={key: y[key] for key in ("name", "unit", "direction")} if y else None,
                            scope=x["scope"], definition=x["definition"], evidence=x["evidence"])
            # Unknown target or radix is insufficient evidence for an overlay.
            if passport["target"] is None or passport["radix"] is None:
                passport["source_record"] = row["id"]
            identity = digest(passport)
            group = groups.setdefault(identity, dict(passport=passport, id=identity, kind=kind, points=[], reference=None))
            comparisons = reference_comparisons(row["target_constants"], [x]) if params.get("references", "1") == "1" else []
            comparison = comparisons[0] if comparisons else None
            if (comparison and comparison["comparison"] != "different quantity or normalization" and
                    passport["radix"] == 2 and x["name"] == "total_denominator_rate"):
                group["reference"] = comparison
            group["points"].append(dict(id=row["id"], passport_id=identity, database=row["database"],
                                        checker=row.get("checker"), incomplete_jobs=row.get("incomplete_jobs", []),
                                        x=x["bounds"], y=y["bounds"] if y else None, support=row.get("support"),
                                        comparison=comparison["comparison"] if comparison else None))
    catalogue = [dict(id=group["id"], passport=group["passport"], count=len(group["points"])) for group in groups.values()]
    identity = params.get("passport")
    panels = []
    for key, group in groups.items():
        if identity and key != identity:
            continue
        known = []
        if group["kind"] == "pareto":
            known = [dict(id=p["id"], x=tuple(map(Fraction, p["x"])), y=tuple(map(Fraction, p["y"])))
                     for p in group["points"] if None not in (*p["x"], *p["y"])]
            selected = project(known)
            for point in group["points"]:
                point["on_frontier"] = point["id"] in selected
            known = [point for point in known if point["id"] in selected]
        points = [p for p in group["points"] if params.get("dominated") == "1" or p.get("on_frontier") is not False]
        group.update(total=len(group["points"]), hidden=len(group["points"]) - len(points),
                     points=points[:200], omitted=max(0, len(points) - 200), segments=segments(known))
        panels.append(group)
        if len(panels) == 12:
            break
    return dict(passports=catalogue, panels=panels, ambiguous_metric_records=ambiguous_records)


def handle_get(handler, explorer, host):
    """Mount GET projections and negotiate the existing certificate export."""
    try:
        check_host(handler, host)
        path, params = request_target(handler.path)
        if not explorer:
            raise APIError(404, "Research catalogue unavailable")
        if not path.startswith("/api/v1/explorer/"):
            identity = path.split("/")[-2]
            if params or not IDENTITY.fullmatch(identity):
                raise ValueError("invalid export address")
            database, version, row = explorer.catalogue.lookup(identity)
            if not row["replay_available"]:
                raise Conflict("This row has no certificate in the supported replay schema")
            with read_source(database, version) as db:
                raw = db.execute("SELECT certificate FROM main.candidates WHERE id=?", (row["certificate_id"],)).fetchone()
                if raw is None:
                    raise Unavailable("Certificate temporarily unavailable")
                data = raw[0].encode("utf-8")
            handler.respond(200, "application/json", data, download=f"{row['certificate_id'][:12]}.json")
            return
        payload = explorer.handle(path, params)
        handler.json_response(exact_strings(payload))
    except APIError as error:
        handler.json_response({"error": str(error)}, status=error.status)
    except Conflict as error:
        handler.json_response({"error": str(error)}, status=409)
    except KeyError:
        handler.json_response({"error": "Explorer record unavailable"}, status=404)
    except (Unavailable, OSError, sqlite3.Error):
        handler.json_response({"error": "Database temporarily unavailable", "code": "database_busy"},
                              status=503, retry_after=2)
    except (ValueError, TypeError, RecursionError):
        handler.json_response({"error": "Invalid Explorer query or unavailable metadata"}, status=400)

def law_widths(cert):
    result = cert["result"]
    frequencies = (result.get("witness") or {}).get("frequencies")
    if isinstance(frequencies, dict) and all(str(key).isdigit() and isinstance(val, list)
                                             for key, val in frequencies.items()):
        return sorted(map(int, frequencies))
    widths = result.get("widths")
    if isinstance(widths, list) and len(widths) == 1 and type(widths[0]) is int and result.get("word_law"):
        return list(range(1, widths[0] + 1))
    return []


def law_page(cert, params, identity):
    width = natural(params.get("width", 1), "word width", 1, 64)
    if width not in law_widths(cert):
        raise KeyError("unrecorded width")
    result, spec = cert["result"], cert["input"]
    base = natural(spec.get("base", spec.get("b")), "radix", 2, 10**6)
    space = base**width
    frequencies = (result.get("witness") or {}).get("frequencies")
    if frequencies:
        weights = {i: Fraction(weight) for i, weight in enumerate(frequencies[str(width)])}
    else:
        weights = defaultdict(Fraction)
        scale = base**(result["widths"][0] - width)
        for word, weight in result["word_law"]:
            weights[word[0] // scale] += Fraction(weight)
    complete = sum(weights.values()) == 1
    if complete and space <= 256:
        weights = {i: weights.get(i, Fraction(0)) for i in range(space)}
    reference = Fraction(1, space)
    items = []
    alphabet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    for index, weight in sorted(weights.items()):
        digits, index_rest = [], index
        for _ in range(width):
            index_rest, digit = divmod(index_rest, base)
            digits.append(alphabet[digit] if base <= len(alphabet) else str(digit))
        word = ("" if base <= len(alphabet) else " ").join(reversed(digits))
        if params.get("q", "") in word:
            items.append(dict(word=word, frequency=str(weight), deviation=str(weight - reference), uniform=weight == reference))
    scope = ("asymptotic_limit" if result.get("asymptotic_status") or "normality_order_lower" in result
             else "proof_metadata")
    page = paginate(items, params, digest([identity, width, params.get("q", "")]))
    return dict(page=page, radix=base, width=width, reference=str(reference), scope=scope,
                evidence=result.get("mathematical_evidence", result.get("evidence")),
                sum_exact=str(sum(weights.values())), grid=space <= 256)
