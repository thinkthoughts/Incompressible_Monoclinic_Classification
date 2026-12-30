# RLT-MONOCLINIC-001E-B — SmoothIsotropic bridge

Registered 30 December 2026. **NOT_RUN** (Lean execution and independent review). The paper argument below is a disclosed source-derived proposal, not a blind derivation or a verified Lean result.

## Scope and pins

- Monoclinic Stage 056: `f3ee6f1cbee971b332490dfb650b1ba795d7d4a1`.
- Ericksen: `01f45c0de702b718703aeade8366584ecc1d0c2b`.
- Accepted bounded baseline: candidate `28e7fd4f524c5db15ff266bed321ad9a6712523d`; acceptance record `278b8c1c3897ca1a2f4079d41da89719bcb39432`.
- The baseline established byte identity of the two Statement.lean implementations (SHA-256 `fd5ceaed5b8dea0b762b4064224d451054cf389e02803b7a959dc8613dd0b3bb`) and 2,467 overlapping Ericksen declaration names. Do not import two incompatible copies of the same namespace into one environment.

## Mathematical proposal

Let U₃(c) be the existing `Ericksen.Local.incompressible c`, and define U∞(c) by replacing only the law regularity `ContDiffOn ℝ 3 W Ω` with `ContDiffOn ℝ ∞ W Ω` in that definition. Keep isochoricity, the marked strain, the open invariant domain, the existential pressure and the local differentiability/equilibrium condition unchanged.

Then U₃(c) implies U∞(c) by monotonicity of differentiability. The converse does **not** follow from monotonicity. Instead use the six energies in `Ericksen.Variable.sixTrialEnergy`:

- s, t;
- (s² − t²)/2, st;
- (s³ − 3st²)/6, (3s²t − t³)/6.

They are globally smooth by `six_trial_smooth`. Apply U∞ to each energy with Ω = univ. For each i this yields one pressure on a neighborhood of the marked current point; convert the open-neighborhood formulation into `Ericksen.Local.pressureBalances`. The six-test theorem `incompressible_iff_six_trial_pressures` gives U₃(c) from isochoricity and these six pressure germs. No approximation or extension of arbitrary C³ energies is needed.

Consequently, if the Stage 056 definition is indeed the implication from the same U∞(c) to `listed c`, the precise seam is `Ericksen.Local.necessity ↔ SmoothIsotropic` (or at least its forward implication). Establish the exact theorem against the actual Stage 056 definition before making this claim final. If the definitions differ in any additional way, identify and prove the explicit correspondence or stop with a gap report.

The existing `Ericksen.AppendixJ.Integration.chart_classification` takes `Ericksen.Variable.analyticConstraintInterior` as an explicit hypothesis (the interior regularity assumption associated with Morrey), so the conditional application of that theorem must keep the premise. This bridge does not prove interior regularity. In particular it does not make the whole monoclinic classification unconditional.

## Source references examined before registration

- [Statement.lean](https://github.com/johndtuesday/Ericksen_Classification/blob/01f45c0de702b718703aeade8366584ecc1d0c2b/lean/Ericksen/Statement.lean): Chart, isochoric, incompressible, listed, necessity.
- [NecessityTests.lean](https://github.com/johndtuesday/Ericksen_Classification/blob/01f45c0de702b718703aeade8366584ecc1d0c2b/lean/Ericksen/NecessityTests.lean): pressureBalances is an eventual neighborhood balance.
- [SixConstitutiveGerms.lean](https://github.com/johndtuesday/Ericksen_Classification/blob/01f45c0de702b718703aeade8366584ecc1d0c2b/lean/Ericksen/SixConstitutiveGerms.lean): sixTrialEnergy, six_trial_smooth, six_physical_pressure_germs.
- [SixConstitutiveCriterion.lean](https://github.com/johndtuesday/Ericksen_Classification/blob/01f45c0de702b718703aeade8366584ecc1d0c2b/lean/Ericksen/SixConstitutiveCriterion.lean): incompressible_iff_six_trial_pressures.
- [PaperClassification.lean](https://github.com/johndtuesday/Ericksen_Classification/blob/01f45c0de702b718703aeade8366584ecc1d0c2b/lean-appendix-j/integration/PaperClassification.lean): chart_classification and its explicit interior hypothesis.
- Stage 056 archive: Mechanics/MCJoin/RavelClassification.lean (SmoothIsotropic), Mechanics/MCMechanics/EricksenStatement.lean (shared statement). Baseline interface inventory inspected; exact archived SmoothIsotropic declaration still to be extracted for this stage.

## Required evidence and gates

| Gate | Acceptance condition |
|---|---|
| B01 | Verify both pinned commits and the shared statement digest. Capture the exact Stage 056 definition, its namespace and imports; extract the relevant pressure, domain and placement quantifiers, and identify whether six-trial machinery already exists in the Stage 056 archive. |
| B02 | Seal a statement contract from actual source, including pressure germs, local domains, differentiability, isochoricity and conclusion. Distinguish the regularity conversion from the classification premise. |
| B03 | In the Ericksen environment, prove U∞ ↔ U₃ using existing six-trial equivalence and smoothness; no new axioms, sorry, admit, native_decide or weakening of the existing definitions. |
| B04 | Prove the exact Stage 056 interface implication (equivalence if warranted) in a compatible environment. Do not introduce a copied shadow definition as evidence of matching the actual declaration. If the existing library copies conflict, report and register a separate shared-source/import plan; a standalone lemma remains useful but is not an integrated bridge. |
| B05 | Show how chart_classification supplies the implication conditional on the explicit analyticConstraintInterior premise. Record whether this can be typechecked jointly; if not, mark integration BLOCKED, with the precise missing pieces. |
| B06 | Print theorem types and axiom dependencies, run fresh pinned Lean checks, and report dependency coverage. Controls: detect missing isochoric premise, changing law quantifier/domain or marked point, weakening neighborhood balance to pointwise, omitted interior premise, and deliberately false proof. Controls must assess the statement contract, not presume every modified theorem is false. |
| B07 | Seal developer candidate and evidence, publish reproducible independent VPS instructions, and await reviewer acceptance. OxiLean/Nanoda only as separately quantified compatibility probes; unsupported or unrun is not PASS. |

No full Stage 056 cold build, change to Evans's upstream repositories, or alteration of the sealed 001E-A candidate. New work goes under `rlt/monoclinic-001e-b/` on this dedicated branch. Human mathematical interpretation and physical validation remain distinct. Send John nothing automatically.
