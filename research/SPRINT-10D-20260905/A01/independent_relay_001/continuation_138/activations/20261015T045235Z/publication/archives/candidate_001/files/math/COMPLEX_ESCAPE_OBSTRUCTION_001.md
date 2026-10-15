# Exact complex escape obstruction for the complete sphere field

Status: AUTHOR_RESEARCH, unverified. This is a restricted obstruction, not T_sph. No algebraicity assumption is added to the target. All coefficients below are those of the original coefficient-one incident plane wave.

## Definitions and dependencies

Fix A=ka>0. Use dimensionless complex radial and axial coordinates (t,z), with physical z=t mu. Let

    a_l=(2l+1)j_l(A)/h_l(A),
    Q_l(w)=sum_(m=0)^l (l+m)!/[m!(l-m)!] (w/2)^m,
    V(t,z)=exp(iz)+(i exp(it)/t) sum_(l>=0) a_l Q_l(i/t) P_l(z/t).  (1)

Here V(t,z) denotes the same field previously written V(t,mu), with mu=z/t; the second argument in this note is axial z. Formula (1), including the outgoing exp(it), follows from the exact C059 sphere expansion and finite Hankel formula. The positive finite polynomial for |h_l(A)|^2 is proved in helper_stream/RESULT.md; its leading coefficient is ((2l-1)!!)^2 A^(-2l-2). These author derivations have not received independent review.

The proof below uses only the displayed series, elementary estimates and the one-variable identity theorem. The later algebraic interpretation is explicitly separated from the analytic lemma and requires a compact meromorphic model of the curve.

## Lemma 1: a completely explicit bound

For every complex t != 0 and z, set T=|t| and M=2|z/t|+1. The series in (1) is locally uniformly convergent on C* x C. Its scattered part s=V-exp(iz) satisfies

    |s(t,z)| <= [A exp(A^2/6-Im(t))/T]
       {exp(2 sqrt(2) A sqrt(M)) + exp(2 e A^2 M/T)}.             (2)

In particular, no unspecified sign constant or omitted angular tail occurs in this estimate.

### Proof

The spherical Bessel power series gives

    |j_l(A)| <= A^l/(2l+1)!! exp[A^2/(2(2l+3))].

The finite positive polynomial for |h_l|^2 gives

    |h_l(A)| >= (2l-1)!!/A^(l+1).

Consequently, including l=0 with (-1)!!=1,

    |a_l| <= exp(A^2/6) A^(2l+1)/((2l-1)!!)^2
          <= A exp(A^2/6) (A^2)^l/(l!)^2.                       (3)

The Legendre recurrence implies |P_l(mu)| <= (2|mu|+1)^l by induction: the recurrence coefficients are at most 2 and 1, and 2|mu|+1/M <= M. Rewriting a coefficient of Q_l as

    binom(l,m) [(l+m)!/l!] (2T)^(-m)

and using (l+m)!/l! <= (2l)^m gives |Q_l(i/t)| <= (1+l/T)^l (with Q_0=1). For l>=1 this is at most 2^l[1+(l/T)^l]. The same loose bound works at l=0 if 0^0 is interpreted as 1 in that isolated estimate.

For x>=0,

    sum_l x^l/(l!)^2 <= exp(2 sqrt(x)),
    sum_l x^l l^l/(l!)^2 <= exp(e x).

The first follows by retaining the even coefficients of exp(2 sqrt(x)) and using binom(2l,l)<=4^l; the second follows from l! >= (l/e)^l. Apply these with x=2A^2 M and x=2A^2 M/T respectively. This proves (2). The same estimates on compact subsets, followed by locally uniform holomorphic convergence, prove the asserted holomorphy. Thus the entire angular continuation, rather than a finite spherical approximation, is being estimated.

## Lemma 2: exclusion of a meromorphic escape with a radial pole

Let t(tau), z(tau) be meromorphic near tau=0, with t having a pole there. Then the holomorphic function V(t(tau),z(tau)) on a sufficiently small punctured disk cannot vanish identically.

### Proof

Let m>0 be the pole order of t. If z has a pole let n be its order; otherwise put n=0. Dividing (2) by |exp(iz)| gives

    |s/exp(iz)| <= [A exp(A^2/6+Im(z-t))/T]
       {exp(2 sqrt(2) A sqrt(M)) + exp(2 e A^2 M/T)}.             (4)

If z-t has a pole, choose a ray tau=r exp(i theta) along which its leading Laurent term has strictly negative imaginary part. When n>m, that negative term has order r^(-n), whereas sqrt(M)=O(1+r^(-(n-m)/2)) and M/T=O(r^m+r^(-(n-2m))). Both possible positive exponents have smaller order. When n<=m, M is bounded and M/T tends to zero; even if leading terms of z and t cancel, any remaining pole of z-t dominates these bounded terms. Hence (4) tends to zero along the chosen ray.

If z-t has no pole, it is bounded; then z/t tends to 1, M stays bounded, and the factor 1/T in (4) tends to zero. In every case s/exp(iz) tends to zero along some approach. Identical vanishing of V would instead force that quotient to equal -1 everywhere. This is a contradiction.

This argument does not use a sign of the stream or of an individual radial mode.

## Restricted common-factor consequence

Suppose a complex zero-curve branch carrying a real wall patch admits continuation on a connected compact Riemann surface with meromorphic coordinate functions t and z, and V vanishes on that continuation wherever t is finite and nonzero. Then t is constant: otherwise the nonconstant meromorphic function t has a pole, contradicting Lemma 2. If the real patch is a genuine surface-of-revolution wall patch and t is constant, its z values contain an interval; analyticity in z implies a complete concentric zero trace. C059 excludes such a trace at every radius other than A.

For an algebraic meridian curve, a compact nonsingular meromorphic model is the usual normalization of its projective closure. Accordingly this gives an algebraic-wall exclusion *conditional on that standard algebraic-curve input*. The analytic escape lemma itself has no normalization dependency. This note does not promote the algebraic interpretation to an independently verified theorem.

## Exact gap for the unrestricted target

A regular patch of a hypothetical C-infinity common-zero wall is real analytic, because some real linear combination of Re(V),Im(V) has nonzero normal derivative there. The implicit function theorem gives its local complex curve. This fact does not provide a compact meromorphic model, a pole of t, or even a meromorphic end of its global analytic continuation. Nothing in Lemmas 1-2 proves those properties. The first unsupported implication in using this route for T_sph is:

    arbitrary common-zero wall of this exact V and its real conjugate
      => a continued common-zero branch with a meromorphic radial pole.

That implication remains open. Merely replacing “algebraic” by “analytic” would be an unjustified strengthening. Entire growth by itself is not used as zero-freeness.

## Countertests and reproduction

The known outer sphere has t=A constant and is not excluded, as required. Altered-illumination concentric zero spheres likewise evade the radial-pole hypothesis. A generic real-analytic curve need not have a compact meromorphic parametrization, so the conclusion cannot be applied to all smooth walls by terminology alone. Equations (1)-(4) and the Laurent-order comparisons are sufficient to reproduce the stated analytic obstruction without numerical calculations.

A directed web lookup concerning closed analytic curves and bounded coordinates did not supply a usable theorem and contributes no dependency to this note. No retrieved abstract is used to bridge the displayed open implication.
