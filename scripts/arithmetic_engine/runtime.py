"""Coordinator identity, stop requests, and per-user runtime records."""

from contextlib import contextmanager
import json
import os
from pathlib import Path
import re
import signal
import socket
import subprocess
import sys
import tempfile
from time import time_ns
from uuid import uuid4

from .resources import ENGINE

HOST = socket.gethostname()
SECOND = 10**9
HEARTBEAT_SECONDS = 5
STALE_SECONDS = 30
RUN_ID = re.compile(r"[0-9a-f]{32}")


def process_identity(pid):
    """Return (start token, argv, cwd). Access errors leave identity unverified."""
    maximum = 2**32 - 1 if os.name == "nt" else 2**31 - 1
    if type(pid) is not int or not 0 < pid <= maximum:
        raise ProcessLookupError(pid)
    if sys.platform.startswith("linux"):
        base = Path(f"/proc/{pid}")
        try:
            stat = (base / "stat").read_text(encoding="utf-8").rsplit(")", 1)[1].split()
            if stat[0] in {"Z", "X"}:
                raise ProcessLookupError(pid)
            argv = [os.fsdecode(argument) for argument in (base / "cmdline").read_bytes().split(b"\0")[:-1]]
            cwd = (base / "cwd").readlink()
            boot = Path("/proc/sys/kernel/random/boot_id").read_text(encoding="ascii").strip()
            return f"{boot}:{stat[19]}", argv, cwd
        except FileNotFoundError as error:
            raise ProcessLookupError(pid) from error
    if os.name == "nt":
        return windows_identity(pid)
    raise PermissionError("process identity is unavailable on this platform")


def windows_identity(pid):
    """Use Win32_Process creation time and command line for cooperative Windows stops."""
    import ctypes as c
    from ctypes import wintypes as w

    kernel = c.windll.kernel32
    kernel.OpenProcess.argtypes = [w.DWORD, w.BOOL, w.DWORD]
    kernel.OpenProcess.restype = w.HANDLE
    kernel.GetProcessTimes.argtypes = [w.HANDLE, *([c.POINTER(w.FILETIME)] * 4)]
    kernel.CloseHandle.argtypes = [w.HANDLE]
    kernel.WaitForSingleObject.argtypes = [w.HANDLE, w.DWORD]
    kernel.GetCommandLineW.restype = w.LPWSTR
    handle = kernel.OpenProcess(0x101000, False, pid)  # SYNCHRONIZE | PROCESS_QUERY_LIMITED_INFORMATION
    if not handle:
        if kernel.GetLastError() == 87:  # ERROR_INVALID_PARAMETER for an absent PID
            raise ProcessLookupError(pid)
        raise PermissionError("Windows process handle is unavailable")
    try:
        creation, exit_time, system, user = (w.FILETIME() for _ in range(4))
        if not kernel.GetProcessTimes(handle, creation, exit_time, system, user):
            raise PermissionError("Windows process start time is unavailable")
        if pid == os.getpid():
            command = kernel.GetCommandLineW()
        else:
            # Read the command line while holding the original process handle.
            script = (f"$p = Get-CimInstance Win32_Process -Filter 'ProcessId = {pid}' -ErrorAction Stop; "
                      "if ($p) { [Console]::OutputEncoding = [Text.Encoding]::UTF8; $p.CommandLine }")
            try:
                result = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", script],
                                        capture_output=True, encoding="utf-8", timeout=10,
                                        creationflags=subprocess.CREATE_NO_WINDOW)
            except subprocess.TimeoutExpired as error:
                raise PermissionError("Windows process inspection timed out") from error
            command = result.stdout.rstrip("\r\n") if result.returncode == 0 else None
        if kernel.WaitForSingleObject(handle, 0) == 0:
            raise ProcessLookupError(pid)
        if not command:
            raise PermissionError("Windows process command line is unavailable")
        start = str(creation.dwHighDateTime << 32 | creation.dwLowDateTime)
    finally:
        kernel.CloseHandle(handle)
    split = c.windll.shell32.CommandLineToArgvW
    split.argtypes = [w.LPCWSTR, c.POINTER(c.c_int)]
    split.restype = c.POINTER(w.LPWSTR)
    release = c.windll.kernel32.LocalFree
    release.argtypes = [w.HLOCAL]
    release.restype = w.HLOCAL
    count = c.c_int()
    argv = split(command, c.byref(count))
    if not argv:
        raise PermissionError("Windows process command line could not be parsed")
    try:
        return start, list(argv[:count.value]), None
    finally:
        release(c.cast(argv, w.HLOCAL))


def engine_invocation(record, argv):
    """Match the interpreter's script slot and the action's positional targets."""
    kind = record["kind"]
    cwd = Path(record["cwd"])
    script_index = 1
    while script_index < len(argv) and argv[script_index] in {"-B", "-u", "-I", "-s", "-S", "-E", "-X", "utf8"}:
        script_index += 1
    if script_index >= len(argv):
        return False
    entry = (cwd / argv[script_index]).resolve()
    args = argv[script_index+1:]
    if kind == "dashboard":
        if entry == ENGINE:
            if not args or args.pop(0) != "dashboard":
                return False
        elif entry != ENGINE.parent / "arithmetic_engine/dashboard.py":
            return False
        if directory := record.get("monitor_directory"):
            paths = command_values(args, "--dir")
            return len(paths) == 1 and (cwd / paths[0]).resolve() == Path(directory)
        if databases := record.get("monitor_databases"):
            return [str((cwd / value).resolve()) for value in command_values(args, "--dbs")] == databases
        return len(args) >= 2 and (cwd / args[0]).resolve() == Path(record["db"]) and args[1] == record["job"]
    if kind != "search" or entry != ENGINE or len(args) < 2 or args[0] not in {"run", "retry-incomplete"}:
        return False
    if (cwd / args[1]).resolve() != Path(record["db"]):
        return False
    for flag, expected in (("--job", record["job"]), ("--run-id", record["run_id"])):
        found = False
        for i, arg in enumerate(args[2:], 2):
            if arg == flag:
                if i+1 == len(args) or args[i+1] != expected:
                    return False
                found = True
            elif arg.startswith(flag + "="):
                if arg.split("=", 1)[1] != expected:
                    return False
                found = True
        if record.get("managed") and not found:
            return False
    return True


def command_values(args, option):
    values = []
    for i, arg in enumerate(args):
        if arg == option or arg.startswith(option + "="):
            if "=" in arg:
                values.append(arg.split("=", 1)[1])
            for value in args[i+1:]:
                if value.startswith("-"):
                    break
                values.append(value)
            break
    return values


def record_identity(kind, path, job, run_id=None, **extra):
    pid = os.getpid()
    try:
        start, command, cwd = process_identity(pid)
    except OSError:
        start, command, cwd = None, sys.orig_argv, None
    return dict(kind=kind, db=str(Path(path).resolve()), job=job, run_id=run_id or uuid4().hex,
                pid=pid, host=HOST, start=start, command=command, cwd=str(cwd or Path.cwd()),
                managed=run_id is not None, **extra)


def assess(record):
    if record["host"] != HOST or record["start"] is None:
        return "unavailable"
    try:
        start, argv, _ = process_identity(record["pid"])
    except ProcessLookupError:
        return "gone"
    except (OSError, OverflowError, ValueError):
        return "unavailable"
    if start != record["start"] or argv != record["command"]:
        return "mismatch"
    try:
        return "verified" if engine_invocation(record, argv) else "mismatch"
    except (OSError, TypeError, ValueError):
        return "unavailable"


def heartbeat_expired(last_heartbeat):
    return last_heartbeat is None or time_ns() - last_heartbeat > STALE_SECONDS * SECOND


def stale_reason(record, last_heartbeat, identity=None):
    identity = identity or assess(record)
    if identity in {"gone", "mismatch"}:
        return f"Coordinator process identity is {identity}."
    if heartbeat_expired(last_heartbeat):
        return f"Coordinator heartbeat exceeded {STALE_SECONDS} seconds."
    if identity == "unavailable":
        return "Coordinator process identity is unavailable from this host."
    return None


class Registry:
    def __init__(self, directory=None):
        state = Path(os.environ.get("XDG_STATE_HOME") or Path.home() / ".local/state")
        self.directory = Path(directory or os.environ.get("ARITHMETIC_ENGINE_STATE_DIR") or
                              state / "arithmetic-research-engine").resolve()

    def path(self, run_id, suffix):
        if not isinstance(run_id, str) or not RUN_ID.fullmatch(run_id):
            raise ValueError("invalid coordinator run ID")
        return self.directory / (run_id + suffix)

    def save(self, record):
        destination = self.path(record["run_id"], ".json")
        self.directory.mkdir(mode=0o700, parents=True, exist_ok=True)
        temporary = tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=self.directory, delete=False)
        pending = Path(temporary.name)
        try:
            with temporary:
                json.dump(record, temporary)
            os.replace(pending, destination)
        finally:
            pending.unlink(missing_ok=True)

    @contextmanager
    def registered(self, record):
        self.save(record)
        try:
            yield
        finally:
            self.remove(record["run_id"])

    def remove(self, run_id):
        self.path(run_id, ".json").unlink(missing_ok=True)
        self.path(run_id, ".stop").unlink(missing_ok=True)

    def records(self, kind):
        for path in sorted(self.directory.glob("*.json")):
            try:
                record = json.loads(path.read_text(encoding="utf-8"))
                if record["kind"] != kind or path != self.path(record["run_id"], ".json"):
                    continue
                if not {"db", "job", "pid", "host", "start", "command", "cwd"} <= record.keys():
                    continue
                yield record
            except (OSError, ValueError, TypeError, KeyError):
                continue


class StopRequested(KeyboardInterrupt):
    pass


class StopControl:
    def __init__(self, registry, run_id):
        self.path = registry.path(run_id, ".stop")
        self.reason = None

    def request(self, signum, _frame):
        self.reason = "sigterm" if signum == signal.SIGTERM else "sigint"

    def check(self):
        if self.reason is None and self.path.exists():
            self.reason = "operator_stop"
        if self.reason is not None:
            raise StopRequested(self.reason)

    @contextmanager
    def handlers(self):
        old = {sig: signal.signal(sig, self.request) for sig in (signal.SIGINT, signal.SIGTERM)}
        try:
            yield
        finally:
            for sig, handler in old.items():
                signal.signal(sig, handler)
