"""Linux replay wrapper. Apply inherited seccomp restrictions before running the old driver."""
import ctypes as c
import errno
from pathlib import Path
import runpy
import socket
import sys

lib = c.CDLL("libseccomp.so.2")
lib.seccomp_init.restype = c.c_void_p
ctx = c.c_void_p(lib.seccomp_init(0x7fff0000))  # SCMP_ACT_ALLOW
if not ctx:
    raise RuntimeError("cannot create filter")
for name in (b"socket", b"connect", b"io_uring_setup"):
    number = lib.seccomp_syscall_resolve_name(name)
    if number < 0 or lib.seccomp_rule_add(ctx, 0x50000 | errno.EPERM, number, 0):
        raise RuntimeError("cannot restrict network")
if lib.seccomp_load(ctx):
    raise RuntimeError("cannot install filter")
lib.seccomp_release(ctx)
try:
    socket.socket()
except PermissionError:
    pass
else:
    raise RuntimeError("socket creation still available")

driver = Path(__file__).resolve().parents[2] / "phase85/ReleaseEng/replay.py"
sys.argv[0] = str(driver)
runpy.run_path(str(driver), run_name="__main__")
