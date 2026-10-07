# Exact limits of the analytic-boundary bridge

This is a scoped hostile audit of the new closed-zero-surface
catalog theorem. The two tests below identify different missing
hypotheses. Neither is a physical sound-soft equal-data
counterexample. The complete physical theorem is in
CLOSED_ZERO_SURFACE_CATALOG.md.

## 1. What the analytic theorem supplies, and what it does not

For a fixed physical reference field \(U_D\), a complete compact
smooth zero surface lying in \(G_D\) is contained in an ambient
two-dimensional real analytic zero set. Malgrange regularity
therefore handles every point, including all critical points.
The independent nodal-energy argument bounds the number of
such surfaces by \(2^J-1\).

At a hidden boundary component of a competitor, one of two
different defects can occur:

- the component lies inside \(D\), where \(U_D\) is not given;
- it lies in \(G_D\), but its exterior collar is a bounded
  common-exterior component, on which the two total fields
  are not known equal.

In the latter case \(U_D\) is analytic, but need not have
zero trace there on the basis of the established identities.
Analyticity without that zero identity does not place the
component in the catalog.

At an exposed crossing the complementary issue occurs:
the matching field is given in a wedge and smoothly up to
the edge, but an analytic function on a full neighborhood
of the edge is not supplied. The local construction in
Section 3 disproves the corresponding smooth-to-analytic
extension shortcut even with finite nonzero matching jets.

## 2. One fixed exposed envelope and arbitrarily many analytic hidden components

The following exact geometric family shows why boundary
analyticity, finite exposed-envelope geometry, and even
a uniform pocket separation do not alone control hidden
component counts. It makes no far-field or Dirichlet claim.

Fix \(R>0\) and a real unit vector \(d\). For \(x\ne0\)
write \(r=|x|\), \(t=(x\cdot d)/r\), and set
\[
 a=R/10,\qquad b=11R^2/50,\qquad
 f_\pm(x)=(r-R)^2-a^2\mp bt,\qquad
 D_\pm=\{x\ne0:f_\pm(x)<0\}.
 \tag{2.1}
\]
The inequalities imply
\[
 R-\sqrt{a^2+b}<r<R+\sqrt{a^2+b},\qquad
                   a^2+b=23R^2/100<R^2/4.
 \tag{2.2}
\]
Thus both obstacles are bounded and lie outside
\(\overline{B_{R/2}}\). Their boundaries are regular analytic
levels: their gradients are
\[
 \nabla f_\pm=
        2(r-R)e_r\mp(b/r)(d-te_r).
 \tag{2.3}
\]
The radial and transverse terms are perpendicular.
Vanishing of both would require \(r=R\), \(t=\pm1\),
where \(f_\pm\ne0\), since \(b\ne a^2\).
Consequently these are one-sided real analytic boundaries.

For \(D_+\), the allowed angular directions form the
connected cap \(t>-a^2/b=-1/22\), and each allowed radial
interval contains \(r=R\). Radial motion to that sphere
and motion within the cap show connectedness of \(D_+\).
Reflection gives the same conclusion for \(D_-\).

Their exteriors are connected as well. If \(r\ge R\),
radial outward motion does not decrease \(f_\pm\).
If \(r\le R\), radial inward motion does not decrease it
and reaches the inner ball. That inner ball connects
to infinity along the negative \(d\)-axis for \(G_{D_+}\),
because there \(f_+=(r-R)^2-a^2+b>0\), and along the
positive axis for \(G_{D_-}\).

Their common exterior consists of exactly
\[
 \begin{split}
 P&=\{0\}\cup
      \{r>0:r<R-\sqrt{a^2+b|t|}\},\\
 E&=\{r>R+\sqrt{a^2+b|t|}\}.
 \end{split}
 \tag{2.4}
\]
This follows by combining \(f_+>0\) and \(f_->0\).
The set \(P\) is star shaped, \(E\) connects radially
to a large sphere, and \(\overline{B_{R/2}}\subset P\).
Their closures satisfy
\[
                         \operatorname{dist}(\overline P,\overline E)=2a.
 \tag{2.5}
\]
The lower bound follows from
\(|x|\le R-a\) on \(\overline P\) and
\(|y|\ge R+a\) on \(\overline E\); equality holds
along an equatorial ray.

Choose a unit vector \(e\perp d\). For each \(n\ge1\),
put
\[
 c_{n,j}=\frac{jR}{4(n+1)}e,\quad
 s_n=\frac{R}{40(n+1)},\quad
 B_{n,j}=B_{s_n}(c_{n,j})\quad(1\le j\le n),
 \tag{2.6}
\]
and
\[
                         H_n=D_-\cup\bigcup_{j=1}^nB_{n,j}.
 \tag{2.7}
\]
These closed balls are disjoint: their center separation
is at least \(R/[4(n+1)]>2s_n\). Each is compactly
contained in \(B_{R/4}\), since the gap between the
last center and \(R/4\) is \(R/[4(n+1)]>s_n\).
They are therefore disjoint from \(D_-\) and lie
strictly in \(P\subset G_{D_+}\cap G_{D_-}\).

Removing a closed ball compactly contained in a
connected open three-dimensional set leaves a connected
set whenever a full connected outer spherical collar
lies in that set. For completeness, connect any
remaining point to a fixed point in the ball by a
path in the original open set. The part before its
first encounter with the sphere reaches that outer
collar. All remaining points thus connect to one
connected collar. This is the same first-contact
argument as in the physical promotion theorem.
It can be applied successively here because the
balls have disjoint closed collars.

Consequently \(G_{H_n}\) is connected and
\[
          G_{D_+}\cap G_{H_n}
            =E\ \cup\left(P\setminus
                            \bigcup_{j=1}^n\overline{B_{n,j}}\right)
 \tag{2.8}
\]
has exactly these two connected components.
The unbounded one is the very same \(E\) for every
\(n\). The second is bounded and remains separated
from \(E\) by at least \(2a\), uniformly in \(n\).
Each new sphere is an entire boundary component
of \(H_n\), lies in \(G_{D_+}\), and has its whole
exterior collar in the bounded component of (2.8).
It is therefore a genuinely hidden component
relative to this fixed reference obstacle.

All boundaries of \(H_n\) are real analytic,
while their component counts tend to infinity.
The tubular radius of a new sphere is at most
\(s_n\to0\). The exposed crossings remain the
original outer equatorial circle \(r=R+a,t=0\);
its two normals are orthogonal because
\(b/(R+a)=2a\). Adding the hidden balls does
not change any point of the exposed envelope.

Thus the following implication is false as a
geometric assertion:

    analytic bounded obstacles with connected exteriors
    + one fixed exposed envelope
    + a fixed positive pocket separation
        => a uniform number of hidden boundary components
           or a uniform tubular radius for them.

No same-data physical total fields have been supplied
for this family. Its role is to identify the additional
zero-trace condition that the new physical catalog uses
and that geometry alone cannot provide. This construction
extends the previously checked cap-shell geometry only
by explicitly disjoint hidden balls; it changes none
of that earlier frozen material.

## 3. A crossing edge can carry nonanalytic zero sheets despite matching jets

This is the relevant exact local test from continuation004,
rederived here to identify the failed Malgrange hypothesis.
It is not offered as a new global physical construction.

In the complex plane \(\zeta=x+iy\), take the sector
\[
 0<|\zeta|<r_0,\qquad -5\pi/8<\arg\zeta<9\pi/8,
 \tag{3.1}
\]
with the indicated square-root branch, and set
\[
 a_0=e^{i\pi/8},\qquad
 F(\zeta)=\zeta^2+\exp(-a_0/\sqrt\zeta),\qquad
 w(x,y)=\Im F(\zeta)=2xy+q(x,y).
 \tag{3.2}
\]
For \(\zeta=r e^{i\theta}\), the argument of
\(a_0/\sqrt\zeta\) lies in
\((-7\pi/16,7\pi/16)\). With \(c=\cos(7\pi/16)>0\),
\[
                    |\exp(-a_0/\sqrt\zeta)|\le e^{-c/\sqrt r}.
 \tag{3.3}
\]
Every differentiated expression is this exponential
times a finite sum of powers of \(\zeta^{-1/2}\).
Thus every Cartesian or polar derivative is bounded
by \(C r^{-m}e^{-c/\sqrt r}\) for some finite \(C,m\)
and is flat at zero, uniformly in the sector.
The function \(w\) is harmonic away from the vertex.

The equation \(r^{-2}w=0\) is
\[
                \sin(2\theta)+r^{-2}q(r,\theta)=0.
 \tag{3.4}
\]
Its perturbation extends smoothly and flatly to
\(r=0\). At the four angles
\(-\pi/2,0,\pi/2,\pi\) the unperturbed angular
derivative is \(2\cos(2\theta)=\pm2\).
The smooth implicit function theorem therefore
gives four unique zero branches
\(\theta=\theta_j+\delta_j(r)\), where each
\(\delta_j\) is smooth and flat at zero.
Outside disjoint small neighborhoods of these
four angles, \(|\sin2\theta|\) has a positive
minimum, so for small \(r\) there are no
additional branches.

Pairing the two horizontal rays and the two
vertical rays yields smooth embedded graphs
\[
                           y=h(x),\qquad x=g(y),
 \tag{3.5}
\]
both flat at zero. Their tangent directions
are perpendicular. Shrink the neighborhood
so that \(|h(x)|\le |x|/10\) and
\(|g(y)|\le |y|/10\); the two curves then
intersect only at zero.

They are not analytic at zero. Put
\(c_0=\cos(\pi/8)\), \(s_0=\sin(\pi/8)\).
On the two positive coordinate rays,
\[
 w(r,0)=-e^{-c_0/\sqrt r}\sin(s_0/\sqrt r),\qquad
 w(0,r)=+e^{-c_0/\sqrt r}\sin(s_0/\sqrt r).
 \tag{3.6}
\]
These are nonzero when
\(r=[s_0/(\pi/2+2\pi n)]^2\), for arbitrarily
large \(n\). Hence neither flat graph is
identically its tangent line near zero,
which excludes real analyticity there.
Away from zero their defining field is
analytic with nonzero transverse derivative,
so the graphs are analytic there.

Let \(\Omega_1=\{x>g(y)\}\cap B_\delta\)
and \(\Omega_2=\{y>h(x)\}\cap B_\delta\).
The graph bounds place their punctured union,
and both sheet boundaries, in the smaller
angular interval
\[
       -\pi/2-\arctan(1/10)<\arg\zeta
                                      <\pi+\arctan(1/10),
 \tag{3.7}
\]
whose closure is strictly inside (3.1).
There is no hidden crossing of the branch cut.
An angular cutoff equal to one on (3.7)
and supported in (3.1) extends \(q\) by
zero to a smooth flat function on a full
disk, using (3.3) and its derivative bounds.
This cutoff is used only to establish
smoothness and Taylor jets, not to assert
a harmonic extension.

Take the third coordinate along the original
direction \(d\), and on the two local product
domains put
\[
                           U_j(x,y,z)=e^{ikz}w(x,y).
 \tag{3.8}
\]
Both satisfy \((\Delta+k^2)U_j=0\), agree
on the common side, and vanish on their
entire respective local sheet boundaries.
They are smooth up to the crossing axis.
Their first nonzero homogeneous jet at
\((0,0,z_0)\) is \(2e^{ikz_0}xy\); their
full jets agree with \(2xy e^{ikz}\).
The zero sheets meet at the constant
angle \(\pi/2\), and their only failures
of analyticity are on that axis.

An analytic Helmholtz extension through
the axis would have this same full Taylor
series and hence would equal \(2xy e^{ikz}\)
nearby. This contradicts (3.6) for an
extension of either full one-sided field.
Even extension of only the common wedge
is impossible: on the ray \(\theta=\pi/8\)
inside that wedge, the perturbation has
argument coefficient \(\pi/16\) in its
exponent and is nonzero at infinitely
many radii tending to zero. Its jets
are still all zero.

The exact false step is therefore

    matching smooth one-sided Helmholtz fields
    and smooth zero sheets at a rational crossing
        => an ambient analytic zero variety through the edge.

The smooth extension built by cutoff fails
the PDE where the angular cutoff varies.
Thus it cannot be substituted into a
Malgrange argument as an analytic defining
function. Even convergence of the common
formal Taylor series does not repair this.

The domains in this test are local; artificial
localization boundaries have no asserted
Dirichlet values. No bounded-obstacle
completion or outgoing scattered field is
provided. The example therefore identifies
a local obstruction without refuting the
global physical implication still sought.

## 4. Executable conclusion for the original investigation

The finite analytic catalog theorem is valid
for the exact original field and yields a
uniform collar for its complete closed zeros.
It promotes each of them to a genuine same-data
enlargement and counts them using nonempty
real nodal selections.

To use this catalog for arbitrary competitors,
one must still establish membership: an entire
boundary component must lie in \(G_D\) and
carry the zero trace of \(U_D\). Neither
full boundary analyticity nor finite exposed
geometry supplies that membership. Section 2
shows the independent hidden-component
geometric freedom; Section 3 shows the
independent local extension defect at crossings.

The same full global sound-soft data may
still rule out those mechanisms. No such
new global compatibility argument is
proved by this audit, and no original
physical counterexample is constructed.
