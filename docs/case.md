# The sentence three readings missed

[中文](zh.md) · [Mathematical construction](construction.md) · [Original draft, 1 October](https://github.com/ddd99-debug/single-far-field-root/blob/b4967d7ef36138eab49376563c45348ac0b0be41/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/phase087/SUBMITTED_PROOF_REQ1.md) · [Correction](../paper/erratum.md)

On 1 October 2026 I had two model reviews of a proposed counterexample and a Rethlas result reporting no critical errors or gaps. By the end of the day we had corrected the proof. The most useful part of the second review was the example that showed exactly what the original wording would imply.

## Keeping both answers in play

I had given the project two possible endpoints. Prove that one incident plane wave determines the obstacle, or exhibit two different obstacles with identical far fields. In either direction the wave had to be fixed **before** choosing the obstacles. The question allowed several pieces of material as long as the exterior remained connected.

By September we had a growing collection of results about special geometries. On 12 September I asked which missing step in the general problem the next result would address. On 20 September I changed the stopping rule. A correct lemma could become an input to the next calculation within the same stage. I wanted to see how far a proposed approach could actually go.

In C092 the team had been studying stationary points of the mismatch between two far fields. Even a local minimum can have positive mismatch. In [my next brief](https://github.com/ddd99-debug/single-far-field-root/blob/b4967d7ef36138eab49376563c45348ac0b0be41/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/USER_EXECUTION_AUTHORIZATION.json) I put the consequences of **exact equality** first and kept a separate search for counterexamples running. That second line produced the draft.

## C093 · How the rings entered the proof

**Trying to rule out a pair.** One Codex researcher tested six flux conditions on a component of the obstacle. Its [example](https://github.com/ddd99-debug/single-far-field-root/blob/b4967d7ef36138eab49376563c45348ac0b0be41/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/phase087/tasks/A1/FINAL_STATEMENT.md) satisfied those conditions while the far fields still differed. Those six tests alone could never certify a match.

**Trying to build a pair.** Earlier work had produced two nested surfaces on which pressure vanished, provided we could choose the illumination near them. One model proposed using distant reflectors. A plane wave reaches them at full amplitude, while the outgoing field from the centre has already decayed. That difference offered a way to control the illumination without a large return from the centre.

There was a catch. The earlier argument required rotational symmetry. A collection of ordinary mirrors could destroy it. The [lead session’s notes](https://github.com/ddd99-debug/single-far-field-root/blob/b4967d7ef36138eab49376563c45348ac0b0be41/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/phase087/LEAD_STATIC_AND_RETURN_ATTEMPTS.md) record the move to an annular reflector. Two research sessions worked out the [torus response](https://github.com/ddd99-debug/single-far-field-root/blob/b4967d7ef36138eab49376563c45348ac0b0be41/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/phase087/tasks/A2/TORUS_LOCAL_REALIZATION.md) and [tested its operator estimates](https://github.com/ddd99-debug/single-far-field-root/blob/b4967d7ef36138eab49376563c45348ac0b0be41/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/phase087/tasks/A3/TORUS_OPERATOR_TEST.md). The lead assembled these arguments with the local construction.

Approximation alone still left a gap. The proof fixes a finite array, accounts for repeated scattering and solves for the returning field and two real controls together. At the solution both controls vanish. The original plane wave is the only incident field left. [See the final substitution](construction.md#5-recovering-the-prescribed-wave).

Two model readers examined the whole draft. They had seen some earlier context. A separate [Rethlas response](https://github.com/ddd99-debug/single-far-field-root/blob/b4967d7ef36138eab49376563c45348ac0b0be41/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/phase087/resp1_structured.json) also reported no gap. All three readings concerned the same text.

## C094 · A small change of radius

I asked the next readers to work from [that exact commit](https://github.com/ddd99-debug/single-far-field-root/commit/b4967d7ef36138eab49376563c45348ac0b0be41) and to reconstruct the relevant arguments before relying on earlier conclusions. Five assignments covered the matrix and its infinite tail, the local analytic construction, the torus response, the degree argument and the proof as a whole.

The [local analysis reader](https://github.com/ddd99-debug/single-far-field-root/blob/97593d915cfe8ff095c889f64cd5d113aa6d0c26/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_094/phase088/reviews/B_SECTION/FIRST_REPORT.md) and the [reader of the whole argument](https://github.com/ddd99-debug/single-far-field-root/blob/97593d915cfe8ff095c889f64cd5d113aa6d0c26/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_094/phase088/reviews/E_TERMINAL/FIRST_REPORT.md) both singled out [line 1364](https://github.com/ddd99-debug/single-far-field-root/blob/b4967d7ef36138eab49376563c45348ac0b0be41/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/phase087/SUBMITTED_PROOF_REQ1.md#L1364). The problem becomes visible on a sphere.

Change its radius by a small fraction. The change in the boundary operator grows with the harmonic degree. Differentiating a rotating input of high degree introduces further powers of that degree. The original sentence allowed a bound that ignored those powers. No uniform constant could make it true.

To decide what this meant for the theorem, the readers followed the estimate into the next step. The displayed product rule already included the missing terms, and the later argument used a norm with the required derivatives. [The reconstruction](https://github.com/ddd99-debug/single-far-field-root/blob/97593d915cfe8ff095c889f64cd5d113aa6d0c26/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_094/phase088/J1364_EXPOSITION_SCOPE.md) explains why an explicit correction sufficed.

## C095 · Two versions for two questions

I requested the smallest correction first, then a manuscript that a specialist could read without the project history. If a new proof was needed, I wanted it identified separately. That order made it possible to ask two different questions.

1. **What changed mathematically?** The [one-hunk diff](../examples/line-1364.diff.txt) shows where the derivative estimate changed. [Appendix F](../paper/appendices/editorial_scope.tex) gives the scaling example and the corrected norm.
2. **Did the rewrite preserve the argument?** Two model editors reorganized the manuscript. One reader [compared the arguments](https://github.com/ddd99-debug/single-far-field-root/blob/d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_095/phase089/reviews/R1/RESULT.md) and another [checked the assembled files](https://github.com/ddd99-debug/single-far-field-root/blob/d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_095/phase089/reviews/R2/RESULT.md). Those readings concern the edited October version, called v003.

The three original GitHub comments record the [draft](https://github.com/ddd99-debug/single-far-field-root/issues/89#issuecomment-5934505518), [review](https://github.com/ddd99-debug/single-far-field-root/issues/89#issuecomment-5937818669) and [revision](https://github.com/ddd99-debug/single-far-field-root/issues/89#issuecomment-5940523434). The [timeline](../history/README.md) distinguishes them from the later reading editions.

## Try the version check

~~~sh
python -B -m replay.audit
~~~

The ten selected reports split **8 / 0 / 2** between the original draft, the minimal correction and v003. None of the ten addresses the intermediate file on its own. The [offline experiment](revision.md) lets you test what happens when someone attaches a report to the wrong version.

[Research decisions](contributions.md) · [Engineering history](system.md) · [Read the proof](../edition/main.pdf)
