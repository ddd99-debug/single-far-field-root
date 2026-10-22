# G-001 UCP component — complete derivation

This file proves both the interior regularity used by the Rellich component
and the connected-domain unique-continuation step.  No boundary UCP,
obstacle-boundary analyticity, or external theorem is invoked.

## AN-SELF-001: local analyticity of Helmholtz solutions

### Statement

Let `\(\Omega\subset\mathbb R^3\)` be open, let `\(k>0\)`, and let
`\(u\in\mathcal D'(\Omega;\mathbb C)\)` satisfy

\[
(\Delta+k^2)u=0
\quad\text{in }\mathcal D'(\Omega).
\tag{A1}
\]

Then `\(u\)` is represented by a complex-valued real-analytic function on
`\(\Omega\)`.  In particular, an `\(H^1_{\mathrm{loc}}\)` solution is
smooth in the interior.

### Step 1: the fundamental distribution

For `\(x\ne0\)` define

\[
\Phi_k(x):=\frac{e^{ik|x|}}{4\pi|x|}.
\tag{A2}
\]

Direct radial differentiation gives
`\((\Delta+k^2)\Phi_k=0\)` away from the origin.  Near the origin,
`\(\Phi_k=(4\pi|x|)^{-1}+O(1)\)` and
`\(\partial_r\Phi_k=-(4\pi r^2)^{-1}+O(1)\)`.  Applying the divergence
theorem outside a ball of radius `\(\varepsilon\)` and then letting
`\(\varepsilon\downarrow0\)` gives the flux

\[
\int_{\partial B_\varepsilon}\partial_r\Phi_k\,dS
\longrightarrow-1,
\]

while the `\(k^2\Phi_k\)` integral over `\(B_\varepsilon\)` tends to zero.
Consequently,

\[
(\Delta+k^2)\Phi_k=-\delta_0
\quad\text{in }\mathcal D'(\mathbb R^3).
\tag{A3}
\]

The function `\(\Phi_k\)` is real analytic on
`\(\mathbb R^3\setminus\{0\}\)`: locally there, the positive function
`\(|x|^2\)` has a real-analytic square root, and composition with
`\(z\mapsto e^{ikz}/z\)` preserves real analyticity.

### Step 2: a cutoff identity with separated support

Fix `\(x_0\in\Omega\)`.  Choose `\(\rho>0\)` so that
`\(\overline{B_{4\rho}(x_0)}\subset\Omega\)`, and choose
`\(\chi\in C_c^\infty(B_{3\rho}(x_0))\)` with
`\(\chi=1\)` on `\(B_{2\rho}(x_0)\)`.  Put

\[
v:=\chi u\in\mathcal E'(\mathbb R^3),\qquad
g:=(\Delta+k^2)v.
\tag{A4}
\]

Using (A1) and the distributional product rule,

\[
g=2\nabla\chi\cdot\nabla u+(\Delta\chi)u.
\tag{A5}
\]

Thus `\(g\)` is compactly supported in

\[
K:=\operatorname{supp}\nabla\chi\cup\operatorname{supp}\Delta\chi
\subset\overline{B_{3\rho}(x_0)}
       \setminus B_{2\rho}(x_0),
\tag{A6}
\]

which is separated from `\(B_\rho(x_0)\)`.

Convolution with a compactly supported distribution is defined, and
constant-coefficient differentiation commutes with it.  From (A3),

\[
\Phi_k*((\Delta+k^2)v)
=((\Delta+k^2)\Phi_k)*v
=-\delta_0*v=-v.
\]

Hence, as distributions on `\(\mathbb R^3\)`,

\[
v=-\Phi_k*g.
\tag{A7}
\]

On `\(B_\rho(x_0)\)`, `\(v=u\)` and the supports in (A6) stay away from
the singularity of `\(\Phi_k\)`.  Therefore (A7) is the ordinary
parameter-dependent distribution pairing

\[
u(x)=-\left\langle g(y),\Phi_k(x-y)\right\rangle,
\qquad x\in B_\rho(x_0).
\tag{A8}
\]

### Step 3: the pairing is real analytic

We spell out the only parameter-dependence point.  A compactly supported
distribution has finite order on its compact support: there are an integer
`\(N\)` and `\(C>0\)` such that its pairing is bounded by the supremum of
the `\(y\)`-derivatives through order `\(N\)` on a fixed compact
neighborhood of `\(K\)`.

Fix `\(x_\ast\in B_\rho(x_0)\)`.  The compact sets
`\(\{x_\ast\}\)` and `\(K\)` have positive separation.  Joint real
analyticity of `\(\Phi_k(x-y)\)` off the diagonal and compactness of
`\(K\)` give a number `\(\eta>0\)` for which the Taylor series in `\(x\)`,

\[
\Phi_k(x-y)
=\sum_{\alpha\in\mathbb N_0^3}
 \frac{\partial_x^\alpha\Phi_k(x_\ast-y)}{\alpha!}
 (x-x_\ast)^\alpha,
\tag{A9}
\]

converges for `\(|x-x_\ast|<\eta\)` uniformly in `\(y\in K\)` together
with all `\(y\)`-derivatives of order at most `\(N\)`.  One way to see
the common radius is to cover `\(K\)` by finitely many product
neighborhoods whose closures avoid the diagonal and take the smallest of
their analytic radii.

The finite-order bound therefore permits term-by-term pairing of (A9) with
`\(g\)` in (A8).  We obtain the convergent power series

\[
u(x)=
-\sum_{\alpha\in\mathbb N_0^3}
\frac{\left\langle
g(y),\partial_x^\alpha\Phi_k(x_\ast-y)
\right\rangle}{\alpha!}
(x-x_\ast)^\alpha
\tag{A10}
\]

near `\(x_\ast\)`.  Thus `\(u\)` is real analytic near every point of
`\(B_\rho(x_0)\)`.  Since `\(x_0\)` was arbitrary, AN-SELF-001 follows
on all of `\(\Omega\)`.

This argument begins with a distributional solution, so it also supplies
the interior smoothness required in G001-A and in the spherical-harmonic
derivation.

## UCP-SELF-001: connected-domain unique continuation

### Statement

Let `\(\Omega\subset\mathbb R^3\)` be open and connected.  If
`\(u\in H^1_{\mathrm{loc}}(\Omega;\mathbb C)\)` satisfies
`\((\Delta+k^2)u=0\)` distributionally and vanishes on a nonempty open
subset of `\(\Omega\)`, then `\(u\equiv0\)` on `\(\Omega\)`.

### Proof

By AN-SELF-001, `\(u\)` is real analytic.  Define

\[
\mathcal Z:=
\left\{x\in\Omega:
\partial^\alpha u(x)=0
\text{ for every multi-index }\alpha\right\}.
\tag{U1}
\]

Because `\(u\)` is zero on a nonempty open set, all its derivatives vanish
there; hence `\(\mathcal Z\ne\varnothing\)`.

The set `\(\mathcal Z\)` is closed relative to `\(\Omega\)`: each
`\(\partial^\alpha u\)` is continuous, and `\(\mathcal Z\)` is the
intersection of their zero sets.

It is also open.  If `\(x\in\mathcal Z\)`, real analyticity gives a ball
`\(B_\varepsilon(x)\Subset\Omega\)` on which `\(u\)` equals its Taylor
series at `\(x\)`.  Every Taylor coefficient is zero by (U1), so `\(u=0\)`
on that ball.  All derivatives consequently vanish on the ball, and
`\(B_\varepsilon(x)\subset\mathcal Z\)`.

Thus `\(\mathcal Z\)` is a nonempty subset of connected `\(\Omega\)` that
is both open and closed.  Therefore `\(\mathcal Z=\Omega\)`, and

\[
\boxed{u\equiv0\quad\text{on }\Omega.}
\tag{U2}
\]

The proof applies componentwise to the real and imaginary parts, or
directly to the complex Taylor coefficients.

## G001-E instantiation

Take `\(\Omega=G_\infty\)` and `\(u=w=u_1^s-u_2^s\)`.

- `\(G_\infty\)` is open and connected by its explicitly proved component
  construction.
- `\(w\in H^1_{\mathrm{loc}}(G_\infty)\)` and
  `\((\Delta+k^2)w=0\)` there by complex linearity.
- REL-SELF-001 proves that `\(w=0\)` on the nonempty open subset
  `\(E_R=\mathbb R^3\setminus\overline{B_R}\subset G_\infty\)`.

UCP-SELF-001 therefore gives

\[
w=0\quad\text{on all of }G_\infty.
\]

Only interior points of `\(G_\infty\)` occur in the cutoff balls.  The
argument neither crosses `\(D_1\)` or `\(D_2\)` nor asserts anything in a
bounded component of the common exterior.
