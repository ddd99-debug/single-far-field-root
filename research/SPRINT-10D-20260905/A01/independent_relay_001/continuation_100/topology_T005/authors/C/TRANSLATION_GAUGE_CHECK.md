# Translation degeneration: independent author check and gauge boundary

This is an author-side check of a lead proposal, not a nonauthor review. The lead supplied the proposed `(1-t)` mechanism and its exact T004 dedup. No unseen lead proof is attested here. The following calculations are reconstructed directly.

## Statement and actual domains

Normalize by the fixed similarity to k=1,d=e3. Let A be compactly contained in B, with smooth whole boundaries and connected exterior of A. Let U=g+w be the actual exterior solution of A, with w outgoing, and assume U=0 also on the whole boundary of B. The incident is the entire function

`g=(1-t)q0(lambda)+t p`, `p=e^{ix3}`.

Let `q_A=partial_nuA U`, `q_B=partial_nuB U`, `E=Tr_B P_A`, `M f=f|B-E(f|A)`. Both material normals point into their own exterior. For real normal velocities define

`J(h_A,h_B)=-E(q_A h_A)+q_B h_B`.

The exact axial translation pair `v_A=e3.nu_A`, `v_B=e3.nu_B` satisfies

`J(v_A,v_B)=-(1-t) M Kq0`, where `K=i-partial_3`.       (T1)

This is a necessary identity at each actual exact auxiliary state; it asserts no existence of such states up to t=1.

## Complete derivation

Translate both solids by s e3 and set `U_s(x)=e^{is}U(x-s e3)`. It solves the same Helmholtz equation on the full translated exterior. Its entire incident is `g_s(x)=e^{is}g(x-s e3)`, and its scattered remainder is outgoing. All translated zero walls stay zero. Differentiation at s=0 gives normal velocities v_A,v_B and incident derivative Kg. Since Kp=0, Kg=(1-t)Kq0. The complete differentiated wall equation gives (T1). This calculation preserves the actual inner source, complete outer trace, all modes, and both normal motions. Tangential terms vanish at the exact zero traces. It does not evaluate a field in either solid.

The same argument works for any translation vector, with `K_v=i(e3.v)-v.grad`. Axial translation alone stays in the C095 axisymmetric space and therefore already tests that actual inverse; transverse translations need the full nonaxisymmetric setting.

## N/R/J/K projection and the conditional quantitative bound

Use exactly the C095 phase normalization and projections, when their denominators and spaces are actually valid at the state. Write normalized normals c_a,c_b; `b_R=R c_b`; `J_b f=S f-(S c_b/b_R)R f`. Real multiplication implies `J_b(c_b h_B)=0`, without dividing by the individual complex normal. Then

`L_*(v_A,0)=(1-t) P_{>=1}[(v alpha/gamma) J_b(e^{-i chi}M Kq0)]`.       (T2)

Here `L_*(h,d)=P_{>=1}(A_*h-d1 G1-d2 G2)` is the full actual augmented real operator of C095, not a finite modal section. In particular (T2) uses the incident forcing on the right and no variation of the prescribed controls on the left. The sign follows from (T1): `E(c_a v_A)=c_b v_B+(1-t)e^{-i chi}M Kq0`.

Suppose along actual exact states approaching 1 that:

* this same operator is invertible in specified domain/range norms;
* the norm of the projected right-hand factor in (T2) is at most C;
* `||(v_A,0)|| >= c0 > 0` in the domain norm.

Then necessarily `||L_*^{-1}|| >= c0/[C(1-t)]`. If the right-hand factor vanishes, injectivity already fails because the translation velocity is nonzero. These are the precise assumptions needed for the rate, not consequences of smoothness/topology alone.

A compact family of controlled analytic embeddings, bounded local inputs and actual forward maps, nondegenerate b_R, and uniform norm identifications can supply the stated upper bound. Such conditions must be proved or explicitly assumed. For the lower bound, a bounded closed material cannot have nu_A.e3 identically zero: at an axial height maximum the normal is axial. A quantitative L2 version follows from `int_A 1=int_boundaryA x3 nu3` and Cauchy--Schwarz if volume has a positive lower bound and support and area have uniform upper bounds. Analytic norms must uniformly dominate this physical L2 norm. A degenerating norm identification cannot certify a uniform physical inverse.

The old endpoint kernel is **not new**: T004 authors/B/PROOF.md §4, fully read, already proves it. The conditional rate and its translation through the actual C095 projection are the possible new scope, subject to lead's complete freezing and review. Divergence of an inverse norm is not proof that the actual continuation forcing excites its bad direction, that no bounded solution branch exists, or that the original target is impossible.

## Exact degree-four obstruction to a parameter-only gauge

Set `J_l=j_l(r)P_l(mu)` and write `q0=A0 J0+A3 J3`, where `A3=-i e^{i chi} zeta H3(a) != 0`. The radial and Legendre recurrences give

`partial_3 J_l = l/(2l+1) J_{l-1} - (l+1)/(2l+1) J_{l+1}`.

For example derive it by `partial_3=mu partial_r+(1-mu²)partial_mu/r`, insert `(1-mu²)P_l'=l(P_{l-1}-mu P_l)`, then the two spherical radial recurrences. Thus the J4 coefficient of Kq0 is `(4/7)A3`, nonzero by the Wronskian and zeta!=0. The lambda tangent span has only degrees 0 and 3. The exact Q1,Q2 read from C095 have only degrees 1 and 2. No combination of these, even with arbitrary complex coefficients, cancels degree 4. Therefore reparametrizing only the old lambda and controls cannot implement the translated incident. This uses one exact nonzero coefficient of the full field, not a truncated solve.

## What a legitimate centering gauge actually changes

For the endpoint p, common translation preserves equal-data existence, although it changes the common far field by its known direction-dependent phase. One may choose a centered representative of each pair without changing CB/SC existence. Therefore an endpoint translation kernel alone is never a geometric nonexistence proof.

For the affine auxiliary problem, let s be the axial centroid of A and put `A_tilde=A-s e3`, `B_tilde=B-s e3`, `U_tilde(x)=e^{-is}U(x+s e3)`. The exact centered equation is

`Z(Phi_tilde, (1-t)e^{-is}q0(lambda;x+s e3)+t p + sum_j c_j e^{-is}Q_j(lambda;x+s e3))=0`,

together with the chosen centering condition. All fields here are entire; every translated harmonic and both real controls remain. This is an exact coordinate reformulation only when s is retained. At c=0 its incident derivative with respect to s is `(1-t)e^{-is}(partial_3-i)q0(x+s e3)`. It still has a small column near 1. Discarding s before 1 restricts the original affine problem; at 1 it becomes an auxiliary reference with no physical effect.

Alternatively one can formulate a truly reduced endpoint operator on centered shapes. Removing the translation direction from its domain requires a corresponding analysis of the actual range, adjoint/cokernel and solvability conditions. It is not the old full inverse. No claim that the quotient operator is noninvertible is made here; no proof of its invertibility is available either. In particular one cannot remove a kernel vector, keep the original codomain by fiat, and inherit a bounded inverse.

Rescaling the small source-center variable by 1/(1-t) rescales the physical displacement norm. A resulting bounded matrix/operator estimate does not bound actual translations or give compact geometry. The endpoint loss must be measured in norms controlling physical motion.

## First unsupported arrow, limitations and reproduction

The first unproved implication in using (T2) as a global obstruction is: **the actual affine continuation forcing necessarily has an uncancelled component in the degenerating direction, forcing loss of legal geometry before the endpoint.** That does not follow from the norm lower bound. A centered quotient or compatible right-hand side can evade the inference without contradicting (T1)–(T2).

Reproduce by differentiating the explicitly translated physical solution, applying the exact read C095 R/S/J projection, and checking the degree-four coefficient with the displayed recurrences. No numerical field, old A code, verifier or Lean call is used. No independent acceptance is claimed.
