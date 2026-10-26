# W6: the actual passive coefficient and its auxiliary-gap limit

Author-side bounded INTERFACE assessment, 2026-10-26. RH_MODE=RETHLAS_ONLY.
History visibility: the supplied W6 packet, bound local sources, and this role's own native memory. No independent verification was requested or performed. Nothing in this file is an accepted fact or a solution of the remaining-path halving problem.

The proposed incoming-DtN identity has the correct sign and normalization. The finite auxiliary-gap limit follows from the supplied full inverse/collar ingredients after the nonzero-boundary-data step below. The estimates obtained here do **not** pay a second-half comparison at the previously frozen gap.

## 1. Source boundary, hypotheses, and notation

The mathematical inputs are the exact local originals:

* AC6, historical identifier `ac6edaca56e3ddfa`, `input/sources/AC6.md`, SHA-256 `20e70b323da6fa057ad2c598f9c218ea7d424935318fd8576546b48c7645a18c`.
* AFFC, historical identifier `affc6ad13adab66d`, `input/sources/AFFC.md`, SHA-256 `564e8b7342aed0d9816ad4a33cc72e218f1a5336e0ecd9ea7997baa16cdc20b4`.

Both were personally read in full, including their statements and proofs. Bound-source provenance is not a fresh certification of their historical foundations. The present argument uses their explicit full PDE, reciprocity, weak inverse, collar regularity and kernel interfaces. The separately supplied W4/W5 review records establish historical status only: W4 accepted scoped fact `bd62f7fad5a34b2f`; W5 `accepted=false`, `verdict=wrong`. No W5 theorem is imported here. No external-paper theorem is newly imported.

Keep the actual coefficient-one plane, k>0, B0, W0, complete own exteriors, and physical material normal. Put Sigma=partial B0, q=partial_nu W0 on Sigma. In the auxiliary family let

\[
 \Gamma_t=\{x-t\nu(x):x\in\Sigma\},\quad C_t\text{ its inner torus},
 \quad \iota_t(x)=x-t\nu(x),
 \quad g_t=W_0|_{\Gamma_t},\quad h_t=\partial_{\nu_t}W_0|_{\Gamma_t}.
\]

The letter t in this file is **only an auxiliary gap**, not the source-path parameter in W6. Denote the already frozen physical gap by delta_f. Taking t to zero performs no deformation, retuning, or reselection of that frozen instance.

E_t^+ is the complete outgoing Dirichlet solver, Lambda_t^+ its material-normal DtN. If C denotes complex conjugation, define

\[
 E_t^-\phi=C E_t^+ C\phi,\qquad
 \Lambda_t^-\phi=C\Lambda_t^+ C\phi.
 \tag{1}
\]

These are complex-linear incoming operators. In particular Lambda_t^- g is **not** the pointwise conjugate of Lambda_t^+ g. Superscript infinity always means ordinary far field; FF4 is 4pi times it. The observation Obs has the full FF4 H2 sphere term and the original annular H2 norm. Inner products are conjugate-linear in the first slot.

Fix the AC6 point x=y=Y0(theta_*+pi,pi), and write y_t=iota_t(y), J_t=J_t(theta_*+pi). Unless a variable is displayed, g_t and h_t in scalar products below are evaluated at y_t. The quantity q(y) is nonzero by the original phase-point selection.

The full column map, direction, and passive derivative are precisely

\[
 H_{t0}=E_t^+(\Re g_t,\Im g_t,\cos\varphi),\quad c_0=(1,i,0)^T,
 \quad D_t=J_tP_{t,y_t}(\Re g_t,\Im g_t,\cos\varphi)(y_t)^T,
\]
\[
 \mathcal E_t=\|(E_t^+g_t)^\infty\|_{L^2(S^2)}^2>0,
 \qquad
 r_t=\frac{-\Im(c_0^*b(D_t))
       -2k\Re\langle (E_t^+g_t)^\infty,(D_tc_0)^\infty\rangle}
                  {k\mathcal E_t},\qquad
 b(D_t)=4\pi D_t^\infty(-d).
 \tag{2}
\]

This is AC6 S2, equivalently AFFC S5 and proof (4.2)-(4.3). It is the actual derivative of rho at H_t0 in direction D_t. The three-column definition has not been replaced by an independently chosen load. The third component disappears from the particular contractions with c0 because c03=0; it is not deleted from the system.

## 2. Complete kernel, distributional meaning, and flux signs

At any fixed t, the bilinear outgoing Green identity gives symmetric Dirichlet Green kernel G(x,z)=G(z,x). Its material-normal derivative is the Poisson column **per unit physical area**. Its two normal derivatives give the transpose-symmetric distributional kernel of Lambda_t^+; away from the diagonal it is K_z(x) in AFFC. The real hypersingular part is interpreted as the full DtN distribution, not as an unregularized integral of its off-diagonal r^-3 expression.

Set

\[
 B_t=\frac{\Lambda_t^+-\Lambda_t^-}{2i}.
 \tag{3}
\]

Conjugating the complete outgoing problem produces (1), since k and every coefficient and normal are real. Transpose symmetry implies that the L2 physical-area adjoint of Lambda_t^+ is Lambda_t^-. Thus B_t is the Hermitian imaginary part as well as the operator with the coefficientwise imaginary kernel.

For clarity its complete identity, including any potential diagonal term, follows directly from Green's identity. Let u=E_t^+phi, v=E_t^+psi for smooth traces. On the exterior truncated at radius R, the domain normal on the inner wall is -nu_t. The boundary skew identity is therefore

\[
 \langle\phi,\Lambda_t^+\psi\rangle
 -\langle\Lambda_t^+\phi,\psi\rangle
 =\lim_{R\to\infty}\int_{S_R}
 (\bar u\partial_rv-\partial_r\bar u\,v)\,dS
 =2ik\langle u^\infty,v^\infty\rangle.
 \tag{4}
\]

Consequently, if T_t phi=(E_t^+phi)^infinity,

\[
 B_t=kT_t^*T_t,\qquad
 B_t(x,z)=k\int_{S^2}\overline{P_{t,x}^\infty(\omega)}
                          P_{t,z}^\infty(\omega)\,d\omega.
 \tag{5}
\]

This is the complete version of AFFC (1.3). The kernel on the right is smooth jointly in x,z by AFFC (1.5)-(1.6); (4) excludes an extra imaginary distribution supported on the diagonal. Since it is also the imaginary part of a symmetric kernel, it is real and symmetric. None of this makes Lambda_t^+ itself real. For complex g, B_t g need not be real and is not Im(Lambda_t^+g).

The full DtN applied to smooth g has a classical smooth value at y_t. Only the smooth kernel B_t is integrated pointwise below. No singular diagonal K(y_t,y_t) is assigned a value. P_y's singular wall trace is irrelevant to its smooth separated annulus/far-field observations.

## 3. The exact same-field identity

The continuation and actual total field satisfy

\[
 W_0=U_{C_t}+E_t^+g_t,\qquad q_{C_t}=h_t-\Lambda_t^+g_t.
 \tag{6}
\]

Indeed their difference is outgoing with trace g_t, so complete uniqueness identifies it. The plane-wave test in AFFC (1.5), or AC6 (2.12), at omega=-d is the original physical plane p. Hence

\[
 4\pi P_{t,y_t}^\infty(-d)=q_{C_t}(y_t),
 \quad D_tc_0=J_tg_t(y_t)P_{t,y_t},
 \quad c_0^*b(D_t)=J_t\overline{g_t(y_t)}q_{C_t}(y_t).
 \tag{7}
\]

The conjugation in the last identity is forced by c0*: its row contraction is Re g-i Im g. In contrast Dc0 uses g, not bar g.

Use the real symmetric kernel in (5), with physical dS_z, to compute

\[
\begin{split}
 k\langle (E_t^+g_t)^\infty,P_{t,y_t}^\infty\rangle
 &=\int_{\Gamma_t}\overline{g_t(z)}B_t(z,y_t)\,dS_z
 =\overline{(B_tg_t)(y_t)},\\
 2k\Re\langle (E_t^+g_t)^\infty,(D_tc_0)^\infty\rangle
 &=2J_t\Re\{\overline{g_t(y_t)}(B_tg_t)(y_t)\}.
\end{split}\tag{8}
\]

Substituting (6)-(8) in (2) and using Lambda_t^-=Lambda_t^+-2i B_t gives

\[
 \boxed{r_t=
 \frac{J_t\{\Im[\overline{g_t(y_t)}(\Lambda_t^-g_t)(y_t)]
                 -\Im[\overline{g_t(y_t)}h_t(y_t)]\}}
 {k\|(E_t^+g_t)^\infty\|_{L^2}^2}.}
 \tag{9}
\]

This holds at the same frozen gap delta_f without any new smallness condition, whenever the original objects in (2) are defined. It is an identity, not yet a small or sign-definite estimate.

There is precisely one J_t, from the coordinate quadrature row. The column itself is per physical area. Pulling an integral to Sigma introduces dS_Gamma=(J_t/J0)dS_Sigma, not another factor at a point column. The numerator in (9) uses the physical scalar normal, without a surface determinant. If the denominator is written using FF4 instead, (9) becomes 16pi^2 J_t times the displayed bracket divided by k||FF4(E_t g_t)||_L2^2. There is no 4pi factor left in (7)'s load.

An independent algebraic sign check uses the same physical fields. Allow the point y to run over the wall and denote the associated derivative by r_t(y). Linearity of the derivative in D and the physical-area Poisson formula give

\[
 \int_{\Gamma_t}\frac{r_t(y)}{J_t(y)}\,dS_y
 =D\rho(H_{t0})[H_{t0}]=-1,
 \tag{10}
\]

because rho((1+a)H_t0)=1/(1+a) near a=0. In (9), the W0 term integrates to zero: apply the real Helmholtz flux identity to the shell between Gamma_t and Sigma, where W0=0 on Sigma. Also
Im<g,Lambda^-g>=-k||T_tg||^2 by (4)-(5). Thus (9) gives exactly (10). The outgoing-only version would give +1 and is false. Formula (10) is a mean identity, not the sign of r_t at the selected point.

## 4. Moving DtN with nonzero boundary data: the missing regularity step

This step is derived from AC6 (2.1)-(2.6) and §§5.1-5.4, rather than assuming that a fixed-domain DtN bound is uniform as t varies.

Work on Omega=B_(45/k) minus closure(B0) with V the zero-inner-trace H1 space. Use the real parallel map Psi_t of AC6 (2.1), identity near S45, and the full pulled weak operator

\[
 A_t(u,v)=\int_\Omega(M_t\nabla u\cdot\nabla\bar v-k^2j_tu\bar v)
             -\langle\Lambda_{45}^+\operatorname{Tr}u,\operatorname{Tr}v\rangle.
 \tag{11}
\]

All outgoing Hankel multipliers are retained. On an auxiliary interval 0<=t<=t_bar within the AC6 coefficient/collar neighborhood, choose the following **ingredient bounds**, using fixed equivalent chart norms. They are not names for the desired DtN error:

* K=2 kappa0 bounds ||A_t^-1||, by kappa0||A_t-A0||<=1/2.
* a_* bounds the extended weak form H1(Omega) to V*; a_1 t bounds its difference. These come from the determinant/inverse matrix formulas and the fixed sphere trace term.
* ell_* bounds ||L_t u||_H2 by ell_*||u||_H4 on the needed collar; ell_1 t bounds ||(L_t-L0)u||_H2. Finite Leibniz sums of the W3,infinity coefficient bounds in AC6 (2.4)-(2.5) give both.
* C_reg is the uniform zero-trace H4 collar estimate in AC6 (2.4), using sufficiently many fixed nested collars. For multiple applications take the maximum of their finitely many constants.
* Choose a fixed real collar lift R phi=chi_lift(r)phi(y), extended by zero before S45. It has trace phi and bounds R_1:H4(Sigma)->H1(Omega), R_4:H4(Sigma)->H4(Omega). Product and chart derivatives through order four bound these constants explicitly from the fixed collar and cutoff.
* C_tr bounds the normal trace H4 to C1(Sigma), via H^(5/2)(Sigma) and the stated two-dimensional embedding. C_obs is AC6 §5.3's full outgoing sphere observation bound from H1(Omega) to Y_plus.

Here ell_* and ell_1 concern differential coefficients; a_* and a_1 concern weak forms, including the fixed trace operator. In their difference the outer DtN cancels. Enlarging these finite ingredient bounds does not impose a new physical restriction. Their numerical values are not provided by the bound source packet.

For fixed phi in H4(Sigma), pull E_t^+(phi composed iota_t^-1) to Omega and call it u_t. The exact construction is

\[
 u_t=R\phi+v_t,\qquad v_t=-A_t^{-1}(A_tR\phi),\qquad v_t\in V.
 \tag{12}
\]

The lift is not a physical load choice: it is a representation of the prescribed Dirichlet solution. Put

\[
 B_1=(1+Ka_*)R_1,\quad
 B_4=R_4+C_{\rm reg}(\ell_*R_4+Ka_*R_1),
\]
\[
 D_1=Ka_1B_1,\qquad
 D_4=C_{\rm reg}(\ell_1B_4+D_1).
 \tag{13}
\]

Then ||u_t||_H1<=B1||phi||_H4, and ||u_t||_H4 on an outer nested collar <=B4||phi||_H4. Indeed L_t v_t=-L_t R phi and the weak inverse bounds v_t. The difference w=u_t-u0 has zero trace and obeys

\[
 A_tw=-(A_t-A_0)u_0,\qquad L_tw=-(L_t-L_0)u_0.
\]

First the weak identity gives ||w||_H1<=D1 t||phi||_H4. The second identity and the next collar estimate give ||w||_H4<=D4 t||phi||_H4. This proves strong convergence; it is not inferred just from H1 convergence.

At a parallel wall the physical unit normal equals nu0, F_t nu0=nu0 and F_t^-1 nu0=nu0. Thus even for **nonzero trace**,

\[
 (\partial_{\nu_t}E_t^+\phi_t)\circ\iota_t
 =\nu_0\cdot F_t^{-T}\nabla u_t=\partial_{\nu_0}u_t.
 \tag{14}
\]

A general graph with nonzero trace would require the tangential terms; the zero-trace normal identity alone would not justify this step. Define pulled DtN maps \widehat Lambda_t phi=(Lambda_t(phi composed iota_t^-1)) composed iota_t. Equations (13)-(14) prove

\[
 \|\widehat\Lambda_t^\pm\phi\|_{C^1}\le C_{\Lambda0}\|\phi\|_{H^4},
 \quad
 \|(\widehat\Lambda_t^\pm-\Lambda_0^\pm)\phi\|_{C^1}
       \le C_{\Lambda1}t\|\phi\|_{H^4},
 \quad C_{\Lambda0}=C_{tr}B_4,\ C_{\Lambda1}=C_{tr}D_4.
 \tag{15}
\]

Incoming estimates have the same constants because conjugation is an isometry and changes the full outgoing sphere operator to the incoming one. This is the same-domain conjugate problem at S45, not an inference about any separate endpoint incoming56 problem.

Likewise the observation maps satisfy uniform and difference bounds with constants

\[
 C_{O0}=C_{obs}B_1,\qquad C_{O1}=C_{obs}D_1.
 \tag{16}
\]

The derivation uses fixed smooth geometry and the complete inverse only. It does not assert that the postulated small interval has any newly desired accuracy at delta_f.

## 5. Taylor cancellation and an explicit finite-error budget

All boundary functions in this section are pulled to Sigma. Let

\[
 a=\partial_\nu^2 W_0|_\Sigma,\qquad H=\operatorname{div}\nu_0|_\Sigma.
\]

H is the sum of principal curvatures in the convention Delta=partial_r^2+H partial_r+Delta_Sigma at r=0. If 'mean curvature' is defined as their average, H here is twice that average. Since W0 has identically zero boundary trace, the Helmholtz equation gives

\[
 a=-Hq.\tag{17}
\]

Let Q=||q||_infinity, Q4=||q||_H4, A=||a||_infinity. On the fixed closed analytic collar set M_2,4=sup||partial_r^2 W0(Y0+r nu0)||_H4 and M_3,0=sup||partial_r^3 W0(Y0+r nu0)||_infinity. These are finite **actual continuation-field derivative inputs**, not DtN-error norms. Their finiteness is supplied by the analytic collar; their numerical values require that field's bounds. Set G4=M_2,4/2 and G0=(sup||partial_r^2W0||_infinity)/2. Taylor integration yields

\[
 g_t=-tq+\tfrac12t^2a+e_g,\quad |e_g|\le M_{3,0}t^3/6,
 \quad h_t=q-ta+e_h,\quad |e_h|\le M_{3,0}t^2/2,
\]
\[
 \|g_t/t+q\|_{H^4}\le G_4t,\qquad
 \|g_t/t+q\|_\infty\le G_0t.
 \tag{18}
\]

Because a=-Hq with H real, the product of (-tq+t^2a/2) conjugated and (q-ta) is real. In particular the t and t^2 terms are -t|q|^2 and -(3/2)t^2H|q|^2. The remaining products give

\[
 |\Im(\overline{g_t}h_t)|\le C_{gh}t^3,\qquad
 C_{gh}=M_{3,0}\left(\frac{2Q}{3}+\frac{5t_{bar}A}{12}\right)
                        +\frac{t_{bar}^2M_{3,0}^2}{12}.
 \tag{19}
\]

No claim of exact zero at each point is made.

Define

\[
 V_q=\operatorname{Obs}E_0^+q,\quad F_q=(E_0^+q)^\infty,
 \quad E_q=\|F_q\|_{L^2}^2>0,\quad
 T_0=\Im\{\overline{q(y)}(\Lambda_0^-q)(y)\},\quad N_0=J_0T_0.
 \tag{20}
\]

Positivity of E_q is qualitative but exact: if the full outgoing far field vanished, every outgoing spherical-harmonic coefficient outside S45 would vanish, hence the solution would vanish there and, by unique continuation, on its connected exterior. Its trace q would be zero, contradicting AC6 §1. This supplies no numerical lower bound for E_q.

For explicit constants put

\[
 C_\lambda=C_{\Lambda1}Q_4+C_{\Lambda0}G_4,\quad
 C_U=C_{O1}Q_4+C_{O0}G_4,\quad C_F=C_U/(4\pi),
\]
\[
 C_E=(2\sqrt{E_q}+t_{bar}C_F)C_F,\quad
 C_{prod}=G_0 C_{\Lambda0}Q_4+(Q+t_{bar}G_0)C_\lambda.
 \tag{21}
\]

Equations (15)-(18) give

\[
 \|\widehat\Lambda_t^- (g_t/t)+\Lambda_0^-q\|_\infty\le C_\lambda t,
\quad
 \|\operatorname{Obs}E_t^+(g_t/t)+V_q\|_{Y_+}\le C_Ut,
\]
\[
 \left|\mathcal E_t/t^2-E_q\right|\le C_Et,\quad
 \left|t^{-2}\Im(\overline{g_t}\Lambda_t^-g_t)-T_0\right|\le C_{prod}t.
 \tag{22}
\]

Here the notation E_t(g_t/t) means the actual physical trace divided by t. The pulled estimates specify precisely how different walls are compared. The factor 1/(4pi) in C_F is essential: Y_plus contains FF4, whereas E_q is ordinary L2 radiation energy.

At the selected theta put J_* = sup_(0<=t<=t_bar) J_t and choose
J_1=R0+2a0+2t_bar, so |J_t-J0|<=J1 t. These follow directly from J_t=(a0-t)(R0+(a0-t)cos(theta_*+pi)). Define

\[
 C_N=J_1|T_0|+J_* (C_{prod}+C_{gh}),\qquad
 t_{rad}=\min\{t_{bar},E_q/(2C_E)\},
 \tag{23}
\]

with the second entry omitted if C_E=0. For 0<t<=t_rad the normalized denominator is at least E_q/2. Thus (9) proves

\[
 r_0=\frac{J_0\Im[\overline{q(y)}(\Lambda_0^-q)(y)]}{kE_q},
 \quad |r_t-r_0|\le C_rt,
 \quad C_r=\frac{2C_N}{kE_q}+\frac{2|N_0|C_E}{kE_q^2}.
 \tag{24}
\]

This is the proposed finite limit with a derivation of its finite constants. AC6's statement that it provides no uniform r_t bound is a statement about what that source proved; it is not a claim that r_t must diverge. Equation (24) adds an author derivation within the inherited analytic interface.

The new radius t_rad is not part of the old selection predicates. In particular, neither t_rad>=delta_f nor C_r delta_f being small has been established. The constants in (13), (19), (21)-(24) reduce the error to actual inverse/coefficient/collar/field inputs; they are not a paid numerical estimate for this frozen instance.

## 6. Full leading field, parity, and signed Gram

Write mathcal L_t=Obs L_t, retaining both terms in AC6 S2. Let kappa_t=Obs P_(t,y_t), and let C_P be AC6 (2.14)'s actual full Y_plus moving-column constant. Put K0=||kappa0||_Yplus and K_*=K0+C_P t_bar. Direct subtraction of the atomic terms gives the bound

\[
 C_{atom}=J_*[G_0K_*+QC_P]+J_1QK_0.
\]

Using (22),(24), for 0<t<=t_rad,

\[
 \mathcal L_0=-J_0q(y)\kappa_0-r_0V_q,\qquad
 \|\mathcal L_t/t-\mathcal L_0\|_{Y_+}\le C_Lt,
\]
\[
 C_L=C_{atom}+(|r_0|+t_{bar}C_r)C_U+C_r\|V_q\|_{Y_+}.
 \tag{25}
\]

The half-turn T is unitary in precisely the given H2 norms, as checked in AC6 §3. q, g_t and E_tg_t are even. Hence

\[
 \mathcal L_0^-=Z_0=-J_0q(y)(\kappa_0-T\kappa_0)/2,
\quad
 U_+=\mathcal L_0^+=-J_0q(y)(\kappa_0+T\kappa_0)/2-r_0V_q.
 \tag{26}
\]

Here U_+ is an observation vector. Set z0=||Z0||_X, e0=||U_+||_X, v0=||V0||_X and G0=(Z0,V0)_R. In this section G0 is a scalar full-X pairing, not AFFC's three-column radiation Gram matrix. AC6's profile choice yields G0>=7z0^2/8 and 7z0/8<=v0<=9z0/8.

The signed even Gram is exactly

\[
 e_0^2=J_0^2|q(y)|^2\|\kappa_0^+\|_X^2+r_0^2\|V_q\|_X^2
           +2J_0r_0\Re\{\overline{q(y)}\langle\kappa_0^+,V_q\rangle_X\},
 \quad \kappa_0^+=(\kappa_0+T\kappa_0)/2.
 \tag{27}
\]

At finite t replace -J0 q by J_t g_t and -r0 Vq by r_t Obs E_tg_t. In particular the finite-t cross term is
2r_t Re< J_t g_t kappa_t^+, Obs E_tg_t >_X. A large passive summand is not a lower bound for the sum.

Both even observations are nonzero. For example, if the finite-t even field vanished on the annulus, unique continuation would make it zero throughout G_Ct. On wall patches away from y_t and Ty_t its trace is r_t g_t. Nonzero analytic g_t forces r_t=0, after which the nonzero point-column coefficient and AFFC (1.2)'s conormal singularity contradict vanishing. The same argument for the limiting field uses q and r0. This is qualitative strict positivity A_+>0 and e0>0, without a usable size bound.

It follows that the auxiliary angle has the finite limit

\[
 \eta_0=\frac{G_0}{v_0\sqrt{e_0^2+z_0^2}}\in(0,1),\qquad
 |\eta_t-\eta_0|\le\frac{2C_Lt}{\|\mathcal L_0\|_X}.
 \tag{28}
\]

The normalized-vector inequality used here is
||u/||u||-v/||v||||<=2||u-v||/||v|| for nonzero u,v. Nonzero odd part supplies the required nonzero vectors on the original small-gap range. At the actual frozen gap one also has eta_f<1 by the finite-t even argument, but no quantitative separation from one and no eta_f<=1/2 follows.

Here is a finite-error **conditional** Gram test, preserving signs. Let epsilon_+=C_L t, epsilon_-=C_Z t, where C_Z is the original odd estimate AC6 (3.1). Define

\[
 \mathfrak T_0=v_0^2(e_0^2+z_0^2)-4G_0^2,
\]
\[
 \mathcal B(t)=v_0^2[(2e_0+\epsilon_+)\epsilon_+
                      +(2z_0+\epsilon_-)\epsilon_-]
                 +4(2|G_0|+v_0\epsilon_-)v_0\epsilon_-.
 \tag{29}
\]

For t<=t_rad, writing A_+(t)=||mathcal L_t^+||_X^2, A_-(t)=||mathcal L_t^-||_X^2 and G(t)=(mathcal L_t^-,V0)_R, direct difference-of-squares estimates prove

\[
 \left|\frac{[A_+(t)+A_-(t)]v_0^2-4G(t)^2}{t^2}
                   -\mathfrak T_0\right|\le\mathcal B(t).
 \tag{30}
\]

Thus t<=t_rad **and** mathfrak T0>=mathcal B(t) would certify eta_t<=1/2. Neither premise has been paid at delta_f, and even mathfrak T0>=0 is unknown. Equations (27)-(30) are a checkable conditional interface, not a second-half theorem or a newly paid comparison. No necessity of eta<=1/2 is asserted.

## 7. Original selector audit and the first open arrow

AC6 §§1-4 select theta_* from actual q; f once from the two-lobe approximation; then delta so that the phase conditions, geometry/continuation conditions, and
||mathcal L_delta^-/delta-Z0||_Yplus<=z0/8 hold. This last inequality pays a positive pairing with V0. AC6 §4 explicitly removes the passive term only from that pairing, not from L or its norm. AC6 §8 then fixes n,h using source and physical-transfer error predicates involving the already frozen L and eta. Those subsequent selectors do not bound the even Gram or make the gap smaller.

The source copies contain an existentially frozen selection, with exact geometric formulas and predicates, but no evaluated q, theta_*, polynomial coefficients, numerical delta, E_q, selected-point r0, signed (27), or relative constants establishing (29). The reading ledger distinguishes the original sources read in full from W4 metadata and W5 candidate tables. No absent numerical witness has been invented, and no claim is made that none exists outside the allowed packet.

The exact identity (9) is valid at delta_f. The limit (24)-(28) is valid on an auxiliary interval. A numerical/rigorous lower bound on E_q, the derived error bounds and their radii, and especially the signed even observation (27), have not been supplied as actual quantitative data. Their finiteness does not imply the needed comparison. The original phase and odd-part tolerance do not impose an arbitrary new tolerance for the full limit.

For this probe the **one first open arrow** is

\[
 \boxed{\text{the original frozen AC6 selection predicates}
 \quad\Longrightarrow\quad
 [A_+(\delta_f)+A_-(\delta_f)]\,v_0^2-4G(\delta_f)^2\ge0.}
 \tag{31}
\]

This is the particular eta<=1/2 comparison route. A negative or unpaid value of (31) does not refute actual remaining-path halving: the root may use a different signed residual comparison. This role does not derive or assume the W5 conditional half theorem, estimate its actual b/error correlation, or choose a source endpoint. In particular it does not certify m(eta,b)>0, the actual signed secant, a second-half endpoint, or that endpoint's reentry data.

## 8. Final scoped proposition and reproducibility

Under the fixed AC6/AFFC full-operator and analytic-collar hypotheses stated in §1, with the original material-normal, physical-area and ordinary-far-field conventions, the actual passive derivative (2) obeys the same-field identity (9). The auxiliary family obeys the finite limit (24), full observation limit (25), and odd limit (26); their finite-error bounds and new denominator radius are given in (13)-(25). Equations (28)-(30) state their conditional quantitative consequences. None asserts the frozen comparison (31).

To reproduce the derivation, read AC6 S2-S6 and §§1-5,8 and AFFC's complete S definitions and §§1,3,4. Check the two source hashes against BOUND_SOURCE_INDEX.json. Reproduce (7)-(9) with c0* in the load and c0 in the field; test the mean -1 in (10). For the limit, use the fixed nonzero-trace lift (12), the full weak difference and collar equations, the unchanged parallel normal (14), and Taylor cancellation (17)-(19). Carry ordinary far-field energy, not the X Gram, in (20)-(24); retain the full X signed cross term in (27). No PDE discretization, numerical evidence, external retrieval, verifier, or formal proof is part of this assessment.

Scope limitation: these are complete author analytic derivations inside the inherited source interface, awaiting any independent audit arranged by root. Historical source existence/native-registration limitations are unchanged. The frozen second-half margin is still unproved. The bounded task ends here.
