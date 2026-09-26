# Independent nonauthor audit of A3

Terminal verdict: CHECKPOINT.

## Object and exact binding

Reviewer: C082 R_PHYSICS; RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Requested gpt-6-astra/ultra, backend identity UNVERIFIED. No author verdict, native verifier return, or historical claim status was used as a premise.

Reviewed complete object:
phase_076/tasks/A3/PROOF.md
SHA256: 08D31FBA1A55F319BFDDD132AE096A030E22C812419AEDE0B41BC01B712A402A.

The initial read was of its 21,128-byte predecessor, subsequently preserved as PROOF_v1_before_phase030_dedup.md, SHA256 00C2CA17E29260B5B169856FA8B8D1D772CA7A9EAAFA6ED83EB1E3533779D0BA. A line comparison then identified exactly two added provenance paragraphs and a blank line in the carrying 22,633-byte proof; both added paragraphs were read. Their cited phase030 S.md and P.md Sections 1–9 were then read for the relevant deduplication and direct-problem boundary.

The author computational tests are not needed for the theorem. Their displayed elementary formulas were reconstructed directly; no numerical output is used as a premise of this audit.

## Mathematical assessment

No gap was identified in the exact scoped theorem and Lemmas 1–5 as bound above. This is an independent informal audit finding, not service verification, formal verification, or a proof of the original problem.

### Physical parameter dependence

The same fixed obstacle, fixed d, and coefficient-one family exp(i κ x.d) are used. The combined layer uses fixed real eta>0. With the stated exterior/interior jump convention, exterior zero gives interior value v=-phi and interior derivative partial_n v=i eta v. Imaginary Green identity makes its boundary value zero, and the zero Cauchy data give v=0 and phi=0. Thus no interior Dirichlet eigenfrequency is excluded.

The compact smooth-surface mapping and jump facts are standard dependencies, stated with their needed hypotheses and local justification. Operator-norm analytic kernels and the local inverse Neumann series justify parameter differentiation. The older phase030 fixed-sphere variational argument supplies an independent direct-problem derivation with the same all-mode incoming datum and also covers every positive real k.

### Radiation of the derivative difference

The proof correctly uses the difference after equality at k. Both zeroth-order Cauchy traces on the enclosing fixed sphere are zero. Differentiating the exact representation therefore removes all kernel-derivative terms. This proves ordinary outgoingness and identifies the derivative far field without differentiating a nonuniform large-radius remainder.

No claim that an individual parameter derivative is a homogeneous outgoing field is used. The equation for an individual total derivative retains -2kU, including the derivative of the common incident family.

### Complete comparison geometry and zero trace

The proof uses Omega=G2 minus closure(E_infinity), not the potentially smaller zero-free global component V. This is essential: derivative data matching controls the old-wall boundary of Omega but does not force a derivative to vanish on any extra internal zero wall of V.

All original-wall pieces and hidden common-fluid pockets are kept. Both u=U2 and v=partial_k U2 have whole continuous zero trace on Omega. The original-wall zero extensions are Lipschitz, and the distance cutoff puts them in H01(Omega) without a regularity assumption on the artificial boundary. Unique continuation in connected G2 gives u nonzero.

### Pairing and scope

The weak equations B(u,phi)=0 and B(v,phi)=2k integral u conjugate(phi) yield 2k||u||^2=0 by Hermitian symmetry. No spectral simplicity, sign of a normal derivative, scalar optical functional, or finite angular truncation is needed.

The contradiction proves only that distinct fixed obstacles cannot have BOTH equal far-field value AND equal frequency derivative. A simple zero of the vector-valued difference is entirely compatible with the original single-frequency hypothesis.

### Quantitative component statement

Lemma 4 is valid on a bounded global component V without assuming that its frequency derivative lies in H01. The bound

    dist_k(partial_k U,H01(V)) >= sqrt(2) ||U||_L2(V)

follows by testing the forced equation with U, subtracting an arbitrary h in H01, and using ||U||_k=sqrt(2)k||U||. The absence of a factor k in the final lower bound is correct after cancellation.

The smooth complete-boundary formula has the correct positive sign:
integral_Sigma partial_k U conjugate(q)=2k integral_V |U|^2.
The original-wall term vanishes because its own trace is identically zero throughout the frequency family. This is justified trace differentiation, not deletion of a physical source.

### Physical dilation and translation

The exact transformation

    F_{a+t(D-a)}(omega;k)
      =t exp(ik(1-t)a.(d-omega)) F_D(omega;tk)

preserves coefficient one. At a matched value, all factors multiplying the zeroth-order far-field difference vanish upon differentiation; the remaining derivative is k delta_F'. The local pair-dependent L2 lower bound follows from a nonzero Banach-valued first derivative. No uniform bound, global monotonicity, or positivity of a minimum is asserted.

The hostile sphere formulas and radial trace example have the stated signs. They are explicitly auxiliary tests or necessary-mode tests, not a full same-data pair.

## Provenance and contribution

The original frequency mechanism is not new to this workspace. Phase030 already contains the strictly nested-pair derivative identity, full outgoing frequency dependence, first-order frequency isolation, a physical scalar false-positive test, and the exact warning that positive curvature does not exclude zero.

The carrying scope added by the reviewed A3 object is the arbitrary-pair rough comparison defect, with no nesting or regular artificial boundary, plus the displayed general rough-component quotient bound and the exact simultaneous-dilation consequence. No literature novelty or priority conclusion follows from the searches or this audit.

## First unsupported arrow toward the original target

A3's proof does not contain an unsupported line inside its stated theorem. The first unsupported arrow if promoted to the original goal would be:

    a coincidence has nonzero frequency/common-dilation derivative
    => the coincidence does not exist.

That implication is false as general reasoning; a differentiable vector-valued map can have an isolated simple zero. The original single-frequency task therefore remains unresolved.

## Reproduction

Read the exact bound A3 proof and its preserved predecessor; compare the two added provenance paragraphs. Reconstruct Lemma 2 on a fixed enclosing sphere and the weak pairing on Omega. Check all-mode fixed-plane scaling directly. The author hostile calculations are optional corroboration, not carrying dependencies. No reviewer-side verifier or numerical certificate was invoked.

