# A single axial complex-source beam has no exterior zero surface

Contract A_INDEPENDENT_RELAY_V1_20260908. A-only bounded
author candidate, 2026-09-09. No native verification is
claimed.

## 1. Exact statement and physical scope

Fix the original \(k>0\), unit vector \(d\), a real
\(a\ne0\), and a complex coefficient \(c\).
Write \(z=d\cdot x\), \(\rho=|x-zd|\), and define the
closed real disk
\[
             \mathcal D_a=\{x:z=0,\ 0\le\rho\le |a|\}.
 \tag{1.1}
\]
On \(\Omega_a=\mathbb R^3\setminus\mathcal D_a\),
choose the branch
\[
 r_c(x)=\sqrt{\rho^2+(z-ia)^2}
 \quad\hbox{with }\Re r_c>0,
 \tag{1.2}
\]
and put
\[
                  U(x)=e^{ikz}+c\,e^{ikr_c(x)}/r_c(x).
 \tag{1.3}
\]

**Theorem.** The exact field (1.3) has no nonempty
embedded \(C^1\) two-dimensional zero patch in
\(\Omega_a\).

The branch is globally analytic on this disk complement,
is the outgoing branch at infinity, and its scattered
term solves Helmholtz there. Thus the intended attempt
to hide the entire disk inside a bounded smooth obstacle
does produce a globally defined outgoing exterior field.
The theorem rules out a whole-boundary zero condition
for any nonempty smooth obstacle whose boundary is
disjoint from the disk, including every obstacle
containing the disk in its interior.

No ellipsoidal, convexity, or prior symmetry assumption
is made about the zero surface. The conclusion concerns
one exact axial complex-source term. It gives no
conclusion for several complex centers or their sums,
and does not resolve the original inverse-obstacle goal.
No obstacle or pair of equal-data obstacles is constructed.

## 2. The branch disk, Helmholtz equation, and radiation

Let
\[
                  Q=\rho^2+z^2-a^2-2iaz.
 \tag{2.1}
\]
For real \(x\), \(Q\) belongs to the nonpositive real
axis exactly on \(\mathcal D_a\). Indeed \(a\ne0\)
makes its imaginary part vanish exactly when \(z=0\);
its real part there is \(\rho^2-a^2\).
The principal square root on
\(\mathbb C\setminus(-\infty,0]\) therefore defines
(1.2) on \(\Omega_a\), with positive real part and
no zeros. It is real analytic there.
The edge circle \(\rho=|a|,z=0\) is the square-root
branch locus, and the entire closed disk is the
chosen cut.

The domain \(\Omega_a\) is connected. At nonzero
height one can move radially out to \(\rho>|a|\)
without encountering the disk, and the outside of
that cylinder connects the two height signs.
Points at height zero already lie outside the disk.

Use the complex bilinear squared norm, not a
Hermitian norm, in the identity
\[
               r_c^2=(x-ia d)\cdot(x-ia d).
 \tag{2.2}
\]
Differentiation on \(\Omega_a\) gives
\[
       \nabla r_c=(x-ia d)/r_c,\qquad
       \sum_{\ell=1}^3(\partial_\ell r_c)^2=1,\qquad
       \Delta r_c=2/r_c.
 \tag{2.3}
\]
Thus \(\Delta f(r_c)=f''(r_c)+2f'(r_c)/r_c\).
For \(f(r)=e^{ikr}/r\) this is \(-k^2f(r)\),
so the scattered term in (1.3) solves
\((\Delta+k^2)u^s=0\) throughout \(\Omega_a\).

At infinity write \(R=|x|\) and
\(\mu=\widehat x\cdot d\). Uniformly for \(-1\le\mu\le1\),
the chosen square root has the expansion
\[
 r_c=R-ia\mu-\frac{a^2(1-\mu^2)}{2R}
                                      +O(R^{-2}).
 \tag{2.4}
\]
Consequently
\[
 c\,e^{ikr_c}/r_c
      =\frac{e^{ikR}}{R}\,c e^{ka\mu}
                                      +O(R^{-2}).
 \tag{2.5}
\]
The convergent square-root expansion at large \(R\)
can be differentiated radially with uniform remainders.
It yields
\((\partial_R-ik)u^s=O(R^{-2})\), the outgoing
Sommerfeld condition. With the normalization in
(1.3), the far-field amplitude is \(c e^{ka\mu}\).
These facts hold for either sign of \(a\).

## 3. Global off-axis oblate coordinates and sign conventions

Write
\[
                        r_c=\xi-i\eta,\qquad \xi>0.
 \tag{3.1}
\]
Comparison of imaginary and real parts of
\((\xi-i\eta)^2=Q\) gives
\[
                   z=\xi\eta/a,\qquad
                   \rho^2=(\xi^2+a^2)(1-\eta^2/a^2).
 \tag{3.2}
\]
The sign in \(z=\xi\eta/a\) follows from
\(-2\xi\eta=-2az\), and is unchanged when
\(a<0\).

For \(\rho>0\), these coordinates satisfy
\[
                          \xi>0,\qquad -|a|<\eta<|a|.
 \tag{3.3}
\]
Conversely any pair in (3.3) gives \(\rho>0\)
and a real \(z\) by (3.2), outside the cut:
if \(\eta=0\), then \(z=0,\rho^2=\xi^2+a^2>a^2\);
otherwise \(z\ne0\).
Its root is \(\xi-i\eta\), because its real part
is positive. This proves bijectivity on the
off-axis meridian domain.

The Jacobian is
\[
     \det\frac{\partial(\rho,z)}{\partial(\xi,\eta)}
             =\frac{\xi^2+\eta^2}{a\rho}\ne0.
 \tag{3.4}
\]
For example
\(\rho_\xi=\xi(1-\eta^2/a^2)/\rho\) and
\(\rho_\eta=-\eta(\xi^2+a^2)/(a^2\rho)\);
combining them with \(z_\xi=\eta/a\),
\(z_\eta=\xi/a\) gives (3.4).
Together with a local azimuthal coordinate,
these are smooth coordinates near every off-axis
point of \(\Omega_a\).

## 4. The exact modulus equation determines the possible surface

If \(c=0\), (1.3) never vanishes. Assume \(C=|c|>0\).
Divide a possible zero of (1.3) by its incident
plane. The source-to-plane ratio is
\[
      v=\frac{c\,e^{k\eta}
                    e^{ik\xi(1-\eta/a)}}{\xi-i\eta},
                         \qquad v=-1.
 \tag{4.1}
\]
Its exact modulus condition is
\[
                  \xi^2+\eta^2=C^2e^{2k\eta}.
 \tag{4.2}
\]
The derivative of its left-minus-right side
with respect to \(\xi\) is \(2\xi>0\).
Near every point satisfying (4.2), it therefore
defines a regular analytic surface
\[
             \xi=f(\eta)=\sqrt{C^2e^{2k\eta}-\eta^2},
                    \qquad f(\eta)>0,
 \tag{4.3}
\]
with azimuth as the second free coordinate.

Suppose a \(C^1\) two-dimensional zero patch
exists. It has an off-axis point since the
axis has dimension one. Near such a point
it lies in the regular two-dimensional
modulus surface (4.3). Its inclusion is
locally open by the \(C^1\) inverse function
theorem between manifolds of equal dimension.
Thus it contains a region with \(\eta\)
running through a nonempty open interval.
In particular it cannot be restricted to
a single \(\eta\): (4.2) would then fix
\(\xi\) too, leaving at most an azimuthal
circle.

This step derives the possible local surface
from the exact modulus equation. It does
not suppose that \(\xi\) is constant or
that the surface is an ellipsoid.

## 5. The phase derivative gives an impossible analytic identity

On an interval from Section 4, let
\[
                   R_0^2=\xi^2+\eta^2=C^2e^{2k\eta}.
 \tag{5.1}
\]
Differentiating (4.2) gives
\[
                         \xi'=(kR_0^2-\eta)/\xi,
 \tag{5.2}
\]
where a prime denotes \(d/d\eta\).
Since \(\xi>0\), the argument of
\((\xi-i\eta)^{-1}\) is
\(\arctan(\eta/\xi)\). Choose any fixed
real argument for the nonzero \(c\).
The phase of (4.1) is
\[
 \Theta(\eta)=\arg c+
                   k\xi(1-\eta/a)+\arctan(\eta/\xi).
 \tag{5.3}
\]
For \(v=-1\), this continuous phase must
lie in \(\pi+2\pi\mathbb Z\), so it is
constant on the connected interval.
In particular \(\Theta'=0\).

Differentiate (5.3) exactly:
\[
 \Theta'
   =k[(1-\eta/a)\xi'-\xi/a]
                    +\frac{\xi-\eta\xi'}{\xi^2+\eta^2}.
 \tag{5.4}
\]
Using (5.1)--(5.2), the last fraction is
\((1-k\eta)/\xi\). Multiplying by the
nonzero \(a\xi\) gives
\[
 a\xi\Theta'
      =k(a-\eta)(kR_0^2-\eta)
                      -k(R_0^2-\eta^2)+a(1-k\eta)
 \tag{5.5}
\]
\[
      =[k^2(a-\eta)-k]\,C^2e^{2k\eta}
                           +a-2ka\eta+2k\eta^2.
 \tag{5.6}
\]
Thus a zero patch would force the explicitly
defined entire real analytic function
\[
 E(\eta)=[k^2(a-\eta)-k]\,C^2e^{2k\eta}
                           +a-2ka\eta+2k\eta^2
 \tag{5.7}
\]
to vanish on an interval.

There is a local finite-order contradiction,
without extending the physical coordinate
range. Direct differentiation gives
\[
 E'''=4C^2k^4 e^{2k\eta}(2ka-2k\eta-5),
 \tag{5.8}
\]
and hence
\[
                      E''''-2kE'''
                           =-8C^2k^5e^{2k\eta}\ne0
                       \quad\hbox{for every real }\eta.
 \tag{5.9}
\]
An identically zero function on an interval
has zero derivatives there, contradicting
(5.9). This proves the theorem.

Equivalently, the real analytic identity
theorem would extend \(E=0\) to all real
\(\eta\), while as \(\eta\to-\infty\)
its exponential term tends to zero and
its quadratic term dominates. Equation
(5.9) gives the obstruction directly
within the original interval.

## 6. Audit of the attempted construction and limits

The sign convention \(r_c=\xi-i\eta\)
and \(z=\xi\eta/a\) is essential and has
been retained in both the modulus and phase.
The proof works for both signs of the
nonzero real displacement \(a\), and
for every nonzero complex strength \(c\);
its phase appears only as a constant.

A scan of \(\xi=\mathrm{constant}\)
ellipsoids would only rule out that
subfamily. The decisive calculation
here allows the full variable graph
\(\xi=f(\eta)\) dictated by the modulus.
It then checks the independent phase
condition exactly. Neither a sampled
boundary nor a generic complex-codimension
argument is used.

The disk may indeed be hidden strictly
inside a bounded smooth obstacle; the
branch, Helmholtz equation, and radiation
condition would then hold on that entire
physical exterior. The whole-boundary
Dirichlet requirement nevertheless fails,
because that smooth boundary would
contain a prohibited zero patch.

This excludes the single axial complex
source model, not all compact hidden-cut
representations or multiple complex-source
beams. There is no zero-boundary obstacle
constructed here and therefore no
same-data pair. The original physical
inverse-obstacle goal remains unresolved.

No native verification, B action,
installation, paid API, reset redemption,
recursive delegation, or publication
was performed by this agent.

The companion check_complex_source_identities.py verifies
(3.2), (3.4), (5.6), (5.8), and (5.9) with exact integer
sparse-polynomial arithmetic. Its unedited stdout is
COMPLEX_SOURCE_IDENTITY_OUTPUT.txt. This consistency check
does not replace the branch or surface arguments above.
The standalone diagnostic has status NOT_RUN for native
verification; no separate native request was created.
