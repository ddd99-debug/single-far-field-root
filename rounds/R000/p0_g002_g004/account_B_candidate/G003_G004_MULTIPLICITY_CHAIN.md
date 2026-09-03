# G-003 and G-004 — real/complex multiplicity chain

Fix the valid physical component `\(G\)` and index `\(i\)` from G-002, and
write

\[
z=u_i|_G,
\qquad v=\Re z,
\qquad w=\Im z.
\tag{M1}
\]

## 1. Real form-domain membership and weak equations

G-002 supplies a sequence
`\(\phi_n\in C_c^\infty(G;\mathbb C)\)` with
`\(\phi_n\to z\)` in `\(H^1(G;\mathbb C)\)`.  Taking real and imaginary
parts is continuous in the `\(H^1\)` norm, and
`\(\Re\phi_n,\Im\phi_n\in C_c^\infty(G;\mathbb R)\)`.  Therefore

\[
v,w\in H_0^1(G;\mathbb R).
\tag{M2}
\]

For a real test function `\(\psi\in H_0^1(G;\mathbb R)\)`, take real and
imaginary parts of the complex weak identity from G-002.  This gives

\[
\int_G\nabla v\cdot\nabla\psi
=k^2\int_Gv\psi,
\qquad
\int_G\nabla w\cdot\nabla\psi
=k^2\int_Gw\psi.
\tag{M3}
\]

By writing a complex test function as the sum of its real and imaginary
parts, the same real-valued `\(v,w\)`, regarded as complex functions, also
satisfy the complex weak eigen-equation.

Define only the weak form-domain eigenspaces needed here:

\[
\begin{aligned}
E_{k,\mathbb R}(G)
&=\{f\in H_0^1(G;\mathbb R):
\int_G\nabla f\cdot\nabla\psi
=k^2\int_Gf\psi\ \forall\psi\in H_0^1(G;\mathbb R)\},\\
E_{k,\mathbb C}(G)
&=\{f\in H_0^1(G;\mathbb C):
\int_G\nabla f\cdot\nabla\overline\psi
=k^2\int_Gf\overline\psi\ \forall\psi\in H_0^1(G;\mathbb C)\}.
\end{aligned}
\tag{M4}
\]

Thus `\(v,w\in E_{k,\mathbb R}(G)\)` and, after complexification,
`\(v,w\in E_{k,\mathbb C}(G)\)`.

## 2. G-003: real-linear independence

Assume that real constants `\(a,b\)` satisfy

\[
av+bw=0\quad\text{on }G.
\tag{M5}
\]

On the connected physical exterior `\(X_i\)`, set

\[
F=a\Re u_i+b\Im u_i.
\tag{M6}
\]

The coefficients of the Helmholtz equation are real, so `\(F\)` is a real
`\(H^1_{\mathrm{loc}}\)` Helmholtz solution on `\(X_i\)`.  Equality (M5)
holds almost everywhere in `\(G\)`; the analytic representative is therefore
zero on that nonempty open set.  Merged UCP-SELF-001, applied in the single
connected set `\(X_i\)` and never through `\(D_i\)`, yields

\[
F\equiv0\quad\text{on }X_i.
\tag{M7}
\]

Along `\(x=td\)` and for large `\(t\)`, write the exact coefficient-one
asymptotics as

\[
u_i(td)=e^{ikt}+r(t),
\qquad |r(t)|\le C/t.
\tag{M8}
\]

Equations (M6)--(M8) give

\[
0=a\cos(kt)+b\sin(kt)
+a\Re r(t)+b\Im r(t).
\tag{M9}
\]

First take

\[
t_j=\frac{2\pi j}{k}.
\tag{M10}
\]

Then `\(t_j\to\infty\)`, `\(\cos(kt_j)=1\)`, and
`\(\sin(kt_j)=0\)`, while

\[
|a\Re r(t_j)+b\Im r(t_j)|
\le (|a|+|b|)C/t_j\longrightarrow0.
\tag{M11}
\]

Letting `\(j\to\infty\)` in (M9) gives `\(a=0\)`.  Next take

\[
s_j=\frac{\pi/2+2\pi j}{k}.
\tag{M12}
\]

Here `\(\cos(ks_j)=0\)`, `\(\sin(ks_j)=1\)`, and the same error estimate
tends to zero.  Equation (M9) gives `\(b=0\)`.  Hence

\[
\boxed{\ v,w\text{ are real-linearly independent}.\ }
\tag{M13}
\]

This proves G-003.  The coefficient one in (M8) is essential: it fixes the
two limiting coefficients as exactly `\(a\)` and `\(b\)`.

## 3. G-004: real and complex dimensions

Since `\(v,w\in E_{k,\mathbb R}(G)\)` and are real-linearly independent,

\[
\dim_{\mathbb R}E_{k,\mathbb R}(G)\ge2.
\tag{M14}
\]

For the complex statement, do not infer it without checking scalar typing.
Suppose `\(\alpha,\beta\in\mathbb C\)` and

\[
\alpha v+\beta w=0.
\tag{M15}
\]

Write `\(\alpha=a+ic\)` and `\(\beta=b+id\)` with
`\(a,b,c,d\in\mathbb R\)`.  Because `\(v,w\)` are real-valued, the real and
imaginary parts of (M15) are

\[
av+bw=0,
\qquad
cv+dw=0.
\tag{M16}
\]

Real independence (M13) gives `\(a=b=c=d=0\)`.  Thus
`\(\alpha=\beta=0\)`, so `\(v,w\)` are also complex-linearly independent
inside `\(E_{k,\mathbb C}(G)\)`.  Therefore

\[
\boxed{
\dim_{\mathbb R}E_{k,\mathbb R}(G)\ge2,
\qquad
\dim_{\mathbb C}E_{k,\mathbb C}(G)\ge2.}
\tag{M17}
\]

This is exactly G-004.  No conclusion about ordered eigenvalues, volume,
width, exposed traces, products of components, strict nesting, collisions,
or the terminal problem is drawn.
