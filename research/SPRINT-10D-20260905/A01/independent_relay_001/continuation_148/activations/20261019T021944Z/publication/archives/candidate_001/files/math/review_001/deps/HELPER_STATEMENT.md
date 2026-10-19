# C148 helper 001, version 001: central source-pair wall and the specified Z composite

**Evidence class: AUTHOR_RESEARCH. Verdict: CHECKPOINT.** This is author-side mathematical work, not independent verification, native `correct`, a physical counterexample, or a complete source-wall transport theorem.

## Fixed inputs and notation

Use the original real unit vector `t=(0,t2,t3)`, without rotation or reselection, and the original `ell0=ell(A)`. Put

\[
 P(y)=\sum_{j=1}^3(y_j^4+y_j^2)-1,\quad
 \Gamma=\{P=0\}\cap\mathbb R^3,\quad Q=\{P=0\}\subset\mathbb C^3,
\]
\[
 v=t_2y_2+t_3y_3,\quad w=\ell(y)=-t_3y_2+t_2y_3,
 \quad x=y_1,
\]
\[
 L=\max_\Gamma|w|,\quad |\ell_0|<L,\quad
 \psi(w)=\frac{L^2-w^2}{L^2-\ell_0^2},\quad
 \psi_0=\psi(0)=\frac{L^2}{L^2-\ell_0^2}.
\]

The inequality follows from the original `A in int K`. The coordinate notation above is only an orthonormal decomposition for calculation; it does not change the original direction or the original polynomial. Define exactly the requested fields

\[
 V=P_x\partial_v-P_v\partial_x,\qquad W=\psi(w)V,
 \qquad B=P_x\partial_w-P_w\partial_x,\qquad Z=(1+x)B.
\]

Both flows are the real-coefficient holomorphic ODE flows, continued from real time on the specified local flow branch. The composite is `F(tau,zeta)=F^Z_zeta o F^W_tau`. All squares below are complex bilinear squares.

Put

\[
 c=t_2^4+t_3^4\in[1/2,1],\quad e=1-c=2t_2^2t_3^2,
 \quad\gamma=t_2t_3(t_3^2-t_2^2),
\]
\[
 \gamma^2=\frac{e(2c-1)}2,\quad
 a=\sqrt{\frac{\sqrt5-1}{2}},\quad v_\pm=\pm(a,0,0),
 \quad\rho=(1+c)^{-1/4},\quad R=\rho^2.
\]

Here `v_+` and `v_-` denote points, not the scalar coordinate `v`.

## S1. Exact central-pair event and its autonomous horizontal wall

For `0 <= r <= rho`, define positive real roots

\[
 x(r)=\sqrt{\frac{-1+\sqrt{5+4r^2-4cr^4}}2},\quad
 u(r)=\int_0^r\frac{d\xi}{4x(\xi)^3+2x(\xi)},
 \quad u_a=u(\rho),\quad h=\frac{u_a}{\psi_0}>0.
\]

If `r=r(u)` is the increasing inverse, then on this finite central trajectory

\[
 F^W_{is}(v_\pm)=\pm Y(s),\qquad
 Y(s)=(x(r),ir t_2,ir t_3),\quad u=\psi_0s.
\]

The fixed source-pair square

\[
 q_0(is)=(F^W_{is}v_+-F^W_{is}v_-)^2=4(x(r)^2-r^2)
\]

is strictly positive for `0 <= s < h`, vanishes first for this pair at `s=h`, and has derivative

\[
 \frac{dq_0(is)}{ds}\bigg|_{s=h}=-32\psi_0.
\]

At that event `Y(h)=(rho,i rho t2,i rho t3)` and

\[
 \nabla P(Y(h))^2=16+16\rho^6(1-c_6)\ge16,
 \qquad c_6=t_2^6+t_3^6.
\]

Thus this is a **non-diagonal kernel zero with nonzero normal square**, not a collision of the two image points and not a normal characteristic point. The two images are distinct. It is not asserted to be the first event among all source pairs, all real tangent directions, or all flow-existence failures.

For any compatible common autonomous W-flow continuation from the real axis, real source reparameterization forces a kernel zero at its first crossing of either `Im tau=h` or `Im tau=-h`. Therefore a branch satisfying the strict all-source-pair nonvanishing condition cannot cross those horizontal lines. This remains a geometric obstruction to that branch and condition, not a nonextension theorem for the physical field or for every possible source representation.

The square root on the displayed central pair is the positive real root for `0 <= s < h`; its first zero is simple in `tau`. No new principal-root choice is made at the event.

## S2. Exact quadratic jet for the prescribed composite

For the same original source pair let

\[
 q(\tau,\zeta)=
 \left(F^Z_\zeta(F^W_\tau v_+)-F^Z_\zeta(F^W_\tau v_-)\right)^2.
\]

This is holomorphic in a neighborhood of `(tau,zeta)=(ih,0)` on the two finite local flow branches constructed in the proof. Write `epsilon=tau-ih`. Then

\[
\begin{aligned}
 q(ih+\epsilon,\zeta)
 ={}&32i\psi_0\epsilon+32i\gamma R^2\zeta
 +64\psi_0^2(2+eR)\epsilon^2\\
 &+128\gamma\psi_0R^2[2+(3-c)R]\epsilon\zeta
 +K_2\zeta^2+O((|\epsilon|+|\zeta|)^3),
\end{aligned}
\]

where

\[
 K_2=16R^2\left[(2R+1)\{1+6e(1+R)\}-4\gamma^2R(1+R)\right]>0.
\]

In particular the fixed pair is moved off its old zero at first order when `gamma != 0`. When `gamma=0` (coordinate-axis or equal-absolute-component directions), its first pure-zeta variation is `K2 zeta^2`, with nonzero positive `K2`. The factor `(1+x)` in Z is included in all second derivatives.

## S3. A persisting, shifted local wall of actual real source pairs

There is a unique holomorphic zero graph of the fixed pair near this event,

\[
 \tau_*(\zeta)=ih-\frac{\gamma R^2}{\psi_0}\zeta
 +i\frac{\Lambda}{32\psi_0}\zeta^2+O(\zeta^3),
\]
\[
 \Lambda=16R^2(2R+1)
 \left[1+6e\left(R+\frac{2-c}{1+c}\right)\right]>0.
\]

For every small complex zeta, let `h(zeta)=Im tau_*(zeta)` and `r(zeta)=Re tau_*(zeta)`. At any nearby parameter `tau=a0+i h(zeta)`, the two actual real source points

\[
 X_\pm=F^W_{r(\zeta)-a_0}(v_\pm)\in\Gamma
\]

are distinct and satisfy `q_F(tau,zeta;X_+,X_-)=0`. This uses real W-flow only for the source reparameterization. Therefore the real hypersurface

\[
 \mathcal M=\{(\tau,\zeta):\operatorname{Im}\tau=h(\zeta)\}
\]

is a local kernel-zero wall for the composite on the compatible local branch. In a sufficiently small product neighborhood, a path crossing from below this graph to above it must meet a genuine non-diagonal source-pair zero. This asserts a local persisting obstruction, **not uniqueness of this wall, not absence of earlier source-pair failures, and not a global no-bypass theorem in two complex parameters**.

For `zeta=u+iv`, its height has the expansion

\[
 h(\zeta)=h-\frac{\gamma R^2}{\psi_0}v
 +\frac{\Lambda}{32\psi_0}(u^2-v^2)+O(|\zeta|^3).
\]

In particular, small nonzero real zeta **raises this specific local wall to second order**. The calculation therefore gives Z a genuine local effect. It does not certify that the region between the former height and the raised graph is legal for all source pairs, diagonal directions, areas, roots, or the complete physical field. Small imaginary zeta changes the height linearly when `gamma != 0`; when `gamma=0` it lowers this wall to second order.

## S4. Exact limits of the result

The full weight psi, the original ell0, and the original t are retained. This result establishes no target comparison for the original 017 curve and no new Q patch. Z generally changes the marked 017 endpoint, since `Z ell=(1+x)P1`; a nonzero zeta cannot silently retain the unmodified target or its field label.

The first unproved arrow is: **construct a finite composite/nonautonomous path to a predeclared useful target with a common full-wall flow, all source-pair and diagonal margins, compatible normal/area/kernel branches, and the original complete physical Cauchy germ.** The local quadratic calculation and persisting graph pay none of those whole-wall or physical-identity obligations.

`T_QN_closed=false; general_CB_closed=false; new_original_pair_exclusion=false; new_middle_arrival=false; native_acceptance=none.`
