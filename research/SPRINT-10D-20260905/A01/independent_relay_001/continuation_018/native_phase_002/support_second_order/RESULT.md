# Second-order compatibility at the complex-dipole sphere pair

Terminal verdict: `CHECKPOINT`.

RH_MODE=RETHLAS_ONLY. Required model gpt-6-astra/ultra; effective backend identity UNVERIFIED. This is bounded reused support, not a new research lead or final independent verifier. No verifier call was made. All phase-1 files remain frozen. All new artifacts are in this owned phase-2 support folder, with native memory records tagged `phase002_support_second_order`.

## Result and scope

The second-order self-phase degree-one null row vanishes identically by shell flux conservation, even after arbitrary homogeneous first-order velocities are added. It supplies no positive obstruction. The higher self-phase rows and the paired azimuthal sectors (-1,3) impose explicit nontrivial range and pole-divisibility conditions, derived below.

A real 180-digit finite-section diagnostic produces large higher self-phase coefficients, stable across several cutoffs. It suggests a second-order smooth-range obstruction for the selected first-order solution. It does not certify one: the incident and first-order tails are truncated in that computation, and the entire homogeneous first-order solution space has not been exhausted. One explicit radial homogeneous direction is shown unable to change the tested higher self-phase rows or (-1,3) forcing; no such assertion is made for all homogeneous directions.

Everything here concerns continuation from the auxiliary incidence q0. It neither constructs nor excludes the original arbitrary smooth physical obstacle pair for the prescribed plane wave.

## Inputs, normalization, and declared hypotheses

Read-only exposure was limited to the explicit follow-up packet and the five newly authorized files under `continuation_018`: `dipole_full_tail/{REDUCTION.md,PROBE.py,OUTPUT.json}` and `shape_all_mode_probe/{PROBE.py,README.md}`. No other outside-workspace file was inspected. The two executable sources were copied byte-for-byte into this folder's `sources/` tree before import; the original sources were not executed or modified. Their finite-section results are historical author computations, not exact range certificates.

Use dimensionless r=k|x| and choose the polar axis to be the prescribed d. The original coefficient-one plane is p=exp(i r mu), mu=cos(theta), and s=sqrt(1-mu^2). The auxiliary field is

q0(r,theta,phi)=j1(r)s exp(i phi).

Let a<b be the first two positive roots of j1. Thus the corresponding physical radii are a/k,b/k; the following derivatives are in dimensionless r. No change to the coefficient of p is made. Define gamma_R=j1'(R), R=a,b, and zeta=s exp(i phi). The simple roots have gamma_R!=0.

Assume a putative C2 continuation has radial boundary graphs and common total-field derivatives

\[
r_R(t,\omega)=R+t\rho_R(\omega)+\tfrac12t^2\eta_R(\omega)+o(t^2),
\quad U_t=q_0+tW+\tfrac12t^2V+o(t^2),
\tag{1}
\]

with real smooth rho_R,eta_R. The prescribed incidence is q_t=q0+t(p-q0), so V has **zero incident part** and must be outgoing. W and V must solve Helmholtz in the shell and have the smooth traces needed below. These are necessary hypotheses for this local continuation test, not assertions that such a family exists.

For the selected first-order representative in the packet,

\[
W=-q_0+A(r,\mu)+B(r,\mu)e^{2i\phi},
\quad A(a)=f=s^2g_a,\quad B(a)=\overline f,
\quad A(b)=F=s^2g_b,\quad B(b)=\overline F.
\tag{2}
\]

A has incident part p and an outgoing correction; B exp(2i phi) is outgoing. The exact first-order range proof is the lead's separate responsibility. All formal consequences here are conditional on the exact full first-order field, not the finite sections.

## 1. Full second-order physical boundary equation

Taylor expansion of U_t(r_R(t,omega),omega)=0 gives

\[
W_R+\rho_R\gamma_R\zeta=0,
\tag{3}
\]

\[
V_R+2\rho_R\partial_rW_R+
\rho_R^2\partial_r^2q_0(R)+\eta_R\gamma_R\zeta=0.
\tag{4}
\]

The spherical-Bessel radial ODE at a zero yields j1''(R)=-2gamma_R/R. Hence

\[
V_R-H_R=-\gamma_R\zeta\sigma_R,
\quad H_R=-2\rho_R\partial_rW_R,
\quad \sigma_R=\eta_R-2\rho_R^2/R\in C^\infty(S^2;\mathbb R).
\tag{5}
\]

Equation (5), including smooth divisibility at both poles, is the exact second-order compatibility condition. It must not be weakened to a phase equation only away from the poles.

For (2), equation (3) gives

\[
\rho_R=-\frac{f_Re^{-i\phi}+\overline{f_R}e^{i\phi}}{\gamma_Rs}
=-\frac{s}{\gamma_R}\left(g_Re^{-i\phi}+\overline{g_R}e^{i\phi}\right),
\quad f_a=f,\ f_b=F.
\tag{6}
\]

The contribution -q0 to W_r is parallel to gamma_R zeta times the real rho_R, and can be absorbed into the real acceleration in (5). Thus, for the representative (2), use the equivalent forcing

\[
\widetilde H_R=-2\rho_R\left(A'_R+B'_Re^{2i\phi}\right).
\tag{7}
\]

Explicitly, the corresponding acceleration is eta_R-2rho_R^2/R-2rho_R. The only azimuthal sectors of (7) are

\[
H_{R,-1}=\frac{2f_RA'_R}{\gamma_Rs},\qquad
H_{R,1}=\frac{2(\overline{f_R}A'_R+f_RB'_R)}{\gamma_Rs},\qquad
H_{R,3}=\frac{2\overline{f_R}B'_R}{\gamma_Rs}.
\tag{8}
\]

These signs follow directly from (6), and the factor 2 comes from the second derivative convention in (1). Because B'_R=s^2 times a smooth axisymmetric amplitude, H_-1 and H_1 are s times smooth functions and H_3 is s^3 times a smooth function.

## 2. Self-phase m=1: exact scalar rows

Write an azimuthal field as sum_m v_m(mu)exp(i m phi). Reality of (V-H)/(s exp(i phi)) makes sector m=1 self-conjugate:

\[
\operatorname{Im}V_{R,1}=h_R:=\operatorname{Im}H_{R,1},
\qquad (V_{R,1}-H_{R,1})/s\in C^\infty([-1,1];\mathbb R).
\tag{9}
\]

Use the Condon-Shortley associated Legendre basis P_l^1=-s P_l', l>=1. Define

\[
t_l=\frac{h_l^{(1)}(b)}{h_l^{(1)}(a)}=r_l+iI_l,
\quad h_R=\sum_{l\ge1}h_{R,l}P_l^1,
\quad V_{a,1}=\sum_{l\ge1}(x_l+i h_{a,l})P_l^1,
\quad x_l\in\mathbb R.
\]

Outgoing propagation gives V_b,1=T1 V_a,1. Therefore every order satisfies the exact real row

\[
\boxed{I_l x_l=\mathcal R_l:=h_{b,l}-r_lh_{a,l}.}\tag{10}
\]

If I_l=0, the necessary condition is R_l=0; x_l is then free. Do not assume that l=1 is the only zero of I_l without a separate spectral proof. At each I_l!=0, x_l=R_l/I_l. Smoothness requires the entire coefficient sequence to decay faster than every power of l. In particular, success of each finite row is not a range certificate for the smooth outgoing field.

For (2), write

\[
h_R=s\,e_R(\mu),\quad
e_R=\frac2{\gamma_R}\operatorname{Im}
\left(\overline{g_R}A'_R+g_RB'_R\right).
\]

The exactly normalized computable functional is

\[
\boxed{h_{R,l}=-\frac{2l+1}{2l(l+1)}
\int_{-1}^{1}(1-\mu^2)P_l'(\mu)e_R(\mu)\,d\mu.}\tag{11}
\]

This is suitable for certified tail bounds, exact polynomial integration, or rigorously enclosed quadrature. A route-local incompatibility certificate could prove R_l!=0 at an exact I_l=0, or prove that the sequence R_l/I_l is not rapidly decaying. A large but finite value, by itself, proves neither failure.

## 3. The degree-one null row vanishes, including homogeneous sectors

At j1(R)=0 the Wronskian gives

\[
-\gamma_R y_1(R)=R^{-2},\qquad
t_1=\frac{y_1(b)}{y_1(a)}
=\frac{a^2\gamma_a}{b^2\gamma_b}\in\mathbb R.
\tag{12}
\]

For the selected representative set

\[
Q_R=\operatorname{Im}\int_{-1}^{1}
\left(\overline{f_R}A'_R+f_RB'_R\right)d\mu.
\]

Both A and B exp(2i phi) solve Helmholtz in the shell; applying the imaginary part of Green's identity to each, or to their sum, yields

\[
b^2Q_b=a^2Q_a.\tag{13}
\]

Since P1^1=-s, equation (11) gives h_R,1=-3Q_R/(2gamma_R). Consequently

\[
\boxed{\mathcal R_1=-\frac32
\left(\frac{Q_b}{\gamma_b}-t_1\frac{Q_a}{\gamma_a}\right)=0.}\tag{14}
\]

This cancellation is not a consequence of dropping first-order homogeneous directions. For an arbitrary first-order W and real rho satisfying (3), use the full forcing H=-2rho W_r and define

\[
Q_R=\frac1{2\pi}\operatorname{Im}\int_{S^2}\overline{W_R}\partial_rW_R\,d\omega.
\]

The m=1 Fourier coefficient of H satisfies

\[
\int_{-1}^{1}s\,\operatorname{Im}H_{R,1}\,d\mu
=\frac{2Q_R}{\gamma_R},
\]

because Wbar=-gamma_R s exp(-i phi)rho. The same normalization, (12), and flux conservation again give (14). All azimuthal sectors contribute to Q_R. Thus the l=1 condition is identically zero for every exact compatible first-order field in the stated class.

There is no positive quadratic obstruction in this scalar row. Reading a small nonzero finite-section value of R_1 as an obstruction would contradict this identity and instead expose approximation or algebra error. The identity does not imply the higher rows (10) have smooth solutions.

## 4. Paired m=-1,3 compatibility with the correct pole class

Reality around phase exp(i phi) pairs m with 2-m. Thus

\[
V_{R,3}-H_{R,3}=\overline{V_{R,-1}-H_{R,-1}}.
\tag{15}
\]

Let C_R=H_R,3-overline(H_R,-1). For (8),

\[
\boxed{C_R=\frac{2\overline{f_R}}{\gamma_Rs}
\left(B'_R-\overline{A'_R}\right).}\tag{16}
\]

Here C_R lies in s C-infinity, generally not in s^3 C-infinity. Let z=V_a,-1 and e=V_a,3. Equation (15) at a says e=bar z+C_a. Since |m|=1 propagates by T1 and m=3 by T3, the outer equation is

\[
(T_3-\overline{T_1})\overline z=C_b-T_3C_a.
\]

The cleaner exact range formulation, with the pole class in the unknown, is

\[
\boxed{(T_3-\overline{T_1})e=C_b-\overline{T_1}C_a,
\qquad e\in s^3 C^\infty([-1,1]).}\tag{17}
\]

Then z=overline(e-C_a) lies in s C-infinity. Taking e as an arbitrary smooth m=1 amplitude rather than an m=3 amplitude loses essential critical-pole conditions.

### Exact associated-Legendre connection and all-mode rows

Define

\[
\mathcal K_{13}u=s^3\frac{d^2}{d\mu^2}(u/s),
\quad u\in sC^\infty([-1,1]).
\]

It maps onto s^3 C-infinity by two integrations, with kernel span(s,s mu), and

K13 P_l^1=P_l^3, so T3 K13=K13 T1. Hence write e=K13 G and obtain

\[
(\mathcal K_{13}T_1-\overline{T_1}\mathcal K_{13})G
=C_b-\overline{T_1}C_a=:D.
\tag{18}
\]

The exact connection identity is

\[
\boxed{\mathcal K_{13}P_l^1
=-(l-1)(l-2)P_l^1+
4\!\sum_{\substack{1\le j\le l-2\\l-j\ {\mathrm{even}}}}(2j+1)P_j^1.}\tag{19}
\]

Proof: start from the polynomial identity (1-mu^2)P_l''=-l(l-1)P_l+2 sum_(j<l,same parity)(2j+1)P_j and from mu P_l'=lP_l+sum_(j<l,same parity)(2j+1)P_j. Differentiate both, multiply by -s, and use P_j^1=-sP_j'. The diagonal becomes -l(l-1)+2(l-1)=-(l-1)(l-2), and the two lower sums add to the coefficient 4. This proves all orders, including the vanishing l=1,2 cases.

If G=sum_(l>=1)G_lP_l^1 and D=sum D_jP_j^1, (18) is

\[
4(2j+1)\sum_{\substack{l\ge j+2\\l-j\ {\mathrm{even}}}}(t_l-\overline t_j)G_l
-2i(j-1)(j-2)I_jG_j=D_j,\quad j\ge1.
\tag{20}
\]

All sums converge for smooth G. To use the same tail machinery as the lead's first-order equation, put

q_j=(j-1)(j-2)/[2(2j+1)], E_j=D_j/[4(2j+1)],

and H_j=sum_(l>=j,same parity)G_l. Then the exact parity-tail recurrence is

\[
-iq_jI_jH_j+
[t_{j+2}-\overline t_j+iq_jI_j+iq_{j+2}I_{j+2}]H_{j+2}
-i(2+q_{j+2})I_{j+2}H_{j+4}=E_j-E_{j+2}.
\tag{21}
\]

The parities now start at j=1 and j=2; the integration freedoms G_1,G_2 do not enter (18). Recurrence (21) is equivalent to the original rows only with sufficient tail decay and residual decay, exactly as for the first-order reduction. No paired-sector positivity or automatic solvability is asserted.

## 5. Critical-pole identities

The complete invariant condition is that F_R:=V_R-H_R be divisible by zeta=s exp(i phi), with real smooth quotient. In local tangent coordinates X=s cos(phi), Y=s sin(phi), valid near either pole, zeta=X+iY. Thus

\[
F_R(0)=0,\qquad
\partial_YF_R(0)=i\partial_XF_R(0),\qquad
\operatorname{Im}\partial_XF_R(0)=0.
\tag{22}
\]

Higher jets must come from multiplication by X+iY of a real smooth function; (22) alone is not the full condition. For the selected first-order representative rho_R vanishes at both poles and H_R there is zero, so V_R must vanish at both poles. If a homogeneous first-order velocity has nonzero pole value, instead the exact requirement is

V_R(pole)=-2rho_R(pole) W_r(R,pole);

it is incorrect to retain V_R(pole)=0 without that restriction.

In the (-1,3) pair, (15) sharpens smoothness to

\[
V_{R,-1}-H_{R,-1}\in s^3C^\infty,
\quad
\left.(V_{R,-1}-H_{R,-1})/s\right|_{\mu=\pm1}=0.
\tag{23}
\]

For (8), this is the explicit endpoint condition

\[
\left.V_{R,-1}/s\right|_{\mu=\pm1}
=\left.2g_RA'_R/\gamma_R\right|_{\mu=\pm1}.
\]

Equations (17)-(19) build (23) into the unknown class, rather than checking a finite number of polar samples.

## 6. Homogeneous first-order directions: what can and cannot be fixed

Let W* be the representative (2), and let Z be any outgoing homogeneous first-order field such that

Z_R=-gamma_R zeta xi_R, with xi_R real and smooth on both spheres.

Then W=W*+Z and rho=rho*+xi are equally valid first-order candidates. The second-order forcing changes by

\[
H=H^*-2\rho^*Z_r-2\xi W_r^*-2\xi Z_r,
\tag{24}
\]

modulo a real multiple of gamma_R zeta. Therefore the rows (10) and (20) are quadratic functions of homogeneous velocity parameters. A claimed obstruction must hold for every allowable homogeneous choice, or explicitly be scoped to a chosen representative. The l=1 cancellation in Section 3 already covers them all.

One exact nonzero homogeneous family is available without classifying the rest:

\[
Z_\lambda(r,\omega)=\lambda\frac{h_1^{(1)}(r)}{h_1^{(1)}(a)}s e^{i\phi},
\quad\lambda\in\mathbb R.
\tag{25}
\]

Its inner and outer trace amplitudes are lambda and lambda t1, both real. The corresponding velocities are the constants xi_a=-lambda/gamma_a and xi_b=-lambda t1/gamma_b. Against W* in (2), the cross terms in (24) occupy m=0,2, while the lambda-squared term occupies only m=1 with angular amplitude proportional to s, hence degree l=1. The contribution involving -q0 is phase-parallel and has no imaginary self row. Consequently (25) changes neither the m=1 rows with l>=2 nor the (-1,3) forcing for this representative.

This explicit freedom cannot repair an obstruction found in those rows. It is **not** the whole homogeneous solution space unless an independent argument proves that. Other paired homogeneous sectors can modify the quadratic products and may repair them.

For a finite or controlled infinite real family Z=sum lambda_nu Z_nu, equation (24) gives exact affine-quadratic row coefficients by applying (11), or the projection in (20), to each cross product. That supplies a direct route to a certificate uniform over a known homogeneous kernel, without setting its coordinates to zero.

## 7. Executed diagnostics and their limits

`EXACT_IDENTITIES.py` checks (19), after division by s, with rational polynomial arithmetic at every degree 1 through 31. The actual run exited 0 with every assertion passing. Its source, JSON, and raw stdout are retained. The derivation of (19), not those finite checks, proves the all-degree identity.

`SECOND_ORDER_PROBE.py` reuses owned byte copies of the authorized first-order Decimal recurrence and its elementary Bessel routines. It reconstructs finite G, f, radial derivatives A', B', evaluates the angular products in (11) as polynomials, and integrates each monomial exactly at 180-digit Decimal precision. No angular quadrature or new package is used. N=20,32,48 runs and extended N=64,80 runs exited 0; all raw logs and outputs are retained.

The calculation imposes an artificial zero first-order tail. It also truncates the incident Legendre expansion at N+1 in the reconstructed diagnostic field. At b it chooses g_b from conjugate(B_b)/s^2, enforcing pole divisibility, and separately reports the mismatch A_b-conjugate(B_b). Consequently its finite polynomial trace-defect bound is **not** a rigorous bound for the full incident and first-order infinite tails. The exact formulas above retain the full coefficient-one plane; the numerical diagnostic does not replace them.

In the N=80 run, the finite outer trace mismatch coefficient-sum bound is approximately 3.83e-42; the l=1 self-row defect is approximately -9.70e-73. The actual flux difference of the finite Helmholtz fields is about -1.02e-167, consistent with finite-precision conservation. These values do not certify any physical solution.

Selected required real inner coefficients x_l=R_l/I_l were:

| l | N=64 | N=80 |
|---|---:|---:|
| 20 | 7.150270818481e14 | 7.150270818481e14 |
| 24 | 5.348308570060e19 | 5.348308570060e19 |
| 32 | -1.082565466516e30 | -1.082565466516e30 |
| 40 | -2.524972416605e41 | -2.524972416605e41 |
| 48 | -9.159418855812e52 | -9.159418855812e52 |

This is useful evidence for where a rigorous second-order range test should focus. It is not proof of non-decay for the exact infinite sequence, and it says nothing decisive about every homogeneous first-order completion. The first section at N=20 has a finite outer polynomial mismatch bound exceeding 5, and must not be treated as a nearly compatible first-order field merely because projected recurrence residuals are small. Its real output is preserved.

## Primary grounding and dependency checks

Actual native theorem-search calls were made for the second-order boundary/flux claim and the paired raising operator. They returned no directly applicable result, and no returned elasticity, kinetic, or physical-optics theorem was imported. The Taylor expansion and Green identity above are derived directly.

Public primary source `paper_id=NIST-DLMF`, arXiv id not applicable:

- The complete Ferrers/Condon-Shortley identity P_l^m(mu)=(-1)^m(1-mu^2)^(m/2)d^m P_l/dmu^m for integer 0<=m<=l, -1<mu<1 is DLMF 14.7.8. Rodrigues' formula for P_l is 14.7.13. The formulas and surrounding distinctions between Ferrers functions on (-1,1) and associated Legendre functions outside that interval were read at https://dlmf.nist.gov/14.7. Here the symbol P_l^m means the Ferrers function with precisely that real-interval convention.
- The complete fixed-order orthogonality formula is integral_-1^1 P_l^m P_n^m dmu = 2(n+m)!/[(2n+1)(n-m)!] delta_ln for integers l,n>=m>=0, DLMF 14.17.6, read at https://dlmf.nist.gov/14.17. At m=1 it gives the normalization in (11); alternatively that case follows by integrating the Legendre differential equation against another P_n.
- The complete spherical Wronskian is j_l(r)y_l'(r)-j_l'(r)y_l(r)=r^-2 for positive real r and integer l>=0, DLMF 10.50.1, read with its proof note at https://dlmf.nist.gov/10.50. The proof note derives the r^-2 form from the ODE and fixes the constant from the elementary leading terms. At l=1 the displayed elementary sin/cos formulas also verify it directly. No sign is inferred from an unverified numerical phase.
- Spherical derivative recurrence f_l'=l f_l/r-f_(l+1) for f=j,y,h^(1), l>=0, r>0 is DLMF 10.51.2, read at https://dlmf.nist.gov/10.51 and used in the executable derivative evaluation. Its proof follows by substituting the half-integer Bessel definitions into the Bessel recurrence, or differentiating the elementary finite/power series.

The exact original problem statement is the existing authoritative input. The newly authorized source reduction is used only as the conditional first-order setup, and its finite computations remain expressly noncertifying. Raw searches and primary-page output are persisted in native memory and `SEARCH_OUTPUTS.json`.

## Reproducibility and one first open arrow

Run the installed interpreter on `EXACT_IDENTITIES.py` and `SECOND_ORDER_PROBE.py` in this folder. For the extended run, `RUN_EXTENDED.py` reproduces N=64,80. All imports resolve to owned source copies, and bytecode writing is disabled. No package, interpreter, or environment change is required.

**First open arrow:** prove or refute smooth solvability of the exact second-order rows (10), (17), and their required smooth tail/pole classes for at least one member of the entire allowable first-order affine family.

To turn the observed high-order growth into a route-local incompatibility certificate, bound the exact first-order tail and the nonlinear products in (11), prove a non-decay lower bound for R_l/I_l along an infinite subsequence, and control all homogeneous directions that can affect that subsequence. This note supplies the rows and identifies a null-row cancellation and an ineffective homogeneous repair; it does not perform those remaining certificates or solve the original problem.

## Follow-up analytic-tail audit

See HIGH_TAIL_ANALYSIS.md for the exact product and phase-defect identities, an entire-order-at-most-one-half necessary condition for a smooth second variation, the independent all-m connection identity, and the precise missing nonlinear lower bound. HIGH_TAIL_SOURCE_NOTES.md derives the required fixed-argument Bessel remainder estimates from convergent series. Parent-reported homogeneous-kernel certificates are identified there as separate lane dependencies, not independently audited claims here.

## Certified nonlinear magnitude upgrade

A later bounded upgrade now rigorously encloses selected higher self rows, conditional on the corrected complete first-order interval certificate. NONLINEAR_INTERVAL_RESULT.md supplies the full nonlinear-tail and full-plane proof; NONLINEAR_INTERVAL_CERT.py and NONLINEAR_INTERVAL_OUTPUT.json give the source and actual directed-interval output. The actual corrected-input run is NONLINEAR_INTERVAL_ATTEMPT4.log, with v1 inputs and outputs preserved in nonlinear_v1.

This upgrade certifies x_20>7e14 and ||eta_a||_infinity>7e13 in dimensionless radius, including arbitrary radial homogeneous first-order selfmode. These are finite magnitude bounds. They do not fill the infinite-sequence non-decay arrow in Sections 2 and 7, and they do not resolve the original problem. Applying the magnitude bounds to all first-order representatives requires the parent's separate homogeneous-kernel classification.
