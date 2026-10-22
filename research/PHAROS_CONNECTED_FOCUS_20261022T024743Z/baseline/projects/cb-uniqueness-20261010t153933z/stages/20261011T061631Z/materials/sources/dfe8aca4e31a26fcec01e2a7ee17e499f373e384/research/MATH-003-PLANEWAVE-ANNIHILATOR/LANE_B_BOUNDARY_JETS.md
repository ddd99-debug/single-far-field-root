# Lane B — boundary jets, phase current, and wall traction

## Isolated setup and convention

Let \(\Sigma\Subset X_D\) be a relatively open \(C^2\) hypersurface on which
the physical total field \(u\) vanishes.  Choose a unit normal \(\nu\), put

\[
q=\partial_\nu u,\qquad
B\tau=\nabla_\tau\nu,\qquad
\mathrm{II}(\tau,\eta)=\langle B\tau,\eta\rangle,\qquad
H=\operatorname{tr}B.
\tag{B.1}
\]

Thus an outward sphere of radius \(R\) has
\(B=R^{-1}I\) and \(H=2/R\).  Define

\[
j_q=\operatorname{Im}(\overline q\,\nabla_\Sigma q).
\tag{B.2}
\]

Away from zeros of \(q=\rho e^{i\phi}\),
\(j_q=\rho^2\nabla_\Sigma\phi\).  MATH-001 D1 requires the phase variation
to be retained; it does not sign \(j_q\).

```text
LANE_B_VERDICT = CHECKPOINT
LANE_B_SIGN_CLOSURE = REJECTED
NEW_THEOREMS = NONE
```

## B1 — base Dirichlet Hessian

Since \(u|_\Sigma=0\),
\[
\nabla u=q\nu.
\tag{B.3}
\]
For tangential \(\tau,\eta\), differentiating the zero trace and (B.3) gives
\[
\boxed{
\nabla^2u(\tau,\eta)=q\,\mathrm{II}(\tau,\eta),
\qquad
\nabla^2u(\nu,\tau)=\tau q.
}
\tag{B.4}
\]
The Helmholtz equation on the wall gives
\[
\boxed{\partial_\nu^2u=-Hq.}
\tag{B.5}
\]
These signs can be checked on a radial function vanishing on an outward
sphere.

## B2 — complete first jets of every annihilator

For real \(b\), let
\[
A_b=b\cdot\nabla-ik(b\cdot d),\qquad
\gamma_b=b\cdot\nu,\qquad b_T=b-\gamma_b\nu.
\]
Equations (B.3)–(B.5) give
\[
\boxed{
A_bu=\gamma_bq,
}
\tag{B.6}
\]
\[
\boxed{
\nabla_\Sigma(A_bu)
=\gamma_b\nabla_\Sigma q+qBb_T,
}
\tag{B.7}
\]
\[
\boxed{
\partial_\nu(A_bu)
=b_T\cdot\nabla_\Sigma q-H\gamma_bq-ik(b\cdot d)q.
}
\tag{B.8}
\]
Thus the full Cauchy jet contains \(q,\nabla_\Sigma q,B,H\), and the normal
and tangential projections of \(b\).

For \(b=d\), with
\(\alpha=d\cdot\nu\), \(d_T=d-\alpha\nu\),
\[
\boxed{
L_du=\alpha q,\quad
\nabla_\Sigma L_du=\alpha\nabla_\Sigma q+qBd_T,\quad
\partial_\nu L_du=d_T\cdot\nabla_\Sigma q-H\alpha q-ikq.
}
\tag{B.9}
\]
For a transverse \(a\perp d\), with
\(\beta=a\cdot\nu\),
\[
\boxed{
L_au=\beta q,\quad
\nabla_\Sigma L_au=\beta\nabla_\Sigma q+qBa_T,\quad
\partial_\nu L_au=a_T\cdot\nabla_\Sigma q-H\beta q.
}
\tag{B.10}
\]

For the vector \(W=P_du\),
\[
\boxed{
W=q\nu,\qquad
D_\tau W=(\tau q)\nu+qB\tau,
}
\tag{B.11}
\]
\[
\boxed{
\partial_\nu W=\nabla_\Sigma q-Hq\nu-ikqd.
}
\tag{B.12}
\]
In particular,
\[
|\nabla_\Sigma W|_F^2
=|\nabla_\Sigma q|^2+|q|^2|B|_F^2.
\tag{B.13}
\]

If \(\Sigma\) and \(q\) have one further classical derivative, the Helmholtz
equation for \(A_bu\) also gives
\[
\boxed{
\partial_\nu^2(A_bu)
=-H\,\partial_\nu(A_bu)-\Delta_\Sigma(\gamma_bq)
-k^2\gamma_bq.
}
\tag{B.14}
\]

## B3 — scalar imaginary flux and its full polarization

From (B.6) and (B.8),
\[
\boxed{
\operatorname{Im}
\left(\overline{A_bu}\,\partial_\nu A_bu\right)
=\gamma_b\,b_T\cdot j_q
-k(b\cdot d)\gamma_b|q|^2.
}
\tag{B.15}
\]
Curvature has disappeared because \(-H\gamma_b^2|q|^2\) is real.

Polarizing over real \(b,c\), set
\[
\begin{aligned}
\mathcal J(b,c)=\frac12\{&
\gamma_b\,c_T\cdot j_q
+\gamma_c\,b_T\cdot j_q\\
&-k[(c\cdot d)\gamma_b+(b\cdot d)\gamma_c]|q|^2\}.
\end{aligned}
\tag{B.16}
\]

On the obstacle,
\[
\boxed{
\int_{\partial D}\mathcal J(b,c)\,dS
=k^3\int_{\mathbb S^2}
[b\cdot(\widehat x-d)]
[c\cdot(\widehat x-d)]|f|^2\,dS.
}
\tag{B.17}
\]
On an isolated closed pocket wall \(\Sigma=\partial G\), with
\(\overline G\Subset X_D\) and \(\nu\) outward from \(G\),
\[
\boxed{
\int_\Sigma\mathcal J(b,c)\,dS=0.
}
\tag{B.18}
\]
If instead \(\Sigma=\partial G\) strictly encloses \(D\), Green's identity
on the shell \(G\setminus\overline D\) gives
\[
\boxed{
\int_\Sigma\mathcal J(b,c)\,dS
-\int_{\partial D}\mathcal J(b,c)\,dS=0.
}
\tag{B.18N}
\]

In matrix form these are
\[
\boxed{
\int_{\partial D}
\left[
\operatorname{sym}(\nu\otimes j_q)
-k|q|^2\operatorname{sym}(\nu\otimes d)
\right]dS
=k^3\int_{\mathbb S^2}
(\widehat x-d)\otimes(\widehat x-d)|f|^2\,dS,
}
\tag{B.19}
\]
The identical left side is the zero matrix on an isolated source-free
pocket wall.  On a strictly nested outer wall it equals the positive
obstacle matrix by (B.18N).

The obstacle matrix is positive definite for nonzero sound-soft scattering.
The isolated-pocket zero and the nested positive balance are both compatible
with phase-current cancellations.  Neither transfers a pointwise sign for
the outer Neumann trace or constructs an affine separator.

## B4 — vector flux, real energy, and frozen Ward content

Equations (B.11)–(B.12) give the exact contractions
\[
\boxed{
\overline W\cdot\partial_\nu W
=-H|q|^2-ik(d\cdot\nu)|q|^2.
}
\tag{B.20}
\]
Therefore, on an isolated closed pocket with
\(\overline G\Subset X_D\),
\[
\boxed{
\int_\Sigma(d\cdot\nu)|q|^2\,dS=0,
}
\tag{B.21}
\]
\[
\boxed{
\int_G\left(|\nabla W|_F^2-k^2|W|^2\right)dx
=-\int_\Sigma H|q|^2\,dS.
}
\tag{B.22}
\]
Equation (B.21) is the \(d\)-projection of the frozen ROUND009 translation
Ward identity.  Even when \(H>0\), (B.22) is not a contradiction because the
interior Helmholtz quadratic form is indefinite at an eigenfrequency.

On the obstacle,
\[
\boxed{
-\int_{\partial D}(d\cdot\nu_D)|q_D|^2\,dS
=\|W^\infty\|_2^2
=-2d\cdot P_D>0,
}
\tag{B.23}
\]
which is exactly the axial \(d\)-component of the frozen radiation-force
cone.

For a strictly nested outer zero wall, the shell counterpart is
\[
\boxed{
-\int_\Sigma(d\cdot\nu_G)|q|^2\,dS
=\|W^\infty\|_2^2=-2d\cdot P_D>0.
}
\tag{B.23N}
\]
This integrated equality is not a local sign or a two-surface observability
estimate.

For \(L_d\) and \(L_a\), the isolated closed-pocket identities are
\[
\int_\Sigma
\alpha\,d_T\cdot j_q\,dS
=k\int_\Sigma\alpha|q|^2\,dS=0,
\tag{B.24}
\]
\[
\int_\Sigma
\beta\,a_T\cdot j_q\,dS=0.
\tag{B.25}
\]
The second equality in (B.24) uses the frozen translation Ward identity.
These are phase-current polarizations of that Ward family, not sign
conditions.

## B5 — real scalar curvature identity

The real part of the scalar boundary product is
\[
\operatorname{Re}
\left(\overline{A_bu}\,\partial_\nu A_bu\right)
=\frac{\gamma_b}{2}b_T\cdot\nabla_\Sigma|q|^2
-H\gamma_b^2|q|^2.
\tag{B.26}
\]
On a closed wall,
\[
\operatorname{div}_\Sigma(\gamma_bb_T)
=\mathrm{II}(b_T,b_T)-H\gamma_b^2.
\]
Hence
\[
\boxed{
\operatorname{Re}\int_\Sigma
\overline{A_bu}\,\partial_\nu A_bu\,dS
=-\frac12\int_\Sigma
\left[\mathrm{II}(b_T,b_T)+H\gamma_b^2\right]|q|^2\,dS.
}
\tag{B.27}
\]

If the wall is strictly convex in this convention, the right side is
strictly negative for \(b\ne0\), because \(q\) cannot vanish on an open wall
patch without Cauchy uniqueness.  When
\(\Sigma=\partial G,\overline G\Subset X_D\), this merely fixes the sign of
an indefinite interior energy and does not exclude the wall.  For weak
convexity, equality requires \(q\) to be supported where
\(\mathrm{II}(b_T,b_T)+H\gamma_b^2=0\); flat directions can permit it.

## B6 — exact componentwise stress traction of \(P_du\)

For the vector field \(W=P_du\), sum the half-normalized scalar Helmholtz
stresses:
\[
\mathbb T[W]_{ij}
=\operatorname{Re}
\left(\partial_iW\cdot\overline{\partial_jW}\right)
-\frac12\left(|\nabla W|_F^2-k^2|W|^2\right)\delta_{ij}.
\tag{B.28}
\]
MATH-002 uses the doubled convention without the factor \(1/2\).
Consequently \(2\mathbb T[W]\), not \(\mathbb T[W]\), is the direct
componentwise extension of that earlier normalization.  This convention
sentence prevents a factor-two comparison error.
Put
\[
\alpha=d\cdot\nu,\qquad d_T=d-\alpha\nu.
\]
Substitution of (B.11)–(B.13) gives
\[
\boxed{
\begin{aligned}
\mathbb T[W]\nu
=\{&
k^2|q|^2-k\,d_T\cdot j_q
+\tfrac12(H^2-|B|_F^2)|q|^2\}\nu\\
&+\tfrac12(B-HI)\nabla_\Sigma|q|^2
-k\alpha j_q.
\end{aligned}
}
\tag{B.29}
\]
For principal curvatures \(\kappa_1,\kappa_2\),
\[
H^2-|B|_F^2=2\kappa_1\kappa_2.
\]
Even on a strictly convex wall, (B.29) is not sign-definite because both
normal and tangential components retain \(j_q\).  MATH-002's original-field
stress traction is phase-blind; applying stress after annihilation does not
restore a usable sign.

## B7 — geometry-by-geometry sign audit

### Strictly convex

The real scalar flux (B.27) is negative, but its volume partner is
indefinite.  The radiating imaginary flux (B.15) has no curvature term.
The phase terms in (B.15) and (B.29) can have either sign.

### Star-shaped

Star-shapedness controls
\((x-x_0)\cdot\nu\), while annihilation produces \(d\cdot\nu\).
Every closed \(C^1\) wall has points with \(d\cdot\nu>0\) and
\(d\cdot\nu<0\).  Pohozaev positivity belongs to the dilation Ward identity
and, in the nested physical problem, its positive mass is tied to the frozen
frequency-jet obstruction.

### Strictly nested walls

Shell Green identities carry a minus sign on the inner boundary and a plus
sign on the outer boundary.  Thus (B.18N) exactly transfers the integrated
obstacle Gramian to the outer wall, and (B.23N) transfers its axial
component.  It does not transfer a local Neumann sign.  ROUND024 gives a
phase crossing for the exact concentric transfer, not a general
nested-wall phase gap.

### Graph-like patch

On a patch where \(\alpha=d\cdot\nu\ge c>0\), write
\(q=\rho e^{i\phi}\).  The \(L_d\) flux density becomes
\[
\alpha\rho^2(d_T\cdot\nabla_\Sigma\phi-k).
\tag{B.30}
\]
D1 says \(\phi\) is not locally constant modulo \(\pi\); it gives neither
\(d_T\cdot\nabla_\Sigma\phi\ge k\) nor the reverse.  A patch also introduces
edge terms, so the closed-wall zero flux cannot be localized without extra
data.

### Nonnested topology

The local jets are unchanged.  A global flux requires each complete reduced
boundary with its own outward normal.  Handles, multiple components, and
ownership seams supply no sign and do not authorize double counting.

## B8 — exact local countertests

### Strictly convex radial wall

For \(u(x)=j_0(k|x|)\) on \(G=B_{\pi/k}\), \(q\) is real constant on the
wall, \(j_q=0\), \(B=R^{-1}I\), and \(H=2/R\).  Equations (B.21) and (B.22)
hold exactly, and strict convexity gives no contradiction.  This is not a
physical singleton pocket because it fails D1; it tests only the wall logic.

### Analytic phase-twisting flat wall

For \(0<\zeta<k\), \(\lambda=(k^2-\zeta^2)^{1/2}\),
\[
v(x)=e^{i\zeta x_1}\frac{\sin(\lambda x_3)}{\lambda}
\]
has zero wall \(x_3=0\), \(q=e^{i\zeta x_1}\), and \(B=H=0\).
Then \(j_q=\zeta e_1\), and (B.15) assumes either sign as \(b,d\) vary.
This exact local Helmholtz model is neither closed nor outgoing; it refutes
only a local sign inference.

### Complex spherical/toroidal modes

The exact modes in Lane D have rotating phase and satisfy all interior flux
balances.  They fail coefficient-one provenance, so they cannot refute the
target, but they show that phase twisting and zero pocket flux are compatible.

## B9 — regularity and boundary-type firewall

| scope | legitimate statements |
|---|---|
| relatively open \(C^1\) nodal wall | (B.3) and first traces (B.6) |
| \(C^2\) wall inside the analytic physical exterior | (B.4)–(B.13), pointwise flux, and closed-wall Green identities if the wall is complete |
| \(C^3\) or equivalent Sobolev regularity | second normal jet (B.14) |
| analytic wall | recursive jets; no automatic sign or coefficient-one provenance |
| open/exposed collision patch | local jets only; surface integration has edge terms |
| separated closed surface | pointwise jets, surface integrations, and Lane C's cross-trace operator |
| source-free pocket \(\Sigma=\partial G,\overline G\Subset X_D\) | the isolated-pocket Green/energy identities (B.18), (B.21)–(B.22), and (B.24)–(B.25) |
| surface strictly enclosing \(D\) | shell balances (B.18N) and (B.23N), with the obstacle boundary included |
| touching/collision wall | separated smoothing fails and source-wall continuation remains forbidden |
| finite-perimeter pocket | only frozen reduced-boundary Ward/stress statements when normal traces exist |
| merely \(u|_G\in H_0^1(G)\) capacitary pocket | no classical \(\nu,q,B,H,j_q\), or flux formula |

## B10 — predecessor and novelty classification

- The base Hessian identities (B.4)–(B.5) are exactly ROUND024 (3.7):
  `FROZEN`.
- The vector imaginary flux (B.21)–(B.23N) is exactly ROUND009 translation
  Ward plus the axial \(d\)-component of the radiation-force cone:
  `FROZEN`.
- The phase-current matrix (B.19) is the polarization of the already measured
  translation-derivative Gramian: `REPACKAGING`.
- The annihilator jets and (B.27) are corollaries of the frozen ROUND024
  base Hessian and Green–Rellich calculus: `COROLLARY`.
- ROUND024's concentric phase crossing does not become a general sign.
- ROUND026's real-density radiation Gramian and positive frequency crossing
  are different positive objects and do not couple the two walls.
- MATH-001 D1 forbids constant wall phase but supplies no quantitative phase
  gradient.
- MATH-002 stress traction discards phase, while C1–C5 remain conditional
  slice corollaries and are not strengthened here.
- The half-normalized transformed stress (B.29) is a direct componentwise
  corollary of the doubled MATH-002 stress convention and frozen ROUND024
  wall jet: `COROLLARY`.

## First blocker

```text
FIRST_UNPROVED_IMPLICATION = the positive obstacle annihilator Gramian controls a sign-definite norm or affine residual of the unknown pocket-wall trace
```

No Green, curvature, convexity, phase, or nesting identity in this lane
provides that two-surface observability inequality.
