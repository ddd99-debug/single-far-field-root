# C137 proof: a complete source budget and an actual resonant nonconfocal calibration

REPAIRED AUTHOR CANDIDATE, packet002, pending a second actual independent return. Packet001 received the bound verdict wrong for an omitted special-reference parameter normalization; REPAIR_002.md records the countercheck and repair. No subtheorem acceptance is inherited from that return. The original task is preserved without alteration in ORIGINAL_TASK.md. STATEMENT.md gives the complete mathematical claim and its constants; the proof below supplies their dependencies. C136 packet001's reference algebra is reused and reconstructed here. Its later sections 8A–8D and both coordinator notes are research inputs, not accepted premises.

All spaces and forms are complex. Norms, material normals and all fixed constants are exactly those specified in STATEMENT.md. In particular H2 uses the full Frobenius Hessian norm. A surface anti-dual pairing is linear in the first argument and conjugate-linear in the second. No fields or eigenfunctions are divided by their possibly vanishing values.

# Lemma 1. Bounded-domain foundations with fixed constants

## statement

On a bounded C-infinity domain O with finitely many compact smooth boundary components, weak zero-Dirichlet solutions of -Delta u=f with f in L2 belong to H2. Smooth homogeneous Helmholtz solutions with zero whole-boundary trace are smooth up to the entire boundary. The Dirichlet Laplacian has a complete L2-orthonormal eigenbasis with positive eigenvalues of finite multiplicity tending to infinity. On Omega_0 the constants C_ell,C_tr,C_R in STATEMENT.md have their asserted meanings. None of these statements excludes resonance.

## proof

Here are the analytic ingredients in the exact scopes used. A smooth boundary admits finitely many graph charts with smooth flattening maps of bounded derivatives on smaller compact charts. Reflection in the flattened coordinate and a partition of unity give a bounded H1 extension to a containing cube. Zero extension suffices for H1_0. On a half-space, Fourier transform in the tangential variables and

    (1+|xi|^2)^(1/2)|v(xi,0)|^2
      <= integral_0^infty [|partial_n v|^2+(1+|xi|^2)|v|^2] dx_n

for compactly supported v prove the H1 to H1/2 trace estimate; the displayed inequality follows by integrating the derivative of |v|^2 and applying 2ab<=a^2+b^2. Charts give the whole-boundary trace. Applying the same argument to first derivatives gives H2 to H1/2 normal trace. Smooth functions with zero boundary trace are dense in H2 intersect H1_0: in flattened charts the odd extension of a zero-trace H2 function is H2, because its tangential first traces are zero and its normal first trace matches; symmetric smoothing preserves zero trace. Patch with boundary-adapted cutoffs and interior smoothing.

For completeness, the weak Dirichlet H2 upgrade is not assumed as a consequence of a spectral inverse. In an interior chart test the weak divergence equation with -D_-h(chi^2 D_h u). In a flattened boundary chart use the same test only in tangential directions, which preserves zero trace. The transformed symmetric matrix a is uniformly positive and Lipschitz on the chart. Discrete integration by parts and

    D_h(a grad u)=a(.+h) grad D_hu+(D_h a)grad u

bound the principal term below by alpha||chi grad D_hu||2^2. Derivatives of chi, the bounded D_h a, and the L2 forcing contribute at most

    C(||f||2+||u||H1)(||chi grad D_hu||2+||u||H1).

For the forcing term use ||D_-h v||2<=||partial_tangent v||2; thus it requires no derivative of f. Young's inequality gives a bound independent of h. The elementary difference-quotient criterion follows by weak compactness and testing D_hu against smooth functions: a uniform L2 bound for D_h g yields the corresponding distributional derivative in L2. Hence all tangential second derivatives and all mixed tangential/normal derivatives are L2. In the flattened strong equation the coefficient of partial_nn u is bounded below by alpha>0; solving for that derivative gives the last second derivative in L2. Interior charts use all directions directly. A finite cover proves the claimed H2 upgrade. Repeating tangential differences on differentiated equations and recovering higher normal derivatives from the equation proves the higher-order upgrades. Iteration for -Delta u=k^2u, with smooth coefficients and boundary, gives C-infinity regularity by Sobolev embedding. This is a local regularity argument, not inversion at k^2.

The compact inclusion H1(O)->L2(O) follows from the bounded extension to a cube: the squared Fourier L2 mass above frequency N is bounded by N^-2 times the H1 norm squared, and every fixed set of Fourier coefficients has a convergent subsequence. A diagonal subsequence proves compactness. Poincare on H1_0 follows from zero extension into a cube and its one-dimensional Dirichlet inequality. The positive coercive form integral(grad u grad conjugate(v)+u conjugate(v)) on H1_0 therefore gives a unique solution for each L2 forcing by the Hilbert-space coercive-form theorem. Its L2 inverse T=(-Delta+1)^-1 is compact, positive, self-adjoint and injective, and has dense range. The compact self-adjoint spectral theorem applies: maximizing the Rayleigh quotient on successive orthogonal complements produces orthogonal eigenvectors; compactness makes every nonzero spectral value an eigenvalue of finite multiplicity, forces these values to tend to zero, and shows that the remaining orthogonal complement is the kernel. Since the kernel here is zero, these vectors form a complete basis. Thus A_0 has the asserted discrete positive spectrum. The local H2 upgrade identifies its domain with H2 intersect H1_0.

The coercive-form fact used here has a short Hilbert-space proof. Use the Riesz representation to write the bounded form as (Au,v). If Re(Au,u)>=alpha||u||^2, then ||Au||>=alpha||u||, so A is one-to-one with closed range. Its adjoint obeys the same real coercivity inequality; thus ker A*=0 and range A is dense, hence the whole space. The inverse norm is at most alpha^-1. This also applies to the complex exterior forms below.

We now pay the H2 and L2 normal-trace constants explicitly on the FIXED reference shell. Choose N as in STATEMENT.md. For smooth zero-trace u, integration by parts in the vector field

    (Delta u)grad conjugate(u)-(D2u)grad conjugate(u)

and taking real parts gives

    ||Delta u||2^2-||D2u||2^2
       =integral_boundaryOmega0 H |partial_n u|^2.       (1.1)

Indeed grad u=n partial_n u on the boundary and Delta u-partial_nn u=H partial_n u there. This formula uses the shell outward normal, including its sign on the inner wall. The divergence theorem applied to N|grad u|^2 gives

    ||grad u||L2(boundary)^2
       <=d_N||grad u||2^2+2n||grad u||2||D2u||2.         (1.2)

Combining (1.1)–(1.2), using |H|<=h and absorbing half the Hessian term, gives

    ||D2u||2^2<=2||Delta u||2^2+Cg||grad u||2^2,
    Cg=2h d_N+4h^2n^2.

Also ||grad u||2^2=Re integral(-Delta u)conjugate(u)<= (||Delta u||2^2+||u||2^2)/2. Consequently

    ||u||H2^2 <=[(5+Cg)/2]||Delta u||2^2
                              +[(3+Cg)/2]||u||2^2,
    ||u||H2<=C_ell(||A_0u||2+||u||2),
    ||partial_n u||L2(boundary)<=C_tr||u||H2.            (1.3)

The last line follows from (1.2) and 2ab<=a^2+b^2; the stated C_tr=sqrt(d_N+2n) is a safe upper bound. Density extends these inequalities to H2 intersect H1_0.

Discreteness and divergence of the eigenvalues imply g0=dist(k^2,spec(A_0) minus {k^2})>0. Define R_0 spectrally by dividing every coefficient outside the whole E_0 by lambda_j-k^2 and setting every coefficient in E_0 to zero. Then

    ||R_0 f||2<=g0^-1||f||2,
    ||A_0R_0 f||2<=[1+k^2/g0]||f||2.

Equation (1.3) proves ||R_0 f||H2<=C_R||f||2 with the constant in the statement. This proves all assertions and retains every reference multiplicity. Only the fixed reference gap occurs. The same compactness argument restricted to a closed, symmetry-invariant Dirichlet subspace will be used later; no differentiable spectral branch is required. QED.

# Lemma 2. The complete outgoing sphere operator and the fixed exterior inverse

## statement

The full Lambda_out in STATEMENT.md is bounded H1/2(S_R)->H-1/2(S_R), with norm at most 1+1/R+k. Its real quadratic form is nonpositive and its imaginary quadratic form is positive on every nonzero trace. The reference exterior operator mathcal B_0 is invertible, with finite M_ext, for every k>0. The exterior scattering solution and the usual outgoing uniqueness/Rellich statements in this proof use all angular modes.

## proof

We supply the spherical identities rather than importing a Fredholm assertion from an abstract. For integer l>=0 the outgoing radial solution is

    h_l(z)=(-i)^(l+1)e^(iz)/z sum_(j=0)^l
                  [(l+j)!/(j!(l-j)!)](i/(2z))^j.        (2.1)

Direct substitution checks h''+2h'/z+[1-l(l+1)/z^2]h=0 and its outgoing leading coefficient. For real z>0 set w=z h_l(z) and S=|w|^2. The finite formula makes S a polynomial in z^-1 of degree at most 2l, constant coefficient one, with odd powers absent: its two conjugate factors are A(i/z) and A(-i/z) for a real polynomial A. The equation w''+[1-l(l+1)/z^2]w=0 gives

    S'''+4[1-l(l+1)/z^2]S'+4l(l+1)S/z^3=0.

Comparing coefficients in S=sum_(j=0)^l c_lj z^-2j yields

    c_l,0=1,
    c_l,j+1=(2j+1)(l-j)(l+j+1)c_lj/[2(j+1)],
    c_lj=(2j)!(l+j)!/[2^(2j)(j!)^2(l-j)!]>0.            (2.2)

Thus |h_l(z)|^2=z^-2 sum c_lj z^-2j, with no positive real zero. The same radial ODE gives (z^2 Im(conjugate(h_l)h_l'))'=0; (2.1) at infinity sets its constant to one. Logarithmically differentiating the positive sum in (2.2) gives

    Re[h_l'(z)/h_l(z)]
      =-1/z-(1/z)(sum j c_lj z^-2j)/(sum c_lj z^-2j).

Therefore the full outgoing eigenvalues mu_l satisfy

    -(l+1)/R<=Re mu_l<=-1/R,
    0<Im mu_l=k/[(kR)^2|h_l(kR)|^2]<=k,
    |mu_l|<=(l+1)/R+k.                                (2.3)

These independently derived identities agree with the precise primary formulas NIST DLMF §10.49, equations 10.49.6 and 10.49.17–18, and §10.50.1. Their scope here is integer l>=0 and real positive argument. They are standard identities, not a new theorem of this work. Source identifiers: paper_id=NIST-DLMF-Ch10; theorem_id=10.49.6,10.49.17,10.49.18,10.50.1; arXiv id=not applicable. The equations actually needed, their hypotheses and their derivation are (2.1)–(2.3), so no unexamined source proof is a premise.

The harmonics form a complete orthonormal basis: restrictions of homogeneous harmonic polynomials give the eigenvalue l(l+1) of -Delta_S2; successive subtraction of |x|^2 times lower-degree polynomials decomposes every polynomial into such pieces. Polynomials restricted to the compact sphere are dense in continuous functions and hence L2, giving completeness. Orthogonal normalization on S_R yields exactly the spectral Sobolev norms in STATEMENT.md. Since

    ((l+1)/R+k)/sqrt(1+l(l+1)/R^2)<=1+1/R+k,

(2.3) proves the asserted boundedness. The corresponding forms converge by the H1/2/H-1/2 pairing. Every term of the imaginary form is nonnegative and its coefficient is strictly positive, so a zero imaginary form forces every trace coefficient to be zero; no uniform lower bound in l is asserted or needed.

The operator is genuinely the full outgoing DtN. For a trace g on S_R its radial extension is

    sum_(l,m) g_lm h_l(kr)/h_l(kR) Y_lm(R omega), r>=R. (2.4)

This is a full series, not a finite harmonic ansatz. To check convergence and its trace class, the recurrence in (2.2) gives, for l>=1,

    c_l,j-1/c_lj=2j/[(2j-1)(l+j)(l-j+1)]
                           <=2/[l(l-j+1)].

Consequently the positive sum in (2.2) lies between c_ll z^-2l and c_ll z^-2l exp(2z^2/l). For r in any fixed [R,R1],

    |h_l(kr)/h_l(kR)| <= (R/r)^(l+1) exp((kR1)^2/l),
    |partial_r h_l(kr)| <=[(l+1)/r+k]|h_l(kr)|.        (2.5)

Integrating these bounds in r shows that the H1 norm of the l-th extension on [R,R1] is bounded by a fixed multiple of (1+l) times |g_lm|^2 in squared norm. This follows explicitly from integral_R^R1 (R/r)^(2l+2)dr<=R/(2l+1); angular and radial derivatives contribute at most a constant times (l+1)^2. Thus (2.4) converges in H1 on a finite annulus for g in H1/2, and smoothly away from S_R by the geometric factor. Its conormal is Lambda_out g in H-1/2, by the same bounds and (2.3).

For clarity, outgoingness is not inferred from pointwise-in-l asymptotics alone. At any sphere r=R1>R the smoothly convergent series supplies smooth Cauchy data. The outgoing Green layer on that sphere with those data has, in each harmonic, the exterior radial coefficient in (2.4), by the radial Green identity and its nonzero Wronskian. Orthogonality and the convergence just proved identify it with (2.4) outside R1. The compact-sphere layer kernel has the differentiated Sommerfeld expansion obtained directly from exp(ik|x-y|)/(4pi|x-y|). It is outgoing with its complete far field. This also proves the familiar representation and radiation facts without deleting a tail.

Here is a concrete finiteness check for the exterior trace norm C_S. Let r_-max=max_(x in closure D_-^0)|x-c|<R and choose eta_R=(R-r_-max)/2. The collar R-eta_R<r<R lies in O_0. For each smooth radial harmonic coefficient v_lm(r), put w_l=sqrt(1+l(l+1)/R^2). The one-dimensional endpoint inequality and Young's inequality give

    w_l |v_lm(R)|^2
       <=(1+2/eta_R) integral_(R-eta_R)^R
                              (|v_lm'|^2+w_l^2|v_lm|^2)dr.

The volume factor r^2/R^2 in this collar is bounded below by ((R-eta_R)/R)^2, and the angular energy is l(l+1)/R^2 times the radial squared coefficient. Summing gives

    C_S <= [R/(R-eta_R)] sqrt(1+2/eta_R)<infinity.       (2.6)

Density extends the inequality to H1. Thus all trace and load constants have a specified fixed-geometric source.

On V the form a_0+(k^2+1)(.,.)L2 has real part at least ||w||H1^2 by (2.3), and is bounded by (2.6). The coercive-form argument in Lemma 1 gives its inverse. The mass form is compact V->V', because the H1-to-L2 inclusion proved in Lemma 1 is compact. Factor the resulting operator as B_coercive(I-K), with K compact on V. Here is the finite-dimensional Fredholm reduction in full. Compactness gives a finite-rank operator K_N with ||K-K_N||<1: project the image of the unit ball onto the span of a finite sufficiently fine net. Then

    I-K=[I-(K-K_N)] [I-(I-(K-K_N))^-1 K_N].

The first factor is invertible by its norm-convergent Neumann series. Write L=(I-(K-K_N))^-1 K_N, of finite rank, and W=range L. Relative to V=W direct-sum W-perp the second factor has block form

    [ I_W-L|W   -L|Wperp ; 0   I_Wperp ].

Its kernel and cokernel are those of the square finite-dimensional block I_W-L|W, so have equal finite dimension. It is onto if it is one-to-one, and in that case the block formula gives a bounded inverse. This proves precisely the Fredholm alternative needed here, without presuming a scattering inverse.

To prove injectivity, suppose a_0(w,v)=0 for every v. The imaginary part with v=w and (2.3) give Tr_R w=0 in its entirety. The weak equation in the collar, tested against arbitrary local traces, then gives partial_R w=Lambda_out Tr_Rw=0. Extend w by zero across S_R. Green's formula shows this is a weak homogeneous Helmholtz solution on an open neighborhood of S_R, with neither value nor derivative jump. Interior regularity makes it smooth. For a Helmholtz solution u, exp(ks)u(x) is harmonic in four variables; the mean-value derivative estimates give real analyticity. Hence a solution zero on a nonempty open set vanishes on each connected domain where it solves the equation. O_0 is connected, so w=0. The Fredholm alternative and the bounded inverse theorem yield the claimed finite M_ext.

The same imaginary-flux argument proves uniqueness of an outgoing zero-Dirichlet field in the connected exterior of any fixed smooth obstacle contained in a sphere: the inner whole-wall boundary contribution is zero and the outer form has (2.3). Entire outgoing homogeneous solutions are likewise zero by integration over the whole ball. Finally an outgoing field with zero complete far field has all its outgoing harmonic coefficients zero, since each h_l has the nonzero far-field leading coefficient (-i)^(l+1)/k. It is zero outside a sphere, then on the connected fluid region by analyticity. This is the Rellich implication used below. All coefficient and continuation assertions concern the actual domains of definition. QED.

# Lemma 3. The reference whole-kernel annihilator, reconstructed

## statement

For the complete reference eigenspace E_0 and operators K_0,P_0,Q_0, one has K_0E_0 subset E_0, K_0G_0z=G_0(K_0z) throughout D_+^0, Q_0G_0z=0 for every z in E_0, and Q_0p=gamma p. The inner and outer sources in this assertion belong to the same z. No simplicity, injectivity of a layer map, or nonradiating-mode exclusion is assumed.

## proof

This is precisely the needed C136 packet001 reference assertion, with its full confocal assumptions. We give the short reconstruction so that the new packet does not depend on an old verdict. Write C=|y|^2I-y tensor y+diag(alpha_i), so K_0=div(C grad) with first-order term -2y dot grad. Rotations and constant derivatives commute with Delta, hence [K_0,Delta+k^2]=0. For rho_s=sum y_i^2/(s+alpha_i)-1 put lambda_s=|y|^2-s and B_s=sI+diag(alpha_i)-y tensor y. Direct differentiation gives

    B_s grad rho_s=-2rho_s y,
    (K_0-lambda_s Delta)rho_s=-6rho_s,
    (K_0-lambda_s(Delta+k^2))(rho_s f)
       =rho_s[(K_0-lambda_s(Delta+k^2))f-4y dot grad f-6f]. (3.1)

The reference eigenfunctions are smooth by Lemma 1. A smooth zero-trace function is rho_s times a smooth function in a collar: integrate its normal-coordinate derivative to divide by a defining function with nonvanishing gradient. Apply (3.1) to z on each wall. Since (Delta+k^2)z=0, K_0z has zero traces on both walls and remains a Helmholtz solution. Thus K_0 preserves the entire E_0.

For any smooth shell HELMHOLTZ solution z with zero whole-boundary trace, its zero extension satisfies distributionally

    (Delta+k^2)z^0=q_z delta_Gamma-0-r_z delta_Gamma+0,
    z=S_+r_z-S_-q_z on Omega_0,
    0=S_+r_z-S_-q_z off closure Omega_0.                (3.2)

The first formula follows by integration by parts with shell outward normals -nu_- and nu_+. The hypothesis (Delta+k^2)z=0 is essential: for a general smooth zero-trace z, its right side also contains 1_Omega0(Delta+k^2)z. Every use of (3.2) in this proof is for z in E_0, K_0z in E_0, or an actual e in E_F, so that volume term is indeed zero. Since (Delta+k^2)Phi_k=-delta, the difference between z^0 and the displayed layer difference is globally homogeneous and outgoing, and hence zero by Lemma 2. Smooth whole-wall densities give continuous single layers: in local surface coordinates the 1/|x-y| singularity is integrable with uniformly vanishing integral over a shrinking patch; away from that patch the kernel is smooth. Thus all traces used here are genuine full traces. These are mathematical zero extensions and source potentials, not physical continuation through a material.

Let z in E_0. On D_+^0 the function K_0(S_+r_z)-S_+r_(K_0z) is a homogeneous Helmholtz solution. On the exterior of closure D_-^0 form K_0(S_-q_z)-S_-q_(K_0z). Equations (3.2) for z and K_0z show that these functions agree on the entire shell. Their domains cover R3, so they glue to an entire homogeneous solution. The exterior expression is outgoing. Indeed a layer outside a containing sphere has, with arbitrary fixed derivatives, an expansion e^(ikr)/r times a smooth angular expansion in inverse powers of r, obtained by Taylor expansion of its exact compact-source kernel. Rotations differentiate only angles; constant derivatives have form omega_i partial_r+r^-1(grad_S)_i and preserve the outgoing expansion. Every finite word in these operations does so, and therefore K_0 does. Entire outgoing uniqueness now proves

    K_0G_0z=G_0(K_0z) on all D_+^0.                   (3.3)

Both correlated sources in (3.2) were needed in this gluing argument. No free-density equivariance on an actual deformed wall is being asserted.

The whole E_0 is finite-dimensional by Lemma 1. Cayley–Hamilton for its actual full K_0 matrix yields P_0(K_0)z=0. Iterating (3.3) gives P_0(K_0)G_0z=0. To compute the action on the prescribed plane, for any polynomial R(y) direct differentiation yields

    p^-1 K_0(pR)=K_0R+2ik(Cd) dot grad R
                            +[-k^2 d dot Cd-2ik y dot d]R.

Only multiplication by -k^2[|y|^2-(d dot y)^2] raises polynomial degree by two. Hence p^-1K_0^j p has degree 2j and top homogeneous part (-k^2)^j[|y|^2-(d dot y)^2]^j. Monicity of P_0 implies the same top part with j=m for p^-1P_0(K_0)p. Since partial_v p=0, 2m transverse derivatives remove every lower-degree term and evaluate the top part on the unit v perpendicular to d. Thus

    Q_0p=(2m)!(-k^2)^m p=gamma p,
    Q_0G_0z=0.                                        (3.4)

The assertion includes m=0. Gamma is nonzero, and the actual complex phase p(x0) is retained in ell_0. Expanding Q_0 at x0 produces fixed coefficients c_beta, |beta|<=4m, so

    Psi(z)=sum_(|beta|<=4m) [c_beta/(gamma p(x0))]
                                     partial_x^beta Phi_k(x0-z). (3.5)

No coefficient or multiplicity is discarded. This completes the reference reconstruction. QED.

# Lemma 4. Actual pullback, fixed reduced inverse, and explicit coefficient bounds

## statement

For every actual e in E_F with u=e composed with F, the formulas for A_F,d_A(F) and the fixed decomposition in STATEMENT.md hold. If delta<=1/2 then d_A(F)<=128delta, ||T_F-I||infty,op<=26delta and ||J-1||infty<=5delta. If 128C_ell delta<=1/2, then ||u||H2<=C_reg||u||2. No assertion of self-adjointness for A_F in ordinary L2, or equality of actual and reference kernel dimensions, is made.

## proof

The actual walls are smooth because F is a smooth diffeomorphism. Lemma 1, applied at this fixed actual geometry for regularity only, makes e smooth up to both walls. Thus u belongs to H2 intersect H1_0 on Omega_0. Changing variables in the weak energy equation, or using the chain rule and Piola divergence identity, yields

    grad_x e(Fy)=DF(y)^-T grad_y u,
    A_Fu=-J^-1 div(J DF^-1DF^-T grad u)=k^2u.           (4.1)

The transformed self-adjoint measure would be Jdy; it is not the ordinary L2 measure used for Pi_0 and R_0. Only A_0 is used spectrally.

Let D=I+E with ||E||op<=delta<=1/2. Every singular value is in [1-delta,1+delta], ||D^-1||<=2, and J>0, so 1/8<=J<=27/8. The endpoint determinant bounds give

    |J-1|<=max((1+delta)^3-1,1-(1-delta)^3)
                         <=(19/4)delta<=5delta.

Also ||D^-1-I||<=2delta, and hence ||B_F-I||op<=6delta. Since the C4 norm bounds each derivative partial_i D by delta,

    partial_i D^-1=-D^-1(partial_i D)D^-1,
    ||partial_i B_F||op<=16delta,
    partial_i log J=tr(D^-1 partial_i D),
    |grad log J|<=6sqrt(3)delta.

The vector b in the statement is div B_F+B_F grad log J. Summing its three derivative-row vectors gives |div B_F|<=48delta; ||B_F||op<=4. Therefore

    ||B_F-I||F+|b| <=[48+30sqrt(3)]delta<128delta.       (4.2)

Expanding A_F shows

    (A_0-A_F)u=(B_F-I):D2u+b dot grad u.

Pointwise matrix Cauchy–Schwarz, followed by the H2 norm, proves the claimed operator bound d_A. Finally

    ||T_F-I||op<=J||B_F-I||op+|J-1|
                   <=[(27/8)6+5]delta<26delta.          (4.3)

Set f=(A_0-A_F)u=(A_0-k^2)u. For every z in the FULL E_0, ordinary self-adjointness of A_0 gives (f,z)=(u,(A_0-k^2)z)=0. The fixed spectral expansion from Lemma 1 therefore gives exactly

    u=Pi_0u+R_0(A_0-A_F)u.                            (4.4)

This is valid for each actual u regardless of how any eigenvalue or multiplicity moved. Apply (1.3) to A_0u=k^2u+(A_0-A_F)u. Absorbing C_ell d_A||u||H2 when C_ell d_A<=1/2 gives

    ||u||H2<=2C_ell(1+k^2)||u||2=C_reg||u||2.           (4.5)

Only coefficients through the second spatial derivative of F enter this estimate; the stipulated C4 bound is a sufficient common norm for this and the later construction. QED.

# Lemma 5. Both full source errors, including true normals, area and trace orders

## statement

For each same actual e and u as above, the complete source identity and (S) in STATEMENT.md hold. The displayed epsilon_src(F) is a direct kernel/coefficient bound and is at most C_src delta when delta<=delta_geom and the regularity absorption holds.

## proof

On either reference wall u has zero trace. Its tangential gradient trace vanishes, so grad u=nu_0 partial_nu0 u there, in H1/2 trace sense. The outward material unit normal and physical surface measure transform by

    nu_F(Fy)=D^-T nu_0/|D^-T nu_0|,
    dS_F=J|D^-T nu_0|dS_0,
    (partial_nuF e)(Fy)=|D^-T nu_0| partial_nu0 u.

Consequently, on BOTH walls of the SAME e,

    (partial_nuF e)(Fy)dS_F
       =J|D^-T nu_0|^2 partial_nu0 u dS_0.             (5.1)

It is essential that the unit-normal factor and the area factor both occur. At the outer wall the product is a_F=nu_+^0 dot T_F nu_+^0. Equations (4.3) and the preceding singular-value bounds give

    |a_F-1|<=26delta, |a_F|<=J||B_F||op<=27/2<14.      (5.2)

The formula in the statement for G_F follows by changing variables in the FULL outer single layer; for u=e composed with F it is exactly g_e^F on B. At the inner wall the same formula holds with the inner material normal and inner source q_e, not a separately prescribed density. The shell representation (3.2), now on the actual domain, continues to couple them with signs q_e delta_- -r_e delta_+.

The reference G_0 is a well-defined map on ALL H2 intersect H1_0, not merely E_0. Insert (4.4) into it, and use Lemma 3 on Pi_0u to obtain the exact identity

    ell_0(g_e^F)
      =ell_0((G_F-G_0)u)+ell_0(G_0R_0(A_0-A_F)u).      (5.3)

The two displayed terms are retained in full. The first is the entire kernel/normal/area change; the second is the entire residual of the reference equation. No claim K_0(E_F) subset E_F, no compression of an actual K, and no deletion of a double-layer defect is involved. The exact single-layer representation computes the whole new error by another route.

Let r_test=dist(x0,Gamma_+^0). On T_test one has |z-x0|>=r_test-delta_geom>=r_test/2>0. This compact tube is separated from the only singularity of every term in (3.5). Thus M0,M1 are finite maxima of fixed, explicitly differentiated kernels of orders at most 4m and 4m+1. Differentiation under the layer integral is justified by this separation and the L2 normal trace on the compact wall. In particular it does not require differentiating a normal density 4m times.

Cauchy–Schwarz on the full wall and the fixed trace estimate in (1.3) give

    |ell_0((G_F-G_0)u)|
       <=C_tr||Psi(F.)a_F-Psi||L2(Gamma+0)||u||H2,
    |ell_0(G_0R_0(A_0-A_F)u)|
       <=C_tr||Psi||L2(Gamma+0) C_R d_A(F)||u||H2.      (5.4)

The normal trace used in each line is H1/2, included continuously in L2; for the second line R_0 maps L2 into H2. These are precisely the trace orders being used. Equations (4.5) and (5.4) prove the formula for epsilon_src(F) and the first inequality (S).

For its fixed linear upper bound, each segment y+s(Fy-y), 0<=s<=1, lies in T_test whenever delta<=delta_geom. Hence

    |Psi(Fy)a_F(y)-Psi(y)|
      <=|a_F| |Psi(Fy)-Psi(y)|+|a_F-1||Psi(y)|
      <=[14M1+26M0]delta.

Also ||Psi||L2(Gamma+0)<=sqrt(S0)M0 and d_A<=128delta. Combining these inequalities with (5.4) proves exactly C_src in STATEMENT.md. All constants depend on the fixed complete reference data, the separated kernel and the chosen norm. The assertion applies to every actual eigenfunction, including a nonradiating one; it has not replaced its full shell norm by a far-field norm. QED.

# Lemma 6. Independent original-plane response and the strict paid certificate

## statement

The actual sound-soft field obeys (P) independently of a same-data assertion. For delta<=delta_*, equations (S) and (P) give epsilon_src(F)A_*(F)<=1/2. Under this strict inequality no full source g_e^F can equal the original p on D_+^F, and the two actual full complex far fields differ.

## proof

Because a global diffeomorphism F fixes S_R pointwise, it maps B_R(c) onto itself: the compact image of its closed ball is the bounded side of the same separating sphere. Thus it maps O_0 exactly to the actual truncated fluid O_F=B_R(c) minus closure D_-^F. It is identity on a whole sphere collar, so the outer measure, normal and full outgoing DtN do not change.

The actual TOTAL field satisfies partial_R U-Lambda_out U=(partial_R-Lambda_out)p on S_R. This follows from applying Lambda_out to its outgoing part U-p, not to its total field as though that were outgoing. Pulling the actual weak equation back to O_0 therefore gives

    a_F(w,v)=F_p(v),
    a_F(w,v)=integral_O0 [T_F grad w dot grad conjugate(v)-k^2 Jw conjugate(v)]
                                   -<Lambda_out Tr_Rw,Tr_Rv>,
    F_p(v)=<(partial_R-Lambda_out)p,Tr_Rv>.             (6.1)

We use mathcal B_F for this weak operator and T_F for the tensor. By (4.3) and |J-1|<=5delta,

    ||mathcal B_F-mathcal B_0||V->V'
                         <=(26+5k^2)delta=C_ext delta. (6.2)

The operator bound follows by applying Cauchy–Schwarz separately to the gradient and mass products and the full H1 norms; the stated sum is a safe upper bound.

The prescribed plane has |p|=1, |partial_Rp|<=k, and |grad_tangent p|<=k on S_R. The chosen surface spectral norms have H1 norm squared equal to integral(|p|^2+|grad_tangent p|^2), H1/2<=H1, and H-1/2<=L2. Lemma 2 and the trace bound give

    ||F_p||V'<=C_S[||partial_Rp||H-1/2+C_Lambda||p||H1/2]
               <=C_S sqrt(4pi R^2)[k+C_Lambda sqrt(1+k^2)]=L_p. (6.3)

This is the full original-plane load, not additional measured data. It keeps its actual phase, amplitude and every harmonic. No unknown actual response norm is present in L_p.

Let theta=M_ext C_ext delta<1. Factoring mathcal B_F through mathcal B_0 and summing the norm-convergent Neumann series gives

    ||mathcal B_F^-1||V'->V<=M_ext/(1-theta).

This proves (P) from (6.1)–(6.3). It also constructs the physical solution if existence was not presumed: push the weak solution to O_F and attach, outside S_R, p plus the outgoing extension (2.4) of its trace minus p. Equation (6.1) matches the conormal, so the joined field solves Helmholtz weakly, has zero whole inner trace, and is p plus an outgoing field. Local regularity makes it the ordinary smooth fluid solution. The exterior uniqueness in Lemma 2 identifies it with U_-^F[p]. For D_+^F, existence instead follows by applying the general smooth-obstacle argument of Lemma 2 directly on B_R(c) minus closure D_+^F: the coercive shift, compact mass term and homogeneous injectivity give its own fixed-domain inverse. This uses smoothness and connectedness of that own exterior, not the inner-obstacle Neumann threshold. No outer-obstacle inverse norm or response bound is inherited from M_ext, and none is needed here. Both existence arguments are independent of any comparison between the two far fields.

We spell out the full physical/source chain with its signs. For a smooth nested pair, equal complete far fields imply equality of the two total fields in G_+^F: their outgoing difference has zero far field, so Lemma 2 gives zero outside a sphere and continuation gives zero throughout that connected exterior. The smaller-obstacle field is smooth across Gamma_+^F within its own fluid. Hence e=U_-^F[p]|Omega_F has zero trace on Gamma_+^F as well as Gamma_-^F, and is in the entire E_F. Its inner normal q_e is the actual inner-obstacle normal.

Extend U_-^F by zero into its material. Integration by parts gives (Delta+k^2)U^0=q_e delta_Gamma-F. Thus U^0-p+S_-^F q_e is globally homogeneous and outgoing and is zero by Lemma 2. Consequently

    U_-^F=p-S_-^F q_e in G_-^F,
    S_-^F q_e=p in D_-^F.                             (6.4)

Applying (3.2) on the actual shell to this same e shows S_+^F r_e=S_-^F q_e in D_-^F. The single layer S_+^F r_e and p are both homogeneous Helmholtz solutions on the connected D_+^F. They agree on its open subset D_-^F and hence throughout D_+^F. Therefore equal actual far fields imply g_e^F=p with the actual shell field e; no equality was asserted on an unrelated bounded common-exterior component.

Conversely, suppose any e in E_F has g_e^F=p on D_+^F. The full shell identity then makes p-S_-^Fq_e equal e on Omega_F, with zero inner trace. On the whole G_-^F it is p plus an outgoing homogeneous field, so uniqueness identifies it with U_-^F[p]. This is why (P) applies to a hypothetical matching source even when e was originally described as a shell vector. Its zero outer trace also makes the restriction to G_+^F the outer-obstacle solution. This retains the complete shell, both correlated conormals and all outgoing components.

In either direction a matching source would give

    1=|ell_0(p)|=|ell_0(g_e^F)|
      <=epsilon_src(F)||e composed with F||L2(Omega_0)
      <=epsilon_src(F)A_*(F).                         (6.5)

All four entries in the definition of delta_* are strictly positive and finite: delta_geom is positive by separation, C_ell is explicit and positive, C_ext>0, M_ext is a positive finite inverse norm, and C_hat,L_hat are finite and at least one. For delta<=delta_* we have C_ell d_A<=1/2, theta<=1/2, and

    epsilon_src(F)A_*(F)
       <=C_src delta [2M_ext L_p]
       <=(C_src L_p)/(2C_hat L_hat)<=1/2<1.            (6.6)

This contradicts (6.5). There is no circular definition of a desired separation in delta_*. The number is a proved positive symbolic threshold, not a numerical lower bound for a measured far-field difference. QED.

# Lemma 7. An exact nonconfocal, at-least-threefold resonant family in the paid range

## statement

The concentric reference with the explicit choice c=0, alpha_1=alpha_2=alpha_3=0, s_-=rho^2, s_+=4rho^2, the cutoffs, eigenvalue calibration a(t), maps F_t and t_*>0 defined in STATEMENT.md have all the asserted geometric, spectral and quantitative properties. In particular the SAME actual nonconfocal shells have dim_C E_Ft>=3 and epsilon_src(F_t)A_*(F_t)<=1/4 for every 0<|t|<=t_*.

## proof

Let R_j be coordinate reflection j, acting on functions by composition. On the unit annulus A={1<|x|<2}, the commuting reflections are unitary involutions for both the L2 inner product and the Dirichlet energy. The orthogonal projection onto functions odd in coordinate i and even in the other two is

    P_i=2^-3(I-R_i) product_(j!=i)(I+R_j).             (7.1)

Its range X_i in H1_0(A) is closed and nonzero, as is seen from x_i times a nonzero smooth radial bump supported in the annulus. The ranges for different i are L2 orthogonal. The first Rayleigh infimum mu on X_1 is positive by Poincare and finite by this test. A normalized minimizing sequence is H1_0 bounded, has a weak H1_0 subsequence and a strongly convergent L2 subsequence by Lemma 1, and its nonzero limit lies in X_1. Weak lower semicontinuity yields a minimizer. Taking real and imaginary variations gives its restricted weak eigen-equation. Because (7.1) is self-adjoint for both forms,

    integral grad u grad conjugate(v)=integral grad u grad conjugate(P_i v),
    integral u conjugate(v)=integral u conjugate(P_i v)

for u in X_i. The restricted equation therefore holds against EVERY v in H1_0(A). Thus the minimizer is an actual full-domain weak eigenfunction, smooth by Lemma 1. Coordinate permutations carry the three spaces and their energies onto one another, so their minimum eigenvalues are equal. Their nonzero minimizers are independent. Scaling A by rho=sqrt(mu)/k gives the actual reference Omega_0={rho<|x|<2rho}, with first parity eigenvalue k^2 and dim_C E_0>=3. Other eigenfunctions of E_0 are not excluded or replaced by these three witnesses.

At this point fix the special reference parameters c=0, alpha_1=alpha_2=alpha_3=0, s_-=rho^2 and s_+=4rho^2. They give exactly these two balls and satisfy s_-+alpha_i=rho^2>0. This is an explicit choice of the parameters defining K_0, in addition to choosing the geometry. The general confocal parameters of Lemma 3 remain unrestricted as stated there.

We can identify this particular reference kernel COMPLETELY, rather than just exhibit three modes. In dimensionless radii 1<r<2, expand in the complete spherical harmonics established in Lemma 2 and write v_lm(r)=r u_lm(r). Parseval and integration by parts give the orthogonal direct sum of radial forms

    integral_1^2 [|v'|^2+l(l+1)|v|^2/r^2]dr,
    ||u||L2(A)^2=sum_(l,m) integral_1^2 |v_lm|^2dr,
    v_lm(1)=v_lm(2)=0.                               (7.1a)

Finite angular sums are dense in the form domain by these nonnegative energy sums. Each radial operator T_l=-d^2/dr^2+l(l+1)/r^2 has the complete compact-resolvent Dirichlet spectrum from Lemma 1's one-dimensional argument. Taking their direct sum gives the full annular spectrum: projecting any eigenfunction onto a harmonic yields the radial equation, and conversely every radial eigenfunction times its harmonic is a full annular eigenfunction. Denote these radial eigenvalues by nu_l,n. The complete sine basis for the interval Dirichlet operator and min–max imply

    n^2pi^2+l(l+1)/4<=nu_l,n<=n^2pi^2+l(l+1).         (7.1b)

For fixed l the radial ground eigenvalue is simple: the Wronskian of two solutions at the same eigenvalue is constant and zero at the left Dirichlet endpoint, and ODE uniqueness with the left initial derivative makes the solutions proportional. There is no l=0 component in X_1. For l>=1 the radial form is at least the l=1 form; its ground state times omega_1 lies in X_1. Hence mu=nu_1,1 and pi^2+1/2<=mu<=pi^2+2. For l>=2, comparison of forms on the same interval yields

    nu_l,1>=mu+[l(l+1)-2]/4>=mu+1.

For l=0,nu_0,1=pi^2 is at least 1/2 below mu; every radial level n>=2 is at least 4pi^2, hence at least 3pi^2-2>1/2 above mu. These comparisons cover EVERY angular degree and radial index. The only full eigenfunctions at mu are consequently the three l=1 harmonics times the simple first radial eigenfunction. After scaling, the entire E_0 has exactly dimension three. With the explicit zero alpha_i above, K_0=sum_(i<j)(x_i partial_j-x_j partial_i)^2=Delta_S2 acts as -2I there, and

    P_0(z)=(z+2)^3, Q_0=partial_v^6(K_0+2)^3,
    gamma=-720k^6, g0>=1/(2rho^2),
    C_R<=C_ell[1+2rho^2(1+k^2)].                      (7.1c)

One may conservatively use the last displayed upper bound as C_R and recompute the source budget and thresholds. This strengthens the definition and finiteness of the fixed reference constants; it introduces no moving spectral denominator. The subsequent actual kernels are still treated in full, with only a lower bound of three on their dimension.

The same choice fixes every source-test constant: since x0=0 and p(0)=1, ell_0(h)=-[partial_v^6(K_0+2)^3h](0)/(720k^6) and Psi(z)=-[partial_v^6(K_0+2)^3Phi_k(.-z)](0)/(720k^6). Take M0,M1 from this Psi on the fixed separated T_test, then use those values in epsilon_src,C_src,C_hat,delta_* and t_* exactly as in the statement. Q_0 has order at most 12 and the kernel estimates use at most 13 derivatives; their finiteness follows from the same positive separation. All geometric, Dirichlet spectral and exterior constants have their original fixed-domain definitions. Nothing here identifies the kernel constants for a different, unspecified common shift of the alpha_i.

The smooth step H in the statement is constant on each side of [0,1], with all matching derivatives. The two cutoffs have the precise properties

    support tau subset [3rho/4,5rho/4],
    tau=1 on [7rho/8,9rho/8],
    psi=1 on [3rho/4,9rho/4],
    psi=0 for r<=rho/2 and r>=3rho.

Endpoint vanishing to all orders makes V_0,W,Z smooth on all R3, with V_0=0 near zero. Their C4 norms are finite, and psi=1 on support V_0 implies Z=V_0. The fixed cubic polynomial f on the sphere has minimum -4/15 (at equal squared coordinates) and maximum 2/5 (on coordinate axes). It is invariant under every signed coordinate permutation and is nonconstant. Consequently V_0(gx)=gV_0(x) for each such orthogonal g.

For eta=L_1|t|<=1/4, the map H_t=id+tV_0 is a global diffeomorphism. Its displacement has Lipschitz constant at most eta<1, and for each y the equation x=y-tV_0(x) has a unique solution by the contraction theorem on R3. Its inverse is smooth by the inverse function theorem, and its determinant is positive because I+s tDV_0 is invertible for every 0<=s<=1. It fixes the outer sphere r=2rho and sends the inner sphere to r=rho+t f(omega). It commutes with the whole signed-permutation group, so composition by H_t bijects each reference parity space with the corresponding actual parity space on Omega_t=H_t(Omega_0).

The Jacobian of H_t is between (1-eta)^3 and (1+eta)^3, and the singular values of DH_t^-T are between (1+eta)^-1 and (1-eta)^-1. For every nonzero u in the entire reference parity space, its actual Rayleigh quotient therefore lies between

    [(1-eta)^3/(1+eta)^5] R_0(u)
             and [(1+eta)^3/(1-eta)^5] R_0(u).          (7.2)

This includes the weighted L2 denominator as well as the energy numerator. Taking the infimum over the bijected parity spaces yields the exact two-sided lambda_1(t)/k^2 inequality in STATEMENT.md. No eigenfunction is selected by analytic perturbation, and no moving spectral gap is introduced.

For a(t)=sqrt(lambda_1(t))/k, taking logarithms in (7.2) and using log(1+eta)<=eta and -log(1-eta)<=eta/(1-eta), with eta<=1/4, gives

    -9eta/2<=log a(t)<=5eta.

In particular a(t)<4, a(t)>0, |a(t)-1|<=20eta, and |a(t)^2-1|<=100eta. For the upper difference use e^s-1<=s e^s and e^(5/4)<4; for the lower use 1-e^-s<=s. These are fixed quantitative bounds, not an unquantified continuity assertion.

The same reflection projections as (7.1) apply to Omega_t because its full domain is group-invariant. Compactness gives a lowest minimizer in each of its three parity spaces; the projection argument promotes each to a full eigenfunction. Coordinate permutations give their common eigenvalue lambda_1(t), and parity gives their mutual L2 orthogonality. On a(t)Omega_t the three fields z(x/a(t)) are full eigenfunctions with eigenvalue lambda_1(t)/a(t)^2=k^2. Thus the physical fixed k has complex multiplicity at least three. Accidental extra degeneracies only increase the full kernel, which remains included in the source estimate.

Now consider the single map F_t in the statement. On a whole neighborhood of closure Omega_0 one has psi=1, so F_t=a(t)H_t. Near closure B_(rho/4) and near S_(4rho) it is identity. The quantitative bounds just proved give

    ||F_t-id||C4
      <=|a(t)-1|||W||C4+a(t)|t|||Z||C4
      <=[20L_1||W||C4+4||Z||C4]|t|<=C_F|t|.           (7.3)

Since t_*<=delta_*/(2C_F), every 0<|t|<=t_* has ||F_t-id||C4<=delta_*/2<=1/4. The same global contraction and derivative-path argument proves F_t is an orientation-preserving C-infinity diffeomorphism. Its spatial smoothness uses only that a(t) is a finite scalar for this fixed t; no differentiability in t is required. Equation (7.3) also proves a(t)->1 and F_t->id quantitatively as t->0.

Because F_t=a(t)H_t on the whole reference shell, its image is exactly the triple-resonant shell a(t)Omega_t. Its two material solids are precisely the radial solids in STATEMENT.md: a smooth global diffeomorphism sends the inner and outer spherical boundaries to the displayed star-shaped boundaries and sends their bounded sides to their bounded sides. Positivity and strict nesting follow explicitly from |t|<=rho/4 and -4/15<=f<=2/5. Such radial solids are nonempty, path-connected, have complete embedded connected C-infinity one-sided boundaries and connected exteriors. Their full shell is connected and retained.

If the inner wall at t!=0 were an ellipsoid, its invariance under every signed coordinate permutation would force its unique center (equivalently its centroid) to be zero. Write its positive-definite quadratic matrix as A. The sign reflections force the off-diagonal entries of A to be zero; permutations force its diagonal entries equal. Thus it would be a sphere. Its actual radius a(t)[rho+t f(omega)] is nonconstant, a contradiction. It is not an ellipsoid in any translated or rotated frame. In particular this pair is genuinely nonconfocal; multiplying by a(t) cannot remove the nonconstant radial part.

Finally, for these SAME domains Lemmas 4–6 apply with delta<=delta_*/2, giving

    epsilon_src(F_t)A_*(F_t)
       <=2C_src M_ext L_p(delta_*/2)<=1/4<1.           (7.4)

The interval (0,t_*] is nonempty because rho,L_1,C_F and every constant in delta_* are finite and positive where required. This proves payment on actual nonzero parameters at at least triple resonance. The calibration defines a geometry family; it does not change k,d,p for a given physical comparison or match any two scattering data by parameter adjustment. QED.

# Main scoped certificate theorem

## statement

<!-- BEGIN COMPLETE MATHEMATICAL STATEMENT -->
# C137: quantitative full-kernel source separation and a paid nonconfocal triple-resonant family

REPAIRED AUTHOR CANDIDATE, packet002, pending a second actual independent return. Packet001 received the bound verdict wrong; no subtheorem acceptance is inherited from that return. RH_MODE=RETHLAS_ONLY. No numerical evaluation or Lean formalization is claimed.

## Fixed physical and reference data

Fix k>0, d in S2, and exactly p(x)=exp(ik d dot x), with coefficient one. Let c be a center and use any orthonormal frame for y=x-c. Fix real alpha_1,alpha_2,alpha_3 and s_-<s_+ with s_-+alpha_i>0. Define the complete reference solids and shell by

    D_s^0={sum_i y_i^2/(s+alpha_i)<1},
    D_-^0=D_(s_-)^0, D_+^0=D_(s_+)^0,
    Omega_0=D_+^0 minus closure(D_-^0), Gamma_+^0=boundary D_+^0.

Choose a nonempty ball B with closure B contained in D_-^0, x0 in B, and R with closure D_+^0 contained in B_R(c). Put O_0=B_R(c) minus closure D_-^0. All normal derivatives on material walls point from the corresponding material into its fluid; the shell's inner outward normal is the negative of the inner material normal.

Let A_0=-Delta on L2(Omega_0;C), with domain H2 intersect H1_0, and retain its ENTIRE eigenspace E_0=ker(A_0-k^2), including all multiplicities. Set m=dim_C E_0, Pi_0 its ordinary L2 orthogonal projection, and

    K_0=sum_(i<j)(y_i partial_j-y_j partial_i)^2+sum_i alpha_i partial_i^2,
    P_0(z)=det(zI-K_0|E_0),
    Q_0=partial_v^(2m)P_0(K_0), gamma=(2m)!(-k^2)^m,
    ell_0(f)=(Q_0 f)(x0)/(gamma p(x0)),

where v is any fixed real unit vector perpendicular to d. If m=0, P_0=Q_0=1 and gamma=1. The complete reference intertwining and the exact identities ell_0(p)=1 and ell_0(G_0E_0)=0 are included in the proof; separation itself is not assumed.

## Fixed constants with specified norms

For functions on Omega_0 use ||u||H2^2=||u||L2^2+||grad u||L2^2+||D2u||L2,Frobenius^2. For a vector field use ||W||C4=max_(0<=j<=4) sup_R3 ||D^j W||, with Euclidean multilinear operator norms. Surface Sobolev norms on S_R are defined using S_R-orthonormal spherical harmonics by weights [1+l(l+1)/R^2]^s in the squared H^s norm.

Choose any fixed smooth vector field N on closure Omega_0 equal to its outward unit normal on BOTH boundary components. Put

    n=max(1,||N||infty), d_N=max(1,||div N||infty),
    h=||H_boundaryOmega0||infty,
    Cg=2h d_N+4h^2 n^2,
    C_ell=sqrt((5+Cg)/2), C_tr=sqrt(d_N+2n),
    g0=dist(k^2,spectrum(A_0) minus {k^2})>0,
    C_R=C_ell[1+(1+k^2)/g0], C_reg=2C_ell(1+k^2).

Here H is the trace of the shape operator D_tangent nu. Such N exists by disjoint smooth normal collars. The proof establishes the stated elliptic and trace estimates, compact resolvent, g0>0 and ||R_0||L2->H2<=C_R for R_0=(A_0-k^2)^(-1)(I-Pi_0). The only shell spectral gap in these constants is the FIXED reference gap g0.

Let Phi_k(x)=exp(ik|x|)/(4pi|x|), so (Delta+k^2)Phi_k=-delta_0. Set

    delta_geom=min(1/2,dist(x0,Gamma_+^0)/2),
    Psi(z)=ell_0[Phi_k(.-z)],
    T_test={z:dist(z,Gamma_+^0)<=delta_geom},
    M0=max_T_test |Psi|, M1=max_T_test |grad Psi|,
    S0=area(Gamma_+^0),
    C_src=C_reg C_tr sqrt(S0)[14M1+26M0+128M0 C_R].

These are finite maxima of the explicitly defined fixed kernel. Q_0 has order at most 4m, so at most 4m+1 derivatives of the separated fundamental solution occur. No boundary trace of order 4m is required.

Let V={w in H1(O_0):Tr_Gamma-0 w=0}, with its full H1 norm, and V' its anti-dual. On S_R use the COMPLETE outgoing DtN

    Lambda_out Y_lm=mu_l Y_lm,
    mu_l=k h_l^(1)'(kR)/h_l^(1)(kR), l=0,1,2,...,

without truncating any l or m. Define mathcal B_0:V->V' by

    <mathcal B_0 w,v>=integral_O0 (grad w dot grad conjugate(v)-k^2 w conjugate(v))
                                -<Lambda_out Tr_Rw,Tr_Rv>.

The proof establishes that it is invertible for every k>0 and that

    M_ext=||mathcal B_0^(-1)||V'->V<infinity.

Define the fixed finite trace norm C_S=||Tr_R||V->H1/2(S_R), and put

    C_Lambda=1+1/R+k,
    L_p=C_S sqrt(4pi R^2)[k+C_Lambda sqrt(1+k^2)],
    C_ext=26+5k^2,
    C_hat=max(1,C_src), L_hat=max(1,L_p),
    delta_* = min(delta_geom, 1/(256C_ell),
                  1/(2M_ext C_ext), 1/(4C_hat M_ext L_hat)) >0.

All these quantities are fixed reference data with definitions and finiteness proofs. None contains the desired plane-source distance, any unknown actual-field norm, or any moving internal spectral gap. They are symbolic constants, not evaluated numerical certificates.

## The full source and actual-plane estimates

Let F be an orientation-preserving C-infinity global diffeomorphism, identity on neighborhoods of closure B and S_R, and suppose delta=||F-id||C4<=delta_*. Define D_±^F=F(D_±^0), Omega_F=F(Omega_0), and the ENTIRE complex Dirichlet eigenspace

    E_F={e in H1_0(Omega_F;C):(Delta+k^2)e=0 weakly}.

For e in E_F let u=e composed with F, q_e=partial_nu_-F e and r_e=partial_nu_+F e. These are the two correlated normals of the same complete shell field. Define g_e^F=S_+^F r_e on D_+^F using the full physical single layer with kernel Phi_k.

Write D=DF, J=det D, B_F=D^-1D^-T, T_F=J B_F, and

    A_F=-J^-1 div(T_F grad),
    b_j=J^-1 sum_i partial_i(J(B_F)_ij),
    d_A(F)=||B_F-I||Linf,Frobenius+||b||Linf,Euclidean,
    a_F=nu_+^0 dot T_F nu_+^0 on Gamma_+^0,
    G_Fw(x)=integral_Gamma+0 Phi_k(x-Fy)a_F(y)partial_nu+0 w(y)dS_y,
    epsilon_src(F)=C_reg C_tr [||Psi(F.)a_F-Psi||L2(Gamma+0)
                              +||Psi||L2(Gamma+0)C_R d_A(F)].

Then, for EVERY e in E_F, without any constancy of dim E_F,

    u=Pi_0u+R_0(A_0-A_F)u,
    ell_0(g_e^F)=ell_0((G_F-G_0)u)+ell_0(G_0 R_0(A_0-A_F)u),
    |ell_0(g_e^F)|<=epsilon_src(F)||u||L2(Omega_0),
    epsilon_src(F)<=C_src delta.                         (S)

The identical normal/area pullback formula holds at the inner wall as well. A_F is not claimed to be self-adjoint in unweighted L2.

Independently of any same-data hypothesis, the actual total sound-soft solution U_-^F[p] for the original p satisfies

    ||U_-^F[p] composed with F||L2(Omega_0)
       <=A_*(F):=M_ext L_p/(1-M_ext C_ext delta).           (P)

The weak load used to obtain (P) is the full nonhomogeneous (partial_R-Lambda_out)p on S_R. In particular, every such F has

    epsilon_src(F) A_*(F)<=1/2<1.                         (C)

Therefore no e in E_F has g_e^F=p on D_+^F, and the two actual sound-soft obstacles D_-^F,D_+^F have different COMPLETE COMPLEX far fields for this same original coefficient-one plane. Every outgoing mode, shell mode, possible nonradiating component, and the full fluid shell is retained.

## An actual nonconfocal family paying the threshold at multiplicity at least three

Let mu be the minimum Dirichlet Rayleigh quotient on {1<|x|<2} among functions odd in x1 and even in x2,x3, and put rho=sqrt(mu)/k. For this special family explicitly choose the confocal parameters

    c=0, alpha_1=alpha_2=alpha_3=0,
    s_-=rho^2, s_+=4rho^2.

Use this normalized actual reference D_-^0=B_rho, D_+^0=B_(2rho), B=B_(rho/4), x0=0, R=4rho in all definitions above. Thus K_0=sum_(i<j)(x_i partial_j-x_j partial_i)^2=Delta_S2; this identity uses the stated zero alpha_i, not the balls alone. In this particular reference the FULL kernel is exactly three-dimensional: the complete angular/radial spectral comparison in the proof gives

    pi^2+1/2<=mu<=pi^2+2,
    E_0=span of the l=1 first radial mode times its three angular harmonics,
    K_0|E_0=-2I, P_0(z)=(z+2)^3,
    Q_0=partial_v^6(K_0+2)^3, gamma=-720k^6,
    g0>=1/(2rho^2), C_R<=C_ell[1+2rho^2(1+k^2)].

Thus there is no uncounted reference resonance. The latter explicit larger bound for C_R may replace C_R throughout the source and threshold formulas, with all downstream constants computed using that replacement. The ACTUAL deformed kernels below still retain every mode and are asserted to have dimension at least three, without assuming equality.

Every special-family source kernel and threshold uses this same normalized Q_0. In particular p(0)=1 and

    ell_0(h)=-[partial_v^6(K_0+2)^3 h](0)/(720k^6),
    Psi(z)=-[partial_v^6(K_0+2)^3 Phi_k(.-z)](0)/(720k^6).

The special M0,M1 are the maxima of this Psi and its z-gradient on the stated T_test; epsilon_src,C_src,C_hat,delta_* and t_* use those maxima and this reference throughout. No constants from an unspecified shifted confocal parameter choice are imported. The general confocal assertion above retains its original arbitrary alpha_i and characteristic-polynomial definition.

Let b(s)=exp(-1/s) for s>0 and zero otherwise, and H(s)=b(s)/(b(s)+b(1-s)). Define

    tau(r)=H((r-3rho/4)/(rho/8))H((5rho/4-r)/(rho/8)),
    psi(r)=H((r-rho/2)/(rho/4))H((3rho-r)/(3rho/4)),
    f(omega)=omega_1^4+omega_2^4+omega_3^4-3/5,
    V_0(x)=tau(|x|)f(x/|x|)x/|x|, with V_0=0 near 0,
    W(x)=psi(|x|)x, Z(x)=psi(|x|)V_0(x)=V_0(x),
    L_1=max(1,||DV_0||infty),
    C_F=max(1,20L_1||W||C4+4||Z||C4).

For |t|L_1<=1/4 let H_t=id+tV_0. On Omega_t=H_t(Omega_0), let lambda_1(t) be the minimum eigenvalue in the same parity subspace, and set a(t)=sqrt(lambda_1(t))/k. Put

    F_t=id+(a(t)-1)W+a(t)tZ,
    t_* = min(rho/4, 1/(4L_1), delta_*/(2C_F)) >0.

For EVERY 0<|t|<=t_* these are smooth global diffeomorphisms with the required protected regions and

    ||F_t-id||C4<=C_F|t|<=delta_*/2.

Their actual solids have boundaries

    r=a(t)[rho+t f(omega)],   r=2a(t)rho,

are strictly nested, have connected smooth complete walls and connected own exteriors, and are NOT a confocal ellipsoid pair. Their full shell eigenspace at the original fixed k^2 has complex dimension at least three. With eta=L_1|t|,

    (1-eta)^3/(1+eta)^5 <=lambda_1(t)/k^2
                               <=(1+eta)^3/(1-eta)^5,
    exp(-9eta/2)<=a(t)<=exp(5eta)<4,
    |a(t)-1|<=20eta, |lambda_1(t)/k^2-1|<=100eta.

No spectral simplicity or differentiability in t is required. Every fixed actual domain is spatially C-infinity. For these SAME triple-resonant domains, (S), (P) and the stronger payment epsilon_src(F_t)A_*(F_t)<=1/4 hold. Their two actual original-plane far fields are consequently different.

## Scope

This theorem concerns the displayed quantitative neighborhood and family. It does not prove arbitrary nested N or general CB, does not remove any modes, and does not propagate the local inequality along an unproved same-data path. Basic perturbation theory, qualitative openness, the C136 reference annihilator and prior confocal exclusions are reused. No worldwide or whole-library novelty is asserted. The remaining general arrow is full-source separation for arbitrary original geometries outside this paid neighborhood.

<!-- END COMPLETE MATHEMATICAL STATEMENT -->

## proof

Lemma 1 proves the fixed regularity, trace and full-spectrum constants. Lemma 2 proves the full outgoing operator, reference exterior inverse and continuation/Rellich facts. Lemma 3 constructs the reference annihilator from the whole kernel and computes its nonzero action on the original plane. Lemmas 4–5 give the exact double error and its explicit fixed coefficient/kernel budget. Lemma 6 supplies the independent nonhomogeneous actual-plane response, physical bridge and paid delta_*; Lemma 7 pays it on the specified nonconfocal at-least-threefold resonant family with an explicit t_*>0. Every denominator is a fixed, proved finite reference constant or the already bounded Neumann margin. This proves the stated local theorem.

## Scope limitation and exactly one first open arrow

The first open general arrow is: for an arbitrary original admissible strictly nested pair outside this paid neighborhood, prove that no e in its entire Dirichlet shell kernel has S_+partial_nu+e=p throughout D_+. No claimed path transports the present local certificate to that arbitrary geometry. General N/CB remain open. This is distinct from the evidence gate: the present complete local candidate still requires an independently bound actual verification return.

## Reproduction

Use the definitions in STATEMENT.md. Recompute (1.1)–(1.3) by integration by parts; (2.1)–(2.3) by the radial ODE and coefficient recurrence; (3.1) by the defining quadrics; (4.2)–(4.3) from DF and its first derivatives; (5.1) from the normal and area transformations; (5.3) from the fixed spectral expansion; (6.1) from the full total-field boundary equation; and (7.2) from the complete weighted Rayleigh quotient. No floating-point scattering, optimization, scan, hidden finite-mode truncation, external model agreement or formal axiom is a premise. No computational theorem certificate is claimed; the displayed all-parameter derivations are the mathematical evidence.
