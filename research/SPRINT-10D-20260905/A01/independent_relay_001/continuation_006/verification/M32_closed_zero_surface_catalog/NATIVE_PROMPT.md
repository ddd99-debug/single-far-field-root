Run_id: 20260908T183654Z_07c655258969. Statement: # Finite analytic closed-zero-surface catalog and exact pair consequences

Fix \(k>0\), \(d\in S^2\), and a bounded open obstacle
\(D\subset\mathbb R^3\) with compact one-sided \(C^\infty\)
boundary and connected exterior \(G_D=\mathbb R^3\setminus\overline D\).
Its physical total field is
\[
 U_D(x)=e^{ikd\cdot x}+u_D^s(x),\qquad
 (\Delta+k^2)U_D=0\text{ in }G_D,\qquad
 U_D|_{\partial D}=0,
\]
with outgoing \(u_D^s\). The incident coefficient is exactly one.
Neither \(D\) nor its boundary is assumed connected.

Let \(\mathscr Z_D\) consist of all connected compact embedded
\(C^\infty\) surfaces without boundary \(\Sigma\subset G_D\)
such that \(U_D=0\) identically on \(\Sigma\).
Choose \(R>0\) with \(\overline D\subset B_R\) and
\(|u_D^s(x)|<1/2\) for \(|x|\ge R\). Let \(J\) count the
connected components of \(\{\Re U_D\ne0\}\) in \(G_D\)
which are contained in \(B_R\). For any \(L>R\), put
\[
 M=\#\left\{n\in\mathbb N_+^3:
                    \frac{\pi^2|n|^2}{4L^2}\le k^2\right\}.
\]

Then:

1. Every \(\Sigma\in\mathscr Z_D\) is real analytic everywhere,
   including points where \(\nabla\Re U_D=\nabla\Im U_D=0\).
2. If \(B_\Sigma\) is its bounded side, the enlargement
   \(H_\Sigma=D\cup B_\Sigma\) is a bounded one-sided
   \(C^\infty\) obstacle with connected exterior,
   strictly contains \(D\), and has the same full complex
   far field under the same \(k,d\) and coefficient-one
   incident plane. Its physical total field is
   \(U_D|_{G_{H_\Sigma}}\). The map
   \(\Sigma\mapsto H_\Sigma\) is injective.
3. One has \(J\le M\) and
   \[
                     |\mathscr Z_D|\le2^J-1\le2^M-1.
   \]
   Here \(J\) counts real nodal domains; no halving
   or complex-mode count is asserted.
4. If \(\mathscr Z_D\) is nonempty, there is \(\eta_D>0\)
   such that every surface in it has distance at least
   \(2\eta_D\) from \(\overline D\), and its individual
   outward normal map
   \((q,t)\mapsto q+t\nu_\Sigma(q)\), \(|t|<\eta_D\),
   is a diffeomorphism onto an image contained in \(G_D\).
   Tubes of different surfaces need not be disjoint.

The following consequences hold for every other bounded
one-sided \(C^\infty\) obstacle \(H\), with connected
individual exterior and the same full complex far field
under these unchanged physical assumptions. Let \(E(D,H)\)
be the unbounded component of \(G_D\cap G_H\).

5. If \(\overline D\subset H\), every connected component
   of \(\partial H\) belongs to \(\mathscr Z_D\); hence
   the whole boundary is real analytic and its components
   belong to the finite catalog. Under the weaker
   inclusion \(D\subsetneq H\), this conclusion applies
   to each connected component of \(\partial H\)
   disjoint from \(\partial D\). No classification
   of boundary components meeting \(\partial D\)
   is included in this assertion.
6. For any
   \(q\in\partial H\cap G_D\cap\partial E(D,H)\),
   the full local boundary patch of \(H\) at \(q\)
   is real analytic, including critical points.
   If an entire connected component
   \(\Sigma\subset\partial H\) lies in \(G_D\)
   and meets \(\partial E(D,H)\), it belongs
   to \(\mathscr Z_D\). Thus at most \(2^J-1\)
   different complete components of this type
   occur as \(H\) varies.
7. Suppose
   \(q\in\partial H\cap\partial D\cap\partial E(D,H)\).
   If, as an additional explicit condition,
   \(U_D\) has a Helmholtz extension to a full
   neighborhood of \(q\), agreeing with the
   original field on its exterior side, then
   the full boundary patch of \(H\) through \(q\)
   is real analytic. The existence of that
   extension is not asserted.

No equality of fields on bounded common-exterior components
is assumed or concluded. The catalog and its uniform collar
do not control arbitrary hidden boundaries which have not
been shown to be zero surfaces of \(U_D\) in \(G_D\).
Neither uniqueness of the original far-field fiber nor
a distinct admissible physical pair is asserted.

The full proof is CLOSED_ZERO_SURFACE_CATALOG.md. It uses
the explicitly stated Malgrange--Lebl analytic-set regularity
theorem with its primary locator in SOURCE_ACCESS.md, and
includes the Sobolev nodal-domain estimate, promotion,
and reconstruction arguments in full. No old verifier
verdict is a mathematical premise.
. Proof:
# A finite analytic catalog of the closed zero surfaces of one physical field

Contract A_INDEPENDENT_RELAY_V1_20260908. A-only complete
scoped author candidate, 2026-09-09. No native verification
is claimed. The original physical uniqueness question
is not asserted to be solved.

## 1. Exact physical assumptions and conclusions

Fix \(k>0\), \(d\in S^2\), and one bounded open obstacle
\(D\subset\mathbb R^3\) with compact one-sided \(C^\infty\)
boundary and connected exterior
\[
                         G_D=\mathbb R^3\setminus\overline D.
\]
Its physical total field is
\[
 U_D=p+u_D^s,\qquad p(x)=e^{ikd\cdot x},\qquad
 (\Delta+k^2)U_D=0\ \hbox{in }G_D,\qquad U_D|_{\partial D}=0,
 \tag{1.1}
\]
where \(u_D^s\) is outgoing. Standard smooth boundary
regularity makes \(U_D\) smooth up to its boundary, and
interior elliptic analyticity makes it real analytic
in \(G_D\). At infinity \(u_D^s=O(|x|^{-1})\) uniformly.
Neither the obstacle nor its boundary is assumed connected.

Let \(\mathscr Z_D\) be the collection of all connected,
compact, embedded \(C^\infty\) surfaces without boundary
\(\Sigma\subset G_D\) on which the exact complex field
\(U_D\) is identically zero.

Choose \(R>0\) large enough that
\[
       \overline D\subset B_R,\qquad
       |u_D^s(x)|<1/2\quad\hbox{for }|x|\ge R.
 \tag{1.2}
\]
Put \(v=\Re U_D\), and let \(J\) be the number of connected
components of \(\{v\ne0\}\) in \(G_D\) that are contained
in \(B_R\). For any \(L>R\), define the explicit finite count
\[
 M=\#\left\{n\in\mathbb N_+^3:
               \frac{\pi^2|n|^2}{4L^2}\le k^2\right\}.
 \tag{1.3}
\]

**Theorem.**

1. Every \(\Sigma\in\mathscr Z_D\) is real analytic at
   every point, including points where both real gradients
   of the complex field vanish.
2. Each \(\Sigma\) has a bounded side \(B_\Sigma\).
   The exact enlargement
   \[
                               H_\Sigma=D\cup B_\Sigma
   \tag{1.4}
   \]
   is an admissible smooth obstacle with connected exterior,
   strictly contains \(D\), and has the same physical far
   field for the same \(k,d,p\). Its physical total field
   is the restriction of \(U_D\) to \(G_{H_\Sigma}\).
   Moreover \(\Sigma\mapsto H_\Sigma\) is injective.
3. One has \(J\le M\) and
   \[
                            |\mathscr Z_D|\le 2^J-1\le 2^M-1.
   \tag{1.5}
   \]
   In particular this is a finite collection of complete
   real analytic zero surfaces.
4. If this collection is nonempty, there is a number
   \(\eta_D>0\) such that every surface in it has distance
   at least \(2\eta_D\) from \(\overline D\), and each
   outward normal map
   \[
                         (q,t)\longmapsto q+t\nu_\Sigma(q)
   \tag{1.6}
   \]
   is a diffeomorphism onto its image for \(|t|<\eta_D\);
   that image lies in \(G_D\). Images belonging to
   different surfaces are not asserted disjoint.

The proof below includes the finite nodal-domain estimate
and the encoding argument. It does not use a prior
finite-upper-cone verdict as a premise.

## 2. The precise analytic-regularity input

We use the Malgrange regularity theorem in its following
local form: a smooth embedded manifold lying in a real
analytic set of the same dimension is itself real analytic.
The subanalytic version is Theorem 2.1 of Jiří Lebl,
*Levi-flat hypersurfaces with real analytic boundary*,
arXiv:0710.3801v3, printed p. 4; the theorem and its proof,
and the boundary variant through Lemma 2.6, were read
in Section 2, pp. 4--6.
[Primary full text](https://arxiv.org/html/0710.3801v3#S2),
[primary PDF](https://arxiv.org/pdf/0710.3801v3).

Here only the analytic-set case for a manifold without
boundary is needed. We do not infer analyticity from
smooth one-sided PDE data or from matching Taylor jets.

To check the hypothesis at an arbitrary \(q\in\Sigma\),
take a ball with closure in \(G_D\), small enough for
the surface chart. The function
\[
                                F=|U_D|^2
 \tag{2.1}
\]
is real analytic there. It is not identically zero
on any ball in \(G_D\): otherwise interior unique
continuation would give \(U_D=0\) on connected \(G_D\),
contrary to (1.2). A nonzero real analytic function
in three variables has a zero set of dimension at
most two. For example the local analytic stratification
of its zero set cannot contain a three-dimensional
stratum, since that would be an open zero set.
Since this zero set contains the smooth two-dimensional
surface patch through \(q\), its dimension is exactly
two. It is a real analytic, hence locally subanalytic,
set. The stated theorem therefore applies at \(q\).

No nonzero gradient is assumed. Indeed the gradient
of (2.1) is zero at every point where \(U_D=0\);
this is precisely why an ordinary implicit-function
argument applied to (2.1) would be insufficient.
The analytic-set theorem includes singular points
of its defining equations. Since \(q\) was arbitrary,
the whole \(\Sigma\) is real analytic.

## 3. Exact promotion of a zero surface to a physical enlargement

We use the standard smooth separation theorem for
a connected compact embedded hypersurface in
\(\mathbb R^3\): its complement has one bounded
connected side \(B_\Sigma\) and one unbounded
connected side, with common boundary \(\Sigma\).
This applies to any genus, not just to spheres.
A compact smooth embedded hypersurface has a
two-sided tubular neighborhood.

Because \(\Sigma\subset G_D\) is compact,
\[
                         \operatorname{dist}(\Sigma,\overline D)>0.
 \tag{3.1}
\]
Choose a normal collar \(\Sigma\times(-\epsilon,\epsilon)\)
disjoint from \(\overline D\), with positive normal
coordinate on the unbounded side of \(\Sigma\).
In particular each of its two half-collars is
connected, since \(\Sigma\) is connected.

For \(H=D\cup B_\Sigma\), elementary closure identities give
\[
                   G_H=G_D\cap(\mathbb R^3\setminus\overline{B_\Sigma}).
 \tag{3.2}
\]
We prove that this set is connected without assuming
connectedness of an arbitrary pairwise common exterior.
Fix one point \(w\) in the inner half-collar; it lies
in \(G_D\cap B_\Sigma\).
For any \(x\in G_H\), connectedness and openness of
\(G_D\) give a continuous path in \(G_D\) from \(x\)
to \(w\). At the first time it reaches \(\Sigma\),
the preceding path segment is on the unbounded side
of \(\Sigma\). Points sufficiently close to that
first contact belong to the outer half-collar.
Thus \(x\) can be joined within \(G_H\) to this
outer half-collar. Since the collar is connected
and the argument holds for every \(x\in G_H\),
the set (3.2) is connected. This first-contact
argument requires no transverse-path or finite-crossing
assumption.

The original boundary and \(\Sigma\) are disjoint.
Near \(\Sigma\), \(H\) is precisely \(B_\Sigma\).
Near a point of \(\partial D\) outside
\(\overline{B_\Sigma}\), \(H\) is precisely \(D\).
Boundary points of \(D\) inside \(B_\Sigma\)
are interior points of \(H\).
Consequently
\[
             \partial H=\Sigma\ \cup\
                  \bigl(\partial D\setminus\overline{B_\Sigma}\bigr).
 \tag{3.3}
\]
The retained portion of \(\partial D\) is a union
of whole connected boundary components: each component
is connected, disjoint from \(\Sigma\), and therefore
lies on one side of that surface.
Compactness of \(\partial D\) gives only finitely
many such components. Formula (3.3) has compact,
one-sided \(C^\infty\) boundary. Hence \(H\) is
admissible in the original class.

The inner collar contains open points outside
\(\overline D\) which are included in \(H\).
Thus \(D\subsetneq H\). Since \(\Sigma\subset B_R\)
by (1.2), its bounded side lies in \(B_R\) too:
every point outside \(\overline{B_R}\) connects
to infinity without meeting \(\Sigma\).
Thus \(H\) is bounded and contained in \(B_R\).

The field \(U_D\) is defined throughout \(G_H\),
solves the same Helmholtz equation there, equals
the same coefficient-one plane plus an outgoing
field, and has zero trace on every component
in (3.3). It is smooth up to that boundary:
near \(\Sigma\) it is an interior analytic field,
and near the retained original components it has
the original boundary regularity.
Exterior Dirichlet uniqueness identifies it
with the physical total field \(U_H\).
Equivalently this restriction directly supplies
the physical solution; uniqueness follows from
the usual imaginary-flux, Rellich, and connected
interior-continuation argument for a radiating
homogeneous Dirichlet solution.
Since the fields agree outside \(B_R\), their
full complex far fields agree exactly.

Finally (3.3) implies the reconstruction identity
\[
                              \partial H_\Sigma\cap G_D=\Sigma.
 \tag{3.4}
\]
Thus two surfaces giving the same enlargement
must be identical. This proves the claimed
physical promotion and its injectivity.

## 4. A finite count of localized real nodal domains

The real field \(v=\Re U_D\) is not identically
zero on \(G_D\): along a ray in direction
orthogonal to \(d\), \(v\to1\) at infinity.
It solves \((\Delta+k^2)v=0\), and is smooth
up to \(\partial D\), with zero boundary value.

Let \(O\) be a connected component of \(\{v\ne0\}\)
in \(G_D\) contained in \(B_R\). Its sign is
constant. On the cube \(Q=(-L,L)^3\), define
\[
                  w_O=v\,1_O.
 \tag{4.1}
\]
We justify the assertions needed for spectral
counting without imposing regularity on \(\partial O\).

The zero extension of \(v\) into \(D\) is locally
Lipschitz on a neighborhood of \(\overline{B_R}\).
To see this near a smooth boundary chart, use
the boundary defining coordinate \(t\ge0\) on
the exterior. The zero trace gives \(v=t\,a\)
with \(a\) smooth up to the boundary. Its zero
extension is the product of the Lipschitz
positive part of the defining function and
a smooth extension of \(a\). A finite collection
of charts and the remaining interior compact
set provide bounded values and gradients.
This extended function is zero on \(\partial O\):
within \(G_D\) a nonzero value would have a
neighborhood in the same nodal component,
and on \(\partial D\) its trace is zero.

Suppose \(v>0\) on \(O\); otherwise replace it
by \(-v\) for this argument. For \(\epsilon>0\)
let \(w_\epsilon=(v-\epsilon)_+\) on \(O\),
extended by zero. Its support is compactly
contained in \(O\), since \(v=0\) on its
boundary and \(\overline O\subset\overline{B_R}\).
It is Lipschitz, can be approximated in \(H^1\)
by smooth compactly supported functions in \(O\),
and has weak gradient
\[
                     \nabla w_\epsilon
                        =1_{O\cap\{v>\epsilon\}}\nabla v.
 \tag{4.2}
\]
Dominated convergence of the function and its
gradient proves
\[
          w_O\in H_0^1(O),\qquad
          w_O\in H_0^1(Q),\qquad
          \nabla w_O=1_O\nabla v.
 \tag{4.3}
\]
Testing the equation by \(w_\epsilon\), using
its compactly supported approximation, gives
\[
       \int_{O\cap\{v>\epsilon\}}|\nabla v|^2
                    =k^2\int_O v(v-\epsilon)_+.
 \tag{4.4}
\]
Letting \(\epsilon\downarrow0\) proves
\[
                         \|\nabla w_O\|_2^2=k^2\|w_O\|_2^2.
 \tag{4.5}
\]
The negative-sign case is identical. Distinct
nodal components give nonzero functions
orthogonal both in \(L^2(Q)\) and in their
gradient inner product, by (4.3).

The normalized cube sine functions
\[
 \phi_n(x)=L^{-3/2}\prod_{j=1}^3
          \sin\!\left(\frac{n_j\pi(x_j+L)}{2L}\right),
 \qquad n\in\mathbb N_+^3,
 \tag{4.6}
\]
are an orthonormal basis, and for \(f\in H_0^1(Q)\)
their coefficients \(c_n\) satisfy
\[
 \|f\|_2^2=\sum_n|c_n|^2,\qquad
 \|\nabla f\|_2^2=\sum_n
                  \frac{\pi^2|n|^2}{4L^2}|c_n|^2.
 \tag{4.7}
\]
These are the Fourier Parseval identities after
odd extension in each cube coordinate, first
for smooth compactly supported functions and
then by \(H_0^1\) density.

If there were \(M+1\) such nodal components,
their span would have energy exactly \(k^2\)
times the squared norm for every combination,
by the two orthogonalities and (4.5).
Dimension counting would provide a nonzero
combination orthogonal to all \(M\) sine modes
with eigenvalue at most \(k^2\). Equation (4.7)
would give strictly greater energy for this
combination, a contradiction. This also
excludes an infinite collection by selecting
\(M+1\) members. Thus \(J\le M\).

## 5. Encoding a closed zero surface by a nonempty nodal selection

List these \(J\) localized real nodal domains
as \(O_1,\ldots,O_J\). For \(\Sigma\in\mathscr Z_D\),
put
\[
                        E_\Sigma=G_{H_\Sigma}
                                  =G_D\setminus\overline{B_\Sigma}.
 \tag{5.1}
\]
Every nodal domain of \(v\) in \(G_D\) is either
wholly contained in \(E_\Sigma\) or disjoint
from it. Indeed a path inside one nodal domain
between the two sides would meet
\(\partial_{G_D}E_\Sigma=\Sigma\), where \(v=0\).
Every disjoint domain lies inside \(B_\Sigma\),
and hence in \(B_R\). Define \(I(\Sigma)\)
to be the subset of \(\{1,\ldots,J\}\) of
these excluded domains.

This subset is nonempty. The inner collar
of \(\Sigma\) is an open subset of
\(G_D\cap B_\Sigma\). The nonzero analytic
function \(v\) cannot vanish identically
there. A point with \(v\ne0\) belongs to
a nodal domain disjoint from \(E_\Sigma\).

To prove injectivity of the encoding, for
a subset \(I\) let \(A_I\) be the union of
all real nodal domains in \(G_D\) except
the \(O_j\) with \(j\in I\). The dichotomy
just proved gives
\[
                 A_{I(\Sigma)}=E_\Sigma\cap\{v\ne0\}.
 \tag{5.2}
\]
The zero set of \(v\) has empty interior,
so this is dense in \(E_\Sigma\).
The set \(E_\Sigma\) is regular open relative
to \(G_D\). At a relative boundary point
on \(\Sigma\), its inner side is a nonempty
open subset disjoint from its closure;
no such point is in the relative interior
of that closure. Hence
\[
 E_\Sigma=
     \operatorname{int}_{G_D}
              \left(\overline{A_{I(\Sigma)}}^{\,G_D}\right).
 \tag{5.3}
\]
Thus the nodal selection determines \(E_\Sigma\).
It then determines
\(\Sigma=\partial_{G_D}E_\Sigma\).
This is an injection into the nonempty
subsets of a \(J\)-element set, giving
exactly the bound \(2^J-1\), including
the case \(J=0\), where the catalog is empty.

The missing empty subset is mathematically
important: it would encode \(E_\Sigma=G_D\)
and the unchanged obstacle \(D\), whereas
every promotion in Section 3 is strict.
This proves (1.5) without importing an
upper-cone counting theorem.

## 6. Uniform separation and individual tubular neighborhoods

Every catalog surface is compact and disjoint
from \(\overline D\), so its distance from
that closed set is positive. Each compact
smooth embedded surface has a positive
normal tubular radius. There are finitely
many catalog surfaces by Section 5.
Choose \(\eta_D>0\) less than half of
their minimum distance from \(\overline D\)
and less than each of their tubular radii.
This proves all of part 4.

The conclusion is uniform over the closed
zero surfaces of this one fixed physical
field. It is qualitative: no radius depending
only on \(k,R,J\) is asserted. Different
catalog surfaces may intersect, and the
normal tubes are not required to be disjoint.
Nothing here supplies a tube for arbitrary
hidden boundaries of other physical fields.

## 7. Consequences for exact nested and arbitrary equal-data pairs

Let \(H\) be another original admissible obstacle,
with the same complete complex far field.
Rellich uniqueness outside a common ball and
interior continuation give
\[
                       U_D=U_H\quad\hbox{on }E(D,H),
 \tag{7.1}
\]
the unbounded component of \(G_D\cap G_H\).
No equality on another component is assumed.

**Strictly separated nesting.** If
\(\overline D\subset H\), then \(G_H\subset G_D\)
and connectedness of \(G_H\) makes \(E(D,H)=G_H\).
Every point of \(\partial H\) has a neighborhood
in \(G_D\), and the zero trace and (7.1) give
\(U_D=0\) there. Every connected component
of \(\partial H\) therefore belongs to
\(\mathscr Z_D\). In particular the complete
outer boundary is real analytic, including
its critical points, and its components
belong to the finite catalog.

For mere proper inclusion \(D\subsetneq H\),
the same conclusion holds for every component
of \(\partial H\) disjoint from \(\partial D\):
such a component cannot be inside the open
set \(D\subset H\), and disjointness from
\(\partial D\) places it in \(G_D\).
This statement alone does not classify
components meeting \(\partial D\); that
classification requires the separate physical
contact theorem. It is not silently assumed
in this proof.

**Visible portions of an arbitrary competitor.**
If
\[
                         q\in\partial H\cap G_D\cap\partial E(D,H),
 \tag{7.2}
\]
choose a small one-sided boundary chart for
\(H\) whose closure lies in \(G_D\).
Its exterior half-neighborhood is connected
and meets \(E(D,H)\), so it lies wholly
in that component. Equation (7.1) and
zero boundary values of \(U_H\) give
\(U_D=0\) on the entire local boundary patch.
Section 2 proves that this patch is real
analytic at \(q\), even when its field
gradients vanish.

If an entire connected component
\(\Sigma\subset\partial H\) lies in \(G_D\)
and has at least one point exposed to
\(E(D,H)\), then the whole component is
in the catalog. To see this, take its
connected exterior collar small enough
to avoid \(\overline D\) and other boundary
components of \(H\). It lies in
\(G_D\cap G_H\). Exposure puts at least
one point of this collar in \(E(D,H)\);
connectedness puts the entire collar
there. Passing to its trace gives
\(U_D=0\) everywhere on \(\Sigma\).
Thus there are at most \(2^J-1\) distinct
complete exposed components of this type
as all competitors vary.

**A conditional crossing-extension statement.**
Suppose \(q\in\partial H\cap\partial D\cap\partial E(D,H)\),
and suppose, as an additional explicitly stated
condition, that \(U_D\) has a Helmholtz
extension \(\widetilde U_D\) to a full
neighborhood of \(q\), agreeing with it
on the exterior side. In a small boundary
box for \(H\), its exterior half is
connected. Both \(\widetilde U_D\) and
\(U_H\) solve Helmholtz there and agree
on a nonempty open piece of \(E(D,H)\).
Interior continuation makes them equal
throughout this half-box. Their boundary
trace gives \(\widetilde U_D=0\) on the
full \(H\) boundary patch through \(q\).
The extension is not the zero germ,
because of its equality with a nonzero
physical field on an open set. Section 2
therefore makes that full patch real
analytic at the crossing.

This last result isolates the exact
extension premise needed at a crossing;
it does not prove that premise.

## 8. The unclosed physical implication

These results impose real analyticity
and a finite, uniformly separated catalog
on every complete closed zero surface
of a fixed physical reference field.
This is stronger than analyticity of
one regular patch and does not require
any new restriction on the original
obstacle class.

For a general crossing competitor, a
boundary component may enter \(D\),
or its exterior collar in \(G_D\) may
belong to a bounded common-exterior
component rather than \(E(D,H)\).
In the first situation \(U_D\) is not
defined there; in the second it is
defined but its zero trace there has
not been proved. Neither situation
puts that component in \(\mathscr Z_D\).

The remaining physical arrow is therefore
precise: prove the needed common-field
extension or zero trace on those hidden
parts, or exclude the corresponding
configuration using the complete global
Dirichlet and outgoing data. The local
sectorial countertest in the companion
audit demonstrates why matching smooth
jets and rational crossing angles alone
cannot supply that arrow.

No conclusion about singleton fibers,
all hidden boundary components, or
the original full inverse-obstacle
alternative is claimed.


# Fresh complete verification boundary

Independently verify the complete exact statement and every carrying proof step, including smooth embedded hypersurface separation, connected exterior of the promotion, whole Dirichlet boundary and original coefficient-one plane, real analyticity including critical points with the primary Malgrange/Lebl theorem, localized rough nodal-domain H10 cutoff, explicit cube Parseval count J<=M, injective nonempty nodal selection giving 2^J-1, fixed-field qualitative uniform collar quantifiers, strict nested/exposed boundary consequences, and the explicitly CONDITIONAL crossing-extension implication. Read the cited original source theorem and hypotheses if needed. No earlier PASS is a premise. This is one complete substantive scoped theorem; it does not assert full original uniqueness, a counterexample, automatic crossing continuation, a uniform component bound for hidden competitors, or a parameter-only collar estimate. The separate geometry-only companion countertest is not a premise and is not included for acceptance. Original Goal remains unresolved. Report any gap rather than completing it silently.


Use AGENTS.md to verify the above proof for the statement.