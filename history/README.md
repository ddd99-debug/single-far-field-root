# How the single-wave construction developed

[Browse 158 research stages](index.tsv) · [Project decisions](decisions.tsv) · [Read the case study](../docs/case.md) · [中文](../docs/zh.md)

## Before the rings

The early investigations approached uniqueness from the outside. If the measured fields agree, what can we say about the surfaces of the two objects? The construction that eventually worked approached the same question from inside the region between two candidate surfaces.

| Stages | Question | Outcome |
| --- | --- | --- |
| C001–C030 | What do identical data force on exposed boundaries, contacts and hidden regions? | Results on exposed components and special reference shapes still left room for a second surface. |
| C031–C035 | Could a field vanish on two nested surfaces? | Real mixing of degrees 0 and 3 led to a local construction with two controls. Winding removed the controls for an auxiliary family of incident fields. The revised C035 argument supplied a missing bound for $q_0$. |
| C036–C063 | Could the required illumination be produced with the prescribed plane wave? | Shielding sequences brought a residual towards zero. The limiting configurations did not yield a pair of admissible obstacles. |
| C064–C087 | Could one correct the remaining error or exclude all competing surfaces? | Finite response and restrictions on contacts narrowed the choices. Correcting finitely many quantities still left the full boundary condition open. |
| C088–C092 | Could a small incident amplitude, improved conditioning or a test for stationary pairs settle the question? | These tests left open the possibility of a strictly positive mismatch for distinct shapes. |
| C093–C095 | Could distant scatterers illuminate the shell while accounting for the returning wave? | The [torus construction](../docs/construction.md) yielded the draft. A review found an overstatement in an operator bound. The [correction](../paper/erratum.md) keeps the derivatives of the input. |
| C096–C158 | How much survives if the material must be connected? | These later investigations have different hypotheses. C132, for example, matched coefficients of degrees 0 and 1. The full far field contains all degrees. |

The [index](index.tsv) gives search terms and a source blob for each stage, including unsuccessful attempts. It is a guide to the questions investigated. C030 also appears as C033_COMPLETE in the old records. C033 itself is a different continuation. C064 survives in a local copy. Stage numbers and internal phase numbers use different sequences.

## 1 October 2026, UTC

The first column after the stage is the time of the instruction in the outer conversation. The lead session began work later. Its 14 associated sessions included researchers, readers and editors. The Git times are local commit metadata. The last two columns come from GitHub.

| Stage | Instruction | Native work | Commit | First workflow | Issue 89 comment |
| --- | --- | --- | --- | --- | --- |
| C093 | 12:11:41 | 12:33:23–14:17:09 | [14:58:32](https://github.com/ddd99-debug/single-far-field-root/commit/b4967d7ef36138eab49376563c45348ac0b0be41) | [15:16:29](https://github.com/ddd99-debug/single-far-field-root/actions/runs/36882945504) | [15:21:05](https://github.com/ddd99-debug/single-far-field-root/issues/89#issuecomment-5934505518) |
| C094 | 16:14:35 | 16:26:51–17:19:47 | [17:57:38](https://github.com/ddd99-debug/single-far-field-root/commit/97593d915cfe8ff095c889f64cd5d113aa6d0c26) | [18:23:48](https://github.com/ddd99-debug/single-far-field-root/actions/runs/36906507263) | [18:24:48](https://github.com/ddd99-debug/single-far-field-root/issues/89#issuecomment-5937818669) |
| C095 | 19:02:58 | 19:12:18–20:19:37 | [20:38:22](https://github.com/ddd99-debug/single-far-field-root/commit/d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5) | [21:01:48](https://github.com/ddd99-debug/single-far-field-root/actions/runs/36925852231) | [21:04:31](https://github.com/ddd99-debug/single-far-field-root/issues/89#issuecomment-5940523434) |

The draft comment identifies the proof by its digest. The C094 readers examined those same bytes. The C095 comment gives the digests of the edited PDF and ZIP. The cover of the original manuscript bears 2 October. The table uses the UTC dates of the events.

The corrected manuscript was complete by 1 October UTC, before [Wu and Yang’s first submission](https://arxiv.org/abs/2612.38266v1) on 23 December 2026 at 03:54:23 UTC. The October work was private. The chronology supports independent completion, while publication priority cannot be inferred from private dates. [Compare the constructions](../docs/comparison.md).

## Following the original files

- [C093 · `b4967d7ef36138eab49376563c45348ac0b0be41`](https://github.com/ddd99-debug/single-far-field-root/commit/b4967d7ef36138eab49376563c45348ac0b0be41)
- [C094 · `97593d915cfe8ff095c889f64cd5d113aa6d0c26`](https://github.com/ddd99-debug/single-far-field-root/commit/97593d915cfe8ff095c889f64cd5d113aa6d0c26)
- [C095 · `d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5`](https://github.com/ddd99-debug/single-far-field-root/commit/d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5)

| Evidence | SHA-256 |
| --- | --- |
| Submission | `77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f` |
| Minimal patch | `540655de60ca8441bc47dee23e5954e926cfea033efb26bb627db9b27617f760` |
| Corrected proof | `cca1d58d80ca3a3395a940de6ee2f644fbd16c1b84bb957690f67d144d41aeff` |
| Original 47-page PDF | `6ad27ab3c21e6997ee481a1652713f13498971033ac32e48afd0250bd5536426` |
| Original ZIP | `8b626c9388b5515f60a8777398a89b05bc40d8c1e34bd2a6d4ef75a1f819e7d7` |

The [25 December copy](../paper/main.pdf) and its [source changes](edits.tsv) belong to the first reading edition. The [26 December text](../edition/main.pdf) expands the introduction and revises the English. Neither PDF is the original October binary.

## Checking the dates

~~~sh
python -B -m replay.timeline
~~~

The [program](../replay/timeline.py) checks the [saved chronology](evidence.json), including the three parent links, six workflow heads, comment order, proof versions, patch bytes and 25 December PDF. The native lead digest identifies its compressed archive. Each child digest identifies the decoded log. The individual lead prompts have their own hashes.

The [decision table](decisions.tsv) contains summaries of eleven user messages. For each original message we joined the text fields of its content in order and hashed the UTF-8 bytes without trimming whitespace. These hashes refer to the outer instructions. The lead later received longer prompts prepared for execution.

The local checks establish consistency. A reader with repository access can inspect the commits and comments above. Verifying the conversations calls for the restricted native logs. Both columns of GitHub times come from the same service.
