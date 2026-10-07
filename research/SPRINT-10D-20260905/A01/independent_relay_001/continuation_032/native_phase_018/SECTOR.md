# Logarithmic sector test for the actual annular repair

AUTHOR RESEARCH after req1; not included in its correct verdict. This is a diagnostic application of a classical reflection proof, not a new accepted whole-wall theorem. It sharpens NEXT_TEST's precise missing condition.

## Exact change of variables

Take the actual Phi_t from ATTACK (A) on a fixed annulus r_0<|w|<r_1, with r_1>q^2/r_0, and sufficiently small t for univalence and regular real-axis behavior. For this calculation use the actual inner reference radius Q=q_t; choose margins so r_1>Q^2/r_0 still holds. Let L>0 satisfy r_0<Q exp(-L)<Q exp(L)<r_1. Put
w=Q exp(i tau), w^#=Q exp(-i sigma),
xi=Phi_t(Q exp(i tau)), eta=Phi_t(Q exp(-i sigma)).
The real physical meridian is sigma=conjugate(tau). The inner wall is Im tau=0, and its exterior is Im tau<0. Thus an actual outgoing total field, zero on the entire inner wall, is a solution on the lower half of this logarithmic strip with zero boundary values on its real interval.

For any epsilon>0 consider the rectangle
D_epsilon={epsilon<Re tau<pi-epsilon, -L<Im tau<0}
and its reflected rectangle. On the product of the doubled rectangles for tau and sigma, all arguments of Phi remain in the annulus. The coefficient denominator Phi(Q exp(i tau))-Phi(Q exp(-i sigma)) can vanish, by univalence, only if exp(i(tau+sigma))=1. But
2epsilon<Re(tau+sigma)<2pi-2epsilon,
so this never occurs. The derivatives of both coordinate maps are nonzero. Pullback of (C) therefore gives a linear elliptic equation in the real tau plane whose complexified coefficients are holomorphic on this full product domain. This is an exact domain verification, not an estimate inferred from a finite angular cutoff.

## What the classical reflection argument would supply on these sectors

The precise classical input inspected is Theorem 11.1 and its preceding proof (printed pages57--59) in Colton's collected primary material, downloads/thesis.pdf and thesis.txt lines3538--3654. Its hypotheses are: a solution of a linear second-order planar elliptic equation in a simply connected domain lying on one side of a real boundary interval; C2 interior and C1 boundary regularity; complexified coefficients holomorphic on the product of the domain together with its reflected copy and interval; and a Dirichlet trace extending holomorphically through that doubled domain. The conclusion is analytic continuation into the reflected domain. The proof uses the adjoint Riemann function and Vekua characteristic representation; the known boundary trace gives Volterra equations extending the two characteristic functions. Both full coefficient domains, not merely the physical real domain, occur in the proof.

Here the trace is identically zero, and the preceding calculation checks the coefficient domains for every fixed epsilon. Subject to this classical input, the actual field continues to the interior sector Q exp(-L)<|w|<Q, epsilon<arg w<pi-epsilon. Different sectors agree where they overlap because each agrees with the same actual exterior solution on a connected open set before reflection. No arbitrary interior source or buried-component equality is assumed. This is an actual-field application away from the axis, not an outgoing reconstruction from a bounded shell.

The related published paper, Colton, 'On the inverse scattering problem for axially symmetric solutions of the Helmholtz equation', Quart. J. Math. Oxford(2)22(1971),125--130, is reproduced in the same public primary packet. Its complete proof, including Lemmas1--2 and Theorem2, was read at extracted lines32875--33130. Its use of Lewy reflection explicitly avoids the symmetry axis; its domains are circles orthogonal to a sphere and avoiding an indicator diagram and the axis. It is not a theorem that the present entire annulus is regular. We do not import its radiation-pattern normalization or indicator theorem as a premise of the phase018 submitted claim.

## The first failed line at the full physical axis

It is invalid to put epsilon=0 in the product-domain verification. For tau=i s and sigma=-i s, |s|<L, the two arguments are identical: Q exp(-s). Hence xi=eta exactly. Since Phi' is nonzero, the coefficient in (C) retains the ordinary axisymmetric regular-singular pole there. In the real three-dimensional equation this is a coordinate singularity with a regular even solution space, but the classical TWO-dimensional reflection theorem above requires holomorphic coefficients on the whole product. That hypothesis fails on the actual geometry, even though the real exterior field is regular at its axis points.

The union over epsilon>0 gives off-axis continuation only. It supplies no bound uniform as epsilon tends to zero, and no removability statement along the continued inner axis segment. One cannot replace this by an assumed holomorphic common axis function: even the outgoing spherical fundamental field has different north/south axis germs on its radial sheets. Nor does this failure imply that the actual total field is singular. A regular-singular Riemann estimate or an independent three-dimensional removal/continuation argument is required to pass to the whole source annulus.

This is the new concrete PDE boundary reached after the annular repair. The proposed entire source-annulus estimate is still unproved. Even establishing it would not by itself invert the coupled nonlinear real-wall operator or reach the exact plane endpoint. No separate theorem count or verification claim is assigned to this sector calculation.
