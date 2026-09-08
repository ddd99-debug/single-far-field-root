# Any finite collection of axial real monopoles has no zero surface

Contract A_INDEPENDENT_RELAY_V1_20260908. Bounded A-only author
candidate, 2026-09-09. This is a complete mathematical candidate,
not a native-verification verdict.

## 1. Statement

Fix the original \(k>0\) and unit vector \(d\). Let \(N\ge1\)
be finite, let \(a_1,\ldots,a_N\) be pairwise distinct real
centers lying on one line parallel to \(d\), and let
\(c_1,\ldots,c_N\) be nonzero complex numbers. Define exactly
\[
 U(x)=e^{ikd\cdot x}
          +\sum_{j=1}^N c_j
                      \frac{e^{ik|x-a_j|}}{|x-a_j|}.
 \tag{1.1}
\]

**Theorem.** Away from the centers, \(U\) has no embedded
\(C^1\) two-dimensional zero patch.

Consequently (1.1) cannot vanish on an entire nonempty compact
smooth obstacle boundary disjoint from its sources. The incident
coefficient is exactly one, with the given \(k,d\).

The proof does not require a finite algebraic phase fiber,
an invertible phase Jacobian, rank equations, or any higher
tangential prolongation. The zero equation and its formal
conjugate already supply the transcendence-degree deficit
needed by Ax's formal theorem.

This is a result only for the specified finite axial monopole
family. It does not treat other center geometries, general
multipoles, infinite physical source expansions, or the original
inverse-obstacle uniqueness goal.

## 2. External theorem used, with its exact scope

We use Ax's proved formal statement:
if \(f_1,\ldots,f_m\in t\mathbb C[[t]]\) are linearly
independent over \(\mathbb Q\), then
\[
 \operatorname{trdeg}_{\mathbb C}
      \mathbb C(f_1,\ldots,f_m,e^{f_1},\ldots,e^{f_m})
                         \ge m+1.
 \tag{2.1}
\]

The exact formulation is statement (SF), printed p. 483, of
James Ax's original *Transcendence and differential algebraic
geometry*, ICM Nice 1970, volume 1, pp. 483--485. The original
scanned statement was read and visually checked in the immediately
preceding task. Its inequality is \(\ge m+1\). The page
identifies this formal statement as a consequence of Ax's
following theorem.
[Ax's original IMU-hosted volume](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf).

The article occupies zero-based PDF pages 520--522. Its scans,
OCR, and rendering remain in the existing private runtime
archive at relay/.runtime/literature/continuation005/
ax_nondegenerate/. Their exact paths and hashes are in
continuation_005/three_center_attack/ax_nondegenerate/
PRIVATE_SOURCE_MANIFEST.json. No full source text or scan is
copied here.

The Annals paper's publisher metadata was read, but its full
article was not accessed; the source actually used here is
the Ax-authored ICM statement. No unproved numerical Schanuel
conjecture or several-variable Ax formulation is used.

## 3. From a smooth zero surface to an analytic meridian zero arc

Write the center line as
\[
 a_j=a_\perp+A_jd,\qquad a_\perp\perp d,\qquad
 A_i\ne A_j\quad(i\ne j).
 \tag{3.1}
\]
On the connected meridian half-plane \(M=\{\rho>0\}\), put
\[
 \rho=|(I-dd^T)(x-a_\perp)|,\qquad z=d\cdot x,\qquad
 r_j=\sqrt{\rho^2+(z-A_j)^2}.
 \tag{3.2}
\]
The function \(U\) is real analytic in \((\rho,z)\) and
independent of azimuth.

Suppose a \(C^1\) zero surface exists. It has an off-axis
point, and the cylindrical projection has a one-dimensional
kernel there. Its two-dimensional tangent plane therefore
contains a direction whose projection is nonzero. A \(C^1\)
coordinate curve in that direction projects, after restriction,
to a regular embedded meridian arc \(\Gamma\) with \(U=0\).

This \(C^1\) arc contains an analytic zero subarc, including
when all first derivatives of \(U\) vanish on it. To see this,
let \(f=\Re U\). It is a nonzero analytic function on \(M\):
at \(z=0\) and \(\rho\to+\infty\), \(f\to1\), since the
finite outgoing sum is \(O(\rho^{-1})\).
Its vanishing order at every point is finite. Let \(m\ge1\)
be the minimum of its vanishing orders over \(\Gamma\),
and choose a point attaining the minimum. All partial
derivatives of order below \(m\) vanish on the whole arc.
At the chosen point some order-\(m\) derivative is nonzero.
An order-\((m-1)\) derivative \(g\) can consequently be
chosen so that
\[
                      g|_\Gamma=0,\qquad \nabla g\ne0
                      \quad\hbox{at the chosen point}.
 \tag{3.3}
\]
The analytic implicit function theorem makes \(g=0\) a
regular analytic curve nearby. The \(C^1\) embedded arc
contained in it is locally open in it by the one-dimensional
inverse function theorem. We obtain a nonconstant regular
real analytic meridian zero arc
\[
                         t\longmapsto(\rho(t),z(t)).
 \tag{3.4}
\]
Choose a base parameter \(t=0\) and complexify this arc
locally. All \(r_j\) remain nonzero holomorphic germs,
using their positive real branches along the real arc.

## 4. Two phase equations give the required field bound

Assume first \(N\ge2\). In the field \(\mathcal M\) of
meromorphic germs in the complex parameter from (3.4), put
\[
 K=\mathbb C(\rho(t),z(t)),\qquad
 K'=K(r_1(t),\ldots,r_N(t)).
 \tag{4.1}
\]
The extension \(K'/K\) is algebraic, by
\(r_j^2=\rho^2+(z-A_j)^2\), and
\[
                  \operatorname{trdeg}_{\mathbb C}K'\le2.
 \tag{4.2}
\]
An arbitrary analytic curve need not be algebraic; no
transcendence-degree-one assumption is made.

Define the actual holomorphic phase ratios and fixed-modulus
functions
\[
 v_j=\frac{c_j}{r_j}e^{ik(r_j-z)},\qquad
 b_j=\frac{|c_j|^2}{r_j^2}\in K',\qquad
 w_j=\frac{b_j}{v_j}.
 \tag{4.3}
\]
All \(v_j,b_j,w_j\) are nonzero germs. At real points of
the arc \(w_j=\overline{v_j}\).
Since the coefficient-one total field vanishes there,
\[
                         \sum_{j=1}^N v_j=-1,\qquad
                         \sum_{j=1}^N w_j=-1.
 \tag{4.4}
\]
Both identities extend holomorphically to the complexified
parameter. Here \(w_j=b_j/v_j\) is a holomorphic formal
conjugate; there is no conjugation of the complex parameter.

Let \(n=N-1\), use independent indeterminates
\(X_1,\ldots,X_n\), and set
\[
 S=\sum_{j=1}^nX_j,\qquad X_N=-1-S.
 \tag{4.5}
\]
Multiplying the second identity of (4.4) by
\(\prod_{j=1}^N v_j\), after using the first identity,
shows that the actual \((v_1,\ldots,v_n)\) satisfies
the polynomial equation
\[
 P_N(X)=(-1-S)\prod_{j=1}^n X_j
      +\sum_{j=1}^n b_j(-1-S)
                       \prod_{\substack{\ell\le n\\\ell\ne j}}X_\ell
      +b_N\prod_{j=1}^nX_j=0.
 \tag{4.6}
\]
This polynomial is nonzero over \(K'\), regardless of any
algebraic specialization of the meridian curve. Its
homogeneous degree-\(N\) part is
\[
                         -S\prod_{j=1}^nX_j.
 \tag{4.7}
\]
All terms containing \(b_j\) have degree at most \(N-1\).
In particular the coefficient of
\(X_1^2X_2\cdots X_n\) is exactly \(-1\) (for \(n=1\),
the monomial is \(X_1^2\)). It cannot disappear after
specializing any of the base functions.

Therefore \(n=N-1\) actual elements satisfy a nonzero
polynomial over \(K'\), and
\[
 \operatorname{trdeg}_{K'}K'(v_1,\ldots,v_N)
 =\operatorname{trdeg}_{K'}K'(v_1,\ldots,v_n)
                                                    \le N-2.
 \tag{4.8}
\]
The equality uses \(v_N=-1-\sum_{j\le n}v_j\).
Combining (4.2) and (4.8),
\[
 \operatorname{trdeg}_{\mathbb C}K'(v_1,\ldots,v_N)\le N.
 \tag{4.9}
\]

This bound does not assert that the phase fiber is finite.
It explicitly permits \(N-2\) algebraically independent
phase parameters over the meridian field. That positive
dimension is still small enough for Ax.

## 5. The four-center test is already decisive

For \(N=4\), write \(X,Y,Z\) for the first three phase
variables. The exact polynomial (4.6) is
\[
 \begin{split}
 P_4={}&-(1+X+Y+Z)
           (XYZ+b_1YZ+b_2XZ+b_3XY)+b_4XYZ.
 \end{split}
 \tag{5.1}
\]
Its quartic part is \(-(X+Y+Z)XYZ\), and its
\(X^2YZ\) coefficient is \(-1\).
Thus the actual three free phase ratios have relative
transcendence degree at most two. The full field in
(4.9) has transcendence degree at most four.
Four rationally independent nonconstant phase germs would
have transcendence degree at least five by (2.1).
They must therefore have a rational relation modulo constants.

No rank equation or differentiated phase-transport condition
enters this test. A dimension-one fiber after additionally
imposing a rank equation is not an obstruction to the Ax
argument; finite fibers were a stronger target than necessary.

## 6. Ax gives a rational distance-phase relation for every finite N

For general \(N\ge2\) let
\[
                            h_j=ik(r_j-z).
 \tag{6.1}
\]
Each \(h_j\in K'\), and
\[
                            e^{h_j}=r_jv_j/c_j
                                    \in K'(v_1,\ldots,v_N).
 \tag{6.2}
\]
Consequently
\[
 \operatorname{trdeg}_{\mathbb C}
     \mathbb C(h_1,\ldots,h_N,e^{h_1},\ldots,e^{h_N})\le N.
 \tag{6.3}
\]
Subtract \(h_j(0)\) and apply (2.1). If the resulting
\(N\) elements of \(t\mathbb C[[t]]\) were rationally
independent, the left side would be at least \(N+1\),
contradicting (6.3).
Hence for fixed \(q\in\mathbb Q^N\setminus\{0\}\) and a
real constant \(B\),
\[
                             \sum_{j=1}^N q_j(r_j-z)=B
 \tag{6.4}
\]
on the real arc. Its coefficients need not be computed;
their existence is exactly the consequence of the proved
formal theorem just used.

## 7. Every such relation is a nontrivial spatial algebraic constraint

Let \(Q=\sum_jq_j\) and define
\[
 A(\rho,z)=
 \prod_{\epsilon\in\{-1,1\}^N}
  \left(\sum_{j=1}^N\epsilon_jq_j
            \sqrt{\rho^2+(z-A_j)^2}-Qz-B\right).
 \tag{7.1}
\]
As a polynomial in formal root variables and \(z\), the
product is invariant under the sign change of each root.
It contains only even root powers. Substitution of
their squares makes it a real polynomial in \((\rho,z)\)
of total degree at most \(2^N\). Its all-positive factor
vanishes on the actual arc.

We prove that no factor is identically zero on \(M\).
Suppose to the contrary that for some signs, with
\(\widetilde q_j=\epsilon_jq_j\),
\[
                         \sum_j\widetilde q_jr_j-Qz-B
                              \equiv0.
 \tag{7.2}
\]
For fixed \(z\) and sufficiently large \(\rho\) there is
the convergent expansion
\[
 r_j=\rho\sum_{m=0}^\infty
         {1/2\choose m}\frac{(z-A_j)^{2m}}{\rho^{2m}}.
 \tag{7.3}
\]
The leading and constant coefficients in (7.2) imply
\(\sum_j\widetilde q_j=0\) and \(Qz+B=0\) for every real
\(z\). Thus \(Q=B=0\).
Every binomial coefficient \({1/2\choose m}\) with \(m\ge1\)
is nonzero. Uniqueness of the convergent series gives
\[
                      \sum_j\widetilde q_j(z-A_j)^{2m}=0
                      \quad\text{for all real }z,\ m\ge1.
 \tag{7.4}
\]
Choose \(m=\lceil(N-1)/2\rceil\). Comparing the polynomial
coefficients in \(z\) in (7.4), and using the zeroth moment
already obtained, yields
\[
                         \sum_j\widetilde q_jA_j^\ell=0,
                              \qquad 0\le\ell\le N-1.
 \tag{7.5}
\]
Indeed \(2m\ge N-1\), and every relevant binomial coefficient
in the expansion of \((z-A_j)^{2m}\) is nonzero.
The first \(N\) moments form a Vandermonde system with
distinct heights \(A_j\). Its determinant is
\(\prod_{i<j}(A_j-A_i)\ne0\), so \(\widetilde q=0\),
contradicting \(q\ne0\).

Thus every factor in (7.1) is a nonzero analytic function
on connected \(M\). Their finite product is not
identically zero, so \(A\) is a nonzero real polynomial.
This explicitly checks the spatial independence step for
arbitrary finite \(N\), rather than importing the three-height
Vandermonde calculation unchanged.

## 8. A Nash zero subarc follows

A nonconstant regular real analytic arc lying in a nonzero
real polynomial zero set contains a Nash subarc.
Here are the needed details. Factor the polynomial over
\(\mathbb R\); since analytic functions of the curve
parameter form an integral domain, some irreducible factor
vanishes identically on the arc. Use that factor without
repeated powers. Its complexification is square-free in
characteristic zero.

The singular set of a square-free complex plane curve
is finite. Each irreducible component has only finitely
many common zeros with a nonzero smaller-degree partial
derivative, and distinct components have finitely many
intersection points. A regular nonconstant real arc
cannot lie in this finite singular set.

At a regular point the polynomial implicit function
theorem represents the curve by a real analytic algebraic
graph. The original regular arc is locally open in it
by the one-dimensional inverse function theorem. Thus
it contains a nonconstant Nash meridian subarc on which
the actual \(U\) vanishes.

Apply this argument to the nonzero polynomial \(A\)
from Section 7.

## 9. No finite axial monopole sum has a Nash meridian zero arc

We supply the algebraic-exponential finishing argument for
arbitrary finite \(N\).

On an algebraic complex curve germ, exponentials of
algebraic meromorphic functions from different classes
modulo additive constants are linearly independent over
algebraic meromorphic coefficients. Place the finitely
many phases and coefficients on a common compact
nonsingular algebraic covering curve. If a relation
exists, take one with the fewest nonzero terms and
divide by its last term:
\[
                             1+\sum_{j<s}b_je^{g_j}=0.
 \tag{9.1}
\]
Differentiation with respect to a nonconstant meromorphic
coordinate gives a relation with fewer terms unless every
coefficient vanishes. Minimality therefore forces
\[
                                db_j/b_j=-dg_j
                                     \quad\text{for every }j.
 \tag{9.2}
\]
A logarithmic derivative of a nonzero meromorphic
function has at most simple poles. A nonconstant
meromorphic function on a compact curve has a pole,
whose differential has order at least two.
Thus (9.2) forces every \(g_j\) constant, contrary to
the distinct phase classes. This proves the assertion.

On the Nash meridian subarc, \(\rho,z,r_j\) are algebraic
analytic functions of a local parameter, so the assertion
applies to
\[
                        e^{ikz}+
                            \sum_{j=1}^N(c_j/r_j)e^{ikr_j}=0.
 \tag{9.3}
\]
The incident-phase class must contain at least one source.
For its nonempty index set \(I\), there are real constants
\(b_j^*\) with
\[
 r_j-z=b_j^*\quad(j\in I),\qquad
                  1+\sum_{j\in I}
                         \frac{c_je^{ikb_j^*}}{z+b_j^*}=0.
 \tag{9.4}
\]
The rational function of an independent variable
\[
                  1+\sum_{j\in I}
                           \frac{c_je^{ikb_j^*}}{\xi+b_j^*}
 \tag{9.5}
\]
is not identically zero, since it tends to one at infinity.
Hence \(z\) is constant on the connected real subarc;
otherwise its range contains an interval and (9.5)
would have infinitely many zeros.
At least one \(r_j=z+b_j^*\) is then constant. Because
\(r_j^2=\rho^2+(z-A_j)^2\) and \(\rho>0\), \(\rho\)
is constant as well. This contradicts the nonconstant
regular meridian subarc.

This completes the proof for \(N\ge2\).

## 10. The single-center case and repeated centers

For \(N=1\), an analytic meridian zero arc would satisfy
\(v_1=-1\). Taking its modulus gives \(r_1=|c_1|\),
a constant. The zero equation then makes \(e^{ikz}\)
constant. By continuity, the real \(z\) is constant
along the connected arc, because the real preimage of
a fixed nonzero exponential value is discrete.
Equation (3.2) then makes \(\rho\) constant, a contradiction.
Together with Section 3 this proves the stated \(N=1\)
case without redoing the earlier general one-center
multipole theorem.

If several source terms share a real center on the same
axis, combine their coefficients and remove zero sums.
This reduces to distinct centers or to the nonvanishing
plane alone. Thus repeated centers create no exception
within the finite axial monopole model.

## 11. What this proves about the proposed prolongation method

For \(N=4\), zero plus formal conjugacy allows a
positive-dimensional phase variety, and adding one
rank equation need not make it finite. The proof does
not establish bounded prolongation to finite fibers.
It shows that this stronger target is unnecessary:
the two exact zero identities give a total
transcendence-degree upper bound \(N\), while rational
independence of the \(N\) prescribed phase germs would
require \(N+1\).

The decisive nonvanishing coefficient \(-1\) in
(4.7) is independent of the base point and all source
parameters. Consequently there is no exceptional
spatial specialization to audit in this field-count
step. No generic Jacobian, differential-algebra closure
assumption, or equivalence between differentiated rank
and phase transport is used.

The earlier three-center resultant proof and its native
request remain unchanged. This new complete candidate
neither cancels that request nor claims its verdict.
No native call, recursive delegation, installation,
purchase, reset redemption, B work, or publication is
performed in this task.

The original physical goal remains open: every use of
finiteness above concerns the exact finite monopole
ansatz, and there is no passage to an infinite
physical expansion or a smooth limiting zero boundary.
