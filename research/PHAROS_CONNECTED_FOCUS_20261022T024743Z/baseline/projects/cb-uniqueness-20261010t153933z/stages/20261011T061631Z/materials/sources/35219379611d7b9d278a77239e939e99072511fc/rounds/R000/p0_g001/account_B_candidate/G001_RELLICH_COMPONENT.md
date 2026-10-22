# G-001 Rellich component — complete derivation

## REL-SELF-001: exact exterior statement

Let `\(k>0\)` and `\(R>0\)`.  Put
`\(E_R=\{x\in\mathbb R^3:|x|>R\}\)`.  Suppose that

1. `\(v\in H^1_{\mathrm{loc}}(E_R;\mathbb C)\)`;
2. `\((\Delta+k^2)v=0\)` in `\(\mathcal D'(E_R)\)`;
3. `\(v\)` satisfies the outgoing Sommerfeld condition
   \[
   r(\partial_r v-ikv)\longrightarrow0
   \quad\text{in }L^2(\mathbb S^2);
   \tag{R1}
   \]
4. in the frozen FF1 normalization,
   \[
   r e^{-ikr}v(r,\cdot)\longrightarrow v^\infty
   \quad\text{in }L^2(\mathbb S^2);
   \tag{R2}
   \]
5. `\(v^\infty=0\)`.

Then `\(v=0\)` throughout `\(E_R\)`.

No condition on `\(v|_{\partial B_R}\)` is part of the statement.

## 1. Interior regularity needed for separation of variables

Lemma AN-SELF-001 in `G001_UCP_COMPONENT.md` proves directly that every
distributional constant-coefficient Helmholtz solution is real analytic in
its open PDE domain.  Applying it on `\(E_R\)` shows that `\(v\)` is smooth.
This use of AN-SELF-001 is only a local regularity step; it does not use the
unique-continuation conclusion.

For every `\(r>R\)`, the trace
`\(\omega\mapsto v(r,\omega)\)` is therefore smooth on
`\(\mathbb S^2\)`.

## 2. Spherical-harmonic expansion and convergence

Let

\[
\{Y_n^m:n=0,1,\ldots,\ -n\le m\le n\}
\]

be an orthonormal complex spherical-harmonic basis of
`\(L^2(\mathbb S^2)\)`, normalized by

\[
-\Delta_{\mathbb S^2}Y_n^m=n(n+1)Y_n^m.
\tag{R3}
\]

Here is the completeness justification used in this proof.  A homogeneous
harmonic polynomial of degree `\(n\)` restricts to an eigenfunction in
(R3), as follows by writing the Euclidean Laplacian in polar coordinates.
The Laplacian from homogeneous polynomials of degree `\(n\)` onto those of
degree `\(n-2\)` is surjective by the triangular inverse described below;
the dimension difference
`\({n+2\choose2}-{n\choose2}=2n+1\)` therefore gives the dimension of the
harmonic kernel.  Gram--Schmidt gives the displayed `\(Y_n^m\)`.  Every
homogeneous polynomial `\(p_n\)` has the finite Fischer decomposition

\[
p_n=h_n+|x|^2h_{n-2}+|x|^4h_{n-4}+\cdots ,
\tag{R3a}
\]

where each `\(h_j\)` is homogeneous and harmonic.  To verify (R3a), subtract
`\(|x|^2q_{n-2}\)` from `\(p_n\)` and choose `\(q_{n-2}\)` so that the
Laplacian vanishes; on homogeneous polynomials of degree `\(n-2\)` the map

\[
q\longmapsto\Delta(|x|^2q)
=2(2n-1)q+|x|^2\Delta q
\]

is triangular with nonzero diagonal after ordering by powers of
`\(|x|^2\)`, hence invertible.  Recursion gives (R3a).  On the unit sphere,
polynomial restrictions are consequently finite sums of the spaces in
(R3).

For clarity, the needed polynomial density can be checked without assuming
a spherical spectral expansion.  Let `\(\mathcal A\)` be the uniform
closure of real coordinate polynomials on the sphere.  Ordinary one-variable
Bernstein polynomials approximate every continuous function on a compact
interval: after rescaling to `\([0,1]\)`, the polynomial
`\(\sum_{j=0}^N f(j/N){N\choose j}t^j(1-t)^{N-j}\)` converges uniformly,
as follows by splitting the binomial average into
`\(|j/N-t|<\delta\)` and its complement and bounding the latter by the
variance `\(t(1-t)/N\)`.  Applying this to `\(|t|\)` shows that
`\(\mathcal A\)` is closed under absolute values and hence under finite
maxima and minima.  Coordinate polynomials separate any two points
`\(x,y\)`, so an affine coordinate polynomial can be chosen to take the
prescribed values `\(f(x)\)` and `\(f(y)\)`.  For fixed `\(x\)`, finitely
many such functions and their maximum lie above `\(f-\varepsilon\)`
everywhere and below `\(f+\varepsilon\)` near `\(x\)`.  A finite cover in
`\(x\)` and the minimum of those functions is within `\(\varepsilon\)` of
`\(f\)` everywhere.  Thus coordinate polynomials are uniformly dense in
`\(C(\mathbb S^2)\)`, first for real and then for complex functions.
Continuous functions are dense in `\(L^2\)`.  Hence the union of the
harmonic spaces is complete.  Distinct degrees are orthogonal by integration
by parts in (R3), and Gram--Schmidt inside each degree makes the union
orthonormal.

Define

\[
a_{nm}(r)
:=\int_{\mathbb S^2}v(r,\omega)\,
          \overline{Y_n^m(\omega)}\,d\omega .
\tag{R4}
\]

On each compact radial interval `\([r_0,r_1]\Subset(R,\infty)\)`,
smoothness permits differentiation under the integral in (R4).  The
spherical-harmonic series of each radial derivative converges in every
spherical Sobolev norm, uniformly after restricting to a slightly smaller
compact radial interval.  Indeed, applying
`\((1-\Delta_{\mathbb S^2})^N\)` to a smooth trace and using Parseval at
that derivative level gives square summability of
`\((1+n(n+1))^N a_{nm}(r)\)`; compact-annulus smooth bounds make the
estimate locally uniform in `\(r\)`.  In particular,

\[
v(r,\cdot)=\sum_{n=0}^{\infty}\sum_{m=-n}^{n}
a_{nm}(r)Y_n^m
\tag{R5}
\]

converges in `\(H^s(\mathbb S^2)\)` for every finite `\(s\)`, and hence in
`\(C^q(\mathbb S^2)\)` after choosing `\(s>q+1\)`.  For the final
reconstruction, completeness in `\(L^2\)` alone will suffice.

Using

\[
\Delta=\partial_r^2+\frac2r\partial_r
       +\frac1{r^2}\Delta_{\mathbb S^2}
\tag{R6}
\]

and testing the PDE against `\(\overline{Y_n^m}\)` gives, for every
`\(n,m\)`,

\[
a_{nm}''+\frac2r a_{nm}'
+\left(k^2-\frac{n(n+1)}{r^2}\right)a_{nm}=0
\quad(r>R).
\tag{R7}
\]

This derivation is coefficientwise and therefore does not interchange an
uncontrolled infinite sum with the PDE.

## 3. Radial solutions and exact outgoing/incoming asymptotics

We construct the two radial modes rather than importing named special
functions.  For every integer `\(n\ge0\)`, `\(0\le\ell\le n\)`, and real
`\(z>0\)`, put

\[
A_{n\ell}:=\frac{(n+\ell)!}{\ell!(n-\ell)!2^\ell},
\qquad
\alpha_n:=(-i)^{n+1},\qquad \beta_n:=i^{n+1},
\]

and define the exact finite sums

\[
\begin{aligned}
H_n^+(z)
&:=(-i)^{n+1}\frac{e^{iz}}z
  \sum_{\ell=0}^n
  i^\ell\frac{(n+\ell)!}
  {\ell!(n-\ell)!(2z)^\ell},\\
H_n^-(z)
&:=\overline{H_n^+(z)}
=i^{n+1}\frac{e^{-iz}}z
  \sum_{\ell=0}^n
  (-i)^\ell\frac{(n+\ell)!}
  {\ell!(n-\ell)!(2z)^\ell}.
\end{aligned}
\tag{R8}
\]

Everything needed about these functions will now be derived from (R8).

### 3.1 Direct verification of the radial ODE

Fix `\(n\)` and write `\(N=n(n+1)\)`,

\[
P_n(z):=\sum_{\ell=0}^n q_\ell z^{-\ell},
\qquad q_\ell:=i^\ell A_{n\ell},
\qquad F_n(z):=z^{-1}P_n(z).
\]

Thus `\(H_n^+=\alpha_ne^{iz}F_n\)`.  For
`\(\mathcal L_nH:=z^2H''+2zH'+(z^2-N)H\)`, direct differentiation gives

\[
\alpha_n^{-1}e^{-iz}\mathcal L_nH_n^+
=z^2F_n''+(2iz^2+2z)F_n'+(2iz-N)F_n
\]

and, after collecting equal powers of `\(z^{-1}\)`,

\[
\alpha_n^{-1}e^{-iz}\mathcal L_nH_n^+
=\sum_{\ell=0}^{n-1}
\left(
[\ell(\ell+1)-N]q_\ell
-2i(\ell+1)q_{\ell+1}
\right)z^{-\ell-1}.
\tag{R8a}
\]

The sum is empty when `\(n=0\)`.  There is no omitted terminal term: its
coefficient is `\([n(n+1)-N]q_n=0\)`.  The factorials in (R8) give, for
`\(0\le\ell<n\)`,

\[
\frac{q_{\ell+1}}{q_\ell}
=\frac{i(n-\ell)(n+\ell+1)}{2(\ell+1)}
=\frac{i[N-\ell(\ell+1)]}{2(\ell+1)}.
\tag{R8b}
\]

Consequently
`\(2i(\ell+1)q_{\ell+1}=[\ell(\ell+1)-N]q_\ell\)`, so every coefficient
in (R8a) is zero.  Hence

\[
z^2(H_n^+)''+2z(H_n^+)'+(z^2-n(n+1))H_n^+=0.
\tag{R8c}
\]

The differential operator in (R8c) has real coefficients on `\(z>0\)`.
Conjugating the already-verified identity therefore proves the same equation
for `\(H_n^-\)`.

### 3.2 Exact Wronskian and linear independence

The constant coefficient is `\(A_{n0}=1\)`.  When `\(n\ge1\)`, the next
coefficient is `\(A_{n1}=N/2\)`; when `\(n=0\)` that term is absent and
`\(N=0\)`.  Thus (R8), by finite termwise differentiation, gives

\[
\begin{aligned}
H_n^+(z)
 &=\alpha_ne^{iz}
   \left(z^{-1}+\frac{iN}{2}z^{-2}+O_n(z^{-3})\right),\\
(H_n^+)'(z)
 &=\alpha_ne^{iz}
   \left(iz^{-1}-\left(1+\frac N2\right)z^{-2}
   +O_n(z^{-3})\right),\\
H_n^-(z)
 &=\beta_ne^{-iz}
   \left(z^{-1}-\frac{iN}{2}z^{-2}+O_n(z^{-3})\right),\\
(H_n^-)'(z)
 &=\beta_ne^{-iz}
   \left(-iz^{-1}-\left(1+\frac N2\right)z^{-2}
   +O_n(z^{-3})\right).
\end{aligned}
\tag{R8d}
\]

The remainder bounds are explicit.  For `\(z\ge1\)`, the omitted tail in
`\(F_n\)` has modulus at most
`\((\sum_{\ell=2}^n A_{n\ell})z^{-3}\)`, and its derivative has modulus at
most `\((\sum_{\ell=2}^n(\ell+1)A_{n\ell})z^{-4}\)`; an empty sum is zero.
The conjugate tail has the same bounds.

These are identities with finite Laurent remainders, not asymptotic facts
imported from elsewhere.  Use the convention
`\(W(f,g)=fg'-f'g\)`.  Since `\(\alpha_n\beta_n=1\)`, (R8d) yields

\[
z^2W(H_n^+,H_n^-)(z)=-2i+O_n(z^{-1})
\quad(z\to\infty).
\]

On the other hand, substituting (R8c) for the two second derivatives gives
directly

\[
W'=H_n^+(H_n^-)''-(H_n^+)''H_n^-=-\frac2zW,
\qquad (z^2W)'=0.
\]

Therefore the constant value is fixed by the displayed limit, and for every
`\(z>0\)`

\[
W(H_n^+,H_n^-)(z)=-\frac{2i}{z^2}.
\tag{R8e}
\]

In particular the two finite-sum solutions are linearly independent.

### 3.3 Initial formulas and the retained recurrence

Putting `\(n=0\)` and `\(n=1\)` directly into (R8) gives

\[
\begin{aligned}
H_0^+(z)&=-i\frac{e^{iz}}z,&
H_1^+(z)&=-\frac{e^{iz}}z\left(1+\frac{i}{z}\right),\\
H_0^-(z)&=i\frac{e^{-iz}}z,&
H_1^-(z)&=-\frac{e^{-iz}}z\left(1-\frac{i}{z}\right).
\end{aligned}
\tag{R10}
\]

The retained three-term relation also follows coefficientwise from the same
finite sums.  Extend `\(A_{p\ell}\)` by zero when `\(\ell<0\)` or
`\(\ell>p\)`.  For `\(n\ge1\)` and `\(0\le\ell\le n+1\)`,

\[
A_{n+1,\ell}=A_{n-1,\ell}+(2n+1)A_{n,\ell-1}.
\tag{R10a}
\]

For `\(1\le\ell\le n-1\)`, this follows from the explicit subtraction

\[
\begin{aligned}
A_{n+1,\ell}-A_{n-1,\ell}
&=\frac{(n+\ell-1)!}
 {\ell!(n+1-\ell)!2^\ell}
 \bigl[(n+\ell)(n+\ell+1)
       -(n-\ell)(n-\ell+1)\bigr]\\
&=(2n+1)A_{n,\ell-1}.
\end{aligned}
\]

The endpoint `\(\ell=0\)` is `\(1=1\)`.  At the other two endpoints the
identity is respectively

\[
\frac{(2n+1)!}{n!2^n}
=(2n+1)\frac{(2n-1)!}{(n-1)!2^{n-1}},
\qquad
\frac{(2n+2)!}{(n+1)!2^{n+1}}
=(2n+1)\frac{(2n)!}{n!2^n},
\]

so (R10a) holds for the complete coefficient range.  It implies

\[
P_{n+1}=P_{n-1}+i(2n+1)z^{-1}P_n.
\]

Using `\(\alpha_{n-1}=i\alpha_n\)` and
`\(\alpha_{n+1}=-i\alpha_n\)` now gives, without an induction hypothesis,

\[
H_{n+1}^+(z)
=\frac{2n+1}{z}H_n^+(z)-H_{n-1}^+(z)
\quad(n\ge1).
\tag{R11}
\]

Conjugation proves the identical recurrence for `\(H_n^-\)`.

### 3.4 Unique decomposition of every projected coefficient

For a coefficient from (R7), define
`\(\widetilde a_{nm}(z):=a_{nm}(z/k)\)` on `\(z>kR\)`.  Direct substitution
in (R7) shows that `\(\widetilde a_{nm}\)` satisfies (R8c).  Fix any
`\(z_0>kR\)`.  Because the determinant of

\[
\begin{pmatrix}
H_n^+(z_0)&H_n^-(z_0)\\
(H_n^+)'(z_0)&(H_n^-)'(z_0)
\end{pmatrix}
\]

is the nonzero number in (R8e), there are unique
`\(c_{nm},d_{nm}\in\mathbb C\)` matching both
`\(\widetilde a_{nm}(z_0)\)` and `\(\widetilde a_{nm}'(z_0)\)`.

For completeness, equality away from `\(z_0\)` does not rely on an unnamed
ODE theorem.  The difference `\(q\)` between `\(\widetilde a_{nm}\)` and
that linear combination satisfies (R8c) with `\(q(z_0)=q'(z_0)=0\)`.  With
`\(Y=(q,q')^{\mathsf T}\)`, this is

\[
Y'=M(z)Y,
\qquad
M(z)=
\begin{pmatrix}
0&1\\
-(1-N/z^2)&-2/z
\end{pmatrix}.
\]

On any compact interval in `\((kR,\infty)\)`, let
`\(C=\sup\|M(z)\|<\infty\)`.  On a subinterval of length
`\(\delta\)` starting at a point where `\(Y=0\)`, integration gives
`\(\sup\|Y\|\le C\delta\sup\|Y\|\)`.  Choosing
`\(C\delta<1\)` forces `\(Y=0\)` there.  A finite chain of such
subintervals reaches every point of any compact segment containing
`\(z_0\)`, and every `\(z>kR\)` lies on such a segment.  Hence

\[
a_{nm}(r)=c_{nm}H_n^+(kr)+d_{nm}H_n^-(kr)
\quad(r>R),
\tag{R9}
\]

and the constants are unique.

### 3.5 General-`\(n\)` leading and differentiated asymptotics

The finite Laurent remainders in (R8d) can be differentiated term by term.
For each fixed `\(n\)` and the fixed `\(k>0\)`, substituting `\(z=kr\)`
gives, as `\(r\to\infty\)`,

\[
H_n^+(kr)
=\alpha_ne^{ikr}\left(
 \frac1{kr}+\frac{iN}{2k^2r^2}+O_{n,k}(r^{-3})
 \right),
\qquad
r e^{-ikr}H_n^+(kr)=\frac{\alpha_n}{k}+O_{n,k}(r^{-1}),
\tag{R12}
\]

and

\[
H_n^-(kr)
=\beta_ne^{-ikr}\left(
 \frac1{kr}-\frac{iN}{2k^2r^2}+O_{n,k}(r^{-3})
 \right).
\tag{R13}
\]

More precisely, if `\(F_n=z^{-1}P_n\)`, then
`\((d/dz-i)H_n^+=\alpha_ne^{iz}F_n'\)`.  Differentiating the finite sum
and using the exact chain-rule identity
`\(r(\partial_r-ik)H(kr)=z(d/dz-i)H(z)|_{z=kr}\)` therefore gives

\[
r(\partial_r-ik)H_n^+(kr)
=-\alpha_ne^{ikr}\left(
 \frac1{kr}+\frac{iN}{k^2r^2}+O_{n,k}(r^{-3})
 \right)=O_{n,k}(r^{-1}).
\tag{R14}
\]

For `\(H_n^-\)`, the same direct calculation has the additional derivative
of `\(e^{-iz}\)` and gives

\[
r(\partial_r-ik)H_n^-(kr)
=-2i\,\beta_ne^{-ikr}
-\frac{(N+1)\beta_n}{kr}e^{-ikr}
+O_{n,k}(r^{-2}).
\tag{R15}
\]

Thus the phase is exactly `\(\alpha_n=(-i)^{n+1}\)` for the outgoing
mode and `\(\beta_n=i^{n+1}\)` for the incoming mode.  The exact
`\(1/k\)` in the FF1 leading coefficient is displayed in (R12); it comes
only from `\(z^{-1}=(kr)^{-1}\)`.  The estimates are uniform in `\(r\)`
for each fixed projected mode, which is all the coefficientwise arguments
below require.  No `\(4\pi\)` factor belongs to this FF1 field expansion.

## 4. Sommerfeld eliminates every incoming coefficient

Taking the `\((n,m)\)` coefficient of (R1), which is legitimate by the
continuity of orthogonal projection on `\(L^2(\mathbb S^2)\)`, gives

\[
r\bigl(a_{nm}'(r)-ika_{nm}(r)\bigr)\longrightarrow0.
\tag{R16}
\]

Insert (R9), (R14), and (R15):

\[
r(a_{nm}'-ika_{nm})
=-2i\,d_{nm}i^{\,n+1}e^{-ikr}+O(r^{-1}).
\tag{R17}
\]

If `\(d_{nm}\ne0\)`, the modulus of the right-hand side tends to
`\(2|d_{nm}|\)`, contradicting (R16).  Therefore

\[
d_{nm}=0
\quad\text{for every }n,m,
\tag{R18}
\]

and each radial coefficient is purely outgoing:

\[
a_{nm}(r)=c_{nm}H_n^+(kr).
\tag{R19}
\]

This is the radiation-selection step; no exterior boundary condition has
been smuggled in.

## 5. Exact far-field coefficient relation

Let

\[
b_{nm}:=
\int_{\mathbb S^2}v^\infty(\omega)
\overline{Y_n^m(\omega)}\,d\omega .
\tag{R20}
\]

Projecting the FF1 convergence (R2) onto `\(Y_n^m\)` and using (R19) gives

\[
\begin{aligned}
b_{nm}
&=\lim_{r\to\infty}r e^{-ikr}a_{nm}(r)\\
&=\frac{(-i)^{n+1}}{k}\,c_{nm}.
\end{aligned}
\tag{R21}
\]

This coefficient identity is obtained by projecting the already-given FF1
limit.  It does not require termwise passage of an infinite
spherical-harmonic series through the far-field limit.

Since `\(v^\infty=0\)` in `\(L^2(\mathbb S^2)\)`, every `\(b_{nm}=0\)`.
Equation (R21), with `\(k>0\)`, implies

\[
c_{nm}=0
\quad\text{for every }n,m.
\tag{R22}
\]

## 6. Reconstruction and conclusion

Fix any `\(r>R\)`.  Equations (R18) and (R22) show that every Fourier
coefficient (R4) of `\(v(r,\cdot)\)` is zero.  Completeness of the
orthonormal spherical-harmonic basis gives
`\(v(r,\cdot)=0\)` in `\(L^2(\mathbb S^2)\)`.  Since the trace is
continuous, it is zero pointwise.  As `\(r>R\)` was arbitrary,

\[
\boxed{v=0\quad\text{in }E_R.}
\tag{R23}
\]

This proves REL-SELF-001 for complex-valued fields and the exact frozen FF1
normalization.

## 7. G-001 instantiation

Take `\(v=w=u_1^s-u_2^s\)`.  The domain inclusion
`\(E_R\subset G_\infty\)` is proved before this lemma is used.
Complex-linearity gives the Helmholtz equation, radiation condition, and
`\(w^\infty=u_1^\infty-u_2^\infty\)`.  The hypothesis of equal complete
complex far fields gives `\(w^\infty=0\)`.  Therefore (R23) is precisely
G001-D:

\[
w=0\quad\text{in }\mathbb R^3\setminus\overline{B_R}.
\]
