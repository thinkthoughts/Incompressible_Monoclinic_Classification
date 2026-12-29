# Universal placement/material layout pairs for incompressible monoclinic solids

**John A. Evans**  
Ann and H.J. Smead Department of Aerospace Engineering Sciences  
University of Colorado Boulder · [john.a.evans@colorado.edu](mailto:john.a.evans@colorado.edu)

**[Read the manuscript](release/Monoclinic.pdf)** · **[Explore the interactive Monoclinic Deformation Atlas](https://monoclinic-deformation-atlas.leapingmedal8.chatgpt.site)** · **[Compare the paper and Lean](supplements/README.md)**

At each particle of an elastic body, draw two lines meeting at an oblique angle. Bend the body, twist it, or leave every particle where it is. **Which markings allow that same placement to be an equilibrium for every stored energy in the class?**

The body is incompressible and free of body forces. Each law uses one smooth function of eight scalar arguments throughout the body. The balancing pressure may depend on the law. The two labelled material lines and their angle may vary with position.

**Working manuscript · 28 December 2026 · Stage 056.** [Theorem 14.1 and Table 10](release/Monoclinic.pdf#page=54) give the proposed local classification. The [Lean formalization](lean/README.md) uses the smooth isotropic implication of §12 for necessity when the placement is unknown. [Appendix L.5](release/Monoclinic.pdf#page=342) gives the scope of the Stage 056 audit. Independent mathematical review is pending. The [computational checks](docs/CHECKS.md) cover specified steps of the argument.

## One cylinder, two choices of material plane

[![Figure 25. A marked horizontal patch before and after logarithmic shear. In the end views a radial ray becomes a spiral.](docs/images/family-5.png)](https://monoclinic-deformation-atlas.leapingmedal8.chatgpt.site)

*[Figure 25, p. 46](release/Monoclinic.pdf#page=50). Follow the gold ray from left to right. The teal and rust arrows mark the two lines at the same particle.*

Open **Family 5** in the [atlas](https://monoclinic-deformation-atlas.leapingmedal8.chatgpt.site). Start with **Nonzero logarithmic shear**. Both lines lie in a horizontal plane. Now select **Exact zero log**. The horizontal layout still works. A second choice appears, with both lines tangent to coaxial cylinders. [Figure 26, p. 47](release/Monoclinic.pdf#page=51) shows those cylinders rolled out flat. The nonaffine example keeps $M^2\ne 1$ as the shear $K$ goes to zero.

## What if every particle stays put?

At the identity, no stretch singles out a direction. Fix the angle between the lines and choose local unit representatives $N_1,N_2$. For each vector and for their sum, take the divergence of its dyadic square. Each resulting force must be a pressure gradient. Locally this amounts to three curl tests.

```math
\mathrm{curl}\thinspace \mathrm{div}(a\otimes a)=0,
\qquad a\in\lbrace N_1,N_2,N_1+N_2\rbrace.
```

Must the planes spanned by the two lines fit together into surfaces? Must their normals follow straight lines? [Theorem 28.1, p. 82](release/Monoclinic.pdf#page=86) gives the proposed answer. Compare its three orthonormal frames with the actual oblique markings in [Figure 27, p. 49](release/Monoclinic.pdf#page=53). Restoring a variable angle requires a further argument on [p. 131](release/Monoclinic.pdf#page=135).

## Where to begin

Pages below use the printed numbering. The PDF has four Roman-numbered preface pages after the contents. If a viewer ignores a page link, use the printed number or the PDF outline.

| I want to understand… | Start here |
|---|---|
| How this problem grew out of Ericksen’s problem | [Preface](release/Monoclinic.pdf#page=6), pp. i–iv, and [concluding remarks](release/Monoclinic.pdf#page=344), pp. 340–342 |
| Why 44 fixed laws suffice | [Theorem 11.2 with a notation key](research/Monoclinic_44_Laws.pdf), pp. 31–34, and the [44 laws](research/laws44.tsv). The paper makes no claim of minimality. |
| Which markings go with each placement | [Part II](release/Monoclinic.pdf#page=39), pp. 35–50. For a rotating pair under constant strain, see [Figure 36](release/Monoclinic.pdf#page=71). |
| How geometry and algebra work together | [The two twist cases](release/Monoclinic.pdf#page=90), pp. 86–103, and [Figure 69](release/Monoclinic.pdf#page=115), p. 111, comparing three dimension arguments |
| Which inferences need scrutiny | [Appendix L.5, p. 339](release/Monoclinic.pdf#page=343), the [proof map](docs/PROOF_MAP.md) and the [three review questions](docs/registers/appendix_L_review.tsv) |

## Where the formal and written proofs differ

The paper is the main account of the argument. The [reader’s guide](supplements/README.md) starts with the printed proof and asks what is needed next. For example, the paper explains the 164 monomials by Taylor expansion. Lean first proves the sharper 44-law result and then expands those laws in the larger list. At the far end of the proof, two characters can have the same measured values. The distinction matters when following a component from Appendix I to Appendix J.

| To explore | Open |
|---|---|
| Finite tests, the placement families and the geometry of the leaves | Volume I · [PDF](supplements/Volume-I.pdf) · [text](supplements/Volume-I.md) |
| Twist, the two slices, the last contact and the return to the body | Volume II · [PDF](supplements/Volume-II.pdf) · [text](supplements/Volume-II.md) |
| A specific printed result | [50 comparisons](paper-lean-map.tsv) · [exact Lean types](lean/THEOREMS.md) · [paper proof map](docs/PROOF_MAP.md) |
| All 69,183 public declarations, including 48,810 theorems | [Compressed declaration index](lean/declarations.tsv.gz) · [what the audit checked](lean/README.md) |
| The original paper proof and references | [Review questions](docs/REVIEW.md) · [reference review](supplements/REFERENCES.md) · [edition comparison](supplements/EDITIONS.md) |

The fixed-ball 44-law equivalence, prescribed-family criteria, Euclidean frame result, calibrated rigid criterion and sufficiency are independent of the smooth isotropic input. The general necessity argument uses it to recover a placement family. Morrey’s theorem belongs to the upstream isotropic discussion. The formal audit does not replace independent review of the printed proofs.

## Earlier work and authorship

The constitutive class includes the isotropic laws. That observation brings the six families of [Ericksen’s problem](https://github.com/johndtuesday/Ericksen_Classification) into the argument. Section 12 specifies the imported result. The additional force equations determine which material layouts each placement supports.

Section 2 discusses [Jingbei Bai’s work on Ericksen’s problem](https://mechanicsarxiv.org/index.php/engineering/preprint/view/155), the anisotropic program of [Arash Yavari and Alain Goriely](https://doi.org/10.1016/j.jmps.2021.104598), the role of material symmetry and the later treatment of Family 5. The [source guide](docs/SOURCES.md) locates the inputs.

John A. Evans directed the investigation and wrote the [preface](paper/preface.tex) and [concluding remarks](paper/concluding-remarks.tex). ChatGPT contributed to the mathematical arguments, computations, diagrams and exposition and drafted the main manuscript under his direction. The preface describes the role of human understanding in the choice of proof strategy.

## Reproduce the work

The [runbook](RUN.md) covers the paper build, calculations, archived checks and fresh Lean execution. **All three [Lean archives](assets/README.md) are included in this repository.** A clone or a complete source download includes the [source](assets/Monoclinic-Lean-056.zip), [transcripts](assets/Monoclinic-Prints-056.zip) and [dependency traversal](assets/Monoclinic-Kernel-056.zip). Leave the three ZIPs compressed in `assets/`. Their [SHA-256 checksums](lean/ASSETS.sha256) identify the audited files.

Use Python 3.12 with assertions enabled and GNU Make. From the repository root, verify a fresh copy before regenerating files.

~~~sh
make manifest
python -m pip install -r requirements.txt
make review
make check
~~~

[Build and verification instructions](docs/CHECKS.md) cover TeX, C++17 and the individual commands. Use `make exact` to reproduce the 350-page [manuscript](paper/Monoclinic.tex) and verify its SHA-256 digest. Use `make paper` for a revised manuscript, `make preview` for the image above and `make replay` for all 24 calculation groups. The [verification register](docs/registers/replays.tsv) explains how each calculation enters the argument.

For the complete calculation run use `make verify-full`. Use `make lean-source` to check the source ZIP or `make lean-unpack` to extract the four projects. To check the archived transcripts and dependency records without installing Lean, run `python -m pip install -r lean/requirements.txt` followed by `make evidence`. See [fresh Lean build instructions](RUN.md) before attempting `make lean` or `make lean-full`.

## Citation, reuse and corrections

Please cite John A. Evans, *Universal placement/material layout pairs for incompressible monoclinic solids*, identifying the date or commit and the verification status of that version. See [CITATION.cff](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the author’s original scholarly work, illustrations, documentation and verification records. [Apache-2.0](LICENSES/Apache-2.0.txt) covers his original software, including the Lean code. Third-party terms remain in force. See [licensing and attribution](LICENSE.md) for the scope of each grant.

Corrections and references to related work are welcome at [john.a.evans@colorado.edu](mailto:john.a.evans@colorado.edu). Please include the version, printed page and the precise inference or hypothesis at issue. The [source index](docs/registers/current_statements.tsv) maps printed results to LaTeX labels and lines.
