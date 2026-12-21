# A physical vanishing-angular-diagonal family with a sharp fourth-order loss

## RY1. Result

Use the same actual MV2 initial members as in RD, the same angular selection, and $\eta=a^D$ with any fixed $D>4$. Use $t=\eta^{B_*}$ with sufficiently large fixed exponent for each prescribed finite set of small graph costs. We give real motions of the two buried arms and real variations of the exposed normal height. The leading tensor has $D_1=0$, $X\not\equiv0$ and its physical angular entry starts at $\eta^2$. The two leading inputs $F,R$ are both nonzero. The full projected profiles at orders two and three cancel and the leading $-2$ test of (RF.2) is zero. Nevertheless on the finite legal motions
$$
        \Phi_{\rm new}(0)\asymp t^2\eta^3,\qquad
       \inf_{h}\Phi_{\rm new}(h)\asymp t^2\eta^{11}.              \tag{RY.1}
$$
The infimum is over the MV4 low neighborhood with the fixed power sufficiently large as in RK, using true pressure, area and impedance at every height. An explicit real height with costs as in (RD.1) attains the upper order. The lower bound is for **every** height in the neighborhood, including non-symmetric ones under $J$. The construction uses one prescribed wave and the actual radiation condition with no effort to preserve the original doublet after the changes. There is no prescribed nonzero observation on the exposed face.

## RY2. A different leading pair

Keep $H$ of LG2 and write $\widehat f_0,p_0$ for the functions denoted there by $f(z),p(z)$. Define
$$
 \begin{split}
    \widehat f(z)&=(z+4)(z+5)\widehat f_0(z),\\
    \widehat u_*(z)&=e^{z^2}/6+(z-14)(z+5)p_0(z),\\
    F&=\omega^2 f,\quad X=x\omega^2 H,\quad
                  U=x\omega\omega' u_*,\qquad D_1=0 .
 \end{split}                                                     \tag{RY.2}
$$
These inverse transforms are real and rapidly decreasing by RD3. In (RK.11),
$$
 \widehat R_2(z+2)
       =\omega^2\omega'(z+4)(\widehat u_*(z)-e^{z^2}/6)
       =\omega^2\omega'(z-14)(z+4)(z+5)p_0(z).
$$
The ordinary symbol has the factor $\omega^2\omega'(z-14)\widehat f(z)$. Thus the bracket vanishes by LG2 and neither input is zero. Also $\widehat f(-4)=0$, $\widehat R_2(-2)=0$, so the two terms of (RF.11) vanish. This calculation concerns the leading functional only.

Keep $X$ fixed through order one. We now correct $U$ at order $\eta$ by a profile $U^{[1]}=x\omega\omega' u_1$, instead of the angular diagonal correction of RD. The strip equations (RD.7)–(RD.8) apply with (RY.2), and in (RD.4) replace the second summand by $x(3+\partial_y)(\omega U^{[1]})$. This follows from the linear appearance of (RK.11). Before this change the third transverse observation has exactly the form $\omega^2\omega' C_*$ of RD4 for the new $f$ of (RY.2). In addition to the bounds of RD4 one now has
$$
                         \widehat C_*(-2)=0.                      \tag{RY.3}
$$
To verify this at a possible pole, the harmonic profile $\widehat P_f(z,\phi)$ vanishes identically in $\phi$ at $z=-5$ by (RY.2) and its explicit cosine formula. At $w=-2$ the force of (RD.13) therefore vanishes. Its side transform vanishes too, since its second term contains the factor $w+2$ and the first evaluates $\widehat f(-5)$. The zero-side angular inverse at $w=-2$ can have a pole, but its residue is proportional to $\sin(2\phi)$ and evaluation at $\pi/2$ removes that mode identically. The observed inverse is holomorphic there **as a map on the force**, by the sine expansion, and the side-to-observation map is also holomorphic. Thus the observed response is zero, as is the explicit term in $C_*$. This proves (RY.3).

Use
$$
        \widehat u_1(w-2)=
         -\frac{(2\cos(\pi w/2)-1)\widehat C_*(w)}{w+2}.          \tag{RY.4}
$$
The right side is entire by (RY.3) and RD3. The shift on the left is determined by the factor $x^2$, and $x(3+\partial_y)(\omega U^{[1]})$ has transform $\omega^2\omega'(w+2)\widehat u_1(w-2)$. This effects exact cancellation of the third projected profile. The contour estimates of RD3 show that $u_1/H$ and its fixed $y$ derivatives have bounds $C x(1+|y|)^M$. Indeed the required estimate before the shift is (RD.9) with $m=3$.

Use (RD.17) to prescribe the real ordinary corrections $P_2,P_3$ for this version of the two responses. The same argument gives (RD.18). There is extra decay at the outer end:
$$
     Q,S=O(e^{-4y})\quad(y>0),\qquad
     Q,S=O(e^{\nu y})\quad(y<0,\ 0<\nu<2) .                      \tag{RY.5}
$$
To check the first estimate, at $w=-2$ the earlier harmonic transform for the second equation sees $z=-4$ and for the third $z=-5$. Both vanish identically in $\phi$. All the side terms of these two equations before (RD.17) vanish at $w=-2$, by (RY.2), (RY.3) and the factor $w+2$ in the added term from $U^{[1]}$. Thus both observed $C_j^0$ vanish there by the same holomorphic observation calculation. The multipliers of (RD.17) are finite there, so the added side values also vanish. The *full* inverse has only a simple pole at that point. The vanishing of its input removes it, giving no $-2$ residue anywhere in the sector. As in RD5 all visible poles are removed by (RD.18). The next hidden negative power is $-6$. The symmetry excludes the even sine indices, including the index at $-4$, so one may shift to $-4$ or slightly farther. This proves (RY.5) with all fixed derivatives.

## RY3. A physical angular diagonal of order two

A fixed list of oblique directions with angles bounded away from the coordinate axes would be unsuitable here. We give the wave decomposition, including how angular zeros are handled. Use
$$
 \begin{split}
     a_0&=xH,\qquad v=(\omega^2+\eta^2)^{1/2},\qquad
            k_\eta=x\omega'(u_*+\eta u_1)/H,\\
     X_\eta&=a_0 v^2,\qquad
     U_\eta=x\omega\omega'(u_*+\eta u_1),\qquad
     D_{1,\eta}=256\eta^2 a_0(1+k_\eta^2),\\
     C&=\eta x U_\eta=\eta a_0\omega k_\eta,\qquad
                \tau=\eta(1+k_\eta^2)^{1/2}/v .
 \end{split}                                                     \tag{RY.6}
$$
The letter $C$ in this subsection denotes the mixed entry. We have $|C|\le X_\eta\tau$ and $D_{1,\eta}=256X_\eta\tau^2$. Implement these entries times $\chi_\eta^2$ with the cutoff of RD6. On this support $c\eta\le\tau\le\eta^{-o(1)}$. This follows from the polynomial bounds times fixed exponentials in $|y|$ on $u_*/H,u_1/H$ and their fixed derivatives, and $v\ge\eta$. The tensor entries themselves have Gaussian decay through fixed derivatives as in RD6. In particular their rapid profiles through the orders of RK are
$$
       X^{[1]}=0,\quad X^{[2]}=xH,\quad
       U^{[1]}=x\omega\omega' u_1,\quad U^{[2]}=0,\quad
       D^{[2]}=256xH(1+k_0^2).
$$

Let $s_l=2^l$, $l\in\mathbb Z$. Take smooth real functions $\beta_l(\tau)$ with $\sum_l\beta_l^2=1$, supported where $4\tau\le s_l\le16\tau$, with uniformly bounded fixed logarithmic derivatives. For example normalize the dyadic translates of one smooth bump positive on $4<s_l/\tau<16$ by the square root of their sum of squares. Only $O(1+|\log\eta|)$ indices are needed on the support, with a uniform bound on the number active at any point. For the rank-one directions $(1,\pm s_l)$ choose the nonnegative coefficients
$$
            W_{l,\pm}=\frac{\beta_l^2 X_\eta}{2}
                   \left(\frac12\pm\frac{C}{s_l X_\eta}\right).
$$
The parentheses lie in $[1/4,3/4]$ on the support. The sum of the mixed entries is $C$. The two diagonal requirements use respectively
$$
            X_\eta/2,\qquad
            \frac{X_\eta}{2}\sum_l\beta_l^2s_l^2
                               \le 128X_\eta\tau^2 .
$$
Fill the rest by the coordinate directions. All roots can be chosen smooth, taking $\beta_l$ outside the root and evaluating the strict parentheses on a slightly larger region with positive margin, extending the product by zero. The remaining second diagonal root has the form
$$
  \sqrt{X_\eta}\,\tau
       \left(256-\frac12\sum_l\beta_l^2(s_l/\tau)^2\right)^{1/2}.
$$
The two oblique terms exchange under $J$ since $C$ is odd, and all other roots are even.

Use covectors $(\mp s_l,1)$ and the two coordinate covectors in (RC.8), with roots divided by the appropriate Hessian factors as in RD6 and then multiplied by $\chi_\eta$. The angular frequencies are allowed because $\lambda b$ is integral. For an oblique wave the positive factor multiplying $(1,\pm s_l)(1,\pm s_l)^{\mathsf T}$ in the Hessian is comparable to $(1+s_l^2)^{-3/2}$. Indeed for $\ell(\xi)=(\xi^{\mathsf T}M\xi)^{1/2}$ the factor is $\det M/\ell(\xi)^3$ when the transverse vector is the quarter turn of $\xi$. Here $M$ and its inverse have uniform bounds by the initial wall metric. After division by this size the factors and their inverses have all required fixed wall derivatives bounded. Thus (RC.9) holds with the desired entries. Take the ordinary heights $-t F/x+t\eta^2P_2+t\eta^3P_3$ times $\chi_\eta^2$ and use the actual real mean (RC.11).

For the uniform implementation, each of these amplitudes satisfies the derivative bound $C_j\eta^{-6(j+1)}$ of RD6 in physical tangential variables. To see this, the logarithmic derivatives of $\tau$ (derivatives of $\log\tau$ of positive order) cost at most $\eta^{-j-o(1)}$ in order $j$ by $v=\sqrt{\omega^2+\eta^2}$, the bounds on $k_\eta$ and the factor $1/r$ for each physical radial derivative. The same estimates apply to $\omega/v$, $k_\eta/\sqrt{1+k_\eta^2}$ and to the cutoffs. On the active support
$$
       C/(s_l X_\eta)=(\tau/s_l)(\omega/v)
                                 k_\eta/\sqrt{1+k_\eta^2} .
$$
The two slope ratios are bounded there with the same derivative losses. Use the strict margins of the roots and the bounded overlap. The additional Hessian normalization costs at most $\eta^{-o(1)}$ since $s_l\le\eta^{-o(1)}$. This proves the crude bound, with spare powers.

For each nonzero sum or difference of covectors the length lies between $c\eta$ and $\eta^{-o(1)}$ up to constants. Indeed the nonzero differences of two distinct positive dyadic slopes have magnitude at least the smaller one. Combinations with a coordinate covector have the same property by the second component, or reduce to one slope. Thus there are no extra zero covectors. For RC3 use the unit covector with frequency $\lambda|\xi|$ at each extension. The initial waves have $|\xi|\ge1$. The retained zero contributions use exactly (RC.10) at the original covectors by homogeneity, and the terms at $j\ge3$ use $\lambda(\lambda|\xi|)^{1-j}\le \lambda^{2-j}$ in the bound of RD6. For the second extensions it suffices to replace the large frequency by one in $[c\lambda\eta,C\lambda\eta^{-1}]$. The estimates of RD6 still buy arbitrary powers by increasing the extension order, since $\lambda\asymp\eta^{-100}$. The finite sums add at most powers of $1+|\log\eta|$ absorbed by the spare powers in those estimates. The chart and analytic remainder estimates are unchanged with that slack, increasing $B_*$ if necessary. Hence (RC.4) with $N=12$ holds, with the effective boundary values from the real tensor just constructed.

The expansion of these values after division by $t\eta$ through (RK.2) has error $O(\eta^5)$ in $H^1(dy\,d\sigma)$. This is the last estimate of RD6 with one further Taylor order. Indeed (RY.6) has polynomial dependence on $\eta$ in the original entries, and each coefficient with its fixed derivatives has Gaussian decay up to fixed exponential and polynomial factors in $|y|$. Use (RD.2) with the smooth degree-five terms included, and the same estimate for the ratio by $P_{(1)}$. Since $\chi_\eta$ differs from one only at $|y|\ge|\log\eta|^{2/3}$, all cutoff errors are smaller than every fixed power in the indicated norm. As in RD7 the physical response divided by $t\eta$ obeys (OM.5) and has bounded scaled norm. All hypotheses of RK concerning the side expansion and response are met.

## RY4. Whole-face upper bound

Include one further strip profile $T_4$ to avoid estimating a trace from an order-four energy error. Use $L_j$ of (RK.6), so the sector operator includes the smooth determinant, which does not change the earlier degrees. Solve
$$
      \mathcal D T_4=-x^2 L_2 Q - x^4 L_4 (G P_F),\qquad
                       T_4|_{\rm sides}=f_4                      \tag{RY.7}
$$
with the actual coefficient $f_4$ of (RK.2). There is no order-one field here. The source decays at least as $e^{-2|y|}$ with all fixed derivatives by (RY.5), using the rapid decay of $P_F$, and the sides decay rapidly. Thus the unique finite-energy solution obeys $O(e^{-2|y|/3})$ through the indicated derivatives by the sine convolution of LG3.

Use the upper cutoff of RD7 in the actual comparison
$$
       t\eta\chi(r/a)\big(GP_F+\eta^2Q+\eta^3S+\eta^4T_4\big).    \tag{RY.8}
$$
The lift of the remaining side error costs $O(t\eta^6)$ in physical energy by RY3 and the fixed strip lift of RD7. The core volume residual, after multiplication by $r^2$ and the chart determinant, has the following $L^2(dy\,d\phi\,d\sigma)$ bounds.
* The error acting on $G P_F$ is $O(t\eta^6)$ by the fifth and higher powers of $r$ and rapid decay.
* The remaining terms acting on $Q,S$ cost $O(t\eta^6)$ by (RY.5). The factors are bounded by $C t\eta^3 r^3$ and $C t\eta^4 r^2$ respectively times the corresponding derivative bounds, since (RY.7) removed the degree-two perturbation on $Q$. The positive tail $e^{-4y}$ absorbs $x^3$.
* The terms acting on $T_4$ beyond its strip Laplacian cost $O(t\eta^5 a^2(\eta/a)^{2/3})$, from the coefficient $r^2$ as in LG4.

The cutoff commutator costs, apart from a term smaller than any prescribed power times $t$,
$$
            O\left(t\eta^3(\eta/a)^4+
                               t\eta^5(\eta/a)^{2/3}\right)
                          =o(t\eta^{11/2}) ,
$$
since $D>4$. These estimates bound the dual errors by side Poincaré, so the outgoing inverse of (RA.5) and (RC.4) prove the trace approximation (RY.8) with error $o(t\eta^{11/2})$ in physical $L^2$ on the entire cut after removal of the smooth weight, just as in RD7.

Now take (RD.23) with the present $P_F$. The normal comparison and evaluation of RD8 apply one order farther. The fixed polynomial losses in the derivative estimates are again covered by increasing $B_*$. The $r^5$ term of the derivative times the height is bounded by $C t\eta^5$ in $L^2(dx\,d\sigma)$ by the rapid decay of $P_F$. The leading, second and third coefficients vanish in the shifted trace by the same calculation, since (RD.18) is satisfied here. The remaining profile $T_{4,o}$ is in $L^2(dx\,d\sigma)$ because its two-sided exponent is $2/3>1/2$. Thus the height gives a trace of size at most $C t\eta^{11/2}$ in physical norm, while the unshifted trace has norm asymptotic to $t\eta^{3/2}\|G P_{F,o}\|_{L^2(dx\,d\sigma)}$ with nonzero leading coefficient.

These are smooth motions of finite members, supported in the same permitted tubes as in RD. In particular physical changes remain small in the required $C^2$ and form norms, leave all passages unchanged, and preserve the smooth closed joins, the material and exterior topology and the volume margin. The simultaneous transfer (MV.8) applies by exactly the transported mode and collar bounds in RD8, including for any allowed exposed variation. It gives both the unshifted estimate and the upper bound in (RY.1). Since $F=\omega^2 f$ with $f$ nonzero, the lower bound of RK gives the other half of (RY.1).

The sequence evades the nonzero leading test of RF but not a local fourth-order obstruction. At a simple zero the actual angular diagonal starts at order two and cannot be dropped in (RK.16). The conclusion uses no lower bound on moved chamber spectral gaps beyond the controlled inverse argument on the original chambers. It makes no assertion of exact spectral retention, and it does not preclude different leading profiles or another scale law.
