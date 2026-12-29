# Reproducing the manuscript and its calculations

The [proof map](PROOF_MAP.md) separates the 44-law theorem, the classification for nonrigid placements and the Euclidean frame theorem. The [review guide](REVIEW.md) identifies the implications to check on paper.

## Status on 28 December 2026

* **Mathematics.** Independent review is pending. [Page 339](../release/Monoclinic.pdf#page=343) asks about rotation in a repeated eigenspace, drift of a pressure grid between surfaces, and selection of the correct component and branch in the dimension estimate. The [review ledger](registers/appendix_L_review.tsv) traces all three questions.
* **Computations.** All 31 top-level commands in 24 groups were run successfully. The [run register](registers/replay_runs.tsv) gives exit counts and SHA-256 digests for the [transcripts](replays). The [calculation register](registers/replays.tsv) has 55 rows because three of the commands run collections of individual checks. It identifies the mathematical use and limitations of each calculation. The [44-law checks](../research/checks.txt) were run separately.
* **Formalization.** The [declaration order](registers/declaration_plan.tsv) and [contact ledger](registers/contact_ledger.tsv) record the original plan. The [Stage 056 Lean development](../lean/README.md) proves the monoclinic results with the smooth local [isotropic input](https://github.com/johndtuesday/Ericksen_Classification) as an explicit hypothesis for general necessity. See [Appendix L.5](../release/Monoclinic.pdf#page=342). Its audit used the 17 December manuscript. Retain that edition for the original manuscript fingerprint checks. The 28 December revision makes the standing force hypotheses explicit in Theorem 32.1 and updates the bookends, §2.2 and verification text.
* **Manuscript.** A [clean rebuild](checks/rebuild.txt) reproduced all 350 pages and the full PDF byte for byte. Before packaging, the direct pdfLaTeX output matched the revised PDF in [text, graphics and links](checks/pages.txt). The [PDF audit](checks/pdf.txt) covers margins, float placement and destinations. The [author text checks](checks/bookends.txt) verify the addition to the opening paragraph, the revised wording on pp. ii and iv and the definition in §1.1. The cover, PDF properties, citation and 44-law reading key use the revised title. The preface joins the question to its surrounding paragraphs. The closing remarks and diagram match the 27 December sources. The compiler reported six underfull boxes and disabled shell escape. There were no unresolved references or overfull boxes.

## First run

Use Python 3.12 with assertions enabled and GNU Make. From the repository root, check an untouched copy before rebuilding. The [manifest](../SHA256SUMS) covers every distributed file except itself. Locally created files are ignored.

~~~sh
make manifest
python -m pip install -r requirements.txt
make review
~~~

`make review` checks the supplied PDF, internal navigation, source and calculation registers, selected mathematical identities and the 44 laws. It reads the recorded replay results. Use `make replay` to perform the calculations again. The [Makefile](../Makefile) lists the individual commands. The [workflow](../.github/workflows/review.yml) runs the review, a selected replay and the manuscript build.

## Replay the finite calculations

Some checks require a C++17 compiler. Each replay group uses a temporary copy of the inputs. Up to three groups run concurrently. Logs go to `verification/replays/`, separate from the release transcripts. Timings can differ between runs.

| Goal | Command |
|---|---|
| Check inclination and both resultants for Lemma 21.1 | `python scripts/replay.py fibre` |
| Review and run the selected symbolic group | `make check` |
| Run the other two collections of short checks | `python scripts/replay.py supplement lines` |
| Reconstruct inputs for the final contact | `python scripts/replay.py U-sources` |
| Run all 24 groups | `make replay` |

The [replay guide](../verification/README.md) and [Appendix L](../paper/appendices/L.tex) explain the scope of the finite calculations. A successful exit records that the programmed checks passed. For example, a nonzero minor over a suitable prime field still requires a denominator check before it can give a rank bound in characteristic zero.

## Build and compare

Install pdfLaTeX, Latin Modern, TikZ and the packages in [preamble.tex](../paper/preamble.tex). See the [build environment](build/environment.txt) and the package list in the workflow. The layout checks assume the supplied pagination, which can vary with the TeX installation.

~~~sh
make exact
python scripts/reader_audit.py
python scripts/handout.py
python scripts/layout_report.py
~~~

The first command compiles [the article](../paper/Monoclinic.tex) from the supplied vector drawings and updates the source registers. The remaining commands refresh the page and sentence records, the [44-law excerpt](../research/Monoclinic_44_Laws.pdf) and the [layout review](Monoclinic_Layout.pdf). To regenerate the drawings, use `make figures` before `make paper`. Use `make preview` to render the README illustration from Figure 25.

### Reproduce the 28 December PDF

Run `make exact` with the recorded [build environment](build/environment.txt) and the supplied drawings. The build works with an empty `release/` directory. The expected SHA-256 of `release/Monoclinic.pdf` is `66aaa620e6f422c7701e2aa3cc75f8565386f169c34b37cbac4f500a74b7b5c7`.

The raw typesetting is available in `build/Monoclinic-pdflatex.pdf`. The [build script](../scripts/build.py) fixes the release time. The [release writer](../scripts/release_pdf.py) derives the PDF trailer ID from the file contents to remove dependence on the build directory. The historical PDF’s credentials are excluded from this distribution. A different TeX distribution or a source change can produce a different file. In that case `make exact` stops before replacing the release. Use `make paper` for ordinary revisions.

To compare with an independent copy of the reference, run `python scripts/compare_pages.py /path/to/reference.pdf` after compilation. To compare artwork and pages across two builds, run `python scripts/compare_render.py /path/to/second/copy`. The Edition 21 and 22 comparison tables preserve historical addresses. The [current register](registers/current_statements.tsv) gives the revised page and line numbers.

The update includes the fixed-pattern comparison in §30.1 and related passages. In Appendix D.8 on printed page 151, [line 187](../paper/appendices/D.tex#L187) now reads $Es/s=1/s-b$, as in the reference PDF.

For figure checks, run `make audit-figures`, `python scripts/check_labels.py` and `python scripts/check_ink.py`. The last two screen for possible intersections. The [clearance register](registers/figure_clearance.tsv) records the interpretation of those flags.

## Finding a result

Look up the printed number, TeX key, source line and PDF destination in [current_statements.tsv](registers/current_statements.tsv). The [source guide](SOURCES.md) explains the [citation register](registers/citation_evidence.tsv). Edition numbers in historical comparison tables refer to the inputs used for those comparisons.
