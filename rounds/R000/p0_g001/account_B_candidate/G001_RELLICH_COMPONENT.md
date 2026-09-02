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

Let `\(j_n\)` and `\(y_n\)` be the spherical Bessel functions and set

\[
h_n^{(1)}=j_n+iy_n,\qquad h_n^{(2)}=j_n-iy_n.
\]

Their Wronskian is nonzero for positive real argument:

\[
W(h_n^{(1)},h_n^{(2)})(z)=-\frac{2i}{z^2}.
\tag{R8}
\]

Thus elementary second-order ODE uniqueness applied to (R7) yields constants
`\(c_{nm},d_{nm}\in\mathbb C\)` such that

\[
a_{nm}(r)
=c_{nm}h_n^{(1)}(kr)+d_{nm}h_n^{(2)}(kr).
\tag{R9}
\]

For completeness, the asymptotic constants used below follow from the exact
initial functions

\[
h_0^{(1)}(z)=-i\frac{e^{iz}}z,\qquad
h_1^{(1)}(z)=-\frac{e^{iz}}z\left(1+\frac{i}{z}\right)
\tag{R10}
\]

and the recurrence

\[
h_{n+1}^{(1)}(z)
=\frac{2n+1}{z}h_n^{(1)}(z)-h_{n-1}^{(1)}(z).
\tag{R11}
\]

Induction in (R11) shows that `\(h_n^{(1)}(z)\)` is `\(e^{iz}/z\)`
times a finite polynomial in `\(z^{-1}\)` whose constant term is
`\((-i)^{n+1}\)`.  Hence, for fixed `\(n\)` and positive real
`\(z\to\infty\)`,

\[
h_n^{(1)}(z)
=(-i)^{n+1}\frac{e^{iz}}z+O(z^{-2}).
\tag{R12}
\]

For real `\(z\)`, `\(h_n^{(2)}(z)=\overline{h_n^{(1)}(z)}\)`, so

\[
h_n^{(2)}(z)
=i^{n+1}\frac{e^{-iz}}z+O(z^{-2}).
\tag{R13}
\]

Because the recurrence gives a finite Laurent polynomial, these expansions
may be differentiated term by term.  Substitution of `\(z=kr\)` gives

\[
r(\partial_r-ik)h_n^{(1)}(kr)=O(r^{-1}),
\tag{R14}
\]

and

\[
r(\partial_r-ik)h_n^{(2)}(kr)
=-2i\,i^{\,n+1}e^{-ikr}+O(r^{-1}).
\tag{R15}
\]

Equations (R12)--(R15) include the exact `\(1/k\)` factor after converting
`\(z^{-1}\)` to `\((kr)^{-1}\)`; no `\(4\pi\)` factor belongs to this
FF1 field expansion.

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
a_{nm}(r)=c_{nm}h_n^{(1)}(kr).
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
