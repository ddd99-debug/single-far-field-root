# Complete physical and coefficient definitions for this review

Normalize y=k O^T x, Oe3=d, and restore x=Oy/k. Let p(y)=exp(i y3). The whole scattered solution P_A[f] solves (Delta+1)w=0 in the complete connected exterior of A, w=f on its entire wall and the outgoing radiation condition. E=Tr_B P_A and Msrc f=f|B-E(f|A); use Msrc for this response map to distinguish it from the meridian divided difference.

Let v=1/10, zeta=u+iv, Tseed=(-15+sqrt(160pi^2-375))/4, a=-pi+sqrt(pi^2+Tseed), b=a+2pi, qbar=a/b. Let H_l=j_l+i y_l, E_l=H_l(b)/H_l(a), gamma=-a^-2, alpha=-(ab)^-1. Set

 m=-iH_0(a)j_0(r), h=-iH_3(a)j_3(r)P_3(y3/r),
 r_j=gamma j_j(r)P_j(y3/r)/[alpha v(j_j(b)-E_j j_j(a))], j=1,2,
 I=(1-t)e^(i chi)(m+zeta h)+tp+e^(i chi)zeta sum c_j r_j,
 U=I+P_A[-I|A], F=e^(-i chi)U|B,
 a_nor=e^(-i chi)partial_nA U, b_nor=e^(-i chi)partial_nB U.

Regular series define the sources at the origin. In the proof the normal traces are abbreviated a,b; the context distinguishes them from the seed radii. The constant projection factor c0=v alpha/gamma is also written c_proj; it is not a control component.

For w_plus=r exp(i theta), w_minus=r exp(-i theta), mu=cos theta, define
 M_r=[Phi(w_plus)-Phi(w_minus)]/(w_plus-w_minus),
 J_r=Phi'(w_plus)Phi'(w_minus), Z_r=[Phi(w_plus)+Phi(w_minus)]/2,
 X_r=(r M_r sin(theta)cos(phi),r M_r sin(theta)sin(phi),Z_r).
The pole values are removable divided differences. Phi has real Laurent coefficients. The material walls are X_Q and X_1; both complete materials are radial ball-like, nested, embedded and positively separated. Area is r^2 M_r sqrt(J_r)dOmega and material normal derivative is (r sqrt(J_r))^-1 partial_s. Only physical fluid evaluations are used. The full outer-sphere relation for total U is (partial_r-Lambda_out)U=(partial_r-Lambda_out)I.

The inherited retained width is Hinf>Dmax+sigma_min, Dmax=max_(Q in I_mod) log(1/Q), eta=(Hinf-Dmax-sigma_min)/16, Hg=Hinf-eta, H=Hc=Hinf-4eta, sigma=H-log(1/Q). Geometry is measured by max_(j<=12) sup_(e^-Hg<=|w|<=e^Hg)|(w partial_w)^j(Phi-Phi_star)|. The smaller closed annulus has a genuine interior holomorphic neighborhood. No extension past the old closed Hinf boundary is assumed. Candidate radii are independent research parameters, not inverse or zero conditions. All complex nonzero branches and reserves used in a bound must be paid.

Let Y_l0=sqrt((2l+1)/(4pi))P_l, with axial functions represented in these coefficients. The real analytic Hilbert norm is
 ||f||_(A_tau^p)^2=sum_(l>=0) exp(2tau l)(l+1)^(2p)|f_l|^2.
The full spherical Sobolev norm uses weights (l+1)^(2s) on all l,m. Reflected Re/Im in complex ellipses mean coefficient conjugation and analytic reflection, agreeing with ordinary Re/Im on the real sphere; they are not pointwise conjugation at a complex coordinate.

At the current state Rf=Re f-(u/v)Im f, Sf=Im f/v, b_R=Rb, m_phase=Sb/b_R, J_b=S-m_phase R. Thus J_b b=0. These are current row operations applied after the physical derivative. Normal speeds H_A,H_B are real. Their tangential common-meridian velocities are fixed by the complete Laurent formula; they are not independently set to zero. Both means determine Qdot and f0. The source column includes every c_j DQ_j and the diagnostic -i dchi F term.

The upper normalization calN keeps physical rows1,2 and shifted high rows n+3, with the exact old D_n(Q,u)=(Q/qbar)^(n+1)D_n(u). It never deletes the weighted constant obligation. When a displayed norm uses N0, it means the actual bounded norm of this full normalization between its declared raw weighted row space and fixed coefficient space, all finite exceptional rows included. No seed constant is supplied as a changed-geometry bound. One may first read formulas (62)-(88) as exact identities before this linear normalization. The original lower rows are dc/t. Every use of an old joint inverse additionally assumes its correct full domain/range and norm, not just a 2x2 core.

Uncentered equations are solved first. Recover the actual inner barycenter z and translate both materials by -z e3, multiplying the field by e^-iz; the plane is unchanged. A velocity has s=Vol(A)^-1 integral_(centered boundary A)x3 H_A dS and adds s(partial3-i)I exactly once. Off zero retain the chart/phase transport. The physical residual satisfies Im integral_B conjugate(F)b dS=0; scalar constant recovery requires the actual nonzero beta after re-solve. This packet makes no off-zero beta or nonlinear iteration estimate.
