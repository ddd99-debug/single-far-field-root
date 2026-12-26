# What happens to a review when the branch moves?

A reviewer reads commit H1. While the review is being written, the author pushes H2. A green label on the pull request can now describe code the reviewer has never seen. We encountered this problem in the software that coordinated our research.

[Review experiments](#two-reviews-of-the-dispatcher) · [October sessions](#the-october-sessions) · [Run the offline test](#try-it-locally)

## The September dispatcher

The dispatcher was designed for two machines, with GitHub issues carrying tasks and pull requests carrying work. The author side prepared a change. The reviewing side checked out the requested commit in a separate worktree. A repair produced a new revision for review. A person retained the merge decision.

```mermaid
flowchart LR
    A["Author worktree"] --> B["Pull request at H1"]
    B --> C["Review H1 in isolation"]
    C -->|Changes needed| D["Repair on H1"]
    D --> E["New commit H2"]
    E --> F["Review H2"]
    C -->|Approved| G["Human merge decision"]
    F -->|Approved| G
```

The [architecture notes](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/automation/ARCHITECTURE.md) describe the handoff. The [test directory](https://github.com/ddd99-debug/single-far-field-root/tree/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/tests) includes 13 files for the dispatcher and its integrations.

| Question | Where to look |
| --- | --- |
| Can two workers take the same task? | The [process lock](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/automation/dispatcher.py#L1124) protects the role. The [claim record](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/automation/dispatcher.py#L608-L625) distinguishes task, role and revision. |
| Which code does the model read? | The [review path](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/automation/dispatcher.py#L834-L871) checks the pull request head, prepares an isolated [worktree](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/automation/worktrees.py#L183) and checks for changes after the reader returns. |
| What if the worker stops after publishing? | [State transitions](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/automation/state_machine.py#L130-L156) and [recovery tests](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/tests/test_autopilot_state_machine.py) use markers to recognize an action already taken. |

## Two reviews of the dispatcher

On 2 September I asked a fresh Codex session to review [PR 66](https://github.com/ddd99-debug/single-far-field-root/pull/66). The prescribed checks passed at `fa710de`. In [one additional experiment](https://github.com/ddd99-debug/single-far-field-root/issues/67#issuecomment-5508655765), the branch changed while approval labels were being applied. The labels reached the new revision. Another experiment found a queued job hidden behind a hundred older issues.

I asked a different session to reconstruct the behaviour at `a4c09fe` and repeat the probes. [Seven of nine earlier failures were resolved](https://github.com/ddd99-debug/single-far-field-root/issues/68#issuecomment-5510573952). The revised code still mishandled a change of decision during a repair. The pull request closed without merging. The [September handoff](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/collaboration/CHATBOX_HANDOFF.md) records that automatic dispatch was disabled.

These were experiments on two proposed revisions. The code links in the table point to the separate `main` snapshot.

## The October sessions

For C093–C095 a single native Codex lead worked with 14 related sessions. I set the scope of each round in an outer conversation. On 12 September I had asked to keep the execution settings for that conversation separate from those of the researchers. On 18 September I asked the coordinator to save ongoing work and pause automatic continuation. Later instructions set a question and a stopping point for each new stage.

| Round | Division of work | What came back |
| --- | --- | --- |
| [C093](https://github.com/ddd99-debug/single-far-field-root/blob/b4967d7ef36138eab49376563c45348ac0b0be41/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/phase087/TASK_TABLE.json) | Three research roles and two readers of the whole draft | A failed rigidity test, a construction and two readings. One additional Rethlas verification request returned a positive result. |
| [C094](https://github.com/ddd99-debug/single-far-field-root/blob/97593d915cfe8ff095c889f64cd5d113aa6d0c26/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_094/phase088/TASK_TABLE.json) | Five readers divided the proof by mathematical dependence | Two reports identified the same error. The matrix reader had seen part of the earlier implementation. |
| [C095](https://github.com/ddd99-debug/single-far-field-root/blob/d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_095/phase089/TASK_TABLE.json) | Two editors, a reader comparing proofs and a reader checking the files | A minimal patch and a separate manuscript with its appendices. |

The October record follows the native lead and its sessions. The September automation was a separate engineering effort. The [event data](../examples/c093.json) record times and digests for the service exchange. The full exchange remains in the research archive.

## Try it locally

~~~sh
python -B -m unittest discover -s tests -p test_replay.py -v
~~~

Look for [`test_stale`](../tests/test_replay.py#L29-L32). It assigns a report to the wrong manuscript. [`check_reviews`](../replay/core.py) rejects it by comparing the subject of the report to the expected version. This small offline test, written with AI assistance in December, exercises the same distinction as the September example. It needs no model or GitHub access.
