# Exact relevant native source excerpts

The original full-source bytes are bound in SOURCE_BINDING.json. The excerpts
below preserve decoded text with LF newlines. Their cited broader contexts are
not premises of the new complete proof. In particular the unselected geometric
regularization Lemma 4.2 and the entire formal shell theorem are not claimed or
used by this packet. No historical status is a mathematical premise.

## Extract: A: elementary harmonic bounds and recovery

Source: `.runtime/generation/results/relay001/continuation_009_second_pass/JET_TOPOLOGY_ATTACK.md`.

```text
## 3. Elementary harmonic estimates and coefficient recovery

Take a real orthonormal basis Y_lm of degree-l spherical harmonics for surface
measure on S2; there are 2l+1 basis elements. Let H_lm be its homogeneous
harmonic extension, H_lm(r omega)=r^l Y_lm(omega). Define regular waves directly
by

\[
 W_{lm}(z)={1\over4\pi i^l}
              \int_{S^2}e^{ikz\cdot\omega}Y_{lm}(\omega)\,d\omega.
 \tag{3.1}
\]

They equal j_l(kr)Y_lm(theta) on real space in the usual normalization, but the
proofs below use the integral definition and do not require a Bessel
asymptotic. Each W_lm is entire and solves (Delta+k2)W_lm=0.

### Lemma 3.1: factorial local-field bound

For every R>=0 and |z|<=R,

\[
 |W_{lm}(z)|\le {e^{kR}\over\sqrt{4\pi}}
                         {(kR)^l\over l!}.
 \tag{3.2}
\]

Proof. The restriction to S2 of every polynomial of degree below l is
orthogonal to Y_lm. Subtract the first l terms of the exponential series in
(3.1). Cauchy--Schwarz gives integral |Y_lm| <= sqrt(4pi), while
sum_{n>=l} a^n/n! <= a^l e^a/l! for a>=0. These are exactly (3.2).
Every spatial derivative has the same summability consequences by Cauchy's
estimate on a slightly larger complex ball. At z=0 the interpretation for l=0
is the usual zeroth Taylor term. QED.

### Lemma 3.2: polynomial distribution coefficients

For each fixed M there is a constant C_M, independent of l,m, such that

\[
 \|Y_{lm}\|_{C^M(S^2)}\le C_M(1+l)^{M+1/2}.
 \tag{3.3}
\]

Consequently, if |mu(phi)|<=C||phi||_{C^M}, then
|mu(Y_lm)|<=C C_M(1+l)^(M+1/2).

Proof. On the degree-l space the diagonal of the orthogonal projection kernel
is constant by rotations; its integral is the dimension 2l+1. Thus
||f||infinity <= sqrt((2l+1)/(4pi))||f||2 on that space. Let X_1,X_2,X_3 be
the infinitesimal rotation fields. They preserve degree l and satisfy
sum_i ||X_i f||2^2=l(l+1)||f||2^2. Therefore each X_i has operator norm at most
sqrt(l(l+1)) there. Iterate and use the preceding evaluation bound. On finitely
many sphere charts these rotation fields span the tangent bundle with bounded
smooth coefficients, giving equivalence with fixed C^M norms and hence (3.3).
The distribution conclusion is immediate. QED.

Rapidly decreasing coefficients give a smooth density: (3.3), the multiplicity
2l+1, and the Weierstrass test show convergence of all derivative series.

### Lemma 3.3: recovery of the representing coefficients

If v=sum_lm a_lm W_lm converges with every derivative on complex compacts and
v=E_k mu, then necessarily

\[
 \langle\mu,Y_{lm}\rangle={a_{lm}\over4\pi i^l}.
 \tag{3.4}
\]

Proof. Apply the constant-coefficient differential operator H_lm(partial_z) at
z=0. Direct differentiation gives

\[
 H_{lm}(\partial)E_k\mu(0)=(ik)^l\langle\mu,Y_{lm}\rangle.
\]

For W_ns the same expression is (ik)^l/(4pi i^n) times
integral Y_lm Y_ns, hence is zero unless (n,s)=(l,m). Termwise
differentiation in the convergent series proves (3.4), since k>0. The harmonic
expansion of a smooth function converges in C-infinity (successive integration
by parts with the spherical Laplacian gives rapid coefficients), so these
coefficients also determine a distribution uniquely. QED.
```

## Extract: A: subexponential coefficient construction

Source: `.runtime/generation/results/relay001/continuation_009_second_pass/JET_TOPOLOGY_ATTACK.md`.

```text
### Lemma 4.1: subexponential coefficients

Assume that for every eta>0 there is C_eta such that

\[
 \max_m|a_{lm}|\le C_\eta e^{\eta l},\qquad l\ge0.
 \tag{4.1}
\]

Define

\[
 V(t,z)=\sum_{l,m}a_{lm}e^{-lt^2}W_{lm}(z).
 \tag{4.2}
\]

Then V is jointly entire in (t,z) in C x C3. For every real t!=0 it is the
extension of a smooth density, and V(0)=v=sum a_lm W_lm.

Proof. On |t|<=T and |z|<=R, (3.2) bounds the absolute series by a constant
times

\[
 \sum_{l\ge0}(2l+1)
       {(kR e^{T^2+1})^l\over l!},
\]

where (4.1) with eta=1 suffices for convergence. Thus the sum is jointly
entire with all derivatives. For real t!=0 choose eta=t2/2. The candidate
density coefficients (4pi i^l)^-1 a_lm exp(-lt2) decrease exponentially, so
Lemma 3.2 gives a smooth density and its integral equals V. QED.
```

## Extract: A: endpoint operation

Source: `.runtime/generation/results/relay001/continuation_009_second_pass/JET_TOPOLOGY_ATTACK.md`.

```text
### Lemma 4.3: prescribed jets and a coefficient-one endpoint

Let V be either construction above, and let U0=E_k mu0 and p=E_k mup be fixed
distribution-Herglotz fields. Then

\[
 I(t)=(1-t)U_0+tp+t^2V(t)
 \tag{4.6}
\]

is analytic in the stated parameter domain, is distribution-Herglotz for every
real t, and satisfies I(0)=U0, I'(0)=p-U0, I''(0)=2v. Moreover

\[
 I(t)-[(1-t)U_0+tp+t^2v]=O(t^4)
 \tag{4.7}
\]

in every fixed local spatial seminorm. The endpoint-preserving variant

\[
 I_{\rm end}(t)=(1-t)U_0+tp+t^2(1-t)V(t)
 \tag{4.8}
\]

has the same value, first derivative and second derivative at zero, and
I_end(1)=p exactly. Its difference from
(1-t)U0+tp+t2(1-t)v is O(t4). Taking p=p_d retains the exact original k,d and
coefficient one at t=1.

Proof. V is even and analytic, so V(t)=v+O(t2) in all the seminorms. The
formulas and their jets follow. For real t!=0 the correction has a smooth
density by Lemma 4.1 or 4.2; at t=0 the correction is zero. Multiplication by
1-t gives the exact endpoint. QED.

The remainder is not claimed flat. A nonzero analytic remainder cannot be flat
at an interior parameter. The smooth finite-harmonic interpolation in M51 and
the smooth infinite-harmonic densities here are different constructions.
```

## Extract: A: entire-parameter counterexample

Source: `.runtime/generation/results/relay001/continuation_009_second_pass/JET_TOPOLOGY_ATTACK.md`.

```text
## 5. Main scoped counterexample theorem

### Statement

For every fixed k>0 there exists a jointly entire function J(t,z) on C x C3
whose real spatial restrictions solve the Helmholtz equation, such that:

* every J(t,.) for real t is distribution-Herglotz, and for t!=0 has a smooth
  density;
* J(0)=J'(0)=0, but J''(0) is not distribution-Herglotz;
* there are no M,C,epsilon>0 for which the unique representing densities mu_t
  satisfy |mu_t(phi)|<=C||phi||C^M for all |t|<epsilon and all smooth phi.

The same failure can be superposed on the affine path from any fixed U0 to the
original coefficient-one p_d, or on the endpoint-preserving path (4.8).

### Proof

Choose one real normalized harmonic Y_l at each l>=1, and its corresponding
W_l from (3.1). Set

\[
 v(z)=\sum_{l\ge1}e^{\sqrt l}W_l(z),\qquad
 J(t,z)=t^2\sum_{l\ge1}e^{\sqrt l-lt^2}W_l(z).
 \tag{5.1}
\]

The coefficients e^(sqrt l) satisfy (4.1). Lemma 4.1 proves joint entireness,
the Helmholtz equation, and smooth-density membership for each real t!=0. At
t=0 the field is zero and has zero density. Differentiating the normally
convergent series gives J''(0)=2v.

If v=E_k mu, Lemma 3.3 would require

\[
 |\langle\mu,Y_l\rangle|={e^{\sqrt l}\over4\pi}.
 \tag{5.2}
\]

Every distribution on the compact sphere has a finite C^M bound, so Lemma 3.2
contradicts (5.2). Thus v and 2v have no distribution representation.

For real t!=0 the density of J is explicitly

\[
 \mu_t(\omega)=\sum_{l\ge1}
       {t^2 e^{\sqrt l-lt^2}\over4\pi i^l}Y_l(\omega).
 \tag{5.3}
\]

This is a smooth density, but its family has no common finite-order bound.
Indeed take t_l=l^(-1/2), which tends to zero. Orthogonality gives

\[
 |\langle\mu_{t_l},Y_l\rangle|
                   ={e^{\sqrt l}\over4\pi e\,l}.
 \tag{5.4}
\]

If a common C^M bound existed, the right side would be at most
C C_M(1+l)^(M+1/2), impossible. This disproves common control even for the
unnormalized densities of J, a stronger conclusion for this example than the
normalized statement in M51.

Adding (1-t)U0+tp_d cannot repair the second jet. Nor can it repair the common
distribution bound: the added densities are bounded by one fixed finite-order
seminorm on a compact t interval, and subtraction would give the forbidden
bound on (5.3). For (4.8), the coefficient in (5.4) acquires 1-t_l, which is
bounded below by 1/2 for sufficiently large l. The same contradiction works,
while the field at t=1 is exactly p_d. QED.

The membership hypothesis here concerns real parameters. At nonreal
parameters the entire field need not be distribution-Herglotz. The proof makes
no claim about a holomorphic family already taking values in D'(S2), which is
a strictly stronger premise.
```

## Extract: B: complete escaping-source lemma and immediate scope

Source: `.runtime/generation/results/relay001/continuation_009_second_pass/FORMAL_EXTENSION_ATTACK.md`.

```text
# lemma lem:escaping_source_countertest

## statement

There are entire Helmholtz functions V_n at the original fixed k,d such that their formal power series is analytic on each fixed spatial compact for a sufficiently small, compact-dependent parameter range, but no positive common Taylor radius realizes the series as globally smooth entire Helmholtz fields. In particular, coefficientwise entire solvability does not imply the analytic realization needed by the formal-extension route.

## proof

Put z=x dot d and use the germ at t=0 of

`s(t,x)=sqrt(1+2tz+t^2|x|^2)`,

`F(t,x)=exp(ik(s(t,x)-1)/t)/s(t,x)`.

The apparent singularity at t=0 is removable on each fixed spatial compact and F(0,x)=exp(ikz). The Taylor coefficient V_n is a polynomial in x times exp(ikz): this follows by expanding s, `(s-1)/t`, the exponential and reciprocal at t=0. For each coefficient only finitely many polynomial operations occur. For positive small t and x near a fixed compact,

`F(t,x)=e^(-ik/t) exp(ik|x+d/t|)/(t|x+d/t|)`.

It solves Helmholtz away from `x=-d/t`. Differentiating the analytic germ in t proves `(Delta+k^2)V_n=0` on every spatial compact, hence globally; the polynomial-times-plane expression is entire.

The obstruction is explicit already on the axis. With x=z d and the branch at t=0, `s=1+tz`, and hence

`F(t,z d)=exp(ikz)/(1+tz)`, `V_n(z d)=(-z)^n exp(ikz)`.

On a compact containing z=-R, the Taylor radius is at most 1/R. Thus no positive common Taylor radius exists as R grows. Moreover, for each positive t the continued spatial germ has a genuine pole at `-d/t`: its numerator has nonzero limit there. Unique continuation prohibits replacing it by a globally smooth Helmholtz function agreeing with that germ. ∎

This is an auxiliary counterexample to a proposed inference, not an original counterexample. It has no obstacle pair, and at nonzero t it is deliberately not an admissible entire incident field. It rules out automatic *analytic Taylor realization* of these coefficients; it does not rule out smooth families with the same jets and flat modifications. Nor does it prove that the particular shell recursion diverges.
```
