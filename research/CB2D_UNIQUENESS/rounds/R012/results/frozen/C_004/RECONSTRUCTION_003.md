# C003: reconstruction of frozen MAIN001 and A001

**CHECKPOINT.** Participating nonleading reconstruction, not a final full-branch audit. Same C identity and R012 activation as FIRST_REPORT_003.md. Requested gpt-6-astra/ultra; backend UNKNOWN; RH_MODE=RETHLAS_ONLY. This calculation does not independently accept C002, alter the original problem, or constitute two fresh nonauthor reconstructions. FIRST_REPORT_003.md was frozen before the later B002 read. B002 is treated separately in LATE_INPUT_ADDENDUM_003.md.

## 1. Fixed hypotheses, sources, and audit boundary

Keep the original pre-fixed k>0, d in S1, coefficient-one p=exp(ik d.x), original smooth Jordan materials D_j, connected own exteriors G_j, complete walls Gamma_j, and actual U_j=p+s_j and q_j=partial_nu_j U_j. Only s_j is outgoing. The normalization is

\[
\Phi(x,y)=\frac i4H_0^{(1)}(k|x-y|),\quad L\Phi=-\delta_y,\quad
s(r\theta)=\frac{e^{i\pi/4}e^{ikr}}{\sqrt{8\pi kr}}F(\theta)+O(r^{-3/2}).
\]

Thus W_j=p-S_jq_j and F_j(theta)=-integral_Gamma_j exp(-ik theta.x)q_j. In particular S_jq_j=p in D_j. These signs follow from L W_j=q_j delta_Gamma_j and the whole-plane outgoing uniqueness of W_j-p+S_jq_j. They do not let q_j be chosen freely.

For the primary claims assume the actual same-data X0 setting and the R001 finite comparison geometry explicitly used in the manuscripts. The filled envelope Omega has a Lipschitz Jordan boundary Sigma made of finitely many smooth exposed arcs with transverse vertices X. E is its connected exterior. Complete components C of Q_j=Omega minus cl(D_j) are connected bounded Lipschitz Jordan cells, with all boundary arcs A_C on Sigma and all remaining own-wall arcs B_C, endpoints retained. The outward cell normal is nu_* on A_C and -nu_j on B_C. The two colors have disjoint interiors in X0. Both colors have exposed arcs and there is a ball with closure in D1 intersect D2. We make no regularity assumption on the whole material intersection and no finiteness assumption on buried intersections.

On a cell the full real Dirichlet kernel E_C is finite-dimensional by compactness; use a complete real orthonormal basis phi_Cr and its complexification. For a full boundary trace f,

\[
\langle N_C\phi,f\rangle
=\int_C(\nabla\phi\cdot\nabla H-k^2\phi H),\qquad \operatorname{tr}H=f.
\tag{1}
\]

This is independent of H, belongs to H^(-1/2), and is complex bilinear. All equality modes, not merely the two actual phases, are retained. Actual v_C=U_j|C has zero full trace and

\[
v_C=\sum_r a_{C,r}\phi_{C,r},\qquad
N_Cv_C=q_*\text{ on }A_C,\quad N_Cv_C=-q_j\text{ on }B_C.
\tag{2}
\]

The supplied ACTIVE_FILLED_CELLS proves the complete-cell geometry from its stated exposed-geometry input, and proves the actual traces and envelope source interface. The exposed-geometry text proves its conclusions conditional on boundary finite order BO. The cited BOUNDARY_ORDER_AND_TRANSFER.md establishing BO is absent from this C workspace. Its historical availability to the authors is not our reading of it. Therefore this report reconstructs the downstream statements under the specified geometry; it does not newly verify the full original-hypotheses-to-geometry chain.

Dependencies actually used here are weak trace/extension and Green formulas on bounded Lipschitz domains, compact Dirichlet resolvent, smooth local boundary regularity, Helmholtz interior analyticity/UCP, Jordan separation, and outgoing exterior Dirichlet existence/uniqueness for a bounded Lipschitz Jordan obstacle with connected exterior at each real k>0. The last theorem requires no interior nonresonance: uniqueness follows from imaginary flux, Rellich and UCP; the standard exterior existence theorem is a stated analytic foundation, not a new theorem proved here. No external paper or historical acceptance label is substituted for a proof step.

The standard gluing statement is used only at its stated scope. Per-color zero extensions cancel q_*-N_Cphi_C on every exposed interface in the open G_j, whose compact tests miss the original-wall endpoints. Full zero Gamma_j trace and the original p at infinity identify the result by forward uniqueness. In the converse direction actual equal far fields identify U1 and U2 on E; full zero Sigma trace and exterior uniqueness identify this common field with U_*. Hidden other-wall arcs inside G_j are ordinary fluid curves, with no extra zero condition. This is calibration, not an exclusion.

## 2. MAIN P1: trace construction and its actual continuation domain

### Statement reconstructed

For one color j there exist finitely many y_l in a fixed common-material ball B0 and complex c_l such that

\[
h_j(x)=\sum_lc_l\Phi(x,y_l),\quad h_j(v)=0\ (v\in X),\quad
\sum_lc_lp(y_l)=1,
\]
\[
\langle N_C\phi,h_j1_{A_C}\rangle=0
\quad\text{for every }C\text{ of color }j,\ \phi\in E_C^\mathbb C.
\tag{3}
\]

The sharp notation in (3) describes a legitimate full boundary trace only after the endpoint conditions are proved.

### Endpoints and support

On each exposed arc choose smooth arclength endpoint interpolants ell_Cv, equal to 1 at their designated endpoint and 0 at the other endpoints. For y off the closed exposed arcs define

\[
f_{C,y}=
\begin{cases}
\Phi(x,y)-\sum_v\ell_{C,v}(x)\Phi(v,y),&x\in A_C,\\
0,&x\in B_C.
\end{cases}
\quad
K_{C,r}(y)=\langle N_C\phi_{C,r},f_{C,y}\rangle .
\tag{4}
\]

Each arc piece is smooth up to its endpoints, and both one-sided endpoint values of f are zero. The assembled function is H1 in the boundary arclength coordinate, hence H^(1/2) on the Lipschitz curve. An arbitrary function with merely a declared value zero at a point would not suffice; the piecewise smoothness and matching one-sided values are what suffice here.

On each compact set of y away from cl(A_j), y derivatives of f are bounded in boundary H1. Every term solves L_y=0 there. The continuous conormal functional can therefore be differentiated, giving L_yK=0. Local constant-coefficient regularity makes K real analytic there. Equivalently, all its possible distributional sources are supported on cl(A_j), including endpoints. No claim of a smooth density for that source is needed. In particular we do not split a general N_Cphi into an illicit sharply truncated conormal plus separately paired endpoint interpolants.

For large |y|, Phi and the finite x derivatives used in the boundary H1 estimate are O(|y|^(-1/2)), uniformly for x on the bounded boundary. Their y Sommerfeld remainders have the corresponding outgoing estimate. Thus f has the same outgoing H^(1/2) estimate and every K is outgoing O(|y|^(-1/2)). G_v(y)=Phi(v,y) has the same property. This argument keeps the complete Hankel kernel.

### Connectivity and nonmembership

Let A_j be all exposed arcs of color j and T_j=Sigma minus cl(A_j). The finite closed set cl(A_j) is a proper union of arcs of the Jordan curve Sigma. Omega and E are separately connected, and a little transverse path through any point of the nonempty open T_j connects them without meeting cl(A_j). Every additional gap attaches to these same two regions. Therefore

\[
\mathcal D_j=\mathbb R^2\setminus\overline{A_j}
\]

is connected and contains B0 and an exterior neighborhood of infinity. This is the actual continuation domain, not either original G_j alone and not the disconnected complement of Sigma.

If p on B0 were a finite linear combination of the K_Cr and G_v, the difference would be a Helmholtz solution vanishing on B0 in this connected domain. UCP would propagate equality to infinity, contradicting |p|=1 and decay of the finite outgoing combination. Hence

\[
p|_{B_0}\notin\operatorname{span}\{K_{C,r}|_{B_0},G_v|_{B_0}:C\text{ of color }j\}.
\tag{5}
\]

This is a paid same-domain nonmembership claim about p and this one-color function family. It is not a claim that the actual q_* is outside the normal space on A_C.

### Finite evaluations and pole placement

For functions f_1,...,f_M,P on B0 with P outside their span, put V=span{(f_1(y),...,f_M(y),P(y)):y in B0}. If V contains no nonzero vector with first M coordinates zero, projection to the first M coordinates is injective on V. The last coordinate is then a linear functional of the first M coordinates, extensible to C^M. Evaluating it at every y would put P in span{f_i}, contradiction. Thus a finite linear combination of evaluation vectors equals (0,...,0,1). At most M+1 vectors suffice after taking a basis of V; this is not a uniform bound across arbitrary kernels/geometries.

Apply this to all full-kernel K functions and all endpoint G functions. The G conditions give h_j(v)=0. Summing (4) with the coefficients c_l then cancels every endpoint subtraction exactly and gives (3). All poles lie in B0, a positive distance from both complete original walls and from every closed cell. Thus h_j is homogeneous on a neighborhood of every closed cell, not just on its exposed arcs.

**Finding:** P1 is valid under its explicitly stated finite geometry. No gap was found in the complement, weak regularity, endpoint construction, finite evaluation step or pole placement.

## 3. MAIN P1: normalization, conjugation, and compensation

### Complete original-source pairing

At every chosen pole, the three actual material-interior source identities are

\[
S_\Sigma q_*(y_l)=S_{\Gamma_1}q_1(y_l)=S_{\Gamma_2}q_2(y_l)=p(y_l).
\]

Symmetry of Phi, the finite sum and (3) give

\[
\langle q_*,h_j\rangle_\Sigma
=\langle q_1,h_j\rangle_{\Gamma_1}
=\langle q_2,h_j\rangle_{\Gamma_2}=1.
\tag{6}
\]

The complete second original wall is genuinely present, and the coefficient-one original p enters both the nondecay contradiction and the normalization. These are mathematical test poles, not a new physical incident field.

Conjugating (6) conjugates both factors, giving pairing of bar(q) with bar(h_j) equal to 1. If instead the outgoing h_j is left unchanged, the identity Phi-bar(Phi)=i J0/2 gives

\[
\langle\bar q,h_j\rangle_\Gamma
=\sum_lc_l\left[\bar p(y_l)+\frac i2
\int_\Gamma J_0(k|x-y_l|)\bar q(x)\,ds_x\right].
\tag{7}
\]

This holds for each of the three full source boundaries. Neither the c_l nor the kernel is silently conjugated, and the regular J0 contribution does not disappear. The two actual phases remain one fixed complex field; no positivity or modulus square follows from (6).

### The cut trace has a different pairing

Define chi_j=h_j on A_j and zero on T_j, and tau_j=h_j on T_j and zero on A_j. Piecewise smoothness and h_j(v)=0 make both full traces H1, hence H^(1/2). Under matching (2), full-kernel annihilation gives

\[
\langle q_*,\chi_j\rangle=0,\qquad \langle q_*,\tau_j\rangle=1.
\tag{8}
\]

Also Lh_j=0 in each closed cell neighborhood and v_C has zero full trace, so Green gives

\[
0=\langle N_Cv_C,h_j\rangle_{\partial C}
=\langle N_Cv_C,h_j1_{A_C}\rangle+
\langle N_Cv_C,h_j1_{B_C}\rangle.
\]

For cells of color j the first term is zero, hence so is the second. Thus on the complete Gamma_j the exposed contribution is 1 and its nonexposed contribution is 0. On Gamma_(3-j) the exposed contribution is 0 and the nonexposed contribution is 1. The two original sources remain indexed on buried coincident pieces. The tests produced for the two colors are different functions, so their two tables cannot be used to zero the same complementary pairing.

### Two colors close the support

For both colors together the union of closed exposed supports is Sigma. B0 now lies in the bounded component Omega of R2 minus Sigma. UCP from B0 no longer reaches infinity. More precisely, under matching, for y in Omega,

\[
\begin{aligned}
\sum_{C,r}a_{C,r}K_{C,r}(y)
&=\sum_C\int_{A_C}q_*(x)
\left[\Phi(x,y)-\sum_v\ell_{C,v}(x)\Phi(v,y)\right]ds_x\\
&=p(y)-\sum_v\beta_v\Phi(v,y),\\
\beta_v&=\sum_{C:v\in\partial A_C}\int_{A_C}\ell_{C,v}(x)q_*(x)\,ds_x.
\end{aligned}
\tag{9}
\]

These integrals use the actual L2 source supplied by the actual smooth original fields. They do not impose L2 regularity on every abstract conormal. A pointwise normal zero q_*(v)=0 says nothing about the displayed entire-arc moment beta_v. Deleting beta would change the formula.

Before endpoint splitting the right side is precisely the complete layer S_Sigma q_*. It equals p inside Omega and -s_* outside, with its genuine boundary source. Outgoingness outside therefore does not contradict an interior plane wave. The original source identity for a single allowed obstacle already defeats the abstract assertion that such a closed-source layer is impossible. This is a source-identity diagnostic, not a search for a same-data pair.

**First unsupported exclusion step:** replacing h_j by chi_j in (6), forcing (8)'s complementary 1 to zero without further information, or extending (5) through the closed source in (9). The manuscripts do not prove any of these steps. The compensation is an identity, not an added incompatibility.

## 4. A's trace characterization and exact adjoint source formula

### Full-kernel Fredholm proof

For chi compactly supported on the open A_C arcs, extend it by zero on the rest of the whole boundary. More generally require this full trace and its zero extension to Sigma to belong to H^(1/2). Choose an H1 lift H. The homogeneous Dirichlet extension h=H+w exists precisely when

\[
a(w,\psi)=-a(H,\psi),\quad
a(u,\psi)=\int_C(\nabla u\cdot\nabla\psi-k^2u\psi)
\]

is solvable on H1_0. Necessity is a(H,phi)=<Nphi,chi>=0 for every kernel vector. Conversely the full Dirichlet eigenbasis divides each nonresonant coefficient by lambda_n-k^2; near k^2 there are finitely many modes and the entire equality space is removed only by the compatibility conditions. At large n the denominator is comparable to 1+lambda_n, giving convergence in H1_0 for an H^(-1) right side. The solution is unique modulo the entire kernel.

The conormal restriction to any nonempty smooth open subarc is injective: zero value and zero conormal allow weak homogeneous zero extension through that subarc; the extension vanishes on an exterior open piece and hence by interior UCP locally and then throughout the connected cell. This proves independence of all conormal basis vectors, not a stable inverse bound.

### Direction and sign of the adjoint pairing

Let z_chi be the outgoing exterior Dirichlet solution with full Sigma trace chi and material-normal derivative g_chi. It is a mathematical test. For any outgoing field z with full value f and normal g, the layer representation yields

\[
F_z(\theta)=\int_\Sigma[-ik(\theta\cdot\nu_*)f-g]e^{-ik\theta\cdot x}\,ds.
\tag{10}
\]

The coefficient follows directly from the specified Hankel normalization. Bilinear Green for z and U_*=p+s_* on E intersect B_R gives

\[
\langle q_*,\chi\rangle
=\int_{\partial B_R}(z\partial_rU_*-U_*\partial_rz).
\]

The outgoing/outgoing Wronskian tends to zero. Alternatively its vanishing gives
integral_Sigma(-p g-chi(q_*-partial_nu p))=0. Both methods yield

\[
\langle q_*,\chi\rangle
=\int_\Sigma(\chi\,\partial_{\nu_*}p-pg_\chi)
=F_\chi(-d).
\tag{11}
\]

In particular the sign and direction are -d, not d. Where chi is zero, g_chi need not be zero; the last integral still uses all Sigma. Formula (11) uses the original p, not data from another incidence.

### The positivity shortcut is false at the stated mathematical level

The admissible compactly supported trace space is infinite-dimensional because only finitely many independent linear moments are imposed. The scalar map chi to F_chi(-d) is linear. Two independent admissible traces give a nonzero linear combination in its kernel (or one already lies there). Its nonzero trace ensures the outgoing field is nonzero; Rellich ensures its far field is not identically zero. The Hermitian energy identity nevertheless gives

\[
\Im\langle g_\chi,\bar\chi\rangle=\frac1{8\pi}\|F_\chi\|_2^2>0.
\tag{12}
\]

The constant is k times the squared modulus of the outgoing amplitude 1/sqrt(8 pi k). Thus positive total radiation need not give a nonzero prescribed observation value. This does not disprove existence of some separating admissible trace; it refutes a particular proposed implication.

## 5. Optical weight: exact endpoint and full-kernel costs

On Sigma, s_*=-p and partial_nu s_*=q_*-partial_nu p. Since the integral of d.nu_* over the closed Lipschitz curve is zero, (12) applied to s_* gives

\[
Q_*=\int_\Sigma\bar p q_*=-F(d),\qquad
\Im Q_*=-\frac1{8\pi}\|F\|_2^2<0.
\tag{13}
\]

Strictness follows because F=0 would give s_j=0 in the original connected G_j, contradicting the complete original wall p+s_j=0 and |p|=1.

The sharp trace bar(p) on A_C and zero on B_C jumps by modulus one at each meeting endpoint. Its local fractional seminorm contains a positive multiple of
integral_0^delta integral_0^delta (s+t)^(-2) ds dt, which diverges. With both variables cut below epsilon the integral is exactly

\[
\log\frac{(\delta+\epsilon)^2}{4\delta\epsilon}.
\tag{14}
\]

For bounded smooth cutoffs eta_C,epsilon vanishing near endpoints and equal to one outside their epsilon neighborhoods, eta bar(p) is legitimate, but its H^(1/2) norm is unbounded as epsilon decreases. On an actual same-data envelope, q_* is O(arclength distance) at the exposed vertices because it is a smooth original conormal along each incident arc and vanishes at the crossing. Thus the *scalar* sum of actual pairings is Q_*+O(epsilon^2); no bounded adjoint norm or strong trace limit follows.

For a complete real kernel basis write h_b=Nphi_b on A_C. Its distributional independence implies that real compactly supported tests psi_a can be selected with M_ba=<h_b,psi_a> invertible: otherwise a nonzero real row annihilates every test and contradicts independence. Set

\[
r_b=\langle h_b,\eta\bar p\rangle,\qquad
c=M^{-1}r,\qquad
\chi_C=\eta\bar p-\sum_a c_a\psi_a.
\tag{15}
\]

Then chi_C annihilates the whole kernel. The source pairing after correction is exactly

\[
\sum_C\langle q_*,\chi_C\rangle
=I_\epsilon-\sum_{C,a}c_{C,a}\langle q_*,\psi_{C,a}\rangle.
\tag{16}
\]

If q_*|A_C=sum_b t_b h_b, the correction on that cell is t^T M c=t^T r=<q_*,eta bar(p)>. Thus every corrected pairing is zero and the corrections carry the whole original optical moment. No sign or smallness estimate contradicting this equality has been paid.

For comparison MAIN uses a body source instead of changing the trace. For b_r=<Nphi_r,eta bar(p)> choose

\[
\mathfrak f_C=-\sum_r b_r\phi_r,\quad
Lh_C=\mathfrak f_C,\quad\operatorname{tr}h_C=\eta\bar p.
\tag{17}
\]

For any lift ell, <Lell,phi_r>=-b_r, so mathfrak(f)-Lell is orthogonal to the whole kernel and the nonresonant inverse solves the problem. If ell=eta bar(p), the complete lift forcing is bar(p)(Delta eta-2ik d.grad eta). For actual v_C,

\[
\int_C v_C\mathfrak f_C=-\langle N_Cv_C,\eta\bar p\rangle
=-\sum_ra_{C,r}b_r.
\tag{18}
\]

Summing both colors and taking only the actual scalar pairings to the limit gives F(d) and its positive imaginary part ||F||^2/(8 pi). This is consistent with (16): the resonance is paid through a body source in one construction and through a trace correction in the other. There is no assertion of uniformly bounded h_C or mathfrak(f)_C. Whole-cell Green also gives integral_A bar(p)q_*=integral_B bar(p)q_j, so the second complete wall is not absent.

**First unsupported line:** a nonzero (13) implies a nonzero (16), or all the sources in (17) can be set to zero. The endpoint defect alone is not the whole issue; even legitimate traces have the full resonant correction.

## 6. A's complete characteristic, cutoff, and cap calculations

For rho.rho=-k^2, H_rho=exp(rho.x) solves LH=0. Complete-cell Green gives

\[
\int_{A_C}q_*H_\rho=\int_{B_C}q_jH_\rho.
\tag{19}
\]

To impose zero trace on the second wall, let eta be a smooth cutoff near cl(C), zero near B_C and all relevant endpoints. G=eta H has

\[
f_\rho=LG=(\Delta\eta+2\rho\cdot\nabla\eta)H_\rho,\quad
\langle N\phi,\operatorname{tr}G\rangle=-\int_C\phi f_\rho .
\tag{20}
\]

The full-kernel projection P_k cannot be omitted. The zero-trace correction satisfying Lw=-(I-P_k)f_rho leaves L(G+w)=P_k f_rho. Pairing with actual v_C yields

\[
\int_{A_C}q_*\eta H_\rho
=-\int_Cp f_\rho+
\int_{\Gamma_j}q_j(y)\int_C\Phi(x,y)f_\rho(x)\,dx\,ds_y.
\tag{21}
\]

The logarithmic kernel is locally integrable and the cutoff is smooth on a bounded cell, so for each finite rho this substitution and integration are legitimate. Both original p and the complete original-wall source remain, with the regular part of Phi and both cutoff derivatives. Large |rho| does not annul a fixed-frequency resonant projection or prove either term negligible.

For the optional cap assume an actual regular level h strictly above sup_B_C x.w, choose C_h=C intersect {x.w>h}, and retain every cut interval T_h at x.w=h and every exposed cap arc A_h. This extra cap condition is not assumed for general X0. With rho=tau w+i sqrt(tau^2+k^2)w_perp and the cap's outward normal n,

\[
\int_{A_h}q_*H_\rho
=\int_{T_h}(v_C\partial_nH_\rho-H_\rho\partial_nv_C),
\tag{22}
\]
\[
\left|\int_{A_h}q_*H_\rho\right|
\le e^{\tau h}\bigl(|\rho|\|v_C\|_{L^1(T_h)}
+\|\partial_nv_C\|_{L^1(T_h)}\bigr).
\tag{23}
\]

The sign follows from zero v on A_h and the full Green boundary sum. Regularity and the strict B gap ensure finitely many transverse endpoints and a Lipschitz cap; endpoints create no atoms in weak Green. Substitution of v=p-S_jq_j makes the right side of (22)

\[
\int_{T_h}p[\partial_nH_\rho-ik(d\cdot n)H_\rho]
-\int_{\Gamma_j}q_j(y)\int_{T_h}
[\Phi(x,y)\partial_nH_\rho-H_\rho\partial_{n,x}\Phi(x,y)]\,ds_xds_y.
\tag{24}
\]

The cut stays away from the complete own wall, so this has no source-on-cut ambiguity. There is no established comparison making the second term smaller. An upper bound (23) does not prove a support-point lower bound.

## 7. A's disk diagnostic, including the entire mode estimate

### Scope and exact fields

This is one disk under the same k,d and coefficient-one p, used only to test the stated analytic inference. It is not a two-obstacle configuration or a restriction of the target to disks. Let its radius be a and z=ka. Expanding the exact original plane and satisfying the full wall gives

\[
U(r,\alpha)=\sum_{n\in\mathbb Z}i^ne^{-in\theta_d}
\left[J_n(kr)-\frac{J_n(z)}{H_n^{(1)}(z)}H_n^{(1)}(kr)\right]e^{in\alpha}.
\]
\[
q(\alpha)=\sum_{n\in\mathbb Z}\frac{-2i}{\pi a}
\frac{i^ne^{-in\theta_d}}{H_n^{(1)}(z)}e^{in\alpha},\quad
F(\theta)=4i\sum_{n\in\mathbb Z}\frac{J_n(z)}{H_n^{(1)}(z)}
e^{in(\theta-\theta_d)}.
\tag{25}
\]

The Wronskian J_n H_n'-J_n'H_n=2i/(pi z) makes the derivative sign -2i/(pi a H_n). Real z>0 cannot be a zero of H_n because the real J_n,Y_n Wronskian is 2/(pi z). To obtain the far field without interchanging a fixed-order radial asymptotic with infinitely many modes, insert the uniformly convergent q series into the complete source formula and use

\[
\int_0^{2\pi}e^{-iz\cos(\alpha-\theta)}e^{in\alpha}\,d\alpha
=2\pi(-i)^nJ_n(z)e^{in\theta}.
\]

This gives the 4i coefficient in (25).

### Uniform control in mode number

The defining series gives |J_n(z)|<= (z/2)^n exp(z^2/4)/n! for n>=1. Taking the integer order limit in
Y_nu=(cos(pi nu)J_nu-J_-nu)/sin(pi nu), by differentiating the convergent J power series, gives the exact Y_n expansion

\[
-\frac1\pi\sum_{m=0}^{n-1}\frac{(n-m-1)!}{m!}(z/2)^{2m-n}
+\frac2\pi\log(z/2)J_n(z)
-\frac1\pi\sum_{m\ge0}
\frac{(-1)^m[\psi(m+1)+\psi(n+m+1)](z/2)^{n+2m}}{m!(n+m)!}.
\tag{26}
\]

Here psi(l+1)=sum_(r=1)^l 1/r-gamma. All finite principal-part terms have the same negative sign. Its first magnitude is (n-1)!(2/z)^n/pi. The rest of (26) is bounded by
C_z(1+log(n+1))(z/2)^n/n!, using (n+m)!>=n! and
|psi(n+m+1)|+|psi(m+1)|<=C+log(n+1)+2m.
The ratio of this bound to the first principal term tends to zero. Hence, for large n,
|H_n|>=|Y_n|>=(n-1)!(2/z)^n/(2 pi). Enlarge the constant for the finitely many smaller n to obtain

\[
\left|\frac{J_n(z)}{H_n^{(1)}(z)}\right|
\le C_z\frac{(z/2)^{2n}}{n!(n-1)!}.
\tag{27}
\]

The same estimates bound 1/H_n factorially and justify the q series. Negative orders have the same ratio, because both J_-n and H_-n acquire (-1)^n. No Fourier order has been dropped.

### Complex direction and exact failure level

Set theta=phi+it, t>=0. The direction vector is
cosh(t)e_phi+i sinh(t)e_phi_perp, so the real growth vector of exp(-ik theta.x) is tau e_phi_perp with tau=k sinh t. Let b=(z^2/4)e^t. From all positive and negative orders in (25),

\[
|F(\phi+it)|\le C_z\left[1+\sum_{n\ge1}\frac{n b^n}{(n!)^2}\right]
\le C'_z[1+\sqrt b\,e^{2\sqrt b}].
\tag{28}
\]

For the last inequality put x=sqrt(b). The sum is x times
sum_(n>=1) x^(2n-1)/((n-1)!n!), a subseries of x e^x e^x. The full series is locally uniformly convergent at every complex angle and agrees with the complete boundary transform by analytic continuation from real angles. Since sqrt(b)=O(e^(t/2)) and tau is asymptotic to k e^t/2,

\[
\limsup_{t\to\infty}\frac{\log^+|F(\phi+it)|}{k\sinh t}=0.
\tag{29}
\]

The disk support function is a>0. The actual q is analytic by its factorial coefficients and is not identically zero: otherwise its full source formula would give p=0 in the disk. Choose a direction whose unique support point has q nonzero. Formula (29) still applies. Therefore the inference “unique smooth supporting point and nonzero actual q imply geometric support exponential type” is false even with the complete original plane retained.

No second complete zero wall was supplied by this example. It cannot refute a stronger theorem whose essential additional hypothesis is full two-wall matching. Nor does it assert that no other support/phase argument can ever work. It rejects exactly the stated lower-bound inference.

## 8. Direct MAIN/A confluence executed here

For P1 let chi_j and tau_j be as in (8). Its poles lie inside Omega, so h_j is homogeneous and outgoing on E. Uniqueness of the exterior Dirichlet problem gives

\[
z_{\chi_j}+z_{\tau_j}=h_j,\qquad
F_{\chi_j}(\theta)+F_{\tau_j}(\theta)
=\sum_l c_le^{-ik\theta\cdot y_l}.
\tag{30}
\]

At -d the right side is exactly 1. Under matching, (11) and (8) give 0+1 on the left. Thus A's adjoint formula does not upgrade MAIN's normalization to an exposed separator. Equation (30) is a full-angle cross-check using actual source information; any Hermitian norm taken from it retains the cross term 2 Re integral F_chi bar(F_tau). There is no independently known sign forcing it away.

This step is C's new confluence calculation. It is not an independently audited author patch, and it is not a new exclusion. No stronger route with an executable noncircular exclusion step emerged from these two manuscripts.

## 9. Findings, first open arrow, and reproduction

Keep P1 and its nonzero full-source normalization; keep the exact endpoint, full-kernel and source costs. A's adjoint zero-at-one-direction construction and disk example are exact diagnostics at different mathematical levels. The first is a mathematical-test-space counterexample to an energy inference; the second is a one-obstacle original-p example against a support-growth inference. Neither is a physical same-data counterexample.

No asserted scoped formula above was found false. The upstream BO dependency was not supplied and is not newly audited. The unproved exclusion transition is from these original-source identities to failure of simultaneous full exposed normal membership for both colors. Complete X0, general X2, N2, M and original CB2D remain unproved; no configuration class was excluded by this reconstruction.

Reproduction is analytic: start with (1)'s conormal sign; construct (4) before any sharp arc restriction; use the exact connected complement in (5); verify the finite evaluation projection argument; compute (6)--(9) with all endpoints and conjugations; check the -d substitution in (10); use the full spectral complement in (15)--(18); retain (21) and both terms of (24); then derive (26)--(29) for all integer modes. No numerical certificate, external experiment, theorem-search call, nested model, formal proof or whole-problem verifier is claimed.
