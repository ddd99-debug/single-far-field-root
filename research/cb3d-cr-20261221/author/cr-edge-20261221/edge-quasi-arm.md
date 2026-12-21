# Quasi-rotational buried collars without a restriction on the common profile

## AQ1. Result

Use the physical one-room mirror hypotheses of CP and the circular coordinates of E. There is no hidden common fluid. Write $a=H_A(u,\theta)$ for the smooth wall. On the buried arm assume
$$
 \sup_{\theta,\theta'}|H_A(-x,\theta)-H_A(-x,\theta')|
         \le C\exp[-c/(x\log(1/x))]\qquad(0<x<x_*).              \tag{AQ1}
$$

**Theorem AQ.** A physical mirror match is impossible. Here (AQ1) is imposed only on the angular oscillation. The reference profile can be arbitrary smooth, with no sign or decay assumption on its departure from the confocal paraboloid. No angular analyticity, prescribed pressure amplitude, wall five-jet or agreement with a formal Taylor series on an open interval is assumed.

We use J4 and the formal CP argument, AG, KR, and the one-mode algebra and finite pressure calculations of FB. We give the details needed to replace the exponential angular estimates of FB, its common-sector endpoint identity, its angular analyticity arguments and its large-weight subsequences. The point of AG is that the limiting collinearity test is available for the actual smooth data before truncation. The angular truncations below depend on radius and their errors are retained.

Assume a match. Since (AQ1) implies (J1), J4 supplies the independence and finite orders in all cosine channels. CP3–CP5 then give the zero Taylor series of the entire wall in coordinates (K1). We use $Y=\sqrt{\rho/b}\,Z$, $\xi=s+it,\eta=s-it$, and the separated equation and formal pressure of FB1. These are precisely the physical glued field and jets of J4 and K1. For brevity write
$
                 \mathfrak d_a(r)=\exp[-a/(r\log(1/r))]
$$
for positive $a$ and small $r$. In this chapter constants in such exponents can decrease finitely many times. Polynomial factors of $r^{-1}$ are absorbed by that change.

At fixed radius $r=|\xi|$, parametrize the actual negative arm by $\xi=-r e^{-i\delta_{\rm act}(r,\theta)}$. Its angular oscillation is bounded by $C \mathfrak d_{a_*}(r)$ for some $a_*>0$. Indeed the original to confocal change is a smooth diffeomorphism, and projection onto this radius along each negative graph is a smooth change of parameter with absolute derivative bounded away from zero. Comparing two graphs at a common original parameter costs (AQ1), then returning to a common radius costs a bounded factor by the mean value theorem. The change to argument loses at most one power of $r^{-1}$. All the $\delta_{\rm act}$ are flat. For small enough radii put
$$
       \delta(r)=\operatorname{avg}_{\theta}\delta_{\rm act}(r,\theta)
                           +\mathfrak d_{a_* /2}(r),\qquad h(r)=r\delta(r).
$$
Then (AG4) is an artificial smooth sector of complete circles strictly in the real fluid, also at both limiting sides for every $r>0$. The side values are bounded by $C \mathfrak d_a(r)$ for some $a>0$, by integrating bounded physical derivatives from the actual walls. Reflection interchanges the two sides. We will use exactly this scalar $h$ in the weighted estimates. If $|h|\le C \mathfrak d_{a'}$ for any $a'>0$, the **actual** negative graph satisfies (KR1) after the smooth changes of parameter just used. This gives a contradiction by KR. In particular suppose from now on that $h$ exceeds every such rate and is nonzero arbitrarily close to zero.

## AQ2. Variable cutoff and true modal bounds

Write $m_n=2+|n|$ and
$$
       q_n=\sqrt{m_n/\log(e+m_n)},\qquad
       R_n=\min\left(R_*,\,\frac{\epsilon}{\sqrt{m_n\log(e+m_n)}}\right),
                          \qquad b_n(c)=e^{-c q_n}.               \tag{AQ2}
$$
Here $R_*$ is fixed small, $\epsilon>0$ will be sufficiently small. Constants are uniform in the Fourier index. We can use the following two estimates, for any fixed number of derivatives.

* For $r\le 2R_n$, the real modal bounds at points of $D$ with modulus $\le 2r$ and the common jets at zero are $C b_n(c)$. The same estimates hold for the Taylor remainders with their proper powers of radius.
* For $r\ge R_n/2$, $r$ small, the real modal bounds on this same set are $C_k m_n^{-k}\mathfrak d_a(r)$ for any fixed $k$, with constants allowed to depend on $\epsilon$.

To see this, for large $|n|$ the meridian equation in $D$ is of the form $(-\Delta+V_n)Y_n=0$, $V_n\ge c_0 n^2$ on the whole sector by (K4). On its part $|\xi|\le R$ use the positive comparison function
$$
             C\big(\mathfrak d_a(R)+\exp[-\kappa |n|(R^2-|\xi|^2)/R]\big).
$$
It dominates both boundary values and the outer circle and is a supersolution for $\kappa$ small if $|n|R$ is sufficiently large. Indeed the Laplacian of the exponential divided by itself is $4\kappa|n|/R+4\kappa^2 n^2|\xi|^2/R^2$. The vertex causes no issue by continuity and vanishing. Apply the maximum principle to every real projection. For the first estimate use $R=1/\sqrt{m_n\log(e+m_n)}$ and small $\epsilon$, enlarging the factor $2$ on the target radius to $3$ if needed. This gives $b_n(c)$ with $c$ independent of sufficiently small $\epsilon$. For the second estimate use $R=6r$ and observe $|n|r\ge c_\epsilon/(r\log(1/r))$ for large $n$ and $r\ge R_n/2$. This follows first at $R_n/2$ by (AQ2) and then by monotonicity. Finitely many indices can be treated by increasing constants on the appropriate radius sets.

All derivatives of any fixed order have uniform real bounds with arbitrary inverse powers of $m_n$ by angular integration by parts. To retain a fraction of the exponential bound for a fixed real meridian derivative of order $k$, use a uniform interior cone at each point of the sector on a slightly larger radius set. Such cones exist also at the vertex since the two transverse sides are smooth. On a cone of size $l$ the bound by Taylor interpolation through degree $2k+1$ is $C_k(l^{-k}\sup|Y_n|+l^{k+2})$. Take $l$ equal to a sufficiently small power of the value bound, for example its power $1/(2k+2)$, using the available radius margin. This gives the derivative bounds, with a fixed reduction of the exponential rate. Combining by geometric mean with the inverse polynomial estimates supplies any required $m_n^{-k}$ in the second assertion. Integrating derivatives along the sector paths of FB2 gives the remainder assertion for the first.

For each mode separately form the continuation of (FB2). On the products of size at most $R_n$ the construction and any specified finite number of derivatives have the first type of bounds above, with a reduced $c>0$. Indeed the costs of the Riemann kernels are at most
$$
               C m_n^C e^{C m_n R_n} .
$$
These are absorbed since $m_n R_n\le\epsilon q_n$ and we choose $\epsilon$ small. The same applies to any specified finite chain of the operator calculations of FB3–FB5. One may take $\epsilon$ after fixing the finite orders being tested, always independently of the growing Mellin weight. Fixed Taylor expansions and their differentiated remainder estimates thus hold as in FB2, now with $b_n(c)$ in place of exponential decay in $|n|$.

For $r\ge R_n/2$ we use the second real estimate **with (AG2)** on (AG5). The geodesics have size at most $2r$ by the chord estimate. Thus the true endpoint values have bounds
$$
                 C_k m_n^{-k}\mathfrak d_a(r)                              \tag{AQ3}
$$
even though the general Riemann kernel estimate need not be summable for these indices. In particular (AG7) is a test of the full field and its discarded tail is controlled. We have not truncated a zero graph and then assumed the truncated graph was exact.

## AQ3. The retained finite transfer equations

We now justify the version of (FB13) used here. Keep the exact $H_N,F_N,z=N+i\lambda$ of FB5 for the smooth cutoff of $h$ near zero, with $N$ large on the grid of integers plus $1/8$. Write
$$
                  K_N(C)=(C N\log(e+N))^N .                      \tag{AQ4}
$$
In estimates the constant $C$ may increase for a fixed finite collection of operations. All shifts of the weight in the proof are by fixed integers. For every fixed order of the endpoint test of FB5, its same coefficients $b_l$ satisfy
$$
 \left\|\sum_{l=0}^m b_l(z+q-l)H_{N+q-l}\right\|_2
         \le C_m F_{N+q-m-1}+K_N(C_m) .                          \tag{AQ5}
$$
This holds for the determinant or the differences of component ratios as in that test. We detail the estimates because uniform fixed-radius exponential bounds in the angular variable have been removed.

### Straight rays

On $r\le R_n$ perform FB3 for each characteristic datum $f_n$, extending in angle to the straight rays by the same cubic Taylor extension. Its Cauchy–Riemann error in (FB3) has $b_n(c)$ in place of $e^{-c|n|}$. Indeed at the true edge of $D$ it vanishes with its first derivative. The extra angular length to the straight ray is at most $|\delta|$, which is flat, so one of the two factors of $|\delta|$ absorbs all fixed powers in the estimate. This concerns the artificial edge of $D$, at which the physical field is in the open fluid. The radial constructions $W_{\omega,n}$ and the identities (FB7)–(FB8) use the exact one-mode operators, unchanged. Their bounds and the deformations of FB3 use the preceding absorption of the finite kernel costs. In particular the error for the negative identity (FB5), when a sufficiently long pressure polynomial $\pi_*$ is used, is
$$
 \left|W_{-1,n}(r)+\pi_{*,n}(-r)h(r)\right|
       \le C_M b_n(c)\big(E_M(r)+\mathfrak d_a(r)\big),\quad
 E_M(r)=r^M |h(r)|+\int_0^r x^M|h(x)|\,dx .                      \tag{AQ6}
$$
Here and below $\omega\in\{1,i,-i,-1\}$ marks the same argument as in FB3. In fact the only additional error in (FB5) is the value on the artificial negative side, bounded both by $C \mathfrak d_a(r)$ and by $C b_n(c)$ by AQ2, giving their product after halving exponents. Rotating to the straight pair costs the same (FB4) error with $b_n(c)$, whichever sign $\delta$ has, exactly by the path and jet estimates in FB3. The Cauchy–Riemann errors for the auxiliary $d_a$ of (FB8) have the $C_M b_n(c) E_M$ bound as well. These auxiliary functions are flat by the formal zero trace.

For the positive endpoint identity use the **actual** (AG7), at $\beta=i r\exp[-i\max(0,\delta(r))]$ and its lower counterpart. In the retained modes $r\le R_n$ move the true value to the straight diagonal construction of FB3. The path deformation error and the flat diagonal angular derivative cost $C_M b_n(c)E_M(r)$ by that argument. More explicitly, the radial characteristic operator consists of point evaluation and holomorphic integration kernels on a full small disk. The difference between actual and straight paths is bounded by integration of the Cauchy–Riemann error over their intermediate region by Stokes' formula. It uses only radii at most $r$. The change of the final diagonal angle is at most $|h|/r$, and every formal coefficient of the diagonal is zero, giving the bound with arbitrary $M$. Replacing the pressure polynomial at the limiting point by its value at $\pm ir$ when multiplied by this flat diagonal also costs that bound.

Take a fixed smooth cutoff $\chi_n(r)=\chi(r/R_n)$ equal to one up to $R_n/2$ and zero beyond $R_n$, using the same scaled cutoff for every mode. Put
$$
                   W_\omega^\chi(r,\theta)=
                            \sum_n\chi_n(r)W_{\omega,n}(r)e^{in\theta}.
$$
For $\omega=\pm i$, all omissions from the true endpoint have sum bounded by $C \mathfrak d_a(r)$ by (AQ3). Consequently on the subarcs used for (AG7),
$$
 |\det(\pi_*(\omega r),W^\chi_\omega)|
   \le C_M\big(r^M|W^\chi_\omega|+E_M(r)+\mathfrak d_a(r)\big) .           \tag{AQ7}
$$
The norm refers to the pair of components at the stated angle. This is the version of (FB6) needed below.

### Cutoff costs at large Mellin weights

We specify why (AQ6)–(AQ7) suffice with (AQ4). Any fixed negative power of radius times $\mathfrak d_a(r)$ on a fixed small interval has weighted $L^2(dr/r)$ norm at weight $N$ bounded by $K_N(C)$, by the substitution $t=1/r$ and the supremum estimate of J3 or KR3. For any fixed $c>0$ and $k$,
$$
                  \sum_n m_n^k b_n(c)(2/R_n)^{N+k}
                                      \le K_N(C) .              \tag{AQ8}
$$
Indeed $2/R_n\le C q_n\log(e+q_n)$, so retain half the decay for summation and bound the supremum of $(C q\log(e+q))^{N+k}e^{-c q/2}$ by $K_N(C')$. This follows by writing $q=N u$ for $u\ge1$ and using boundedness of $u(1+\log u)e^{-c u/4}$. Fixed powers of $N\log(e+N)$ are absorbed in the constant raised to $N$.

In each mode apply the cutoff to the flat inputs and outputs of (FB8). The error of the Cauchy–Riemann equation for the cutoff has the preceding bound on $r\le R_n$, plus terms supported on $R_n/2\le r\le R_n$ of size at most $C m_n^C b_n(c)$, allowing fixed inverse powers of $R_n$ by (AQ2). The latter costs (AQ8) after summation. Multiplication by the common cutoff preserves the middle identity of (FB8). For the first and third identities one may pull the cutoff inside an integral if one includes the error on this same annulus. The input is bounded by $C b_n(c)$ and the kernel cost is absorbed as in AQ2. For the finite homogeneous expansions integrate the cut-off inputs on the entire half-line as in FB5. Outside $r<R_n$ their outputs have at most fixed polynomial growth in $1+r$ with bound $C m_n^C b_n(c)$ at unit scale, so that the same (AQ8) controls the reinstated cutoff. For the common $h$ multiplied by a finite angular coefficient this argument applies as well since every such coefficient has the $C b_n(c)$ estimate. We may therefore replace $\chi_n h$ by the common cutoff of $h$ in the homogeneous formulas.

For precision, Taylor remainder estimates on scaled kernels restricted to $r\le R_n$ can cost $R_n^{-m-1}$ after degree $m$. Take the Cauchy estimate on the disk of twice the radius in the kernel calculation of FB4. This costs only fixed polynomial factors in $m_n$ besides the stated $e^{C m_n R_n}$, and absorbs in a decreased $b_n(c)$. The scaled integral norm estimate of FB5 applies on this interval since all input radii are at most the output radius. The required finite chains of such estimates can be taken with successively decreased positive $c$ by choosing $\epsilon$ small enough at the start.

Now repeat the scalar propagation of (FB10) on the cutoff functions. Its denominator and its two uniformly bounded propagation factors are unchanged. In mode $n$, (FB11) becomes
$$
 \|\chi_n(W_\omega)_{i,n}\|_N
       \le C b_n(c)\big(F_{N-\ell_i}+K_N(C)\big)
                 \qquad (\omega=\pm i),                         \tag{AQ9}
$$
for a component beginning at pressure degree $\ell_i$. Indeed (AQ6) and the differentiated cutoff costs bound the inhomogeneous terms. For (AQ8) one may always leave a further factor $b_n(c')$ outside by using only part of the decay. The integral in $E_M$ is controlled by the scaled integral estimate with $M$ increased as needed. Apply the last identity in (FB8) on the specified radius sets with the same kernel absorption. This gives (AQ9). It also controls the $r^M |W^\chi_\omega|$ error in (AQ7) after summation.

The finite degree inversion of $S_\omega$ in FB5 is now justified exactly by (AQ9) and the scaled remainder estimates. Every fixed polynomial angular multiplier can be summed against $b_n(c)$, also after finitely many angular derivatives. Thus the pointwise determinant or ratio test (AQ7), after division by the fixed leading powers on the designated subarcs, gives precisely (AQ5) by the three transfer steps of FB5. Coefficients involve the **full** angular derivatives of the pressure jets. No size assumption on a fixed finite angular tail has been substituted into that calculation.

## AQ4. Weights on which the additional errors disappear

We show that the extra term in (AQ5) is harmless **unless KR already applies**. If the quantities $F_N^{1/N}/(N\log(e+N))$ are bounded on the indicated weight grid, then $|h(r)|\le C \mathfrak d_a(r)$ near zero. Indeed on $[r/2,2r]$ the weighted estimate gives
$$
 \|h\|_{L^2([r/2,2r],dx/x)}
                 \le (2 C r N\log(e+N))^N .
$$
Choose $N$ near a sufficiently small fixed positive multiple of $1/(r\log(1/r))$. The right side is bounded by $C \mathfrak d_a(r)$. Uniform boundedness of the log-coordinate derivative of the fixed smooth cutoff function $h$ gives a pointwise estimate of the same type. For instance an absolute value $b$ at the center persists at least as $b/2$ on an interval in log-coordinate of length $\ge c b$ for small $b$. Hence the actual wall obeys (KR1), already excluded.

In the remaining case choose record weights $N_j$ for
$$
               F_N^{1/N}/(N\log(e+N))
$$
at which this ratio tends to infinity. Comparison with $N_j-1$ gives
$$
 \frac{F_{N_j}}{F_{N_j-1}}\ge
              F_{N_j}^{1/N_j}\gg N_j\log(e+N_j),                 \tag{AQ10}
$$
where $\gg$ in this display means the ratio tends to infinity. Indeed the record implies $F_{N_j-1}^{1/(N_j-1)}\le F_{N_j}^{1/N_j}$. Hölder log-convexity of the weighted norms gives the same lower bound on successive quotients at every fixed nonnegative forward shift. At such shifts $K_N(C)=o(F_N)$ for every fixed $C$, even allowing any fixed polynomial factors and any fixed shifts on $K_N$. For any finite group of calculations use
$$
                          N=N_j+L
$$
with $L$ sufficiently large that every weight index in the estimates, including their lower remainder indices, stays at or above $N_j$. Then (FB9) and all the (FB13) bounds required at these weights hold by (AQ5). In particular the arguments giving (FB15)–(FB17) from two adjacent coefficients apply verbatim when those coefficients occur.

The high-frequency property used later in FB is even simpler on this subsequence. In the two-adjacent-coefficient case, at any of the finitely many required shifts denoted here by $N$, (FB15) and (AQ10) give for $0<\delta_0<1/2$
$$
 \|1_{\{|\lambda|\le N^{\delta_0}\}}H_N\|_2
       \le 2N\|H_N/z\|_2
       \le C N F_{N-1}=o(F_N).
$$
Reality of $h$ gives (FB18) and its required shifted versions, with the same conclusion if the cutoff in $\lambda$ uses a fixed adjacent weight. For the degree-six leading extraction in FB10 the two-adjacent-coefficient estimates have already been obtained at (FB34). Thus (FB18) is available there as well. No bound at intervening unused weights is needed. The contour argument (FB19)–(FB21), when invoked, uses estimates on these adjacent lines and the exact transforms of the same $h$. Its contour shifts remain valid since $h$ is smooth and flat. This accounts for all changes in that part of the proof.

## AQ5. Smooth angular jets in the finite pressure calculation

We explain why an analytic angular germ is not required in using FB7–FB10. For each physical real projection the first nonzero formal pressure degree exists by J4. It is $j-1$ with $j=2\bmod 4$ by the harmonic leading term, the formal zero axes and the symmetry. Moreover a nonzero real projection cannot have all its formal pressure coefficients identically zero on any nonempty angular arc. If it did, the equation solved for the second $t$ derivative and the zero formal trace would annihilate all the field jets on that arc, including their angular derivatives. Take an interior point of the arc and the actual smooth physical field of $A$ up to its original smooth wall there. This field cannot be flat at the point by the finite-order argument of DP3. That argument uses the smooth **own** boundary and odd reflection of the lifted harmonic projection in normal coordinates, with the elementary frequency bound for the resulting Lipschitz metric. All these hypotheses hold here at the seam for the one obstacle. Nontriviality follows from the unit incident projection on an unbounded sequence of planes and decay of the outgoing field. The auxiliary envelope corner is not used as a smooth boundary.

Let $j$ be the first nonzero common vector order and $C=(C_1,C_2)$ its pressure coefficient. On any interval where $C\ne0$ we can rotate the real basis to ensure both entries are nonzero on a smaller interval about any selected point. Apply (FB27) with equal orders and (AQ5) at the weights of AQ4. A nonzero constant difference at any such point is forbidden by (FB24)–(FB25). Thus
$$
          \det(C,LC)=0,\qquad L=b^2+1/4+\partial_\theta^2 .
$$
At zeros of $C$ the equation also holds. Hence $\det(C,C')$ is constant on the whole circle by differentiation, with no use of analytic continuation in $\theta$.

If this constant were zero, $C$ would have fixed direction on some open arc with $C\ne0$. Cancel that direction in the second projection there. This projection has a first nonzero coefficient on the arc by the previous paragraph, at some higher order $j_2$. Shrink to an interval on which both of the now distinct leading coefficients are nonzero. Use the distinct-order calculation of (FB27) there. To justify a **local** starting order, use the global leading order for the norm (AQ9), and take the truncations in (AQ6)–(AQ7) and the finite inversion deeper by the difference of orders. Terms at lower pressure degrees on the arc vanish there with all their angular derivatives. Each finite homogeneous coefficient acts by a polynomial in $\partial_\theta^2$, so these terms vanish also in the coefficient formulas on that arc. The remainders after division by the local leading powers are controlled by (AQ9) with the extra truncation depth. Thus (AQ5) holds for the differing orders used at these angles.

For clarity the alternative in (FB27) now has exactly the same force. The constant term difference at relative degree two either is nonzero, excluded by (FB25), or $LC_i/((j_i+1)C_i)$ is common at the selected point. In the latter case $T=4b^2-2L$ gives a nonzero constant difference at degree three. The degree-two difference vanishes identically in the Mellin exponent if the common value is zero. Otherwise its $1/z$ coefficient is nonzero and (FB25)–(FB26) give the sign case (FB19), impossible by the argument using (FB20)–(FB21) and AQ4. This excludes the zero constant Wronskian.

We have reached (FB28) globally with a smooth real $v$ and nonzero constant Wronskian. In particular $C$ never vanishes. If $v$ is constant, the first higher pressure datum $D$ not a constant multiple of $C$ in FB8 exists by J4 in place of CP2. Otherwise all jets would be supported on one eigenvalue of $\partial_\theta^2$ and some cosine channel would be flat. The calculations (FB29)–(FB30) use only pointwise values and derivatives. A nonconstant multiplier of $C$ in $D$ is detected at an angle where its derivative is nonzero, and a pointwise independent $D$ at an angle of independence. The same alternatives just used, with $k=j+m$ in place of the second order, exclude this case.

For nonconstant $v$ use the determinant calculation (FB31)–(FB43). At any point one can work on an arc where one of the leading entries does not vanish, by (AG7). The normalized bracket uses the global nonzero constant Wronskian. Hence the calculation is valid at every point, using (AQ5) and the weights of AQ4. More explicitly choose a point with $v'\ne0$ in (FB34) to get (FB15)–(FB17), (FB35) and (FB36) on the weight subsequence. For any other point use the linear combination with this base point annihilating $v'$ in FB10. Both estimates hold on the same sequence, with arbitrarily many prescribed fixed shifts. This supplies each quotient identity in (FB37) pointwise on the whole circle, with subsequent (FB38)–(FB43) unchanged. No continuation of angular identities is needed. The final contradiction $v v'=\mathrm{const}\cdot v'$ is already impossible on an interval where $v'$ is nonzero.

Every alternative on the record sequence has now been excluded. The only other alternative gave (KR1), impossible for the original physical match. This proves AQ.

The argument used smoothness without a factorial hypothesis, the actual plane through J4 and the projected nontriviality, the actual exposed graph through the endpoint test (AG7), and the complete angular response. It does not exclude arbitrary angularly flat perturbations at slower rates, a nonrotational finite jet, or intersections with additional fluid components.
