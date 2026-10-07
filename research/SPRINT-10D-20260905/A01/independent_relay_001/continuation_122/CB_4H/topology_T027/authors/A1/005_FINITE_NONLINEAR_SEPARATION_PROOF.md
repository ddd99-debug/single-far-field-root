# C122 A1 — finite full-response separation on the same torus, v001

## Claim A1-TORUS-LOCAL-001

Fix the original k>0,d and coefficient-one p. After rotation/scaling, use the exact four-parameter family of 004, L=4/k and base q0=(L/4,L/3,0,0). There exist epsilon>0 and c>0 such that for every two real parameter vectors q1,q2 in the epsilon-ball about q0,

    ||Tr_Sigma(U_q1-U_q2)||_{H^(1/2)(Sigma;C)} >= c |q1-q2|.    (5)

The local parameter interval removes tau-periodicity and b-sign redundancy. Consequently two different materials in this parameter neighborhood cannot match. This is a finite simultaneous two-material statement, not only a derivative assertion. It covers the actual whole-wall fields, every angular mode, actual normal zeros, and both signs of each real parameter change. It is an AUTHOR-RESEARCH statement, not independently verified or a terminal CB result.

## Hypotheses and topology

Only the fixed four-parameter corrugated solid-torus family is considered. For every admissible nearby q the explicit torus parametrization in 004 is smooth, embedded and has a>0, rho>0. A vertical shear maps the ordinary solid torus onto it. The ordinary torus exterior is path connected: at each azimuth the complement of its closed disk cross-section in the half-plane rho>=0 is connected and reaches the axis and infinity; rotate or move along the axis to connect different azimuths. The shear is a global diffeomorphism, so all three CB connectedness requirements hold. No theorem about arbitrary CB being unknotted is used. Distinct local q give distinct meridian disk radius/center functions, hence distinct materials. Intersections are allowed; positive distance between the two different walls is NOT assumed.

## Fixed-domain construction with strong geometry costs

In a collar of the base torus use coordinates

    x=(L+r cos chi)e_r(phi)+(b0 cos(3phi)+r sin chi)e3,

with r close to a0>0 and rho bounded away from zero. Choose a smooth real cutoff eta(r) equal to one close to a0 and zero outside a slightly larger collar. Define, on the collar,

    Psi_q(x)=x+eta(r){(a-a0)[cos chi e_r+sin chi e3]
                   +[z0+b cos(3(phi-tau))-b0 cos(3phi)]e3}.

Extend by the identity outside the collar. The cutoff vanishes before either coordinate singularity, so this is a smooth map on all R3 and equals the identity near fixed Sigma. It maps the entire base wall exactly to X_q. Its displacement has arbitrarily small C1 norm for q close to q0, hence it is a global diffeomorphism: |Psi_q(x)-Psi_q(y)|>=(1-Lip(Psi_q-id))|x-y|, properness gives surjectivity, and its Jacobian never vanishes. Select the initial neighborhood so ||DPsi_q-I||<1/2. Its singular values are then in [1/2,3/2], det DPsi_q in [1/8,27/8], and the orientation is positive. The bounded material side is carried to the prescribed disk-filled torus. Every finite C^m norm of Psi_q and its inverse is uniformly bounded on a smaller closed parameter ball by these explicit smooth formulas. There is no passage to a zero-thickness object or merely finite-smooth endpoint.

Put J_q=det DPsi_q and C_q=J_q DPsi_q^-1 DPsi_q^-T. On the FIXED truncated base fluid Omega0=B_R\cl D_q0, set X={u in H1(Omega0):Tr_inner u=0}. The exact bounded operator is

    <A(q)u,v>=int_Omega0 (C_q grad u.grad conj v-k^2 J_q u conj v)
               -<Lambda_out Tr_Sigma u,Tr_Sigma v>.

The full outer load ell_p(v)=<(partial_r-Lambda_out)p,Tr_Sigma v> is fixed and is not zero. Thus the total-field pullback satisfies

    u(q)=U_q composed with Psi_q = A(q)^-1 ell_p.              (6)

All spherical harmonics occur in Lambda_out, with multipliers k h_l^(1)'(kR)/h_l^(1)(kR). Formula (6) retains the mass change as well as the metric. This is only a forward inverse.

## Forward inverse and differentiability; dependency made explicit

The fixed-domain inverse at q0 is the ordinary exterior Dirichlet inverse with exact sphere DtN. The complete local proof used here is C096 p001_PROOF.md, Component 1 Lemma 4.1 and Component 2 P3 (read in full at those exact subsections): the sphere multipliers differ compactly H^(1/2)->H^(-1/2) from -(l+1)/R; an L2 shift makes the volume form coercive modulo compact terms; index is zero. The imaginary part for a homogeneous solution equals the nonnegative complete outgoing flux; all-mode expansion then forces zero outside the sphere and analyticity propagates it through the connected fluid. This proves kernel zero and hence the bounded inverse. Boundary lifts treat inhomogeneous traces. No uniform bound over arbitrary geometries is imported.

For clarity, all-mode zero-far-field continuation in the current normalization s=e^{ikr}f/r is: s=sum c_lm h_l^(1)(kr)Y_lm, f_lm=(-i)^(l+1)c_lm/k. The C096 convention had a factor 4pi in f; no flux or far-field factor from that convention is silently reused here.

Because J_q,C_q depend C2 on real q in L-infinity, A(q) is C2 in bounded-operator norm X->X*. Let B=||A(q0)^-1||. Shrink to a closed parameter ball on which ||A(q)-A(q0)||<=1/(2B). The Neumann series gives ||A(q)^-1||<=2B. This is a rigorous neighborhood-existence assertion, not an evaluated numerical radius. Set

    c1=sup ||D A(q)||, c2=sup ||D^2 A(q)||, T=||Tr_Sigma||.

They are finite on that ball; derivatives are operator norms with the fixed Euclidean parameter norm. From the actual inverse derivatives,

    D u[h]=-A^-1 D A[h] u,
    D^2 u[h,h]=2 A^-1 D A[h] A^-1 D A[h] A^-1 ell_p
               -A^-1 D^2 A[h,h] A^-1 ell_p,

and polarization (or the symmetric bilinear formula), a valid bound for the complete response F(q)=Tr_Sigma U_q is

    ||D^2 F(q)|| <= K := T ||ell_p|| (16 B^3 c1^2+4 B^2 c2).   (7)

Identity near Sigma ensures no omitted trace transport. The bound controls the full H^(1/2) response. No weak far-field inverse, angular truncation, separate uncontrolled high tail, or unproved small-normal-data stability is used.

## Strict lower bound and finite remainder

Record 004 proves L0=DF(q0):R4->H^(1/2)(Sigma;C) is injective as a real map. The only nontrivial geometric rank step is the explicit normal profile (3); at chi=0 it forces the radius coefficient to zero, and the remaining constant/cos(3phi)/sin(3phi) coefficients then vanish. The actual normal derivative may have arbitrary zeros, because no open zero patch is possible and density suffices.

Compactness of the real unit sphere in R4 gives

    sigma=min_{|v|=1} ||L0 v||_H > 0.

Choose epsilon small enough that the epsilon-ball lies in the inverse/geometry neighborhood above and K epsilon<=sigma/2 (if K=0 the latter restriction is unnecessary). For q1,q2 there, integrate DF along their straight parameter segment. The segment stays in that same ball, and

    ||F(q1)-F(q2)-L0(q1-q2)||_H <= K epsilon |q1-q2|.

The reverse triangle inequality proves (5) with c=sigma/2. This controls arbitrary simultaneous signed changes of both torus materials in this neighborhood, not just a one-sided update of one fixed body.

## Exact limitations and first open arrow

The constants sigma and B have exact mathematical definitions and strict positivity/finiteness proofs, but their values and a useful explicit neighborhood size have NOT been computed. This is not a quantitative certificate for a proposed finite matching step. The nonlinear bound is local in the specified four-parameter family and cannot be extrapolated to general smooth wall controls or finite changes outside it.

Thus this positive construction attempt has found no non-diagonal protected matching state. Its first open arrow is: determine whether the ACTUAL finite a,b-dependent responses in the exact matching equations of the next record ever match for distinct parameters outside this proven local neighborhood. A2 must use these same tori and source if pursuing that arrow. Neither the screw-mode obstruction nor this finite local statement settles nested toroidal shells at arbitrary size or all CB.

## Reproduction

Recompute X_chi cross X_phi and (3); verify rigid covariance in 001; use zero-boundary/zero-normal weak extension to establish density; run the fixed-domain operator differentiation above without dropping J or any DtN multiplier. No computational solver, floating-point certificate, MFS, optimization, scan, numerical continuation, interval enumeration or formalization has been used.
