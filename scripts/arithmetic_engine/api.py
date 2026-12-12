"""Versioned read-only research API and its CLI transport."""

import argparse
from contextlib import closing
from http.client import HTTPConnection, HTTPSConnection, HTTPException
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
import socket
import sqlite3
from threading import BoundedSemaphore
from urllib.parse import parse_qsl, urlencode, urlsplit

from .catalogue import (Catalogue, Conflict, IDENTITY_PREFIX, InvalidProblem, RESEARCH_FILTERS,
                        UnknownCertificate, Unavailable, markdown)
from .config import Config, api_address, bind_address, inside
from .requests_queue import MAX_REQUEST_BYTES, QueueFull, RequestQueue, request_schema

MAX_CLIENT_RESPONSE_BYTES = 32 * 1024 * 1024
MAX_API_THREADS = 16


class APIError(ValueError):
    def __init__(self, status, message):
        super().__init__(message)
        self.status = status


def no_parameters(options):
    if options:
        raise ValueError("this endpoint accepts no query parameters")


class ResearchAPI:
    def __init__(self, config):
        self.catalogue = Catalogue(config)
        self.requests = RequestQueue(config)
        self.config = config
        self.slots = BoundedSemaphore(MAX_API_THREADS)

    def handle(self, method, path, options, body=None):
        if path == "/api/v1/requests":
            if not self.config.allow_requests:
                raise APIError(403, "request queue requires explicit permission")
            try:
                if method == "GET":
                    return 200, self.requests.list(options)
                if method == "POST":
                    no_parameters(options)
                    result = self.requests.submit(body)
                    return (200 if result["duplicate"] else 201), result
            except QueueFull as error:
                raise APIError(507, str(error)) from error
            except ValueError as error:
                raise APIError(400, str(error)) from error
        if method != "GET":
            raise APIError(405, "method not allowed")
        if path == "/api/v1/health":
            no_parameters(options)
            return 200, {"status": "ok", "api_version": 1, "source_read_only": True,
                         "requests_enabled": self.config.allow_requests}
        if path == "/api/v1/requests/schema":
            no_parameters(options)
            return 200, request_schema()
        if path == "/api/v1/databases":
            no_parameters(options)
            return 200, self.catalogue.databases()
        if path == "/api/v1/certificates":
            return 200, self.catalogue.query(options)
        if path == "/api/v1/frontiers":
            return 200, self.catalogue.frontiers(options)
        if path == "/api/v1/problems":
            no_parameters(options)
            return 200, self.catalogue.problems()
        if path == "/api/v1/jobs":
            return 200, self.catalogue.jobs(options)
        card = re.fullmatch(rf"/api/v1/certificates/({IDENTITY_PREFIX.pattern})(/export)?", path)
        if card:
            no_parameters(options)
            if card[2]:
                return 200, self.catalogue.export(card[1])
            return 200, self.catalogue.card(card[1])
        raise APIError(404, "unknown API endpoint")


def request_target(raw):
    if len(raw) > 8192 or not raw.startswith("/") or raw.startswith("//") or "#" in raw or "\\" in raw:
        raise ValueError("invalid request target")
    target = urlsplit(raw)
    if "%" in target.path or any(part in {".", ".."} for part in target.path.split("/")):
        raise ValueError("invalid API path")
    if re.search(r"%(?![0-9a-fA-F]{2})", target.query):
        raise ValueError("invalid query encoding")
    items = parse_qsl(target.query, keep_blank_values=True, strict_parsing=True, errors="strict", max_num_fields=24)
    options = dict(items)
    if len(items) != len(options):
        raise ValueError("repeated query parameter")
    return target.path, options


def check_host(handler, host):
    authorities = handler.headers.get_all("Host", [])
    raw = authorities[0] if len(authorities) == 1 else ""
    try:
        authority = api_address("http://" + raw)
    except ValueError:
        raise APIError(400, "invalid Host header") from None
    hosts = {str(host)}
    if host.is_unspecified:
        hosts.add(handler.connection.getsockname()[0])
    if host.is_loopback:
        hosts.add("localhost")
    if authority.hostname not in hosts or authority.port not in {None, handler.server.server_port}:
        raise APIError(400, "invalid Host header")


def post_body(handler):
    # A browser cannot make a cross-origin JSON write without a successful preflight.
    if handler.headers.get("Origin") is not None or handler.headers.get("Sec-Fetch-Site") == "cross-site":
        raise APIError(403, "request submission requires a local API client")
    if handler.headers.get("Transfer-Encoding") is not None:
        raise APIError(400, "chunked request bodies are unsupported")
    if handler.headers.get_content_type() != "application/json":
        raise APIError(415, "request body must use application/json")
    lengths = handler.headers.get_all("Content-Length", [])
    if len(lengths) != 1 or not re.fullmatch(r"[0-9]{1,10}", lengths[0]):
        raise APIError(400, "request body requires a valid Content-Length")
    length = int(lengths[0])
    if length > MAX_REQUEST_BYTES:
        raise APIError(413, "request body exceeds 65536 bytes")
    # The dashboard shares this route and can use a handler without a default timeout.
    handler.connection.settimeout(10)
    body = handler.rfile.read(length)
    if len(body) != length:
        raise APIError(400, "incomplete request body")
    return body


def respond(handler, status, payload):
    data = json.dumps(payload, ensure_ascii=True, allow_nan=False, default=str).encode("utf-8")
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Content-Length", str(len(data)))
    handler.send_header("Cache-Control", "no-store")
    handler.send_header("X-Content-Type-Options", "nosniff")
    handler.send_header("Content-Security-Policy", "default-src 'none'; frame-ancestors 'none'")
    handler.end_headers()
    handler.wfile.write(data)


def handle_http(handler, api, host):
    try:
        if not api.slots.acquire(blocking=False):
            respond(handler, 503, {"error": "research API is at capacity"})
            return
        try:
            check_host(handler, host)
            path, options = request_target(handler.path)
            body = None
            if path == "/api/v1/requests" and handler.command == "POST" and api.config.allow_requests:
                body = post_body(handler)
            status, payload = api.handle(handler.command, path, options, body)
            respond(handler, status, payload)
        except APIError as error:
            respond(handler, error.status, {"error": str(error)})
        except Conflict as error:
            respond(handler, 409, {"error": str(error)})
        except UnknownCertificate:
            respond(handler, 404, {"error": "unknown certificate"})
        except InvalidProblem as error:
            respond(handler, 400, {"error": str(error)})
        except PermissionError:
            respond(handler, 403, {"error": "operational state access denied"})
        except TimeoutError:
            respond(handler, 408, {"error": "request timed out"})
        except (Unavailable, OSError, sqlite3.Error):
            respond(handler, 503, {"error": "database or operational state temporarily unavailable"})
        except KeyError:
            respond(handler, 500, {"error": "unexpected catalogue state"})
        except (ValueError, TypeError, RecursionError):
            respond(handler, 400, {"error": "invalid request parameters or body"})
        finally:
            api.slots.release()
    except (BrokenPipeError, ConnectionResetError, TimeoutError):
        pass


def create_server(config, host="127.0.0.1", port=8764, *, allow_non_loopback=False):
    if not 0 <= port <= 65535:
        raise ValueError("port must be between 0 and 65535")
    address = bind_address(host, allow_non_loopback=allow_non_loopback)
    if config.allow_requests and not address.is_loopback:
        raise ValueError("request queues require a loopback listener")
    api = ResearchAPI(config)

    class Handler(BaseHTTPRequestHandler):
        timeout = 10

        def do_GET(self):
            handle_http(self, api, address)

        do_POST = do_GET

        def log_message(self, *args):
            pass

    class Server(ThreadingHTTPServer):
        address_family = socket.AF_INET6 if address.version == 6 else socket.AF_INET
        slots = BoundedSemaphore(MAX_API_THREADS)

        def process_request(self, request, client_address):
            if not self.slots.acquire(blocking=False):
                self.shutdown_request(request)
                return
            try:
                super().process_request(request, client_address)
            except BaseException:
                self.slots.release()
                raise

        def process_request_thread(self, request, client_address):
            try:
                super().process_request_thread(request, client_address)
            finally:
                self.slots.release()

    return Server((str(address), port), Handler)


def request_api(config, method, path, options, body):
    address = api_address(config.api_url)
    transport = HTTPSConnection if address.scheme == "https" else HTTPConnection
    headers = {"Content-Type": "application/json"} if body is not None else {}
    target = path + ("?" + urlencode(options) if options else "")
    try:
        with closing(transport(address.hostname, address.port, timeout=60)) as conn:
            conn.request(method, target, body=body, headers=headers)
            with conn.getresponse() as result:
                body = result.read(MAX_CLIENT_RESPONSE_BYTES + 1)
                if len(body) > MAX_CLIENT_RESPONSE_BYTES:
                    raise ValueError("API response exceeds 32 MiB, narrow the query")
                data = json.loads(body)
                if result.status >= 300:
                    raise APIError(result.status, f"HTTP {result.status}: {data.get('error', result.reason)}")
                return data
    except HTTPException as error:
        raise ValueError(f"API connection failed: {error}") from error


CLI_ROUTES = {
    "catalog": "/api/v1/databases", "query": "/api/v1/certificates", "card": "/api/v1/certificates/{id}",
    "export": "/api/v1/certificates/{id}/export", "jobs": "/api/v1/jobs", "problems": "/api/v1/problems",
    "frontiers": "/api/v1/frontiers", "request-submit": "/api/v1/requests", "request-list": "/api/v1/requests",
}


def add_shared_options(actions, query, export, jobs):
    shared = {"query": query, "export": export, "jobs": jobs}
    for name in (*CLI_ROUTES, "api-serve"):
        if name not in shared:
            shared[name] = actions.add_parser(name)
        command = shared[name]
        command.add_argument("--config-file", type=Path)
        command.add_argument("--data-dir", type=Path)
        command.add_argument("--state-dir", type=Path)
        command.add_argument("--api-url")
        command.add_argument("--local", action="store_true", help="query local files even when an API is configured")
        command.add_argument("--allow-requests", action=argparse.BooleanOptionalAction, default=None)
    for key in ("target_constant", "theorem_family", "open_problem", "status", "replay_verified",
                "min_margin", "max_denom", "offset", "cursor", "sort"):
        query.add_argument("--" + key.replace("_", "-"))
    query.add_argument("--normality-order", "--min-normality-order")
    shared["card"].add_argument("identity")
    shared["card"].add_argument("--format", choices=("json", "markdown"), default="json")
    export.add_argument("--output", "-o", type=Path, dest="catalogue_output")
    research_help = {
        "conclusion_scope": "select the scope of the mathematical conclusion (finite, conditional, paper)",
        "coverage_scope": "select the scope of recorded coverage (finite, conditional, paper)",
        "min_coverage": "exact minimum computed finite coverage, or recorded coverage in an explicit coverage scope",
    }
    for command in (query, shared["frontiers"]):
        for key in RESEARCH_FILTERS:
            command.add_argument("--" + key.replace("_", "-"), help=research_help.get(key))
    shared["frontiers"].add_argument("--open-problem")
    shared["frontiers"].add_argument("--limit", type=int)
    jobs.add_argument("--limit", type=int)
    shared["request-submit"].add_argument("request_file", type=Path)
    shared["request-list"].add_argument("--limit", type=int)
    shared["request-list"].add_argument("--offset", type=int)
    shared["api-serve"].add_argument("--host", default="127.0.0.1")
    shared["api-serve"].add_argument("--port", type=int, default=8764)
    shared["api-serve"].add_argument("--allow-non-loopback", action="store_true")


def shared_command(args):
    if args.action == "export":
        if args.candidate is not None:
            if args.output is None or args.catalogue_output is not None:
                raise ValueError("legacy export requires DATABASE ID OUTPUT")
            return False
        if args.db is None:
            raise ValueError("export requires a catalogue certificate ID")
        return True
    return args.action in {"api-serve", *CLI_ROUTES} and getattr(args, "db", None) is None


def run_shared(args, output):
    config = Config.load(data_dir=args.data_dir, state_dir=args.state_dir, api_url=args.api_url,
                         config_file=args.config_file, allow_requests=args.allow_requests)
    if args.action == "api-serve":
        with create_server(config, args.host, args.port, allow_non_loopback=args.allow_non_loopback) as server:
            host = server.server_address[0]
            url_host = f"[{host}]" if ":" in host else host
            print(f"Research API listening on http://{url_host}:{server.server_port}", flush=True)
            server.serve_forever()
        return 0
    path = CLI_ROUTES[args.action]
    if args.action == "export" and args.catalogue_output is not None:
        if inside(args.catalogue_output.resolve(), config.data_dir):
            raise ValueError("write exports outside the permanent data directory")
    if "{id}" in path:
        identity = args.identity if args.action == "card" else str(args.db)
        if not IDENTITY_PREFIX.fullmatch(identity):
            raise ValueError("invalid certificate identifier")
        path = path.format(id=identity)
    keys = {
        "query": ("target_constant", "theorem_family", "open_problem", "status", "replay_verified", "min_margin",
                  "max_denom", "normality_order", "offset", "cursor", "sort", "limit", *RESEARCH_FILTERS),
        "frontiers": ("open_problem", "limit", *RESEARCH_FILTERS),
        "jobs": ("limit",),
        "request-list": ("limit", "offset"),
    }
    options = {key: getattr(args, key) for key in keys.get(args.action, ()) if getattr(args, key) is not None}
    if args.action == "query" and args.job is not None:
        raise ValueError("--job requires a legacy database argument")
    body = None
    if args.action == "request-submit":
        with args.request_file.open("rb") as handle:
            body = handle.read(MAX_REQUEST_BYTES + 1)
        if len(body) > MAX_REQUEST_BYTES:
            raise ValueError("request body exceeds 65536 bytes")
    method = "GET" if body is None else "POST"
    if config.use_api and not args.local:
        value = request_api(config, method, path, options, body)
    else:
        _, value = ResearchAPI(config).handle(method, path, options, body)
    if args.action == "card" and args.format == "markdown":
        print(markdown(value), end="")
    else:
        output(value, args.catalogue_output if args.action == "export" else None)
    return 0
