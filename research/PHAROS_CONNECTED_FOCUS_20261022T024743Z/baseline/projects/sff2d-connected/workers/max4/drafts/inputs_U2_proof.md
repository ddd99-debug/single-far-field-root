# Actual single-plane-wave normal-source zeros with local degree -1

Author: max3. Project: sff2d-connected. Continuation round, 2026-10-22.

Status: COMPLETE AUTHOR PROOF CANDIDATE, UNVERIFIED. This manuscript is one proposed theorem, with internal supporting estimates. It has not been submitted to fact_submit; the current TASK reserves the native gate for U3. Its only native predecessors are f5e1683a4b201c5b and 209e370a8eed8fc1. The advisory report actual_single_plane_source_winding_probe.md supplied a proposed route, not a proof premise.

The conclusion concerns actual zeros on a compact shadow arc while a single obstacle is dilated. It is an auxiliary source theorem. It does not supply a second obstacle or equality of complete far fields. The original uniqueness problem and the full-wall winding consumer remain open.

## 1. Statement

Fix the original physical wavenumber k>0 and unit incident direction d in R^2, and let e be the rotation of d through +pi/2. For a real angle phi define

    n(phi)=cos(phi)d+sin(phi)e,
    t(phi)=-sin(phi)d+cos(phi)e,
    h_eta(phi)=1+eta sin(3phi),
    rho_eta(phi)=h_eta(phi)+h_eta''(phi)=1-8eta sin(3phi),
    X_eta(phi)=h_eta(phi)n(phi)+h_eta'(phi)t(phi).

There is eta_0 in (0,1/8) such that the following holds for each fixed eta in (0,eta_0), chosen before any large-frequency or dilation limit. Let B_eta be the bounded interior of X_eta. Its complete boundary is an analytic strictly convex Jordan curve with positive curvature. The body and its complete exterior are connected.

The shadow arc for incidence d is -pi/2<phi<pi/2. Let g_1=X_eta(-pi/2), g_2=X_eta(pi/2), and parametrize this arc by the reference arclength s increasing counterclockwise from g_1. It has length pi, so 0<s<pi. Write X_eta(s) for this parametrization. For K>0 put

    D_K=(K/k) B_eta.

Let U_(D_K) be the actual total sound-soft field in the complete exterior of D_K:

    (Delta+k^2)U_(D_K)=0,
    U_(D_K)|_(boundary D_K)=0,
    U_(D_K)-exp(ik d.x) is outgoing.

The incident coefficient is exactly one. Let nu point from material into fluid and let q_(D_K)=partial_nu U_(D_K) be its full normal source.

There exist a fixed compact shadow arc J=[s_-,s_+] contained in (0,pi), an integer m_0, and pairwise disjoint intervals [K_m^-,K_m^+], m>=m_0, such that both endpoints tend to infinity and the continuous actual map

    F(s,K)=q_(D_K)((K/k)X_eta(s))

has no zero on the entire boundary of J x [K_m^-,K_m^+]. With domain orientation ds wedge dK and target orientation d(Re F) wedge d(Im F),

    deg(F,(s_-,s_+) x (K_m^-,K_m^+),0)=-1.                 (1)

Consequently each open rectangle contains an actual normal-source zero. The conclusion allows multiple and degenerate zeros. It asserts neither actual simplicity nor whole-wall nonvanishing or whole-wall winding.

## 2. The two native inputs, at their exact scopes

Both native statements allow an arbitrary finite list of fixed analytic strictly convex reference bodies of everywhere positive curvature and a compact family of positive similarities. We use the list consisting of the one body B_eta, reference scale interval [1,1], and zero translation bound. Its orientation and incidence d are fixed. The physical dilation K/k is handled by an exact change of variables below, not by extending the native compact-similarity quantifier to unbounded reference scales.

Let U_K be the actual reference-body solution with incident exp(iK d.x), and set

    w_K=K^(-1) partial_nu U_K,  N=K^(1/3),  epsilon=N^(-1),
    omega=exp(i pi/3),  D_A=Ai'(-a_1),
    lambda=sqrt(3)a_1/2^(4/3),  mu=a_1/2^(4/3),
    c(s)=(2kappa(s))^(1/3).

Here Ai is the real Airy function used in the native statements, a_1 is its least positive zero modulus, and kappa is reference curvature. In the shadow let S_g be the integral of kappa^(2/3) along the path from g_g to the observation point, and put

    Gamma=lambda min(S_1,S_2) in shadow;  Gamma=0 on illumination,
    Gamma_*=(lambda/2) integral_(boundary B_eta) kappa^(2/3) ds.

Then 0<=Gamma<=Gamma_*.

Fix A_0>0 and one positive c_b admissible for both native inputs. We shall eventually take A_0=1. Define

    delta_K=A_0 log(K)/N,  b_K=c_b delta_K,
    C_(b_K)=(R/(2pi Z)) x (0,b_K),
    a(s,t)=1+omega kappa(s)t,
    P_K=-omega^(-2)a^(-1)partial_t(a partial_t)
                  -a^(-1)partial_s(a^(-1)partial_s)-K^2.    (2)

The measure is the real measure ds dt. The periodic domain is H^2(C_(b_K)) with zero Dirichlet traces at both normal endpoints. The physical normalized wall derivative on this complex-normal contour is omega^(-1)K^(-1)partial_t at t=0.

For every fixed M>0, fact_id f5e1683a4b201c5b supplies a complete finite approximation S_M to the scattered field and its complete current approximation w_M. All its orders, normal profiles, tangential cutoffs and constants are fixed before K. We retain exactly that construction, including the actual original-plane launches at every retained order.

Here is the exact error interface, native G1--G3. With the native normal cutoff zeta_b and original incident cutoff theta_K, set

    U_c=zeta_b s_c+theta_K p_c,
    V_M=zeta_b S_M+theta_K p_c,
    e_K=U_c-V_M=zeta_b(s_c-S_M),
    w_M=omega^(-1)K^(-1)partial_t V_M|_0.

The functions p_c and s_c are the exact continued plane and complete outgoing layer, respectively. Both U_c and V_M belong to the periodic two-ended domain in (2). In particular

    r_K=P_K e_K
       =[P_K,zeta_b](s_c-S_M)-zeta_b P_K S_M,
    ||exp(N Gamma)r_K||_(L2(C_(b_K)))<=C_M K^(-M),
    w_K-w_M=omega^(-1)K^(-1)partial_t e_K|_0.               (3)

This is the entire forcing on the entire cylinder. The two copies of [P_K,theta_K]p_c cancel only in the displayed subtraction. The first term in r_K still contains the complete actual source and every actual return.

More explicitly, the native scattered approximation is the complete partition

    S_M=h_I S_GO+sum_g h_g mathcalS_g+h_S(C_sh-p_c),
    C_sh=sum_g beta_g C_g,
    beta_g=beta(lambda S_g/A_sh),
    A_sh=lambda(S_1+S_2),

where beta=1 on (-infinity,3/4] and beta=0 on [7/8,infinity). The native h_g are the two glancing cutoffs, h_I the illuminated cutoff, and h_S the shadow cutoff; their sum is one. The fields mathcalS_g include their exact wall lifts, S_GO its complete finite reflected construction, and C_g its full finite normal transport. No term of this partition is removed in (3). On a fixed shadow arc near the action tie, h_S=beta_1=beta_2=1 and the other h's vanish for all sufficiently large K.

On such an arc, native G4 gives the exact restriction of this finite approximation:

    w_M=z_1+z_2,
    z_g=N^(-1) B_g(s,N)
           exp{-lambda N S_g(s)
                 +iK[d.g_g+ell_g(s)]+i mu N S_g(s)},
    B_g(s,N)=sum_(j=0)^(J_*) N^(-j)b_(g,j)(s),
    b_(g,j)(s)=omega^(-1)partial_y a_(g,j)(u_g(s),0),
    b_(g,0)(s)=omega^(-1)c(s)^(3/2)/(D_A sqrt(c(g_g))).     (4)

Here u_g=ell_g is directed arclength from the indicated tangency into shadow, y=N^2t, and every a_(g,j) is the coefficient defined by native f5 C1--C5: the entire-real outgoing Poisson hierarchy, its ground/complement launch selection, and its variable-curvature transport. The finite order J_* is the one selected for (3); the sum in (4) is not subsequently shortened. The first coefficient is native C6. Every retained coefficient and its needed fixed s derivatives are bounded on the fixed shadow interval, independently of K. The reversed direction of the second path does not reverse the material-to-fluid normal derivative. Both leading coefficients have the same complex phase.

The additional native estimate used here is the carrying estimate in fact_id 209e370a8eed8fc1, proof (1), (16), (25), whose width-uniform derivation is in its Sections 1--2. It is stronger than that fact's stated L2 wall conclusion, and we identify it explicitly. There are fixed geometric constants b_0,C_*,C_err such that, if

    0<delta<=1/2, 0<b<=b_0, C_*b<=delta/4,
    delta N>=2C_err/lambda,
    |Phi'|<=(1-delta)lambda N kappa^(2/3),
    |Phi''|<=C_0 N^2,

then for real smooth periodic Phi, Q_K=exp(Phi)P_K exp(-Phi), and every v in the same two-ended H^2 domain,

    ||v||_(H^2(C_b))
       <=C delta^(-1)[K^(2/3)+1+(1+C_0)K^(-2/3)]
                                             ||Q_K v||_2. (5)

The constant is independent of b,delta,K; C_0 is fixed before K. This native estimate applies to arbitrary complete L2 forcing, with no tangential-frequency or normal-frequency restriction. Its proof rescales t=b tau, estimates tangential difference quotients without differentiating the forcing, and solves the equation for the second normal derivative. Thus it tracks the width before the choice b=b_K. We use (5), not an untracked thin-domain elliptic constant.

## 3. Fixed geometry, unequal optical actions, and exact physical scaling

Direct differentiation gives X_eta'=rho_eta t. For eta<1/8 the speed is positive. The curve closes and has perimeter

    integral_0^(2pi) rho_eta(phi)dphi=2pi.

For completeness, each of its tangent lines is a strict supporting line. Fix phi and take phi<psi<phi+pi. Then

    [X_eta(psi)-X_eta(phi)].n(phi)
      =integral_phi^psi rho_eta(v)sin(phi-v)dv<0.

For phi+pi<=psi<phi+2pi use closedness to write the same difference as minus the integral from psi to phi+2pi; its integrand has positive normal component. The result is again strictly negative. Consequently every normal direction has a unique contact point, the curve is embedded and bounds a strictly convex body with that support function. Since h_eta>0, this body has nonempty interior. The Jordan interior and exterior are connected. All data are analytic, and kappa=1/rho_eta>0.

At the tangencies h_eta'=0 and

    g_1=-(1+eta)e,  g_2=(1-eta)e,
    d.g_1=d.g_2=0.                                         (6)

The two shadow arclengths and actions are

    ell_1(phi)=integral_(-pi/2)^phi rho_eta(v)dv,
    ell_2(phi)=integral_phi^(pi/2) rho_eta(v)dv,
    S_1(phi)=integral_(-pi/2)^phi rho_eta(v)^(1/3)dv,
    S_2(phi)=integral_phi^(pi/2) rho_eta(v)^(1/3)dv.

The shadow arclength is pi exactly. With s=ell_1, define

    H(s)=S_1(s)-S_2(s),  L(s)=d.(g_1-g_2)+ell_1-ell_2=2s-pi.

Then H'=2kappa^(2/3)>0 and there is one action tie s_t with H(s_t)=0.

The dependence on eta near zero is ordinary differentiation of smooth integrals on a fixed finite interval. Uniformly for phi in a neighborhood of zero,

    rho_eta^(1/3)=1-(8eta/3)sin(3phi)+O(eta^2),
    S_1-S_2=2phi+(16eta/9)cos(3phi)+O(eta^2),
    ell_1-ell_2=2phi+(16eta/3)cos(3phi).                     (7)

The last identity is exact. At eta=0 the derivative with respect to phi of S_1-S_2 is 2, so the implicit function theorem gives

    phi_t(eta)=-8eta/9+O(eta^2),
    Delta_eta:=L(s_t)=32eta/9+O(eta^2)>0                   (8)

for every sufficiently small fixed positive eta. Choose eta_0 accordingly and then fix eta. No later limit changes it.

Choose s_-<s_t<s_+ so close to s_t that their closed interval J lies in shadow, both action fractions S_g/(S_1+S_2) are strictly below 3/4 throughout J, and

    H'(s)L(s)-(2/3)H(s)>c_J>0,  s in J.                    (9)

This is possible since the left side at s_t is H'(s_t)Delta_eta>0. These choices also ensure the native terminal cutoffs in (4) are both one throughout J; the glancing cutoffs eventually vanish there.

The physical scaling is exact. Define

    U_(D_K)(x)=U_K((k/K)x).

It solves the physical problem at the original k with incident exp(ik d.x) of coefficient one, has zero trace on the whole scaled wall and has outgoing scattered part. Exterior uniqueness identifies it with the actual solution. Dilation preserves the material-to-fluid normal and gives

    q_(D_K)((K/k)X_eta(s))
       =(k/K)partial_nu U_K(X_eta(s))=k w_K(s).              (10)

The positive factor k preserves the degree. All subsequent estimates concern the fixed reference body and real frequency K.

## 4. A full-action pointwise error from the entire residual

This section is an internal argument upgrading (3) and (5). It does not assume a pointwise consequence of the native L2 wall estimate.

### 4.1 Smooth weight on the full boundary circle

Let x be the curvature-action coordinate, dx/ds=kappa^(2/3), on the circle of length integral kappa^(2/3)ds. The illuminated arc has a connected image I_a. Its distance function d_(I_a) on that circle is nonnegative, 1-Lipschitz, zero on illumination, and equals min(S_1,S_2) in shadow.

Periodically convolve it with a nonnegative smooth unit-mass mollifier of width N^(-1), obtaining d_N. The bounded weak first derivative gives

    |d_N-d_(I_a)|<=C/N, |d_N'|<=1, |d_N''|<=CN.

Set

    Phi_K(s)=(1-delta_K)lambda N d_N(x(s)).

The chain rule, including the derivative of kappa^(2/3), gives

    |Phi_K-(1-delta_K)N Gamma|<=C,
    |Phi_K'|<=(1-delta_K)lambda N kappa^(2/3),
    |Phi_K''|<=C_0 N^2,                                    (11)
    exp(Phi_K)<=C exp(N Gamma),
    exp(N Gamma-Phi_K)<=C K^(A_0 Gamma_*).

One constant C_0 works for all sufficiently large K. This construction treats both tangencies and the action tie; it never differentiates the nonsmooth minimum twice.

Choose c_b once small enough that c_b<=b_0, c_b<=1, and C_*c_b<=1/8, and also within the native f5 admissible range. Since delta_K N=A_0 log K, all the hypotheses of (5) hold for sufficiently large K, including the positive energy margin. Define v_K=exp(Phi_K)e_K. Equations (3), (5), (11) yield

    ||v_K||_(H^2(C_(b_K)))
          <=C_M delta_K^(-1)K^(2/3-M).                     (12)

The exponential multiplier preserves both zero end traces and periodicity. No part of the source or forcing domain was restricted.

### 4.2 The correctly scaled H^(1/2) trace

Here is an explicit fixed-width trace argument. On the circle of length 2pi use Fourier norms

    ||f||_(H^r)^2=2pi sum_(n in Z)(1+n^2)^r |fhat(n)|^2.

For a scalar function h on [0,1] and a>=1, averaging the fundamental-theorem estimate over [0,1/a] gives

    a|h(0)|^2
        <=2a^2 integral_0^1 |h|^2+2 integral_0^1 |h'|^2.

Apply this to each tangential Fourier coefficient of a function G(s,tau), with a=(1+n^2)^(1/2), and sum. The resulting fixed-cylinder trace is

    ||G(.,0)||_(H^(1/2))<=C||G||_(H^1((R/2pi Z)x(0,1))).

For v in H^2(C_b), 0<b<=1, take G(s,tau)=v_t(s,b tau). Change variables exactly:

    ||G||_(H^1)^2
       =b^(-1)(||v_t||_2^2+||v_st||_2^2)+b||v_tt||_2^2
       <=b^(-1)||v||_(H^2(C_b))^2.

Thus

    ||v_t(.,0)||_(H^(1/2))<=C b^(-1/2)||v||_(H^2(C_b)).     (13)

There is no unidentified dependence on b. Because Phi_K is independent of t, (3) gives

    f_K:=exp(Phi_K)(w_K-w_M)=omega^(-1)K^(-1)v_(K,t)|_0.

Combining (12), (13), b_K=c_b delta_K and delta_K=A_0 log K/N proves

    a_K:=||f_K||_(H^(1/2))
       <=C_M K^(-1)b_K^(-1/2)delta_K^(-1)K^(2/3-M)
       <=C_M K^(1/6-M)(log K)^(-3/2).                      (14)

The rotation factor omega^(-1) has modulus one. H^(1/2) has not been embedded into C^0.

### 4.3 Coarse H^1 control of the complete actual and finite currents

The only direct external high-frequency input is the following precise clause of Dominguez--Graham--Smyshlyaev, A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering, Numerische Mathematik 106 (2007), 471--510, DOI 10.1007/s00211-007-0071-4, Theorem 5.4, equation (5.16), n=0,1:

For a fixed simple convex C-infinity planar contour of nonvanishing curvature, the actual normal derivative v of the sound-soft total field for coefficient-one incidence exp(iK alpha.x), with outward normal, can be written, in a fixed parametrization proportional to arclength, as

    v(gamma(theta),K)=K V(theta,K)exp(iK alpha.gamma(theta)).

For n=0 and n=1 there are constants C_n, independent of theta and sufficiently large K, such that |partial_theta^n V|<=C_n.

This is the normal derivative of the actual exterior total field: DGS07 Sections 2 and 5, especially (2.1)--(2.4), (5.1), fix that meaning. It is not a density of a chosen incoming field, not the numerical Galerkin solution, and not their circular-domain coercivity result. The formal published text and the proof of Theorem 5.4 were read. The proof derives these two bounds from its complete wall expansion, the bounds |Psi(tau)|<=C(1+|tau|), |Psi'(tau)|<=C, and an arbitrarily accurate remainder. Our body has exactly the required fixed positive-curvature geometry. Its perimeter is 2pi, so a translated proportional-arclength parameter is the same arclength parameter used here.

Applying the clause with alpha=d gives, after differentiating the original carrier,

    ||w_K||_(H^1(boundary B_eta))<=C(1+K).                  (15)

We also need the whole finite approximation, not only its two central-shadow terms. There exists a finite exponent P_M with

    ||w_M||_(H^1(boundary B_eta))<=C_M K^(P_M).              (16)

Here are the checks in the three parts of native G3.

* On illumination, the finite analytic reflected amplitudes and their needed derivatives have fixed inverse powers of a=-d.nu. Their support has a>=c rho_K, where the native rho_K=K^(-(1-delta)/3) and its fixed construction parameter delta is chosen after the finite coefficient order. Each inverse power, the carrier derivatives, and the cutoff derivatives cost a fixed power of K.
* In the glancing patches, |sigma| is at most a fixed multiple of K^(delta/3)+log K. The native finite Poisson coefficients have polynomial bounds in sigma for every fixed derivative, including the wall derivatives needed for the current and its first s derivative. Conversion between sigma,y and s,t, the original carrier, and the finitely many cutoffs again cost fixed powers of K. The exact wall lift has zero normal derivative.
* On the shadow portions, every retained profile and its needed s derivatives are bounded on a fixed path. The attenuation factor has modulus at most one. Differentiating either original optical carrier costs O(K), and differentiating its Airy action costs O(N). The complete branch and partition cutoffs have only polynomial costs.

These are precisely the finite coefficient bounds established in f5 proof Sections 2, 4, 6 and 9. They include all glancing, illuminated and shadow terms. The exponent P_M may depend on the fixed construction order, and no uniformity in M is asserted or needed.

Since |Phi_K'|<=CN and exp(Phi_K)<=C exp(N Gamma_*), the product rule with (15), (16) gives a finite exponent Q_M such that

    b_K^hi:=||f_K||_(H^1)
             <=C_M exp(N Gamma_*)K^(Q_M).                 (17)

This is allowed to be exponentially large. It will enter only a logarithm.

### 4.4 Critical Fourier inequality and exact-action recovery

For f in periodic H^1, split its absolutely convergent Fourier series at an integer R>=2. Cauchy--Schwarz on the two parts gives

    ||f||_infinity
       <=C||f||_(H^(1/2))sqrt(1+log R)
                          +C||f||_(H^1)R^(-1/2).           (18)

Indeed the squared reciprocal weights on the low modes sum as sum_(|n|<=R)(1+n^2)^(-1/2)<=C(1+log R), while the high-mode sum of (1+n^2)^(-1) is at most C/R.

If a=||f||_(H^(1/2)) is nonzero and b=||f||_(H^1), choosing R comparable to 2+(b/a)^2 gives

    ||f||_infinity<=C a sqrt(1+log(1+b/a)).                 (19)

If a=0 then f=0. There is no need for a lower bound on a. For example, the function a sqrt(1+log(1+b/a)) is increasing in both positive variables: its derivative in a is

    sqrt(L)-b/[2(a+b)sqrt(L)]>0,  L=1+log(1+b/a)>=1.

Alternatively choose R using upper bounds for a and b in (18).

Insert (14), (17). All orders are fixed, so the logarithm is bounded by

    C_M[1+N Gamma_*+(M+Q_M+1)log K]<=C_M N

after increasing the single large-K threshold. Its square root costs at most C_M K^(1/6). Therefore

    ||f_K||_infinity
          <=C_M K^(1/3-M)(log K)^(-3/2).

The last comparison in (11) yields the full-wall estimate

    ||exp(N Gamma)(w_K-w_M)||_infinity
       <=C_M K^(A_0 Gamma_*+1/3-M)(log K)^(-3/2).           (20)

This is a conclusion of the present internal proof, not a new interpretation of a native L2 statement. It preserves the exact action after a known polynomial loss. In particular, take A_0=1 and any fixed M>Gamma_*+4/3; M=Gamma_*+2 is permitted by native f5 and gives

    ||exp(N Gamma)(w_K-w_M)||_infinity
                  <=C_M K^(-5/3)(log K)^(-3/2)=o(K^(-1)). (21)

The dependence of Q_M on M does not create a circular choice: it changes constants and the final threshold through a logarithm, not the power of K in (20).

## 5. Continuity of the actual source in the scale parameter

No derivative in K of the small error is needed, but continuity of the actual current must be justified.

Use the direct combined-field equation from DGS07 (2.3)--(2.4), with the same outward normal and fundamental solution G_K(x)=(i/4)H_0^(1)(K|x|). On the fixed boundary define the single-layer boundary operator S_K and the average normal derivative K'_K. Then the full reference source q_K=partial_nu U_K solves

    R_K q_K=g_K,
    R_K=(1/2)I+K'_K-iK S_K,
    g_K=partial_nu exp(iK d.X)-iK exp(iK d.X).              (22)

The sign can also be checked from the native actual representation U_K=exp(iK d.x)-S_K q_K in the exterior: its trace gives S_K q_K=exp(iK d.X), and the exterior normal jump gives (I/2+K'_K)q_K=partial_nu exp(iK d.X).

For K in any compact positive interval the kernels of S_K and K'_K are square integrable on the product boundary and depend continuously on K in that norm. Near the diagonal the single-layer kernel is a smooth coefficient times log|s-s'| plus a continuous remainder. For the normal kernel, nu(s).(X(s)-X(s'))=O(|s-s'|^2) cancels the leading radial derivative singularity. The remaining terms are bounded by a fixed multiple of 1+|log|s-s'||, uniformly on the K interval. Off the diagonal the Hankel kernels are smooth. Dominated convergence proves the asserted square-integrable kernel continuity. Thus their operators are compact on L2 and norm-continuous there; R_K is Fredholm of index zero.

We can first bootstrap a null vector to smoothness. In periodic arclength, each of these kernels has the form a_K(s,s')log|2sin((s-s')/2)|+b_K(s,s'), with smooth periodic coefficients. The Hankel logarithmic expansion gives this form for S_K. For K'_K, differentiate that expansion and use the smooth extension of nu(s).(X(s)-X(s'))/|X(s)-X(s')|^2 across the diagonal. The nonconstant Fourier coefficients of the displayed logarithm are -1/(2|n|). Expanding the smooth amplitude in its rapidly decreasing double Fourier series consequently proves that the corresponding operator maps H^r to H^(r+1) for each fixed r>=0; the smooth remainder has that property as well. Thus R_K sigma=0 and sigma in L2 imply sigma in H^1, and iteration gives sigma smooth.

Here is the injectivity check, including possible interior Dirichlet frequencies. For this null vector let v=S_K sigma be the single-layer potential in the interior and exterior. The interior normal trace is (I/2+K'_K)sigma, so

    partial_nu^- v-iK v=0 on the boundary.

The imaginary part of the interior Green identity is K integral_boundary |v|^2=0. Hence both the Dirichlet and normal traces are zero. Extending the interior solution by zero across the wall gives a compactly supported distributional Helmholtz solution with no boundary delta term. Its Fourier transform is an L2 function supported on {|xi|=K}, a measure-zero set, so it vanishes. The interior solution is zero. Its trace is zero on the exterior side too, and outgoing exterior uniqueness gives the zero exterior solution. The normal-derivative jump is sigma, so sigma=0.

The null-vector bootstrap makes the trace and Green calculations classical; they are justified without an extra regularity assumption on the initial L2 null vector. This auxiliary potential is used only to prove invertibility and does not prescribe a new physical illumination. Fredholm index zero now makes R_K invertible for every K>0.

Fix K_0>0. Norm continuity gives

    R_K^(-1)=[I+R_(K_0)^(-1)(R_K-R_(K_0))]^(-1)R_(K_0)^(-1)

for K sufficiently close to K_0, by a convergent operator Neumann series. The smooth right side of (22) then proves L2 continuity of q_K, and therefore of w_K=q_K/K.

For the sufficiently large K used in this theorem, (15) bounds w_K locally in H1. Fourier Holder interpolation gives

    ||w_K-w_(K_0)||_(H^(3/4))
       <=||w_K-w_(K_0)||_2^(1/4)
                         ||w_K-w_(K_0)||_(H^1)^(3/4) ->0.

The Cauchy--Schwarz Fourier embedding H^(3/4) into C^0 follows because sum_n(1+n^2)^(-3/4)<infinity. Hence K maps continuously into w_K in C^0, and (s,K) maps continuously into w_K(s). Equation (10) proves the required continuity of the physical source map. There is no uniform inverse bound in K or small-error K derivative hidden in this argument.

## 6. The full finite equal-modulus curve and its phase

Use the fixed M in (21) and the entire finite B_g in (4). Each leading coefficient is nonzero, and their ratio is the positive constant

    r_0=sqrt(c(g_2)/c(g_1))
       =[(1-8eta)/(1+8eta)]^(1/6)>0.

For clarity write mathcalB_g(s,epsilon)=sum_(j=0)^(J_*)epsilon^j b_(g,j)(s), so B_g(s,N)=mathcalB_g(s,N^(-1)). For sufficiently small epsilon>=0 these functions are nonzero uniformly on J and their ratio has a smooth logarithm

    mathcalL(s,epsilon)=log(mathcalB_1(s,epsilon)/mathcalB_2(s,epsilon))
                      =log r_0+O(epsilon).

The logarithm is taken in a fixed neighborhood of the positive number r_0. Its required s and epsilon derivatives are bounded because mathcalB_g are finite polynomials in epsilon with smooth coefficients and nonzero denominators. In particular its s derivative is O(epsilon), and its partial K derivative at fixed s is O(K^(-4/3)).

Define the two real control functions, retaining all finite terms,

    A(s,K)=Re mathcalL(s,epsilon)-lambda N H(s),
    B(s,K)=K L(s)+mu N H(s)+Im mathcalL(s,epsilon).          (23)

Then z_1/z_2=exp(A+iB), so w_M=0 exactly when

    A=0,  B is an odd multiple of pi.                      (24)

On J, uniformly for large K,

    A_s=-lambda N H'(s)+O(N^(-1))< -c_A N,
    B_s=2K+mu N H'(s)+O(N^(-1)),
    0<B_s<C_B K.                                          (25)

At the fixed endpoints of J the sign of A is positive at s_- and negative at s_+ for large K. There is exactly one equal-modulus point s_A(K).

To retain its displacement and its derivative, solve

    H(s_A)=epsilon Re mathcalL(s_A,epsilon)/lambda

by the implicit function theorem at (s_t,0). This gives a smooth function s_A of epsilon, with

    s_A=s_t+c_A^0 epsilon+O(epsilon^2),
    c_A^0=(log r_0)/(lambda H'(s_t)),
    d s_A/dK=-(c_A^0/3)K^(-4/3)+O(K^(-5/3)).              (26)

The constant c_A^0 is negative for eta>0. In particular s_A is not silently replaced by s_t.

Along this curve the real phase is

    Theta(K)=B(s_A(K),K)
       =K L(s_A(K))+(mu/lambda)Re mathcalL(s_A,epsilon)
                                  +Im mathcalL(s_A,epsilon).

Since L'=2, (26) yields, with differentiable finite expansions,

    Theta(K)=Delta_eta K+2c_A^0 K^(2/3)+O(K^(1/3)),
    Theta'(K)=Delta_eta+(4c_A^0/3)K^(-1/3)
                                      +O(K^(-2/3))>0.     (27)

Alternatively differentiating the exact preceding expression gives the weaker sufficient bound Delta_eta+O(K^(-1/3)) without differentiating an asymptotic remainder. Either calculation differentiates only the explicitly finite construction, not the actual small error.

The sign of the full real Jacobian can be checked throughout J. Since N'=N/(3K), expansion of (23) gives

    det D_(s,K)(A,B)
       =-lambda N[H'(s)L(s)-(2/3)H(s)]+O(N^(-1))<0        (28)

by (9). The two terms containing lambda mu N N' H H' cancel exactly. At A=0 there is the particularly transparent identity

    det D_(s,K)(A,B)=A_s Theta'(K)<0.                       (29)

These signs use the given orientation ds wedge dK.

Fix once 0<beta<pi, for instance beta=pi/2. Because Theta is eventually strictly increasing and tends to infinity, for every sufficiently large integer m there are unique K_m^-<K_m<K_m^+ with

    Theta(K_m^-)=(2m+1)pi-beta,
    Theta(K_m)=(2m+1)pi,
    Theta(K_m^+)=(2m+1)pi+beta.                            (30)

The intervals are disjoint, their endpoints tend to infinity, and the mean value theorem with (27) gives

    K_m^+-K_m^- -> 2beta/Delta_eta.                        (31)

The approximant has exactly one zero in each open rectangle, at (s_A(K_m),K_m). At that zero,

    d w_M=-z_2(dA+i dB).

Complex multiplication by -z_2 has real determinant |z_2|^2>0. Thus its zero is nondegenerate with negative real Jacobian, and the approximant's degree is -1 once boundary nonvanishing is checked quantitatively below.

## 7. The entire-boundary margin is of order K^(-1)

Put W=w_M=z_1+z_2 on J. The shorter-action term in (4) has no remaining attenuation after multiplication by exp(N Gamma). Since both B_g have a fixed positive lower bound and finite upper bound, there are c_1,C_1>0 such that

    c_1 N^(-1)<=exp(N Gamma)max(|z_1|,|z_2|)
                                      <=C_1 N^(-1).       (32)

This is uniform on J for large K. It uses the larger actual finite term, regardless of which path has the smaller action.

Let t_A=|A|. The exact identity

    |z_1+z_2|^2/max(|z_1|,|z_2|)^2
       =(1-exp(-t_A))^2+4exp(-t_A)cos^2(B/2)               (33)

handles both possible orderings of the moduli. In particular, a modulus gap bounds the sum without phase assumptions.

On either vertical side s=s_- or s=s_+, |A|>=cN eventually, since H at that endpoint is a fixed nonzero number. Equations (32), (33) give

    exp(N Gamma)|W|>=cN^(-1)                               (34)

on both entire sides, for all K in the chosen interval.

Consider a horizontal edge K=K_m^- or K_m^+. Let c_A,C_B be the uniform constants in (25), and choose a fixed epsilon_0>0 so small that C_B epsilon_0/c_A<=beta/2. If

    |A(s,K)|>=epsilon_0 N/K,

then 1-exp(-|A|)>=c min(|A|,1) and (32), (33) yield

    exp(N Gamma)|W|>=cK^(-1).                              (35)

If |A|<epsilon_0 N/K, strict monotonicity and (25) imply

    |s-s_A(K)|<=epsilon_0/(c_A K),
    |B(s,K)-Theta(K)|<=C_B epsilon_0/c_A<=beta/2.

At the horizontal endpoint Theta is at distance exactly beta from the odd multiples of pi. The distance of B to that set is therefore at least beta/2. Also |A|<=1 for large K. The second term in (33) now bounds the normalized sum below by a fixed positive number. With (32) this is at least cN^(-1), hence at least cK^(-1).

Together with (31), which makes K comparable to K_m throughout the rectangle, this proves

    inf_(boundary(J x [K_m^-,K_m^+]))
        exp(K^(1/3)Gamma(s))|W(s,K)|>=c K_m^(-1).          (36)

The exponent K^(-1) is the sharp weakest order, not merely a convenient coarse bound. At either horizontal edge, (25) gives a unique point s_* at distance comparable to beta/K from s_A where B(s_*,K)=(2m+1)pi. It lies inside J for large K. The mean value theorem applied to A gives |A(s_*,K)| comparable to N/K. Equations (32), (33) then give

    exp(N Gamma(s_*))|W(s_*,K)|<=C K^(-1).

Thus a relative o(1) one-branch estimate or a weighted L2 error alone would not suffice for the whole-boundary homotopy.

## 8. Transfer of degree to the full actual source

The full-wall estimate (21) holds for every sufficiently large real K. In particular, uniformly for K between K_m^- and K_m^+,

    sup_(s in J) exp(N Gamma(s))|w_K(s)-W(s,K)|
                                      =o(K_m^(-1)).       (37)

The comparison uses W=w_M exactly on J, with the complete finite construction order fixed in Section 4. No term from that construction is truncated at this point.

For sufficiently large m, (37) is less than half the right side of (36). The continuous homotopy

    H_t(s,K)=W(s,K)+t(w_K(s)-W(s,K)), 0<=t<=1,

is nonzero on every point of the entire rectangle boundary. Indeed multiply its modulus estimate by the positive continuous exp(N Gamma(s)) and use (36), (37). The nonsmoothness of Gamma is harmless here: it is only a positive norm multiplier and no derivative is taken.

The approximant's unique interior zero has negative local degree by (29), and (36) excludes boundary zeros. Additivity and homotopy invariance of Brouwer degree therefore give

    deg(w_K,(s_-,s_+) x (K_m^-,K_m^+),0)
       =deg(W,(s_-,s_+) x (K_m^-,K_m^+),0)=-1.

Finally (10) multiplies the actual map by the positive constant k, with positive real determinant k^2, proving (1) for q_(D_K). Nonzero degree ensures an interior actual zero in each rectangle. Nothing here asserts that such a zero is simple or that there is only one.

## 9. Choice order, scope, and the remaining winding consumer

An acyclic order of choices is:

1. Fix the original k,d and a sufficiently small positive eta by (8). Fix the reference body, its action tie and the compact arc J using (9), and fix beta.
2. Fix A_0=1, the common admissible c_b, the normal cutoff profiles and the action mollifier. Their constants satisfy the exact hypotheses of the native H^2 estimate.
3. Fix M=Gamma_*+2. Invoke native f5 with this M and retain all its finite orders. Its own admissible order is the reserve accuracy, logarithmic shadow width, local finite order and its polynomial-growth exponent, the illuminated-overlap exponent, reflected finite order, normal height, then its threshold.
4. Establish the finite polynomial bound (16) at those fixed orders. It changes only constants and the final threshold in the logarithmic estimate.
5. Increase one threshold to cover the native domain requirements, all pointwise estimates, nonvanishing of B_g, the equal-modulus curve, phase monotonicity, and the constants in the boundary margin. Select the endpoints (30) only after this.

There is no moving eta, changing incidence, modified incident coefficient, arbitrary launch, incoming correction, finite sampling, restriction to a partial wall residual, or differentiation of a small-error O-symbol. No uniform threshold as eta decreases to zero is claimed. Full actual continuity in K is supplied separately by Section 5.

This theorem would show that actual normal-source zeros occur within a fixed physical mechanism; it is not a theorem about whole-wall winding. To infer a winding jump across K_m^- and K_m^+, one would still need the actual source to be nonzero on the complete complementary wall for every K in the same interval, or a proved accounting of all its other zero degrees. The fixed Airy glancing cores remain a separate issue: no canonical Dirichlet Fock normal-function nonvanishing theorem is proved here, and no compensated glancing-zero count is supplied. Other transition and complementary arcs would still need their own nonvanishing margins under the complete construction.

If that entire complementary nonvanishing input were supplied, the cylinder orientation would give wind(q at K_m^+)-wind(q at K_m^-)=+1. This is conditional only. The present local degree -1 neither refutes nor proves the assertion that every everywhere-nonzero actual normal source has winding zero.

The reviewed R016/R017 separator continues to require its complete isolated rank-two annular kernel and both full normal images nonzero with the stated winding mismatch. The current theorem supplies none of those additional hypotheses. It also does not give a second matching obstacle or original far-field equality.

## 10. Native and external reference ledger

Direct native predecessors:

* f5e1683a4b201c5b: complete original-plane all-order finite construction G1--G4, the exact global residual, all finite coefficient bounds, both native launch phases and complete periodic actual comparison. Its full statement and carrying proof were read. The singleton fixed B_eta fits its original reference-family quantifier.
* 209e370a8eed8fc1: exact complex-normal domain, arbitrary complete forcing, the width-uniform conjugated H^2 estimate in proof (25) under (1),(16), and the smooth action-weight construction in proof Section 4. Its full statement and carrying proof were read. The proof above independently derives the stronger H^(1/2), logarithmic, and C^0 consequences; they are not asserted to have been a clause of that native statement.

Direct external reference:

* DGS07: V. Dominguez, I. G. Graham, V. P. Smyshlyaev, A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering, Numerische Mathematik 106 (2007), 471--510; DOI [10.1007/s00211-007-0071-4](https://doi.org/10.1007/s00211-007-0071-4). The precise used statement is Theorem 5.4, (5.16), n=0,1, restated in Section 4.3. Definitions and the exact direct equation are (2.1)--(2.4), (5.1). The formal paper and text are at literature/papers/dominguez-graham-smyshlyaev-2007.pdf and .txt. The fixed parameterization and outward normal agree. No circular-obstacle-only coercivity assertion is used.

Primary-source audit: the local formal publication, its Theorem 5.4 proof, and the relevant surrounding definitions were read. The exact Matlas query returned unrelated results, so no arXiv or theorem-search identifier is invented. The DOI browser endpoint was unavailable; the author-institution Bath publication page confirmed the formal 2007 DOI, volume and pages. A targeted correction/erratum search returned no applicable correction; this is a search outcome, not a claim that no correction could exist. The local formal version is the source of the theorem, not a web snippet.

The trace, logarithmic estimate, geometry, phase calculation, endpoint margin and degree transfer are proved internally in this one candidate. Native inherited Airy and Hankel facts are used only at their native scopes. There was no mathematical computation, new actor, native submission, goal/model/account change or outward publication in this round.

