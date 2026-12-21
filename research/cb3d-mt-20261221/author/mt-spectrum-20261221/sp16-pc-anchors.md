# A physical quantitative bound on the order of a real phase at the seam

## 1. Scope, data and propagation constants

Use **ring-pencil**, frequency one, coefficient-one incident \(p=e^{iz_{\rm phys}}\), and the actual total field \(U=U_A\). Here \(M\) is the mirror \(x\mapsto-x\), \(P=b e_z\) is the designated seam point. The estimates in this chapter need only a smooth wall with an interior fluid normal and a legal connected own exterior. In the next chapter the periodic obstruction will use the whole seam.

An enclosing radius \(R_b\ge2\), area bound \(S\), lower bound \(\ell>0\) on the width of the embedded two-sided normal collar and local boundary charts with controlled size and derivatives are used. Work first with derivatives through order four, increasing to a specified finite order **after** the integer in §4 has been determined. The lower bound on collar width is used to obtain own-exterior paths. For a fixed body one can supply the paths directly instead. No common-exterior path is needed until **sp16-pc-gap**. Every constant can use upper bounds, with no lower bound on any observed field, pressure, scattering coefficient, or illumination response. We give details for obtaining the needed finite **upper** field bounds from geometry alone. Those steps can be omitted if such upper bounds are already available.

We record two elementary quantitative tools.

**Moving a lower bound along a path.** Suppose \(h>0\) and a chain of balls of radius \(4h\) with successive centers at most \(h/2\) apart lies in the domain of a complex or real Helmholtz solution \(v\), bounded there by \(M_0\). With at most \(J\) steps, a point of modulus at least \(a_0>0\) in the last closed ball of radius \(h\) gives in the first closed ball of radius \(h\) a supremum at least
\[
   \mathfrak p(a_0,M_0,h,J)
       =M_0\left(\frac{a_0}{C_h^2 M_0}\right)^{2^J},
                   \qquad C_h=16e^{5h/2}.                      \tag{PA1}
\]
Indeed for initial bound \(d\le M_0\), the spherical root mean square of the four-dimensional harmonic lift \(e^w v\) at radius \(2h\) is at most \(e^{5h/2}\sqrt{M_0 d}\). Use log convexity in log radius at \(h,2h,4h\) by the expansion into orthogonal homogeneous harmonics. The ball root mean square at \(2h\) is no larger. Mean value at a point within \(3h/2\) uses a ball of radius \(h/2\) and costs the square root volume ratio 16. Iteration gives the upper bound \(C_h^2 M_0(d/M_0)^{2^{-J}}\), proving (PA1).

For two points in the own exterior inside radius \(R\ge R_b+1\), each of clearance at least \(8h\), take \(8h<\min(\ell,1)\). A path exists by connectedness. Push outward along boundary normals to distance \(8h\) wherever closer, a continuous operation in the prescribed collar, then clamp the portions beyond radius \(R\) radially to that sphere. This path has clearance at least \(8h\). Cover the enclosing cube with the grid of closed cubes of side \(h/8\). Cubes meeting the path have a connected adjacency graph when touching closures count. Use one path point in each cube of a simple chain and include the actual endpoints. The steps are at most \(2\sqrt3 h/8<h/2\). A permissible number of steps is
\[
                      J_{\rm own}(R,h)=(4+\lceil16R/h\rceil)^3+2 .
                                                                    \tag{PA2}
\]
These chains are for the own field, without crossing its wall.

**From a shell value to finite outgoing data.** Let \(v\) now be outgoing outside an enclosing sphere, with expansion \(e^{ir}F_v/(4\pi r)\). Suppose \(|v|\ge a>0\) at some point of radius \(r'\in[R-h,R+h]\), this shell being outside the enclosure, and
\(\|\nabla_{S^2}v(r\cdot)\|_\infty\le D_s\) there. Use
\[
 \begin{split}
  q&=\min(1,a/[2(1+D_s)]),\qquad
  s_0=(a/2)\sqrt{2\pi(1-\cos q)},\\
  &L_s\ge1,\qquad
      \frac{\sqrt{4\pi}D_s}{\sqrt{(L_s+1)(L_s+2)}}\le s_0/2,\\
  B_s&=\frac1{R-h}\sum_{d=0}^{L_s}
          \frac{(L_s+d)!}{d!(L_s-d)!(2(R-h))^d},\qquad
  \mathfrak f(a,D_s,R,h)=\frac{2\pi s_0}{B_s}.
 \end{split}                                                       \tag{PA3}
\]
Take \(L_s\) the least admissible integer, or any larger one. Then
\[
                   \|\Pi_{\le L_s} F_v\|_{L^2(S^2)}
                                      \ge\mathfrak f(a,D_s,R,h).
                                                                    \tag{PA4}
\]
Indeed on the sphere of radius \(r'\) the opening of angular radius \(q\) about the point has modulus at least \(a/2\), giving the \(L^2(S^2)\) lower bound \(s_0\). The angular Dirichlet integral bounds the omitted \(L^2\) tail by the displayed term involving \(D_s\), since the angular eigenvalues are \(l(l+1)\). Each orthonormal harmonic coefficient is \(c_{lm} h_l^{(1)}(r)\) by the radial equation and the outgoing condition, with far coefficient \(4\pi(-i)^{l+1} c_{lm}\). The finite radial formula
\[
 h_l^{(1)}(r)=\frac{(-i)^{l+1} e^{ir}}r
      \sum_{d=0}^l\frac{i^d (l+d)!}{d!(l-d)!(2r)^d}
\]
follows by substitution into the radial equation and its leading outgoing normalization. Its absolute value for the retained indices is at most \(B_s\), proving (PA4). This is a lower bound obtained from the actual outgoing solution with the entire omitted angular tail controlled.

## 2. Uniform finite upper bounds from the true boundary problem

Let \(T=\max(1,\sup_{G_A\cap B_{R_b+4}}|U|)\), \(u_0=U/T\). On the wall the exterior normal derivative of \(u_0\) has modulus bounded by a geometric constant \(C_1\ge1\). Use \(C_1\) also for the gradient on a fixed smaller collar. Here is one way to take the local constants. Flatten the boundary by vertical subtraction of the graph in orthonormal charts reduced to rectangular boxes of height and side lengths at most one. In the resulting half box the equation is \(\operatorname{div}(A\nabla u_0)+u_0=0\), with zero flat trace, uniformly elliptic matrix and entries polynomial in first graph derivatives. A cutoff energy test with \(\chi^2\bar u_0\) bounds the \(L^2\) gradient on a smaller box in terms of the \(L^2\) norm and cutoff gradient. For tangential derivatives \(u_\beta\) the trace is zero and the additional source is the divergence of
\[
     -\sum_{0<\gamma\le\beta}{\beta\choose\gamma}
                       \partial^\gamma A\,\nabla u_{\beta-\gamma}.
\]
The same test and Cauchy–Schwarz bound gradients inductively, with a fixed fraction of the margin at each of the finitely many steps. Solve the equation for the second normal derivative by division by \(A_{33}\), differentiating and inducting on the number of normal derivatives for the other terms at the same total order, and on total order for lower terms. This gives all \(L^2\) derivatives through \(k+3\) with graph bounds through \(k+3\), using tangential gradients through order \(k+2\). To obtain pointwise derivatives through \(k\) use the one-dimensional estimate \(\sup |f|\le |I|^{-1}\int_I |f|+\int_I|f'|\) in each of the three coordinates successively. The argument supplies constants by finite scalar estimates, including \(k=1\) using just four chart derivatives. The true solution is smooth, so no boundary regularity hypothesis on a limit is used.

Set \(L_q=S C_1/(4\pi)\). The outgoing scattered part \(v_0=u_0-p/T\) has a single-layer representation with density up to sign the wall normal derivative of \(u_0\). This is Green's identity for the scattered solution with the entire incident contribution canceled by Green's identity in the material. For \(|X|\ge R_b+1\) it gives
\[
    |v_0(X)|\le \frac{L_q}{|X|-R_b},\qquad
    |\nabla v_0(X)|\le L_q\big((|X|-R_b)^{-1}+(|X|-R_b)^{-2}\big).
                                                                    \tag{PA5}
\]
Thus \(|u_0|\le M_0=1+L_q\) everywhere. Put \(R=R_b+2\). The imaginary flux of \(u_0\) on that sphere is zero by its Dirichlet wall, and that of \(p/T\) is zero since the plane is entire. The imaginary flux of \(v_0\) is \(\|F_{v_0}\|_2^2/(16\pi^2)\), by the outgoing expansion and flux conservation. Bounding the two cross terms by (PA5) gives
\[
        \|F_{v_0}\|_2^2\le C_\Phi/T,\qquad
             C_\Phi=16\pi^2\,4\pi R^2(1+3L_q).                 \tag{PA6}
\]

If \(T>1\), a point of modulus one for \(u_0\) exists in the closure of the defining region. Its clearance is bounded below by the minimum of the smaller gradient collar width and \(1/C_1\), by integration along the nearest normal. Choose \(h>0\) with \(8h\) smaller than this minimum and \(\min(\ell,1)\). From \(R e_z\) use (PA1)–(PA2) to that point with \(J=J_{\rm own}(R_b+4,h)\). In the ball about \(R e_z\) we obtain a supremum at least \(a_0=\mathfrak p(1,M_0,h,J)\). For \(T\ge 2/a_0\) the outgoing part has modulus at least \(a_0/2\) somewhere in the closed ball. Using (PA5), (PA4), (PA6) yields in every case the bound
\[
       T\le T_0=\max\left(1,\frac2{a_0},
              \frac{C_\Phi}
               {\mathfrak f(a_0/2,\,2(R+h)L_q,\,R,h)^2}\right).
                                                                    \tag{PA7}
\]
Consequently \(|U|\le M=T_0(1+L_q)\), and each finite local field norm required below is bounded by \(T_0\) times the corresponding finite boundary estimate. Nothing in this upper estimate uses a preassigned lower value of the scattered field.

## 3. An anchor for every real quadrature and the boundary frequency

Use normal coordinates \(\Phi(y,r)=\Sigma(y)+r\nu(y)\) at \(P\), with \(\nu\) pointing into the fluid and an orthonormal tangent derivative at zero. In this section \(r\) in \(\Phi\) is signed distance. Use the auxiliary fourth coordinate \(v\) unchanged. For every unit complex constant \(\zeta\) form
\[
       H(y,r,v)=e^v\Re(\zeta U(\Phi(y,r)))\qquad (r\ge0)
\]
and extend oddly in \(r\). The equation in a four-ball of fixed radius \(R_f\le1\) is \(\operatorname{div}(A\nabla H)=0\) with \(A=|\det D\Phi|\,{\rm diag}((D\Phi^tD\Phi)^{-1},1)\) for \(r\ge0\) and even reflection for \(r<0\). Normal coordinates have exactly zero mixed normal coefficients, and the conormal fluxes of the odd extension match across \(r=0\). Hence this is a weak solution, piecewise smooth up to the plane. Take a Lipschitz constant \(L_A\) for \(A\) in operator norm, with \(A(0)=I\). Shrink the fixed radius so that \(L_A R_f\le1/4\), the spatial coordinate map and its local inverse have Lipschitz constants at most two and its image contains the spatial ball of radius \(R_f/2\) about \(P\). These choices follow by the indicated derivatives of the charts and the collar bound. Let \(M_f\ge1\) bound \(|H|,|\nabla H|\) on the two closed half balls for every phase. These data need only the low bounds of §§1–2.

Take \(0<t_*<R_f/32\) sufficiently small and \(Y_0=P+t_*e_z\) on the positive opening. The graph gives clearance at least \(t_*/4\) there after a fixed shrinking of the upper cutoff. Choose \(8h_1<\min(t_*/4,\ell,1)\). On the sphere of radius \(R_\infty=R_b+4+4T_0 L_q\) take the two points with \(x=0,\ y>0\) and \(z_{\rm phys}=0,\pi/2\), respectively. The incident values are 1 and \(i\), and by (PA5) the physical scattered values have modulus at most \(1/4\). For **each** \(\zeta\) at least one real quadrature has modulus at least \(1/\sqrt2-1/4>1/3\) at its corresponding point. Apply (PA1)–(PA2) from \(Y_0\) to this point to get a supremum for \(|\Re(\zeta U)|\) at least
\[
      a_1=\mathfrak p(1/3,M,h_1,J_{\rm own}(R_\infty,h_1))
\]
in the first closed ball. At auxiliary coordinate \(v=0\) it contains a point pulling back to norm below \(R_f/4\). Set
\[
    r_1=\min(R_f/4,a_1/(2 M_f)),\qquad
    B_1=|B^4_1| r_1^4 (a_1/2)^2 .
\]
The Lipschitz bound across the reflected plane gives \(\int_{B^4_{R_f}}H^2\ge B_1\). This is the only lower anchor used here. It follows directly from the fixed physical incident coefficient and the normalized direct solve.

For completeness we give a boundary frequency estimate with constants. Write \(\xi=(y,r,v)\) in the four-ball, \(e=\xi/|\xi|\), \(\mu=e^t A e\), \(Z=A\xi/\mu\), and use \(s\) for the four-ball radius. Define
\[
   D(s)=\int_{B_s}\nabla H\cdot A\nabla H,\qquad
   S(s)=\int_{\partial B_s}\mu H^2,\qquad
   N(s)=sD(s)/S(s).
\]
We have \(S(s)>0\) for all \(s>0\) in the chart. Otherwise the zero Dirichlet problem would give \(H=0\) inside, contradicting the nonzero incident quadrature by unique continuation in the connected exterior. The latter also follows by harmonic lifting along balls. Integration by parts gives \(D(s)=\int_{\partial B_s}H e\cdot A\nabla H\).

For almost every \(s\) the following estimates hold:
\[
 \begin{split}
     |S'-3S/s-2D|&\le64L_A S,\\
     \left|sD'-2D-2s\int_{\partial B_s}
                           (e\cdot A\nabla H)^2/\mu\right|
                             &\le160 L_A sD .                    \tag{PA8}
 \end{split}
\]
For the first, differentiate the surface measure and use \(Ae=\mu e+T_e\), \(T_e\) tangential. Integration by parts on the sphere contributes \(\operatorname{div}_{\partial B_s}T_e\) times \(H^2\) in addition to \(\partial_s\mu\). The inequalities \(3/4\le\mu\le5/4\), \(|\nabla\mu|\le3L_A\), \(\|DT_e\|\le6L_A\) follow from \(A-I=O(L_A s)\) and \(\|De\|\le1/s\), giving the claimed bound. For the second, put \(Q=\nabla H\cdot A\nabla H\) and integrate
\[
       \operatorname{div}\big(Q Z-2(Z\cdot\nabla H)A\nabla H\big).
\]
The bulk expression is \((\operatorname{div}Z)Q+\nabla H\cdot((Z\cdot\nabla)A)\nabla H-2 A\nabla H\cdot (DZ)^t\nabla H\) with the convention \((DZ)_{ij}=\partial_j Z_i\). Since \(\|DZ-I\|\le16 L_A s\) and \(|Z|\le(5/3)s\), its difference from \(2Q\) is at most \(160 L_A s Q\) on \(B_s\). On the sphere \(Z\cdot e=s\) and \(Z\cdot\nabla H=s(e\cdot A\nabla H)/\mu\), giving (PA8). All integrations can be done on the two half balls. The plane fluxes cancel by the continuous \(A,\nabla H\), and a puncture at zero has vanishing limit.

Cauchy–Schwarz on the boundary gives \(D^2\le S\int_{\partial B_s}(e\cdot A\nabla H)^2/\mu\). Differentiate \(N\) using (PA8) to obtain \(N'\ge-256 L_A N\). The first equation of (PA8) also yields
\[
 S(s)\le e^{64L_A R_f}(s/R_f)^3 S(R_f).
\]
Integrating this upper bound and using \(\mu\ge3/4\) gives \(S(R_f)\ge h_0=e^{-64 L_A R_f} B_1/R_f\). Hence all the frequencies are at most
\[
            N_* =e^{256 L_A R_f}
                  \frac{2 R_f M_f^2 |B^4_{R_f}|}{h_0}.
\]
In the opposite direction integrate \(S'/S\le (3+2N_*)/s+64L_A\). It follows that
\[
    \sup_{B_s}|H|\ge
       a_* (s/R_f)^{N_*},\qquad
    a_*=\left(\frac{e^{-64L_A R_f} h_0}
                      {(5/4)|S^3| R_f^3}\right)^{1/2},
                            \qquad 0<s\le R_f .                  \tag{PA9}
\]
All bounds so far are uniform over the real phase circle.

## 4. A finite transverse order and a nonzero coefficient threshold

Use the transverse change \(u+ia=Z(w,\theta)\) of (PC1), writing \(w=s_1+i s_2\), and \(P_l(\zeta)\) for the degree-\(l\) transverse Taylor polynomial of the pulled back \(\sqrt\rho\Re(\zeta U)\). These polynomials are homogeneous in \(s_1,s_2\) with smooth periodic coefficients. Choose
\[
                         K=\max(2,\lceil N_*\rceil).               \tag{PA10}
\]
Then there is an explicitly positive \(d_*\), determined using finite upper bounds through degree \(K+1\) of the graph and field near the seam and the preceding data, such that
\[
    \max_{0\le l\le K}\|P_l(\zeta)\|_{\infty,\rm coeff}\ge d_*
                        \qquad (|\zeta|=1).                       \tag{PA11}
\]
The norm takes the maximum over the monomial coefficients and real angles. To give the constants, take a sufficiently small fixed \(\bar s\le R_f\) for the local chart. There exist \(C_0,C_2\ge1\) from the stated finite data such that
\[
       \sup_{B_s}|H|\le C_0
             \max_{l\le K}\|P_l(\zeta)\|_{\infty,\rm coeff}
                             + C_2 s^{K+1},\qquad 0<s\le\bar s .
\]
Indeed use the upper half ball by oddness. At each fixed longitude the transverse coordinates are \(O(s)\) there, with \(\rho\) bounded away from zero. To justify Taylor on the curved physical side write the wall in the new transverse variables as \(s_2=g(s_1,\theta)\). Apply ordinary Taylor along rays in \((s_1,s_2-g)\) on the closed upper half-plane in these coordinates. Its coefficients through degree \(K\) are obtained by finite polynomial substitution of \(s_2=g+(s_2-g)\) into the \(P_l\). The remainder is bounded by the chain rule and the suprema through order \(K+1\) on the closed physical side. The factors \(e^v/\sqrt\rho\) are bounded. This proves the displayed inequality with constants obtained by summing the absolute polynomial coefficients and bounding the ordinary remainder. Choose
\[
 s'=\min\left(\bar s,
      \left(\frac{a_*}{2C_2 R_f^{N_*}}\right)^{1/(K+1-N_*)}\right),
             \qquad d_*=\frac{a_*}{2C_0}(s'/R_f)^{N_*}.
\]
Equation (PA9) proves (PA11). Only a finite number of derivatives are charged after \(K\) is fixed. The cutoff \(K\) itself uses only the low-order data, so there is no requirement to bound derivatives of a yet unknown order to determine that order. These constants can be extremely inefficient.
