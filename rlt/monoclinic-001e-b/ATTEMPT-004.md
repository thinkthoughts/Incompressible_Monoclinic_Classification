# B05 Appendix J composition — PASS (operator-reported execution)

Operator terminal transcript supplied after the 30 December 2026 candidate. Workspace `rlt-monoclinic-001e-b.LPzPep`, successful evidence directory `dimension-run.XJ4Og4`.

## Scope and pins

- Candidate runner: `509c039db3d6fa11e193e812ee2250d6966dc1c0`; proof: `90af1ec319550c51922d7fe6257319e26ac4ea53`.
- Pinned Ericksen source: `01f45c0de702b718703aeade8366584ecc1d0c2b`; Lean 4.19.0.
- Preflight counted 2,423 main source modules (2,422 objects initially present), 1,666 Appendix J source modules (zero initially present), 21 integration modules. Stage 056 Ravel import scan counted 9,131 source modules with 83 existing objects. Counts are source scans, not Lake job counts.

## Execution history

- Initial run `dimension-run.8z5HaQ` was interrupted after main build; the exit trap printed exit 0, which is not a success receipt.
- `dimension-run.DiPgw9`: AppendixJ.ClaspScalars aborted with deep interpreter recursion and Lean exit 134.
- A targeted retry used a temporary Lake configuration with `weakLeanArgs = ["-s", "131072"]`, preserving the original configuration. ClaspScalars built successfully.
- `dimension-run.RNIX0r`: ClaspProofNodes14 aborted with stack overflow, Lean exit 134.
- All remaining Appendix J targets were retried with the same temporary stack setting and successfully built, including AppendixJ.AnyLabels. These are resource failures, not negative mathematical verdicts.
- Resumed original runner reported B05 APPENDIX J COMPOSITION PASS and exit 0 at `dimension-run.XJ4Og4`.

## Mathematical result

Three new declarations were checked against the actual Appendix J `ordered_paper_dimension` theorem:

| Declaration | Verdict |
|---|---|
| RLT.Monoclinic.ordered_dimension_proved | PASS |
| RLT.Monoclinic.smooth_necessity_of_interior | PASS |
| RLT.Monoclinic.smooth_classification_of_interior | PASS |

All three report exactly `[propext, Classical.choice, Quot.sound]`; no sorryAx. The last printed theorem type is:

```lean
RLT.Monoclinic.smooth_classification_of_interior :
  Ericksen.Variable.analyticConstraintInterior →
    ∀ (c : Ericksen.Local.Chart),
      RLT.Monoclinic.smoothUniversal c ↔ Ericksen.Local.listed c
```

The algebraic dimension input is now discharged by a verified upstream theorem; the analytic interior regularity proposition remains an explicit hypothesis. Together with the earlier five declarations this gives eight bridge declarations checked in the Ericksen-side environment.

## Remaining gates

B03 regularity bridge and B05 Appendix J composition have successful operator-reported executions. B04 actual Stage 056 import/correspondence, B06 contract controls and B07 independent acceptance still remain. No unconditional classification, joint Lean environment or physical validation is claimed. The Stage 056 archive search did not find the named six-test completeness or dimension lemmas; that search does not establish absence of every equivalent result.

This record is based on terminal output, not direct retrieval of VPS files. Retain successful and failed logs, temporary-config receipts, source pins, and an operator-generated SHA-256 archive. Do not count the interrupted exit-0 trap as a pass.
