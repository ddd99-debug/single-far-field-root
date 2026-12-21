# Extra sector weights for the added circle profiles

## Y19. Bounds for the new analytic summands

For each of the added positive circle controls (Y.19), on the reference disk of (NC1) one can strengthen Y9 to include any **fixed** positive inverse power $|u|^{-A}$ and any fixed number $J$ of angular derivatives in the sum of the angular suprema. In particular use $A=4$ and $0\le J\le3$. This statement concerns the circle controls, which are flat, not the low Taylor polynomials of the original graph. It applies also after taking any angular truncations of these individual controls.

Here are details addressing the order of supremum and sum. In the proof of Y9 reserve fractions of the angular damping and of the two radial exponential factors. On the small reference disk, the $l$th summand in (Y.19), including the weight, has absolute value bounded by
$$
 C R^{-B}\sum_j |a_{j,l}|\,
   |u|^{-A}(1+|l|)^{J+4}
       e^{-c |l| |u|^2}
       e^{-c_\tau(\sqrt{|u|/R}+\sqrt{R/|u|})}.
$$
The profile polynomials, denominator $s/R$ and factors in (Y.20) have been absorbed by reducing $c_\tau$ and increasing $B$. For the latest insertion, $B$ is fixed independently of the new $R$, with constants allowed to depend on older radii. At a fixed finite list all constants are finite. The angular estimate holds on $|\Im\theta|\le c'\Re u$ as well, for a sufficiently small common $c'>0$ by the reserved positive lower bound of $d$. Indeed $\Re s\ge\Re u/2$ and the logarithm of the reference radius correction is exponentially flat, so after reserving half of the damping one still has $e^{-c |l|\Re u}\le e^{-c D |l| |u|^2}$. Use
$$
   (1+|l|)^{J+4} e^{-c |l| |u|^2}
                      \le C_J (1+|l|)^{-2}|u|^{-2(J+6)}
$$
on the small disk. The remaining radial supremum costs at most $C_{\tau,A,J} R^{-A-2(J+6)}$. Thus even the sum of the weighted suprema has polynomial cost. By Cauchy's estimate on a slightly smaller disk, any fixed number of ordinary $u$ derivatives can also be included, charging two additional inverse powers for each one.

Use this stronger norm in the allocations for the circle terms of Y15–Y18. Its cost exponents before the starting index is selected are fixed. The initial angular truncations converge in the norm by absolute convergence, and each newly inserted circle costs only the additional polynomial above, absorbed by choosing the starting thresholds and the smallness allocations accordingly. Subsequent grade corrections at the fixed list have finite such costs and may be required summably small as well. In particular the sum of the new terms in that norm can be made arbitrarily small. If needed the estimate holds also for evaluating this sum at the inverse positive parameter on a slightly smaller disk. Indeed that parameter differs from the identity by an exponentially flat term from V1; its required derivatives there are bounded by Y9 and Cauchy estimates on disks at scale $|u|^2$. The statement refers to the composed summands and does not split any nonlinear physical pressure into a sum of independent responses.
