# Three axial monopoles: exclusion on every nondegenerate phase branch

Contract A_INDEPENDENT_RELAY_V1_20260908. Independent A-only bounded
research candidate, 2026-09-09. No native verification is claimed.

## 1. Exact conclusion and the remaining case

Fix the original \(k>0\) and unit illumination direction \(d\). Let three
distinct real centers lie on one line parallel to \(d\), and let all
three complex monopole coefficients be nonzero. Consider exactly
\[
 U(x)=e^{ikd\cdot x}+
       \sum_{j=1}^3 c_j\frac{e^{ik|x-a_j|}}{|x-a_j|}.       \tag{1.1}
\]
At an off-axis point define the real \(3\)-by-\(3\) phase Jacobian
\(\mathcal J\) explicitly in Section 2.

**Theorem.** If an embedded \(C^1\) two-dimensional zero patch of
\(U\), away from its centers, contains an off-axis point \(x_0\), then
\[
                         \det\mathcal J(x_0)=0.           \tag{1.2}
\]
Equivalently, no such patch passes through a point where the
first-order zero/rank system has invertible phase Jacobian.

The proof uses Ax's proved formal-power-series theorem, not Schanuel's
unproved conjecture for complex numbers. It establishes all hypotheses
after restriction to a complexified meridian curve; it does not assume
that an arbitrary algebraic relation remains nontrivial upon
restriction.

More precisely, on an invertible phase branch a hypothetical zero
curve would force a nonzero rational relation
\[
             \sum_{j=1}^3q_j(r_j-z)=B,\qquad
                q\in\mathbb Q^3\setminus\{0\},\quad B\in\mathbb R.
                                                               \tag{1.3}
\]
Its eight sign conjugates give a nonzero real polynomial constraint
in \((\rho,z)\) of degree at most eight. This supplies a Nash meridian
subarc, on which elementary algebraic-exponential independence gives
the contradiction.

The unresolved case is precise: a possible zero surface could lie
entirely in the locus \(\det\mathcal J=0\). No claim here excludes that
locus, proves a finite-fiber phase projection there, or treats three
centers not collinear with the illumination direction. A compact
smooth zero boundary would have off-axis patches, but this theorem
only requires its phase Jacobian to be singular on all such patches.
The original physical inverse-obstacle goal remains open.

## 2. The pointwise phase system and its Jacobian

Choose \(a_\perp\perp d\) on the center line and distinct real heights
\(A_j\) such that \(a_j=a_\perp+A_jd\). Use
\[
 \rho=|(I-dd^T)(x-a_\perp)|>0,\qquad z=d\cdot x,\qquad
 r_j=\sqrt{\rho^2+(z-A_j)^2}.
                                                               \tag{2.1}
\]
Thus \(U\) is independent of azimuth, and its incident term is
\(p=e^{ikz}\), with coefficient exactly one.

At any point put
\[
 v_j=\frac{c_j}{r_j}e^{ik(r_j-z)},\qquad
 B_{j\rho}=(ik-r_j^{-1})\frac{\rho}{r_j}v_j,\qquad
 B_{jz}=(ik-r_j^{-1})\frac{z-A_j}{r_j}v_j,
                                                               \tag{2.2}
\]
\[
 G_\rho=\sum_j B_{j\rho}=p^{-1}U_\rho,\qquad
 G_z=ik+\sum_j B_{jz}=p^{-1}U_z.                            \tag{2.3}
\]
Temporarily varying each \(v_j\) independently by \(v_j e^{i\phi_j}\)
while fixing \((\rho,z)\), the three real equations are
\[
 F_1=\Re(1+\sum_jv_j)=0,\qquad
 F_2=\Im(1+\sum_jv_j)=0,\qquad
 F_3=\Im(G_\rho\overline{G_z})=0.                           \tag{2.4}
\]
The first two are the zero equation and the last is real differential
rank at most one. Multiplication of the total gradient by \(p^{-1}\)
does not affect that rank. Axial symmetry makes this the only
meridional rank minor.

The columns of \(\mathcal J=\partial_\phi(F_1,F_2,F_3)\) are
\[
 \mathcal J_{1j}=-\Im v_j,\qquad
 \mathcal J_{2j}=\Re v_j,\qquad
 \mathcal J_{3j}=
  \Re\!\left(B_{j\rho}\overline{G_z}
                    -G_\rho\overline{B_{jz}}\right).       \tag{2.5}
\]
Indeed a phase derivative multiplies each corresponding \(B\) by
\(i\); differentiating \(F_3\) gives (2.5). This determinant is
defined directly from the actual field, without a choice of phase
angle branches. If \(G_\rho=G_z=0\), its third row is zero.

For a Nash parametrization of the independent phases near a base point
\((\rho_0,z_0)\), write \(r_j^0=r_j(\rho_0,z_0)\), and fix
\[
 \gamma_j=c_j e^{ik(r_j^0-z_0)},\qquad
 v_j(\rho,z,t)=\frac{\gamma_j}{r_j}
                     \frac{1+it_j}{1-it_j}.               \tag{2.6}
\]
Here \(t_j\) is real, \(t_j=0\) at the base point, and the prescribed
modulus \(|v_j|=|c_j|/r_j\) holds exactly. Equations (2.2)--(2.4) with
these substituted values define real Nash functions of
\((\rho,z,t_1,t_2,t_3)\). Their derivative in \(t\) at the base point
is \(2\mathcal J\).

The actual local phase choice is
\[
 t_j^{\rm act}(\rho,z)=
  \tan\!\left(\frac{k[(r_j-z)-(r_j^0-z_0)]}{2}\right).       \tag{2.7}
\]
These functions are analytic near the base point, but are not
assumed Nash on a spatial neighborhood.

## 3. The exact Ax theorem used, and the original source access

The following one-variable statement is sufficient:

**Ax's formal-power-series theorem.** For
\(f_1,\ldots,f_m\in t\mathbb C[[t]]\) linearly independent over
\(\mathbb Q\),
\[
 \operatorname{trdeg}_{\mathbb C}
     \mathbb C(f_1,\ldots,f_m,e^{f_1},\ldots,e^{f_m})
                         \ge m+1.                         \tag{3.1}
\]

Ax explicitly gives (3.1) as statement (SF) on printed page 483 of
his own paper *Transcendence and differential algebraic geometry*,
ICM Nice 1970, volume 1, pp. 483--485, and immediately identifies it
as a consequence of his Theorem 1. The original scanned page was
visually read: the hypotheses are \(f_j\in t\mathbb C[[t]]\), and the
inequality is \(\ge m+1\). The OCR incorrectly rendered several
inequality signs as strict inequalities. This paper refers to Ax's
then forthcoming Annals paper for the full result.
[Original IMU-hosted proceedings](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf).

The Annals publisher's metadata for *On Schanuel's conjectures*,
93 (1971), pp. 252--268, DOI 10.2307/1970774, was read. Its JSTOR
full-text endpoints did not expose the article in this session.
Accordingly this packet does not claim to have read the Annals
Theorem 3 itself.
[Original Annals record](https://annals.math.princeton.edu/1971/93-2/p03).

As a cross-check, Pong's original research paper, *Applications of
differential algebra to algebraic independence of arithmetic functions*,
Acta Arithmetica 172.2 (2016), Theorem 1.1, printed p. 149, explicitly
attributes the stronger differential-field inequality to Ax's
Theorem 3. Its hypotheses and inequality were read in full. We do not
need that stronger formulation in the proof below.
[Pong's publisher-hosted paper](https://www.impan.pl/shop/publication/transaction/download/product/91275).

The source bytes are archived privately under
relay/.runtime/literature/continuation005/ax_nondegenerate/,
including the full IMU volume, a three-page extraction, the three-page
OCR, and a rendering of printed p. 483. PRIVATE_SOURCE_MANIFEST.json
records absolute paths and SHA-256 values. No source scan or OCR is
included in this public-facing proof directory. The exact source
statement is an external proved theorem; no independent reproof or
native verification of Ax's theorem is asserted.

## 4. A hypothetical surface gives an analytic meridian zero curve

Suppose a \(C^1\) zero patch \(S\) passes through an off-axis point
where \(\det\mathcal J\ne0\). The differential of \(U\), as a real
map to \(\mathbb R^2\), vanishes on the two-dimensional tangent plane
of \(S\), so its rank is at most one. Therefore (2.4) holds on \(S\).
Its rank at the specified point is not zero: otherwise both \(G\)'s
would vanish, making the third row of \(\mathcal J\) zero.

Thus one real component of \(U\), possibly after multiplying \(U\)
by a fixed unit complex number, has a nonzero gradient. Its zero set
is a real analytic surface \(M\) near the point. Shrink so that the
gradient stays nonzero. The inclusion \(S\subset M\) between two
two-dimensional embedded \(C^1\) manifolds is locally open: in
compatible coordinate charts its derivative is an isomorphism, so
the ordinary inverse function theorem applies.

Since \(U\) is independent of azimuth, a local cylindrical chart
identifies \(M\) with an analytic meridian curve times an azimuthal
interval. The open subpatch of \(S\) therefore contains the product
of a nonconstant regular real analytic meridian arc
\[
                  t\longmapsto(\rho(t),z(t))               \tag{4.1}
\]
with an azimuthal interval, and \(U(\rho(t),z(t))=0\).
After shrinking, \(\rho(t)>0\), all \(r_j(t)>0\), and
\(\det\mathcal J\ne0\) on the arc.

We may choose a meridian coordinate as parameter, subtract its base
value, and arrange \(t=0\) at the base point. The analytic functions
in (4.1), all positive-root distance branches, and (2.7) extend
holomorphically to a complex disk about zero.

## 5. Algebraicity survives restriction by a Jacobian argument

Let \(\mathcal M\) be the field of meromorphic germs in the complex
parameter \(t\) from Section 4, and set
\[
             K=\mathbb C(\rho(t),z(t))\subset\mathcal M.
                                                               \tag{5.1}
\]
It has transcendence degree at most two over \(\mathbb C\).
Do not replace this with a presumed transcendence degree one: an
analytic curve need not be algebraic.

The distances are algebraic over \(K\) by
\[
                 r_j^2-\rho^2-(z-A_j)^2=0.                 \tag{5.2}
\]
Substituting (2.6) into (2.4), then clearing the denominators
\(r_j\) and \(1+t_j^2\), gives three polynomial equations in
\((\rho,z,r_1,r_2,r_3,t_1,t_2,t_3)\), with fixed real constants
depending on \(k,A_j,\Re\gamma_j,\Im\gamma_j\).
All denominators are nonzero at the base point. They remain
nonzero as germs.

Here complexification means the holomorphic extension of the real
rational equations. For example the expression denoted by the
conjugate of the Cayley quotient on the real locus extends as
\((1-it_j)/(1+it_j)\); it does not apply complex conjugation to the
complex parameter \(t\). Conjugates of the fixed \(\gamma_j\)'s remain
fixed constants. Thus these are genuine polynomial identities over
\(K\), as required in the next paragraph.

Along the actual zero curve these polynomials hold with
\(t_j=t_j^{\rm act}(t)\). Their Jacobian in these three unknown
phase variables is invertible. Clearing denominators multiplies
each Jacobian row by its nonzero denominator on the zero locus;
terms differentiating the denominator have zero numerator there.
The full six-equation system including (5.2) has invertible
Jacobian in the six unknowns \((r_1,r_2,r_3,t_1,t_2,t_3)\):
its diagonal blocks are \(\operatorname{diag}(2r_j)\) and the
invertible phase Jacobian.

For completeness, the precise algebraic consequence remains valid
after arbitrary specialization to the analytic curve. Let
\[
             L=K(r_1,r_2,r_3,t_1^{\rm act},
                                      t_2^{\rm act},t_3^{\rm act}).
\]
Take Kähler differentials over \(K\) of the six polynomial
identities. The invertible Jacobian forces the differentials of
all six generators to vanish. Consequently \(\Omega_{L/K}=0\).
For a finitely generated field extension of characteristic zero,
the dimension of \(\Omega_{L/K}\) over \(L\) equals
\(\operatorname{trdeg}_K L\): choose a transcendence basis,
differentiate its freely generated rational field, and use
separability of the remaining finite algebraic extension.
It follows that \(L/K\) is algebraic.

In particular, setting
\[
 h_j=ik(r_j-z),
\]
we have \(h_j\in L\), and (2.6)--(2.7) give
\[
 e^{h_j}=e^{ik(r_j^0-z_0)}
                  \frac{1+i t_j^{\rm act}}{1-i t_j^{\rm act}}
                           \in L.
                                                               \tag{5.3}
\]
Therefore
\[
 \operatorname{trdeg}_{\mathbb C}
       \mathbb C(h_1,h_2,h_3,e^{h_1},e^{h_2},e^{h_3})\le2.
                                                               \tag{5.4}
\]

This argument avoids a genuine specialization trap. A polynomial
relation proving that an ambient Nash function is algebraic can
specialize to the zero polynomial on a special curve. Here it is
the explicit system and its invertible unknown-variable Jacobian
that establish algebraicity over the specialized field \(K\).

## 6. Ax forces a nontrivial degree-eight spatial relation

Put \(f_j=h_j-h_j(0)\in t\mathbb C[[t]]\). Subtracting the
constants and multiplying the exponentials by nonzero constants
do not change the field in (5.4).
If the three \(f_j\)'s were \(\mathbb Q\)-linearly independent,
(3.1) with \(m=3\) would give transcendence degree at least four,
contradicting (5.4). Hence there is a fixed
\(q\in\mathbb Q^3\setminus\{0\}\) with
\(\sum_jq_j(h_j-h_j(0))=0\). Restrict back to the real arc
and divide by \(ik\) to obtain (1.3), with real \(B\).

One can in fact apply (3.1) to two independent members of a rational
basis and conclude that the phase span modulo constants has rank
at most one. The weaker conclusion (1.3) suffices, and avoids any
need to classify the rank-one phase combinations.

It is essential to prove that (1.3) is a nontrivial spatial
constraint. Set \(Q=q_1+q_2+q_3\) and form
\[
 P(\rho,z)=
   \prod_{s\in\{-1,1\}^3}
       \left(\sum_{j=1}^3 s_jq_j
             \sqrt{\rho^2+(z-A_j)^2}-Qz-B\right).
                                                               \tag{6.1}
\]
As a polynomial expression in three formal square roots and \(z\),
this product is invariant under changing the sign of each root.
It therefore contains only even powers of each root. Substitution
of \(r_j^2=\rho^2+(z-A_j)^2\) proves that \(P\) is a real
polynomial in \((\rho,z)\), of total degree at most eight.
The all-positive factor vanishes on the arc.

No factor in (6.1) is identically zero on the connected half-plane
\(\rho>0\). To prove this, suppose for some fixed signs, with
\(\widetilde q_j=s_jq_j\),
\[
                  \sum_j\widetilde q_j r_j-Qz-B\equiv0.
                                                               \tag{6.2}
\]
For fixed real \(z\) and \(\rho\to+\infty\),
\[
 r_j=\rho+\frac{(z-A_j)^2}{2\rho}+O(\rho^{-3}).
                                                               \tag{6.3}
\]
The leading and constant terms in (6.2) imply
\(\sum_j\widetilde q_j=0\) and \(Qz+B=0\) for every real \(z\).
Thus \(Q=B=0\). The coefficient of \(1/\rho\) then gives
\[
       \sum_j\widetilde q_j A_j=0,\qquad
       \sum_j\widetilde q_j A_j^2=0.
                                                               \tag{6.4}
\]
Together with the zeroth moment these are a Vandermonde system
with distinct \(A_1,A_2,A_3\). Hence \(\widetilde q=0\), a
contradiction.
Real analytic functions on a connected open set form an integral
domain, so the product of these eight nonzero analytic functions
is not identically zero. Therefore \(P\) is a nonzero polynomial.

## 7. Extracting an algebraic meridian subarc

The nonconstant analytic curve (4.1) lies in \(P=0\). Factor
the nonzero polynomial \(P\) over \(\mathbb R\). Analytic
functions on the connected parameter interval form an integral
domain, so some nonconstant irreducible real factor \(P_0\)
vanishes identically on the arc.

There is a point on the arc where \(\nabla P_0\ne0\).
Here are algebraic details covering repeated factors and
singularities. Use the irreducible factor just selected, rather
than the possibly repeated product \(P\). In characteristic
zero its complexification is square-free: real irreducibility
allows either one complex irreducible factor or a pair of
distinct conjugate factors, each with multiplicity one.
The singular set of a square-free complex plane algebraic
curve is finite. Indeed it consists of finitely many pairwise
component intersections and the finite singular sets of the
individual irreducible curves; finiteness follows from the
absence of a common curve component between an irreducible
factor and a nonzero partial derivative of smaller degree.
A nonconstant regular real analytic arc cannot be contained
in this finite set.

At such a regular point, the polynomial implicit function
theorem represents \(P_0=0\) locally by a real analytic
algebraic graph. The original regular curve is locally open
in that graph by the one-dimensional inverse function theorem.
Thus there is a nonconstant Nash meridian subarc on which
the actual \(U\) vanishes.

No general smooth-surface algebraicity or finite-cell geometry
of an obstacle is used here.

## 8. Why an axial finite monopole sum has no Nash meridian zero arc

We include the complete algebraic-exponential finishing argument;
the frozen preceding report is not an unexpanded proof dependency.

First, on a germ of an algebraic complex curve, exponentials of
meromorphic algebraic functions belonging to different classes
modulo additive constants are linearly independent over algebraic
meromorphic coefficients.
To prove it, place the finitely many phases and coefficients on a
common compact nonsingular algebraic covering curve, so they are
single-valued meromorphic functions there. Suppose a nonzero
relation with the fewest terms exists and divide by its last term:
\[
                         1+\sum_{j<m} b_j e^{g_j}=0.
                                                               \tag{8.1}
\]
Differentiating with respect to any nonconstant meromorphic
coordinate gives a relation with at most \(m-1\) terms, unless
every coefficient is zero. Minimality forces
\[
                          db_j/b_j=-dg_j
                           \quad\hbox{for all }j.          \tag{8.2}
\]
A logarithmic derivative of a nonzero meromorphic function has
at most simple poles. A nonconstant meromorphic function on a
compact curve has a pole, and its differential has a pole of
order at least two there. Thus (8.2) forces every \(g_j\) to
be constant, contrary to the distinct phase classes.
This proves the independence assertion.

On the Nash meridian subarc, \(\rho,z,r_1,r_2,r_3\) are
algebraic analytic functions of a local coordinate. They
complexify to the situation just described. The actual zero
identity is
\[
                   e^{ikz}+
                     \sum_{j=1}^3 (c_j/r_j)e^{ikr_j}=0.
                                                               \tag{8.3}
\]
Group its phases by constant differences. The incident-phase
class must contain at least one source, or it could not cancel.
For its nonempty index set \(I\) this gives real constants \(b_j\)
with
\[
 r_j-z=b_j\quad(j\in I),\qquad
                  1+\sum_{j\in I}
                     \frac{c_j e^{ikb_j}}{z+b_j}=0.
                                                               \tag{8.4}
\]
The rational function
\[
                  1+\sum_{j\in I}
                          \frac{c_j e^{ikb_j}}{\xi+b_j}
                                                               \tag{8.5}
\]
of an independent variable \(\xi\) is not identically zero:
it tends to one as \(\xi\to\infty\).
Therefore (8.4) forces \(z\) to be constant along the connected
real arc. Otherwise the range of the nonconstant analytic real
function \(z\) contains an interval, contradicting the finite
zero set of the nonzero rational function (8.5).

At least one \(r_j=z+b_j\) is then constant as well.
Equation (2.1) and \(\rho>0\) force \(\rho\) constant.
This contradicts the nonconstant meridian arc. The theorem
is proved.

This last argument works for any finite number of axial
monopoles once a Nash meridian zero arc has been established.
It makes no assertion about infinite physical multipole
expansions or their smooth limits.

## 9. Nonvacuity, verification boundaries, and the exact next gap

The frozen first-order countercertificate in the parent directory
is consistent with, and illustrates, the theorem. For
\[
 a_1=-4d/k,\quad a_2=0,\quad a_3=4d/k,\quad x_*=3e/k,
                       \qquad e\perp d,\ |e|=1,
\]
\[
 c_1=c_3=\frac{-25+5i}{4k}e^{-5i},\qquad
 c_2=\frac{9-3i}{2k}e^{-3i},
\]
its dimensionless phase Jacobian at the exact zero point is
\[
 \begin{pmatrix}
 -1/4&1/2&-1/4\\
 -5/4&3/2&-5/4\\
 -2509/3750&5/3&-3341/3750
 \end{pmatrix},\qquad
                        \det=-104/1875.
\]
With the physical derivative convention of (2.3), the determinant
is \(-104k^2/1875\), also nonzero. The previous exact rational
certificate separately showed that the actual local zero set
there is only a circle. The present theorem handles every
choice of fixed nonzero coefficients on a nondegenerate axial
phase branch, without evaluating the next curvature at each point.

The previous pointwise algebraic relaxation has an open spatial
projection; this remains true and its frozen bytes are preserved.
The present proof adds the actual exponential dependence along
a putative zero curve. Ax then forces the missing spatial
algebraic constraint. These are different statements, not a
reversal of the frozen countercertificate.

The first remaining gap toward a complete three-axial-center
no-surface theorem is the singular phase system:
\[
          F_1=F_2=F_3=0,\qquad \det\partial_\phi F=0.
                                                               \tag{9.1}
\]
If its phase projection has positive-dimensional fibers over a
candidate curve, Section 5 gives no algebraicity of the actual
phases over \(\mathbb C(\rho,z)\), and the upper bound (5.4)
has not been justified. No elimination, stratification, or
higher-order transport argument covering all those branches
is supplied here. An invertible minor cannot be assumed in
that case.

This is a complete scoped author proof conditional only on the
explicitly stated standard Ax theorem, with original authored
source access documented. It has not been submitted to a native
verifier by this agent. It neither constructs a sound-soft
obstacle nor proves the original inverse-scattering uniqueness
goal. No B work, recursive delegation, installation, paid call,
or publication was performed.
