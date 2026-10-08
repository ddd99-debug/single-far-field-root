# C006 — hostile reconstruction of M002's envelope test

AUTHOR_RESEARCH. Same antipodal radial-graph class, same fixed original p. This supplies an exact conditional COMPLETE outgoing tail estimate and identifies the remaining physical constant. It is not an unconditional finite-N obstruction, a new accepted theorem, or a general far-field-to-near-field bound.

## 1. Actual domains at the maximal point

Let h be a real smooth physical radial height about radius r0, a=||h||_infty>0 and a<r0. Exchange the labels if needed so h(omega*)=a. Then D_outer=D_(+h) has its wall at X=(r0+a)omega*, D_inner=D_(-h) its wall at (r0-a)omega*. Both ENTIRE materials lie in the closed ball of radius R=r0+a.

The radial segment (r0-a,r0+a)omega* belongs to the true exterior of D_inner. X is also a true-fluid point for D_inner, while it is a wall point for D_outer. For r>R the ray and the full spherical shells are in BOTH own exteriors, joined to infinity. Thus w=U_inner-U_outer=s_inner-s_outer is outgoing and solves Helmholtz on r>R. Boundary limits at r=R are legitimate because the individual fields are smooth up to their own smooth walls from their own sides. No common-field assertion in solid or hidden fluid is used.

## 2. The exact source condition that would give a lower bound

Suppose a fixed unit complex eta and kappa>0 satisfy

 Re(eta partial_r U_inner(r omega*))>=kappa,
                      r0-a<=r<=r0+a.                       (1)

Using its OWN lower zero wall and the other field's zero at X gives Re(eta w(X))>=2kappa*a. Suppose additionally |partial_r w(r omega*)|<=G on R<=r<=R+tau0. If 0<tau<=min(tau0,kappa*a/G), then

 |w((R+tau)omega*)|>=kappa*a.                              (2)

The case G=0 allows any tau<=tau0. Neither (1), G nor tau0 follows from topology or a small height in C0. They require actual fixed-source forward estimates throughout the relevant moving-boundary tube.

## 3. Exact complete high-mode transfer

Let b(omega)=w(R omega) and M>=||b||_L2(S2), with ANGULAR measure. If instead a physical-surface norm is supplied, divide it by R. Assume Pi_N(F_inner-F_outer)=0 exactly in all degrees and azimuthal orders through N. The exact outgoing spherical expansion then reads

 w(r omega)=sum_(l>N,m) b_lm h_l(kr)/h_l(kR) Y_lm(omega), r>R.

There is no missing incoming term because the equal original plane has canceled. The nonzero multiplier from b_lm to FF4 is (4pi/k)(-i)^(l+1)/h_l(kR); hence zero far-field coefficients really imply zero low trace coefficients.

Put q=R/(R+tau)<1 and y=k(R+tau). The elementary finite Hankel polynomial and its squared-modulus identity give for every l>=0 and 0<x<y

 |h_l(y)|<=e^y (2l-1)!! y^(-l-1),
 |h_l(x)|>=(2l-1)!! x^(-l-1),
 |h_l(y)/h_l(x)|<=e^y (x/y)^(l+1).                         (3)

Here (-1)!!=1. For the upper bound, reverse the finite polynomial's powers and compare each coefficient to its leading term; the relative jth coefficient is at most y^j/j!, then sum. For the lower bound use the EXACT positive identity

 |h_l(x)|^2=x^-2 sum_(s=0)^l [(l+s)!/(l-s)!] * [(2s)!/(s!)^2] * (2x)^(-2s).

Its s=l term is [(2l-1)!!]^2 x^(-2l-2). The identity follows by multiplying the finite polynomial and conjugate; it can equally be established by the three-term recurrence and the l=0,1 cases. These are elementary spherical-Hankel identities, also stated and used in the fully read C088 R6 section3. No large-l threshold or finite spectrum is being assumed.

Cauchy-Schwarz and sum_m |Y_lm(omega)|^2=(2l+1)/(4pi) now give the COMPLETE pointwise bound

 |w((R+tau)omega)|
 <= [e^y M/sqrt(4pi)] q^(N+2)
       *sqrt[(2N+3)/(1-q^2)+2q^2/(1-q^2)^2].              (4)

Indeed sum_(l=N+1)^infinity (2l+1)q^(2l+2)
 =q^(2N+4)[(2N+3)/(1-q^2)+2q^2/(1-q^2)^2]. The geometric series includes every omitted angular mode. No truncation of the physical forward problem or guess for the tail is present.

Combining (2),(4) supplies an explicit necessary inequality on a finite-output zero:

 kappa*a <= [e^y M/sqrt(4pi)] q^(N+2)
               *sqrt[(2N+3)/(1-q^2)+2q^2/(1-q^2)^2].      (5)

If a>=a_*>0, R<=R_*, and kappa,G,M,tau0 are UNIFORMLY paid for the SAME family, choose a fixed positive tau<=min(tau0,kappa*a_*/G); then q<=R_*/(R_*+tau)<1. The right side tends to zero with N, so this rules out actual protected zeroes at sufficiently high N. This is stronger in scope than a topological obstruction to a chosen parameterization, but remains CONDITIONAL on those actual source/forward constants.

## 4. A prohibited shortcut

There is NO bounded map from bare full L2 far-field norm to a point at a fixed finite radius over all outgoing Helmholtz fields. A single normalized degree-l outgoing harmonic carries a factor h_l(kr), whose factorial growth at fixed r defeats such a bound. In (4) the indispensable additional datum is the independent trace bound M on the enclosing sphere. It cannot be replaced by ||F||_L2 without a proved physical source/geometry estimate. Small low coefficients alone pay neither M nor (1).

## 5. Exact nearest prior and mandatory correction

FULL read: C108/T013 lead/NEAR_COMMON_WALL_SCREEN_001.md; authors/P2/REMOTE_NODE_FOLLOWTHROUGH_004.md WITH REMOTE_NODE_ADDENDUM_005.md; P_MECHANISM_DERIVATION.md; authors/P1/GEOMETRY_AND_FINITE_CORRECTION_004.md.

Those proofs already use a constant phase with positive real transverse derivative, integrate it between two actual walls, and explicitly prove access from the common unbounded exterior. Their complete physical forward-to-C1 upgrade uses a fixed true-fluid collar, a C2-small ambient diffeomorphism, the SAME full outgoing forcing, zero trace on the pulled-back fixed wall, and a local W2,4 estimate. The mandatory 005 correction requires the reference wall to be EXACTLY old on the fixed patch before the controlled diffeomorphism. Confinement of perturbations to a thin collar does not imply this or a uniform C2 bound.

For J037's complete small radial graphs there are no shrinking attachment roots; an explicit smooth ambient extension equal to the identity near a fixed outer sphere can provide the analogous fixed reference wall. But one must actually bound that extension in regular S2 charts, prove the pulled full inverse bound and local C1 recovery, and transfer it to the moving radial segment. C108's anchor-dependent constants are not transferable numerical values. Polar-coordinate formulas alone cannot certify uniform regularity at the two poles; h must be controlled intrinsically on S2 or in smooth overlapping charts.

The C096 T statement, also fully read, requires nested materials with an EXISTING relatively open common wall patch. That does not describe a general antipodal pair or supply (1). C096 is not a premise here; neither is C033 needed for the direct positive-amplitude contradiction (2).

Classification at this stage: the phase integral is an OLD_METHOD_APPLICATION. The complete spherical tail estimate (4) is standard explicit outgoing analysis. Their combination may give useful quantitative finite-output scope only after the actual constants are paid; no claim of a new carrying mechanism, firstness or inherited review is supported by the read priors.

## First unsupported implication

For the proposed globally protected small-sphere antipodal class, the FIRST unpaid implication is the transfer from the exact sphere's source phase margin to a UNIFORM lower bound (1) throughout every actual between-wall radial tube, with a proved deformation radius. Gradient/trace constants are also required but come later in this chain. The exact tail factor alone does not close it.
