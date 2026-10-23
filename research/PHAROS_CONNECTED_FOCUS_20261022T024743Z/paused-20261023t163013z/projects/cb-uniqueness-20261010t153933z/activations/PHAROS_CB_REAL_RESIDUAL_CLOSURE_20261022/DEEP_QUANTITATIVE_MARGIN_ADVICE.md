**ADVICE_ONLY — sub86, same native home, 2026-10-23.** This is a new quantitative derivation, not a fact, a review verdict, or an update to a worker packet. The exact direct reading is recorded in [the source ledger](DEEP_QUANTITATIVE_MARGIN_SOURCE_LEDGER.md).

A supplied real continuation upper bound and the actual shallow phase witness suffice for an explicit deep phase-product margin on a finite, predetermined grid and a positive interval about one grid point. This does not need a complex shape inverse. I also obtain an explicit lower bound for the complete three-column far-field Gram from one stronger, precisely specified Poisson upper certificate. The currently read separated-observer bounds do not supply that certificate. A priced moving-parameter interval has a second outstanding input: native60541 proves finiteness of its distorted inverse bound by compactness, but does not bound it in the paid-forward sense requested here. The formulas below distinguish these conclusions.

**1. Actual data and units.** Write \(r=kb\), \(z=kx\), and
\[
 Y_r(\theta,\phi)=((32+r\cos\theta)\cos\phi,
                 (32+r\cos\theta)\sin\phi,r\sin\theta),\qquad
 w(z)=W_0(z/k).
\]
Thus \((\Delta_z+1)w=0\). Write \(\mathcal C_r=kC_{r/k}\) and \(\mathcal G_r=\mathbb R^3\setminus\overline{\mathcal C_r}\) for dimensionless material and fluid. Keep the actual \(\theta_*\), shallow radius \(r_s=8-k\delta_s\), and original field from ac6/b0. Define
\[
 g(r)=w(Y_r(\theta_*,0)),\quad
 h(r)=\partial_\theta w(Y_r(\theta_*,0)),\quad
 v(r)=w(Y_r(\theta_*+\pi,\pi)),
\]
\[
 J(r)=\operatorname{Im}(\overline{g(r)}h(r)),\quad
 K(r)=|v(r)|^2,\quad P(r)=J(r)K(r).
\]
The starting datum is a certified \(m_0>0\) with
\[
 |P(r_s)|\ge m_0.                                                   \tag{1}
\]
This is a value of the actual shallow field, not a minimum over deep radii. The accepted witness supplies its positivity. For an evaluated certificate one must supply a lower enclosure, rather than merely the word “nonzero.”

There is a direct way to lower-enclose this datum using ac6 P(1.1)–(1.2). Put \(j_q=|\operatorname{Im}(\bar q q')(\theta_*)|\), \(v_q=|q(\theta_*+\pi)|\), and \(\epsilon=C_g\delta_s\). If the actual selected gap satisfies
\[
 \epsilon(|q(\theta_*)|+|q'(\theta_*)|)+\epsilon^2\le j_q/2,
 \qquad \epsilon\le v_q/2,
\]
then one may use \(m_0=\delta_s^4j_qv_q^2/8\). These are sufficient tests on the actual datum. I do not declare them true merely because its original qualitative selection was successful.

Use a supplied upper enclosure \(M_W\ge\sup_{\mathcal K}|w|\), where
\[
 \mathcal K=\{1899/400\le \operatorname{dist}(z,\text{core circle})\le3201/400\}.
                                                                    \tag{2}
\]
b0 supplies real continuation on an open neighborhood of this entire band, and its P7 gives upper bounds in actual exterior data; native60541 also contains this band at \(a=0\). The construction below is an explicit function of the supplied \(M_W\). A bare assertion that some finite bound exists is not an evaluated number.

**2. Pay the spatial complex width from a real ball.** Set
\[
 R=1/1600,\quad \rho=R/32,\quad
 M=2e^R\max(1,M_W),\quad H=256M/R,\quad
 B_2=2^{18}M/R^2,\quad M_P=M^3H.                                  \tag{3}
\]
Every real three-dimensional ball of radius \(R\), centered at \(Y_r(\theta,\phi)\) for \(19/4\le r\le8\), lies in (2). This uses the 1-Lipschitz distance to the core circle and the printed endpoints, not a new analytic-domain minimum.

The four-dimensional lift \(u(z,s)=e^s w(z)\) is harmonic. Its real ball bound is \(e^RM_W\). On the unit-normalized four-dimensional Poisson formula, complex displacement \(Z\) has kernel
\[
 \frac{1-Z\cdot Z/R^2}
 {(1-2Z\cdot\omega/R+Z\cdot Z/R^2)^2}.
\]
For \(|Z|\le R/8\), the denominator before squaring has modulus at least \(47/64\), and the numerator at most \(65/64\). The kernel has modulus less than two. Consequently \(w\) extends holomorphically with bound \(M\) on that complex ball. Coordinate Cauchy circles of radius \(R/16\) on a smaller ball give the gradient and Hessian bounds used in (3). Since \(|\partial_\theta Y_r|\) and \(|\partial_\theta^2Y_r|\) are at most nine there, (3) safely bounds \(|g|,|v|\), \(|\partial_\theta w|\), and \(|\partial_\theta^2w|\) by \(M,M,H,B_2\), respectively.

The radial displacement is exactly affine and has speed one. Thus the radius functions have a holomorphic extension on every disk \(D(r,\rho)\) centered on the real segment in question. For a holomorphic scalar \(f\), let \(f^\#(z)=\overline{f(\bar z)}\). The extension
\[
 P(z)=\frac{g^\#h-gh^\#}{2i}\,v^\#v
\]
has bound \(M_P\). No conjugation of a complex shape operator, no unknown complex-neighborhood width, and no continuation through the drilled material enters this step. In particular
\[
 |P'(r)|\le M_P/\rho.                                               \tag{4}
\]

**3. An explicit finite propagation certificate.** The following elementary interpolation estimate is useful because its order is fixed by the input margin.

Suppose \(F\) is holomorphic and bounded by \(M_F\) on \(D(c,8\ell)\), and \(|F(x)|\ge m\) at a real \(x\) with \(|x-c|\le3\ell\). Take \(n+1\) equally spaced nodes in \([c-\ell,c+\ell]\), where
\[
 n=\max\!\left(1,\left\lceil
          \frac{\log(4M_F/m)}{\log(7/4)}\right\rceil\right).
\]
Lagrange interpolation at \(x\), with a contour of radius \(8\ell\), gives
\[
 m\le (4e)^n\max_i|F(x_i)|+2M_F(4/7)^{n+1}.
\]
Indeed the sum of the absolute Lagrange weights is at most
\((4n)^n/n!\le(4e)^n\); the contour remainder uses
\(|x-x_i|\le4\ell\), \(|\zeta-x_i|\ge7\ell\), and
\(|\zeta-x|\ge5\ell\). Therefore at least one node satisfies
\[
 |F(x_i)|\ge \frac{m}{2(4e)^n}.                                     \tag{5}
\]
One can use a slightly smaller contour and pass to the limit if the original holomorphy domain is stated as open.

For the actual \(P\), set
\[
 c_D=19/4+1/3200,\quad \ell=\min(\rho/16,1/6400),\quad
 N=\max\!\left(1,\left\lceil\frac{r_s-c_D}{2\ell}\right\rceil\right),
 \quad c_j=r_s+j(c_D-r_s)/N.
\]
Starting from (1), define the following finite recursion, with no measured success test:
\[
 n_j=\max\!\left(1,\left\lceil
       \frac{\log(4M_P/m_{j-1})}{\log(7/4)}\right\rceil\right),
 \qquad m_j=\frac{m_{j-1}}{2(4e)^{n_j}}\quad(1\le j\le N).            \tag{6}
\]
Consecutive centers are at distance at most \(2\ell\). A witness in the preceding interval is therefore within \(3\ell\) of the next center. Induction using (5) proves that the explicit final grid
\[
 \mathcal G_D=\{c_D-\ell+2\ell i/n_N:0\le i\le n_N\}                 \tag{7}
\]
contains a radius \(r_\dagger\) with \(|P(r_\dagger)|\ge m_N\).
All the orders, grid cardinality and its lower margin are fixed before any final-grid value is tested. One may choose a maximizer on this finite list, with the first index as a tie rule. This is not an unbounded enumeration until a nonzero radius is found. No computation was performed in this advice.

Exact comparisons are unnecessary for a future evaluated instance: enclose every final-grid value with absolute error at most \(m_N/8\), choose the largest approximate modulus, and its true modulus is at least \(3m_N/4\). With this variant replace the second entry in \(d_r\) below by \(m_N\rho/(4M_P)\); the same stated interval margin \(p_\dagger=m_N/2\) follows. The present output supplies the symbolic certificate and finite evaluation tolerance, not an unevaluated claim that a particular listed index has already passed.

Let
\[
 d_r=\min(\ell,m_N\rho/(2M_P)),\qquad p_\dagger=m_N/2.               \tag{8}
\]
Equations (4)–(8) give, on the entire interval
\(I_\dagger=[r_\dagger-d_r,r_\dagger+d_r]\),
\[
 |P(r)|\ge p_\dagger,\qquad
 |J(r)|\ge j_\dagger:=p_\dagger/M^2,\qquad
 K(r)\ge p_\dagger/(MH).                                           \tag{9}
\]
This is a new positive quantitative margin, possibly extremely small. It replaces the qualitative isolated-zero step for this stationary phase product.

**4. Geometry is preserved with explicit reserves.** The interval in (8) lies strictly inside
\((19/4,3801/800)\), hence inside the original R6 deep selection interval. In physical variables the radius interval is \(I_\dagger/k\). A housing collar of width \(1/(800k)\) stays in the band (2). The actual cavity clearance obeys
\[
 b-z_1/k>(19/4-3\pi/2)/k>0,
\]
using the existing bound \(z_1<3\pi/2\). For example, reserve the radial cavity collar
\[
 c_{\rm rad}=(19/4-3\pi/2)/(16k).
\]
The enlarged cavity of radius \(z_1/k+4c_{\rm rad}\) is still inside every selected housing. Connecting route interiors must avoid this entire protected collar, except for their prescribed short normal radial ends. This retains the clarification in the previous whole review. The outer gap is at least \((8-3801/800)/k\). These are new-initial reserves; they are not the old shallow clearance.

**5. An explicit lower bound for the complete boundary trace triple.** At a radius in (8), put
\[
 t=\min(1,j_\dagger/(2MB_2)),\quad
 v_0=tj_\dagger/(4M),\quad
 \xi=\min(1,v_0/(2H)).
\]
The determinant of the two real rows
\[
 (\operatorname{Re}g(\theta_*),\operatorname{Im}g(\theta_*)),\quad
 (\operatorname{Re}g(\theta_*+t),\operatorname{Im}g(\theta_*+t))
\]
has modulus at least \(tj_\dagger/2\). The Taylor error is at most
\(MB_2t^2/2\). The row matrix has norm at most \(\sqrt2M\). Thus for every complex two-vector \(c_{12}\), one of the two trace values has modulus at least \(v_0|c_{12}|\). Its meridional derivative is bounded by \(H|c_{12}|\), so on a meridional interval of length \(2\xi\) its modulus is at least \(v_0|c_{12}|/2\).

Set
\[
 A_{\min}=\frac{(19/4)(32-3801/800)}{k^2},\qquad
 \lambda_{\rm tr}=
 \min\!\left(\pi A_{\min}\xi v_0^2,\frac{64\pi^2(19/4)}{k^2}\right).
                                                                    \tag{10}
\]
The physical area is \(r(32+r\cos\theta)k^{-2}d\theta d\phi\). At \(a=0\), the first two traces are independent of \(\phi\); hence their cross terms with \(\cos\phi\) integrate to zero, also for complex coefficients. The exact squared norm of \(\cos\phi\) is \(64\pi^2r/k^2\). Consequently
\[
 \left\|c_1\operatorname{Re}g_b+
 c_2\operatorname{Im}g_b+c_3\cos\phi\right\|_{L^2(\Gamma_b)}^2
       \ge \lambda_{\rm tr}|c|^2,\qquad c\in\mathbb C^3.             \tag{11}
\]
This is a lower bound for all three boundary columns. It is not yet a lower bound for their radiation.

**6. A fully explicit Gram converter, given one stronger forward certificate.** This paragraph specifies both a useful new estimate and exactly the stronger input it consumes. Fix the selected \(r_\dagger\). Suppose a supplied number \(B_P\) certifies
\[
 \sup_{|c|=1}
 \|u_c\|_{C^1(\overline{\mathcal G_{r_\dagger}}\cap\{|z|\le54\})}
 \le B_P,\qquad
 u_c(z)=P_{b_\dagger}
 [c_1\operatorname{Re}g_b+c_2\operatorname{Im}g_b+c_3\cos\phi](z/k).
                                                                    \tag{12}
\]
Here the domain and derivatives are dimensionless, and the norm includes the fluid-side boundary values and the Euclidean gradient norm. It suffices to certify the value and first derivative bounds separately and add them. Let
\[
 B=\max(1,B_P,M+1),\quad
 A_{\max}=128\pi^2(3801/800)/k^2,\quad
 \beta=\sqrt{\lambda_{\rm tr}/A_{\max}},
\]
\[
 \delta=\min(1/16,\beta/(4B)),\quad
 \eta=\delta/16,\quad N_{\rm fl}=\lceil200/\eta\rceil+1,\quad
 a_{\rm fl}=32B\left(\frac{\beta}{64B}\right)^{2^{N_{\rm fl}}}.        \tag{13}
\]
These constants are strictly positive and determined before \(c\) is chosen.

For completeness, the converter can be proved without a quantitative Rellich theorem as a black box. By (11), some boundary value of \(u_c\) has modulus at least \(\beta\). At distance \(\delta\) along the exterior normal its modulus is at least \(3\beta/4\), by (12). From that point take the minor-radial segment out to minor radius 16, a shortest meridian arc at radius 16 to the uppermost point, and then the vertical segment at cylindrical radius 32 to the sphere \(|z|=51\). This path has length less than 200, stays inside \(|z|\le51\), and has distance at least \(\delta\) from the housing. No route or drilled-fluid access is used.

Apply the harmonic lift \(e^s u_c(z)\) along this path. Its bound on balls of radius \(4\eta\) is at most \(2B\). The normalized ball mean square of a harmonic function in four dimensions is log-convex in the radius: its homogeneous harmonic expansion gives a sum of nonnegative multiples of \(r^{2n}\). Thus, for centers separated by at most \(\eta\), a lower bound \(a\) for the square root of the \(\eta\)-ball mean square propagates as
\[
 a_{\rm next}\ge a^2/(32B).
\]
The factor 32 pays the volume ratio \(2^4\), the three-ball inequality at radii \(\eta,2\eta,4\eta\), and the upper bound \(2B\). Start with \(a=\beta/2\), and pad the chain by repeated final centers if necessary. Equation (13) follows. There is therefore a point with \(50<|z|<52\) where \(|u_c(z)|\ge a_{\rm fl}/2\).

Now use the COMPLETE outgoing spherical expansion outside the sphere \(R_s=44\), not a truncated physical field. Put \(q=44/50\) and
\[
 C_T=\frac{44^2(44+2)}{50}\exp(44^2/6+52),
\]
\[
 L=\max\!\left(0,\left\lceil
 \frac{2}{\log(1/q)}
 \log\frac{4C_TB}{a_{\rm fl}(1-\sqrt q)^3}
 \right\rceil\right),                                               \tag{14}
\]
\[
 D_L^2=\frac{e^{104}}{4\pi}
       \sum_{l=0}^{L}(2l+1)
       \frac{((2l-1)!!)^2}{50^{2l+2}},\qquad (-1)!!=1.
\]
Here is explicit tail accounting. The power series of \(j_l\), its relation
\(j_l'=l j_l/R-j_{l+1}\), and the finite polynomial for \(h_l^{(1)}\) give
\[
 |j_l(44)|\le \frac{44^l}{(2l+1)!!}e^{44^2/6},\quad
 |j_l'(44)|\le
 \left(\frac l{44}+\frac{44}{2l+3}\right)
 \frac{44^l}{(2l+1)!!}e^{44^2/6},
\]
\[
 |h_l^{(1)}(r)|\le e^{52}(2l-1)!!\,r^{-l-1}
 \quad(50\le r\le52).
\]
For the last bound, divide each term of the finite Hankel polynomial by its last term; the term with index \(l-m\) is at most \(r^m/m!\) times that last term. Green's formula on \(R_s=44\), (12), and the spherical-harmonic addition formula bound the complete tail by
\[
 C_T B\sum_{l>L}(l+1)q^l
 \le \frac{C_TB}{(1-\sqrt q)^3}q^{(L+1)/2}
 \le a_{\rm fl}/4.
\]
The low part is at most \(D_L\) times the full dimensionless far-field norm. That norm equals \(k\) times the ordinary physical far-field norm. Combining the two parts at the preceding point proves
\[
 \|F^0c\|_{L^2(\mathbb S^2)}
       \ge \frac{a_{\rm fl}}{4kD_L}|c|,\qquad
 G^0(0)\ge\gamma_\dagger I_3,\quad
 \gamma_\dagger=\left(\frac{a_{\rm fl}}{4kD_L}\right)^2.              \tag{15}
\]
Every angular mode in the high tail is charged. Every complex three-vector is tested, so this is the complete Hermitian Gram, including its third column and all cross terms. The ordinary/FF4 factor is not absorbed into \(k\). Equations (12)–(15) avoid every complex shape inverse. If (12) is supplied uniformly over (8), the same \(\gamma_\dagger\) works on that radius interval as well.

**7. Exact outstanding invoice for (12), and the separate native60541 invoice.** R6's supplied \(K_{P0},K_{P1}\) are norms of the point Poisson kernel and its source derivative into the separated \(Y_+\) observer. Native428 P1 explicitly treats its corresponding kernel certificates as upper inputs and its Gram lower bound as a separate I5 input. These constants do not include the fluid-side \(C^1\) norm in (12), or a quantitative reverse observation inequality. Positivity by exterior uniqueness does not supply (12) or a substitute lower margin.

A sufficient way to pay (12) is a certified number
\[
 \widehat\kappa_C\quad\text{with}\quad
 \|A_C^{-1}\|_{H^{-1}\to H^1}\le\widehat\kappa_C,                    \tag{16}
\]
for the selected sealed housing, together with the explicit fixed collar extension and finite-order elliptic constants. For a smooth extension \(E h\) of the complete trace one solves
\(u=Eh-A_C^{-1}A_C(Eh)\); the full outgoing sphere DtN is retained. The fixed torus geometry supplies the extension coefficients. The usual local boundary and interior \(H^4\) estimates then bound (12) by an explicit finite expression of the form
\[
 C_{\rm reg}\bigl(E_4+\widehat\kappa_C C_{\rm form}E_2\bigr).
\]
Here \(E_j\) are upper bounds for that chosen extension of the actual triple, not unknown inverse norms. In the directly read sources, exterior uniqueness/Fredholm and compactness establish finiteness of the needed inverse, but no quantitative upper enclosure (16) was supplied for the new selected housing. Writing \(\widehat\kappa_C=\|A_C^{-1}\|\), or \(\gamma=\lambda_{\min}G\), would not pay this invoice. If an already furnished stronger Poisson certificate contains (12), (15) is immediately usable from that data and (16) need not be introduced at all.

There is a different issue for the actual moving outer family. Native60541 is accepted at its entire stated scope. Its proof, corresponding to deep R5 P154–218, proves that the distorted operators have no kernel; P213–216 obtains a finite \(K_I\) by compactness. Its domain ledger explicitly defines
\[
 K_I=\sup\{\|A_z^{-1}\|:z\text{ in the indicated compact shifted set}\}.
\]
P269–271 subsequently chooses \(2a_I K_I C_f\le1/2\). This is a valid existence proof. It is not a paid-forward upper formula for \(K_I\) in the original real inverse/coefficient data. Kernel-vector transport is not an estimate for the inhomogeneous inverse on arbitrary loads. Neither a real inverse at \(z=0\) nor absence of complex kernels alone permits replacing \(K_I\) by that real inverse norm.

The precise additional estimate needed to evaluate its parameter radius is
\[
 \sup_{|\operatorname{Re}z|\le1/2,\ |\operatorname{Im}z|\le\sigma_I}
 \|A_z^{-1}\|_{V^*\to V}
 \le \widehat K_I(\text{specified real inverse, ellipticity,
                         atlas and coefficient bounds}),           \tag{17}
\]
on a stated enlargement, with an actual upper expression on the right. No such expression is derived here. This is a quantitative limitation of the available certificate, not a challenge to native60541's accepted qualitative CW conclusion or its fixed-old-profile scope.

**8. The local moving-parameter formula once those invoices are paid.** Suppose the same native60541 family supplies an evaluated interval \(|a|\le a_{\rm paid}\) and numbers
\[
 |W_a|\le B_0,\quad|\partial_\theta W_a|\le B_\theta,\quad
 |\partial_aW_a|\le D_0,\quad|\partial_\theta\partial_aW_a|\le D_\theta
\]
on the entire fixed housing, with the necessary housing neighborhood bounds. In particular these bounds hold at the two phase points. Then
\[
 |\partial_a P_a|\le C_a:=3B_0^2B_\theta D_0+B_0^3D_\theta.           \tag{18}
\]
Let \(K_F\) be the supplied complete ordinary far-field point-Poisson upper bound; one may take \(K_F\le K_{P0}/(4\pi)\) from the FF4 observer norm. With physical housing area \(A_b=128\pi^2r_\dagger/k^2\), valid bounds are
\[
 U_0=K_FA_b\sqrt{M^2+1},\qquad U_1=K_FA_bD_0.
\]
They bound \(\|F^0(0)\|\) and \(\sup\|\partial_aF^0(a)\|\). If \(F_j\) bounds the actual fixed Fourier profile in \(C^j\), and \(r_B\) is a paid outer graph radius in the corresponding norm, take
\[
 \alpha=\min\!\left\{\frac{a_{\rm paid}}2,\frac{p_\dagger}{2C_a},
 \frac1{U_1},\frac{\gamma_\dagger}{2(2U_0+1)U_1},
 \frac{r_B}{4F_6},\frac{8-r_\dagger}{4kF_0}\right\}.                \tag{19}
\]
An entry with zero denominator is omitted when its restriction is vacuous. Then on \(|a|\le\alpha\),
\[
 |P_a(r_\dagger)|\ge p_\dagger/2,\qquad
 G^0(a)\ge\gamma_\dagger I_3/2.
\]
Indeed \(\|G^0(a)-G^0(0)\|\le(2U_0+|a|U_1)|a|U_1\). All moving cross-Gram entries are retained; stationary azimuthal orthogonality was used only for (11). The final terms of (19) preserve the complete outer graph and housing gap. This formula has no comparison with the old executed \(a_H\), and does not supply the thin-channel physical C1 estimate owned by deep R8.

**9. The extra quantitative overlap input for R7.** Keep its existing
\[
 \widetilde L_r=kE_rD_rc_0+N_rT_r,\qquad
 \Phi(r)=(\operatorname{Obs}\widetilde L_r,V_0)_{\mathbb R}.
\]
Here the radius-dependent R7 functions are pulled back by \(b=r/k\); the tube width below is in dimensionless \(r\). I do not redo its qualitative alignment proof. Its shallow result supplies
\(\Phi(r_s)\ge kE_s\delta_s z_0^2/2>0\), at the same actual witness. A phase margin alone says nothing quantitative about \(\Phi\) on the phase-good grid.

A sufficient new certificate is a common complex radial tube of stated width \(\rho_\Phi>0\) from the shallow point to the selected deep band, and upper bounds \(M_\Phi\ge|\Phi|\), \(M_{\widetilde L}\ge\|\operatorname{Obs}\widetilde L\|_X\), derived from the actual complete Poisson/source/area data on that tube. Apply (5)–(8) to the joint product \(P\Phi\), with width \(\min(\rho,\rho_\Phi)\), upper bound \(M_PM_\Phi\), and shallow lower bound \(m_0 kE_s\delta_s z_0^2/2\). This produces one common finite grid and one common interval. A lower product margin \(m_\times\) gives
\[
 |P|\ge m_\times/M_\Phi,\qquad
 |\Phi|\ge m_\times/M_P,\qquad
 \eta_{\rm R7}\ge
 \frac{m_\times}{M_P M_{\widetilde L}\|V_0\|_X}.                    \tag{20}
\]
The last denominator equals an upper bound for \(kE\|L\|_X\|V_0\|_X\), so (20) never divides by an unpaid small \(E\). The sign choice remains the same fixed polynomial or its negative.

R7 P2 proves only local real-radius analyticity. Its Neumann disks depend on the actual inverse at each reference radius and it explicitly disclaims a global bound. To pay \(\rho_\Phi\), a sufficient independent estimate is a supplied \(\widehat K_{\rm rad}\) bounding all complete real sealed-housing inverses on the compact radial segment, plus explicit chart/coefficient bounds. They give, for example,
\[
 \rho_\Phi\le
 \min(\rho_{\rm geom},[2\widehat K_{\rm rad}C_{\rm shape}]^{-1}),
\]
after preserving the required stronger kernel/trace norms. Defining \(\widehat K_{\rm rad}\) as the unknown supremum of those inverses is not a certificate. Native60541's fixed-\(B\) distorted inverse concerns a different family and does not pay this radial bound. No such quantitative radial-family inverse estimate appears in the directly read R7 argument.

For an evaluated application, the shallow lower enclosures of \(E_s\) and \(z_0\) in the joint-product seed must also be supplied. Their known positivity alone is not a numerical seed. Iterating local Neumann bounds while doubling the inverse estimate does not by itself certify that the entire radial segment is reached: the guaranteed step lengths can have a finite sum smaller than its length.

**Result and remaining scope.** The explicit finite-grid phase margin (6)–(9), the all-three-column trace margin (10)–(11), and the full-mode Gram converter (12)–(15) are the new mathematical content. The complete requested paid moving certificate remains conditional on the exact upper invoices (12)/(16) and (17); the compatible R7 overlap needs the additional radial-tube certificate in paragraph 9. These conditions are not relabeled as established data. No old radius, old positive \(h\), old roots, old amplitude, or first-return instance was reselected. The protected radial collar and untuned saddle-reference convention remain intact. R8 physical C1 and R37 new first return were not duplicated.

No Goal calls, actors, gate actions, credential or private-memory reads, mathematical computation, publication, or automatic successor occurred.
