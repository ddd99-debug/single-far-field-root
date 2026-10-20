# R013 R1_001: full reconstruction of the frozen partial theorem

RH_MODE=RETHLAS_ONLY. Fresh nonauthor review; history restricted to the
visible task, the original statement, the frozen candidate, and the four
specified local foundations. Original problem_id:
cb2d/CB2D-R001-20261016. Activation:
CB2D-R013-20261020T074014Z-06ec3192.

Reviewed file: input/review/MAIN002_FROZEN.md, 28659 bytes,
SHA256 7e2308e8c48fc89308a53329821fe3b211259f79150c6ae2acc876d7a9e01f56.
Line references below refer to that frozen file unless another file is named.

**Scoped finding: correct within stated scope.** No additional hypothesis
was needed, and no fatal error or missing load-bearing implication was found
in sections 2–7 or in the separate conditional calculation in section 9.
The first report was saved before this expanded account and has not been
modified. The following is a reconstruction of the frozen argument, including
its integration-by-parts and local topology details. It does not supply a
repair, an alternative theorem, or a new exclusion of an original material.

## 1. Exact objects, assumptions, and elementary analytic interfaces

Fix k>0 and d in S¹ before choosing any material, and set

\[
 p(x)=e^{ikd\cdot x},\qquad L=\Delta+k^2.
\]

The coefficient of p is exactly one. A material D is nonempty, bounded,
connected, and open. Its complete boundary is a compact connected embedded
one-sided smooth one-dimensional manifold, and its exterior
G_D=R²\setminus\overline D is connected. These are the original conditions.
The compact connected boundary manifold is an embedded circle. Jordan
separation then gives one bounded and one unbounded complementary component.
The set D is relatively open and closed in the component it occupies:
an interior relative boundary point would be a boundary point of D outside
the prescribed curve. Connectedness and boundedness therefore make D exactly
the bounded Jordan interior. We do not infer simple connectedness of the
ordinary planar exterior or of a common-fluid intersection.

The actual total field is U_D=p+s_D, with

\[
 LU_D=0\ \text{in }G_D,\qquad U_D|_{\Gamma_D}=0,
\]

and only s_D is outgoing. The original normalization is

\[
 s_D(r\theta)=
 a_k\,\frac{e^{ikr}}{\sqrt r}F_D(\theta)+O(r^{-3/2}),
 \qquad a_k=\frac{e^{i\pi/4}}{\sqrt{8\pi k}}.
\]

The expansion is uniform in direction for these smooth compact obstacles.
The standard smooth Dirichlet regularity used by the candidate is that the
actual field is smooth on its exterior and smooth to every point of its
complete smooth wall. No analytic continuation through the wall is part
of this interface.

Here are the other analytic bases, with their precise usage.

* Interior Helmholtz solutions are real analytic, and solutions equal on a
  nonempty open subset of a connected common domain are equal on that
  domain. For a real solution h, exp(kt)h(x) is harmonic in one additional
  variable; interior harmonic analyticity gives this statement. Complex
  solutions are handled by their real and imaginary parts.
* An outgoing Helmholtz field with zero complete far field vanishes outside
  a large disk. Indeed, its n-th angular Fourier coefficient there solves
  the Bessel equation and is a multiple a_n H_n^(1)(kr), since the incoming
  Hankel coefficient is excluded by radiation. In the above normalization
  its far-field Fourier coefficient is
  -4i exp(-in pi/2)a_n. Zero far field makes every a_n zero. Completeness of
  the angular Fourier system gives zero field there. Interior unique
  continuation then applies on the specified connected exterior domain.
* The exterior homogeneous Dirichlet problem has at most one outgoing
  solution, at every k>0. Green's identity and its imaginary part give
  zero outward flux for zero wall values. The above far-field expansion
  makes that flux ||F||²/(8pi). Hence F=0 and the previous argument applies.
  No assumption on the interior Dirichlet spectrum is required.

Consequently, for two actual members with the same far field, the fields
are equal on E, the unbounded component of G_1 intersect G_2. This is
initially the ONLY common-fluid equality asserted.

All the subsequent geometric and area assertions are proved below. The
two supplied C-foundations are used with their actual local proofs, not
with their historical status labels.

## 2. Self-contained boundary finite order

This reconstructs C/BOUNDARY_ORDER_AND_TRANSFER.md, sections 2–4. It is
the precise foundation used at candidate lines 82–89 and 147–188.

### 2.1 Harmonic weighted identities

Let v be a real harmonic function on the fluid side of a smooth graph

\[
 \Omega=\{x_n>f(x')\},\qquad
 f(0)=0,\quad Df(0)=0,\quad \|D^2f\|\le M,
\]

near 0. Assume v is smooth to the graph, zero there, and nonzero on every
nonempty interior open set. All balls below lie inside this graph chart.
For a center y, a radius s, X=x-y, and w=s²-|X|², define over
Omega intersect B_s(y)

\[
 H_y=\int v^2w,\quad
 I_y=\int|\nabla v|^2w^2,\quad
 J_y=\int (X\cdot\nabla v)^2w.
\]

H_y>0. The graph value of v is zero and the spherical value of w is zero.
Integrating div(v grad(v) w²) therefore gives

\[
 I_y=4\int v(X\cdot\nabla v)w.                         \tag{R2.1}
\]

Likewise, integration of div(Xv²w) gives

\[
 0=nH_y+\frac12 I_y-2\int |X|^2v^2.
\]

Since H_y'=2s integral(v²), this becomes

\[
 sH_y'=(n+2)H_y+\frac12 I_y.                          \tag{R2.2}
\]

For the Rellich vector

\[
 \mathcal R=|\nabla v|^2X-2(X\cdot\nabla v)\nabla v,
\]

harmonicity gives div(R)=(n-2)|grad v|². Thus

\[
 \operatorname{div}(w^2\mathcal R)
 =(n+2)|\nabla v|^2w^2-4s^2|\nabla v|^2w
       +8(X\cdot\nabla v)^2w.
\]

On the graph, grad v=(partial_nu v)nu for the outward normal of Omega,
so R·nu=-(X·nu)|grad v|². Write

\[
 B_y=\int_{\partial\Omega\cap B_s(y)}
                 (X\cdot\nu)|\nabla v|^2w^2 .
\]

The integrated identity is

\[
 -B_y=(n+2)I_y-sI_y'+8J_y,
 \qquad
 sI_y'=(n+2)I_y+8J_y+B_y.                             \tag{R2.3}
\]

This checks the potentially consequential boundary sign. Intersections of
the graph and the sphere cause no additional term because the weights
vanish on the sphere; the identities can be derived first at regular
radii and integrated by absolute continuity.

By (R2.1), I_y²<=16H_y J_y. If X·nu>=0 on the graph portion, N_y=I_y/H_y
satisfies

\[
 N_y'=\frac{B_y}{sH_y}
       +\frac{8J_y}{sH_y}-\frac{N_y^2}{2s}\ge0.
\]

Equation (R2.2) then says that log H_y is convex as a function of log s.
In particular, for 0<s_1<s_2<s_3 in this range,

\[
 \log\frac{H_y(s_2)}{H_y(s_1)}
 \le
 \frac{\log(s_2/s_1)}{\log(s_3/s_2)}
       \log\frac{H_y(s_3)}{H_y(s_2)}.                  \tag{R2.4}
\]

### 2.2 Shifted centers and the polynomial lower bound

Choose A>M+1, put a=Ar² and y=ae_n, and take r small.
At a graph point x=(x',f(x')),

\[
 (x-y)\cdot\nu
 =\frac{x'\cdot Df(x')-f(x')+a}
        {\sqrt{1+|Df(x')|^2}}\ge0
 \quad (|x|\le r),
\]

because
|x'·Df(x')-f(x')|<=M|x'|²/2.
The center is in Omega, and B_(r-a)(y) is contained in B_r(0).
Thus the previous monotonicity is available for this fixed y up to r-a.
The center is kept fixed while using (R2.4); it is not differentiated
as a function of the running radius s.

Put

\[
 G(r)=\int_{\Omega\cap B_r(0)}v^2(r^2-|x|^2).
\]

For centers separated by a, the positive weights obey

\[
 (s^2-|x-y|^2)_+
 \le ((s+a)^2-|x|^2)_+,
\]

and the same inequality with the centers interchanged. For example,
on B_s(y),
|x|²-|x-y|²<=2as+a²; off that ball the first weight is zero.
Set

\[
 s_1=r/4-a,\quad s_2=r/2+a,\quad s_3=r-a.
\]

For Ar small these are positive and ordered, and

\[
 H_y(s_1)\le G(r/4),\quad
 H_y(s_2)\ge G(r/2),\quad
 H_y(s_3)\le G(r).
\]

Substitution into (R2.4), with the indicated inequality directions, yields

\[
 \log\frac{G(r/2)}{G(r/4)}
 \le L(Ar)\log\frac{G(r)}{G(r/2)},\quad
 L(\epsilon)=
 \frac{\log[(1/2+\epsilon)/(1/4-\epsilon)]}
      {\log[(1-\epsilon)/(1/2+\epsilon)]}.
\]

Here L is smooth near 0, L(0)=1, and 0<L(epsilon)<=1+C epsilon for small
nonnegative epsilon. For r_j=2^(-j)r_0 and
F_j=log(G(r_j)/G(r_(j+1)))>=0,

\[
 F_{j+1}\le(1+CAr_j)F_j,\qquad
 F_j\le F_0\exp\!\left(CA\sum_{h<j}r_h\right)
       \le F_0e^{2CAr_0}=:C_*.
\]

It follows that G(r_j)>=G(r_0)exp(-j C_*). Monotonicity interpolates
this to G(r)>=c r^beta for some finite beta and c>0.
If every derivative of v at 0 were zero, one-sided smooth Taylor estimates
would give |v(x)|<=C_N|x|^N for every N, and hence
G(r)<=C'_N r^(2N+n+2). Choosing 2N+n+2>beta is a contradiction.

### 2.3 Planar Helmholtz conclusion

For a nonzero real Helmholtz h smooth to a planar Dirichlet wall, set
v(x_1,x_2,t)=exp(kt)h(x_1,x_2). Then Delta_(x,t)v=0. The wall times
a t-interval is a smooth graph in three dimensions with the needed
Hessian bound. Interior analyticity ensures v is not zero on an open
interior set. If h had an infinite-order boundary zero, so would v at
(x,0), contradicting the previous calculation.

Choose a smooth extension only to name the one-sided jets of h. If its
first nonzero homogeneous term is P_m, m>=1, the true one-sided PDE and
its derivatives imply Delta P_m=0. Substituting the wall graph, which
deviates quadratically from its tangent, gives P_m(s,0)=0 in tangent
coordinates. For a real planar harmonic homogeneous polynomial this is

\[
 P_m(s,t)=c\,\operatorname{Im}(s+it)^m,\qquad c\ne0.      \tag{R2.5}
\]

There is no claimed uniform bound on m, no positive-normal-derivative
assumption, and no PDE imposed on the smooth extension inside material.
This argument is self-contained and does not need the unread historical
C033 or a three-dimensional obstacle theorem.

## 3. Uniform confinement of every actual fiber member

This is candidate section 3, lines 106–128.

If the fiber is empty, finiteness is immediate. Otherwise choose one actual
member D_0. Its scattered field has uniform outgoing decay. Choose R such
that

\[
 \overline D_0\subset B_R,\qquad
 |s_0(x)|<1/2\quad(|x|\ge R).
\]

The original |p|=1 gives |U_0(x)|>1/2 there.

If another closed material were not contained in B_R, compactness would
give a maximum-radius point x_* with r_*=|x_*|>=R. This point is on
its wall: a positive-radius interior maximum of |x| on an open material
is impossible. The ray t x_*/r_*, t>r_*, avoids its closed material by
maximality, and avoids closed D_0 because r_*>=(R) and D_0 is strictly
inside B_R. This is a path to infinity in the common fluid. Its points
belong to the unbounded common component, so U_D=U_0 there. Taking the
limit t down to r_* gives U_0(x_*)=0 from the actual Dirichlet trace of
U_D. The field U_0 is smooth near x_* because x_* is outside closed D_0.
This contradicts |U_0(x_*)|>1/2.

Every closed member is therefore strictly inside this same B_R. For any
member D, its field equals U_0 on |x|>=R by exterior comparison and
continuity. No uniform diameter assumption, convexity, or boundary graph
for the rival was introduced.

## 4. Finite exterior nodal graph of one actual member

This reconstructs candidate section 4, including the points summarized
at lines 198–215.

Fix a fiber member D and put u=Re U_D. It is nonzero: on x=t Jd with
t tending to infinity, p=1 and Re s_D tends to zero. We use u only as
a real nodal carrier; a rival wall will still have to annul the full
complex field.

### 4.1 Division before estimating

Take smooth orthonormal normal coordinates Psi(s,t) at a wall point,
with t>=0 the actual fluid side. For f=u composed with Psi,

\[
 f(s,0)=0,\qquad
 f(s,t)=t g(s,t),\qquad
 g(s,t)=\int_0^1\partial_t f(s,\lambda t)\,d\lambda.      \tag{R4.1}
\]

Thus g is smooth up to t=0. The derivative of Psi at the center is an
orthogonal map, so (R2.5) is the first term of f in these coordinates.
The first term of g is the polynomial Q_(m-1)=P_m/t.

Taylor's theorem applied to g, not to a quotient of an uncontrolled
remainder of f, gives

\[
 g(s,t)=Q_{m-1}(s,t)+O(r^m),\qquad
 \nabla(g-Q_{m-1})=O(r^{m-1}),\quad r=\sqrt{s^2+t^2}.
\]

For m=1 the latter bound is O(1), as required. Consequently

\[
 H(r,\theta):=r^{1-m}g(r\cos\theta,r\sin\theta)
       =q_m(\theta)+O(r),\qquad
 q_m(\theta)=c\frac{\sin(m\theta)}{\sin\theta},           \tag{R4.2}
\]

uniformly in C¹ in theta on the CLOSED interval [0,pi]. The quotient
in q_m is the restriction of a polynomial and has endpoint values
cm and (-1)^(m-1)cm. There was no division of a remainder by sin theta.

The interior roots theta_j=j pi/m, 1<=j<m, are simple, with

\[
 q_m'(\theta_j)=
 \frac{cm(-1)^j}{\sin(j\pi/m)}\ne0.
\]

Choose disjoint small intervals around them where q_m' has a fixed
nonzero sign and the endpoint values have opposite signs. Uniform C¹
control preserves both facts for sufficiently small r>0. There is
exactly one zero theta_j(r) on each such interval; on their complement
the function is bounded away from zero. This includes the angular
endpoints. The implicit-function theorem gives smooth branches for
r>0 and limits theta_j as r decreases to zero. The normalized Taylor
formula also extends smoothly in the one-sided r parameter if this
stronger parametrization is desired.

All interior zeros in this chart are therefore exactly

\[
 \Psi(r\cos\theta_j(r),r\sin\theta_j(r)),
 \quad 0<r<\rho,\quad 1\le j<m.                        \tag{R4.3}
\]

At a zero, partial_theta f=t partial_theta g is nonzero for r>0.
The branches are regular. Each meets each small coordinate semicircle
exactly once. They cannot make an extra small loop, turn back as an
additional radial branch, or hide in a vanishing angular strip next to
the wall. For m=1 there are no exterior branches.

On the wall,

\[
 \partial_t f(s,0)=cm\,s^{m-1}+O(|s|^m).                \tag{R4.4}
\]

If the real normal derivative vanishes at the center, then m>=2 and
it has no other zero sufficiently near that center. Thus its zero
set is closed and discrete on the compact wall, hence finite. Zeros
of the complex normal derivative are a subset of this finite set;
they remain present, not divided out.

### 4.2 Interior vertices and the artificial circle

At an interior zero, analyticity and nontriviality give a finite first
homogeneous harmonic term. Without normal division, the same polar
argument gives 2l regular half-branches meeting the point, where l is
the order of vanishing. In particular, a critical zero is isolated
from other critical zeros. The boundary charts above have no interior
critical zero in a sufficiently small punctured neighborhood.

On C_R, u is analytic as a function of the angular variable; the whole
circle is strictly inside G_D. At the two points x=+/-R Jd,
p=1 and |s_D|<1/2, so u>1/2. The restriction is not identically zero,
and a nonzero real analytic function on a circle has finitely many zeros.

No transversality with C_R is needed. Around one of its zeros, u has a
finite analytic nodal star in a full neighborhood. Shrink that
neighborhood so there are no other circle zeros. Each punctured local
half-branch is connected and misses C_R; it must stay either inside or
outside the disk. In particular, a tangential contact can leave both
adjacent portions inside, both outside, or leave just the circle point,
but it cannot produce infinitely many alternating pieces. A branch
lying in the circle on an interval would contradict the just-proved
finiteness of the circle's zero set.

There are only finitely many interior critical zeros in the compact
closed region: an infinite sequence would accumulate at an interior
point, the original wall, or the artificial circle. The full interior
stars or the one-sided boundary stars rule out each possibility.

### 4.3 Compact regular remainder, including vertex-free loops

Consider

\[
 Z_D=\{x\in\overline{B_R\setminus\overline D}:u(x)=0\}.
\]

Use as vertices the finite wall critical set, the finite interior
critical set, and all circle zeros. Choose disjoint sufficiently
small star neighborhoods. At a wall vertex use the normal-coordinate
half-disk; at an interior or circle vertex use the local polar star.
Their cuts meet each half-branch finitely, in fact once after shrinking.
The original wall contributes its two local boundary half-arcs at a
wall vertex. At a circle vertex use the inside portions determined
in the preceding paragraph; an isolated retained circle point causes
no edge-count difficulty.

After removing the interiors of these neighborhoods, the remaining
nodal set is compact. Near a point not at a cut it is a single regular
interval, including the ordinary smooth wall intervals. Near a cut
it is a half-interval; the cuts were chosen transverse to the radial
parametrizations. Take sufficiently small connected such relative
charts. Finitely many cover the compact remainder. Each such chart
belongs to one connected component, so this cover bounds the total
number of components. A compact regular one-dimensional component
is an arc or a loop. There can therefore only be finitely many
vertex-free loops; mark one point on each. If the entire original
wall has no vertex it can likewise be marked for the description of
Z_D, but it is not a competitor edge.

Reattaching the finitely many stars gives a finite graph. Let
mathcal E_D consist of its regular open edges lying in G_D intersect B_R,
and let e_D be their number. It is finite. A marked closed regular
loop contributes one open edge. Splitting an edge by an optional
additional mark only enlarges a finite upper bound and is harmless.
None of this asserts finiteness of intersections between arbitrary
other original walls in hidden fluid.

## 5. Tangential zero arcs and the stronger local-germ statement

The original C/EXPOSED_GEOMETRY_DRAFT.md section 4 assumes that the
common collar lies in the unbounded common component E. Candidate
section 5 instead starts from an actual equality germ, without
requiring accessibility. This difference is real and must be proved.

### 5.1 Tangential zero-gap calculation

Let a true fluid be y>f(s), f(0)=f'(0)=0, and let h be a nonzero real
Helmholtz solution there, smooth to and zero on that wall. Let another
smooth graph y=g(s) have g(0)=g'(0)=0. Suppose there were open intervals
accumulating at 0 on which g>f and h(s,g(s))=0.

Take a smooth extension of h only to name jets and define for all small s

\[
 T(s)=\int_0^1\partial_y\widetilde h
          (s,f(s)+t(g(s)-f(s)))\,dt .
\]

On the specified intervals the whole integration segment is in the
true closed fluid, and

\[
 0=h(s,g(s))-h(s,f(s))=(g(s)-f(s))T(s).
\]

Hence T and all its derivatives vanish on those intervals and, by
continuity, at 0. Let P_m be the finite first term from section 2.
Both graphs are O(s²), so the first possible term of T is
partial_y P_m(s,0), of degree m-1; all substitutions into higher
terms contribute degree at least m. Thus

\[
 P_m(s,0)=0,\qquad \partial_yP_m(s,0)=0.
\]

These two Cauchy data force a harmonic polynomial to vanish. Explicitly,
write P_m=sum_a y^a p_a(s). The zero Cauchy data give p_0=p_1=0 and
harmonicity gives
(a+2)(a+1)p_(a+2)=-p_a''. All p_a vanish, contradicting P_m nonzero.
This excludes the assumed tangential zero intervals. It is precisely
the supplied local no-entry calculation, now reconstructed.

### 5.2 Propagation of a common same-side field germ

Suppose two original smooth Jordan walls coincide on a nonempty open
arc with the same material side. Suppose their nonzero actual fields
are equal on a common fluid collar of that arc. Define C on Gamma_1
to be the set of points having such local wall and field agreement.
C is nonempty and relatively open.

Let x_n in C converge to x in Gamma_1. Compactness of Gamma_2 implies
x in Gamma_2, and continuity of the normals gives the same normal
and tangent at x. Put x=0 and write the local walls as y=f_j(s),
with both fluids above their graphs. For small a and a top b above
both graphs, the set

\[
 \mathcal O=\{(s,y): |s|<a,\ \max(f_1(s),f_2(s))<y<b\}
\]

is connected and lies in both true exteriors. For n large it contains
a nonempty open part of one of the matching collars at x_n.
Unique continuation therefore gives U_1=U_2 throughout this local O.
No assertion about any other component of the global overlap is used.

If f_2>f_1 on open intervals accumulating at 0, the trace from O makes
U_1 zero on the corresponding second-wall portions. Select a globally
nonzero real phase of U_1; one of its real or imaginary parts suffices.
It is subject to section 2 at this wall point. Section 5.1 contradicts
these tangential zero intervals. Interchanging 1 and 2 excludes
accumulating intervals where f_1>f_2. If the graphs failed to agree
in every neighborhood of 0, at least one of these two sets would
accumulate there. Hence the graphs agree near x, and equality in O
supplies the common field collar. Thus x belongs to C.

C is closed as well as open on connected Gamma_1, so it is all of it.
Local agreement makes Gamma_1 an open as well as a compact closed
subset of connected Gamma_2. The full curves coincide. Their bounded
Jordan interiors coincide too.

This proves the candidate's local-germ lemma. Its conclusion does not
depend on the starting collar being in E. It does depend on actual
local equality of the fields and on the one-sided finite-order result;
merely finding two coincident geometric arcs would not suffice.

### 5.3 Weak containment cannot have touching walls for distinct members

Suppose closed D' is contained in closed D. Openness implies D' is
contained in D. Their common exterior is G_D, which is connected,
so equal far field gives U_D'=U_D on that entire actual domain.

At any contact point of the two walls, one-sided smoothness and
containment give the same tangent and material side. In local
coordinates with fluids above, the smaller wall lies at or below
the larger wall. Where there is a positive gap, the larger wall
is in the smaller material's true exterior, and the equality just
proved makes the smaller member's field zero there by a boundary
limit. Section 5.1 rules out such gaps accumulating at the contact
point. Therefore the walls agree on a neighborhood of that point.
Their fields agree in the outside collar, and section 5.2 makes
the entire materials equal.

For distinct members, contact is impossible. Thus

\[
 \overline{D'}\subset\overline D,\quad D'\ne D
       \quad\Longrightarrow\quad \overline{D'}\subset D. \tag{R5.1}
\]

The latter compact inclusion has positive separation from Gamma_D.
Only AFTER this conclusion is it legitimate to use a smooth annulus.

## 6. At most one material per whole oriented exterior edge

This reconstructs candidate section 6, not just a point-to-edge count.

Fix the reference D. If closed D' is not contained in closed D,
then D' intersect G_D is a nonempty open set: a point of closed D'
in the open set G_D can be approximated by points of D'. Since G_D
is a connected open subset of the plane, it is path connected.
Choose a path from a point outside both materials, connected there
to infinity, to a point of D' intersect G_D, with the whole path
inside G_D.

Its first contact y with closed D' belongs to Gamma_D' and still
lies in G_D. The preceding path segment is in the common fluid and
in its unbounded component. In a sufficiently small smooth boundary
chart about y contained in G_D, the fluid-side neighborhood of
Gamma_D' is connected and meets this segment. All of that local
fluid side therefore lies in E_(D,D'). Trace equality makes U_D
zero on the full local rival-wall arc. This supplies a genuine
exposed open arc in G_D intersect B_R.

Only finitely many points of that arc can be graph vertices.
Choose a nonempty subarc on one regular edge e in mathcal E_D.
On e, define C_e by the two local properties:

1. the rival wall coincides locally with e;
2. its fluid collar belongs to E_(D,D').

C_e is nonempty and relatively open. If points of C_e converge to
y in e, closedness of the rival wall gives y in Gamma_D'. Take a
small boundary chart about y entirely in G_D. Its rival-fluid side
is connected. For sufficiently late points of the sequence it meets
their accessible collars, and therefore the entire fluid-side chart
belongs to E_(D,D'). The full rival wall trace there forces U_D=0.
But u=Re U_D has, near y, just one regular zero arc, namely e.
The smooth rival wall must coincide with this arc locally.
Both defining properties persist at y; C_e is closed.

Connectedness of e gives C_e=e. Thus the rival occupies a WHOLE
regular edge, with an accessible fluid collar locally at every point.
Its material side cannot flip along that edge. For instance,
grad u/|grad u| supplies a continuous normal to e, and the sign of
its scalar product with the smooth rival normal is a continuous
function taking only the values +1 and -1.

Give each edge its two possible material-side labels. If two rivals
have the same label, their walls coincide on any small arc of that
edge and their material sides agree. Their fluid collars have a
nonempty common small patch within G_D, and both actual fields equal
U_D there. Section 5.2, not an assumed equality on their global
hidden fluid, makes these two rivals the same material.

Order the finite collection of 2e_D labels and assign each noncontained
rival the first label it occupies. This is an injection, even if one
rival occupies several labels. Hence

\[
 \#\{D'\in\mathcal F(F):
          \overline{D'}\not\subset\overline D\}
             \le 2e_D.                                \tag{R6.1}
\]

This argument does not claim that the common patch of the two rivals
is connected to infinity for that pair. It does not need that claim.

## 7. The annular cost and an actual minimal member

This reconstructs candidate section 7.

### 7.1 Nonzero full annular field

If distinct members have closed D' contained in D, the smooth annulus
A=D\setminus closed D' has the two complete original walls as its
boundary. The field v=U_D' restricted to A solves Lv=0. It is zero
on the inner wall by its own Dirichlet condition. It is zero on the
outer wall because U_D'=U_D in G_D and U_D' is smooth across that
outer wall, which lies strictly in G_D'. Thus v is in
H¹_0(A;C).

It is not the zero function. Otherwise unique continuation on the
connected G_D' would make U_D' zero everywhere, contradicting
p+s_D' with |p|=1 and decaying s_D' at infinity.
The full annular Dirichlet eigenspace is retained throughout.

### 7.2 Fourier lower bound

Normalize ||v||_L²(A)=1. Green's identity with bar v gives
||grad v||²=k². Its zero extension is in H¹(R²), with the same norms.
For the unitary planar transform

\[
 \widehat v(\xi)=\frac1{2\pi}
                    \int_{\mathbb R^2}e^{-ix\cdot\xi}v(x)\,dx,
\]

Cauchy–Schwarz and Plancherel yield

\[
 |\widehat v(\xi)|^2\le\frac{|A|}{4\pi^2},\quad
 \int|\widehat v|^2=1,\quad
 \int|\xi|^2|\widehat v|^2=k^2.
\]

The mass outside |xi|<=sqrt(2)k is at most 1/2. The frequency disk
has area 2pi k², so

\[
 \frac12
 \le\int_{|\xi|\le\sqrt2k}|\widehat v|^2
 \le\frac{|A|}{4\pi^2}\,2\pi k^2,
 \qquad |A|\ge\frac{\pi}{k^2}.                          \tag{R7.1}
\]

No first-eigenvalue identification, spectral simplicity, nonresonance,
or deletion of a kernel vector was used. This proof does not need the
unsupplied Stefanov–Uhlmann article cited in candidate section 8.

### 7.3 Finite descent without a compactness assertion

Starting from an actual D_0, choose a different weakly contained
fiber member if one exists. By (R5.1) it is strictly contained.
Repeat whenever possible. For any chosen finite chain, its successive
annuli are disjoint and contained in the fixed original D_0. Therefore

\[
 N\frac{\pi}{k^2}
 \le\sum_{j=0}^{N-1}|D_j\setminus\overline{D_{j+1}}|
 \le |D_0|<\infty.                                    \tag{R7.2}
\]

This is an independent finite total area bound, not merely a
positive cost with no upper estimate. In fact |D_0|<pi R² is also
available, but is unnecessary.

If this process could always continue, finitely many choices would
produce N>|D_0|k²/pi steps, contradicting (R7.2). Thus it reaches an
actual member D_min with no distinct strictly contained fiber member.
Equation (R5.1) excludes any distinct weakly contained member as well.
No limit of domains, closedness of the fiber in a metric, or retention
of smoothness under a limit is asserted.

## 8. The reviewed partial theorem

**Statement.** For every original fixed k>0 and d in S¹ and exactly
p(x)=exp(ik d·x), and for every specified complete complex far field F,
the set

\[
 \mathcal F(F)=\{D:\ D\text{ is an original admissible smooth Jordan
 material and }F_D(\cdot;d,k)=F\}
\]

is finite, including the possibility of being empty. If it is nonempty,
there exists an actual inclusion-minimal member D_min, and, for the
finite exterior edge count constructed in section 4 with the common
enclosing radius,

\[
 \#\mathcal F(F)\le 1+2e_{D_{\min}}<\infty.              \tag{R8.1}
\]

**Proof.** The empty case is immediate. In the nonempty case sections 3
and 4 give the common radius and the finite edge count for every member.
Section 7 gives an actual minimal member. Every other fiber member
is noncontained relative to it by section 5.3. Apply the injection of
section 6 with D=D_min and add the minimal member itself. This gives
(R8.1).

**Scope.** The bound depends on an actual member's field. No uniform
computable cardinality depending only on k and R has been proved.
It does not say that the cardinality is at most one. It excludes an
infinite fiber under the exact original hypotheses, not every possible
distinct pair. Both phases, normal zeros, hidden fluid, all original
walls, and all resonance kernels have been preserved.

The dependencies of the proof, in order, are:
original exterior field interfaces; the self-contained weighted
boundary-order lemma; uniform confinement; finite local fans and compact
graph; tangential no-entry and common-germ propagation; strictness of
distinct containment; whole-edge injection; and the Fourier annular
area budget. There is no dependence on the historical Hausdorff
isolation assertion, a full DtN map, or a substitute incident wave.

## 9. Separate check of candidate section 9: conditional closed loop

This part is conditional and does not establish that such a loop exists
or cannot exist.

Suppose the actual U_0 has a complete smooth Jordan zero loop Sigma
lying in G_0, whose bounded interior D_Sigma strictly contains
closed D_0. Set

\[
 A_\Sigma=D_\Sigma\setminus\overline D_0,\qquad
 q_\Sigma=\partial_{\nu_\Sigma}U_0|_\Sigma.
\]

The restriction of U_0 to G_Sigma solves the original exterior
Dirichlet problem with the same coefficient-one p and the same outgoing
s_0. Exterior uniqueness from section 1 identifies it as U_DSigma.
Thus its far field is the same and q_Sigma is its actual density.
Nothing was prescribed freely on Sigma.

### 9.1 Full source representation and signs

Let W_D be U_D in G_D and zero in D. Its zero trace makes W_D locally
H¹. For a smooth compactly supported test, integration by parts using
the exterior-domain inner normal -nu_D gives

\[
 LW_D=q_D\delta_{\Gamma_D}.
\]

With Phi_k=(i/4)H_0^(1)(k|x-y|), LPhi_k=-delta_y, define
S_Gamma q(x)=integral_Gamma Phi_k(x,y)q(y)ds_y. It follows that
W_D-p+S_Gamma q is a distributional entire Helmholtz solution and
is outgoing outside a disk. Elliptic regularity and entire outgoing
uniqueness make it zero:

\[
 W_D=p-S_{\Gamma_D}q_D.                                \tag{R9.1}
\]

Here entire outgoing uniqueness can also be seen by the angular
Fourier decomposition: regularity at the origin permits J_n radial
modes, while radiation permits H_n^(1); their nonzero Wronskian
excludes a nonzero mode satisfying both requirements.

The two zero extensions in the loop situation obey

\[
\begin{split}
 W_0-W_\Sigma&=U_0\,1_{A_\Sigma},\\
 L(U_0\,1_{A_\Sigma})
     &=q_0\delta_{\Gamma_0}-q_\Sigma\delta_\Sigma.
\end{split}                                           \tag{R9.2}
\]

Independently, the annular zero-extension rule is
-partial_n U_0 delta_boundary, since the annular field has zero
Dirichlet trace. On the inner wall the annular outward normal is
-nu_0, giving +q_0; on the outer wall it is nu_Sigma, giving
-q_Sigma. This confirms both signs in (R9.2).

Subtracting (R9.1) gives the exact full-potential identity

\[
 S_\Sigma q_\Sigma-S_{\Gamma_0}q_0
 =\begin{cases}
 U_0,&x\in A_\Sigma,\\
 0,&x\in D_0\ \text{or}\ G_\Sigma.
 \end{cases}                                          \tag{R9.3}
\]

The traces on both walls are zero by continuity, with the normal
jumps accounted for in (R9.2). In particular,
S_Sigma q_Sigma=p throughout D_Sigma, whereas
S_Gamma0 q_0=p-U_0 in the annulus. The annular field is nonzero by
unique continuation on G_0. Neither logarithmic nor regular terms
of the two-dimensional kernel were truncated.

### 9.2 Test moments and the original optical constant

For every smooth test phi on a neighborhood of closed A_Sigma,
Green's identity, or (R9.2) with a cutoff equal to one nearby, gives

\[
 \int_{\Gamma_0}q_0\phi-\int_\Sigma q_\Sigma\phi
             =\int_{A_\Sigma}U_0L\phi.                 \tag{R9.4}
\]

To check the normalization used here, the Hankel asymptotic gives

\[
 \Phi_k(r\theta,y)
  =a_k\,\frac{e^{ikr}}{\sqrt r}e^{-ik\theta\cdot y}
       +O(r^{-3/2}),
\]

with exactly the a_k of section 1. Hence

\[
 F_D(\theta)=-\int_{\Gamma_D}
                 e^{-ik\theta\cdot y}q_D(y)\,ds_y.     \tag{R9.5}
\]

For an outgoing field v on the same exterior, let f and g denote its
full Dirichlet and material-normal traces. The exterior Green
representation gives

\[
 F_v(\theta)=\int_{\Gamma_D}
       [-ik(\theta\cdot\nu_D)f-g]e^{-ik\theta\cdot y}\,ds_y.
\]

Apply Green to v and bar U_D between the wall and a large circle.
The wall term, with exterior-domain normal -nu_D, is
integral_Gamma f bar q_D. On the large circle, the plane part is
-F_v(d). The scattered cross term tends to

\[
 2ik|a_k|^2\int_{S^1}F_v\overline{F_D}
     =\frac{i}{4\pi}\int_{S^1}F_v\overline{F_D}.
\]

The sum of boundary terms is zero, so

\[
 \int_{\Gamma_D}f\overline{q_D}
  =F_v(d)-\frac{i}{4\pi}\int_{S^1}F_v\overline{F_D}.    \tag{R9.6}
\]

Taking v=s_D and f=-p makes the left side bar F_D(d), by (R9.5).
Consequently

\[
 \operatorname{Im}F_D(d)
             =\frac{\|F_D\|_{L^2(S^1)}^2}{8\pi}.       \tag{R9.7}
\]

The far field of a nonempty original material cannot be zero:
Rellich would give s_D=0 on its connected exterior and the original
wall condition would give p=0, whereas |p|=1. The right side of
(R9.7) is therefore strictly positive.

For phi=bar p, (R9.4) and (R9.5) now give

\[
 \int_{\Gamma_0}q_0\overline p
     =\int_\Sigma q_\Sigma\overline p=-F(d)\ne0.
\]

The moments have the same value, not opposite values and not zero
values. The constants match the supplied radiation foundation;
there is no imported three-dimensional far-field factor.

### 9.3 Nonhomogeneous product tests retain their body terms

For a smooth h,

\[
\begin{split}
 L(\overline p\,h)
       &=\overline p\,(\Delta h-2ikd\cdot\nabla h),\\
 L(ph)&=p\,(\Delta h+2ikd\cdot\nabla h).
\end{split}
\]

Therefore

\[
 \int_{\Gamma_0}q_0\overline p\,h
   -\int_\Sigma q_\Sigma\overline p\,h
  =\int_{A_\Sigma}U_0\overline p
                       (\Delta h-2ikd\cdot\nabla h).
\]

For h=(x-o)·d this is -2ik integral_A U_0 bar p.
There is no established zero or sign for this integral. The same
issue persists with ph and the plus sign. The complete actual
annular field, including all its resonant content, stays in these
identities.

Thus candidate section 9 is correct as a conditional consistency and
failure calculation. Once a legal full zero loop is assumed, the
original exterior field already realizes it and the complete source
conditions reproduce, rather than contradict, that annular field.
This does not extend U_0 into its original material and does not
cover a noncontained candidate whose missing part would lie there.

## 10. Findings, limits, and reproducibility

No first invalid line was found in the scoped theorem or the separate
source calculation. The short finite-graph paragraph at candidate
lines 207–212 uses routine local cuts and compact regular charts;
section 4.3 above spells out those details. Its treatment of circle
tangencies is justified by the finite circle intersection set, not by
a tacit generic-radius assumption. These are reconstructions of the
stated argument, not repairs or added hypotheses.

The one first open arrow for the original uniqueness target remains:

\[
 \text{finite actual fiber and unique completion of each oriented germ}
 \quad\Longrightarrow\quad
 \text{no second distinct complete original material realization}.
\]

The reviewed partial theorem does not claim that arrow. No general N2,
X2, X0, M, or CB2D branch is closed by this report.

Unreviewed claims include the author-history summaries in section 1,
the external article's exact statement and historical priority in
section 8, the separate Hausdorff isolation claim, and the unrelated
Gram strictness portion of the radiation foundation. All those supplied
files were read where stated in the reading ledger, but reading is
not acceptance of every result in them. None of these unreviewed
claims is a dependency of the reconstruction above.

For reproduction, verify the frozen input hashes in READ_LEDGER_001.md;
differentiate and integrate (R2.1)–(R2.3), check the shifted weight
inequalities, perform the smooth division (R4.1) before taking angular
estimates, follow the explicit local continuation domains in sections
5–6, and check Plancherel and the two wall signs in sections 7 and 9.
No numerical evidence or executable computational claim is used.
No external theorem lookup, nested model, whole-problem verifier,
memory API, Git operation, or shared-control change was performed.
