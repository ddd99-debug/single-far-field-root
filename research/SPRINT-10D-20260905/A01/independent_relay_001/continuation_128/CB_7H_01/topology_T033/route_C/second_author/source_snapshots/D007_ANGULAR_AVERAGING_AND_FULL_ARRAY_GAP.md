# D007 — exact angular averaging and the first nonlinear array test
AUTHOR_RESEARCH, same two physical backgrounds. This is a calculation to test D006, not an implemented controlled correction. No finite angular truncation or numerical sum is used.

Let h=pi/k, r_i=R+i h, i=1,...,N. Desired first weights b_i/r_i=m/N correspond to REAL POSITIVE radii b_i=m r_i/N. The entire oscillatory term in D006 has exact L2 norm
  ||(1/N) sum_i exp[ik r_i(1+theta.d)]||²_L2(S2)=4pi/N.
Indeed integrate in mu=theta.d: off-diagonal terms have integral int_-1^1 exp[i pi(i-j)(1+mu)]dmu=0; all N diagonal terms give2. This is full angular orthogonality, not mode fitting. Thus the FORMAL summed first return equals
  -m F -(m/N)F(-d)sum_i exp[ik r_i(1+theta.d)]
with parasitic norm m sqrt(4pi/N)|F(-d)|. The whole pair response must still be solved; adding isolated derivatives is not a finite configuration proof.

## Costs that the formula does not hide
The total physical radius is sum b_i=m[R+h(N+1)/2], not m. The maximum kb_i=kmR/N+pi m. Neighbor clearance needs m(1+R/(Nh))<1/2 (or a smaller fixed margin). The old-background far expansion error in each derivative is O(b_i/r_i²); summing yields O((m/N)sum1/r_i) times ACTUAL complete pair-family constants. They are not known to scale with ||F||.

The naive block-Neumann interaction bound has a contribution comparable to m log N on bulk rows. Therefore first-order summation at a fixed m cannot be justified for arbitrarily large N by the previous small-packet inverse. This is a mathematical failure of that proposed proof, not nonexistence of the actual array response.

A genuinely different possible input is count-uniform coercivity of the COMPLETE commensurate array single layer. After rephasing(-1)^i, the leading HERMITIAN REAL cross-kernel consists of cosine/sine profiles and the Toeplitz matrix1/|i-j|. Its negative spectrum may be bounded below by -2log2 even though its positive norm grows logN. Full trace-space remainders and each old-background response must be paid. D2 is independently testing this, initially equal radii; the variable radii above require the correctly weighted space with diagonal weights sqrt(b_i). This is an unproved current candidate tool, not an assumed inverse.

Even if such an inverse is established, the actual plane RHS grows in the natural sequence norm, and uniform inverse does not imply the densities stay at their isolated values. The actual coherent incident depletion can change the desired b_i/r_i weights. No free complex charges may be installed. The next source-specific question is whether the fully solved densities produce a useful coefficient of F with a controlled entire remainder.

## Endpoints and old mechanisms
Identical common array walls, if preserved exposed after whole-material attachment, cannot be treated as a distinct CB equality endpoint; the old C033/C097 mechanism is relevant. An intermediate common array is a finite test only. Breaking those walls requires an actual perturbation estimate and both source returns. Sending N or R to infinity changes support; shrinking roots changes reach/strong regularity. Neither is a legal endpoint.

A shadow or amplitude-attenuation limit alone is old-type approximation, not a solution to original coefficient-one p. No inverse or exact root is inferred from the angular norm calculation. New value would have to be a complete useful finite feedback estimate on actual sources/geometry, beyond old prefix-small or cone-closure calculations. Otherwise this route remains a specifically tested mechanism boundary.

