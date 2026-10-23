# Leading-current nullity for the fixed ac6 source

ADVICE_ONLY — native home sub84, 2026-10-23. The deductions in this file have not been submitted to a verifier. They concern exactly the source selected by native ac6edaca56e3ddfa, with its existing housing, deleted meridian, profiles, finite n, positive h, six roots and executed outer step.

**Conclusion at advice level: the leading current cannot vanish.** For the complete signed coefficient used in CURRENT_MAGNITUDE_ADVICE,
\[
 N(\bar\theta)=\int_{\Sigma_0}
       \Im(L_2\overline{q_0})^2\,dS_0>0.                    \tag{1}
\]
The reason is an azimuthal-mode separation in the actual outgoing Poisson kernel. Its high nonzero azimuthal coefficients have an eventually positive real part with an exponential lower bound; their imaginary parts have a factorial upper bound. The original conormal has nonconstant complex phase. These facts produce the nonzero signed test (17) below. The passive correction occupies only azimuthal mode zero and cannot cancel that test.

This does **not** prove a positive lower bound for the actual finite-h current after its shifted-node, physical-source and spent-outer-step errors. Those costs remain in (20)–(22). No favorable numerical margin, new accuracy qualification, optical density b, minimum-Hessian claim, spectral Delta estimate, renewal or exact CB pair is asserted.

**The exact coefficient and normalization.** Write R_c=32/k, a_0=8/k, b_0=a_0-delta, and use the original axis d. On the housing and outer reference wall,
\[
 Y_\delta(\vartheta,\phi)=
 ((R_c+b_0\cos\vartheta)\cos\phi,
  (R_c+b_0\cos\vartheta)\sin\phi,b_0\sin\vartheta),
 \quad J_\delta(\vartheta)=b_0(R_c+b_0\cos\vartheta),
\]
\[
 dS_0=J_0(\vartheta)d\vartheta d\phi,
 \qquad J_0=a_0(R_c+a_0\cos\vartheta).
\]
Here delta denotes the already frozen positive gap. Put
\[
 y_{\rm del}=Y_\delta(\bar\theta,\pi),\quad
 g_*=g_\delta(\bar\theta)\ne0,\quad J_*=J_\delta(\bar\theta)>0.
\]
The notation y_del denotes the deleted limiting point and is distinct from affc's unchanged feedback point.

With the previous notation H_0=E_delta(Re g,Im g,cos phi), c_0=(1,i,0)^T, E=E_delta g and F_0=H_0^infinity c_0, retain
\[
 Dv=J_*P_{\delta,y_{\rm del}}
       ((\Re g_*)v_1+(\Im g_*)v_2-v_3),\quad v\in\mathbb C^3,
 \quad
 r[D]=\frac{-\Im(c_0^*b(D))
          -2k\Re\langle F_0,D^\infty c_0\rangle}
                    {k\|F_0\|_{L^2(S^2)}^2},
 \quad b(D)=4\pi D^\infty(-d),
\]
\[
 L_2=J_*g_*P_{\delta,y_{\rm del}}+r[D]E,
 \qquad A_2=\Im(L_2\overline{q_0}).                         \tag{2}
\]
Infinity in this formula is ordinary far field; the observer uses FF4. In particular the direction-dependent linked load, the full radiation pairing and its denominator have not been replaced by a scalar strength or an observed norm. P_delta,y is per unit **physical area**. No extra parallel-surface Jacobian belongs inside that column.

The fields E and q_0 are axisymmetric. Define the two fixed real functions
\[
\mathfrak a(\vartheta)=\Re(g_*\overline{q_0(\vartheta)}),\qquad
\mathfrak b(\vartheta)=\Im(g_*\overline{q_0(\vartheta)}),
 \quad
 \gamma=\|\mathfrak b\|_{L^2(J_0d\vartheta)},\quad
 \alpha=\|\mathfrak a\|_{L^2(J_0d\vartheta)}.               \tag{3}
\]
These are fixed phase components of the original conormal and the selected scalar source.

We have gamma>0. Otherwise q_0 has the constant complex phase of g_* wherever it is nonzero. The field Im(exp(-i arg g_*) U_B0) then has zero value and zero material-normal derivative on the complete wall. Its zero extension through a wall patch solves Helmholtz distributionally; elliptic regularity and unique continuation make it zero on the connected exterior. Along x=t d its value is sin(kt-arg g_*)+O(1/t), a contradiction. This is the native ac6 phase argument at the original coefficient-one plane. It uses neither a new meridian nor division by q_0 at a zero.

**Exact azimuthal coefficients.** For integer j define
\[
 p_j(\vartheta)=\frac1{2\pi}\int_0^{2\pi}
  P_{\delta,y_{\rm del}}(Y_0(\vartheta,\phi))
                         e^{-ij(\phi-\pi)}\,d\phi.          \tag{4}
\]
Rotation covariance and reflection in the plane through the axis and y_{\rm del} give p_-j=p_j, not p_-j=conjugate(p_j). The coefficients remain complex and outgoing. On the separated compact surfaces the Fourier expansion is smooth:
\[
 P_{\delta,y_{\rm del}}|_{\Sigma_0}=p_0+
                    2\sum_{j\ge1}p_j\cos j(\phi-\pi).
\]
For j>=1 the corresponding cosine coefficient of A_2 is exactly
\[
 2J_* c_j(\vartheta),\qquad
 c_j=\mathfrak b\Re p_j+\mathfrak a\Im p_j.                \tag{5}
\]
The complete passive term in (2) is retained in the zero coefficient. Its absence in (5) is an exact symmetry cancellation, independent of its magnitude. There is no assertion that the drilled physical body or the current outer graph has this symmetry.

The key estimate for this fixed source and these fixed separated tori is: there are finite positive constants c,C,Q,B, a fixed nonnegative integer p and a finite j_0 such that for every integer j>=j_0,
\[
 \inf_\vartheta\Re p_j(\vartheta)\ge c e^{-Cj},\qquad
 \sup_\vartheta|\Im p_j(\vartheta)|\le
       \epsilon_j:=Q(1+j)^p\frac{B^{2j}}{(j!)^2}.           \tag{6}
\]
These constants depend on the actual fixed housing and gap. They are not defined by the unknown current or by N. The two parts require different arguments, supplied next. In particular smoothness alone would not prove the required comparison of their decay rates.

**Factorial bound for the imaginary part, with the full outgoing kernel.** For this paragraph only, U_C(x;omega) denotes the complete housing solution for the indexed mathematical plane exp(ik omega.x), and q_C(y;omega) its physical normal derivative. These indexed fields calculate a kernel; they introduce no physical incidence or extra data. The complete conjugated Green identity, its pole terms, and the outgoing far-field expansion give
\[
 \Im G_C(x,z)=\frac{k}{16\pi^2}
       \int_{S^2}U_C(x;\omega)\overline{U_C(z;\omega)}\,d\omega.
\]
For example, the ordinary far field of G_C(.,z) is U_C(z;-omega)/(4pi); this fixes the factor. The right side is real by the identity, not by an assumed reality of its integrand. Taking the material-normal derivative in z at y_{\rm del} gives
\[
 \Im P_{\delta,y_{\rm del}}(x)=\frac{k}{16\pi^2}
       \int_{S^2}U_C(x;\omega)
                         \overline{q_C(y_{\rm del};\omega)}\,d\omega.\tag{7}
\]
All derivatives are at separated points. This is the interior/boundary version of native 9c's complete radiation-kernel identity.

Write omega=(sin beta cos eta,sin beta sin eta,cos beta). The jth azimuthal coefficient of its incident plane is
\[
 e^{ikz\cos\beta}i^j J_j(k\varrho\sin\beta),
\]
where varrho is cylindrical radius. Expanding the exponential, or the power series of J_j, gives on any fixed compact set
\[
 \|\hbox{incident coefficient}\|_{C^r}
    \le C_r(1+j)^{r'} B^j/j!                            \tag{8}
\]
for each fixed r, uniformly in beta. The polynomial accounts for differentiating the angle and the other coordinates. All relevant housing and observation points are separated from the axis.

Apply the one fixed **complete** exterior inverse to the boundary data in (8). Its Sobolev and local boundary estimates give the same form of bound for the jth coefficient u_j of U_C on Sigma_0 and v_j of q_C on the source meridian, with possibly larger polynomial power and constant. The amplitudes are defined relative to exp(ij(phi-eta)); evaluating the source then sets phi=pi. This is a fixed bounded linear operator estimate, not an assumption of an independently uniform modal inverse.

In (7), integration over eta pairs only equal azimuthal modes. Consequently
\[
 \Im p_j(\vartheta)=\frac{k}{8\pi}
     \int_0^\pi u_j(\vartheta;\beta)
                  \overline{v_j(y_{\rm del};\beta)}\sin\beta\,d\beta.\tag{9}
\]
The reflection identity used in (4) identifies the Fourier coefficient of Im P with Im p_j. Two bounds (8) prove the second inequality in (6). Every radiating mode is retained; no real-kernel substitute has been made.

**Exponential lower bound for the real part.** This comparison is a proof about the same outgoing p_j. It does not substitute a bounded-domain problem into the physical source or its price.

Use cylindrical meridian coordinates (varrho,z). The jth coefficient satisfies
\[
 {\cal A}_j p_j=0,\qquad
 {\cal A}_j=-\partial_\varrho^2-\varrho^{-1}\partial_\varrho
            -\partial_z^2+j^2/\varrho^2-k^2.                \tag{10}
\]
Its distributional housing trace is
\[
 \frac{\delta(\vartheta-\bar\theta)}{2\pi J_*}.
\]
Equivalently it is delta in meridional arclength divided by 2pi varrho(y_{\rm del}). This positive factor is precisely the physical-area normalization, including the angular Fourier factor 1/(2pi).

First truncate at R_1=45/k and put zero Dirichlet data on the outer sphere. For j>kR_1 the zeroth-order term of (10) is positive. Its real Dirichlet Poisson coefficient p_j^[R_1] is positive. One can first use nonnegative smooth approximations to the displayed boundary delta and pass to the separated kernel. Regularity at the axis means the mode vanishes there. The positive-potential maximum principle applies in the meridian and gives the same conclusion after removing that axis cutoff.

Here is a direct exponential, rather than merely qualitative, lower bound. Set v=sqrt(varrho) p_j^[R_1]. Away from the axis,
\[
 [-\Delta_{\varrho,z}+V_j]v=0,\qquad
 V_j=(j^2-1/4)/\varrho^2-k^2.                             \tag{11}
\]
Choose a fixed sufficiently small length epsilon and balls of radius r_j=epsilon/j. All paths below stay in varrho>=rho_min>0. For large j, 0<=V_j<=Lambda j^2 on their enlarged balls, with fixed Lambda.

There is a seed ball of radius r_j, at a fixed multiple of r_j along the exterior normal from y_{\rm del}, on which v>=c_1 j. To see this without an unquantified high-frequency assertion, restrict to a local domain sharing the housing boundary near y_{\rm del} and impose zero on its artificial boundary. After scaling by r_j and flattening, the domain converges smoothly to a fixed half-domain, and r_j^2 V_j converges to epsilon^2/varrho(y_{\rm del})^2. The positive boundary-delta coefficient stays fixed after multiplying the solution by r_j. The limiting massive Dirichlet Poisson kernel is strictly positive on the compact interior seed ball: positivity follows from its positive Green function, and the boundary derivative is positive by the elementary Hopf barrier. Kernel convergence on this separated compact set follows by pulling back to the fixed domain, using its coercive Dirichlet inverse, then local regularity for the separated Green function and its source-normal derivative. Thus the lower bound is uniform for all sufficiently large j. Domain comparison transfers it to p_j^[R_1]. This argument keeps the source normalization in (10).

The lower bound propagates along a chain of O(j) balls with a fixed loss per ball. This can be checked explicitly, without assuming a favorable Harnack constant. If v>=d on a radius-r_j ball and its concentric radius-4r_j ball is inside the domain, then v is a supersolution of -Delta+Lambda j^2. In the scaled annulus 1<t<4, the radial function
\[
 w(t)=\frac{e^{-\lambda(t-1)}-e^{-3\lambda}}
                  {1-e^{-3\lambda}},\qquad
 \lambda=2+\Lambda\epsilon^2,
\]
has boundary values 1 and 0 and satisfies (-Delta+Lambda epsilon^2)w<=0. Indeed its exponential coefficient is -lambda^2+lambda/t+Lambda epsilon^2<=0, and the subtracted constant contributes another nonpositive term. Comparison gives v>=d w; on any next radius-r_j ball with center displaced by 3r_j/2 the lower bound is at least
\[
 \eta d,\qquad
 \eta=\frac{e^{-3\lambda/2}-e^{-3\lambda}}
                  {1-e^{-3\lambda}}>0.
\]
Overlap with the first ball uses its existing lower bound. Enlarge the initial normal offset if necessary so that the radius-4r_j ball is inside the domain.

There are uniform finite-length paths from this seed to every point of the outer meridian: move normally to the intermediate torus of minor radius b_0+delta/2, follow that meridian, and move normally to Sigma_0. They lie inside the R_1 sphere, avoid the axis, and have a fixed positive clearance after the initial normal segment. For large j all enlarged balls fit; their number is at most C_1 j+C_2. Compactness, the fixed factors sqrt(varrho), and the preceding propagation give
\[
 \inf_{\Sigma_0}p_j^{[R_1]}\ge c_0 e^{-C_0j}.             \tag{12}
\]
Every constant here came from fixed local geometry and a positive comparison kernel. None is a ratio involving p_j's unknown sign.

Next choose an auxiliary mathematical radius R>R_1 so large that
\[
 \tfrac12\log(R/R_B)>C_0+1,\qquad R_B=40/k.
\]
This does not change the physical design or either observer annulus. For j>kR let p_j^[R] be the analogous real Dirichlet coefficient. Positivity and domain comparison imply p_j^[R]>=p_j^[R_1] on the smaller domain.

The exact difference v_j=Re p_j-p_j^[R] has zero inner trace and outer data Re p_j. Let
\[
 M_R=\sup_{x\in S_R}|P_{\delta,y_{\rm del}}(x)|<\infty.
\]
Fourier projection gives |Re p_j|<=M_R on that sphere, uniformly in j. For j>=2kR+2, the positive barrier B_j(x)=(|x|/R)^(j/2) obeys
\[
 {\cal A}_j B_j=
 \left[\frac{j^2}{\varrho^2}
       -\frac{(j/2)(j/2+1)}{|x|^2}-k^2\right]B_j\ge0.
\]
The maximum principle for (10), applied to M_R B_j plus or minus v_j, gives
\[
 |v_j|\le M_R(|x|/R)^{j/2}.                              \tag{13}
\]
At the axis the regular modes vanish. At the origin they are O(|x|^j), so a shrinking origin cutoff causes no boundary problem for the |x|^(j/2) barrier. The difference is smooth at the source boundary because its two delta traces cancel.

Combining (12)–(13) gives, uniformly on Sigma_0,
\[
 \Re p_j\ge c_0e^{-C_0j}-M_R(R_B/R)^{j/2}
             \ge (c_0/2)e^{-C_0j}                        \tag{14}
\]
for all sufficiently large j. This proves the first part of (6). The auxiliary Dirichlet comparison has disappeared from the resulting estimate on the actual outgoing coefficient. In particular no propagating spherical mode or resonance was discarded from the physical solver.

**A nonzero test at the already selected source.** Since factorial decay beats each fixed exponential, gamma>0 and (6) imply that there is a finite integer j satisfying
\[
 j\ge j_0,\qquad
 D_j:=c e^{-Cj}\gamma-\epsilon_j\alpha>0.                  \tag{15}
\]
For example, take the first integer beyond the proved thresholds for which epsilon_j alpha <=c e^(-Cj) gamma/2. This selects a **mathematical test frequency**, not a new physical grid n, a source row, an actuator carrier, a wall profile or h. All sufficiently large test integers work.

Equations (3),(5),(6) give
\[
 \|c_j\|_{L^2(J_0d\vartheta)}\ge D_j,
 \qquad
 N(\bar\theta)\ge4\pi J_*^2D_j^2>0.                       \tag{16}
\]
The completely source-defined real test is
\[
 \psi_j(Y_0(\vartheta,\phi))=\mathfrak b(\vartheta)\cos j(\phi-\pi).
\]
Its physical L2 norm is sqrt(pi) gamma, and its signed pairing is
\[
 T_j:=\int_{\Sigma_0}\psi_j A_2\,dS_0
 =2\pi J_*\int \mathfrak b(\mathfrak b\Re p_j+\mathfrak a\Im p_j)J_0d\vartheta
 \ge2\pi J_*\gamma D_j>0.                                \tag{17}
\]
This establishes (1) without using ell=||Obs L_2||. Both area factors are visible: J_* belongs to the deleted source; J_0 belongs to the testing surface. The linked passive term cancels against psi_j exactly. The earlier lossless mean identity integral A_2=0 is compatible with (17), because psi_j is nonconstant and has zero azimuthal mean.

The argument also identifies the only nullity possibility for this formula on the fixed housing: N(vartheta)=0 exactly when g_delta(vartheta)=0. The nonzero case is the proof above. In the zero case D c_0=0 and c_0^*b(D)=0, so the exact derivative r[D] is also zero. Ac6's already selected antipodal source explicitly satisfies g_delta(bar theta)!=0. This observation is not a selection of another meridian.

**What survives at the actual finite-h first output.** Keep sigma=2pi/n, the old executed amplitude a_exec, the original polynomial f and Y_a(x)=x+a_exec f(x)nu_0(x). Its direction-dependent physical normal and surface density are still
\[
 \nu_a\circ Y_a=\frac{D\Psi_a^{-T}\nu_0}
                         {|D\Psi_a^{-T}\nu_0|},\qquad
 f_a\circ Y_a=f\,\nu_0\cdot(\nu_a\circ Y_a),\qquad
 j_a=\det D\Psi_a\,|D\Psi_a^{-T}\nu_0|.
\]
The transported current is a density: T_a J=j_a(J composed with Y_a). No old scalar conormal or old area is substituted at the new wall.

Use the complete signed source formula from CURRENT_MAGNITUDE_ADVICE:
\[
 S_n=\sigma^2L_2-\tfrac12\sigma^3L_3+V_n,
 \quad L_3=D_1c_0+r[D_1]E,
 \quad D_1=(\partial_\theta+\partial_\phi){\cal D}(\bar\theta,\pi),
\]
\[
 J_{n,0}=\sigma^2A_2-\tfrac12\sigma^3A_3+W_n,
 \quad A_3=\Im(L_3\overline{q_0}),\quad
 \|W_n\|_{H^{s-1}}\le\epsilon_{n,s}.                       \tag{18}
\]
Here V_n and epsilon_n,s retain the shifted-node Taylor remainder, full periodic quadrature, real row perturbations, feedback, nonlinear passive quotient and the quadratic current term. The actual deleted node remains (bar theta-sigma/2,pi-sigma/2). In particular its cubic term is not removed by (1).

For either fixed reference test psi=A_2 or psi=psi_j, set psi^a=psi composed with Y_a inverse. The exact current-wall physical error is
\[
 J_c-J_n=\Im(\overline{u_n}\Lambda_B V
                    -V\overline{c_n^\Sigma})
                         +\Im(\overline V\Lambda_BV),
 \quad V=E_\delta\eta_h,                                  \tag{19}
\]
where u_n=U_n|Sigma, c_n^Sigma=partial_N U_n, and Lambda_B is the **current complete** outgoing solver. The unchanged full source is
\[
 \eta_h=\nu_{\rm bg}
       +\sum_{l=1}^3c_{n,l}(\mu_{h,l}-\mu_{n,l})
       +\sum_{l=1}^3(c_h-c_n)_l\mu_{h,l},
\]
including all complex aperture masses and their zero-mass spreads, with
\[
 c_h-c_n=(A_n-ik\widehat G_h)^{-1}
                              (\delta b+ik\delta Gc_n).
\]
Consequently the source-functional price P_(psi^a) in the previous advice, equations (4),(14)–(17), still applies. Its optical subtraction centers the test by a constant and cancels the exact constant moment, including its quadratic term. It does not remove this nonconstant error automatically.

Including the already spent outer step gives the finite signed interval
\[
 \left|\int_\Sigma\psi^a J_c\,dS
 -\left[\sigma^2\langle\psi,A_2\rangle_0
       -\tfrac12\sigma^3\langle\psi,A_3\rangle_0\right]\right|
 \le \|\psi\|_{H^{1-s}}
       (\epsilon_{n,s}+\epsilon_{{\rm path},s})+P_{\psi^a},
\]
\[
 \epsilon_{{\rm path},s}
       =C_{{\rm path},s}a_{\rm exec}(\sigma^2+a_{\rm exec})^2.
                                                               \tag{20}
\]
The original paid step a_exec=O(sigma^2) gives the previous O(sigma^6) density-transport estimate with its full finite constant; it grants no extra source accuracy. Taking psi=A_2 recovers exactly
\[
 C_\sigma=\sigma^2N(\bar\theta)
                   -\tfrac14\sigma^3N'(\bar\theta).          \tag{21}
\]
Taking psi=psi_j instead has leading signed coefficient sigma^2 T_j>0, but retains -sigma^3 integral psi_j A_3/2. The azimuthal derivative portion of that pairing is zero by sine/cosine orthogonality; its meridional and passive-derivative terms are still included in A_3. There is no derivative of the test itself in this fixed-test pairing.

A lower bound for ||J_c|| follows only from the positive part of the absolute displayed coefficient in (20) minus its full right side, divided by ||psi^a||_(Z_s'). In particular neither (16) nor (17) establishes that this positive part is nonzero at the existing n,h. High test frequency may enlarge the physical kernel price and the dual/chart constants; those constants must not be suppressed.

For a specified outer-only allowance the comparison remains
\[
 (\hbox{paid finite-h lower bound})
       > H_s M_p(1+M_p)^2 e^3,\qquad
 M_p e<r_{\rm geo}.                                     \tag{22}
\]
The unchanged physical-source qualification only bounds E_plus at order sigma^2. It does not guarantee domination by the perhaps very small number in (16), pay the N' term at the old n, or turn P_(psi^a) into a cubic error. Likewise the full-X observation debit remains quadratic. No further n/h refinement or second use of the spent outer amplitude is made here.

Thus the isolated leading-current nullity question has a positive analytic witness at advice level. The finite-state magnitude separation remains a different, unproved inequality with all the original costs. The proof and read scopes are recorded in LEADING_CURRENT_NULLITY_READ_LEDGER.md.
