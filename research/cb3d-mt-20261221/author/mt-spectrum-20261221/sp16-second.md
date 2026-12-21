# The quadratic central response and the exact physical seam coordinates

Use **sp16-first** (P1)–(P12). All shape directions in this chapter are fixed members of bounded sets in finite-dimensional profile spaces, with their first parameter derivatives bounded. Put \(p_1=P'(0)=b^{5/2}\), keep \(H_1\) from (P2), and write
\[
        H_2=\delta^{r-1}\frac U{P(U)}
                  k(U/\delta,\theta)\gamma(A/\delta).            \tag{P13}
\]
The smooth real \(k\) has compact transverse support, angular frequencies \(0,\pm2\), and starts at degree \(r-1\) or higher at zero. We use \(H_1,H_2\) for the two shifts also denoted \(s_1,s_2\) in the return, with wall restrictions \(h_1,h_2\). The frequency-one conjugation and dephasing are fixed as in (B1). Denote by \(L_C\) the fixed unshifted central operator and by \(R_C\) its outgoing zero-boundary inverse. All form derivatives in this chapter are taken at that reference, before any smoothing or trial changes. Define
\[
 \begin{split}
      Z_{10}&=\mathscr L H_1=R_C K'_0[H_1]V,\\
      Z_2&=R_C\{K'_0[H_2]V+K'_0[H_1]Z_{10}
                                  +\tfrac12 K''_0[H_1,H_1]V\}.
 \end{split}                                                       \tag{P14}
\]
These are genuine global central inverses on local form sources. The term \(Z_2\) does not depend on any trial field or earlier displacement. We prove the scaled signal formulas, including the unscaled estimates for extraneous angular modes required in **edge-circle-signal** §4, and the regularity used in the physical return. No rotational invariance of the central inverse is assumed.

## 1. Material and Euler terms

Define the Euler fields by
\[
  E_1=Z_{10}-H_1 V_A,\qquad
  E_2=Z_2-H_2 V_A-H_1\partial_A E_1-\tfrac12 H_1^2 V_{AA}.        \tag{P15}
\]
The local subtractions are extended by zero elsewhere. Then \(E_1,E_2\) are homogeneous outgoing solutions on the unshifted central exterior in the chosen conjugation. Their bottom data are
\[
                  -P h_1,\qquad -P h_2-h_1\partial_A E_1 .        \tag{P16}
\]
To check this, use the formal displacement \(\sigma H_1+\sigma^2 H_2\) of \(A\). Expanding the pullback of \(V+\sigma E_1+\sigma^2 E_2\) gives material terms \(Z_{10},Z_2\). Its variational equation at the two orders is exactly (P14), with the comparison needed only near the support since every changed coefficient is supported there. Equivalently the equation at first order for \(E_1\) follows by differentiating the pullback of the local equation for \(V\), then that for \(E_2\) by the second expansion using the homogeneous equation for \(E_1\). These identities are interior differential identities and extend to the boundary by smoothness, without moving an unknown field through the wall. The subtractions are absent outside the chart, and both material terms have zero trace. Finally \(V_{AA}(0,U)=0\) by (AR5) with zero trace, proving (P16). Near the seam \(H_1\) vanishes for every fixed width. Thus for the purpose of the seam coefficients \(E_2=Z_2-H_2 V_A\) there. In particular \(E_2\) has real trace there since \(P h_2\) is real, and
\(\langle\Im E_2\rangle\)
satisfies the homogeneous real meridian equation of (AR3a) with zero bottom trace in that neighborhood. This last fact is exact: average (AR5) with \(\partial_\theta+i\), using the reference coefficients independent of \(\theta\) on the collar.

## 2. Leading data of the quadratic solution

Use \(t=U/\delta,\ y=A/\delta\), \(G=t\phi\), \(J_y=e^{-y|D_t|}\), and \(\mathcal K=|D_t|^{-1}\) on mean-zero functions on the real line. As in (SE3) the latter uses the kernel \(-\log|t-z|/\pi\) there. The conditions after (P11) include the four vanishing moments of \(G\) in the proof of (SE4). That proof, with \(m\) there replaced by \(a+1\), applies directly to \(E_1\). It gives on the support of \(h_1\)
\[
 \begin{split}
     \delta^{-a}\Re \partial_A E_1(0,\delta t,\theta)
                              &\longrightarrow |D_t|G(t,\theta),\\
     \delta^{-a-2}\Im\partial_A E_1(0,\delta t,\theta)
                              &\longrightarrow -\mathcal K\partial_\theta G(t,\theta).
 \end{split}                                                       \tag{P17}
\]
The convergence holds in every fixed smooth order of \(t,\theta\). Furthermore one can take the terms on the left before these rescalings to be the sum of local expressions with only angular frequencies \(1,-1\) and a remainder \(O(\delta^{a+2+4D})\) in **unscaled** smooth norms on this chart to any prescribed fixed order. Indeed the volume construction of (B10) through sufficiently many terms has just these frequencies in the dephased coordinates of the two real components. In the residual argument after (SE4) use \(|\widehat G(\delta\xi)|\le C\delta^{4D}|\xi|^{4D}\) and subtract the Taylor polynomial through order \(4D-1\) in the source variable on the separated transition, taking sufficiently many extra parametrix terms. This gives the asserted bound after application of the fixed exterior inverse. Each such statement is for a finite desired order. Using more terms to obtain higher estimates leaves the exact response unchanged.

Let \(\mathcal E=\operatorname{span}_{\mathbb R}\{1,\cos2\theta,\sin2\theta\}\). Thus the bottom data of \(E_2\) are
\[
        \delta^r R_\delta(t,\theta)
                      +i\delta^{r+2} S_\delta(t,\theta)+e_\delta, \tag{P18}
\]
where \(R_\delta,S_\delta\) are real, take values in \(\mathcal E\) in the angle and have fixed compact transverse support. In each required fixed smooth norm of \(t,\theta\) the limits are
\[
       R_*=-t k-p_1^{-1}\phi |D_t|G,\qquad
       S_*=p_1^{-1}\phi\mathcal K\,\partial_\theta G.               \tag{P19}
\]
The notation \(S_\delta\) for this imaginary profile is local to this chapter, unrelated to the smoothing in (P7). Indeed \(h_1/\delta^a\to\phi/p_1\) and (P17) applies to (P16). The error \(e_\delta\) comes only from multiplication of the smooth central remainder in (P17) by \(h_1\). In any fixed number of angular derivatives, using at most \(2D\) additional physical derivatives, it is \(O(\delta^{r+2+2D})\), with any harmless smaller power if a Hölder estimate is taken. It is supported in \(U\asymp\delta\).

Here and below the effect of this error on the needed unscaled seam traces is \(o(1)\), including all required angular orders. For the finite orders up to \(D\) in angle and total meridian orders up to \(r+6\), this follows directly from fixed inverse and local boundary estimates using at most \(2D\) derivatives on the data. If a higher fixed angular order is desired, the same argument uses angular differentiations in the rotational collar first. One can cut off a thin rotational Dirichlet tube as in §3 of **cost14-price**, solve with this datum there and commute angular derivatives with its equation. The difference from the global response is controlled in every fixed smooth order on the smaller tube by the separated commutator, uniformly in terms of the \(C^0\) norm of the datum. In fact the tube kernel from the support to the commutator is smooth, and the central inverse on that separated source has the required bounds. This proves the assertion using the higher angular derivative bounds of the datum and only fixed meridian orders. No angular modes of the true exterior solution have been set to zero.

## 3. All the needed scaled Euler jets

Let \([Z]_j\) now denote the transverse homogeneous Taylor polynomial at zero of degree \(j\) in the two displayed variables, with the angular coefficient function left intact. For a polynomial originally in \(A,U\) use its same coefficients in \(y,t\) when comparing with the following limits. Define for any compactly supported smooth real profile \(R\) the regularized primitive
\[
   \mathcal T_R(y,t,\theta)=\frac1{2\pi}\int_{\mathbb R}
        \frac{e^{itv-y|v|}-\mathbf1_{|v|\le1}}{|v|}
                               \widehat R(v,\theta)\,dv .          \tag{P20}
\]
It is smooth up to the half-plane boundary, \(\partial_y\mathcal T_R=-J_y R\), and harmonic in \(y,t\). Its additive constant does not affect any homogeneous degree \(\ge2\) of \(y\mathcal T_R\).

For \(0\le j\le r+4\), in every fixed angular order one has
\[
 \begin{split}
    \delta^{j-r}[\Re E_2]_j
                    &\longrightarrow [J_y R_*]_j,\\
    \delta^{j-r}[\Im E_2]_{j+2}
                    &\longrightarrow
                         [J_y S_*+y\partial_\theta\mathcal T_{R_*}]_{j+2}.
 \end{split}                                                       \tag{P21}
\]
These are coefficients in the **reference** undeformed chart. The imaginary constant at the seam is zero and its first degree is bounded by \(C\delta^{r+1}(1+|\log\delta|)\). In particular the lower degrees omitted from a higher triangular change of coordinates contribute \(o(1)\) after scaling for that higher degree. Moreover all terms of \(E_2\) outside \(\mathcal E\) in these unscaled jets are \(o(1)\), not merely bounded after scaling.

Here are details of the uniform limits and the unscaled assertion. Apply the volume expansion of (B10) with \(n=0,\pm2\) to the finite angular data in (P18), now using a **positive** Dirichlet datum. The omitted low joint frequencies and the full global return have unscaled \(C^q\) error \(O(\delta^{r+1})\) on the chart for any desired fixed \(q\), by the \(L^1\) source estimate in **arc-multiplier** §3. This is sufficient even at the lowest claimed scaled orders. Use the preceding separate estimate for \(e_\delta\). The dephased mode rule here is to take the half-sum of the \(n+1,n-1\) propagators on the real components and their difference divided by \(2i\) from the real to the imaginary coordinate, with the negative of that difference from the imaginary to the real coordinate. The incoming conjugate is used for the second propagator if one uses the global inverse. The local coefficients in (B10) are the same real differential coefficients for both. Thus the local terms have frequencies only in \(\mathcal E\), and the unscaled assertion follows.

For the half-sum the amplitude on \(e^{i\xi U}\) is \(e^{-\lambda A}\) plus terms of order \(\lambda^{-1}\) for \(\lambda=(\xi^2+n^2)^{1/2}\ge1\). For the difference divided by \(2i\), the first term and remainder are
\[
          -\frac{n}{i\lambda^2}(\lambda A)e^{-\lambda A}
                          +O(\lambda^{-3}) .                      \tag{P22}
\]
As after (SE4), the first odd insertion at fixed \(n\) is \(2n/\lambda^2\) times the shift sign, because \(v(0,U)=1\). Solving the decaying constant-coefficient equation with zero increment at the bottom gives (P22). All further insertions with this parity cost at least one more inverse power. The terms and remainder estimates are for bounded smooth amplitudes in \(\lambda A,U\), after factoring the respective powers, with any fixed number of these derivatives. These statements apply to each chosen finite parametrix truncation, with the global errors already bounded.

For the half-sum, put \(v=\delta\xi\) in the Fourier integral with boundary transform \(\delta\widehat R_\delta(\delta\xi)\) or \(\delta\widehat S_\delta(\delta\xi)\) after removing its amplitude power. Scaled derivatives in \(y,t\) of order \(h\) cost at most \(C_h(\delta\lambda)^h\) for \(\lambda\ge1\), including derivatives of the slow coefficient. The leading term converges by dominated convergence to the indicated Poisson extension. The errors have an extra factor \(\lambda^{-1}\) and tend to zero, at worst \(O(\delta(1+|\log\delta|))\) at degree zero. The imaginary-to-real transfer already has an extra factor \(\delta^2\) and causes no difficulty.

In the real-to-imaginary transfer divide the amplitude additionally by \(\delta^2\). For a scaled jet of degree \(h\ge2\), the leading term of (P22) at the origin gives the derivatives of \(y\partial_\theta\mathcal T_{R_*}\), since
\[
          -\frac{n}{i}\,
            \frac{y e^{-y\sqrt{v^2+\delta^2 n^2}}}
                 {\sqrt{v^2+\delta^2 n^2}}
\]
is the amplitude before the tangential exponential. There is at least one additional derivative after differentiating \(y\), making the resulting multiplier locally integrable at \(v=0\). The sign is \(+i n\). The bound on a differentiated remainder, including the extra division, is
\(C_h\delta^{h-2}\lambda^{h-3}\), at most
\(C_h'\delta(|v|+\delta)^{h-3}\)
on the cutoff with fixed \(n\). Its integral is \(o(1)\) against the uniformly rapidly decreasing transforms, also for \(h=2\). For the first derivative the principal integral costs \(O(1+|\log\delta|)\) and the remainder costs \(O(1)\) by integrating \(C\delta(|v|+\delta)^{-2}\). The imaginary constant is zero by (P16) near the seam. This proves (P21) and the first-degree bound. All estimates include one derivative in the amplitudes because the central construction is linear plus quadratic in them.

## 4. Consequences for the exact calibration

In the notation of **edge-circle-signal** write
\[
     i_{j+2}=\left.[U^{j+1}]\partial_A\langle\Im E_2\rangle\right|_{A=0}
\]
for the divided normal coefficients. The angular mean in (P21) kills the derivative of the primitive. Using
\[
               \langle S_*\rangle=
                \frac{f\mathcal K(tg)-g\mathcal K(tf)}{2p_1}
\]
and the off-support kernel \(1/(\pi(t-z)^2)\) of \(-|D_t|\) near \(t=0\), we get
\[
      \delta^{j-r} i_{j+2}\ \longrightarrow\
        \frac{j+2}{2\pi p_1}\int_{\mathbb R}
            t^{-j-3}\big(f(t)\mathcal K(zg(z))(t)
                         -g(t)\mathcal K(zf(z))(t)\big)\,dt
                         \quad(r\le j\le r+3).                   \tag{P23}
\]
In particular the scaled limit does not depend on \(k\), and all coefficients \(i_1,\ldots,i_{r+1}\) tend to zero by (P21) and the low bound there. These are precisely the inputs for (D5).

For the part linear in \(k\) we have \(R_*=-t k,\ S_*=0\). Thus the real degree-\(j\) polynomial in (P21) is a planar harmonic with bottom coefficient \(-[t^j]t k\) and normal coefficient
\(\partial_t^{j-1}|D_t|(t k)(0)/(j-1)!\).
Call it \(B_j\), and let the harmonic \(T_{j+1}\) be the unique homogeneous primitive with \((T_{j+1})_y=B_j\). By (P20), \([\mathcal T_{R_*}]_{j+1}=-T_{j+1}\). So the imaginary degree \(j+2\) contribution is \(-y\partial_\theta T_{j+1}\), as in (D9). For the parts quadratic in \(f,g\) all scaled limits are finite. Passing to the physical coordinates of (B1) in the mirror rows gives the degree factors \(b^{-j}\) and \(b^{-j-2}\). Indeed the linear part is \(a_{\rm phys}=bA,\ u_{\rm phys}=bU\), and every higher Taylor term uses a lower coefficient bounded by (P21) or the first-degree bound with an extra power of \(\delta\) after scaling. The coordinate change has no angular dependence in the reference meridian chart. This proves all of §4 of **edge-circle-signal**, in particular smallness of every old projected row at \(j<r\) and of the unscaled out-of-band parts through \(j=r+4\). The scaled limits here supply the rank calculation. The exact unscaled cancellations still require (D10).

## 5. Weighted bounds, low projection and the strong product

For every fixed order needed through \(D\), the full material field obeys
\[
       \|\partial^j Z_2\|^*_{0,\beta;\mathrm{ball}}
               \le C\delta^r(\delta+d_*)^{-j}
                       \qquad(0\le j\le D) .                      \tag{P24}
\]
One can take balls of radii \(c(\delta+d_*)\) with some small fixed \(c>0\) in the working tube and the star scaled by the corresponding radius. At its outer edges use the larger chart. The estimates hold in each required smooth order away from the seam, with a uniform bound \(O(\delta^r)\) also at fixed separated observations.

For proof, the Euler datum (P18) has sup norm \(O(\delta^r)\) and scaled derivatives at scale \(\delta\) bounded by \(C\delta^r\) through the required orders, from (P17)–(P19) or the local estimates on \(E_1\). The true homogeneous Euler field has the same sup norm bound on the tube. For example use the bounded smooth central cavity between the wall and a fixed thin outer parallel surface. On that surface the separated Poisson kernel gives \(O(\delta^r)\). In the thin layer the first Dirichlet eigenvalue is greater than one by Poincaré in the normal direction. Comparison for each sign of each real physical coordinate against \(C\delta^r(1+A_0(s_0-A_0)/s_0^2)\) gives the bound, with \(A_0\) distance to the wall and \(s_0\) the fixed sufficiently small layer thickness. Indeed the \(-\Delta-1\) image of the barrier factor is positive by the bounded Laplacian of distance and the leading \(2/s_0^2\). The conjugation on the chart is smooth and invertible. Apply rescaled smooth Dirichlet estimates at radius comparable to \(\delta\) where \(d_*\lesssim\delta\), and radius comparable to \(d_*\) where the bottom datum is absent, with the latter range starting sufficiently far beyond the support. This gives (P24) for \(E_2\). For \(H_2 V_A\) the bound follows from \(V_A=O_1\). For \(H_1\partial_A E_1\) and \(H_1^2 V_{AA}\) it follows by their supports and the scale-\(\delta\) bounds in (SE4) or (P4), and smoothness of \(V\). Thus (P24) follows for \(Z_2\). In particular
\[
                     \|Z_2\|_{\mathcal B^{r-1}}
                                  \le C\delta^{1-\beta}           \tag{P25}
\]
through maximum \(D\). The ordinary Hölder bound uses the next derivative and the sup norm by interpolation. In the higher weighted seminorms multiply (P24) at order \(j\) by \(d_*^{j-r+1-\beta}\) and distinguish \(d_*\le\delta\) and \(d_*\ge\delta\).

The field \(Z_2\) lies in \(\mathcal Y\) of **arc-low**: its bottom trace is zero and its equation jets through the required low degrees vanish since the first shift is absent near the seam and the second starts in degree \(r-1\). For the low \(\mathcal J\) rows, (P15) has no contribution from the first shift and \(H_2V_A\) starts in degree \(r\). By (P21) and its first-degree estimate the low data are \(O(\delta^{r-L-1})\) in every fixed smooth angular norm. The same smallness holds for their lift into \(C^{D,\beta}\) and for the finitely normalized smooth norms after \(\mathcal C_L\) by (AR19). The exponent is deliberately relaxed. Thus \(\Pi Z_2=Z_2-\mathcal D\mathcal J Z_2\) obeys (P25) as well, and \(\Pi Z_2\) belongs to \(\mathcal X\). The projection here is important. One must not multiply an arbitrary unprojected nonvanishing low jet by coefficients of limited ordinary regularity and infer full high regularity of the product.

In particular the strong field comparison can include the term \(K_H\Pi Z_2\), with the **old** shift in (P1). Its flux and mass terms tend to zero in \(C^{D-1,\beta}\). Indeed the first form coefficients are bounded in \(\mathcal B^{p-1}\) and vanish in order 22. The gradient of \(\Pi Z_2\) is small in \(\mathcal B^{r-2}\) and vanishes in order 23. Use the product rule in **arc-low** §1 with \(k=r-2,\ l=19\), since \(k+l=r+17=D-1\). The order of each factor is available through the common maximum. The same argument covers terms with smooth flat coefficients and the low differentiated terms. Each estimate holds with one derivative of the inputs by the same bounds and the product rule.

For the other comparison needed at second order, on the annular support of \(H_1\), (P4) gives
\[
 \begin{split}
   &\delta^2\big\|
         K'_H[H_1] Z_1-K'_0[H_1]\mathscr L H_1
                            \big\|_{C^{D-2,\beta}_{\rm sc}}
                                         \le C\delta^{r+22},\\
   &\delta^2\big\|
         K''_H[H_1,H_1]\mathcal V-K''_0[H_1,H_1]V
                            \big\|_{C^{D-2,\beta}_{\rm sc}}
                                         \le C\delta^{r+22}.      \tag{P26}
 \end{split}
\]
Here \(K'_H,K''_H\) use the old chart with its smooth flat base changes, whereas the subscript zero on the comparison terms refers to the unsmoothed central operator. In the scaled form each \(H_1\) costs \(O(\delta^{a-1})\), the earlier shift in the coefficients gains \(\delta^{22}\), and the trial difference is \(O(\delta^{24})\). The first difference can use \(Z_1-\mathscr L H_1=O(\delta^{a+23})\) on these balls. The old vanishing bounds after scaling through order \(D\) follow from (B7) and (P1). This gives (P26) directly by differentiating products, and the strong ordinary errors go to zero since \(r+22>D+\beta\). The distinction between first-order compensation at a variable trial and second-order compensation at a fixed central field is what permits the exponents in these bounds.
