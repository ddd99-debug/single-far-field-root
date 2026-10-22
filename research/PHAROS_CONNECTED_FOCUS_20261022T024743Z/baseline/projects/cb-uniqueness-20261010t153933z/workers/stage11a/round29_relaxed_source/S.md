# Common scalar relaxation of an actual nested matching sequence

execution_backend: PHAROS. Worker stage11a, continuation round29.
Status: AUTHOR_UNVERIFIED. This is one bounded proof probe, not a fact or a
verifier verdict. TASK.md forbids fact_submit in this assignment.

## Setting and notation

Fix the original real k>0, d in S^2 and coefficient-one incident field
p(x)=exp(ik d.x). A legal CB obstacle is a nonempty bounded open material in
R^3 with path-connected material, a complete smooth embedded one-sided
connected boundary, and connected own exterior. U_E=p+s_E is its actual
sound-soft total field, and u_E denotes its material-zero extension. The
outgoing far field has the FF4 normalization
s_E(r theta)=exp(ikr) F_E(theta)/(4 pi r)+O(r^-2).

Let A be a fixed smooth legal reference, let Q=B_L contain its closure, and
suppose an actual sequence of distinct legal matched pairs (B_j,D_j) obeys

    closure(B_j) compactly contained in D_j,
    F_Bj=F_Dj for every observation direction,
    D_j=Phi_j(A),  Phi_j -> Id in C^infinity,
    u_Dj -> u_0:=u_A strongly in H^1(Q).                         (S1)

The maps are the identity near the outer sphere. A fixed smaller ball
B_R, R<L, contains every D_j after discarding finitely many indices.
No regularity, topology type, capacity, gap or response bound is imposed
uniformly on B_j. For the assigned oblate reference, the reduction to (S1)
is exactly accepted fact f0504a2b98a31670, parts 0, 2 and 4, at its C142
reference hypotheses. We do not re-prove that reduction or its reference
certificate. The full nested-field identification is also the setting
of accepted fact ccec61f8b1a236b2.

Set L_k=Delta+k^2, Omega_j=D_j\closure(B_j),
w_j=u_Bj-u_Dj, t_j=||w_j||_L2>0 and T_j=L_k u_Dj. All compactly supported
fields and sources are extended to R^3 when needed. The distribution
T_0=L_k u_0 is q_0 dS on partial A, where q_0=partial_n U_A and n points
from A into its exterior. Pairings with H^1(Q) use a fixed cutoff equal
to one near all the material; thus no boundary term at partial Q is hidden.

Let T_k:H^(1/2)(partial Q)->H^(-1/2)(partial Q) be the full outgoing
exterior Dirichlet-to-Neumann map, with radial outward normal. Define

    a(z,psi)=int_Q(grad z.grad conjugate(psi)-k^2 z conjugate(psi))
              - <T_k gamma z,gamma psi>,
    ell_p(psi)=<(partial_r-T_k)p,gamma psi>.                    (S2)

No finite-mode truncation is made. Dualities in complex formulas are
linear in the field and conjugate-linear in the test. In real component
formulas they are ordinary real distribution pairings.

The relative H^1 capacity in Q is used for quasi-continuous representatives.
A capacitary measure mu belongs to M_0^+(Q) if it is a nonnegative Borel
measure, allowed to take +infinity, vanishes on sets of capacity zero, and
is outer regular with respect to quasi-open sets. Define

    V_mu=H^1(Q;C) intersect L^2(mu;C),
    V_mu,0=H_0^1(Q;C) intersect L^2(mu;C),
    a_mu(z,psi)=a(z,psi)+int_Q z conjugate(psi) dmu.             (S3)

The norm on V_mu is (||z||_H1^2+int|z|^2 dmu)^(1/2). This is an energy
domain, not an assertion that all smooth tests have finite mu-energy.
Write lambda_1(A),lambda_2(A) for the first two eigenvalues of the real
Dirichlet Laplacian on A, counted with multiplicity.

## Candidate theorem

After taking a subsequence there is ONE real mu in M_0^+(Q), zero on
Q\closure(A), which works for both real components and all the tests
below. It is selected by the real Dirichlet spaces of B_j, before the
incident phases are considered.

**1. Bounded response.** If t_j is bounded, a further subsequence has
w_j -> w strongly in L^2 and weakly in H^1, with w in H_0^1(A).
Writing u=u_0+w, one has u in V_mu and

    a_mu(u,psi)=ell_p(psi)                 for every psi in V_mu,
    a_mu(w,psi)=<T_0,psi>                  for every psi in V_mu. (S4)

The full exterior field and both exterior Cauchy traces are exactly those
of U_A. In particular, the second equation is an affine constraint; it
cannot be replaced by just the zero-load equation on H_0^1(A).
Moreover w is in V_mu and

    ||grad w||_2^2+int|w|^2 dmu=k^2||w||_2^2.                 (S5)

The case w=0 is retained.

**2. Normalized unbounded response.** If t_j -> infinity, set v_j=w_j/t_j.
Then v_j -> v strongly in L^2 and weakly in H^1, where

    v in H_0^1(A) intersect V_mu,  ||v||_2=1,
    a_mu(v,psi)=0                         for every psi in V_mu,
    ||grad v||_2^2+int|v|^2 dmu=k^2.                         (S6)

All real resonant directions are kept. Neither the existence of this
branch nor the existence of a matched sequence is asserted.
For BOTH branches the SAME measure also has the necessary spectral
property

    dim_R E_mu^A >= 2,                                      (S6a)
    E_mu^A={e in H_0^1(A;R) intersect L^2(mu):
       int grad e.grad psi+int e psi dmu=k^2 int e psi
       for every real psi in H_0^1(A) intersect L^2(mu)}.

Only the actual normalized field is asserted to lie in the full
outgoing kernel. The two interior modes in (S6a) need not both have zero
outer Cauchy reaction. This retains the two real directions even if
the leading normalized field has only one phase. In particular the
original sequence already forces lambda_2(A)<=k^2.

**3. Complete two-component energy defect and weighted-source restriction.**
In either branch write z_j=w_j, z=w, or z_j=v_j, z=v, respectively, and
z_alpha=Re z, Im z for alpha=1,2. Then, locally as signed measures in Q,

    grad z_j,alpha.grad z_j,beta dx
      -> grad z_alpha.grad z_beta dx+z_alpha z_beta dmu.        (S7)

There is no further unidentified gradient-energy defect. The defect
matrix is the rank-one density z_vec z_vec^T with respect to this SAME
mu; its integrated matrix need not have rank one. Each weighted measure
is finite. With S_z=L_k z, every real eta in C_c^infinity(Q) satisfies

    <(S_z)_alpha,eta z_beta>=int eta z_alpha z_beta dmu.        (S8)

Consequently this matrix of pairings is symmetric and positive
semidefinite for eta>=0. For every real a=(a_1,a_2),

    <a_1(S_z)_1+a_2(S_z)_2, eta(a_1 z_1+a_2 z_2)> >= 0.       (S9)

Also div Im(conjugate(z) grad z)=0 distributionally, and, for psi in
V_mu,0, the normalized source obeys

    |<S_v,psi>| <= sqrt(k^2-||grad v||_2^2) ||psi||_L2(mu).    (S10)

This estimate does not extend to a fixed test of infinite mu-energy.
The local positive-semidefinite/current consequences can also be
derived from local energy and weak compactness. The new identification
is their common scalar defect measure and its exact energy domain.

**4. Full source and retained reaction.** In the bounded branch the
COMPLETE limiting physical source T=L_k u=T_0+S_w satisfies

    <T,psi>=int u conjugate(psi) dmu          (psi in V_mu,0).  (S11)

In the normalized branch the same formula holds for S_v and v.
These are restriction identities on the energy domain. They are not
global distributional identities T=mu u or S_v=mu v. A complete source
can contain a nonzero reaction annihilating V_mu,0. If mu is locally
finite, all compact smooth tests are admissible and the usual
distributional product is valid; the general theorem does not assume
this. The proof gives the precise extension/reaction formulation.

If K is the reference focal disk, or any compact zero-volume subset
with connected complement, S_v is nonzero and not supported only on K.
Every entire Helmholtz moment of S_v is zero. Thus the earlier off-core
nonradiating-source alternative is restricted, but not eliminated.

**5. Original-load information at its remaining order.** At every finite j,

    a(w_j,psi_j)=<T_j,psi_j>                 (psi_j in V_j),
    V_j={psi in H^1(Q):psi=0 q.e. on closure(B_j)}.            (S12)

For each psi in V_mu there are bounded energy recovery tests psi_j in
V_j, weakly H^1 and strongly L^2 converging to psi, with the same outer
trace; real psi admits real recovery tests. Along the unbounded branch they satisfy

    lim_j t_j a(v_j,psi_j)=<T_0,psi>.                         (S13)

In fact (S13) holds for every such bounded weakly convergent admissible
test sequence. The nonzero affine datum has moved into an order-1/t_j
residual; ordinary variational convergence supplies no rate for it.
The leading zero-load equation (S6) alone does not assert that a bounded
particular solution with the prescribed exterior Cauchy data exists.

**6. Two tests of the result.**

(a) Whenever lambda_1(A)<k^2, there are real smooth compactly supported
unit-L^2 fields z in A with ||grad z||_2^2<k^2 whose nonradiating sources
L_k z violate (S9) on a fixed off-K test. Thus this restriction excludes
some candidates satisfying the former support, moment and energy bounds.

(b) In the remaining spectral range lambda_2(A)<=k^2, there is a
specified common positive capacitary medium on Q, with hard barriers
on partial A and an interior nodal set, which supports two independent
real compact trapped fields and an affine family u_0+c_+ e_++c_- e_-,
c_+,c_- in C,
all satisfying the same coefficient-one load and the complete exterior
Cauchy matching. Each of its two real trapped sources is a nonnegative
measure, has zero entire Helmholtz moments, and is detected off K.
It satisfies (S6a), and a complex combination has independent real and
imaginary parts. The barrier reaction is nonzero and remains when the
mu-energy is zero. This is a counterexample to a scalar-relaxation
exclusion, NOT a pair of legal equal-data obstacles or its realization.

No independent upper bound for t_j, no fixed off-core source budget, and
no general CB uniqueness theorem follows. The proof and scope tests are
one author candidate, awaiting any later separately authorized review.
