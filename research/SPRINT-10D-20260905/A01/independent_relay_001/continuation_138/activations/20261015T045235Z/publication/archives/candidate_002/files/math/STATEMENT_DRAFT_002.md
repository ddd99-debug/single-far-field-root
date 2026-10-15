# C138 unrestricted T_sph — statement draft 002

Status: AUTHOR_CANDIDATE for a fresh independent native review. This is a new packet; the correct review of packet 001 covers only its restricted algebraic-patch theorem and is not a verdict on this candidate. RH_MODE=RETHLAS_ONLY.

## Exact theorem to review

For every k>0, d in S^2, a>0 and c in R^3, fix the incident field p(x)=exp(ik d dot x) with coefficient one. Let D be any bounded C-infinity admissible CB sound-soft obstacle with connected own exterior G_D=R^3 minus closure(D), with c in D and closure(D) compactly contained in B_a(c). Then the complete complex far-field patterns of D and B_a(c) for this same incident field are unequal.

There is no star-shapedness, convexity, analyticity, low-frequency, spectral simplicity, near-sphere, concentricity or radial-graph hypothesis on D. All boundary components are included. This is the specified sphere-versus-strict-inner-obstacle subcase T_sph, not general N/CB uniqueness.

## Exact field used in the proof

For A=ka, t=k|x-c|, z=k(x-c) dot d and mu=z/t, the continued sphere total field, after removing only exp(ik d dot c), is

    V_A(t,z)=exp(iz)+i exp(it) B_A(t,z)/t,
    B_A(t,z)=sum_(l>=0) a_l(A) Q_l(i/t)P_l(z/t),
    a_l(A)=(2l+1)j_l(A)/h_l^(1)(A),
    Q_l(w)=sum_(m=0)^l (l+m)!/[m!(l-m)!](w/2)^m.

Every angular mode and the complete outgoing tail are retained. The formula is holomorphic for complex t!=0,z and agrees with the complete C059 punctured-space continuation on real arguments. It is not a physical evaluation through a solid or through the center.

## Carrying lemma included in this review

Let C be a nonempty closed connected pure one-dimensional complex analytic subset of C_mu x C*_t. Suppose |t| is bounded on C over every bounded mu disk and for a finite L>0,

    |Im((mu-1)t)|<=L(1+|mu|) on C.

Then t is constant on C. Neither proper projection, finite global sheet number, a meromorphic radius graph nor exclusion of t->0 ends is assumed. The proof supplies a disk maximum principle whose comparison functions vanish at those ends, a tanh comparison and a subharmonic fiber envelope.

The exact two correlated common-zero equations for W_A(t,mu)=V_A(t,t mu) and its holomorphic conjugate supply both hypotheses of this lemma. The proof also includes the construction of the required closed pure-dimensional component from the physical wall germ, entire-wall axisymmetry with all q zeros retained, local analyticity derived at a regular point, and the full-degree C059 argument forcing any positive constant zero radius to equal A. These are claims to be checked together in the fresh review, not assumed from packet 001's acceptance.

## Review and scope boundary

The author has not invoked verification. The outer coordinator controls the one independent native review after this packet is frozen. At freeze T_sph remains unaccepted pending the actual new verdict. No global novelty, general N/CB result, formalization, or final nonauthor adjudication is asserted. Failure of this candidate would leave the actually accepted packet 001 restricted result intact.

## Original complete task text

The original input follows verbatim for lineage. Later user instructions prohibit Git writes and Horizon in this author lane and preserve the original T0 and hard end; those operational restrictions override the earlier operational clauses below. The mathematical target is unchanged.

