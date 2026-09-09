# Analytic local-field paths can escape the distribution-Herglotz jet class

RH_MODE = RETHLAS_ONLY. Device A. Requested model: gpt-6-astra / ultra.
History visibility: supplied second-pass packet, the supplied M51 proof, and the
specified coefficient-growth portions of its accompanying M47 proof. This is an
author-side scoped derivation, not a blind audit or a whole-problem proof.

Terminal verdict for the original fixed-plane obstacle problem: **CHECKPOINT**.
The new auxiliary implication tested below is false, by the exact analytic
counterexample proved here. No whole-problem verifier was called.

## 1. Scope and the new implication

Fix the original arbitrary k>0. Write

\[
 E_k\mu(z)=\langle\mu(\omega),e^{ikz\cdot\omega}\rangle,
 \qquad \mu\in\mathcal D'(S^2),\quad z\in\mathbb C^3.
\]

The pairing is complex linear. A distribution-Herglotz field means a field in
the range of this map, without an L2-density restriction. The original incident
plane is exactly p_d=E_k delta_d. The parameter t used below is auxiliary.

The candidate implication attacked is:

> A real-analytic map I into C-infinity-loc(R3), consisting at every real
> parameter of distribution-Herglotz Helmholtz fields, has a
> distribution-Herglotz second Taylor jet at zero, or admits one locally common
> finite-order bound on its representing distributions.

Both conclusions fail, even when I is jointly entire in the parameter and the
complex spatial variables. We also prove analytic regularization for every
geometrically bounded regular-wave coefficient sequence. An endpoint-preserving
version connects arbitrary fixed distribution-Herglotz U0 to the exact
coefficient-one plane p_d while retaining a prescribed entire second jet.
This supplies no obstacle pair and no equality of scattering data.

## 2. Independently checked content of supplied M51 items 1--4

The actual proofs, rather than the pending-verification statement, were read.
The checks are as follows.

1. **Tempered range.** If a global Helmholtz solution v is tempered, its Fourier
   transform T satisfies (|xi|2-k2)T=0. Division off the sphere gives its support
   on |xi|=k. In a collar, every smooth function vanishing on that sphere is
   (|xi|2-k2) times a smooth function. Therefore T annihilates the full ideal of
   functions vanishing on the sphere, not merely functions supported off it.
   It factors through restriction to the sphere and hence has no normal
   derivatives. Fourier inversion gives v=E_k mu, with the harmless convention
   factor incorporated into mu. Conversely, the finite-order estimate for mu
   gives |E_k mu(z)| <= C(1+|z|)^M exp(k|Im z|), proving polynomial growth,
   temperedness, and holomorphy. Injectivity follows from Fourier inversion or
   the coefficient recovery below. This argument is sound for k>0.

2. **Smooth dyadic interpolation.** The supplied finite-wave approximants obey
   ||p_n-v||_n <= 2^(-n2). The locally finite dyadic partition has qth parameter
   derivatives O(|t|^-q), with active n=log_2(1/|t|)+O(1). Thus its weighted
   approximation error and every fixed derivative are smaller than every power
   of |t|. The extension at zero is indeed smooth and flat in every fixed local
   spatial seminorm. Multiplication by t2 gives the stated second jet.

3. **Density topology.** Strong distribution convergence is uniform on bounded
   sets of smooth exponential tests and their fixed spatial derivatives. Thus
   a strong twice-differentiable density curve would represent the field's
   second derivative. A common C^M-test-function bound for the normalized
   second corrections has a subsequential weak-star limit in (C^M)*, which
   would represent v. These arguments correctly exclude those two stronger
   properties when v is outside the range. M51 deliberately does not assert a
   bound for the unnormalized densities.

4. **Explicit escaping field.** At k=1,
   exp(i sqrt(2) x_1-x_3) solves the Helmholtz equation, because the bilinear
   square of (sqrt(2),0,i) is one. Its exponential growth on the negative
   x_3-axis excludes a distribution-Herglotz representation by item 1. Its
   regular-wave expansion is legitimate: r^l P_l(zeta dot x/r) is harmonic
   when zeta dot zeta=1; geometric bounds on its degree-l coefficients combine
   with the factorial regular-wave bound proved below. Thus the required
   finite approximants really exist.

No defect was found in these four specific arguments. This check does not
certify M51 item 5 or its entire accompanying dependency chain.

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

## 4. General analytic regularization lemmas

These are exact local-field statements, independent of any obstacle or M47.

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

### Lemma 4.2: geometrically bounded coefficients

Assume instead |a_lm|<=CB^l for some finite C,B>0. Put q_l=l log(l+1), with
q_0=0, and

\[
 V(t,z)=\sum_{l,m}a_{lm}e^{-q_l t^2}W_{lm}(z).
 \tag{4.3}
\]

Then V is holomorphic on

\[
 \{t\in\mathbb C: \mathop{\rm Re}(t^2)>-1\}\times\mathbb C^3.
 \tag{4.4}
\]

In particular it is holomorphic on the full strip |Im t|<1 and is real
analytic in the local smooth-field topology for every real t. It has V(0)=v,
and every real t!=0 has a smooth spherical density.

Proof. On a compact subset of (4.4), let delta=1+min Re(t2)>0. Lemma 3.1
bounds the degree-l sum by a constant times

\[
 (2l+1){(BkR)^l\over l!}
                  e^{(1-\delta)l\log(l+1)}.
 \tag{4.5}
\]

Its logarithm is -delta l log l+O(l+log l), using
log(l!)=l log l-l+O(log(l+1)). It is summable. Normal convergence and Cauchy
estimates yield joint holomorphy and all local spatial derivatives. For fixed
nonzero real t the density coefficients are bounded by a constant times
exp(l log B-t2 l log(l+1)); they decrease faster than every power of l.
Lemma 3.2 supplies their smooth sum. QED.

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

## 6. What the supplied actual second correction does and does not establish

The relevant accompanying M47 subsection 4 in M51_COMPLETE gives

\[
 |A_{lm}|\le C H^l,\qquad |B_{lm}|\le C H^l/(l!)^2,
 \qquad v_2=\sum(A_{lm}+iB_{lm})W_{lm}.
 \tag{6.1}
\]

The displayed derivation uses a factorial trace/load bound, fixed-radius
Bessel estimates, a lower bound on the two-radius determinant, and finitely
many exceptional degrees. Algebraically, its bound D_l/l!<=2^l, with
D_l=(2l-1)!!, does give the stated geometric growth. It does **not** give
subexponential coefficients in the sense of (4.1). This report has not audited
all upstream coefficient certificates and Bessel-symbol dependencies, so it
does not promote (6.1) or the physical M47 theorem as an accepted premise.

Conditionally on precisely that supplied geometric coefficient bound,
Lemma 4.2 nevertheless applies, so no subexponential upgrade is necessary.
It gives an analytic pointwise distribution-Herglotz path with the actual v2
as its second jet, and with the exact p_d endpoint if (4.8) is used. Whether
this particular v2 is non-tempered is not needed for the regularization lemma
and is not established here.

There is also an elementary conditional scattering transfer: if a family of
the supplied graphs has uniformly bounded trace-to-far-field maps in the
fixed norms used, changing the incident by O(t4) on a compact containing the
graphs changes each scattered far field by O(t4). This follows directly by
linearity, the trace estimate and the uniform operator bound. Thus an existing
O(t3) difference under the corresponding polynomial incident remains O(t3)
under (4.6) or (4.8). This implication requires the actual graph and operator
hypotheses; it proves neither their continuation to t=1 nor exact equality at
any nonzero parameter.

## 7. Literature, definitions, and applicability boundary

Primary source read locally: J. A. Barcelo, M. Folch-Gabayet, T. Luque,
S. Perez-Esteva and M. C. Vilela, *The Fourier extension operator of
distributions in Sobolev spaces of the sphere and the Helmholtz equation*.
paper_id=BarceloEtAl2020; arXiv_id=2004.01508v1;
theorem_id=equations (21)--(22), with context equation (7), Subsection 1.1.
URL: https://arxiv.org/abs/2004.01508.

The full coefficient statement is: for real orthonormal spherical harmonics
Y_lj on S^(d-1), each sphere distribution has the unique weak-star expansion
sum fhat_lj Y_lj with |fhat_lj|<=C(1+l)^N for some C,N, and conversely every
such polynomially bounded sequence defines a sphere distribution. Smooth
functions have coefficients decreasing faster than every polynomial. Here the
sphere is compact, distributions are the continuous dual of C-infinity, and
pairings with real harmonics match our complex-linear convention.

The article's extension uses exp(-i x dot xi), k=1. Reflection of the density
and the change x -> kx give our plus-sign and fixed-k convention; no obstacle
or original incidence is transformed in this use of notation. The paper uses
"Herglotz" without a qualifier for L2 densities, whereas this report expressly
uses distribution-Herglotz for the full distribution range.

Equations (21)--(22) are background corroboration; Lemmas 3.2--3.3 rederive the
specific coefficient facts used in the counterexample. Corollary 1.11 and its
proof were also read: it identifies distribution extensions by existence of a
polynomially weighted real-space mean-square bound. Its proof passes through
the union of negative Sobolev spaces and Propositions 1.9--1.10. Those weighted
estimates and their dependencies are not used in this proof. None of this
literature supplies a common parameter bound merely from pointwise membership.

Native theorem searches were run for the analytic-family implication and for
the spherical coefficient statement. The first returned arXiv:1503.00995,
Proposition 0.1, which already assumes a distribution-valued holomorphic family.
That stronger premise is exactly what is absent here; its result was not
imported. The remaining results were not close enough to use. The local primary
source above was then downloaded and its relevant definitions, coefficient
statement and corollary proof read. Real search records are in new native
memory, with a concise source log in the owned subdirectory.

## 8. Exact limitation and first open arrow

The new counterexample and regularization lemmas are exact infinite-series
arguments, not numerical observations. They are scoped author-side results
awaiting any controller-requested fresh scoped review. They do not constitute
the original theorem, so the whole-problem proof verifier was not invoked.

The original fixed k,d, coefficient-one plane, full complex far-field equality,
and complete obstacle admissibility requirements remain unchanged. The first
open arrow for this auxiliary route is:

> Analytic auxiliary incident/finite-order matching data -> an exact physical
> pair of distinct admissible obstacles with equal far fields for p_d.

The proved analytic incident endpoint does not supply that arrow. In
particular, neither convergence of an all-order graph construction nor its
admissible continuation to the coefficient-one endpoint has been proved here.

## 9. Reproduction and exposure

Reproduction requires no executable approximation: choose real normalized
spherical harmonics, use the integral definition (3.1), and check the exact
majorants (3.2), (4.5), and coefficient identity (5.4). These prove every new
analytic and distribution assertion without truncation. The only downloaded
file is mathematical primary literature under the new reference directory.

Only new second-pass output/reference/memory/log directories were written.
No old byte was edited; no install, Git, B-device, Goal, publication, or
whole-problem verifier action was performed.

Exposure disclosure: an initial Get-Content -Raw call addressed the entire
supplied M51_COMPLETE.md, and its tool output was truncated. This exposed the
top M51 proof, the explicit escape example, and parts of the accompanying
M47 material beyond the intended bounded range. Subsequent reads were limited
to the first 196 lines and the coefficient/load and entire-split portions
around lines 206--420, plus a heading search. This is history-aware research,
not a blind or full-dependency audit. No running or completed verification
report was used as a mathematical premise.
