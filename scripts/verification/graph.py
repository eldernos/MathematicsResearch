"""Repository dependencies used for selection, receipt keys, and manifest export."""

from __future__ import annotations

import ast
from collections import defaultdict
from pathlib import Path, PurePosixPath
import re
import tokenize

from . import SCHEMA_VERSION


TOOLCHAIN_FILES = ("lean-toolchain", "lake-manifest.json", "lakefile.toml")
GLOBAL_FILES = frozenset((*TOOLCHAIN_FILES, "Audit.lean", "scripts/verify.sh",
                          "scripts/verify_tiers.py", "scripts/readme_theorems.lean",
                          ".gitattributes", ".gitignore"))
GLOBAL_PREFIXES = ("scripts/verification/", ".github/workflows/")
ARTIFACT_PATTERNS = {
    "registry": ("docs/registry/**/*.toml",),
    "atlas": ("docs/atlas/**/*",),
    "benchmarks": ("docs/benchmarks/**/*",),
    "data": ("docs/data/**/*",),
    "documentation": ("docs/**/*", "*.md", "LICENSES/**/*", "notes/**/*.md", ".github/**/*.md"),
    "citation": ("CITATION.cff",),
    "figures": ("assets/figures/**/*",),
    "site_inputs": ("assets/**/*", "site_templates/**/*"),
    "inventory": ("notes/phase38/**/*",),
    "manuscript_metadata": ("papers/manifest.toml", "papers/alphaxiv-records.toml",
                            "papers/SHA256SUMS"),
    "numbered_papers": ("papers/[0-9][0-9]-*/**/*",),
    "candidate_papers": ("papers/candidate-*/**/*",),
    "paper_support": ("papers/**/*",),
    "workflows": (".github/workflows/**/*",),
    "script_resources": ("scripts/**/*",),
}
CORE_VERIFIERS = frozenset(("scripts/phase29_constraint_synthesis.py",
                           "scripts/phase38_validate_inventory.py"))
EXTERNAL_REQUIREMENTS = {"scripts/phase18_review_algebra.py": ("numpy",)}

_NAME_PART = r"(?:«[^»\r\n]+»|[^\W\d][\w'!?]*)"
_LEAN_TOKEN = re.compile(rf"\s+|--[^\n]*|/-|{_NAME_PART}(?:\.{_NAME_PART})*|\S")
_BLOCK_MARK = re.compile(r"/-|-/")


def lean_imports(source: str) -> set[str]:
    """Read Lean's import header, including visibility and meta modifiers."""
    def tokens():
        offset = 0
        while match := _LEAN_TOKEN.match(source, offset):
            token = match[0]
            offset = match.end()
            if token == "/-":
                depth = 1
                for marker in _BLOCK_MARK.finditer(source, offset):
                    depth += 1 if marker[0] == "/-" else -1
                    if depth == 0:
                        offset = marker.end()
                        break
                else:
                    raise ValueError("unterminated Lean block comment in import header")
            elif not (token.isspace() or token.startswith("--")):
                yield token

    result = set()
    stream = iter(tokens())
    token = next(stream, None)
    while token in {"module", "prelude", "public", "private", "meta", "import"}:
        if token == "import":
            name = next(stream, None)
            if name == "all":
                name = next(stream, None)
            if not name or not re.fullmatch(rf"{_NAME_PART}(?:\.{_NAME_PART})*", name):
                raise ValueError("invalid Lean import name")
            result.add(name.replace("«", "").replace("»", ""))
        token = next(stream, None)
    return result


def closure(edges: dict[str, set[str]], roots) -> set[str]:
    """Reach all descendants of roots, excluding the roots themselves."""
    visited = set(roots)
    pending = list(visited)
    result = set()
    while pending:
        for child in edges.get(pending.pop(), ()):
            if child not in visited:
                visited.add(child)
                pending.append(child)
                result.add(child)
    return result


def reverse_edges(edges: dict[str, set[str]]) -> dict[str, set[str]]:
    reverse = defaultdict(set)
    for node, children in edges.items():
        for child in children:
            reverse[child].add(node)
    return dict(reverse)


def lean_module(path: str) -> str:
    return path.removesuffix(".lean").replace("/", ".")


def paper_directory(path: str) -> str | None:
    parts = path.split("/")
    if len(parts) >= 3 and parts[0] == "papers" and re.match(r"(?:\d\d-|candidate-)", parts[1]):
        return "/".join(parts[:2])
    return None


class RepositoryGraph:
    def __init__(self, root: Path):
        self.root = root
        self.artifacts = {name: self.files(*patterns) for name, patterns in ARTIFACT_PATTERNS.items()}
        self.artifacts["script_resources"] -= self.files("scripts/**/*.py", "scripts/**/*.lean")
        self.lean_paths = {lean_module(path): path for path in self.files(
            "NormalityChecker/**/*.lean", "NormalityChecker.lean", "Audit.lean", "scripts/*.lean",
            "papers/[0-9][0-9]-*/**/*.lean", "papers/candidate-*/**/*.lean")}
        self.lean = {module: lean_imports((root / path).read_text(encoding="utf-8-sig"))
                     for module, path in sorted(self.lean_paths.items())}
        self.lean_reverse = reverse_edges(self.lean)
        self.library = {module for module in self.lean if module.startswith("NormalityChecker.")}
        self.stray = self.library - self.lean_imports_of({"NormalityChecker"})
        self.python = {}
        self.phase_verifiers = set()
        self.tests = self.files("scripts/test_*.py")
        self.paper_verifiers = set()
        python_paths = self.files("scripts/**/*.py", "papers/**/*.py")
        self._python_paths = python_paths
        for path in sorted(python_paths):
            with tokenize.open(root / path) as source:
                tree = ast.parse(source.read(), filename=path)
            self.python[path] = self._python_imports(path, tree)
            filename = PurePosixPath(path).name
            if re.fullmatch(r"scripts/phase\d+_.+\.py", path):
                self.phase_verifiers.add(path)
            if paper_directory(path) and (filename == "independent_check.py" or "/checks/" in path
                                          or filename.startswith("check_") or filename.endswith("_check.py")):
                self.paper_verifiers.add(path)
        self.python_reverse = reverse_edges(self.python)

    def same_inventory(self) -> bool:
        # New inputs can invalidate selection even when all previously hashed
        # files have exactly the same bytes.
        current = RepositoryGraph(self.root)
        return (current.lean_paths == self.lean_paths and current.lean == self.lean
                and current.python == self.python and current.artifacts == self.artifacts)

    def files(self, *patterns: str) -> set[str]:
        return {path.relative_to(self.root).as_posix() for pattern in patterns
                for path in self.root.glob(pattern)
                if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"}

    def _python_imports(self, path: str, tree: ast.AST) -> set[str]:
        parent = PurePosixPath(path).parent
        # Script entry points use their own directory. The repository also runs
        # discovery with scripts/ on sys.path and loads figure generators there.
        search = (parent.parts, (), ("scripts",))
        imports = set()

        def add(parts):
            for length in range(1, len(parts) + 1):
                prefix = "/".join(parts[:length])
                init = f"{prefix}/__init__.py"
                if init in self._python_paths:
                    imports.add(init)
            script = "/".join(parts) + ".py"
            if script in self._python_paths:
                imports.add(script)

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    for base in search:
                        add((*base, *alias.name.split(".")))
            elif isinstance(node, ast.ImportFrom):
                if node.level:
                    keep = len(parent.parts) - node.level + 1
                    bases = (parent.parts[:keep],) if keep >= 0 else ()
                else:
                    bases = search
                module = node.module.split(".") if node.module else ()
                for base in bases:
                    add((*base, *module))
                    for alias in node.names:
                        add((*base, *module, alias.name))
            elif isinstance(node, ast.Constant) and isinstance(node.value, str):
                # Cover literal paths used by subprocess and spec_from_file_location.
                if re.fullmatch(r"[\w./-]+\.py", node.value):
                    for base in search:
                        candidate = PurePosixPath(*base, node.value).as_posix()
                        if candidate in self._python_paths:
                            imports.add(candidate)
                elif re.fullmatch(r"[A-Za-z_]\w*(?:\.\w+)*", node.value):
                    # Dynamic imports and tests that locate source by module name.
                    parts = node.value.split(".")
                    for base in search:
                        if "/".join((*base, *parts)) + ".py" in self._python_paths:
                            add((*base, *parts))
        if path == "scripts/figures/build.py":
            imports.update(name for name in self._python_paths if name.startswith("scripts/figures/fig_"))
        return imports - {path}

    def lean_imports_of(self, modules) -> set[str]:
        return closure(self.lean, modules)

    def lean_dependents(self, modules) -> set[str]:
        return set(modules) | closure(self.lean_reverse, modules)

    def lean_sources(self, modules) -> set[str]:
        return {self.lean_paths[module] for module in set(modules) | self.lean_imports_of(modules)
                if module in self.lean_paths}

    def python_imports_of(self, paths) -> set[str]:
        return closure(self.python, paths)

    def manifest(self) -> dict:
        from .cache import digest_json

        result = {
            "schema_version": SCHEMA_VERSION,
            "summary": {"library_modules": len(self.library), "lean_sources": len(self.lean),
                        "python_sources": len(self.python), "python_tests": len(self.tests),
                        "phase_verifiers": len(self.phase_verifiers | (CORE_VERIFIERS & self.python.keys())),
                        "manuscript_verifiers": len(self.paper_verifiers) + int("papers/check_release.py" in self.python),
                        "stray_lean_modules": sorted(self.stray)},
            "lean_modules": {node: {"path": self.lean_paths[node], "direct_imports": sorted(edges),
                                    "transitive_imports": sorted(self.lean_imports_of({node})),
                                    "transitive_reverse_imports": sorted(closure(self.lean_reverse, {node}))}
                             for node, edges in sorted(self.lean.items())},
            "python_scripts": {path: {"direct_imports": sorted(edges),
                                      "transitive_imports": sorted(self.python_imports_of({path})),
                                      "transitive_reverse_dependents": sorted(closure(self.python_reverse, {path}))}
                               for path, edges in sorted(self.python.items())},
            "python_tests": sorted(self.tests),
            "phase_verifiers": sorted(self.phase_verifiers | (CORE_VERIFIERS & self.python.keys())),
            "external_requirements": {path: list(EXTERNAL_REQUIREMENTS[path])
                                      for path in sorted(EXTERNAL_REQUIREMENTS.keys() & self.python.keys())},
            "manuscript_verifiers": sorted(self.paper_verifiers | ({"papers/check_release.py"} & self.python.keys())),
            "artifact_groups": {name: sorted(paths) for name, paths in sorted(self.artifacts.items())},
            "global_fallback_triggers": {"files": sorted(GLOBAL_FILES), "prefixes": list(GLOBAL_PREFIXES),
                                         "conditions": ["unmapped changed input",
                                                        "missing, incompatible or expired integration baseline"]},
        }
        return {**result, "manifest_sha256": digest_json(result)}
