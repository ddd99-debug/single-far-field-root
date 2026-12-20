# The first equation at a rim with one analytic half

This is a consequence of the radial continuation lemma of radius.md. The exterior and interior half-walls have very different roles. Assume here a closed analytic rim and a constant transverse angle, without assuming an analytic **full** wall.

## 1. Mirror test on the negative geometry

Use the finite chambers of ports.md with the upper disk at positive distance from the exposed rim. Suppose the physical exterior is locally the sector between the exposed faces at that rim. Let the wall of $A$ on the two sides be called the exposed and buried halves. The buried half here is the negative side next to the **outer** rim, part of $\Gamma_-$, not the positive hidden wall. Their counterparts on $B$ are their reflections. Assume the tangent planes along the rim cross transversally with constant angles and the domain incidence is that in geometry.md. If **either** half-wall is real analytic up to the closed rim from its own side, a solution of
$$
                         Ta=\beta
$$
forces the whole wall of $A$ to agree with that analytic continuation across the entire rim. Consequently the other half cannot depart by any nonzero smooth flat function arbitrarily close to the rim. There is no size, sign, angular, growth, or frequency requirement on the departure.

Indeed the two traces and the same-direction derivatives give a Helmholtz field by combining $Z$ with $w_-$ on the negative side. This is the actual one-sided field on the whole own-fluid collar of $A$, including the open interior of the artificial interface. It is smooth to the physical wall there by Dirichlet regularity. The reflected construction gives the corresponding solution on the $B$ side. The common $Z$ in the unbounded component is even by covariance of the actual exterior experiment. Both fields have the same jets at each point of the rim by equality on the entire common exterior sector and the smooth one-sided limits of derivatives. Their union therefore gives a smooth solution up to the edge on the complement of the common material wedge. Nothing was glued inside $H$.

If the exposed half is analytic to the rim, apply the corner lemma to the common exterior sector between it and its mirror. If the buried half is analytic to the rim, apply the lemma to the **reentrant** sector formed by the union of the two own-fluid collars, between the two buried halves. In either case it gives a single analytic extension near each rim point. By interior continuation it agrees with the fields on the two local fluid sides. Shrink neighborhoods to be ordinary transverse charts. The extension vanishes on the analytic continuation of the given half by analyticity.

Here is why the true other half coincides, even at critical pressure points. Work near a rim point with the continued analytic face at $v=0$ in graph coordinates and the second half written as $v=b(y)$ over that continuation. All derivatives of $b$ vanish on the rim by the true smoothness. For the analytic extension $F$ the two zero values give, wherever $b\ne0$,
$$
  F_v(y,0)=-b(y)\int_0^1(1-t)F_{vv}(y,t b(y))\,dt.
$$
If any such open set of disagreement accumulated at a rim point, differentiating there and taking limits would kill the complete tangential jet of $F_v$ at that point. The Dirichlet value on $v=0$ already vanishes. Analytic Cauchy uniqueness (or recursion for normal derivatives) gives $F=0$ locally, impossible for $Z$ by propagation and the plane at infinity. This argument is the sheet recovery step of HT/author/spectrum-germ.md §6. The new input here is actual analytic extension from either **one-sided** analytic condition, even if all quantitative Taylor remainder assumptions on the opposite side fail.

In particular the fractional range exclusion and small adjoint tests of rim-price.md apply under the same measurement hypotheses there whenever these two halves fail to coincide as above. To see the substitution, its dyadic convergence would give exactly the two glued solutions in a full rim neighborhood, which is all that was used. On a remote observation patch one must still pay the analytic propagation through the connected portion of $\Sigma$ specified in that proof.

## 2. What survives in a two-room formulation

For two independent legal bodies take a closed analytic transverse rim of constant crossing angle, with the common outside sector in $E$. In R252 language one needs the actual two zero-room traces, the actual common exterior, and the matching of outward physical derivatives with the correct jumps. In particular equal far data suffice. Then if there is an analytic half up to the rim on **each** of the two walls, both walls are analytic across it. For two exposed halves or two buried halves use the preceding sectors, with the two physical fields themselves in place of the constructed fields. For a buried half of $A$ and an exposed half of $B$, use the sector of $G_A$ on the material side of $B$. The true $U_A$ vanishes on the first face by its own condition and on the second by the limiting common exterior values. It is smooth up to the edge. Reverse the roles for the opposite choice. In each case propagation gives the extension in both fluid collars and the sheet argument applies to each. This is local at the specified exposed rim, with no restriction on the number or topology of other fluid components. It says nothing at a transverse curve having only buried common sectors without the required field identification.

## 3. Consequence for a constructive attempt

An analytic trial of $\Gamma_-$ at the outer lip determines the exposed continuation there, regardless of the choice of hidden return. Conversely using an analytic exposed rim to precompute $\beta$ disallows an arbitrarily flat nonanalytic change of the start of $\Gamma_-$. This effect is on the exact first equation, before any resonance of the return. A simultaneous nonanalytic change on both sides can evade this particular argument. In (W5) **both** sides are nonanalytic, and the oscillatory test there uses different information.
