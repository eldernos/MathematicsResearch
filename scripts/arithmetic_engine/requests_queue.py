"""Validate and atomically queue bounded requests in operational state."""

import os
import re
from tempfile import NamedTemporaryFile

from .config import plain_file, state_subdirectory
from .verifier import decode, digest, encode

MAX_CANDIDATES = 256
MAX_WALL_SECONDS = 300
MAX_REQUEST_BYTES = 65_536
ALLOWED_ADAPTERS = frozenset({
    "rational-log", "gaussian-arctangent", "quadratic-l-value", "quadratic-digit-law",
    "mixed-degree-word-law", "phi-undilated-order", "euler-poly-operator", "legendre-window",
})


def validate(request):
    fields = {"adapter", "inputs", "max_candidates", "max_wall_seconds"}
    if not isinstance(request, dict) or request.keys() != fields:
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
    return request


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
        request = validate(request)
        identity = digest(request)
        record = {"id": identity, "status": "queued", "request": request}
        directory.mkdir(mode=0o700, parents=True, exist_ok=True)
        destination = directory / f"{identity}.json"
        with NamedTemporaryFile(dir=directory, prefix=".request-", delete=False) as temporary:
            pending = directory / os.path.basename(temporary.name)
            try:
                temporary.write(encode(record).encode("utf-8"))
                temporary.close()
                os.link(pending, destination)
                duplicate = False
            except FileExistsError:
                plain_file(destination)
                if self.read(destination) != record:
                    raise ValueError("existing request receipt differs from the submitted request")
                duplicate = True
            finally:
                pending.unlink()
        return dict(record, duplicate=duplicate)

    @staticmethod
    def read(path):
        plain_file(path)
        with path.open("rb") as handle:
            body = handle.read(MAX_REQUEST_BYTES + 4097)
        if len(body) > MAX_REQUEST_BYTES + 4096:
            raise ValueError("request receipt exceeds its storage bound")
        return decode(body)

    def list(self):
        directory = self.directory()
        return {"requests": [self.read(path) for path in sorted(directory.glob("*.json"))
                             if re.fullmatch(r"[0-9a-f]{64}\.json", path.name)]}
