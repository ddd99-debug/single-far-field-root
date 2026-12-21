# Simultaneous positive angular mass at the full sequence of Taylor budgets

This is an alternative schedule in the result (BG6) of **sp11-budget**. Replace the arbitrary lists of (BG4) with the common rounded lists (Z1) of **direct-joint**, using the length scales and the single global start chosen below. Then (BG3)–(BG7), including the one-material little-\(o\) assertion, hold with the new family. Every pair of (Z1) has both real endpoints exactly zero. **No subsequent finite deletions in individual directions are needed for this schedule.** In particular the limiting angular weight is the strictly positive number in (Z2). The assertion does not impose an additional arbitrary list on top of (Z1).

The issue is that from the uniform profile estimates (BG12)–(BG14) one cannot infer \(\sup_{\rm profiles}|H_{\rm an}'(Z)|=o(1)\) at large \(Z\). We keep the full term through the sixth derivative in the leading coefficient and dominate its bounded radial contribution by a fixed linear exponent. The norm of the Green tests and the threshold for the Helmholtz absorption must be uniform before the small physical length scales are chosen.

## 1. The uniform profile input and order of constants

Use §§2–4 of **sp11-budget**, its measured region and weight (BG17), and the strip estimate (D23) as established in §5.1 there. The coefficient \(C_{\rm face}\) in the exponent \(C_{\rm face}\Phi(R)\) is fixed. In the notation of that proof write \(H_{\rm an}\) for (BG12). It has the following estimates, all uniform as the finite horizon, budgets and their normalized profiles vary.
\[
 \begin{gathered}
   |H_{\rm an}(Z)|\le C(1+|Z|),\qquad
   |H_{\rm an}^{(j)}(Z)|\le C_j |Z|^{1-j}\quad (1\le j\le 7)
      \qquad (|\arg Z|\le3\pi/4,\ |Z|\text{ large}),\\
    \Re H_{\rm an}(Z)\ge c\,\Phi(\sqrt{|Z|}),\qquad
     \Re H_{\rm an}'(Z+v)\ge0\quad (v\ge0)
              \qquad(\Re Z\ge-C_b\sqrt{|Z|},\ |Z|\text{ large}).
                                                                    \tag{BJ1}
 \end{gathered}
\]
Here \(C_b\) is any fixed constant needed for the pole geometry (P23) and the bounded contour perturbations. The first line follows from (BG13)–(BG14) and the second from (BG15). On every fixed compact subset of the cut domain there are uniform bounds by the locally normally convergent integral and its derivatives. Take \(C_0\) in (BG12) large enough for the bounded part of (P23). The profiles have \(\Phi(R)\ge R^2/(\ell(R^2)(1+y(R^2))^2)\) and \(\Phi(R)=O(R^2/\ell(R^2))\) from (BG11). These lower and upper bounds both hold uniformly. In particular \(\Phi(R)\) absorbs every fixed multiple of \(R\) at large radius and \(\Phi(R)=o(R^2)\) uniformly.

Keep \(p=16\), the shift \(B>\sqrt2 L+10\) and a fixed \(b_1>0\) in place of the Gaussian \(s\) coefficient called \(b\) in **direct-joint**. For clarity write
\[
     T=t+B,\qquad Z=T^2,\qquad w=s^2,\qquad
     E=\exp[-A Z-b_1 w-K H_{\rm an}(Z)] .                         \tag{BJ2}
\]
Here \(K>0\) is a damping multiplier unrelated to the wave number. First take \(K\) sufficiently large for the two face estimates below. Next choose \(A\) larger than \(b_1+2p^2\pi^2/b_1+1\) and sufficiently large compared with \(K C\) from (BJ1). Finally choose a fixed \(A_*\) sufficiently large compared with \(A,b_1,K C\). No member of this list of constants depends on an individual profile, \(\kappa\), a selected target or a later horizon. We can therefore enlarge the lower bound for the global start \(M_0\) in (Z1) to absorb all subsequent uniform large-radius requirements.

## 2. Weighted face cost in the entire shifted wedge

Keep (Z3), (Z4), (Z5), their functions \(H_*(Z,w)\) and norm \(N_*\), and use \(G=E H_*(Z,w)\). In the ordinary angular average defining \(W_G\), write
\[
   Z=(T+i x\omega_1)^2,\qquad w=(s+i x\omega_2)^2 .
\]
On the real shifted wedge \(T\ge |x|+10\), we have \(\Re Z\ge x^2\omega_2^2\) and \(T^2\le |Z|\le 2T^2\). By the estimate preceding (Z6),
\[
          -A\Re Z-b_1\Re w+p\pi|\Im w|
                           \le -\Re Z-b_1s^2/2 .
\]
Therefore (BJ1) gives, at sufficiently large \(T\), the additional exponent \(-cK\Phi(T)\), and on bounded \(T\) we have a uniform bound. Write \(R=|(t,x,s)|\). There is a uniform \(C_2\) with
\[
               \Phi(R)\le C_2(1+\Phi(T)+\Phi(|s|)).
\]
Indeed \(R\le C(1+T+|s|)\) and (BG11) gives fixed-scale comparisons. Make \(cK>2 C_2(C_{\rm face}+3)\). The exponent \(-b_1s^2/2\) absorbs \(2 C_2(C_{\rm face}+3)\Phi(|s|)\) up to a uniform additive constant by (BG11), without varying \(b_1\).

On complex coordinate disks of radius \(c'/(1+R)\) the changes of \(Z,w\) are bounded and can be made smaller than \(1/2\). This keeps \(\Re Z\ge-1\) as required by (Z5), and changes the exponent involving \(H_{\rm an}\) by a bounded amount using (BJ1) and compact-set bounds. The angular integrand is holomorphic there. The even harmonic continuation and Cauchy estimates of §2 of **direct-joint**, including the outside \(-\partial_x\), therefore give
\[
        |\partial^\beta W_G|
               \le C_\beta N_*\,e^{-(C_{\rm face}+2)\Phi(R)}
                  \quad\text{on the whole shifted wedge}.        \tag{BJ3}
\]
The fixed powers of \(1+R\) in differentiation are absorbed by one unit of \(\Phi(R)\). Thus the weighted integral on the two faces of \(|W_G|+|\nabla W_G|\) is at most \(C N_*\), uniformly. This proof covers bounded \(T\) with unbounded \(|s|\) and unbounded \(T\) with \(|x|\) close to \(T-\text{constant}\).

For the pole test \(\widetilde W_X\) in §4 of **direct-joint** use in (P21)–(P25), including the normalization, the function
\[
                      A_* Z+K H_{\rm an}(Z).                     \tag{BJ4}
\]
On the deformed contours of (P23), \(|Z|\asymp R^2\) and \(\Re Z\ge-C_b\sqrt{|Z|}\) at large radius, also on the fixed complex neighborhoods there. Thus (BJ1) supplies \(c'K\Phi(R)\) of decay, against a possible \(O(A_*R)\) loss. Take \(K\) at its specified first step large enough also that \(c'K>2(C_{\rm face}+3)\). For every later fixed \(A_*\) the linear loss is absorbed for large radius, uniformly by (BG11). The normalizing integral and its reciprocal have uniform bounds at the chosen constants, by the positive-real estimates of (BJ1) and compact convergence. The horizontal integral (P24) and (BJ1) give the bound of (P25) with the full real part of (BJ4), since the horizontal derivative gains at least \(A_*\) for large initial \(Z\) of (P23). The deformed average gives the decay of (BJ3) at large radius, with a constant independent of \(X,\ |X|\le5\), and with no \(N_*\). Near the bounded part of both faces, the regular term has uniform bounds on the common compact contour domains, and the Newton poles stay a fixed positive distance away. Hence the pole test keeps (P20) with uniform weighted face cost. It is smooth across the wedge edge. This also explains why one can choose \(K\) before \(A_*\), although the radius beyond which these estimates hold may depend on \(A_*\).

## 3. Leading part and radial correction for the joint interpolator

In the notation of (Z7) keep \(E_0=\mathcal B E,\ t=a_m\sqrt w,\ s=\sqrt w,\ R_i=\sqrt n/\gamma_m\). Use \(|w-n|\le c_0 n\) for sufficiently small fixed \(c_0>0\), and all dilated arguments \(t_v=t/v,\ s_v=s/v,\ T_v=t_v+B,\ Z_v=T_v^2\), \(0<v\le1\). The angles of \(T_v^2,s_v^2\) are \(O(c_0)\) and \(|t_v|\asymp R_i/v\), uniformly, since \(c_m\) stays bounded below. Put
\[
           A_{\rm eff}(Z)=A+K H_{\rm an}'(Z).
\]
Choose \(A\) in §1 so that \(|A_{\rm eff}-A|\le A/100\) on these arguments. Through each fixed order \(\ge2\) up to six the derivatives of \(\log E\) are uniformly bounded there. To verify this for the \(H_{\rm an}\) term, the chain rule for derivative order \(j\) has products bounded by \(C_j |Z_v|^{1-h}|T_v|^{2h-j}\) for \(\lceil j/2\rceil\le h\le j\), hence \(O_j(|T_v|^{2-j})\). The two first logarithmic derivatives are \(-2T_v A_{\rm eff}(Z_v)\) and \(-2b_1s_v\). Therefore the expansion in (Z3) gives
\[
 \begin{split}
    (E_0/E)(t_v,s_v)
       &= t_v^5\big(4T_v^2 A_{\rm eff}(Z_v)^2+4 b_1^2 s_v^2\big)^3
                           +O\big((R_i/v)^9\big),\\
     |(E_0/E)(t_v,s_v)|&\asymp(R_i/v)^{11}.                     \tag{BJ5}
 \end{split}
\]
Indeed any term where a second or higher derivative hits \(\log E\) loses at least two powers. In the lower-order terms of (Z3) one has at most \(j-1+j\le9\) powers. The two summands inside the cube have arguments of magnitude less than \(\pi/4\) by the choice of \(A,c_0\), so their real parts add with a uniform lower bound, already of size \(c(R_i/v)^2\) from the first one alone.

Use (BJ5) in (Z8), keeping its actual coefficients for the new \(E\). Their uniform bounds follow by the same power count and their derivatives in the ray variable at \(w=n\) are \(O(1/n)\) by Cauchy on the larger disks. Thus the jet calculation of (Z9) applies without any change in its errors. More explicitly, derivatives hitting \(H_*\) through \(Z\) gain \(R_i^{-2}\) each by Cauchy in \(Z\) on proportional disks and (Z5). Even if a total ray derivative hits \(Z\), it costs at most \(C R_i^2/n\), with one additional \(Z\) derivative. Pure \(w\) derivatives through order seven at the center with \(Z\) held fixed reduce to the interpolated linear polynomial. The undifferentiated term in (Z8) still has coefficient exactly one. Hence the diagonal map again has block \((\mu_i,\nu_i)\mapsto(\mu_i+C_{01}\nu_i,\nu_i)\) with a uniformly bounded inverse. The center errors, the second derivative bound and the errors in passing to the actual negative endpoint and the pair quotient are those of §3 of **direct-joint**, with common constants.

On \(|w-n|\le1/2\) we need the radial estimate in that section. For \(0<v\le1\), the straight segment from \(Z=T^2\) to \(Z_v\) lies in a fixed small sector about the positive real axis, and each point has large modulus. Thus (BJ1) gives
\[
    K|H_{\rm an}(Z_v)-H_{\rm an}(Z)|
          \le CK |Z_v-Z|
          \le C' K R_i^2(v^{-2}-1).
\]
Since \(\Re(Z_v-Z)\ge c R_i^2(v^{-2}-1)\) by \(\Re(t^2)\asymp R_i^2\) and \(B\Re t>0\), it is enough to take \(A>2C'K/c\) in §1 as well. The \(b_1\) term helps. Therefore
\[
 \left|\frac{\mathcal B G(t_v,s_v)}{E_0(t,s)}\right|
       \le C N_* v^{-11}
       \exp[-c'R_i^2(v^{-2}-1)+p\pi|\Im w|/v^2] .                \tag{BJ6}
\]
This only needs the upper bound of (Z5) and its fixed derivatives at the dilated arguments. The last exponent term costs a bounded factor after absorbing half the first decay for large \(M_0\).

The radial integral for the exact frequency thus has norm pointwise at most \(C\kappa^2 R_i^{-4}N_*\) after normalization by \(E_0\), as two powers come from \(L_\rho\) and two from integrating in \(v\). The first ray derivative has the same estimate on the smaller disk by Cauchy. With \(\epsilon=1/8\) the operator errors in the norm of (Z5) are bounded by
\[
    C\sup_{n\ge e^{M_0^2}}
          (n^{-1+\epsilon}+\kappa^3 n^{-1/4+\epsilon}
                                      +\kappa^2 n^{-1}).
\]
For sufficiently large fixed \(M_0\) this is small compared to the common reciprocal bound of the triangular inverse, uniformly for \(0<\kappa\le1\) in (Z1). The full infinite inverse by the Neumann series is bounded uniformly in the profile and these parameters.

## 4. Pole data, thresholds and single physical material

In (P24) with (BJ4), at the dilated sampling points and on unit tangential disks there,
\[
               Z_X=\rho^2/v^2+O(R_i/v+1),\qquad
               \Re(\rho^2)\ge (1-1/n)R_i^2
                                \quad(|w-n|\le1/2).
\]
In particular \(\Re Z_X>0\) and \(\Re H_{\rm an}(Z_X)\ge0\) by the integral (BG12). The trace and the fixed derivatives needed for the pole reading therefore give the bound \(C\exp[-A_*R_i^2/(2v^2)]\) by (P24) and harmonic recursion, absorbing the fixed polynomial costs. On the undilated disk (BJ1), (BJ2), (BJ5) give
\[
                   |E_0(t,s)|^{-1}\le C e^{C_3 R_i^2},
\]
where \(C_3\) is fixed after \(A,b_1,K\) and independent of \(A_*\). Require \(A_*>4(C_3+1)\). Dividing the exact pole value plus its radial integral by \(E_0\) now yields the bound \(Ce^{-cR_i^2}\) on the disk, also for the first ray derivative on the smaller disk. Thus the pole data and normalized pair differences are uniformly bounded in the sequence norm of (Z5). The inverse in §3 produces \(N_*\le C\) and cancels every pole reading at both of the actual endpoints in (Z1). The common Green test \(\widetilde W_X+W_G\) has the same poles and the uniform weighted face bound required for (D23), by §2 above.

Consequently the rest of the proof of **sp11-budget** from §5.3 through §8 applies with this replacement of §5.2. In particular the absorption giving (D20) uses a common constant independent of the later scales, of the budgets, and of any larger global start \(M_0\). The coefficient inverse, moment estimate and true-root bound are unchanged. Choose the common physical parameters as in §7 of **sp11-budget**, with this new bound, and \(\kappa=\delta r\) small enough for (D20) and (Z1). Increase the single \(M_0\) if necessary to place all pairs beyond the prefix and in the fixed central visible cone. This completes the schedule before any individual Hilbert return is solved. All profiles then use the same \(\kappa\), the same \(M_0\) and the same list. Neither the cut-domain radius \(C_0\) nor the large damping multipliers are chosen after learning any individual profile.

With \(n_m=\lceil\exp(\max(M_0^2,m^{5/4}))\rceil\), (Z2) gives
\[
        \lim_{m\to\infty}\sum_{n\ge n_m}
                          j_{(n,m)}^{-\alpha_m/3}
                            =2^{-1/3}\pi\kappa^2>0.
\]
Each separately summed weight is finite. Every one of the true readings above vanishes at the specified two endpoints, while all materials in this family retain the same strict physical arc obstruction. The result is a joint schedule realizing the full budget criterion with positive limiting angular weight. It makes no claim of a divergence of any single-direction sum.
