# NSC22-01. A forest theorem for doubly singular edges with one ordinary mark at each vertex

Work on a synchronized finite graph of genuine nonextendible singular
vertices. This note assumes a single vector input per vertex and one
ordinary zero at each. No multi-input conclusion is included here.
In the notation of N161 and N167 use the same coordinate convention on
both colors, \(x=a\) or \(x=c\), with
\[
                 V(x,t)=\tfrac14(k^2+(x-t)^{-2}),\qquad k>0 .
\]
At a vertex \(i\) use coordinates \(q_i=(x_i,d_i)\), a vector input
\(F_i\in\mathbb C^2\), and a memory \(M_i(X,t)\) on independent
evaluation variables. The rules are
\[
 dM_i(X,t)=K_i(X,t;x_i)F_i\,dx_i,\qquad
 K_i(X,t;s)=-\partial_s R(X,t;s,T_i).
\]
Use the regular kernel of N129 (2) with the same \(T_i\) at every
incidence at \(i\). Ordinary remainders and fixed analytic contributions
are denoted by \(H\). Use the equations
\[
 \begin{split}
 W_i(x_i,d_i)&=F_i+M_i(x_i,d_i)+H_i(x_i,d_i)=0,\\
 Z_e(x_i,x_j)&=\sigma_{ie}\{F_i+M_i(x_i,x_j)\}
            +\sigma_{je}\{F_j+M_j(x_j,x_i)\}+H_e(x_i,x_j)=0,\quad e=ij.
 \end{split}                                                        \tag{1}
\]
The incidence coefficients are nonzero constants. In particular signed
regular legs are allowed. The true fields are pairs satisfying the
mixed equation, with nonconstant coordinates, on the ordinary germs.
Assume distinct opposite germs at each vertex including its ordinary
mark, and off-diagonal evaluation charts. Use a finite simple graph;
a repetition of the same projected edge is not counted separately.
Each component is pulled back on the same actual one-dimensional germ
with its given vertex coincidences. We use the terminal finite-clock,
regular-chart, pivot and countable restart hypotheses of N161, on
every subgraph used. In particular the integral equations and all
marks and vertex coordinates survive on the common future up to those
stops. We assume each vertex input genuinely fails to extend over
its own coordinate. We require the physical independence used in
N161 on each ordinary branch and nonzero true partials as germs on
each edge. For the actual fields, constant linear dependence or an
identically vanishing partial on a noncharacteristic full zero germ
is excluded by Cauchy uniqueness and continuation to the two
opposite planes with their radiating corrections.

**Conclusion.** If no edge has an affine coordinate relation of slope
\(1\) or \(-1\), the graph is a forest, almost surely under these
hypotheses. More generally the conclusion holds whenever the two
admissible first-coordinate velocity rows at the ends of every edge
are independent. The proof below also shows that on any tree path
with these independent adjacent rows, *all* first-coordinate rows are
pairwise nonproportional. An affine exception is impossible on a
component carrying the true outer wall: continuation of the affine
identity back to the real arc would put it on a fixed plane or a
fixed cylinder. The real meridian of the outer wall is contained in
the analytic nodal set of the inner obstacle in a full neighborhood.
A smooth embedded ordinary curve in that planar analytic set is
locally analytic, by local analytic curve decomposition and Puiseux
parametrization (a finite noninteger exponent cannot be smooth,
and distinct analytic branches have finite contact). Continuation
on the compact connected wall rules out the plane or cylinder.
We retain the explicitly stated exclusion on other components.

## 1. Two admissible controls

Eliminate \(F_i\) by the ordinary equations. The two-entry linear
equation at each edge becomes
\[
          \sigma_{ie} N_{ie}\,dq_i+\sigma_{je}N_{je}\,dq_j=0,
 \qquad N_{ie}=[C_{ie},-p_i],\quad p_i=W_{i,t}(x_i,d_i).             \tag{2}
\]
Here \(C_{ie}=Z_{e,x_i}/\sigma_{ie}-W_{i,x_i}\) at the root.
Explicitly it is the difference of the frozen evaluation derivatives
of the remainders (including both memories in \(Z_e\)), plus
\[
     I_{ie}F_i,\qquad I_{ie}=J_i(x_j)-J_i(d_i),\quad
                  J_i(t)=K_i(x_i,t;x_i).
\]
The free derivative \(F_i'\) cancels. Also
\(\det(p_i,p_{i,2})\ne0\) as a germ, \(p_{i,2}=W_{i,tt}\), by the
argument of N161 §1. The ODE and identity argument of N161 §2 applies:
after the finite-clock limit of the linear memory system, any
nonzero pivot has nonzero limit almost surely by point polarity.
If the actual velocity line on a connected subsystem is the only
remaining direction, the local holomorphic ODE with a nonzero
projected clock coordinate extends that subsystem, a contradiction.
In more detail the ordinary equations express all inputs by interior
evaluations plus holomorphic terms. The memory equations are affine
linear with bounded coefficients on smaller Bergman charts driven by
the finite vector of coordinate clocks. The linear limit estimate,
identities, finite row bases and terminal continuation use precisely
the N161 hypotheses. The point of this argument is that it applies
on actual projected futures and does not require a preexisting smooth
natural arc. Countably many direction fields and bracket expressions
below can be chosen by the same pivot convention.

Each \(N_{ie}\) must be invertible at ordinary generic states.
For clarity, use the single-edge proof in R2440, “The singular rows”,
after reverting \(c\) to the opposite variable \(-c\) for that edge.
The only input used there from naturality is that determining the
velocity line, or imposing an analytic ordinary mark in the first
coordinate, is impossible. Both follow here by the preceding ODE
argument. Explicitly, in the sum convention the row of \(p_i\) is
\(p_{i,2}\,dd_i\) and the row of \(C_{ie}\) has \(dd_i\) coefficient
\(-I_{ie}p_i\) and no opposite-coordinate term. Thus if
\(C_{ie}=\lambda p_i\), \(\lambda\ne0\), differentiating the
determinant forces one true line at that vertex. If \(C_{ie}=0\),
\(I_{ie}\ne0\), differentiate \(C_{ie}=0\) for the same conclusion.
In the exceptional case \(C_{ie}=I_{ie}=0\) the distinct coordinates
satisfy \(x_j=-x_i-1/[k^2(x_i+d_i)]\) in the sum convention, with row
\(dx_j=(h_i-1)dx_i+h_i\,dd_i\),
\(h_i=k^2(x_i+x_j)^2\ne0\). The value \(h_i=1\) identically would
make its mark affine. The nonzero true edge contribution in this
case is \(-p_i\,dd_i\). Combining two restricted or invertible
endpoints gives a single true line whenever at least one is
restricted. With one exceptional endpoint, subtract the true
multiple fixed by its \(dd_i\); the opposite endpoint if restricted
or invertible is then zero and the exceptional row gives zero as
well. With two exceptional rows this subtraction leaves both mark
velocities zero and a nonzero residue would require
\((h_i-1)^2=1\). The remaining possibility \(h_i=2\) identically
again makes the marks affine. This proves the invertibility claim.

On a tree, choose the two control columns by setting \(dq\) at one
root to the identity, and propagate (2) by inversion along the tree.
Write \(T_i\) for the resulting invertible two-by-two velocity
matrix, \(a_i,b_i\) for its first and second rows. Any additional
edge is an identity on both columns, since otherwise only the true
line would remain. Likewise every identity of the admissible
analytic calculus is annihilated by both directions and all their
iterates, as in N161 §2. One can work with these holomorphic fields
on ambient state charts where the tree pivots persist, without
assuming any two-parameter integral surface. For an affine-free
edge, the two first rows are indeed independent: the aligned-edge
calculation of N121 before its physical final step gives, in the
sum convention, \(dy=\lambda dx,\ dc=\mu dd\) with \(\lambda=\mu\)
constant, and
\(V_{\rm sum}(x+d)=\lambda^2 V_{\rm sum}(y+c)\),
\(V_{\rm sum}(w)=-(k^2+w^{-2})/4\).
The same calculation applies to the two fields here; in particular
the true velocity is a combination of them and the first derivative
identities hold on both. Thus \(y=\lambda x+y_0,\ c=\lambda d+c_0\).
The displayed identity as a rational identity in \(x+d\) gives
\(\lambda^2=1\) by its constant term at infinity. The variable
\(x+d\) cannot be constant because the independent controls at this
vertex would violate its differential. This proves the stated
criterion.

## 2. Isolating high memory coefficients at one vertex

We give the control argument in detail. Fix a tree in which the
first rows are distinct as projective lines, with the possible
exception of two endpoints of a path, which may be proportional.
Choose a vertex \(m\) whose first row is distinct from all others.
At a generic state put
\[
          K_{ih}(X,t)=\partial_s^h K_i(X,t;s)|_{s=x_i}
                       \qquad(h=0,1,\ldots).
\]
The vector space of admissible bracket variations contains variations
with **all** coordinate variations zero, memory variations zero at
all other vertices, and
\[
                    \delta M_m(X,t)=\sum_{h\ge0}K_{mh}(X,t)u_h,       \tag{3}
\]
for a subspace of finite codimension in the space of finitely
supported two-vector sequences \((u_h)\). Admissible here means
annihilating the identities together with the differentiated
identities as in N161. We do not claim these brackets themselves
obey the memory differential of an ordinary control.

For the proof use controls \(D,L\) normalized at a tree root,
choosing it at one of the repeated endpoints when present, so
\(Lx_i=0\) as an identity at both repeated endpoints. Put
\(C=[D,L]\). For any bracket field \(Z\) write
\[
 R_i(Z)=ZM_i-K_{i0}F_i Zx_i .
\]
For an ordinary control \(U\), \(R_i(U)=0\), and direct
differentiation gives
\[
 R_i([U,Z])=U R_i(Z)+K_{i0}\{(UF_i) Zx_i-(ZF_i) Ux_i\},\qquad
                 R_i(C)=K_{i0}p_i\det T_i .                          \tag{4}
\]
Indeed the differential of \(F_i\) along either control is a vector
multiple of \(dx_i\) minus \(p_i\,dd_i\), by (1).
When applying controls to a kernel coefficient, differentiation
increases \(h\) by one with factor \(Ux_i\). For \(m'\ge1\)
successive outer brackets of \(C\) with \(D,L\), a homogeneous
polynomial \(P\) of degree \(m'\) denotes the corresponding linear
combination of symmetrized words, with constant coefficients. At
vertex \(i\) the coefficient of \(K_{i,m'}\) is
\[
                         p_i\det T_i\,P(a_i).
\]
Modulo the line \(p_i\), if \(P(a_i)=0\), the coefficient of
\(K_{i,m'-1}\) is
\[
               p_{i,2}\det T_i\,\partial_{b_i}P(a_i).                \tag{5}
\]
To verify the latter, the only way one leading differentiation
can be missed in the propagating first term of (4), modulo \(p_i\),
is differentiating \(p_i\) into \(p_{i,2} Ud_i\). This gives the
directional derivative of the monomial. Differentiating the other
scalar factors stays on the line \(p_i\). The correction term on
the right of (4) can reach this order only from the first outer
bracket; modulo \(p_i\) its coefficient is a fixed vector times
\(Ux_i\), so after the other differentiations it is proportional
to \(P(a_i)\). This proves (5).

Choose a sufficiently large **fixed** degree \(d\) to prescribe
values and first projective derivatives on the distinct unrepeated
lines independently. This is ordinary polynomial Hermite
interpolation in an affine coordinate avoiding the finite set of
lines, homogenized to degree \(d\); \(b_i\) is transverse to \(a_i\).
If repeated endpoints exist, use a further arbitrary number \(N\)
of outer brackets with \(L\). At every unrepeated vertex \(Lx_i\ne0\)
and the top symbol above is multiplied by \((Lx_i)^N\).
For (5) with zero top symbol the same multiplier applies modulo
\(p_i\): differentiations missing the leading factor by one either
land on scalars times \(p_i\) or on \(p_i\) with multiplier \(P(a_i)=0\).
At either repeated endpoint no order beyond \(d\) is created,
since \(Lx_i=0\) there as a germ identity and can be
differentiated repeatedly by \(L\). When all lines are distinct
choose a constant control avoiding vanishing on all the first rows
in place of this last \(L\), or interpolate directly at every
large degree.

Consequently for each sufficiently large \(h\) one can independently
specify both vector components of the coefficient at order \(h\)
at every unrepeated vertex, with no higher orders there and only a
fixed bounded range of orders at the repeated endpoints. Use degree
\(h\) overall for the \(p_i\) component, degree \(h+1\) with zero
top values for the transverse component, and the just proved
nonvanishing determinants. These are statements at a fixed generic
state, so the interpolation coefficients are constants in taking
those brackets. Eliminate all lower high orders successively by
descending triangular elimination, taking for instance fixed linear
right inverses on the finite symbol spaces. What remains besides
the desired coefficients at \(m\) is a finite-dimensional error:
all coordinate values and a bounded number of kernel coefficients
at each vertex. Imposing zero on this finite-dimensional error
restricts the desired coefficients by only finite codimension.
The difference between \(R_i(Z)\) and \(ZM_i\) now vanishes.
This proves (3). Pivot choices can be made from fixed minors and
generic states as in N161; taking complex linear combinations at one
state requires no probabilistic assertions about variable constants.

## 3. Independent evaluation jets and a fixed-coordinate flow

Write \(B(X,t)\) for (3), \(B(t)=B(x_m,t)\), \(x=x_m\) at the chosen
state. At any distinct opposite arguments \(t_1,\ldots,t_l\) away
from \(x,T_m\), the linear functionals
\[
                  (u_h)\longmapsto B^{(j)}(t_i),\qquad j\ge0          \tag{6}
\]
are independent, counting their two components, on the full
sequence space. For a finite relation, the vanishing on all \(h\)
says that the same linear combination of
\(\partial_t^j K_m(x,t_i;s)\) is identically zero near \(s=x\).
Continue in \(s\) toward a chosen \(t_i\).
By N129 (2), the regular kernel \(R\) at cross ratio zero has
a nonzero logarithmic singularity at cross ratio \(-1\), which
here is \(s=t_i\). Choose a continuation from zero to \(-1\)
in the ordinary hypergeometric slit chart, perturbing the path
to avoid the other finitely many singularities. The term of
primitive index zero has nonzero leading log and each higher
primitive has log part vanishing to its positive index at \(-1\).
Thus \(K_m=-\partial_s R\) has a nonzero simple leading pole at
\(s=t_i\) and \(\partial_t^j\) raises its order to \(j+1\).
All the other terms for different \(t_l\) are regular there on the
transported branches. This proves (6) by the highest pole.
Additionally,
\[
                  \partial_t B_X(x,t)=V(x,t)B(t) .                  \tag{7}
\]
Indeed the kernel at fixed source satisfies the mixed equation
in its evaluation variables. We can impose \(B_X(x,t_i)=0\)
at finitely many initial points at finite codimension. Its later
derivatives along the flow then cost one fewer \(t\)-derivative
of \(B\).

Take the control flow with parameter \(r\), centered now at \(m\),
\(L_m x_m=0,\ L_m d_m=1\). This is a constant or analytic
recombination of the same two admissible controls using the
invertible tree matrices. Along the flow \(x_m\) and \(M_m\)
are fixed. Push (3) forward by this flow. As in N161 §4 the
transported tangent variation annihilates all the identities on the
flow, by their iterated Taylor coefficients on the original germ.
We have \(\delta q_m=0,\ \delta M_m=B\) exactly. Coordinates and
memories at other vertices have zero initial variation.

Here is a useful order rule for the tree oriented away from \(m\).
For an initial edge \(m j\), variations of coordinates on its
descendant subtree differentiated \(l\) times at \(r=0\) involve
at most the \(l\)-jets of \(B\) at \(d_m,x_j\). The same bound holds
for their memory variations and all fixed evaluation derivatives
of those memory variations. For proof subtract the current terms
at each other vertex and set
\[
      U_i=\delta M_i-K_{i0}F_i\,\delta x_i .
\]
Then \(U_i(0)=0\) and
\[
           U_i'=K_{i0}\{\delta F_i\,x_i'-F_i'\delta x_i\}.
\]
Here time derivatives are on the fixed base flow. The differentiated
ordinary root expresses \(\delta F_i\) by \(\delta q_i,U_i\) and
the undifferentiated coefficients. Hence \(l\)-jets of \(U_i\)
at zero use only coordinate variations of orders below \(l\).
At each edge the variation of (1) is (2) on the coordinate
variations plus the incidence terms
\(\sigma_{ie}(U_i(x_i,x_j)-U_i(x_i,d_i))\) and the opposite term,
where \(U_m=B\). Induction in \(l\) and inversion along the tree
give the claimed rule. In particular the leading term of
\(\delta q_j^{(l)}\), in its dependence on \(B^{(l)}(x_j)\),
is
\[
           -(\sigma_{me}/\sigma_{je})N_{je}^{-1}
                                  B^{(l)}(x_j)(L_m x_j)^l.            \tag{8}
\]
All these equations use actual analytic evaluation variables, not
higher derivatives of an unknown free input.

## 4. Non-adjacent row coincidences are impossible on a path

Suppose two first rows are proportional on a path and choose a
shortest such subpath. Its length is at least two. Its internal
rows are distinct from all others. The projected first-row
proportionality is itself an admissible identity, including under
the pushed variations. The condition is independent of the
particular tree root, so use controls at an internal vertex \(m\).

If the length is at least three, choose \(m\) so that one endpoint
\(i\) is at distance at least two along neighbor \(j\) from \(m\);
write \(h\) for the other endpoint and \(e=mj\). In varying the
identity \(\det(a_i,a_h)=0\), the term of order \(l+1\) in
\(B^{(l+1)}(x_j)\) after \(l\) differentiations by \(r\) occurs
only from \(\delta C_{je}\) on this first edge. Indeed the
opposite memory enters \(C_{je}\) by its \(t\)-derivative
\((\sigma_{me}/\sigma_{je})\partial_t B(x_m,x_j)\).
In \(\delta C_{me}\) the \(X\)-derivatives cost only lower
orders by (7). Variations of \(p_m\) have their high derivative
at \(d_m\), and the other coordinate and memory variations are
controlled by the preceding order rule.

Explicitly, write \(T_i=P_{i\leftarrow j} T_j\) for the fixed
invertible product along the remaining edges. The high term in
\(\delta a_i^{(l)}\) is
\[
 -\frac{\sigma_{me}}{\sigma_{je}}\,
    e_1^t P_{i\leftarrow j}N_{je}^{-1}
                       B^{(l+1)}(x_j)(L_m x_j)^l\,a_j .
\]
The coefficient in the determinant is nonzero as a row because
\(L_m x_j\ne0\), because the matrices are invertible, and because
\(a_j\) is not proportional to \(a_h\) by minimality.
Therefore every \(l\) gives a new independent linear constraint on
(3), using (6) and the highest derivative. Infinitely many independent
constraints cannot all vanish on the finite-codimensional subspace
of §2. Fixed zeroth \(B_X\) evaluations may be set to zero as in §3.

It remains to treat the two-edge path \(i,m,h\). By (2) its endpoint
first rows are proportional to
\[
      (\det(C_{me},p_i),-\det(p_m,p_i)),\qquad
      (\det(C_{mf},p_h),-\det(p_m,p_h))
\]
where \(e=mi,\ f=mh\). Both second coordinates are nonzero by
the adjacent independence. If \(p_i,p_h\) are not proportional,
the coincidence of these rows implies that their first coordinates
cannot both be zero **unless** the common row is precisely the
second coordinate direction in the \(m\)-frame. We examine that
possibility separately. When the common first coordinate is nonzero
after normalizing the second to 1, the variation of the row
coincidence in \(p_m\) is a nonzero covector: it is a nonzero
multiple of the difference of the covectors
\(\det(\cdot,p_i)/\det(p_m,p_i)\) and
\(\det(\cdot,p_h)/\det(p_m,p_h)\).
Here \(\delta p_m=\partial_t B(x_m,d_m)\).
By (7) and the order rule, the \(l\)-th variation identities thus
have a new nonzero coefficient at \(B^{(l+1)}(d_m)\), impossible.

If both first coordinates vanish identically, then already
\(\det(C_{me},p_i)=0\) is an admissible identity and \(C_{me}\ne0\)
by invertibility. We give the argument below for this special
case. If instead \(p_i\parallel p_h\) as germs, use the
identity \(\det(p_i,p_h)=0\). On variations the ordinary pressure
has differential \(p_{i,2}\delta d_i+\partial_t U_i(x_i,d_i)\)
at the root, since the mixed derivative vanishes. The latter term
has one less order under the flow. By (8) its \(l\)-th variation
identity has nonzero highest term at \(B^{(l)}(x_i)\), because
\(\det(p_{i,2},p_h)\ne0\), \(L_m x_i\ne0\), and the second row
of \(N_{ie}^{-1}\) is nonzero. The opposite side uses different
evaluation points. This gives the same contradiction.

In the special case just set aside, vary \(\det(C_{me},p_i)=0\).
The term of order \(l\) in \(B^{(l)}(x_i)\) in \(\delta p_i\)
is again given by (8), with nonzero determinant against \(C_{me}\).
There is no compensating term in \(\delta C_{me}\). Indeed the
coordinate coefficient of \(\delta x_i\) there is the true mixed
derivative at the edge zero, hence zero: the derivative of the
endpoint of its \(i\)-memory is included in
\(K_{i0}F_i\,\delta x_i\), and the free \(F_i(x_i)\) term disappears
on taking the \(m\) partial. The other variation at \(i\) uses only
\(\partial_t U_i\), of lower order. At \(m\) the \(B_X\) terms
are of lower order by (7), and the variation of \(F_m\) gives
only \(B(d_m)\). This proves the same contradiction for the
remaining case and completes the proof of pairwise independence.

## 5. Removing a redundant edge

Suppose a simple cycle remains. Keep only this cycle with its ordinary
marks and use one vertex \(m\) as root. Delete the edge \(e=mh\)
from the spanning tree, leaving \(j\ne h\) as the only other neighbor
of \(m\). Section 4 applied to paths gives pairwise independent
first rows on that tree. By §2 we may use (3) on a finite-codimensional
subspace, now with all rows distinct. Transport as in §3.

The variation of the deleted edge equation gives the ordinary
coordinate terms of (2), the defect at \(h\), and
\[
                       \sigma_{me}\{B(x_h)-B(d_m)\}.
\]
After \(l\) differentiations, the first two parts use at most
\(l\)-jets at \(d_m,x_j\) by the tree order rule. The last part
contains the new term
\(\sigma_{me}(L_m x_h)^l B^{(l)}(x_h)\).
This is an independent nonzero vector of coefficients for every
\(l\), by the adjacent independence and (6). It cannot vanish
with the other terms on a finite-codimensional space. The cycle
is impossible.

## Counting scope

For \(n\) vertices with one ordinary edge each, the number of edges
including ordinary edges is thus at most \(2n-1\) on a nonempty
finite system. For every subgraph the same estimate holds on its
incident vertices; subsets keeping fewer ordinary edges can simply
be enlarged. This is the strict count useful in the terminal
assignment. It does not prove that all future graphs are marked in
this way, that repeated projected germs have identical terminal
prices, or that a loss at the rim is a genuine nonextension.
The graph argument uses the true two-entry independence and the
nonremovable logarithmic singularity of the axial kernel; it does
not by itself distinguish all mixed illuminations or give a
contradiction for the original two walls.
