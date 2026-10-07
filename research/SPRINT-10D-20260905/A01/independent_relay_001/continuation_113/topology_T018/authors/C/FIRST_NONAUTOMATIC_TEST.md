# C113 author C — first nonautomatic test on the shared U(rho)

AUTHOR derivation, not acceptance. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE.
Requested model/effort gpt-6-astra/ultra; backend UNKNOWN. Same stage and
same C111 positive-phase S*=S(tau/4); no new exact state or new lead.
No descendants or memory/search-memory/verifier requests. This file is
an early synchronization record; subsequent corrections are appended.

## Actual object and immediate finding

Use exactly `../../ACTUAL_TUBE_AND_SOURCE.md`, definition001, in the
UNCENTERED y coordinates. In particular I=(1-t)q0+t p+sum c_j Q_j,
U=I+P_A[-I|A], F=U|B, a=partial_nA U, b=partial_nB U. Here A and B
denote the uncentered materials in that file. All complete fields and
all angular modes remain. S* is not replaced by spheres.

There is an explicit real-domain forward bound on every strictly
star-shaped point of this U, using only its actual radial support,
area, separation and the literal finite-wave coefficients. No unknown
correction velocity or shape inverse is a premise. This improves the
real-flux inputs of C112 C005 but does NOT pay the complex-ellipse
real inverse or the joint finite head. Details and finite transport
constants will be written in `FORWARD_FLUX_BOUND_001.md`.

For an uncentered wall Sigma put

    m=min_Sigma y.n>0, R=max_Sigma |y|, A=area(Sigma),
    dG=2R/m+sqrt(R/m), dF=2sqrt(1+R^2)/m.

For the WHOLE exterior outgoing solution w=P_Sigma[f], an elementary
Rellich identity proves

    ||partial_n w||_L2 <= dG ||grad_Sigma f||_L2+dF ||f||_L2.  (1)

Proof mechanism: integrate the divergence of

    P=2 Re[(y.grad conjugate(w)+conjugate(w)+i|y|conjugate(w))grad w]
                        -y(|grad w|^2-|w|^2).

Its divergence is |grad w-i y/|y| w|^2>=0. The outgoing spherical
expansion makes the large-sphere boundary integral tend to zero, so
integral_Sigma P.n<=0. With D=||partial_n w||, G=||grad f||,
F0=||f||, this gives m D^2<=R G^2+2(R G+sqrt(1+R^2)F0)D;
solving this quadratic gives (1). Boundary normals point into fluid.
This argument retains the entire exterior field, not a shell inverse.

Let d_j=j_j(b_seed)-E_j j_j(a_seed),

    K_j=|gamma/(alpha v d_j)|, Z=sqrt(181)/100,
    S(I)=(1-t)(|H0(a_seed)|+|zeta||H3(a_seed)|)+t
                            +|zeta|sum_j |c_j| K_j.

The exact plane integral for j_l(r)P_l(y3/r), l=0,1,2,3, gives
|I|<=S(I), |grad I|<=S(I) on real space; the vector inequality follows
by integrating unit vectors, with no dimension-dependent unknown.
Thus on A, ||a||_L2<=sqrt(A_A) S(I)(1+dG_A+dF_A).

If g=dist(A,B)>0, set

    G0(g)=1/(4 pi g),
    G1(g)=(g^-1+g^-2)/(4 pi),
    G2(g)=(g^-1+3g^-2+3g^-3)/(4 pi).

Green representation and (1), applied to f=-I|A, give the explicit
whole-field bounds on B

    ||U||_C0(B)<=S(I)[1+A_A(G1+G0(dG_A+dF_A))],
    ||b||_C0(B)<=S(I)[1+A_A(G2+G1(dG_A+dF_A))].       (2)

These are actual finite forward bounds. A uniform version needs lower
m_A and g and upper R_A,A_A on the chosen radii; those are directly
geometric quantities, not a hidden inverse condition. The common U
already has a gap reserve. Small-radii support bounds follow from the
literal meridian and are being recorded explicitly. Real bounds (1)-(2)
do not imply a critical-width analytic bound.

## Off-zero projection derivative: the term being tested

Phase normalize f=e^-i chi F and b0=e^-i chi b. At fixed u use the
actual R,S projections of C112, bR=R b0, m_b=S b0/bR,
J_b=S-m_b R. If bR has a legal reciprocal, then exactly

    D(J_b f)=J_b Df-(Rf/bR) J_b(Db0).                 (3)

For an outer NORMAL variation h with fixed A and fixed source,

    Df=b0 h,
    Db0=-h[H_B b0+(Delta_B+1)f]-grad_B h.grad_B f,
    D(J_b f)=(Rf/bR) J_b[h(Delta_B+1)f
                                      +grad_B h.grad_B f]. (4)

The H_B term vanishes because J_b b0=0. Thus a generic off-zero
projection contains a first derivative of h multiplied by a residual-
dependent coefficient. It is not part of C112's zero-state smoothing
remainder. At f=0 it vanishes. If the coefficient of grad h is nonzero,
the term requires an analytic-width loss or a stronger input order;
smallness of its coefficient alone is not same-space boundedness.
I have NOT yet established nonvanishing on this exact shared U and do
not claim failure of every possible fixed-anchor/normal-graph chart.

There is an exact finite transport identity at fixed u,

    (J_b-J_b*)f=-(Rf/bR) J_b*(b0-b0*).                (5)

It is useful for comparison, but it does not bound a derivative of a
normal on the wrong space. Fixed-anchor output coordinates remove
this particular derivative only if the entire equivalent residual
system and its weighted constant recovery are retained.

## Flux, source, and route boundary

Every actual point satisfies Im integral_B conjugate(F)b=0. The weighted
scalar is beta=Im[conjugate(zeta)e^-i chi integral_B b]. The new finite
bound (2) pays its numerator/L1 factor without assuming a real inverse.
It does not by itself prove beta stays separated from zero.

The u/t column still contains BOTH source-centered deviations:

    M q_m/t=e^i chi[-(eta_B/t)sinc(eta_B)/(a_seed(b_seed+eta_B))
                    +E((eta_A/t)sinc(eta_A)/(a_seed(a_seed+eta_A)))].

On the shared U, eta_i/t must be paid using actual finite geometric
deviation and t>=t0/2, not copied from the old section's factorization.
The exact fixed-geometry phase t-factor does not remove this cost.

Current first unresolved arrow: extend the COMPLETE real joint
linearization, including (3)-(4), to paid analytic scales on this same
U with an actual quantitative joint inverse/feedback bound. The new
real forward estimate does not establish either proposed route.

Read scope so far: full current task/USER_TASK/boundary and all309 source
manifest entries parsed; shared candidate full; all mandatory C112
A001-004/B001-004/C001-005, RESULT/REVIEW_COVERAGE and packet
STATEMENT/SOURCE_BINDINGS full (a truncated A002 middle was reread).
Old verdicts are not premises. Source hashes and exact read outputs
are recorded in READ_EVENTS.jsonl/RAW_READ_OUTPUT.txt. C111/older
carrying dependencies are being read at their needed proof scopes.

New exact states: none. Confirmed expansion of old coverage: none.
Auxiliary source removed: no. No counterexample to CB/SC is claimed.

## Appended domain and mechanism synchronization

The lead's definition002 supersedes the geometry-norm wording used
at this early checkpoint: use H_g=H_infinity-eta, retaining H_c as
before; no extension past the old closed H_infinity is assumed.
All subsequent estimates are on U002. The moving-projection test
above is NOT an obstruction to the frozen physical row operation.
That operation was actually followed through in files003 and005,
with a definite real mixed bound, exact raw remainder and an
explicit conditional e^2/t majorant. See RESULT.md for final scope.
