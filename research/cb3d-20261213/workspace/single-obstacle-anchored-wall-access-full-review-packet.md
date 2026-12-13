# Local access to a physical sound-soft wall from one anchored energy estimate

## Statement

For an arbitrary fixed original obstacle the three propositions and every quantified assertion below hold with the displayed constants and hypotheses. In particular the localized energy bound forces contact of the actual wall with the unbounded nonzero component. Under the stated convergence the same contact occurs near protruding material points. The proof and complete geometric constructions follow.

## Proof

Let \(D\) be any original smooth sound-soft obstacle of arbitrary topology, with connected exterior, at a prescribed \(k>0\) and coefficient-one plane \(p=e^{ikd\cdot x}\). Extend its physical total \(U=p+s\) by zero through \(\bar D\). Write \(O\) for the unbounded component of \(\{U\ne0\}\) and
\[
                   P_D=\partial D\cap\overline O .
\]
The Sommerfeld expansion puts a whole exterior neighborhood of infinity in \(O\). If \(P_D\ne\varnothing\), no strictly enclosing original body shares this column. Indeed on the exterior of such an enclosing body the fields agree by Rellich, and the physical field of \(D\) vanishes on its whole outer wall. That wall separates \(\bar D\) from \(O\).

## A test for a single fixed obstacle

Choose a bounded connected Lipschitz domain \(T\), an anchor ball \(A\Subset T\cap O\), and an actual material point \(x_*\in\bar D\) with \(B_r(x_*)\Subset T\). The anchor may be chosen in a far-field region whose nonzero connection to infinity is known. Fix a solution \(V\) of \((\Delta+k^2)V=0\) in a neighborhood of \(\bar T\), nonzero everywhere on \(\bar T\). The originally incident \(p\) is always an admissible choice. Let \(L=\operatorname{diam} T\) and use any constant \(C_{T,A}\) in the anchored Poincaré inequality
\[
 \|f\|_{L^2(T)}
    \le C_{T,A}\bigl(\|f\|_{L^2(A)}+L\|\nabla f\|_{L^2(T)}\bigr),
                 \qquad f\in H^1(T;\mathbb C).
\]
The usual Poincaré inequality about the mean implies this estimate, by bounding the mean using its values on \(A\). Define the measured relative energy
\[
 E_{T,A}(U,V)=\|U/V-1\|_{L^2(A)}+L\|\nabla(U/V)\|_{L^2(T)}.
\]
The true field of the specified reference is available from that reference's forward problem or from its one exact column by continuation through its own fluid.

**Theorem 1.** If
\[
  \frac{24}{\sqrt3\,\pi^{3/2}}\, C_{T,A} e^{kr} r^{-3/2}
                \|V\|_{L^\infty(T)}E_{T,A}(U,V)< |V(x_*)|,           \tag{1}
\]
then \(P_D\cap B_r(x_*)\ne\varnothing\). The test only requires certified membership in \(O\) on the anchor ball. In particular it applies unchanged at an isolated frequency of the exterior nodal-sheet discriminant.

**Proof.** The visible field \(v=\mathbf1_O U\) belongs to \(H^1_{\rm loc}(\mathbb R^3)\), with \(\nabla v=\mathbf1_O\nabla U\) almost everywhere. The same assertion holds for \(w=U-v\). One justification for each real quadrature is to truncate its positive and negative parts a distance \(\epsilon\) above zero on the selected components, multiply by a compact cutoff, and pass to the \(H^1\) limit. Continuity and the physical Dirichlet trace give zero boundary values on every selected component. For a compact support the truncated pieces are away from its boundary, and have their ordinary zero extensions.

Both \(U/V-1\) and \(v/V-1\) have the same anchor values. Their gradient norms are bounded by \(\|\nabla(U/V)\|_{L^2(T)}\), since on \(O\) the quotients coincide and off \(O\) the gradient of \(v/V\) is zero almost everywhere. Thus
\[
 \|U-V\|_{L^2(T)}\le C_{T,A}\|V\|_\infty E_{T,A},\qquad
 \|w\|_{L^2(T)}\le 2C_{T,A}\|V\|_\infty E_{T,A}.                  \tag{2}
\]

Suppose that \(P_D\) misses \(B=B_r(x_*)\). Choose the real quadrature with phase \(\beta\) so that \(V_\beta(x_*)=\Re(e^{-i\beta}V(x_*))=|V(x_*)|\), and set \(u=\Re(e^{-i\beta}U)\), \(w_\beta=\Re(e^{-i\beta}w)\). On \(B\) the following inequality holds for Radon measures, with \(L_k=\Delta+k^2\),
\[
                         |L_k u|\ \le\ L_k|w_\beta|.                 \tag{3}
\]
For completeness, \(L_k|w_\beta|\ge0\) on all of space. In the open retained fluid regions this is the ordinary absolute-value subsolution inequality. Across their zero boundary it follows by approximating the positive and negative parts with the zero-extended positive thresholds \((\pm w_\beta-\epsilon)_+\). In their positivity sets the Helmholtz residual is \(-k^2\epsilon\), while their level-boundary measure is nonnegative; use regular interior threshold values and local limits. Equivalently apply the standard positive-part truncations in the variational Dirichlet equation on the union of retained fluid components. The two positive parts are continuous across the zero boundary. The distribution \(L_k u\) is supported on the actual smooth wall and equals its signed quadrature conormal there. Every point of that wall in \(B\) has a neighborhood disjoint from \(\bar O\) under the supposition, so \(w_\beta=u\) in that neighborhood. The surface part of \(L_k|u|\) there dominates the absolute conormal. This follows by Kato truncation from each side or directly by the one-sided expansion \(u(y+t\nu)=t\partial_\nu u(y)+O(t^2)\). At a zero of the conormal the claimed domination of its density is automatic. This proves (3) on \(B\).

The continuous function \(g=|w_\beta|-(u-V_\beta)\) satisfies \(L_kg\ge0\). Its four-dimensional lift \(e^{kt}g(x)\) is subharmonic in \(B\times\mathbb R\). The ball mean at \((x_*,0)\) and Cauchy–Schwarz give
\[
 |V(x_*)|=g(x_*)\le
       \frac{8e^{kr}}{\sqrt3\,\pi^{3/2}r^{3/2}}
       \bigl(\|w\|_{L^2(B)}+\|U-V\|_{L^2(B)}\bigr).               \tag{4}
\]
Here \(x_*\in\bar D\), so \(u(x_*)=w_\beta(x_*)=0\); the constant is \(2|B_1^3|^{1/2}/|B_1^4|\). One can first apply the mean on balls of radius less than \(r\) and then pass to the limit. Equations (2)–(4) contradict (1).

## Where the accessible part of a changing wall must converge

**Theorem 2.** Let smooth original \(D_n\) lie in a common housing and let \(k_n\to k>0\), \(d_n\to d\). Suppose their zero-extended physical totals converge in \(L^2_{\rm loc}\) with locally bounded \(H^1\) norms to the zero-extended total \(U_0\) of a fixed smooth reference \(D_0\). Suppose the fields are nonzero throughout a common exterior neighborhood of infinity. These hypotheses hold under ordinary variational Mosco convergence of the enclosed Dirichlet spaces to that reference. Write \(O_0\) for its unbounded nonzero component and \(P_n=\partial D_n\cap\overline{O_n}\). For every compact \(K\Subset O_0\) and every \(\delta>0\),
\[
  \bar D_n\cap K\ \subset\ \{x:\operatorname{dist}(x,P_n)<\delta\}
                           \quad\hbox{for every sufficiently large }n. \tag{5}
\]
In particular any actual material points tending to an \(x\in O_0\) force actual wall access to every neighborhood of \(x\) for all sufficiently large indices. The topology of the changing walls, size of their accessible portion, and connectedness of \(\{U_0\ne0\}\) outside \(O_0\) need no assumptions.

**Proof.** Write \(v_n=\mathbf1_{O_n}U_n\). The gradient splitting used above makes \(v_n\) locally bounded in \(H^1\). On each subsequence we may extract a further subsequence convergent in local \(L^2\) and almost everywhere to \(v\), simultaneously with the almost everywhere convergence of \(U_n\). At each point of convergence \(v\) is either zero or \(U_0\). On \(O_0\), \(v/U_0\) is locally in \(H^1\) and is \(0\) or \(1\) almost everywhere. Differentiation of its idempotence gives zero weak gradient. As it equals one on the common far neighborhood, connectedness gives \(v=U_0\) on \(O_0\). Therefore \(w_n=U_n-v_n\to0\) in local \(L^2(O_0)\) along the full sequence.

If (5) failed, choose a subsequence \(x_n\in\bar D_n\cap K\) at distance at least \(\delta\) from \(P_n\) and \(x_n\to x\in K\). Take \(r>0\) so that the balls \(B_r(x_n)\) are eventually contained in a fixed compact subset of \(O_0\) and miss \(P_n\). Use the real quadrature for which \(U_{0,\beta}(x)=|U_0(x)|>0\). Inequality (3) holds at \(k_n\) in these balls. In the subharmonic argument compare to \(U_{0,\beta}\), adding the nonnegative constant
\[
                 b_n=k_n^{-2}|k_n^2-k^2|\sup |U_0|,
\]
where the supremum is over their common compact neighborhood. Then \(L_{k_n}(|w_{n,\beta}|-u_{n,\beta}+U_{0,\beta}+b_n)\ge0\). Its mean bound at \(x_n\) tends to zero by the local \(L^2\) limits and \(b_n\to0\), whereas its value tends to \(|U_0(x)|\). This contradiction proves (5).

For the asserted Mosco specialization, use a fixed ball strictly enclosing the housing, its outgoing spherical Dirichlet-to-Neumann map, and the standard variational Dirichlet problem with incident-plane boundary forcing. Gårding's inequality and uniqueness of the limiting exterior solution give a uniform \(H^1\) bound by the usual normalized contradiction and Mosco recovery tests. Compactness, the variational equation and uniqueness then give local strong \(L^2\) convergence of the extended fields. A cutoff in a free annulus puts the scattered fields outside a fixed ball in outgoing compact-volume-source form with uniformly bounded \(L^1\) norms. Consequently \(|s_n(x)|\le C/|x|\) uniformly far away, giving the common far neighborhood. The same compactness argument applies when \(D_0\) is a finite union of separated smooth solids with connected exterior.

## Physical shapes at an arbitrary prescribed frequency

Let \(C\) be any fixed original obstacle. Take a compact positive frequency interval \(I\). There is a radius \(R\) such that \(|U_C(x;k,d)|>1/2\) for every \(|x|>R\), every \(k\in I\) and every \(d\in S^2\). This is the uniform far estimate just used, or follows from compactness of the smooth forward family. Fix a nonempty compact \(K\subset\{|x|>R\}\). Consider any fixed-housing sequence of original smooth \(D_n\) whose Dirichlet spaces Mosco-converge to those of \(C\) and whose closed materials meet \(K\). For every \(\delta>0\), all sufficiently large \(n\), and every single experiment \((k,d)\in I\times S^2\), *each* such point lies within \(\delta\) of an accessible point of the actual \(D_n\)-wall. Indeed failure along experiments varying with \(n\) yields convergent parameters and contradicts (5). Every one of these fixed smooth shapes excludes every strictly enclosing competitor, simultaneously on \(I\times S^2\). The assertion allows \(C\) to have isolated exterior nodal-sheet frequencies.

For example one may join \(C\) to a point of \(K\) by a fixed finite smooth embedded arc, make a smooth solid protrusion of any sufficiently small radius about the arc, and preserve its tip in \(K\). The resulting materials can have arbitrary additional structures subject to the same Mosco and intersection hypotheses. For the elementary construction the arc away from \(C\) has zero three-dimensional Newtonian capacity by logarithmic tubular cutoffs. Smooth tests vanishing near \(\bar C\) can therefore be cut off on the shrinking protrusions at arbitrarily small \(H^1\) cost. Inclusion of \(C\) gives the weak Mosco condition. This also explains why disappearance of the protrusion in capacity and in the limiting far field still forces accessible points on its actual wall.

The local source estimate adapts the physical Kato argument previously used for a pair of distinct exact realizers. Here the only field involved is that of a single actual obstacle. The localized use of its accessible wall, the anchored-energy criterion, and (5) require no comparison object. [Earlier two-obstacle clearance](exact-local-clearance-through-limiting-nodal-sets.md)

An arbitrary fixed obstacle may fail test (1), and (5) requires a protrusion in the unbounded nonzero domain of its limit. General wall access at a prescribed isolated frequency, and the unrestricted obstacle uniqueness problem, remain **OPEN / NOT_LEAN_FORMALIZED**.
