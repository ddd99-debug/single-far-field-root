# C158 actual P16/n40 node error, author-side refinement

This is an error bound for the SAME saved surface_006 node graph, not a new computation or accepted physical result. It can be used to rerun only the rational audit and retain the existing node production unchanged.

Write u=2^-53 and e_pi=2^-51. The inherited exact Machin check proves |PI-pi|<e_pi. For theta_j=(2j+1)pi/80, j=0,...,39, the actual NumPy construction multiplies the exact integer m=2j+1<=79 by the frozen PI and divides by80. Under the stated IEEE premises its absolute error is bounded by

    e_theta <=e_pi+u*(22/7+e_pi)*(2+u)+10*2^-1074 <2^-49.

This uses m/80<1, bounds both multiplication and division rounding, and retains underflow. The displayed sincos implementation, already checked at actual inputs, has absolute cosine error<2^-40. Since real cosine is1-Lipschitz,

    |computed_node-cos(theta_j)| <2^-40+2^-49.

Every centre ((i+.5)*2/16-1), i=0,...,15, is exactly representable and all its construction operations are exact. The node is divided by16 and added to that centre. One may conservatively bound those two operations by IEEE rather than relying on exact power-of-two division. Thus the total error from the intended exact affine Gauss node is at most

    (2^-40+2^-49)/16
      +u*(1+2^-40)/16
      +u*(1+(2^-40+2^-49)/16+u*(1+2^-40)/16)
      +10*2^-1074
       < 2^-44+2^-51.

The final upper bound is about one quarter of the current2^-42 allowance. All comparisons can be checked using Fraction without a new surface evaluation. This includes the angle error in the use of sincos, not merely its error relative to its already rounded argument.

If used, freeze a NEW audit revision, check it matches actual P=16,n=40 node production and its source/evaluator hashes, and retain the old audit. The complete arithmetic, spatial interpolation and frequency tails still have to be combined; the refinement alone certifies no new physical cell.
