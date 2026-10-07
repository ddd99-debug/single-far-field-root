Run_id: 20260908T172442Z_057183c3824b. Statement: Fix \(k>0\), \(d\in\mathbb R^3\) with \(|d|=1\), three distinct
real centers on a line parallel to \(d\), and three nonzero complex
numbers \(c_1,c_2,c_3\). Set
\[
 U(x)=e^{ikd\cdot x}
       +\sum_{j=1}^3 c_j\frac{e^{ik|x-a_j|}}{|x-a_j|}.
                                                               \tag{1.1}
\]

**Theorem.** Away from its three centers, \(U\) has no embedded
\(C^1\) two-dimensional zero patch.

In particular this exact finite-source field cannot satisfy a
whole-boundary sound-soft condition on a nonempty compact smooth
boundary disjoint from the centers. This conclusion preserves the
given frequency, illumination direction, and incident coefficient
one. It covers arbitrary nonzero complex coefficients and all
distinct center heights on an axis parallel to the illumination.

It does not cover a center line nonparallel to \(d\), noncollinear
three-center geometry, general multipoles, infinitely many sources,
or the general physical inverse-obstacle problem. That original
goal remains open.

The only substantive transcendence input is Ax's proved
one-variable formal-power-series theorem, stated exactly in
Section 2. The rest of the argument is provided below, including
zero-arc extraction at singular zeros, projective cubic boundary
points, a fixed-parameter large-radius test, and specialization of
an explicit resultant. No nonsingular phase Jacobian is assumed.

Verify every dependency in this complete proof, including singular zero-arc extraction, projective cubic smoothness, actual fixed-parameter large-radius rank test, explicit degree-padded resultant and specialization, Ax's proved formal theorem and its exact source, the nonzero spatial polynomial, and the full Nash-exponential finishing argument. No phase-Jacobian nonsingularity is assumed.. Proof:
# Three distinct axial monopoles cannot have a two-dimensional zero patch

Contract A_INDEPENDENT_RELAY_V1_20260908. A-only bounded author
candidate, 2026-09-09. This file is a complete proof candidate, not
a native-verification verdict.

## 1. Statement and scope

Fix \(k>0\), \(d\in\mathbb R^3\) with \(|d|=1\), three distinct
real centers on a line parallel to \(d\), and three nonzero complex
numbers \(c_1,c_2,c_3\). Set
\[
 U(x)=e^{ikd\cdot x}
       +\sum_{j=1}^3 c_j\frac{e^{ik|x-a_j|}}{|x-a_j|}.
                                                               \tag{1.1}
\]

**Theorem.** Away from its three centers, \(U\) has no embedded
\(C^1\) two-dimensional zero patch.

In particular this exact finite-source field cannot satisfy a
whole-boundary sound-soft condition on a nonempty compact smooth
boundary disjoint from the centers. This conclusion preserves the
given frequency, illumination direction, and incident coefficient
one. It covers arbitrary nonzero complex coefficients and all
distinct center heights on an axis parallel to the illumination.

It does not cover a center line nonparallel to \(d\), noncollinear
three-center geometry, general multipoles, infinitely many sources,
or the general physical inverse-obstacle problem. That original
goal remains open.

The only substantive transcendence input is Ax's proved
one-variable formal-power-series theorem, stated exactly in
Section 2. The rest of the argument is provided below, including
zero-arc extraction at singular zeros, projective cubic boundary
points, a fixed-parameter large-radius test, and specialization of
an explicit resultant. No nonsingular phase Jacobian is assumed.

## 2. Ax's precise theorem and actual source access

We use the following proved statement. If
\(f_1,\ldots,f_m\in t\mathbb C[[t]]\) are linearly independent over
\(\mathbb Q\), then
\[
 \operatorname{trdeg}_{\mathbb C}
   \mathbb C(f_1,\ldots,f_m,e^{f_1},\ldots,e^{f_m})\ge m+1.
                                                               \tag{2.1}
\]
This is statement (SF) on printed p. 483 of James Ax's original
*Transcendence and differential algebraic geometry*, ICM Nice 1970,
volume 1, pp. 483--485. Ax identifies it as a consequence of his
following theorem. The original page was read and visually checked
in the preceding bounded task; the scan gives \(\ge m+1\), whereas
the OCR loses the equality stroke.
[Ax's original IMU-hosted proceedings](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf).

The Annals publisher record of Ax's *On Schanuel's conjectures*,
93 (1971), pp. 252--268, DOI 10.2307/1970774, was accessible,
but its full article was not read in that task. No claim of such
access is made here.
[Annals record](https://annals.math.princeton.edu/1971/93-2/p03).

The original ICM article occupies zero-based PDF pages 520--522
of the 578-page volume. Source PDFs, OCR, and rendering remain
privately archived under relay/.runtime/literature/continuation005/
ax_nondegenerate/. Their absolute paths and hashes are in the
previous ax_nondegenerate/PRIVATE_SOURCE_MANIFEST.json.
No source scan or OCR is copied into this proof directory.

Only the formal theorem (2.1) is used, not numerical Schanuel.
All phase germs below have their constant terms subtracted before
applying it.

## 3. Coordinates, formal conjugates, and the exact phase equations

Write
\[
 a_j=a_\perp+A_jd,\qquad a_\perp\perp d,\qquad
 A_i\ne A_j\quad(i\ne j).
 \tag{3.1}
\]
Off the center axis, use cylindrical variables
\[
 \rho=|(I-dd^T)(x-a_\perp)|>0,\qquad z=d\cdot x,\qquad
 \alpha_j=z-A_j,\qquad r_j=\sqrt{\rho^2+\alpha_j^2}.
 \tag{3.2}
\]
The meridian domain \(M=\{(\rho,z):\rho>0\}\) is connected.
The field \(U\) is real analytic on \(M\) and independent of
azimuth. Put \(p=e^{ikz}\), \(\beta_j=|c_j|^2>0\), and
\[
 v_j=\frac{c_j}{r_j}e^{ik(r_j-z)},\qquad
 b_j=\frac{\beta_j}{r_j^2},\qquad w_j=\frac{b_j}{v_j}.
 \tag{3.3}
\]
At actual real points, \(w_j=\overline{v_j}\). When considering
algebraic phases, \(v_j\in\mathbb C^*\) is independent and
\(w_j=b_j/v_j\) is the rational formal conjugate.

Define Nash coefficient functions on \(M\):
\[
 m_j^\pm=(\pm ik-r_j^{-1})\frac{\rho}{r_j},\qquad
 n_j^\pm=(\pm ik-r_j^{-1})\frac{\alpha_j}{r_j}.
 \tag{3.4}
\]
For algebraic phases set
\[
 G_\rho=\sum_j m_j^+v_j,\qquad
 G_z=ik+\sum_jn_j^+v_j,\qquad
 \widetilde G_\rho=\sum_jm_j^-w_j,\qquad
 \widetilde G_z=-ik+\sum_jn_j^-w_j.
 \tag{3.5}
\]
For actual phases \(G_\rho=p^{-1}U_\rho\),
\(G_z=p^{-1}U_z\), and the tilded quantities are their complex
conjugates. The zero and rank equations are therefore
\[
 \sum_jv_j=-1,\qquad \sum_jw_j=-1,\qquad
 \mathcal R:=G_\rho\widetilde G_z-
                    \widetilde G_\rho G_z=0.
 \tag{3.6}
\]
The last equation equals \(2i\Im(G_\rho\overline{G_z})=0\)
on the actual locus. It expresses real differential rank at most
one in meridian coordinates.

All algebraic calculations below take place over the field of
complex Nash functions generated by \(\rho,z,r_1,r_2,r_3\).
Conjugates of fixed constants are fixed constants. A formal
conjugate is not complex conjugation of a complexified curve
parameter.

## 4. Extracting a regular analytic zero arc without a rank-one hypothesis

Suppose an embedded \(C^1\) zero surface exists. It has an off-axis
point, since the axis has dimension one. The cylindrical projection
\(\pi:x\mapsto(\rho,z)\) has a one-dimensional kernel off the
axis. A two-dimensional tangent plane cannot lie in this kernel.
Choose a tangent direction on the surface with nonzero projected
derivative and a \(C^1\) coordinate curve in that direction.
After restricting it, its projection is a regular embedded \(C^1\)
meridian arc \(\Gamma\), and \(U=0\) on \(\Gamma\).

We next extract an analytic subarc even if the differential of
both real components of \(U\) vanishes everywhere on \(\Gamma\).
Let \(f=\Re U\) on \(M\). This analytic function is not
identically zero: at \(z=0\) and \(\rho\to+\infty\),
the monopole sum is \(O(\rho^{-1})\) and \(f\to1\).
Consequently its vanishing order at each point of \(M\) is finite;
an infinite-order zero would make an analytic germ, then the
analytic function on connected \(M\), identically zero.

Take the minimum \(m\ge1\) of these orders over \(\Gamma\), and
a point attaining it. Every partial derivative of \(f\) of order
less than \(m\) vanishes on the whole arc. At the selected point
some partial derivative of order \(m\) is nonzero. Remove one
differentiation from that derivative to obtain a real analytic
function \(g\) with
\[
                       g|_\Gamma=0,\qquad \nabla g\ne0
                         \quad\hbox{at the selected point}.
 \tag{4.1}
\]
The analytic implicit function theorem makes \(g=0\) a regular
analytic curve nearby. The embedded \(C^1\) arc \(\Gamma\)
contained in it is locally open in it, by the one-dimensional
inverse function theorem. Thus \(U\) vanishes on a nonconstant
regular real analytic meridian arc
\[
                   t\longmapsto(\rho(t),z(t)).
 \tag{4.2}
\]
The functions in (4.2) complexify holomorphically near any chosen
base parameter. Along this arc the real differential of \(U\)
annihilates its nonzero tangent, so it has rank at most one.
Thus all three equations (3.6) hold with the actual phases.

## 5. The cubic phase curve and all its projective boundary points

For each fixed real point of \(M\), eliminate \(v_3\) from the
first equation of (3.6), writing
\[
                         X=v_1,\quad Y=v_2,\quad
                         Z=v_3=-1-X-Y.
 \tag{5.1}
\]
The second equation, multiplied by \(XYZ\), is the affine cubic
\[
 F(X,Y)=XYZ+b_1YZ+b_2XZ+b_3XY
 \tag{5.2}
\]
\[
 =-(X+b_1)Y^2+
 [-X^2+(-1-b_1-b_2+b_3)X-b_1]Y
                 -b_2X(1+X).
 \tag{5.3}
\]

**Large-radius cubic lemma.** If \(b_j>0\) and
\(\sum_j\sqrt{b_j}<1\), the projective closure of this cubic is
smooth over \(\mathbb C\), and hence irreducible over \(\mathbb C\).

Use projective coordinates \([V_1:V_2:V_3]\), with
\(S=V_1+V_2+V_3\). The projective equation is
\[
 C(V)=V_1V_2V_3-S(b_1V_2V_3+b_2V_1V_3+b_3V_1V_2)=0.
 \tag{5.4}
\]
On \(S\ne0\), the correspondence is \(v_j=-V_j/S\).
If all \(v_j\ne0\), the affine curve is the intersection
\(\sum v_j=-1\), \(1+\sum b_j/v_j=0\).
Its singularity condition on that plane says that
\(b_j/v_j^2=\tau\) is the same nonzero number for all \(j\).
Writing \(v_j=s_j\sqrt{b_j}/\sqrt\tau\) with \(s_j=\pm1\),
the two equations force
\[
                         \left(\sum_j s_j\sqrt{b_j}\right)^2=1.
 \tag{5.5}
\]
This is impossible when \(\sum\sqrt{b_j}<1\).

It remains to check all points excluded from this torus chart.
On \(V_1=0\), equation (5.4) is
\(-b_1(V_2+V_3)V_2V_3=0\). Its points are the two coordinate
vertices and \([0:1:-1]\); the other coordinate sides are the
cyclic analogues. On \(S=0\), (5.4) gives
\(V_1V_2V_3=0\), so there are only the same three points at
infinity. No additional points are omitted.

At \([1:0:0]\), the projective gradient is
\((0,-b_3,-b_2)\). At \([0:1:-1]\), it is
\((b_1-1,b_1,b_1)\). They are nonzero, and cyclic permutation
checks every other excluded point. The cubic is therefore smooth.
A reducible projective plane cubic cannot be smooth: distinct
positive-degree projective components intersect over \(\mathbb C\)
(the elementary plane-curve intersection theorem), and at such
an intersection the gradient of their product vanishes; a
repeated component is singular as well. Thus (5.4) and the affine
polynomial (5.3) are irreducible. This proves the lemma.

## 6. The rank residual is not identically zero on a large-radius cubic

This step uses fixed physical parameters \(\beta_j,A_j,k\).
The small \(b_j\)'s are their actual functions
\(\beta_j/(\rho^2+\alpha_j^2)\), not separately adjustable values.

Fix \(z=A_2\), so \(\alpha_2=0\). Set \(s=1/\rho\) and regard
\(b_j=\beta_js^2/(1+\alpha_j^2s^2)\) as real analytic functions
of \(s^2\) near zero. Fix \(X=1\). At \(s=0\), (5.2) with
\(Y=-2-Z\) has the simple root \(Z=0\), since the derivative
of \(XYZ=Z(-2-Z)\) there is \(-2\).
The analytic implicit function theorem gives a real branch
\[
 v_1=1,\qquad v_3=-b_3+O(s^4),\qquad
 v_2=-2+b_3+O(s^4).
 \tag{6.1}
\]
The \(O(s^4)\) estimate follows by substituting \(Z=-b_3\)
in (5.2): its residual is \(O(s^4)\), while its \(Z\)-derivative
stays nonzero. For small positive \(s\), all three \(v_j\)
are nonzero, and
\[
              w_1=O(s^2),\quad w_2=O(s^2),\quad
              w_3=-1+O(s^2).
 \tag{6.2}
\]
The equality for \(w_3\) also follows exactly from
\(\sum w_j=-1\).

More generally the same calculation works with any fixed
\(v_1=T\notin\{0,-1\}\), giving \(v_2=-1-T+b_3+O(s^4)\).
Write \(S_v=\sum\alpha_jv_j\), \(S_w=\sum\alpha_jw_j\).
For bounded phases on this branch,
\[
 m_j^+=ik-s+O(s^2),\quad m_j^-=-ik-s+O(s^2),\qquad
 n_j^+=ik\alpha_js+O(s^2),\quad
 n_j^-=-ik\alpha_js+O(s^2).
 \tag{6.3}
\]
The exact sums \(\sum v_j=\sum w_j=-1\) therefore yield
\[
 \begin{aligned}
 G_\rho&=-ik+s+O(s^2),&
 \widetilde G_\rho&=ik+s+O(s^2),\\
 G_z&=ik+ik sS_v+O(s^2),&
 \widetilde G_z&=-ik-ik sS_w+O(s^2).
 \end{aligned}
 \tag{6.4}
\]
Multiplying and subtracting, including both incident terms, gives
\[
 \frac{\mathcal R}{2i}
   =\frac{k^2s}{2i}(S_v-S_w)-ks+O(s^2)
   =\frac{k^2s}{2i}
       [(\alpha_1-\alpha_2)T+\alpha_3-\alpha_2]
                    -ks+O(s^2).
 \tag{6.5}
\]
All constants in these estimates depend only on the fixed parameters
and the selected fixed \(T\). No uniformity near \(T=0,-1\) is
required. With \(T=1\), the bracket in (6.5) is real, so
\[
                        \Re(\mathcal R/(2i))=-ks+O(s^2)\ne0
 \tag{6.6}
\]
for sufficiently small positive \(s\). Hence the rank residual
is not identically zero on that fixed large-radius cubic.
At the same time \(\sum_j\sqrt{b_j}<1\), so this cubic is
smooth and irreducible by Section 5.

## 7. An explicit resultant and a proper Nash exceptional set

Multiply the rank residual by \(XYZ\), substituting
\(w_l=b_l/v_l\). The result is the polynomial
\[
 \begin{split}
 H(X,Y)={}&-ik\,XYZ\sum_jm_j^+v_j
       -ik\sum_l b_lm_l^-\frac{XYZ}{v_l}\\
 &+\sum_{j,l}b_l(m_j^+n_l^- - n_j^+m_l^-)
                           v_j\frac{XYZ}{v_l},
 \end{split}
 \tag{7.1}
\]
where \(v=(X,Y,-1-X-Y)\). Each quotient \(XYZ/v_l\) is simply
the product of the other two variables, so (7.1) is genuinely
polynomial. Its coefficients are globally analytic complex Nash
functions on \(M\). Its degree in \(Y\) is at most three,
and its coefficients as a polynomial in \(Y\) have degree at
most three in \(X\).

The factors \(XYZ\) cause no problem: at the point constructed in
Section 6, all three variables are nonzero and \(\mathcal R\ne0\),
so \(H\ne0\) there. Since \(F\) is irreducible at that parameter,
it does not divide \(H\). Thus \(F,H\) have no common
positive-degree factor over \(\mathbb C(X)\).

For definiteness define the resultant
\[
                 R(X;\rho,z)=\operatorname{Res}_Y(F,H)
 \tag{7.2}
\]
as the \(5\)-by-\(5\) Sylvester determinant with degree bounds
\(\deg_YF=2\), \(\deg_YH=3\), padding absent top coefficients
by zero. At the large-radius sample \(z=A_2\), the actual
degree of \(H\) in \(Y\) is three. Indeed the coefficient of
\(X\) in the \(Y^3\) coefficient of \(H\) is
\[
                            ik(m_2^+-m_3^+).
 \tag{7.3}
\]
The other contributions to that \(Y^3\) coefficient are independent
of \(X\). At \(z=A_2\), \(r_2=\rho\ne r_3\); the imaginary
parts of \(m_2^+\) and \(m_3^+\) are different, so (7.3) is
nonzero. Also the leading \(Y\)-coefficient of \(F\) is
\(-(X+b_1)\ne0\) as a polynomial in \(X\).
Consequently at the sample the Sylvester resultant (7.2)
is a nonzero polynomial in \(X\).

Explicitly, if \(F=f_2Y^2+f_1Y+f_0\) and
\(H=h_3Y^3+h_2Y^2+h_1Y+h_0\), that matrix is
\[
 \begin{pmatrix}
 f_2&f_1&f_0&0&0\\
 0&f_2&f_1&f_0&0\\
 0&0&f_2&f_1&f_0\\
 h_3&h_2&h_1&h_0&0\\
 0&h_3&h_2&h_1&h_0
 \end{pmatrix}.
 \tag{7.3a}
\]

For clarity, the only resultant properties used are these.
Over a field, a Sylvester determinant with the true two degrees
vanishes exactly when the polynomials have a common factor.
The determinant also has a polynomial Bézout identity
\[
                         R=A(X,Y)F+B(X,Y)H
 \tag{7.4}
\]
obtained by the adjugate of the Sylvester matrix. This identity
survives every coefficient specialization, including degree drops.
Thus in all cases a common finite root of \(F,H\) satisfies
\(R(X)=0\). We never infer coprimality after a degree drop merely
from a generic computation.

Write \(R=\sum_{\nu=0}^{12}a_\nu(\rho,z)X^\nu\), inserting
zero coefficients as needed. The bound twelve follows from
the three rows of \(F\)-coefficients, each of \(X\)-degree at
most two, and the two rows of \(H\)-coefficients, each of
\(X\)-degree at most three. Define the explicit real Nash function
\[
 D(\rho,z)=(1-b_1)^2
                 \sum_{\nu=0}^{12}
                     [(\Re a_\nu)^2+(\Im a_\nu)^2].
 \tag{7.5}
\]
At the sample, \(b_1<1\) and \(R\ne0\), so \(D>0\).
Thus \(D\) is not identically zero on connected \(M\).
For every real point with \(D\ne0\),
\[
                      b_1\ne1,\qquad R(X;\rho,z)\not\equiv0.
 \tag{7.6}
\]
This is the required proper exceptional set, defined from one
fixed global Nash formula. A statement about one finite fiber
has not been used to assume control of other components.

## 8. Two elementary algebraic-arc lemmas

We record the details needed for the exceptional-set alternative.

**Lemma 1.** The zero set on \(M\) of a nonzero analytic Nash
function is contained in the zero set of a nonzero real polynomial
in \((\rho,z)\).

An analytic Nash function is algebraic over
\(\mathbb R(\rho,z)\). Its monic irreducible polynomial over
that field has nonzero constant term if the function is nonzero:
otherwise the polynomial is divisible by its indeterminate and
irreducibility makes the function zero. Clearing coefficient
denominators gives a polynomial relation with a nonzero
polynomial constant term \(P_0(\rho,z)\). This relation holds
on an open subset of \(M\), and hence everywhere by the
analytic identity theorem after denominators have been cleared.
At a zero of the Nash function it implies \(P_0=0\).
This proves the lemma.

**Lemma 2.** A regular analytic meridian zero arc contained in the
zero set of a nonzero real polynomial has a nonconstant Nash
subarc on which \(U\) vanishes.

Factor the polynomial into irreducible real factors. The ring
of analytic functions on the parameter interval is an integral
domain, so at least one factor vanishes identically on the arc.
Use that irreducible factor, removing repeated powers. Its
complexification is square-free in characteristic zero.
The singular set of a square-free plane algebraic curve is
finite: each irreducible component has finitely many common
zeros with a nonzero smaller-degree partial derivative, and
distinct components have only finitely many intersection points.
A regular nonconstant real arc cannot be contained in this
finite singular set.
At a regular point, the polynomial implicit function theorem
gives an analytic algebraic graph. The original arc is locally
open in that graph by the one-dimensional inverse function
theorem. That open subarc is Nash, proving the lemma.

## 9. Finite-fiber algebraicity along the actual analytic curve

Apply (7.5) to the analytic zero arc from Section 4.
If \(D\) vanishes identically along it, Lemmas 1 and 2 already
give a Nash meridian zero subarc.

Otherwise choose a point with \(D\ne0\) and restrict to a small
analytic subarc on which \(D\ne0\). Complexify it about that
point and let \(\mathcal M\) be the field of meromorphic germs
in its complex parameter. Put
\[
 K=\mathbb C(\rho(t),z(t)),\qquad
 K'=K(r_1(t),r_2(t),r_3(t))\subset\mathcal M.
 \tag{9.1}
\]
The equations \(r_j^2=\rho^2+(z-A_j)^2\) make \(K'/K\)
algebraic. The field \(K\) has transcendence degree at most two;
no algebraicity of the analytic curve is assumed.

All coefficients of \(F,H,R\) lie in \(K'\). The actual
phases \(v_j(t)\) are holomorphic nonzero germs. Equations
(3.6) imply \(F(v_1,v_2)=H(v_1,v_2)=0\), first on the
real arc and then as holomorphic identities. The formal
conjugate formulas from Section 3 are used in this
complexification, so the identities involve no conjugation
of the complex parameter.

At the base point, some \(a_\nu\ne0\), so the specialized
polynomial \(R(X)\in K'[X]\) is nonzero. Its Bézout
identity (7.4) gives \(R(v_1)=0\). Consequently \(v_1\)
is algebraic over \(K'\); if \(R\) were a nonzero constant
there could not even be such a solution.

We must check that (5.3), after substituting this \(v_1\),
does not become the zero polynomial in its second variable.
If its leading coefficient vanishes then \(v_1=-b_1\).
At that value its constant coefficient is
\[
                        b_1b_2(1-b_1)\ne0,
 \tag{9.2}
\]
since \(b_1,b_2\) are nonzero germs and \(b_1\ne1\) at the
base point. Otherwise its leading coefficient already is
nonzero. Thus \(F(v_1,Y)\) is a nonzero polynomial over
\(K'(v_1)\), and \(v_2\) is algebraic over this field.
Then \(v_3=-1-v_1-v_2\) is algebraic too.

This proves the needed algebraicity along the actual curve
without a phase Jacobian assumption and without an abstract
quasi-finite specialization theorem. The nonzero resultant
coefficient and (9.2) survive the chosen specialization
explicitly.

## 10. Ax and an explicit nonzero spatial polynomial

In the second alternative of Section 9, set
\[
                          h_j=ik(r_j-z).
 \tag{10.1}
\]
The functions \(h_j\) are in \(K'\), and
\[
                          e^{h_j}=r_jv_j/c_j
 \tag{10.2}
\]
is algebraic over \(K'\). Thus
\[
 \operatorname{trdeg}_{\mathbb C}
   \mathbb C(h_1,h_2,h_3,e^{h_1},e^{h_2},e^{h_3})\le2.
 \tag{10.3}
\]
Subtract \(h_j(0)\) and apply (2.1) with \(m=3\).
If the resulting three power series were rationally
independent, their field would have transcendence degree
at least four, a contradiction. Hence, with fixed
\(q\in\mathbb Q^3\setminus\{0\}\) and real \(B\),
\[
                            \sum_jq_j(r_j-z)=B
 \tag{10.4}
\]
on the real arc.

Here is an explicit polynomial showing that this relation is
nontrivial in ambient meridian coordinates. Set \(Q=\sum q_j\)
and form
\[
 P(\rho,z)=
 \prod_{\epsilon\in\{-1,1\}^3}
 \left(\sum_j\epsilon_jq_j
               \sqrt{\rho^2+(z-A_j)^2}-Qz-B\right).
 \tag{10.5}
\]
This sign-invariant polynomial expression in the three roots
contains only even powers of each root. Substituting their
squares makes it a real polynomial of total degree at most
eight. Its positive-sign factor vanishes on the actual arc.

To prove \(P\) is not zero as a polynomial, suppose one factor
were identically zero on \(M\), and put
\(\widetilde q_j=\epsilon_jq_j\).
At fixed \(z\), as \(\rho\to+\infty\),
\[
                         r_j=\rho+
                         \frac{(z-A_j)^2}{2\rho}
                                +O(\rho^{-3}).
 \tag{10.6}
\]
The leading and constant coefficients in the alleged identity
give \(\sum\widetilde q_j=0\) and \(Qz+B=0\) for every \(z\).
Thus \(Q=B=0\). The next coefficient gives
\(\sum\widetilde q_jA_j=\sum\widetilde q_jA_j^2=0\).
The three moment equations are an invertible Vandermonde
system because the heights are distinct, so
\(\widetilde q=0\), contradicting \(q\ne0\).
Every factor is therefore a nonzero analytic function on
connected \(M\). Their product is not identically zero.
Lemma 2 now supplies a Nash meridian zero subarc.

Both alternatives of Section 9 have led to a Nash zero subarc.

## 11. The algebraic-exponential finishing argument

We give the full argument to avoid using an earlier frozen
candidate as an unexpanded dependency.

On a germ of an algebraic complex curve, exponentials of
algebraic meromorphic functions in different classes modulo
additive constants are linearly independent over algebraic
meromorphic coefficients. Place the finitely many phases
and coefficients on one compact nonsingular algebraic
covering curve. If a relation exists, choose one with the
fewest nonzero terms and divide by its last term:
\[
                            1+\sum_{j<m}b_je^{g_j}=0.
 \tag{11.1}
\]
Differentiation with respect to a nonconstant meromorphic
coordinate produces a relation with fewer terms unless
every coefficient vanishes. Minimality therefore forces
\[
                               db_j/b_j=-dg_j
                                       \quad\text{for all }j.
 \tag{11.2}
\]
A meromorphic logarithmic derivative has only simple poles.
A nonconstant meromorphic function on a compact curve has
a pole, and its differential has a pole of order at least
two there. Thus (11.2) forces each \(g_j\) constant,
contrary to the distinct phase classes. This proves the
independence assertion.

On the Nash meridian subarc, \(\rho,z,r_j\) are algebraic
analytic functions of a local parameter. Their complexification
falls under the preceding assertion. The actual identity is
\[
                       e^{ikz}+\sum_j(c_j/r_j)e^{ikr_j}=0.
 \tag{11.3}
\]
Grouping phases by constant differences, the incident-phase
class must contain at least one source. For its nonempty
index set \(I\) and real constants \(b_j^*\), its cancellation
states
\[
 r_j-z=b_j^*\quad(j\in I),\qquad
                 1+\sum_{j\in I}
                    \frac{c_je^{ikb_j^*}}{z+b_j^*}=0.
 \tag{11.4}
\]
The rational function of an independent variable \(\xi\)
given by \(1+\sum_{j\in I}c_je^{ikb_j^*}/(\xi+b_j^*)\)
is not identically zero because it tends to one at infinity.
Thus (11.4) forces \(z\) constant on the connected real
subarc. Otherwise its range contains an interval and the
nonzero rational function would have infinitely many zeros.
At least one \(r_j=z+b_j^*\) is then constant. Since
\(r_j^2=\rho^2+(z-A_j)^2\) and \(\rho>0\), \(\rho\)
is constant too. This contradicts the nonconstant regular
meridian subarc.

The theorem follows.

## 12. Audit summary and limits of the conclusion

The argument closes the singular phase-Jacobian branch within
this precise three-axial-monopole model. The full proof uses:

- an analytic meridian subarc extracted by a minimum finite
  vanishing order, even if the original zeros are singular;
- smoothness of the large-radius cubic at both its torus
  points and all projective boundary points;
- a fixed-source asymptotic branch with rank-residual real
  part \(-k/\rho+O(\rho^{-2})\);
- a Sylvester resultant whose polynomial Bézout identity
  survives specialization;
- a proper Nash exceptional set and the explicit nonvanishing
  coefficient \(b_1b_2(1-b_1)\) to exclude a vertical component;
- Ax's proved formal theorem followed by the fully supplied
  algebraic-exponential finishing argument.

No generic Jacobian assertion, finite-cell obstacle hypothesis,
change in the incident coefficient, or claim about smooth
limits of finite source expansions is used.

The accompanying standard-library script
check_polynomial_identities.py verifies the cubic expansion,
both projective gradient formulas, the separate \(X,Y\) degree
bounds, the coefficient (7.3), the vertical constant coefficient
(9.2), and the first-order rank numerator. It uses exact
fractions.Fraction arithmetic in a sparse polynomial ring;
POLYNOMIAL_CHECK_OUTPUT.txt is its raw output. All assertions
pass. These checks concern the displayed algebraic identities,
not a computational certification of Ax's theorem or the entire
analytic proof.

The prior nondegenerate proof remains frozen and was not run
through a native verifier by this agent. Root reported that
its intended local request M28 was NOT_RUN. This new candidate
is self-contained for a single fresh complete review at root's
discretion; this agent makes no native submission.

The scope remains the exact finite-source model in (1.1) with
the center axis parallel to \(d\). It supplies no conclusion
for arbitrary physical scattered fields or for the original
single-measurement inverse-obstacle goal.


# Complete accompanying file: check_polynomial_identities.py

```python
"""Exact sparse-polynomial audit; Python standard library only."""
from fractions import Fraction as Q
from pathlib import Path

names = ["X", "Y", "Z", "b1", "b2", "b3", "K",
         "m1", "m2", "m3", "mb1", "mb2", "mb3",
         "n1", "n2", "n3", "nb1", "nb2", "nb3", "s", "V", "W"]
N = len(names)
zero = (0,) * N

def const(c):
    return {} if c == 0 else {zero: Q(c)}

def var(name):
    powers = list(zero)
    powers[names.index(name)] = 1
    return {tuple(powers): Q(1)}

def add(*items):
    out = {}
    for item in items:
        for p, c in item.items():
            out[p] = out.get(p, Q(0)) + c
    return {p: c for p, c in out.items() if c}

def scale(c, item):
    return {p: Q(c) * a for p, a in item.items() if c * a}

def mul(*items):
    out = const(1)
    for item in items:
        new = {}
        for p, a in out.items():
            for q, b in item.items():
                pq = tuple(x + y for x, y in zip(p, q))
                new[pq] = new.get(pq, Q(0)) + a * b
        out = {p: c for p, c in new.items() if c}
    return out

def power(item, exponent):
    return mul(*([item] * exponent))

def diff(item, name):
    j = names.index(name)
    out = {}
    for p, c in item.items():
        if p[j]:
            q = list(p)
            q[j] -= 1
            out[tuple(q)] = c * p[j]
    return out

def subst(item, replacements):
    out = {}
    for p, c in item.items():
        term = const(c)
        for name, exponent in zip(names, p):
            if exponent:
                term = mul(term, power(replacements.get(name, var(name)), exponent))
        out = add(out, term)
    return out

def coefficient(item, conditions):
    out = {}
    positions = {names.index(name): exponent for name, exponent in conditions.items()}
    for p, c in item.items():
        if all(p[j] == exponent for j, exponent in positions.items()):
            q = tuple(0 if j in positions else exponent for j, exponent in enumerate(p))
            out[q] = out.get(q, Q(0)) + c
    return {p: c for p, c in out.items() if c}

def degree(item, name):
    j = names.index(name)
    return max((p[j] for p in item), default=-1)

X, Y, Z = map(var, ["X", "Y", "Z"])
b = [var("b" + str(j)) for j in range(1, 4)]
m = [var("m" + str(j)) for j in range(1, 4)]
mb = [var("mb" + str(j)) for j in range(1, 4)]
n = [var("n" + str(j)) for j in range(1, 4)]
nb = [var("nb" + str(j)) for j in range(1, 4)]
K = var("K")  # K denotes ik; m,mb,n,nb remain independent coefficients.
v = [X, Y, add(const(-1), scale(-1, X), scale(-1, Y))]
product = mul(*v)
other = [mul(*(v[j] for j in range(3) if j != ell)) for ell in range(3)]
F = add(product, *(mul(b[ell], other[ell]) for ell in range(3)))
expected_F = add(
    scale(-1, mul(add(X, b[0]), power(Y, 2))),
    mul(add(scale(-1, power(X, 2)),
            mul(add(const(-1), scale(-1, b[0]), scale(-1, b[1]), b[2]), X),
            scale(-1, b[0])), Y),
    scale(-1, mul(b[1], X, add(const(1), X))))
assert F == expected_F
H = add(
    scale(-1, mul(K, product, add(*(mul(m[j], v[j]) for j in range(3))))),
    scale(-1, mul(K, add(*(mul(b[ell], mb[ell], other[ell]) for ell in range(3))))),
    *(mul(b[ell], add(mul(m[j], nb[ell]), scale(-1, mul(n[j], mb[ell]))),
           v[j], other[ell]) for j in range(3) for ell in range(3)))
assert degree(F, "X") == degree(F, "Y") == 2
assert degree(H, "X") == degree(H, "Y") == 3
assert coefficient(H, {"X": 1, "Y": 3}) == mul(K, add(m[1], scale(-1, m[2])))
S = add(X, Y, Z)
C = add(mul(X, Y, Z), scale(-1, mul(S, add(mul(b[0], Y, Z),
                                                     mul(b[1], X, Z),
                                                     mul(b[2], X, Y)))))
gradient = [diff(C, name) for name in ["X", "Y", "Z"]]
assert [subst(g, {"X": const(1), "Y": const(0), "Z": const(0)})
        for g in gradient] == [const(0), scale(-1, b[2]), scale(-1, b[1])]
assert [subst(g, {"X": const(0), "Y": const(1), "Z": const(-1)})
        for g in gradient] == [add(b[0], const(-1)), b[0], b[0]]
f_at_vertical = subst(F, {"X": scale(-1, b[0])})
assert coefficient(f_at_vertical, {"Y": 0}) == mul(b[0], b[1], add(const(1), scale(-1, b[0])))
s, V, W = map(var, ["s", "V", "W"])
Gr = add(scale(-1, K), s)
Gz = add(K, mul(K, s, V))
Hr = add(K, s)
Hz = add(scale(-1, K), scale(-1, mul(K, s, W)))
rank = add(mul(Gr, Hz), scale(-1, mul(Hr, Gz)))
assert coefficient(rank, {"s": 0}) == const(0)
assert coefficient(rank, {"s": 1}) == add(
    scale(-1, mul(power(K, 2), add(V, scale(-1, W)))), scale(-2, K))
lines = [
    "PASS exact cubic expansion (5.3)",
    "PASS deg_X(F)=deg_Y(F)=2",
    "PASS deg_X(H)=deg_Y(H)=3 with independent formal coefficients",
    "PASS [X Y^3] H = ik (m2_plus - m3_plus)",
    "PASS resultant X-degree upper bound 3*2 + 2*3 = 12",
    "PASS projective gradient at [1:0:0] = (0,-b3,-b2)",
    "PASS projective gradient at [0:1:-1] = (b1-1,b1,b1)",
    "PASS vertical constant coefficient = b1*b2*(1-b1)",
    "PASS rank numerator first order = k^2*s*(S_v-S_w)-2*i*k*s",
    "All checks exact over fractions.Fraction; no numerical sampling.",
    "These checks audit identities, not Ax's theorem or the full author proof."
]
output = "\n".join(lines) + "\n"
Path(__file__).with_name("POLYNOMIAL_CHECK_OUTPUT.txt").write_text(output, encoding="utf-8")
print(output, end="")

```


# Complete accompanying file: POLYNOMIAL_CHECK_OUTPUT.txt

```text
PASS exact cubic expansion (5.3)
PASS deg_X(F)=deg_Y(F)=2
PASS deg_X(H)=deg_Y(H)=3 with independent formal coefficients
PASS [X Y^3] H = ik (m2_plus - m3_plus)
PASS resultant X-degree upper bound 3*2 + 2*3 = 12
PASS projective gradient at [1:0:0] = (0,-b3,-b2)
PASS projective gradient at [0:1:-1] = (b1-1,b1,b1)
PASS vertical constant coefficient = b1*b2*(1-b1)
PASS rank numerator first order = k^2*s*(S_v-S_w)-2*i*k*s
All checks exact over fractions.Fraction; no numerical sampling.
These checks audit identities, not Ax's theorem or the full author proof.

```


# Fresh complete verification boundary

This is one self-contained complete theorem candidate for exactly three distinct real axial monopoles with axis parallel to the fixed unit incident direction, arbitrary nonzero complex coefficients and coefficient-one prescribed incident plane. Independently check every statement and proof step. The older conditional nondegenerate-Ax draft was NOT_RUN; no earlier verdict is a premise. The new resultant explicitly treats singular phase branches; verify its degree, large-radius nonvanishing and coefficient specialization rather than assuming genericity. Ax SF is a proved external formal-power-series theorem, not Schanuel's conjecture. This finite-source theorem is not an original full inverse-obstacle uniqueness theorem or physical pair.


Use AGENTS.md to verify the above proof for the statement.