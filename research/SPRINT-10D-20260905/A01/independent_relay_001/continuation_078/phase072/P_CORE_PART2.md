
## 5. Full repair equation and the distinct individual/pair costs

Now let U_(K_j) be the ACTUAL response on the old torus, not U_(D_j) pulled back. Put Z_j=L/r U_(K_j)(I(x)) on G_(D_j) minus {c}. Formula (4) applies with the roles of K and D reversed. Thus Z_j is zero on the whole D_j boundary and
 (Delta+k^2)Z_j=k^2(1-W)Z_j.
Subtracting from the actual constant-k equation for U_(D_j) gives exactly
 (Delta+k^2)E_j=k^2(W-1)Z_j, E_j|_(boundary D_j)=0.    (11)
The factor W-1 vanishes only on the sphere r=L, not on any open set, and Z_j cannot vanish on an open set because it is an invertible weighted composition of an actual physical total field. Consequently the right side in (11) is nonzero on every nonempty open fluid set in the sense of not being identically zero there. Adding any homogeneous Helmholtz field to Z_j leaves its nonzero residual unchanged. In particular an outgoing homogeneous correction is not a repair. No claim that a legitimate inhomogeneous correction is impossible is made.

Choose r_0>0 so that its closed ball about c is fluid for both images, and small enough for the uniform asymptotics in section1. The old plane part in Z_j is the SAME H=Lr^-1 exp(ik I(x) dot d) for j=±. Its amplitude and phase are real, so their gradient cross term is purely imaginary. Since DI=lambda O is conformal and |d|=1,
 |grad H|^2=L^2/r^4+k^2 L^6/r^6.                    (12)
The old scattered part G_j=Z_j-H obeys G_j=O(1), grad G_j=O(r^-2), by (1) and its differentiated form. The actual U_(D_j) and its gradient are bounded near c, which is an ordinary interior fluid point for that problem. Hence E_j=-H+O(1), grad E_j=-grad H+O(r^-2). Integration of (12) and the cross/remainder estimates gives
 integral_(epsilon<r<r_0)|grad E_j|^2
 =4pi k^2 L^6/(3epsilon^3)+O(epsilon^-2)+O(epsilon^-1),                 (13)
where fixed upper-radius constants are absorbed. This proves the individual limit in (D). It is explicitly a cost of this transferred singular trial, rather than a norm bound on the actual physical field U_(D_j), which is regular at c.

For the PAIR the leading plane cancels exactly. Define delta f=f_(K_+)-f_(K_-), a_delta(omega)=exp(ik c dot omega)delta f(omega). Applying (1) to the old scattered-field difference yields
 Z_+-Z_-=L^-1 exp(ikL^2/r)[a_delta(omega)+r b(r,omega)],                (14)
where b and the needed radial/angular derivatives are uniformly bounded as r decreases to zero. This follows from one more term of the fixed-sphere Green expansion; it is not a bound inferred only from an undifferentiated O(r). Its leading radial gradient is
 -ikL r^-2 exp(ikL^2/r)a_delta(omega),
while the remaining radial and Cartesian angular gradients are O(r^-1). The actual difference U_(D_+)-U_(D_-) is smooth near c. It follows that
 integral_(epsilon<r<r_0)|grad(E_+-E_-)|^2
 =k^2 L^2 ||delta f||_L2(S^2)^2(1/epsilon-1/r_0)+O(1+|log epsilon|).    (15)
For delta f=0 the same conclusion follows from the remainder estimates; more strongly, full outgoing Rellich in section1 makes s_(K_+)-s_(K_-) exactly zero outside a sphere. Their incident fields are identical, so Z_+-Z_- is exactly zero for sufficiently small r>0. This proves both the pair limit and the cancellation warning. We have not asserted whether delta f or the NEW image far-field difference is zero. Even a nonzero coefficient in (15) does not prove a lower bound for the new far-field difference.

For an additional local check, (11) gives a finite-ball residual test with no norm-division at zeros. In any compact fluid ball away from c let f=k^2(W-1)Z_j and choose a nonnegative smooth cutoff beta supported where f is not identically zero. Testing (11) against beta f and integrating twice by parts entirely inside that ball gives
 ||E_j||_L2 >= integral beta |f|^2 / ||(Delta+k^2)(beta f)||_L2 >0.
The denominator cannot be zero: a compactly supported homogeneous Helmholtz function is zero by interior analyticity, contradicting beta f not identically zero. This confirms directly that preserving the full transferred germ is not even a local repair. This optional inequality is part of the argument for the stated nonzero residual, not an arbitrary lower bound for all shape corrections.

## 6. Execute the finite-cutoff repair and retain every induced term

Choose eta,chi_epsilon as in (D). They are computational cutoffs, not added physical obstacles. The field
 F_j,epsilon=p+eta(chi_epsilon Z_j-p)
is smooth on G_(D_j), including c, since chi_epsilon is identically zero on a neighborhood of c. It equals Z_j near every wall, hence has exactly zero trace on the WHOLE D_j boundary. It equals p outside a fixed compact set. Its complete residual is
 (Delta+k^2)F_j,epsilon
 =eta[chi_epsilon k^2(1-W)Z_j+2 grad chi_epsilon dot grad Z_j+(Delta chi_epsilon)Z_j]
 +2 grad eta dot grad(chi_epsilon Z_j-p)+(Delta eta)(chi_epsilon Z_j-p). (16)
Every term is defined in the actual fluid and regular for fixed positive epsilon. The singular-looking terms are zero near c by the cutoff. Thus no surface or volume term is dropped.

The actual field W_j,epsilon=U_(D_j)-F_j,epsilon, defined by the already existing physical U_(D_j), solves the full forced equation, is zero on every D_j wall, and is outgoing because outside the support of eta it is precisely the actual scattered field. This is an exact repair for ONE original exterior, with full background interaction retained; it is not a new active-source physical counterexample. Its induced response is the whole outgoing forced solution of (16), not freely chosen coefficients. Uniqueness follows by subtracting two such solutions and applying the homogeneous exterior Green/Rellich argument in section1.

On the annulus 2epsilon<r<r_0, eta=chi_epsilon=1, so W_j,epsilon=E_j. The nonnegative energy integral over the ball therefore dominates the integral in (13) starting at 2epsilon. Multiplying by epsilon^3 proves
 liminf epsilon^3 integral_(r<r_0)|grad W_j,epsilon|^2 >=(1/8)(4pi k^2L^6/3)=pi k^2L^6/6.
No assumptions on an ignored cutoff derivative are needed for this lower bound. The cutoff terms can only contribute additional nonnegative energy elsewhere. Each finite epsilon has a legitimate smooth finite residual and a full outgoing response; sending epsilon to zero does not yield a bounded-energy correction of the old germ.

For two walls the corrections on the two DIFFERENT exterior domains have not been identified. Even if their transferred trials agreed on an overlap under an actual old same-data hypothesis, the two full forced responses would still have to agree there, with all of their own boundary conditions. The individual divergence (13) cancels at leading order in that comparison, as (15) demonstrates. Thus this executed repair supplies no shortcut from two individual direct solves to a common second zero wall. It also does not prove that a coupled regular geometric correction is impossible.

## 7. Contribution, limits and exact logical endpoint

(A) gives an entire finite asymmetric contact family, not a fifth-jet perturbation or another finite rotational group. (B) treats its complete angularly forced operator and actual affine global input. (C) is an exact physical countertest to retaining the old homogeneous characters or any fixed angular closure: all characters occur in the ACTUAL original-plane responses, and the incoming tail has the stated quantitative size. This is not a solution of the joint two-wall system. (D) tests the tempting full-germ inversion transfer and actually executes its finite smooth source repair on each exterior; it proves the precise individual and pair costs and why the common incoming divergence cannot exclude an equal-data pair.

The original full problem is neither proved nor refuted. No new spectral projection, arbitrary cavity field, changed k,d/amplitude, field through a solid, missing normal layer, assumed connecting path, convergence of smooth jets, or compactness of moving obstacles has been used. The remaining physical implication is equality of the two complete actual exterior responses (or a valid contradiction to it) after the full forced system, not merely permission for its modes or existence of each individual solver. No bounded inverse, contraction, non-diagonal physical near-root, or exact second wall is supplied.

## Source and dependency scope

The Kelvin transform and its changed-source law are classical. Primary context read in full relevant section: R. L. P. G. Amaral, O. S. Ventura and N. A. Lemos, Kelvin transformation and inverse multipoles in electrostatics, arXiv:1611.05942v1, section2 equations(2.1)-(2.16) and their derivation. Their precise assertion concerns Delta Phi=-rho/epsilon_0, with transformed Phi=(L/r)Phi o I, transformed rho=(L/r)^5 rho o I, volume Jacobian (L/r)^6. It is electrostatics, not a fixed nonzero-k scattering uniqueness theorem. The constant-k transformed potential and all physical asymptotics used here are independently proved in sections1-6. No result from that paper is used as an unexpanded black box.

Dassios and Kleinman, On Kelvin Inversion and low-Frequency Scattering, SIAM Review31(4),565-585(1989), DOI10.1137/1031126, was located at the primary publisher. Only its accessible abstract/metadata were read; its low-frequency proof was not available and is NOT a carrying premise. No low-frequency expansion is applied at this fixed arbitrary k.

Historical phase014 A60 and LIMIT were read narrowly: they already retain the Kelvin variable potential in a spherical-contact jet test. They are provenance and a warning against dropping its derivatives, not a proof of this global inversion system or an imported physical exclusion. Phase069 nonnegative-quartic germ-dimension exclusion stopped the initial duplicate route. Phase071's accepted C3 result and its author-only forced degrees6/9 are scope comparisons only. No C033 or F040 theorem is needed as a bearing lemma for (A)-(D); all required geometry and global analytic facts are proved above. This paper does not assert worldwide novelty for classical transformation, Fourier or outgoing tools.
