# A004 — all-order realization of ONE complete prolate wall by the same line-source structure

AUTHOR_RESEARCH. This is a genuine global test of A001, beyond finite cap interpolation. It supplies one complete zero wall and a convergent full density, NOT two walls or a new inverse-scattering endpoint. No independent review, novelty certification or verifier acceptance is asserted. A005 will test the second complete sheet.

## 1. Exact selected geometry and unchanged source

Normalize k=1,d=e3. Fix any focal length f>0 and any a>1. In prolate coordinates

    rho=f sqrt((xi^2-1)(1-eta^2)), z=f xi eta,

let D(f,a)={xi<a}. This is a smooth ball-like spheroid. Its focal segment [-f,f]e3 is strictly inside it. The original unit plane is p=exp(iz)=exp(if xi eta). No near-seed, small-f or small-a assumption is made. To retain A001's OPTIONAL enclosing inner-sphere margin f<min radial radius, one may select a>sqrt(2); the integral representation itself needs only a>1 and positive distance from the actual wall to the segment.

The construction claim is: its COMPLETE actual outgoing scattered field admits

    w(x)=int_{-f}^f h(t) exp(i|x-te3|)/|x-te3| dt              (4.1)

with an L2 density h, explicitly specified by the convergent series below. This is a positive all-order source-realization result for one selected family, not an assumption that every obstacle permits a line-source representation.

## 2. Normalized complete separated functions

Use real L2(-1,1)-orthonormal S_n satisfying

    -[(1-eta^2)S_n']'+f^2 eta^2 S_n=lambda_n S_n,
    n(n+1)<=lambda_n<=n(n+1)+f^2,

regular at BOTH endpoints, S_n(1)>0. Let P_n be the radial regular solution

    [(xi^2-1)P_n']'+(f^2 xi^2-lambda_n)P_n=0, P_n(1)=1,

and H_n the outgoing solution normalized by exp(if xi)/xi at infinity. Write

    H_n(xi)=B_n log(xi-1)+O(1) as xi down to1.              (4.2)

The O(1) term has the usual regular-singular expansion; derivatives include the derivative of its analytic/log factors. The leading logarithmic coefficient B_n is nonzero: otherwise H_n is regular at1 and its conserved flux would vanish there, whereas

    (xi^2-1) Im(conj(H_n) H_n')=f>0.

Thus H_n(a)!=0 too. These facts do not assume a nonresonant shell or simple shell spectrum.

Set I_n(xi)=int exp(if xi eta)S_n(eta)deta. Projection of the exact plane gives the same radial equation, and analyticity at xi=1 gives

    I_n(xi)=I_n(1)P_n(xi).

The complete physical scattered coefficients on xi=a are -I_n(a), hence everywhere outside that wall they are -I_n(a)H_n(xi)/H_n(a). This is precisely the old separated original-plane response; no freely chosen eigenfunction amplitudes are substituted.

Read predecessor: C097 author A proof sections1–4, actual blob d8f1be2585dbfb473eaaccebdb572f655985c3f3, local inputs/c107/corpus_text/d8f1be2585dbfb473eaaccebdb572f655985c3f3.txt, lines1–122 FULL. Its whole statement 100ef7f05d20d71c9e32342dba13141531f5f0e6 was FULL read. Those establish the exact conventions and response formulas by ODE/flux/projection, not by inheriting a verdict. This note's density realization and summability are additional author derivations.

## 3. Density coefficients and the exact source normalization

Define

    d_n = B_n I_n(a)/H_n(a),
    h(f eta)=sum_{n>=0} d_n S_n(eta).                      (4.3)

For a smooth line density, w has leading singularity -2h(z)log rho near an interior point of the segment. Since log rho=(1/2)log(xi-1)+O(1), its angular projection has logarithmic coefficient -int h(f eta)S_n(eta)deta. Equivalently, integrate (Delta+1)w=-4pi h delta_axis against an angular test over a thin confocal tube: the prolate flux factor is 2pi f(xi^2-1), and the limiting projection of (xi^2-1)partial_xi w is -2d_n. Therefore the outgoing projected radial field is

    w_n(xi)=-(d_n/B_n)H_n(xi).

With (4.3), this is exactly -I_n(a)H_n(xi)/H_n(a), for EVERY n. Section4 proves the needed smooth density and convergence; the coefficient identity can first be proved for finite smooth density expansions and then passed in L2 using the separated smooth kernel on any fixed wall. No truncation remains in (4.1)–(4.3).

## 4. Complete source summability, without an asymptotic guess

Two estimates suffice.

### (i) I_n(a) decays faster than every fixed exponential in n

Put tau=arcosh xi. The regular equation is

    P_tautau+coth(tau)P_tau=(lambda_n-f^2 cosh^2(tau))P.

Its integral equation, with P(0)=1,P_tau(0)=0, gives on any fixed [1,a]

    |P_n(a)|+|P_n'(a)| <= C_a(1+n) exp(C_a n).             (4.4)

For example, taking absolute values of the double integral and bounding sinh(u)/sinh(s)<=1 compares |P| with cosh(M tau), M^2=lambda_n+f^2a^2; this gives (4.4), including the derivative at a>1.

Fix an arbitrary real X>a. For n large enough that lambda_n-f^2X^2>=m(m+1), m=floor(n/2), the positive Volterra kernel implies on [1,X]

    P_n(X)>=Legendre_m(X)>0.

The ordinary Legendre integral representation gives

    Legendre_m(X)>= (1/3)[X+(1/2)sqrt(X^2-1)]^m.

This lower bound follows by restricting the integral over theta in [0,pi/3] in
Legendre_m(X)=pi^-1 int_0^pi (X+sqrt(X^2-1)cos theta)^m dtheta;
the identity itself follows from the generating series (1-2Xz+z^2)^(-1/2).

Meanwhile |I_n(X)|<=sqrt(2), since the plane has modulus1 on real eta. As I_n(X)=I_n(1)P_n(X), (4.4) yields

    |I_n(a)| <= C_a(1+n)exp(C_a n)
                  *3sqrt(2)[X+(1/2)sqrt(X^2-1)]^(-floor(n/2)).

X can be chosen arbitrarily large BEFORE taking the high-n tail. Hence for every M>0 there is C_(M,a,f)<infinity such that

    |I_n(a)|<=C_(M,a,f)exp(-Mn) for all n.                (4.5)

The finitely many n below the X-dependent cutoff are absorbed into that constant. No large-n mode is deleted.

### (ii) B_n/H_n(a) grows at most exponentially

The constant radial Wronskian evaluated at1 and a gives

    2B_n=(a^2-1)[P_n(a)H_n'(a)-P_n'(a)H_n(a)].           (4.6)

The standard physical exterior Dirichlet operator at this ONE fixed smooth spheroid maps H^(1/2) to H^(-1/2). In the separated chart its conormal for boundary datum S_n is a fixed smooth positive metric multiplier times [H_n'(a)/H_n(a)] S_n. Angular ellipticity and the spectral bounds above give

    ||S_n||H^(1/2)<=C(1+n)^(1/2),
    ||S_n||H^(-1/2)>=c(1+n)^(-1/2).

Consequently |H_n'(a)/H_n(a)|<=C_(a,f)(1+n). This standard own-exterior mapping fact requires smoothness, positive real wavenumber and the Sommerfeld condition; it does not require interior nonresonance. It is the only general PDE operator estimate used here. The lower negative-norm bound also follows by pairing S_n with itself and its positive-norm bound. Smooth metric multiplication is bounded and invertible in the indicated Sobolev norms.

Together with (4.4),(4.6),

    |B_n/H_n(a)| <= C_(a,f)(1+n)^2 exp(C_a n).             (4.7)

Combining (4.5),(4.7), d_n decays faster than every fixed exponential. In particular

    ||h||L2(-f,f)^2 = f sum_{n>=0}|d_n|^2 < infinity.      (4.8)

All fixed Sobolev orders converge, since smooth angular eigenfunctions have polynomial Sobolev bounds in n from their elliptic equation. Thus h is smooth up to the endpoints, justifying section3. For every chosen M>0, |d_n|<=D_M exp(-Mn) yields the COMPLETE coefficient-tail estimate

    ||h-h_0..N||L2 <= sqrt(f) D_M exp(-M(N+1))/sqrt(1-exp(-2M)).

On every actual surface separated from the segment, multiplying this by the L2 norm of its kernel (and the corresponding differentiated kernels) pays the complete field tail. A002's source-moment bound is also available when the observation radius exceeds f. These are exact existence estimates with geometry-dependent constants, not decimal certificates or uniform estimates over degenerating f,a.

## 5. One entire closed wall is genuinely solved

The integral (4.1) with (4.3) is outgoing and homogeneous on R3 minus the focal segment. On xi=a its projection onto every S_n is -I_n(a); completeness and smooth convergence therefore give w=-p on the WHOLE real wall. Exterior uniqueness identifies it with the genuine physical scatterer D(f,a). All incoming coefficients remain the fixed plane coefficients and all outgoing coefficients were solved simultaneously. The interior segment is a construction support, not an extra external source in the physical fluid.

This establishes a complete one-wall source realization within A001. It does NOT authorize choosing a second density for a second wall: the same h must be used. C097 already excludes every other confocal wall; that exclusion is old and is not counted as this stage's main outcome. The nonconfocal/global second-wall question must still be tested on this exact field.

## Limitations, first open arrow and reproducibility

First unproved arrow: does THIS fixed physical prolate field possess any second disjoint complete real radial zero wall outside the first, beyond the old confocal exclusion? No answer is asserted here. It must contain interior complex zeros if such a shell exists (OLD C081); finite jets cannot supply it.

Reproduce the coefficient identities using the radial Wronskian and the -4pi line source convention, then the all-n bounds (4.4)–(4.8), before using exterior uniqueness. No numerical solve, finite angular surrogate, near-root, small source parameter, C119 continuation or service request was used. Standard exterior Sobolev mapping is a stated dependency, not an independently re-audited theorem here.
