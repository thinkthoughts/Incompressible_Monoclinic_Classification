# The Stage 056 formalization

**Start here** · [The statement guide](THEOREMS.md) · [The two comparison volumes](../supplements/README.md) · [Runbook](../RUN.md) · [Which paper was audited?](../supplements/EDITIONS.md)

The audit used Lean 4.19.0 and the pinned manifests. It closed the monoclinic classification with one explicit external implication for general necessity. The proposition `Mono.Join.Classification.SmoothIsotropic` expresses the smooth local isotropic result. It occurs as a theorem argument. An axiom scan cannot determine whether a supplied mathematical assumption has been proved elsewhere. The [isotropic project](https://github.com/johndtuesday/Ericksen_Classification) is separate. The connection is by stated hypothesis, and this release makes no joint-build claim.

## What the results cover

Names in the last column start with `Mono.Join.Classification.` unless given in full.

| Manuscript | Direction or condition | Lean entry point |
|---|---|---|
| Theorem 11.2 | Both directions on the fixed ball, with a pressure for each law | `Mono.Join.fortyfour` |
| §12 | Smooth implication taken as an input | `SmoothIsotropic` |
| Theorem 13.1 | Recovery of the nonrigid row uses §12. Sufficiency does not. | `nonrigid_necessary`, `nonrigid_converse` |
| Theorem 14.1 | Same placement and labels, one ball and all subballs | `atlas_on_subballs`, `subballs_atlas` |
| §24 and Theorem 28.1 | Variable opening for rigid strain, then the separate Euclidean statement | `calibrated_angles`, `frame_theorem`, `euclidean_converse` |
| Theorem 32.1 | Each measured component with the force tests and nonzero twist and shear | `Mono.Join.PressureSpin.Ravel.component` |
| §37 | Every particle of the original body | `body_necessary`, `body_converse`, `body_atlas` |

## How to inspect a declaration

1. Find an application in [the 50 comparisons](../paper-lean-map.tsv) or [the 56 selected declarations](selected.tsv). The [type guide](THEOREMS.md) gives their union of 91 names.
2. Decompress [declarations.tsv.gz](declarations.tsv.gz). The file and one-based line locate the source inside `Monoclinic-Lean-056.zip`. Use `registration` as a subject key. The comparison table distinguishes the application from that registration.
3. The same row gives the transcript part and line for each type and declaration print. The theorem rows also give the axiom report and its logical dependencies. A dash means the row is outside the theorem subset. `none` means the theorem’s report listed none.
4. See [the component-by-component notes](../supplements/review/README.md) for hypotheses, proof-body locators and qualifications.

## What the audit established

| Record | Scope |
|---|---|
| [Project graph](evidence/graph.json.gz) and [build receipts](evidence/build.tsv.gz) | 12,499 imported modules completed, including successful retries after 36 failed attempts. The separate audit driver brings the total to 12,500 Lean files. |
| [Ordered evidence](evidence/ordered.tsv.gz) and [summary](evidence/replay.json) | 315 groups. Types and prints for 69,183 public declarations. Axiom reports for 48,810 theorems. The original comparison recorded zero changes to the prior types, prints or logical dependency sets. |
| [Dependency traversal](evidence/kernel.json) | 182,654 safe project roots including private and generated declarations. 247,072 reachable constants. The only logical axioms were `propext`, `Classical.choice` and `Quot.sound`. |
| [Two examples](evidence/examples.log) | The driver also checks two examples of distinct lifts with the same record. They are outside the public ledger. |

The safe logical traversal is distinct from the compiler and runtime inventory. The extended traversal separately records 5,832 runtime-only axioms and 1,486,300 unresolved runtime names. These do not enter the safe logical closure. See `kernel/Scope.md` in the Kernel asset for the precise boundary. The evidence package includes the original compressed traversal and [driver suffix](evidence/Closure.lean.inc).

The public checker verifies the release bytes against the original receipts and checks the ordered transcript contents. The historical input signatures also identify private baseline and working files. Those old files, cache volumes and intermediate checkpoints are unnecessary for the public integrity check. To repeat the historical comparison against each earlier stage one would need the earlier baselines. The original audit, the public evidence check and a fresh execution of Lean are three different operations.

## Distribution

The [source archive](../assets/Monoclinic-Lean-056.zip), [prints](../assets/Monoclinic-Prints-056.zip) and [kernel records](../assets/Monoclinic-Kernel-056.zip) ship in [assets/](../assets/README.md). The [input list](Inputs.sha256) covers all 12,512 source and pin files. The [archive checksums](ASSETS.sha256) cover the three ZIPs. See the [runbook](../RUN.md) for extraction and the optional Linux build. The archived audit used direct Lean compilation. A clean run of the new Lake wrapper remains unverified.

John A. Evans’s original Lean code is licensed under [Apache-2.0](../LICENSES/Apache-2.0.txt). His original documentation and verification records are licensed under [CC BY 4.0](../LICENSES/CC-BY-4.0.txt). Reproduced code keeps its source license. Third-party material retains its own terms and notices. See [licensing and attribution](../LICENSE.md).
