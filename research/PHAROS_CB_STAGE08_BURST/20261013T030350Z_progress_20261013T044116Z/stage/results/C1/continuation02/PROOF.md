# C1 continuation02 — full angular current connection and paid source comparison

Status: AUTHOR-UNVERIFIED; no native submission, descendants or review of the pending max2/34 packet. Same Stage08 T0/main/Goal/account/model. LIVE_STAGE.json and USER_QUOTA_CONTINUATION_OVERRIDE.md were read; the old wallclock stop is cancelled and no new one is introduced. The complete continuation01 body remains unchanged.

The complete derivation is now in Sections 2--7. The early formula below is retained as the entry point. The new result is the constructive reduction A21--A26, together with the complete actual-source consumer A27--A32. All new results remain author-unverified.

## 1. The full leading angular functional

Use the ENTIRE conditional collar entrance of accepted 8648267cb5989c98 and the complete original-source identity of f8b1ea68664329c2. Write the least ACTUAL transverse jet as U_j=A(theta) rho^m sin(m phi)+O(rho^(m+1)), m>=3. Each original own fluid has a full tangent half-plane H_j={t>0, phi in I_j}, |I_j|=pi; the common selected sector is K={0<t<1, phi in I_0}, |I_0|=ell_0. Equality of the actual fields is used only in E, and the common polynomial follows from their smooth own-side jets agreeing on that open sector.

For a smooth compact scaled vector profile Z=F e_t+G e_phi+Z_parallel e_theta and jointly chosen real scalar b, define

    D=F_t+(F+G_phi)/t,
    B=[[2F_t+b-D, G_t+(F_phi-G)/t, (Z_parallel)_t],
       [G_t+(F_phi-G)/t, 2(F+G_phi)/t+b-D, (Z_parallel)_phi/t],
       [(Z_parallel)_t,(Z_parallel)_phi/t,b-D]],
    Delta_2 b=b_tt+b_t/t+b_phiphi/t^2,
    v_m=(sin(m phi),cos(m phi),0).

All profiles may depend smoothly on theta. Longitudinal derivatives enter at the next scale, whereas the displayed mixed strain from Z_parallel survives at leading order. The full 3 by 3 spectral negative part, NOT the negative part of a selected scalar contraction, occurs in

    C_j[Z,b] = integral_Theta |A(theta)|^2 {
      integral_(H_j minus K) [m^2 t^(2m-1) v_m^T B_- v_m
                  +(1/2)t^(2m+1)sin^2(m phi)(Delta_2 b)_+] dt dphi
      +m^2 sum_(phi in boundary I_j) integral_0^infty
                         t^(2m-2)(-Z.nu_j^0)_+ dt } dtheta.       (A1)

Here nu_j^0 is the inward normal to H_j (the material-outward normal), including its different signs on the two boundary rays. Profiles equal (-sigma t e_t,a_*) in a full neighborhood of K, where a_*=1 or4; thus no leading negative density is removed from K. They vanish outside a fixed t disk. Each complete original wall appears through its own two-ray term; outside the connection support the physical current is zero on that wall.

The whole-field expansion justified in Section 3 is

    N_j(s)=Fwd+P_j^0+R_c s^(2m) C_j[Z,b]+O(s^(2m+1)),             (A2)
    P_j^0=integral_Gj [grad bar U_j (M_j^0)_+grad U_j
                                      +(W_j^0)_+|U_j|^2]>=0,
    X_j^0=d+kappa(J_j/k-d),
    M_j^0=2kappa Im(bar U_j Hess U_j)/k+R(J_j/k-d,grad kappa),
    W_j^0=k^2(J_j/k-d).grad kappa,
    R(v,z)=v tensor z+z tensor v-(v.z)Id.

This fixes the entire source background; it is not optimized over free densities. Section 4 gives the full angular-class lower identity, Sections 5--6 give the paid improvement, and Section 7 supplies the whole-field consumer. The original-source upper implication A32 remains unpaid; no uniqueness is asserted.

## 2. Exact scope, source background and legal realization

All physical quantifiers are those of the fixed problem: k>0 and d are fixed first, p=exp(ik d.x) has coefficient one, each complete smooth one-sided original wall is Dirichlet, each own exterior is connected, and all complete sources, hidden own fluid and resonances are retained. CB material and boundary connectedness are not weakened. We condition on equal complete complex FF4 far fields. For every assertion about the collar, impose the ENTIRE entrance of 8648267cb5989c98, also printed in 84c2acee94fbc236: the exact circular chart and both exact quartic/cosine sheets with their actual sides, D_geo<0, allowed alpha_geo, actual resonant lower jet, strict slope, selected full-circle common-fluid sector, and absence of another original wall. None is inferred for general crossings. Facts f8b1ea68664329c2 and 8648267cb5989c98 were freshly retrieved before proving; their precise statements and carrying proof sections were read. The new axial fact is used only at its full legal-budget scope, not as a source upper bound.

Let J_j=Im(bar U_j grad U_j), H_j=J_j/k, and fix one smooth compact kappa equal to one near BOTH complete original walls and the whole fixed interaction tube. Define X_j^0=d+kappa(H_j-d), scalar zero. Every coefficient is evaluated using its OWN actual U_j, including in hidden fluid. From Helmholtz and direct differentiation,

    div H_j=0, sym D H_j=G_j/k,
    G_j=Im(bar U_j Hess U_j), trace G_j=0.                         (A3)

The antisymmetric term Im(grad bar U tensor grad U) cancels only in the symmetric derivative. With s_j=U_j-p, the exact pure-plane cancellations are

    H_j-d=(1/k)Im[bar p(grad s_j+ik d s_j)+bar s_j grad s_j],
    G_j=Im[bar p(Hess s_j+k^2(d tensor d)s_j)
                                               +bar s_j Hess s_j]. (A4)

The actual source is s_j=-S_j q_j, where S_j has kernel exp(ik|x-y|)/(4pi|x-y|) on the ENTIRE Gamma_j and q_j=partial_nu_j U_j. Thus A2--A4 explicitly retain incident/source mixed terms and quadratic response terms; the coefficients themselves depend on the frozen actual q_j. They do not define a quadratic optimization over free densities.

For any real test pair (X,b), on each own fluid define

    M=2sym DX+(b-div X)Id,
    W=k^2(div X-b)-Delta b/2,
    n_j[X,b]=grad bar U_j M_- grad U_j+W_-|U_j|^2,
    w_j[X]=(-X.nu_j)_+|q_j|^2.                                (A5)

The exact variable-scalar current is
T(U_j)X+b Re(bar U_j grad U_j)-|U_j|^2 grad b/2; differentiation gives the signed bulk grad bar U_j M grad U_j+W|U_j|^2. On the complete wall its material-normal flux is (X.nu_j)|q_j|^2. This is also the directly proved identity in f8b proof Section 5. At infinity any compact perturbation of (d,0) has total flux -Fwd, where

    Fwd=k^2/(8pi^2) integral_S2 (1-d.omega)|F|^2,
    E_D/k=k^2/(16pi^2) integral_S2 (1-d.omega)^2|F|^2,
    Fgap=k^2/(16pi^2) integral_S2 (1-(d.omega)^2)|F|^2>0.       (A6)

These are the accepted actual-source identities, not imposed source constraints. Since H_j=0 on its whole wall, X_j^0=0 there. Integrating the signed current and separating positive/negative parts proves

    N_j^0:=integral_Gj n_j[X_j^0,0]=Fwd+P_j^0,                (A7)

with P_j^0 exactly as in A2. All integrations are over each complete own exterior; only their compact coefficient supports contribute.

For the general angular class take a fixed R>1 and profiles (Z,b,h) smooth in scaled Cartesian meridian coordinates z=t(cos phi,sin phi), smooth and periodic in theta, supported in |z|<R. Let h=1 near the closed selected unit sector K, and require Z=-sigma z in its meridian components, Z_parallel=0 and b=a_* there. The same relations hold on a small full disk around z=0, as required for smoothness; no angular singularity at the crossing circle is admitted. The neighborhood of K has positive margin in the scaled coordinates. Profiles may differ freely elsewhere and may depend on theta. Here a_* is denoted a in the remaining formulas.

Use the exact first-wall conformal chart xi=x+i y and physical map Psi(theta,x,y)=Phi(theta,Re mathfrak F(x+iy),Im mathfrak F(x+iy)). Lift a scaled vector by

    Z^(s)=s Z_x(theta,x/s,y/s) partial_x Psi
             +s Z_y(theta,x/s,y/s) partial_y Psi
             +s Z_parallel(theta,x/s,y/s)e_theta.

Set on the whole own fluid

    X_j^s=X_j^0-h_s H_j+Z^(s),  b_s=b(theta,x/s,y/s),         (A8)

and extend the compact terms by zero outside the tube. Near the actual closed Omega_s and for sufficiently small s, h_s=1 and the profile is prescribed. The exact lift of -sigma z is -sigma rho partial_rho, so A8 is exactly (V_loc,a), not just equal at leading order. Outside rho<Rs it is exactly (X_j^0,0), hence (d,0) outside the original fixed ball.

Only smooth own-side fields enter A8. If a globally defined multiplier is desired, extend its smooth coefficients through their own smooth wall by matching their normal Taylor jets with a convergent cutoff series in a boundary collar, then use a finite partition of unity. At order l choose the support of the l-th normal-jet term small enough that all derivatives of order at most l-1 are bounded by 2^-l; the series and all fixed-order derivatives converge and realize the prescribed jets. This is an auxiliary extension of a TEST COEFFICIENT, never a Helmholtz extension of U_j or identification of hidden fields. It introduces no physical material-side hypothesis.

The class includes an arbitrary longitudinal component Z_parallel, arbitrary angular shear G, independently chosen scalar b, and every divergence term. It imposes bounded scaled support R, not a far-region limit. A family changing profiles without uniform derivative bounds is treated separately by the exact whole-field lower estimate in Section 7.

## 3. Derivation and justification of the entire angular functional

At fixed theta the leading Euclidean meridian derivative of Z=F e_t+G e_phi is

    D_2 Z=[[F_t,(F_phi-G)/t],[G_t,(G_phi+F)/t]].

Its divergence is D in A1. Derivatives of the scaled longitudinal component supply the off-diagonal entries (Z_parallel)_t,(Z_parallel)_phi/t; its axial derivative is O(s). The meridian strain and axial entry therefore give exactly B in A1. In particular a nonzero G_phi contributes to divergence; a nonzero F_phi contributes to mixed strain. Neither may be omitted. The leading scalar term is

    W_j^s=-(1/(2s^2)) Delta_2 b+O(s^-1).                    (A9)

The full k^2(div X-b) part is O(1) for fixed profiles. Circular metric corrections and derivative of the volume density contribute O(s^-1) to Delta b, hence one order later in its integrated actual-field cost. Longitudinal derivatives of b enter only at O(1). In the same smooth orthonormal frame,

    M_j^s=B+O(s)+O(s^(2m-2)),
    grad U_j=m s^(m-1)t^(m-1)A(theta)v_m+O(s^m),
    U_j=s^m t^m A(theta)sin(m phi)+O(s^(m+1)),
    dx=R_c s^2 t[1+O(s)]dt dphi dtheta.                   (A10)

Remainders have the uniform differentiated versions needed on each compact fixed profile support. The origin is harmless because the coefficients agree with smooth Cartesian prescribed functions there. The terms h_s H_j have derivative O(s^(2m-2)); their background negative energy is higher order. The same Taylor polynomial on each entire own half-plane follows from the actual smooth own-side Taylor jet agreeing with the common polynomial on an open common sector. This proves equality of the jets, not equality of fields in hidden fluid or inside material.

For real symmetric matrices the map B->B_- is 1-Lipschitz in Frobenius norm. An elementary proof uses eigenbases u_i of B and v_j of C: the (i,j) entry of f(B)-f(C) in these two bases is (f(lambda_i)-f(mu_j))u_i.v_j, whereas that of B-C is (lambda_i-mu_j)u_i.v_j; square and sum and use the scalar 1-Lipschitz property of f(x)=max(-x,0). Consequently every coefficient error in A9--A10 changes the integrated budget by O(s^(2m+1)). Scalar positive parts have the analogous elementary bound. This handles eigenvalue crossings without a spectral-gap hypothesis.

Each own transverse domain is its tangent half-plane plus an angular displacement O(s) on the fixed scaled disk; the exact sheets actually give a better displacement. The displaced integral is O(s^(2m+1)) for fixed profiles. On each original wall

    |q_j|^2=m^2 s^(2m-2)t^(2m-2)|A|^2+O(s^(2m-1)),
    X_j^s.nu_j=s Z.nu_j^0+O(s^2),
    dS=R_c s[1+O(s)]dt dtheta.                           (A11)

The limiting half-plane has two boundary rays. The material normal nu_j^0 points into it, so it equals +e_phi on its lower-angle ray and -e_phi on its upper-angle ray. A11 proves the complete wall term in A1 with exactly its stated power. Away from this small tube the new vector still has zero trace on its whole wall. Axial normal components of the curved sheets and every metric error have been included in the O(s) relative error; no original wall is silently dropped.

In the prescribed K, B has meridian entries a,a and axial entry a+2sigma>0, Delta_2 b=0, and Z.nu_j^0=0 on its sides. Thus its leading negative integrand vanishes; deleting Omega_s rather than K changes no leading term. Combining A7 and A9--A11 proves A2:

    N_j(s)=Fwd+P_j^0+R_c s^(2m) C_j[Z,b]+O(s^(2m+1)).     (A12)

The accepted actual collar energy is
E_s=R_c(m ell_0/2)||A||^2 s^(2m)+O(s^(2m+1)). Define

    Lambda_j=2 C_j/(m ell_0 ||A||^2).

Then N_j=Fwd+P_j^0+Lambda_j E_s+O(s E_s). Different profiles in the two own domains are allowed; a convex combination uses their separate full costs.

## 4. An exact lower identity for all angular vector/scalar profiles

At each theta put h_m=t^m sin(m phi), a REAL homogeneous harmonic polynomial. Its two-dimensional current

    J_h=[2 grad h_m tensor grad h_m-|grad h_m|^2 Id_2]Z_perp
                     +b h_m grad h_m-(h_m^2/2)grad b

has divergence

    grad h_m^T B grad h_m-(Delta_2 b)h_m^2/2.             (A13)

The gradient is understood as a three-vector with third entry zero. The Z_parallel terms may affect the spectral negative part of B but not the signed contraction; hence A13 still applies to the full 3 by 3 matrix.

Integrate over the entire own half-plane. Compact support removes the outer boundary, and h_m=0 on BOTH rays because their angles are original nodal directions. The full signed bulk plus the signed material-normal wall integral is zero. In K the signed bulk is a|grad h_m|^2 and its integral is a m ell_0/2. Its wall weights vanish. Therefore, on H_j minus K together with both complete rays,

    signed bulk + signed walls = -a m ell_0/2.          (A14)

Let P_j^lead be the same weighted integral as A1 but with B_+ in the gradient, (-Delta_2 b)_+/2 in the scalar term, and (Z.nu_j^0)_+ in its complete wall term. All are nonnegative. Since M=M_+-M_-, A14 gives the EXACT functional identity

    C_j[Z,b]=a(m ell_0/2)||A||^2+P_j^lead[Z,b],
    Lambda_j>=a.                                      (A15)

This retains every allowed vector component and every scalar adjustment, and does not use a radial ansatz. It is a lower bound for this local angular class, not a uniqueness theorem or an obstruction to changing the current on a region of fixed positive size. Its actual whole-field consumer is A12 and Section 7 below. In particular a positive scalar shift that removes matrix cost must also carry its complete Laplacian and signed balance in A14.

## 5. A paid angular improvement over the radial connection

We now exhibit finite smooth profiles whose costs are strictly smaller than the already completed radial coefficient. This supplements A15 with an actual improvement, rather than only an impossibility statement.

Rotate or reverse the meridian angular labeling so I_0=(0,ell), ell=ell_0, H_1=(0,pi), H_2=(ell-pi,ell), interchanging j if necessary. The original leading polynomial is still plus or minus sin(m phi), since each bounding ray is nodal. Here m ell is an integer multiple of pi. Choose a smooth nonincreasing radial chi, equal to one on a neighborhood of [0,1], compactly supported in t<R. Put

    I=int_0^infinity t^(2m-1)chi(t)dt,
    L=m^2 int t^(2m-1)(-t chi'-a chi)_+
                 +(a/2)int t^(2m+1)(chi''+chi'/t)_+.    (A16)

Let eta_delta(phi) be a smooth periodic angular window equal to one on [-delta,ell+delta], zero outside [-2delta,ell+2delta], monotone on each of its two transitions. Choose delta smaller than a fixed fraction of min(ell,pi-ell). This leaves exactly ONE angular transition in each own half-plane: the upper transition in H_1 and the lower transition in H_2. The other transition is in its material-side half-plane and is not counted as fluid. This is a statement about the actual own-domain tangent limits, not a deletion of a fluid branch.

To ensure smoothness at the center, replace eta_delta by

    f_(epsilon,delta)(t,phi)/chi(t)
      =1+tau(t/epsilon)(eta_delta(phi)-1),               (A17)

where tau=0 on [0,1], tau=1 on [2,infinity) and is smooth. The quotient in A17 is only notation for the displayed right side; define f as chi TIMES that right side, even where chi=0. Choose

    Z=-sigma t f_(epsilon,delta)e_t,
    b=a f_(epsilon,delta), Z_parallel=G=0,
    X_j^s=(1-kappa)d+f_s V_loc+(kappa-f_s)H_j.           (A18)

This is a nonnegative smooth interpolation. It equals the exact collar pair on a neighborhood of its closure; it has no phase quotient and no zeros in a denominator. Its complete original-wall vector is f_s V_loc. The original exact geometry gives V_loc.nu_1=0 and V_loc.nu_2>=0 on BOTH second-sheet branches for small s. Hence the negative wall cost is EXACTLY zero for both entire original walls. The angular transition is a volume mixed-strain fee, not an omitted boundary payment.

For t>=2epsilon write f=chi eta. The entire leading matrix is block diagonal between meridian and axis, with

    B_2=[[a chi eta-sigma t chi'eta, -sigma chi eta'],
         [-sigma chi eta', a chi eta+sigma t chi'eta]],
    B_33=(a+2sigma)chi eta+sigma t chi'eta,
    D=-sigma(2chi+t chi')eta,
    Delta_2 b=a[(chi''+chi'/t)eta+chi eta''/t^2].         (A19)

Thus the angular derivative DOES create mixed strain, but creates no large divergence term. The joint scalar's entire angular Laplacian is displayed. Its negative budget is evaluated below.

On the central sector eta=1, the only negative meridian eigenvalue is (-t chi'-a chi)_+, with its eigenline radial or angular according to sigma. Since integrals of both sin^2(m phi) and cos^2(m phi) over I_0 equal ell/2, the central contribution is (ell/2)L. The excluded K has zero negative density.

On the one counted angular transition, compare B_2 with the pure off-diagonal matrix whose entries are -sigma chi eta'. The remaining entries are uniformly bounded for fixed chi; their integrated error is O(delta) by spectral Lipschitz. The pure matrix has eigenvalues plus/minus chi|eta'|, and at the limiting nodal ray v_m=(0,+/-1,0). Its contraction with the negative part is chi|eta'|/2. The change in v_m contributes O(delta) because its derivative is bounded for this fixed m and integral|eta'|=1. Consequently the ENTIRE gradient fee of that layer tends to

                    (m^2/2) I.                        (A20)

There is one such fee per own field, not two and not zero.

For the scalar angular term, the transition is at distance at most 2delta from a nodal ray. Hence sin^2(m phi)<=4m^2 delta^2 and integral|eta''|<=C/delta. Its complete negative-potential contribution is bounded by C a m^2 delta I, tending to zero. The bounded radial part on the same thin angular interval also tends to zero. This proves that including the FULL scalar Laplacian produces no additional limiting angular fee. It does not discard that term at finite delta.

Finally, the origin repair in 0<t<2epsilon has total gradient and scalar cost at most C_(delta,chi,m) epsilon^(2m). Derivatives of the repair cost O(1/epsilon) or O(1/epsilon^2), exactly offset by the vector size and actual polynomial weight. For fixed delta choose epsilon sufficiently small; then let delta decrease. Every chosen implementation remains a single finite smooth profile, fixed BEFORE s tends to zero.

Combining these estimates proves that for every tolerance zeta>0 there exist finite smooth profiles of the form A18 for which BOTH normalized own-field coefficients differ by less than zeta from

    Lambda_ang(chi)=L/m+(m/ell)I.                       (A21)

The original radial coefficient is Lambda_rad=pi L/(m ell). Integrating by parts gives, with actual compact smooth endpoints,

    int t^(2m-1)(-t chi'-a chi)=(2m-a)I,
    int t^(2m+1)(chi''+chi'/t)=4m^2 I.

Since m>=3 and a in {1,4}, positive parts imply L>=m^2(2m+a)I. Therefore

    Lambda_ang/Lambda_rad
        =ell/pi+m^2 I/(pi L)
        <=ell/pi+1/[pi(2m+a)]<1.                       (A22)

The final strict inequality uses ell<=2pi/3 and 2m+a>=7. Choose zeta smaller than the resulting strict margin. This supplies an ACTUAL paid improvement for EVERY allowed m,a,ell over the same chosen radial chi. It is not an assertion that the exact angular infimum equals A21.

## 6. Finite smooth examples below the old uniform radial lower constant

A22 compares with the actual radial coefficient for the SAME chi. We can also go below continuation01's universal radial lower constant pi(2m+a)/(2ell) in explicit parameter ranges. This distinction matters: a reduction of a poorly chosen chi alone would not establish the latter assertion.

Use the following compact, continuous prototype, with beta>2m and beta>a, and a FIXED radius R=2:

    chi_beta(t)=1                                      (t<=1),
                (t^(-beta)-2^(-beta))/(1-2^(-beta))     (1<t<2),
                0                                     (t>=2).

It is only a device for computing a limit of legal smooth profiles. Put r=2^(2m-beta), y=2^(-beta), c=1-y. Direct integration gives

    I=1/(2m)+[(1-r)/(beta-2m)-(r-y)/(2m)]/c,
    I_grad=[(beta-a)(1-r)/(beta-2m)+a(r-y)/(2m)]/c,
    I_mass=[beta^2(1-r)/(beta-2m)+beta r]/c,
    L=m^2 I_grad+(a/2)I_mass.                           (A23)

The scalar radial Laplacian has a NEGATIVE derivative-jump atom -beta/c at t=1 and a POSITIVE atom beta*2^(-beta-1)/c at t=2. The positive atom, weighted by t^(2m+1), is exactly the beta r/c term in I_mass. Thus no endpoint scalar cost has been dropped. In the open annulus its density is beta^2 t^(-beta-2)/c>0. These observations prove every term in A23 by hand.

To realize A23 smoothly, let x=log t and convolve the continuous piecewise profile chi_beta(exp x) with a smooth nonnegative compact mollifier, then shift its argument by two mollifier widths. The resulting chi is smooth, nonincreasing, equals one on a neighborhood of [0,1], and has support within t<2 exp(3epsilon_rad). If the exact old support radius 2 is required, first replace the prototype's endpoint by 2 exp(-4epsilon_rad), with the corresponding constant in its formula; the smoothed support then lies strictly below 2 and the same limiting coefficients A23 result. This remains one fixed small-scale profile radius, not a cutoff sent into a remote physical region. The three integrals tend to A23. For I and I_grad this follows from uniform convergence and convergence of the first derivative in L1 on a fixed compact x interval. For I_mass, in x coordinates the operator is t^-2 partial_x^2. Away from the two endpoints convergence is uniform; near each endpoint its single atom has the indicated fixed sign, while the smooth density has vanishing mass as the neighborhood shrinks. Positivity of the mollifier preserves the atom sign. These facts give convergence of the positive part with the smooth positive weight. They also provide a direct elementary proof of the required limit without a signed-distribution shortcut.

Now choose beta=4m. Then r=2^(-2m), y=r^2, and A23 simplifies to

    I=1/[m(1+r)],
    Lambda_ang,proto
       =(2m+1/ell)/(1+r)
                    +a(7-2r-r^2)/[2(1-r^2)]
       <2m+(7a/2)+1/ell.                               (A24)

The last inequality uses 0<r<=1/64<1/3, which implies
(7-2r-r^2)/(2(1-r^2))<7/2. If ell=pi/3, the old radial lower constant is 3m+3a/2. Therefore A24 is strictly below that constant whenever

                         m>2a+3/pi.                   (A25)

In particular this holds for every allowed m>=3 when a=1, and for every allowed m>=9 when a=4. All inequalities are strict, so first choose a sufficiently accurate finite radial smoothing, then finite angular and origin profiles from Section 5, to obtain an actual smooth connection satisfying the same strict comparison. No nonsmooth profile is used as a physical multiplier.

For completeness a second explicit choice covers large m also at ell=2pi/3. Set beta=8m in A23. Since a<=4, r<=2^-18, y<=2^-24 and m y<=3*2^-24 for m>=3, the displayed formulas give the elementary bound

    Lambda_ang,proto
       <(4m/3)+(31a/6)+2/(3ell)+1/1000.               (A26)

For example, bound I_grad by [(beta-a)/(beta-2m)+a r/(2m)]/(1-y), I_mass by [beta^2/(beta-2m)+beta r]/(1-y), and I by 1/(2m)+1/[(beta-2m)(1-y)]. Substituting beta=8m gives the main terms in A26. The total remainder is bounded by
2y[(4m/3)+(31a/6)]+(9a/2)r/(1-y)+y/[3ell],
which is less than 1/1000 using the preceding powers of two and ell>=pi/3. This is a hand bound, not a numerical search.

For ell=2pi/3 the old lower constant is 3m/2+3a/4. The right side of A26 is below it for every allowed m>=30 if a=1 and for every allowed m>=111 if a=4; using 1/pi<1/3 proves these sufficient ranges immediately. Finite smooth realizations again preserve the strict margin.

No optimality assertion is made for the remaining small-m, large-a cases. The new conclusion valid in ALL allowed cases is the strict improvement over the same radial profile in A22. A24--A26 additionally prove that the old uniform radial bound is not a lower bound for the full angular class. The angular-class lower bound established here is A15, with its actual source consumer below.

## 7. Complete original-source consumer and the first unpaid implication

For the finite smooth improved connection, A12 and A21 yield simultaneously

    N_j(s)=Fwd+P_j^0+Lambda_j E_s+O(s E_s),
    |Lambda_j-Lambda_ang(chi)|<zeta, Lambda_j>=a.        (A27)

Here P_j^0 is the entire original-source response A2--A7. It is independent of s and has never been replaced by a favorable free-source choice. The old radial body remains valid and unchanged; A27 is a different, cheaper angular architecture. Its coefficient is still positive. For any 0<=lambda<=1, the sought upper comparison would require

    [lambda Lambda_1+(1-lambda)Lambda_2-1/2]E_s
        +lambda P_1^0+(1-lambda)P_2^0+Fgap+O(s E_s)<=0. (A28)

The leading coefficient is at least a-1/2>0. In particular neither the paid angular saving nor any signed term in this evaluated background can pay the FIXED positive Fgap by shrinking s. This is a conclusion about the specified actual-current background and local replacements; it does not preclude another full-source proof.

There is a stronger lower estimate that does not require bounded derivatives, a fixed angular shape, bounded multiplier amplitude, or even the asymptotic functional. Let T_s be the full tube rho<Rs, R fixed, and allow ANY lawful vector/scalar pair equal to (X_j^0,0) outside T_s and equal to the collar pair near Omega_s. It may depend on s arbitrarily. Its separate negative budget satisfies the EXACT comparison

    N_j(s)=N_j^0
       - integral_(Gj intersect T_s) n_j[X_j^0,0]
       + integral_((Gj intersect T_s) minus closure(Omega_s)) n_j[X_j^s,b_s]
       + integral_Gamma_j w_j[X_j^s]
       >= Fwd+P_j^0-integral_(Gj intersect T_s) n_j[X_j^0,0]. (A29)

Outside T_s both complete coefficients agree and the background wall cost is zero. Every replacement term is retained and nonnegative; this explains the inequality without any favorable sign assumption on new coefficients.

Near the actual circle kappa=1, W_j^0=0, M_j^0=2G_j/k. Smooth own-side Taylor bounds give |U_j|<=C rho^m, |grad U_j|<=C rho^(m-1), |Hess U_j|<=C rho^(m-2). Therefore

    integral_(Gj intersect T_s) n_j[X_j^0,0]
                   <=C_R s^(4m-2),
    N_j(s)>=Fwd+P_j^0-C_R s^(4m-2).                    (A30)

The constant depends on the fixed ACTUAL sources and fixed R, not on the replacement profiles. Both original own half-planes and all their actual small-fluid portions are included in this estimate. For the same fixed pair, choose s so that E_s/2+C_R s^(4m-2)<Fgap. Then no connection in this entire shrinking-support class can meet N_j<=E_s/2+E_D/k; the same statement holds for a convex combination of the two own budgets. This is the promised whole-field consumer of the angular lower result. It is stronger than a mere sign observation on a local model.

A30 does NOT classify all connections in the fixed interaction region. If one changes the multiplier on a region T of fixed positive size, the removed background may be order one. The exact complete replacement deficit then is

    Delta_j(T;s)=integral_(Gj intersect T) n_j[X_j^0,0]
       -integral_((Gj intersect T) minus closure(Omega_s)) n_j[X_j^s,b_s]
       -integral_Gamma_j w_j[X_j^s],
    N_j(s)=Fwd+P_j^0-Delta_j(T;s).                      (A31)

Assume T contains Omega_s and the full support of the change. All volume integrals retain own hidden fluid; the wall integral is on the entire original wall. Formula A31 is valid whether its deficit is positive or negative. A source upper bound in the existing consumer requires an INDEPENDENT actual-source estimate

    lambda Delta_1(T;s)+(1-lambda)Delta_2(T;s)
       >= Fgap+lambda P_1^0+(1-lambda)P_2^0-E_s/2.      (A32)

This is the first unpaid implication. The angular derivation has not proved it. The concrete unused next input is the actual correlated pair (q_1,q_2) in A3--A4/A31 on a specified fixed-size T; one must evaluate a new vector/scalar replacement there and estimate its COMPLETE signed deficit A31 using both original source equations. It cannot be supplied by the local homogeneous jet, by erasing P_j^0, by a freely optimized source, or by moving a cutoff to infinity.

The failure of the sign consumer A28 is consequently localized precisely: angular freedom reduces the explicit local fee but leaves the order-one source background intact. MAIN04/MAIN05 concern different normalized-phase connections and are not used as universal obstructions. The new MAIN07 follow-up was read as a pointer; its strict phase-wall assertion is not needed for this nonsingular architecture and was not promoted to a premise.

## 8. Natural mathematical boundary and verification status

This continuation has produced a complete leading angular variational functional, a full-class local signed identity, a constructive paid improvement with smooth realization and both-wall accounting, explicit ranges below the old radial lower constant, and the exact whole-field limitation plus fixed-size next consumer. It has not optimized the entire angular functional in all parameters and has not paid A32. All new formulas are AUTHOR-UNVERIFIED advice, not accepted facts. No native submission, descendant, computation, source search for physical counterpairs, other-project access, or external publication occurred. The pending max2/34 packet was neither read nor reviewed. N/X/CB/SC remain OPEN.
