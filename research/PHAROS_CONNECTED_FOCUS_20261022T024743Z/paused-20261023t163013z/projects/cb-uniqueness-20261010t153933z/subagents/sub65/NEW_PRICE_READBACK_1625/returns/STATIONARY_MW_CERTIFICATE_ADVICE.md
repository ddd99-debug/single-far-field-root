**ADVICE_ONLY — sub86, same native home — 2026-10-23 UTC.**

**Yes: the stationary upper-bound invoice has a noncircular symbolic payment.** Apply the real smooth-Dirichlet certificate first to the original outer torus, use native b0's **real** reflection formula, then complexify on explicitly contained harmonic balls. This avoids needing b0's unspecified exterior holomorphic width. The extension of the earlier certificate and the resulting quantitative formula below remain new advice, not accepted facts. [Complete direct ledger](STATIONARY_MW_CERTIFICATE_READ_LEDGER.md).

**1. An outer certificate containing only printed constants.**

Put \(z=kx\), orient \(e_3=d\), and let \(\mathcal C_r\) have major radius \(32\) and minor radius \(r\). Set \(\Gamma_r=\partial\mathcal C_r\), \(\mathcal G_r=\mathbb R^3\setminus\overline{\mathcal C_r}\), and \(w(z)=W_0(z/k)\). Write
\[
Y_r=((32+r\cos\theta)\cos\phi,(32+r\cos\theta)\sin\phi,r\sin\theta),
\quad \rho=32+r\cos\theta.
\]
The metric is \(dr^2+r^2d\theta^2+\rho^2d\phi^2\);
\(dS_z=r\rho\,d\theta d\phi\), \(\nu=\partial_rY_r\).
Far-field \(L^2\) norms use standard surface measure on \(\mathbb S^2\). Use the sum norm \(\|u\|_{C^1_z}=\sup|u|+\sup|\nabla_zu|\), and
\[
\|h\|_{2,\mathrm{ang}}=\max_{\alpha+\beta\le2}
       \|\partial_\theta^\alpha\partial_\phi^\beta h\|_\infty.
\]
The proof of [the full-fluid certificate](DEEP_FULLFLUID_CERTIFICATE_ADVICE.md), equations (7)–(28), extends uniformly to
\(3799/800\le r\le8\). Here are all constants for that extension:
\[
t_0=1/8,\quad V_c=128\pi^2(8t_0+t_0^2/2),\quad
A_B=1024\pi^2,\quad C_*=2^{18},\quad V_{54}=4\pi54^3/3,
\]
\[
B_0=2C_*,\quad v_0=(2\sqrt{V_{54}})^{-1},\quad
\delta=\min(1/64,v_0/(8B_0)),\quad \eta=\delta/16,
\]
\[
N=\lceil200/\eta\rceil+2,\qquad
a_0=32B_0(v_0/(64B_0))^{2^N},\qquad q=44/50,
\]
\[
C_T=\frac{44^2(44+2)}{50}e^{44^2/6+52},\quad
J=\max\left\{0,\left\lceil
\frac{2}{\log(1/q)}
\log\frac{4C_TB_0}{a_0(1-\sqrt q)^3}\right\rceil\right\},
\]
\[
D_J^2=\frac{e^{104}}{4\pi}\sum_{l=0}^J
 (2l+1)\frac{((2l-1)!!)^2}{50^{2l+2}},\quad
\kappa=\min\{1,a_0/(4D_J)\},\qquad(-1)!!=1,
\]
\[
\boxed{C_D=C_*(1024+\sqrt{V_c})
       [1+\max\{2,2A_BC_*\kappa^{-2}\}].}                 \tag{1}
\]
For the complete outgoing Dirichlet solution, this gives
\[
\|P_rh\|_{C^1_z(\overline{\mathcal G_r\cap B_{55}})}
       \le C_D\|h\|_{2,\mathrm{ang}}.                    \tag{2}
\]

The geometric changes are paid explicitly. In the lift collar,
\(s=r+t>4\), \(\rho=32+s\cos\theta\ge191/8>23\), and
\(|\Delta t|\le s^{-1}+\rho^{-1}<1\). The full toroidal Laplacian in the earlier equation (8) therefore still gives lift bounds
\(E_1\le32T,\ E_0\le\sqrt{V_c}T,\ F_0\le512T\), for \(T=\|h\|_{2,\mathrm{ang}}\).
The collar remains inside \(B_{41}\), strictly inside the unchanged sphere \(44\).
Its normal Jacobian ratio is below two, so the comparison Poincaré constant remains \(2t_0^2<1\). For \(X\) defined below, put \(Q_c=16(X+F_0)\); the barrier
\(b(t)=(32t-64t^2)(Q_c+F_0)\) satisfies
\((-\Delta-1)b\ge92(Q_c+F_0)\).
The clearance-preserving path through minor radius \(16\) still has length below \(200\).

For clarity, the elimination is unchanged: with the explicit lift \(e\),
\(X=\|u-e\|_{L^2(\mathcal G_r\cap B_{54})}\) and
\(H=(1024+\sqrt{V_c})T\), the barrier gives
\(\|u\|_{C^1_z}\le C_*(X+H)\).
When \(X\ge2H\), the harmonic chain and complete outgoing-tail estimate give
\(\|u^\infty_z\|_2\ge\kappa X\).
The exact flux is
\[
\|u^\infty_z\|_2^2
=\Im\int_{\Gamma_r}\bar h\,\partial_\nu u\,dS_z
\le A_BT C_*(X+H).
\]
Thus \(X\le H\max\{2,2A_BC_*\kappa^{-2}\}\), proving (2).
The cutoff \(J\) estimates the entire infinite tail; no physical mode is discarded. No unknown inverse norm enters (1).

**2. The actual outer field and boundary density are paid first.**

For \(s(z)=s_B(z/k)\), the actual boundary load is
\[
h=-e^{i8\sin\theta},\qquad \|h\|_{2,\mathrm{ang}}\le73.
\]
All field norms in this paragraph are on \(\overline{\mathcal G_8\cap B_{55}}\). Set \(S=73C_D,\ Q=1+S,\ U=2+S\). Since \(w=e^{iz_3}+s\),
\[
\|s\|_{C^1_z}\le S,\quad \|w\|_{C^1_z}\le U,\quad
\|\widetilde q_B\|_\infty\le Q,\qquad
\widetilde q_B(z)=\partial_\nu w(z)=q_B(z/k)/k.        \tag{3}
\]
These include fluid-side wall derivatives; \(w=0\) and its tangential derivatives vanish on the complete wall.
Physical area is \(k^{-2}dS_z\), hence
\[
\|q_B\|_\infty\le kQ,\quad
\|q_B\|_{L^2(\partial B)}\le\sqrt{A_B}Q,\quad
\|q_B\|_{L^1(\partial B)}\le A_BQ/k.                   \tag{4}
\]
The original source identity retains this actual density:
\[
w(z)=e^{iz_3}-\int_{\Gamma_8}
\frac{e^{i|z-y|}}{4\pi|z-y|}\widetilde q_B(y)\,dS_y,
\quad
F_B(\omega)=-k^{-1}\int_{\Gamma_8}e^{-i\omega\cdot y}
                   \widetilde q_B(y)\,dS_y.           \tag{5}
\]
Thus \(\|F_B\|_2\le\sqrt{4\pi}A_BQ/k\).
Ordinary far fields satisfy \(s_z^\infty=k s_x^\infty=kF_B/(4\pi)\);
the physical flux is exactly
\[
\frac{k}{16\pi^2}\|F_B\|_2^2
=\Im\int_{\partial B}\overline{(-p)}\,\partial_\nu s_B\,dS_x.
\]
The total field is not treated as outgoing. No \(H^2\) master-observer norm is identified with our \(C^1\) norm.

**3. Real reflection supplies the deep upper bound.**

Use native b0d83d237e1e7fff's coordinates \(r=8e^t\) and
\(f(t,\theta)=\sqrt{\rho}\,w(Y_r(\theta,0))\). Define
\[
L=\log(7/4),\quad T_r=\log(400/237),\quad
d_0=2\sqrt{L^2+1/16},\quad A_R=49(1+1/1296)d_0^2,
\]
\[
\epsilon_R=\tfrac18\min(L-T_r,1/8),\qquad
K_0=2e^{2A_R},\qquad K_\theta=2K_0/\epsilon_R.
\]
With the native angular charts, these bound \(V=V_1-V_2\) and its **field-variable** derivative \(D_\theta^ZV\), uniformly in the source point too.

Every exterior argument needed has
\(0\le t\le T_r\), \(8\le r<14\), \(18<\rho<46\), and \(|z|<46\).
Equation (3), including the gauge derivative, therefore gives
\[
|f|\le E_0:=\sqrt{46}\,U,\qquad
|f_\theta|\le E_\theta:=(14\sqrt{46}+7/\sqrt{18})U.       \tag{6}
\]
The exact native formula is
\[
f^-(t,\theta)=-f(-t,\theta)-\frac1{2i}\int_0^{-t}
 [f(\lambda,\theta)D_\theta^ZV-Vf_\theta(\lambda,\theta)]\,d\lambda.
\]
Here \(P=(t+i\theta,t-i\theta)\), \(Z=(\lambda+i\theta,\lambda-i\theta)\), and \(-T_r\le t\le0\). Both terms are retained. At the wall, \(f=f_\theta=0\) and
\(f_t=8\sqrt{\rho}\,\widetilde q_B\), already bounded by (3); no Cauchy datum is selected freely.

Since \(\rho\ge24\) in the reflected layer,
\[
\boxed{M_R=\max\left\{U,
\frac{E_0+(T_r/2)(E_0K_\theta+E_\theta K_0)}{\sqrt{24}}\right\}}
                                                               \tag{7}
\]
bounds \(|w|\) throughout the real band
\(\mathcal E=\{237/50<\operatorname{dist}(z,\mathrm{core})<9\}\).
For its exterior part use (3). Thus the earlier real enclosure \(M_W\) can be set to \(M_R\). Native b0 supplies the matched solution, PDE and periodic gluing; (6)–(7) quantify its real formula. Native60541c9bdc0832e4 identifies exactly this field at \(a=0\). Its separate wide-strip Cauchy norm \(Q_0\) and distorted inverse \(K_I\) are not inputs to (7).

**4. The exact complex neighborhood is now explicit.**

Let
\[
\mathcal K=\{1899/400\le\operatorname{dist}(z,\mathrm{core})
\le3201/400\},\quad R_0=1/1600.
\]
Every real \(R_0\)-ball centered on \(\mathcal K\) lies in \(\mathcal E\).
The harmonic lift \(e^\tau w(z)\) is bounded there by \(e^{R_0}M_R\).
In its normalized four-dimensional Poisson kernel, complex displacement
\(|Z|\le R_0/8\) gives denominator-before-squaring at least \(47/64\)
and numerator at most \(65/64\). Its modulus is therefore below two.
Consequently
\[
\boxed{\sup_{\operatorname{dist}_{\mathbb C^3}(Z,\mathcal K)<R_0/8}
 |w(Z)|\le M_{\mathbb C}:=2e^{R_0}\max(1,M_R).}          \tag{8}
\]
Extensions agree on overlaps by their real values. This includes every Cartesian ball and every radial disk of width \(R_0/32\) used in the earlier quantitative-margin certificate. The physical complex width is \(R_0/(8k)\).

Coordinate Cauchy estimates, including Euclidean tensor conversion, give
\[
m_j=j!(64/R_0)^jM_{\mathbb C}.
\]
Thus the housing-triple input is explicitly
\[
T_2=1+m_0+r_+m_1+r_+^2m_2,\qquad r_+=3801/800,
\quad B_P=C_DT_2.                                      \tag{9}
\]
For \(3799/800\le r\le r_+\), put \(g_r=w\circ Y_r\) and \(h_c=c_1\Re g_r+c_2\Im g_r+c_3\cos\phi\), with Euclidean \(|c|\). For every complex \(c\), the complete sealed Poisson field \(P_rh_c\) has dimensionless \(C^1\) norm at most \(B_P|c|\), physical normal derivative at most \(kB_P|c|\), and physical sum \(C^1\) norm at most \(\max(1,k)B_P|c|\).
For \(W_0\) itself, \(|\partial_\nu W_0|\le km_1\); on the original wall,
\[
|\partial_\theta q_B|\le k(m_1+8m_2),\qquad \partial_\phi q_B=0.
\]
These are upper bounds only.

The dependency order is explicit boundary load → (1)–(4) → (7) → (8) → (9). Inner \(M_W\), unknown spectral margins and inverse norms never pay the outer estimate.

**Remaining scope.** Shallow phase/trace **lower** enclosures remain independent inputs; (8) establishes no useful Gram margin or affordable physical step by itself. This does not price arbitrary weak loads, the complex distorted \(K_I\), or the radial \(P\Phi\) family. R8 was rejected for its P4 transport gap; no physical \(C^1\) is inferred. No frozen physical parameter is reselected, and no renewal or endpoint is claimed. Independent verification and usefulness of these very large constants remain open.
