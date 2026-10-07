# Coincident-rim complete response test: lead reconstruction

AUTHOR_RESEARCH, not part of packet01 and not covered by its pending reviews. This was reconstructed from the current user-supplied proposal and the already proved-in-draft energy framework. The exact root note was requested at a path inside the workspace and has not yet been read at this version. The two existing reviewers remain on their unchanged first object; no new author or reviewer context was opened.

## Exact finite geometry

Normalize only y=k O^T x, Oe3=d, and retain p=exp(i y3), coefficient one. Fix b,h>0, H>h, 0<c<1 and 0<delta<1. Set e_delta(omega)=exp(-((omega3-c)/delta)^2), and

    R1,delta=b+H e_delta,
    R2,delta=b+h+(H-h+delta)e_delta.

Let Dj,delta be their complete radial interiors. Each positive smooth radius gives a ball-like material and one connected whole boundary and exterior by the explicit radial diffeomorphism in packet01 Part A Lemma1. Moreover

    R2,delta-R1,delta=h(1-e_delta)+delta e_delta>0.

Thus for every finite positive delta they are distinct, strictly nested and have disjoint walls, with a positive gap depending on delta. At omega3=c that radial gap is delta, so no uniform separation is claimed. Every wall is analytic and included. There are no extra incident controls, artificial ports or removed wall sources.

For delta decreasing, both e_delta and (H-h+delta)e_delta decrease pointwise. The compact materials decrease to

    K1=closed B_b union {r omega:b<=r<=R, omega3=c},
    K2=closed B_(b+h) union {r omega:b+h<=r<=R, omega3=c},
    R=b+H>b+h.

K1 is contained in K2 and their exterior common fluid is G2. Each complete exterior is connected by radial escape. The outer rims coincide, so the exposed-tail argument of packet01 Part A Lemma6 does not apply.

## Fixed-space convergence is still valid, with the new hypotheses checked

Choose L>R+2, and use H1(B_L). Let Vj,delta consist of the ambient H1 functions zero almost everywhere in Dj,delta, and let Vj,* be the H1 closure of their increasing union over 0<delta<1. For the second family monotonicity was just proved including its changing height; it is not an assumption that the old height remains fixed.

All finite materials lie inside B_(R+1). Every compact set avoiding Kj avoids Dj,delta eventually by nested compactness. Each smooth compact patch of the interior of the limiting sheet lies inside every finite Dj,delta. Therefore its trace is zero on Vj,* by bounded smooth interior trace, from both sides. Functions supported in a common outer collar are in every space, and compact smooth fluid test functions eventually belong. Strong recovery and weak closedness are exactly the closed-union arguments, with no identification of an unproved larger screen space.

On the same ambient space use the fixed complete form

    a(u,v)=integral_B_L(grad u.grad conjugate(v)-u conjugate(v))
             -<T gamma u,gamma v>,
    ell_p(v)=<(partial_r-T)p,gamma v>.

T is the full outgoing sphere DtN of packet01 Part A Lemma3, with every l,m, exact positive flux and compact difference from the decaying Laplace map. The H1 coercive reference, compact remainder and index-zero Fredholm argument are unchanged. Limit injectivity uses the just-checked compact fluid tests, outer collar, connected G_j and the fact that the remaining sheet has volume zero AFTER its trace condition has been retained. Thus it applies to these exact new limit spaces too. The contradiction proof establishes uniform inverse norms for sufficiently small delta. Using the same load and strong recovery gives strong actual-total-field convergence in H1(B_L) after zero extension, and strong full far-field convergence. No constant is imported from a varying smooth-boundary chart, and no uniform inverse is assumed.

Let Uj,* be the limiting fields in their own complete fluids, continued through the outer sphere by p plus the actual outgoing solution. They have zero ball and interior screen traces and the same p at infinity. These objects are limits only; no screen is offered as a permissible positive-width material.

## Consequence of hypothetical equal complete limit data

Suppose their full far fields agree. Outgoing uniqueness outside a sphere and interior analytic continuation identify U1,* and U2,* in the connected common exterior G2. Put b2=b+h. On the sphere r=b2 away from omega3=c, every point lies in G1 and U1,* is smooth across that sphere. The larger field has zero trace from its exterior, because its ambient H1 representative is zero in B_b2. Their common-exterior equality therefore gives U1,*(b2 omega)=0 for all omega3 not equal to c. In the ambient trace sense this is zero on the entire sphere: the omitted circle has surface measure zero. No value of U2,* inside its solid has been assigned.

Choose the open spherical cap Omega={omega in S2:omega3>c}. Consider the actual-fluid sector

    W={r omega:b<r<b2, omega in Omega}.

It is a bounded Lipschitz domain, with transverse spherical/conical edges. U1,* restricted to W lies in H1(W). Its trace vanishes on r=b by the old ball, on r=b2 by the preceding comparison, and on omega3=c by the retained screen trace, since b2<R. These faces cover its boundary up to edges of surface measure zero. The Lipschitz trace characterization therefore gives U1,*|W in H1_0(W). No edge source or extra boundary condition is removed by this statement.

## Complete cap spectrum and elimination of high angular orders

Use the Dirichlet Laplace-Beltrami form integral_Omega grad_S phi.grad_S conjugate(psi) on H1_0(Omega), with its actual sphere metric and area. The form plus the L2 inner product is coercive. The compact embedding H1_0(Omega) into L2(Omega) gives a compact positive self-adjoint resolvent. The spectral theorem yields a complete real L2-orthonormal eigenbasis phi_n, with multiplicities retained and eigenvalues lambda_n>=0 tending to infinity. This is the complete two-dimensional angular cap space, not a selection of axisymmetric or finitely many physical modes. Interior elliptic regularity gives smooth eigenfunctions in the cap. Only finitely many lambda_n are at most b2^2.

Define for almost every r in (b,b2)

    a_n(r)=integral_Omega U1,*(r omega) phi_n(omega) dOmega.

Because b>0, radial product coordinates preserve the relevant H1 norms. Fubini and the zero radial traces give a_n in H1_0((b,b2)). Testing the actual weak Helmholtz equation with psi(r)phi_n(omega), and using the complete angular weak eigenvalue equation, gives

    (r^2 a_n')'+(r^2-lambda_n)a_n=0

weakly, hence classically in the interval. Testing by conjugate(a_n) and its zero endpoint values gives

    integral_b^b2 [r^2 |a_n'|^2+(lambda_n-r^2)|a_n|^2]dr=0.

If lambda_n>b2^2, both terms are nonnegative and the second is strictly positive unless a_n=0. Thus every such coefficient is identically zero. This removes ALL high angular orders as a consequence of two complete physical zero walls and the cone wall, not by truncating a scattering solve. Multiplicities and possible low resonances remain.

Let I={n:lambda_n<=b2^2}; it is finite, possibly empty. Completeness yields U1,*=sum_(n in I) a_n(r)phi_n(omega) in L2(W). If I is empty the field is already zero on an open fluid set, which contradicts its plane at infinity by unique continuation. Otherwise continue each of these finitely many radial ODE solutions from an interior radius to all r>b. This is ordinary ODE continuation away from r=0; it neither uses a field value in solid nor chooses a new incident coefficient.

The resulting finite sum V is a weak Helmholtz solution on the connected open cone C={r omega:r>b,omega in Omega}. It is smooth and analytic there by interior regularity for the constant-coefficient Helmholtz equation. This entire cone is G1 fluid, because its angular directions avoid the screen. U1,* is another actual Helmholtz solution there and equals V on W. Analytic unique continuation therefore gives U1,*=V throughout C, past the finite outer rim as well. We do not extend through the cone boundary or through either material.

## The finite surviving sum cannot carry the original plane

For n in I put q_n=r a_n. Its radial equation is

    q_n''+(1-lambda_n/r^2)q_n=0.

For any fixed r0>b the nonnegative energy E_n=|q_n'|^2+|q_n|^2 satisfies

    E_n'=2 lambda_n/r^2 Re(q_n conjugate(q_n')),
    |E_n'|<=lambda_n/r^2 E_n.

Gronwall on [r0,r] gives E_n(r)<=E_n(r0) exp(lambda_n/r0). Hence every a_n=O(1/r), without selecting incoming or outgoing radial phase and without assuming that the TOTAL field is outgoing. On any fixed ray omega in Omega the finite sum V(r omega) is O(1/r).

But the actual exterior continuation has U1,*(r omega)=exp(i r omega3)+O(1/r), with coefficient one. The first term has absolute value one. This contradicts U1,*=V. Therefore the two complete limiting far fields are different.

Their L2 distance is some q>0. The proved full-response convergence gives, for sufficiently small positive delta, normalized finite-width distance at least q/2. Restoring the original data gives physical distance at least q/(2k). All excluded physical pairs have finite positive dimensions, smooth whole walls and the positive per-delta gap already proved.

## Exact ancestry and limits

The staged C101 STATEMENT and entire 34497-byte PROOF were read. C101 is a local exclusion near the particular two-sphere auxiliary seed, with inner graph constrained to one fixed finite harmonic space, unrestricted nearby outer graph, small t and bounded source coordinates. Its proof uses complete analytic outer elimination, finite jets and the first unavoidable plane phase tail. None of those hypotheses covers these Gaussian geometries or the fixed original-plane endpoint. Conversely no C101 theorem is used here. The present finite angular support is FORCED on an actual cone-fluid sector by the complete second zero wall and full cap spectrum; it is not imposed on a wall or assumed as a finite outgoing multipole expansion. The similarity of a finite-versus-plane contradiction is method ancestry only, not inherited scope or novelty evidence.

This is a candidate-specific physical exclusion, not CB/SC uniqueness, P1, P2 or H1. It leaves other finite widths, nonconical limiting shapes and arbitrary parameter retuning unresolved. It gives no numerical threshold or uniform control as h tends to zero, H-h tends to zero, or parameters vary. It is additional current author work and must receive its own exact independent coverage before adoption; no packet01 report or later service return is inherited.
