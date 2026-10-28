# W8 targeted source/norm author statement

Author_002; RH_MODE = RETHLAS_ONLY. History visibility: this workspace's
task, bound sources, and own native memory only. Author-only, not submitted
for acceptance. This is a component result and a finite unsuccessful
budget attempt, not a proof of the response target.

## Frozen input hypotheses and conventions

Retain the originally selected \(k>0,d\in S^2,p(x)=e^{ikd\cdot x}\) with
coefficient one, finite even \(n\), positive \(h,\delta,a\), nonzero real
finite trigonometric \(T\)-odd profile \(f\), all \(n^2\) routes, rows,
feedback, and source root branch. \(T=\operatorname{diag}(-1,-1,1)\) in the
original frame \(e_3=d\). No selector is rerun. Let
\[
B_0=\{(\sqrt{x_1^2+x_2^2}-32/k)^2+x_3^2<(8/k)^2\},
\quad \Sigma=\partial B_0,\quad C=C_\delta
\]
where \(C_\delta\) has the same core and minor radius \(8/k-\delta\).
The material normal points into fluid. \(B_\lambda\) is the original
outer graph \(y+\lambda f(y)\nu_0(y)\); the physical reference is always
\(B_a\). The inherited source family is \(D_{\rm src}(t)\), \(0\le t\le1\);
\(D_{\rm in}=D_{\rm src}(3/5)\), \(E_0=E_{\rm src}=D_{\rm src}(1)\).
Its complete smooth material and own fluid, geometry and fixed root
interface are inherited only at the W4 scoped boundary in DEPENDENCIES.md.

Use the already fixed smooth cutoff
\(\chi(r)=\widehat\chi((r+\delta)/\delta)\), \(0\le\widehat\chi\le1\),
\(\operatorname{supp}\widehat\chi\Subset(-1/2,1/2)\), equal to one on
\([-1/8,1/8]\). Set
\[
W(y+r\nu_0(y))=\chi(r)f(y)\nu_0(y),\qquad
E_\lambda=\Xi_\lambda(E_0),\qquad 0\le\lambda\le a,
\]
where \(\Xi\) is the autonomous flow, extended by the identity off the
band. The same-witness inputs are \(k\delta<1/2\),
\(a\|f\|_\infty<\delta/256\); they come from AC6's original proof.
Every mouth, rounded lip, hidden fluid component and material wall is
retained. Rounded lips are not assumed to be on a plateau.

For any material \(D\), \(U_D\) is the full sound-soft total field,
\((\Delta+k^2)U_D=0\) in its connected own fluid, with outgoing \(U_D-p\).
An outgoing \(w\) has \(w(r\omega)=e^{ikr}F_w(\omega)/(4\pi r)+O(r^{-2})\).
Its observation consists of the annular field and this entire FF4
coefficient. Set
\[
X=H^2(50/k<|x|<52/k)\oplus H^2(S^2),\quad
Y=H^2(46/k<|x|<54/k)\oplus H^2(S^2),
\]
\[
Y_2=H^2(45.5/k<|x|<54.5/k)\oplus H^2(S^2).
\]
Each Cartesian multiindex through order two occurs once; the sphere norm
is the sum of the squared function, covariant-gradient and
covariant-Hessian norms with ordinary area. Hilbert products conjugate
the first entry. All weak forms below are complex bilinear, without
conjugation; energy tests explicitly insert a conjugate.

Let \(L\ne0\) be the supplied fixed complete leading-source observation,
part of the frozen input. Its inherited source expansion is
\(\operatorname{Obs}(U_{B_0}-U_{D_{\rm src}(t)})
=(1-t)(2\pi/n)^2L+\epsilon_t\).
Let \(S=(2\pi/n)^2\|L\|_X\),
\(\epsilon_1=\operatorname{Obs}(U_{B_0}-U_{E_0})\),
\(V_0=\operatorname{Obs}E^+_{B_0}(q_{B_0}f)\), \(v_0=\|V_0\|_X>0\),
\(b=av_0/S\), and
\(e_{\rm in}=\|\operatorname{Obs}(U_{B_a}-U_{D_{\rm in}})\|_X\).
Here \(E^+_{B_0}\) is the complete outgoing Dirichlet solver and
\(q_{B_0}=\partial_{\nu_0}U_{B_0}\).
The inherited W6 R3 interface is
\[
e_{\rm in}\ge203S/1920,\qquad
\|\epsilon_1\|_Y\le S/32,\qquad 0<b\le33/128.
\]
These are hypotheses at their public R1–R4/native-BLOCKED scope, not
newly accepted facts.

## Complete weak space and the repaired physical moments

Put \(\Omega=B_{45/k}\setminus\overline{E_0}\) and
\(\mathcal V=\{v\in H^1(\Omega;\mathbb C):\operatorname{Tr}_{\partial E_0}v=0\}\).
Zero material extension identifies this with the corresponding ambient
\(H^1\) subspace. With \(M_\lambda=D\Xi_\lambda\), define
\[
j_\lambda=\det M_\lambda,\quad
C_\lambda=j_\lambda M_\lambda^{-1}M_\lambda^{-T},\quad
\mathcal B_\lambda(v,t)=
\int_\Omega(C_\lambda\nabla v\cdot\nabla t-k^2j_\lambda vt)
-\langle\Lambda_{45}^+\operatorname{Tr}v,\operatorname{Tr}t\rangle.
\]
The complete sphere DtN has multipliers
\(k(h_\ell^{(1)})'(45)/h_\ell^{(1)}(45)\), all \(\ell\ge0\).
\(L_p(t)=\langle\partial_rp-\Lambda_{45}^+p,\operatorname{Tr}t\rangle\).
\(\mathcal O\) takes a sphere trace to its complete outgoing extension
observed in \(Y\); when acting on \(\mathcal V\), trace is understood.
Only outgoing differences or corrections are identified with physical
observations. \(u_\lambda=U_{E_\lambda}\circ\Xi_\lambda\) satisfies
\(\mathcal B_\lambda u_\lambda=L_p\).

Let \(x_0=(32/k)e_1\), \(z_1\) be the first positive zero of
\(j_1(z)=(\sin z-z\cos z)/z^2\), and \(K_0=B_{z_1/k}(x_0)\).
Define, with their zero extensions,
\[
\phi_j(x_0+r\omega)=N j_1(kr)\sqrt{3/(4\pi)}\,\omega_j,\quad
N=\left(\int_0^{z_1/k}j_1(kr)^2r^2\,dr\right)^{-1/2}>0.
\]
For the existing fixed endpoint root map \(T_*=T_{u_1}\), with
\(\|DT_*-I\|_\infty<1/2\), set
\[
\sigma_j=(\phi_j/\det DT_*)\circ T_*^{-1},\qquad
m_j(v)=\int_\Omega\sigma_j(x)v(x)\,dx,\qquad j=1,2,3.
\]
These are bounded complex-linear moments on \(\mathcal V\), with no
conjugation; their densities are supported in \(T_*\overline K_0\).
Their right inverse is \(R_j=\phi_j\circ T_*^{-1}\in\mathcal V\).
The source map is the fixed protected radial map stated in the sources,
fixing \(x_0\). PROOF §1 verifies \(m_i(R_j)=\delta_{ij}\) and
\[
\operatorname{dist}(T_*\overline K_0,\operatorname{supp}W)
\ge(29-9\pi)/(4k)>0.
\]
The moments are therefore fixed under the collar pullback.
No inverse on \(\bigcap\ker m_j\) along this collar is assumed or used.

## Author component conclusions

Let \(C_\lambda^H=\Xi_\lambda(C)\), \(\Gamma_\lambda^H=\partial C_\lambda^H\),
\(A_\lambda^H=\Gamma_\lambda^H\cap G_{E_\lambda}\). Extend
\(U_{C_\lambda^H}\) by zero into \(C_\lambda^H\), then pull back; call the
result \(V_\lambda^H\). Put \(s_\lambda=u_\lambda-V_\lambda^H\),
\[
\mathfrak r_\lambda(t)=
\int_{A_0^H}(q_\lambda^H\circ\Xi_\lambda)J_\lambda^H t\,dS,\quad
q_\lambda^H=\partial_{\nu_H}U_{C_\lambda^H},\quad
J_\lambda^H=|\operatorname{cof}M_\lambda\,\nu_{H,0}|.
\]
PROOF derives the complete forcing
\(\mathfrak h_\lambda=\dot{\mathfrak r}_\lambda-\mathcal B'_\lambda s_\lambda\),
its induced finite-cell energy-dual functional, full value and corrected
conormal matching, physical \(A_p\rho_p\) rescaling, and the cap Wronskian.
It also constructs an admissible comparison: retain \(s_0\) inside \(C\)
and use the exact moved-housing exterior Poisson extension of the fixed
old trace \(g_0=\operatorname{Tr}_{\Gamma_0^H}s_0\). This matches values
at every interface and equals \(s_0\) at zero. Its precise residual is
\[
\ell_\lambda(t)=
-D_\lambda^I(s_0,t)
+\int_{A_0^H}
\big[\widetilde q_\lambda-\widetilde q_0+
(\widetilde\Lambda_\lambda-\widetilde\Lambda_0)g_0\big]t\,dS,       \tag{S}
\]
where \(I=\Omega\cap C\), \(D_\lambda^I\) is the volume form with
\(C_\lambda-I_3,j_\lambda-1\) on \(I\),
\(\widetilde q_\lambda=J_\lambda^H(q_\lambda^H\circ\Xi_\lambda)\), and
\(\widetilde\Lambda_\lambda g\) is the physical exterior-housing
Dirichlet-to-conormal map pulled to \(\Gamma_0^H\) with \(J_\lambda^H\).
It is a boundary functional if classical traces are unavailable.
All modes, two-sided fluxes and the single common receiver remain in (S).

These are supporting calculations with explicit remaining field norms,
not a calibrated transfer estimate. No numerical scattering certificate,
uniform complement inverse, or actual obstruction is asserted.

## Target and current scope

Set \(F_\lambda=\operatorname{Obs}(U_{B_\lambda}-U_{E_\lambda})\) and
\(Q_{\rm tail}(\lambda)=\operatorname{Obs}(U_{B_\lambda}-U_{B_a})\).
The target remains
\[
\|F_a-F_0\|_Y\le S/48
\quad\hbox{or a certified }\lambda\le a
\hbox{ with }\|F_\lambda-Q_{\rm tail}(\lambda)\|_X\le e_{\rm in}/2.
\]
Neither has been obtained. Classification: D — NO_NEW_CARRYING_ESTIMATE.
The first open estimate is specified at the concrete source/cut norm
level in FIRST_UNPROVED_ARROW.md. Repairing \(m_j\) is not carrying progress.
