# NLO. Defect of a pure outgoing radial column and the exact cap identities

All formulas use the notation, pressure normalization and branch of N108. Take a fixed propagating frequency \(|\eta|<k\), \(\gamma=\sqrt{k^2-\eta^2}\), \(K(t)=K_0(-i\gamma\sqrt{2t})\). For any function \(v\) on \(t>0\), write \(v_T={\bf1}_{t>T}v\), extended by zero to the full line. The restriction \(\mathcal F_t v_T|_{\xi<0}\) is denoted by \(P_-v_T\), with measure \(d\xi/(2\pi)\). In particular this notation makes sense without assuming the full transform lies in \(L^2\). Use the inner product conjugate linear in the first variable.

## 1. The missing term at the outgoing end

For the genuine pure experiment on one body \(D\), set \(f=\widehat f_D(\cdot,\eta)\) and \(A=-\int I_\lambda(y)m_D(dy,\eta)\). Thus \(f=AK+u\), \(u=-\int D_\lambda(\cdot,y)m_D(dy,\eta)\) is compactly supported in the closed radial half-line. The far field convention \(s=e^{ik|x|}F(\hat x)/(4\pi |x|)+O(|x|^{-2})\) gives \(2\pi A=F(\hat x)\) with \(\hat x_z=\eta/k\), by circular integration of the pressure. For every \(T\ge0\) one has \(P_-f_T\in L^2\) and
\[
 -\Im\int_T^\infty \bar f(t)\int_{y>t}J_\lambda(t,y)m_D(dy,\eta)\,dt
   =\pi\|P_-f_T\|^2-\frac{\pi|A|^2}{4\gamma^2}.                         \tag{1}
\]
In particular on a full exterior cylinder the two terms on the right agree, even for arbitrarily large truncation radius. If a smooth axial mixed illumination \(p+Hh\) is used and the subtraction still removes only \(p\), \(P_-f_T\) fails to be in \(L^2\) at every open-band frequency with \(h(\eta/k)\ne0\).

### Proof

First consider \(K_T\) for \(T>0\) and set \(R=\sqrt{2T}\). Write \(K(r^2/2)=e^{i\gamma r}a(r)\). The usual large-positive-argument Hankel expansion with derivatives gives \(a^{(j)}(r)=O_\gamma(r^{-1/2-j})\), \(0\le j\le2\), and \(r|a(r)|^2\to\pi/(2\gamma)\). Equivalently the differentiated estimates follow by Cauchy estimates on a smaller sector for the expansion with the oscillatory exponential removed. At \(\xi=-v<0\) the transform is
\[
 \int_R^\infty e^{i\Phi(r)} r a(r)\,dr,\qquad \Phi(r)=\gamma r+vr^2/2.
\]
For each \(v>0\) integrate twice by parts. The first terminal term is zero since \(r a(r)/(\gamma+vr)\to0\). The second boundary contribution is \(O_\gamma(R^{-1/2}/(\gamma+vR)^2)\), and the final integrand is bounded by \(C_\gamma r^{-3/2}/(\gamma+vr)^2\), using \(v/(\gamma+vr)\le1/r\). Hence uniformly for \(v>0\) and \(R\) large the transform is
\[
 -\frac{e^{i\Phi(R)}R a(R)}{i(\gamma+vR)}
       +O_\gamma\!\left(\frac{R^{-1/2}}{(\gamma+vR)^2}\right).
\]
The convergent improper integral represents the distributional restriction by uniform convergence on compact subintervals of \(v>0\). The squared norm of its leading term is \(R|a(R)|^2/(2\pi\gamma)\), and the error has \(L^2\) norm \(O_\gamma(R^{-1})\). Consequently \(\|P_-K_T\|^2\to1/(4\gamma^2)\). The transforms tend weakly to zero, since they are bounded and tend strongly to zero off any neighborhood of \(v=0\). For smaller \(T\), the difference from a fixed large truncation belongs to \(L^2\).

For a compactly supported function \(u\) of bounded variation on \([T,\infty)\), \(T>0\), polarize the compact formula of N108 against \(K_T-K_S\), \(S>\max\operatorname{supp}u\). With inner products over \(t>T\), the polarized formula is
\[
 \langle K_T-K_S,L_\lambda u\rangle
 -\langle L_\lambda(K_T-K_S),u\rangle
 =2\pi i\langle P_-(K_T-K_S),P_-u_T\rangle.
\]
A jump produces a locally integrable logarithm and does not alter this formula. More explicitly one can regularize the translates as in N108 and bound the small-shift integral in \(L^1\) by \(\|u(\cdot+r)-u\|_1\le r\,{\rm Var}(u)\) on the line, after extension by zero. The first term stabilizes by outward support. On the support of \(u\) the second operator tends to zero for \(t>T\) since \(L_\lambda K=0\) and the omitted integral is \(O_\gamma(S^{-1/4})\). Weak convergence therefore yields
\[
 \langle K_T,L_\lambda u\rangle
       =2\pi i\langle P_-K_T,P_-u_T\rangle.
\]
Applying this and the compact identity to \(f=AK+u\) on \((T,\infty)\) gives
\[
 \Im\langle f,L_\lambda f\rangle_{t>T}
       =\pi\|P_-f_T\|^2-\pi |A|^2\|P_-K_T\|^2 .
\]
Now take \(A=1,\ u=-(K_T-K_S)\). The left side vanishes because \(f=0\) on \((T,S)\) and \(L_\lambda f=0\) on \((S,\infty)\). Hence \(\|P_-K_T\|^2\) is independent of \(T>0\) and equals the previously computed limit.

The physical remainder \(u\) is locally Lipschitz away from \(0\) by the measure formula of N108 and its continuous diagonal. Near \(0\), \(K=O(1+|\log t|)\) and \(f\) is bounded and locally \(1/2\)-Hölder up to zero. To see the latter directly, write \(f\) as the sum of a multiple of \(K\) and a compact remainder plus use the regular-at-zero Green formula, or split the vertical Fourier integral at a fixed height beyond the obstacle. The finite-height part is Lipschitz in \(\rho\) by zero extension, and the differentiated tails converge absolutely there on bounded radii by the differentiated outgoing far expansion, while the undifferentiated tails converge for fixed \(|\eta|<k\) by oscillation. Thus \(L_\lambda f=O(1+|\log t|)\) near zero. Local square integrability at the axis and ordinary dominated convergence now give (1) from N108.

In the mixed test the \(J_0\) term contains a nonzero incoming multiple of \(\bar K\) whenever \(h(\eta/k)\ne0\). Its positive-frequency restriction belongs to \(L^2\) by conjugation. If its negative restriction were in \(L^2\) as well, the full transform would be an \(L^2\) function plus a distribution supported at \(\{0\}\). The inverse would differ from an \(L^2\) function by a polynomial. Translating a compact smooth test of nonzero mean to infinity shows this polynomial to be zero, since \(\bar K_T\to0\) there and translates tend weakly to zero against \(L^2\) functions. This contradicts \(|K(t)|^2\sim\pi/(2\gamma\sqrt{2t})\). Compact remainders and the outgoing part have square-integrable negative restrictions, so they cannot remove the divergence. In particular the R998 mixed illumination is detected on its nonzero belt.

## 2. A positive half-order exterior identity with finite energy on both cut fields

Use \(\mathcal D=-\partial_t\). Its negative powers of order \(0<d<1\) are right integrals
\[
 \mathcal D^{-d}v(t)=\frac1{\Gamma(d)}\int_t^\infty (y-t)^{d-1}v(y)\,dy.
\]
Use \(\mathcal D^d v=\mathcal D^{-1+d}(-v')\) when this is an ordinary absolutely convergent integral, or equivalently the Marchaud difference
\[
 \mathcal D^d v(t)=\frac{d}{\Gamma(1-d)}
                 \int_t^\infty\frac{v(t)-v(y)}{(y-t)^{1+d}}\,dy.
\]
Fix \(1/2<\sigma\le1,\ \delta=\sigma-1/2,\ a=(1+\delta)/2,\ b=(1-\delta)/2,\ c=\delta/2\). In this section \(\rho(t)=\sqrt{2t}\). On the original physical pure column put \(G=\mathcal D^\sigma f_D\) in \((t,z)\), and write \(g(t)=\widehat G(t,\eta)\) for its vertical transform. A fixed cutoff \(T>0\) is in the full exterior cylinder if \(T\ge T_D\). For a function \(g\) define
\[
 \mathcal M_T(g)=\int_{\mathbb R}m_\sigma(\tau)\,
  \left|\int_{\log T}^\infty e^{-i\tau x}e^{ax}g(e^x)\,dx\right|^2\frac{d\tau}{2\pi},
\quad
 m_\sigma(\tau)=\frac{\sqrt 2(\tau^2+c^2)\sin(\pi\delta)}{2\pi^2}
       |\Gamma(b+i\tau)\Gamma(c+i\tau)|^2>0 .
\]
The transform is taken as a limit in the displayed weighted norm for oscillatory tails. For every \(|\eta|\ne k\), \(T\ge T_D\),
\[
 \frac{T^\sigma\rho(T)}{2}|g(T)|^2=\mathcal M_T(g)
 +{\bf1}_{|\eta|>k}\sqrt{\eta^2-k^2}\int_T^\infty t^\sigma|g(t)|^2dt
 +{\bf1}_{|\eta|<k}\frac{\pi\gamma^{2\sigma-1}}{2^{\sigma+2}}|A(\eta)|^2. \tag{2}
\]
The middle term is understood to be absent on the open propagation band, even when the unweighted radial tail there has infinite energy. The equality integrates over \(d\eta/(2\pi)\). In physical variables the left side then uses \(\|G(T,\cdot)\|_{L^2_z}^2\). Denote the integrated first two terms by \(M_T(G),E_T(G)\) respectively.

### Proof

On the full exterior cylinder
\[
 g(t)=A(\eta)\left(\frac{\sqrt\lambda}{\rho(t)}\right)^\sigma
                   K_\sigma(\rho(t)\sqrt\lambda),\qquad
 \mathcal D^{-\delta}g
       =A(\eta)\sqrt{\frac\pi2}\,\frac{e^{-\rho(t)\sqrt\lambda}}{\rho(t)} .
\]
For \(\lambda>0\) apply the positive and negative powers to the Laplace integral of N108, giving the factor \(v^\sigma\) or \(v^{-\delta}\) in its integrating variable \(v\). The Bessel identity follows by changing variables in that integral. Continue to the cut by the usual sector estimates. For the positive power use the Marchaud formula, integrable at infinity and locally controlled by a derivative, with the ordinary derivative for \(\sigma=1\). For the negative power at infinity \(g=O_\eta(t^{-a})\) and \(\delta<a\). Applying the positive order \(\delta\) to the second displayed expression returns \(g\) by the same argument. Consequently
\[
 S_\sigma g=\sqrt\lambda\,g,\qquad
 S_\sigma=\mathcal D^{1+\delta}\rho\mathcal D^{-\delta}.                \tag{3}
\]
Indeed \( \mathcal D e^{-\rho\sqrt\lambda}=\sqrt\lambda\, e^{-\rho\sqrt\lambda}/\rho\). The ordinary derivative commutes with the Marchaud operator on this function by direct differentiation.

These are actual vertical transforms. On a fixed exterior radial interval the outgoing field and its radial derivative have \(L^2_z\) traces. The exterior far-field bound gives \(\|f_D(y,\cdot)\|_{L^2_z}=O(y^{-1/4})\) at infinity. Thus Marchaud transformation can be taken in \(L^2_z\), using local Lipschitz dependence away from \(0\) and the far bound, and it commutes with vertical transformation there. At \(T=T_D\) use the exterior limit. Derivatives at full exterior radii satisfy the same trace assertions by the differentiated far expansion.

For \(y>t>0\) set
\[
 H(t,y)=\int_0^1
  \frac{2v^{-\delta}(1-v)^{\delta-1}}{\rho(t+(y-t)v)+\rho(t)}\,dv,
\quad C=\frac{\delta}{\Gamma(1-\delta)\Gamma(\delta)},\quad
 N(t,y)=-C\partial_t H(t,y)>0 .
\]
Commuting \(\mathcal D^\delta\) past \(\rho\) in the Marchaud formula gives
\[
 \mathcal D^\delta(\rho\mathcal D^{-\delta}g)
   =\rho g-C\int_t^\infty H(t,y)g(y)\,dy .
\]
Here the intermediate integration variable is \(t+(y-t)v\) and the square-root difference is rationalized. The interchange is absolutely convergent because \(H(t,y)=O_t(y^{-1/2}(1+\log y))\) for large \(y\), by splitting at \(v=1/y\), and \(a>1/2\). Differentiation uses \(CH(t,t)=\delta/\rho(t)\), giving
\[
 S_\sigma g=-\rho g'-(1+\delta)g/\rho-\int_t^\infty N(t,y)g(y)\,dy.   \tag{4}
\]
For the kernel term write \(x=\log t,\ h(x)=e^{ax}g(e^x)\). By homogeneity of \(N\) of degree \(-3/2\), the real part of its pairing against \(t^\sigma\bar g\,dt\) becomes
\[
 \Re\int_{x>\log T}\bar h(x)\int_0^\infty n(s)h(x+s)\,ds\,dx,\qquad
 n(s)=e^{(1-a)s}N(1,e^s).
\]
Both \(n,n'\) are bounded by \(C_\delta e^{-bs}\). Indeed the derivative of \(H\) in \(t\) at \(1\) and its derivative in \(\log y\) are bounded by a constant times
\(\int_0^1 v^{-\delta}(1-v)^{\delta-1}(1+\sqrt{vy})^{-2}\,dv=O(y^{-1+\delta})\).
This estimate follows by splitting at \(v=1/2\) and scaling \(v\) by \(y\) on the first piece.

For compact truncations its multiplier is \(\Re\int_0^\infty n(s)e^{i\tau s}ds\). Evaluate (4) on \(g(t)=t^{-a+i\tau}\). The local differential terms contribute only an imaginary number to the factor multiplying \(t^{-a-1/2+i\tau}\). To compute (3) as an operator on this power, use
\(\mathcal D^{-\delta}t^{-w}=\Gamma(w-\delta)t^{-w+\delta}/\Gamma(w)\)
for \(\Re w>\delta\) and
\(\mathcal D^\delta t^{-w}=\Gamma(w+\delta)t^{-w-\delta}/\Gamma(w)\)
for \(\Re w>-\delta\), the latter by integrating the derivative against the fractional kernel, including growing powers with growth exponent \(<\delta\). The resulting factor for \(S_\sigma\) is
\[
 -\sqrt2(\tau^2+c^2)
   \frac{\Gamma(b-i\tau)\Gamma(c-i\tau)}
        {\Gamma(1-b-i\tau)\Gamma(1-c-i\tau)} .
\]
By Euler reflection the negative real part of this expression is \(m_\sigma(\tau)\), since \(b+c=1/2\) gives
\(\Re[\sin(\pi(b+i\tau))\sin(\pi(c+i\tau))]=\tfrac12\sin(\pi\delta)\).
Thus the positive kernel form is exactly \(\mathcal M_T\) for compact truncations.

For the oscillatory outgoing tail \(h(x)=e^{i\gamma\rho(e^x)}d(x)\), \(d,d'\) are bounded as \(x\to\infty\) by the differentiated Hankel expansion. The integral of \(n(s)h(x+s)\) over any subinterval of \(s>0\) is \(O_\eta(e^{-x/2})\) as \(x\to\infty\) by one integration by parts. This bound holds uniformly over all upper truncations. It gives convergence of the real pairing by domination, and the norm of any difference of upper truncations squared is \(O_\eta(e^{-x_0/2})\) if both cuts are beyond \(x_0\). This proves convergence in the stated positive norm. For evanescent frequencies the ordinary \(L^2(dx)\) argument suffices.

Finally take real parts in (3) using (4) and integrate with weight \(t^\sigma\bar g\) from \(T\) to \(S\). The differential contribution is exactly \([ -t^\sigma\rho |g|^2/2 ]_T^S\) since \((t^\sigma\rho)'/2=(1+\delta)t^\sigma/\rho\). At infinity its removed endpoint tends to the final term of (2) by the outgoing asymptotic, and to zero for the evanescent branch. This proves the claimed identity and integrability by nonnegativity.

### Pure incidence versus a mixed experiment

At a propagating frequency the incoming counterpart of (3) has \(+i\gamma\) in place of \(-i\gamma\). For an outgoing and incoming superposition write the two coefficients in the \(K,\bar K\) normalization as \(A_+,A_-\), and denote their fractional columns by \(g_+,g_-\). The real part in (3) now has the cross term
\(\Re[i\gamma(\bar g_+g_- - \bar g_-g_+)]\).
The upper endpoint of the differential contribution oscillates at phase \(2\gamma\rho\) if \(A_+\bar A_-\ne0\). In contrast \(\mathcal M_T\) stays finite on both branches, by the same proof. Thus (2) with the prescribed outgoing coefficient cannot simply be applied to the added incident term in R998. Even a single purely incoming cylindrical mode has the same real energy identity with its own coefficient. Detecting that limiting case requires a signed test such as (1) or the unsymmetrized equation (3).

## 3. Exact price of a radial truncation at the true outer pressure

Assume an actual nesting match. Above \(T_A\), \(f_A\) is smooth and \(W=f_A-f_B=U_A^0-U_B^0\) is the compact zero extension of the shell field. Choose \(T\) sufficiently close to \(T_B\) from below, with \(T>T_A\), \(T>0\), and a regular value of \(t|_{\Gamma_B}\). On the complete outer cap, the material is \(T<t<\beta(z)\) and the boundary is the graph \(t=\beta(z)\) with \(\nu_\rho>0\). This follows because at every maximum of the radial coordinate the outward normal is strictly radial and positive. Compactness keeps \(\nu_\rho>0\) on a high enough cap. Along each horizontal ray every such crossing exits the material, so there is at most one. The regular slice has finitely many endpoints and the graph extends across them. No convexity of either body is used.

Put \(V_\sigma=\mathcal D^\sigma W\), \(G_{D,\sigma}=\mathcal D^\sigma f_D\), so \(G_{A,\sigma}=G_{B,\sigma}+V_\sigma\). Define
\[
 \mathcal P_T=
 \frac1{2\pi}\int_{\beta>T}
   \beta(z)|\beta'(z)|
       \left|\frac{\nu_\rho q_B}{\rho(\beta(z))}\right|^2 dz.              \tag{5}
\]
This is strictly positive. Some graph interval has nonzero slope by reaching the regular endpoints, and \(q_B\) cannot vanish on an open wall patch by Cauchy uniqueness and the nonzero illumination. The weight \(\beta\) in (5) is the limit of the natural fractional weight in (2).

For \(1/2<\sigma<1\) both \(M_T,E_T\) are individually finite on \(G_{B,\sigma}\) and \(V_\sigma\). At the ordinary radial derivative the two evanescent energies are infinite. More precisely, in the pure experiment
\[
 \begin{split}
 \lim_{\sigma\uparrow1}(1-\sigma)E_T(V_\sigma)
 &=\lim_{\sigma\uparrow1}(1-\sigma)E_T(G_{B,\sigma})=\mathcal P_T,\\
 \lim_{\sigma\uparrow1}(1-\sigma)
       \Re E_T(G_{B,\sigma},V_\sigma)&=-\mathcal P_T.                    \tag{6}
 \end{split}
\]
Here \(E_T(\cdot,\cdot)\) is the polarized evanescent integral. All \(M_T\) terms and the full-cylinder \(E_T(G_{A,\sigma})\) stay bounded as \(\sigma\uparrow1\). Consequently neither the individual positive energy bound on \(A\) nor the nonzero pressure in (5) leaves a leading-order positive defect on the summed field.

### Proof

Set \(\epsilon=1-\sigma\). In a high cap, for \(t>T\),
\[
 V_\sigma(t,z)=(\beta(z)-t)_+^\epsilon\,C_\epsilon(t,z),
\quad
 C_\epsilon(t,z)=\frac1{\Gamma(\epsilon)}
  \int_0^1 v^{\epsilon-1}
    [-\partial_t U_A(t+v(\beta(z)-t),z)]\,dv .
\]
Indeed \(\mathcal D W=-{\bf1}_{t<\beta}\partial_t U_A\) in this cap, with no point mass as \(W\) vanishes at the upper graph. The factor \(C_\epsilon\) has uniformly bounded first derivatives and converges in \(C^1\) on the relevant compact patches to \(C_0=-\partial_t U_A\). This follows from smoothness of \(U_A\) there and the normalized kernel concentrating at \(v=0\). In particular \(C_0(\beta,z)=-\nu_\rho q_B/\rho\), since the smooth field on both sides of this outer wall agrees with the exterior total there on the fluid side. The formula includes \(\epsilon=0\) with \(s_+^0={\bf1}_{s>0}\). For estimates extend the graph smoothly a little past each endpoint so it lies below \(T\) there, then keep it below \(T\) in the remaining gaps. Extend the coefficients smoothly with a common compact support in \(z\) and bounded first derivatives near \(t\ge T\). These extensions do not change the field being estimated.

The radial Mellin terms of \(V_\sigma\) are bounded uniformly near \(1\) by compact support away from the axis and boundedness of \(m_\sigma\) there, for example by the uniformly integrable kernels \(n\) in the proof of (2). The same is true of \(M_T(G_{A,\sigma}),E_T(G_{A,\sigma})\) by (2), since \(\mathcal D^\sigma f_A(T,\cdot)\) is uniformly bounded in \(L^2_z\) as \(\sigma\uparrow1\). For the latter use the Marchaud formula and local \(L^2_z\) Lipschitz control, noting \(1/\Gamma(1-\sigma)=O(1-\sigma)\). The triangle inequality gives the remaining radial bound.

In \(E_T(V_\sigma)\) replace \({\bf1}_{|\eta|>k}\sqrt{\eta^2-k^2}\) by \(|\eta|\) with uniformly bounded error, as the multiplier difference is bounded by \(k\). For any \(L^2\) profile Plancherel and \(\int_0^\infty(1-\cos x)x^{-2}dx=\pi/2\) give the equivalent integral for the replaced energy
\[
 \frac1{\pi}\int_0^\infty \frac{J_\epsilon(h)}{h^2}\,dh,\qquad
 J_\epsilon(h)=\int_{\mathbb R}\int_T^\infty t^{1-\epsilon}
    |V_\sigma(t,z+h)-V_\sigma(t,z)|^2\,dt\,dz.                           \tag{7}
\]
First,
\[
 J_\epsilon(h)=O(h^{1+2\epsilon})\quad(0<h<1),
\qquad
 \frac{J_\epsilon(h)}{h^{1+2\epsilon}}\longrightarrow
   \int_{\beta>T}\beta|\beta'|\,|C_0(\beta,z)|^2\,dz                      \tag{8}
\]
in the joint limit \((h,\epsilon)\to(0^+,0^+)\), also allowing \(\epsilon=0\). The bound is uniform for \(0\le\epsilon\le\epsilon_0<1/2\). To prove it, the difference of the smooth coefficients costs \(O(h)\) in the weighted \(L^2\) norm, negligible after division by \(h^{1/2+\epsilon}\). In the remaining difference set \(u=(\beta(z)-t)/h\), \(\omega_h(z)=(\beta(z+h)-\beta(z))/h\). The squared profile after scaling is
\[
 |(u+\omega_h(z))_+^\epsilon-u_+^\epsilon|^2 .
\]
On a bounded interval in \(u\) this is uniformly bounded, far to the left it is zero, and far to the right it is bounded by \(C u^{2\epsilon_0-2}\) since \(\omega_h\) is bounded. The remaining weights and coefficients are uniformly bounded on the support. The slice \(t>T\) converges pointwise after scaling to \(\beta(z)>T\) for all \(z\) off the finitely many endpoints. The limiting integral in \(u\) is the squared difference of two unit steps displaced by \(\beta'(z)\), with integral \(|\beta'(z)|\). This proves (8) by domination.

The integral over \(h\ge h_0>0\) in (7) is uniformly bounded. Near zero (8) proves finiteness for each \(\epsilon>0\), logarithmic divergence for \(\epsilon=0\), and the first limit (6), because
\(\epsilon\int_0^{h_0} h^{-1+2\epsilon}\,dh\to1/2\).
Since \(E_T(G_{A,\sigma})=O(1)\), Cauchy–Schwarz in the evanescent norm gives the two remaining limits and the claimed divergence for \(G_{B,1}\).

### Limitation

Only the absolute identity (2) on the full exterior cylinder uses the outgoing selection in (3). The cap pressure calculation itself applies unchanged to a smooth mixed match. The homogeneous outgoing identity cannot be imposed on the cut through the material of \(B\). At \(\sigma=1\) its radial derivative and the shell derivative are indeed supported on disjoint sides of the true graph, but the vertical square-root form has exactly the opposite singular cross term in (6). For fractional \(\sigma<1\) the two energies are finite, while \(\mathcal D^\sigma f_B\) inside \(B\) still samples the entire horizontal exterior ray and need not vanish. Neither regime has given a separation of the finite remainder from zero.

## 4. A finite pressure identity after keeping the true uncut factor

There is also a finite wall term without the slope weight in (5). Keep \(T,\beta\) as in section 3. Take \(\sigma=1\), \(u=-\partial_t f_A\), \(v=-\partial_t f_B\), \(w=u-v\), and denote the actual vertical multiplier with symbol \(\sqrt{\eta^2-k^2-i0}\) by \(Z\). Write
\[
 B_T(v)=\frac{T\rho(T)}2\|v(T,\cdot)\|_{L^2_z}^2,\qquad
 \mathcal F_A=\int_{|\eta|<k}\frac{\pi\gamma}{8}|A(\eta)|^2\,\frac{d\eta}{2\pi}.
\]
For a genuine pure nesting match one necessarily has
\[
 \begin{split}
 & M_T(v)+
    \Re\int_T^\infty t\langle v(t,\cdot),Zu(t,\cdot)\rangle_z\,dt
    +\mathcal F_A-B_T(v)\\
 &\hspace{2cm}=\frac12\int_{\beta>T}\beta(z)\rho(\beta(z))
                  \left|\frac{\nu_\rho q_B}{\rho(\beta(z))}\right|^2 dz>0.          \tag{9}
 \end{split}
\]
Here take the real part on each radial slice before integration. On the full exterior above \(T_B\) the propagating part of the real integrand vanishes. On the cap, both the evanescent and propagating cross terms are needed. In particular the evanescent part cannot be bounded below by the evanescent energy of \(v\), which is infinite.

### Proof

On the finite slab \(T<t<T_B\), \(v\) equals \(u\) on the fluid and is zero in the material. For almost every height \(z\), the fluid ray starts at \(t=\beta(z)\) if \(\beta(z)>T\), and at \(T\) otherwise. Since the ray remains in the fluid at all larger radii, the outward integral \(Nw\) of (4) vanishes where \(v\ne0\). Consequently
\[
 \Re\int_T^{T_B} t\langle v,Nu\rangle_z\,dt
            = M_T(v)-M_{T_B}(u).
\]
This follows first by truncating the common upper radial limit. The finite lower part converges by absolute integrability of the radial kernel against the tail in \(L^2_z\). Indeed \(\|u(y,\cdot)\|_{L^2_z}=O(y^{-3/4})\) by the outgoing differentiated expansion and \(N(t,y)=O_T(y^{-1/2})\) for \(t\) in the finite slab, and the remaining estimates are those of section 2. Alternatively the norm convergence of the common upper truncations follows by (2) and the differentiated Bessel tails at each vertical frequency. The finite slab has \(Zu\in L^2(dt\,dz)\) by smoothness and the differentiated outgoing expansion.

Use (3) and (4) on \(u\) and integrate against \(t\bar v\) on this slab. In the differential term integrate by parts only along the fluid rays. Its lower endpoint is \(B_T(v)\) plus the wall integral in (9), and its upper endpoint contributes \(-B_{T_B}(u)\). Thus
\[
 \Re\int_T^{T_B}t\langle v,Zu\rangle_z\,dt+
 M_T(v)-M_{T_B}(u)+B_{T_B}(u)-B_T(v)
 =\frac12\int_{\beta>T}\beta\rho\,|\nu_\rho q_B/\rho|^2\,dz .              \tag{10}
\]
Now (2) at \(T_B\) gives (9), including its stated interpretation at infinity.

With additional incoming illumination let \(u_-\) denote the incoming radial part of \(u\) in the open propagating band and zero on its complement. Then (10) has the extra term
\[
 \Re\int_T^{T_B} t\langle v,\mathcal F_z^{-1}[2i\gamma\,\widehat u_-]\rangle_z\,dt
\]
on its left, since the incoming sign in (3) is reversed. The simplification of the upper endpoint by (2) also requires rechecking. Thus a compact shell identity alone would miss two features of the actual experiment. Even after imposing the original outgoing sign in both places, the finite cross integral in (9) is not a norm. In particular (6) does not promote the strictly positive right side of (9) to a contradiction.

### Finite remainder without assigning a finite part on either side

In the kernel argument for (10), take the difference of the two truncated Mellin forms **at each frequency first**. By section 2 its limit is the difference of the two untruncated forms at that frequency, and the right integral on the finite slab converges in frequency \(L^1\) by the stated absolute \(L^2_z\) bound and Plancherel. This proves the integrated identity without needing to infer convergence in the integrated norm from pointwise convergence.

Write \(Z=L-iP\), where \(L,P\) are the nonnegative real Fourier multipliers \(\sqrt{(\eta^2-k^2)_+},\sqrt{(k^2-\eta^2)_+}\). The **difference** of the divergent energies in (6) has a well-defined limit
\[
 D_T=\lim_{\sigma\uparrow1}\big[E_T(G_{B,\sigma})-E_T(V_\sigma)\big]
  = E_T(u)-2\Re\int_T^{T_B}t\langle w,Lu\rangle_z\,dt .                  \tag{11}
\]
In particular \(D_T>0\) for all sufficiently high regular cuts under the pure experiment. Moreover (9) becomes
\[
 M_T(v)+\tfrac12(E_T(u)+D_T)
 +\Re\int_T^{T_B}t\langle v,-iPu\rangle_z\,dt+\mathcal F_A-B_T(v)
  =\tfrac12\int_{\beta>T}\beta\rho|\nu_\rho q_B/\rho|^2dz .              \tag{12}
\]

To prove (11), expand the difference with \(G_{B,\sigma}=G_{A,\sigma}-V_\sigma\). On the finite cap \(V_\sigma\to w\) in \(L^2\) by section 3, and \(G_{A,\sigma}\to u\) in \(L^2_t H^1_z\) by the Marchaud formula. For the latter convergence split the shift integral at a small radius, use the local uniform continuity of \(\partial_t f_A\) in \(H^1_z\) on the finite slab and its neighborhood, and the factor \(1/\Gamma(1-\sigma)\to0\) against the uniformly bounded remaining tail. This also gives \(G_{A,\sigma}(T)\to u(T)\) in \(L^2_z\). At each evanescent frequency the integrated energy converges by exponential decay of the Bessel expression uniformly in \(\sigma\) near \(1\) for that frequency. The integrands in the outer frequency integral are bounded by the boundary term of (2), which converges in frequency \(L^1\) by the just-proved trace convergence and Plancherel. Thus the evanescent norm squares converge by uniform integrability and tightness. This proves (11). Formula (12) follows directly from (9).

As \(T\uparrow T_B\), the cap integral in (11) tends to zero by local square integrability. Also \(E_T(u)\to E_{T_B}(u)>0\). Indeed \(A(\eta)\) extends to an entire function of \(\eta\) by the regular Bessel pressure formula on a compact meridian. If this energy vanished, \(A\) would vanish on the evanescent interval by the nonvanishing of the decaying derivative there, thus also on the propagating interval. The physical far field would be zero, impossible by outgoing uniqueness and the nonvanishing plane wave on the actual inner wall. This establishes strict positivity at high cuts. It is consistent with (12), whose boundary trace and propagating cross term are not controlled by this positivity.
