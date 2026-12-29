# Which edition was checked?

The formal audit MC056-20261227 used the 17 December 2026 manuscript. The repository presents the 28 December edition with the revised title, three bibliography adjustments and clarifications in the preface and §1.1. The Lean ZIP supplies exactly the source bytes in the audited input list. The earlier archive and the current paper have distinct identities.

| Item | SHA-256 |
|---|---|
| Audited manuscript ZIP | `8563deff3df18e17670ad32081dfe71f8322bc240995e9e3c4d36ec2b464a29f` |
| Audited PDF, 347 pages | `488561276075961efece84648b95804b71143f53b16726ab1d7b901065bbe441` |
| 28 December revision 2 PDF, 350 pages | `59c917d35f728be40c2df1d56fd1964c12f1b4f55bab7b63af95276b950c9692` |
| First release candidate, 350 pages | `31432827a34516fa6d7739f0f6fbc9d8e82ee589ad0f15fb6d7656a36bf1e73a` |
| Second release candidate, revised title, 350 pages | `b237ab92da2ec184944e768a157a0f79c7274e0bfdef6d801ff02e3acf4e57e3` |
| Third release candidate, 350 pages | `0703068685e1d2c3a5a8fd1d5c495631d2c5fda58504e253f87060bac700400f` |
| [Current PDF](../release/Monoclinic.pdf), 350 pages | `66aaa620e6f422c7701e2aa3cc75f8565386f169c34b37cbac4f500a74b7b5c7` |
| [Audited input inventory](../lean/Inputs.sha256) | `cbfe34bf3059f47bad9893922e2c0cb29621833a64e0a7909fc25f03c51588dd` |

## From the audited edition to 28 December

The [crosswalk](edition-map.tsv) retains all 689 keys and their printed addresses. Use the current page and line columns for navigation. The [statement comparison](statement-diff.tsv) covers 35 literal theorem, lemma and proposition environments in the section and appendix sources. It hashes each complete environment as UTF-8, from the opening backslash through the closing brace. Of the 35 blocks, 34 agree byte for byte.

In [Theorem 32.1](../release/Monoclinic.pdf#page=112) the current statement expressly requires a frame satisfying the three force conditions of Theorem 28.1. The earlier statement referred to a hypothetical frame in the setting of §31. The [Twist review](review/Twist.md) explains why omitting the tests from a standalone reading changes the truth of the claim. The audited Lean theorem already requires the tests.

The newer bookends, closing diagram, description of Family 5, verification account and related layout changes are editorial differences. The source comparison above concerns the labelled addresses and the stated block classes. It does not equate every sentence, representation or proof route.

## From revision 2 to the first release candidate

The three [bibliography](../paper/references.tex) adjustments affected printed pp. 343, 345 and 346. See the [reference review](REFERENCES.md).

## Revised title

The second release candidate introduced the title *Universal placement/material layout pairs for incompressible monoclinic solids* without a subtitle. Compared with the first release candidate, only the page-content stream of page 1 changed. The new PDF has the same abstract, 350 pages, 513 outline entries and 1,297 named destinations. The two manuscript editions share the same mathematics and Lean evidence. The title in the 44-law reading key also matches the manuscript. No historical PDF credentials are included in this distribution.

## Placement-material layout pairs

The third release candidate added a sentence to the first paragraph of the human author’s preface and combined two sentences in §1.1 to name the pair explicitly. Each law may have its own pressure field. Compared with the second release candidate, only the page contents on pp. i–iv and 6–8 changed. All 689 labelled addresses remain the same. The Lean source and audit evidence are unchanged.

## Preface wording

The fourth release candidate revises two sentence openings in the human author’s preface. Only pp. ii and iv changed from the third release candidate. All 1,297 named destinations and 2,076 link targets agree. The manuscript retains its 28 December build date.
