# Standard physical forward setup (reused tool, not a new claim)

For a fixed bounded smooth one-sided material D with connected exterior, all Dirichlet walls are imposed and the prescribed incident field is exactly p=exp(ik d·x). Take a sphere Sigma_R containing the entire material. On it use the COMPLETE outgoing map
Lambda_out Y_lm=k h_l^(1)'(kR)/h_l^(1)(kR) Y_lm.
Its denominators never vanish for kR>0, by the real j_l,y_l Wronskian. The map is bounded H^(1/2) to H^(-1/2), with its full order-one high-l behavior -(l+1)/R+O((l+1)^-1). Consequently its difference from the decaying Laplace DtN is compact between these spaces.

On the bounded fluid inside Sigma_R, the form
A(u,v)=int(grad u·grad bar v-k²u bar v)-<Lambda_out Tr u,Tr v>
on H1 functions with zero whole material-wall trace is a compact perturbation of a coercive form after an L2 shift. Compactness uses the bounded-domain H1-to-L2 embedding and the displayed boundary-map compactness. This is a fixed-domain Fredholm operator of index zero. It is not a moving-geometry inverse and gives no uniform constant as D varies.

For clarity, these standard functional facts follow by local Lipschitz chart trace/lift and zero-trace kernel, Fourier extension on the halfspace, a finite partition of unity, bounded-domain compactness, and the coercive-form/Riesz argument plus compact Fredholm alternative. There is no interior-shell nonresonance assumption. Smooth-boundary local regularity is the one reproduced in C033_COMPLETE.md.

In the homogeneous outgoing kernel, the imaginary part of the Green identity on a larger sphere yields k||f||^2 with the current normalization s=exp(ikr)f/r+O(r^-2). Every spherical harmonic outgoing flux is nonnegative. Vanishing of this complete flux gives f=0, and full-mode Rellich and connected continuation give u=0. Index zero then gives existence for the smooth prescribed boundary datum -p, after an H1 boundary lift. Reconstructing the full outgoing solution outside Sigma_R yields s and U=p+s, with no residual interface source. Equivalently the total field solves the exact NONHOMOGENEOUS condition
(partial_r-Lambda_out)U=(partial_r-Lambda_out)p.
Only s is outgoing.

The same proof gives uniqueness of an outgoing difference with zero trace on an enclosing sphere; thus R=0 is equivalent to full far-field equality. All modes are retained. The current theorem needs only the existence and uniqueness of these individual actual forward responses, never a inverse from a small far field to a controlled normal wall speed.

Exact historical source checked for this setup: inputs/c108/priors/C096/p001_PROOF.md, P3 lines238-256 (complete fixed-geometry argument), together with its trace explanation P1 and compact Fredholm statement P2; lead read the entire P1-P4 block204-277. Its project far-field variable was F=4pi f, explaining the factor1/(16pi²) in that old text. The present file uses the current f normalization consistently. Neither the old nested/shared-wall obstruction nor any old verifier status is imported.

