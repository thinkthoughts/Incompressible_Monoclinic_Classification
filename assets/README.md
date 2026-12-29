# Stage 056 archives

The three ZIPs in this directory are the exact archives used by the repository checks. Leave them compressed. Run commands from the repository root with Python 3.12 and GNU Make.

| Archive | Contents |
|---|---|
| [Monoclinic-Lean-056.zip](Monoclinic-Lean-056.zip) | All 12,500 Lean files plus 12 configuration and pin files. The four packages are siblings. |
| [Monoclinic-Prints-056.zip](Monoclinic-Prints-056.zip) | The 315 transcript groups and their exit records. |
| [Monoclinic-Kernel-056.zip](Monoclinic-Kernel-056.zip) | The compressed dependency traversal, its receipt, scope and runtime notes. |

~~~sh
make manifest
python -m pip install -r lean/requirements.txt
make evidence
~~~

These commands check the [recorded audit](../lean/README.md) without running Lean. To inspect the sources, run `make lean-unpack` and open `build/lean056/`. See the [runbook](../RUN.md) for the separate Linux build procedure and its testing status. [SHA-256 checksums](../lean/ASSETS.sha256) are also available for the three ZIPs alone.

## Reuse

John A. Evans licenses his original Lean code under [Apache-2.0](../LICENSES/Apache-2.0.txt) and his original documentation and records under [CC BY 4.0](../LICENSES/CC-BY-4.0.txt). Printed code keeps its source license. Third-party material retains its own terms. See [licensing and attribution](../LICENSE.md) for the scope and exceptions.
