### 1. Verified predecessors and the geometric data

We use fact_id 459d8bd60c5aab79 for existence of the single sequence in the statement, its exact balance, strict nesting, positive curvature, and its geometric estimates. We do not infer a signed-pressure conclusion from its unsigned local glancing Gram matrices. We use fact_id f6548348a72fbee7 for the physical normal/far-field interface: with c_k=exp(i pi/4)/sqrt(8pi k),

    tr P_j(0,a)=-2k^2 a.M_j,
    chi(P_j(0,a))=-2ik(a.d)F_j(-d)/c_k,
    chi(B)=B_11-B_22+2iB_12.

Thus the four real observables in the statement are exactly the zero-row condition, for the original physical fields. Nothing about their outer traces or equality of the complete far fields is deduced.

In the proof suppress m, write K=K_m, L=K/k, E=log(2+K)/K, and use laboratory normal angle:

    Y_-(theta)=R_psi X_-(theta+psi),
    Y_+(theta)=s R_phi X_+(theta+phi),
    rho_{K,-}(theta)=rho_-(theta+psi),
    rho_{K,+}(theta)=s rho_+(theta+phi).

The physical wall is LY_j, its outward normal is n(theta), its positive arclength is L rho_{K,j}dtheta, and Y_j'=rho_{K,j}t. These formulas hold because R_omega n(theta+omega)=n(theta) and the same identity holds for t. There are fixed positive lower and upper bounds for rho_{K,j} and bounds for every fixed finite number of its derivatives.

Put theta_t=pi/2 and theta_b=-pi/2. From the geometric part of fact459d,

    |d.Y_j(theta_t)|+|d.Y_j(theta_b)|<=C E^2,
    e.Y_j(theta_t)=r_j+O(E), e.Y_j(theta_b)=-r_j+O(E),
    rho_{K,j}(theta_t)=r_j+O(E),
    rho_{K,j}(theta_b)=r_j+O(E).                         (G)

For the outer body the first error is actually O(E^3); only the weaker displayed bound is needed. The rates in (G) can also be checked from p=(32/15)sin(theta)cos(theta)^3[27cos(theta)^2-20]: p,p',p'' vanish at both endpoints, and h=1,h'=h''=h'''=0 there. Every fixed geometric derivative converges to the reference derivative at rate O(E). No comparison of phases away from the endpoints is made.

### 2. Exact external source inputs and their parameter scope

The two external inputs below concern the ACTUAL coefficient-one Dirichlet plane-wave current on a FIXED smooth strictly convex planar body B with everywhere positive curvature. For incidence alpha in S^1 and frequency kappa>=1, let q_B(kappa,alpha,x) be its material-to-fluid total-field normal derivative and define

    V_B(kappa,alpha,x)=kappa^(-1)exp(-i kappa alpha.x)q_B(kappa,alpha,x).

This is an envelope of the physical current, not a freely chosen integral-equation density.

The algebraic input is Ecevit--Reitich, *Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems I: The Two-dimensional Case*, MPI-MiS preprint 137/2006, Theorem 2.1 (2.12), in which alpha occurs explicitly in both coefficients and remainder. The published version is Numerische Mathematik 114 (2009), 271--354, DOI 10.1007/s00211-009-0249-z, Theorem 2.1, Corollary 2.1 and Remark 2.1. Its planar extension and normalization are given in Dominguez--Graham--Smyshlyaev, *A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering*, Numerische Mathematik 106 (2007), 471--510, DOI 10.1007/s00211-007-0071-4, Theorem 5.1 and Corollary 5.3, including the proof (5.13)--(5.15). Call these sources ER06, ER09 and DGS07, respectively; none has an arXiv identifier used here.

We use their following conservative normalized form. For fixed nonnegative integers P,Q,l,

    V_B=sum_{p=0}^P sum_{q=0}^Q kappa^(-1/3-2p/3-q)
           b_{pq}(alpha,x) Psi^(p)(kappa^(1/3)Z(alpha,x))+R_{PQ},
    |partial_s^l R_{PQ}|<=C_{PQl}(1+kappa)^(-mu_{PQ}+l/3),
    mu_{PQ}=min(2(P+1)/3,Q+1).                         (A)

Here s is arclength on the fixed B; the constants are uniform in alpha and x. The coefficients are smooth on the fixed incidence/boundary parameter space. The defining function Z is positive where alpha.nu<0, negative where alpha.nu>0, and vanishes simply at the two tangencies. The entire Psi satisfies differentiable asymptotics Psi(t)=a_0 t+O(t^(-2)) as t->+infinity, a_0!=0, and decreases with all derivatives faster than every power at negative infinity. Matching the leading illuminated term gives a_0 b_{00}Z=2i alpha.nu on the illuminated side. These conventions are fixed by DGS07 (2.3), (5.1), (5.13)--(5.15): its v is partial_nu of the total Dirichlet field, not the scattered field alone. ER09 pp.277--278 distinguishes this actual field from a simple integral equation at its spurious frequencies. No interior nonresonance hypothesis is used.

The remainder power in (A) is the weaker DGS07 normalized bound, not ER06's stronger printed bound. Incidence uniformity comes from ER06's direction-explicit statement. In the planar matching proof, the fixed-body coefficients are smooth in alpha and boundary position; overlaps can be chosen at fixed distances in normal angle from tangency, so all divisions by Z there are bounded. This is precisely fixed-body incidence variation. No symbol seminorm for a family of deformed obstacles is presumed.

Let ell be distance in arclength to the nearer tangency, along the relevant illuminated or shadow arc. Simple zeros of Z and compact fixed-body incidence charts make |Z| comparable with ell near the endpoints. Away from these charts both are bounded away from zero. The stated properties of Psi imply

    |Psi(t)-a_0 max(t,0)|<=C(1+|t|)^(-2), |Psi'(t)|<=C.

Taking P=1,Q=0 in (A), the p=1 term and the remainder are both O(kappa^(-1)). Therefore, with V_0=2i min(alpha.nu,0),

    |V_B-V_0|<=C[kappa^(-1)
           +kappa^(-1/3)(1+kappa^(1/3)ell)^(-2)],
    |V_B|<=C.                                         (A1)

The separate shadow input is the actual PLANE-WAVE UPPER estimate in DGS07 Theorem 6.5 and Remark 6.6, pp.503--504, equation (6.11). Its setting is the same fixed planar positive-curvature contour. For each fixed b>0 sufficiently small, outside shadow transition intervals of width D_b kappa^(-1/3+b), it gives

    |q_B(kappa,alpha,x)|<=C_b(1+kappa)^(2/3)
                           exp(-c_b kappa^(1/3)ell).

Consequently, for kappa>=1,

    |V_B(kappa,alpha,x)|<=C_b kappa^(-1/3)
                           exp(-c_b kappa^(1/3)ell).   (A2)

DGS uses a parameter proportional to arclength and rho(s)=min(t_1-s,s-t_2+2pi) on its shadow interval Lambda_4. For a fixed contour this is a fixed positive multiple of ell, so changing to arclength only changes constants. We will use b<=1/24, well inside a fixed positive power-loss exclusion, never a logarithmic exclusion or b=0.

Here is the incidence-uniform scope of this citation. Remark 6.6 explicitly invokes uniformity in the source LOCATION, not merely in its distance, to obtain (6.11) for a plane wave from its point-source result. For a remote point -R alpha on the same fixed contour, angular variation of alpha is part of that source-location variation. Restricting alpha to a fixed small closed arc about d therefore retains common constants and a common threshold in this upper estimate. The two tangencies move smoothly and remain distinct, and positive curvature supplies common comparisons between arclength distance and the tangency defining functions. The scale of a reference frequency changes from K to sK with s in a fixed positive interval; this is already included in a large-kappa estimate. Rotating a physical body is reduced below to this incidence variation on a FIXED contour. No uniformity over arbitrary shape families is asserted.

We use DGS07's stated actual plane-wave upper consequence and its stated source-location uniformity together. We do not derive (A2) by multiplying an unscaled finite-source error by a diverging normalization. In particular the bare additive error in Zayaev--Filippov's point-source formula is not independently imported as a normalized complex plane-wave remainder. DGS07 also explicitly warns against obtaining this bound by discarding the algebraic remainder in its Airy expansion. No lower shadow estimate, nonzero creeping coefficient, differentiated exponential estimate, or two-path phase estimate is used here. The two inputs (A1) and (A2) have distinct jobs.

Both reference bodies in the statement satisfy the hypotheses. For any reference B and scale sL, the exact covariance formula is

    q_{LsRB}(LsRx)/k
       =exp(i sK (R^(-1)d).x)V_B(sK,R^(-1)d,x).          (C)

Indeed composition with x->LsRx transforms the Helmholtz frequency to sK and the incident direction to R^(-1)d; normal differentiation supplies 1/(Ls), which cancels the reference current's frequency factor sK. Outgoing radiation and coefficient one are preserved. On the physical rescaled walls, write

    w_j(theta)=q_{A_j}(LY_j(theta))/k
              =exp(iK d.Y_j(theta))V_{K,j}(theta).

Equations (A1)--(A2) apply to V_{K,j} with K in place of comparable kappa and uniformly comparable boundary distances. Its leading V_0(theta)=-2i cos(theta) on I=(-pi/2,pi/2), and is zero on the complementary shadow arc. The identity for w_j retains the original complex phase exactly. There is no relative translation in the selected sequence.

### 3. Signed geometry near both illuminated endpoints

Fix eta,Z in the statement. Write N=K^(1/3), sigma in [2Z+1,K^(1/3-eta)], |z|<=Z, and a=a_{sigma,z}. Constants may depend on these fixed data but not on K,sigma,z or the particular allowed balance roots. Put c_sigma=sqrt(1-z^2/sigma^2), so c_sigma=1+O_Z(sigma^(-2)) and c_sigma is bounded away from zero.

At the top use v=pi/2-theta>=0 inside illumination. At the bottom use v=theta+pi/2>=0. Choose one small fixed chart width v_0>0 for both endpoints and bodies. From (G), Y_j'=rho_{K,j}t, and bounded derivatives, at the top

    d.Y_j(theta_t-v)=D_{j,t}-r_j v+O(Ev+v^2),
    e.Y_j(theta_t-v)=r_j+O(E+v^2), |D_{j,t}|<=CE^2.

At the bottom the first formula has D_{j,b} in place of D_{j,t}, and the second has -r_j+O(E+v^2). Shrink v_0 so that d.Y_j<=CE^2-cv on both charts for a fixed c>0. Since sigma E^2->0 uniformly in the stated range,

    exp(2sigma a.Y_j)<=C_Z exp(-c sigma v),
    |a.n|<=C_Z(v+sigma^(-1)), |V_0|<=Cv.                (W)

On the remaining compact illuminated arc, d.Y_j<=-c_0<0 for large K. To see the reference sign, d.X_j has derivative rho_j sin(theta); it decreases to theta=0 on the lower half of I and increases from theta=0 to the upper endpoint, and it is zero at both endpoints. The same strict negative bound on a compact subarc persists under O(E) perturbations. Its entire actual matrix integral, in trace or chi, is bounded in absolute value by C_Z exp(-c sigma), because |V_{K,j}| is bounded. This includes the front stationary point and its negative signed contribution; that part is estimated, not deleted.

### 4. Weighted error on the illuminated boundary

Suppress j. On a chart put R=V_{K,j}-V_0. From (A1), ell comparable with v, and |V_0|<=Cv,

    ||V_{K,j}|^2-|V_0|^2|, |V_{K,j}^2-V_0^2|
       <=C[vK^(-1)+vN^(-1)(1+Nv)^(-2)
                      +K^(-2)+N^(-2)(1+Nv)^(-4)].       (E1)

The estimates follow from |u^2-v^2|<=|u-v|(|u|+|v|), and the same inequality for squared moduli. The mixed term in |R|^2 is bounded by the sum of its two squares.

Multiply (E1) by the absolute value of the signed weight in (W), by bounded rho_{K,j}, and integrate. For 1<=sigma<=N this is at most

    C_Z[K^(-1)sigma^(-1)log(2+N/sigma)
                     +N^(-4)+K^(-2)sigma^(-2)].         (E2)

For completeness, the first constant cross term integrates to O(K^(-1)sigma^(-3)), and the constant square term to O(K^(-2)sigma^(-2)). For the term with vN^(-1), its v^2 part is bounded by

    N^(-4) integral_0^infinity exp(-c sigma u/N)
                        u^2(1+u)^(-2)du
       <=C/(N^3 sigma)=C/(K sigma).

Its v/sigma part is

    (N^3 sigma)^(-1) integral_0^infinity
             exp(-c sigma u/N)u(1+u)^(-2)du
       <=C log(2+N/sigma)/(K sigma),

by splitting at u=1 and u=N/sigma; the remaining tail is bounded after rescaling by sigma/N. The final square term contributes

    N^(-4) integral_0^infinity u(1+u)^(-4)du
       +(K sigma)^(-1) integral_0^infinity(1+u)^(-4)du.

This proves (E2) for both encodings. Multiplying by sigma^4 gives at most

    C_Z[K^(-1)sigma^3 log(2+N/sigma)
                     +sigma^4 K^(-4/3)+K^(-2)sigma^2],  (E3)

which tends to zero uniformly for sigma<=K^(1/3-eta). The first term is bounded by C K^(-3eta)log(2+K). No sign or phase cancellation was used in these source errors.

### 5. Both transition pieces and the complete shadow remainder

Choose b=min(eta/2,1/24)>0 and a sufficiently large fixed D, and put d_K=D K^(-1/3+b). Then sigma d_K<=D K^(-eta+b)->0. On each shadow chart with angular distance v<=d_K, (G) and bounded derivatives show the exponential spatial weight is uniformly bounded. Now V_0=0, and (A1) gives

    |w_j|^2<=C[K^(-2)+N^(-2)(1+Nv)^(-4)].

The absolute signed normal factor is at most C_Z(v+sigma^(-1)). Consequently both shadow transition contributions, in either trace or chi, are bounded by

    C_Z[K^(-2)(d_K^2+d_K/sigma)
                       +N^(-4)+(K sigma)^(-1)].         (E4)

For large K, d_K<=1/sigma, so (E4) is bounded by a constant multiple of (E2). This retains both glancing portions and works even where a.n changes sign.

On the remaining shadow take ell to be rescaled arclength to the nearer endpoint along that shadow arc. It is at least c d_K. Since the arclength derivative of Y_j has norm one,

    d.Y_j(x)<=max(D_{j,t},D_{j,b})+ell.

The transverse exponent 2z e.Y_j is bounded uniformly. By (A2), with D chosen to include its transition threshold,

    exp(2sigma a.Y_j)|w_j|^2
       <=C_Z N^(-2)exp[-(c_1 N-2sigma)ell]
       <=C_Z N^(-2)exp(-c_2 N ell)                     (E5)

for sufficiently large K, because sigma/N<=K^(-eta). The whole rescaled perimeter and |a.n| are bounded. Thus the scaled integral of this COMPLETE shadow remainder is at most

    C_Z sigma^4 N^(-2)exp(-c_3 K^b)
       <=C_Z K^(2/3)exp(-c_3 K^b)->0.                 (E6)

No assertion about either creeping path or cancellation is required for this upper estimate. At sigma comparable with N the relation sigma d_K->0 fails; this proof supplies no estimate in that regime.

### 6. Full complex phases and the real matrix

For any complex w, the real matrix made from (Re w,Im w)^T has trace |w|^2 and chi=w^2. Therefore, exactly,

    tr Pi_j=integral exp(2sigma a.Y_j)(a.n)|V_{K,j}|^2 rho_{K,j}dtheta,
    chi(Pi_j)=integral exp(2sigma a.Y_j)(a.n)
                    exp(2iK d.Y_j)V_{K,j}^2 rho_{K,j}dtheta.

All integrals here cover one full boundary period. Define

    J_j(sigma,z)=integral_I exp(2sigma a.Y_j)(a.n)
                                  cos(theta)^2 rho_{K,j}dtheta.

Sections 4--5 show that tr Pi_j=4J_j plus an error whose sigma^4 multiple tends to zero uniformly. They reduce chi(Pi_j) to

    -4 integral_I exp(2sigma a.Y_j)(a.n)cos(theta)^2
                      rho_{K,j}exp(2iK d.Y_j)dtheta,    (O)

with the same error bound. The minus sign is V_0^2=(-2i cos(theta))^2. Original phases remain in (O).

Insert fixed smooth angular cutoffs supported in the two endpoint charts and equal to one near their endpoints. The complement is bounded after multiplication by sigma^4 by C_Z sigma^4 exp(-c sigma). On each chart change variables u=sigma v. The amplitude in sigma^4 times (O), after this change, and its first u derivative are bounded by C_Z(1+u)^M exp(-c u) for some fixed integer M. To check the powers, the amplitude is a constant times

    cutoff(u/sigma)exp(2sigma a.Y_j)
          [sigma(a.n)][sigma^2 cos(theta)^2]rho_{K,j}.

The bracketed factors and their derivatives have polynomial bounds in u, and the derivative of the exponent is bounded; (W) supplies the exponential decrease. The cutoff derivative is O(1/sigma), supported where this same bound holds.

The phase f(u)=2K d.Y_j(theta) satisfies

    |f'(u)|=(2K/sigma)rho_{K,j}|sin(theta)|>=cK/sigma,
    |f''(u)|<=C K/sigma^2.

The endpoint u=0 has zero amplitude because cos(theta)^2=0; the other endpoint has zero cutoff. Integration by parts using exp(if)=(if')^(-1)(exp(if))' bounds the integral by

    C[(sigma/K) integral|A'(u)|du
           +(1/K) integral|A(u)|du]<=C_Z sigma/K.

Thus sigma^4 chi(Pi_j) tends uniformly to zero whenever the lower sigma cutoff tends to infinity and sigma<=K^(1/3-eta). No comparison with the unrotated physical phase, no division by a current, and no differentiation of an unknown root selection is used.

### 7. Endpoint integrals, quantitative uniformity, and the strict margin

At theta=theta_t-u/sigma, for each fixed u>=0, (G) gives

    sigma d.Y_j=-r_j u+O(sigma E^2+Eu+u^2/sigma),
    e.Y_j=r_j+O(E+u^2/sigma^2),
    sigma(a.n)=z-u+o(1), sigma^2 cos(theta)^2=u^2+o(1),
    rho_{K,j}=r_j+O(E+u/sigma).

All errors tend uniformly to zero for bounded u and |z|<=Z as sigma->infinity in the allowed range. The endpoint integrand is dominated by C_Z(1+u)^M exp(-cu), so its limiting contribution to sigma^4 J_j is

    r_j exp(2r_j z) integral_0^infinity(z-u)u^2 exp(-2r_j u)du
       =exp(2r_j z)[z/(4r_j^2)-3/(8r_j^3)].

At the bottom the signed factor is -z-u and the transverse exponent is -2r_j z; its contribution is

    exp(-2r_j z)[-z/(4r_j^2)-3/(8r_j^3)].

The sum is F_{r_j}(z) as defined in the statement. In particular neither signed term was replaced by an unsigned Gram.

The convergence has the two-parameter uniformity needed for a FIXED lower cutoff. Here are explicit controls. The Taylor estimates just displayed, |sin(v)-v|<=v^3/6, |cos(v)-1|<=v^2/2, and the exponential envelope show that the geometric endpoint error is bounded by

    C_Z[sigma^(-1)+E+sigma E^2].

Indeed, after u=sigma v the differences of polynomial factors have these bounds times a fixed polynomial in u. For the exponential factors use |exp(x)-exp(y)|<=|x-y|exp(max(x,y)) for real x,y; both exponents are at most C_Z-cu and their difference is bounded by C_Z[sigma E^2+E(1+u)+u^2/sigma+(1+u)^3/sigma^2]. Integration against the exponential envelope gives the displayed bound. Extending the cutoff integral to infinity and the omitted compact illuminated part cost at most C_Z sigma^4 exp(-c sigma), after decreasing c if necessary.

Combining this control, (E3)--(E6), and the phase estimate gives, for sufficiently large K and all sigma in the stated range,

    ||sigma^4 Pi_j-2F_{r_j}(z)I_2||
      <=C_Z[sigma^(-1)+sigma^4 exp(-c sigma)] + r_{eta,Z}(K),       (U)

where, for constants C,c'>0 depending only on the fixed data,

    r_{eta,Z}(K)=C[K^(-3eta)log(2+K)+K^(-4eta)
       +K^(-2/3-eta)+E+K^(1/3-eta)E^2
       +K^(2/3)exp(-c'K^b)] ->0.

The smaller term K^(-2)sigma^2 in (E3) is absorbed by K^(-2/3-eta). Formula (U) uses the exact matrix reconstruction

    B=(1/2)[[tr B+Re chi(B), Im chi(B)],
             [Im chi(B), tr B-Re chi(B)]].

Thus the trace tends to 4F_{r_j}(z) and chi tends to zero on the sigma^4 scale, giving the first claimed matrix limit for every S_m->infinity. Estimate (U) also applies directly with fixed sufficiently large S_*; it does not exchange those quantifiers.

Finally differentiation, with w=rz, gives

    partial_r F_r(z)=r^(-4)[(9/4+w^2)cosh(2w)-(5/2)w sinh(2w)].

Since |tanh(2w)|<=1,

    partial_r F_r(z)>=r^(-4)cosh(2w)[w^2-(5/2)|w|+9/4]
       =r^(-4)cosh(2w)[(|w|-5/4)^2+11/16]
       >=11/(16r^4).

Integrating in r from 1 to 1+epsilon proves

    F_{1+epsilon}(z)-F_1(z)>=c_epsilon
       =(11/16)epsilon/(1+epsilon)^4.

Choose S_*>=2Z+1 so that the first term on the right of (U) is at most c_epsilon/4 for every sigma>=S_*. Then choose K_* so that r_{eta,Z}(K)<=c_epsilon/4 for every K>=K_* and all prior thresholds hold. Each body's matrix error is at most c_epsilon/2. The limiting difference is at least 2c_epsilon I_2, so subtracting the two errors gives

    sigma^4(P_+-P_-)/(k^2 L)>=c_epsilon I_2.

This is the claimed complete signed matrix inequality. The parameters of the balanced sequence were fixed before eta,Z,S_*,K_* were introduced. Their original four exact observables therefore remain identical on these same members. No new physical data or reselected family is involved.
