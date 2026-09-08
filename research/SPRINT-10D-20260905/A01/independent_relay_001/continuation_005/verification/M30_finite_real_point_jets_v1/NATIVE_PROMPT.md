Run_id: 20260908T174121Z_06eadecb60bb. Statement: Fix \(k>0\), \(d\in S^2\), and finitely many distinct real
points \(a_1,\ldots,a_M\). For each center choose a finite
set of multiindices and arbitrary complex coefficients
\(c_{j,\alpha}\). On the complement of the centers define
\[
 U(x)=e^{ikd\cdot x}+
       \sum_{j=1}^{M}\sum_{\alpha}c_{j,\alpha}
             \partial_x^\alpha
                  \left(\frac{e^{ik|x-a_j|}}{|x-a_j|}\right).
 \tag{1.1}
\]

**Theorem.** The exact field (1.1) has no nonempty embedded
\(C^1\) two-dimensional zero patch away from its centers.
It therefore cannot vanish on an entire nonempty compact
smooth boundary disjoint from these centers.

No restrictions are imposed on the real-center geometry,
the finite derivative orders, or the complex coefficients.
The incident coefficient is exactly one and the prescribed
\(k,d\) are unchanged. A factor \(1/(4\pi)\), or using
derivatives with respect to the source center, is absorbed
in the coefficients.

The proof also establishes the same conclusion for the explicit
class
\[
 U=e^{ikz}+\sum_{j=1}^N A_j(x)e^{ikr_j},\qquad
 z=d\cdot x,\quad r_j=|x-a_j|,
 \tag{1.2}
\]
where each \(A_j\) is a fixed element of
\(\mathbb C[x-a_j,r_j,r_j^{-1}]\), is analytic away from
its own center, and is \(O(|x|^{-1})\) uniformly at infinity.
No Helmholtz assumption is required for this auxiliary explicit
amplitude class. Section 3 proves that (1.1) belongs to it.

A separate lemma in Sections 6--7 excludes Nash zero patches
for a wider class of globally analytic Nash amplitudes.
The full smooth-surface theorem is proved only for the
explicit class (1.2) and hence for finite point jets;
no unexamined algebraic specialization of arbitrary Nash
amplitudes is used.

This remains a finite-source-model result. It does not treat
continuous densities, infinite multipole expansions, complex
source centers, smooth limits of finite sums, or arbitrary
physical scattered fields. The original inverse-obstacle
goal remains open.

Verify the complete twelve-section theorem and its stated auxiliary conclusions: every finite real-center, finite-order constant-coefficient derivative sum of the outgoing Green kernel plus the fixed coefficient-one incident plane has no C1 two-dimensional zero patch away from the centers. The complete theorem is also stated for the explicit Laurent-amplitude class with global decay. The broader globally analytic Nash-amplitude lemma only excludes Nash patches; do not silently extend the full slicing theorem to that broader class.. Proof:
# Finite real point multipoles: complete no-zero-surface candidate

Contract A_INDEPENDENT_RELAY_V1_20260908. A-only bounded author
candidate, 2026-09-09. This complete proof is intended for a fresh
independent examination; no verifier verdict is a premise.

## 1. Main theorem and scope

Fix \(k>0\), \(d\in S^2\), and finitely many distinct real
points \(a_1,\ldots,a_M\). For each center choose a finite
set of multiindices and arbitrary complex coefficients
\(c_{j,\alpha}\). On the complement of the centers define
\[
 U(x)=e^{ikd\cdot x}+
       \sum_{j=1}^{M}\sum_{\alpha}c_{j,\alpha}
             \partial_x^\alpha
                  \left(\frac{e^{ik|x-a_j|}}{|x-a_j|}\right).
 \tag{1.1}
\]

**Theorem.** The exact field (1.1) has no nonempty embedded
\(C^1\) two-dimensional zero patch away from its centers.
It therefore cannot vanish on an entire nonempty compact
smooth boundary disjoint from these centers.

No restrictions are imposed on the real-center geometry,
the finite derivative orders, or the complex coefficients.
The incident coefficient is exactly one and the prescribed
\(k,d\) are unchanged. A factor \(1/(4\pi)\), or using
derivatives with respect to the source center, is absorbed
in the coefficients.

The proof also establishes the same conclusion for the explicit
class
\[
 U=e^{ikz}+\sum_{j=1}^N A_j(x)e^{ikr_j},\qquad
 z=d\cdot x,\quad r_j=|x-a_j|,
 \tag{1.2}
\]
where each \(A_j\) is a fixed element of
\(\mathbb C[x-a_j,r_j,r_j^{-1}]\), is analytic away from
its own center, and is \(O(|x|^{-1})\) uniformly at infinity.
No Helmholtz assumption is required for this auxiliary explicit
amplitude class. Section 3 proves that (1.1) belongs to it.

A separate lemma in Sections 6--7 excludes Nash zero patches
for a wider class of globally analytic Nash amplitudes.
The full smooth-surface theorem is proved only for the
explicit class (1.2) and hence for finite point jets;
no unexamined algebraic specialization of arbitrary Nash
amplitudes is used.

This remains a finite-source-model result. It does not treat
continuous densities, infinite multipole expansions, complex
source centers, smooth limits of finite sums, or arbitrary
physical scattered fields. The original inverse-obstacle
goal remains open.

## 2. Exact external theorem and elementary conventions

We use Ax's proved one-variable formal statement:
if \(f_1,\ldots,f_m\in t\mathbb C[[t]]\) are linearly
independent over \(\mathbb Q\), then
\[
 \operatorname{trdeg}_{\mathbb C}
 \mathbb C(f_1,\ldots,f_m,e^{f_1},\ldots,e^{f_m})\ge m+1.
 \tag{2.1}
\]
This is (SF), printed p. 483, in James Ax's original
*Transcendence and differential algebraic geometry*,
ICM Nice 1970, volume 1, pp. 483--485. The original
page was read and visually checked in the preceding task;
the inequality is \(\ge m+1\). Ax identifies (SF) as a
consequence of his following theorem.
[Original IMU proceedings](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf).

The article occupies zero-based PDF pages 520--522.
The original scans, OCR, and rendering remain privately
archived under relay/.runtime/literature/continuation005/
ax_nondegenerate/, with hashes recorded in
continuation_005/three_center_attack/ax_nondegenerate/
PRIVATE_SOURCE_MANIFEST.json. No source text or scan is
copied here. The Annals publisher metadata was accessible,
but its full article was not read; the actual source used
is the Ax-authored ICM statement above.

We subtract constant terms in every application of (2.1).
We use no numerical Schanuel conjecture, several-variable
Ax theorem, generic phase Jacobian, or finite-fiber claim.

A complex Nash function means that its real and imaginary
parts are real analytic and semialgebraic, equivalently
locally analytic algebraic functions. Compositions and
restrictions by Nash charts remain Nash: analyticity is
preserved, and their graphs are projections of finite
systems of semialgebraic graph conditions. We use these
standard elementary properties of Nash functions.
For the full theorem, every amplitude is more explicitly
a Laurent polynomial in coordinates and a positive
distance, as in (1.2).

## 3. Finite Green derivatives have the required explicit amplitudes

At one center put \(\xi=x-a\), \(r=|\xi|>0\), and
\(\omega=\xi/r\). For every multiindex \(\alpha\),
\[
 \partial_x^\alpha(e^{ikr}/r)
          =e^{ikr} A_\alpha(\xi),\qquad
 A_\alpha(\xi)=
       \sum_{m=0}^{|\alpha|}r^{-1-m}P_{\alpha,m}(\omega),
 \tag{3.1}
\]
where the \(P_{\alpha,m}\) are complex polynomials.

Here is a constructive induction. Start with
\(P_{0,0}=1\), taking all out-of-range indices as zero.
For a polynomial \(P(\omega)\), define
\[
 T_\ell P=\partial_{\omega_\ell}P-
                 \omega_\ell\sum_{\nu=1}^3
                            \omega_\nu\partial_{\omega_\nu}P.
 \tag{3.2}
\]
The identities
\[
 \partial_{x_\ell}r=\omega_\ell,\qquad
 \partial_{x_\ell}\omega_\nu=
                   r^{-1}(\delta_{\ell\nu}-\omega_\ell\omega_\nu)
 \tag{3.3}
\]
give
\[
 P_{\alpha+e_\ell,m}
      =ik\omega_\ell P_{\alpha,m}
           +T_\ell P_{\alpha,m-1}
           -m\omega_\ell P_{\alpha,m-1}.
 \tag{3.4}
\]
Indeed differentiating a term with radial power
\(r^{-1-(m-1)}=r^{-m}\) contributes
\(r^{-1-m}(T_\ell-m\omega_\ell)P_{\alpha,m-1}\);
differentiating the exponential contributes the first
term in (3.4). This proves (3.1) for all finite orders.
In particular
\[
                    P_{\alpha,0}=(ik)^{|\alpha|}\omega^\alpha.
 \tag{3.5}
\]

Since \(\omega=\xi/r\), every expression (3.1) belongs
to \(\mathbb C[\xi_1,\xi_2,\xi_3,r,r^{-1}]\).
It is globally analytic and Nash on \(\mathbb R^3\setminus\{a\}\).
The finitely many polynomials in (3.1) are bounded on
\(S^2\), so \(A_\alpha=O(r^{-1})\) uniformly in direction
as \(r\to\infty\). A finite sum at a fixed center has
the same properties. At infinity \(r_j\) is comparable
to \(|x|\), giving the uniform decay in (1.2).

For reference the first two derivative amplitudes are
\[
 A_{e_\ell}=\omega_\ell(ik/r-r^{-2}),
 \tag{3.6}
\]
\[
 A_{e_\ell+e_m}
   =-\frac{k^2\omega_\ell\omega_m}{r}
     +\frac{ik(\delta_{\ell m}-3\omega_\ell\omega_m)}{r^2}
     +\frac{3\omega_\ell\omega_m-\delta_{\ell m}}{r^3}.
 \tag{3.7}
\]
Their trace gives \(\Delta(e^{ikr}/r)=-k^2e^{ikr}/r\)
away from the center. Higher Cartesian derivatives commute
with this constant-coefficient equation. The derivatives are
outgoing as well: (3.1), (3.5), and
\[
 r_j=R-\widehat x\cdot a_j+O(R^{-1}),\qquad R=|x|\to\infty
 \tag{3.8}
\]
give an expansion \(e^{ikR}R^{-1}\) times a smooth angular
coefficient, with a remainder \(O(R^{-2})\) whose radial
derivative has the corresponding differentiated expansion.
Thus \((\partial_R-ik)u^s=O(R^{-2})\) uniformly for these
finite sums. None of these PDE properties is needed in
the remaining zero-surface argument.

At a center, a nonzero coefficient array can still produce
the identically zero exterior field; for example
\((\Delta+k^2)(e^{ikr}/r)=0\). Combine all terms at each
center into its actual amplitude \(A_j\), and delete
any amplitude that is identically zero off that center.
Call the number of remaining centers \(N\). This
operation preserves the exact field. If \(N=0\),
the field is the nonvanishing incident plane and the
theorem is immediate.

## 4. Polynomial constraints and analytic or Nash surface extraction

We will use two regularization facts, with their proofs.

First, if a nonzero real analytic function \(f\) on a
connected open subset of \(\mathbb R^3\) vanishes on
an embedded \(C^1\) surface \(S\), that surface contains
a regular analytic subpatch. Every point has finite
vanishing order for \(f\). Let \(m\ge1\) be the
minimum of the orders over \(S\), and choose a point
attaining it. All partial derivatives of order less
than \(m\) vanish on the whole surface. Removing one
differentiation from a nonzero order-\(m\) derivative
at the selected point gives an analytic \(g\) with
\[
                         g|_S=0,\qquad \nabla g\ne0
                             \quad\hbox{at that point}.
 \tag{4.1}
\]
The analytic implicit function theorem makes \(g=0\)
a regular analytic surface nearby. The inclusion
of \(S\) into it is locally an isomorphism between
two-dimensional tangent spaces, so the \(C^1\)
inverse function theorem makes \(S\) locally open
in that analytic surface.

If \(f\) is a nonzero polynomial, the same argument
makes \(g\) a polynomial. Its regular level is locally
an analytic algebraic graph, hence a Nash surface.
Consequently a \(C^1\) surface contained in a nonzero
polynomial zero set has a nonempty Nash subpatch,
even when the original polynomial was singular
everywhere on the surface.

Second, a nonzero real analytic Nash function \(B(x)\)
on a connected domain has its zero set contained
in a nonzero real polynomial zero set. Its irreducible
minimal polynomial over \(\mathbb R(x_1,x_2,x_3)\)
has nonzero constant coefficient; otherwise
irreducibility would force \(B=0\) as a function.
Clear denominators in that polynomial relation to get
\[
                 P_m(x)B(x)^m+\cdots+P_1(x)B(x)+P_0(x)=0,
 \tag{4.2}
\]
where \(P_0\) is a nonzero real polynomial. After
denominators are cleared the identity extends across
their zeros by the analytic identity theorem. At a
zero of \(B\), it gives \(P_0=0\).
Together with the preceding paragraph, this supplies
a Nash subpatch of any \(C^1\) surface on which \(B=0\).

## 5. Algebraic-exponential independence on Nash patches

Exponentials of finitely many holomorphic algebraic
functions from different classes modulo additive
constants are linearly independent over holomorphic
algebraic coefficients.

To prove this on a two-variable local parameter domain,
suppose a nonzero relation exists. Choose a generic
complex affine line through an interior point. For
each nonzero coefficient and each nonconstant phase
difference, take its first nonzero homogeneous Taylor
term (subtracting the value at the base point for a
phase difference). Avoid the proper algebraic sets
of directions where any such term vanishes.
Also avoid the finitely many direction sets on which
all coefficients of a chosen nonzero algebraic relation
for a germ would vanish identically. Such a set is
proper by applying the same Taylor-term argument to
one nonzero coefficient. Thus all restricted functions
remain algebraic one-variable germs, nonzero
coefficients remain nonzero, and the distinct phase
classes remain distinct.

Place the finitely many restricted algebraic germs
on a common compact nonsingular algebraic covering
curve. They are single-valued meromorphic functions
there. Choose a relation with the fewest nonzero
terms and divide by its last term:
\[
                              1+\sum_{j<s}b_je^{g_j}=0.
 \tag{5.1}
\]
Differentiate with respect to a nonconstant
meromorphic coordinate. A nonzero resulting relation
would have fewer terms, contradicting minimality.
Hence every resulting coefficient vanishes, giving
\[
                                  db_j/b_j=-dg_j.
 \tag{5.2}
\]
A meromorphic logarithmic derivative has at most
simple poles. Every nonconstant meromorphic function
on a compact curve has a pole, and its differential
has a pole of order at least two there. Thus (5.2)
is impossible for a nonconstant \(g_j\).
The resulting meromorphic differential identity,
initially obtained on a coordinate patch, extends
to the connected curve. This proves the stated
independence.

If several original phases have constant differences,
first group their coefficients with the corresponding
constant exponential factors. The independence just
proved says that the coefficient of each remaining
phase class must vanish identically.

## 6. Distinct centers cannot share an incident-phase paraboloid patch

Fix a real center \(a=(b,a_\parallel)\) in coordinates
\((y,z)\in d^\perp\times\mathbb R\), where
\(z=d\cdot x\), \(b=a-(a\cdot d)d\), and
\(a_\parallel=a\cdot d\).
Suppose
\[
                               |x-a|-z=\beta
 \tag{6.1}
\]
holds on a two-dimensional patch. Put
\(\gamma=\beta+a_\parallel\). Then
\[
                  |x-a|-(z-a_\parallel)=\gamma\ge0.
 \tag{6.2}
\]
If \(\gamma=0\), the solution set is the forward
axis ray \(y=b,\ z\ge a_\parallel\), which cannot
contain a two-dimensional patch. Thus \(\gamma>0\).

For \(\gamma>0\), (6.1) is exactly the full paraboloid
\[
 z=a_\parallel+
                  \frac{|y-b|^2-\gamma^2}{2\gamma}.
 \tag{6.3}
\]
Squaring (6.2) proves this equation. Conversely on
(6.3), \(z-a_\parallel+\gamma
       =(|y-b|^2+\gamma^2)/(2\gamma)>0\), so the
positive square root gives (6.2) without extraneous
points. This paraboloid is a connected analytic
graph over all \(d^\perp\cong\mathbb R^2\), is
unbounded, and avoids its own center.

Suppose two distinct centers' incident-phase surfaces
contain the same embedded two-dimensional patch.
They both have positive parameters \(\gamma_i,\gamma_j\).
The inclusion of that patch in the first regular
paraboloid is locally open. Projection to \(y\)
then gives an open planar set on which the two
quadratic graphs (6.3) agree.
Their polynomial coefficients are therefore equal.
The quadratic coefficients imply \(\gamma_i=\gamma_j\);
the linear coefficients then imply \(b_i=b_j\);
the constant coefficients finally imply
\(a_{i,\parallel}=a_{j,\parallel}\).
The centers coincide, a contradiction.

Thus an incident-phase class on a two-dimensional
patch can contain at most one distinct real center.

## 7. Wide Nash-amplitude finishing lemma

**Lemma.** Let \(a_1,\ldots,a_N\) be distinct real
centers, and let each \(A_j\) be complex Nash and
real analytic on all of \(\mathbb R^3\setminus\{a_j\}\),
with \(A_j(x)=O(|x|^{-1})\) uniformly at infinity.
Then
\[
                              e^{ikz}+\sum_j A_j e^{ikr_j}
 \tag{7.1}
\]
has no nonempty embedded Nash two-dimensional zero
patch disjoint from the centers.

On such a connected Nash chart, the coordinates,
distances, and restricted amplitudes are algebraic
analytic functions of two real parameters, with
holomorphic algebraic complexifications. Delete
terms whose restricted amplitude is identically
zero; if all disappear the incident plane cannot
vanish.
Group the remaining phases in (7.1) by constant
differences, and apply Section 5. The incident
class has at least one source. For its index set
\(I\) there are real constants \(\beta_j\) such that
\[
 r_j-z=\beta_j\quad(j\in I),\qquad
                     1+\sum_{j\in I}e^{ik\beta_j}A_j=0
                           \quad\hbox{on the chart}.
 \tag{7.2}
\]
By Section 6, \(I\) has at most one member. For its
unique member \(j\), (7.2) says
\[
                               A_j=-e^{-ik\beta_j}\ne0.
 \tag{7.3}
\]
The chart is locally open in the complete connected
paraboloid (6.3) belonging to that center.
The restriction of \(A_j\) to this entire paraboloid
is real analytic: the paraboloid avoids \(a_j\).
The analytic identity theorem therefore extends
(7.3) to the whole paraboloid.
This remains valid if the paraboloid passes through
another source center. Only \(A_j\) is being continued,
and it is analytic at every point other than its own
center.

There are points of this paraboloid with \(|x|\to\infty\).
Its constant nonzero amplitude (7.3) contradicts the
uniform decay of \(A_j\). This proves the lemma.

This lemma is wider than the final finite-jet theorem:
it requires no Laurent representation or Helmholtz
equation, but assumes a Nash zero patch. We next
produce such a patch for the explicit amplitudes
of (1.2).

## 8. Reduction of the full theorem to nonvanishing amplitudes

Work with the nonzero actual amplitudes from Section 3,
or with nonzero explicit amplitudes from (1.2).
Let \(\Omega=\mathbb R^3\setminus\{a_1,\ldots,a_N\}\).
It is connected. The analytic function \(f=\Re U\)
is not identically zero there: along \(x=t e\)
for any unit \(e\perp d\), \(f\to1\) as \(t\to\infty\),
because the finite source sum is \(O(t^{-1})\).

Suppose \(U\) vanishes on a \(C^1\) surface.
Section 4 supplies a regular analytic zero subpatch.
Choose a connected graph chart
\[
 X(u,v)=x_0+u e_1+v e_2+F(u,v)e_3,\qquad
                      (u,v)\in O=(-a,a)^2,
 \tag{8.1}
\]
where the \(e_\ell\) are fixed orthonormal vectors
and \(F\) is real analytic. The chart avoids all centers.

If a globally nonzero amplitude \(A_j\) vanished
identically on this chart, the real Nash function
\(|A_j|^2\) on \(\mathbb R^3\setminus\{a_j\}\)
would be nonzero globally and zero on the chart.
Section 4 would provide a Nash zero subpatch for
the same actual \(U\), contradicting Section 7.
Thus no retained amplitude is identically zero on
the analytic chart. Their finite product is a
nonzero analytic function on connected \(O\).
Choose a point where it is nonzero and shrink
the graph so that
\[
                                A_j(X(u,v))\ne0
                           \quad\hbox{for every }j,(u,v)\in O.
 \tag{8.2}
\]

If \(N=1\), taking moduli in \(U=0\) gives
\(|A_1|^2-1=0\) on the surface. The Nash function
\(|A_1|^2-1\) is not identically zero, since it
tends to \(-1\) at infinity. Section 4 and
Section 7 again give a contradiction.
We may therefore assume \(N\ge2\).

## 9. Two zero equations on each fixed planar slice

On the real graph define
\[
 h_j=ik(r_j-z),\qquad v_j=A_j e^{h_j},\qquad
 b_j=A_j\overline{A_j}=|A_j|^2>0.
 \tag{9.1}
\]
Division by the incident plane and conjugation of
the exact zero identity give
\[
                              \sum_j v_j=-1,\qquad
                              \sum_j b_j/v_j=-1.
 \tag{9.2}
\]

Choose common intervals
\[
 I=(-a/4,a/4),\quad B=(-a/4,a/4),\quad \Lambda=(-1,1).
 \tag{9.3}
\]
For all \(s\in I,b\in B,\lambda\in\Lambda\), the point
\((s,\lambda s+b)\) lies in \(O\).
Fix real \(\lambda,b\). The graph curve
\[
                               s\longmapsto X(s,\lambda s+b)
 \tag{9.4}
\]
is regular and is contained in the affine plane
with chart coordinates \(y_2=\lambda y_1+b\).
In the field of meromorphic germs at \(s=0\), set
\[
 K_0=\mathbb C(s,F(s,\lambda s+b)),\qquad
 K=K_0(r_1,\ldots,r_N).
 \tag{9.5}
\]
All spatial coordinates and \(z\) lie in \(K_0\).
The squared-distance equations make \(K/K_0\)
algebraic, so \(\operatorname{trdeg}_{\mathbb C}K\le2\).

Every \(A_j\) is an explicit Laurent polynomial
in \(x-a_j,r_j,r_j^{-1}\), with all \(r_j\ne0\).
Hence its restriction belongs directly to \(K\).
Conjugating its fixed complex coefficients gives
a second Laurent expression \(A_j^\#\), which
agrees with \(\overline{A_j}\) on the real slice
and also belongs to \(K\).
Thus \(b_j=A_jA_j^\#\in K\).
There is no ambient-Nash-specialization inference
at this step; membership in \(K\) follows from
the explicit expressions.

Equation (9.2), initially valid on the real slice,
holds as holomorphic germ identities using the
formal conjugate \(b_j/v_j\). No conjugation of
the complex parameter is used.

For independent variables \(T_1,\ldots,T_{N-1}\),
put \(T_N=-1-\sum_{j<N}T_j\). Clearing denominators
in the second equation of (9.2) gives
\[
 P(T)=T_N\prod_{j<N}T_j+b_N\prod_{j<N}T_j
          +\sum_{j<N}b_jT_N\prod_{\substack{\ell<N\\\ell\ne j}}T_\ell.
 \tag{9.6}
\]
Its degree-\(N\) homogeneous part is
\[
                                  -\left(\sum_{j<N}T_j\right)
                                           \prod_{j<N}T_j.
 \tag{9.7}
\]
All \(b_j\)-terms have degree at most \(N-1\).
In particular the coefficient of
\(T_1^2T_2\cdots T_{N-1}\) is \(-1\).
This survives every specialization of the spatial
curve. The actual \(N-1\) phase values satisfy a
nonzero polynomial over \(K\), so
\[
 \operatorname{trdeg}_{K}K(v_1,\ldots,v_N)\le N-2,\qquad
 \operatorname{trdeg}_{\mathbb C}K(v_1,\ldots,v_N)\le N.
 \tag{9.8}
\]

Each \(h_j\in K\), and \(e^{h_j}=v_j/A_j\) belongs
to \(K(v_1,\ldots,v_N)\), using (8.2).
Apply Ax (2.1) to \(h_j(s)-h_j(0)\).
Rational independence of these \(N\) series would
force transcendence degree at least \(N+1\),
contrary to (9.8).
Thus for this fixed \((\lambda,b)\) there exists
\(q\in\mathbb Q^N\setminus\{0\}\) with
\[
                      \frac{d}{ds}
                          \sum_jq_jh_j(s,\lambda s+b)=0.
 \tag{9.9}
\]
The identity holds on all of \(I\), by analytic
continuation from its germ at zero. The vector
\(q\) may depend on both slice parameters.

## 10. A single rational relation on the entire surface chart

Write \(H_q(u,v)=\sum_jq_jh_j(u,v)\).
First fix \(\lambda\in\Lambda\). For each vector
in the countable set \(\mathbb Q^N\setminus\{0\}\),
define
\[
 B_q=\{b\in B:
       (\partial_u+\lambda\partial_v)H_q(s,\lambda s+b)=0
                                \text{ for every }s\in I\}.
 \tag{10.1}
\]
Their union is all of \(B\), by (9.9). Since \(B\)
is uncountable, one \(B_q\) is uncountable.
It has an accumulation point in \(B\): exhaust
\(B\) by countably many compact subintervals lying
inside it, and one must meet \(B_q\) uncountably.

For each fixed \(s\in I\), the expression
\[
               b\longmapsto
               (\partial_u+\lambda\partial_v)H_q(s,\lambda s+b)
 \tag{10.2}
\]
is analytic on \(B\), and vanishes on that same
set \(B_q\). The one-variable identity theorem
makes it zero on all of \(B\), for every \(s\).
The map \((s,b)\mapsto(s,\lambda s+b)\) has
determinant one and open image. The analytic
function \((\partial_u+\lambda\partial_v)H_q\)
therefore vanishes on all of connected \(O\).

For every \(\lambda\) in the uncountable interval
\(\Lambda\), some nonzero rational \(q\) thus has
\[
                       (\partial_u+\lambda\partial_v)H_q=0
                                           \quad\hbox{on }O.
 \tag{10.3}
\]
There are countably many possible vectors \(q\),
so one fixed nonzero vector works for two distinct
slopes \(\lambda_1,\lambda_2\).
Subtracting the two identities yields
\(\partial_vH_q=0\), then \(\partial_uH_q=0\).
The function \(H_q\) is constant on connected \(O\).
On the real chart, \(h_j/(ik)\) is real. Hence
for a real constant \(B_0\),
\[
                 \sum_j q_j(r_j(X(u,v))-z(X(u,v)))=B_0.
 \tag{10.4}
\]

All intervals in this argument were fixed before
choosing any rational vector. No uniform choice of
a slice-dependent vector was presumed; the two
countability arguments and analytic continuation
supply it.

## 11. Real-center cusps force a nonzero spatial polynomial

On connected \(\Omega\), define
\[
                 B(x)=\sum_jq_j|x-a_j|
                              -\left(\sum_jq_j\right)d\cdot x-B_0.
 \tag{11.1}
\]
It is real analytic and Nash there, and zero
on the whole graph. It is not identically zero
on \(\Omega\).
Choose \(j\) with \(q_j\ne0\) and a ball about
\(a_j\) containing no other center. If (11.1)
were identically zero, then on this punctured
ball \(q_j|x-a_j|\) would equal a real analytic
function extending through \(a_j\): every other
distance is analytic there.
Continuity would extend the equality to the
center, which is impossible because
\(q_j|x-a_j|\) is not differentiable there.
The distinctness and reality of the centers
are used exactly here.

Apply the minimal-polynomial argument (4.2)
to this nonzero Nash function \(B\). It gives
a nonzero real polynomial \(P_0(x)\) vanishing
on the graph. The minimum-order polynomial
regularization in Section 4 then supplies a
nonempty Nash surface subpatch on which the
actual \(U\) vanishes.
This contradicts the Nash-amplitude finishing
lemma in Section 7.

The theorem for all finite \(N\), including
the cases addressed in Sections 3 and 8,
is proved.

## 12. Precise differences from the monopole candidate and audit boundary

The full monopole proof M29 was read, but neither
its input nor any verdict was modified or used
as a premise. This candidate supplies the entire
proof with the following changes fully expanded:

- finite Green jets are factored into explicit
  analytic Nash Laurent amplitudes, with a proved
  uniform \(O(|x|^{-1})\) bound;
- globally zero center contributions are removed,
  and an amplitude vanishing identically on a
  candidate surface is handled by a nonzero Nash
  constraint and the finishing lemma;
- the one-center case uses the nonzero Nash
  function \(|A_1|^2-1\);
- restricted amplitudes and their formal conjugates
  belong explicitly to each planar-slice field;
- the Nash finishing step uses uniqueness of the
  center for an incident-phase paraboloid, then
  analytic continuation of that center's amplitude
  over the complete unbounded paraboloid and decay.

The assumption of analyticity away from the amplitude's
own center is important for that last continuation.
There is no attempt to continue the whole total field
through other centers.

The algebraic phase polynomial only gives a
transcendence-degree bound. No finite fibers,
generic injectivity, or equivalence between
differentiated rank and phase transport is claimed.
The wide lemma in Section 7 does not silently
extend the full slicing theorem to arbitrary
Nash amplitudes; the explicit Laurent representation
is used where specialization matters.

The accompanying check_green_amplitudes.py uses exact
integer sparse-polynomial arithmetic with a formal
variable \(L=ik\). It verifies (3.6)--(3.7), the
Laplacian identity, leading coefficients, and
agreement of alternative differentiation paths
modulo \(|\omega|^2-1\) for all 35 multiindices
of total order at most four. Every assertion
passes; GREEN_AMPLITUDE_OUTPUT.txt preserves the
raw output. This is an algebraic consistency
check. The all-order recurrence and decay are
proved in Section 3, and no finite computation
substitutes for Ax or the analytic argument.

No native verifier, recursive team, installation,
paid action, reset redemption, B work, or
publication was performed by this agent.
This candidate concerns exact finite real point
jets and does not resolve the original physical
inverse-obstacle goal.


# Complete accompanying file: check_green_amplitudes.py

```python
"""Exact polynomial checks of the Green-amplitude recurrence."""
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
    "PASS Laplacian amplitude equals (ik)^2/r on the unit sphere",
    "PASS alternative derivative paths agree modulo |omega|^2-1",
    f"PASS leading amplitude (ik)^|alpha| omega^alpha for {len(indices)} multiindices",
    "PASS recurrence has only r^(-1-m), 0<=m<=|alpha|, through order four",
    "Exact integer polynomial arithmetic; L denotes ik, no numerical samples.",
    "All-order validity and uniform decay are proved in the manuscript.",
    "These checks do not verify Ax, slice synchronization, or the complete theorem."
]
output = "\n".join(lines) + "\n"
Path(__file__).with_name("GREEN_AMPLITUDE_OUTPUT.txt").write_text(output, encoding="utf-8")
print(output, end="")

```


# Complete accompanying file: GREEN_AMPLITUDE_OUTPUT.txt

```text
PASS exact first derivative amplitude for all three components
PASS exact second derivative amplitude for all nine component pairs
PASS Laplacian amplitude equals (ik)^2/r on the unit sphere
PASS alternative derivative paths agree modulo |omega|^2-1
PASS leading amplitude (ik)^|alpha| omega^alpha for 35 multiindices
PASS recurrence has only r^(-1-m), 0<=m<=|alpha|, through order four
Exact integer polynomial arithmetic; L denotes ik, no numerical samples.
All-order validity and uniform decay are proved in the manuscript.
These checks do not verify Ax, slice synchronization, or the complete theorem.

```


# Fresh complete verification boundary

Independently examine the complete proof and every dependency, with no previous verifier verdict as a premise. New carrying steps are the all-order Green derivative recurrence, deletion of identically zero center contributions, amplitudes vanishing on the surface, the one-center modulus constraint, explicit Laurent membership on arbitrary non-Nash slices, uniqueness of the real center for an incident-phase paraboloid, and continuation of that single amplitude on the entire unbounded paraboloid using its own-center-only singularity condition. Also recheck the exact Ax SF hypotheses, the nonvanishing degree-N phase polynomial, the two countable/uncountable synchronization arguments, cusp nontriviality, minimum-order Nash regularization and full algebraic-exponential independence. The exact integer checks cover only their displayed algebra, not the analytic theorem. No source approximation limit or original full obstacle uniqueness conclusion is asserted.


Use AGENTS.md to verify the above proof for the statement.