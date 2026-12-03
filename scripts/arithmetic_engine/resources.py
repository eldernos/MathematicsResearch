"""Per-process address-space or committed-memory limits for local runs."""

import os
from pathlib import Path
import shlex
import sys
from types import SimpleNamespace

from .discovery import MAX_THETA_HALF_PERIOD

MIB = 1 << 20
RUN_DEFAULTS = dict(workers=1, memory_mib=512, disk_mib=256, batch=16, max_tasks=None, visit_limit=200_000,
                    seconds_per_batch=300, certificate_bytes=None, max_half_period=None)
LIMIT_FLAGS = {key: "--" + key.replace("_", "-") for key in RUN_DEFAULTS}
ENGINE = Path(__file__).resolve().parent.parent / "arithmetic_research_engine.py"
_job_handle = None


def resource_settings(args, effective_batch=None, recoveries=0, subdivisions=0):
    settings = {key: getattr(args, key, default) for key, default in RUN_DEFAULTS.items()}
    batch = args.batch if effective_batch is None else effective_batch
    process_bytes = memory_budget(args.memory_mib // (args.workers + 1))
    output_bytes = process_bytes // 8
    if args.certificate_bytes is not None:
        output_bytes = min(output_bytes, args.certificate_bytes)
    return dict(settings, configured_batch_size=args.batch, effective_batch_size=batch,
                total_memory_bytes=args.memory_mib * MIB, per_process_memory_bytes=process_bytes,
                certificate_output_batch_bytes=output_bytes, certificate_output_unit_bytes=output_bytes // batch,
                adaptive_recovery_count=recoveries, subdivision_count=subdivisions, disk_budget_bytes=args.disk_mib * MIB)


def resource_report(path, settings, config):
    sizes = {}
    for name, suffix in (("main", ""), ("wal", "-wal"), ("shm", "-shm"), ("journal", "-journal")):
        try:
            sizes[name] = Path(str(path) + suffix).stat().st_size
        except FileNotFoundError:
            sizes[name] = 0
    bounds = config["bounds"]
    limits = {}
    if isinstance(bounds, dict):
        limits.update(bounds.get("evaluation", {}))
        limits.update({key: bounds[key] for key in ("support", "coefficient_bound", "coefficients", "orders")
                       if key in bounds})
        limits.update({key: bounds.get("fixed", {})[key] for key in ("max_cutoff", "N", "requested_order", "max_half_period")
                       if key in bounds.get("fixed", {})})
        if config["mode"] == "log":
            limits.setdefault("max_cutoff", 512)
    effective = dict(resource_settings(SimpleNamespace(**RUN_DEFAULTS)), **settings)
    return dict(effective, settings_source="last_invocation" if settings else "defaults",
                database_bytes=sum(sizes.values()), database_files_bytes=sizes,
                disk_headroom_bytes=max(0, effective["disk_budget_bytes"] - sum(sizes.values())),
                candidate_evaluation_limits=dict(domain=limits, invocation_work_units=effective["max_tasks"],
                                                 coefficient_tree_visits=effective["visit_limit"],
                                                 certificate_bytes=effective["certificate_output_unit_bytes"],
                                                 maximum_candidate_count=None, maximum_certificate_count=None))


def resume_command(path, job, *, retry=False):
    settings = job["resources"]
    overrides = {key: settings[key] for key in RUN_DEFAULTS if key in settings and settings[key] is not None}
    overrides.pop("max_tasks", None)
    overrides.update((job["detail"] or {}).get("resume_overrides", {}))
    unresolved = job.get("incomplete_evaluations", ())
    if retry and unresolved:
        half_periods = [row["required_resource_json"].get("half_period", 0) for row in unresolved]
        cap = max(half_periods, default=0)
        if 0 < cap <= MAX_THETA_HALF_PERIOD:
            args = ["python3", str(ENGINE), "retry-incomplete", str(Path(path).resolve()), "--job", job["id"],
                    "--max-half-period", str(max(cap, overrides.get("max_half_period", 0)))]
            for key in ("memory_mib", "disk_mib", "certificate_bytes", "seconds_per_batch"):
                if key in overrides:
                    args.extend((LIMIT_FLAGS[key], str(overrides[key])))
            return shlex.join(args)
    args = ["python3", str(ENGINE), "ops", "resume", str(Path(path).resolve()), "--job", job["id"]]
    for key, value in overrides.items():
        args.extend((LIMIT_FLAGS[key], str(value)))
    if retry:
        args.append("--retry-unevaluated")
    return shlex.join(args)


def memory_budget(mib):
    limit = mib * MIB
    if sys.platform.startswith("linux"):
        import resource

        _, hard = resource.getrlimit(resource.RLIMIT_AS)
        if hard != resource.RLIM_INFINITY:
            limit = min(limit, hard)
    return limit


def memory_limit(mib):
    limit = memory_budget(mib)
    if sys.platform.startswith("linux"):
        import resource

        _, hard = resource.getrlimit(resource.RLIMIT_AS)
        resource.setrlimit(resource.RLIMIT_AS, (limit, hard))
    elif os.name == "nt":
        windows_process_limit(limit)
    else:
        raise ValueError("memory budget enforcement is available on Linux and Windows")


def windows_process_limit(limit):
    import ctypes as c
    from ctypes import wintypes as w

    class BasicLimits(c.Structure):
        _fields_ = [
            ("PerProcessUserTimeLimit", c.c_int64), ("PerJobUserTimeLimit", c.c_int64),
            ("LimitFlags", w.DWORD), ("MinimumWorkingSetSize", c.c_size_t),
            ("MaximumWorkingSetSize", c.c_size_t), ("ActiveProcessLimit", w.DWORD),
            ("Affinity", c.c_size_t), ("PriorityClass", w.DWORD), ("SchedulingClass", w.DWORD),
        ]

    class ExtendedLimits(c.Structure):
        _fields_ = [
            ("BasicLimitInformation", BasicLimits), ("IoInfo", c.c_uint64 * 6),
            ("ProcessMemoryLimit", c.c_size_t), ("JobMemoryLimit", c.c_size_t),
            ("PeakProcessMemoryUsed", c.c_size_t), ("PeakJobMemoryUsed", c.c_size_t),
        ]

    kernel = c.WinDLL("kernel32", use_last_error=True)
    kernel.CreateJobObjectW.argtypes = [c.c_void_p, w.LPCWSTR]
    kernel.CreateJobObjectW.restype = w.HANDLE
    kernel.GetCurrentProcess.restype = w.HANDLE
    kernel.SetInformationJobObject.argtypes = [w.HANDLE, c.c_int, c.c_void_p, w.DWORD]
    kernel.AssignProcessToJobObject.argtypes = [w.HANDLE, w.HANDLE]
    kernel.CloseHandle.argtypes = [w.HANDLE]
    global _job_handle
    if _job_handle is None:
        handle = kernel.CreateJobObjectW(None, None)
        if not handle:
            raise c.WinError(c.get_last_error())
    else:
        handle = _job_handle
    limits = ExtendedLimits()
    limits.BasicLimitInformation.LimitFlags = 0x100  # JOB_OBJECT_LIMIT_PROCESS_MEMORY
    limits.ProcessMemoryLimit = limit
    if not kernel.SetInformationJobObject(handle, 9, c.byref(limits), c.sizeof(limits)):
        error = c.get_last_error()
        if _job_handle is None:
            kernel.CloseHandle(handle)
        raise c.WinError(error)
    if _job_handle is None:
        if not kernel.AssignProcessToJobObject(handle, kernel.GetCurrentProcess()):
            error = c.get_last_error()
            kernel.CloseHandle(handle)
            raise c.WinError(error)
        _job_handle = handle
