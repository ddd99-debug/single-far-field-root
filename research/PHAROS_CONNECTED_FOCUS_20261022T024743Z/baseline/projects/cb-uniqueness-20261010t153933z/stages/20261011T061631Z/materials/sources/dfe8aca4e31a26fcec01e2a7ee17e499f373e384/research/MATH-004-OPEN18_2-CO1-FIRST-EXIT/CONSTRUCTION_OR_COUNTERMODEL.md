# Construction / hostile countermechanism

## Classification

~~~text
COUNTERMECHANISM = MIXED-DN-SHELL-LEAKAGE
STATUS = EXACT ROUTE-LEVEL COUNTERMECHANISM
TARGET_COUNTEREXAMPLE = FALSE
COEFFICIENT_ONE_COUNTEREXAMPLE = FALSE
OPEN18_2_CONSTRUCTION = FALSE
CERTIFICATE_REQUIRED = FALSE
~~~

This file does not claim a counterexample to inverse obstacle uniqueness or to
OPEN-18.2. It supplies an exact hostile model for the first unsupported proof step
in Issue #78: mixed Dirichlet data on one wall and Neumann data on another
wall do not force a Helmholtz field to vanish.

## Exact fixed-\(k\) spherical-shell mixed mode

Keep the authority's arbitrary but fixed \(k>0\). Choose any

\[
\xi\in(0,\pi/2)
\]

and define

\[
a=\frac{\tan\xi-\xi}{k},
\qquad
b=\frac{\tan\xi}{k}.
\tag{C.1}
\]

Since \(\tan\xi>\xi>0\),

\[
0<a<b,\qquad k(b-a)=\xi.
\]

Let

\[
\Omega_\xi=B_b\setminus\overline{B_a}
\]

and define the radial field

\[
h_\xi(x)=\frac{\sin(k(|x|-a))}{|x|}.
\tag{C.2}
\]

The function \(r h_\xi(r)=\sin(k(r-a))\) solves the one-dimensional radial
Helmholtz equation, hence

\[
(\Delta+k^2)h_\xi=0
\quad\text{in }\Omega_\xi.
\tag{C.3}
\]

At the inner wall,

\[
h_\xi(a)=0.
\tag{C.4}
\]

At the outer wall,

\[
\partial_r h_\xi(b)
=\frac{k b\cos(k(b-a))-\sin(k(b-a))}{b^2}
=\frac{\tan\xi\cos\xi-\sin\xi}{b^2}
=0.
\tag{C.5}
\]

Nevertheless,

\[
h_\xi(b)=\frac{\sin\xi}{b}\ne0.
\tag{C.6}
\]

The two boundaries are embedded real-analytic spheres, the nesting is strict,
and both obstacle exteriors are connected. Equations (C.3)--(C.6) are exact
for every fixed \(k>0\); no floating-point root or certificate is used.

## What the model refutes

The model refutes only the general implication

\[
(\Delta+k^2)h=0,\quad
h|_{\Gamma_-}=0,\quad
\partial_{\nu_+}h|_{\Gamma_+}=0
\Longrightarrow h=0.
\tag{C.7}
\]

That is exactly the inference one would need after subtracting a shell
Dirichlet eigenfunction from the inner-obstacle physical field under the
literal Issue #78 membership assumption. The first failed implication is the
attempt to apply boundary Cauchy uniqueness to data placed on two different
boundary components.

## What the model does not refute

The shell \(\Omega_\xi\) is not asserted to satisfy

\[
\dim_{\mathbb C}E_k(\Omega_\xi)=2.
\]

The field \(h_\xi\) is not asserted to be a coefficient-one scattering total
field, an outgoing field on all of \(D_-^e\), or the residual of a physical
PRE-N2 pair. The spherical pair lies outside the symmetry-neutral PRE-N2
target class.

Accordingly, (C.1)--(C.6) is a route-only hostile countermechanism, not an
OPEN-18.2 countermodel. It demonstrates that mixed-DN leakage is genuine in
smooth strict shells and that mixed nonresonance would be a substantive added
hypothesis. It does not prove that PRE-N2 can coincide with such a mixed mode.

## Constructive route retained but not promoted

The strongest construction-facing route after correcting the trace is the
symmetry-breaking fixed-\(k\) Feshbach continuation recorded in
ROUTE_TRIAGE.md. Starting from the exact toroidal \(m=2\) base, three
Hadamard controls with angular profiles

\[
1,\qquad\cos(2n\theta),\qquad\sin(2n\theta)
\]

are natural candidates to control the three entries of the effective real
symmetric \(2\times2\) splitting matrix. A valid construction would still
have to prove:

1. surjectivity of the exact shape derivative;
2. an analytic implicit-function theorem fixing the full matrix at
   \(k^2I_2\), not merely preserving a rank-two Riesz cluster;
3. absence of a third eigenvalue at \(k^2\);
4. destruction of every protecting common symmetry;
5. continuity of the corrected coefficient-one physical trace and a positive
   separation margin.

None of those unproved steps is needed for the INPUT_INVALID exit, and none is
claimed here.
