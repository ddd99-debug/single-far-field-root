# C081 selected complete scoped bridge theorem

This selected theorem has parts A-C on TWO research mechanisms: actual full-data correction with necessary geometry cost (A-B), and a general same-data necessary condition (C). It is NOT the original full-class uniqueness theorem or an exact counterpair. Throughout the original k>0,d and coefficient-one plane are fixed first; only scattered/derivative fields are outgoing.

## A. Complete actual current-field correction

# An actual current-field correction at the exact second Bernstein endpoint

Fix the original k>0 and d in S2, the coefficient-one incident wave exp(ikx·d), and the outgoing normalization u^s=e^(ik|x|)f(hatx)/|x|+O(|x|^-2). Choose an orientation-preserving orthogonal R with Re3=d. Define the following objects first in y=kR^T x coordinates, where the incident field remains exactly exp(iy3). Physical obstacles are k^-1R times the normalized ones, and physical far fields are k^-1f(R^T hatx).

Let c±=±2e3 and B_j(mu)=binom(8,j)((1+mu)/2)^j((1−mu)/2)^(8−j), j=0,...,8. All following decimal strings denote the exact written rationals. Set

beta+=[−0.03787222063511271,0.8769244502230195,−0.2,−0.2,−0.2,−0.2,−0.2,−0.2,−0.2],

beta−=[−0.2,0.6123484839476737,−0.2,−0.2,−0.2,−0.2,−0.2,1.6397690588037537,1.8],

eta+=[−6159317/125000000,202073909/500000000,0,0,0,0,0,0,0],

eta−=[0,−6777881/1000000000,0,0,0,0,0,−356188033/500000000,0].

For 0≤t≤1 let D±(t) be the radial solids about c± with whole boundaries

y=c±+[6+sum_j(beta±,j+t eta±,j)B_j(omega3)]omega, omega in S2.

Let U±(t)=exp(iy3)+u±s(t) be the COMPLETE actual sound-soft outgoing solutions on their own exteriors, f±(t) their full complex far fields, Delta(t)=f+(t)−f−(t), and J(t)=||Delta(t)||²_L2(S2). The two direct problems are independent; all own-wall feedback is retained. No field is evaluated on an opposite wall lying inside a solid.

1. The complete real current shape derivative exists. For arbitrary smooth real normal velocities h± at t=0, its outgoing Eulerian fields have whole-wall data −h±partial_nu U±(0). For radial velocities eta, the normal velocities are eta(omega·nu), so the exact current source is −eta partial_r U±(0). The full real adjoint, with respect to surface measure and real pairing, has components ∓Re[q±q_Z±,psi]/(4pi), where q±=partial_nu U±(0) and Z±,psi is the current total response for the mathematical Herglotz test incidence integral conjugate(psi(theta))exp(−iy·theta)dtheta. This is an adjoint identity only; the original measured incidence is unchanged.

2. At this exact CURRENT beta geometry, let Aeta=Delta'(0) for the specified real radial eta. Then the full physical quantities in normalized coordinates satisfy

15.15<||Delta(0)||<15.16,

1.71<||Aeta||<1.72,

−6<J'(0)<−5.7,

15.05<||Delta(0)+Aeta||<15.07,

14.96<||Delta(1)||<14.97,

.15<||Delta(1)−Delta(0)−Aeta||<.17.

In particular ||Delta(1)||<(989/1000)||Delta(0)||, and this actual nonlinear endpoint has smaller norm than the current linear prediction.

3. Every coefficient beta±,j+t eta±,j lies in[−1/5,9/5] throughout0≤t≤1. Both obstacles are bounded one-sided real-analytic radial solids with connected exteriors, their common exterior is connected, they contain the closed B_(7/2) in their interiors, their union contains closed B5, and both closures lie inside B10. The fixed exclusive balls P±=closed B_(1/4)(±(15/2)e3) stay in their own interiors with clearance≥1/20 and outside the opposite closure with clearance≥29/20. Both boundaries have reach>3/20. Thus the pair remains distinct throughout the whole step. The additional maximum-material-speed integral is at most356188033/500000000=.712376066.

For completeness define the earlier coefficient vertex

beta1+=[0.1010388239708876,0.24435517818900607,0.02077310557637992,−0.2,−0.2,−0.2,−0.2,−0.2,−0.2],

beta1−=[−0.2,0.6602796505357917,−0.2,−0.2,−0.2,−0.2,−0.2,−0.2,1.8].

At the same centers and with the same radial Bernstein parametrization, the three coefficient line segments0→beta1→beta→beta+eta all preserve the stated geometry. Their cumulative maximum-material-speed integral is at most2256188033/500000000=4.512376066. This follows by adding the respective coefficient maximum-increment bounds9/5,2 and356188033/500000000; no separate family or unrelated path is concatenated.

All far-field norm and remainder bounds return to the original fixed k,d by dividing by k; the J' bound divides by k², and clearances, reach and material cost divide by k. Only scattered fields and derivative fields are outgoing. The numerical inequalities are supported by outward rational whole-wall Taylor/Cauchy bounds, exact all-angle integrals and full exterior PDE error estimates, not finite-mode equality or sampled residuals.

This is a standalone finite current-field correction. It asserts neither full-real surjectivity nor sufficient accumulated contraction to an exact same-data endpoint. It is not original-class uniqueness or an exact counterpair. The original alternative remains unresolved.


## B. Whole-spectrum radial-width obstruction and required physical departure

In A, superscripts/labels beta2 denote the SECOND ENDPOINT, never a squared radius. Let rho_plus,rho_minus be the origin-radial functions of its physical obstacles, and Omega_plus=D_plus minus closure(D_minus). This is nonempty. With
B=7627861917771/3435973836800<9/4,
its positive directed width is at most B/k, and its COMPLETE Dirichlet spectrum satisfies
lambda_1(Omega_plus)>=k^2*pi^2/B^2>16*pi^2*k^2/81>k^2.
Thus its whole real Dirichlet eigenspace at k^2 and the image of that eigenspace under any outer normal trace are zero. This covers all components and angular modes, not just a retained spectral subspace.

More generally, suppose two original-admissible obstacles are positive radial bodies about a common origin and have equal full complex far fields for the original unit plane. If the directed difference D1 minus closure(D2) is nonempty, then
sup_omega(rho1-rho2)_+ > pi/k.
The critical equality case is included in the exclusion; this is not a claim excluding every auxiliary Helmholtz eigenfield at equality.

Consequently any such same-data radial endpoint from the current beta2 pair retaining its nonempty positive defect requires
||rho_tilde_plus-rho_plus||_infinity+||rho_tilde_minus-rho_minus||_infinity > (pi-B)/k.
The integrated SUM of the two radial L-infinity speeds has the same necessary lower bound along any absolutely continuous radial path. This is not a lower bound for each wall separately.

If additionally every whole wall along a C1-in-time smooth radial path has |X|<=R and X dot nu>=delta>0, then its integrated SUM of actual normal-speed suprema is >(delta/R)(pi-B)/k, using consistently normalized or physical lengths. For paths remaining in A's entire normalized coefficient box, one may take R=49/5 and delta=151/300; thus the physical summed normal-speed cost is >[151/2940](pi-B)/k. This SUM metric is distinct from A's maximum-material-speed metric. No statement asserts an endpoint exists beyond these necessary bounds.

## C. Arbitrary-pair rough-defect and bounded global nonzero-component restriction

# B4 exact selected standalone statement

Fix k>0 and d in S^2. Let D_1,D_2 be distinct bounded open one-sided C-infinity obstacles in R^3, each with connected exterior G_j=R^3 minus closure(D_j). Let U_j=p_d+s_j be their actual sound-soft total fields, with only their scattered parts outgoing for the SAME coefficient-one plane p_d(x)=exp(ik x dot d). Assume their full complex far fields agree. Let G_infinity be the unbounded component of G_1 intersect G_2.

After interchanging indices if necessary, the open set

    Omega = G_2 minus closure(G_infinity)

is nonempty and bounded. Its boundary need not be smooth or Lipschitz. The field U_2 has zero continuous trace on its whole boundary. Every connected component V of

    {x in Omega : U_2(x) != 0}

is a bounded connected component of the GLOBAL nonzero set {x in G_2:U_2(x)!=0}, and has all the following properties:

1. U_2 restricted to V belongs to H_0^1(V) and is a Dirichlet eigenfunction at k^2. Its real and imaginary parts are linearly independent over R, so the real Dirichlet eigenspace at k^2 has dimension at least two.
2. For J=Im(conj(U_2) grad U_2), integral_V J dx=0. The scalar J dot d takes both signs in V.
3. There is a closed piecewise smooth loop gamma in V for which (2pi)^-1 integral_gamma Im(dU_2/U_2) is a nonzero integer. No smoothness, regular-vortex, finite-perimeter or finite-component hypothesis on the zero set is needed.
4. There exists x in V with |s_2(x)|>1.

There are finitely many such V. More precisely, if a cube Q of side L contains closure(Omega) in its interior and N is their number, then

    2N <= #{n in {1,2,...}^3 : pi^2(n_1^2+n_2^2+n_3^2)/L^2 <= k^2}.

The same assertions about any bounded global nonzero component hold for any one original physical total field, without assuming a second obstacle exists. The pair hypothesis guarantees at least one such component for one member of the pair.


## Scope boundary
No contact, nesting, common-component or path reduction is asserted for arbitrary original pairs. Part B has its explicit additional common-origin radial hypothesis; part C has none of those geometric restrictions. A finite contraction and these necessary conditions do not resolve the original alternative. All later focus-departure computations, other first-round tasks, and reviewer conclusions are outside this selected theorem unless explicitly reproduced here.
