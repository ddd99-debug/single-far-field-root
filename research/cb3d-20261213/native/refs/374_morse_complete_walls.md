# Two complete Helmholtz zero walls through a Morse transition

Fix \(k>0\) in three dimensions. There is an explicit real-analytic family of entire complex Helmholtz waves for which two disjoint compact embedded real-analytic zero walls join into one. Each of the three regular walls is a sphere topologically. The field has two linearly independent real phases. At the transition the real common factor has a nondegenerate critical point, and both scalar phases vanish to third order there. A different family of Morse germs, for which one scalar phase itself has a nondegenerate critical point, admits a finite-order obstruction to this transition.

## 1. Exact compact wall transition

Write \(\rho^2=x^2+y^2\). For \(q>0\) put
\[
 A_q(\rho)=\frac{2J_1(q\rho)}{q\rho},\qquad A_q(0)=1 .
\]
The series begins with \(1-q^2\rho^2/8\). It is entire in \(\rho^2\) and satisfies
\[
 A_q''+\frac3\rho A_q'+q^2 A_q=0.
\]
For a function \(F(\rho,z)\) smooth in \(\rho^2,z\),
\[
 (\Delta_{\mathbb R^3}+k^2)((x+iy)F)
 =(x+iy)(F_{\rho\rho}+3\rho^{-1}F_\rho+F_{zz}+k^2F).
 \tag{1}
\]
Choose \(0<\beta<k\) sufficiently close to \(k\), and set
\[
 \ell=\sqrt{k^2-\beta^2},\qquad
 \gamma=\sqrt{k^2-\ell^2/4},\qquad L=2\pi/\ell .
\]
For sufficiently small fixed \(\epsilon>0\), define
\[
 \begin{split}
 F_\tau(\rho,z)
 &= A_\beta(\rho)\cos(\ell z)-(1+\tau)A_k(\rho)\\
 &\hspace{9mm}+\epsilon\{A_k(\rho)-A_\gamma(\rho)\cos(\ell z/2)\},\\
 W_\tau(x,y,z)&=(x+iy)F_\tau(\rho,z).
 \end{split}                                                     \tag{2}
\]
Every \(W_\tau\) is an entire solution of \((\Delta+k^2)W_\tau=0\), by (1). Its real and imaginary parts \(xF_\tau,yF_\tau\) are linearly independent on every open ball.

**Radial control.** Let \(\alpha\) be the first positive zero of \(2J_1(s)/s\). This function is positive up to \(\alpha\) and has a simple zero with negative derivative at \(\alpha\). These usual first-zero properties also follow from the radial ODE, the oscillation of \(J_1\), and uniqueness for the ODE at positive arguments. Choose \(\beta\) close enough to \(k\) that \(A_k<0,\ A_k'<0\) on \((\alpha/k,\alpha/\beta]\). There is \(R<\alpha/\beta\) such that
\[
 A_\beta>0\quad(0\leq\rho\leq R),\qquad
 A_k(R)/A_\beta(R)<-1.
\]
The ratio \(B=A_k/A_\beta\) strictly decreases on \((0,R]\). While \(A_k\) is positive this follows from
\[
 [\rho^3(A_k'A_\beta-A_k A_\beta')]'=-(k^2-\beta^2)\rho^3 A_k A_\beta .
\]
After its first zero, \(A_k<0,\ A_k'<0,\ A_\beta>0,\ A_\beta'<0\). Here \(A_\beta'<0\) up to its first zero follows by integrating \((\rho^3 A_\beta')'=-\beta^2\rho^3A_\beta\). At \(\rho=0\), \(dB/d(\rho^2)=-\ell^2/8\). Consequently \(-dB/d(\rho^2)\) has a positive minimum on this compact radial interval.

At \(\epsilon=\tau=0\), \(F_\tau/A_\beta=\cos(\ell z)-B\). For sufficiently small \(\epsilon,|\tau|\), the function \(F_\tau/A_\beta\) is strictly increasing in \(\rho^2\) throughout the closed cylinder \(0\leq\rho\leq R,\ |z|\leq L\), and strictly positive on its side. On the axis, with \(v=\cos(\ell z/2)\),
\[
 F_\tau(0,z)=(v-1)(2v+2-\epsilon)-\tau.                         \tag{3}
\]
It takes values \(-\tau\) at \(z=0\), \(2\epsilon-\tau\) at \(z=\pm L\), and \(-2+\epsilon-\tau\) at \(z=\pm L/2\). On \(0<z<L\), \(v\) decreases strictly from 1 to \(-1\). For \(\tau<0\) sufficiently near zero, the quadratic in (3) has two simple roots in \((-1,1)\). For \(\tau>0\) sufficiently near zero, it has precisely one simple root in \((-1,1)\), the other lying above 1. Hence the set \(F_\tau(0,z)<0\) inside the slab comprises two intervals for \(\tau<0\) and one interval for \(\tau>0\). At \(\tau=0\) the intervals touch at \(z=0\).

Over each such interval \(I\), radial monotonicity gives precisely one positive simple root \(\rho^2=s(z)\) in the cylinder. The analytic implicit function theorem continues \(s\) to the endpoints, where \(s=0,\ s'\ne0\), by simplicity of the axis roots. The region \(\{z\in I,\ x^2+y^2<s(z)\}\) is bounded, connected and has one complete compact embedded real-analytic boundary of genus zero. Its two poles are regular since \(s'\ne0\) there. Its whole boundary has a neighborhood inside the cylinder, since the two lids and the side are strictly positive. The two regions for \(\tau<0\) have disjoint closures. For \(\tau>0\) the region is a single connected obstacle with one wall. All the indicated walls are exact zeros of \(W_\tau\). The axis is also a zero of \(W_\tau\), including portions outside these regions.

At \(\tau=0\),
\[
 F_0=\ell^2(1-\epsilon/4)
       \left(\frac{\rho^2}{8}-\frac{z^2}{2}\right)+O((\rho^2+z^2)^2),
 \qquad \partial_\tau F_\tau(0,0)=-1.                            \tag{4}
\]
This gives a nondegenerate Morse transition. In the fluid away from \(xF_\tau=0\), the quotient of the two real phases is \(H=y/x\). The current is regular everywhere and equals
\[
 \operatorname{Im}(\overline{W_\tau}\nabla W_\tau)
     =F_\tau^2(-y,x,0).
\]
It is divergence free and tangent to every surface of revolution. The singular quotient at the axis is compatible with a smooth wave and a smooth current. In particular a proof using a smooth quotient at every point of a reconnecting wall requires an additional hypothesis.

Each regular obstacle just constructed scatters \(W_\tau\) with identically zero scattered field when \(W_\tau\) is the incident wave. For each \(\tau<0\) this gives two distinct single-component smooth obstacles and the same whole incident field. The calculation is local to one periodic cell for the choice of obstacles, while the incident wave is entire. For a prescribed unit plane \(p=e^{ikd\cdot x}\), every true scattered wave is \(O(1/r)\) uniformly in direction. Since \(W_\tau(0,0,z)=0\) for all real \(z\), \(W_\tau\) cannot equal \(p\) plus an outgoing scattered field in the exterior of any bounded obstacle. Equality on even an open subset of a connected fluid would enforce equality throughout it by unique continuation. The construction resolves the compactness and connectivity issues of this surgery for the illumination (2). It supplies no original-CB counterpair.

## 2. Rigidity of the zero sheets of one fixed germ

Let a nonzero complex Helmholtz solution be defined on a full neighborhood of a point. Two smooth embedded hypersurface germs in its zero set which are tangent at the point coincide as germs. To prove it, take a real nonzero scalar phase \(f\) and flatten the common tangent *linearly* to \(z=0\). Write the surfaces as \(z=\phi_j(x,y)\). Smooth division in the normal coordinate gives \(f=(z-\phi_1)h\). If the graphs differ in every neighborhood, points of the open set \(\phi_1\ne\phi_2\) accumulate at the origin. On that set \(h(x,y,\phi_2(x,y))=0\), so all its derivatives vanish at the origin by continuity. The first nonzero Taylor term \(P_m\) of \(f\) exists by analyticity and is a homogeneous harmonic polynomial. Since both graphs are tangent to \(z=0\), \(P_m\) is divisible by \(z\), and the first homogeneous term of \(h\) is \(P_m/z\). The flat composition with the second graph makes \(P_m/z\) vanish on \(z=0\). Thus \(z^2\) divides \(P_m\), which is impossible by uniqueness of harmonic Cauchy data on a plane. If \(P_m\) is a nondegenerate quadratic, even one smooth sheet through the point would force a plane into the zero cone of a rank-three quadratic, which is impossible.

This fixed-field argument uses a common full-neighborhood solution. The original physical theorem at exposed contacts, including two distinct one-sided fluid fields, same-side coincidence, and impossibility of opposite exposed tangency, was already proved in native fact e069ec44db95bf21. Neither result identifies the fields in hidden fluid.

## 3. A positive-frequency cone which resists every first-order unfolding

Take a real diagonal nondegenerate trace-zero quadratic \(Q=\sum_{i=1}^3 a_i x_i^2\) and write \(T=x_1x_2x_3\), \(s=|x|^2\). Both \(Q\) and \(QT\) are harmonic. For a harmonic homogeneous polynomial of degree \(m\), multiplication by \(R_m(s)\) gives an entire Helmholtz wave, where
\[
 4sR_m''+(4m+6)R_m'+k^2 R_m=0,\qquad
 R_m(s)=1-\frac{k^2}{2(2m+3)}s+O(s^2).
\]
Define
\[
 f_0=QR_2(s),\qquad g_0=QT R_5(s),\qquad
 H_0=g_0/f_0=T(1+bs+O(s^2)),\qquad b=3k^2/91.
 \tag{5}
\]
They have the full cone as common wall locally and are independent.

There is no smooth one-parameter family \(f_\tau,g_\tau\) of real Helmholtz germs through (5), at the same fixed \(k>0\), for which the nearby regular zero sheets of \(f_\tau\) are common walls and \(a=\dot f(0,0)\ne0\). Indeed, at every regular point of the original cone, differentiation of the moving zero sheet of \(f_\tau\) and its zero \(g_\tau\) yields \(\dot g=H_0\dot f\) there. Take the projection odd in each of the three coordinates. The degree-three term of \(\dot g\) in that parity is \(aT\), since its restriction to \(Q=0\) determines its coefficient. Write its degree-five term as \(T\sum c_i x_i^2\), and the degree-two part of the even-in-each-coordinate projection of \(\dot f\) as \(\sum d_i x_i^2\). Helmholtz gives
\[
 6\sum c_i=-k^2a,\qquad 2\sum d_i=-k^2a .
\]
The degree-five relation on the cone gives \(\sum(c_i-d_i-ab)x_i^2=0\) there after division by \(T\) on a dense subset. The coefficients of a diagonal quadratic vanishing on that cone are proportional to \((a_1,a_2,a_3)\). This follows by restricting the variables \(x_i^2\) to the relatively open positive part of \(\sum a_i x_i^2=0\). Their sum is zero. The two displayed trace relations would therefore require \(b=k^2/9\), inconsistent with (5). At \(k=0\), the family \(Q-\tau,(Q-\tau)T\) is harmonic for all \(\tau\) and has the indicated transition.

## 4. A jet criterion for arbitrary smooth quotients

Suppose more generally that a real Helmholtz phase \(f_0\) has \(f_0(0)=0\), \(\nabla f_0(0)=0\), with nondegenerate quadratic Taylor term \(Q\) having three distinct eigenvalues. Suppose a second phase \(g_0\) and a smooth fixed-\(k\) family realize a common regular wall unfolding with nonzero critical-value speed \(a\). Translate by the smoothly moving critical point of \(f_\tau\) so that \(\nabla f_\tau(0)=0\) throughout. Since \(\partial_\tau f(0,0)=a\ne0\), its total zero set in parameter and space is a smooth graph. The assumed vanishing of \(g\) on the regular spatial walls extends over the spatial critical points by continuity. Smooth division in the parameter gives a joint smooth quotient \(g=fH\). Subtract a constant multiple of \(f\) to arrange \(H(0,0)=0\).

Let \(H_j,f_j\) denote homogeneous spatial Taylor terms at parameter zero, and take principal coordinates for \(Q\). Define
\[
 {\cal T}_Q P=\Delta(QP)=Q\Delta P+4\sum a_i x_i\partial_iP .
\]
The identity \(f\Delta H+2\nabla f\cdot\nabla H=0\) gives \(H_1=H_2=0\), since \({\cal T}_Q\) is injective in degrees one and two. In degree two the off-diagonal eigenvalues are \(4(a_i+a_j)=-4a_k\ne0\); for a diagonal polynomial \(\sum b_i x_i^2\) the equations are \(8b_i+2\sum b_j=0\). In degree three the kernel is spanned by \(T\). Indeed, the parity sector odd only in coordinate \(i\) has the form \(P=x_i\sum b_j x_j^2\). Setting \(C=2\sum b_j+4b_i\), its kernel equations are \(Ca_j+4(a_i+2a_j)b_j=0\). They give \(b_i=-C/12\). For the other two indices the denominators \(a_i+2a_j\) are opposite and nonzero, giving the sum of their coefficients \(-C/4\). Substitution in the definition of \(C\) yields \(C=-C\). Thus all coefficients vanish in these three sectors, while \({\cal T}_Q T=0\). Write \(H_3=cT\).

For a degree-three polynomial let \([T]\) denote its coefficient of \(T\). Set
\[
 P_2=-{\cal T}_Q^{-1}\Delta H_4 .
\]
An unfolding as above necessarily satisfies
\[
 [T]\big(\Delta H_5+f_3\Delta P_2+2\nabla f_3\cdot\nabla P_2\big)
     =2k^2 c.                                                       \tag{6}
\]
To check this, differentiate the quotient equation at zero. In degrees one and two the differentiated equation gives \(\dot H_1=0,\ \dot H_2=aP_2\), using \(\nabla\dot f(0)=0\) and \(\Delta H_3=0\). In degree three the coefficient of \(T\) in \({\cal T}_Q\dot H_3\) is zero by parity and \({\cal T}_QT=0\). The contribution of \(2\nabla\dot f_2\cdot\nabla(cT)\) is \(4c\sum d_i=-2k^2ac\), where \(d_i\) are the diagonal coefficients of \(\dot f_2\). The other possibly nonzero terms give \(a\) times the left side of (6). Division by \(a\) proves the formula. For (5), \(f_3=H_4=0,\ H_5=bTs\), and \(\Delta(Ts)=18T\), so its two sides differ. With distinct eigenvalues this discrepancy persists under small perturbations of admissible finite jets. Formula (6) does not apply to (2), where every scalar phase vanishes to third order at the critical point.

For genuinely prescribed-plane fields a putative smooth variation of original obstacles could use the criterion at a fluid Morse critical point whenever its hypotheses hold. An isolated equal-far-field pair supplies no parameter family automatically. The construction in Section 1 shows that two independent phases and complete compact walls alone permit the topology change, and that controlling the vanishing of both phase coefficients or imposing the actual incident and outgoing behavior is essential to any general exclusion by this argument. The original single-plane uniqueness problem remains open.
