# Proposition 179. Reciprocal forward amplitudes and the Dirichlet problem between two physical walls

## statement

Write \(f_D=F_D(d;d,k)\), \(\Phi_D=F_D/f_D\), and \(t_D=\Re(-1/f_D)\). Suppose \(\bar A\subset B\) and \(\Phi_A=\Phi_B=\Phi\) for the prescribed plane. Put \(W=B\setminus\bar A\), \(\delta=t_B-t_A\), and let \(h\) be harmonic on \(W\) with values \(0,1\) on \(\Gamma_A,\Gamma_B\). Write \(C=\int_W|\nabla h|^2\), \(a=\partial_d h\) and \(L=-\Delta-2ik\partial_d\) with Dirichlet boundary conditions on \(W\). If \(\delta\ne0\), then \(a\perp\ker L\) and
\[
 -1/\delta=C-4k^2\langle a,L_{\rm red}^{-1}a\rangle .
\]
If \(\delta=0\), the actual shell eigenfunction \(w=\bar p\,U_A/f_A\) satisfies \(-2ik\int_W\bar w a=-1\). In particular \(\lambda_1(W)>5k^2\) implies \(\delta<0\), with \(1\le(-\delta)C\le[1-4k^2/(\lambda_1(W)-k^2)]^{-1}\).

## proof

The FF4 optical identity gives \(f_D\ne0\) and \(-1/f_D=t_D+ic\), where \(c=k\|\Phi\|_2^2/(16\pi^2)>0\). A zero column would make the free plane vanish on the true wall by exterior uniqueness. Put \(S=s_A/f_A\) and \(g=\bar p S\). Rellich's theorem identifies \(S=s_B/f_B\) outside \(B\). On each whole wall \(g=t_D+ic\) and \(\partial_{\nu_D}g=\bar p q_D/f_D\), with \(q_D=\partial_{\nu_D}U_D\), the normal directed into the fluid. The forward layer identity gives integral \(-1\) for this derivative on either wall.

If \(\delta\ne0\), put \(H=(g-t_A-ic)/\delta\). The difference \(H-h\) has zero trace and \(L(H-h)=2ik a\). Multiplication by \(p\) identifies \(L\) unitarily with \(-\Delta_D-k^2\), giving the orthogonality and \(H-h=2ikL_{\rm red}^{-1}a+w_0\), \(w_0\in\ker L\). Green's formula with \(h\) gives the outer flux of \(H\) as \(C+\int h\Delta H=C+2ik\int a(H-h)\). Here \(\int h\partial_d h=0\), by the divergence theorem on both complete boundaries. The measured flux is \(-1/\delta\). At equality apply the same formula to \(\bar w\), which vanishes on both walls and has outer flux \(-1\). The upper bound on the reduced inverse when \(\lambda_1(W)>k^2\), together with \(\|a\|^2\le C\), proves the estimate. The equal-gain flux also follows from the earlier shell volume identity. Native record 72-PC1 gives both cases.

# Proposition 180. A frequency tangency condition at an actual strict match

## statement

Keep both solids fixed. At a strict nested full-column match suppose, in addition, that \(\partial_k\Phi_A=\partial_k\Phi_B\) in all directions. Write \(r=\Phi(-d)\), \(V=U_A/f_A\) in \(W\) and \(\beta=\partial_k(1/f_A-1/f_B)\). Then
\[
 |r|<1,\qquad \beta=-2k\int_W |V|^2,\qquad
 \int_W V^2=r\int_W|V|^2.
\]

## proof

The derivative of \(s_A/f_A-s_B/f_B\) is homogeneous and outgoing in the exterior of \(B\) at a match. The extra \(r_{\rm rad}\)-factor from differentiating the outgoing phase cancels because the two fields there coincide before differentiation. Its far field is zero under the derivative hypothesis. Rellich's theorem and the two Dirichlet boundary conditions give the boundary values \(0,\beta p\) of \(V'=\partial_k(U_A/f_A)\) on the inner and outer walls. The optical identity makes \(\beta\) real. Put \(P=(\Re p,\Im p)\), with the same convention for indices of \(V\). On \(\Gamma_B\) the integrals of \(\bar p\,q_B/f_B\) and \(p\,q_B/f_B\) are \(-1,-r\). Therefore the matrix of \(\int_{\Gamma_B}P_i\partial_\nu V_j\) is
\[
 M=-\tfrac12\begin{pmatrix}1+\Re r&\Im r\\\Im r&1-\Re r\end{pmatrix}.
\]
This is the same forward and backward Wronskian used in reference 183. Green's identity for \((\Delta+k^2)V'=-2kV\) gives \(2k\int_W V_iV_j=\beta M_{ij}\). The left Gram matrix is positive definite. A real dependence would continue throughout the connected exterior of \(A\), where the incoming traveling plane prevents a constant phase. Taking trace and traceless parts proves the formulas. The frequency derivative is an extra hypothesis about the same two shapes. Native record 72-PC2.

# Proposition 181. A pressure moment with opposite signs across a thin gap

## statement

Under Proposition 179 let \(|z|\le R\) on \(\bar B\), where \(z=d\cdot(x-o)\), and define
\[
 J_D=\int_{\Gamma_D}z\,\Im(\bar p q_D/f_D),\qquad
 E=\frac{4k^2 R|W|}{\sqrt\lambda(1-4k^2/\lambda)},\qquad \lambda=\lambda_1(W)>5k^2.
\]
If \(|A|>2E\), then \(J_A<0<J_B\). In any decreasing infinite chain of strictly nested realizers of the same normalized column, \(v_j=|D_j|\) tends to zero and eventually \(v_{j+2}\le C(k,R)v_j^{4/3}\).

## proof

Write \(g=t_A+ic+\delta h+u+iv\) with \(u,v\) real and of zero trace. Their Poisson equations are \(\Delta u=2k\partial_d v\) and \(\Delta v=-2k\partial_d(\delta h+u)\). Integration against the unknowns, followed by Dirichlet Poincaré, gives
\[
 \|\nabla v\|\le 2k(|\delta|\sqrt{|W|}+\|u\|),\qquad
 \|\nabla u\|\le 2k\|v\|,\qquad
 \|\nabla u\|\le\frac{4k^2|\delta|\sqrt{|W|}}{\sqrt\lambda(1-4k^2/\lambda)}.
\]
For \(j=A,B\) let \(f_j^z\) be harmonic with boundary value \(z\) on the named wall and zero on the other. Green's formula gives \(J_A=2k\int f_A^z\partial_d(\delta h+u)\) and \(J_B=-2k\int f_B^z\partial_d(\delta h+u)\). The terms \(\int f_j^z\partial_d u\) have magnitude at most \(|\delta|E\).

Put \(l_A=1-h,l_B=h,T_j=f_j^z/l_j\). Smooth division and the Hopf lemma extend \(T_j\) to the boundary where \(l_j=0\). The equation \(\operatorname{div}(l_j^2\nabla T_j)=0\) tested against \(z-T_j\) gives \(\int l_j^2\partial_dT_j=\int l_j^2|\nabla T_j|^2\le\int l_j^2\). Integrate \(\partial_d(l_j^2)T_j/2\) by parts, using \(\int_{\Gamma_D}z\,d\cdot\nu_D=|D|\). The two resulting identities are
\[
 2\int f_A^z\partial_d h=|A|+\int l_A^2|\nabla T_A|^2,\qquad
 2\int f_B^z\partial_d h=|B|-\int l_B^2|\nabla T_B|^2 .
\]
Both expressions are at least \(|A|\). Proposition 179 gives \(\delta<0\), hence the two signs. Successive disjoint gaps have volumes tending to zero. Sobolev's inequality on \(\mathbb R^3\) for zero extensions gives \(\lambda_1(W)\ge c_S|W|^{-2/3}\). In every two consecutive sufficiently late gaps at least one fails the strict volume test, since the shared wall has a single value of \(J_D\). First this forces the limiting volume to vanish. Then \(E_j\le C(k,R)|W_j|^{4/3}\) gives the asserted recurrence. Native record 72-PC3.

# Proposition 182. The positive source of an accumulating normalized column

## statement

Suppose \(D_{j+1}\Subset D_j\) realize the same normalized column at the prescribed \(k,d\). The compact connected set \(K=\bigcap\bar D_j\) has volume zero. There is a probability measure \(\rho\ge0\) of support \(K\) with
\[
 \Phi(\theta)=\int e^{-ik(\theta-d)\cdot y}\,d\rho(y),\qquad
 S(x)=\int G_k(x-y)p(y)\,d\rho(y)\quad(x\notin K),
 \quad G_k(z)=e^{ik|z|}/(4\pi|z|).
\]
For positive Newtonian capacity of \(K\), \(t_j\uparrow t_*\in\mathbb R\) eventually and \(g=\bar p S\) tends uniformly to \(t_*+ic\) at \(K\). Its charge has continuous Newton potential \(N\rho\). For zero capacity, \(t_j\to+\infty\) and \(N\rho=+\infty\) everywhere on \(K\).

## proof

Use Propositions 179 and 181 on the disjoint gaps \(W_j=D_j\setminus\bar D_{j+1}\). Their reciprocal capacitances obey \(\sum C_j^{-1}\le 1/\operatorname{cap}_N(K)\) when the denominator is positive. On a finite stack glue the capacitary potentials with drops proportional to \(C_j^{-1}\) to get a trial of energy \(1/\sum C_j^{-1}\) equal to one on the innermost body. As \(\lambda_1(W_j)\to\infty\), the drops \(\delta_j=t_j-t_{j+1}<0\) obey \((-\delta_j) C_j\to1\). This proves the finite limit at positive capacity.

The true normalized measures are \(d\nu_j=-\bar p\,q_j\,dS/f_j\), of total mass one. On a positive-capacity tail use \(u,v\) from Proposition 181. A real zero-Dirichlet function \(l\) satisfies \(\int_{\partial W}|\partial_n l|\le\int_W|\Delta l|\) by harmonic extension of boundary signs. The bounds on the errors in both wall measures relative to \(-\delta_j\partial_{\nu_D}h\,dS\) are at most the sum of
\[
 2k\sqrt{|W_j|}\,\|\nabla v\|,\qquad
 2k\sqrt{|W_j|}\,(|\delta_j|\sqrt{C_j}+\|\nabla u\|).
\]
Both tend to zero. The comparison measure on either wall is positive of mass \((-\delta_j)C_j\). Thus a subsequence has a positive probability limit on \(K\). With zero capacity, references 505, 515 and 1134 and native records 61-CE1/2 give the needed positive limit directly from the ordinary Newton equilibrium measures. In detail, if \(a_j=\operatorname{cap}_N(\bar D_j)\downarrow0\) and \(\lambda_j\) is their equilibrium charge of mass \(a_j\), the Newton energy norm of \(q_j\,dS-p\lambda_j\) is \(O(ka_j^{3/2})\) and \(f_j=-a_j+O(ka_j^2)\). Hence \(\nu_j\) has the same distributional limits as \(\lambda_j/a_j\). The true far integrals and the true layers away from \(K\) now give both displayed formulas.

If an open ball about a core point misses the support, \(\Im(\bar pS)-c\) extends as a real analytic function there. It is nontrivial by continuation through the connected complement of \(K\) and decay at infinity. Every core point is approached by infinitely many distinct enclosing walls since the core has empty interior. This contradicts local finiteness of analytic strata in a smaller ball. A smooth closed wall in this zero set occupies a connected top-dimensional regular stratum as soon as it meets that stratum, by relative openness and closedness. Lower-dimensional strata alone cannot contain an open wall patch. See the argument in reference 1372.

For a late gap the ordinary harmonic lift of the boundary values of \(pH\) in Proposition 179 has modulus at most one. The positive Dirichlet Green kernel for the Laplacian is bounded by \(1/(4\pi|x-y|)\), giving \(\|pH\|_\infty\le1+Ck^2|W_j|^{2/3}\|pH\|_\infty\). Hence \(g\to t_*+ic\) uniformly from the fluid in the positive-capacity case. The difference \(\Re g-N\rho\) has a continuous integral extension since its kernel is \(O(k^2|z|)\) at zero. At \(b\in K\), almost every sphere about \(b\) meets \(K\) in zero surface measure. The fluid limit therefore determines the limit of the spherical averages of \(N\rho\). Newton's shell formula identifies this limit with \(N\rho(b)\) by monotone convergence. This proves continuity. At zero capacity \(\Re g=t_j\) on \(\Gamma_j\) and \(|\Re g-N\rho|\le Ck\). The minimum principle carries \(N\rho\ge t_j-Ck\) from \(\Gamma_j\) to \(K\). Native records 72-PC4 and 72-PC6.

# Proposition 183. A second observation of forward size makes the projective fiber finite

## statement

Suppose a physical normalized column satisfies \(|\Phi(\theta_0)|\ge1\) at some \(\theta_0\ne d\). Only finitely many admissible bodies give scalar multiples of this column at the same \(k,d\).

## proof

Reference 183 gives strict comparability of bodies with different scalar gains. Indeed, at a shared point on the boundary of their unbounded joint fluid the different traces \(-p/f_j\) would coincide. In the absence of such a point each exposed wall is exposed throughout, by connectedness and smooth collars. A single exposed wall encloses the other material strictly. Two exposed separate bodies would allow gluing their same normalized outgoing solution to an entire outgoing field, contradicting its nonzero column. Fix one realizer. Every larger body of different gain has its wall in \(\{|S|\ge c\}\) outside that reference, a bounded region. C023 gives finite fibers at individual gains. An infinite family would thus contain a strictly monotone chain at distinct gains in bounded housing, by ordering their volumes. An increasing chain contradicts local analytic finiteness as in Proposition 182 applied on the compact region of the first fluid containing all sufficiently late walls.

For a decreasing chain Proposition 182 gives \(\rho\). Strict excess contradicts its probability normalization. At equality the function \(e^{-ik(\theta_0-d)\cdot y}\) is constant on its connected support \(K\), which therefore lies in a plane of unit normal \(n\parallel\theta_0-d\). Here \(\kappa=k\,d\cdot n\ne0\). If the limiting gain vanishes, the oblique strict-maximum result for polar screens already follows from references 505 and 1134. For a finite limiting \(t_*\), fix \(b\in K\). With \(r=|b-y|\), \(R_s=\sqrt{r^2+s^2}\), define
\[
 H_b(s)=\int e^{ikR_s-ikd\cdot(b-y)}(4\pi R_s)^{-1}\,d\rho(y).
\]
Then \(g(b\pm sn)=e^{\mp i\kappa s}H_b(s)\), and \(H_b(0)=t_*+ic\) by finite \(N\rho(b)\). Moreover \(\Im H_b(s)=c+o(s)\). The term containing \(\sin(kR_s)/R_s\) is smooth in \(s^2\). For the other term use \(|\sin(kd\cdot(b-y))|\le kr\) and \(1/r-1/R_s\le\min(1/r,s^2/(2r^3))\). Its normalized difference quotient is dominated by a constant times \(1/r\) and tends pointwise to zero. Each normal ray has a sequence of enclosing-wall intersections tending to \(b\) where \(\Im g=c\). Its linear term forces \(t_*=0\).

On the plane let \(\sigma=p\rho\). The real part of its outgoing single-layer energy is strictly positive. At \(k+i\epsilon\) the tangential Fourier multiplier is \(1/(2\sqrt{|\xi|^2-(k+i\epsilon)^2})\) with root of positive real part, by the one-dimensional normal Green equation. Its real part is positive everywhere. One may smooth the planar measure to pair the multiplier with \(|\widehat\sigma|^2\), then pass to the measure using finite Newton energy. Equivalently the Fourier Newton energy is the integral of \(|\widehat\sigma(\xi)|^2/(2|\xi|)\) with plane Plancherel normalization, by positive normal regularization. In the limit \(\epsilon\downarrow0\) the spatial form converges by its Newton majorant. Fatou on a fixed annulus outside \(|\xi|=k\) gives a strictly positive lower bound because the Fourier transform of a nonzero compact planar measure cannot vanish on an open annulus. The spatial form is \(\int g\,d\rho=t_*+ic\), a contradiction. Native record 72-PC5. This argument allows irregular cores at positive capacity.

# Proposition 184. Second energy of a nonpolar accumulation core

## statement

In the positive-capacity case of Proposition 182 the function \(I=\Im g\) extends to \(C^1\), with \(I=c,\ \nabla I=0\) on \(K\). The measure \(\rho\) must satisfy \(\iint|x-y|^{-2}\,d\rho(x)d\rho(y)=+\infty\).

## proof

Continuity of the Newton potential and uniform convergence of its continuous increasing truncations on a compact neighborhood imply \(\sup_x\int_{|x-y|<s}|x-y|^{-1}d\rho(y)\to0\) there. Indeed the truncation at radius \(2s\) captures at least half of the singularity on the smaller ball. Put \(j(z)=\sin(k(|z|-d\cdot z))/(4\pi|z|)\). Near zero it is bounded, with first and second derivatives bounded by \(C/|z|\) and \(C/|z|^2\). Smooth cutoffs and the uniform integral bound give \(j*\rho=I\in C^1\). From each \(b\in K\) almost every ray contains fluid arbitrarily close to \(b\), since \(|K|=0\). The first exits of that ray from \(D_j\) tend to \(b\). Thus \(I=c\) at a sequence of distances tending to zero in almost all directions, forcing \(\nabla I(b)=0\).

Where \(J_2(b)=\int|b-y|^{-2}d\rho(y)<\infty\), there is a second-order Peano expansion with Hessian \(\int D^2j(b-y)d\rho\). Divide the Taylor remainder by \(|h|^2\). On \(|b-y|>2|h|\) Taylor's inequality supplies a majorant \(C/|b-y|^2\), and on the other part boundedness of \(j\) and the derivative bounds at \(b-y\) give the same majorant. Dominated convergence proves the expansion. The exit sequences force this quadratic form to vanish. For \(K_0(z)=e^{ik(|z|-d\cdot z)}/(4\pi|z|)\), the pointwise identity \(\Delta j=-2k\partial_d\Re K_0\) away from zero now implies \(\int\partial_d\Re K_0(b-y)d\rho(y)=0\).

If the asserted second energy were finite, integration in \(b\) would be absolutely convergent. The derivative of the even summand \(\cos(k|z|)\cos(kd\cdot z)/(4\pi|z|)\) cancels under interchange of the variables. For the other summand use \(\sin(k|z|)/(4\pi|z|)=k\int_{S^2}e^{ik\theta\cdot z}\,d\theta/(16\pi^2)\). Changing \(\theta\) to \(-\theta\) in one of the two terms yields
\[
 0=\frac{k^2}{16\pi^2}\int_{S^2}(1-d\cdot\theta)|\Phi(\theta)|^2\,d\theta>0 .
\]
Continuity and \(\Phi(d)=1\) give the strict inequality. No singular-integral interchange at infinite second energy is needed. Native record 72-PC6. An isolated equal-gain pair would supply only one resonant gap, and need not supply the chain used in Propositions 181–184.

