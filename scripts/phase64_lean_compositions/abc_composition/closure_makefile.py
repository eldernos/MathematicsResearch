"""Write a Makefile compiling the in-repository import closure of one Lean module.

Usage: python3 closure_makefile.py SOURCE_ROOT START_MODULE OUT_DIR

Imports not found under SOURCE_ROOT (Mathlib, Lean core) are taken from LEAN_PATH.
Each module is compiled with `lean -DautoImplicit=false`, matching the package option
in openai/math's lakefile.lean.
"""
import os
import re
import shlex
import sys

IMPORT = re.compile(r"^(?:public\s+|meta\s+)*import\s+(?:all\s+)?([\w.«»]+)", re.M)
FORBIDDEN_MAKE_CHARS = re.compile(r"[\s:#$%*?\[\]'\"\\]")


def main() -> None:
    root, start, out = sys.argv[1:4]
    for label, p in (("SOURCE_ROOT", root), ("OUT_DIR", out)):
        if FORBIDDEN_MAKE_CHARS.search(p):
            raise SystemExit(
                f"{label} contains whitespace or Make-special characters, which are unsupported: {p!r}"
            )
    graph: dict[str, list[str] | None] = {}
    queue = [start]
    while queue:
        module = queue.pop()
        if module in graph:
            continue
        path = os.path.join(root, *module.split(".")) + ".lean"
        if not os.path.exists(path):
            graph[module] = None
            continue
        imports = IMPORT.findall(open(path, encoding="utf-8").read())
        graph[module] = imports
        queue.extend(imports)
    local = {m: v for m, v in graph.items() if v is not None}

    def olean(module: str) -> str:
        return os.path.join(out, *module.split(".")) + ".olean"

    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "Makefile"), "w", encoding="utf-8") as f:
        f.write(f"all: {olean(start)}\n\n")
        for module, imports in sorted(local.items()):
            deps = " ".join(olean(i) for i in imports if i in local)
            src = os.path.join(root, *module.split(".")) + ".lean"
            f.write(
                f"{olean(module)}: {deps}\n"
                f"\t@mkdir -p '$(dir $@)' && '$(LEAN)' -DautoImplicit=false -R {shlex.quote(root)} "
                f"-o '$@' -i '$(basename $@).ilean' {shlex.quote(src)} > '$(basename $@).log' 2>&1 "
                f"|| (cat '$(basename $@).log'; exit 1)\n"
            )
    print(f"closure of {start}: {len(local)} local modules, "
          f"{sum(1 for v in graph.values() if v is None)} external imports")


if __name__ == "__main__":
    main()
