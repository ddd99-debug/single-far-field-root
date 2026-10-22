# Scope and assumption audit

Status before submission: AUTHOR_UNVERIFIED. The mathematical object consists
of STATEMENT.md and PROOF.md. No auxiliary lemma is being promoted separately.

## The candidate being tested

For H=L²(S²), does a C∞ path of smooth-kernel self-adjoint generators A(t),
strictly positive on every nonzero complex distribution, force every
distribution f with (U(2π)−I)f=0 to be smooth, when U'=iAU and U(0)=I?

The present object gives an explicit negative answer if accepted. It also
retains one fixed K and uniform 0<c<C with cK≤A(t)≤CK as distributional
quadratic forms.

## Exact checks

| Obligation | Written argument |
|---|---|
| Fixed, strictly positive smoothing K | Harmonic weights exp(−ℓ(ℓ+1)); all mixed kernel derivatives converge; the distribution form is the strictly positive weighted square sum. |
| Complex distributions and conjugations | Pairing ⟨f,g⟩=f(conjugate(g)), linear first; P_vf=⟨f,v⟩v, with form |⟨f,v⟩|². |
| Time and spatial smoothness | A(t) has the literal kernel k−h_t⊗conjugate(h_t)/m+e⊗e, with h_t=h+a(exp(it)−1)e. |
| No zero-generator shortcut | A(t)≥(1−ρ)K>0 on every nonzero distribution. The auxiliary B has a distributional kernel, but the actual A does not. |
| Uniform comparison | K^{1/2} conjugation gives I−P_{v_t}+P; its two exceptional eigenvalues are 1−ρ and 1+ρ, uniformly in t. |
| H evolution | U=R exp(itB), R'=iPR; direct differentiation gives U'=i(RBR*+P)U. Both factors are unitary. |
| U−I has a smooth kernel | The kernels of B^n are bounded in every mixed derivative by a constant times ||B||^{n−2}; the factorial series and all time derivatives converge. |
| Distribution extension | Identity plus this kernel; the explicit inverse is exp(−itB)R(−t). Identities extend from smooth test inputs by kernel equality. |
| Actual singular return | U(t)δ_d=δ_d+a(exp(it)−1)e, nonconstant for 0<t<2π. Its generator form is a²>0 at every time. |
| Endpoint is nontrivial | ||B||<1 by an explicit quadratic estimate; analytic inversion of Q(z)=(exp(2πiz)−1)/z gives exact kernel Cδ_d and zero H kernel. |
| Need for computation | None. All inequalities, derivatives, and kernels are proved in writing. No numerical or symbolic computation was run. |

## Prior knowledge and novelty

Read TASK.md, expert_guidance/GUIDANCE.md, HISTORY_REUSE_ACK_20261021.md,
the two launch/history START_HERE files, the assigned R014 and R020 history
cards, and own local notes/events. Queried global memory and the fact graph
before proof work.

- GM 71645b06b2f4c1f3 is the untested positive-path question, not a premise.
- Fact 2abf707933a28273 supplies the physical motivation: finite-codimension
  endpoint positivity does not pay the fixed original plane source. It is
  read for context only and is not a predecessor of this independent proof.
- GM d5ecfe2862447afd, read in full, is a separate AUTHOR_UNVERIFIED model
  satisfying reciprocal angular endpoint identities with a linked
  two-dimensional singular common kernel. It contains no strictly positive
  time-dependent generator path. Its formulas are not used here.
- The present proof makes no claim to duplicate that model's reciprocity
  or physical reversal. It tests the stated positive-path implication.

No relevant existing fact returned by the targeted searches proves this
strict-positive-path construction. The new object has no project-fact
predecessors and no external-paper dependencies. Its basic harmonic,
kernel, and bounded-operator arguments are displayed in the proof.

## Historical and physical boundary

The C093–C095 history is a high-confidence research baseline within its
recorded review scope. R014 retains all common remote material under the same
coefficient-one plane. R020 corrects the product estimate with the full input
derivatives and the precise Sobolev spaces. This abstract construction neither
reproves nor challenges those historical results.

No obstacle, geometric deformation, donor, radius, root, or measured
illumination is constructed. No assumption about an isotopy of arbitrary
nested CB boundaries is made. No same-far-field hypothesis is imposed along
a physical path. The operator K is an abstract heat-type smoothing operator;
its relation to a real shape derivative is not asserted.

If accepted, this result closes the proposed inference from positivity alone,
including uniform comparison to a fixed positive smoothing form. Any physical
repair must use an additional restriction supplied and proved from the actual
original obstacle pair. The original N and X exclusions and the main CB
uniqueness theorem remain unresolved by this object.

## Submission discipline

The current TASK authorizes one native fact_submit for this complete object.
No subagent, external message, mathematical computation, physical construction,
old-object submission, or separate shallow fact is needed. After the terminal
receipt, save the exact return, read back the accepted fact if one is written,
and write the required natural worker report. Then return to main for the next
TASK, without starting another route.

