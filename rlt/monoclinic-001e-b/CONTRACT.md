# B01–B02 · interface statement contract

Date: 30 December 2026. Source inspection (operator terminal output; no Lean execution).

- Stage 056 actual declaration: `Mono.Join.Classification.SmoothIsotropic`, `Mechanics/MCJoin/RavelClassification.lean:350`.
- Its body is `∀ c : Ericksen.Local.Chart, Ericksen.Local.isochoric c → (∀ Ω W, IsOpen Ω → marked strain ∈ Ω → ContDiffOn ℝ ∞ W Ω → ∃ p, near c.target (c.place c.base).coords (fun y => strain ∈ Ω ∧ DifferentiableAt ℝ p y ∧ ∀ j, divergence (elastic c W) y j = fderiv ℝ p y (basisVector j))) → Ericksen.Local.listed c`.
- The pinned Ericksen `Ericksen.Local.incompressible` has exactly the same local law predicate, with `3` in place of `∞`, paired with `isochoric c`.
- The prior baseline established byte-identical shared statement files. Before integration the exact Lean type must be confirmed with `#print` and the theorem proved against the actual Stage 056 declaration, not a shadow.
- Stage 056 `MCMechanics/IsoPhysical.lean:155` includes `six_trial_smooth`, and line 168 includes `six_physical_pressure_germs`. Search for the exact name `incompressible_iff_six_trial_pressures` in the Stage 056 archive returned no hit; this is not proof that no equivalent theorem exists.
- `MCMechanics/SixForward.lean:13` has `of_six_classification`, but its full six-classification equivalence is a hypothesis, not a proof of that equivalence. Do not substitute this for the six-test completeness theorem.
- The pinned Ericksen source supplies `Ericksen.Variable.incompressible_iff_six_trial_pressures` and `Ericksen.Variable.six_trial_smooth`. Use these for a standalone regularity bridge, retaining the exact marked point, open invariant domain, neighborhood pressure, isochoricity and listed conclusion.
- `chart_classification` remains conditional on `analyticConstraintInterior`. The standalone bridge may establish regularity equivalence without that premise; the classification application may not silently discard it.

B01 and B02 source findings are recorded, but runtime locks and actual Stage typecheck remain pending. B03 candidate proceeds in the pinned Ericksen environment; B04/B05 joint integration and all verification/controls remain NOT_RUN.