# Meeting with John A. Evans — RLT research brief

**Dan Hawkley · RLT-FRO · Prepared 31 December 2026 for the week of 4 January 2027**  
Discussion copy; date and location to be agreed. Independent AI-assisted research, not joint authorship or CU endorsement.

## Purpose

Understand how the Ericksen, monoclinic and transversely isotropic investigations connect; show what we have reproduced or formally checked; and agree on a useful next task that supports the mathematics rather than duplicating John's work.

**Opening:** John, thank you for making the manuscripts, verification programs and Lean sources public. I have been following the geometric questions across the successive classifications. RLT's contribution is a repeatable review workflow: preserve the original result, make its exact formal statement and hypotheses inspectable, test the verification procedure, and retain evidence another person can replay. I would particularly like to discuss how the isotropic result can be shared between the projects.

## 1. What we can demonstrate today

| Investigation | Result | Boundary |
|---|---|---|
| Monoclinic PreLean | Baseline: 43 checks passed, 24 calculation groups reproduced. Companion two-page moving-frame argument for spherical exclusion (Theorem A.2). | The Lean spherical result is not the whole classification; the broader intrinsic curvature argument is not fully formalized. |
| Monoclinic Stage 056, 001E-A | Bounded VPS acceptance: 24/24 calculation groups, fresh 83-module cone for Theorem 11.2, byte-identical object digests. All nine audit obligations passed within their registered scope. | Other principal theorems rely on archived upstream evidence; no complete fresh Stage 056 or independent-kernel replay. |
| Ericksen–monoclinic seam, 001E-B | Ten Lean bridge declarations and ten expected control refusals. B07 bounded acceptance compared fresh proofs and controls with three sealed archives (129 files in total). | Original Ravel consumer and full joint library NOT_RUN; reused already-built upstream objects on the same VPS. |
| Transverse PreLean | 001A developer replay: 25/25 records reproduced. 001B strict replay: all 125 registered steps achieved their expected outcomes, including separate rejection, isolation, liveness and sensitivity classes. | T-A08 and T-B11 operator acceptance not yet recorded here; the announced new Lean release is not audited. |

Evidence: [PreLean note](https://github.com/thinkthoughts/Incompressible_Monoclinic_Classification_PreLean/tree/559059627898563df275395f361c882ab58d20a9/rlt/monoclinic-003b) · [Stage 056 audit](https://github.com/thinkthoughts/Incompressible_Monoclinic_Classification/blob/278b8c1c3897ca1a2f4079d41da89719bcb39432/rlt/acceptance/MONOCLINIC-001E-A-VPS-RECORD.md) · [Bridge acceptance](https://github.com/thinkthoughts/Incompressible_Monoclinic_Classification/blob/97d1f03ab2bcc3e3a33c5374fc42a6f304fd67d6/rlt/monoclinic-001e-b/ATTEMPT-007.md) · [Transverse strict replay](https://github.com/thinkthoughts/Incompressible_Transversely_Isotropic_Classification_PreLean/tree/a8e4bcee79cd42b517f5a6347094ea17539c5b77/rlt/TRANSVERSE-001B).

## 2. The most useful shared mathematical result

The general placement-necessity arguments use the isotropic classification. Stage 056 assumes balance for smooth laws, whereas the Ericksen statement tests C³ laws. Monotonicity of regularity proves only one direction. The other uses the six globally smooth polynomial trial energies and the existing six-test completeness theorem. Isochoricity and local pressure germs are retained.

Lean checks the following two results against the actual SmoothIsotropic source definition relocated without rewriting its body:

```lean
RLT.Monoclinic.necessity_iff_stage_smooth :
  Ericksen.Local.necessity ↔
    Mono.Join.Classification.SmoothIsotropic

RLT.Monoclinic.stage_smooth_of_interior :
  Ericksen.Variable.analyticConstraintInterior →
    Mono.Join.Classification.SmoothIsotropic
```

The ordered spectral dimension input is supplied by John's existing Appendix J theorem. Morrey-type interior regularity remains an explicit premise. All ten declarations report only propext, Classical.choice and Quot.sound; no new axiom or sorryAx was introduced. The ten contract controls test exact statement correspondence, not the falsity of every altered proposition.

**Architecture question:** the two releases have a byte-identical shared statement but 2,467 overlapping public Ericksen names. Our isolated relocation eliminates the duplicate declaration for the interface test, but does not establish full joint import compatibility. Would John prefer a shared interface module, a common Ericksen package, or a different organization? We will not launch the remaining large build until we understand his preferred route.

[Shared-source proposal](https://github.com/thinkthoughts/Incompressible_Monoclinic_Classification/blob/ca1debda1f2df02f37c9f374ac1de00d6f424a1c/rlt/monoclinic-001e-b/B04-INTEGRATION-PLAN.md) · [Final custody record](https://github.com/thinkthoughts/Incompressible_Monoclinic_Classification/blob/ca6e006bd19e086647e8c8bd6d58c194e7d14661/rlt/monoclinic-001e-b/B07-EVIDENCE-CUSTODY.md)

## 3. Mathematical conversation — three candidate directions

These are preliminary RLT observations, not accepted new results or priority claims. The detailed companion brief describes the reasoning and symbolic checks.

1. **A.2 and the symmetry classes.** Compare the real moving-frame proof of spherical exclusion with the Stage 056 approach. In the undeformed body, the local meridional, azimuthal and radial fields away from the polar axis appear to pass the individual dyad tests; the coupled oblique test fails. Could that contrast be useful for an orthotropic classification?
2. **Cross-classification consistency.** If transverse readings for selected material directions can be expressed as smooth functions of the monoclinic readings, universality should transfer. The preliminary row-by-row table comparison looks consistent. Is this worth formalizing as a cross-check rather than re-proving the tables independently?
3. **Finite-law redundancy.** The 44-law monoclinic test list has four algebraically dependent square terms by the parallelogram identity. The companion calculation gives a 40-law candidate; no minimality or new Lean theorem is claimed. Would this reduction matter for material design, or is the original redundant list preferable for the proof?

[Detailed transverse/monoclinic mathematical questions and symbolic evidence](https://github.com/thinkthoughts/Incompressible_Transversely_Isotropic_Classification_PreLean/blob/a8e4bcee79cd42b517f5a6347094ea17539c5b77/rlt/evans-meeting/BRIEF.md) (earlier brief; the verification status above supersedes its older status table).

## 4. Suggested agenda (45–60 minutes)

| Time | Question |
|---|---|
| 0–10 min | John's current research priorities and what he found most illuminating in the AI-assisted proofs. |
| 10–25 min | Show the two interface theorem types; discuss shared source ownership and the remaining regularity premise. |
| 25–40 min | A.2 moving frames, transverse/monoclinic comparison, orthotropic directions. Ask which mathematical question is most helpful. |
| 40–50 min | Verification architecture: source pins, actual execution vs stored transcripts, reproducibility, specification fidelity. Offer small tool corrections privately; no upstream PRs without John's preferred route. |
| 50–60 min | Agree on one bounded next task and what counts as success. Ask for the latest transverse Lean commit if available. |

## 5. What we would like to leave with

- John's assessment of the smooth-law interface and how he wants the repositories to share it.
- A preferred next mathematical obligation (e.g. reciprocal A.2 correspondence, cross-classification lemma, or an explicit regularity input).
- His preferred format for documentation corrections, verification harness changes and attribution.
- A pinned transverse Lean release, if he is ready to share it.

**Do not promise:** a complete Stage 056 validation, an unconditional Ericksen classification, verification of physical materials, a proof of Morrey's theorem, or author endorsement. The existing outputs demonstrate a scoped, auditable workflow. John's human interpretation of his mathematics remains central.

Public overview: [RLT-FRO Stage 056 project](https://rlt-fro.now/RLT-MONOCLINIC-LEAN/) · [PreLean project](https://rlt-fro.now/RLT-MONOCLINIC/) · [RLT-RV](https://github.com/thinkthoughts/rlt-rv)
