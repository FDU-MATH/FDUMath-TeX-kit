#!/usr/bin/env python3
"""Build the degree examples with a fixed fduthesis checkout; no vendored cls."""
import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile

PIN = "fe072528c0c553d6195ca968c258b5598ca442e0"
ROOT = Path(__file__).resolve().parents[1]

def run(command, cwd):
    result = subprocess.run(command, cwd=cwd, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True,
                            encoding="utf-8", errors="replace")
    if result.returncode:
        raise RuntimeError(f"{' '.join(command)} failed:\n{result.stdout[-6000:]}")
    return result.stdout.strip()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--fduthesis", type=Path, required=True)
    parser.add_argument("--engine", choices=["xelatex", "lualatex", "both"], default="both")
    args = parser.parse_args()
    source = args.fduthesis.resolve()
    actual = run(["git", "rev-parse", "HEAD"], source)
    if actual != PIN:
        raise SystemExit(f"Expected template revision {PIN}, got {actual}.")
    if run(["git", "status", "--porcelain", "--untracked-files=no"], source):
        raise SystemExit("Template checkout has tracked modifications; use a clean pinned checkout.")
    run(["l3build", "unpack", "-q"], source)
    unpacked = source / "build" / "unpacked"
    output = ROOT / "build" / "examples"
    output.mkdir(parents=True, exist_ok=True)
    engines = ["xelatex", "lualatex"] if args.engine == "both" else [args.engine]
    with tempfile.TemporaryDirectory(prefix="fdumath-examples-") as temp:
        for engine in engines:
            for degree in ("bachelor", "master", "doctor"):
                for language in ("zh", "en"):
                    name = f"{engine}-{degree}-{language}"
                    work = Path(temp) / name
                    work.mkdir()
                    for pattern in ("*.cls", "*.def", "*.sty", "fudan-*.pdf"):
                        for path in unpacked.glob(pattern):
                            shutil.copy2(path, work / path.name)
                    parent = "bachelor" if degree == "bachelor" else "graduate"
                    content = (ROOT / "examples" / parent / ("main-en.tex" if language == "en" else "main.tex")).read_text(encoding="utf-8")
                    content = content.replace("type=master", f"type={degree}")
                    (work / "main.tex").write_text(content, encoding="utf-8")
                    # Two passes for table of contents.
                    for _ in range(2):
                        run([engine, "-halt-on-error", "-interaction=nonstopmode", "main.tex"], work)
                    shutil.copy2(work / "main.pdf", output / f"{name}.pdf")
                    print(f"PASS {name}", flush=True)
if __name__ == "__main__":
    main()
