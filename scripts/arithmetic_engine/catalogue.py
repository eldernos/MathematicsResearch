"""Research index over separately owned, read-only arithmetic databases."""

from collections import Counter, defaultdict
from contextlib import closing, contextmanager
from fractions import Fraction
from functools import lru_cache
import json
from pathlib import Path
import re
import shutil
import sqlite3
from tempfile import NamedTemporaryFile, TemporaryDirectory, gettempdir
from threading import RLock
import tomllib
import unicodedata

from .analysis import MARGIN, exact_metrics, target_key
from .config import boolean, inside, plain_file, state_subdirectory
from .proof_accessibility import OBJECTIVES, ProofFrontier, profiles
from .search import UNEVALUATED
from .verifier import ROOT, SCHEMA, decode, digest, encode

DATABASE_SUFFIXES = {".sqlite", ".sqlite3", ".db"}
SIDECARS = ("", "-wal", "-journal", "-shm")
IDENTITY = re.compile(r"[0-9a-f]{64}")
RATIONAL = re.compile(r"[+-]?[0-9]{1,256}(?:/[0-9]{1,256}|\.[0-9]{1,256})?")
STATUSES = {
    "exact_identity_verified": "certified",
    "exact_finite_arithmetic_result": "certified",
    "asymptotic_result_certified": "certified",
    "candidate_missing_hypothesis": "incomplete",
    "unsupported_operation": "incomplete",
    "mathematical_rejection": "obstructed",
}
FILTERS = {"target_constant", "theorem_family", "open_problem", "status", "replay_verified", "min_margin",
           "max_denom", "normality_order", "min_normality_order", "normality_order>", "sort", "limit", "offset", "cursor"}
SORTS = {"id", "margin", "denom", "normality_order"}
METRIC_FIELDS = ("margin", "denominator", "normality_order")
INDEX_VERSION = 1
REPLAY_COMMAND = "python scripts/arithmetic_research_engine.py verify CERTIFICATE.json"
BAD_ROW = (ValueError, TypeError, KeyError, AttributeError, ZeroDivisionError, RecursionError)


class Unavailable(ValueError):
    """The source changed or needs a fresh, readable snapshot."""


class Conflict(ValueError):
    """The requested identifier or cursor requires a more specific selection."""


def exact(value):
    if type(value) is int:
        return Fraction(value)
    if not isinstance(value, str) or not RATIONAL.fullmatch(value):
        raise ValueError("expected an exact integer, decimal or numerator/denominator")
    try:
        return Fraction(value)
    except ZeroDivisionError:
        raise ValueError("rational denominator must be nonzero") from None


def natural(value, name, minimum, maximum):
    if isinstance(value, str) and re.fullmatch(r"[0-9]{1,16}", value):
        value = int(value)
    if type(value) is not int or not minimum <= value <= maximum:
        raise ValueError(f"{name} must be an integer between {minimum} and {maximum}")
    return value


def text_filter(value):
    if not isinstance(value, str) or not 1 <= len(value.strip()) <= 256 or any(ord(c) < 32 for c in value):
        raise ValueError("invalid text filter")
    return unicodedata.normalize("NFKC", value).strip().casefold()


def array(value):
    return value if isinstance(value, list) else []


def names(*values):
    return sorted({value for value in values if isinstance(value, str) and value})


def sidecar(path, suffix):
    return path.with_name(path.name + suffix)


def signature(path):
    """A source version includes identities and timestamps of SQLite sidecars."""
    if path.resolve() != path:
        raise ValueError("database links are excluded from the catalogue")
    values = []
    for suffix in SIDECARS:
        try:
            info = plain_file(sidecar(path, suffix))
        except FileNotFoundError:
            if not suffix:
                raise
            values.append(None)
        else:
            values.append([info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns])
    return values


@contextmanager
def database_connection(path, *, immutable):
    uri = path.as_uri() + "?mode=ro" + ("&immutable=1" if immutable else "")
    with closing(sqlite3.connect(uri, uri=True, timeout=0)) as db:
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA trusted_schema = OFF")
        db.execute("PRAGMA query_only = ON")
        yield db


@contextmanager
def read_source(path, version):
    _, wal, journal, _ = version
    if journal and journal[2]:
        raise Unavailable("rollback journal present")
    if wal and wal[2]:
        temporary_root = Path(gettempdir()).resolve()
        if inside(temporary_root, path.parent):
            raise Unavailable("temporary storage overlaps the source directory")
        # Replay committed WAL frames on a private copy. SQLite never opens the source WAL or SHM.
        with TemporaryDirectory(prefix="arithmetic-catalogue-", dir=temporary_root) as temporary:
            copy = Path(temporary) / "snapshot.sqlite"
            shutil.copyfile(path, copy)
            shutil.copyfile(sidecar(path, "-wal"), sidecar(copy, "-wal"))
            if signature(path) != version:
                raise Unavailable("source is changing during WAL capture")
            # A normal connection on the private copy can build its own SHM and read the WAL.
            with database_connection(copy, immutable=False) as db:
                yield db
    else:
        # Immutable disables recovery, locks and sidecar creation. Discard reads if the source changes.
        with database_connection(path, immutable=True) as db:
            yield db
        if signature(path) != version:
            raise Unavailable("source changed during read")


def table_columns(db, table):
    kind = db.execute("SELECT type FROM pragma_table_list WHERE schema='main' AND name=?", (table,)).fetchone()
    if kind is None or kind[0] != "table":
        return set()
    return {column[0] for column in db.execute("SELECT name FROM pragma_table_info(?, 'main')", (table,))}


def optional_rows(db, table, required):
    if required <= table_columns(db, table):
        # Callers supply literal internal table names.
        yield from db.execute(f"SELECT * FROM main.{table}")


def json_cell(value, *, default=None):
    try:
        return decode(value)
    except BAD_ROW:
        return default if value is None else value


@lru_cache(maxsize=8)
def benchmark_documents(root):
    def records(name, *keys):
        try:
            with (root / "docs/benchmarks" / name).open("rb") as handle:
                data = tomllib.load(handle)
        except (OSError, ValueError):
            return []
        return [row for key in keys for row in array(data.get(key)) if isinstance(row, dict)]

    constants = {row["id"]: row for row in records("classical-constants.toml", "constant")
                 if re.fullmatch(r"BC-[0-9]+", str(row.get("id")))}
    problems = {row["id"]: row for row in records("open-problems.toml", "problem", "open_problem", "problems")
                if re.fullmatch(r"OP-[0-9]+", str(row.get("id")))}
    return constants, problems


def constant_name(value):
    value = "".join(text_filter(value).split())
    return {"π": "pi", "log(2)": "ln2", "ln(2)": "ln2"}.get(value, value)


def result_metrics(certificate):
    spec, result = certificate["input"], certificate["result"]
    witness = result.get("witness") or {}
    denominator = next((source[key] for source, key in (
        (result, "denominator"), (witness, "denominator"), (result, "reduced_denominator"),
        (result, "total_denominator"), (spec, "denominator"), (spec, "d"),
        (result, "coprime_denominator"),
    ) if isinstance(source, dict) and source.get(key) is not None), None)
    if denominator is None and ("prefix" in result and result["prefix"] is not None):
        denominator = exact_bound(result["prefix"]).denominator
    explicit_margin = result.get("margin")
    margins = [] if explicit_margin is None else [exact_bound(explicit_margin)]
    explicit_order = result.get("normality_order")
    orders = [] if explicit_order is None else [natural(explicit_order, "word order", 0, 2**63 - 1)]
    for objective, metric, _, _, _, _, _, bounds, _ in exact_metrics(certificate):
        if bounds[0] is None:
            continue
        if objective == MARGIN:
            # Certificate arithmetic can exceed the query input length cap.
            margins.append(exact_bound(bounds[0]))
        if metric in {"exact_normality_order", "exact_word_uniformity_order",
                      "normality_order_lower", "word_uniformity_order_lower"}:
            orders.append(natural(bounds[0], "word order", 0, 2**63 - 1))
    if denominator is not None:
        denominator = exact_bound(denominator)
        if denominator.denominator != 1 or denominator < 1:
            raise ValueError("invalid recorded denominator")
    return dict(margin=str(max(margins)) if margins else None,
                denominator=str(denominator) if denominator is not None else None,
                normality_order=max(orders) if orders else None)


def exact_bound(value):
    if not isinstance(value, (str, Fraction)) and type(value) is not int:
        raise ValueError("recorded bounds must be exact")
    return Fraction(value)


def normalized_status(value, result):
    if isinstance(value, str) and value in {"certified", "incomplete", "obstructed", "failed"}:
        return value
    if result.get("scope_kind") in {"obstruction", "barrier"}:
        return "obstructed"
    return STATUSES.get(value, "incomplete")


def summary(database, key, adapter, spec, result, *, receipt=False, replay_verified=False, replay_export=False):
    target = target_key(spec, result)
    profile_targets = [profile.get("scope", {}).get("target") for profile in array(result.get("proof_accessibility"))
                       if isinstance(profile, dict)]
    engine_status = result.get("status")
    return {
        "id": digest([database, "receipt" if receipt else "certificate", key]),
        "database": database, "certificate_id": None if receipt else key, "adapter": adapter,
        "target_constants": names(target, result.get("target_constant"), spec.get("target_constant"), *profile_targets),
        "theorem_ids": names(*array(result.get("theorem_ids")), result.get("theorem_family")),
        "open_problem_ids": names(*array(result.get("open_problem_ids")), *array(result.get("open_problems")),
                                  result.get("open_problem"), spec.get("open_problem")),
        "status": normalized_status(engine_status, result), "engine_status": engine_status,
        "evidence": result.get("mathematical_evidence", result.get("evidence", "Open")),
        "replay_verified": replay_verified, "replay_available": replay_export,
    }


def certificate_row(row):
    certificate = decode(row["certificate"])
    if (not isinstance(certificate, dict) or certificate.get("id") != row["id"]
            or certificate.get("adapter") != row["adapter"] or not IDENTITY.fullmatch(row["id"])
            or not isinstance(certificate.get("input"), dict) or not isinstance(certificate.get("result"), dict)):
        raise ValueError("certificate disagrees with its indexed row")
    return certificate


def receipt_key(row):
    return [row["job_id"], row["work_unit_index"], row["sub_rank"] or ""]


def evaluation(row):
    return {"job_id": row["job_id"], "work_unit_index": row["work_unit_index"], "sub_rank": row["sub_rank"],
            "retry_status": row["retry_status"], "reason": row["failure_reason"],
            "error_type": row.get("error_type"), "required_resources": json_cell(row.get("required_resource_json"))}


@contextmanager
def atomic_index(path):
    handle = NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False)
    temporary = Path(handle.name)
    try:
        with handle:
            yield handle
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


class Catalogue:
    def __init__(self, config, root=ROOT):
        self.config = config
        self.constants, self.problem_registry = benchmark_documents(root)
        self.constants_by_name = {constant_name(row["name"]): key for key, row in self.constants.items()
                                  if isinstance(row.get("name"), str)}
        self.index = {}
        self.lock = RLock()
        self.frontier_cache = None

    def constant_id(self, value):
        normalized = text_filter(value)
        if re.fullmatch(r"bc-[0-9]+", normalized):
            return normalized.upper()
        return self.constants_by_name.get(constant_name(value), normalized)

    def cache_path(self, path):
        return state_subdirectory(self.config, "research-index-v1") / (digest(str(path)) + ".json")

    def cached(self, path, version):
        old = self.index.get(path)
        if old and old["file_signature"] == version:
            return old
        try:
            location = self.cache_path(path)
            plain_file(location)
            with location.open(encoding="utf-8") as handle:
                old = json.load(handle)
            if (old["index_version"] == INDEX_VERSION and old["file_signature"] == version
                    and isinstance(old["rows"], list)
                    and all(type(old[key]) is int for key in
                            ("schema_version", "candidate_count", "incomplete_count", "unreadable_count"))):
                return old
        except (OSError, ValueError, TypeError, KeyError, RecursionError):
            pass
        return None

    def save(self, path, data):
        try:
            location = self.cache_path(path)
            location.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            with atomic_index(location) as handle:
                json.dump(data, handle, ensure_ascii=True, separators=(",", ":"), allow_nan=False)
        except (OSError, ValueError):
            # Read-only state directories can still use the in-process cache.
            pass

    def index_database(self, path, version, database):
        rows = []
        unreadable = 0
        with read_source(path, version) as db:
            if not {"id", "adapter", "certificate"} <= table_columns(db, "candidates"):
                raise Unavailable("unrecognized arithmetic schema")
            recorded_replays = {row["candidate"] for row in optional_rows(db, "ingested_candidates", {"candidate"})}
            for record in db.execute("SELECT * FROM main.candidates"):
                try:
                    cert = certificate_row(record)
                    item = summary(database, cert["id"], cert["adapter"], cert["input"], cert["result"],
                                   replay_verified=cert["id"] in recorded_replays or dict(record).get("replay_verified") == 1,
                                   replay_export=type(cert.get("schema")) is int and cert["schema"] == SCHEMA)
                except BAD_ROW:
                    unreadable += 1
                    continue
                try:
                    item.update(result_metrics(cert))
                except BAD_ROW:
                    # Optional arithmetic metadata may differ in historical or newer adapters.
                    item.update(dict.fromkeys(METRIC_FIELDS))
                rows.append(item)
            candidate_count = len(rows) + unreadable
            columns = {"job_id", "work_unit_index", "sub_rank", "adapter", "input_json", "retry_status", "failure_reason"}
            for record in optional_rows(db, "incomplete_evaluations", columns):
                if record["retry_status"] == "resolved":
                    continue
                spec = json_cell(record["input_json"], default={})
                if not isinstance(spec, dict):
                    spec = {}
                item = summary(database, receipt_key(record), record["adapter"], spec,
                               {"status": "failed" if record["retry_status"] == "failed" else "incomplete"}, receipt=True)
                rows.append(dict(item, **dict.fromkeys(METRIC_FIELDS), evaluation=evaluation(dict(record))))
            info = dict(schema_version=db.execute("PRAGMA user_version").fetchone()[0], candidate_count=candidate_count,
                        incomplete_count=len(rows) - candidate_count + unreadable, unreadable_count=unreadable)
        return dict(info, rows=rows, file_signature=version, index_version=INDEX_VERSION)

    def snapshot(self):
        with self.lock:
            root = self.config.data_dir
            try:
                paths = sorted(path for path in root.iterdir() if path.suffix.lower() in DATABASE_SUFFIXES)
                root_status = "available"
            except FileNotFoundError:
                paths, root_status = [], "missing"
            except OSError:
                paths, root_status = [], "unavailable"
            databases, current = [], {}
            for path in paths:
                database = digest(path.name)
                record = {"id": database, "name": path.name}
                try:
                    version = signature(path)
                    data = self.cached(path, version)
                    if data is None:
                        data = self.index_database(path, version, database)
                        self.save(path, data)
                    current[path] = data
                    record.update(status="available", **{key: data[key] for key in
                                  ("schema_version", "candidate_count", "incomplete_count", "unreadable_count")})
                except (OSError, ValueError, RuntimeError, sqlite3.Error) as error:
                    record.update(status="unavailable", reason=str(error) if isinstance(error, Unavailable)
                                  else "database missing, linked, unreadable or busy")
                databases.append(record)
            self.index = current
            return root_status, databases, current

    @staticmethod
    def generation(index):
        return digest([[path.name, data["file_signature"], data["candidate_count"],
                        data["incomplete_count"]] for path, data in index.items()])

    def databases(self):
        state, databases, _ = self.snapshot()
        return {"data_root_status": state, "databases": databases}

    def query(self, parameters):
        options = dict(parameters)
        if options.keys() - FILTERS:
            raise ValueError("unknown certificate filter")
        limit = natural(options.pop("limit", 50), "limit", 1, 200)
        cursor = options.pop("cursor", None)
        offset = options.pop("offset", None)
        if cursor is not None and offset is not None:
            raise ValueError("choose cursor or offset")
        order = options.pop("sort", "id")
        if order.lstrip("-") not in SORTS or order.startswith("--"):
            raise ValueError("unknown certificate sort")
        filters = {}
        for key in ("target_constant", "theorem_family", "open_problem", "status"):
            if key in options:
                filters[key] = text_filter(options.pop(key))
        if filters.get("status") not in {None, "certified", "incomplete", "obstructed", "failed"}:
            raise ValueError("unknown certificate status")
        if "replay_verified" in options:
            filters["replay_verified"] = boolean(options.pop("replay_verified"))
        if "min_margin" in options:
            filters["min_margin"] = str(exact(options.pop("min_margin")))
        if "max_denom" in options:
            denominator = options.pop("max_denom")
            if not re.fullmatch(r"[0-9]{1,256}", str(denominator)) or int(denominator) < 1:
                raise ValueError("max_denom must be a positive integer")
            filters["max_denom"] = int(denominator)
        if len(options) > 1:
            raise ValueError("provide one normality order filter")
        if options:
            filters["normality_order"] = natural(next(iter(options.values())), "normality order", 0, 2**31 - 1)
        state, databases, index = self.snapshot()
        generation = digest([self.generation(index), filters, order])
        if cursor is not None:
            match = re.fullmatch(r"([0-9a-f]{64})\.([0-9]{1,16})", cursor)
            if not match:
                raise ValueError("malformed certificate cursor")
            if match[1] != generation:
                raise Conflict("catalogue or query changed, restart pagination")
            offset = match[2]
        start = natural(0 if offset is None else offset, "offset", 0, 10**15)
        matches = [row for data in index.values() for row in data["rows"] if self.matches(row, filters)]
        matches.sort(key=lambda row: row["id"])
        if order in SORTS - {"id"} or order.startswith("-"):
            metric = "denominator" if order.lstrip("-") == "denom" else order.lstrip("-")
            known = [row for row in matches if row.get(metric) is not None]
            missing = [row for row in matches if row.get(metric) is None]
            known.sort(key=lambda row: row[metric] if metric == "id" else exact_bound(row[metric]),
                       reverse=order.startswith("-"))
            matches = known + missing
        end = start + limit
        return dict(certificates=matches[start:end], total=len(matches), offset=start,
                    next_cursor=f"{generation}.{end}" if end < len(matches) else None,
                    data_root_status=state, unavailable_databases=[db["id"] for db in databases if db["status"] != "available"])

    def matches(self, row, filters):
        if "target_constant" in filters:
            target = self.constant_id(filters["target_constant"])
            if all(self.constant_id(value) != target for value in row["target_constants"]):
                return False
        if "theorem_family" in filters and filters["theorem_family"] not in {
            key.casefold() for key in (*row["theorem_ids"], row["adapter"])
        }:
            return False
        if "open_problem" in filters and filters["open_problem"] not in {key.casefold() for key in row["open_problem_ids"]}:
            return False
        for key in ("status", "replay_verified"):
            if key in filters and row[key] != filters[key]:
                return False
        if "min_margin" in filters and (row["margin"] is None or exact_bound(row["margin"]) < exact_bound(filters["min_margin"])):
            return False
        if "max_denom" in filters and (row["denominator"] is None or exact_bound(row["denominator"]) > filters["max_denom"]):
            return False
        return ("normality_order" not in filters or row["normality_order"] is not None
                and row["normality_order"] >= filters["normality_order"])

    def links(self, row):
        constants = {self.constant_id(name) for name in row["target_constants"]}
        return {
            "constants": [{"id": key, "label": self.constants[key]["name"],
                           "href": "docs/benchmarks/classical-constants.toml"}
                          for key in sorted(constants & self.constants.keys())],
            "theorems": [{"id": key, "href": f"docs/results.md#{key.lower()}"}
                         for key in row["theorem_ids"] if re.fullmatch(r"(?:GF|BA|CC)-[0-9]+", key)],
            "open_problems": [{"id": key, "href": "docs/benchmarks/open-problems.toml"
                              if key in self.problem_registry else "docs/registry/OP.toml"}
                             for key in row["open_problem_ids"] if re.fullmatch(r"OP-[0-9]+", key)],
        }

    def lookup(self, identity):
        if not isinstance(identity, str) or not IDENTITY.fullmatch(identity):
            raise ValueError("invalid certificate identifier")
        _, _, index = self.snapshot()
        matches = []
        for path, indexed in index.items():
            for row in indexed["rows"]:
                if row["id"] == identity:
                    return path, indexed["file_signature"], row
                if row["certificate_id"] == identity:
                    matches.append((path, indexed["file_signature"], row))
        if len(matches) > 1:
            raise Conflict("certificate occurs in several databases, use its catalogue ID")
        if not matches:
            raise KeyError("unknown certificate")
        return matches[0]

    def record(self, identity):
        path, version, row = self.lookup(identity)
        with read_source(path, version) as db:
            if row["certificate_id"] is not None:
                source = db.execute("SELECT * FROM main.candidates WHERE id=?", (row["certificate_id"],)).fetchone()
                if source is None:
                    raise Unavailable("certificate disappeared during read")
                cert = certificate_row(source)
                origins = []
                if {"candidate", "original_id", "original_source"} <= table_columns(db, "ingested_candidates"):
                    for record in db.execute("SELECT * FROM main.ingested_candidates WHERE candidate=? ORDER BY original_id",
                                             (row["certificate_id"],)):
                        origin = dict(record)
                        origin["original_source"] = json_cell(origin["original_source"])
                        origins.append(origin)
                return row, cert, origins
            receipt = row["evaluation"]
            source = db.execute("""
                SELECT input_json FROM main.incomplete_evaluations
                WHERE job_id=? AND work_unit_index=? AND coalesce(sub_rank,'')=?
                """, (receipt["job_id"], receipt["work_unit_index"], receipt["sub_rank"] or "")).fetchone()
            if source is None:
                raise Unavailable("evaluation receipt disappeared during read")
            return row, {"input": json_cell(source["input_json"]), "result": {}}, []

    def export(self, identity):
        row, certificate, _ = self.record(identity)
        if not row["replay_available"]:
            raise Conflict("this row has no certificate in the supported replay schema")
        return certificate

    def card(self, identity):
        row, certificate, origins = self.record(identity)
        spec, result = certificate["input"], certificate["result"]
        links = self.links(row)
        return dict(
            row, formula=formula(spec, result, row, links), parameters=spec,
            exact_bounds={key: row[key] for key in METRIC_FIELDS}, result=result,
            verified_hypotheses=array(result.get("verified_hypotheses")),
            missing_hypotheses=result.get("missing_hypotheses"),
            incomplete_evaluation_reasons=names(row.get("evaluation", {}).get("reason"), result.get("incomplete_reason"),
                                                result.get("failure_reason"), *array(result.get("incomplete_evaluation_reasons"))),
            links=links, source_revision=certificate.get("source_revision"), ingestion_origins=origins,
            replay={"status": "recorded_verified" if row["replay_verified"] else "unverified",
                    "command": REPLAY_COMMAND if row["replay_available"] else None},
        )

    def frontiers(self, parameters):
        if parameters.keys() - {"objective", "limit"}:
            raise ValueError("unknown frontier filter")
        objective = parameters.get("objective")
        if objective is not None and objective not in OBJECTIVES:
            raise ValueError("unknown proof-accessibility objective")
        limit = natural(parameters.get("limit", 50), "limit", 1, 200)
        with self.lock:
            _, databases, index = self.snapshot()
            generation = self.generation(index)
            if self.frontier_cache is None or self.frontier_cache[0] != generation:
                frontier = ProofFrontier()
                for path, indexed in index.items():
                    with read_source(path, indexed["file_signature"]) as db:
                        for record in db.execute("SELECT id, adapter, certificate FROM main.candidates"):
                            try:
                                cert = certificate_row(record)
                                adapter, spec, result = cert["adapter"], cert["input"], cert["result"]
                                if normalized_status(result.get("status"), result) == "failed":
                                    continue
                                identity = digest([digest(path.name), "certificate", cert["id"]])
                                checker = (cert.get("source_revision") or {}).get("checker_sha256") or identity
                                model = {key: spec[key] for key in ("kind", "source", "family", "mode", "model")
                                         if key in spec}
                                for profile in result.get("proof_accessibility") or profiles(adapter, spec, result):
                                    if profile["objective"] in OBJECTIVES:
                                        key = encode([adapter, checker, model, profile["scope"]])
                                        frontier.add(identity, adapter, dict(profile, comparison_group=digest(key),
                                                                            checker_sha256=checker, model=model), key)
                            except BAD_ROW:
                                continue
                self.frontier_cache = generation, frontier
            bounded = self.frontier_cache[1].report(limit)
        if objective is not None:
            bounded["proof_accessibility_frontier"] = [row for row in bounded["proof_accessibility_frontier"]
                                                       if row["objective"] == objective]
            counts = bounded["proof_accessibility_frontier_counts"]
            bounded["proof_accessibility_frontier_counts"] = {objective: counts[objective]}
        return dict(bounded, unavailable_databases=[db["id"] for db in databases if db["status"] != "available"])

    def problems(self):
        state, databases, index = self.snapshot()
        groups = {name: defaultdict(Counter) for name in ("target_constant", "theorem_family", "open_problem")}
        for data in index.values():
            for row in data["rows"]:
                fields = {
                    "target_constant": {self.constant_id(key) for key in row["target_constants"]},
                    "theorem_family": set(row["theorem_ids"]) | {row["adapter"]},
                    "open_problem": set(row["open_problem_ids"]),
                }
                for field, values in fields.items():
                    for value in values:
                        groups[field][value][row["status"]] += 1
        groups["open_problem"].update({key: groups["open_problem"].get(key, Counter())
                                       for key in self.problem_registry})
        return dict(
            {field: [{"id": value, "counts": dict(counts)} for value, counts in sorted(items.items())]
             for field, items in groups.items()},
            open_problem_registry=list(self.problem_registry.values()), data_root_status=state,
            unavailable_databases=[item["id"] for item in databases if item["status"] != "available"],
        )

    def jobs(self, parameters):
        if parameters.keys() - {"limit"}:
            raise ValueError("unknown jobs filter")
        limit = natural(parameters.get("limit", 50), "limit", 1, 200)
        state, databases, index = self.snapshot()
        jobs = []
        for path, indexed in index.items():
            evaluations = defaultdict(list)
            for row in indexed["rows"]:
                if "evaluation" in row:
                    evaluations[row["evaluation"]["job_id"]].append(dict(row["evaluation"], card_id=row["id"]))
            with read_source(path, indexed["file_signature"]) as db:
                runtime = {row["job"]: dict(row) for row in optional_rows(db, "job_runtime", {"job", "status"})}
                positions = {tuple(receipt_key(row)) for row in optional_rows(
                    db, "incomplete_evaluations", {"job_id", "work_unit_index", "sub_rank"})}
                legacy = defaultdict(list)
                for row in optional_rows(db, "deferred_evaluations", {"job", "work_unit", "rank", "outcome"}):
                    if (row["job"], row["work_unit"], row["rank"]) not in positions:
                        legacy[row["job"]].append(dict(work_unit_index=row["work_unit"], sub_rank=row["rank"],
                                                      reason=row["outcome"]))
                for raw in optional_rows(db, "jobs", {"id", "status"}):
                    row = dict(raw)
                    job = row["id"]
                    execution = runtime.get(job, {})
                    stats = json_cell(row.get("stats"), default={})
                    incomplete_stats = {key.removeprefix(UNEVALUATED).strip(): count for key, count in stats.items()
                                        if key.startswith(UNEVALUATED) and count} if isinstance(stats, dict) else {}
                    receipts = sorted(evaluations[job], key=lambda entry: (entry["work_unit_index"], entry["sub_rank"] or ""))
                    historical = sorted(legacy[job], key=lambda entry: (entry["work_unit_index"], entry["sub_rank"] or ""))
                    enumerated = (row.get("total") is not None and row.get("cursor") == row["total"]
                                  and execution.get("sub_offset") in (None, 0, "0"))
                    status = execution.get("status", row["status"])
                    if enumerated and (receipts or historical or incomplete_stats) and status in {"complete", "completed"}:
                        status = "domain_enumerated_unevaluated"
                    jobs.append(dict(
                        id=job, database=digest(path.name), status=status,
                        cursor=row.get("cursor"), total=row.get("total"), domain_enumerated=enumerated,
                        evaluation_completed=enumerated and status in {"complete", "completed"},
                        source_revision=json_cell(row.get("source")), stop_reason=execution.get("stop_reason"),
                        detail=json_cell(execution.get("detail", row.get("detail"))), incomplete_evaluation_counts=incomplete_stats,
                        incomplete_evaluation_count=len(receipts), incomplete_evaluations=receipts[:limit],
                        legacy_deferred_evaluation_count=len(historical), legacy_deferred_evaluations=historical[:limit],
                    ))
        return dict(jobs=sorted(jobs, key=lambda row: (row["database"], row["id"])), data_root_status=state,
                    unavailable_databases=[item["id"] for item in databases if item["status"] != "available"])


def formula(spec, result, row, links):
    recorded = result.get("formula", result.get("exact_formula"))
    if isinstance(recorded, str):
        return {"text": recorded, "source": "certificate"}
    if isinstance(spec, dict):
        nodes = spec.get("nodes")
        coefficients = spec.get("coefficients", spec.get("weights"))
        functions = {"rational-log": "log(1 + x)", "log-identity": "log(1 + x)",
                     "gaussian-arctangent": "arctan(x)"}
        function = functions.get(row["adapter"])
        if function and isinstance(nodes, list) and isinstance(coefficients, list):
            terms = " + ".join(f"({coefficient}) * {function.replace('x', '(' + str(node) + ')')}"
                               for node, coefficient in zip(nodes, coefficients))
            return {"text": terms, "source": "certificate inputs"}
    for constant in links["constants"]:
        if constant["id"] in row["target_constants"]:
            return {"text": constant["label"], "source": "target label"}
    return {"text": None, "source": "see exact parameters, result and theorem references"}


def markdown(card):
    def block(value):
        if isinstance(value, str):
            contents = value.splitlines()
        else:
            contents = json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False).splitlines()
        return "\n".join("    " + line for line in contents)

    references = [f"- [{item['id']}]({item['href']})" for group in card["links"].values() for item in group]
    sections = {
        "Status": {key: card[key] for key in ("adapter", "status", "engine_status", "evidence")},
        "Formula": card["formula"],
        "Exact parameters": card["parameters"],
        "Exact bounds": card["exact_bounds"],
        "Verified hypotheses": card["verified_hypotheses"],
        "Missing hypotheses": card["missing_hypotheses"],
        "Incomplete evaluation reasons": card["incomplete_evaluation_reasons"],
        "Replay": card["replay"],
        "Source revision": card["source_revision"],
    }
    text = f"# Certificate {card['id']}\n"
    for title, value in sections.items():
        text += f"\n## {title}\n\n{block(value)}\n"
    if references:
        text += "\n## References\n\n" + "\n".join(references) + "\n"
    return text
