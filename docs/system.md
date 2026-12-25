# From a task queue to a versioned proof

[Contribution evidence](contributions.md) and [Run the failure case](replay.md) · [Read the chronology](../history/README.md) · [Inspect the checks](../replay/core.py)

Each review belongs to a claim and a specific input version. The project had to keep two different kinds of state straight. A scheduler can tell whether a job was run for a given revision. A mathematical reader must still decide what that revision proves.

## Decisions and authority

| Decision that can be attributed to the project owner | Observable consequence | Where to inspect it |
| --- | --- | --- |
| Authorize a bounded construction stage and a private archival append | One submission and one observed service response are separated from diagnostic reads. Automatic redispatch was disabled. | [Dispatch and return](../examples/c093.json), [event-order policy](../replay/core.py) |
| Give the next audit its own bounded authority, keeping external distribution outside that authority | Five first reports examine the frozen submission. The revision has a separate identity and its own editorial reports. | [Review policy](../replay/core.py), [stale-review test](../tests/test_replay.py), [erratum](../paper/erratum.md) |

The private authorizations for these stages have digest prefixes `a5d1ab66b773dda700` and `de5ad35120e3205ad7`. The [control record](../examples/limits.json) separates the two authorization summaries from the setting and observed counts. A configuration choice alone cannot be assigned to the person who authorized a stage. Implementation credit for individual scheduler functions cannot be resolved from commit ownership alone. The case and its review records reflect AI-assisted work. Model infrastructure, hosted version control and Lean are external tools.

## From repository control to a proof-specific record

The earlier two-device design used GitHub issues and pull requests as a shared queue. The reference snapshot is `dfe8aca4e31a26fcec01e2a7ee17e499f373e384`. The following source coordinates are for authorized inspection. The original dispatcher is intentionally absent from this offline package.

| Code at the reference snapshot | Transition implemented | Evidence boundary |
| --- | --- | --- |
| `automation/dispatcher.py` lines 608–625 and 1124, `state_machine.py` lines 42 and 130–156 | Acquire a role lock and key the ledger by repository, issue, task, role and head. A queued item can become claimed and then running. | Architecture, implementation and state-machine tests establish the design. |
| `dispatcher.py` lines 834–871, `worktrees.py` line 183 | Build an audit worktree for the designated head, invoke the runner, then check for an existing review marker. | The marker guards against duplicate effects on retry. A new head requires its own decision. |
| `codex_runner.py` line 464, `github_cli.py` lines 314–331 and `dispatcher.py` line 505 | Separate model execution, review submission and escalation to the root operator. | A handoff path exists. A person taking over any specific failed run would need independent evidence. |

Infrastructure branches record work on CLI capabilities, forced standard input, pagination, review provenance and shell-free validation. The control workflow, claim ledger and thirteen autopilot test files document the boundary. A policy check passing on a pull request says nothing about an analytic estimate.

### What actually happened on 1 October

The native Codex sessions on a Windows host tie a lead to 14 subordinate contexts across the three stages. These include construction roles as well as readers. The [case](../examples/c093.json) selects the two complete readings, one fresh service result, five audit reports and two editorial reports. It does not count every child as a verifier.

C093 has a Rethlas verification request and matching return. C094 records a Horizon health check with launching disabled, along with local component and WSL environment checks. Neither C094 nor C095 records a new full-proof service verdict. The effective backend identity was unconfirmed. Pharos occurs in later cataloguing and research. There is no inference that the earlier dispatcher, a particular second device or every available framework executed the construction.

### Why versioning mattered

The first intake error survived a byte check. A scope notice stopped a false attribution and a second input request recovered a required antecedent. Two complete readers then checked the frozen submission. Later adversarial review found the [derivative overstatement](../paper/erratum.md). A new edition had to be checked after that change. [The fault experiment](replay.md) demonstrates what a machine can prevent once those decisions are recorded.

The offline reader and tests were written for the 25 December edition. Their code is available in this tree. They implement evidence checks from the recorded contracts. They neither reproduce a model response nor measure a gain in research success rate.
