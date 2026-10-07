# Actual moving exterior DtN, dense-domain Riccati and complete analytic remainder

H-forward AUTHOR_RESEARCH. Requested gpt-6-astra/ultra, backend UNKNOWN, RH_MODE=RETHLAS_ONLY. No descendants, nonauthor review or verifier call. This file is a proof candidate for a forward tool. It neither constructs a double-zero state nor enlarges the C105 zero-control section.

## 1. Exact object, hypotheses and dependencies

Let k>0 be fixed. Let Phi be a conjugation-real holomorphic meridian map on a specified annulus. At real levels r=e^s in an interval I let X_r be the actual revolved embedding, with M,J,Z exactly as in C095 analytic_foundations, an:meridian-factors. Assume the real levels form nested smooth embedded spheres, bound domains D_s with connected exteriors, and have a regular positive meridian metric. Assume the resulting shell is the actual exterior fluid of the innermost body. These are geometric conditions; no zero-wall property is assumed for the intermediate levels. Both pole extensions and all branches are the continued positive real ones.

For every s, let P_s be the outgoing exterior Helmholtz Dirichlet solver on R^3\D_s. Choose a fixed large sphere S_R containing the levels with positive distance. Its exact boundary operator is T_R Y_lm=k H_l'(kR)/H_l(kR) Y_lm for EVERY l,m. Only the scattered/outgoing field is used in P_s. The original fixed incident p is irrelevant to the definition of this linear forward map and is never changed.

The quantitative ordinary input is the norm K_s of the genuine truncated-exterior variational inverse on zero-inner-trace H1 with this exact T_R. It is not a normalized analytic inverse or C1. Below, ordinary invertibility is reconstructed without requiring closeness to a sphere, and every estimate exposes its dependence on K_s. For a family one must supply bounds for these actual norms or the finite local inverse estimates described below. No arbitrary uniform bound is inferred from real uniqueness.

C095 dependencies used in full: an:radial-asymptotics and its all-degree Hankel/radiation justification; an:variational and its form/normal convention; an:gauge including pole proof; an:propagation including exact reference Green signs. The relevant full proof blocks are read and SHA-bound in SOURCE_INTEGRITY.json. The C095 smallness hypotheses for analytic rotation/inversion are NOT imported to the present non-small setting. The new proof of differentiability is the ordinary real-domain argument below. The analytic conclusion in section 6 depends on the separately derived lead lens estimate on its STRONGER far-level geometry; its proof mechanism and ordinary constants have been author-checked, not independently accepted.

Define H^m_zon(S^2) with coefficients weighted by (l+1)^m. Finite zonal harmonics are dense in H^m_zon and in A_tau^p. Smooth zonal functions form the common dense domain on which all differential identities below are initially taken.

## 2. Moving-domain differentiability from the actual outgoing inverse

Fix s0. Choose a smooth compactly supported real ambient vector field equal to the level velocity d_s X_s on the nearby boundaries and zero near S_R. In a tubular collar this is given in (s,theta,phi) coordinates by a cutoff times d_s X_s; extend by zero. Its local flow Psi_s maps the reference truncated exterior Omega_0 onto Omega_s and equals the identity near S_R. All coefficients and their derivatives are controlled by explicit collar thickness, embedding/inverse Jacobian and C^m bounds. No global smallness to a spherical shape is required. Only |s-s0| is chosen small enough for this ordinary coordinate chart.

On the fixed Omega_0 set F_s=D Psi_s, d_s=det F_s, A_s=d_s F_s^-1 F_s^-T. With V={v in H1(Omega_0): v|inner=0}, use

    a_s(u,v)=integral_Omega0 (A_s grad u . grad conjugate(v)
                             -k^2 d_s u conjugate(v))
                 -integral_SR (T_R u) conjugate(v).

For real s, A_s is positive definite. The exact T_R has leading real part -(l+1)/R and an order-minus-one remainder, including every finite mode. Add a positive mass to the volume principal form and replace -T_R by +(N+1)/R on S_R. This gives a coercive form by positive ellipticity, the H1 mass and the bounded trace. The difference from a_s is compact: interior mass uses compact H1 to L2, and the sphere remainder uses its decaying diagonal and compact trace into lower boundary order. Thus a_s:V->V* is Fredholm of index zero.

For a homogeneous kernel, the imaginary part of the form gives

    sum_lm Im(k H_l'(kR)/H_l(kR)) |u_lm(R)|^2 =0,
    Im(k H_l'/H_l)=1/(k R^2 |H_l(kR)|^2)>0.

The complete outer trace vanishes. The natural exact boundary condition gives its normal derivative zero as well. Glue the complete outgoing series, which is zero outside S_R. Constant-coefficient Helmholtz continuation through overlapping fluid balls propagates zero throughout the connected exterior. One justification uses the convergent regular solid-wave expansion on each ball; zero on a subball kills all its coefficients, and an overlapping chain reaches every point. Hence the kernel is zero. Finite-rank approximation of the compact perturbation then proves surjectivity as in C095. In particular K_s=||a_s^-1|| is finite for each actual real configuration.

Let E be a fixed bounded trace lifting H^(1/2)(inner reference)->H1(Omega_0), zero near S_R; C_E=||E||. Let L_s be the operator norm of a_s on H1 x H1, and L'_s the norm of its coefficient derivative there. All these are ordinary, unweighted constants. The inverse identity

    a_(s+h)^-1-a_s^-1
       =-a_(s+h)^-1 (a_(s+h)-a_s) a_s^-1

and the norm derivative of A_s,d_s prove differentiability of the inverse and

    (a_s^-1)'=-a_s^-1 a'_s a_s^-1.

This is a proof of the derivative, not a formal differentiation of a presumed inverse family. In a chart with ||a_s-a_s0|| K_s0<=1/2, the Neumann estimate gives K_s<=2K_s0; a sufficient radius is determined by 2 K_s0 sup L'_s. A compact real parameter interval can be covered by finitely many such explicit local estimates. This records what quantitative input a uniform family needs.

For fixed transported Dirichlet datum f the actual pulled solution is

    U_s f=Ef-a_s^-1[a_s(Ef,.)],
    ||U_s f||_H1 <= C_E (1+K_s L_s)||f||_H^(1/2),
    U'_s f=-a_s^-1[a'_s(U_s f,.)],
    ||U'_s f||_H1 <= K_s L'_s C_E(1+K_s L_s)||f||_H^(1/2).

The full exterior solution is identified by gluing at S_R with its unchanged exact T_R. Therefore these are derivatives of the ACTUAL outgoing family, not of an arbitrary interior problem.

Let Lambda_s be the conormal in the FIXED angular reference measure. For reference test g,

    <Lambda_s f,g>=-a_s(U_s f,Eg).

The minus sign is the material-outward normal convention: the annulus inner outward normal is the opposite. Its derivative is

    <Lambda'_s f,g>=-a'_s(U_s f,Eg)-a_s(U'_s f,Eg).

In particular

    ||Lambda'_s||_(H^(1/2)->H^(-1/2))
       <= C_E^2 L'_s (1+K_s L_s)^2.                         (D1)

Also ||Lambda_s||<=C_E^2 L_s(1+K_sL_s). Formula D1 accounts for all moving-domain coefficients, not only variation of the boundary normal. Pullback to the transported angular coordinates merely conjugates by the smooth boundary chart and preserves differentiability with its own explicit chart norms.

For completeness, sufficient higher-domain regularity is

    s |-> Lambda_s is C1 as H^(m+2)_zon -> H^m_zon, m>=0,     (D2)

provided the level family and pullbacks have the corresponding smooth spatial bounds. It can be obtained without an analytic estimate: subtract a smooth boundary lifting, flatten a fixed boundary chart, use tangential difference quotients in the positive elliptic form to estimate first tangential derivatives of the gradient, then solve the equation for its second normal derivative using the nonzero normal-normal coefficient. This proves the local H2 estimate. Iterating the same tangential differences, commuting the finitely many coefficient derivatives, and solving successively for the highest normal derivatives proves the H^(m+2) estimate. A partition of unity and interior difference quotients complete the truncated domain; the full outgoing sphere part is handled by its exact diagonal, whose differentiated finite-order bounds are given by the radial series. Apply these estimates to the inverse-difference equation above and its remainder after subtracting h U'_s. The coefficient difference quotient converges in the required C^(m+2) norms and the weak remainder converges in H1; the same higher estimates upgrade it to the required trace norm. The normal trace costs one derivative (then a half trace derivative); taking H^(m+2) boundary input and relaxing to H^m output leaves sufficient slack. Constants depend on ellipticity, charts, coefficient derivatives, R,k and K_s. This argument concerns ordinary Sobolev scales and does not purport to bound an exponential weight.

## 3. Gauged map versus physical maps at every real level

Put h_s=r^(1/2)sqrt(M_r), alpha_s=1/2+M_s/(2M). The actual physical normal operator T_s differentiates P_s in the material-outward normal. The actual area density relative to dOmega is

    j_s=r^2 M_r sqrt(J_r),       Lambda_s=j_s T_s.

Conformal meridian orthogonality gives normal speed r sqrt(J_r), so the gauged trace-to-radial-derivative map is

    B(s)f=alpha_s f+h_s r sqrt(J_r) T_s(h_s^-1 f)
         =alpha_s f+r^-1 M_r^-1/2 Lambda_s M_r^-1/2 f.       (D3)

The r^-1 is indispensable. At r=1 this specializes to the C095 displayed formula. Equation D3 and D2 prove B is C1 on H^(m+2)->H^m and B:H^(m+1)->H^m is bounded. Derivatives of r,M and both multipliers are included. The frozen angular coordinate makes N independent of s. Replacing Lambda by T without area, or deleting the r factor, changes the operator and invalidates the following identities.

## 4. R1 through both poles

In physical meridian coordinates (Z,Y), the axisymmetric equation for u is

    u_ZZ+u_YY+Y^-1 u_Y+k^2u=0.

For Y>0 set v=sqrt(Y)u. Direct differentiation gives

    v_ZZ+v_YY+(k^2+1/(4Y^2))v=0.

Conformal pullback and Y=r sin(theta) M yield, after undoing only the singular sqrt(sin(theta)) intermediate factor, the regular variable y=r^(1/2)sqrt(M)u and

    y_ss-A^2 y+W(s)y=0,  A=N+1/2,
    W=k^2 r^2 J+(J/M^2-1)/(4(1-mu^2)).                   (R1)

Here A^2=-Delta_S2+1/4 on zonal functions. Near a pole let m=r mu and z=i r sqrt(1-mu^2). Symmetric Taylor expansion gives

    M=Phi'(m)+z^2 Phi'''(m)/6+O(z^4),
    J=Phi'(m)^2+z^2[Phi'(m)Phi'''(m)-Phi''(m)^2]+O(z^4).

Consequently (J/M^2-1)/(4(1-mu^2)) extends holomorphically to BOTH poles, with value -r^2 S(Phi)(+/-r)/6, S(Phi)=Phi'''/Phi'-(3/2)(Phi''/Phi')^2. M is nonzero on the stated domain, so the final gauge is regular. Thus R1 holds globally on the real sphere by continuity, not merely away from its axes. The non-small validity of this algebra depends on the geometric map/branch conditions, not the old inverse theorem.

## 5. Actual restriction identity gives R2 and R3

Fix s and smooth zonal f. Solve the ACTUAL outgoing problem outside D_s with gauged trace f. For t>s in the nested fluid region let y_f(t) be this same field's gauged trace on X_exp(t). Outgoing uniqueness in the exterior of D_t implies exactly

    partial_t y_f(t)=B(t)y_f(t).

It is only restriction to a smaller fluid exterior; no value of this field inside D_s is taken. Smooth up-to-boundary regularity and section 2 allow the right derivative at t=s. Differentiating gives

    partial_t^2 y_f(s)=B'(s)f+B(s)^2 f.

R1 evaluates the same left side as (A^2-W(s))f. Therefore, as an identity H^(m+2)_zon->H^m_zon and initially on the common dense C-infinity domain,

    B'(s)+B(s)^2=A^2-W(s).                               (R2)

All low degrees, including l=0, remain. This selects the genuine outgoing B by the physical inverse; R2 is not used to select one of the possible Riccati branches. Let C(s)=B(s)+A. Since A is independent of s, expanding B=-A+C gives

    C'(s)-A C(s)-C(s)A+C(s)^2=-W(s).                    (R3)

These identities alone imply no analytic inverse or collar estimate.

## 6. Complete analytic parametrix under the far-level geometry

This is a non-small consequence of the lead's exact lens estimate, whose additional real geometry is stated here explicitly. Fix a level a, positive width tau, and a farther REAL fluid level b with ell=b-a>tau. Assume regular embedded nested real levels through b and analytic nonzero coefficient branches on a slightly larger annulus containing

    exp(a-tau-eta)<|w|<exp(b+eta), eta>0.

On theta(t)=min(tau+t-a,b-t), assume only the resulting explicit analytic bounds of W, not the desired outgoing estimate. The removed pole formulas above give bounded W on the corresponding wider ellipses. Let M_W bound multiplication by W(t) in the capped and uncapped A_theta(t)^p norms, p=1/4. A concrete bound is obtained from its full Legendre expansion W=sum_j w_j P_j:

    M_W <= sup_t sum_j |w_j(t)|(2j+1)(j+1)^|p| exp(theta(t)j).

The analytic spare margin bounds |w_j(t)| by C_geom (j+1)exp(-(theta(t)+eta/2)j), so this is a convergent, computable majorant from geometry. Both zero and positive theta are included. C_geom includes the pole-disk Cauchy bounds, M^-1 and Phi derivatives; it contains no forward inverse.

Write F for the ordinary bound sup_t ||y(t)||_H^p <= F ||g||_A_tau^p for the same actual solution, obtained from the metric/lifting/physical-inverse estimate in GEOMETRY_CONSTANTS_002 and the one-dimensional trace inequality. Let C_lens be the constant in the lead's lens result, sup_t||y(t)||_A_theta(t)^p<=C_lens||g||_A_tau^p. To avoid an assumption hidden in this symbol, the proof mechanism is as follows. In the DD reference Green equation, use E_K(t)=exp(theta(t)min(N,K)); W multiplication is bounded uniformly in K by the displayed full sum. With c_ell=(1-exp(-ell))^-1, the high-output Green bound is <=c_ell ell M_W/(L+1). Choose L so this is <=1/2. The low-output term is bounded by c_ell ell exp(theta_max L) M_W F ||g||. The two boundary lifts are bounded by c_ell(1+F)||g||. Absorbing gives the valid coarse constant

    C_lens <=2c_ell[1+F+ell exp(theta_max L) M_W F],
    L+1>=2 c_ell ell M_W, theta_max=(tau+ell)/2.            (D4)

Here a harmless enlargement of c_ell may be made to cover the Green coefficient; its exact kernel is bounded by c_ell/(l+1)exp(-(l+1/2)|s-t|). No finite-mode term was inverted or set to zero. For each finite K, the physical H1 solution supplies finiteness of the capped norm. Monotone convergence in K gives the endpoint exponential norm. This is the lead's lens proof, restated to expose constants, not an independent discovery claim. It requires the far-level real fluid and cannot be inferred from a short collar alone.

Now differentiate the exact reference representation at its INNER endpoint. With

    L_a(t)=sinh(A(b-t))/sinh(A ell),
    G(s,t)=-sinh(A(min(s,t)-a))sinh(A(b-max(s,t)))
                                      /(A sinh(A ell)),

one has G_s(a,t)=-L_a(t), and for the same physical outer trace h=y(b),

    (B(a)+A)g=-2A/(exp(2A ell)-1)g
                +A/sinh(A ell)h
                +integral_a^b L_a(t)W(t)y(t)dt.              (D5)

The sign and all factors follow by differentiating both endpoint lifts, not by a principal-symbol argument. Both h and y are the actual outgoing response to g. No physical Helmholtz DD inverse is involved; the reference operator d_s^2-A^2 has strictly positive A_l even at l=0.

Let epsilon=ell-tau>0. The elementary inequalities give

    ||2A/(exp(2Aell)-1)|| <= 1/ell,
    ||[A/sinh(Aell)] : H^p->A_tau^p||
       <=2 c_ell exp(-ell/2) exp(epsilon)/(e epsilon),

using A_l=l+1/2<=l+1 and max_(x>0) x exp(-epsilon x)=1/(e epsilon). For the volume term, theta(t)>=tau-(t-a), so after comparing its two weights,

    exp((tau-theta(t))l)|L_a,l(t)|<=c_ell exp(-(t-a)/2)<=c_ell.

It follows from D4 and D5 that the COMPLETE remainder satisfies

    ||(B(a)+A)g||_A_tau^p <= C_B ||g||_A_tau^p,
    C_B <=1/ell+2c_ell exp(-ell/2)exp(epsilon)/(e epsilon) F
                         +c_ell ell M_W C_lens.             (D6)

This is an actual same-width ORDER-ZERO remainder bound, with no smallness to a sphere. It does not claim order minus one. The old full conormal loses one order; D6 proves its gauged principal cancellation with the actual global branch and a complete remainder estimate. Low modes and possible strong ordinary resolvent amplification are retained through F. No index or invertibility follows for B+A or any real shape operator.

For C109's interval s in [log Q,delta], take a=s, tau=H+s and one fixed farther real level b>H+2delta. Then a-tau=-H, ell-tau=b-H-2s>=b-H-2delta>0. Uniform bounds follow from the same annulus plus ordinary inverse/lifting bounds for the actual exterior family at these levels. The Joukowski family in GEOMETRY_CONSTANTS_002 verifies this geometry nonperturbatively. The required actual K_s bounds are ordinary forward data, and are not supplied by the old small-chart shape inverse.

## 7. Limits and first open arrow

R1-R3 and D1-D3 are ordinary moving-domain results on the actual exterior family. D4-D6 need the stronger far-real-level analytic geometry and the stated ordinary forward constants. The shorter collar hypothesis by itself has not been proved to imply this geometry. The leading local pole-removal algebra alone also does not guarantee global embedding.

The non-small spheroid example is a forward geometry, not an exact two-zero-wall state for the prescribed source. At the actual C105 S0 the old section already supplies local forward estimates; substituting S0 into these formulas does not enlarge its zero-control range. The complete ordered high real operator and the actual source/core equations remain as in the frozen sources, with no Q_j controls added. H-full owns that downstream test.

First open arrow for terminal use: the new geometric forward estimates and complete ordered response must yield a protected source-relative high/core solve on an attained zero-control region beyond the old SECTION. This file does not discharge that arrow. No falsity of that implication's conclusion, original-p endpoint, or full-class exclusion is asserted.

## 8. Reproduction

Reconstruct the pullback form with the exact sphere T_R, apply its inverse-difference identity, and differentiate the extension formula to obtain D1. Compute the metric and gauge factors before changing normal convention; verify D3 including r^-1. Expand the symmetric divided differences at both poles, then restrict the actual outgoing solution to higher real levels to obtain R2/R3. Finally differentiate the displayed DD reference kernel at a, preserving h=y(b), and check the diagonal bounds degree by degree to obtain D5-D6. All steps are analytic exact arguments; no floating scattering, finite physical-mode replacement, numerical continuation or optimization is used.
