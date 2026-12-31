# B04 — actual Stage 056 SmoothIsotropic interface

Status: **OPEN / integration blocked on shared-source architecture**. Preflight completed by operator; no new Lean execution in this step. This plan is separate from the accepted baseline and successful standalone B03/B05.

## Observed evidence

- Read-only scanner pin `4fdfe44c0a5e4391c916a58797b94225e7629636`; operator retains `b04-preflight.json` and `b04-preflight.log`.
- Actual module `MCJoin.RavelClassification`: 9,131 source modules in its scanned closure; 83 existing objects and 9,048 missing. This is a source/import scan, not a predicted Lake job count.
- `Mono.Checkpoint.marked_necessity` (21 additional modules beyond Ravel) assumes interior regularity, fixed-invariant classification, and varying-invariant classification.
- `Mono.Checkpoint.geometric_necessity` (35 additional modules) assumes interior regularity plus regular, simple, and double spectral classification inputs.
- `Ericksen.Variable.six_physical_pressure_germs` (9 additional modules) starts from `incompressible c` and obtains six pressures, not the converse. The other surfaced six-law candidates also do not establish the missing converse.
- The original Ericksen `SixConstitutiveCriterion.lean` proves `incompressible_iff_six_trial_pressures` using `RegularConstitutivePrimitive` and `SixTrialGermDensity`; these arguments include critical points and branch boundaries. The B03/B05 proofs already used the actual pinned Ericksen theorem and Appendix J dimension theorem.
- Stage 056 and Ericksen share byte-identical statement source but have 2,467 overlapping public Ericksen names in the baseline inventory. Importing both unmodified libraries into one environment is not a registered safe route. Source searches and archived-type matching are not exhaustive proofs that no alternative Stage-only theorem exists.

## Proposed shared-source route (not yet implemented)

1. Pin both repositories, compare the shared Statement source, extract the actual `SmoothIsotropic` definition and enclosing scope from the pinned Stage 056 archive. Preserve source hashes.
2. In an isolated candidate copy only, relocate the actual declaration to a small standalone interface module. Preserve its fully qualified name, body, quantifiers and dependencies, with imports and scoped notation made explicit as needed. Remove the original declaration from the candidate copy of RavelClassification and import the relocated module there. Require a diff and exactly one declaration in that candidate source tree. Do not alter the upstream releases, accepted baseline, or original extracted source.
3. Check that the relocated module uses the existing shared Statement implementation and can elaborate in the Ericksen environment. Prove the exact equivalence `Ericksen.Local.necessity ↔ Mono.Join.Classification.SmoothIsotropic` using the checked six-test bridge, and conditional `analyticConstraintInterior → Mono.Join.Classification.SmoothIsotropic` using the already-checked Appendix J composition. Keep the explicit hypothesis. Compare printed types and axiom reports; no sorry, new axiom or duplicate definition.
4. A success at step 3 is **relocated-interface verification**, not a fresh check of unmodified Stage 056 or a joint build. For B04 full acceptance, resolve the remaining duplicated-library ownership (common source packaging or deliberate source-level reconciliation) and compile the actual Stage consumer with the interface in one compatible environment. Require source and module identity checks, actual consumer elaboration and controls. Do not silently change definitions, add assumptions or construct lookalike propositions.
5. Register any larger Ravel build separately, with resource limits and acceptance criteria. Do not initiate it merely because the source-level scan succeeded. B06 controls and B07 independent acceptance remain pending.

## Question for John

Would a small shared interface module for the isotropic classification be appropriate for your intended architecture? The smooth-law equivalence and Appendix J composition have checked on the Ericksen side. The shared module would let us connect those results without loading two incompatible copies of the Ericksen namespace. Do you already have a preferred integration or source-sharing strategy?

No author endorsement, physical validation, unconditional classification, or completed joint proof is claimed. No communication sent.
