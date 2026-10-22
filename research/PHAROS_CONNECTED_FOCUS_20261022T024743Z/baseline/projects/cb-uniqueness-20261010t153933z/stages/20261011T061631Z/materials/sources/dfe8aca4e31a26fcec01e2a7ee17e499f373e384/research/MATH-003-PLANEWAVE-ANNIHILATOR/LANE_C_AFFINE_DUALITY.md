# Lane C — simultaneous affine trace, adjoint, and observability

## Scope and verdict

Let
\[
\Gamma=\partial D,\qquad
\operatorname{dist}(\Gamma,\Sigma)>0,\qquad
\Sigma\Subset X_D,
\]
where \(\Gamma\) and the closed regular wall \(\Sigma\) are \(C^2\).
Write
\[
\Phi_k^\pm(x,y)=\frac{e^{\pm ik|x-y|}}{4\pi|x-y|}.
\]
For source surface \(\Gamma\) and trace surface \(\Lambda\), set
\[
V_{\Lambda\Gamma}^\pm\rho
=\gamma_\Lambda\int_\Gamma\Phi_k^\pm(\,\cdot\,,y)\rho(y)\,dS_y.
\]

```text
LANE_C_FUNCTIONAL_ANALYSIS = ACCEPT
LANE_C_GENERAL_RANGE_EXCLUSION = REJECT
NEW_THEOREMS = NONE
```

The exact remaining obstruction is a fixed-direction dual-radiation
statement at the anti-incident direction \(-d\).

## C1 — native operator and physical affine target

The correct spaces are
\[
X_\Gamma=H^{-1/2}(\Gamma),\qquad
Y_\Gamma=H^{1/2}(\Gamma),\qquad
Y_\Sigma=H^{1/2}(\Sigma),
\]
and
\[
\boxed{
B^+=B^+_{(D,\Sigma)}:X_\Gamma\to Y_\Gamma\oplus Y_\Sigma,
\qquad
B^+\rho=(V_{\Gamma\Gamma}^+\rho,V_{\Sigma\Gamma}^+\rho).
}
\tag{C.1}
\]
At positive separation the cross operator is compact; for smooth surfaces it
is infinitely smoothing.  At \(C^2\), only the Sobolev boundedness and
compactness used below are asserted.

The physical representation is
\[
u=p_d-S_\Gamma^+q_D,
\]
so
\[
\boxed{
V_{\Gamma\Gamma}^+q_D=p_d|_\Gamma,\qquad
u|_\Sigma=p_d|_\Sigma-V_{\Sigma\Gamma}^+q_D.
}
\tag{C.2}
\]
Thus a regular zero wall requires the exact affine membership
\[
(p_d|_\Gamma,p_d|_\Sigma)\in\operatorname{Ran}B^+.
\tag{C.3}
\]

## C2 — resonance quotient and collapse of the apparent coset

Put
\[
V=V_{\Gamma\Gamma}^+,\qquad
T=V_{\Sigma\Gamma}^+,\qquad
N=\ker V,\qquad R=\operatorname{Ran}V.
\]
The diagonal single layer is Fredholm of index zero, so \(N\) is finite
dimensional and \(R\) is closed.

The decisive exterior fact is
\[
\boxed{TN=0.}
\tag{C.4}
\]
Indeed, if \(n\in N\), then \(S_\Gamma^+n\) is outgoing and has zero
Dirichlet trace on \(\Gamma\).  Exterior Dirichlet uniqueness makes it zero
throughout \(X_D\), hence also on \(\Sigma\).

Therefore the resonant solution set \(q_0+N\) of \(Vq=p_d|_\Gamma\) has one
and the same cross trace:
\[
T(q_0+n)=Tq_0.
\tag{C.5}
\]
Resonance supplies no tuning parameter.

The quotient map
\[
\overline V:X_\Gamma/N\longrightarrow R
\]
is a bounded isomorphism.  Since \(T\) annihilates \(N\), it descends to
\(\overline T:X_\Gamma/N\to Y_\Sigma\).  Define
\[
K=\overline T\,\overline V^{-1}:R\to Y_\Sigma.
\tag{C.6}
\]
Then
\[
\boxed{
\operatorname{Ran}B^+
=\{(f,Kf):f\in R\}.
}
\tag{C.7}
\]
This is a closed graph, and \(\ker B^+=N\).

For any representative \(q_0\) with \(Vq_0=p_d|_\Gamma\),
\[
\boxed{
(p_d|_\Gamma,p_d|_\Sigma)\in\operatorname{Ran}B^+
\iff p_d|_\Sigma-Tq_0=0
\iff u|_\Sigma=0.
}
\tag{C.8}
\]
Writing an unconditional \(V^{-1}\) at resonance is forbidden; only
\(\overline V^{-1}\) is used.

This Poisson descent and \(TN=0\) are frozen ROUND027 results.  The graph
notation is a compiler, not a new exclusion theorem.

## C3 — exact graph distance

Let \(f\in R\), \(g\in Y_\Sigma\), and
\[
r=g-Kf.
\]
With the product Hilbert norm,
\[
\boxed{
\operatorname{dist}\big((f,g),\operatorname{Ran}B^+\big)^2
=\left\langle r,(I+KK^*)^{-1}r\right\rangle_{Y_\Sigma}.
}
\tag{C.9}
\]
Consequently
\[
\boxed{
\frac{\|r\|}{\sqrt{1+\|K\|^2}}
\le
\operatorname{dist}\big((f,g),\operatorname{Ran}B^+\big)
\le\|r\|.
}
\tag{C.10}
\]
For the physical target \(r=u|_\Sigma\).  Formula (C.9) constructs an
optimal separator only after that unknown residual is known; using it to
prove \(u|_\Sigma\ne0\) would be circular.

## C4 — outgoing bilinear transpose

Use the no-conjugation Sobolev pairing, written for smooth functions as
\[
[\eta,h]_\Lambda=\int_\Lambda\eta h\,dS.
\]
Kernel symmetry yields
\[
\boxed{
(B^+)^\top(\alpha,\beta)
=V_{\Gamma\Gamma}^+\alpha+V_{\Gamma\Sigma}^+\beta.
}
\tag{C.11}
\]
Hence
\[
\ker(B^+)^\top
=\{(\alpha,\beta):
V_{\Gamma\Gamma}^+\alpha+V_{\Gamma\Sigma}^+\beta=0
\text{ on }\Gamma\}.
\tag{C.12}
\]

This condition defines the combined outgoing potential
\[
Z_{\alpha,\beta}^+
=S_\Gamma^+\alpha+S_\Sigma^+\beta
\tag{C.13}
\]
with zero trace on \(\Gamma\).  It is **not** legitimate to apply exterior
uniqueness through \(\Sigma\): the \(\Sigma\)-layer is a source there.

For every \(\beta\in H^{-1/2}(\Sigma)\), the equation for \(\alpha\) is
solvable on the resonance quotient.  Indeed, for \(n\in N\),
\[
[n,V_{\Gamma\Sigma}^+\beta]_\Gamma
=[Tn,\beta]_\Sigma=0.
\]
Choose a closed complement
\[
X_\Gamma=X_0\oplus N.
\]
The restriction \(V|_{X_0}:X_0\to R\) is a bounded isomorphism; let
\[
G^+=(V|_{X_0})^{-1}:R\to X_0\subset X_\Gamma
\]
be its lifted inverse.  Then a representative density is
\[
\alpha_\beta=-G^+V_{\Gamma\Sigma}^+\beta,
\tag{C.14}
\]
and all other representatives differ from it by \(N\).  Equivalently,
\([\alpha_\beta]=-\overline V^{-1}V_{\Gamma\Sigma}^+\beta\) in
\(X_\Gamma/N\).  This distinction prevents a coset from being used as a
layer density.

With
\[
Z_{\alpha,\beta}^+(x)
=\frac{e^{ikr}}r
\left(Z_{\alpha,\beta}^{+,\infty}(\widehat x)+O(r^{-1})\right),
\]
the coefficient-one target pairing is
\[
\boxed{
[\alpha,p_d]_\Gamma+[\beta,p_d]_\Sigma
=4\pi Z_{\alpha,\beta}^{+,\infty}(-d).
}
\tag{C.15}
\]
The sign of the direction follows from
\(e^{-ik(-d)\cdot y}=e^{ikd\cdot y}=p_d(y)\).

Closed range and Hahn–Banach therefore give
\[
\boxed{
(p_d|_\Gamma,p_d|_\Sigma)\notin\operatorname{Ran}B^+
\iff
\exists(\alpha,\beta)\in\ker(B^+)^\top:
Z_{\alpha,\beta}^{+,\infty}(-d)\ne0.
}
\tag{C.16}
\]

## C5 — incoming Hilbert anti-dual

With first-slot-linear sesquilinear pairing
\[
\langle h,\alpha\rangle_\Lambda
=\int_\Lambda h\,\overline\alpha\,dS,
\]
the pivot Sobolev adjoint uses the incoming kernel:
\[
\boxed{
(B_+^*)_{\rm ad}(\alpha,\beta)
=V_{\Gamma\Gamma}^-\alpha+V_{\Gamma\Sigma}^-\beta.
}
\tag{C.17}
\]
Let
\[
Z_{\alpha,\beta}^-
=S_\Gamma^-\alpha+S_\Sigma^-\beta
=\frac{e^{-ikr}}r
\left(Z_{\alpha,\beta}^{-,\infty}(\widehat x)+O(r^{-1})\right).
\]
Then
\[
\boxed{
\langle p_d,\alpha\rangle_\Gamma
+\langle p_d,\beta\rangle_\Sigma
=4\pi\overline{Z_{\alpha,\beta}^{-,\infty}(-d)}.
}
\tag{C.18}
\]
Equations (C.16) and (C.18) are the same separator criterion under
conjugation.  The required point is the anti-incident direction \(-d\), not
the optical forward direction \(d\).

## C6 — attempt to construct the dual from annihilated fields

The outgoing fields \(A_bu\) fail as transpose-kernel elements at the first
trace:
\[
A_bu|_\Gamma=(b\cdot\nu_D)q_D\ne0
\tag{C.19}
\]
in general.  Correcting this trace by the ordinary outgoing exterior
Dirichlet solution cancels \(A_bu\) identically.  Introducing a
\(\Sigma\)-source can avoid that cancellation, but then choosing its density
is exactly the unknown cross-wall dual problem.

At the required direction,
\[
(P_du)^\infty(-d)=-2ikd\,f(-d),\qquad
(L_du)^\infty(-d)=-2ikf(-d),\qquad
(L_au)^\infty(-d)=0
\tag{C.20}
\]
for \(a\perp d\).  No frozen theorem says \(f(-d)\ne0\) for every smooth
obstacle.  The optical theorem controls \(f(d)\), not \(f(-d)\).

Most importantly, the annihilator Gramian is a full-aperture quadratic norm:
\[
\int_{\mathbb S^2}
|b\cdot(\widehat x-d)|^2|f|^2.
\]
The separator is a linear, fixed-direction value of a *different combined
field*.  Positivity of the first cannot imply the second without a new
intertwining theorem.

## C7 — exact PDE test of the Gramian-to-sample inference

For concentric spheres about the \(d\)-axis, take a nonaxisymmetric spherical
harmonic density \(Y_{\ell m}\), \(m\ne0\), on \(\Sigma\), in the standard
complex orthonormal basis, and choose the
\(\Gamma\)-density by (C.14) so that the combined outgoing potential has zero
trace on \(\Gamma\).  Away from the discrete nonradiating radii its far field
is a nonzero multiple of \(Y_{\ell m}\).  Hence
\[
\|Z^{+,\infty}\|_2>0,\qquad
Z^{+,\infty}(-d)=0.
\tag{C.21}
\]
This exact PDE model refutes the abstract implication
“positive full-aperture radiation norm implies the required target sample.”
It does not show that *every* dual mode has zero sample and therefore does
not construct a physical pocket.

## C8 — sphere and other geometry scopes

### Concentric sphere

For \(D=B_a\), \(\Sigma=\partial B_b\), \(0<a<b\), spherical-harmonic
diagonalization gives the residual
\[
r_{\ell m}
=4\pi i^\ell \overline{Y_{\ell m}(d)}
\left[
j_\ell(kb)
-j_\ell(ka)\frac{h_\ell^{(1)}(kb)}{h_\ell^{(1)}(ka)}
\right].
\tag{C.22}
\]
If \(j_\ell(ka)=0\), the resonant direction has zero exterior cross trace,
so the residual is simply the target coefficient at \(b\).
The large-\(\ell\) ratio
\[
\frac{j_\ell(z)}{h_\ell^{(1)}(z)}
\sim
i\frac{z^{2\ell+1}}
{(2\ell+1)!!(2\ell-1)!!}
\tag{C.23}
\]
shows that (C.22) cannot vanish for every sufficiently large \(\ell,m\) at
two distinct radii.  Thus a sound-soft sphere has no second concentric
spherical zero wall.  This is the frozen MATH-001 spherical exclusion
rewritten as a dual range certificate, not a new theorem.

### Analytic strictly convex

All graph and dual formulas apply.  Analyticity supplies local Cauchy-jet
recursion but no nonzero \(-d\) dual sample.  General exclusion remains open.

### Smooth strictly convex

Convexity signs real Rellich terms, while the fixed-\(k\) imaginary flux
retains phase.  No general range exclusion follows.

### General \(C^2\) separated wall

The quotient, closed graph, and dual criteria apply exactly.  They decide
membership only after the residual or a separator is known.

### Exposed open patch

Replace \(H^{1/2}(\Sigma)\) by the restriction/quotient trace space on the
patch and use supported dual densities.  This tests a nodal patch, not a
closed pocket, and carries localization edge terms in Lane B.

### Strict nesting and nonnested topology

The proof \(TN=0\) uses only \(\Sigma\subset X_D\) and positive separation.
It is insensitive to nesting.  The geometric fill-in and connected-exterior
requirements must still be checked before turning a wall into a competing
obstacle.

### Touching or singular pockets

When walls touch, off-diagonal smoothing and the separated operator must be
re-audited.  A merely capacitary pocket has no global
\(H^{\pm1/2}(\partial G)\) wall space and lies outside this lane.

## C9 — proof-plan audit

1. **Resonance quotient plus graph:** ACCEPT.  It proves (C.4)–(C.10) but no
   target exclusion.
2. **Outgoing/incoming Hahn–Banach:** ACCEPT as the exact criterion
   (C.16)/(C.18); circular if invoked before proving nonmembership.
3. **Annihilated outgoing field as a dual source:** REJECT at (C.19), and
   again at the uncontrolled anti-incident value (C.20).
4. **Positive weighted Gramian as a separator:** REJECT by the exact
   spherical-harmonic test (C.21).
5. **Concentric spherical dual:** ACCEPT only for that frozen subclass.

## C10 — forbidden-argument audit

- No homogeneous kernel decides the affine range; in fact \(TN=0\).
- No unconditional inverse of \(V\) is written at resonance.
- No field is continued through the \(\Sigma\)-source.
- The physical \(q_D\) is never replaced by an arbitrary density.
- A positive radiation norm is not confused with fixed-direction evaluation.
- Patch, closed-wall, touching, and capacitary scopes remain separate.

## Overlap and first unproved implication

ROUND027 already proves cross-wall Poisson descent, \(TN=0\), and the
coefficient-one Schur residual.  ROUND026 already separates radiation
Gramian positivity from the affine cross-wall gate.  MATH-001 supplies the
spherical exclusion and D1; MATH-002's generalized-incidence model cannot
enter the singleton step.  The present formulas are a Hahn–Banach/backscatter
compiler for those frozen facts.

Define
\[
\mathcal Z^-_{\Gamma,\Sigma}
=\left\{
S_\Gamma^-\alpha+S_\Sigma^-\beta:
V_{\Gamma\Gamma}^-\alpha+
V_{\Gamma\Sigma}^-\beta=0
\right\}.
\]
The first unproved implication is
\[
\boxed{
\Sigma\text{ an admissible distinct separated regular candidate surface}
\Longrightarrow
\exists Z^-\in\mathcal Z^-_{\Gamma,\Sigma}
\text{ with }Z^{-,\infty}(-d)\ne0.
}
\tag{C.24}
\]
The candidate-surface hypothesis does not impose \(u|_\Sigma=0\); (C.24)
would exclude that second trace.  Equivalently, it is the general
coefficient-one affine range exclusion (C.16).  Neither annihilation, force
positivity, Ward identities, the real radiation Gramian, nor frequency
crossing proves (C.24).
