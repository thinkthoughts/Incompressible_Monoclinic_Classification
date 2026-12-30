# Acceptance run sheet and next stages

## Verdicts

| Obligation | Developer verdict | Left open |
|---|---|---|
| E-A01 Intake | PASS | |
| E-A02 Artifact integrity | PASS | |
| E-A03 Architecture | PASS | |
| E-A04 Declaration accounting | PASS, one mismatch reported (F2) | 247,072 reachable constants: UNSUPPORTED by the released data |
| E-A05 Evidence replay | PASS | `make exact`: NOT_RUN |
| E-A06 Mathematical map | PASS as an overview | Human reading of the correspondence |
| E-A07 Trust boundary | PASS | `SmoothIsotropic` stays assumed |
| E-A08 Replay readiness | PASS as an assessment | Full cold build and large exports: NOT_RUN by instruction |
| E-A09 Acceptance and handoff | PASS for the developer candidate | Independent acceptance: NOT_RUN |

Every figure behind a verdict is in [RESULTS.json](RESULTS.json) with its evidence file. `scripts/accept.py` recomputes the links.

## Independent acceptance on the VPS

Use a non-root user, Linux x86-64, Python 3.12 with `venv`, git, curl, make and g++ with C++17.

```sh
git clone --branch rlt-monoclinic-001e-a https://github.com/thinkthoughts/Incompressible_Monoclinic_Classification.git
cd Incompressible_Monoclinic_Classification/rlt/monoclinic-001e-a
python3.12 scripts/accept.py
python3.12 scripts/accept.py --selftest
bash scripts/replay.sh ~/rlt-001e-a evidence calculations cone
python3.12 scripts/accept.py --fresh ~/rlt-001e-a/evidence
```

| Stage | Time here, 2 cores | Disk | Memory |
|---|---|---|---|
| `evidence` | about 4 minutes | 1.5 GB | 2 GB |
| `calculations` | about 11 minutes | small | under 1 GB |
| `cone` | about 12 minutes with the downloads | 7 GB | 4 GB; two compilers may run at once |
| `kernels`, optional | under 1 minute | 0.1 GB | 2 GB |

`kernels` needs three programs named by environment variables: `LEAN4EXPORT` (lean4export at tag `v4.19.0`), `NANODA_PERDECL` (RLT-RV `backends/nanoda/build.sh pinned`) and `OXILEAN_VERIFY` (0.1.7, built with the registered lock file). The registered RLT-RV exporter pin targets a newer Lean, so use the 4.19.0 tag.

**Expected:** each stage ends with exit 0, except that `11-account` exits 1 because it reports the F2 mismatch. The last command ends with `ACCEPTANCE CHECKS PASS`.

This sequence was rehearsed once here from an empty directory, with the optional kernels, in about 27 minutes. All compared results agreed ([receipts](evidence/rehearsal)). Same machine and same executor, so it is a rehearsal and your run is the acceptance. Afterwards one line of `replay.sh` changed, to keep download caches inside the chosen directory; that line was tested on the cache step alone.

A PASS of these checks covers this candidate's stated scope. It leaves Theorems 13.1, 14.1, 28.1 and 32.1 on the archived run.

## Failed attempts kept in the record

| Receipt | What happened |
|---|---|
| `03-venv` | Certificate path of this sandbox was unreadable to the audit user; `03b-venv` succeeded |
| `20-elan` | elan could not read the release list here; `20b-toolchain` used the official 4.19.0 archive |
| `27-oxilean` | Source has no lock file at the pin; `27b-oxilean` used the registered one |
| `29-`, `29b-kernel-probe` | Our Nanoda configuration was refused; `29c` uses a strict three-axiom list |

## Suggested next stages

Each needs its own registration.

1. **E-B, terminal replay.** Fresh build of `MCJoin.Stage056` and queries for the terminal theorems. About 37 CPU-hours, 8.1 GB of project objects, 8 GB of memory per compiler process, 40 GB of free disk. This is the step that adds the most confidence in Theorems 13.1, 14.1, 28.1 and 32.1.
2. **E-C, closure recount.** Rerun the traversal and publish the names of all reachable constants, for the terminal theorems first. The full traversal took 25 minutes and 6.8 GB in December and needs all 12,499 modules built.
3. **E-D, second kernel for Theorem 11.2.** Export its closure, measure it, then run Nanoda and OxiLean. The four probe exports reached 40 MB. The 7,674 uses of `decide +kernel` make later exports the real test.
4. **E-E, isotropic seam.** Specify the bridge from the Ericksen theorem to `SmoothIsotropic`, after asking John Evans whether one exists.
5. **Theorem A.2 comparison.** As already planned, once this baseline is accepted.

The three corrections F1–F3 could go to John Evans in conversation or as a small pull request. We have sent nothing upstream.
