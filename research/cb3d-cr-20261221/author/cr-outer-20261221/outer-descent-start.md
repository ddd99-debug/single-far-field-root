# Arbitrary finite four-loss descents with the full physical and modal jets

## KA1. Result

Use one fixed envelope $O$ and comparison geometry from JA, and the four actual losses
$$
    X_1=\Phi,\qquad X_2=\Psi,\qquad
    X_3=\|U_A|_\Sigma\|_2^2,\qquad
    X_4=\|F_A-F_{MA}\|_{L^2(S^2)}^2
$$
of AF1. Fix the four-power operator of (5), with one small strictly positive coefficient as in AF4, so its imaginary part dominates half the identity. All distances and surface measures in that operator are the actual ones on the fixed $\Sigma$.

**Theorem KA.** Given any finite number $n$ of halvings, any finite pressure and geometry orders and prescribed positive tolerances, one can obtain a smooth path of **finite** legal rooms, on just one finite passage layout, with
$$
       X_l(s)=p_l s^2,\quad 1\le l\le4,\qquad
            2^{-n/2}\le s\le1,\qquad p_l>0.                     \tag{KA.1}
$$
Throughout, both complex jet identities of (JA.1) hold, for the true single-material experiment and the actual complete pair of Dirichlet modes. In addition, choose **any fixed finite list** of points in the open exposed face, and any finite orders there. One can require the entire two-component conormal discrepancy of that same frame to vanish through the requested orders at those points throughout (KA.1). The full conormal discrepancy can be made arbitrarily small through the prescribed order on the closed face. The actual geometry changes and speeds in $s$ can be made arbitrarily small in the prescribed finite graph norms, measured on common safe reference charts. All geometry and spectral assertions of JA hold, including the uniform lower bound on nonsymmetric volume.

Here $p_l$ may depend on the requested path. We do not keep a fixed starting level as the accuracy demands and number of halvings increase. The mechanism is a small additional graph motion on the first oscillatory annulus of JA. The third and first losses are proportional at leading order there. Their next difference comes from the physical radial weight on the curved wall. The fourth loss is detected at another scale by the true outgoing operator and an independent buried disk motion. We use all three scales explicitly.

## KA2. More independent disk observations

Use the limiting system of HF1 and JC. Reduce the point observations to a linearly independent list $\ell$ on smooth $J$-even real pairs by dropping duplicates and forced zero jets. They are point distributions on the open $\Sigma$, including the required tangential derivatives in fixed charts. We claim that together with $\mathcal T_0$ of JB3 they have full joint rank on the limiting disk directions from the already fixed layer of JA. The point output on a disk direction $f$ is $\ell(\partial_\nu W_f)$.

Here are details accounting for the distributions. A joint annihilator gives the singular solutions of JC1 for its $\mathcal T_0$ part. For the new part add, in the chamber adjoint only, the distribution acting in each component by
$$
                     b\mapsto \ell_0(\partial_\nu R_S b),
$$
where $\ell_0$ is a linear combination of the point distributions and $R_S$ is the zero-Dirichlet layer inverse for $-\Delta-1$. This is continuous in some finite $H^k$ norm by the layer gap and local regularity near the compact measurement patches. In the interior it satisfies the homogeneous equation by testing $b=(-\Delta-1)\varphi$ for compactly supported smooth $\varphi$. On a flat disk neighborhood let $J_0$ denote reflection across the disk plane. Extend the distribution oddly by testing on $(b-b\circ J_0)|_S$ for smooth tests on that neighborhood. The extension is homogeneous: applying the equation to such a test first gives a zero-boundary preimage supported on that disk neighborhood, with zero measured derivative. Interior regularity thus gives an ordinary smooth odd representative and zero boundary value. Its conormal represents the new disk functional up to sign. To see this, lift the disk values by a smooth function supported on that patch with arbitrary high-order vanishing of its Helmholtz residual at the boundary by successive normal jets. Evaluate the distribution on this residual by boundary cutoff approximation in $H^k$. Green's formula with the odd representative, or subtraction of the zero-Dirichlet inverse of the residual from the lift, gives the stated pairing. All original data and the distributions can be symmetrized first.

Consequently the same continuation from the disks as in (JC.1) identifies the new distribution, in the interior of $S$, with the negative sum of the previous two adjoints. In particular it is smooth up to each tested open patch, since these earlier adjoints have smooth Cauchy jumps there and no local pole. This would force $\ell_0$ to have smooth density. Indeed choose a smooth function $U$ supported at such a patch with zero trace and arbitrary compactly supported smooth normal derivative $h$ there. Prescribe successive normal jets so $b=(-\Delta-1)U$ vanishes through an order greater than $k$ along the patch, using a finite Taylor sum with normal cutoff. Such $b$ is approximable in $H^k$ by deleting a shrinking boundary strip. Thus evaluation on $b$ is just integration against that smooth interior representative up to the boundary. Since $R_S b=U$, integration by parts gives $\ell_0(h)$ as a smooth boundary functional. A distribution supported on a finite set with this property is zero. The remaining annihilator is zero by JC. This proves the claim.

Choose disk columns in $\ker\mathcal T_0$ giving the identity on the reduced point tests. Choose one further disk column in the joint kernel giving **nonzero** first variation of the physical far-field difference. To verify existence, in the limiting system of HF1 vanishing of that far-field difference means the exterior variation $Y_E$ is reflection-even by Rellich. Its trace is zero on the opposite wall and hence on $\Sigma$, so the outgoing variation is zero. Equation (HF.1) then requires the complex conormal of $W_f$ to lie in the span of $g_1,g_2$ over the complex numbers. The map $f\mapsto\partial_\nu W_f|_\Sigma$ is injective by continuation from an open patch of zero Dirichlet data. The preimage of that span is finite-dimensional, whereas the joint kernel on disk functions has finite codimension in an infinite-dimensional real space. This proves the required nonvanishing. Use the same physical disks for all columns, including the $d$ original ones for $\mathcal T_0$.
