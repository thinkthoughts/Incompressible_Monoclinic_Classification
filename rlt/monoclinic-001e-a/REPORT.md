# Stage 056 of the monoclinic classification: a whole-repository baseline

**RLT-MONOCLINIC-001E-A · developer candidate · 29 December 2026**
Prepared for a discussion between Dan Hawkley (RLT) and John A. Evans. An AI, Claude Opus 5.6, carried out the audit. Independent acceptance and human mathematical review are still to come.

Audited source: [`f3ee6f1c`](https://github.com/johndtuesday/Incompressible_Monoclinic_Classification/tree/f3ee6f1cbee971b332490dfb650b1ba795d7d4a1) of *Universal placement/material layout pairs for incompressible monoclinic solids*.

## The short version

1. **The release is intact and its evidence is consistent.** All 556 manifest entries, three archives and 12,512 source files match their digests. Your public checks and all 24 calculation groups passed here, and the calculation transcripts match the released ones line for line apart from timings.
2. **Theorem 11.2 now has a fresh Lean check.** We compiled its 83 modules from your source with the public Lake wrapper. All 83 object files are identical, byte for byte, to those in your December build receipts. The other main theorems rest on the archived run.
3. **One mathematical assumption separates the formal result from an unconditional classification.** General necessity takes `SmoothIsotropic` as a hypothesis. The converse, the Euclidean frame theorem, the dimension bound and every prescribed-family criterion are free of it.
4. **We found three small corrections, all in documentation or messages.** They leave every proof and theorem count untouched.
5. **The best next question concerns the join with the Ericksen project.** `SmoothIsotropic` differs slightly from the theorem stated there, so the connection needs a lemma of its own.

## What the formalization proves

The setting is one smooth, orientation-preserving, incompressible placement of a body onto a fixed current ball, with two smooth labelled line fields that are oblique everywhere. A pair is *universal* when every smooth law of the eight readings balances with some smooth pressure, chosen law by law.

| Printed result | What Lean states | Uses `SmoothIsotropic` |
|---|---|---|
| **Theorem 11.2**, p. 31 | Universality on the ball ⇔ the 44 listed laws balance | no |
| **Theorem 13.1**, p. 37 | Nonrigid particle: local balance ⇒ an affine or sector row | **yes** |
| | An affine or sector row ⇒ local balance | no |
| | Map already given in one of the six families: exact list of layouts | no |
| **Theorem 14.1**, p. 50 | One ball and all its subballs universal ⇒ an atlas row | **yes** |
| | An atlas row ⇒ one ball that works for every law and subball | no |
| | Rigid placements, both directions | no |
| **Theorem 28.1**, p. 82 | Three force tests ⇔ zero twist, straight normals, level surfaces and local P, Q or R | no |
| **Theorem 32.1**, p. 108 | Each maximal component of the measured closure has dimension at most three, given the force tests and nonzero twist and shear | no |
| **Section 37**, pp. 130–132 | Whole body: universal ⇒ one rigid map, one affine map, or a sector row at every particle | **yes** |
| | Those rows ⇒ universal on the original ball | no |

[CLAIM-MAP.tsv](CLAIM-MAP.tsv) gives the declaration, source line, direction and hypotheses for 20 entries.

**How the argument fits together.** The 44-law theorem turns "every energy" into finitely many force tests. Isotropic energies then select the placement; this is where the outside hypothesis enters. A nonrigid placement is settled family by family. A rigid one is undone, which leaves an orthonormal frame in Euclidean space. For that frame Lean excludes twist in this order: the dimension bound (32.1), a rank bound on five real columns, two infinitesimal similarities (31.1), and their contradiction (30.1). Straight normals follow (29.1), then the planes and cylinders of Theorem 28.1, and last the variable opening.

**Reading the 50 comparisons.** They use 48 distinct declarations, since two are deliberately repeated. Your notes are candid about scope, and four points matter most to a new reader:

- Several proofs take a different route from the page: the 164 monomials, Lemma 21.1 and the radial case of Appendix D. Lean supports the conclusion there; the printed degree table and determinants need their own check.
- `regular_layers` alone does not classify Families 1–4. Its row names the further declarations.
- `grid_excluded` is a consequence of straightness, so the forward argument should be read from the chart construction.
- Theorem 31.1 in Lean needs the rank bound only at the marked point, which is weaker than the printed hypothesis.

The archived audit used the 17 December manuscript. By your edition comparison, 34 of 35 theorem-type blocks are unchanged, and Theorem 32.1 now states the force tests that Lean already required.

## How the repository is built

| Project | Lean files | Lines | Public declarations | Theorems | Role |
|---|---:|---:|---:|---:|---|
| Leaves | 1,006 | 95,746 | 10,373 | 6,218 | Cartesian foundations, layouts, zero-twist geometry |
| Twist | 1,043 | 82,361 | 7,604 | 5,218 | Measured states, transport, similarities |
| Contact | 1,448 | 254,856 | 8,502 | 5,430 | Boundary and dimension algebra |
| Mechanics | 9,003 | 862,336 | 42,704 | 31,944 | Laws, families, assembly and terminal theorems |
| **Total** | **12,500** | **1,295,299** | **69,183** | **48,810** | |

```mermaid
flowchart LR
  L[Leaves] --> T[Twist] --> C[Contact] --> M[Mechanics]
  L --> C
  L --> M
  T --> M
  M --> S["MCJoin.Stage056<br/>9,223 modules"]
  M --> A["Audit.lean<br/>all 12,499 modules"]
  E["Ericksen project<br/>separate"] -. "SmoothIsotropic, by hypothesis" .-> M
```

The four projects are siblings that pin the same Lean 4.19.0, the same mathlib commit and the same eight other packages. The 12,500th file is the audit driver.

**The terminal module covers three quarters of the project.** `MCJoin.Stage056` imports 9,223 modules. Another 3,276 modules, holding 17,736 public declarations and 12,513 theorems, are reached only through the audit driver. A successful `make lean` therefore speaks for the main theorems, and `make lean-full` for the headline counts.

## What the counts mean

We recomputed the counts from the sources and transcripts with a separate parser: 28 comparisons, 27 in agreement.

| Reported | Our result |
|---|---|
| 12,499 modules, 315 groups, 69,183 declarations, 48,810 theorems | Reproduced; all names distinct |
| Axioms `propext`, `Classical.choice`, `Quot.sound` | Reproduced from all 48,810 reports; 788 theorems use none |
| 182,654 safe project roots | Reproduced as rows; **175,044 distinct names** |
| 5,832 runtime-only axioms, 1,486,300 unresolved runtime names | Reproduced as rows, separate from the logical closure |
| 247,072 reachable constants | **Recorded as a number only.** The archive omits the names, so a recount needs a fresh traversal |

### Three small corrections

- **F1. The two examples are inside the public index.** `Mono.Audit.collisionExample` and `distinct_lifts_same_record` occupy rows 153 and 154, and the second is one of the 48,810 theorems. `lean/README.md` and `Scope.md` place them outside, so the sum 69,183 + 2 + 113,469 counts them twice. The additional roots are 113,471 rows.
- **F2. Safe roots are counted once per module.** Lean generated 1,754 equation lemmas in more than one module, which adds 7,610 repeated rows. "182,654 module entries, 175,044 distinct constants" would be exact. The 145,082 theorem constants are also counted per module.
- **F3. One success message is fixed text.** `lean/check.py` prints "247,072 reachable constants" whatever total the evidence holds. In a scratch copy we changed the total consistently to 247,000; the checker passed and still printed 247,072. The repository manifest does catch the change.

## What has to be trusted

**Logic.** The Lean sources outside the driver contain no `sorry`, `native_decide`, new axiom, compiler override or disabled kernel check. They use `decide +kernel` 7,674 times in 2,272 files. That keeps the compiler out of the trusted base and puts heavy computation on the kernel.

**The isotropic premise.** Twelve theorems name `SmoothIsotropic`. A name search understates its reach, because 25 earlier theorems spell out the same implication and 31 more assume other statements that conclude `listed c`. For example, `body_necessary` obtains it through `smooth_rows`. Each of these carries the premise openly in its type.

**Morrey's theorem.** Appendix L places it outside the monoclinic development. That is accurate for the terminal module, where our scan finds no theorem taking it as a premise. Among the other 3,276 modules, 35 older theorems, mostly under `Mono.Checkpoint`, assume `analyticConstraintInterior`. A sentence in the README would help readers of the full index.

**The public checker.** `make evidence` reads saved transcripts and runs no Lean. It refused all seven damaged copies we tried, including a `sorryAx` hidden behind refreshed digests. It also accepts the recorded object digests and build times as given, since the objects are too large to ship. Our probe confirmed 83 of those digests.

## Where fresh verification stands

| Evidence | Coverage |
|---|---|
| Archived run, contents rechecked | all 69,183 public declarations |
| Fresh Lean 4.19.0 build | 83 modules; 638 public declarations; 457 theorems, among them Theorem 11.2 |
| Fresh output against the archive | 638 of 638 types and proof prints and 457 of 457 axiom reports identical |
| Two other kernels (Nanoda, OxiLean) | Lemma 11.3 and three small declarations accepted; a deliberately false variant rejected by both |

The public `lean-cache` step and a targeted Lake build both worked unmodified, which is a first partial rehearsal of the reproduction path you list as unverified.

**Cost of the rest, from your receipts:** 65 CPU-hours for all modules and 37 for the terminal module, 12.4 GB of project objects, up to 6.4 GB of memory for one compiler process. The longest dependency chain alone takes about 2.5 hours, so extra cores stop helping at that point. The receipts also show 36 attempts killed with signal 9, each followed by a success; memory pressure is the likely cause.

## Questions for our conversation

1. **How should the two projects meet?** Stage 056 copies the Ericksen statement file exactly. However, `SmoothIsotropic` assumes balance only for *smooth* laws, while the Ericksen theorem assumes it for every *C³* law, so the hypothesis here is the stronger implication. The Ericksen project's six-energy criterion uses smooth polynomials and looks like the natural bridge. Has that lemma been written? By our reading it is short; we have not proved it.
2. **What would a joint build look like?** All 2,467 public `Ericksen.*` names in Stage 056 also occur in the Ericksen project. Importing both needs one copy removed or renamed.
3. **What do the three open questions of Appendix L.5 now ask?** Lean proves the statements it encodes for tilt rates, the pressure grid and the component bound. We take the open part to be the printed arguments and the match between statements. Is that your intention?
4. **Which printed argument would you most like a human expert to read first?** The boundary analysis of Appendices H–K carries the most formal machinery and the least independent reading.
5. **Are the 3,276 modules outside the terminal module meant as a permanent record,** or could a smaller release hold only what the theorems use?

## Limits of this audit

- The mathematical map is an AI reading of definitions, types and printed claims. Whether each formal statement says what a mechanician intends is a judgement for people.
- Theorems 13.1, 14.1, 28.1 and 32.1 have no fresh kernel check from us. The full cold build was outside this assignment.
- Mathlib objects came from the public cache.
- `make exact` was left unrun: this machine has TeX Live 2023, while the record uses the Debian 13 TeX release.
- The premise inventory searches displayed types for named and isotropic assumptions. It is a guide for reading, and other kinds of hypothesis could escape it.
- The audit makes no comparison with RLT's Theorem A.2 note, and implies no endorsement, joint authorship or affiliation.

Details: [RESULTS.json](RESULTS.json) · [INVENTORY.json](INVENTORY.json) · [evidence](evidence) · [replay and next stages](HANDOFF.md)

Quotations and theorem statements are adapted from John A. Evans's work, [CC BY 4.0](../../LICENSES/CC-BY-4.0.txt).
