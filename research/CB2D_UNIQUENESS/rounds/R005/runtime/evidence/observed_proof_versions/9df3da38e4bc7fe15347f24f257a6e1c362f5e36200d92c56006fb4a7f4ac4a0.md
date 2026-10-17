# R005 A006: all original interior Hankel moments and the mixed-point interchange failure

Status: AUTHOR_RESEARCH / exact method screen. This is the promised different full-source constraint test after the product-jump calculation. It retains every signed mode, the original plane coefficient one, both phases and all resonances. It proves no new mixed exclusion.

## 1. Exact all-mode constraints for an arbitrary smooth original source

Choose one actual point o in D, identify it with a complex number, and put rho=dist(o,Gamma)>0. Write a-o=R_a exp(i beta_a), and d=(cos alpha,sin alpha). Angles appear only through integer exponentials, so no star-shapedness or single-valued polar parametrization of Gamma is assumed. For every signed integer m define

Q_m^+=integral_Gamma H_m^(1)(k R_a) exp(-i m beta_a) q(a)ds,
Q_m^-=integral_Gamma H_m^(2)(k R_a) exp(-i m beta_a) conjugate(q(a))ds.

The original interior identity gives EXACTLY

Q_m^+=-4i p(o) i^m exp(-i m alpha),
Q_m^-=+4i p(o)^(-1) (-i)^m exp(-i m alpha), m in Z.       (1)

In particular every right side is nonzero and has modulus four. These are not data from auxiliary illuminations: they are the Fourier coefficients of the one original plane, tested inside one genuine interior disk.

Here is a direct derivation of the needed kernel expansion. For a fixed physical source at radius R_a, take the angular Fourier series of the fundamental solution in a physical field point x-o=r exp(i theta). Each m coefficient solves the radial Bessel equation, is regular at r=0, and is outgoing for r>R_a. Its derivative jump at r=R_a is -1/(2pi R_a), since the fundamental solution solves (Delta+k^2)Phi=-delta. The Bessel Wronskian k[J_m(kR_a)(H_m^(1))'(kR_a)-J_m'(kR_a)H_m^(1)(kR_a)]=2i/(pi R_a) fixes the coefficient as i/4. Therefore, for r<R_a,

Phi_k(x,a)=(i/4) sum_(m in Z) J_m(kr)H_m^(1)(kR_a) exp(i m(theta-beta_a)). (2)

The Wronskian follows from the Bessel ODE and the normalized small-argument J,Y series; no exterior boundary assumption is hidden here. Conjugation gives the incoming counterpart with coefficient -i/4 and H^(2). For r<=r1<rho the series is absolutely uniformly convergent in a: the defining integer-order series give |J_m(kr)H_m^(1)(kR_a)|<=C(r1/rho)^|m|/(1+|m|), and the same for H^(2). One may consequently integrate against the fixed smooth q and compare with the Jacobi-Anger expansion of the original plane. This proves (1), including all signed orders.

For specificity, the stated bound does not require an unproved high-order asymptotic theorem. The J_m power series is bounded by (kr/2)^m exp(k^2 r^2/4)/m! for m>=0. In the finite negative-power part of Y_m, factor out (m-1)!(2/(kR_a))^m; the remaining finite sum is bounded uniformly on the compact range rho<=R_a<=R_max by exp(k^2 R_max^2/4). The logarithmic J_m term and the remaining harmonic-number series satisfy a smaller bound of the same form after increasing C. Negative orders use J_-m=(-1)^m J_m and H_-m=(-1)^m H_m. This pays the uniform convergence used inside the disk.

## 2. What these moments determine and what they do not add

For a fixed Gamma the whole sequence (1) determines the actual q uniquely among smooth densities satisfying it. Indeed a difference density r with every Q_m^+[r]=0 has Sr=0 on the interior disk by (2), hence on connected D by Helmholtz unique continuation. Continuity gives zero boundary trace; the outgoing exterior homogeneous Dirichlet solution is zero. The normal derivative jump of the single layer then gives r=0. This includes resonant wavenumbers: no inverse of a resonant single-layer boundary operator has been assumed.

Conversely the same expansion and unique continuation show that (1)'s outgoing half implies Sq=p throughout D. Thus these all-mode constraints are a faithful representation of the ORIGINAL interior identity, not an extra third independent source equation. Their possible use would have to be a new quantitative consequence for the actual mixed continuation, rather than simply counting infinitely many equations.

For a circular source R_a=R, the factors H_m^(1)(kR) leave the integral and (1) diagonalizes the source Fourier coefficients. For a general smooth Jordan source, R_a varies with a. Removing H_m from its integral, replacing it by a representative radius, or imposing separate Fourier mode equations on q would silently replace the geometry by a circle.

## 3. Entire reconstruction AFTER the source integrals

Set Z=z-o and W=w-conjugate(o). Define the entire cylindrical solutions

B_m(Z,W)=sum_(j>=0) (-1)^j (k/2)^(2j+m) Z^(j+m)W^j/[j!(j+m)!], m>=0,
B_-m(Z,W)=(-1)^m sum_(j>=0) (-1)^j (k/2)^(2j+m) Z^jW^(j+m)/[j!(j+m)!], m>0.

On the physical slice B_m=J_m(kr)exp(i m theta). Since the already INTEGRATED Q_m^+ in (1) have bounded modulus, the series

p(z,w)=(i/4) sum_(m in Z) Q_m^+ B_m(Z,W)             (3)

converges absolutely on every compact subset of C2 and equals the prescribed entire plane. The incoming companion has -i/4 and Q_m^-. This is legitimate entire continuation of the integrated moment series. It does not say that the sum in (2), with the source point a kept inside it, converges at an arbitrary mixed point.

## 4. At every genuine mixed point, the source-level interior series fails on a source arc

Take a z-source mixed point b in Gamma, w in G*. Then |W|>rho: the open disk of radius rho about conjugate(o) is contained in D*, and a strict exterior point cannot lie on or inside that disk. By continuity of R_a and its attained minimum rho, there is a source arc on which

R_a<=r2<|W|.

The actual q cannot vanish identically on that arc. If it did, U and its normal derivative would both vanish there. Extend U by zero across a smaller smooth boundary arc: both the value and normal-derivative interface terms vanish, so this extension solves the same constant-coefficient Helmholtz equation distributionally in a full small ball. Interior elliptic regularity and analytic unique continuation make it zero in that ball and then in connected G, contradicting its nonzero original incident plane. This argument does not assume that the wall is analytic. By continuity, a smaller positive-length subarc has |q|>=epsilon>0 and the same strict radial inequality.

For fixed finite Z,W and m tending to positive infinity, the explicit series give, uniformly for a on this subarc,

B_-m(Z,W)=(-1)^m (kW/2)^m/m! [1+O(1/m)],
H_-m^(1)(kR_a)=(-1)^m[-i (m-1)! (2/(kR_a))^m/pi][1+O(1/m)]. (4)

The first estimate follows by bounding the j>=1 terms relative to j=0 by exp(k^2|ZW|/[4(m+1)])-1. For the second, the j=1 term of the finite Y_m series is O(1/m) relative to its leading term; the rest is uniformly O(1/m^2) after splitting j<=m/2 from its factorially small remainder. The J/log/infinite-series pieces are factorially smaller on the fixed compact radius interval. Thus (4) follows from the same defining series, with no nonresonance hypothesis.

Consequently the absolute value of the source-level summand of (2), continued formally using B_-m, is at least

c |q(a)| (|W|/R_a)^m/m

for all sufficiently large m on that subarc. It does not tend to zero. Its absolute source integral is at least c'(|W|/r2)^m/m and tends to infinity. Therefore the interior addition series cannot be summed sourcewise there, and the source-integrated absolute series cannot be interchanged with the source integral at this actual mixed point. The w-source mixed case follows by exchanging the coordinates and using positive m.

This is a failure of a specific proposed interchange, not a failure of (3): the exact full-source moments contain cancellations before the entire sum is taken. The distinction is precisely what one loses by replacing the original complete kernel at a mixed point with an illegally continued inside-addition series. Its missing correction is consistent with N2b's mixed source integral and arc jumps, rather than an additional zero equation.

## 5. Result of the all-mode attack

The full original interior moments are retained and explicitly known at every signed order. They faithfully encode Sq=p and determine q for each fixed geometry, including resonance. They do not diagonalize a noncircular wall. At every actual mixed endpoint, a source-level collapse of their entire reconstruction fails on a positive-length original source arc; there is no legal sum/integral swap that deletes the mixed correction.

A successful use of (1) would require a genuinely new estimate for these highly canceling moments coupled to the actual finite correspondence, with the changing source radius and all signed orders retained. No such estimate has been obtained. This direct screen therefore adds no proof of M and does not promote the fixed-source representation as a new uniqueness theorem.

Dependencies are the complete original layer/interior identities, elementary radial separation and the normalized J,Y defining series. The all-mode equations have been derived here; no external search result is imported. The fixed-density uniqueness argument reuses A001's actual interior/exterior jump argument. Reproduce the coefficient i/4 from the radial jump, compare the one original plane's Fourier coefficients, and then distinguish (3) from the divergent source-level terms in (4).

First open arrow: an independent complete-source estimate excludes every maximal continuation alternative of a positive actual-mu mixed collar on the SAME S.

Terminal verdict: CHECKPOINT.
