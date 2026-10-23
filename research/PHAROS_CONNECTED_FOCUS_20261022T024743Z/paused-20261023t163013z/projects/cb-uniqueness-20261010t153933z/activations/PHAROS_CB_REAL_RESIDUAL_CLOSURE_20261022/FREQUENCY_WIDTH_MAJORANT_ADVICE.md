**ADVICE_ONLY — sub65, same native home — 2026-10-23 — execution_backend: PHAROS.**

**The artificial azimuthal costs \(e^{10M}\) and \(e^{6M}\) can be removed from this certificate.** Keep the exact frozen ac6 profile, all poloidal widths and the complete outgoing problem, and replace the auxiliary azimuthal margins by \(1/M\). The resulting explicit old-wall trace radius is
\[
\boxed{\displaystyle
 R_{\rm tr}(w)=\min\left\{
 {c_I\over \widehat P_2(\sigma_I,w+10/M)},\
 {r_0\over8\widehat P_0(\sigma+2\varepsilon,w+6/M)},\
 {\varepsilon\over128e(1+M)
             \widehat P_0(\sigma+2\varepsilon,w+6/M)}
 \right\}.}
 \tag{1}
\]
Here \(w=0\) or \(w=\beta\); \(P_q\) retains the actual coefficients as defined below, \(\widehat P_q=\max(1,P_q)\), \(r_0\le1/16\) is the unchanged auxiliary normal-domain cap, and \(c_I>0\) has the fixed-geometry/inverse recipe (8). The actual trace and radial Cauchy datum are holomorphic and bounded on this closed amplitude disk, with room for an open enlargement. The Fourier conversion and gauge prefactor is \(O((1+M)^2)\), with all other dependencies specified below. This is not another unspecified “some positive radius.”

Using the actual previously derived charge \(\beta<4/21\), two certified deep radii are
\[
 R_{\rm deep}^{\rm support}=e^{-\beta M}R_{\rm tr}(0),
 \qquad
 \boxed{R_{\rm deep}^{\rm direct}=R_{\rm tr}(\beta)
                 \ \ge\ e^{-\beta M}R_{\rm tr}(0).}
 \tag{2}
\]
The second keeps each coefficient's \(e^{\beta|m|}\) charge instead of replacing it prematurely by \(e^{\beta M}\). Both retain positive final azimuthal width \(4/M\) and precisely the old poloidal debit.

**The frozen \(a_H\) is not yet certified to lie inside (2).** The same-member comparison is (29), with the original endpoint bracket and real reserves retained. No contrary non-inclusion or physical singularity is proved. Native 60541 supplies the local family at its accepted scope; this quantitative replacement is new advice, not part of that acceptance. No new \(h\), Fourier profile, physical radius, design, root, damping or executed amplitude is selected.

**Frozen data and widths.** Write the exact selected polynomial as
\[
 \bar f=kf=\sum_{(\ell,m)\in\mathcal F}d_{\ell m}
                     e^{i(\ell\theta+m\phi)},\qquad
 d_{\ell m}=kc_{\ell m},\qquad M=\max_{\mathcal F}|m|\ge1.
 \tag{3}
\]
Native ac6 P4 fixes a nonzero real polynomial, with conjugate symmetry and only odd azimuthal frequencies. \(\mathcal F\) is its actual nonzero support, not the rectangular cutoff. The source supplies an existentially selected finite cutoff, not a numerical coefficient table. All sums here retain those exact coefficients symbolically. \(M\) is the profile frequency, unrelated to ac6's residual Taylor-remainder constant also called \(M\).

Put \(\delta_\phi=1/M\), distinct from ac6's physical collar gap, and retain
\[
\begin{split}
 L&=\log(7/4),\quad T=\log(400/237),\quad
 \sigma=(T+L)/2,\quad \varepsilon=(L-T)/16,\\
 \sigma_0&=\sigma+\varepsilon,\quad
 \sigma_I=\sigma+6\varepsilon,\quad
 T_1=(T+\sigma)/2,\quad T_o=\log(5/4).
\end{split} \tag{4}
\]
No poloidal or physical-depth quantity changes.

| Stage | Poloidal width | Azimuthal width |
|---|---:|---:|
| Complete shifted graph inverse | \(\sigma_I\) | \(w+10\delta_\phi\) |
| Actual radial datum in Fourier algebra | \(\sigma+4\varepsilon\) | \(w+8\delta_\phi\) |
| Normal-system input used | \(\sigma+4\varepsilon\) | \(w+(6+2\varepsilon)\delta_\phi\) |
| Normal output and exact old-wall evaluation | \(\sigma+2\varepsilon\) | \(w+6\delta_\phi\) |
| Gauged actual Cauchy vector | \(\sigma_0\) | \(w+4\delta_\phi\) |
| Deep layer after charge \(\beta\) | \(\sigma_0-T_1>0\) | \(4\delta_\phi\) |

The final row uses a Taylor-support amplitude charge for \(w=0\), and direct angular propagation for \(w=\beta\). These are estimates of the same physical family. The \(2\varepsilon\) azimuthal margin inside the normal solve must also become \(2\varepsilon/M\); leaving it fixed would retain an artificial \(e^{2\varepsilon M}\) cost.

Define
\[
 P_q(u,v)=\sum_{\mathcal F}(1+|\ell|+|m|)^q
                     |d_{\ell m}|e^{u|\ell|+v|m|},
 \qquad \widehat P_q=\max\{1,P_q\}.
 \tag{5}
\]
These bound every angular derivative through order \(q\) in the weighted Fourier algebra. The poloidal factors \(e^{u|\ell|}\) remain. There is no finite poloidal support assertion for the response.

**Complete inverse radius with no hidden exponential in \(M\).** Use R5 P3–P5's normalized strong-to-weak operator on the same real domain. It cannot be replaced by ac6's differently normalized real Jacobian-weighted inverse. Retain the actual cutoffs \(\chi,\eta\), fixed charts, complete sphere operator and original load \(\ell_p\). At zero graph height \(A_z\) is independent of the azimuthal shift, and
\[
 K_I=\sup_{|\Im z|\le\sigma_I}\|A_z^{-1}\|,\qquad
 \lambda_I>0
 \tag{6}
\]
are its full inverse bound and strong-principal-form lower bound on the same bounded real-shift rectangle. R5's kernel transport and ellipticity proof supply finiteness. They are independent of \(M,w\), the profile and azimuthal width. Their values are not evaluated in the frozen records.

The following recipe removes the circular dependence of an unspecified \(C_f\) on a preliminary graph disk. Let \(E_i=\|\eta^{(i)}\|_\infty\), \(r_{\min}>0\) be the reference radial minimum on the graph chart support, and \(d_I>0\) a lower bound for \(|32+r\cos(\theta+z\chi)|\) there, supplied by R5 P2 on its larger poloidal strip. Choose a fixed chart constant
\[
 0<c_g\le
 \min\left\{{1\over16},\
 {1\over4(1+E_1)},\
 {r_{\min}\over4(1+E_0)},\
 {d_I\over4(1+E_0)e^{\sigma_I}}\right\}.
 \tag{7}
\]
This is not a new physical displacement. On \(|a|P_2(\sigma_I,w+10/M)\le c_g\), the exact factors
\[
 J=1+a\eta'\bar f(\Theta,\phi+\zeta),\quad
 R_a=r+a\eta\bar f(\Theta,\phi+\zeta),\quad
 \rho_a=32+R_a\cos\Theta,\quad
 \Theta=\theta+z\chi(\log(r/8))
\]
have uniform nonzero margins: \(|J-1|\le1/4\), and the latter two perturbations are at most one quarter of their reference lower bounds.

The normalized strong operator and weak rewrite are finite rational expressions in graph jets through order two and fixed reference/cutoff coefficients. The derivative of a principal coefficient in the weak rewrite uses the second graph jet, not an unbounded order. Bound derivatives of these expressions on the finite jet box \(|b_\alpha|\le c_g\), \(|\alpha|\le2\), with the above reciprocal margins, where \(b_\alpha=a\partial^\alpha\bar f\). Multiplying by the fixed atlas and weak-form norm factors defines \(C_A,C_P\ge1\) such that
\[
 \|A_{a,z,\zeta}-A_z\|_{V\to V^*}
       \le C_A |a|P_2(\sigma_I,w+10/M),\qquad
 \|\text{principal difference}\|
       \le C_P |a|P_2(\sigma_I,w+10/M).
\]
These constants retain the actual cutoff derivatives and normalization, but have no Fourier-cutoff or strip-conversion dependence. Their finite rational-derivative recipe hides no \(e^{cM}\).

Set
\[
 \boxed{\displaystyle
 c_I=\min\{c_g,\lambda_I/(2C_P),(2K_I C_A)^{-1}\},
 \qquad R_I(w)={c_I\over\widehat P_2(\sigma_I,w+10/M)}.}
 \tag{8}
\]
On \(|a|\le R_I(w)\), the full inverse defect is at most \(1/2\), and the principal perturbation is at most \(\lambda_I/2\). Thus the complete inverse has norm at most \(2K_I\). Each condition has room before actual degeneracy, hence holds on a neighborhood of this closed disk. All outgoing sphere modes and the original nonzero load remain.

Only fixed \(H^2\) regularity near the wall is needed for the datum estimate. The principal Lipschitz coefficients and lower-order coefficients are uniformly bounded by the same second-jet box, with fixed ellipticity. The finite local estimate and trace map give
\[
 H=C_{\rm trace}C_E(2K_I)\|\ell_p\|
 \tag{9}
\]
as an \(L^2\) bound for the radial trace of every shifted solution. \(C_E\) includes the fixed nested collar and charts and has no \(M,w\) dependence. Higher fixed regularity retains its own finite profile derivative costs; it does not shrink this disk.

**Fourier conversion costs \(O(M)\).** The actual datum is
\(h_a=\partial_r(A_{a,0,0}^{-1}\ell_p)|_{r=8}\).
Real shift covariance and the identity theorem identify its shifted Fourier coefficients exactly as in R5 P5. Apply (9) at the four imaginary corners, with normalized torus measure:
\[
 |\widehat h_a(\ell,m)|
 \le H e^{-\sigma_I|\ell|-(w+10/M)|m|}.
 \tag{10}
\]
For \(S(x)=\sum_{j\in\mathbb Z}e^{-x|j|}
=1+2/(e^x-1)\le1+2/x\),
\[
 \|h_a\|^W_{\sigma+4\varepsilon,w+8/M}
 \le H S(2\varepsilon)S(2/M)
 \le H(1+\varepsilon^{-1})(1+M)=:Q.
 \tag{11}
\]
This bounds the smaller normal input strip too. Both signs and all modes are counted. The datum need not be small: its bound is a prefactor for a linear equation, not an additional amplitude restriction.

**The full normal system costs at most \(16(1+M)\).** Retain R5 P7's exact coefficients:
\[
\begin{split}
 R&=8+s+a\bar f,\quad \rho=32+R\cos\theta,\\
 A&=1+a^2\bar f_\theta^2/R^2+a^2\bar f_\phi^2/\rho^2,\\
 B_\theta&=-2a\bar f_\theta/R^2,\quad
 B_\phi=-2a\bar f_\phi/\rho^2,\\
 c_s&=R^{-1}+\cos\theta/\rho
       -a\bar f_{\theta\theta}/R^2-a\bar f_{\phi\phi}/\rho^2
       +a\bar f_\theta\sin\theta/(R\rho),\\
 c_\theta&=-\sin\theta/(R\rho),\qquad
 Y=(V,V_s,V_\theta,V_\phi),\quad Y(0)=(0,h_a,0,0).
\end{split} \tag{12}
\]
The scalar equation remains
\[
 A V_{ss}+B_\theta V_{s\theta}+B_\phi V_{s\phi}
       +R^{-2}V_{\theta\theta}+\rho^{-2}V_{\phi\phi}
       +c_sV_s+c_\theta V_\theta+V=0.
 \tag{13}
\]
For \(|s|\le r_0\le1/16\), \(|a|\le R_I(w)\), on any normal strip in the table,
\[
 \|R^{-1}\|^W\le1/7,\quad
 \|\rho^{-1}\|^W\le1/17,\quad
 \|A-1\|^W\le {1\over16^2}(1/49+1/289)<1/2.
 \tag{14}
\]
Indeed \(\|s+a\bar f\|^W\le1/8\) and \(32-(8+1/8)e^{\sigma_I}>17\). The full reciprocal series gives \(\|A^{-1}\|^W\le2\). Also
\(\|B_\theta\|^W,\|B_\phi\|^W,\|c_s\|^W,\|c_\theta\|^W\le1\).
Both second profile derivatives and all mixed terms stay.

Use the fourfold component-sum Fourier algebra
\[
 X_v=W_{\sigma+2\varepsilon+v,\ w+(6+v)/M}^{\,4},
       \qquad 0\le v\le2\varepsilon.
 \tag{15}
\]
Then \(\partial_\theta\) costs \((v-v')^{-1}\) and \(\partial_\phi\) costs \(M(v-v')^{-1}\). The exact first-order system is
\[
\begin{split}
 \partial_sY_1&=Y_2,\\
 \partial_sY_2&=-A^{-1}[B_\theta\partial_\theta Y_2
       +B_\phi\partial_\phi Y_2+R^{-2}\partial_\theta Y_3
       +\rho^{-2}\partial_\phi Y_4+c_sY_2+c_\theta Y_3+Y_1],\\
 \partial_sY_3&=\partial_\theta Y_2,\qquad
 \partial_sY_4=\partial_\phi Y_2.
\end{split}
\]
A permissible one-loss coefficient is
\[
\begin{split}
 C_N^{(M)}={}&2+M+\|A^{-1}B_\theta\|^W
       +M\|A^{-1}B_\phi\|^W+\|A^{-1}R^{-2}\|^W
       +M\|A^{-1}\rho^{-2}\|^W\\
 &+\|A^{-1}c_s\|^W+\|A^{-1}c_\theta\|^W+\|A^{-1}\|^W
 \le16(1+M).
\end{split} \tag{16}
\]
Here \(2+M\) pays the first, third and fourth equations. Zero-order terms fit over the same loss since \(2\varepsilon<1\). Every matrix block is included.

The ordered integral series, with \(j\) equal allocations of the *same* poloidal width \(2\varepsilon\) and azimuthal width \(2\varepsilon/M\), has terms bounded by
\[
 Q{ |s|^j\over j!}
          \left({16(1+M)j\over2\varepsilon}\right)^j
 \le Q\left({8e(1+M)|s|\over\varepsilon}\right)^j.
 \tag{17}
\]
Consequently it converges normally with norm at most \(4Q/3\) on
\[
 \boxed{r_C(M)=\min\{r_0/2,\varepsilon/[32e(1+M)]\}.}
 \tag{18}
\]
This is a polynomial normal-radius cost. Holomorphy, derivative compatibilities, the scalar equation and matching to the actual exterior solution follow by the same explicit series and zero-Cauchy-data argument in R5 P7. No parameter increment replaces the absolute displacement.

**Normal evaluation and the actual trace radius.** Put
\(P_E=\widehat P_0(\sigma+2\varepsilon,w+6/M)\).
On (1), \(|a|P_E\le r_C/4\). Expanding \(Y(a,s)\) in \(s\), its coefficients in \(X_0\) are bounded by \((4Q/3)r_C^{-j}\). The Wiener product inequality permits substitution of the entire function \(s=-a\bar f(\theta,\phi)\), without another angular loss:
\[
 \|Y(a,-a\bar f)\|^W
 \le {4Q/3\over1-|a|P_E/r_C}\le16Q/9.
 \tag{19}
\]
Thus
\[
 G(a)=V(a,-a\bar f),\qquad D(a)=V_s(a,-a\bar f)
 \tag{20}
\]
are the bounded actual Eulerian old-wall field and radial derivative. This proves (1) from the complete inverse, including the evaluation costs. The closed disk has strict slack before each actual obstruction, so its Cauchy contour is legitimate.

For \(\rho_8=32+8\cos\theta\), the gauge data are
\[
 F(0)=\sqrt{\rho_8}G,\quad
 F_t(0)=8\sqrt{\rho_8}D+
                  {8\cos\theta\over2\sqrt{\rho_8}}G,\quad
 F_\theta(0)=\partial_\theta(\sqrt{\rho_8}G).
 \tag{21}
\]
The unchanged \(\varepsilon\) poloidal margin pays the derivative. The azimuthal margin \(2/M\) pays \(1+|m|\) at cost at most \(1+M/2\). All gauge factors are fixed reference quantities. In the previous balanced modal norm,
\[
 \sum_m e^{(w+4/M)|m|}\mathcal N_m(0,\sigma_0)
 \le C_{\rm gauge}(1+M+\varepsilon^{-1})Q
 \le C_*H(1+\varepsilon^{-1})^2(1+M)^2.
 \tag{22}
\]
These are prefactors, not new radius restrictions. The same Banach-valued Cauchy estimate gives the original \(H_j(\sigma)\) coefficient bound with radius \(R_{\rm tr}\). R5 P8's auxiliary azimuthal strip of width one is unnecessary: \(H_j(\sigma)\) sums all azimuthal coefficients and does not require that unit strip.

The physical scalar normal and area remain
\[
 q_a=kN_a h_a,\quad
 dS_a=k^{-2}R_a\rho_aN_a\,d\theta\,d\phi,\quad
 N_a^2=1+a^2\bar f_\theta^2/R_a^2+a^2\bar f_\phi^2/\rho_a^2.
\]
At \(s=0\), (14) supplies the branch from \(N_0=1\) and its reciprocal. The product remains \(k^{-1}R_a\rho_aN_a^2h_a\). The general scalar DtN formula in R5 P6 is retained as well; \(h_a\) is never a free density.

**Actual anisotropic depth charge and all modes.** Reuse the exact equation
\[
 F_{m,tt}+F_{m,\theta\theta}
 +r^2[1+(1/4-m^2)/(32+r\cos\theta)^2]F_m=0.
\]
The previously derived charge is
\[
 D_0=32-8e^{\sigma_0}>18,\qquad
 \beta=\max\left\{
 \int_0^{T_1}{8e^{-t}\over32-8e^{\sigma_0}e^{-2t}}\,dt,\
 {2\over D_0}\right\}<4/21 .
 \tag{23}
\]
Indeed the two entries are respectively less than
\(8(1-e^{-T_1})/18<4/21\) and \(1/9\), using \(T_1<L=\log(7/4)\).
The balanced weight is
\(\lambda_{m,\pm}(\tau)=r_\pm(\tau)
[\sqrt{1+1/(4D_\pm(\tau)^2)}+|m|/D_\pm(\tau)]\),
where \(r_\pm=8e^{\pm\tau}\) and
\(D_\pm=32-r_\pm e^{\sigma_0-\tau}\).
The corresponding norm is
\(\mathcal N_{m,\pm}=\lambda_{m,\pm}\|F_m\|^W+
\|F_{m,t}\|^W+\|F_{m,\theta}\|^W\), with the displayed poloidal width.
The square of \(\lambda_{m,\pm}\) dominates the exact modal-potential norm. Along the unchanged poloidal characteristic, the angular blocks cost its width loss, while the other blocks cost \(\lambda\), plus the positive part of its logarithmic derivative. Hence
\[
 \mathcal N_m(t,\sigma_0-|t|)
 \le e^{\kappa_*+\beta|m|}\mathcal N_m(0,\sigma_0),
              \qquad -T_1\le t\le T_o,
 \tag{24}
\]
with fixed \(\kappa_*\). This uses the actual \(\beta\), not the old \(128T_1\). The prior advice proves the uniform finite poloidal projection passage, uniqueness and parameter holomorphy.

For \(w=\beta\), (22)–(24) leave width \(4/M\) directly on the disk \(R_{\rm tr}(\beta)\). For \(w=0\), let \(S=\{m:(\ell,m)\in\mathcal F\}\). The actual normalized Taylor coefficient of order \(j\) has azimuthal support in \(jS\), by the exact wall identity and complete axisymmetric reference Poisson solver. Thus \(|m|\le jM\), with all intermediate sums and zero modes at even orders retained. Cauchy's formula and (24) give
\[
 \sum_{m\in jS}e^{4|m|/M}
       \mathcal N_{j,m}(t,\sigma_0-|t|)
 \le e^{\kappa_*}Q_{\rm tr}
                (e^{\beta M}/R_{\rm tr}(0))^j.
 \tag{25}
\]
This proves both radii in (2). The comparison follows termwise in (1) from
\(\widehat P_q(u,v+\beta)\le e^{\beta M}\widehat P_q(u,v)\).

All reciprocal and operator products retain their complete convolutions. Neither version restricts the nonlinear field to \(|m|\le M\). For fixed \(M\), the remaining \(4/M>0\) gives normal convergence; a further fixed fraction pays any fixed angular derivatives with polynomial \(M\) costs. The unchanged poloidal depth, overlap \(9<r<10\) and complete exterior piece glue the field on all \(G_{C_{237/(50k)}}\). The rotation axis stays in the exterior piece. The same open real shell and interior PDE estimates give fixed-order Cartesian bounds, with no new physical domain or radius.

**Exactly what has become polynomial.** Let
\(\Pi_q(u)=\sum_{\mathcal F}(1+|\ell|)^q|d_{\ell m}|e^{u|\ell|}\).
Then
\[
 \widehat P_2(\sigma_I,10/M)
 \le e^{10}(1+M)^2\max(1,\Pi_2(\sigma_I)),\quad
 \widehat P_0(\sigma+2\varepsilon,6/M)
 \le e^6\max(1,\Pi_0(\sigma+2\varepsilon)).
 \tag{26}
\]
Therefore
\[
 R_{\rm tr}(0)\ge\min\left\{
 {c_I e^{-10}\over(1+M)^2\max(1,\Pi_2(\sigma_I))},\
 {r_0e^{-6}\over8\max(1,\Pi_0(\sigma+2\varepsilon))},\
 {\varepsilon e^{-6}\over128e(1+M)
                         \max(1,\Pi_0(\sigma+2\varepsilon))}
 \right\}.
 \tag{27}
\]
The old widths \(10,6\) gave the envelopes \(e^{10M},e^{6M}\). They are now \(e^{10},e^6\), with an inverse derivative cost of degree at most two in \(M\), and a normal-width cost of degree one. Formula (1) is sharper because it retains the mixed coefficients. For \(w=\beta\), those sums retain \(e^{\beta|m|}\); the coarser bound is (27) times \(e^{-\beta M}\).

The poloidal exponential weights, cutoff constants, \(K_I,\lambda_I\), coefficient magnitudes and floors \(\max(1,\cdot)\) are not dropped or declared uniform over other profiles. If the poloidal degree is comparable to \(M\), the retained \(\Pi_q\) can itself be exponential in \(M\); no polynomial bound for the total profile price is asserted. This is a quantitative improvement of the artificial azimuthal-width envelope. It does not automatically make the final numerical radius larger for every coefficient distribution: a tiny extreme-frequency coefficient can impose the \(M\) derivative cost without dominating the old norm. No evaluated old/new-radius ratio for the frozen witness is claimed.

**The actual endpoint comparison.** Keep ac6's complete \(R_0,V_0\), \(v_0=\|V_0\|_X\), design \(s_{\rm des}=2\pi/n\), \(\ell,\eta,t_0=1/4\). Its executed amplitude and proved bracket are
\[
 a_H={t_0(R_0,V_0)_{\mathbb R}\over v_0^2},\qquad
 {15\over16}{t_0s_{\rm des}^2\ell\eta\over v_0}
 \le a_H\le
 {17\over16}{t_0s_{\rm des}^2\ell\eta\over v_0}.
 \tag{28}
\]
The direct certificate contains the entire executed segment, with uniform endpoint derivatives, if the following same-instance maximum is strictly less than one:
\[
 \boxed{\displaystyle
 \mathcal O_H=\max\left\{
 {a_H\widehat P_2(\sigma_I,\beta+10/M)\over c_I},\
 {8a_H\widehat P_0(\sigma+2\varepsilon,\beta+6/M)\over r_0},\
 {128e(1+M)a_H\widehat P_0(\sigma+2\varepsilon,\beta+6/M)
                                      \over\varepsilon}
 \right\}<1.}
 \tag{29}
\]
This is \(a_H<R_{\rm tr}(\beta)\), expanded into the inverse, normal-disk and normal-series costs just derived. Substituting the upper endpoint in (28) into every term is a sufficient test in the frozen parameters and the explicit coefficient/base-operator quantities. It does not authorize a larger \(n\), smaller \(h\), different polynomial or physical radius, or smaller executed \(a_H\).

The accepted real reserves are still
\[
 a_HF_6<r_B/256,\qquad a_HF_0<\delta_{\rm gap}/256.
 \tag{30}
\]
They pay the real geometry along this path. They do not compare \(P_2(\sigma_I,\beta+10/M)\) with \(F_6\), or the poloidally shifted \(K_I\) with ac6's real inverse. For example the first term of (29) is bounded above by
\[
 {r_B\over256F_6c_I}\widehat P_2(\sigma_I,\beta+10/M),
\]
whose required smallness is not a frozen selection predicate. The \(P_0/F_0\) ratio and fixed poloidal loss in the last term are unpaid too. The read records have no numerical coefficient table, evaluated \(K_I,\lambda_I\), or additional same-instance inequality deciding (29).

The outcome is an explicit polynomial-cost occupancy certificate with the artificial \(10M,6M\) exponentials removed, **not** proof that the frozen endpoint satisfies it. An unsuccessful upper test would only mean that this estimate does not certify inclusion; it would not establish failure of continuation. The actual complete residual, norm and passive terms have not changed.

**Reciprocal chart singularities remain.** Let \(\bar f_M(\theta)\ne0\) be the actual extreme azimuthal coefficient and retain
\[
 E_M=\sup_{r,\theta,z}
       |\eta'(r)\bar f_M(\theta+z\chi(\log(r/8)))|>0.
 \tag{31}
\]
This uses the actual support and shift, not a full poloidal shift at every radius. For the graph Jacobian set
\(Q_J(v)=\sup|\eta'\bar f(\Theta,\phi+\zeta)|\)
on the complete compact shift set. The extreme Fourier coefficient gives
\[
 Q_J(w+10/M)\ge E_M e^{wM+10}.
 \tag{32}
\]
Nonvanishing of \(J\) on a closed centered complex amplitude disk of radius \(R\) requires \(RQ_J<1\), so necessarily
\[
 R<E_M^{-1}e^{-wM-10}.
 \tag{33}
\]
This cost is kept in (7)–(8). The artificial \(e^{-10M}\) becomes \(e^{-10}\); in the direct depth-width version the \(e^{-\beta M}\) charge remains. At the normal evaluation strip, the actual profile supremum is at least
\[
 e^{wM+6}\sup_{|\Im\theta|\le\sigma+2\varepsilon}
                         |\bar f_M(\theta)|,
 \tag{34}
\]
and the displacement is the absolute \(a\bar f\), paid in (19).

Moreover,
\[
 [a^j e^{ijM\phi}]J^{-1}
            =(-\eta')^j\bar f_M(\Theta)^j\ne0
 \tag{35}
\]
as a function. Every nonlinear extreme mode occurs in this reciprocal, at every order. The radial, toroidal and noncharacteristic reciprocals are separately paid in (7), (14), and the complete inverse defect in (8). A scalar Jacobian test replaces none of them. These are restrictions of the centered complex chart/absolute-majorant proof, not physical field singularities or assertions that every extreme coefficient of the final scattered field is nonzero.

This result is confined to the margin calculation and frozen-member test (29). It supplies no moving cavity/all-\(G_D\) continuation, source or \(C^1\) prices, ordinary renewal or exact CB pair. It is separate from sub86's new initial Gram margins and sub90's new-profile payment; no sibling result is read or used. The companion FREQUENCY_WIDTH_MAJORANT_READ_LEDGER.md records direct reading, exact reuse and bindings. Originals are preserved. No Goal tool, actor/gate operation, private-memory or credential access, mathematical computation, publication or automatic successor occurred.
