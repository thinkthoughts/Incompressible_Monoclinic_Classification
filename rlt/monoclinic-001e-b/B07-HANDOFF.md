# B07 bounded acceptance handoff (NOT_RUN at registration)

Sealed evidence candidate: B03/B05 `509c039db3d6fa11e193e812ee2250d6966dc1c0`, B04 relocated `8f953e130993674b5bc294119d5f782175c6363e`, B06 `c27d37240b384e8e53e36315ba9f865eccc4fbc1`. See the attempt records and three custody records for prior operator executions and archive hashes. New acceptance files are `accept-b07.py` and `run-b07-acceptance.sh`.

## Scope

This is a bounded acceptance candidate for ten bridge declarations and ten adversarial contract controls, not acceptance of unmodified Stage 056 or a claim that B04 full joint integration has closed. The original Ravel consumer is NOT_RUN; interior regularity remains a mathematical hypothesis. No fresh cold build or independent kernel replay is in this scope. The reviewer will use the existing pinned upstream dependency objects, but fresh source worktrees and output directories for the B04/B06 replay. Prior operator executions are recorded as operator-reported; this run verifies the archive digests on the operator VPS and compares the fresh evidence to those archives. It is not a separate third-party machine or human mathematical review. Retain both earlier and new evidence, and preserve failures.

## Procedure

Run as non-root on the existing VPS, with the three retained archive files in HOME and the successful B05 object directory intact:

```bash
W="$HOME/rlt-monoclinic-001e-b.LPzPep"
BASE="$HOME/rlt-monoclinic-001e-a.Iv1bcB"
bash "$W/rlt/rlt/monoclinic-001e-b/run-b07-acceptance.sh" "$W" "$BASE" "$W/dimension-run.XJ4Og4"
```

Acceptance requires all three archive hashes, archived theorem axiom lines and strict control diagnostics, fresh B04 and B06 runs from pinned commits, same relocation patch and receipt, byte-identical printed Stage bridge log, ten expected control refusals, and the final scoped verdict. The runner stops on discrepancy; inspect and retain evidence if any check fails. It removes only its two newly created source worktrees after successful comparison. The existing dependency objects are retained.

The shell and Python syntax were checked in the assistant environment. The actual acceptance run remains NOT_RUN until executed by the operator and recorded. Do not upgrade B04 joint integration or claim physical validation on a bounded acceptance pass. No communication sent upstream.
