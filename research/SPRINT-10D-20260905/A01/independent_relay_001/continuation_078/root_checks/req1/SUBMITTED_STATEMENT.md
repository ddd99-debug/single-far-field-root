# Complete asymmetric inversion system and actual prescribed-plane repair test

Fix the ORIGINAL k>0, d in S^2 and p(x)=exp(ik x dot d), with coefficient one. For an admissible obstacle K write U_K=p+s_K for its actual sound-soft field, with only s_K outgoing, and use s_K(y)=exp(ik|y|)f_K(y/|y|)/|y|+O(|y|^-2) to fix the complete far-field normalization. No equality of data is assumed below unless expressly stated.

Choose a>0, R>3a, h=a/2, b>R+2a, c_z!=0, L>0. In fixed orthonormal coordinates let rho=(x_1^2+x_2^2)^(1/2), c=(b,0,c_z),
 K_±={(rho-R)^2+(z∓h)^2<a^2},
 I(x)=c+L^2(x-c)/|x-c|^2, D_±=I(K_±).
All these are full solids, not truncated contact germs. Set r=|x-c| and O_x=Id-2(x-c)(x-c)^T/r^2.

(A) The four obstacles are distinct within each pair, bounded, one-sided real analytic with connected exteriors. The common exterior of each pair is connected. Their two full transverse contact circles are exposed. Their normal angle is pi/3. The image contact system is genuinely non-C3: no nonidentity rotation about the axis of either image contact circle preserves both image walls. No actual common zero field or same-data pair is asserted by these geometric facts.

(B) For j=± define the pullback of the ACTUAL image-obstacle response
 V_j(x)=L/r U_(D_j)(I(x)), x in G_(K_j) minus {c}.
It is smooth up to every K_j wall, zero on the whole wall, and obeys EXACTLY
 (Delta+k^2 W)V_j=0, W=L^4/r^4.
In any full fluid circular region with rho>0 and (rho,z)!=(b,c_z), writing V_j=sum_m v_j,m(rho,z)exp(im theta), the complete system is
 [partial_rho^2+rho^-1 partial_rho+partial_z^2-m^2/rho^2]v_j,m
       +k^2 sum_n W_(m-n)v_j,n=0.
Here A=rho^2+b^2+(z-c_z)^2, B=2b rho, s=(A^2-B^2)^(1/2), q=(A-s)/B, and
 W_m=L^4 q^|m|[A/s^3+|m|/s^2]>0.
All sums converge with local derivatives; no modes or interactions are omitted. The wall normal and area formulas are
 partial_nuK V_j=(L^3/r^3)(partial_nuD U_(D_j)) o I,
 dS_(I x)=L^4/r^4 dS_x.
For a nonzero trace the additional normal term is -(nuK dot(x-c))V/r^2 and must be retained.

The original prescribed-plane/global outgoing input is, uniformly for omega in S^2,
 V_j(c+r omega)=L/r exp(ik c dot d+ikL^2 omega dot d/r)
 +L^-1 exp(ikL^2/r+ik c dot omega) f_(D_j)(omega)+O(r).
In particular this is not a source-free regular condition at c. It encodes the same original coefficient-one plane and the full complex outgoing datum; no new incident field or active physical source has been introduced.

(C) Let Q rotate the OLD coordinates by 2pi/3 around their z axis, zeta=exp(2pi i/3), and P_l V=(1/3)sum_(t=0)^2 zeta^(-lt)V(Q^t x), l=0,1,2, defined only where all evaluations are fluid and away from their poles. For each actual V_j all THREE P_l V_j are nonzero on every nonempty open subset of their common domain. Thus the complete forcing really excites every character, not just a finite jet. This does not assign a homogeneous boundary/PDE to a projected field.

For the actual fluid circles x_delta(theta)=(b cos theta,b sin theta,c_z+delta), delta>0 small, put T_delta(theta)=V_j(x_delta(theta)). Use normalized L2(dtheta/(2pi)) and its orthogonal Fourier projection Pi_N onto |m|<=N. There are constants C,delta_0>0 depending on this fixed actual problem such that
 lim_(delta down to0) delta ||T_delta||_2^2=L^2/(2b),
 ||Pi_N T_delta||_2^2 <= C(2N+1)[1+log(b/delta)]^2
for every N>=0 and 0<delta<delta_0<b. Consequently if (2N(delta)+1)delta[1+log(b/delta)]^2 tends to zero, then
 ||(Id-Pi_N)T_delta||_2/||T_delta||_2 ->1.
No finite angular polynomial can agree with V_j on an open full circular collar. These conclusions concern each TOTAL pullback; the common incoming term cancels in V_+-V_- and the conclusion is not transferred to that difference.

(D) Test instead the naive forward transfer of the actual OLD responses:
 Z_j(x)=L/r U_(K_j)(I(x)), E_j=U_(D_j)-Z_j on G_(D_j) minus {c}.
Every old/image wall and its actual response is retained. On the whole image boundary E_j=0, but in the fluid
 (Delta+k^2)Z_j=k^2(1-W)Z_j,
 (Delta+k^2)E_j=k^2(W-1)Z_j.
The right side is not zero on any open set. Thus no homogeneous Helmholtz correction, outgoing or otherwise, can turn this unchanged transferred germ into a constant-k physical solution. With r_0>0 sufficiently small that B_(r_0)(c) is fluid for both images,
 lim_(epsilon down to0) epsilon^3 integral_(epsilon<r<r_0)|grad E_j|^2 dx=4pi k^2 L^6/3.
For the TWO-response correction the sharper cancellation is
 lim_(epsilon down to0) epsilon integral_(epsilon<r<r_0)|grad(E_+-E_-)|^2 dx
       =k^2 L^2 ||f_(K_+)-f_(K_-)||_(L2(S^2,domega))^2.
If the old complete far fields agree, their transferred difference is exactly zero near c, rather than retaining the individual divergence.

A finite smooth cutoff repairs the singular trial but not its two-wall matching: take eta smooth compactly supported, identically one on a neighborhood containing c and both image closures; take chi_epsilon=0 for r<=epsilon and =1 for r>=2epsilon; assume 2epsilon is separated from the walls. Set F_j,epsilon=p+eta(chi_epsilon Z_j-p), with the singular expression set to zero where chi=0. Then F_j,epsilon is smooth in the actual exterior, has zero trace on ALL image walls, equals p at infinity, and the ACTUAL W_j,epsilon=U_(D_j)-F_j,epsilon is outgoing, zero on all walls, and solves the full forced equation (Delta+k^2)W_j,epsilon=-(Delta+k^2)F_j,epsilon. No product-rule terms are deleted. For r_0 within eta=1,
 liminf_(epsilon down to0) epsilon^3 ||grad W_j,epsilon||_(L2(B_(r_0)(c)))^2 >= pi k^2 L^6/6.
This is the cost of the specified singular transfer/cutoff, not a lower bound for every direct shape correction or for the actual far-field difference of the image pair.

Scope: (A)-(D) are a complete full-geometry/global countertest of finite-character/finite-band closure and homogeneous Kelvin repair. The forced system is derived exactly and these constraints on its ACTUAL solutions are proved, but its joint second-wall kernel is not solved. In particular this theorem neither proves f_(D_+)!=f_(D_-) nor constructs equality; it gives no controlled non-diagonal near-root, no nonlinear whole-wall inverse, and no reduction of general original competitors to this family. The original full-class alternative remains UNRESOLVED.
