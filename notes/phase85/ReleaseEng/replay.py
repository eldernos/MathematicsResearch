"""Offline Hail replay. Accept the dispatch publisher as the sole argument."""
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def fixtures(papers):
    workflow = (ROOT / ".github/workflows/alphaxiv.yml").read_text()
    names = re.findall(r"^          - ([0-9]{2}-[a-z0-9.-]+)$", workflow, re.M)
    if len(set(names)) != 10 or len(names) != 10:
        raise ValueError("expected the ten workflow choices")
    sums, records = [], []
    manifest = ['release = "manuscripts-v2.1.0"']
    for name in names:
        folder = papers / name
        (folder / "submission").mkdir(parents=True)
        ident = "I II III IV V VI VII VIII IX X".split()[int(name[:2]) - 1]
        title = "Disjunctive but Nonnormal Multiplicative Lambert Series" if ident == "VI" else name
        slug = "disjunctive-nonnormal-multiplicative-lambert-series" if ident == "VI" else name.replace(".", "-")
        identity = f'id = "{ident}"\nversion = "1.0"\n'
        manifest.append(f'[[paper]]\ndir = "{name}"\n' + identity)
        (folder / "metadata.toml").write_text(
            identity + f'title = "{title}"\nabstract = "Test"\nauthors = ["Christopher Anderson"]\n'
        )
        (folder / "submission/alphaxiv.toml").write_text(
            f'owner_confirmed = false\nurl_slug = "{slug}"\n[ai_disclosure.stages]\n'
            + "".join(f'{stage} = "ai"\n' for stage in ("idea", "literature", "experiments", "analysis", "writing"))
            + '[[ai_disclosure.tools]]\nmodel = "Fixture"\ncontribution = "Test"\n' * 4
        )
        data = f"%PDF-1.7\n% {name}\n%%EOF\n".encode()
        (folder / "paper.pdf").write_bytes(data)
        sums.append(f"{hashlib.sha256(data).hexdigest()}  papers/{name}/paper.pdf")
        if ident in ("I", "VI", "VII", "X"):
            records.append(f'[[record]]\nid = "{ident}"\nalphaxiv = "https://www.alphaxiv.org/abs/2611.test-{ident}"\n'
                           'versions = [{version = "0.9"}]')
    (papers / "manifest.toml").write_text("\n".join(manifest))
    (papers / "SHA256SUMS").write_text("\n".join(sums))
    (papers / "alphaxiv-records.toml").write_text("\n".join(records))
    return names


def main(baseline):
    with tempfile.TemporaryDirectory() as work:
        scripts = Path(work) / "scripts"
        scripts.mkdir()
        publisher = scripts / "alphaxiv_publish.py"
        tests = scripts / "test_alphaxiv_publish.py"
        for target in (publisher, tests):
            shutil.copyfile(ROOT / "scripts" / target.name, target)
        previous = scripts / "previous.py"
        shutil.copyfile(baseline, previous)
        names = fixtures(Path(work) / "papers")
        for mode in ([], ["-O"]):
            python = [sys.executable, "-I", "-B", *mode]
            subprocess.run([*python, tests], check=True, cwd=work)
            for name in names:
                runs = [subprocess.run([*python, script, "papers/" + name], check=True, capture_output=True, cwd=work)
                        for script in (previous, publisher)]
                if runs[0].stdout != runs[1].stdout or runs[0].stderr != runs[1].stderr:
                    raise ValueError(f"legacy output changed for {name}")
                if json.loads(runs[1].stdout)["pdf"] != f"papers/{name}/paper.pdf" or b"nothing was sent" not in runs[1].stderr:
                    raise ValueError(f"unexpected dry run for {name}")
            print("Matched both streams for ten synthetic workflow choices", mode, flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
