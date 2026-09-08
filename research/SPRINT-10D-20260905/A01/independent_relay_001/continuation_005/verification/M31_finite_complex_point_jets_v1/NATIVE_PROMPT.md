Run_id: 20260908T175938Z_014e66aaa827. Statement: Fix the original \(k>0\) and unit vector \(d\in\mathbb R^3\);
write \(z=d\cdot x\). Let \(a_1,\ldots,a_N\in\mathbb C^3\)
be finitely many distinct points. The dot product in all
complex squared-distance formulas is complex bilinear.
Let \(\Omega\subset\mathbb R^3\) be connected and open, and
suppose it contains \(\{x:|x|>R_0\}\) for some \(R_0\).
For each center assume a nonvanishing complex-valued
real analytic function \(r_j\) on \(\Omega\) such that
\[
 r_j(x)^2=Q_j(x):=(x-a_j)\cdot(x-a_j),\qquad
 r_j(R\theta)=R-\theta\cdot a_j+O(R^{-1})
 \quad(R\to\infty,\ \theta\in S^2).
 \tag{1.1}
\]
The expansion is uniform in \(\theta\). Equivalently, the
root has the positive, outgoing determination near infinity.
We assume that this determination is single-valued,
nonzero, and analytic on the stated \(\Omega\). Existence
of such branches on every conceivable domain is not claimed.

For finite multiindex sets and arbitrary complex constants
\(c_{j,\alpha}\), define
\[
 U(x)=e^{ikz}+
       \sum_{j=1}^N\sum_\alpha c_{j,\alpha}
          \partial_x^\alpha\!\left(\frac{e^{ikr_j(x)}}{r_j(x)}\right).
 \tag{1.2}
\]

**Theorem.** The exact field (1.2) has no nonempty embedded
\(C^1\) two-dimensional zero patch contained in \(\Omega\).
In particular it has no entire nonempty compact smooth
zero boundary contained in this branch domain.

This includes real and nonreal centers, any finite derivative
orders, and mixed configurations. The coefficient of the
fixed incident plane is exactly one. Each scattered term
solves Helmholtz and is outgoing on the stated domain.
A constant \(1/(4\pi)\) can be absorbed into the coefficients.

For the proof we establish the slightly wider explicit class
\[
 U=e^{ikz}+\sum_{j=1}^N A_j(x)e^{ikr_j(x)},\qquad
 A_j\in\mathbb C[x-a_j,r_j,r_j^{-1}],\qquad
 A_j(x)=O(|x|^{-1})\ \hbox{uniformly at infinity}.
 \tag{1.3}
\]
The membership means a fixed finite Laurent expression,
evaluated on the specified branch; it is not an arbitrary
algebraic amplitude supplied by an unspecified specialization.
For real centers this same expression, evaluated at the
positive real distance, is analytic on all
\(\mathbb R^3\setminus\{a_j\}\). No Helmholtz assumption is
needed for the auxiliary class (1.3).

If the branch cuts and real branch-zero loci are hidden
strictly inside an obstacle, so that its boundary and
exterior lie in such an \(\Omega\), the theorem prevents
(1.2) from satisfying the whole-boundary sound-soft
condition. This is an exclusion of an exact finite
representation. It does not cover infinite expansions,
continuous source densities, or arbitrary physical
scattered fields. It does not settle the original
inverse-obstacle uniqueness goal.

Independently verify the complete fourteen-section theorem for arbitrary finite real or complex centers and finite-order point jets on the exact connected outgoing branch domain specified in Section 1. Verify the wider explicit own-center Laurent-amplitude class with uniform decay as stated. Do not weaken the conclusion to Nash surfaces, generic centers or generic phase fibers. No original full inverse-obstacle uniqueness conclusion is asserted.. Proof:
# Finite complex point jets on an outgoing branch domain: no zero surface

Contract A_INDEPENDENT_RELAY_V1_20260908. A-only complete author
candidate, 2026-09-09. Intended packet name:
M31_finite_complex_point_jets_v1. Native verification is NOT_RUN
by this author; no earlier verifier verdict is a premise.

## 1. Precise statement and branch hypotheses

Fix the original \(k>0\) and unit vector \(d\in\mathbb R^3\);
write \(z=d\cdot x\). Let \(a_1,\ldots,a_N\in\mathbb C^3\)
be finitely many distinct points. The dot product in all
complex squared-distance formulas is complex bilinear.
Let \(\Omega\subset\mathbb R^3\) be connected and open, and
suppose it contains \(\{x:|x|>R_0\}\) for some \(R_0\).
For each center assume a nonvanishing complex-valued
real analytic function \(r_j\) on \(\Omega\) such that
\[
 r_j(x)^2=Q_j(x):=(x-a_j)\cdot(x-a_j),\qquad
 r_j(R\theta)=R-\theta\cdot a_j+O(R^{-1})
 \quad(R\to\infty,\ \theta\in S^2).
 \tag{1.1}
\]
The expansion is uniform in \(\theta\). Equivalently, the
root has the positive, outgoing determination near infinity.
We assume that this determination is single-valued,
nonzero, and analytic on the stated \(\Omega\). Existence
of such branches on every conceivable domain is not claimed.

For finite multiindex sets and arbitrary complex constants
\(c_{j,\alpha}\), define
\[
 U(x)=e^{ikz}+
       \sum_{j=1}^N\sum_\alpha c_{j,\alpha}
          \partial_x^\alpha\!\left(\frac{e^{ikr_j(x)}}{r_j(x)}\right).
 \tag{1.2}
\]

**Theorem.** The exact field (1.2) has no nonempty embedded
\(C^1\) two-dimensional zero patch contained in \(\Omega\).
In particular it has no entire nonempty compact smooth
zero boundary contained in this branch domain.

This includes real and nonreal centers, any finite derivative
orders, and mixed configurations. The coefficient of the
fixed incident plane is exactly one. Each scattered term
solves Helmholtz and is outgoing on the stated domain.
A constant \(1/(4\pi)\) can be absorbed into the coefficients.

For the proof we establish the slightly wider explicit class
\[
 U=e^{ikz}+\sum_{j=1}^N A_j(x)e^{ikr_j(x)},\qquad
 A_j\in\mathbb C[x-a_j,r_j,r_j^{-1}],\qquad
 A_j(x)=O(|x|^{-1})\ \hbox{uniformly at infinity}.
 \tag{1.3}
\]
The membership means a fixed finite Laurent expression,
evaluated on the specified branch; it is not an arbitrary
algebraic amplitude supplied by an unspecified specialization.
For real centers this same expression, evaluated at the
positive real distance, is analytic on all
\(\mathbb R^3\setminus\{a_j\}\). No Helmholtz assumption is
needed for the auxiliary class (1.3).

If the branch cuts and real branch-zero loci are hidden
strictly inside an obstacle, so that its boundary and
exterior lie in such an \(\Omega\), the theorem prevents
(1.2) from satisfying the whole-boundary sound-soft
condition. This is an exclusion of an exact finite
representation. It does not cover infinite expansions,
continuous source densities, or arbitrary physical
scattered fields. It does not settle the original
inverse-obstacle uniqueness goal.

## 2. External theorem, algebraic germs, and source record

The only transcendence theorem used is Ax's proved
one-variable formal statement (SF):
if \(f_1,\ldots,f_m\in t\mathbb C[[t]]\) are linearly
independent over \(\mathbb Q\), then
\[
 \operatorname{trdeg}_{\mathbb C}
 \mathbb C(f_1,\ldots,f_m,e^{f_1},\ldots,e^{f_m})\ge m+1.
 \tag{2.1}
\]
The exact source is James Ax, *Transcendence and
differential algebraic geometry*, ICM Nice 1970,
volume 1, pp. 483--485, statement (SF) on printed
p. 483. The original scanned page was read and visually
checked; the sign is \(\ge\). Ax states that (SF)
follows from the theorem immediately following it.
[Original IMU proceedings](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf).

The article occurs at zero-based PDF pages 520--522.
The full-volume PDF, extracted article, OCR, and page
rendering remain in the private archive
relay/.runtime/literature/continuation005/ax_nondegenerate/.
The original volume SHA-256 is
C74D061380B8527C93234E23D493339614558983A60AE362A3D01711D2F2C20A;
the extracted three-page article SHA-256 is
FF8C3ABB1E4E416677F409B9AA7CB5B783C01047253A4B10B7B5B6F38141D2B3.
No source scan or full source text is reproduced here.
The Annals full article was not read and is not the
asserted source of the exact statement used.

We subtract constant terms before applying (2.1).
No numerical Schanuel conjecture, multivariable Ax theorem,
generic Jacobian assumption, finite-phase-fiber assertion,
or previous native verdict is used.

By an analytic algebraic germ we mean an analytic function
germ algebraic over the rational coordinate field.
Real analytic algebraic germs are locally Nash: on a
sufficiently small semialgebraic neighborhood their
graphs are semialgebraic. A Nash surface means a regular
locally analytic algebraic surface chart. Complex-valued
Nash functions have Nash real and imaginary parts.
Analytic algebraic functions restricted to Nash charts
remain analytic algebraic; this follows either from
their finite algebraic graph descriptions or from
composition of the local semialgebraic graphs.

The branch domain \(\Omega\) itself need not be
semialgebraic. We use only local Nash charts and
globally valid algebraic identities for the explicitly
given roots and Laurent expressions.

## 3. Finite derivatives, decay, Helmholtz, and conjugate branches

At one center write \(\xi=x-a\), \(r^2=\xi\cdot\xi\),
and \(\omega=\xi/r\). These are complex-valued when
\(a\) is nonreal. On a nonzero root branch,
\[
 \partial_\ell r=\omega_\ell,\qquad
 \partial_\ell\omega_\nu
       =r^{-1}(\delta_{\ell\nu}-\omega_\ell\omega_\nu),
 \qquad \omega\cdot\omega=1.
 \tag{3.1}
\]
For every multiindex \(\alpha\),
\[
 \partial_x^\alpha(e^{ikr}/r)
   =e^{ikr}\sum_{m=0}^{|\alpha|}r^{-1-m}P_{\alpha,m}(\omega),
 \tag{3.2}
\]
with complex polynomials \(P_{\alpha,m}\). This follows
from the following explicit induction. Put \(P_{0,0}=1\),
put all out-of-range terms equal to zero, and define
\[
 T_\ell P=\partial_{\omega_\ell}P
           -\omega_\ell\sum_\nu\omega_\nu\partial_{\omega_\nu}P.
 \tag{3.3}
\]
The product and chain rules give
\[
 P_{\alpha+e_\ell,m}
 =ik\omega_\ell P_{\alpha,m}
       +T_\ell P_{\alpha,m-1}
       -m\omega_\ell P_{\alpha,m-1}.
 \tag{3.4}
\]
Indeed the term indexed \(m-1\) has radial factor \(r^{-m}\),
whose derivative contributes
\(r^{-1-m}(T_\ell-m\omega_\ell)P_{\alpha,m-1}\);
differentiating the exponential gives the first term.
In particular
\[
 P_{\alpha,0}=(ik)^{|\alpha|}\omega^\alpha.
 \tag{3.5}
\]
Thus every finite combined amplitude at a center belongs
to the explicit Laurent ring in (1.3). These formulas
use the algebraic identity \(\omega\cdot\omega=1\),
not a Hermitian norm or a reality assumption.

For large \(R\), the square-root branch is given by the
uniformly convergent expansion
\[
 r_j(R\theta)
 =R\left(1-\frac{2\theta\cdot a_j}{R}
                   +\frac{a_j\cdot a_j}{R^2}\right)^{1/2}
 =R-\theta\cdot a_j+O(R^{-1}).
 \tag{3.6}
\]
Its radial derivatives have the differentiated expansion.
Also \(\omega_j=\theta+O(R^{-1})\), uniformly.
The finitely many polynomials in (3.2) are bounded
on this bounded set of complex vectors, while
\(|r_j|\) is comparable to \(R\). Hence each amplitude
is \(O(R^{-1})\). Moreover \(\operatorname{Im}r_j\)
is bounded at infinity, and
\[
 \partial_x^\alpha(e^{ikr_j}/r_j)
 =\frac{e^{ikR}}R(ik)^{|\alpha|}\theta^\alpha
                   e^{-ik\theta\cdot a_j}+O(R^{-2}).
 \tag{3.7}
\]
This expansion and its radial derivative imply
\((\partial_R-ik)u^s=O(R^{-2})\) uniformly.

Direct differentiation gives
\(\sum_\ell(\partial_\ell r)^2=1\) and \(\Delta r=2/r\);
therefore
\[
 \Delta f(r)=f''(r)+2f'(r)/r,\qquad
 (\Delta+k^2)(e^{ikr}/r)=0.
 \tag{3.8}
\]
Cartesian derivatives commute with this equation.
This proves the stated physical PDE and radiation
properties. A nonzero coefficient array may nevertheless
give an identically zero amplitude, for example from
\((\Delta+k^2)(e^{ikr}/r)\). Combine the actual amplitudes
at each center and delete any identically zero one
on connected \(\Omega\). If no center remains, the
nonvanishing incident plane proves the result.

Let \(\mathcal A\) be the set of retained centers and
complete it under coordinatewise conjugation:
\[
 \mathcal S=\mathcal A\cup\overline{\mathcal A}
            =\{a_1,\ldots,a_M\}.
 \tag{3.9}
\]
Hereafter \(I\subset\{1,\ldots,M\}\) indexes the active
set \(\mathcal A\), and \(\tau\) is the conjugation
involution on \(\mathcal S\). For a newly adjoined
center define
\[
                      r_{\tau(j)}(x)=\overline{r_j(x)}
                              \quad(x\ \hbox{real}).
 \tag{3.10}
\]
This is a nonzero real analytic root of \(Q_{\tau(j)}\)
on all of \(\Omega\), with the same outgoing determination.
If both roots were already specified, (3.10) still
holds: they agree near infinity by the unique root
in (3.6), and their analytic difference is zero
on connected \(\Omega\).

For a real center \(a_j\), its root on \(\Omega\)
is exactly the positive distance \(|x-a_j|\).
Indeed it is either sign of this positive quantity,
cannot change sign on connected \(\Omega\), and
has the positive sign near infinity.

For \(j\in I\), let \(A_j^\#\) be the explicit expression
obtained by conjugating the coefficients and the center
in \(A_j\), and replacing \(r_j\) by \(r_{\tau(j)}\).
For real \(x\in\Omega\),
\[
                         A_j^\#(x)=\overline{A_j(x)}.
 \tag{3.11}
\]
Both expressions belong to the coordinate field
with the finitely many roots \(r_1,\ldots,r_M\) adjoined.
Equation (3.11) specifies a holomorphic algebraic
expression after complexification; no conjugation
of a complex parameter will be performed.

## 4. Regularization and a polynomial containing an algebraic zero set

Two elementary facts will be used with full proofs.

First, a nonzero real analytic function \(f\) on a
connected real open domain has finite vanishing order
at every point. If it vanishes on an embedded \(C^1\)
surface \(S\), let \(m\ge1\) be the minimum of its
vanishing orders over that surface, and choose a
point attaining the minimum. Every derivative of
order less than \(m\) vanishes everywhere on \(S\).
Removing one differentiation from a nonzero derivative
of order \(m\) at the selected point gives a derivative
\(g\) of \(f\) such that
\[
                         g|_S=0,\qquad \nabla g\ne0
                          \quad\hbox{at that point}.
 \tag{4.1}
\]
The analytic implicit function theorem makes \(g=0\)
a regular analytic surface nearby. The tangent map
of the inclusion of \(S\) in this level surface
is injective between spaces of equal dimension.
The \(C^1\) inverse function theorem makes that
inclusion locally open. Thus \(S\) contains a
regular analytic subpatch. If \(f\) is a nonzero
real polynomial, \(g\) is a polynomial as well,
and this subpatch is Nash. This also covers a
surface lying entirely in a singular polynomial
zero locus.

Second, suppose \(B(x)\) is a nonzero complex-valued
real analytic function on connected \(\Omega\),
algebraic over \(\mathbb C(x_1,x_2,x_3)\).
The minimal polynomial of its germ over this field
has nonzero constant coefficient: otherwise
irreducibility would imply that the germ is zero.
After clearing rational denominators, obtain
\[
             P_m(x)B(x)^m+\cdots+P_1(x)B(x)+P_0(x)=0,
                   \qquad P_0\in\mathbb C[x]\setminus\{0\}.
 \tag{4.2}
\]
The cleared identity, initially valid near one point,
extends to connected \(\Omega\) by real analytic
continuation. Every zero of \(B\) therefore satisfies
\(P_0(x)=0\). For real \(x\), the polynomial
\[
                         P_0(x)\overline{P_0}(x)
                                      =|P_0(x)|^2
 \tag{4.3}
\]
has real coefficients, is nonzero, and vanishes
there; the bar on \(P_0\) means coefficientwise
conjugation. A product of two nonzero complex
polynomials is nonzero, justifying this assertion.
Equations (4.1)--(4.3) thus give a Nash subpatch
of any \(C^1\) surface where \(B\) vanishes.
There is no assumption that \(B\), its constant
term, or any later radius-relation constant is real.

All algebraic functions to which we apply this fact
are finite combinations of the given nonzero roots,
their conjugate partners, and explicit Laurent
amplitudes. Algebraicity is therefore immediate;
global semialgebraicity of \(\Omega\) is unnecessary.

## 5. Independence of algebraic exponentials on Nash patches

We require the following elementary algebraic-exponential
fact. Exponentials of finitely many holomorphic algebraic
functions from distinct classes modulo additive constants
are linearly independent over holomorphic algebraic
coefficients.

Here is a proof, including reduction from two variables.
Suppose a nonzero relation exists on a two-variable
parameter neighborhood. Choose a complex affine line
through an interior point. For each nonzero coefficient,
and for each nonconstant phase difference after
subtracting its value at the base point, consider
the first nonzero homogeneous Taylor term. Choose
a line direction where none of these finitely many
homogeneous polynomials vanishes. Thus no coefficient
becomes the zero germ and no phase difference becomes
constant.

The line can also be chosen so that each of finitely
many algebraic defining relations stays a nonzero
polynomial relation after restriction. For each such
relation choose one coefficient not identically zero
as a function of the two parameters, and avoid
directions annihilating its first nonzero Taylor
term. After these finitely many exclusions, all
restricted functions are algebraic one-variable
germs. This justifies algebraicity under this
particular restriction without an unspecified
specialization assertion.

Place these finitely many algebraic germs on a common
compact nonsingular algebraic covering curve; equivalently,
normalize and compactify their finite function-field
extension of the rational parameter field. Each becomes
a single-valued meromorphic function on that curve.
Choose a relation with the fewest nonzero terms,
and divide by its last term:
\[
                              1+\sum_{j<s}b_j e^{g_j}=0.
 \tag{5.1}
\]
Each \(b_j\) is nonzero meromorphic, and each \(g_j\)
is nonconstant. Differentiation would give a relation
with fewer terms unless all resulting coefficients
vanish. Minimality therefore gives
\[
                                 db_j/b_j=-dg_j.
 \tag{5.2}
\]
The logarithmic derivative of a meromorphic function
has at most simple poles. A nonconstant meromorphic
function on a compact curve has a pole, and its
differential has a pole of order at least two at
that pole. This contradicts (5.2). The meromorphic
differential identity, first obtained on a parameter
neighborhood, extends to the connected covering curve.
This proves the fact.

If some phases differ by constants, first group the
coefficients with their constant exponential factors.
The fact then says that the total coefficient in
each distinct phase class vanishes identically.

## 6. A nonreal center cannot share the incident phase on a real surface

Let \(a=u+iv\), with \(u,v\in\mathbb R^3\) and \(v\ne0\).
On any nonzero branch suppose
\[
                              r_a(x)-z=\beta=s+it
 \tag{6.1}
\]
on an embedded real two-dimensional \(C^1\) patch,
where \(s,t\in\mathbb R\). Choose orthonormal
coordinates \(x=(y,z)\), with \(y\in d^\perp\).
Squaring (6.1) gives the complex polynomial equation
\[
                          Q_a(x)-(z+\beta)^2=0.
 \tag{6.2}
\]
Its imaginary part is the real affine polynomial
\[
 L(x)=-2(v+t d)\cdot x+2u\cdot v-2st,
 \tag{6.3}
\]
and its real part is
\[
 F(x)=|y|^2-2u_\perp\cdot y-2(u_\parallel+s)z
                       +|u|^2-|v|^2-s^2+t^2.
 \tag{6.4}
\]

If \(L\) is a nonzero constant, its zero set is empty.
If \(L\) is nonconstant, its zero set is a real affine
plane. A \(C^1\) two-dimensional patch contained in
this plane is locally open in it. Equation \(F=0\)
then makes the restriction of the polynomial \(F\)
identically zero on that plane.
But the quadratic homogeneous part of \(F\) is
\(|y|^2\). On the two-dimensional tangent plane,
the perpendicular projection to \(d^\perp\) cannot
be identically zero, since its kernel in
\(\mathbb R^3\) is the one-dimensional line
\(\mathbb R d\). For a tangent vector \(w\) with
\(w_\perp\ne0\), the coefficient of \(h^2\) in
\(F(x+h w)\) is \(|w_\perp|^2>0\), a contradiction.

It remains that \(L\) is identically zero as a polynomial.
Its linear coefficients give \(v=-t d\).
Since \(v\ne0\), \(t\ne0\). Its constant term then
gives \(-2t(u_\parallel+s)=0\), so \(s=-u_\parallel\).
Substitution in (6.4) yields exactly
\[
                                  F(x)=|y-u_\perp|^2.
 \tag{6.5}
\]
Its real zero set is the single affine line
\(y=u_\perp\), which has no two-dimensional patch.
This final contradiction proves that (6.1) is
impossible. The argument allows every complex
\(\beta\) and every root determination. No
positivity of a complex distance is assumed.

## 7. Real incident-phase classes and the Nash finishing lemma

For a real center \(a=(b,a_\parallel)\), Section 3
gives \(r_a=|x-a|\) on \(\Omega\). If
\[
                                  |x-a|-z=\beta
 \tag{7.1}
\]
on a real two-dimensional patch, then \(\beta\)
is real. Put \(\gamma=\beta+a_\parallel\).
The triangle inequality gives
\[
                            |x-a|-(z-a_\parallel)=\gamma\ge0.
 \tag{7.2}
\]
For \(\gamma=0\), the solution set is the forward
axis ray \(y=b,\ z\ge a_\parallel\), not a surface.
For \(\gamma>0\), (7.2) is exactly the connected
unbounded analytic paraboloid
\[
                    z=a_\parallel+
                              \frac{|y-b|^2-\gamma^2}{2\gamma}.
 \tag{7.3}
\]
Indeed squaring proves this equation, and conversely
its right side satisfies
\(z-a_\parallel+\gamma=(|y-b|^2+\gamma^2)/(2\gamma)>0\),
so taking the positive root recovers (7.2).
The paraboloid avoids its own center.

Two such paraboloids containing the same embedded
two-dimensional patch must coincide. The patch
is locally open in the first paraboloid, and its
projection to \(y\) is open. The two quadratic
graphs therefore agree on an open planar set.
Their quadratic coefficients give equal \(\gamma\),
their linear coefficients give equal \(b\), and
their constants give equal \(a_\parallel\).
Thus the real centers coincide. An incident-phase
class can contain at most one distinct real center.

**Nash finishing lemma.** The field (1.3) has no
nonempty Nash two-dimensional zero patch in \(\Omega\).

To prove the lemma, choose a connected Nash chart
of such a patch and complexify its two parameters.
The coordinates, roots, and Laurent amplitudes
give holomorphic algebraic germs on this chart.
Delete terms whose restricted amplitude vanishes
identically. If all terms disappear, the nonzero
incident plane cannot vanish.
Apply Section 5, grouping the phases \(ikz,ikr_j\)
modulo constants. The incident phase class must
contain at least one active source, and its
coefficient identity is
\[
 r_j-z=\beta_j\quad(j\in J),\qquad
                  1+\sum_{j\in J}e^{ik\beta_j}A_j=0.
 \tag{7.4}
\]
Section 6 excludes every nonreal center from \(J\).
The real-center calculation shows that \(J\) has
exactly one member \(j\). Therefore
\[
                                A_j=-e^{-ik\beta_j}\ne0
                                \quad\hbox{on the chart}.
 \tag{7.5}
\]
The chart is locally open in the complete paraboloid
(7.3). The explicit amplitude for this real center,
evaluated with the positive distance, is real analytic
on all of \(\mathbb R^3\setminus\{a_j\}\).
Its restriction to the whole connected paraboloid is
therefore analytic. Identity (7.5) extends to that
entire paraboloid, which has points tending to infinity.
This contradicts \(A_j=O(|x|^{-1})\).

This continuation concerns only one real center's
explicit amplitude. It does not continue the whole
field across the boundary of \(\Omega\), through
other centers, or through any complex branch cut.
Other centers may lie on the paraboloid without
affecting the amplitude \(A_j\).
This proves the lemma.

## 8. Reduction to an analytic chart with nonzero active amplitudes

By (1.3), (3.6), and boundedness of the exponential
factors at infinity, \(U=e^{ikz}+O(|x|^{-1})\)
uniformly there. Along \(x=R e\) with a real unit
\(e\perp d\), one has \(\Re U\to1\).
Thus \(\Re U\) is not identically zero on connected
\(\Omega\).

If a \(C^1\) zero surface exists, Section 4 gives
an analytic zero subpatch. Take a connected graph
chart
\[
 X(u,v)=x_0+u e_1+v e_2+f(u,v)e_3,\qquad
                       (u,v)\in O=(-a,a)^2,
 \tag{8.1}
\]
with fixed real orthonormal \(e_1,e_2,e_3\),
real analytic \(f\), and image contained in \(\Omega\).

Every retained \(A_j\), \(j\in I\), is a nonzero
analytic algebraic function on connected \(\Omega\).
If it vanishes identically on this chart, (4.2)--(4.3)
give a nonzero real polynomial vanishing on the
chart, and (4.1) supplies a Nash zero subpatch for
the same field \(U\). This contradicts Section 7.
Otherwise the finitely many restricted active
amplitudes are all nonzero analytic functions.
Their product is not identically zero on connected
\(O\); choose a point where it is nonzero and shrink
the graph so that
\[
                              A_j(X(u,v))\ne0
                               \quad(j\in I,\ (u,v)\in O).
 \tag{8.2}
\]
Their conjugate expressions are nonzero there as well.

If the conjugation-completed set has \(M=1\),
there is a single real center. Its root is real
and positive, and \(U=0\) implies \(|A_1|^2-1=0\).
This is an analytic algebraic function on \(\Omega\)
which is not identically zero, since it tends to
\(-1\) at infinity. Sections 4 and 7 again give
a contradiction. Hence we may assume \(M\ge2\).
This handles the only case where there would be
too few variables for the next two-equation argument.

## 9. The exact conjugate-completed phase equations on a slice

On the real chart define
\[
              h_j=ik(r_j-z),\qquad E_j=e^{h_j}
                         \quad(1\le j\le M).
 \tag{9.1}
\]
Dividing the zero equation by its incident plane,
and taking its exact complex conjugate on the real
chart, gives
\[
      F:=1+\sum_{j\in I}A_j E_j=0,\qquad
      G:=1+\sum_{j\in I} A_j^\# E_{\tau(j)}^{-1}=0.
 \tag{9.2}
\]
The second identity uses
\(\overline{e^{ik(r_j-z)}}=
 e^{-ik(r_{\tau(j)}-z)}\). The missing conjugate
centers are included precisely so that this is
an identity in the completed set of phase variables.

Choose common parameter intervals
\[
 I_s=(-a/4,a/4),\qquad I_b=(-a/4,a/4),\qquad
                                      \Lambda=(-1,1).
 \tag{9.3}
\]
For every \(s,b,\lambda\) in these intervals,
\((s,\lambda s+b)\in O\). Fix real \(\lambda,b\),
and restrict all functions to the regular planar
curve \(X(s,\lambda s+b)\). In the field of
meromorphic germs at \(s=0\), put
\[
 K_0=\mathbb C(s,f(s,\lambda s+b)),\qquad
 K=K_0(r_1,\ldots,r_M).
 \tag{9.4}
\]
All spatial coordinates and \(z\) lie in \(K_0\);
all roots are algebraic over it by (1.1).
Consequently
\[
                       \operatorname{trdeg}_{\mathbb C}K\le2.
 \tag{9.5}
\]
Every \(A_j\) and \(A_j^\#\) belongs directly to \(K\),
by its explicit Laurent expression and the nonzero
roots. In particular their nonzero restrictions in
(8.2) are nonzero field elements. No arbitrary Nash
specialization is used here.

The identities (9.2) hold as holomorphic germ
identities with the displayed algebraic coefficients.
Conjugation was performed on real points first;
the complex parameter \(s\) is not conjugated.
We now prove for every fixed slice that
\[
             \operatorname{trdeg}_{K}K(E_1,\ldots,E_M)\le M-2.
 \tag{9.6}
\]

## 10. Two independent phase constraints in both conjugation cases

First suppose \(I=\{1,\ldots,M\}\), so the active
set is closed under conjugation. Put
\[
                   v_j=A_j E_j,\qquad
                   b_j=A_j A_{\tau(j)}^\#\in K\setminus\{0\}.
 \tag{10.1}
\]
The two equations (9.2) become
\[
                              1+\sum_jv_j=0,\qquad
                              1+\sum_j b_j/v_j=0.
 \tag{10.2}
\]
The \(b_j\) need not be real or positive. Eliminate
\(v_M=-1-\sum_{j<M}v_j\). In independent variables
\(T_1,\ldots,T_{M-1}\), set \(T_M=-1-\sum_{j<M}T_j\).
Clearing denominators in the second equation yields
\[
 P(T)=T_M\prod_{j<M}T_j+b_M\prod_{j<M}T_j
       +\sum_{j<M}b_j T_M
                   \prod_{\substack{\ell<M\\\ell\ne j}}T_\ell.
 \tag{10.3}
\]
Its degree-\(M\) homogeneous part is
\[
                           -\left(\sum_{j<M}T_j\right)
                                             \prod_{j<M}T_j.
 \tag{10.4}
\]
All \(b_j\)-terms have degree at most \(M-1\).
Thus the coefficient of \(T_1^2T_2\cdots T_{M-1}\)
is exactly \(-1\), including the case \(M=2\).
The polynomial remains nonzero on every spatial
slice. It gives one nontrivial polynomial relation
among the \(M-1\) remaining phase values, proving
(9.6), since \(K(E)=K(v)\).

Now suppose \(I\) is a proper subset of the completed
set. Choose \(\ell\notin I\). Necessarily
\(\tau(\ell)\in I\) by the definition of completion.
Choose any \(j_0\in I\) and use the first equation
of (9.2) to eliminate
\[
             E_{j_0}=
              -\frac{1+\sum_{j\in I\setminus\{j_0\}}A_jE_j}
                      {A_{j_0}}.
 \tag{10.5}
\]
Regard the remaining \(E_j\)'s temporarily as independent
variables \(T_j\). Since \(\ell\notin I\), the right
side of (10.5) is independent of \(T_\ell\).
After substitution into the second equation of
(9.2), the resulting rational function has the form
\[
              \frac{A_{\tau(\ell)}^\#}{T_\ell}
                        +R((T_j)_{j\ne j_0,\ell}),
 \tag{10.6}
\]
with a nonzero first coefficient. There is exactly
one inverse term involving \(T_\ell\), since \(\tau\)
is an involution, and all other terms, including
the substituted one if it occurs, are independent
of \(T_\ell\).

Thus (10.6) is a nonzero rational function. To see
that clearing denominators gives a usable polynomial
relation, write \(R=N/D\) over the other variables,
with \(D\ne0\). We may take \(D\) to be a product
of nonzero coefficient factors, remaining variables,
and powers of
\[
                      1+\sum_{j\in I\setminus\{j_0\}}A_jT_j.
 \tag{10.7}
\]
On the actual values all these factors are nonzero:
(10.7) equals \(-A_{j_0}E_{j_0}\).
Multiplication by \(D T_\ell\) gives
\[
                           A_{\tau(\ell)}^\# D+T_\ell N.
 \tag{10.8}
\]
Its constant term as a polynomial in \(T_\ell\)
is nonzero, so it is a nonzero polynomial in
the \(M-1\) remaining variables. It vanishes on
the actual phase values by (9.2). Equation (10.5)
then proves (9.6) in this case as well.

This argument remains valid when the coefficients
are any nonzero meromorphic elements of the fixed
slice field. It uses no genericity assumption,
positivity, smoothness of a phase fiber, or
injectivity of a differentiated phase system.

## 11. Ax on each slice and countable synchronization across the surface

Combining (9.5)--(9.6) gives
\[
             \operatorname{trdeg}_{\mathbb C}K(E_1,\ldots,E_M)
                                                        \le M.
 \tag{11.1}
\]
Each \(h_j\) lies in \(K\). If the \(M\) formal series
\(h_j(s)-h_j(0)\) were linearly independent over
\(\mathbb Q\), Ax (2.1) would force the field
they generate together with their exponentials to
have transcendence degree at least \(M+1\).
It is a subfield of \(K(E_1,\ldots,E_M)\), since
subtracting constants only multiplies exponentials
by nonzero constants. This contradicts (11.1).
Therefore for each fixed \((\lambda,b)\) there is
a nonzero \(q\in\mathbb Q^M\) with
\[
                 \frac d{ds}\sum_jq_jh_j(s,\lambda s+b)=0
                                     \quad(s\in I_s).
 \tag{11.2}
\]
The formal identity first holds as an analytic
germ at zero, and then on all of \(I_s\) by the
one-variable analytic identity theorem. The vector
may initially depend on both parameters.

Write \(H_q(u,v)=\sum_jq_jh_j(u,v)\).
For fixed \(\lambda\in\Lambda\), define, for each
of the countably many nonzero rational vectors,
\[
 B_q=\{b\in I_b:
       (\partial_u+\lambda\partial_v)H_q(s,\lambda s+b)=0
                               \ \hbox{for every }s\in I_s\}.
 \tag{11.3}
\]
These sets cover \(I_b\). Since \(I_b\) is uncountable,
some \(B_q\) is uncountable and has an accumulation
point in the interior of \(I_b\). Indeed exhaust
the interval by countably many compact subintervals
in its interior; at least one has an uncountable
intersection with \(B_q\).
For every fixed \(s\), the complex-valued real
analytic function
\[
       b\longmapsto
       (\partial_u+\lambda\partial_v)H_q(s,\lambda s+b)
 \tag{11.4}
\]
vanishes on that same set \(B_q\), so it vanishes
on all of \(I_b\). The map
\((s,b)\mapsto(s,\lambda s+b)\) has determinant one
and open image. Thus the analytic function
\((\partial_u+\lambda\partial_v)H_q\) vanishes on
an open subset of \(O\), and hence on all of
connected \(O\).

For every slope \(\lambda\), some nonzero rational
\(q\) therefore satisfies that identity on all of
\(O\). Uncountably many slopes and countably many
vectors imply that one fixed vector works for
two different slopes. Subtracting the two
directional identities gives \(\partial_v H_q=0\),
then \(\partial_u H_q=0\). It follows that
\[
                  \sum_{j=1}^M q_j(r_j(X(u,v))-z(X(u,v)))=B_0
                                  \quad((u,v)\in O),
 \tag{11.5}
\]
for one \(q\in\mathbb Q^M\setminus\{0\}\) and one
constant \(B_0\in\mathbb C\). The constant is
generally complex because some radii are complex.
All parameter intervals were fixed before making
either countability argument.

## 12. Independent radius monodromy: no ambient linear radius identity

We prove the needed algebraic obstruction explicitly.
For finitely many distinct \(a_1,\ldots,a_M\in\mathbb C^3\),
local nonzero roots of
\(Q_j(x)=(x-a_j)\cdot(x-a_j)\) cannot satisfy a
nontrivial constant-coefficient linear combination
equal to a single-valued polynomial in \(x\).
In particular no nonzero vector \(q\) can make
the following analytic algebraic function identically
zero on \(\Omega\):
\[
              B(x)=\sum_j q_jr_j(x)
                          -\left(\sum_jq_j\right)d\cdot x-B_0.
 \tag{12.1}
\]

Fix an index \(j\). We first construct a complex
point \(p\) where \(Q_j=0\) is smooth and all
other \(Q_\ell\ne0\). Put
\[
 V(t)=(1-t^2,\ i(1+t^2),\ 2t),\qquad
                       p=a_j+sV(t).
 \tag{12.2}
\]
For complex \(s,t\), \(V(t)\cdot V(t)=0\).
For \(\ell\ne j\) set \(b=a_\ell-a_j\ne0\).
Then
\[
 Q_\ell(a_j+sV(t))=b\cdot b-2s\,b\cdot V(t).
 \tag{12.3}
\]
This is a nonzero polynomial in \(s,t\): if it
were zero identically, the coefficients of
\[
                  b\cdot V(t)
                =(b_1+i b_2)+2b_3t+(-b_1+i b_2)t^2
 \tag{12.4}
\]
would force \(b_1=b_2=b_3=0\).
The finite product of the polynomials (12.3)
and \(s\) is nonzero. Choose \((s,t)\in\mathbb C^2\)
where this product does not vanish. Such a point
exists for a nonzero polynomial, as can also
be seen by successively avoiding finitely many
roots in each variable. The vector \(V(t)\)
is never zero, and \(s\ne0\), so
\(\nabla Q_j(p)=2sV(t)\ne0\). This proves the claim
about \(p\), without using an unproved assertion
about intersections of quadrics.

The open complex set
\[
                     \mathcal V=\mathbb C^3\setminus
                                     \bigcup_{\ell=1}^M\{Q_\ell=0\}
 \tag{12.5}
\]
is path connected. Given two of its points \(x,y\),
restrict each \(Q_\ell\) to the complex affine
line \(x+t(y-x)\). It is a polynomial in \(t\)
which is not identically zero, because it is
nonzero at \(t=0\). Its zeros form a finite set.
A path in the complex \(t\)-plane from \(0\)
to \(1\) can avoid all these finitely many points.
Its image connects \(x\) and \(y\) in \(\mathcal V\).

Near the constructed \(p\), the holomorphic
implicit function theorem makes \(Q_j\) one
complex coordinate, say \(w_1\), in a small
polydisc. All other \(Q_\ell\) are nonzero
there and admit single-valued holomorphic roots
there, by shrinking the polydisc and choosing
the convergent local square-root branch.
Take a small loop with \(w_1=\epsilon e^{i\theta}\),
\(0\le\theta\le2\pi\), and the other coordinates
fixed at their values at \(p\). Analytic
continuation of a root of \(Q_j=w_1\) changes
its sign, whereas every other root returns
unchanged.

Now suppose (12.1) were identically zero on
real \(\Omega\). At any real base point \(x_*\)
in \(\Omega\), every \(Q_\ell\ne0\), and the
real analytic roots extend to holomorphic germs.
The purported identity is a zero holomorphic
germ: an analytic identity on a real open
neighborhood gives zero Taylor coefficients.
Using path connectedness of \(\mathcal V\),
continue these germs from \(x_*\) to the base
of the small loop just described, around that
loop, and back along the reversed connecting
path. Each nonzero algebraic root can be
continued along such a path by successively
choosing local roots; the only possible choices
at any point are the two signs.
All roots other than \(r_j\) return to their
initial germs, while \(r_j\) returns to its
negative. The connecting path and its reversal
cancel their continuation for every root;
the single inserted loop supplies precisely
the one sign change.

Analytic continuation preserves the zero identity,
and the polynomial term in (12.1) is single-valued.
Subtracting the continued identity from the
initial one gives \(2q_j r_j(x_*)=0\).
The root is nonzero, so \(q_j=0\).
Repeating for each index forces \(q=0\), the
claimed contradiction.

This step continues only a proposed algebraic
radius identity in complex space, in order to
show it cannot be an ambient identity. It
does not assert that the physical field,
obstacle exterior, or candidate real surface
continues across a cut or through an obstacle.

## 13. Completion of the theorem

The function \(B\) in (12.1) is a globally
real analytic, complex-valued algebraic
function on the stipulated connected domain.
By (11.5) it vanishes on the analytic zero
surface chart. By Section 12 it is not
identically zero.

Apply the complex minimal-polynomial argument
(4.2)--(4.3). There is a nonzero real polynomial
vanishing on this chart. The minimum-order
regularization (4.1) yields a nonempty Nash
surface subpatch on which the actual \(U\)
vanishes. This contradicts the Nash finishing
lemma of Section 7.

The zero-amplitude case, no-source case, and
single real completed center were already
treated in Sections 3 and 8. Thus the argument
covers every finite source configuration
allowed in (1.1)--(1.3), proving the theorem.

## 14. Audit boundaries and relation to the simpler candidates

The real-center finite-jet and single axial
complex-source packets were consulted as author
work, and their frozen bytes were preserved.
No result or verifier verdict from those
packets is a premise of this manuscript.
The one-variable Ax statement and every
mathematical reduction used here have been
stated with their proofs or exact source.

The following distinctions are essential:

- Conjugate centers are adjoined before taking
  the second phase equation. An outgoing
  exponential at a nonreal center is conjugated
  to the inverse exponential at its conjugate
  center, not generally at the same center.
- The two equations give a transcendence-degree
  bound, without claiming finite phase fibers.
  Their independence is proved after every
  possible spatial-slice specialization.
- A synchronized radius relation may have a
  complex constant. The nonzero real polynomial
  is obtained by coefficient conjugation in
  (4.3), not by incorrectly declaring that
  constant real.
- The monodromy proof uses distinct complex
  centers and the bilinear squared distances.
  It is not a real-center cusp argument.
- A nonreal center is excluded from the
  incident phase class by the full imaginary
  affine equation and real quadratic equation.
  Fixed-modulus ellipsoids or generic complex
  codimension are not used.
- Continuation over a complete unbounded
  paraboloid is used only for a real center's
  own explicit amplitude, which is analytic
  there independently of the other branches.

The companion exact algebra checks are finite
consistency certificates for the displayed
polynomial formulas. They do not substitute
for Ax, analytic continuation, surface
regularization, or the all-order induction.
The complete proof above is the proposed
mathematical input for an independent check.

Specifically, check_complex_algebra.py and its
unedited COMPLEX_ALGEBRA_OUTPUT.txt check the
null-cone formulas, the real/imaginary decomposition
in Section 6 and its axis reduction, the universal
top-degree phase coefficient for \(M=2,\ldots,8\),
the conjugation-involution reindexing, and the
orphan-variable numerator coefficient.
The companion check_complex_green_amplitudes.py
and COMPLEX_GREEN_AMPLITUDE_OUTPUT.txt check the
first two derivative formulas, Laplacian amplitude,
and consistency of all derivative paths through
total order four (35 multiindices), over the
complex bilinear quadric \(\omega\cdot\omega=1\).
Both programs use exact integer polynomial
arithmetic with formal \(i\) or \(ik\); no
numerical quadrature or floating-point tolerances
enter any assertion.

No native call, recursive delegation, B work,
installation, paid action, reset redemption,
or publication was performed by this author.
This finite-source theorem does not classify
all scattering representations and leaves
the original physical inverse problem open.


# Complete accompanying file: check_complex_algebra.py

```python
"""Exact integer polynomial checks for the finite-complex-source candidate."""
from pathlib import Path


class P:
    def __init__(self, terms=None):
        self.terms = {m: c for m, c in (terms or {}).items() if c}

    @staticmethod
    def coerce(value):
        return value if isinstance(value, P) else P({(): value})

    def __add__(self, other):
        other = P.coerce(other)
        out = dict(self.terms)
        for m, c in other.terms.items():
            out[m] = out.get(m, 0) + c
        return P(out)

    __radd__ = __add__

    def __neg__(self):
        return P({m: -c for m, c in self.terms.items()})

    def __sub__(self, other):
        return self + -P.coerce(other)

    def __rsub__(self, other):
        return P.coerce(other) + -self

    def __mul__(self, other):
        other = P.coerce(other)
        out = {}
        for m, c in self.terms.items():
            for n, d in other.terms.items():
                powers = dict(m)
                for name, power in n:
                    powers[name] = powers.get(name, 0) + power
                key = tuple(sorted((name, power) for name, power in powers.items()
                                   if power))
                out[key] = out.get(key, 0) + c * d
        return P(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        out = P.coerce(1)
        for _ in range(n):
            out = out * self
        return out

    def __eq__(self, other):
        return self.terms == P.coerce(other).terms

    def sub(self, mapping):
        out = P()
        for m, c in self.terms.items():
            term = P.coerce(c)
            for name, power in m:
                assert power >= 0
                term *= P.coerce(mapping.get(name, var(name))) ** power
            out += term
        return out

    def coeff(self, name, power):
        out = {}
        for m, c in self.terms.items():
            powers = dict(m)
            if powers.pop(name, 0) == power:
                key = tuple(sorted(powers.items()))
                out[key] = out.get(key, 0) + c
        return P(out)

    def reduce_i(self):
        out = {}
        for m, c in self.terms.items():
            powers = dict(m)
            exponent = powers.pop("I", 0)
            c *= (-1) ** (exponent // 2)
            if exponent % 2:
                powers["I"] = 1
            key = tuple(sorted(powers.items()))
            out[key] = out.get(key, 0) + c
        return P(out)

    def part_of_total_degree(self, names, degree):
        return P({m: c for m, c in self.terms.items()
                  if sum(p for name, p in m if name in names) == degree})


def var(name, exponent=1):
    return P({((name, exponent),): 1})


def prod(items):
    out = P.coerce(1)
    for item in items:
        out *= item
    return out


I = var("I")
S, T = var("S"), var("T")
b = [var(f"b{j}") for j in range(3)]
V = [1 - T**2, I * (1 + T**2), 2 * T]
assert sum(v**2 for v in V).reduce_i() == 0
other_radius = sum((S * V[j] - b[j])**2 for j in range(3))
other_formula = sum(v**2 for v in b) - 2 * S * sum(b[j] * V[j] for j in range(3))
assert (other_radius - other_formula).reduce_i() == 0
dot = sum(b[j] * V[j] for j in range(3))
assert dot.coeff("T", 0) == b[0] + I * b[1]
assert dot.coeff("T", 1) == 2 * b[2]
assert dot.coeff("T", 2) == -b[0] + I * b[1]

x = [var("x"), var("y"), var("z")]
u = [var(f"u{j}") for j in range(3)]
v = [var(f"v{j}") for j in range(3)]
s, t = var("s"), var("t")
Qminus = sum((x[j] - u[j] - I * v[j])**2 for j in range(3))
Qminus -= (x[2] + s + I * t)**2
F = x[0]**2 + x[1]**2 - 2 * u[0] * x[0] - 2 * u[1] * x[1]
F -= 2 * (u[2] + s) * x[2]
F += sum(c**2 for c in u) - sum(c**2 for c in v) - s**2 + t**2
L = -2 * sum(v[j] * x[j] for j in range(3)) - 2 * t * x[2]
L += 2 * sum(u[j] * v[j] for j in range(3)) - 2 * s * t
assert (Qminus - F - I * L).reduce_i() == 0
special = {"v0": 0, "v1": 0, "v2": -t, "s": -u[2]}
assert L.sub(special) == 0
assert F.sub(special) == (x[0] - u[0])**2 + (x[1] - u[1])**2

for M in range(2, 9):
    names = {f"T{j}" for j in range(M - 1)}
    Ts = [var(f"T{j}") for j in range(M - 1)]
    bs = [var(f"B{j}") for j in range(M)]
    last = -1 - sum(Ts)
    phase = last * prod(Ts) + bs[-1] * prod(Ts)
    phase += sum(bs[j] * last * prod(Ts[ell] for ell in range(M - 1) if ell != j)
                 for j in range(M - 1))
    leading = -sum(Ts) * prod(Ts)
    assert phase.part_of_total_degree(names, M) == leading
    target = tuple((f"T{j}", 2 if j == 0 else 1) for j in range(M - 1))
    assert phase.terms[target] == -1

    # A representative nontrivial conjugation involution, with a fixed point
    # when M is odd. Formal inverses are Laurent monomials, never floats.
    tau = [j + 1 if j % 2 == 0 and j + 1 < M else
           j - 1 if j % 2 == 1 else j for j in range(M)]
    As = [var(f"A{j}") for j in range(M)]
    Asharp = [var(f"C{j}") for j in range(M)]
    vinv = [var(f"V{j}", -1) for j in range(M)]
    before = 1 + sum(Asharp[j] * As[tau[j]] * vinv[tau[j]] for j in range(M))
    after = 1 + sum(As[j] * Asharp[tau[j]] * vinv[j] for j in range(M))
    assert before == after

# The orphan-variable argument is exact over any coefficient field:
# C/T + N/D, with C,D != 0 and C,N,D independent of T, has numerator
# C*D+T*N and nonzero T-constant coefficient C*D.
C, D, NN, TT = (var(name) for name in ["C", "D", "NN", "TT"])
assert (C * D + TT * NN).coeff("TT", 0) == C * D

lines = [
    "PASS null-cone parametrization V(T).V(T)=0 over Q(i)[T]",
    "PASS Q_other(a_j+S*V)=b.b-2*S*b.V with all coefficients exact",
    "PASS coefficients of b.V: b0+i*b1, 2*b2, -b0+i*b1",
    "PASS Re/Im decomposition of Q_a-(z+beta)^2",
    "PASS imaginary-affine identity case reduces real equation to |y-u_perp|^2",
    "PASS phase polynomial top degree and coefficient -1 for every M=2,...,8",
    "PASS conjugation-involution reindexing for every M=2,...,8",
    "PASS orphan numerator has nonzero formal T-constant coefficient C*D",
    "Exact integer sparse-polynomial arithmetic; I^2=-1, no floating point.",
    "Geometric, all-M, and analytic conclusions are proved in the manuscript.",
    "This certificate does not verify Ax or the complete theorem."
]
output = "\n".join(lines) + "\n"
Path(__file__).with_name("COMPLEX_ALGEBRA_OUTPUT.txt").write_text(output, encoding="utf-8")
print(output, end="")

```


# Complete accompanying file: COMPLEX_ALGEBRA_OUTPUT.txt

```text
PASS null-cone parametrization V(T).V(T)=0 over Q(i)[T]
PASS Q_other(a_j+S*V)=b.b-2*S*b.V with all coefficients exact
PASS coefficients of b.V: b0+i*b1, 2*b2, -b0+i*b1
PASS Re/Im decomposition of Q_a-(z+beta)^2
PASS imaginary-affine identity case reduces real equation to |y-u_perp|^2
PASS phase polynomial top degree and coefficient -1 for every M=2,...,8
PASS conjugation-involution reindexing for every M=2,...,8
PASS orphan numerator has nonzero formal T-constant coefficient C*D
Exact integer sparse-polynomial arithmetic; I^2=-1, no floating point.
Geometric, all-M, and analytic conclusions are proved in the manuscript.
This certificate does not verify Ax or the complete theorem.

```


# Complete accompanying file: check_complex_green_amplitudes.py

```python
"""Exact polynomial checks over the complex bilinear quadric of the Green-amplitude recurrence."""
from itertools import product
from pathlib import Path

def const(c):
    return {} if not c else {(0, 0, 0, 0): c}

def variable(j):
    powers = [0] * 4
    powers[j] = 1
    return {tuple(powers): 1}

def add(*items):
    out = {}
    for item in items:
        for powers, value in item.items():
            out[powers] = out.get(powers, 0) + value
    return {p: c for p, c in out.items() if c}

def scale(c, item):
    return {p: c * a for p, a in item.items() if c * a}

def mul(*items):
    out = const(1)
    for item in items:
        new = {}
        for p, a in out.items():
            for q, b in item.items():
                pq = tuple(x + y for x, y in zip(p, q))
                new[pq] = new.get(pq, 0) + a * b
        out = {p: c for p, c in new.items() if c}
    return out

def derivative(item, j):
    out = {}
    for p, c in item.items():
        if p[j]:
            q = list(p)
            q[j] -= 1
            out[tuple(q)] = c * p[j]
    return out

def sphere_reduce(item):
    # Exact reduction modulo w3^2 = 1-w1^2-w2^2.
    stack = list(item.items())
    out = {}
    while stack:
        p, c = stack.pop()
        if p[2] < 2:
            out[p] = out.get(p, 0) + c
            continue
        q = list(p)
        q[2] -= 2
        stack.append((tuple(q), c))
        for j in [0, 1]:
            r = list(q)
            r[j] += 2
            stack.append((tuple(r), -c))
    return {p: c for p, c in out.items() if c}

w = [variable(j) for j in range(3)]
L = variable(3)  # L = ik; no floating-point frequency is used.

def tangent(item, ell):
    euler = add(*(mul(w[j], derivative(item, j)) for j in range(3)))
    return add(derivative(item, ell), scale(-1, mul(w[ell], euler)))

def advance(amplitude, ell):
    out = []
    for m in range(len(amplitude) + 1):
        same = amplitude[m] if m < len(amplitude) else {}
        previous = amplitude[m - 1] if m else {}
        out.append(add(mul(L, w[ell], same), tangent(previous, ell),
                       scale(-m, mul(w[ell], previous))))
    return out

amplitudes = {(0, 0, 0): [const(1)]}
indices = sorted((p for p in product(range(5), repeat=3) if sum(p) <= 4),
                 key=lambda p: (sum(p), p))
for alpha in indices[1:]:
    possibilities = []
    for ell in range(3):
        if alpha[ell]:
            parent = list(alpha)
            parent[ell] -= 1
            possibilities.append(advance(amplitudes[tuple(parent)], ell))
    chosen = possibilities[0]
    for other in possibilities[1:]:
        assert len(chosen) == len(other)
        assert all(not sphere_reduce(add(p, scale(-1, q)))
                   for p, q in zip(chosen, other))
    leading = {tuple(alpha) + (sum(alpha),): 1}
    assert chosen[0] == leading
    assert len(chosen) == sum(alpha) + 1
    amplitudes[alpha] = chosen

for ell in range(3):
    alpha = tuple(1 if j == ell else 0 for j in range(3))
    assert amplitudes[alpha] == [mul(L, w[ell]), scale(-1, w[ell])]
    for m in range(3):
        beta = tuple((1 if j == ell else 0) + (1 if j == m else 0)
                     for j in range(3))
        delta = const(1 if ell == m else 0)
        ww = mul(w[ell], w[m])
        expected = [mul(L, L, ww), mul(L, add(delta, scale(-3, ww))),
                    add(scale(3, ww), scale(-1, delta))]
        assert amplitudes[beta] == expected

trace = [add(*(amplitudes[tuple(2 if j == ell else 0 for j in range(3))][m]
                for ell in range(3))) for m in range(3)]
assert not sphere_reduce(add(trace[0], scale(-1, mul(L, L))))
assert not sphere_reduce(trace[1])
assert not sphere_reduce(trace[2])
lines = [
    "PASS exact first derivative amplitude for all three components",
    "PASS exact second derivative amplitude for all nine component pairs",
    "PASS Laplacian amplitude equals (ik)^2/r on the complex bilinear quadric",
    "PASS alternative derivative paths agree modulo omega.dot(omega)-1",
    f"PASS leading amplitude (ik)^|alpha| omega^alpha for {len(indices)} multiindices",
    "PASS recurrence has only r^(-1-m), 0<=m<=|alpha|, through order four",
    "Exact integer polynomial arithmetic; L denotes ik, no numerical samples.",
    "All-order validity and uniform decay are proved in the manuscript.",
    "These checks do not verify Ax, slice synchronization, or the complete theorem."
]
output = "\n".join(lines) + "\n"
Path(__file__).with_name("COMPLEX_GREEN_AMPLITUDE_OUTPUT.txt").write_text(output, encoding="utf-8")
print(output, end="")


```


# Complete accompanying file: COMPLEX_GREEN_AMPLITUDE_OUTPUT.txt

```text
PASS exact first derivative amplitude for all three components
PASS exact second derivative amplitude for all nine component pairs
PASS Laplacian amplitude equals (ik)^2/r on the complex bilinear quadric
PASS alternative derivative paths agree modulo omega.dot(omega)-1
PASS leading amplitude (ik)^|alpha| omega^alpha for 35 multiindices
PASS recurrence has only r^(-1-m), 0<=m<=|alpha|, through order four
Exact integer polynomial arithmetic; L denotes ik, no numerical samples.
All-order validity and uniform decay are proved in the manuscript.
These checks do not verify Ax, slice synchronization, or the complete theorem.

```


# Fresh complete verification boundary

Read and check every mathematical step of the complete proof, without using any earlier verifier verdict as a premise. Focus on the conjugation-completed phase variables and both closed-active-set and missing-conjugate algebraic-constraint cases; nonzero numerator after every fixed spatial slice; exact one-variable Ax SF hypotheses; both countability synchronizations on common intervals; all complex constants and the nonzero real polynomial extraction; independent sign monodromy for each distinct complex squared distance using the explicit null-cone point and connecting paths; exclusion of a nonreal center from the incident phase class; real-center paraboloid uniqueness and continuation of only its own explicit amplitude beyond the original domain; zero amplitudes and the single real center case; the complete Nash exponential-independence argument; all-order derivative recurrence and actual Sommerfeld radiation. The source dot products are complex bilinear, not Hermitian. The branch domain is not assumed semialgebraic, and no physical field is continued through the obstacle. The exact programs certify only their finite algebraic identities, not the transcendence or analytic theorem. Source approximations, infinite expansions, continuous densities and the unrestricted original physical uniqueness problem are explicitly outside the proved finite representation result.


Use AGENTS.md to verify the above proof for the statement.