# Symmetries of a conical zero and the prescribed plane at infinity

Let \(D\) be any bounded smooth sound-soft obstacle in three dimensions with connected own exterior \(G\), and let \(U=e^{ikd\cdot x}+s\) be its total field for the prescribed unit plane, \(k>0\), with \(s\) outgoing. The results below concern a zero \(b\) *inside \(G\)*. The material, its conormal and the direction \(d\) can be asymmetric. They exclude a conical wall germ when its symmetry orbits connect the tip to infinity through the fluid.

## A rotation axis

Use origin \(b\), a unit axis \(e\), and cylindrical coordinates \((\rho,\phi,z)\). Suppose a rotationally invariant germ \(S\subset\{U=0\}\) at \(b\) has among its tangent directions the latitude \(z/r=h\), with \(0<|h|<1\). Explicitly, every unit vector on that latitude is the limit of directions from \(b\) to points of \(S\) approaching \(b\). A curved surface of revolution approaching that conical slope qualifies. Define
\[
 J(h)=\{n\geq0:P_n(h)=0\},\qquad
 G_{\rm rot}=\{x:R_\phi x\in G\text{ for all rotations around }b+\mathbb R e\}.
\]
Here \(P_n\) denotes the degree-\(n\) Legendre polynomial. The set \(G_{\rm rot}\) is open by compactness of the rotation orbit, and it contains a ball at \(b\) and the exterior of a large ball.

**Theorem 1.** If \(|J(h)|\leq1\), the component of \(G_{\rm rot}\) containing \(b\) is bounded. In particular the two axial half-lines from \(b\) must both meet \(\bar D\), and \(b\) belongs to the convex hull of \(\bar D\). Such a germ is impossible for every convex obstacle and every obstacle rotationally invariant about the indicated axis, at all frequencies and incidences. If \(J(h)=\varnothing\), \(U\) vanishes on the whole axial interval in \(G\) containing \(b\). Both endpoints of that interval are points of the actual wall where \(\partial_\nu U=0\).

**Proof.** Average \(U\) in angle on \(G_{\rm rot}\) and denote its average by \(V\). It solves Helmholtz there and vanishes on \(S\) near \(b\). The first nonzero homogeneous term of a rotationally invariant real Helmholtz germ is a nonzero multiple of \(r^nP_n(z/r)\). Indeed it is a homogeneous axially symmetric harmonic polynomial, and these form the one-dimensional zonal harmonic space in degree \(n\). Its vanishing on \(S\) forces \(P_n(h)=0\), by taking a sequence along each tangent direction. Thus if \(J(h)=\varnothing\), \(V=0\) locally. If \(J(h)\) has only one member, the space of real invariant Helmholtz germs vanishing on \(S\) has dimension at most one. Two nonzero elements have the same possible leading degree and proportional leading terms, and subtraction would give a nonzero germ of a different leading degree. It follows that \(V\) has constant complex phase near \(b\), including the possibility \(V=0\).

If \(b\) belonged to the unbounded component, this same real phase relation would hold there by unique continuation. Absorb the factor \(e^{ikd\cdot b}\) into the phase. The angular average of the incident field is
\[
 p_{\rm rot}(\rho,z)=
 e^{ik(d\cdot e)z}J_0(k|d-(d\cdot e)e|\rho).
\]
The averaged scattered field is outgoing and \(O(r^{-1})\). If \(d\cdot e\ne0\), the average on the distant axis has oscillating phase with modulus tending to one, a contradiction. If \(d\cdot e=0\), the averaged incident is real and equals one on the axis. The distant axis fixes the constant real line of values to be \(\mathbb R\), and the averaged scattered field is real on the far exterior. A real outgoing Helmholtz solution is zero there. For example its flux is zero, so its far field vanishes and Rellich's lemma applies. Unique continuation then yields \(V=p_{\rm rot}\) on the unbounded component. At \(b\) this gives \(V(b)=1\), while \(V(b)=U(b)=0\) in the normalized coordinates. This proves boundedness.

An unobstructed axial half-line is a path in \(G_{\rm rot}\) to the far exterior. If both half-lines meet the closed material, \(b\) is between two points of \(\bar D\), hence in its convex hull. For a convex obstacle this contradicts \(b\in G\). For an obstacle invariant under the rotations, \(G_{\rm rot}=G\) is connected. If \(J(h)=\varnothing\), then \(U=V=0\) on the axis locally, and real analyticity along the axis extends this to the entire fluid interval. At either endpoint, a nonzero complex conormal would give a real phase with nonzero normal derivative. In a small smooth collar this phase has constant nonzero sign on the fluid side, contradicting the approaching interior zeros. \(\square\)

Every aperture outside the countable union of the Legendre zero sets has \(J(h)=\varnothing\). Two special apertures have direct relevance to Morse surgery.

* For the cone \(\rho^2=4z^2\) of the compact two-wall transition, \(h=\pm1/\sqrt5\) and \(J(h)=\varnothing\) for every degree. Indeed the binomial form of Rodrigues' formula gives
  \[
  2^nP_n(t)=(t-1)^n\sum_{j=0}^n\binom nj^2
             \left(\frac{t+1}{t-1}\right)^j.
  \]
  At \(t=1/\sqrt5\), the argument is \(w=-(3+\sqrt5)/2\), satisfying \(w^2+3w+1=0\). Its ring of integers generated over \(\mathbb Z\) has residue ring \(\mathbb F_4\) modulo 2, since \(X^2+X+1\) is irreducible there. The sum reduces to \((1+w)^n\ne0\). Parity gives the negative aperture. This rules out the same incipient contact geometry even if all the higher terms of the invariant wall and the actual radiating field change. [Exact compact wall transition](./resume-two-phase-morse-unfolding-12.md)
* For the harmonic Morse cone \(\rho^2=2z^2\), \(h=\pm1/\sqrt3\) and \(J(h)=\{2\}\). This is the \(m=0\) assertion of the published Theorem 2 of Mangoubi and Weller Weiser. It gives the same trapping condition at all frequencies, including incidence perpendicular to the axis. [Mangoubi and Weller Weiser, *Harmonic functions vanishing on a cone*, Theorem 2](https://arxiv.org/pdf/1703.09905)

The test uses only a local rotational germ of the zero set. In particular its higher order terms need not be a quadric. If the total field itself is axially invariant and a zero set has the indicated tangent latitude, the invariant germ assumption on that set may be dropped. The first homogeneous terms of both true real phases are already zonal. They would belong to a space of dimension at most one by the same cancellation argument, contradicting their independence on the connected own exterior. This applies in particular to axial incidence on a body of revolution.

## A single reflection

Let \(M\) be a plane through \(b\), and let \(R\) be reflection in \(M\). Suppose a germ \(S\subset\{U=0\}\) is \(R\)-invariant and its tangent directions include the link of an indefinite nondegenerate trace-zero quadratic cone \(Q=0\). Assume \(R\) fixes \(Q\), its three principal values are distinct, and, in its principal coordinates, every homogeneous harmonic polynomial zero on this cone is proportional to either \(Q\) or \(Qx_1x_2x_3\). The last property holds for the generic class in Greilhuber's published Theorem 1, a full-measure comeagre set of harmonic cone parameters. [Greilhuber, *Quadratic Cones on Which Few Harmonic Functions Vanish*, Theorem 1](https://arxiv.org/pdf/2407.07039)

**Theorem 2.** The component of \(G\cap R(G)\) containing \(b\) is bounded. In particular \(D\) and its reflected copy together separate the tip from infinity. Such a germ is impossible if \(D\) is invariant under this reflection or if \(b\) lies outside the convex hull of \(\bar D\). It is therefore impossible anywhere in the own exterior of a convex \(D\), for every prescribed incident direction.

**Proof.** The mirror is a principal coordinate plane because the three eigenvalues of \(Q\) are distinct. Among homogeneous harmonic polynomials vanishing on its cone, the only possible reflection-even leading term is a multiple of \(Q\). The quintic \(Qx_1x_2x_3\) is odd. The same leading-degree cancellation as above shows the real reflection-even Helmholtz germs vanishing on \(S\) form a space of dimension at most one. Thus \(V=(U+U\circ R)/2\) has constant complex phase near \(b\).

If this open component reaches infinity, continue the real phase relation there. After division by \(e^{ikd\cdot b}\), the averaged incident wave is
\[
 p_R(X)=e^{ikd_M\cdot X_M}\cos(kd_N\cdot X_N),\qquad X=x-b,
\]
for the components parallel and perpendicular to the mirror. If \(d_M\ne0\), its phase oscillates on distant points of the mirror in the direction \(d_M\) while the scattered average decays. If \(d_M=0\), \(p_R\) is real and equals one on that plane, so the scattered average is real outgoing and vanishes. In the latter case extension back to \(b\) gives \(V(b)=1\), contradicting \(U(b)=0\). Both incidences exclude the unbounded component.

If \(D\) is invariant, the intersection is \(G\). If \(b\) is outside \({\rm conv}(\bar D)\), a separating linear functional \(L\) has \(L(y-b)<0\) for all \(y\in\bar D\). Choose a unit direction \(w\) in \(M-b\) with \(L(w)\ge0\). Then the whole ray \(b+tw,\ t\ge0\), is disjoint from \(\bar D\), is fixed pointwise by \(R\), and connects \(b\) to infinity inside \(G\cap R(G)\). \(\square\)

If \(U\) itself is reflection-even, the same cone with an even \(Q\) and odd quintic cannot be the tangent cone to any common zero wall through \(b\), without an invariance assumption on the wall. Both genuine real phases would otherwise have the same unique even leading degree, forcing proportionality of the germs and hence of the exterior phases. The phases of one incident plane with an outgoing correction are independent, as seen far out along \(d\).

For an arbitrary *asymmetric* wall germ with this generic tangent cone, the same tangent calculation still sharpens the unfolding test in Section 4 of the first note. If \(f\) is a genuine real phase with Morse term \(Q\), \(g\) is its independent quadrature, and \(g\) vanishes on the local level \(f=0\), cancel the quadratic leading term of \(g\) by subtracting a real multiple of \(f\), if needed. The first surviving term of \(g\) must then be a nonzero multiple of \(Qx_1x_2x_3\). The degree-five term cannot disappear, since the only other permitted degree is two and the physical phases are independent. Whenever a regular first-order unfolding exists, the quotient in that note consequently has a nonzero cubic coefficient \(c\). This conclusion imposes no reflection or rotational invariance on the actual body, field, or wall.

These fixed-field exclusions apply at a conical zero in the actual fluid. They do not infer a singular zero or a smooth unfolding from the existence of two regular complete walls. A rotated union can enclose a cavity even when the original own exterior is connected. The proof makes no identification on bounded components of intersections of actual exteriors.
