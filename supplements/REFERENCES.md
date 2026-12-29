# Bibliography and citation checks

The [reference ledger](references.tsv) has one row for each of the 67 numbered entries. It lists the printed pages on which the item is cited, the PDF link count, the external targets in the bibliography, comparison sources and any particular qualification. The two final columns retain the earlier source review’s locators and limitations. [The source guide](../docs/SOURCES.md) explains the role of the major inputs. The [citation inventory](../docs/registers/citation_evidence.tsv) gives TeX line numbers.

## Changes in this edition

| Entry | Adjustment | Evidence |
|---|---|---|
| 9 · Marris and Shiau | Place each DOI next to the work it identifies. The paper occupies pp. 135–160 of volume 36. The correction is in volume 38, p. 406. | [Article](https://doi.org/10.1007/BF00250814) · [Corrigenda](https://doi.org/10.1007/BF00251531) |
| 57 · Ilyashenko and Yakovenko | Use the AMS book DOI. The former author-hosted PDF returned a temporary availability notice. Keep §4 for the normal-form discussion. | [Book](https://doi.org/10.1090/gsm/086) · [Author’s description](https://www.wisdom.weizmann.ac.il/~yakov/book-titlepage.htm) |
| 66 · Teissier | Complete the volume citation with pp. 361–459. Retain the preprint link. | [Author’s citation](https://webusers.imj-prg.fr/~bernard.teissier/documents/Fieldscomplementv2.pdf#page=1) · [Preprint](https://arxiv.org/abs/math/0303200) |

## What a reader can check

Run `python scripts/check_citations.py`. The check compares the source citations with all 133 PDF citation links, verifies the 67 named destinations against the printed entry numbers and matches the 63 distinct bibliography URIs with the TeX. Nine entries have no external link in print. Every entry has a citation. A citation can recur on one line, which explains the smaller count of 130 distinct key and source-line pairs in the review scripts.

The external review uses the available publisher and author pages, preprints, catalogues and secondary bibliographies listed in the ledger. Network availability and direct full-text access vary. This is a source identification and selected passage review. There is no blanket assertion that each link will resolve in every environment, that every cited proof has been rederived, or that the book-level references have been collated line by line.

## Points affecting interpretation

- **[14] and [15].** The link to the [isotropic project](https://github.com/johndtuesday/Ericksen_Classification) is a project link. The archived author copy is identified by a separate digest in the citation inventory. The smooth implication appears as a hypothesis here. The cited regularity theorem belongs to the upstream discussion.
- **[23] and [24].** The [discussion following (6.12)](https://imechanica.egr.uh.edu/sites/default/files/UniversalDeformations_Anisotropic_YaGo21_1.pdf#page=28) first treats zero shear, then imposes a condition for the full family. Section 6.4 of the [later survey](https://doi.org/10.1007/s10659-022-09906-3) revises the list. Section 2.2 of this manuscript keeps the constants of an individual placement fixed.
- **[28].** Proposition 6.2 compares the authors’ two specified material models. The paragraph in §2.2 retains the qualifications about response functions and domains.
- **[38], [45] and [54]–[56].** The coframe comparison concerns the hypotheses of Propositions 3.2 and 5.7. The eight Stacks links use permanent tags. Follow the tags when live chapter numbering changes.
- **[67].** The citation identifies the dated manuscript and its Definition 3.2.1. It supplies context for the construction. The valuation and filtration needed here are part of the paper’s own argument.
