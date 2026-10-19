# Axis-direction second-pair calibration

**AUTHOR_RESEARCH; supplemental to S1--S4.** This is only the original-direction subcase `t2*t3=0`, not a replacement of the original t. It gives two explicit local source-pair walls and does not settle arbitrary small complex composite parameters.

In `(x,v,w)` coordinates, `c=1,e=gamma=0` and

\[
 P=x^4+x^2+v^4+v^2+w^4+w^2-1.
\]

Retain the original `psi0` and let `a,rho,R,h` be as in S1. Take the *second* real antipodal source pair `b_pm=pm(0,a,0)`. Its pure imaginary W trajectory is

\[
 F^W_{is}(b_\pm)=\pm Y_2(s),\qquad
 Y_2(s)=(-ir,x(r),0),\quad u(r)=\psi_0s.
\]

Indeed `dx_coordinate/du=-i A(x(r))` and `dv_coordinate/du=k(r)` follow from the same ODE as for the first pair, now with the x and v roles exchanged and the indicated factor -i. Its square is again `4(x(r)^2-r^2)` and first vanishes at the same h, with `q_{2,tau}=32i psi0`.

For the prescribed Z, at `Y_2(h)=(-i rho,rho,0)` one has

\[
 P_w=0,\quad P_{ww}=2,\quad P_x=-ik,
 \qquad k=2\rho(1-2R),\quad x=-i\rho.
\]

The derivative calculation in PROOF section 6 applies to any central point with w=0, even when x is complex. It gives `q_{2,zeta}=0` and

\[
\begin{aligned}
 q_{2,\zeta\zeta}
 &=8\left[P_x^2-(1+x^2)xP_{ww}P_x\right]\\
 &=8\left[-k^2+2(1-R)\rho k\right]\\
 &=32R^2(1-2R)<0,
 \qquad R=1/\sqrt2.
\end{aligned}
\]

Thus its fixed-pair holomorphic zero graph is

\[
 \tau_{2,*}(\zeta)=ih+
 i\frac{R^2(1-2R)}{2\psi_0}\zeta^2+O(\zeta^4).
\]

For comparison the first pair gives

\[
 \tau_{1,*}(\zeta)=ih+
 i\frac{R^2(2R+1)}{2\psi_0}\zeta^2+O(\zeta^4).
\]

The fourth-order remainder is justified, rather than assumed: reflection in w preserves P and the bilinear square, fixes every initial central point, and conjugates Z-time zeta to -zeta. W preserves w=0. Therefore each pair square is even in zeta; uniqueness of the implicit zero graph makes each tau_j,* even as well.

For small nonzero real zeta, the first graph moves above h and the second moves below h. For small nonzero purely imaginary zeta the signs reverse. The same real W-source reparameterization as S3 converts each fixed-pair graph into a graph of zeros for actual distinct real source pairs. In particular the proposed real-zeta delay of the first axis pair does not remove the axis obstruction: this second pair already produces a lower local wall.

For general `zeta=u+iv`, their leading height changes are their displayed real coefficients times `u^2-v^2`. These second-order terms do not decide the directions `u^2=v^2`. No fourth-order computation, all-source-pair claim, or general-small-complex-parameter exclusion is made here. Other source pairs or diagonal/flow failures can also occur earlier.
