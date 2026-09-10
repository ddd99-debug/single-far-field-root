# New author definitions and exact dependency clarification

This is new author material prepared for a possible later fresh M98 review.
It is not a verifier verdict or a claim that any new lemma has been accepted.
The original source documents are preserved unchanged in sources/. These
definitions make their standard conventions explicit; the scope clarification
below limits acceptance to the stated abstract or conditional assertions.

## 1. Gamma, powers, and Bessel conventions

For Re w>0 define Gamma(w)=integral_0^infinity t^(w-1) exp(-t) dt,
where t^(w-1)=exp((w-1) log t) uses the real logarithm for t>0.
Gamma denotes its unique meromorphic continuation to C. The standard
Gamma facts used by the candidate, stated explicitly, are:

1. Gamma(w+1)=w Gamma(w), wherever finite and then as a meromorphic identity.
2. Gamma has no zeros and simple poles at 0,-1,-2,...; its reciprocal is
   entire with zeros precisely at those nonpositive integers.
3. Gamma(w)Gamma(1-w)=pi/sin(pi w), first for noninteger w where the factors
   are finite, and equivalently as a meromorphic identity.
4. For Re w>0,
   Gamma(w)=lim_(M->infinity) M! M^w/[w(w+1)...(w+M)], with real log M.

The local proof derives its modulus product from item 4, rather than assuming
a complex-sector Stirling expansion. Euler's integral, these exact identities
and reciprocal-Gamma analyticity are standard special-function dependencies;
their precise versions above must be checked in the later fresh review.
The source author records DLMF 5.2, 5.5 and 5.8 in the complete SOURCES.md.
This preparer read that source record; no new DLMF retrieval was performed.

For fixed r>0 put x=r/2 and z=x^2. In every occurrence, x^nu=exp(nu log x)
and z^nu=exp(nu log z), using real logarithms. Define

    J_nu(r)=x^nu sum_(k>=0) (-z)^k/[k! Gamma(nu+k+1)].

For noninteger nu define

    Y_nu(r)=[cos(pi nu)J_nu(r)-J_(-nu)(r)]/sin(pi nu),
    H_nu^(1)(r)=J_nu(r)+iY_nu(r),

and use the removable limits at integer nu. The candidate proves this
removability from the J series. All order-sector claims are for fixed
positive arguments, uniformly on [A,B] with 0<A<=B<infinity. No branch in
the argument plane and no large-argument asymptotic is being invoked.
The corresponding spherical functions are

    j_lambda(r)=sqrt(pi/(2r)) J_(lambda+1/2)(r),
    y_lambda(r)=sqrt(pi/(2r)) Y_(lambda+1/2)(r),
    h_lambda^(1)(r)=sqrt(pi/(2r)) H_(lambda+1/2)^(1)(r),

where the square root is positive for r>0. Cylindrical and spherical
orders must not be identified without this half-unit shift.

For an integer k>=0, (nu+1)_k=product_(j=1)^k(nu+j), and a falling
denominator is product_(j=1)^k(nu-j); empty products are one and 0!=1.
The V2 finite sum P_q is an inverse-falling-factorial rational truncation.
It is not an asserted inverse-power Gevrey expansion. The integer q is
fixed during each maximum-modulus argument and only then quantified over
the allowed values at the evaluation point.

## 2. Sequence, angular, and growth conventions

All sequence norms use the ordinary complex modulus. On one parity,
sup_(k>=l,same parity)|z_k| is a supremum and need not be attained.
The Banach space ell-infinity has norm sup_l |z_l|. A tail recurrence uses
the displayed neighboring indices with step two. In the head-influence
application, p_j,t_j are fixed complex sequences satisfying exactly (PT):

    |p_j|<=4j eps_j,
    |t_j|<=4(j+6) eps_(j+2),  j>=128,
    eps_j=2*8^(2j+1)/[(2j-1)!!(2j+1)!!].

For n>=1, (2n-1)!!=product_(j=1)^n(2j-1) and
(2n+1)!!=product_(j=0)^n(2j+1). The convention (-1)!!=1 is harmless,
although (PT) is used only for j>=128. Every (PT) assumption is part of
the proposed theorem's quantified hypotheses, not an imported fact about
the actual M02 coefficients. Both comparison sequences must be bounded
and solve the same fixed operator with exactly the same tail forcing.

P_l(w) is the Legendre polynomial normalized by P_0=1, P_1=w and

    (l+1)P_(l+1)(w)=(2l+1)wP_l(w)-lP_(l-1)(w), l>=1.

P_l^(s) means its s-th ordinary complex derivative, with fixed integer s>=0.
It is not an associated Legendre function. In H3 the multiplier constants
C,D,q are fixed independently of l. For upper-tail kernels the constants
in |K_(n,j)|<=C D^j(j+1)^q are independent of both n and j>=n.

For an entire f set M_f(R)=max_(|w|=R)|f(w)|. The head-influence paper
uses rho_*(f)=limsup log(log(max(e,M_f(R))))/log R, which assigns value
zero to constants, polynomials and the zero function. The product lemma
uses tau(f)=limsup log(max(1,M_f(R)))/R and assigns tau(0)=0. These are
different growth quantities. An order-zero conclusion alone does not
establish that a transform is nonzero, nor establish a positive type.

## 3. Basic analytic results used by these source proofs

The elementary analytic dependencies include local uniform convergence
and termwise differentiation of holomorphic series; the removable-singularity
theorem; Cauchy's estimate |f^(s)(w)|<=s! M for a holomorphic function
bounded by M on the circle of radius one about w; and the maximum-modulus
principle on a disk for functions holomorphic near its closure.

A nonzero holomorphic function has isolated zeros, hence only finitely many
zeros, counted with multiplicity, in any compact disk contained in its
domain. For a positive harmonic function u on a neighborhood of the closed
disk |z|<=L, the Poisson formula implies

    u(z)<=(L+|z|)/(L-|z|) u(0),  |z|<L.

The product proof uses this finite-disk inequality after removing every
zero in the disk by an explicitly defined finite Blaschke product. No
Hadamard factorization or infinite canonical product theorem is a dependency
of that proof. The head proof proves its contraction by an actual Neumann
series in ell-infinity. The factorial and exponential-tail estimates are
derived in the supplied proofs, not imported from numerical reports.

## 4. Conditional radial specialization and actual residual boundary

The acceptance target for head H3 is the complete abstract linear-transform
theorem with its explicit at-most-exponential multiplier or kernel bounds.
Its references to fixed-radius Hankel transport are conditional applications:
for a proposed transport/derivative multiplier m_l, one must separately have

    |m_l|<=C D^l(l+1)^q

with fixed finite constants. For a transport uniformly on a compact annulus,
the constants must be uniform in that annulus. The source's prose mentions
supplied Hankel upper/lower bounds, but this preparation does not import an
unattached old proof or accept an unconditional instance of those bounds.
If a later combined candidate seeks that instance, it must append the exact
complete bound and its proof, or explicitly retain the multiplier estimate
as a hypothesis. This does not alter the source file's original bytes.

For the actual comparison x-x0, eta_l=F_l-(A x0)_l denotes the exact residual
in the head proof's equation (6.2). Whether eta_l vanishes identically on a
sufficiently high tail is UNESTABLISHED in this package. Its displayed
all-tail form proves neither vanishing nor nonvanishing. A factorial-cubed
upper bound is not an identity eta=0. Conversely an upstream claim of a
nonzero order-1/3 transform is not imported as an accepted premise here.

The product-type theorem assumes a nonzero entire G with a global
log(max(1,M_G(R)))<=C(1+R^p), 0<p<1, and an entire F of finite type.
It preserves the type of that single product. Applying it to a head
transform still requires nonvanishing of that transform and the hypotheses
on the other factor. Neither the head theorem nor the product theorem
controls cancellation in a sum of products or between two radial images.


## 5. Finite local parametrix definitions and conditional interface

In the added source proof l is an integer center, N>=1 is an integer path
depth, each step sigma_h is -1 or+1, and j_h=l+2 sum_(i<=h) sigma_i.
A depth-t weight uses exactly the t coefficients at nodes j_0 through
j_(t-1). The endpoint load of that path is f_(j_t). The total absolute
row weight is |a_j|+|b_j|<=eta; separate individual coefficient bounds
by eta would be a different hypothesis. The value B bounds all specified
endpoint values in the finite window. Neither eta<1 nor B>0 is required
for the finite identity and its B eta^N error estimate.

For the PT specialization, the same displayed PT bounds are explicit
assumptions and D_j=1-t_(j-2)+p_j is the diagonal normalization. The
source independently proves D_j nonzero at every integer j>=130, then
sets f_j=F_j/D_j, a_j=p_(j-2)/D_j, b_j=-t_j/D_j. The finite window
estimate uses the exact F and coefficients; an approximate or real-radial
replacement requires an additional forcing error and is not included.

For fixed N, the holomorphy statement quantifies over one common open
domain Omega on which every function a(nu+2s), b(nu+2s), f(nu+2s),
|s|<=N-1, is defined and holomorphic. It is insufficient to know only
that the unshifted functions are holomorphic on Omega. If the normalized
functions are quotients, every relevant shifted diagonal must be nonzero
on that domain or its singularity must be proved removable. These are
explicit hypotheses, not consequences of PT at real integer arguments.
The interpolation agrees with the actual recurrence values whenever the
finite expression is compared to x_l. No analyticity of x itself, no
single holomorphic formula with N=floor(Re nu/4), and no complex uniform
bound for the actual endpoint remainder are being asserted.
