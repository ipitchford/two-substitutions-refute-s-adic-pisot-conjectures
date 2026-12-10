# Record of AI-assisted checking

This file records how the paper was checked. All of the checking was AI-assisted. **It is not peer review.** No human referee has assessed the paper, and the proofs have not been formalised in a proof assistant. The file lists the objections raised and what was done about each.

## What was done

1. **Attempt to break the claim.** The hypotheses of both conjectures were compared line by line with their source texts (arXiv 1410.0331v5 and 2508.16441v2), including the closures in the definitions of the subtiles, the "for every level" clause of the tiling condition, and the future and past versions of the local Pisot condition. Every proof step of the earlier draft was rederived.
2. **Structured review of the earlier draft** in five roles: editor, proofs and reproducibility, domain specialist (substitutions and Rauzy fractals), a reader from outside the field, and a devil's advocate. None reported an error that invalidated a theorem; all asked for substantial changes of exposition.
3. **Proof audits by a second AI system**, asked only for counterexamples and gaps: one on the rectangle argument (Theorem A), one on the spectral argument (Theorem B), and one on the rewritten paper. None found a fatal gap.
4. **Independent recomputation** of all constants with 120-digit arithmetic and exact integers, separate from the certificate that came with the draft: matrix identities, eigenvalue logarithms, the subset-sum table, the lattice covolumes (3.8019... in the plane, 7 in space), the rigidity constant 0.3026... and the parameters of Theorem B.
5. **Rewriting and extension.** The draft and a separate short note were merged into one paper with the elementary proof first. The runs of Theorem A were reduced from 600·8^j and 1000·8^j to 60·8^j and 100·8^j, with a new exact check (`code/theorem_a_constants.py`); 60 is the least multiple of 6 for which the method's inequalities hold. All proofs were rewritten.
6. **Verification review of the rewritten paper**, checking every earlier objection against the new text and recomputing the inequalities of Theorem A at 80 digits.
7. **Computation.** `code/run_all.py` replays all finite checks in a fresh copy and compares them with the recorded outputs.

## Objections and dispositions

### Correctness

| Objection | Disposition |
|---|---|
| The rectangle argument used the upper bounds for the stage-to-stage ratios of the peak multipliers where lower bounds are needed. | The lower bounds are now stated and the margins checked with them (Section 3). |
| The step from finite address sums to points of the closed subtile, in both sources' definitions, was not written out. | Section 3, "From addresses to the subtile", gives the prefix bridge, including the "infinitely many m" clause of the second source. |
| "Area larger than a lattice cell, hence overlap" needs an argument. | Periodisation argument added; it gives a fixed nonzero lattice vector with positive-measure overlap, for subtiles and for Rauzy boxes. The box statement now describes the box as a sheared prism. |
| The planar density was argued inside a longer proof, without uniformity in the conditioning. | Stated as Lemma 6.3, uniform in the exterior data. |
| Joint measurability of the conditional density and the uniform coding radius were assumed. | Both proved (Sections 4 and 7). |
| The peak multipliers of Theorem B were described as decreasing, but they decrease only from some stage on, and the implied constants are enormous. | Corrected and disclosed (Section 5.2 and Section 1.5). |
| Every full address atom must lie in its exterior atom for the cylinder bound. | Stated in Section 7. |
| Notation clashes (constants versus the copy words, a lattice versus an exponent, a polynomial versus an exponent, a Gaussian versus a constant). | Renamed throughout. |
| The figure of sampled subtile points drew the top supertile type with the wrong probabilities. | Corrected in `figures.py`. Because the top levels carry multipliers below 10⁻¹³ and the sampled types coalesce within a few levels, the figure is unchanged. |
| The thresholds 1.445 and 4.002 were rounded in the wrong direction. | Replaced by exact expressions with approximations. |
| "More than 10²⁰ lattice cells" relied on an uncertified covolume. | The abstract now uses the certified bound (more than 10¹⁹). |
| Contraction "rates" do not deteriorate under a change of starting cut; only the constants do. | Wording corrected. |
| The scope of `theorem_a_constants.py` was overstated. | Appendix B states exactly what it checks. |

### Scope and credit

| Objection | Disposition |
|---|---|
| A reader could conclude that every form of the conjecture fails. | The introduction and Section 9.2 say that only the conjectures as stated fail; the uniform forms are theorems of the earlier release, and our schedules necessarily violate uniformity. |
| Theorem A says nothing about the spectrum. | Said explicitly; Remark 3.2 records that the schedule either has a level without pure discrete spectrum or is a counterexample to Conjecture 18.3 of the second source. |
| The strong local Pisot condition (Definition 7.11 of the second source) is not addressed. | Section 2.2 notes that it fails for our schedules and that the conjectures under it remain open. |
| The eigenvalue criterion and recognizability results were not credited. | Credited to Cortez–Durand–Host–Maass, Durand–Frank–Maass, Berthé–Cecchi Bernales–Yassawi and Berthé–Steiner–Thuswaldner–Yassawi. |
| The smoothing argument was presented without its source of ideas. | Described as a Fisher-information variant of an idea of Kittle. |
| Related work was missing: Arnoux–Rauzy counterexamples, the two-letter case, the open problem on factor balance. | Cited (Cassaigne–Ferenczi–Messaoudi; Berthé–Minervino–Steiner–Thuswaldner; Espinoza–Popoli–Stipulanti; Open Problem 18.2 of the second source). |
| The size of the Theorem B construction was understated. | Disclosed in Section 1.5 and Section 5. |
| The status of the earlier Evidence Press release was not stated. | Stated as AI-assisted and not peer reviewed. |

### Open after checking

- The spectral type of the equal-run schedule, and of the schedule of Theorem A.
- Whether the conjectures hold under the strong local Pisot condition.
- A spectral counterexample with small parameters.
