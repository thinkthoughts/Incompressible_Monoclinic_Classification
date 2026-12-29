# Reading the manuscript alongside Lean

Start with the [paper](../release/Monoclinic.pdf). The mechanics and geometry motivate the classification. These notes explain how the formal development reaches the conclusions needed at the next step. A single entry can use several Lean lemmas. Two different questions can also lead to the same declaration.

| Question | Read | Follow up |
|---|---|---|
| How do the tests constrain both labelled fields? | Volume I · [PDF](Volume-I.pdf) · [text](Volume-I.md), pp. 1–8 | §§11–29 and Appendices A–D. See the [44 experiments](../research/laws44.tsv). |
| Can a twisting patch survive? | Volume II · [PDF](Volume-II.pdf) · [text](Volume-II.md), pp. 9–13 | §§30–37 and Appendices E–K. Follow one component through the two different slices. |
| Which hypotheses are in the formal result? | [91 exact type displays](../lean/THEOREMS.md) | Use the [runbook](../RUN.md) to recover the sources and proof bodies. |
| Which calculation supports a printed formula? | [Replay register](../docs/registers/replays.tsv) | The [verification guide](../verification/README.md) identifies the arithmetic, exclusions and scope. |
| Did the manuscript change since the audit? | [Edition comparison](EDITIONS.md) | [689 addresses](edition-map.tsv) · [35 statement blocks](statement-diff.tsv) · [bibliography review](REFERENCES.md) |

The [comparison table](../paper-lean-map.tsv) records the paper key, TeX path and line, printed page, declaration, Lean path and line, formal argument, scope, use and companion page. Its 50 interfaces use 48 distinct declarations. The two deliberate repetitions concern regular layers and straightness. The [complete index](../lean/declarations.tsv.gz) has a different purpose. Its 69,183 registration keys locate a declaration’s original subject area. They do not assert individual equivalence to 69,183 printed claims.

## Where to compare proofs closely

1. **Proposition 11.1 and Theorem 11.2.** The paper motivates the cubic bound by Taylor expansion. Lean expands the 44 tests in the larger monomial list and uses the stronger result first.
2. **Lemma 21.1 and Appendix D.** The formal proofs establish the finiteness and radial obstruction by different eliminations. A Lean success here does not certify the degree table or the two determinants as printed.
3. **Appendix H.** The formal height bound uses one prime after closing the differentiated rows. Check the paper’s numerical tables separately. The final hyperplane is imposed only after differential closure.
4. **Appendices I–K.** Compare a full character with its chart values. The positive lift and return need the same chosen component, even when the coordinates used to take the slices differ. The exclusion at A₀(0) is distinct from the isolated D₀ exclusion.
5. **Theorems 28.1 and 32.1.** The frame is tested throughout its open domain. The force hypotheses in the current Theorem 32.1 make explicit the standing assumption used by the formal argument. The converse for the frame requires only the local drawings.
6. **Theorems 13.1 and 14.1.** General necessity takes the smooth isotropic implication as an explicit hypothesis. The prescribed-family tests, restoration from a geometric row and the converse do not call it. The upstream isotropic work is separate.

## Detailed technical notes

The four [subject reports](review/README.md) are contemporaneous AI-assisted readings of the audited source. They discuss the relevant definitions, exceptions and proof bodies. The [paper proof map](../docs/PROOF_MAP.md) and the [three independent review questions](../docs/registers/appendix_L_review.tsv) remain useful for human review.
