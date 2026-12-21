# Exact full angular pressure readings on shrinking curves

## Y1. Statement and roles of the two length parameters

This chapter uses the actual geometries and normalizations of Theorem U (the three outer-wide chapters), in particular its exact complete even doublet. In the signed wall coordinates scaled by $b$ the seam radius is one. Write $W_E$ as in (U.8), and use **minus** the $W_Q$ of (U.8) for the scaled pair to be glued to it. Let $p_E,p_Q$ be their common-direction real conormal **pairs** into the exterior across the open interface. On a zero wall the conjugating factor $\sqrt{R_c}$ just multiplies the pressure. Thus $p_Q=p_E$ is exactly equality in (U.1), including both original real phases. The basis in $Q$ is changed as in U, the outgoing field is always recomputed with the single original unit plane.

**Theorem Y.** The sequence in U can be taken with the following additional property on **each individual finite pair**. There are infinitely many disjoint smooth closed curves on the open exposed face, with distances to the edge comparable to $b R_j$, $R_j\downarrow0$, such that
$$
                 p_Q=p_E\quad\text{everywhere on each curve}.       \tag{Y.1}
$$
They are complete angular graphs, one point at each $\theta$ on each curve. Here $j$ numbers curves on a fixed pair. One can require $R_{j+1}<R_j^2/2$ and any further positive upper bounds chosen at the successive steps. In particular the sum of the radii is finite. All seam derivatives still agree; all spectral, pressure, topological and asymptotic conclusions of U concern these same geometries and fields. The open exposed face is analytic and its positive seam graph satisfies (NC1). We will not require the stronger expanding angular strip in (S1) for the new curves.

The argument uses the positive wall as well as the buried side. All the remote buried calibrations are made with the three-control system in U7. We work at one fixed finite member of U after U10, so may take the subsequent movements arbitrarily small in any prescribed finite norms and relative to the given clearances. The new controls for a reading at $R$ are concentrated at width
$$
                  K=\tau R,\qquad 0<\tau\ll1 .                     \tag{Y.2}
$$
Here $\tau$ is first fixed sufficiently small; estimates as $R\to0$ below are at that fixed $\tau$. This order matters because the readout uses analyticity beyond the formal seam expansions. At each new curve we restart the construction to all orders at a lower finite grade. The earlier readings are corrected along with the new one.

## Y2. Coordinates, damping and shifts

Keep the fixed rotational analytic reference and positive displacement chart of V1, V4 and U10. We use the positive parameter
$$
              s=U_*,\qquad \sigma(s)=\log(R_*/R_c)
$$
on the **reference** in V, with the regularization there. On a small fixed seam collar $s$ differs by an exponentially flat amount from the reference $u$, its derivative is positive, and $\sigma$ is nonnegative and exponentially flat. The actual physical $u$ at parameter $s$ also differs from $s$ by a flat term even after the previous displacements. The positive arm is reflected to obtain the interface in $x<0$. All evaluations on that interface use the parameterization thus fixed on the reference. The graph of a reading in (Y.1) is the image of $s=R$ with all real angles. Those are geometric observations on the real face.

Use both signs of an imaginary shift, with size
$$
              \chi(s)=d s+\sigma(s),\qquad 0<d\ll1,                \tag{Y.3}
$$
on the collar. The coefficient $d$ may decrease through the construction in a fixed compact subinterval of $(0,d_{\max}]$. All statements concern positive radii. Away from the collar we cut the shift smoothly to zero, keeping it between zero and this size. The cutoff lies within the fixed meridian chart. We assume the wall description is smooth on the real surface and on the shifted charts through as many **fixed** orders as specified in each estimate. The starting graph of U10 has this property for small $d_{\max}$ by V3 on the real collar, since the initial strip there has width comparable to $\sqrt s$. It also follows from the component estimates of V3. We give below the preservation of the bounds needed for the iteration.

Real shifts $\theta\mapsto\theta+\zeta\chi(s)$ are ordinary changes of coordinates. In the exterior use the two positive rays of the quadrant chart and on each shift by its own indicated amount. In $Q$ only the exposed ray is shifted. More explicitly, with flattened coordinates $s_1,s_2$ use $\theta+\zeta(\chi_1(s_1)+\chi_2(s_2))$, cutting off transverse to each wall before leaving the chart. The buried ray has $\chi_2=0$. When forming the meridian part of the map use the two additive wall displacements of V1 evaluated at their own shifted angles, **not** the interior angular value. This maps both boundaries correctly. The choice permits arbitrary smooth angular data on the unshifted buried face. Cutoffs give ordinary ambient extensions in the remaining charts, equal to the identity away from the collar for this reparametrization relative to the physical pullback. For real $\zeta$ this is an exact reparametrization: the two angular coordinates coincide as required on each wall, the parameter perturbations are small in Lipschitz norm and all orientations are preserved. For instance the additional shifts of the meridional functions relative to the old pullback can be interpolated by a cutoff in the transverse coordinate equal to one at its own side. The displacements vanish at the vertex. No analytic evaluation of an arbitrary smooth buried graph is used.

The forms are continued in $\zeta$ by the real formulas, including the bilinear metric and density. For $|\zeta|\le1$ and slightly beyond whenever the incoming graphs have room, the form changes are small for small $d_{\max}$ and a sufficiently small collar: the derivative of the cut shift is small, and variations of the wall data are small by the fixed low derivative bounds. One may also use rectangular neighborhoods of the real shifts with $|\Im\zeta|\le1$, or take limits from smaller strips. The exterior and bordered inverses are bounded there by the energy perturbation argument of U7–U8. The interior tests and the radiation sphere have not moved; the actual end parameters are those of the given physical geometry. The geometry used to prescribe future, real shape changes is the same on every shift. Consequently on the circle $s=R$ every field evaluation including the pressure continues with angular width $\chi(R)$. Here and below the proof is by uniqueness for real shifts followed by the holomorphic identity theorem, as in U8. At a closed strip boundary it suffices to use uniform bounds and take limits. We use the elementary norm
$$
             \|a\|_\nu^2=\sum_{l\in\mathbb Z}e^{2\nu|l|}|a_l|^2 .
                                                                    \tag{Y.4}
$$
It is equivalent with absolute constants to the combined $L^2$ norms on both shifted lines. An angular derivative of order $k$ in the same norm will be denoted explicitly.

## Y3. The fields and the leading rank at a new circle

At a physical solution to all the seam rows put $c=c_E=c_Q$ in the original normalization of K. It is even and close to $1+i\cos\theta$ as in W, with real pairs identified with complex numbers only on real arguments. Write $L_0=b^2+1/4+\partial_\theta^2$. For both pressures,
$$
                 \frac{p_\bullet(s,\theta)}{2s}
                           =c-\frac{s^2}{12}L_0c+O(s^3).           \tag{Y.5}
$$
Indeed the degree-two polynomial in the unreflected exterior variables is $2u a c$. At degree four the particular term is $-(u^2+a^2)2ua L_0 c/12$. The symmetric angular harmonic of degree four has zero normal derivative on each tangent ray. The cubic height of the wall changes the leading normal derivative only at relative order four, as follows by using the unit normal. The derivative of $\sqrt{R_c}$ multiplies zero. Reflection gives (Y.5) on the interface and K1 gives it on the chamber side as well. These formulas use the scaled unit conormal in the actual Euclidean metric.

The full ordinary expansions on the real face apply also after the shifts, by Taylor substitution in $\zeta\chi(s)$ through the required order. To justify this without assuming an analytic $c$, first use real $\zeta$, for which each finite substituted polynomial has the desired remainder, with any fixed number of differentiations available by E. Replace $\chi$ by $ds$ in this polynomial. For complex $\zeta$ the evaluations and fixed scaled derivatives on $s\asymp a$ grow at most as fixed inverse powers of $a$ by the local energy and smooth boundary estimates in scaled charts. These powers for a fixed requested derivative do not depend on the Taylor length. On a rectangle in the shift variable, with its base on the real axis and enough additional height, the two-constants bound from the harmonic measure of the base retains a fixed positive fraction of the arbitrarily high order. This gives any requested order on a fixed smaller strip by taking a sufficiently long Taylor polynomial first, then dropping its unnecessary terms. This argument for the **insertion of a new circle** will always have a fixed margin in $d$ at the current solution. That margin may depend on the previous circles. In particular
$$
             \|(p_Q-p_E)/(2R)\|_{\chi(R)}=O_N(R^N)
                                    \quad\text{for every fixed }N. \tag{Y.6}
$$
This is a statement for the fixed all-order starting graph as $R$ varies. In later corrections at that circle we will need only a finite number of the low estimates on a neighborhood, by continuity.

On the new circle write
$$
   P=(p_Q+p_E)/(4R),\qquad \omega=\det(P,P'),\qquad
                    \lambda=-\omega'/6 .                           \tag{Y.7}
$$
Primes indicate real angular derivatives. These data and their fixed derivatives are uniformly bounded on the shifted lines. The length of $P$ is bounded below on the real circle and $P\cdot P$ stays away from zero on the small strips. Also $\omega,\lambda$ have no simultaneous zero, including a fixed lower bound for $\omega^2+\lambda^2$ on the real line, by the low neighborhood of W. We shrink that neighborhood through as many low derivatives as needed, e.g. four. This is possible in the initial construction. Use the two linear projections on real pairs
$$
         L(X)=\frac{P\cdot X}{P\cdot P},\qquad T(X)=\det(P,X).       \tag{Y.8}
$$
Their complexifications on the strips are bilinear, without conjugating analytic arguments. The data being measured are $(p_Q-p_E)/(2R)$. In a linear step keep the projections at the current point fixed.

At two parameters $R,s$ and angular difference $q$, put $Q=q+i(\chi(s)-\chi(R))$ on the upper shift, with the opposite sign on the lower shift. The transverse part of the source $p_\bullet(s)/(2s)$ against the current $P$ at the observation angle has terms
$$
       \omega\sin Q+\frac12\omega' (2-2\cos Q)
                         +\frac{\lambda}{2}(s^2-R^2).              \tag{Y.9}
$$
In this formula the source angle is shifted at $s$, and $P$ and coefficients at $R$. Indeed the first two terms are the first and second angular derivatives, and the last uses $\det(c,L_0c)=\det(c,c'')$. On the collar the remainder for $|q|$ small is bounded by
$$
 C\{ |Q|^3+(R+s)^2|Q|+(R+s)^2|s-R|\}+O_N(R^N).
$$
For the last error use the actual difference of the two normalized pressures at $R$ from $P$. These estimates follow by (Y.5) and its higher terms after the shift as just proved. They can be differentiated any fixed number of times in the observation angle at fixed $q$. For derivatives in $q$ a power of $Q$ can be removed per derivative, and for first derivatives in $s$ the corresponding first-order Taylor bounds apply. More precisely one can first subtract the constant error at $R$ and its angular polynomial through degree two. The remaining first two angular Taylor coefficients of the error vary by $O((R+s)|s-R|)$ and the radial derivative of the angular constant remainder is $O((R+s)^2)$. These facts follow by the same substitutions with derivatives. We will use the coarser bound above and the cancellation of the constant against the principal odd singularity. The longitudinal projection of the source has leading value one and a smooth error $O(|Q|+(R+s)|s-R|)+O_N(R^N)$ in the same sense.

The occurrence of **both** $\omega$ and its derivative in (Y.9) is important. The transverse radial derivative alone changes sign near the two angular critical directions of its leading cosine.
