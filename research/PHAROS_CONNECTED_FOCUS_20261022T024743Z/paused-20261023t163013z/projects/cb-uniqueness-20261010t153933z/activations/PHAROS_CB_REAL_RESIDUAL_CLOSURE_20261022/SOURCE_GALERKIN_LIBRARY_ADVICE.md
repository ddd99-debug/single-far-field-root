**ADVICE_ONLY — sub71, same native home — 2026-10-23 UTC — execution_backend: PHAROS.**

**There is a concrete finite real library with an explicit source-weighted defect estimate and a profile envelope independent of the source cutoff at fixed iteration depth. Its affordability at the unchanged first-H output is not established.** The new construction uses projected Riesz-adjoint probes and finitely many forward applications. It requires no response Gram inverse, Tikhonov inverse, smallest singular value, or arbitrary complex control density. The quantitative gain is the estimate (16), together with the coherent-source price (11). The remaining comparison is whether the actual source moments in (13), at an affordable depth, make (16) small enough for unchanged P31.

All new deductions below are advice. The preceding source-tail argument is reused at its stated scope; neither that advice nor closurebudget R2 becomes a native predecessor. The captured native mechanism and A36 range theorem are used only at the exact scopes recorded in the [direct ledger](SOURCE_GALERKIN_LIBRARY_READ_LEDGER.md). This is not a new general Runge proof or an actuator-wide power estimate.

**The frozen target and its linked coordinates.** Retain the same actual positive-h pair \((D_*,B_a)\), write \(D=D_*\), \(B=B_a\), \(\Sigma=\partial B\), \(q=q_B\), \(z=-U_D|_\Sigma\), \(e=e_a>0\), \(\mathscr O=\operatorname{Obs}E_B\), and \(R=\mathscr Oz\). The real Hilbert space is exactly
\[
X=H^2(\{50/k<|x|<52/k\};\mathbb C)\oplus H^2(\mathbb S^2;\mathbb C),
\]
with the original squared-sum norm and the complete complex FF4 second component. All own exteriors, walls, inverse maps, roots and the unit incident plane remain.

For a controller parameter \(\lambda>0\), put
\[
u=z/e,\qquad \mathscr D_\lambda u
=u-q\frac{\operatorname{Re}(u\bar q)}{|q|^2+\lambda^2},\qquad
G_\lambda=\mathscr O\mathscr D_\lambda u.
\tag{1}
\]
The preceding source argument gives \(\|u\|_{L^2}\le C_0\), a source-defined second-order bound \(C_2\), and a complete forward constant \(K_{\rm obs}\). For the physical-area spectral projection \(\Pi_\Lambda\) of \(-k^{-2}\Delta_\Sigma\), set
\[
g=G_{\lambda,\Lambda}=\mathscr O\mathscr D_\lambda\Pi_\Lambda u,
\quad G_*:=K_{\rm obs}C_0,
\quad \tau_\Lambda:=\frac{K_{\rm obs}C_2}{1+\Lambda}.
\]
Then
\[
\|g\|_X\le G_*,\qquad \|G_\lambda-g\|_X\le\tau_\Lambda.
\tag{2}
\]
This cutoff is applied before the exact real-linear map \(\mathscr D_\lambda\). No derivative of that map or division by a zero of q enters (2). The known ordinary outer profile is \(m_\lambda/e\), where \(m_\lambda=\operatorname{Re}(z\bar q)/(|q|^2+\lambda^2)\); thus \(G_\lambda=R/e-\mathscr O(qm_\lambda/e)\).

Let \(d_\Lambda=\operatorname{rank}\Pi_\Lambda\), with real area-orthonormal eigenfunctions \(\phi_\ell\). Write
\[
\zeta_\ell=\int_\Sigma u\phi_\ell\,dS=a_\ell+ib_\ell,
\quad \Psi_{\ell,R}=\mathscr O\mathscr D_\lambda\phi_\ell,
\quad \Psi_{\ell,I}=\mathscr O\mathscr D_\lambda(i\phi_\ell).
\]
Thus \(g=\sum_t\alpha_t\Psi_t\), where \(t=(\ell,R),(\ell,I)\), \(\alpha=(a_\ell,b_\ell)\in\mathbb R^{2d_\Lambda}\), and \(|\alpha|_2\le C_0\). The coordinates are the actual linked source coordinates, not adjustable inputs:
\[
e\zeta_\ell=-\int_\Sigma W_0\phi_\ell\,dS
+\int_{\Gamma_\delta}Q_\ell g_\delta\,dS
-\int_{\Gamma_\delta}Q_\ell\,d\nu_{\rm bg}
-\sum_{j=1}^3 c_{h,j}\int_{\Gamma_\delta}Q_\ell\,d\mu_{h,j},
\quad Q_\ell(y)=\int_\Sigma P_{\delta,y}(x)\phi_\ell(x)\,dS_x,
\tag{3}
\]
\[
c_h=(A_n-ik\widehat G_h)^{-1}\widehat b_h,
\qquad \widehat G_h=\widehat F_h^*\widehat F_h,
\qquad \widehat b_h=4\pi\widehat F_h(-d).
\]
Here \(g_\delta=W_0|_{\Gamma_\delta}\), distinguished from the compressed observation g. Each aperture integral in (3) retains
\[
\int Q_\ell\,d\mu_{h,j}
=\sum_p\left[m_{pj}Q_\ell(y_p)
+\int_{A_{p,h}}(Q_\ell(y)-Q_\ell(y_p))\,d\mu_{h,j}(y)\right].
\]
All three complex coefficients, all Gram/load cross terms, the background and every spread survive. Realification retains the conjugate term in \(\mathscr D_\lambda(cw)\); no complex linearity is asserted. Source cancellations are taken before norms.

**An admissible projected Riesz adjoint.** At this frozen state the genuine inner phase chart supplies a closed annulus \(A_1\), strictly inside the paid q-coordinate region, on which \(q_D\) and \(\operatorname{Im}(\bar q_D\nabla q_D)\) are nonzero. Choose once a real \(\chi\in C^\infty(\partial D)\), \(0\le\chi\le1\), supported in \(A_1\) and positive throughout its interior. Such a flat boundary cutoff is chosen using the existing chart. Its derivatives and
\(c_\chi=\int\chi\,dS_D>0\) are paid fixed data.

Use the real Hilbert control space
\[
\mathcal H=L^2(\partial D;\mathbb R)\oplus L^2(\Sigma;\mathbb R)
\oplus\{a\in L^2(A_1,\chi dS_D;\mathbb R):\int\chi a\,dS_D=0\},
\]
and the physical-profile embedding \(\mathcal J(f_D,f_B,a)=(f_D,f_B,\chi a)\). Define
\[
T=\mathcal L\mathcal J,\qquad
\mathcal L(f_D,f_B,r)=\operatorname{Obs}
\{E_D(q_Df_D)-E_B(q_Bf_B)-(i/4)E_D(r/\bar q_D)\}.
\tag{4}
\]
The extension to \(\mathcal H\) is defined by the separated full observation kernels. All profiles actually constructed below are smooth, so their responses are the original complete Dirichlet solutions.

Write \(\mathcal P_{E,y}=\operatorname{Obs}P_{E,y}\). Define X-valued kernels
\[
K_D(y)=q_D(y)\mathcal P_{D,y},\quad
K_B(y)=-q_B(y)\mathcal P_{B,y},\quad
K_P(y)=-\frac{i}{4\bar q_D(y)}\mathcal P_{D,y}\quad(y\in A_1),
\quad \bar K_P=c_\chi^{-1}\int\chi K_P\,dS_D.
\tag{5}
\]
Multiplication in (5) is performed on the complex observation before taking a real inner product. For \(Y\in X\), put \(b_E(Y;y)=(K_E(y),Y)_{X,\mathbb R}\), including \(E=P\). Direct integration gives the Riesz adjoint
\[
T^*Y=\left(b_D(Y),\ b_B(Y),\ b_P(Y)-c_\chi^{-1}\int\chi b_P(Y)\,dS_D\right).
\tag{6}
\]
Its physical phase profile is
\(r_Y=\chi(b_P(Y)-\bar b_{P,\chi}(Y))\). Hence it is real, smooth, supported in \(A_1\), and has exactly zero integral for the actual physical area. An unweighted coordinate mean would not give (6).

The two ordinary slots in (5) are the actual real shape columns, with the true \(q_B\). The third is an admissible **effective** balanced phase direction. It is not a first-order normal velocity or a free imaginary boundary trace. Its physical realization is only through the complete compensated construction whose first jet is charged in P31. There is no outer phase slot. If the current state lacks the required inner phase chart, that slot must be omitted; no conclusion below manufactures the missing chart.

**Explicit forward prices of every probe.** Choose \(M>0\) with
\[
M^2\ge \int_{\partial D}\|K_D\|_X^2dS_D
+\int_\Sigma\|K_B\|_X^2dS_B
+\int_{A_1}\chi\|K_P-\bar K_P\|_X^2dS_D.
\tag{7}
\]
For example, the sum of \(|\partial D|\|K_D\|_\infty^2\), \(|\Sigma|\|K_B\|_\infty^2\), and \(c_\chi\|K_P\|_\infty^2\) is a valid positive squared upper bound. The last assertion uses the Hilbert-space variance identity. Thus \(\|T\|\le M\).

Declare, at every fixed order j,
\[
D_j=\|K_D\|_{C^j(X)}+\|K_B\|_{C^j(X)}
+\|\chi(K_P-\bar K_P)\|_{C^j(X)}.
\tag{8}
\]
These are forward kernel derivative prices, not norms of an inverse or of a successful approximant. They imply
\(\|\mathcal JT^*Y\|_j\le D_j\|Y\|_X\), where \(\|\cdot\|_j\) is the sum of the three physical C^j seminorms.

For explicit upper bounds, let \(P_{E,j}\ge\|\mathcal P_E\|_{C^j(X)}\), \(Q_{E,j}\ge\|q_E\|_{C^j}\), and \(V_j\ge\|1/\bar q_D\|_{C^j(A_1)}\). Use the fixed charts and their actual norm-conversion constants. Leibniz's rule bounds the ordinary terms by the binomial sums \(\sum_{a\le j}\binom ja Q_{E,a}P_{E,j-a}\). It bounds \(\|K_P\|_{C^j(X)}\) by \(\frac14\sum_{a\le j}\binom ja V_aP_{D,j-a}\). Multiplication by \(\chi\) and subtraction of \(\bar K_P\), with \(\|\bar K_P\|_X\le\|K_P\|_\infty\), finish (8). The reciprocal bounds follow by differentiating \(\bar q_D(1/\bar q_D)=1\), starting from \(V_0=1/\min_{A_1}|q_D|\). Thus the small conormal and cutoff costs are explicit and retained.

There is an explicit forward way to bound \(P_{E,j}\). Native 9c's formula is \(P_{E,y}(x)=\partial_{\nu_y}\Phi_k(x-y)-\Lambda_E[\Phi_k(x-\cdot)|_{\partial E}](y)\), with the analogous complete FF4 formula. Let \(\mathfrak F_{E,j}\) bound the first free-kernel term in \(C^j_y(X)\), and \(\mathfrak T_{E,j+3}\) bound the free trace in \(H^{j+3}_y(X)\). They are specified by the actual separation, normal/metric bounds and free-kernel derivatives, including observation derivatives through order two. Then a valid choice is
\[
P_{E,j}=\mathfrak F_{E,j}
+C_{{\rm emb},E,j}\|\Lambda_E\|_{H^{j+3}\to H^{j+2}}\mathfrak T_{E,j+3},
\]
using the actual surface embedding \(H^{j+2}\to C^j\) and the fixed complete forward inverse. The FF4 free traces are the mathematical functions \(e^{-ik\omega\cdot y}\), not additional incident data or controls. All forward inverse and geometric constants can be large at this frozen positive h. No h-uniform or renewed-state bound is asserted. None of M or \(D_j\) depends on \(\lambda,\Lambda\), or the depth below.

**The finite source-adapted library.** Put
\[
C=TT^*/M^2,\qquad Q=I-C.
\]
Both are self-adjoint real contractions with \(0\le C,Q\le I\). For an integer depth \(J\ge1\), construct the actual list
\[
U_{t,r}=M^{-2}\mathcal JT^*Q^r\Psi_t,
\quad t=1,\ldots,2d_\Lambda,\quad r=0,\ldots,J-1.
\tag{9}
\]
This is a finite library of at most \(2d_\Lambda J\) smooth admissible real profile tuples. No independence or rank assumption is needed. Every element is obtained from an explicit projected adjoint and finitely many forward responses. Its price is
\(\|U_{t,r}\|_j\le D_j\|\Psi_t\|_X/M^2\le D_jK_{\rm obs}/M^2\).

Use the prescribed linked coefficients, without a fitting inverse:
\[
V_J=-\sum_t\alpha_t\sum_{r=0}^{J-1}U_{t,r}
=-M^{-2}\mathcal JT^*\sum_{r=0}^{J-1}Q^rg,
\qquad y_J=Q^Jg.
\tag{10}
\]
Telescoping gives \(g+\mathcal LV_J=y_J\) in **full X**. No output is projected back to the compressed target span; all output outside that span is included.

Summing the source first gives the new bound
\[
\boxed{\quad \|V_J\|_j\le p_j(J):=\frac{J D_jG_*}{M^2}.\quad}
\tag{11}
\]
There is no factor \(d_\Lambda\), \(\sqrt{d_\Lambda}\), derivative of \(\mathscr D_\lambda\), or raw \(|c_h|/e\) in this bound. This is a price for the **actual coherent combination**, not arbitrary coefficients on the library. It improves the earlier unspecified coefficient-to-profile price at every fixed J. It does not claim a J independent of the desired error.

The underlying Hilbert control also obeys \(\|\mathcal J^{-1}V_J\|_{\mathcal H}\le\sqrt J\|g\|_X/M\). Indeed its squared norm is
\(M^{-2}\int_0^1[1-(1-x)^J]^2/x\,d\nu_g(x)\le JM^{-2}\|g\|^2\); the integrand is zero at x=0. The C^j price remains (11), since an L^2 control bound alone does not pay physical derivatives.

The phase tuples in (10) must be added **before** constructing the single compensated physical carrier for their total r. Adding separately realized nonlinear library columns would introduce unpriced mixed terms. Formula (10) is a linear combination of effective directions, not a nonlinear superposition rule.

**A finite, source-weighted full-X error estimate.** The following three quantities require only the actual linked source and forward/adjoint kernels:
\[
m_0=\|g\|_X^2,\qquad
m_1=M^{-2}\|T^*g\|_{\mathcal H}^2,\qquad
m_2=M^{-4}\|TT^*g\|_X^2.
\tag{12}
\]
In particular, with \(b_E=b_E(g)\),
\[
M^2m_1=\int_{\partial D}b_D^2dS_D+\int_\Sigma b_B^2dS_B
+\int_{A_1}\chi(b_P-\bar b_{P,\chi})^2dS_D,
\tag{13}
\]
and \(M^4m_2\) is the squared full-X norm of
\[
\int_{\partial D}K_Db_D\,dS_D+\int_\Sigma K_Bb_B\,dS_B
+\int_{A_1}\chi K_P(b_P-\bar b_{P,\chi})\,dS_D.
\]
For example \(b_E(y)=\sum_t\alpha_t(K_E(y),\Psi_t)_{X,\mathbb R}\), with every \(\alpha_t\) fixed by (3). Thus (13) squares the **combined actual source**, retaining all cross terms. It is not a worst-case eigenvalue of a response matrix or a supremum over free source vectors. There is no inverse constant hidden in these integrals.

If \(m_0=0\), take \(V=0\), and the full target error is already at most \(\tau_\Lambda\). Otherwise set
\[
a=m_1/m_0\in[0,1],\qquad v=m_2/m_0-a^2\ge0.
\tag{14}
\]
Already one probe gives the unconditional decrease
\[
\|y_1\|_X^2=m_0-2m_1+m_2\le m_0-m_1.
\tag{15}
\]
For a finite-depth estimate, if \(a>0\), choose any \(0<t<a\) and set
\(\rho=v/[v+(a-t)^2]\). Then
\[
\boxed{\quad
\|G_\lambda+\mathcal LV_J\|_X
\le\tau_\Lambda+\sqrt{m_0}
\left[\rho+(1-\rho)(1-t)^{2J}\right]^{1/2}.
\quad}
\tag{16}
\]
A completely specified choice is \(t=a/2\), giving \(\rho=4v/(a^2+4v)\). No lower singular bound on other source directions enters (16).

Here is a short proof of the estimate. Normalize the spectral measure of C at g to mass one. Its mean is a and variance v, by (12). On \(x\le t\), \((x-a-v/(a-t))^2\ge(a-t+v/(a-t))^2\); integrating bounds the mass of this interval by \(\rho\). The case v=0 is the point mass at a. On its complement \((1-x)^{2J}\le(1-t)^{2J}\), while it is at most one everywhere. Integrating and using (2) proves (16). This argument estimates the source-weighted spectral mass from two explicit forward moments; it does not introduce an unknown spectral-tail function as a hypothesis.

The same proof sharpens the combined profile price to
\[
\|V_J\|_j\le \frac{D_j\sqrt{m_0}}{M^2}
\left[J\sqrt\rho+\sqrt{1-\rho}\frac{1-(1-t)^J}{t}\right],
\tag{17}
\]
or the smaller of (11) and (17). The bound \(\sqrt\rho\) in (16) is a limitation of this two-moment estimate, **not** a proved residual floor. Further residual moments can sharpen it: apply the same calculation to the actual \(Q^rg\) and add the corresponding finite probe block. This remains the library (9) at a larger depth. No such evaluation or extra mathematical computation was performed here.

For instance, after \(\tau_\Lambda\le1/32\), a usable finite certificate is
\[
\rho+(1-\rho)(1-t)^{2J}\le (1/16)^2/m_0.
\tag{18}
\]
It gives total error at most \(3/32<1/8\). When \(\rho<(1/16)^2/m_0<1\), (18) has the explicit sufficient depth
\[
J\ge
\frac{\log\{(1-\rho)/[(1/16)^2/m_0-\rho]\}}
{-2\log(1-t)}.
\tag{19}
\]
If \(m_0\le(1/16)^2\), no probe is needed for that tolerance. When the two-moment inequality does not qualify, it supplies no success claim; it does not prove that the library fails. Equations (16)–(19) estimate this actual vector using quantities (12)–(13), rather than assuming a small least-squares defect.

**A source-generated lower bound against a paid profile box.** This also exposes the obstruction that a constructive upper bound can encounter. For any \(Y\in X\), define the explicit forward quantity
\[
\mathcal A(Y)=\max\left\{
\int_{\partial D}|b_D(Y)|dS_D,
\int_\Sigma|b_B(Y)|dS_B,
\int_{A_1}|b_P(Y)-\bar b_{P,A_1}(Y)|dS_D\right\},
\quad \bar b_{P,A_1}(Y)=|A_1|^{-1}\int_{A_1}b_P(Y)dS_D.
\tag{20}
\]
For **every** admissible real tuple W supported as in R2 with \(\|W\|_0\le p_0\), exact physical-area balance and Holder's inequality give
\(|(Y,\mathcal LW)_{X,\mathbb R}|\le p_0\mathcal A(Y)\). This includes phase profiles not divisible by our particular cutoff.

Since \((y_J,g)\ge\|y_J\|^2\), whenever \(y_J\ne0\),
\[
\boxed{\quad
\inf_{\|W\|_0\le p_0}\|G_\lambda+\mathcal LW\|_X
\ge\left[\|y_J\|_X-\tau_\Lambda
-\frac{p_0\mathcal A(y_J)}{\|y_J\|_X}\right]_+ .
\quad}
\tag{21}
\]
This is a source-generated obstruction to a specified affordable envelope, measured in the full observer. It is not a free near-annihilator selected without reference to the actual source. If the right side exceeds 1/8, that envelope cannot do the required job, irrespective of the library's rank.

The zero-moment branch is exact: \(a=0\) implies \(T^*g=0\) and \(y_J=g\) for every J. Because \(\chi>0\) throughout the interior of \(A_1\), (13) then makes \(b_D=b_B=0\) on the complete walls and \(b_P\) constant throughout \(A_1\). Hence every allowed real ordinary/balanced-phase direction is orthogonal to g, and the full target has distance at least \(\|g\|-\tau_\Lambda\). This describes an actual-test branch, not a claim that its premise holds for the frozen source. No positive lower value in (21), or vanishing a, has been established for that source in this report.

**What existing source compatibility says about the limit, without a price claim.** The construction does not first project away an optical scalar. To check its possible limiting residual, use only the inner part of native A36: for any nonempty nonzero-q open set inside \(A_1\), the real inner ordinary/balanced-phase trace closure is \(\ker\ell_*\), where
\[
T_D=U_D|_\Sigma=-z,\quad Q_D=\partial_{\nu_B}U_D|_\Sigma,
\quad \lambda_*=i(Q_D-\Lambda_B^-T_D)\ne0,
\quad \ell_*(z)=\Pi_R:=\frac{k}{16\pi^2}\|F_R\|_{L^2}^2.
\]
The physical outer column remains \(q_B\), never \(Q_D\). Put \(\psi=\lambda_*/\|\lambda_*\|_{L^2}^2\) and
\[
\omega_{\rm src}:=\frac{\Pi_R}{e}\|\mathscr O\psi\|_X
\le \frac{k}{16\pi^2}\|\mathscr O\psi\|_X e.
\tag{22}
\]
The corrected trace \(z-\Pi_R\psi\) is in that accepted inner closure. Controls compactly supported where \(\chi>0\) are included in our weighted space. Since \(G_\lambda-R/e\) is itself an actual ordinary outer response, it follows that
\(\|P_0G_\lambda\|_X\le\omega_{\rm src}\), where \(P_0\) projects onto \(\ker T^*\). This uses A36's qualitative closure only, not a new Runge estimate. The displayed normalization of \(\psi\) and its forward norm are retained; their smallness is not assumed.

As \(J\to\infty\), \(Q^Jg\to P_0g\). Writing \(d=G_\lambda-g\), the actual error tends to \(P_0G_\lambda+(I-P_0)d\). These terms are orthogonal, so
\[
\lim_{J\to\infty}\|G_\lambda+\mathcal LV_J\|_X
\le\sqrt{\omega_{\rm src}^2+\tau_\Lambda^2}.
\tag{23}
\]
This pays the source and optical contributions in the limit more accurately than adding two source tails. It gives no affordable finite J and no bounded limiting profiles. The nonzero trace optical defect need not equal the projection norm in master X; (22)–(23) are upper bounds, not an asserted exact master-space obstruction. Any separately supplied scalar repair would have its own actual price.

**Unchanged P31 now receives an explicit library envelope.** Choose \(\lambda,\Lambda,J\), form the probes and the source moment bound, and declare the nondecreasing envelope
\[
b_j\ge1+B_j(\lambda)+p_j(J),
\tag{24}
\]
where \(B_j(\lambda)\) is the already paid price of the real ordinary outer profile \(m_\lambda/e\). One may use the proven smaller bound (17). This envelope is defined from forward data before choosing the physical amplitude; it is not the measured cost of a successful unknown inverse.

If (16) is at most 1/8, the total profiles are
\((v_D,m_\lambda/e+v_B,r)= (0,m_\lambda/e,0)+V_J\).
Physical realization still requires the whole R2 P31 tests at the **unchanged** \(\epsilon=\theta e_a\):
\[
\frac{C_{\rm av}(b)}N\le\frac1{32},\quad
M_N(b)\sqrt{\frac N\epsilon}\le\frac1{32},\quad
C_{\rm rem}(b)\sqrt\epsilon N^{13/2}\le\frac1{32},
\]
\[
C_{\rm mix}(b)[\sqrt\epsilon N^{3/2}+\epsilon N^5+\epsilon]
\le\frac1{32}.
\tag{25}
\]
M in (7) is a fixed forward operator upper bound; \(M_N(b)\) in (25) is the actual normalized physical first jet. They are unrelated quantities. In particular (25) imposes
\[
1024N M_N(b)^2\le\epsilon\le
[1024C_{\rm rem}(b)^2N^{13}]^{-1},\qquad
N\ge32C_{\rm av}(b),
\tag{26}
\]
when \(C_{\rm rem}>0\). A necessary intersection test is then
\(C_{\rm rem}(b)M_N(b)N^7\le1/1024\).
The nonlinear upper restriction is omitted if its coefficient vanishes. Full-inverse, C^2 geometry, C^6 chart and physical \(\sqrt{\epsilon N}N^3\le1\) restrictions also remain. The individual-body displacement costs remain
\[
a_{D,j}\le C_{D,j}(b)[\sqrt\epsilon N^{j+1/2}+\epsilon N^{j+4}+\epsilon],
\qquad a_{B,j}\le C_{B,j}(b)\epsilon.
\tag{27}
\]
All executed prefix costs and actual regraph/area costs are charged in the original reference convention.

The three numerical roles are distinct: \(\Lambda\) pays the source truncation; J pays additional adjoint-forward correction; N is the physical oscillatory carrier. At fixed J, (11) is uniform in \(\Lambda\) and \(\lambda\). Increasing \(\Lambda\) can still change the actual moments and the J needed in (16). Increasing J increases the profile envelope and therefore every applicable physical constant in (25)–(27). The known ordinary term \(B_j(\lambda)\) retains its regularization losses. No choice \(\Lambda=N\) or limit \(\lambda\downarrow0\) removes these debits.

For useful damping \(\theta=1/4\), the test point is \(\epsilon=e_a/4\). Smaller damping raises the normalized first-jet term for fixed N. Even after a one-step test passes, P30 separately requires renewed current-state versions and cumulative budgets with denominators \(1-(1-3\theta/4)^\alpha\); the familiar \(\theta^{\alpha-1}\) deterioration remains. This library neither changes the frozen source nor supplies those renewed hypotheses.

**Exact progress boundary.** We now have a specified admissible finite library, all-order forward profile prices for its actual linked combination, an unconditional finite-depth source-weighted defect bound (16), a full-box dual lower bound (21), and the source-specific limiting estimate (23). These go beyond a conditional matrix inverse or an unknown least-squares residual. The available source estimates do not evaluate or bound a and v tightly enough to certify (18) at a J that also satisfies (25)–(27). Positivity of the original three-column source Gram and the bounds \(C_0,C_2\) alone supply no such estimate for (13). No affordable current physical step, actual obstruction at the frozen source, invariant class or exact pair is claimed.

The complete direct ledger and captured-input manifest accompany this file. No Goal call, actor/gate operation, credential/private-memory access, mathematical computation, outward publication or automatic successor occurred.
