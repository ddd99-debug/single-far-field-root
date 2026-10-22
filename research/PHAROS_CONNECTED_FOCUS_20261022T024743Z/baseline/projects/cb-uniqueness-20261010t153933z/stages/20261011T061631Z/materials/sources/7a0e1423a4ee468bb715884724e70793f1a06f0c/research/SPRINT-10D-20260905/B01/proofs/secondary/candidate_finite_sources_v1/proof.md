# Scope and external dependencies

This is a complete candidate obstruction for finitely many real point-source monopoles. It is not a uniqueness proof for arbitrary outgoing fields and supplies no obstacle counterexample. The wavenumber and incident direction are exactly the prescribed $k>0,d\in S^2$, with incident coefficient one.

# cited theorem cite:analytic_containment

## statement

If a $C^\infty$ embedded submanifold $Y\subset\mathbb R^n$ is contained in a subanalytic set $A\subset\mathbb R^n$ of the same dimension, then $Y$ is real analytic.

Source: *Levi-flat hypersurfaces with real analytic boundary*; `paper_id=Lebl2008_LeviFlatAnalyticBoundary`; `theorem_id=Theorem 2.1`; `arXiv id=0710.3801v3`; https://arxiv.org/pdf/0710.3801. The downloaded definitions and proof of Theorem 2.1 were read.

## applicability

Embedded submanifolds are used locally and need not be closed in the ambient open set. A real analytic zero set is subanalytic. Below a nonzero real analytic scalar function has a zero set of dimension at most two in three-dimensional space; a contained smooth surface gives the reverse inequality locally. Thus the dimensions agree. This theorem is used only where the explicit field is analytic on both sides of the candidate surface; no analytic continuation through an unknown physical obstacle is assumed.

# cited theorem cite:ax_schanuel_rank

## statement

Let $f_1,\ldots,f_n\in\mathbb C[[t_1,\ldots,t_m]]$ be power series linearly independent over $\mathbb Q$ modulo the constant series. Write $e(f)=\exp(2\pi i f)$. Then
\[
\operatorname{trdeg}_{\mathbb C}
\mathbb C(f_1,\ldots,f_n,e(f_1),\ldots,e(f_n))
\ge n+\operatorname{rank}\left(\frac{\partial f_i}{\partial t_j}\right).
\tag{AS}
\]
The rank is computed in the fraction field of the power-series ring.

Source with a primary alternate proof: *Ax-Schanuel and o-minimality*; `paper_id=Tsimerman2013_AxSchanuel`; `theorem_id=Theorem 1.1` (equivalent formulations 1.2--1.3 and their proof in Section 2); `arXiv id`: none identified; https://www.math.utoronto.ca/~jacobt/ASsketch.pdf. The entire downloaded four-page proof was read. Original attribution: James Ax, *On Schanuel's conjectures*, Annals of Mathematics 93 (1971), 252--268; `paper_id=Ax1971_OnSchanuel`; `theorem_id=Theorem 3`; `arXiv id`: not applicable; DOI 10.2307/1970774. The original Ax PDF was not obtained, so it is the primary alternate proof that was read. The rank statement is also recorded in arXiv:2403.09304, Theorem 2.10, with that original attribution.

## applicability

All applications use convergent holomorphic germs, hence power series. Independence modulo constants means that no nonzero rational combination is constant. The functions inserted into (AS) are $k\phi/(2\pi)$, so that its exponential is exactly $e^{ik\phi}$. Transcendence degree is field-theoretic; the Jacobian rank is local complex analytic dimension. No arithmetic Schanuel conjecture is used.

# lemma lem:distance_cover_and_independence

## statement

For distinct real points $a_1,\ldots,a_N\in\mathbb R^3$, put
\[
Q_j(x)=\sum_{\ell=1}^3(x_\ell-a_{j,\ell})^2,
\qquad L=\mathbb C(x_1,x_2,x_3)(r_1,\ldots,r_N),
\qquad r_j^2=Q_j(x).
\]
This is the function field of an irreducible three-dimensional algebraic finite cover $X$ of $\mathbb C^3$. Away from the branch quadrics, the projection is locally biholomorphic. Put $z=x\cdot d$. The $N+1$ functions $z,r_1,\ldots,r_N$ are linearly independent over $\mathbb Q$ modulo constants in $L$.

If a two-dimensional complex analytic surface germ $M\subset X$ is Zariski dense in $X$, restriction injects $L$ into its meromorphic germs. For
\[
K=\mathbb C(z,r_1,\ldots,r_N),\qquad t=\operatorname{trdeg}_{\mathbb C}K,
\]
the restricted phase map has generic Jacobian rank at least $t-1$.

## proof

Each $Q_j$ is irreducible over $\mathbb C$: its quadratic homogeneous part has rank three, whereas a product of two affine linear polynomials has quadratic rank at most two. The polynomials are distinct and nonassociate, since their quadratic parts coincide and their linear parts determine the centers. Their classes are independent modulo squares in $\mathbb C(x)^\times$: a nonempty product of distinct $Q_j$ has odd valuation at each of its corresponding prime divisors and cannot be a square. The resulting multiquadratic extension has degree $2^N$ and independent sign automorphisms $r_j\mapsto-r_j$. Equivalently the equations $r_j^2=Q_j$ give the irreducible finite cover, with the asserted dimension and unramified local charts where all $r_j\ne0$.

If $q_0z+\sum q_jr_j=c$, apply the automorphism changing only the sign of $r_j$ and subtract. It gives $2q_jr_j=0$, so every $q_j=0$ for $j\ge1$. Since $z$ is nonconstant, $q_0=0$ as well. This proves even complex-linear independence modulo constants, and in particular the required rational independence.

A nonzero rational function on $X$ cannot vanish identically on a Zariski-dense germ. Hence restriction is injective wherever the rational expression is defined. In characteristic zero the generic differential rank of the rational map
$\Phi=(z,r_1,\ldots,r_N)$ equals $t$: choose a transcendence basis among its coordinate functions, whose differentials are generically independent, and differentiate the algebraic equations of the remaining coordinates to get the reverse rank bound. Thus rank $t$ holds on a nonempty Zariski-open subset of the smooth part of $X$. A dense $M$ meets that subset. At such a point its tangent plane has codimension one in the three-dimensional tangent space of $X$. Restricting a linear map of rank $t$ to a codimension-one subspace lowers the rank by at most one. This gives the last assertion for the germs and their Jacobian matrix.

# lemma lem:two_independent_laurent_relations

## statement

Let $K$ be a characteristic-zero field, $N\ge2$, and $a_j,b_j\in K^\times$. If nonzero elements $E_0,\ldots,E_N$ in a field extension satisfy
\[
E_0+\sum_{j=1}^N a_jE_j=0,
\qquad E_0^{-1}+\sum_{j=1}^N b_jE_j^{-1}=0,
\tag{1}
\]
then
\[
\operatorname{trdeg}_K K(E_0,\ldots,E_N)\le N-1.
\]

## proof

Eliminate $E_0$ using the first identity. The second gives a rational relation in the remaining $N$ elements, obtained from the formal rational function
\[
-\frac1{\sum_{j=1}^N a_jT_j}
+\sum_{j=1}^N\frac{b_j}{T_j}.
\tag{2}
\]
This function is not identically zero. Regard it as a function of $T_1$ over $K(T_2,\ldots,T_N)$. The sum $A=\sum_{j=2}^N a_jT_j$ is nonzero. The first term is regular at $T_1=0$, while the second sum has the nonzero pole $b_1/T_1$ there. Thus clearing denominators in (2) gives a nonzero polynomial relation in $E_1,\ldots,E_N$. The actual denominators are nonzero by (1) and the hypotheses. Their transcendence degree is at most $N-1$, and $E_0$ already belongs to their field.

# lemma lem:algebraic_exponential_relation_matches_a_phase

## statement

Let $Y$ be an irreducible complex algebraic surface, with rational functions $\phi_0,\ldots,\phi_N$ and $A_0,\ldots,A_N$, where $A_0\ne0$. Suppose on a nonempty analytic open subset of its smooth part, away from poles,
\[
\sum_{j=0}^N A_j e^{ik\phi_j}=0.
\tag{3}
\]
Then $\phi_j-\phi_0$ is constant in $\mathbb C(Y)$ for at least one $j\ge1$ with $A_j\ne0$.

## proof

Discard identically zero coefficients. Suppose, for contradiction, that every difference $\phi_j-\phi_0$, $j\ge1$, is nonconstant. Their differentials are then nonzero on a common nonempty Zariski-open set in characteristic zero. Choose a point of the analytic open subset in this set, away from every coefficient zero and pole. Choose a tangent vector on which all these finitely many differentials are nonzero. A generic affine hyperplane section through this point, in an affine embedding, has an irreducible algebraic curve component $\Gamma$ smooth at the point with this tangent line. Thus all the differences remain nonconstant on $\Gamma$, and the restricted coefficients remain nonzero rational functions. Restrict (3) to its curve germ.

Choose a rational basis $g_1,\ldots,g_s$ for the span modulo constants of the finitely many restricted functions $k\phi_j/(2\pi)$, and divide all basis functions by a common positive integer so that
\[
\frac{k\phi_j}{2\pi}=c_j+\sum_{\ell=1}^s n_{j\ell}g_\ell,
\qquad c_j\in\mathbb C,\quad n_{j\ell}\in\mathbb Z.
\]
Here the basis functions are rational functions on $\Gamma$; $s\ge1$ because the displayed differences are nonconstant. They are rationally independent modulo constants and their one-variable Jacobian has rank one. Theorem (AS) gives
\[
\operatorname{trdeg}_{\mathbb C}
\mathbb C(g_1,\ldots,g_s,e(g_1),\ldots,e(g_s))\ge s+1.
\]
The field $\mathbb C(g_1,\ldots,g_s)$ has transcendence degree one. Thus its $s$ exponential elements are algebraically independent over it. The curve function field $\mathbb C(\Gamma)$ is a finite algebraic extension of that subfield: it is finitely generated of transcendence degree one and contains a nonconstant basis function. Algebraic independence remains true after an algebraic extension of the coefficient field. Consequently $e(g_1),\ldots,e(g_s)$ are algebraically independent over $\mathbb C(\Gamma)$.

Equation (3) now becomes a Laurent-polynomial relation in these independent elements. The monomial belonging to $\phi_0$ is distinct from every other monomial, since each $\phi_j-\phi_0$ remains nonconstant on $\Gamma$. Its coefficient is $A_0e^{2\pi i c_0}\ne0$. This is impossible. Hence the required constant difference exists on $Y$.

# lemma lem:compact_zero_surface_forces_algebraicity

## statement

Let $N\ge2$, let $a_j$ be distinct real centers and $C_j\in\mathbb C^\times$. Write $r_j(x)=|x-a_j|$ for real $x$ off those centers. If a connected compact embedded smooth surface without boundary $S$, disjoint from the centers, satisfies
\[
e^{ikz}+\sum_{j=1}^N C_j\frac{e^{ikr_j}}{r_j}=0
\quad\hbox{on }S,
\tag{4}
\]
then $S$ has a real analytic patch whose lift to the distance cover is an analytic open subset of an irreducible complex algebraic surface in $X$.

## proof

The real part of the left side of (4) is real analytic off the finite set of centers and is not identically zero on any nonempty open set. Indeed that complement is connected, analytic unique continuation applies, and along large points $x=sd$ the outgoing sum is $O(1/s)$ while $\cos(ks)$ takes the value one along an unbounded sequence. Near each point of $S$, the real zero set is therefore a subanalytic set of dimension two containing its smooth surface patch. The analytic-containment theorem makes $S$ real analytic.

Complexify a small real analytic surface chart to a complex surface germ $M$ in $\mathbb C^3$. Every positive distance branch extends holomorphically near that chart and lifts $M$ into $X$ away from the branch quadrics. Both (4) and its real conjugate extend as holomorphic identities there. Set
\[
E_0=e^{ikz},\qquad E_j=e^{ikr_j}.
\]
The two identities have precisely the form (1), with $a_j=C_j/r_j$ and $b_j=\overline{C_j}/r_j$.

Let $Y$ be the Zariski closure of the lifted irreducible germ. Its dimension is at least two and at most three. Suppose it is three. Then $Y=X$ and the germ is Zariski dense. Use $K,t$ from the distance-cover lemma, now embedded in the meromorphic germ field. The Laurent-relations lemma gives
\[
\operatorname{trdeg}_{\mathbb C} K(E_0,\ldots,E_N)
\le t+N-1. \tag{5}
\]
The $N+1$ phases $kz/(2\pi),kr_1/(2\pi),\ldots,kr_N/(2\pi)$ are rationally independent modulo constants on this germ. Their Jacobian rank is at least $t-1$. Theorem (AS) gives instead
\[
\operatorname{trdeg}_{\mathbb C} K(E_0,\ldots,E_N)
\ge (N+1)+(t-1)=t+N, \tag{6}
\]
a contradiction.

Thus $\dim Y=2$. The germ is dense in $Y$ and meets its smooth locus. At such a point, inclusion of complex manifolds of the same dimension makes it analytically open in $Y$. Shrinking to that patch proves the statement. All occurrences of Zariski density concern this explicit finite algebraic cover; no algebraicity of an arbitrary physical scattering solution has been inferred.

# lemma lem:no_compact_parabolic_phase_surface

## statement

For a real center $a$ and a real constant $c$, the level set
\[
|x-a|-x\cdot d=c
\]
contains no nonempty compact embedded two-dimensional $C^1$ manifold without boundary.

## proof

Let $y=x-a$, $s=y\cdot d$, and $\rho=|y-sd|$. Put $\beta=c+a\cdot d$. Then the equation is $\sqrt{\rho^2+s^2}-s=\beta$. If $\beta<0$ the set is empty. If $\beta=0$ it is the ray $y=sd$, $s\ge0$, which has no two-dimensional submanifold. If $\beta>0$, it is exactly the paraboloid
\[
s=\frac{\rho^2-\beta^2}{2\beta},
\]
a smooth graph over the whole plane $d^\perp$. An embedded surface of the same dimension contained in this graph is relatively open by the inverse function theorem in local charts. If compact it is relatively closed. A nonempty such surface would therefore be the entire connected paraboloid, which is not compact. This is a contradiction.

# proposition prop:finite_real_monopoles_cannot_support_a_boundary

## statement

Fix exactly the prescribed real $k>0$ and $d\in S^2$. Let $a_1,\ldots,a_N\in\mathbb R^3$ be any finite collection of centers and $C_1,\ldots,C_N\in\mathbb C$ any coefficients. The field
\[
U(x)=e^{ikx\cdot d}+\sum_{j=1}^N C_j\frac{e^{ik|x-a_j|}}{|x-a_j|}
\]
has no nonempty compact embedded $C^\infty$ two-dimensional manifold without boundary in its zero set away from the centers.

Consequently a finite collection of outgoing real point-source monopoles cannot provide even one smooth compact sound-soft obstacle boundary for the exact coefficient-one incident plane wave, and cannot yield alternative B by choosing two such boundaries. This theorem does not constrain arbitrary infinite expansions or distributed outgoing sources and is not alternative A.

## proof

Combine coincident centers and discard zero resulting coefficients. If none remain, the plane wave never vanishes. If exactly one remains, taking moduli on a putative surface gives $r=|C|$. On this sphere the outgoing term is constant, so (4) makes $e^{ikz}$ constant on the surface. A connected component has $z$ constant, because $k>0$ and a continuous function with values in a discrete level set is constant. The intersection of a sphere with a plane has dimension at most one, a contradiction.

Suppose at least two centers remain, and take a connected component $S$ of a putative compact smooth zero surface. The preceding algebraicity lemma gives a lifted analytic patch open in an irreducible algebraic surface $Y\subset X$. On it, equation (4) is an exponential relation of rational functions on $Y$, with plane-phase coefficient one and all $C_j/r_j$ nonzero. Lemma lem:algebraic_exponential_relation_matches_a_phase gives an index $j$ such that $r_j-z$ is constant on $Y$. Hence it is constant on a nonempty open real patch of $S$.

The full connected surface $S$ is real analytic by the same analytic-containment argument. The function $r_j-z$ is real analytic on a neighborhood of $S$, since the real center is disjoint from it. The identity principle on a connected real analytic manifold makes $r_j-z$ constant on all of $S$. Its constant is real. Lemma lem:no_compact_parabolic_phase_surface rules out such a compact surface. This completes the proof.

Each summand is an outgoing Helmholtz monopole at the original wavenumber, and its far field in a common normalization is its constant coefficient times $e^{-ik\widehat x\cdot a_j}$. The obstruction uses the exact functions and exact target plane wave; no finite numerical matching or change of incident illumination is involved.


---

# Extension to finitely many outgoing multipoles at finitely many real centers

The complete cited results and proofs in multicenter_monopole_obstruction.md precede this extension in the combined candidate. In particular, the rank form of Ax--Schanuel, its exact source and hypothesis mapping, the distance-cover lemma, the Laurent-relations lemma, algebraic exponential phase matching, and the parabolic-level obstruction are included in full. No conclusion about infinite outgoing expansions is claimed.

# lemma lem:finite_derivatives_have_finite_angular_amplitudes

## statement

For a real center $a$, put $r=|x-a|$ and $\omega=(x-a)/r$. Every finite linear combination of Cartesian derivatives of $e^{ikr}/r$ has the form $e^{ikr}A(x,r)$, where
\[
A(x,r)=\sum_{n=1}^{M} r^{-n}P_n(\omega)
\tag{7}
\]
for finitely many complex polynomials $P_n$. In particular, $A$ is rational on the distance cover and is $O(r^{-1})$ uniformly in real directions. The same holds for its coefficientwise conjugate on the real branch.

If $a$ lies on a line parallel to $d$, averaging such an amplitude over rotations around that line gives an amplitude rational in $z=x\cdot d$, $\rho^2$ (squared distance to the line), and $r$. Its uniform decay is preserved.

## proof

The zeroth derivative has this form. For an ambient coordinate index $j$, direct differentiation gives
\[
\partial_{x_j}\big(e^{ikr}r^{-n}P(\omega)\big)
=e^{ikr}\left[
ik\omega_jr^{-n}P(\omega)
+r^{-n-1}\left(-n\omega_jP(\omega)
+\nabla P(\omega)\cdot(e_j-\omega_j\omega)\right)
\right].
\]
The expression in parentheses is a polynomial in $\omega$. Induction proves (7) and its decay, since every polynomial is bounded on the real unit sphere. Rationality follows from $\omega=(x-a)/r$.

For the averaging assertion choose coordinates $(X,Y,Z)$ relative to the line, with $Z$ its axial coordinate. The distance $r$ is invariant under these rotations. Expand each polynomial numerator into monomials in $X,Y,Z$. Averaging a monomial in $X,Y$ around its circle gives zero if its total degree is odd, and a constant times $(X^2+Y^2)^{q}$ if the total degree is $2q$. Thus the average is polynomial in $\rho^2=X^2+Y^2$ and $Z$, with the same distance denominators. An affine shift between $Z$ and $z$ only changes constant coefficients. Averaging also preserves the uniform $O(r^{-1})$ bound.

# lemma lem:rank_of_the_distance_phase_map

## statement

For finitely many distinct real centers the map $\Phi=(z,r_1,\ldots,r_N)$ on the distance cover has generic rank three unless all centers lie on a single affine line parallel to $d$. In that exceptional case its generic rank is two. Away from that line, its kernel is the line spanned by the infinitesimal rotation vector field about it.

## proof

The squared distances give
\[
r_j^2-r_1^2=-2(a_j-a_1)\cdot x+|a_j|^2-|a_1|^2.
\]
If some $a_j-a_1$ is not parallel to $d$, the two independent linear functions $z$ and $(a_j-a_1)\cdot x$, together with $Q_1(x)$, have independent differentials on a nonempty Zariski-open set: the gradient $2(x-a_1)$ of $Q_1$ does not generically lie in the span of the two fixed independent linear gradients. These three functions belong to the phase field. Its rank is therefore three.

If all centers lie on a line $\ell$ parallel to $d$, choose perpendicular coordinates $(X,Y)$ measured from that line. Each distance satisfies
\[
r_j^2=\rho^2+(z-a_j\cdot d)^2,\qquad \rho^2=X^2+Y^2.
\]
Thus the phase field has generic rank two, attained by $z$ and $\rho^2$. Off the complex critical locus, and in particular at every real point off the axis, its kernel is spanned by
\[
\mathcal X=-Y\partial_X+X\partial_Y.
\]
This is exactly the infinitesimal rotation field around $\ell$.

# lemma lem:nonalgebraic_rank_one_surface_is_rotation_invariant

## statement

Suppose $S$ is a connected compact real analytic embedded surface, its lifted complexification is Zariski dense in the three-dimensional distance cover, all centers lie on a line $\ell$ parallel to $d$, and the restricted phase map has generic rank at most one. Then $S$ is invariant under every rotation around $\ell$.

## proof

Density lets us work on a real patch off the axis and the proper algebraic exceptional sets. To justify the real choice, a polynomial or rational function vanishing on an open real patch would vanish on its complexification, contradicting density unless it were identically zero. At a generic point the ambient phase map has rank two, so restriction to the tangent plane has rank at least one and hence exactly one. Its one-dimensional kernel equals the ambient kernel, which is spanned by $\mathcal X$. Thus this real vector field is tangent to $S$ on a nonempty open patch.

Tangency extends to all of connected $S$ by the real analytic identity principle: in analytic surface charts the normal component of $\mathcal X$ is an analytic section, and a section zero on an open patch is zero throughout the connected analytic manifold. At axis points the vector field is zero anyway. The restriction of this smooth vector field to compact $S$ has a flow for all real times. Uniqueness of the ambient ordinary differential equation identifies it with the usual rotation flow. Hence all rotations preserve $S$.

# lemma lem:finite_angular_sources_force_algebraicity

## statement

Let $a_1,\ldots,a_N$ be distinct real centers, and let each nonzero $A_j(x,r_j)$ have the finite angular form (7). If
\[
U(x)=e^{ikz}+\sum_{j=1}^N e^{ikr_j}A_j(x,r_j)
\tag{8}
\]
vanishes on a connected compact embedded smooth surface without boundary, disjoint from the centers, then a complexified surface patch is analytically open in an irreducible algebraic surface in the distance cover.

## proof

As in the preceding monopole proof, the real part of $U$ is a nonzero real analytic function on the connected complement of the centers: its outgoing amplitudes are $O(1/|x|)$, while its plane part has real value one along an unbounded axial sequence. The cited analytic-containment theorem makes the whole surface $S$ real analytic.

Let $M$ be a lifted irreducible complexification germ. Suppose for contradiction that its Zariski closure is the whole three-dimensional distance cover $X$. Then its meromorphic germs contain an injected copy of the full function field $L$, of transcendence degree three. None of the nonzero rational amplitudes can restrict to zero identically. Complexification of the zero identity and its real conjugate gives
\[
E_0+\sum A_jE_j=0,\qquad E_0^{-1}+\sum B_jE_j^{-1}=0,
\tag{9}
\]
where $B_j$ denotes coefficientwise conjugation of the rational amplitude and $E_0=e^{ikz},E_j=e^{ikr_j}$. Each $B_j$ is nonzero in $L$.

If $N=1$, elimination gives $A_1B_1=1$ on $M$. This is a nontrivial algebraic relation on $X$: on the real branch $A_1B_1=|A_1|^2\to0$ at infinity, so $A_1B_1-1$ is not the zero rational function. Density is contradicted. The case $N=0$ would be the nonvanishing plane wave alone.

For $N\ge2$, the Laurent-relations lemma over the coefficient field $L$ gives
\[
\operatorname{trdeg}_{\mathbb C}L(E_0,\ldots,E_N)\le3+N-1=N+2.
\tag{10}
\]
The phases remain rationally independent modulo constants, by the distance-cover lemma and density. Applying the cited Ax rank theorem to them shows that the subfield $\mathbb C(z,r_1,\ldots,r_N,E_0,\ldots,E_N)$ has transcendence degree at least $N+1+q$, where $q$ is their restricted Jacobian rank. Since this is a subfield of that in (10), we must have $q\le1$.

If the centers do not all lie on one line parallel to $d$, their ambient phase map has rank three. Its restriction to a tangent plane has rank at least two, contradicting $q\le1$. We are left with aligned centers and rank one. The preceding lemma makes the full real surface rotation invariant around that line.

Average the zero identity (8) over these complete rotation orbits. The plane wave and all the distances are invariant, so
\[
e^{ikz}+\sum_j e^{ikr_j}\widetilde A_j=0\quad\hbox{on }S.
\tag{11}
\]
The averaged amplitudes are rational in $z,\rho^2,r_j$. Discard averages that are identically zero as rational functions. If none remain, (11) is impossible. If exactly one remains, the preceding modulus argument contradicts density, because its real decay is preserved.

Suppose $J\ge2$ averaged centers remain. Write $K'=\mathbb C(z,r_j:\ j\hbox{ retained})$. The squared distance of any retained center expresses $\rho^2$ in this field, so all $\widetilde A_j$ and their coefficientwise conjugates lie in $K'$. This field has transcendence degree two. The nonzero averages stay nonzero on $M$ by density. Equation (11) and its conjugate, continued to the complexified patch, give two Laurent relations over $K'$, and hence
\[
\operatorname{trdeg}_{\mathbb C}K'(E_0,E_j:\ j\hbox{ retained})\le2+J-1=J+1.
\]
The retained $J+1$ phases are still rationally independent modulo constants. Their ambient rank is two and their restricted rank is at least one, by the same codimension-one argument on the dense surface. The cited Ax theorem gives the contradictory lower bound $J+2$.

Every case contradicts three-dimensional Zariski closure. Its dimension is therefore two. Meeting the smooth locus and comparing dimensions, exactly as in the full monopole proof, gives an algebraic surface containing the lifted patch as an analytic open subset.

# theorem thm:no_finite_real_point_source_multipoles

## statement

Fix exactly the prescribed real $k>0,d\in S^2$. Let $a_1,\ldots,a_N\in\mathbb R^3$ be finitely many centers. For each center choose a finite set of multi-indices $\alpha\in\mathbb N^3$ and complex constants $c_{j,\alpha}$. Then
\[
U(x)=e^{ikx\cdot d}+
\sum_{j=1}^N\sum_\alpha c_{j,\alpha}
\partial_x^\alpha\left(\frac{e^{ik|x-a_j|}}{|x-a_j|}\right)
\]
has no nonempty compact embedded $C^\infty$ two-dimensional manifold without boundary in its zero set away from its centers.

Thus no finite collection of outgoing real point-source multipoles can support a smooth compact sound-soft obstacle boundary for the required coefficient-one incident plane wave. This is an exact obstruction to that entire finite-source class, not universal fixed-incidence uniqueness and not a counterexample. Infinite expansions and general distributed sources remain outside the statement.

## proof

Combine coincident centers, write each group using the finite-angular-amplitude lemma, and discard groups whose amplitude is identically zero. If all groups vanish, the plane wave never vanishes. Otherwise suppose a compact smooth zero surface exists and choose a connected component $S$.

The preceding lemma produces an algebraic surface $Y$ containing an analytic open lifted patch. On $Y$, all amplitudes and all phases $z,r_j$ are rational functions. The zero trace is therefore an algebraic-function exponential relation with plane coefficient one. The full phase-matching lemma proved earlier applies, including its curve reduction and exact Ax-Schanuel hypotheses. It supplies an index $j$ for which $r_j-z$ is constant on $Y$ and hence on an open real patch of $S$.

The surface is real analytic, and this identity extends over its connected component by the analytic identity principle. Since $r_j$ is the positive real distance on $S$, the constant is real. The already proved parabolic-level lemma excludes a compact boundaryless surface in this level set. This contradiction proves the theorem.

Every displayed differentiated kernel solves the homogeneous Helmholtz equation away from its real center and obeys the outgoing Sommerfeld condition; its finite-amplitude derivative formula proves the required uniform asymptotics. The target input is unchanged throughout the argument.
