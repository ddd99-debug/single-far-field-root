# Physical boundary phase: definitions, dependencies, and proof

## Scope and audit state

This proof establishes exactly the two claims in STATEMENT.md. It is fresh author-side reasoning from this helper. No proof verifier, Lean build, or axiom audit was run. It does not assert alternative A or B of the original problem. The bounds below are analytic inequalities, not a finite-mode approximation or a floating-point certificate.

## Imported elementary facts and their precise use

1. Constant-coefficient elliptic regularity and unique continuation: a distributional solution of (Δ+k²)w=0 on an open subset of R³ is smooth and real analytic; if it vanishes on a nonempty open set of a connected domain, it vanishes throughout that domain. The zero extension used below is shown distributionally to solve this same equation.
2. Smooth sound-soft scattering regularity and far-field decay: for a bounded C-infinity obstacle and smooth incident wave, its physical solution is smooth up to the boundary on the exterior side, and its outgoing scattered field satisfies u^s(x)=O(|x|^{-1}) uniformly in direction. These are the standard physical solution properties instantiated at the original k,d. Connected exterior is used for unique continuation. No claim of simple spectrum is made.
3. Spherical-function identities used below are stated in full. The primary source is NIST DLMF, paper_id=NIST_DLMF_Chapter10, arXiv_id=not applicable. Equation identifiers: 10.47.1, 10.49.1, 10.49.6, 10.50.1, 10.60.7. Sources: https://dlmf.nist.gov/10.47, https://dlmf.nist.gov/10.49, https://dlmf.nist.gov/10.50, https://dlmf.nist.gov/10.60. Definitions and the exact formulas were read in their spherical, unmodified-function context. The superscript (1) selects outgoing h=j+iy for the e^{-iωt} convention and e^{ikr} Sommerfeld sign used here.

## Lemma: boundary Cauchy zero implies exterior zero

Let P be a relatively open C-infinity patch of ∂D. Suppose a real-valued smooth exterior Helmholtz solution w has w=∂νw=0 on P. In a small ball centered on P that meets no other boundary component, extend w by zero into D. For a compactly supported test function in this ball, Green integration on the exterior side gives no boundary terms: both the value and the normal derivative vanish. The extension therefore solves (Δ+k²)w=0 distributionally in the ball. It is analytic there and is zero on the interior part of the ball, so it is zero in the entire ball. Unique continuation in connected G_D gives w=0 throughout G_D.

## Lemma: physical boundary phase is nowhere locally constant

Suppose Im(e^{-iθ}q_D)=0 on a nonempty patch P. The real function w=Im(e^{-iθ}U_D) solves the Helmholtz equation in G_D. It has zero Dirichlet trace because U_D=0 on ∂D and zero normal derivative on P by the supposition. The preceding lemma gives w=0 in G_D.

For all sufficiently large t the point t d belongs to G_D, and

\[
w(td)=\sin(kt-\theta)+O(t^{-1}).
\]

Choose t_n=(θ+π/2+2πn)/k>0. Then t_n→∞ but w(t_n d)=1+O(t_n^{-1}), contradicting w=0. The coefficient one of the incident wave is used here without renormalization. This proves Claim 1.

## Spherical definitions and identities

Let P_l be the real Legendre polynomial normalized by P_l(1)=1, and let j_l,y_l be the real spherical Bessel solutions of

\[
t^2 v''+2tv'+(t^2-l(l+1))v=0.
\]

Set h_l=h_l^{(1)}=j_l+i y_l. For integer l≥0 and real t>0,

\[
h_l(t)=\frac{(-i)^{l+1}e^{it}}t
 \sum_{m=0}^l \frac{(l+m)!}{2^m m!(l-m)!}\left(\frac{i}{t}\right)^m,
\tag{1}
\]

\[
j_l(t)y_l'(t)-j_l'(t)y_l(t)=t^{-2},
\quad
j_l(t)h_l'(t)-j_l'(t)h_l(t)=i t^{-2},
\tag{2}
\]

and, for real r and μ∈[-1,1],

\[
e^{ir\mu}=\sum_{l=0}^\infty (2l+1)i^l j_l(r)P_l(\mu).
\tag{3}
\]

The normalizations in (1) give h_0(t)=-i e^{it}/t. Formula (1) can also be checked directly by inserting the finite polynomial times e^{it}/t into the displayed ODE: consecutive coefficients satisfy the resulting two-term recursion. Formula (2) follows from the ODE's Wronskian equation W'=-2W/t and the small-t regular/singular normalizations. Formula (3) follows by Legendre projection of the plane wave (or Rodrigues' formula followed by integration by parts). Thus the formulas use exactly spherical radial solutions in R³, not cylindrical Bessel functions or modified Helmholtz solutions. For real t>0, (2) implies h_l(t)≠0, since a zero would make the real functions j_l,y_l both zero.

## Lemma: the exact physical sphere derivative

Let t=ka, r=|x| and μ=x·d/r. Rotational invariance around d and uniqueness make U_{B_a} axisymmetric. Each Legendre coefficient of the scattered field solves the outgoing radial ODE. Its value on r=a is minus the corresponding coefficient of the incident plane wave from (3). Consequently the coefficient of P_l in U_{B_a} is exactly

\[
(2l+1)i^l\left[j_l(kr)-\frac{j_l(t)}{h_l(t)}h_l(kr)\right].
\]

Taking the radial derivative at r=a coefficient by coefficient and applying (2) gives the Legendre coefficient of q=∂_rU_{B_a}|_{r=a}:

\[
 -\frac{i k}{t^2}\frac{(2l+1)i^l}{h_l(t)}.
\]

It follows that

\[
a q(\mu)=-\frac{i}{t}\sum_{l=0}^\infty
 \frac{(2l+1)i^l}{h_l(t)}P_l(\mu).
\tag{4}
\]

For rigor this calculation can be done on each Legendre projection of the actual smooth physical field, before summing. The bound below proves absolute uniform convergence of (4); its sum therefore has exactly those coefficients and equals the smooth q by completeness of Legendre polynomials. No unjustified differentiated infinite series is needed. The l=0 term is e^{-it}.

## Lemma: an exact uniform tail bound

Write A_{lm}=(l+m)!/[2^m m!(l-m)!]. The modulus of the highest inverse power term in the polynomial of (1) is

\[
A_{ll}t^{-l}=(2l-1)!!\,t^{-l}.
\]

For 1≤j≤l, the ratio of the modulus of the term with m=l-j to the leading term is

\[
\frac{A_{l,l-j}t^j}{A_{ll}}
=\frac{(2t)^j}{j!}\prod_{r=0}^{j-1}\frac{l-r}{2l-r}
\le\frac{t^j}{j!}.
\]

Thus the triangle inequality, used in the lower-bound direction, yields

\[
|h_l(t)|\ge (2-e^t)\frac{(2l-1)!!}{t^{l+1}}.
\]

When 0<t≤1/10, the elementary power-series estimate e^t≤(1-t)^{-1}≤10/9 gives

\[
\frac1{|h_l(t)|}\le\frac98\frac{t^{l+1}}{(2l-1)!!}.
\tag{5}
\]

The convention is (-1)!!=1. The case l=0 is also consistent with this bound. Since |P_l(μ)|≤1 for μ∈[-1,1] and (2l-1)!!≥l!, the nonzero-mode tail of (4) satisfies

\[
\begin{aligned}
|a q(\mu)-e^{-it}|
&\le\frac98\sum_{l\ge1}\frac{(2l+1)t^l}{(2l-1)!!}\\
&\le\frac98\sum_{l\ge1}\frac{(2l+1)t^l}{l!}
=\frac98\big((2t+1)e^t-1\big)\\
&\le\frac98\left(\frac65\frac{10}9-1\right)
=\frac38.
\end{aligned}
\tag{6}
\]

The same summable bound proves the uniform convergence needed for (4). The inequality |P_l|≤1 follows, for example, from its integral representation on [-1,1], whose integrand has modulus at most one; no angular truncation is involved.

## Main theorem: the two claims in STATEMENT.md

Claim 1 was proved by boundary Cauchy uniqueness and the exact coefficient-one far field. For Claim 2 apply (6) and multiply by the unit complex number e^{it}; this gives

\[
\operatorname{Re}(e^{it}a q(\mu))\ge1-\frac38=\frac58>0.
\]

Therefore e^{it}a q has image in the open right half-plane. Its principal argument is a smooth real function, so θ(μ)=Arg(e^{it}a q(μ))-t is a global real phase lift of q. The integral of its differential over every closed boundary loop is zero. This is the claimed absence of boundary winding. The obstacle is a ball at the original physical wavenumber k, with any radius a≤1/(10k); the direction d remains unchanged and no amplitude is rescaled.

## First unresolved implication for the original endpoint

The original physical assumptions have not been shown to exclude a bounded discrepancy chamber whose current contains a loop γ on which (2π)^{-1}∮γ Im(dU/U) is a nonzero integer. The present theorem gives no such exclusion and no distinct equal-far-field obstacle pair.

## Reproducibility

Check the two Cauchy traces in the first proof; derive the ray contradiction along t_n d; inspect equations (1)–(4) with the stated Wronskian sign; check the finite factorial ratio and rational bounds in (5)–(6). No executable artifact, floating-point computation, or package is needed.
