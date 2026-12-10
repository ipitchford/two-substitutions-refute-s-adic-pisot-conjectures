# Two substitutions on three letters that refute two S-adic Pisot conjectures

**A rectangle inside one Rauzy subtile, and torus fibres that are not points**

Version 0.1.0-candidate. DOI [10.5281/zenodo.25068130](https://doi.org/10.5281/zenodo.25068130) (all versions: 10.5281/zenodo.25068129). Author: Anonymous. Page: <https://evidencepress.org/releases/two-substitutions-refute-s-adic-pisot-conjectures/>.

Start with **manuscript.pdf**. Section 1 explains substitutions, Rauzy fractals and the two conjectures for a mathematically literate reader and states all results; the proofs follow.

A substitution replaces each letter by a word. Applying a changing sequence of substitutions (an S-adic sequence) produces an infinite word and a dynamical system. Two published conjectures, Conjecture 3.5 of Berthé, Steiner and Thuswaldner (Annales de l'Institut Fourier, 2019) and Conjecture 18.1 of Arnoux, Berthé, Minervino, Steiner and Thuswaldner (arXiv 2508.16441), predict that under balance or contraction hypotheses on the count matrices the system is a torus rotation in disguise and its Rauzy fractal tiles the plane. An earlier Evidence Press release (DOI 10.5281/zenodo.25058668) refuted both with infinitely many substitutions on two letters and left finite families on three or more letters open.

Main results, for two fixed substitutions d and e on three letters whose matrices are U² and (U−I)⁶U⁻² for one symmetric integer matrix U:

- **Theorem A (tiling fails).** With runs of 60·8^j copies of d and 100·8^j copies of e, all hypotheses of both conjectures hold, yet one Rauzy subtile contains a rectangle of area greater than e^49/4, while a lattice cell has area about 3.80. Neither predicted tiling exists. The proof is elementary.
- **Theorem B (spectrum not purely discrete).** A second, astronomically large schedule over the same two substitutions also satisfies all hypotheses; its eigenvalue group is computed exactly, but the invariant measure does not concentrate on single points over the torus. This holds for every choice of letter orders.
- **Theorem C (sorted images).** For sorted images the system of Theorem B is linearly recurrent and factor balanced and has a nonzero singular continuous spectral component.
- **Proposition D (equal runs).** For the equal-run schedule that first suggested the matrices, the torus explains asymptotically all of the logarithmic information in long words; its spectral type remains open.

The counterexamples refute the conjectures as stated. They do not touch forms that assume balance or contraction uniformly over starting points, which the earlier release proved.

## Contents

| Path | What it is |
|---|---|
| `manuscript.pdf`, `manuscript.tex` | the paper (the bibliography is inside the source) |
| `fig-walk.pdf`, `fig-subtile.pdf` | Figures 1 and 2 (illustrations, floating point) |
| `code/run_all.py` | runs the checks and compares them with the recorded outputs |
| `code/check.py`, `code/check-output.txt` | exact rational certificate for the constants, the return-lattice table and the parameters of Theorem B, with its recorded output |
| `code/theorem_a_constants.py` | exact rational check of the inequalities of Theorem A for runs 60·8^j |
| `code/directive.py`, `code/directive-output.txt` | indexer for the schedule of Theorem B, tested against literal expansion |
| `code/figures.py`, `code/requirements.txt` | draws Figures 1 and 2 (needs NumPy and Matplotlib) |
| `code/outputs/` | recorded outputs of the last replay |
| `REVIEW.md` | record of AI-assisted checking (not peer review) |
| `LICENSE.md`, `licences/` | CC0 1.0 for text, MIT for code |
| `SHA256SUMS` | checksums |

## Reproducing the checks

In the folder `code/`, with Python 3.9 or later and no further packages:

    python3 -B run_all.py

This takes about a second and ends with `ALL CHECKS PASSED`. With [uv](https://docs.astral.sh/uv/) installed, the figures can be redrawn as well:

    uv run --python 3.12 --with-requirements requirements.txt python3 -B run_all.py --figures

To rebuild the paper, run `latexmk -pdf manuscript.tex`.

The programs check finite statements only: identities, exact inequalities and the indexing of the schedule. The theorems rest on the proofs in the paper, not on these computations. Appendix B of the paper says what each program covers.

## Status

This paper was prepared with substantial assistance from AI systems, which were used for deriving and checking arguments, writing code and drafting text. It has not been peer reviewed, and the proofs have not been formalised in a proof assistant.
