# Independent derivations for the topology and scattering bridge

These derivations check the complete final incident-topology packet. They use
no native verdict. The sphere-distribution class is explicitly larger than
the L2 Herglotz-density class, and the parameter topology is stated each time.

## 1. Exact annihilator and representation

Fix k>0. Let T be a tempered distribution on R^3 satisfying gT=0 for
g(xi)=|xi|^2-k^2. Division of compact tests off g=0 first shows
supp T is contained in the radius-k sphere. Choose a small collar, identified
with S^2 times (-h,h) by

    xi = sqrt(k^2+t) omega,  t=g(xi).

The square root is smooth and positive on this collar. Fix a cutoff chi(t)
equal to one near zero with compact support in (-h,h). Define

    (Lf)(sqrt(k^2+t)omega)=chi(t)f(omega),

and extend by zero outside the collar. This is a continuous map from the
Frechet space C-infinity(S^2) into the test functions supported in one fixed
compact set. If phi restricts to zero on the sphere, then in the collar

    phi(omega,t)=t psi(omega,t),
    psi(omega,t)=integral_0^1 partial_t phi(omega,s t) ds.

After an additional cutoff equal to one near the sphere, psi is a compact
test and T(phi)=T(g psi)=0. Thus

    T(phi)=T(L(phi(k .)))=:nu(phi(k .)).

This equality is stronger than support containment. A normal derivative of
a surface distribution would not annihilate every such phi, so no normal
derivative survives. Tangential derivatives are allowed through nu.

With the author's Fourier convention, inverse transformation gives

    v(x)=(2pi)^(-3) nu(exp(i k x dot omega)).

A distribution on the compact sphere has finite order: for some M,C its
action is bounded by C times the C^M test norm. Each tangential derivative
of the exponential is the exponential multiplied by a polynomial in z of
degree at most M with bounded smooth coefficients. Therefore

    |E_k mu(z)| <= C'(1+|z|)^M exp(k|Im z|).

The exponential is entire with values in C-infinity(S^2); local uniform
bounds on every test seminorm justify complex differentiation. This proves
the forward PDE and entire assertions. Fourier injectivity and arbitrary
Lf prove uniqueness. Restricting the bound to real x gives pointwise
polynomial growth. Conversely a polynomially bounded smooth function defines
a tempered distribution by absolutely integrating it against Schwartz tests.

## 2. Normalizations of finite spherical waves

For any complex spherical harmonic Y_l of degree l, the rotationally
invariant Funk--Hecke operator has eigenvalue

    2pi integral_-1^1 exp(i r t) P_l(t) dt
        =4pi i^l j_l(r).

This follows directly by Rodrigues' formula, integrating by parts l times,
and expanding the remaining exponential in its beta integral. Complex
linearity permits the same identity for complex harmonics without replacing
Y_l by its conjugate. Consequently a coefficient c_lm multiplying
j_l(kr)Y_lm(theta) is represented by the smooth density
c_lm i^(-l)Y_lm/(4pi), with exactly the author's sign convention.

The same calculation for the monomial t^l gives

    2pi integral_-1^1 t^l P_l(t) dt=4pi l!/(2l+1)!!.

Hence, for the homogeneous harmonic extension H_lm,

    H_lm(z)=(2l+1)!!/(4pi l!)
                integral_S^2 (z dot omega)^l Y_lm(omega) dOmega.

For L2-normalized Y_lm, Cauchy--Schwarz gives

    |H_lm(z)| <= (2l+1)!! |z|^l/(sqrt(4pi) l!).

The full normalized regular radial series is

    j_l(k r)/r^l = k^l/(2l+1)!!
        sum_(q>=0) (-k^2 z dot z/2)^q /
               [q! product_(s=1)^q (2l+2s+1)].

It is entire in z dot z, so no branch of r is needed. On |z|<=R its
series factor is bounded by exp(k^2 R^2/[2(2l+3)]). For coefficients bounded
by C B^l and a polynomial number of harmonics per degree, the resulting
majorant is a polynomial in l times C(BkR)^l/l!. This is summable on every
complex compact set, and Cauchy estimates on a slightly larger ball give
every fixed derivative. This proves the actual M47 approximation input from
its stated geometric regular coefficient bound, including the origin and
the complex null cone.

## 3. Quantitative dyadic extension at parameter zero

Choose, for example,

    eta(t)=exp(-1/[(t-1/2)(2-t)]) for 1/2<t<2,
           0 otherwise.

This is smooth, flat at both endpoints, and positive in the open interval.
Let p_n approximate v to 2^(-n^2) in the nth real local C^n seminorm. For
0<e=|epsilon|<1/4, set D(e)=sum_(j>=1) eta(2^j e) and
chi_n(epsilon)=eta(2^n e)/D(e).

Writing 2^N e=t in [1,2], with N>=2, shows the denominator is the sum of
at most three terms of the same fixed bump evaluated at t, t/2, or 2t.
On [1,2], eta(t)+eta(t/2) has a strictly positive minimum. This supplies a
uniform positive denominator after dyadic scaling, including transitions
between the dyadic charts. All its derivatives of order q are bounded by
C_q e^(-q). The quotient rule gives the same bound for chi_n on its support.

For each nonzero epsilon the sum is locally finite. The active indices obey
|n-log_2(1/e)|<1. Let t0=log_2(1/e). For sufficiently small e all active
indices dominate a fixed spatial compact and derivative order. Therefore,
for every fixed parameter derivative q,

    ||partial_epsilon^q(V(epsilon)-v)||_(C^m(K))
        <= C_q e^(-q) 2^(-(t0-1)^2).

Dividing by any e^L leaves a bound proportional to
2^(-t0^2+(L+q+2)t0-1), which tends to zero. For q>0 one uses
sum partial_epsilon^q chi_n=0 to subtract v before estimating. This is a
uniform flat estimate for every fixed pair of derivative orders and compact.

Set V(0)=v and all positive parameter derivatives at zero to zero. The
displayed estimate proves continuity of these extended derivatives and
the corresponding difference quotients inductively. Thus V is C-infinity
into the real C-infinity-local Frechet space. Multiplication by epsilon^2
preserves flatness of V-v and gives I''(0)=2v. Since each V(epsilon) away
from zero is a finite linear combination of finite regular waves, each has
a smooth finite harmonic density. Nothing in the estimate bounds those
density norms: they are not the norms used to choose p_n.

## 4. Why density differentiation or a common order bound would change this

For a fixed real compact K and integer m, the family

    {(ik omega)^alpha exp(i k x dot omega):
                      x in K, |alpha|<=m}

is bounded in every C-infinity(S^2) seminorm. Strong convergence of
distributions is uniform on this family. Thus E_k is a continuous linear
map from strong D'(S^2) to C-infinity_loc(R^3). A strong second derivative
of the representing density path would map to the second derivative of
I, namely 2v. If v is outside the image of E_k, this is impossible.

For the normalized correction, suppose lambda_e obeys

    |lambda_e(phi)| <= C ||phi||_(C^M)

with one fixed finite M,C. Smooth tests are dense in the separable Banach
space C^M(S^2); each lambda_e extends uniquely to a bounded functional
there. From any sequence e_j->0, compactness of its bounded dual ball in
the weak-star topology gives a convergent subsequence. Sequential extraction
is valid because C^M(S^2) is separable. The limit restricted to smooth tests
is a sphere distribution lambda. Testing the exponentials gives
E_k lambda(x)=lim V(e_j)(x)=v(x) for every real x, a contradiction.

This argument does not posit a bound for the full incident densities, nor
does it derive a rate of their growth. It checks precisely the normalized
second correction and the explicitly named strong distribution topology.

## 5. Explicit non-tempered example checked without a growth heuristic

Let k=1, zeta=(sqrt(2),0,i), and
v(x)=exp(i sqrt(2)x_1-x_3). Its bilinear square is zeta dot zeta=1, so
(Delta+1)v=0. It is holomorphic on all of C^3.

There is also a direct Schwartz-test obstruction to temperedness. Choose
nonnegative chi in C_c-infinity(R^3), chi not zero, and set

    phi_n(x)=exp(-i sqrt(2)x_1) chi(x+n e_3).

Every fixed Schwartz seminorm of phi_n grows at most polynomially in n:
its support has bounded diameter and distance O(n) from the origin, while
all unweighted derivative norms stay bounded. On the other hand,

    integral_R^3 v(x) phi_n(x) dx
       = exp(n) integral_R^3 exp(-y_3)chi(y)dy.

The final integral is positive and independent of n. This violates every
finite Schwartz-seminorm bound for a tempered distribution. Thus v is
not tempered, independently of the representation theorem's growth bound.

For each l, H_l(x)=r^l P_l(zeta dot x/r) is a polynomial: inserting the
finite Legendre formula leaves terms (zeta dot x)^(l-2j)(x dot x)^j.
Its harmonicity follows by the Legendre ODE with zeta dot zeta=1, first
away from r=0, then as a polynomial identity everywhere. Therefore
P_l(zeta dot theta) is a degree-l complex spherical harmonic on real S^2.
The complete identity

    exp(i r t)=sum_(l>=0)(2l+1)i^l j_l(r)P_l(t)

holds initially for t in [-1,1] by ordinary Legendre expansion. The finite
coefficient formula for P_l and factorial decay of j_l imply local uniform
convergence for complex t, so holomorphic continuation gives it for every t.
Taking t=zeta dot theta gives the desired finite regular-wave approximants.
The solid-polynomial expression just obtained and the regular radial power
series show convergence on compact x sets through the origin with all
derivatives. Hence the explicit escape example satisfies all hypotheses of
the dyadic construction, not merely a local Helmholtz equation.

## 6. Exact uniform physical estimate for the flat perturbation

Fix one of the two M47 radii R=a,b, and a fixed outer sphere of radius S
containing both small graph families. Pull the annulus between the R graph
and S back to a fixed annulus using the smooth radial map, equal to the
identity near S. Let X be H^1 on the fixed annulus with zero inner trace.
The exact outgoing DtN operator T_S is fixed. The pulled-back total-field
form is A_(R,epsilon):X->X*, and the incident right side is

    Bv(w)=<partial_r v-T_S v, trace_S w>.

The complete M39/M47 argument gives invertibility of A_(R,0) and operator-
norm convergence A_(R,epsilon)->A_(R,0). Choose epsilon small enough that
||A_(R,0)^(-1)(A_(R,epsilon)-A_(R,0))||<1/2 for both R. The Neumann series
then supplies one bound C on both inverse norms. On a fixed collar of S,
trace estimates and boundedness of T_S yield

    ||Bv||_(X*) <= C' ||v||_(C^2(B_(S+1))).

This deliberately stronger local norm suffices and contains no Herglotz
density norm. For two incident fields differing by delta v, linearity gives

    delta u_(R,epsilon)=A_(R,epsilon)^(-1) B(delta v),
    ||delta u_(R,epsilon)||_(H^1) <= C'' ||delta v||_(C^2(B_(S+1))).

On S the scattered trace difference is
phi=trace_S(delta u_(R,epsilon)-delta v). The exact fixed-sphere outgoing
Green formula and bounded T_S give, for each fixed m,

    ||delta u_(R,epsilon)^infinity||_(C^m(S^2))
        <= C_m ||phi||_(H^(1/2)(S))
        <= C_m' ||delta v||_(C^2(B_(S+1))).

For the candidate delta v=epsilon^2(V(epsilon)-v2), the right side is
O(|epsilon|^L) for every prescribed L. This proves a flat change in each
far field, uniformly for small epsilon, and therefore preserves the actual
M47 O(epsilon^3) difference. Smoothness of A inverse and the same estimates
after finitely many parameter differentiations also give parameter-flatness
if desired, but the stated D conclusion requires only the displayed bound.

Each varying incident field is globally Helmholtz and each scattered field
is outgoing; no outgoing condition is imposed on the entire incident. The
fixed real domains are bounded smooth deformations with connected exteriors.
No comparison of their unbounded incident-field growth is used in this local
boundary solution estimate.

## 7. Logical conclusion

The explicit example proves that the image of sphere distributions under E_k
is not closed under second jets of pointwise image-valued paths that are only
smooth in the local field topology. Item 5 applies the same construction to
the actual M47 correction without deciding whether that particular correction
escapes the distribution class. Neither fact supplies an exact equal-data
pair under the original fixed coefficient-one real plane wave.
