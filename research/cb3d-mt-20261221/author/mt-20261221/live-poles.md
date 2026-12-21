# The new odd bound with moving positive poles

We only need radii $0<t_l\le s_*\ll r$ and zero inner cutoff. In (ED2), in addition to finite jets of any order at zero, take an arbitrary finite sum of tests
$$
        \partial_x\partial_t^j\big|_{x=0,t=t_l},
              \qquad 0\le j<m_l .
$$
Use distinct positive $t_l\le s_*$, counting each radius once with maximum prescribed order. Put $\mathscr S=\sum m_l t_l^2$. Each pole is at $z_l=(1+i)t_l/\sqrt2$ in the $z=a+iu$ plane. The new estimate is (ED3) with an additional factor
$$
                           \exp(C\mathscr S/r^2),                  \tag{MV1}
$$
also with the substitution (EB4). All constants are uniform in the locations, number and multiplicities of poles. The term independent of $\mathscr S$ in the estimate may increase by a fixed factor. One may take $s_*=r/1000$ after shrinking $r$ in the original proof.

Indeed all comparisons on and exterior to $d_0=r/10$ still hold, as does integration starting at the diagonal point on that circle. The even potential and odd sources retain antisymmetry. The side estimates at the images under $\Psi$ of the two full rays and outside their quadrant are unchanged: these points use balls in the negative measurement region or its mirror, all disjoint from the poles. In (ED8) the pole set is finite. Define the bounded coefficient $\beta$ to be zero there as well. The holomorphic reduction on its complement gives $H$ with a finite pole at zero and poles of order at most $C m_l$ at $z_l$. Indeed, the local distribution given by transposition has order at most $m_l+2$ since a test right hand side in $C^{m_l+2}$ gives bounded derivatives through $m_l$ of its Dirichlet inverse by coercivity, interior Sobolev estimates and embedding. Terms from other poles are smooth in this argument. On scaling a ball of radius comparable to the distance $s$ from the pole, disjoint from the others for sufficiently small $s$, the distribution norm on unit-scale tests of that order is $O(s^{-m_l-4})$. Interior estimates on the scaled homogeneous equation and one gradient cost give $O(s^{-m_l-5})$ for $w$ and the holomorphic representative near the pole. All growth constants can depend on the finite test. This proves the required order bound with an absolute multiplier. The smallness of the radius at which the growth bound starts does not enter the rest of the proof.

In the upper half-disk argument of (ED13) put $\xi_l=(\Psi^{-1}(z_l))^2$. Since $\Psi$ commutes with reflection, the inverse images are on the positive diagonal and $\xi_l$ is on the positive imaginary axis with $|\xi_l|\le 2t_l^2$. To the majorant on the right of (ED13) add
$$
            \sum_l C m_l
                       \log\left|\frac{\xi-\overline{\xi_l}}
                                            {\xi-\xi_l}\right|.    \tag{MV2}
$$
The summands are positive in the upper half-plane away from their poles and vanish on the real line. The logarithmic coefficients may be taken strictly larger than the pole orders. They dominate at sufficiently small circles about the poles, one finite test at a time. The boundary argument at zero works for each finite list by shrinking the inner side past every positive pole before letting it go to zero. This proves the majorant on the punctured half-disk with no constant depending on pole separations. At $d=d_0$ one has $|\xi|\ge c r^2$ and $|\xi_l|\le|\xi|/2$. Each logarithm is at most $C t_l^2/r^2$, by the triangle inequality. The unchanged absorption of the outer-boundary factor strictly below one proves (MV1). Both the original logarithmic weight and the general profiles of (EB3) use exactly this estimate. Passage to any finite or countable list of finite mass is by bounding every **finite linear combination** in the defining dual problem, not by positing a meromorphic function with infinitely many prescribed poles at an interior point.
