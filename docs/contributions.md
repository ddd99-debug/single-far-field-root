# My role in the project

I directed this project under the GitHub handle [ddd99-debug](https://github.com/ddd99-debug). I chose which questions to pursue, how much context to give a new reader, and when to stop exploring and ask for a review. Codex proposed mathematical ideas, worked out arguments, wrote programs and drafted the manuscript. Some of my instructions put proposals from earlier AI conversations into practice.

[Read the October case](case.md) · [Inspect the engineering work](system.md) · [中文](zh.md)

## Deciding what counted as progress

On 8 September I gave a new research session the original scattering problem. I asked it to record its own first assessment before consulting earlier explanations of why the work had stalled. That order left room to disagree with the older sessions. I kept the existing proofs and failed attempts available for comparison.

By mid-September the project had accumulated results about narrower classes of obstacles. I changed how we chose the next task. After a useful lemma, the lead could test its consequences, combine it with another approach or drop the line of inquiry. I wanted each stage to answer two questions separately. Is the argument sound? How much closer does it bring us to a proof or a counterexample for the original incident wave?

That distinction mattered on 1 October. I gave [priority to rigidity](https://github.com/ddd99-debug/single-far-field-root/blob/b4967d7ef36138eab49376563c45348ac0b0be41/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/USER_EXECUTION_AUTHORIZATION.json) and kept a competing construction effort alive. One group found a limitation of the proposed rigidity test. The construction group found the pair illustrated on the [front page](../README.md).

## Designing the review

In September I tried a similar review process on our software. I commissioned two separate reviews of the research dispatcher, each tied to a particular revision of [PR 66](https://github.com/ddd99-debug/single-far-field-root/pull/66). For the second review I asked the reader to infer the behaviour from the running code and try its own experiments. [One test](system.md) showed how a successful review could follow a changed branch.

For the proof I [specified the draft and the parts to reconstruct](https://github.com/ddd99-debug/single-far-field-root/blob/97593d915cfe8ff095c889f64cd5d113aa6d0c26/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_094/USER_EXECUTION_AUTHORIZATION.json). I asked readers to keep an open mind about the earlier verdict. The local analysis and whole-proof readers found a false statement about derivatives. My next instruction separated the [minimal mathematical correction](../examples/line-1364.diff.txt) from the rewrite for specialists. That gave the next readers a short comparison to start from.

## Who did the mathematical work?

The [lead notes](https://github.com/ddd99-debug/single-far-field-root/blob/b4967d7ef36138eab49376563c45348ac0b0be41/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/phase087/LEAD_STATIC_AND_RETURN_ATTEMPTS.md) attribute the distant reflector proposal to a Codex research role. The lead identified the symmetry problem with ordinary mirrors. Other model sessions derived and tested the torus estimates. The lead integrated the earlier shell construction and the return from the rings into a single proof. The [case study](case.md) follows those contributions through the correction.

I directed the research and review process. In particular, my decision to look for a counterexample in parallel is distinct from the models’ work on the geometry. The project history also documents [software I asked to be tested](system.md), without establishing personal authorship of each function. The repository uses my GitHub handle for project responsibility. The manuscript remains unsigned while individual paper authorship is unsettled.

## Where the account comes from

[Eleven dated decisions](../history/decisions.tsv) summarize the instructions I sent in the outer conversations. The October lead received longer working briefs. Their separate times and digests appear in the [research record](../history/evidence.json). This distinction matters when reading the timeline. The initial instruction, the model run and the GitHub comment happened at different times.
