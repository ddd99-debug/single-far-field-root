# The extension property fails even for strictly convex analytic perturbations of a ball

Independent exact countertest to a proposed geometric generalization. This is not a physical plane-wave scattering example, not an original same-far-field pair, and not a claim of literature priority.

For every fixed k>0, put R=pi/k and choose the fixed real point z=4R e_3. There exist epsilon_0>0 and a real-analytic map

    (epsilon,theta) -> r_epsilon(theta),
    (-epsilon_0,epsilon_0) x S^2 -> (0,infinity),

such that r_0=R and, for every real epsilon in this interval, the solid radial domain

    Omega_epsilon={0} union {x!=0: |x|<r_epsilon(x/|x|)}

is bounded, strictly convex, has a whole one-sided real-analytic boundary and connected exterior. Its closure avoids z. For every fixed nonnegative integer m there is a finite C_m such that

    ||r_epsilon-R||_(C^m(S^2)) <= C_m |epsilon|

on this same interval, after a single fixed reduction of epsilon_0. No constant uniform over m and no boundedness in an unspecified all-orders norm are asserted.

The explicitly prescribed real function

    u_epsilon(x)=sin(k|x|)/(k|x|)
                   +epsilon cos(k|x-z|)/|x-z|

(with the removable first term at x=0) is analytic on a neighborhood of closure(Omega_epsilon), nonzero, lies in H_0^1(Omega_epsilon), solves (Delta+k^2)u_epsilon=0, and vanishes on the WHOLE boundary. For every 0<|epsilon|<epsilon_0, there is no E in C-infinity(R^3) satisfying (Delta+k^2)E=0 on R^3 and E=u_epsilon in Omega_epsilon.

Thus the global regular extension theorem for ellipsoidal Dirichlet eigenfunctions cannot be extended simply by replacing an ellipsoid with a strictly convex real-analytic topological ball, even arbitrarily close to a sphere in every fixed C^m norm. This conclusion does not exclude a different, explicitly stated PDE/geometric class with additional structure. It does not disprove any conclusion about the original coefficient-one plane-wave total field.

Prior comparison was deliberately limited to the complete C006 CLOSED_ZERO_SURFACE_CATALOG proof and the present complete ellipsoid proof. Neither contains this explicit perturbation construction. The catalog concerns physical fields and does not imply this auxiliary countertest. No broader literature novelty conclusion is drawn from that bounded comparison.
