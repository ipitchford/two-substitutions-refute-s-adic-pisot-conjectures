#!/usr/bin/env python3
"""Replay every finite check of the paper. Standard library only, unless --figures is given.
Usage: python3 -B run_all.py [--figures]"""
import subprocess, sys, difflib
from pathlib import Path
here = Path(__file__).resolve().parent
out = here / "outputs"; out.mkdir(exist_ok=True)
py = sys.executable
def run(args, name):
    r = subprocess.run([py, "-B"] + args, cwd=here, capture_output=True, text=True)
    (out / name).write_text(r.stdout + r.stderr)
    if r.returncode != 0:
        sys.exit(f"FAILED: {' '.join(args)}\n{r.stdout}{r.stderr}")
    return r.stdout
fresh = run(["check.py"], "check-replay.txt")
saved = (here / "check-output.txt").read_text()
if fresh != saved:
    sys.exit("FAILED: check.py output differs from check-output.txt\n" + "".join(difflib.unified_diff(saved.splitlines(1), fresh.splitlines(1))))
print("PASS check.py replays byte-for-byte (certificate for constants, return lattice, Theorem B parameters)")
run(["theorem_a_constants.py"], "theorem-a-constants.txt"); print("PASS theorem_a_constants.py (Theorem A inequalities)")
d = run(["directive.py"], "directive.txt")
if d != (here / "directive-output.txt").read_text():
    sys.exit("FAILED: directive.py output differs from directive-output.txt")
print("PASS directive.py (indexer for the Theorem B schedule against literal expansion)")
if "--figures" in sys.argv:
    print(run(["figures.py", str(here.parent)], "figures.txt").strip()); print("PASS figures written")
print("ALL CHECKS PASSED")
