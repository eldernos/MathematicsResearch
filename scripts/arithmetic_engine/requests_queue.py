"""Validate and atomically queue bounded requests in operational state."""

from contextlib import contextmanager
from itertools import islice
import json
import os
import re
from tempfile import NamedTemporaryFile

from representation_synthesis import fields

from .catalogue import natural
from .config import plain_file, state_subdirectory
from .phase46_occurrence import COMMON, INPUT_FIELDS as OCCURRENCE_INPUT_FIELDS
from .verifier import decode, digest, encode

MAX_CANDIDATES = 256
MAX_WALL_SECONDS = 300
MAX_REQUEST_BYTES = 65_536
MAX_RECEIPT_BYTES = MAX_REQUEST_BYTES + 4096
MAX_QUEUE_REQUESTS = 512
MAX_QUEUE_BYTES = 4 * 1024 * 1024
MAX_PAGE_SIZE = 50
RECEIPT_NAME = re.compile(r"[0-9a-f]{64}\.json")
INPUT_FIELDS = {
    "rational-log": ("target nodes coefficients slopes moment exact_order b N shift max_cutoff window_cap zero_bands",
                     "target nodes coefficients slopes"),
    "gaussian-arctangent": ("target nodes coefficients cutoff", "target nodes coefficients"),
    "quadratic-l-value": ("target form cutoff prime_bound", "target"),
    "quadratic-digit-law": ("b series widths stride offset requested_order discrepancy", "series"),
    "mixed-degree-word-law": ("base d width streams finite_head stride offset", "base d width streams"),
    "phi-undilated-order": ("d max_k max_half_period", "d"),
    "euler-poly-operator": ("base d kind polynomial width target_order", "d kind"),
    "legendre-window": ("target n base", "target n"),
    "order-extension-synthesis": (
        "base order lower equalities inequalities frequencies rational period compare_radices affine power_transfer",
        "base order"),
    "polynomial-phase-order": ("base degree minimal isolator max_order", "base degree minimal isolator max_order"),
    "arithmetic-balance-certificate": (
        "kind value base digit length groups modulus numerator offset n prime packets complement_packets windows eta states",
        "kind"),
    "finite-family-sieve": ("source cutoff axis split families argument order packet carry lanes", "source cutoff axis families"),
    "log-system-exclusion": ("target nodes slopes moment zero_bands dual", "target nodes slopes moment zero_bands dual"),
    "divisibility-chain-reflection": (
        "base a1 multipliers tail_multiplier width levels N reflection_level decimal_places", "base a1"),
    "gould-discrepancy": ("base d degree", "base d"),
    "kempner-multiradix-order": ("base clock prime exponent cofactor radix_powers", "base clock prime"),
    "theta-prime-power-core": ("d max_k max_half_period", "d"),
    "taylor-transition-recurrence": ("start stop order", ""),
    "phase45-polynomial-order": ("base coefficients irrational max_order", "base coefficients"),
    "phase45-lambert-chain": ("base chain tail_multiplier width starts", "base chain"),
    "phase45-arithmetic-balance": (
        "kind length width moment lookahead base core components", ""),
    "phase45-stoneham": ("b c B level width start starts", "b c B"),
    "phase45-factorial": ("start terms count schedule", "terms"),
    "phase45-log-nullspace": (
        "nodes target moment slopes zero_bands free_values min_active height visits cutoff", "nodes target"),
    **{adapter: (allowed + " " + COMMON, required)
       for adapter, (allowed, required) in OCCURRENCE_INPUT_FIELDS.items()},
}
ALLOWED_ADAPTERS = frozenset(INPUT_FIELDS)


class QueueFull(ValueError):
    """The owner must free queue capacity before a new request can be stored."""


def request_schema():
    return {"adapters": {adapter: {"allowed": allowed.split(), "required": required.split()}
                         for adapter, (allowed, required) in sorted(INPUT_FIELDS.items())},
            "max_candidates": MAX_CANDIDATES, "max_wall_seconds": MAX_WALL_SECONDS,
            "max_request_bytes": MAX_REQUEST_BYTES, "max_queue_requests": MAX_QUEUE_REQUESTS,
            "max_queue_bytes": MAX_QUEUE_BYTES, "max_page_size": MAX_PAGE_SIZE}


def validate(request):
    keys = {"adapter", "inputs", "max_candidates", "max_wall_seconds"}
    if not isinstance(request, dict) or request.keys() != keys:
        raise ValueError("request requires adapter, inputs, max_candidates and max_wall_seconds")
    adapter = request["adapter"]
    if not isinstance(adapter, str) or adapter not in ALLOWED_ADAPTERS:
        raise ValueError("request adapter is outside the allowlist")
    for key, limit in (("max_candidates", MAX_CANDIDATES), ("max_wall_seconds", MAX_WALL_SECONDS)):
        value = request[key]
        if type(value) is not int or not 1 <= value <= limit:
            raise ValueError(f"{key} must be an integer between 1 and {limit}")
    inputs = request["inputs"]
    if (not isinstance(inputs, list) or not 1 <= len(inputs) <= request["max_candidates"]
            or not all(isinstance(item, dict) for item in inputs)):
        raise ValueError("inputs must contain between 1 and max_candidates exact input objects")
    allowed, required = INPUT_FIELDS[adapter]
    for item in inputs:
        fields(item, allowed, required=required, label=f"{adapter} input")
    return request


@contextmanager
def locked_queue(path):
    # An OS lock serializes the capacity check and publication across CLI and server processes.
    try:
        plain_file(path)
    except FileNotFoundError:
        pass
    with path.open("a+b") as lock:
        lock.seek(0)
        if os.name == "nt":
            import msvcrt

            msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl

            fcntl.flock(lock, fcntl.LOCK_EX)
        yield


def receipt_paths(directory):
    try:
        with os.scandir(directory) as entries:
            paths = islice((directory / entry.name for entry in entries if RECEIPT_NAME.fullmatch(entry.name)),
                           MAX_QUEUE_REQUESTS + 1)
            return sorted(paths)
    except FileNotFoundError:
        return []


class RequestQueue:
    def __init__(self, config):
        self.config = config

    def directory(self):
        if not self.config.allow_requests:
            raise PermissionError("request queue requires explicit permission")
        return state_subdirectory(self.config, "research-requests-v1")

    def submit(self, body):
        directory = self.directory()
        if len(body) > MAX_REQUEST_BYTES:
            raise ValueError("request body exceeds 65536 bytes")
        try:
            request = decode(body.decode("utf-8-sig"))
        except (ValueError, RecursionError) as error:
            raise ValueError("request body must contain exact UTF-8 JSON") from error
        try:
            request = validate(request)
            identity = digest(request)
        except RecursionError as error:
            raise ValueError("request body must contain exact UTF-8 JSON") from error
        record = {"id": identity, "status": "queued", "request": request}
        # The digest uses canonical JSON. Store Unicode directly to keep the receipt close to the input size.
        try:
            stored = json.dumps(record, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        except UnicodeEncodeError:
            stored = encode(record).encode("utf-8")
        if len(stored) > MAX_RECEIPT_BYTES:
            raise ValueError("request receipt exceeds its storage bound")
        directory.mkdir(mode=0o700, parents=True, exist_ok=True)
        destination = directory / f"{identity}.json"
        with locked_queue(directory.with_suffix(".lock")):
            try:
                previous = self.read(destination)
            except FileNotFoundError:
                previous = None
            except (ValueError, TypeError, RecursionError) as error:
                raise ValueError("existing request receipt is unreadable and needs operator attention") from error
            if previous is not None:
                if previous != record:
                    raise ValueError("existing request receipt differs from the submitted request")
                return dict(record, duplicate=True)
            paths = receipt_paths(directory)
            if len(paths) >= MAX_QUEUE_REQUESTS:
                raise QueueFull("request queue has reached its receipt count limit")
            # Count all receipt slots, including any damaged files the owner needs to inspect.
            if sum(path.lstat().st_size for path in paths) + len(stored) > MAX_QUEUE_BYTES:
                raise QueueFull("request queue has reached its total byte limit")
            temporary = NamedTemporaryFile(dir=directory, prefix=".request-", delete=False)
            pending = directory / os.path.basename(temporary.name)
            try:
                with temporary:
                    temporary.write(stored)
                    temporary.flush()
                    os.fsync(temporary.fileno())
                os.link(pending, destination)
            finally:
                pending.unlink()
        return dict(record, duplicate=False)

    @staticmethod
    def read(path):
        plain_file(path)
        with path.open("rb") as handle:
            body = handle.read(MAX_RECEIPT_BYTES + 1)
        if len(body) > MAX_RECEIPT_BYTES:
            raise ValueError("request receipt exceeds its storage bound")
        record = decode(body)
        if (not isinstance(record, dict) or record.keys() != {"id", "status", "request"}
                or record["status"] != "queued" or record["id"] != path.stem
                or not isinstance(record["request"], dict) or digest(record["request"]) != path.stem):
            raise ValueError("invalid request receipt")
        return record

    def list(self, options=None):
        directory = self.directory()
        options = {} if options is None else options
        if options.keys() - {"limit", "offset"}:
            raise ValueError("unknown request list parameter")
        limit = natural(options.get("limit", 25), "limit", 1, MAX_PAGE_SIZE)
        offset = natural(options.get("offset", 0), "offset", 0, MAX_QUEUE_REQUESTS)
        paths = receipt_paths(directory)
        if len(paths) > MAX_QUEUE_REQUESTS:
            raise QueueFull("request queue exceeds the receipt count limit and needs operator attention")
        records, unreadable = [], []
        for path in paths[offset:offset + limit]:
            try:
                records.append(self.read(path))
            except (OSError, ValueError, TypeError, RecursionError):
                unreadable.append(path.stem)
        return {"requests": records, "unreadable_receipt_ids": unreadable, "total": len(paths),
                "offset": offset, "limit": limit,
                "next_offset": offset + limit if offset + limit < len(paths) else None}
