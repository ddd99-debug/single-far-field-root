# From local walls to a single incident wave

[Search the stage index](index.tsv) · [Inspect a reduced evidence record](../examples/c093.json) · [Read the corrected proof](../paper/main.pdf)

## Research decisions and dead ends

| Stage | Result and limit | Relation to the construction |
| --- | --- | --- |
| Early work | The control branch tracked claims. A separate discovery branch explored obstructions, including exponential polynomials and flat gaps. | [Local formal work](../formal/README.md) has a different target. |
| C001 and C030 | Early results rolled forward in a shared file. Exposed-wall work from C030 was later called C033_COMPLETE. | The latter name does not denote the separate continuation C033. |
| C031 | Modes 0 and 3 give a first-order response for real mixing. Pure imaginary mixing fails the compatibility test. | An inverse precursor. A first variation alone cannot realize a second obstacle. |
| C034 | The local construction gives two analytic walls with two remaining real controls. | The local solution still has auxiliary input. |
| C035 | A winding argument on a parameter cylinder removes the controls for an auxiliary family. One submission lacked an explicit definition and bound for $q_0$. The later P3c version adds it. | The submitted October proof embeds and reconstructs the earlier analytic argument. It cannot inherit a plane-wave endpoint from this step. |
| C064 | A local-only checkpoint retained the unresolved physical return. | Absent at the earlier remote catalogue revision. Its recovered local version is indexed separately. |
| C080, C081 and C084 | A finite-response result was mislabelled. Bounded-component and rotational restrictions helped test the approach. | Context for an earlier attempt. [The actual correction](../docs/replay.md) identifies the required delivery. |
| C088, C091 and C092 | Auxiliary small-amplitude limits, poor conditioning and a separated-seed test each fall short of exact matching at unit incident amplitude. | Failure diagnostics. No use as a missing lemma in the submitted proof. |
| C093 | Local inputs, finite interacting tori and joint degree give a complete proof draft for the class allowing disconnected material. | Complete submission. |
| C094 and C095 | The audit exposed an overstatement. A minimal patch and the v003 manuscript make the needed estimate explicit. | [Correction and its scope](../paper/erratum.md). |
| Subsequent work | Shared-wall rigidity, topology tests and connected-material investigations have different hypotheses. | No later result is a premise of the October proof. |

The index covers 158 stages. Search by ID to find a private source witness where available. Each entry identifies work done, including failed routes. Stage numbers, native phase numbers and later reference numbers are separate namespaces.

## Three rounds on 1 October 2026

The table gives UTC times. One native Codex lead session spans all three stages. The child count includes writers as well as reviewers. The two Git timestamps agree for each commit. Their values were set locally. GitHub recorded two workflow runs for each matching head and one comment per stage on private Issue #89.

| Stage | Native execution · children | Git | First matching workflow | Comment · created |
| --- | --- | --- | --- | --- |
| C093 | 12:33:23–14:17:09 · 5 | 14:58:32 | 36882945504 · 15:16:29 | 5934505518 · 15:21:05 |
| C094 | 16:26:51–17:19:47 · 5 | 17:57:38 | 36906507263 · 18:23:48 | 5937818669 · 18:24:48 |
| C095 | 19:12:18–20:19:37 · 4 | 20:38:22 | 36925852231 · 21:01:48 | 5940523434 · 21:04:31 |

| Historical commit | What its evidence binds |
| --- | --- |
| C093 · `b4967d7ef36138eab49376563c45348ac0b0be41` | Complete submitted proof. The comment gives the proof digest. The service request contains the same bytes. |
| C094 · `97593d915cfe8ff095c889f64cd5d113aa6d0c26` | Frozen input exactly matches C093. The comment links to the audit at this commit. The [finding](../paper/erratum.md) concerns line 1364. |
| C095 · `d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5` | [The patch](../examples/line-1364.diff.txt) yields the corrected proof. The edited v003 manuscript follows. The comment records the PDF and ZIP digests. |

| Evidence | SHA-256 |
| --- | --- |
| Submission | `77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f` |
| Minimal patch | `540655de60ca8441bc47dee23e5954e926cfea033efb26bb627db9b27617f760` |
| Corrected proof | `cca1d58d80ca3a3395a940de6ee2f644fbd16c1b84bb957690f67d144d41aeff` |
| Original 47-page PDF | `6ad27ab3c21e6997ee481a1652713f13498971033ac32e48afd0250bd5536426` |
| Original ZIP | `8b626c9388b5515f60a8777398a89b05bc40d8c1e34bd2a6d4ef75a1f819e7d7` |

## Development and disclosure

The private record supports **independent completion of the construction and a corrected manuscript by 1 October UTC**, before [Wu and Yang, v1](https://arxiv.org/abs/2612.38266v1) was submitted on 23 December 2026 at 03:54:23 UTC. The historical cover bears 2 October. The comparison uses server events in UTC. See the [comparison of the two constructions](../docs/comparison.md).

The [PDF here](../paper/main.pdf) is the 25 December reading edition. [Twelve source files](editions.tsv) and [ten edited passages](edits.tsv) describe its relation to v003. The replay tools and the new repository belong to this later edition. No public release date is established by these records. They do not establish global priority.

## How to check the dates

Run `python -B -m replay.timeline`. The [checker](../replay/timeline.py) tests the [summary](evidence.json), including parent links, 15 native log identities, work intervals, six workflow heads, comment order, proof versions, patch bytes and the current PDF. Children are identified by the digest of decoded log bytes. The shared lead uses the digest of its archived compressed stream. Each lead event is bound to its own prompt digest.

The workflow and comment times come from one service. They corroborate when that service saw each matching head. An authorized examiner can compare the private commit objects, native prompts and child links, comment bodies and list responses, checkout logs, proof bytes and historical binaries. The local checker tests consistency. Authentication of private events requires access to those originals.
