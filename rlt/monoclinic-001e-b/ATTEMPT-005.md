# B04 relocated interface — PASS (operator-reported execution)

Candidate: `8f953e130993674b5bc294119d5f782175c6363e`. Evidence directory: `b04-relocated.5GR5QF`. The operator supplied terminal output ending in `B04 RELOCATED INTERFACE PASS (original Ravel consumer NOT_RUN; joint integration, B06/B07 OPEN)`, exit 0.

The runner compared the original declaration with the pinned tracked archive, checked the shared Statement source digest, created an isolated candidate copy of RavelClassification with its original definition relocated to a small interface module, and used an import-only adapter to the existing Ericksen Statement. It re-elaborated the three earlier B03/B05 bridge files against the existing upstream cone; it did not reload a second library containing duplicate Ericksen declarations. The two following new theorems were printed:

```lean
theorem RLT.Monoclinic.necessity_iff_stage_smooth :
    Ericksen.Local.necessity ↔ Mono.Join.Classification.SmoothIsotropic :=
  RLT.Monoclinic.necessity_iff_smooth

theorem RLT.Monoclinic.stage_smooth_of_interior :
    Ericksen.Variable.analyticConstraintInterior →
      Mono.Join.Classification.SmoothIsotropic :=
  fun morrey => RLT.Monoclinic.smooth_necessity_of_interior morrey
```

Both report exactly `[propext, Classical.choice, Quot.sound]`. The runner's success condition also requires the same axiom reports for all eight preceding declarations, no prohibited diagnostics, unchanged selected B05 dependency-object digests and clean tracked upstream sources. The operator's terminal output confirms the two previous object digest checks and final success message.

**Scope:** ten bridge declarations checked in the compatible relocated-interface environment. The definition was relocated from the actual pinned Stage 056 source without rewriting its body, rather than supplied as a separately restated proposition. The original Stage 056 Ravel consumer was not built or checked with the shared module; joint-library ownership and full B04 acceptance remain open. The analytic interior regularity proposition remains an explicit hypothesis, not a new axiom. No unconditional classification or physical validation is asserted.

The report and verdict are based on supplied terminal output; the assistant has not independently retrieved or rehashed the underlying logs or candidate source. Preserve the relocation receipt and patch, all logs and the candidate pin. B06 contract controls and B07 independent acceptance remain open.
