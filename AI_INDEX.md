# AI index: Two substitutions on three letters that refute two S-adic Pisot conjectures

A rectangle inside one Rauzy subtile, and torus fibres that are not points. Version 0.1.0-candidate, DOI [10.5281/zenodo.25068130](https://doi.org/10.5281/zenodo.25068130) (concept DOI 10.5281/zenodo.25068129). Author: Anonymous. Unrefereed research candidate; internal AI-assisted checking only.

## Context
A substitution rewrites each letter as a word; applying a sequence of substitutions builds long words whose letter counts are governed by products of integer matrices. Two published conjectures, Conjecture 3.5 of Berthé, Steiner and Thuswaldner (Annales de l'Institut Fourier, 2019) and Conjecture 18.1 of Arnoux, Berthé, Minervino, Steiner and Thuswaldner (arXiv 2508.16441), predict that under balance or contraction hypotheses on these matrices the symbolic system is a torus rotation in disguise and its Rauzy fractal tiles the plane. An earlier Evidence Press release (DOI 10.5281/zenodo.25058668) refuted both with infinitely many substitutions on two letters and left open whether finitely many substitutions on three or more letters suffice.

## Claims and where they are checked

| Claim | Paper location | Evidence in this package |
|---|---|---|
| D = U^2, E = (U - I)^6 U^-2, DE = ED, det D = det E = 1; all two-rule products positive; transverse log-multipliers alpha, beta, gamma, phi enclosed | Section 2.3, bounds (3) | written algebra; exact interval certificate [code/check.py](code/check.py), recorded output [code/check-output.txt](code/check-output.txt) |
| Every hypothesis of both conjectures holds for schedules of d and e satisfying (5) | Table 1, Lemmas 2.1 and 2.2 | written proofs |
| Theorem A: runs 60*8^j and 100*8^j; the subtile of 0 contains a rectangle of area at least e^49/4 > 10^20; lattice cell area 3.80... < 32; neither tiling holds | Theorem A, Section 3 | written proof; exact inequalities in [code/theorem_a_constants.py](code/theorem_a_constants.py), output [code/outputs/theorem-a-constants.txt](code/outputs/theorem-a-constants.txt); larger runs 600*8^j also in [code/check.py](code/check.py) |
| Return-lattice table (least gaps 61, 74, 65, 65) | Lemma 4.1 | [code/check.py](code/check.py), [code/check-output.txt](code/check-output.txt) |
| Theorem B: explicit recurrent schedule; eigenvalues exactly exp(2 pi i z u); nonatomic fibre measures with cylinder bound m^(-9/10+o(1)); not pure discrete, for every letter order | Theorem B, Sections 4-7 | written proofs; parameters (6), (7) certified in [code/check.py](code/check.py); schedule indexer [code/directive.py](code/directive.py), output [code/directive-output.txt](code/directive-output.txt) |
| Theorem C: sorted images give a linearly recurrent, factor-balanced shift with a nonzero singular continuous spectral component | Theorem C, Section 8 | written proof |
| Proposition D: equal runs; exp(O(sqrt(log m))) words per phase; spectral type open | Proposition D, Section 9.1 | written proof; spectral type NOT determined |
| Uniform forms of the conjectures are not contradicted | Section 9.2 | written argument; the uniform forms are theorems of the earlier release |
| Figures 1 and 2 (walk of log-multipliers; sampled subtile points) | Figures 1 and 2 | illustrations in floating point, not used in any proof: [code/figures.py](code/figures.py), output [code/outputs/figures.txt](code/outputs/figures.txt) |

The proofs carry the theorems. The programs check finite statements only: identities, exact inequalities and the indexing of the schedule.

## Replay
From `code/`, run `python3 -B run_all.py` (Python 3.9 or later, standard library only, about a second). It ends with "ALL CHECKS PASSED". To redraw the figures as well: `uv run --python 3.12 --with-requirements requirements.txt python3 -B run_all.py --figures`. See [README.md](README.md), [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md) and [ENVIRONMENT.txt](ENVIRONMENT.txt).

## Related work
The conjectures and the framework of Rauzy fractals, subtiles and tiling conditions are due to Berthé, Steiner and Thuswaldner and to Arnoux, Berthé, Minervino, Steiner and Thuswaldner. The eigenvalue argument follows the criteria of Cortez, Durand, Host and Maass, of Durand, Frank and Maass, and of Berthé, Cecchi Bernales and Yassawi; unique decomposition uses the recognizability theorem of Berthé, Steiner, Thuswaldner and Yassawi; the smoothing argument is a Fisher-information variant of an idea of Kittle. Arnoux-Rauzy counterexamples (Cassaigne, Ferenczi and Messaoudi) do not apply because their languages are not balanced; the two-letter case is treated by Berthé, Minervino, Steiner and Thuswaldner; Theorem C bears on an open problem on factor balance also studied by Espinoza, Popoli and Stipulanti. No priority claim is made.

## Scope and limits
The two conjectures fail as stated. Their uniform forms (balance with one constant along returns, uniformly contracting finite families) remain theorems of the earlier release, and the schedules here necessarily violate uniformity. Theorem A makes no spectral claim. The schedule of Theorem B is astronomically large and is disclosed as such. Open: the spectral type of the equal-run schedule and of the Theorem A schedule, a spectral counterexample with small parameters, and whether the conjectures hold under the strong local Pisot condition. The programs check finite statements only (identities, exact inequalities and the indexing of the schedule); the theorems rest on the written proofs. Unrefereed candidate.

## Assurance
Internal AI-assisted checking only: a five-role AI-assisted review of the source draft, a verification review of the rewritten paper, proof audits by a second AI system (rectangle argument, spectral argument, rewritten paper), an independent recomputation of all constants, and a clean replay of every check at release. These are AI-assisted checks, not peer review; the proofs are not formalised in a proof assistant. Nobody was contacted. See [REVIEW.md](REVIEW.md) and [RESEARCH_GATES.json](RESEARCH_GATES.json).

## Licences
Text, figures, recorded outputs and documentation: CC0-1.0. Code: MIT (may also be treated as CC0). No third-party code or data is included; figures.py uses NumPy and Matplotlib, installed separately. Fonts embedded in the PDFs keep their own licences (SIL Open Font License for the Computer Modern and AMS fonts; DejaVu licence, licences/DejaVu.txt). See [LICENSE.md](LICENSE.md) and [licences/](licences/). Digests: [SHA256SUMS](SHA256SUMS).
