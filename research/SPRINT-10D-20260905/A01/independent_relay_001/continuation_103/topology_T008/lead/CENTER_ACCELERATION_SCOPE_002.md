# Where the second barycenter term goes

AUTHOR_RESEARCH / correction of a possible overinterpretation, not a changed
formula in ACTUAL_SECOND_VARIATION_001.md. That formula must be retained in a
physical fold calculation, but does not create an extra independent core row.

At a full exact state with epsilon=1-t>0, write tau=(nu_A.e3,nu_B.e3).
Differentiate translation covariance of the complete field with D=partial_3-i.
The incident satisfies Dg=epsilon R_z because Dp=0. Both zero-wall gradients
are normal, so the actual full-wall identity is

                 L tau=-epsilon M R_z.                       (1)

Also ell_A(tau_A)=1 by the divergence theorem and center(A)=0. In the base
normal coordinate chart of the preceding note set

 B_h=|A|^(-1) integral_Awall (nu_A,3+H_A y3)h_A^2 dS.

The physical second-order constraint is ell_A(k_A)=-B_h. Write
k=k^0-B_h tau with ell_A(k_A^0)=0. The terms in the complete second boundary
equation containing k and z_ss become exactly

 L k + epsilon M R_z z_ss
       =L k^0+epsilon M R_z(z_ss+B_h).                         (2)

Thus this particular quadratic term changes the required true center-coordinate
acceleration; it is not an independently adjustable loading, and cannot alone
be called a new cokernel obstruction. The remaining quadratic source terms
involving z_s, the full W normal derivatives, real wall motion, phase transport,
area/modulus changes and all high-row feedback remain and cannot be dropped.

If an actual compatibility map is constructed as the quotient after the full
ungauged wall solve, (1) implies that it annihilates M R_z. The same cancellation
must be implemented when solving for (k^0,z_ss+B_h) in a centered reduction.
It does not assert closed range, a fixed cokernel dimension, or a uniformly
bounded high-row inverse away from the old chart. At epsilon=0, (1) reads
L tau=0 and (2) loses its source-center term; division by epsilon is unlawful.

This calculation is a check on geometry versus gauge cost. It supplies no
attained positive-t fold point, sign of t_ss, or state beyond the old SECTION.
