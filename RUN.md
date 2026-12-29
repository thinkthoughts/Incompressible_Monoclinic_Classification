# Reproducing the checks

Choose the check that answers your question. The paper and reader guides open without Lean. The files below belong to **Stage 056**. The repository includes all three [Lean archives](assets/README.md). Leave them compressed in `assets/`.

## 1 · Repository and manuscript

Use Python 3.12 with assertions enabled, GNU Make, a C++17 compiler and the [recorded TeX environment](docs/build/environment.txt) for exact typesetting. Run from the repository root, with paths as supplied.

~~~sh
make manifest
python -m pip install -r requirements.txt
make review
make check
make verify-full
make exact
~~~

`make review` checks the PDF, citations, paper registers, editorial crosswalks, 44 laws and the formal index. `make check` adds the selected symbolic calculation. `make verify-full` covers the review and all 24 calculation groups, including 31 top-level commands. `make exact` compares the rebuilt release file to its expected SHA-256. Use `make paper` for intentional manuscript revisions. See [details and troubleshooting](docs/CHECKS.md) and the [calculation guide](verification/README.md). Check an untouched manifest before running commands that regenerate registers.

## 2 · Source integrity and evidence, without a Lean installation

The three archives are ready to use after cloning or extracting the repository. The [repository manifest](SHA256SUMS) covers them along with the other files. The [archive checksums](lean/ASSETS.sha256) also let you check the ZIPs separately. For an alternate location, pass `ASSETS=/absolute/path` on the Make command line.

| Companion | Use | Required by |
|---|---|---|
| `Monoclinic-Lean-056.zip` | 12,500 Lean files and 12 pins or configuration files. Four sibling projects. | `lean-source`, `lean-unpack`, `evidence` and the build targets |
| `Monoclinic-Prints-056.zip` | All 315 compressed type, declaration and axiom transcripts with exit receipts | `evidence` |
| `Monoclinic-Kernel-056.zip` | Compressed traversal, kernel receipt, scope and runtime notes | `evidence` |

~~~sh
make lean-index
make lean-source
python -m pip install -r lean/requirements.txt
make evidence
make lean-unpack
~~~

The index is usable without any ZIP. The source check verifies the exact file set, every digest, imports, command order and partition hashes. The evidence check streams the original transcripts and closure evidence. It checks each type and print hash, the logical axiom lists, transcript byte digest and the safe traversal’s module counts, public coverage, total and axiom union. See [scope and limits](lean/README.md). These checks read evidence from the audited execution. They do not invoke Lean.

Extraction writes to `build/lean056/`. All four projects must remain siblings. To look up a name without unpacking, decompress [the public index](lean/declarations.tsv.gz) or open the [selected types](lean/THEOREMS.md). For example, on Linux use

~~~sh
gzip -dc lean/declarations.tsv.gz | grep -F 'Mono.Join.Classification.subballs_atlas'
~~~

The part and line columns address `transcripts/NNN.zst` inside the Prints asset. Extract the desired member with a ZIP reader, then use a Zstandard reader. Type, print and axiom lines are one-based within that part.

## 3 · Rebuild with Lean

Use 64-bit Linux, Git, elan with its shims on PATH, a C/C++ toolchain and network access to the pinned dependencies. The sources request `leanprover/lean4:v4.19.0`. Mathlib is pinned at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Leave the Lake manifests in place. Do not run `lake update` for this reproduction.

The clean audit used direct Lean compilation with pinned dependencies. The new Lake wrapper below is a proposed public reproduction path. A cold run of that wrapper has not been certified. The recorded successful project objects alone total 12,411,333,072 bytes before the toolchain, dependencies, temporary files or logs. The closure run recorded a peak process RSS of 6,778,008 KiB. Provision generous additional disk and RAM. The historical numbers are not minimum system requirements.

~~~sh
make lean-unpack
make lean-cache
make lean
make lean-full
~~~

The cache step is optional. On a new extraction it points three package caches to Leaves using relative symlinks, then fetches the specified mathlib modules. Skip it for pre-existing independent caches. The build defaults to one Lean thread. `make lean` builds the terminal entry point in stages through `MCJoin.Stage056`. The separate `make lean-full` target also builds every import of `Mechanics/Audit.lean` and runs the exact 315 query partitions and the closure driver. Some earlier entry points are outside the terminal module. A successful terminal build alone cannot certify them.

Outputs go to `build/lean-output/`. Successful processes report each group as it finishes and end with a dependency file called `closure.tsv`. This execution produces fresh outputs. The archived evidence comparison uses the separate `make evidence` target. To repeat just the terminal build after extraction, use `(cd build/lean056/Mechanics && lake build MCJoin.Stage056)`.

Lake can reuse unchanged compiled objects after an interruption. The full query loop restarts at part 1. If an input differs, preserve the edited tree separately and unpack a clean copy. Keep local caches and logs outside version control. A failed digest or a missing asset is an error. File hashes alone do not authenticate a publisher.

## 4 · GitHub workflows

The [routine workflow](.github/workflows/review.yml) checks the distributed files, selected calculations, archived Lean evidence and paper build. The [manual workflow](.github/workflows/full.yml) runs all manuscript calculation groups and checks the archived Lean evidence from the same commit. Neither workflow needs a release tag. These workflows do not undertake a cold build of 12,499 Lean modules.
