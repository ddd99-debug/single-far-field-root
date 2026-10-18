# Actual Q transport: author working calculations

Status: working author record. The outer coordinator's review001 accepted only its frozen A-D scope (actual A0 calculation/component identification and conditional corner filling); see review_001/ACCEPTANCE.json. Actual corner placement and new middle arrival remain unproved. No acceptance for other author material is inferred. This file distinguishes actual supplied germs from a proposed filling. Its mathematical derivations are authorized ordinary workspace records, not substitutes for the rejected MCP memory service.

## 1. Reconstructed entry and its two different domains

Fix the actual support point \(A=(r,\alpha,\beta)\), final real unit tangent \(t=(t_2,t_3)\), and \(B_*>0\) of C145009. In the corresponding real orthonormal frame put
\[
a=y_1-r-i[t_2(y_2-\alpha)+t_3(y_3-\beta)],\quad
b=y_1-r+i[t_2(y_2-\alpha)+t_3(y_3-\beta)],\quad
s=t_3(y_2-\alpha)-t_2(y_3-\beta).
\]
The endpoint is \((a,b,s)=(a_0,0,0)\), \(a_0=2B_*\). The old tube is
\[
T_A=\{\Re a>0,\ \Re b>0,\ \Re a\Re b>(\Im s)^2\}.
\]
C145 review002 supplies full matching endpoint germs on an actual ball \(G=B_{\mathbb C^3}(Y_*,R_g)\), zero on its endpoint Q component. It also supplies compatible ambient germs near every chosen compact part of \(\{(a,0,0):\Re a>0\}\). This latter assertion supplies no zero at a different Q root.

The original principal-source domain is exactly
\[
A_0=\{X+iI:X\in G_D,\ \operatorname{Disk}(X+iI)\cap\overline D=\varnothing\},
\]
where Disk is the closed real disk centered at X, normal to I, of radius \(|I|\); for I=0 it is \(\{X\}\). Equivalently every original \(q_v=(Y-v)^2\), \(v\in\Gamma_D\), avoids \(( -\infty,0]\), with the real center in fluid. Its original principal full fields are paid. The old additional domain is \(A_1=\{\operatorname{dist}(Y,F)<d_1\}\) with the fixed compact convex F of C145003(17), and a paid witness \(d_1>0\). No larger tube is inferred.

C145015 supplies \(E=A_0\cup\bigcup_{0<\lambda\le1}H_\lambda(B_d(Y_*))\), \(d<R_g/32\), and glues it on every overlap to \(A_0\cup A_1\). Its inequalities give
\[
\bigcup_{0<\lambda\le1}H_\lambda(B_d(Y_*))\subset T_A\cup G.
\]
Thus this contraction construction does not furnish an independently large new zero-Q region. Its OFF-Q path is a field identification, not a zero-transport path.

Let \(\mathcal E_{old}\) denote the actually supplied ambient domains, retaining their labels. Let \(\mathcal Z_{old}\) be only those components or patches of \(Q\cap\mathcal E_{old}\) whose zero identity is connected by actual Q overlaps to an original zero patch. These sets must not be identified. In particular a far principal germ and a different leaf-root germ belong to the ambient accounting without automatically belonging to \(\mathcal Z_{old}\).

## 2. Complete coordinate calculation

Use \(\rho=P\), \(B=-i[t_2(y_2-\alpha)+t_3(y_3-\beta)]\), and \(\zeta=s\). On the fixed local root with \(P_x\ne0\),
\[
Y=(x,\alpha+iBt_2+\zeta t_3,\beta+iBt_3-\zeta t_2),\quad P(Y)=\rho.
\]
The Jacobian determinant of \((\rho,B,\zeta)\) with respect to y is \(iP_x\). Write \(N=\nabla P\), \(\chi=N\cdot N\), \(\beta_B=-i(N_2t_2+N_3t_3)\), \(\beta_\zeta=N_2t_3-N_3t_2\). The coordinate gradients have squares \(\chi,-1,1\), their B-zeta product is zero, and their other products are the two displayed beta coefficients. Only rho has a nonzero coordinate Laplacian, \(\Delta P=12\sum y_j^2+6\). The chain rule therefore gives exactly
\[
L=\chi\partial_\rho^2+2\beta_B\partial_\rho\partial_B+2\beta_\zeta\partial_\rho\partial_\zeta-\partial_B^2+\partial_\zeta^2+(\Delta P)\partial_\rho+\kappa^2.
\]
For an actual full zero germ, analytic division gives \(U_\sigma=\rho g_\sigma+\rho^2a_{\sigma,2}+\cdots\). Evaluation at rho=0 gives
\[
2\chi a_{\sigma,2}=-(\Delta P)g_\sigma-2\beta_B\partial_Bg_\sigma-2\beta_\zeta\partial_\zeta g_\sigma.
\]
This determines the next normal coefficient when chi is nonzero. It gives no closed equation for g. The chart condition is \(P_x\ne0\); noncharacteristic Cauchy reconstruction requires \(\chi\ne0\). They are different. These are coordinate checks, not the sought new transport.

The original source equation is
\[
q_v=(x-v_1)^2+d_2^2+d_3^2-B^2+\zeta^2+2iB(t_2d_2+t_3d_3)+2\zeta(t_3d_2-t_2d_3),
\quad d_j=A_j-v_j.
\]
For A it is \(q_A=(x-r)^2-B^2+\zeta^2\). Along the fixed t curve, differentiation of \(P(x(B),\alpha+iBt_2,\beta+iBt_3)=0\) and C145009's explicit H gives
\[
\Re(x'(B_*)-1)=-H'(B_*)/P_x(Y_*)<0.
\]
Thus \(\partial_Bq_A=2B_*(x'(B_*)-1)\ne0\). This verifies the used part of author017 rather than inheriting a review label. The local source zero graph is genuine; it is not an assertion of a full-field singularity.

## 3. Stronger old-tube obstruction, including mixed variables

In any fixed holomorphic x chart,
\[
\Phi(B,\zeta)=\sqrt{(\Re B)^2+(\Im\zeta)^2}-\Re x(B,\zeta)+r
\]
is plurisubharmonic: on each holomorphic disc, the first term is a convex function of two real harmonic functions, hence subharmonic (convex smoothing covers the origin); the second is harmonic. Therefore EVERY analytic disc with its entire boundary compactly in the old tube, including discs mixing B and zeta, remains in the old tube. The same assertion is chart-independent by composing the ambient convex defining function with the disc. Changing direction alone cannot overcome this barrier. A successful mixed disc must use actual paid tube-exterior zero germs.

## 4. Explicit mixed-disc candidate and its unproved actual placement

At a common boundary point q of two paid zero-Q domains, suppose real C2 defining functions r1,r2 (negative inside) have complex-linearly independent differentials. Choose holomorphic linear coordinates u1,u2 centered at q so that
\(r_j=\Re u_j+O(|u|^2)\). For a sufficiently small positive scale e define the biholomorphic polynomial shear
\[
u_1=e(z+2w+w^2),\qquad u_2=e(z-2w+w^2).
\tag{H1}
\]
Its determinant is \(-4e^2\), and its inverse is \(w=(u_1-u_2)/(4e)\), \(z=(u_1+u_2)/(2e)-w^2\). Take \(|z|<1/4\), \(|w|<1\).

On the full side annulus \(3/4<|w|<1\), writing \(x=\Re w\) and \(r_w=|w|\),
\[
\min_j e^{-1}\Re u_j=\Re z+2x^2-r_w^2-2|x|
\le\max(1/4-r_w^2,\ 1/4+r_w^2-2r_w)<-5/16.
\]
For the entire bottom \(|z+1/8|<1/32,\ |w|<1\), the same minimum is at most \(-3/32\), because \(x^2-(\Im w)^2-2|x|\le0\). The C2 errors are uniformly \(O(e^2)\), so these strict margins put the whole side and bottom in \(\{r_1<0\}\cup\{r_2<0\}\) for small e. The center \((z,w)=(1/8,0)\) has \(r_1,r_2>0\), hence is outside both domains.

For each phase, actual matching g on those two domains pulls back to a holomorphic function on this full Hartogs figure. Negative Laurent coefficients in w vanish on the indicated bottom z disk and therefore throughout \(|z|<1/4\). The Cauchy integral over any \(|w|=c\), \(3/4<c<1\), gives a holomorphic filling agreeing on the entire side and bottom. This is a concrete candidate, not a claim that its required q has been found for the full old domain.

FIRST UNPROVED ACTUAL PLACEMENT: a boundary corner of the old tube and a chosen endpoint ball need not be an exposed boundary point of \(\mathcal Z_{old}\); it may already lie in A0, A1, or a paid leaf neighborhood. The inequalities above only exclude the TWO selected domains. They do not exclude all older paid zero patches. Shrinking an old paid ball to manufacture a corner would not pay the requested new arrival. No such artificial shrink is counted as progress. The next calculation replaces the tube boundary by the actual A0 boundary.

## 5. Actual A0 boundary: elimination and minimization on the original source wall

This is a direct local calculation for the actual arbitrary smooth D, not an analytic-D assumption. Use its support chart
\[
v=A-f(\eta,\xi)\nu+\eta t+\xi l,\quad f\ge0,\quad f(0)=df(0)=0,
\]
and write \(h_{jk}=\partial_j\partial_k f(0)\). Its real symmetric Hessian is positive semidefinite; no strict curvature is required. For the ambient null coordinates of section 1 the exact original-source equation is
\[
q_v=(a+f+i\eta)(b+f-i\eta)+(s-\xi)^2.\tag{A1}
\]
At \((a,b,s;\eta,\xi)=(a_0,0,0;0,0)\), the derivative of \(\Im q\) in eta is \(-a_0\). Thus for all nearby targets and xi there is a unique real smooth solution \(\eta=H(a,b,s,\xi)\) of \(\Im q=0\); its first-order part is \(\Im b\). Set
\[
F(a,b,s,\xi)=\Re q_{v(H,\xi)}(a,b,s).
\]
At the endpoint, \(F_\xi=0\) and \(F_{\xi\xi}=2+a_0h_{22}>0\). On a sufficiently small fixed source interval F remains strictly convex in xi. It therefore has a unique smooth interior minimizer \(\xi_c(a,b,s)\). Define \(m(a,b,s)=F(a,b,s,\xi_c)\).

Outside this source patch all source quadratics have a uniform cut gap at the endpoint, by the exact unique-contact statement009 and compactness. After shrinking the target neighborhood this persists. The real target center remains in \(G_D\), since its normal coordinate is near \(B_*>0\). Within the patch, the only possible nonpositive-real source quadratics are precisely F along the eliminated graph. Its minimum is interior and unique, and the patch-edge contribution stays positive. Consequently this is the ACTUAL local principal domain:
\[
A_0=\{m>0\}\quad\hbox{in this target neighborhood}.\tag{A2}
\]
The cases m=0 and m<0 give an actual source on the cut; this is a domain statement, not a field singularity assertion.

For a fully explicit second jet put \(u=a-a_0\), \(v_b=\Im b\), \(s_R=\Re s\), \(s_I=\Im s\), and \(d=1+a_0h_{22}/2>0\). Expanding (A1), solving the imaginary equation to first order and minimizing the resulting quadratic give
\[
\xi_c=\frac{s_R-(a_0h_{12}/2)v_b}{d}+O(|(u,b,s)|^2),
\]
\[
m=a_0\Re b+(\Re u)(\Re b)+s_R^2-s_I^2+\frac{a_0h_{11}}2v_b^2
-\frac{[s_R-(a_0h_{12}/2)v_b]^2}{d}+O(|(u,b,s)|^3).\tag{A3}
\]
All remainders are local bounds for the actual smooth source graph, and do not require it to have a holomorphic extension. Substitution into Q uses its actual graph \(a=\phi(b,s)\). Let \(r_Q=-m(\phi(b,s),b,s)/a_0\). Then \(dr_Q(0)=-d\Re b\), so the complex tangent is b=0; on that tangent
\[
r_Q(0,s)=\frac{s_I^2-(1-1/d)s_R^2}{a_0}+O(|s|^3),\qquad
\partial_s\partial_{\bar s}r_Q(0)=\frac{1}{2a_0d}>0.\tag{A4}
\]
Thus the actual principal-domain boundary restricted to Q is strictly pseudoconvex at this endpoint for every permitted source Hessian, including zero curvature. This computes the relevant domain; it does not provide an automatic continuation theorem.

The local set m>0 on Q is a connected epigraph in \(\Re b\), after a product-chart shrink justified by \(\partial_{\Re b}m(0)=a_0\). Its nonempty tube part carries the original zero identity. Holomorphic identity therefore gives the same two-phase zero label on this ENTIRE local A0-Q component. It was already supplied by the old physical A0 field and its Q identity; it is not a new middle arrival.

For example, if the actual \(h_{22}>0\), set \(s=t\) real, \(\Im b=0\), \(\Re b=-h_{22}t^2/(4d)\). Equation (A3) on Q gives \(m=a_0h_{22}t^2/(4d)+O(t^3)>0\) for small nonzero t. These points lie OUTSIDE the supporting tube because \(\Re b<0\), but already INSIDE A0 with the same zero label. This is a concrete reason that a tube/ball corner can be a false new entrance. It is an example within the calculation, not an extra curvature hypothesis on the target.

On any compact subset of this actual A0 component the original source formula also supplies the actual normal quotient, not just its zero value:
\[
g_\sigma=\frac{1}{P_x}\left[\sigma i\kappa\delta_1p_\sigma-
\int_{\Gamma_D}q_D^\sigma(v)
\frac{e^{\sigma i\kappa r_v}(\sigma i\kappa r_v-1)(x-v_1)}{4\pi r_v^3}\,dS_v\right],\quad r_v=\sqrt{q_v}\text{ (original principal)}.\tag{A5}
\]
The compact cut gap and \(P_x\ne0\) justify every derivative and a finite actual norm. Formula (A5) does not extend across an unpaid source-cut region by assigning new roots.

## 6. Current entrance outcome

The actual-domain calculation (A1)-(A5) replaces the insufficient tube test. It has not located an exposed corner of the complete old zero domain, nor a full side ring reaching a new middle point. Consequently the quadratic-shear construction of section4 is not promoted to an actual transport result. The next route must consume a new physical/source constraint; the specific zero-D interior representation identity is now being examined. Generic repeated Hartogs/CK variants are not the next step.

## Scope and reproduction

The subsequent complete old-domain comparison is in CONVERGENCE.md section1. It retains the actual C145003 F and d1, with the exact distance formula(N1), G, the015 contraction pieces and the genuinely supplied leaf neighborhoods/components. Its later source-tube period wedge is NOT added to the target zero atlas. The small fixed-t Q interval used to calibrate that calculation is explicitly still inside G; no new middle point or Hartogs placement is claimed.

Sections 1-3 and5 are reconstruction/direct local calculations; section4 is an explicit conditional geometry calculation whose actual-domain premise remains open. No new middle point is yet certified. Reproduce the operator from the listed coordinate gradients, the source polynomial by expansion, (H1)'s side/bottom inequalities by maximizing a convex quadratic in \(|\Re w|\), and (A3) by minimizing its displayed source quadratic. No numerical scattering or parameter scan is involved. Cauchy reconstruction of a new actual full germ is not claimed before its full actual entrance is established.
