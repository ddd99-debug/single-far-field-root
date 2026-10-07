# A curved, non-axisymmetric complex Dirichlet cell with exact phase circulation

Status: complete auxiliary analytic candidate; not yet independently native verified. This statement is not an exterior scattering construction.

For every fixed k>0 and every fixed unit vector d in R^3, there are a number epsilon_0>0 and, for every 0<epsilon<epsilon_0, a bounded connected domain Omega_epsilon and a complex function W_epsilon with the following properties.

1. Omega_epsilon has a connected real-analytic boundary, is diffeomorphic to a solid torus, and has connected exterior. It is invariant under a rotation of order three, but is not invariant under all rotations about any line.
2. W_epsilon is smooth on the closed domain, analytic in the interior, solves (Delta+k^2)W_epsilon=0 there, is zero on the whole boundary, and is nowhere zero in the interior. Its normal derivative is nowhere zero on the whole boundary.
3. k^2 is an isolated Dirichlet eigenvalue of exact real multiplicity two. It is the second and third eigenvalue, with multiplicity counted, and its real eigenspace is spanned by Re W_epsilon and Im W_epsilon. Under the indicated order-three rotation R_epsilon, W_epsilon(R_epsilon x)=exp(2 pi i/3) W_epsilon(x).
4. There is a smooth core loop gamma_epsilon in Omega_epsilon with integral_gamma Im(dW_epsilon/W_epsilon)=2 pi. The entire phase-period group is 2 pi Z. Along a longitudinal boundary loop, the nowhere-zero normal derivative also has winding number one. In particular the phase cannot have a continuous real lift.
5. With J_epsilon=Im(conjugate(W_epsilon) grad W_epsilon), its zero extension is a continuous, compactly supported distributionally divergence-free vector field. It has zero integral and zero total signed flux through every affine plane. J_epsilon dot d takes both strict signs on nonempty open subsets. For all but at most countably many transverse levels in the projection of Omega_epsilon onto d, both signs occur on that planar slice.
6. Let X be the infinitesimal generator of rotation about any line, with a unit angular-speed convention. For no complex constant c does XW_epsilon=cW_epsilon hold on a nonempty open subset of Omega_epsilon. No assertion of infinitely many azimuthal Fourier modes is made.

An explicit unscaled family used in the proof is

    T_epsilon = {(r cos phi,r sin phi,z):
                  (r-R-epsilon cos(3 phi))^2+z^2<1},

where R is fixed by a positive spectral gap of the unit planar disk, and epsilon is sufficiently small and positive. Rotation and uniform scaling put its eigenvalue at the prescribed k^2 and its current reversal along d.

This is an exact countertest to deriving impossibility from the bounded-cell Helmholtz equation, whole smooth zero boundary, nonzero normal derivative, phase circulation, current conservation, and lack of continuous rotational symmetry alone. It does not realize W_epsilon as exp(ik x dot d) plus an outgoing field on a connected physical exterior. No global continuation, complete coefficient-one incident normalization, or equal-far-field pair is asserted. The original Goal remains unresolved.
