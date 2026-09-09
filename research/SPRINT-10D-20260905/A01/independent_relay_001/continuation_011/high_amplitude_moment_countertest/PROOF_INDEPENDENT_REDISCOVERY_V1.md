# Exact pressure-moment identities and a stress-sign obstruction to the proposed contradiction

This is a bounded author-side investigation of the original fixed-plane pair problem. It proves necessary identities for every hypothetical physical equal-data pair, a sign-change result for every individual physical obstacle, and an exact auxiliary nested example showing that the pressure and virial identities are mutually compatible. The example uses an explicitly different entire Herglotz incident; it is not an original fixed-plane counterpair. No verifier result is used as a premise.

## 1. Original setup and the local distribution identity

Fix real k>0, a real unit d, and p(x)=exp(ik d·x), with coefficient one. Let D_i be nonempty bounded open C-infinity one-sided obstacles, with connected exteriors G_i=R^3\closure(D_i). Their physical total fields U_i=p+s_i satisfy

    (Delta+k^2)U_i=0 in G_i,
    U_i=0 on the complete boundary of D_i,

and s_i are outgoing. Suppose their full complex far fields agree, in the normalization

    s_i(r theta)=exp(ikr)F(theta)/r+O(r^-2).

The standard smooth exterior solution properties used here are: smoothness up to the original boundary; real analyticity in the exterior; the exterior Green representation and its differentiable far-field expansion; Rellich uniqueness for a zero outgoing far field; and unique continuation on a connected open domain. The differentiable expansion follows directly by expanding the outgoing Green kernel on a fixed containing sphere, so in particular s_i and grad s_i are uniformly O(r^-1). No global field equality on bounded common-exterior components is assumed.

Let nu_i point from D_i into G_i. Set q_i=partial_nu_i U_i and P_i=|q_i|^2/2. On G_i define the real symmetric tensor

    (T_i)_{ab}=Re(partial_a U_i partial_b conjugate(U_i))
       -(1/2)(|grad U_i|^2-k^2|U_i|^2) delta_ab.             (1.1)

The convention for tensor divergence is (div T)_a=partial_b T_ab. Direct differentiation of (1.1) gives div T_i=0: the Hessian term is one half the derivative of |grad U_i|^2, and the two remaining terms cancel by Delta U_i=-k^2 U_i. At the boundary the tangential derivatives vanish, so grad U_i=q_i nu_i and

    T_i=|q_i|^2(nu_i tensor nu_i-I/2),
    T_i nu_i=P_i nu_i.                                     (1.2)

Extend T_i by zero into D_i. Its distributional divergence is exactly

    div(1_Gi T_i)=P_i nu_i dS_i.                           (1.3)

Indeed, for a compactly supported test vector X, integration by parts in G_i uses its inner normal -nu_i and gives

    -integral_Gi T_i:grad X=integral_boundaryDi P_i X·nu_i.

This verifies the positive sign in (1.3) without importing a mechanical-force sign convention. The force below always means the integral of T_i nu_i with this normal.

## 2. All affine moments of the compact tensor difference

Rellich and unique continuation give U_1=U_2 outside a containing ball. Therefore

    S=1_G1 T_1-1_G2 T_2                                   (2.1)

is compactly supported and locally bounded. Its distributional divergence is the difference of the two boundary measures in (1.3). Cut off any affine vector field outside a neighborhood of this compact support to obtain the exact identities

    integral_boundaryD1 P_1 nu_1
       =integral_boundaryD2 P_2 nu_2,                      (2.2)

    integral_boundaryD1 P_1 (x-c)_b nu_1a
       -integral_boundaryD2 P_2 (x-c)_b nu_2a
          =-integral_R3 S_ab                              (2.3)

for every c in R^3 and every a,b in {1,2,3}. Equation (2.2) makes (2.3) independent of the choice of origin. Because S is symmetric, the antisymmetric part of (2.3) gives equality of all three torque components:

    integral P_1 (x-c) cross nu_1
       =integral P_2 (x-c) cross nu_2.                     (2.4)

In particular, compact support does not force the first moment in (2.3) to be zero. It forces that moment to equal minus the integral of S. The distributional divergence of S is not zero in general.

Let W_i be the zero extension of U_i into D_i. Whole Dirichlet data imply W_i belongs to H^1_loc and grad W_i=1_Gi grad U_i almost everywhere. Define the finite differences

    M=integral_R3 (|W_1|^2-|W_2|^2),
    K_ab=integral_R3 Re(partial_a W_1 partial_b bar(W_1)
                       -partial_a W_2 partial_b bar(W_2)). (2.5)

These are integrals of compactly supported differences. They are not differences of two divergent whole-space integrals. On a ball containing both obstacles and the support of their field difference, integration by parts in the two smooth perforated balls gives

    integral (|grad W_1|^2-|grad W_2|^2)=k^2 M.             (2.6)

The inner terms vanish because U_i=0 on their full boundaries. The outer terms Re integral bar(U_i) partial_r U_i are identical, since the fields agree there. This proves (2.6).

The isotropic part of the integral of S is consequently zero, and

    integral S=K,  tr K=k^2 M.                             (2.7)

Thus (2.3) supplies the complete first-moment matrix, not merely its trace. In matrix notation, put

    B_i(c)=integral_boundaryDi P_i nu_i tensor (x-c).

Then

    B_2(c)-B_1(c)=K,
    integral P_2 (x-c)·nu_2-integral P_1 (x-c)·nu_1=k^2 M. (2.8)

B_i need not itself be symmetric, but its difference is. Every constant matrix multiplier is included: for X(x)=a+A(x-c), the pressure integral difference is -K:A. No convexity or positivity of A was used.

### Optional exact trace normalization

There is an equivalent tensor gauge which exposes the mass term pointwise and does not change any pressure source or affine moment. The function f_i=|W_i|^2 is globally C^1 and piecewise smooth, with zero value and zero first derivative on its obstacle boundary. Hence its second distributional derivatives are ordinary locally bounded functions, without surface delta terms. Define

    S_c=S+(1/8)(I Delta-Hess)(f_1-f_2).                    (2.9)

Mixed derivatives commute, so div S_c=div S. The added compactly supported second derivatives have zero integral. In each exterior Delta |U_i|^2=2|grad U_i|^2-2k^2|U_i|^2, and the same identity with both sides zero holds inside the obstacle. Therefore

    tr S_c=k^2(f_1-f_2) almost everywhere.                  (2.10)

This does not remove the mass from the virial identity. It shows exactly why that mass remains. In particular, even a nonnegative trace in the nested case is consistent with the nonzero pressure source in (1.3).

## 3. What nesting actually implies

Assume, only in this section, D_1 is a proper subset of D_2. Closure inclusion follows. Then G_2 is contained in G_1 and is connected. Rellich and unique continuation imply U_1=U_2 throughout G_2. Almost everywhere, the compact H^1 function Z=W_1-W_2 is U_1 on

    Omega=D_2\closure(D_1)

and zero elsewhere. No smoothness of the boundary of this possibly complicated difference region is asserted or required. Directly from these almost-everywhere identities,

    M=integral |Z|^2>0,
    K_ab=integral Re(partial_a Z partial_b bar Z).          (3.1)

To justify strict positivity of M, Omega is nonempty. Otherwise the open set D_2 would be contained in interior(closure(D_1))=D_1, since a smooth one-sided obstacle is regular open. This contradicts proper inclusion. On the nonempty open Omega, U_1 cannot vanish identically, by unique continuation on connected G_1 and the nonzero incident asymptotic. Thus Z is nonzero.

The real symmetric matrix K is positive definite, not merely semidefinite. If e is a nonzero real vector and e^T K e=0, then e·grad Z=0 in distributions. The H^1 slicing theorem, obtainable by smooth approximation and Fubini, makes Z constant along almost every line parallel to e. Compact support forces each such constant to be zero. Equivalently one may Fourier transform the compact L^2 function: (e·xi)hat Z=0 implies hat Z=0 almost everywhere because the hyperplane e·xi=0 has three-dimensional measure zero. Both arguments give Z=0, a contradiction.

Consequently every hypothetical nested original pair must satisfy

    B_2(c)-B_1(c)=K positive definite,
    tr(B_2(c)-B_1(c))=k^2 integral |Z|^2>0.                (3.2)

For a strictly separated smooth annulus, its outward normal equals nu_2 on the outer boundary and -nu_1 on the inner boundary. Equation (3.2), after removing the factor 1/2 in P, is precisely

    integral_boundaryOmega |partial_nuOmega U_1|^2
                    (x-c)·nu_Omega
       =2k^2 integral_Omega |U_1|^2.                       (3.3)

This is the positive, compatible Dirichlet Pohozaev identity. Reversing the inner normal or replacing the left side by zero would manufacture a contradiction not present in the equations. No star-shapedness was assumed, and neither (3.2) nor (3.3) asserts that a nested original pair exists.

## 4. Exact physical force in terms of the common far field

This section keeps the original coefficient-one plane and derives the force convention directly. It also shows exactly what the extra incident momentum information provides.

Write U=p+s for one obstacle and let F be its outgoing far field. On any containing sphere, with nu pointing outward from its ball, exterior Green representation gives

    J:=integral [s partial_nu bar(p)-bar(p) partial_nu s]
        =4pi F(d).                                        (4.1)

Indeed the exterior representation is

    s(x)=integral_S [s(y) partial_nu_y Phi_k(x,y)
                      -Phi_k(x,y) partial_nu_y s(y)] dS_y,

for exterior x, with Phi_k=exp(ik|x-y|)/(4pi|x-y|). Its far-field expansion is uniform in y on the fixed sphere and gives (4.1). The representation follows by Green's identity between that sphere and a distant sphere, with a small ball around x removed; the outgoing far-boundary term tends to zero. The small-ball fundamental-solution sign is fixed by (Delta+k^2)Phi_k=-delta. Thus no forward/backward stationary-phase remainder is being dropped.

Let T_cross=T(p+s)-T(p)-T(s). A closed-surface integration by parts gives the exact equality

    integral_S (T_cross nu)_a
       =Re integral_S [partial_a p partial_nu bar(s)
                       -bar(s) partial_nu partial_a p].    (4.2)

Here is a full verification. For a vector field A smooth near the sphere, extend it smoothly into the ball. The divergence theorem and commuting mixed derivatives imply

    integral_S [nu_b partial_a A_b-nu_a partial_b A_b]=0.

Apply this to A_b=bar(s) partial_b p, using Delta p=-k^2 p on the sphere. The resulting equality is

    integral [partial_a bar(s) partial_nu p
               +bar(s) partial_nu partial_a p]
       =integral nu_a[grad bar(s)·grad p-k^2 bar(s)p].

Substitution into the definition of the cross stress gives (4.2). Its right-hand side is Re(ik d_a (-bar J)), so

    integral_S T_cross nu=-4pi k Im F(d) d.                 (4.3)

The incident self-stress is the constant matrix k^2 d tensor d and has zero net flux. The outgoing self-stress satisfies

    T(s)(r theta)nu=k^2|F(theta)|^2 theta/r^2+O(r^-3)

uniformly. Combining (1.2), the divergence theorem in the exterior, and (4.3) gives

    integral_boundaryD P nu
       =k^2 integral_S2 theta |F(theta)|^2 dS
          -4pi k Im F(d)d.                                 (4.4)

Whole Dirichlet data also give the exact optical identity in this convention. The outward imaginary Green flux of U is zero. The incident flux is zero; the outgoing self-flux is k integral |F|^2; and the cross flux is

    Im integral [bar(p) partial_nu s+bar(s) partial_nu p]
       =-Im J=-4pi Im F(d).

Hence

    4pi Im F(d)=k integral |F|^2.                           (4.5)

Substituting into (4.4), the full force is

    integral_boundaryD P nu
       =k^2 integral_S2 (theta-d)|F(theta)|^2 dS.           (4.6)

For every nonempty physical obstacle its d-component is strictly negative. If F were identically zero, Rellich and unique continuation would give U=p throughout the exterior, contradicting |p|=1 on its nonempty boundary. A nonzero continuous F is nonzero on an open angular set, so

    d·integral P nu=-k^2 integral (1-theta·d)|F|^2<0.       (4.7)

The sign is for the stress/normal convention (1.1)--(1.3); no claim about the opposite mechanical reaction convention is needed. Equal full far fields give identical values of this already equal force. They do not change (2.3) into a zero first moment, or contradict the positive-definite nested increment (3.2).

## 5. A universal physical countertest to constant positive-matrix stress positivity

**Proposition.** Let D be any nonempty admissible physical obstacle with the same fixed p,k,d. Let A be any nonzero real symmetric positive semidefinite matrix. There is a nonempty open exterior set where T:A<0. If d^T A d>0, there is also a nonempty exterior set where T:A>0. In particular T_dd=d^T T d changes sign for every such obstacle.

**Proof.** Choose a unit eigenvector e for lambda_min(A). Since A is nonzero and positive semidefinite,

    lambda_min(A)<=tr(A)/3<tr(A)/2.

Maximize x·e on the compact closure of D. A maximizer lies on its smooth boundary and has outward normal e: its tangential derivatives vanish, and the one-sided material cannot lie on the side of increasing x·e. By continuity there is an open boundary patch on which

    nu^T A nu-tr(A)/2<0.

The normal derivative q cannot vanish identically on this whole patch. If it did, U and its normal derivative would both vanish. Its zero extension across that local boundary patch would solve Helmholtz distributionally, by integration by parts with both Cauchy traces zero. Interior elliptic regularity and unique continuation would make it zero on a full local ball and then throughout connected G. This contradicts U=p+O(r^-1). Therefore q is nonzero at some point of the patch. Equation (1.2) gives

    T:A=|q|^2(nu^T A nu-tr(A)/2)<0

at that point, and smoothness up to the boundary supplies a nonempty adjacent exterior open set with strict negativity.

At infinity, T=k^2 d tensor d+O(r^-1), uniformly. If d^T A d>0, T:A is strictly positive for all sufficiently large r. Taking A=d tensor d proves the stated sign change. This proof uses the actual fixed-plane field and the complete smooth boundary, not a changed illumination or an approximate example.

Thus the proposed pointwise premise “a constant positive-semidefinite multiplier sees a nonnegative physical stress” fails even for individual convex or spherical obstacles. This is a stress assertion; it does not assert a sign change of the conserved current Im(bar U grad U), which is a different field.

## 6. An exact nested Dirichlet model with nonzero common pressure force

The next example isolates the limits of a contradiction based on pressure, compact tensor differences, energy, first moments, and nesting. Its illumination is explicitly not p. Unlike a purely radial standing-wave example, its total field has nonconstant complex phase, its scattered far field is nonzero, and its two full boundary pressure forces are nonzero and equal.

Choose an orthonormal frame with e_3=d if desired, and write z=x·e_3, r=|x|, t=z/r,

    Psi(theta)=theta_1+i theta_2.

For x>0 define the elementary spherical functions

    j_0(x)=sin x/x,
    j_1(x)=sin x/x^2-cos x/x,
    j_2(x)=(3/x^3-1/x)sin x-3 cos x/x^2,
    y_0(x)=-cos x/x,
    y_1(x)=-cos x/x^2-sin x/x,
    y_2(x)=3y_1(x)/x-y_0(x),
    h_1=j_1+i y_1.

Let alpha be the root of cos x+x sin x=0 in (pi/2,pi), and beta the root in (3pi/2,2pi). These are the first two positive roots of y_1. There are no earlier intervening roots: cos x+x sin x is positive on (0,pi/2), negative on (pi,3pi/2); on the two asserted root intervals its derivative x cos x has a fixed nonzero sign and its endpoint signs are opposite. At each root

    y_1'(x)=y_0(x)=sin x !=0.                              (6.1)

Put a=alpha/k and b=beta/k. Define, for real epsilon,

    U_epsilon(x)=y_1(kr)Psi(theta)
                   +epsilon j_2(kr)t Psi(theta),  r>0.    (6.2)

The angular functions Psi and t Psi are restrictions of homogeneous harmonic polynomials of degrees 1 and 2. Direct substitution of the elementary functions into the radial equation, or direct differentiation, gives (Delta+k^2)U_epsilon=0 for r>0.

### 6.1 Two complete analytic zero boundaries, including the poles

For R near a or b, solve the one-real-parameter analytic equation

    y_1(kR)+s j_2(kR)=0.                                   (6.3)

At s=0 its R derivative is nonzero by (6.1). The real analytic implicit-function theorem gives analytic functions r_a(s),r_b(s) for |s|<s_0, with the two values staying in disjoint positive neighborhoods of a,b. Choose epsilon_0>0 small enough that |epsilon t|<s_0 for |epsilon|<epsilon_0 and all t in a neighborhood of [-1,1]. Set

    R_a,epsilon(theta)=r_a(epsilon t),
    R_b,epsilon(theta)=r_b(epsilon t).

These are positive real analytic functions on the entire sphere, and R_a,epsilon<R_b,epsilon uniformly. Their radial graphs bound strictly nested bounded star-shaped open sets D_a,epsilon and D_b,epsilon. Each has a smooth one-sided boundary diffeomorphic to a sphere, and a connected exterior: every exterior point connects radially to infinity.

There is no division by Psi at the poles in this construction. The exact field is

    U_epsilon=(x_1+i x_2)
       [y_1(kr)/r+epsilon z j_2(kr)/r^2].                  (6.4)

The bracket is real analytic for r>0. On the prescribed graph it vanishes by (6.3), including at t=±1. Hence the entire boundary, not just its part away from the axis, is a zero surface. The singular point r=0 is strictly inside both obstacles.

The complex phase is not constant on any nonempty open set where U_epsilon is nonzero: rotation about e_3 multiplies the field by the rotation phase, or explicitly partial_phi U_epsilon=i U_epsilon. The real scalar bracket does not turn it into a globally constant-phase field.

### 6.2 Exact entire incident and outgoing decomposition

The same field on either exterior is

    U_epsilon=I_epsilon+s,
    I_epsilon=i j_1(kr)Psi+epsilon j_2(kr)t Psi,
    s=-i h_1(kr)Psi.                                      (6.5)

This follows immediately from -i h_1=y_1-i j_1. The incident is a genuinely entire Helmholtz field and is, more precisely, a smooth real-direction Herglotz wave with density

    g_epsilon(omega)=(omega_1+i omega_2)(1-epsilon omega_3)/(4pi),
    I_epsilon(x)=integral_S2 g_epsilon(omega) exp(ik x·omega) dS_omega.          (6.6)

To verify every normalization, integrate exp(ikx·omega) over the sphere to obtain 4pi j_0(kr). One spatial derivative gives

    integral omega_j exp(ikx·omega)=4pi i j_1(kr)theta_j.

For distinct indices j,l, two derivatives give

    integral omega_j omega_l exp(ikx·omega)
       =-4pi j_2(kr)theta_j theta_l.

The latter uses j_0''(x)-j_0'(x)/x=j_2(x), which follows from the displayed elementary definitions. Substitution of the polynomial density yields (6.6), including its signs. Thus no generalized or merely formal incident is being used.

The outgoing identity

    h_1(x)=-exp(ix)(1+i/x)/x

gives the uniform far field

    s(r theta)=exp(ikr)/r [i Psi(theta)/k]+O(r^-2),
    (partial_r-ik)s=O(r^-2).                               (6.7)

It is nonzero and identical for the two exteriors. The complete boundary zeros in Section 6.1 and exterior uniqueness show that these are the actual sound-soft fields for the common incident I_epsilon.

This incident is not the original plane: I_epsilon(0)=0, whereas p(0)=1. Relative to p, U_epsilon-p is not outgoing. Indeed U_epsilon and its radial derivative are O(r^-1) on real rays by (6.2); on the ray x=-rd the Sommerfeld expression for U_epsilon-p has the nondecaying term 2ik exp(-ikr)+O(r^-1). Multiplication by r cannot tend to zero. This explicitly identifies the missing original condition, rather than renaming the incident.

### 6.3 Complete pressure force, computed exactly

For any radius r>0 put f(r)=y_1(kr), g(r)=j_2(kr). On its sphere,

    U_epsilon=e^(i phi) sqrt(1-t^2)[f+epsilon t g].

The net stress flux is parallel to e_3 by rotational covariance. Its e_3 component, using grad U·e_3=t partial_r U+(1-t^2)partial_t U/r, is

    (T nu)·e_3
      =(t/2)[|partial_r U|^2-|grad_S U|^2/r^2+k^2|U|^2]
         +(1-t^2)Re(partial_t U partial_r bar U)/r.         (6.8)

The pure f term and the epsilon^2 term integrate to zero by parity. The mixed terms are, respectively,

    |partial_r U|^2_cross=2epsilon f'g' t(1-t^2),
    |U|^2_cross=2epsilon fg t(1-t^2),
    |grad_S U|^2_cross=4epsilon fg t^3,
    Re(partial_t U partial_r bar U)_cross
       =epsilon[-fg't^2+gf'(1-2t^2)].

They follow by differentiating sqrt(1-t^2) and t sqrt(1-t^2); the apparent pole factors cancel as displayed. The needed angular integrals are

    integral_-1^1 t^2(1-t^2)dt=4/15,
    integral_-1^1 t^4 dt=2/5,
    integral_-1^1 (1-t^2)(1-2t^2)dt=4/5.

Multiplying (6.8) by 2pi r^2 and integrating therefore gives

    integral_Sr T nu=(8pi epsilon/15)
       [r^2(f'g'+k^2fg)-3fg-rfg'+3rgf'] e_3.              (6.9)

With x=kr, the bracket in (6.9) equals

    x^2(y_1' j_2'+y_1j_2)-3y_1j_2-x y_1j_2'+3x j_2y_1'
       =x^2(y_1j_2-y_2j_1)=1.                             (6.10)

For the first equality use y_1'=y_1/x-y_2 and j_2'=j_1-3j_2/x. For the second use the recurrences defining j_2,y_2, which give

    y_1j_2-y_2j_1=y_0j_1-y_1j_0=1/x^2;

the last equality follows at once from the elementary sine and cosine formulas. No asymptotic or numerical Wronskian check is needed.

Apply div T=0 between a small sphere around the origin and either complete zero graph. Both surfaces enclose the origin and avoid it; the zero graph has T nu=P nu. Equations (6.9)--(6.10) yield the exact forces

    integral_boundaryDa,epsilon P_a nu_a
       =integral_boundaryDb,epsilon P_b nu_b
       =(8pi epsilon/15)e_3.                              (6.11)

They are nonzero for epsilon nonzero. If e_3=d and epsilon<0, they even have the same strictly negative directional sign as (4.7). This sign comparison does not claim the plane-specific far-field formula (4.6) for a different incident; that formula must not be transferred to (6.5).

### 6.4 Complete first moments and positive mass

The common U_epsilon agrees identically on both exteriors' overlap. Its two zero extensions differ by the compact H^1 extension Z_epsilon of U_epsilon between the two zero graphs. The proofs of (2.3), (2.6), and (3.1) need only this equality and the whole Dirichlet traces, so they apply directly, with no use of plane-specific scattering identities. The function Z_epsilon is nonzero: on t=0 the two graph radii remain exactly a,b, and U_epsilon=y_1(kr)Psi, which is not zero throughout that interval. Consequently

    B_b(c)-B_a(c)=integral Re(grad Z_epsilon tensor grad bar Z_epsilon)>0,
    tr(B_b(c)-B_a(c))=k^2 integral |Z_epsilon|^2>0.          (6.12)

The strict matrix inequality is the complete positive-definiteness proof from Section 3, applied to this explicit nonzero compact function. Forces are equal and nonzero by (6.11), torques are equal by symmetry of the matrix difference, and every first-moment identity is satisfied. Thus there is no contradiction between positive boundary pressure, a nonzero common resultant, positive annular mass, and a strictly positive pressure-moment increment.

## 7. A closed-form spherical normalization check

For an additional exact check of the virial sign, take alpha_1,beta_1 to be the first two positive zeros of j_1, set a_1=alpha_1/k, b_1=beta_1/k, and use the common entire field V=j_1(kr)Psi on the two concentric sphere exteriors. This has zero scattered field for that changed entire incident. It is included only as a normalization check, not as a new inverse-scattering construction.

At either sphere R, q_R=kappa_R Psi, where kappa_R=k cos(kR), since j_1'=j_0 at a zero of j_1 and tan(kR)=kR. The pressure moment is exactly

    B_R=(4pi/15)R^3 kappa_R^2 diag(2,2,1).                 (7.1)

Indeed integral (1-t^2)theta_i theta_j is diagonal with entries 16pi/15,16pi/15,8pi/15, and the factor P supplies one half. Force vanishes by parity and torque vanishes pointwise because x and nu are parallel. Moreover

    R^3 kappa_R^2=k^2 R^3/(1+k^2R^2)

is strictly increasing with R. To compute the mass independently, let f(r)=j_1(kr). Its radial equation gives the exact differential identity

    d/dr [r^3 f'^2+r^2ff'+(k^2r^3-2r)f^2]
       =2k^2 r^2 f^2.                                    (7.2)

Evaluation at the two zeros and integration, followed by integral |Psi|^2=8pi/3, yields

    integral_annulus |V|^2
       =(4pi/(3k^2))[b_1^3 kappa_b1^2-a_1^3 kappa_a1^2].  (7.3)

The trace of (7.1)'s difference is exactly k^2 times (7.3). This verifies the sign and factor 1/2 independently of an informal pressure convention.

## 8. The first unsupported signs and the exact remaining scope

The original momentum/virial proposal has the following complete outcome.

* The distribution formula for the stress is correct with the positive boundary source in (1.3).
* Equal data imply equality of complete forces and torques. The complete first-moment difference is -K in the order inner-minus-outer, not zero.
* In a nested pair, positive mass gives precisely the compatible positive-definite outer-minus-inner moment (3.2), not a contradiction. The inner normal of the annular region is -nu_1.
* A pointwise nonnegative-stress premise cannot repair this inference: Section 5 disproves it within the exact original physical class, for every nonzero constant positive-semidefinite multiplier.
* The fixed-plane far field does supply the exact additional force formula (4.6) and strict directional sign (4.7). Equal far fields already make those forces equal. No estimate comparing that common force to the positive-definite difference of first moments has been proved here which would exclude nesting, much less arbitrary crossing pairs.
* Section 6 shows exact compatibility of all the local stress, energy, force-equality and matrix-moment equations with a nonzero common pressure force and whole smooth nested zero boundaries. It deliberately does not test the original plane-specific identity with a substituted incident. The incidence gap cannot be erased by combining hypotheses from different examples.

Nothing in this result proves gluing on hidden common-exterior components, classifies all original pairs, or constructs an original fixed-plane equal-data pair. The general nonnested quantities M and K have no asserted sign. A genuine original-pair advance from this route would need a new inequality or identity retaining the exact plane illumination and imposing a contradiction on these compatible pressure moments; none is claimed here.

## 9. Source comparison and reproducibility boundary

The following narrow retained sources were inspected to avoid conflating this stress calculation with prior mechanisms:

1. The complete `continuation_002/verification/M6_optical_green_v1/proof.md` supplies an auxiliary same-plane outgoing Green model satisfying one scalar optical identity but violating a full boundary component. The present proof derives the optical and vector-force formulas directly for an actual whole Dirichlet field; the earlier auxiliary model is not a premise.
2. The complete `continuation_002/verification/M7_green_realization_v1/proof.md` excludes a specified hemisphere-source family using axis-line zero tests. It does not supply the stress first-moment equations here and is not used in their proof.
3. The complete physical-cup theorem block, lines 213--345 of `continuation_006/verification/N_bridge_tests_v2/proof.md`, was read. It proves current backflow for an explicit cup using a zero aperture current flux. Section 5 here concerns the stress tensor and arbitrary nonempty smooth obstacles. The phase-trial and small-frequency parts of that larger packet are not dependencies and were not reread in this bounded comparison.

These are limited comparisons, not a full-repository novelty audit. Exact standing-wave equal-boundary examples and local annular deformations already occur in retained work. The role of Section 6 is its explicit nonzero full pressure force and compatibility with the matrix-moment proposal, not a claim of the first non-plane two-boundary example.

A primary Martin 2017 PDF link found in M6 was attempted through the browser but timed out. No Martin formula is imported or reported as newly read; (4.1)--(4.7) were instead fully derived above in the present conventions. There are no numerical certificates or floating computations in this packet. All Bessel and angular identities are proved by the displayed elementary formulas. No native verifier, Git, B, publication, installation or fee action was performed.
