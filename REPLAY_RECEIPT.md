# Replay receipt (version 0.1.0-candidate)

Release replay on 2026-12-10, from a fresh copy of the approved package, on macOS 27.2.1 (arm64), one thread (OMP, OpenBLAS, MKL and vecLib threads set to 1).

| Run | Command (in `code/`) | Interpreter | Result |
|---|---|---|---|
| standard library | `python3 -B run_all.py` | CPython 3.14.7 | ALL CHECKS PASSED, about 0.8 s |
| optimised | `PYTHONOPTIMIZE=1 python3 -B -O run_all.py` | CPython 3.14.7 | ALL CHECKS PASSED |
| with figures | `uv run --python 3.12 --with-requirements requirements.txt python3 -B run_all.py --figures` | CPython 3.12.11, NumPy 2.4.2, Matplotlib 3.10.8 | ALL CHECKS PASSED, about 6 s |

`check.py` and `directive.py` reproduced their recorded outputs byte for byte (`run_all.py` compares them). The recorded files in `code/outputs/` were reproduced byte for byte, including `figures.txt`. The redrawn figure PDFs differ in bytes from the shipped ones (Matplotlib embeds drawing details); the shipped figures are those of the approved candidate.

Negative controls under `-O`, each in a separate copy: changing the constant `p` of the Theorem B schedule in `check.py` by one makes `check.py` fail (an interval check raises); lowering the run constant `T0` from 60 to 54 in `theorem_a_constants.py` makes it fail. Both made `run_all.py` exit non-zero.

After the replay only the title-page DOI line of `manuscript.tex`, the rebuilt `manuscript.pdf`, the DOI paragraph of `README.md`, `SHA256SUMS` and the release records (this file, `AI_INDEX.md`, `CITATION.cff`, `.zenodo.json`, `RESEARCH_GATES.json`, `ENVIRONMENT.txt`, `.github/workflows/verify.yml`) changed. The PDF was rebuilt with `latexmk -norc -pdf -no-shell-escape -halt-on-error manuscript.tex` (pdfTeX, TeX Live 2026); its text differs from the approved PDF only by the DOI line, it has 21 pages as before and no Type 3 fonts.

GitHub CI on Linux (CPython 3.12) checks the digests, runs every standard-library check in normal and optimised mode, checks that the recorded outputs are reproduced byte for byte, and runs the `T0` negative control.
