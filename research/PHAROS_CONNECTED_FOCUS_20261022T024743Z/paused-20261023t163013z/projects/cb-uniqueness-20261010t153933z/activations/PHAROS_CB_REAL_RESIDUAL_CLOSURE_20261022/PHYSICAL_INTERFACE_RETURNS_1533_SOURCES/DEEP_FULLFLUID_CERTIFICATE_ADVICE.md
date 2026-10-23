**ADVICE_ONLY — sub86, same native home — 2026-10-23.**

There is an explicit real-frequency certificate for the full-fluid norm required by (12) of [DEEP_QUANTITATIVE_MARGIN_ADVICE.md](DEEP_QUANTITATIVE_MARGIN_ADVICE.md). The bound below depends on an independently supplied upper enclosure for the actual continued boundary field and on the printed torus geometry. Its right-hand side contains **no unknown sealed-housing inverse norm, minimum radiation eigenvalue, or supremum of unknown Poisson fields**.

An explicit boundary lift and a narrow-collar barrier first bound the gradient in terms of the field's \(L^2\) size. A finite harmonic-ball chain bounds radiation from below when that size is large; the exact outgoing flux identity bounds radiation from above by boundary work. Combining them eliminates the unknown size. The constants are deliberately very large. This is a symbolic certificate, not an evaluated useful price, a native fact, or a certificate for either \(K_I\) or the joint radial \(P\Phi\) family. The [COMPLETE direct ledger](DEEP_FULLFLUID_CERTIFICATE_COMPLETE_DIRECT_LEDGER.md) specifies the actual reads.

**1. Fixed object, scaling, and exact output.**

Keep the preassigned \(k,d\), coefficient-one incident plane, original continued \(W_0\), exact ac6 Fourier profile, source convention, and declared deep radius window. No radius is selected here. Write
\[
 r=kb,\quad r_-=\frac{3799}{800},\quad r_+=\frac{3801}{800},
 \qquad r_-<r<r_+,
\]
\[
 Y_r(\theta,\phi)=((32+r\cos\theta)\cos\phi,
 (32+r\cos\theta)\sin\phi,r\sin\theta),\quad
 \mathcal C_r=kC_b,\quad
 \mathcal G_r=\mathbb R^3\setminus\overline{\mathcal C_r}.
 \tag{1}
\]
Let \(\Omega_R=\mathcal G_r\cap B_R\), \(w(z)=W_0(z/k)\), and
\[
 g_r=w\circ Y_r,\quad
 h_c=c_1\Re g_r+c_2\Im g_r+c_3\cos\phi,\quad
 u_c(z)=P_b[h_c](z/k),\qquad c\in\mathbb C^3.                    \tag{2}
\]
Here \(P_b\) is the **complete** outgoing Dirichlet solver on the actual sealed exterior. Thus \((\Delta_z+1)u_c=0\) on all \(\mathcal G_r\). It is not a projection, a reduced cavity inverse, or the Poisson map of the drilled material.

Use \(\|u\|_{C^1_z}=\sup|u|+\sup|\nabla_z u|\), including the fluid-side boundary limit. Formula (29) supplies
\[
 \boxed{\ \|u_c\|_{C^1_z(\overline{\Omega_{54}})}
                  \le B_P^{\rm cert}|c|.\ }                  \tag{3}
\]
A stronger bound on \(\overline{\Omega_{55}}\) is proved. The additional radii are auxiliary real observation regions; no physical wall, source, or radius window changes.

**2. Pay the actual boundary trace before solving the sealed problem.**

An admissible independent input is an upper enclosure \(M_W\) for the actual stationary field on
\[
 \mathcal K=\{1899/400\le\operatorname{dist}(z,\text{core circle})
                              \le3201/400\}.                   \tag{4}
\]
Stationary continuation gives this real domain. Its explicit reflection formula, exterior-field bounds, and finite chain rules are one way of furnishing \(M_W\). Phase positivity is not an upper enclosure. No numerical \(M_W\) table is declared evaluated.

Here is a concrete conversion to the boundary norm used below:
\[
 R_0=1/1600,\quad M=2e^{R_0}\max(1,M_W),\qquad
 m_j=j!\left(\frac{64}{R_0}\right)^jM\quad(j=0,1,2),
\]
\[
 \boxed{\ T_2=1+m_0+r_+m_1+r_+^2m_2.\ }                       \tag{5}
\]
Every real \(R_0\)-ball centered on a housing in (1) lies in (4). The harmonic lift \(e^t w(z)\), its four-dimensional Poisson formula, and Cauchy circles give \(|D_z^j w|\le m_j\) through order two. The factors \(64^j\) pay the coordinate-to-Euclidean tensor conversion. This is the real-ball construction of the previous advice; no complex shape inverse is used.

Stationary axisymmetry gives \(\partial_\phi g_r=0\). Since
\[
 |\partial_\theta Y_r|=|\partial_\theta^2Y_r|=r,\qquad
 |\partial_\theta^2g_r|\le r^2m_2+rm_1,
\]
for every \(|c|=1\),
\[
 \max_{\alpha+\beta\le2}
 |\partial_\theta^\alpha\partial_\phi^\beta h_c|\le T_2.        \tag{6}
\]
For complex coefficients, apply Cauchy–Schwarz to
\((\Re Dg_r,\Im Dg_r)\), whose Euclidean length is \(|Dg_r|\), and then include the third component. Thus (6) neither restricts coefficients to be real nor discards column three. Sharper independently paid bounds for these same traces may replace (5).

**3. Explicit lift and its entire bill.**

Temporarily take any smooth complex trace \(h\) obeying (6) with bound \(T\). The proof will apply to every such trace. In the exterior normal collar put
\[
 z=Y_{r+t}(\theta,\phi),\quad 0\le t\le t_0:=1/8,\qquad
 \chi(t)=(1-8t)^3_+,\qquad e(z)=\chi(t)h(\theta,\phi).           \tag{7}
\]
Set \(e=0\) outside this collar. It is \(C^2\) across \(t=t_0\), which suffices below. This auxiliary lift changes no physical construction cutoff.

For \(s=r+t\), \(\rho=32+s\cos\theta\), the full Laplacian is
\[
 \Delta e=\chi''h+
 (s^{-1}+\rho^{-1}\cos\theta)\chi'h+
 \frac{\chi}{s^2}h_{\theta\theta}
 -\frac{\chi\sin\theta}{s\rho}h_\theta
 +\frac{\chi}{\rho^2}h_{\phi\phi}.                              \tag{8}
\]
Here \(s>4,\rho>27\), and
\[
 |\Delta t|\le s^{-1}+\rho^{-1}<1,\qquad
 |\chi|\le1,\quad|\chi'|\le24,\quad|\chi''|\le384.               \tag{9}
\]
The collar volume is at most
\[
 V_{\rm col}=128\pi^2(r_+t_0+t_0^2/2).
\]
Consequently
\[
 E_1:=\|e\|_{C^1_z}\le32T,\quad
 E_0:=\|e\|_{L^2}\le\sqrt{V_{\rm col}}T,\quad
 F_0:=\|(\Delta+1)e\|_\infty\le512T.
\]
Use the paid number
\[
 \boxed{\ H=(1024+\sqrt{V_{\rm col}})T.\ }                     \tag{10}
\]
It dominates \(E_1+E_0+F_0\). No unknown elliptic-regularity or resolvent constant is hidden here.

**4. Full-fluid \(C^1\) control in terms of an \(L^2\) size, without a spectral constant.**

For the actual dimensionless outgoing \(u=P_rh\), set
\[
 v=u-e,\qquad X=\|v\|_{L^2(\Omega_{54})}.                       \tag{11}
\]
Then \(v=0\) on the entire torus and \((\Delta+1)v=f\), with
\(f=-(\Delta+1)e\), \(|f|\le F_0\). The proof variable \(X\) will be eliminated.

Extend \(v\) by zero into \(\mathcal C_r\). Its zero trace implies that \(|v|^2\) has zero value and first normal derivative at the wall. Its distributional Laplacian therefore has no adverse boundary measure, and
\[
 \Delta|v|^2\ge-3|v|^2-F_0^2.                                \tag{12}
\]
Thus
\[
 e^{\sqrt3\,\tau}(|v(z)|^2+F_0^2/3)                           \tag{13}
\]
is subharmonic in four real variables throughout \(B_{57}\times\mathbb R\), including the zero-extended material. Its unit-ball mean-value inequality, at \(|z|\le56\), gives
\[
 |v(z)|^2\le\frac{4e^{\sqrt3}}{\pi^2}
                    \|v\|_{L^2(B_{57})}^2
                       +\frac{e^{\sqrt3}}3F_0^2.              \tag{14}
\]

The enlarged \(L^2\) region is paid using **every outgoing mode**. For real \(R>0\),
\[
 R^2|h_l^{(1)}(R)|^2
 =\sum_{j=0}^l
 \frac{(2j)!(l+j)!}{2^{2j}(j!)^2(l-j)!}\,R^{-2j}.              \tag{15}
\]
All coefficients are nonnegative, so each left side is nonincreasing. This is the spherical squares identity [NIST DLMF 10.49.17–18](https://dlmf.nist.gov/10.49#E17). Parseval for the complete outgoing expansion makes
\(\int_{S^2}|u(R\omega)|^2R^2d\omega\) nonincreasing for \(R\ge44\). The lift is supported inside \(B_{37}\), so
\[
 \|v\|_{L^2(B_{57})}^2\le(1+3/10)X^2<4X^2.                  \tag{16}
\]
Here \(\int_{54}^{57}\) of the nonincreasing radial density is at most \(3/10\) of \(\int_{44}^{54}\). In particular,
\[
 \sup_{\overline{\Omega_{56}}}|v|
                     \le Q:=16(X+F_0).                       \tag{17}
\]

Kato's inequality gives \((-\Delta-1)|v|\le F_0\); it follows by differentiating \(\sqrt{|v|^2+\epsilon^2}\) and taking the limit. On the full collar \(0<t<1/8\), compare with
\[
 b(t)=(32t-64t^2)(Q+F_0).
\]
It has \(b(0)=0\), \(b(1/8)=3(Q+F_0)\ge Q\), and (9) gives
\[
 (-\Delta-1)b\ge92(Q+F_0)\ge F_0.                             \tag{18}
\]
Comparison for \(-\Delta-1\) is valid on this narrow collar: its volume density changes by a factor below two, and the normal Poincaré inequality gives
\(\int|\psi|^2\le2t_0^2\int|\nabla\psi|^2<\int|\nabla\psi|^2\)
for zero-boundary tests. Therefore
\[
 |v(z)|\le32\,\operatorname{dist}(z,\Gamma_r)(Q+F_0)
                    \quad(0<t<1/8).                         \tag{19}
\]

On a fluid Euclidean ball of radius \(a\le1\), the Laplace Poisson formula and Green potential for \(\Delta v=f-v\) give at its center
\[
 |\nabla v|\le\frac8a\sup_{B_a}|v|+8aF_0.                     \tag{20}
\]
Indeed the differentiated Poisson kernel costs at most \(3/a\), and the integrated absolute gradient of the ball Green kernel at its center is at most \(a\); the displayed constants are larger. For distance \(d<1/64\) to the wall, use \(a=d/2\) and (19) on the ball. For \(d\ge1/64\), use \(a=1/128\) and (17). Throughout \(|z|\le55\), including the fluid boundary limit, these bounds are at most \(4096(Q+F_0)\).

The lift bill now gives an entirely numerical estimate:
\[
 \boxed{\ \|u\|_{C^1_z(\overline{\Omega_{55}})}
                   \le C_*(X+H),\qquad C_*=2^{18}.\ }        \tag{21}
\]
Actual solution smoothness justifies the calculations; qualitative existence comes from the whole outgoing problem. No inverse norm was used in (21).

**5. A predetermined radiation lower bound when \(X\) is large.**

If \(X<2H\), (21) already bounds the field. Otherwise
\(\|u\|_{L^2(\Omega_{54})}\ge X-E_0\ge X/2\).
The zero-trace case is trivial by outgoing uniqueness; hence normalization below is used only when \(X>0\).
For \(\widetilde u=u/X\), some point of \(\overline{\Omega_{54}}\) therefore has modulus at least
\[
 \nu=\frac1{2\sqrt V},\qquad V=\frac{4\pi}{3}54^3,\qquad
 \|\widetilde u\|_{C^1_z(\overline{\Omega_{55}})}
                    \le B_0:=2C_*.                           \tag{22}
\]
Fix, before inspecting any field or coefficient vector,
\[
 \delta=\min(1/64,\nu/(8B_0)),\quad \eta=\delta/16,\quad
 N=\lceil200/\eta\rceil+2,\qquad
 a_*=32B_0\left(\frac{\nu}{64B_0}\right)^{2^N}.                \tag{23}
\]
If the point is within \(2\delta\) of the torus, move along the exterior normal to distance \(4\delta\). The loss is at most \(4B_0\delta\le\nu/2\). Otherwise keep it. The resulting seed has modulus at least \(\nu/2\) and clearance at least \(2\delta\).

An explicit fluid path of length less than 200 reaches \(|z|=51\), retains this clearance, and stays inside \(B_{54}\). If minor distance \(s\le16\), follow the minor radial segment to \(s=16\), a shortest meridian arc to its uppermost point, then the vertical segment at cylindrical radius 32 to the sphere. If \(s>16\) and \(|z|\le51\), move vertically with the sign of \(z_3\) (choose upward when zero); minor distance increases. If \(|z|>51\), move radially to 51, outside the ball containing the torus. These alternatives also handle the rotation axis without a singular toroidal chart.

Lift \(\widetilde u\) to harmonic \(e^\tau\widetilde u(z)\). On every four-ball of radius \(4\eta\) along the path, its modulus is at most \(2B_0\). The square root of ball mean square is logarithmically convex in radius, by orthogonality of homogeneous harmonic terms. For centers at distance at most \(\eta\), ball inclusion and three-ball convexity give
\[
 A_{\rm next}\ge A_{\rm previous}^2/(32B_0).
\]
The factor 32 pays the four-dimensional mean-square volume factor and the outer bound \(2B_0\). The harmonic mean-value identity starts with \(A_{\rm seed}\ge\nu/2\). Iterating at most \(N\) times, padding by repeated terminal centers if necessary, yields \(a_*\). Thus at some point with \(50<|z|<52\),
\[
 |\widetilde u(z)|\ge a_*/2.                                  \tag{24}
\]
This is quantitative continuation, not compactness positivity.

**6. Retain the whole outgoing tail.**

Define constants from only the printed geometry and \(C_*\):
\[
 q=44/50,\qquad C_T=\frac{44^2(44+2)}{50}
                         \exp(44^2/6+52),
\]
\[
 L=\max\left(0,\left\lceil\frac2{\log(1/q)}
 \log\frac{4C_TB_0}{a_*(1-\sqrt q)^3}\right\rceil\right),
\]
\[
 D_L^2=\frac{e^{104}}{4\pi}
 \sum_{l=0}^L(2l+1)\frac{((2l-1)!!)^2}{50^{2l+2}},
 \quad(-1)!!=1,\qquad
 \boxed{\ \kappa_*=\min\{1,a_*/(4D_L)\}.\ }                    \tag{25}
\]
This enormous finite cutoff is determined before any field is tested.

Write the complete outgoing expansion
\(\widetilde u=\sum_{l,m}a_{lm}h_l^{(1)}(R)Y_{lm}\) outside 44, with orthonormal harmonics. Green's identity and the Wronskian give
\[
 |a_l|_{\ell^2_m}\le44^2\sqrt{4\pi}B_0
                     (|j_l(44)|+|j_l'(44)|).
\]
The power series, derivative recurrence and finite Hankel polynomial give
\[
 |j_l(44)|\le\frac{44^l}{(2l+1)!!}e^{44^2/6},\quad
 |j_l'(44)|\le\left(\frac l{44}+\frac{44}{2l+3}\right)
                  \frac{44^l}{(2l+1)!!}e^{44^2/6},
\]
\[
 |h_l^{(1)}(R)|\le e^{52}(2l-1)!!R^{-l-1}
                          \quad(50\le R\le52).
\]
For the last inequality, polynomial term \(l-j\) is at most \(R^j/j!\) times the final term. The exact coefficients are [NIST DLMF 10.49.1 and 10.49.6](https://dlmf.nist.gov/10.49#E6).

The addition formula bounds the **entire** part \(l>L\) by
\[
 C_TB_0\sum_{l>L}(l+1)q^l
 \le\frac{C_TB_0q^{(L+1)/2}}{(1-\sqrt q)^3}\le a_*/4.
\]
The part \(l\le L\) is bounded by
\(D_L\|\widetilde u^\infty\|_{L^2(S^2)}\). Combining this with (24) gives, when \(X\ge2H\),
\[
 \boxed{\ \|u^\infty\|_{L^2(S^2)}\ge\kappa_*X.\ }              \tag{26}
\]
Here \(u^\infty\) is the ordinary dimensionless far field. The cutoff estimates an infinite series; it removes no physical mode.

**7. Exact flux closes the estimate and supplies \(B_P\).**

The entire exterior Green identity, with material-to-fluid normal, is
\[
 \|u^\infty\|_{L^2(S^2)}^2
       =\Im\int_{\Gamma_r}\overline h\,\partial_\nu u\,dS_z.    \tag{27}
\]
Set \(A_*=128\pi^2r_+\), an upper bound for the dimensionless torus area. In the large-\(X\) case, (21), (26), (27), and \(\|h\|_\infty\le T\le H\) give
\[
 \kappa_*^2X^2\le A_*T C_*(X+H)
                          \le2A_*C_*HX.
\]
Combining both cases,
\[
 X\le H\max\{2,2A_*C_*\kappa_*^{-2}\}.                        \tag{28}
\]
Substituting in (21), with \(T=T_2\), gives the requested expression:
\[
 \boxed{\displaystyle
 B_P^{\rm cert}=C_*(1024+\sqrt{V_{\rm col}})\,T_2
             \left[1+\max\{2,2A_*C_*\kappa_*^{-2}\}\right].}   \tag{29}
\]
Every quantity on the right has an explicit recipe (5), (10), (22), (23), (25), or is numerical torus data. The unknown \(X\) has disappeared. The bound is uniform throughout the unchanged deep window and valid for every complex \(c\), with factor \(|c|\) as in (3).

The precise real Dirichlet resolvent estimate obtained is
\[
 \tag{DR-deep}
 \|P_rh\|_{C^1_z(\overline{\Omega_{55}})}
 \le C_{\rm D}\max_{\alpha+\beta\le2}
          \|\partial_\theta^\alpha\partial_\phi^\beta h\|_\infty,
 \qquad C_{\rm D}=B_P^{\rm cert}/T_2.
\]
This applies to the actual full outgoing inverse on smooth boundary loads, not an inverse on three modes. It can still be realized by the weak form containing the complete spherical DtN at 45; the estimate does not replace that operator or assume interior nonresonance.

For another actual parameter \(a\), the same estimate applies to the complete triple \((\Re g_a,\Im g_a,\cos\phi)\) if its full angular \(C^2\) upper enclosure \(T_2(a)\) is independently supplied. One then uses \(C_{\rm D}T_2(a)\). Formula (5) pays the stationary trace only; this observation supplies no moving-\(a\) interval or distorted inverse bound.

In physical coordinates, \(\nabla_x=k\nabla_z\). Thus the sum \(C^1_x\) norm is bounded by \(\max(1,k)B_P^{\rm cert}|c|\). Ordinary far fields satisfy \(u^\infty_z=k u^\infty_x\), and FF4 is \(4\pi u^\infty_x\). The requested Gram converter consumes (3), not an unscaled physical gradient bound.

**8. The existing converter and the exact remaining inequalities.**

Insert \(B_P=B_P^{\rm cert}\) into (12)–(15) of the preceding quantitative advice. Its independently paid boundary lower margin \(\lambda_{\rm tr}\), physical area ratio, offset, harmonic chain and full outgoing tail then yield its printed \(\gamma_\dagger\). No new shallow witness, initial-access example, phase-grid evaluation, or physical \(n,h\), root, source, or \(a_H\) selection is made. Our \(L,\kappa_*\) bound the real forward solver; the converter's subsequent cutoff is a separate application.

The preceding sufficient weak-inverse invoice was the stronger statement
\[
 \tag{WR-r}
 \|v\|_{H^1(\Omega_{45})}\le
       \widehat K_{\rm weak}(r)\|A_rv\|_{V_r^*},
 \qquad V_r=\{v\in H^1(\Omega_{45}):v|_{\Gamma_r}=0\},
\]
with the **whole** outgoing DtN in \(A_r\). This report does not prove a quantitative \(V_r^*\to V_r\) bound. That was a sufficient route to \(B_P\), not a necessary one: (DR\(_{\rm deep}\)) now supplies exactly the required smooth-trace estimate without assuming (WR\(_r\)). A downstream use of arbitrary weak loads or weak-inverse derivatives must still pay its own inequality. Native Fredholm/compactness finiteness is not a numerical payment.

| Candidate input or method | Exact result of the test |
|---|---|
| Stationary b0 continuation and reflection kernel | Pays the actual \(W_0\) boundary upper data and hence (5), once exterior enclosures are supplied. It does not itself bound the separate outgoing solver for arbitrary \(\Re g,\Im g,\cos\phi\). |
| Existing Poisson/source-derivative norms into separated \(Y^+\) | Retain their stated forward scope. Merely naming them does not bound a wall-side derivative. They are not assumed in (29). |
| Kernel uniqueness and compactness | Supply existence/finiteness, not a paid value of (WR\(_r\)), (DR\(_{\rm deep}\)), or \(B_P\). |
| Quantitative continuation, wall barrier, and exact flux | Give (DR\(_{\rm deep}\)) and (29). Normalizing by \(X\), then eliminating it in (28), prevents circular use of a continuation upper bound. |

**9. Keep the other families and costs separate.**

The distorted-family invoice remains
\[
 \tag{DI}
 \sup_{\substack{|\Re z|\le1/2\\|\Im z|\le\sigma_I}}
 \|A_z^{-1}\|_{V^*\to V}
 \le\widehat K_I(\text{specified real inverse, coefficient and atlas bounds}),
\]
with an explicit upper expression on a stated enlargement. The unknown supremum called \(K_I\) in native60541/R5 is not supplied by (29). Kato's inequality, real collar comparison, the real harmonic lift, and positive outgoing flux do not transfer unchanged to the complex distorted coefficients. Kernel transport remains different from an inhomogeneous inverse estimate.

The radial joint-product invoice is separately a common complex radial tube with
\[
 \tag{RJ}
 \rho_\Phi>0,\qquad |\Phi|\le M_\Phi,\qquad
 \|\operatorname{Obs}\widetilde L\|_X\le M_{\widetilde L}
\]
throughout the prescribed shallow-to-deep tube, with its radial inverse, trace, source and area prices. Equation (29) controls real smooth Dirichlet loads in the unchanged **deep** window, in different norms. It provides neither this complex tube nor the joint \(P\Phi\) certificate. No simultaneous payment of (DI) and (RJ) is claimed.

Sub65's complex-frequency/shift buffer and fixed Fourier coefficient charges remain separate. Deep R9's drilled-tube radii, root derivatives, rounded-mouth reach, ambient \(C^2\) and scalar-normal costs remain separate physical geometry. Our collar, lift, real balls and multipole cutoff are auxiliary objects around a sealed torus. They give no \(h\)-uniform bound for a drilled material, no alteration of R9's geometry, no useful-damping affordability result, and no renewal or exact endpoint.

The new contribution is (29), conditional only on genuine upper enclosures for the stated forward boundary data. Numerical enclosure of those data, independent verification of this derivation, and whether its large constants are useful remain distinct from the symbolic certificate. No Goal, actor, gate, credential, private-memory, mathematical computation, publication, or automatic-successor action occurred.
