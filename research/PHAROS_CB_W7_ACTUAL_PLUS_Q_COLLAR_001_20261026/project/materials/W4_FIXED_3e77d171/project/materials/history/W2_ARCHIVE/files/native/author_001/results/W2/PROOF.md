# W2: one finite actual inner update at the frozen W1 output

Author job 1; RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
Evidence level: AUTHOR_PROOF_RELATIVE_TO_EXPLICIT_HISTORICAL_INTERFACES.
Independent W2 review: NOT_RUN_BY_THIS_AUTHOR. No native verification or formal proof is claimed.

## 0. Hypotheses, normalizations, and the exact dependency boundary

Fix **AC6_NEW_JOINT_W1_FIRST_OUTPUT**, including its already chosen finite n, positive h, source design, six roots, D=D*, B=B_af, and the SAME smooth real pair (phi,r) selected in W1. Nothing in this proof reselects those data. The original coefficient-one plane is p(x)=exp(ik d.x). New fields below are solutions on their new COMPLETE own exteriors, with this p. The old tuned representation is only the provenance of D; it is not asserted to represent a deformed field.

The material normal nu points into fluid, H=div_Gamma nu, Gamma=partial D, q=partial_nu U_D, and E=E_D^+ is the full outgoing Dirichlet solver. Its material-normal DtN is Lambda. FF4 means w(R omega)=exp(ikR)F_w(omega)/(4 pi R)+O(R^-2). All source integrals use physical dS. The complex Hilbert inner product is conjugate-linear in its first entry, and the real inner product is its real part.

Write A=(50/k,52/k), A+=(46/k,54/k) for the spherical annuli, and

    X=H^2(A) direct-sum H^2(S^2),
    Y=H^2(A+) direct-sum H^2(S^2).

Each Cartesian multiindex through order two occurs once in the volume norm. The sphere norm is the sum of squared norms of value, covariant gradient, and covariant Hessian. The second component is COMPLETE FF4. Restriction Y to X has norm at most one. No reverse estimate is used. The historical complex-sup space called X in N37 is not this X.

The precise W1 input consumed is:

* D,B are smooth legal CB materials, strictly nested, with connected shell; their entire material, entire boundary and own exterior are connected. All material lies in |x|<44/k.
* The five ac6 eligibility tests, with their ORIGINAL constants and strict margins, hold at this state. The inner reference remains D*. Its reference reach lower bound r_ref>0, marked channel radius lower bounds, complete pulled weak inverse bound K_ref, and finite marked actual q-zero chart thresholds are retained.
* There is an actual transverse zero and the actual q-coordinate disk x(z) of W1, |z|<R_*, q(x(z))=z. The W1 annuli have radii (a,a0,a1,b1,b0,b)=(1,2,3,4,5,6)R_*/8. The SAME phi,r are supported in x(Q2) strictly inside {a1<|q|<b1}; r is real and integral r dS=0. Every fixed derivative of this same pair is finite.
* R=Obs(U_B-U_D), e=||R||_X>0, V=Obs E_B(q_B f_B), v=||V||_X, T=eV/(2v), and

      K=Obs[E(q phi)+(i/4)E(r/conj(q))],
      ||T||_X=e/2,     ||R+K-T||_X<=3e/128.                 (0.1)

  Supported quotients are extended by zero. In particular

      61e/128 <= ||K||_X <= 195e/128.                       (0.2)

* The frozen optical reserve is 256 gamma e||W_B||_X/m_B<=1/2, where gamma=k/(16 pi^2), m_B=integral |q_B|^2 dS>0 and W_B=Obs E_B(iq_B). B,V,W_B,m_B remain fixed in W2.

The pair prices retained, rather than declared uniform, are

    (||phi||_{C^j}+||r||_{C^j})/e
       <= C_mol,j Bhat sigma^(-j-1),
    Bhat=(C_Q Lbar_Z)^(1/beta)128^(1/beta-1),
    beta=2^(-J-1),  sigma=min(sigma0,1/(128 C_sm Bhat)).      (0.3)

These belong to this new W1 state. K_D,56, C_Q, J, q-coordinate derivatives and reciprocals can be very large. They are not constants from the old ac6 first output.

The W1 proof SHA256 0a06d267ef34e568202ecff50ab74f23b8da9539c350810f4f84ac5142e27321 has genuine independent public correct evidence, run 20261024T055420Z_7e41057a6357, with NATIVE_REGISTRATION_BLOCKED. This proof is conditional on its explicitly stated mathematical interfaces; it does not turn that evidence into completed native registration.

Additional internal carrying interfaces, personally read at the exact scopes in READ_SCOPE.md, are:

1. **9c6765dbbdd8695f**, incorporated Part I sections 0--2 and entire Part II: for any fixed smooth legal body, the full weak sphere-truncated own-exterior problem is invertible, trace lifts solve arbitrary H^(1/2) boundary data, the separated physical-area Poisson/FF4 kernels are smooth in both variables, and small supported C6 ambient changes have uniform H4 collar estimates and Lipschitz H4 differences. The scalar conormal pullback is |D Psi^-T nu| partial_nu(U_new composed Psi). We reproduce the needed constructions below. No genericity or competitor-exclusion result is imported.
2. **91c17995419db195**, repaired full fact SHA256 68ba416df145da62a8808c38c7031c6660c803a2226d759150f14049396d7fbe, sections 1--8: on any fixed such body with an actual transverse q-zero, its annular real divergence lift, finite real phase decomposition, COMPLETE outgoing DtN calculation and C8 test estimate apply. Its general-t Taylor proof is consumed, not just its particular sequence t_N=sqrt(Nm_N). The actual repaired whole-object correct and earlier wrong responses are separately preserved. The wrong response concerned the old unsupported calculus appeal; it did not refute the conclusion.
3. **ac6edaca56e3ddfa**, exact five eligibility predicates, complete outer and inner variation estimates and geometry recursions; **affc6ad13adab66d**, fixed positive-scale full inner inverse, actual zero charts, microscopic reach/channel and protected-support data; **a29d2dae13ff679c**, physical norm/profile-price conventions and the quantitative construction that W1 rebuilt. Their old-state control or source formulas are not promoted onto another state.

No new external-paper theorem is directly imported. The specialized microlocal interface in item 2 retains its internal primary-source dependency boundary: Grubb-dist7n Theorems 7.5, 7.13(1),(3), 7.18(1), Corollary 7.19(1); Taylor-dton section 2.2 (2.2.1)--(2.2.9); Taylor-psidolect I.8 (8.1)--(8.2) and I.1 (1.21)--(1.24). These are inherited through the read repaired proof, not represented as new personal readings of their PDFs. In the smooth scalar classical (1,0) calculus, the exact imported content is: compactly localized order m operators map H^s to H^(s-m); properly supported symbols compose by sum (1/i)^|alpha| partial_xi^alpha a partial_x^alpha b/alpha!, with remainder of order m+n-J after |alpha|<J; an elliptic scalar symbol has a parametrix modulo smooth kernels; the calculus and its cotangent principal symbol are invariant under smooth charts and kernels are smooth off the diagonal. N37 supplies the actual Helmholtz exterior signs, resonance-safe parametrix use, global smoothing correction and quantitative finite-test specialization. arXiv identifiers for these inherited texts: none.

All subsequent constants are defined from this fixed state, fixed functions, finite atlas operations, or complete FORWARD operator norms before N is chosen. An operator norm is never a minimum over successful controls or updates.

## 1. Full weak analytic ball and uniform derivative constants

### Statement and construction

Choose a fixed two-sided tubular neighborhood of the COMPLETE Gamma. Its width ell_D is positive and smaller than r_ref/8, dist(closure D,partial B)/8, and one eighth the clearance to |x|=44/k. On the compact annular support used below, it can also be made smaller than one eighth its distance to the protected mouth/root/other-sheet sets that are disjoint from that exposed patch. All these are actual positive-scale distances. Choose a fixed cutoff beta(s), equal to one near zero and zero near the tube ends. Define

    H_rho(y+s nu(y))=beta(s)rho(y)nu(y),
    Psi_rho=I+H_rho,                                      (1.1)

and extend by zero/identity elsewhere. This is a bounded linear extension at every fixed order. Let E_j>=1 be the finite product/chain-rule bound ||H_rho||_{C^j}<=E_j||rho||_{C^j}. It includes beta derivatives, inverse Fermi coordinates, and microscopic tube widths. The entire tube is inside B and |x|<44/k. Thus Psi fixes a neighborhood of partial B and of S45={|x|=45/k}.

On O=B_(45/k) minus closure D set V_weak={w in H1(O):w|Gamma=0}. With F=I+DH_rho, j=det F, C=jF^-1F^-T define

    A(rho)[w,z]=integral_O(C grad w.grad conj(z)-k^2 j w conj(z))
                  - <Lambda45 Tr w,Tr z>,
    l_p(z)=<partial_R p-Lambda45 p,Tr z>.                 (1.2)

The dual convention in (1.2) is linear in its first argument. Lambda45 has EVERY multiplier k(h_l^(1))'(45)/h_l^(1)(45), l>=0. At R=45/k its imaginary part is 1/(kR^2|h_l^(1)(kR)|^2)>0; its difference from -(l+1)/R is O((l+1)^-1). The spherical Wronskian proves the first assertion. The fixed-argument finite spherical Hankel expansion and its differentiated convergent exponential tail prove the second, as written in 9c I.0. Comparison with the coercive gradient/positive outer-trace form gives index zero, since the volume mass and sphere multiplier difference are compact perturbations. A kernel element has zero outer trace by the imaginary energy identity, extends by the full outgoing series, and vanishes by continuation in the connected own exterior. The truncated exterior is connected: excursions outside it can be replaced in the material-free outer annulus. Hence A(0) is invertible on the ENTIRE weak space, with M0=||A(0)^-1||<=K_ref. This includes hidden fluid, all channels and resonances.

The same construction with a fixed inner trace lift gives E and Lambda. For every fixed integer m, the smooth-wall Dirichlet estimates give a finite norm

    D_m=||Lambda||_{H^(m+3)(Gamma) -> H^(m+2)(Gamma)}.       (1.3)

No inverse of a possibly resonant single-layer trace is assumed.

For l=1,2,3 let L_l be a bound for the lth graph derivative of A as a map V_weak to its dual, divided by the product of C1 direction norms, on ||DH_rho||<=1/4. A completely pre-N definition is the supremum of the lth derivatives of the FINITE-DIMENSIONAL matrix functions det F and det(F)F^-1F^-T on ||F-I||<=1/4 (allow complex matrices for analyticity), multiplied by E_1^l and the weak-form factors 1+k^2. Enlarge each to at least one. These rational functions have denominators bounded away from zero; finite derivative sums alternatively give the same bounds. This uses compactness of a finite-dimensional matrix set only.

Take

    r_A=min{1/(8E_1), 1/(4K_ref L_1)}.                   (1.4)

The complex C1 ball ||rho||<r_A has ||A(0)^-1(A(rho)-A(0))||<1/4. The Neumann inverse is analytic and bounded by (4/3)M0, and we use K0=2M0 as a convenient upper bound. For real smooth rho this is exactly the physical total field pulled back:

    u_rho=A(rho)^-1 l_p=U_{Psi_rho D} composed Psi_rho.    (1.5)

The load is unchanged, because the ambient map is identity on an entire neighborhood of S45. The mass j, metric C, entire wall trace and all radiation terms remain in (1.2).

Let C_obs be the norm of the H1 trace to S45 followed by its complete outgoing extension to Y. It is finite directly from the sphere representation: the distance from S45 to closure A+ is 1/k; take all observation derivatives through two of Phi_k and all angular derivatives through two of exp(-ik omega.y), pair with H^(1/2) trace and H^(-1/2) Lambda45 trace, then integrate on the full annulus and sphere. Define P=||l_p||. The actual increment

    O(rho)=Obs(U_{Psi_rho D}-U_D)

is this FIXED observation map applied to u_rho-u_0. Its operator derivatives on the WHOLE ball are bounded by

    M1=C_obs P K0^2 L1,
    M2=C_obs P(2K0^3 L1^2+K0^2 L2),
    M3=C_obs P(6K0^4 L1^3+6K0^3 L1L2+K0^2 L3).          (1.6)

To verify M2, differentiate S=A^-1:

    D S[h]=-S DA[h] S,
    D^2 S[h,g]=S DA[h] S DA[g] S
                 +S DA[g] S DA[h] S-S D^2A[h,g] S.       (1.7)

Differentiating again gives six ordered three-first-derivative terms, six first/second-derivative terms, and one third-derivative term. This gives M3. Uniform Neumann convergence justifies the Fréchet derivatives. Consequently, on every straight segment contained in the ball,

    ||O(rho)-DO(0)rho-D^2O(0)[rho,rho]/2||_Y
         <=(M3/6)||rho||_{C1}^3.                         (1.8)

These are estimates on the complete graph ball, not an assertion that an infinite-dimensional bounded set is compact, or merely a Hessian bound at zero.

## 2. The original Y observation kernels, including all required derivatives

### Statement

For m=8,9 (and for every other fixed m) the full physical-area Poisson/FF4 kernel has bounded source C^m norm with values in Y. The bound includes observation derivatives through two on the entire A+ and the entire S^2.

### Proof and forward constants

Let Phi(x-y)=exp(ik|x-y|)/(4 pi|x-y|). Bilinear outgoing Green reciprocity gives Lambda^t=Lambda with respect to dS, without complex conjugation. The complete representation is E f=Dpot f-Spot Lambda f, so

    k_x(y)=partial_nu_y Phi(x-y)-Lambda[Phi(x-.)|Gamma](y),
    k_omega^infty(y)=partial_nu_y exp(-ik omega.y)
                          -Lambda[exp(-ik omega..)|Gamma](y),
    E f(x)=integral_Gamma k_x(y)f(y)dS_y,
    F_Ef(omega)=integral_Gamma k_omega^infty(y)f(y)dS_y.   (2.1)

The second kernel is FF4, so there is no extra 4 pi. These are mathematical kernel tests, not additional physical incident fields. Incoming Hermitian adjoints must not replace the outgoing bilinear transpose in (2.1).

For x in closure A+, dist(x,Gamma)>2/k. Differentiate the free source functions in x through order two BEFORE applying Lambda; it is a fixed continuous linear operator independent of x. For the angular component use covariant derivatives through order two on S^2, again before applying Lambda. Let I index the ten Cartesian derivatives and the value/gradient/Hessian components in finite orthonormal sphere frames. Define

    B_m^I = ||partial_nu f_I||_{C^m(Gamma)}
          + Emb_m D_m ||f_I||_{H^(m+3)(Gamma)},
    B_m = max over all indices and all observation points B_m^I. (2.2)

Emb_m is the fixed two-dimensional H^(m+2) to C^m embedding constant. Frame transitions and covariant derivatives are included in the finite sphere-frame constants. Taking suprema of KNOWN smooth free functions on separated compact products in (2.2) is a forward definition. It does not use a response smallness condition. H^(m+3) norms can be bounded by physical area and source derivatives through m+3. Thus m=8 uses source order 11, m=9 source order 12, each with up to TWO observation derivatives. The normal derivatives in the first term include the fixed source normal and its derivatives. All mixed orders are included. Finiteness of D_8,D_9 follows from the full fixed inverse and fixed-wall elliptic estimates; a conservative finite implementation uses wall atlas derivatives through 16. The weaker m=1 bridge alone would not suffice.

Let c_Y be the square root of 10 vol(A+)+7 area(S^2), enlarged by the finite frame-comparison factor. It converts a common scalar bound for the listed observation components into Y. It follows that

    ||y -> Obs P_y||_{C^m(Gamma;Y)}<=c_Y B_m.             (2.3)

This proves the desired whole norm estimate by direct integration of bounded derivatives, or equivalently Bochner integration. It neither obtains an inner annulus from a small far field nor truncates any angular modes.

On the fixed nonzero annulus choose omega_cut=1 near every carrier and r support, supported in a slightly larger nonzero annulus. The tests b_I=omega_cut k_I/conj(q) obey a common C8 bound B_test, defined by the finite Leibniz sum in omega_cut, q^-1 and B_8. Coordinate versus covariant C8 comparisons are included. The ninefold integration-by-parts amplitudes below similarly use B_9, q, the area density, and the fixed amplitudes through order nine. In particular both source and observation derivatives have been paid.

## 3. Real negative-phase carriers and the complete second derivative

### Statement

If r is nonzero, one fixed finite list of real phases and real compact amplitudes, independent of N, yields real h_N,g_N with

    ||W_N||_Y<=C9 N^-9,
    ||N Z_N+(i/2)Obs E(r/conj(q))||_Y<=Cosc/N,            (3.1)
    ||h_N||_{C^j}<=Ah,j N^j,
    ||g_N||_{C^j}<=Ag,j N^(j+3)                          (3.2)

for every fixed j and every integer N>=N0. Here W_N=DO(0)h_N and Z_N=DO(0)g_N+D^2O(0)[h_N,h_N]. All constants precede N.

### Exact real tensor and phase construction

In z=q=u+iv coordinates write Rq=|z|, theta=arg z periodically, dS=m(z)du dv=m(Rq,theta)Rq dRq dtheta. Set J=Im(conj(q)grad_Gamma q), so J-flat=Rq^2 dtheta. The coordinate vector b=m^-1 partial_theta has b.J=Rq^2/m>0. Define

    S0=(b tensor b)/(b.J)+I-J tensor J/|J|^2,
    K_base=chi(Rq)^2 S0,                                 (3.3)

where chi is supported inside (a,b), equals one near [a0,b0], and is real smooth. S0 is positive definite: its quadratic form is (v.b)^2/(b.J)+|projection_Jperp v|^2, whose zero implies v=0. Also S0J=b. Hence K_base J=chi^2 m^-1 partial_theta has divergence zero in the ACTUAL density m Rq.

For the given r put f=m Rq r, A_r(theta)=integral_a0^b0 f(s,theta)ds and B_r(theta)=integral_0^theta A_r(t)dt. Physical mean zero makes B_r periodic. With a fixed eta0 supported in (a1,b1) of integral one define

    V_r^R=(m Rq)^-1 integral_a0^Rq[f(s,theta)-eta0(s)A_r(theta)]ds,
    V_r^theta=(m Rq)^-1 eta0(Rq)B_r(theta),
    L_r=(V_r tensor J+J tensor V_r)/|J|^2
                       -(V_r.J)J tensor J/|J|^4.         (3.4)

The divergence formula (m Rq)^-1[partial_Rq(m Rq V^R)+partial_theta(m Rq V^theta)] proves div V_r=r exactly. The radial integral is zero on both sides of [a1,b1], and all edge jets vanish, so the zero extensions are smooth. L_r J=V_r. Product differentiation proves ||L_r||_{C^j}<=C_lift,j||r||_{C^j}. No second moment, angular cut, or changed area is hidden.

Choose a finite cover of supp chi such that at each center three nonparallel rank-one tensors represent S0 with strictly positive coefficients. Concretely, apply S0^(1/2) to unit vectors at angles 0,2pi/3,4pi/3. Their squared tensors span Sym^2 and sum with positive coefficients to S0. Choose constant covectors in the actual z coordinates whose gradients at that center are perpendicular to these vectors. Then

    Q(theta_j)=|grad theta_j|^-1(I-e_j tensor e_j),
    theta_j=xi_j.z,   e_j=grad theta_j/|grad theta_j|

form a positive basis on a smaller patch. By finitely many matrix inversions, choose delta_small>0 so all coefficients for S0 +/- L_s stay positive for ||s||C0<delta_small. Choose once

    lambda=1+2||r||C0/delta_small.

Use a smooth squared partition sum zeta_l^2=1 near supp chi. The negative amplitudes are sqrt(lambda) chi zeta_l times the positive square roots of the coefficients representing S0-L_(r/lambda). These are smooth, including at the support edges. Thus

    K_minus=lambda K_base-L_r=sum_j a_j^2 Q(theta_j),
    div(K_minus J)=-r.                                  (3.5)

Scale the finitely many constant covectors successively so each new minimum intrinsic gradient exceeds twice the maximum of all earlier ones; multiply its amplitude by the square root of that scale. This preserves (3.5). Every grad(theta_i +/- theta_j), i!=j, and grad(2theta_j) is bounded away from zero. In coordinates let kappa_min=min |xi_j|>0 and kappa_mix=min{|2xi_j|,|+/-xi_i +/-xi_j|:i!=j}>0. This finite list, its metric, amplitudes and all their derivatives are fixed before N.

### Exact compensation and signs

Set the SINGLE real profile and its total compensator to

    h_N=sum_j a_j cos(N theta_j),
    g_N=H h_N^2+2h_N Re[Lambda(qh_N)/q].                  (3.6)

Only supported nonzero-q quotients are formed. The global outgoing Lambda is used before multiplication by h_N; its nonlocal terms are retained. Differentiate the exact zero-wall trace along th+t^2g/2. Its outgoing derivatives have boundary data

    W|Gamma=-hq,
    Z|Gamma=-2h partial_nu W-h^2 partial_nunu U_D-gq.

Since partial_nunu U_D=-Hq and partial_nu W=-Lambda(qh),

    Z|Gamma=2hLambda(qh)+Hh^2q-gq
           =2i h Im(conj(q)Lambda(qh))/conj(q).           (3.7)

Thus W=-Obs E(qh). Every mixed term of h^2 and hLambda(qh) is in (3.6)--(3.7). A sum of individually compensated responses is not substituted.

### The N37 finite-test calculation at its exact scope

Here are the specialized operator statements, signs and estimates used from the repaired proof. The complete outgoing/incoming layer identity is S_+ Lambda_+=-I/2+C_+, with S_+ elliptic of order -1 and symbol 1/(2|xi|_g), C_+ of order -1. A left parametrix, not an inverse of S_+, gives Lambda_+ of order one and principal symbol -|xi|_g. S_+-S_- and C_+-C_- have smooth kernels, coming from sin(k|x-y|)/|x-y|. Subtraction and the same parametrix show

    Lambda=L+iK_sm, L real transpose-symmetric of order1,
    sigma1(L)=-|xi|_g,  K_sm real symmetric and smoothing. (3.8)

The remaining global smoothing term is genuine: transpose reciprocity moves Lambda onto the second variable of a smooth kernel and fixed C-infinity continuity gives joint smoothness. All resonant and radiative effects remain in these exact operators.

For q=u+iv put C_q=M_u L M_v-M_v L M_u and R_sm=M_u K_sm M_u+M_v K_sm M_v. Then A_q h=Im(conj(q)Lambda(qh))=(C_q+R_sm)h, C_q^t=-C_q, and

    integral b h C_q h = (1/2)integral h[M_b,C_q]h.        (3.9)

This is bilinear and extends to complex b. In the q coordinate, localized L has symbol ell=-vartheta|xi|_g+ell0 with ell0 of order0. Because u=x1,v=x2 are coordinate functions, the exact symbol of C_q is -i(-x2,x1).partial_xi ell. Its leading term is i J.xi/|xi|_g. Consequently the order-minus-one symbol of [b,C_q] is

    p_b,-1=-|xi|_g^-1 grad b.(I-xihat tensor xihat)J.       (3.10)

The repaired proof gives, for supported a and any of the FIXED covectors,

    ||[b,C_q](a exp(+/-iN xi_j.z))
       -N^-1 exp(+/-iN xi_j.z)p_b,-1(z,+/-xi_j)a||L2
          <=C_sym ||b||C8 ||a||C8 N^-2.                  (3.11)

For clarity its constant is forward-defined by: the fixed atlas/cutoff/density norms through eight; the weighted symbol seminorms of ell with |alpha_x|<=1, |beta_xi|<=3 and ell0 with |alpha_x|<=1, |beta_xi|<=2; the first spatial derivative of (3.10); the separated input kernel derivatives through two; the smoothing R_sm input derivatives through two; kappa_min^-1 and kappa_mix^-1. All these are finite properties of the fixed complete forward operator. The proof is the exact Fourier shift p_b(z,Nxi+eta). Split at |eta|=N|xi|/2, expand once in eta on the inner part, and use integral (1+|eta|)^j |fhat(eta)|<=C||f||C8, j<=5, on the tail. The remainder is O(N^-2). Off-diagonal kernels are integrated twice in the constant xi direction. This establishes uniformity over C8 tests; no infinite family of N-dependent symbol constants is used.

Apply (3.11) to every pair of real cosines. The diagonal cosine average is 1/2; (3.9) contributes another 1/2. The remaining leading diagonal and cross phases are noncritical by kappa_mix>0, so one more integration by parts pays N^-2. The full R_sm term also costs at most N^-2. With A8=sum_j||a_j||C8,

    |N integral b h_N A_q h_N+(1/4)integral grad b.K_minus J|
         <=C_sym A8^2 ||b||C8/N.

Using (3.5), the leading integral is -integral b r/4. Insert every b_I from section 2 into (3.7), integrate all observation derivatives, and take for example

    Cosc=4 c_Y C_sym A8^2 B_test,                         (3.12)

with finite chart comparison factors absorbed in C_sym. This proves the second estimate of (3.1), with the NEGATIVE U_D response. The factors give Z_N ~ -(i/(2N))Obs E(r/conj(q)). The second Taylor factor 1/2 will yield -i/4, as required for residual U_B-U_D to change by +K.

For the first estimate, in z coordinates integrate each term

    integral m(z) k_I(z) q(z) a_j(z) exp(+/-iN xi_j.z) dz

nine times with xi_j.partial_z/(+/-iN|xi_j|^2). There are no boundary terms. Define C9=c_Y times the sum, over j, of the suprema over ALL I and observation points of

    |xi_j|^-9 ||(xihat_j.partial_z)^9[m k_I q a_j]||L1(dz). (3.13)

Enlarge by a factor two if real/imaginary components are estimated separately. This is a finite explicit derivative integral, bounded using B_9 and the fixed source factors, not a constant selected by leakage success. It proves ||W_N||Y<=C9 N^-9.

Finally, differentiating cos(Ntheta) gives Ah,j as a finite sum of amplitude derivatives through j and phase derivatives through j, with all powers N^l bounded by N^j. For g use the Leibniz sums in (3.6), the fixed q^-1,H and cutoffs, (1.3), and H^(m+2) embedding into C^m. A term with a derivatives on h and c on Lambda(qh) is bounded by N^a N^(c+3); a+c<=j. Thus the finite sum defines Ag,j and proves (3.2). One sufficient input list is amplitude/phase/q derivatives through j+3, H and supported q^-1 through j, D_m and embedding/chart constants for m<=j. This explicitly retains the profile prices (0.3).

Put S_a=sum integral a_j^2 dS>0. Define C_L2 by summing the onefold integration-by-parts bounds for the oscillatory terms of h_N^2: the diagonal contribution is sum_j ||grad(m a_j^2)||L1/(2|2xi_j|), and the off-diagonal contribution is sum_{i<j} (|xi_i+xi_j|^-1+|xi_i-xi_j|^-1)||grad(m a_i a_j)||L1. Then | ||h_N||L2^2-S_a/2 |<=C_L2/N. Set

    N0=1+ceil max{1,8/kappa_min,4C_L2/S_a}.               (3.14)

The low-frequency cutoff in (3.11) is zero near zero and one for |xi|>=2; N|xi_j|/2>=4 suffices for its displayed split. Thus (3.14) is a fully specified starting threshold, and it also ensures ||h_N||L2>=sqrt(S_a)/2. All choices precede N. The r=0 branch will use none of these carriers.

## 4. General-t remainder and the single combined real graph

Let a_h=Ah,1, a_g=Ag,1, P_j=||phi||C^j, and assume N>=N0, t>0, tN^3<=1 and that the graph segments below lie in (1.4). Set rho_p=t h_N+t^2 g_N/2. Formula (1.8), applied in the ORIGINAL Y, gives

    O(rho_p)=t W_N+(t^2/2)Z_N+Rem(N,t),
    ||Rem(N,t)||Y
      <=(M2/2)a_h a_g t^3 N^5+(M2/8)a_g^2 t^4 N^8
            +(M3/6)(a_h tN+(a_g/2)t^2N^4)^3
      <= Cnl t^3 N^5,                                   (4.1)
    Cnl=M2(a_h a_g/2+a_g^2/8)+(M3/6)(a_h+a_g/2)^3.

Indeed t^4N^8<=t^3N^5, and the cubed expression is at most t^3N^3(a_h+a_g/2)^3<=t^3N^5(a_h+a_g/2)^3. This proves the proposed general-amplitude remainder in the stronger observation space, not merely along the historical m_N sequence.

By the WHOLE-ball M2 bound, integrating DO along rho_p+s phi and then from 0 to rho_p+s phi yields

    ||O(rho_p+tau phi)-O(rho_p)-tau DO(0)phi||Y
         <=M2 tau(P1||rho_p||C1+tau P1^2/2).              (4.2)

This pays all ordinary/phase interactions. DO(0)phi=-Obs E(q phi). Fix alpha=1/2 once and put

    t=alpha N^-7, tau=t^2/N=alpha^2 N^-15,
    rho=rho_p+tau phi,
    G_j(N)=Ah,j alpha N^(j-7)
               +(Ag,j/2)alpha^2 N^(j-11)+alpha^2 P_j N^-15.
                                                                  (4.3)

All graphs are real, supported on the fixed nonzero annulus. Combining (3.1), (4.1), (4.2),

    O(rho)=-tau K+E_N,
    ||E_N||Y/tau
       <= [Cosc/2+C9/alpha+Cnl alpha]/N
           +M2[P1 G_p,1(N)+alpha^2 N^-15 P1^2/2],         (4.4)

where G_p,1=Ah,1 alpha N^-6+(Ag,1/2)alpha^2N^-10. In particular the proposed, slightly larger forward constant

    Cerr=Cosc+C9/alpha+Cnl alpha
          +M2 P1(Ah,1 alpha+(Ag,1/2)alpha^2)
          +(M2/2)alpha^2 P1^2                            (4.5)

gives ||E_N||Y<=tau Cerr/N. The proposed powers therefore DO pass the test. Nine, rather than merely unspecified superalgebraic decay, pays the first-order error: (t C9 N^-9)/tau=(C9/alpha)N^-1.

On the requested path

    rho(u)=u t h_N+(u^2t^2/2)g_N+u^2 tau phi, 0<=u<=1,  (4.6)

one has ||rho(u)||Cj<=G_j and ||partial_u rho(u)||Cj<=2G_j. Repeat (4.1)--(4.2) with t replaced by ut and the ordinary amplitude by u^2tau. Then

    O(rho(u))=-u^2 tau K+E(u),
    sup_u ||E(u)||Y<=tau Cerr/N.                         (4.7)

The leakage is u t W_N. It is not O(u^2 tau/N) uniformly as u tends to zero; the precise rejected inequality is preserved in failures/F001_PATH_NORMALIZATION.md. The estimate (4.7) is absolute and makes no monotonicity assertion.

## 5. Complete C6 geometric and strong-conormal budgets

### Uniform strong bounds with a forward definition

Take r6=min(r_A/2,1/(2E_6)). On ||rho||C6<=r6 the finite matrix/product formulas for C,j give uniform ellipticity, uniform W^(3,infinity) bounds and a constant L_col such that

    ||(L_rho-L_sigma)w||H2(W2)
         <=L_col ||rho-sigma||C6 ||w||H4(W2),
    L_rho=div(C grad .)+k^2 j.                            (5.1)

Choose fixed nested COMPLETE fluid collars W0 within W1 within W2 within W3 adjoining Gamma, with positive separations, inside the tubular domain and away from S45. These include every hidden fluid wall chart. Define C4 as the maximum of the finite-chart Dirichlet constants

    ||w||H4(Wi)<=C4(||L_rho w||H2(Wi+1)+||w||H1(O)),
    w|Gamma=0,                                          (5.2)

on the coefficient range just specified. This is a forward constant of ellipticity, W3 coefficient bounds, the fixed charts and their separations. Its finiteness follows from the explicit 9c Part II difference-quotient proof: tangential weak difference quotients control the derivatives with a tangential index; divide the strong equation by its positive normal coefficient to recover the pure normal derivative; repeat through order four, using coefficients through three and forcing through two. Cutoff terms are absorbed into the larger collar and the global H1 norm. This gives a uniform bound on this entire coefficient ball, without compactness of that ball. It applies separately to real and imaginary parts and retains the possibly resonant global inverse.

Using (1.5), the resolvent identity, and the exact equation L_rho(u_rho-u0)=-(L_rho-L0)u0 gives, for example,

    U4=C4 K0 P,
    D4=C4(L_col U4+K0^2 L1 P),
    ||u_rho||H4(W2)<=U4,
    ||u_rho-u0||H4(W1)<=D4 ||rho||C6.                    (5.3)

Increase C4 only by the fixed finite collar-pair comparisons if necessary; the larger homogeneous collar estimate is included in its definition. No unknown H4 norm occurs on the right.

Let a_rho=|F^-T nu| and J_surf=j a_rho. Include in the finite coordinate constants below a closed q-coordinate disk strictly inside |z|<R_* containing the expanded carrier annulus S and the smaller zero disk. Its inverse-coordinate derivatives are those of the already fixed W1 chart. On the reference wall the EXACT transforms are

    nu_new composed Psi=F^-T nu/a_rho,
    q_new composed Psi=a_rho partial_nu u_rho,
    dS_new composed Psi=J_surf dS.                       (5.4)

The scalar q has no surface-area determinant. Matrix derivatives through five on the r6 ball give a bound A5 on multiplication by a_rho on H^(5/2), and L_a for multiplication by a_rho-1 divided by ||rho||C6. Let Tq be the normal-trace H4 to H^(5/2) constant, and E_qemb the H^(5/2) to C1 embedding constant, including all fixed marked chart-coordinate conversions. Then the pre-N constant

    Cq=E_qemb Tq(A5 D4+L_a U4)                           (5.5)

satisfies ||q_new composed Psi-q||C1<=Cq||rho||C6 on the entire wall and all marked coordinate disks. This explicitly pays the C6 requirement. Small weak H1 error alone was not used as a conormal estimate.

### Explicit metric thresholds

Let g0=dist(closure D,partial B)>0 and c44=44/k-max_closureD |x|>0. Choose the reference reach lower bound r_ref and all marked channel radii exactly as in W1/ac6. The following elementary estimate gives a concrete reach debit. If H=H_rho, d1=||DH||infinity, d2=||D^2H||infinity, then

    reach(Psi Gamma)>=r_ref(1-d1)^2/(1+d1+r_ref d2).       (5.6)

Proof: reach at least r_ref implies |nu(y).(z-y)|<=|z-y|^2/(2r_ref) by the disjoint normal balls on either side. With nu'=F_y^-Tnu/a_y, Taylor's formula along the ambient segment gives

    |nu'.(Psi z-Psi y)|
       <=[(1+d1)/r_ref+d2]|z-y|^2/2.

Use |Psi z-Psi y|>=(1-d1)|z-y|. For every distance smaller than the right-hand candidate reach, this quadratic inequality makes the nearest point along each normal unique; every nearest point is normal by the smooth first-order minimum condition. This proves (5.6), including nonlocal pairs. In particular d1<=1/16 and r_ref d2<=1/16 give reach>=25r_ref/32>r_ref/2. This is not a claim of cheapness for microscopic r_ref.

The same global bi-Lipschitz lower bound carries the marked material/fluid tube cores to cores of clearance at least 15/16 of their original clearance. Equivalently a ball of radius c about a marked center maps to a set containing a ball of radius (1-d1)c about its image. Hence every marked channel radius stays above its original half lower bound. The complete tube, not just a boundary curve, is transported. Where the carrier support is separated from a protected feature the ambient map is identically the identity there; else the finite marked tube charts and the same inequality pay its actual metric cost.

For regraphing, fix the normal map of Gamma on |s|<=r_ref/2. Cover this compact set by finitely many smaller convex coordinate sets with reference derivative smallest singular value sigma_geo>0 and variation <=sigma_geo/4. Pairs outside these diagonal neighborhoods have minimum separation d_geo>0. Product differentiation of (1.1),(5.4) gives a fixed C_tube>=1 bounding the C1 perturbation of this normal map by C_tube||rho||C2. Define

    eps_tube=min(sigma_geo/(16C_tube),d_geo/(8C_tube)).    (5.7)

The mean-value estimate on the smaller coordinate sets and the separated-pair estimate outside them prove injectivity with room to spare. The same construction for nearest-normal projection between two path walls uses their combined bound 2C_tube||rho||C2; the factors 16 and 8 pay it. Thus finite regraph coordinates, their inverses and their derivatives exist. One could instead subdivide the path by the paid C2 velocity bound. No smallness of all higher derivatives is required.

### Actual zero charts and support

For each of the finitely many ac6 marked disks, let A_i=DQ_i(0), lambda_i=sigma_min(A_i)>0 and r_i>0 with ||DQ_i-A_i||<=lambda_i/4 on its disk. The unchanged eligibility thresholds are derivative error <lambda_i/8 and value error <lambda_i r_i/16. In the norms already included in Cq set

    eps_zero=min_i{lambda_i/8,lambda_i r_i/16}>0.         (5.8)

For the original W1 q coordinate, also choose a smaller disk |z|<=a/2, disjoint from the carrier support, and put eps_vortex=min(1/8,a/32), including its fixed coordinate conversion in Cq. If the actual pulled q differs by this amount in C1, the map z -> z-Q_new(z) is a contraction on a smaller disk, maps that disk to itself, and has a unique zero. More generally the contraction x -> x-A_i^-1 Q_new(x) has derivative norm <=3/8 and center displacement <r_i/16. The derivative at the resulting zero has smallest singular value >=5lambda_i/8. The zero location is allowed to move. An annular subregion with a fixed nonzero q margin remains around it; no old zero coordinate is asserted to stay a zero.

Let S be a compact, slightly enlarged annulus containing supp chi and supp phi with omega_cut=1 on the smaller support. Set q_min=min_S |q|>0. A change <=q_min/4 on S leaves the actual pulled conormal >=3q_min/4 there. To retain an actual q-coordinate chart on the used disk as well, require its derivative error <1/8 in the original q coordinates. The map z -> Q_new(z) is then injective on a slightly smaller convex disk containing S by the mean-value bound; inverse derivative constants start at 8/7, followed by the usual finite differentiation recursion. These are properties of the NEW actual field. The W1 physical mean-zero condition is used only for the base r in (3.4); a later transported control would need the new density, as discussed in section 9.

### Define delta_geom before N

Let b_B=af be the frozen outer height, F_j^+=max(1,||f||C^j), and retain the original outer rB,delta,v_-,M,Lresp,t0. Define the frozen positive gap reserve

    s_gap_next=g0-delta/2-2e F0^+/v_->0.                 (5.9)

Set delta_geom to the minimum of the following positive numbers (division by max(1,C) is deliberately conservative):

    r6/2,
    1/(16E1), 1/(16 r_ref E2), eps_tube,
    1/(4k E0), c44/(4E0),
    (g0-3delta/4)/(4E0), s_gap_next/(4E0),
    eps_zero/[4 max(1,Cq)],
    eps_vortex/[4 max(1,Cq)],
    1/[32 max(1,Cq)], q_min/[4 max(1,Cq)].               (5.10)

Also include d_prot/(4E0) for every declared disjoint protected-set clearance that is to be preserved. The extension itself was chosen using those clearances. Empty protection lists add no constraint. All terms come from actual reference geometry, matrix derivatives, complete forward inverse/strong collar norms, or frozen strict reserves; none depends on N or on whether an update succeeds. All are positive even if the frozen microscopic body is costly. Throughout ||rho||C6<=delta_geom, the inverse is <=(4/3)M0<=2K_ref, (5.3)--(5.5) hold, all zero-chart tests pass strictly, support is nonzero, reach and tube radii exceed their original half thresholds, and geometric displacement is less than the allocated fractions of every reserve.

The ambient maps are globally invertible by the contraction x=y-H_rho(x), orientation-preserving and smooth. Since their support lies inside B and they fix partial B, they map B to itself. Therefore the complete material, wall, own exterior, and connected shell are their corresponding ambient images. Nestedness, distinction, one-sidedness and topology hold along the ENTIRE path. The support and material remain inside |x|<44/k, and observations are always in actual fluid. This also proves all original geometric predicates, without cutting off hidden portions of the exterior.

## 6. Frozen strict residual reserves and the finite nonempty window

Define theta=(R,V)_R/(e v)>mu from the frozen state, and the following positive slacks:

    s_e=e_*-e,
    s_b=rB/2-||b_B||C6-2e F6^+/v_-,
    s_M=1/16-M t0 e/v_-^2,
    s_L=1/16-Lresp t0 e/v_-^2.

Set a_b=2F6^+/v_-, a_g=2F0^+/v_-, a_M=M t0/v_-^2, a_L=Lresp t0/v_-^2. Use s_gap_next from (5.9), and define an absolute allowed residual change

    d_res=min{e/4, s_e/4, e(theta-mu)/[4(1+mu)],
              s_b/[4max(1,a_b)], s_gap_next/[4max(1,a_g)],
              s_M/[4max(1,a_M)], s_L/[4max(1,a_L)]}>0.    (6.1)

If ||R_newpath-R||X<=d_res, then its norm lies in [3e/4,e+d_res] inside (0,e_*), and, since V is FIXED,

    angle(R_newpath,V)>=(e theta-d_res)/(e+d_res)>mu.      (6.2)

The inequality follows by bounding the numerator error by v d_res and the denominator by v(e+d_res). Every next-use reserve depending on e loses at most one quarter of its frozen slack. The gap-dependent reserve loses at most another quarter from (5.10). The norm bounds on V, the outer weak inverse, outer field/conormal bounds and outer height are unchanged. These checks prove ALL FIVE original ac6 predicates with the SAME constants. The optical sufficient inequality remains below 5/8 on the path because e_path<=5e/4 and its initial value is at most 1/2. Endpoint decrease will improve it further.

Choose before N

    tau_elig=d_res/(2e),
    tau_cap=min(1/4,tau_elig),
    Cgeom=Ah,6 alpha+(Ag,6/2)alpha^2+alpha^2 P6.          (6.3)

For N>=1, G6(N)<=Cgeom/N. Now the explicit finite selector is

    N_* = 1+ceil max{N0,1,128Cerr/e,
                      2Cgeom/delta_geom,
                      (alpha^2/tau_cap)^(1/15)},
    t_*=alpha N_*^-7,  tau_*=alpha^2 N_*^-15.            (6.4)

Every entry is a finite already-defined number. Hence N_* is a finite positive integer and 0<tau_*<tau_cap<=1/4. The window contains every integer larger than the finite maximum in (6.4); it is not a selector for the first unexplained successful update. No lower bound on m_N, monotonicity of m_N or inverse frequency law is used. Also t_*N_*^3=alpha N_*^-4<=1. The whole path has C6 norm <delta_geom/2, so all graph-ball and strong estimates used in sections 1--5 apply, including the intermediate straight segments in (4.2). Its error in (4.7) is <tau_*e/128.

Using (0.2),(4.7), uniformly for 0<=u<=1,

    ||R(u)-R||X <= u^2 tau_*||K||X+tau_*e/128
                 <=(49/32)e tau_*
                 <=(49/64)d_res<d_res.                 (6.5)

Thus section 5 and ALL the eligibility tests in (6.1)--(6.2) hold on the entire ACTUAL path (4.6). This pays the angle at fixed V and the microscopic inner inverse explicitly. It does not claim the path residual is monotone.

## 7. Actual endpoint and the ordinary r=0 branch

For r!=0 define D_new=Psi_rho(1)(D). Its field is by definition the unique complete own-exterior solution with the original p, as identified by (1.5); it is not a continued old field or a retuned source model. Equations (4.4),(6.4) give

    ||R_new-(R+tau_*K)||X<=tau_*e/128.                   (7.1)

Writing R+tau K=(1-tau)R+tau T+tau(R+K-T), (0.1) yields

    ||R_new||X<=(1-tau_*)e+tau_*e/2+4tau_*e/128
              =(1-15tau_*/32)e.                         (7.2)

The reverse triangle inequality and (0.2) give

    ||R_new||X>=e-tau_*(195e/128)-tau_*e/128
              =(1-49tau_*/32)e>0.                       (7.3)

At tau<=1/4 the lower factor is at least 79/128. Thus there is a strictly positive finite decrease, with the proposed constants unchanged, in the complete original X. Endpoint optical occupancy does not increase since B,m_B,W_B are fixed and the residual norm decreases.

If r=0, omit the tensor, carriers, compensator, N and t. Construct the same fixed geometric/weak/strong budgets using the W1 supported phi and nonzero annulus, and let

    tau_*=(1/2)min{1/4, d_res/(2e),
                  delta_geom/[2max(1,P6)],
                  e/[64max(1,M2 P1^2)]}>0,
    rho(u)=u tau_* phi.                                 (7.4)

Every number is finite and positive. No division by a possibly zero profile norm is made. By (1.6),

    ||O(u tau_*phi)-u tau_*DO(0)phi||Y
                     <=(M2/2)u^2 tau_*^2 P1^2
                     <=tau_*e/128.                      (7.5)

Thus ||R(u)-R||X<=(49/32)e tau_*<d_res; geometry and all five tests hold just as before. At u=1, (7.1)--(7.3) follow with K=Obs E(q phi). If P1 or P6 is zero the formula remains meaningful; in fact phi=0 and r=0 together would contradict the lower bound (0.2), but that contradiction is not needed to define (7.4). There is no manufactured high-frequency background on this branch.

## 8. All fixed-order actual costs and their reproducible definition

The finite numbers in this section are additional recorded costs, not new smallness conditions on N_*. For r!=0 use G_j in (4.3); for r=0 use G_j=tau_*P_j. In both cases all orders refer to the SAME chosen graph/path. The following defines a complete cost ledger by finite recursions.

1. **Graph and ambient path.** ||rho(u)||Cj<=G_j, integral_0^1||partial_u rho(u)||Cj du<=2G_j. Thus ambient displacement <=E_jG_j and integrated ambient velocity <=2E_jG_j. Every E_j contains the actual fixed collar width and all Fermi/cutoff derivatives; no h-uniform bound is asserted.
2. **Inverse map.** Put d=E1G1<1/16. ||D Psi^-1||<=1/(1-d), ||Psi^-1-I||C0<=E0G0 and ||D Psi^-1-I||<=d/(1-d). For j>=2 differentiate Psi composed Xi=I, move the one-block term F composed Xi times D^jXi to the left, and bound the remaining terms:

       I_j<=(1-d)^-1 sum_{partitions pi of {1,...,j}, |pi|>=2}
                    (E_|pi| G_|pi|) product_{Q in pi} I_|Q|.  (8.1)

   The orders on the right are smaller than j. I_1=(1-d)^-1. For j=0 use the displacement identity. Differentiate the same identity in u, or use partial_u Xi=-(D Psi composed Xi)^-1(partial_u H composed Xi), and finite product/chain sums give the corresponding integrated path costs. Identity derivatives are treated separately at order one; no artificial C0 norm of the identity on all space is used.
3. **Normals, surface measure and metrics.** Use the exact rational/square-root functions F^-Tnu/a, j a, (j a)^-1 and the induced tangent metric. Their derivatives through j are finite product sums in E_iG_i, i<=j+1, the reference normal derivatives and (1-d)^-1. This supplies bounds for their changes and integrated velocities. Their zeroth-order area bounds are

       (1-d)^3/(1+d) <= J_surf <= (1+d)^3/(1-d).          (8.2)

   The normal factor lies between 1/(1+d) and 1/(1-d). The material-outward sign is fixed by orientation-preserving ambient transport. All physical area effects, including the reciprocal density needed for control transport, are thus paid.
4. **Reach, channels and regraph.** Reach is at least 25r_ref/32, marked channel clearances at least 15/16 their reference lower bounds. The actual gap is at least g0-E0G0. Section 5's finite projection charts bound regraph derivatives by applying (8.1) to the coordinate inverse, with the recorded positive singular value and separated-pair margins. All are finite for each j. Complete isotopy, not a graph restricted to one visible wall piece, supplies topology.
5. **Full weak and strong fields.** The complete inner weak inverse is <=(4/3)M0<=2K_ref; the pair bound is max(2K_ref,K_B), with B's own fixed norm. The actual H1 difference is <=K0^2 L1P G1. The complete H4 collar difference is <=D4G6 and actual scalar conormal C1 difference <=CqG6. For every higher fixed integer s>=4 compute the W^(s-1,infinity) coefficient bounds from E_iG_i, i<=s, via derivatives of det and inverse, and use the same finite difference-quotient induction as (5.2) with forcing in H^(s-2). Denote its resulting constant by C_s(atlas,separations,k,ellipticity,coefficient_bounds). This constant is formed from finite Cauchy/Leibniz sums and inverse lower ellipticity, not from the norm of a successful solution. First apply it to the homogeneous equation to bound U_s=C_s K0P on the larger collar. Next use

       L_rho(u_rho-u0)=-(L_rho-L0)u0

   and the finite product estimate H^s to H^(s-2), whose coefficient difference is an explicitly differentiated polynomial in E_iG_i, to bound the strong difference on a smaller collar. The H1 difference above supplies the global term. The scalar formula (5.4), normal trace and embedding with s=j+4 pay q in C^j. The equation A(rho) partial_u u=-DA(rho)[partial_u rho]u, with its coefficient derivatives and zero inner trace, gives path-length costs by the same induction and the bound 2G_i. Each fixed j therefore has finite actual material-field/conormal and path costs, including all microscopic factors. High-order constants are allowed to depend on the already finite G_i; they are not claimed uniform as N grows.
6. **Zeros and support.** The value/derivative errors are <=CqG6<eps_zero/8 under the conservative choices above. The marked derivative singular value remains >=5lambda_i/8 and the associated zeros stay in their original smaller disks. On S the actual pulled |q_new|>=3q_min/4. The q-coordinate inverse is bounded at first order as in section 5; higher derivatives follow by differentiating Q composed Q^-1=I using (8.1)'s partition recursion. Physical density and its reciprocal are bounded by (8.2) and the fixed chart derivatives. This supplies the actual new nonzero support chart, not a prescribed old conormal.
7. **Eligibility reserves.** The next outer-coordinate reserve loses at most s_b/4; each response reserve loses at most its own s_M/4 or s_L/4; the next gap reserve loses at most s_gap_next/2. Residual positivity, e_* and angle have the strict quantitative bounds in (6.1)--(6.2); V and all outer quantities are unchanged. Every remaining margin is a stated positive number.

The reference value K_ref may be bounded using affc by C_design[1+2/(k g_K t_h^2)], t_h=h^3 exp(-mu_ch/h), with ALL complement and lift factors included. The fixed positive h and its rounded C-infinity geometry remain in E_j, C_s, q_min and the source/kernel norms. Nothing here erases C_Q,beta,Bhat in (0.3) or claims that e Bhat is cheap. Their price is paid by increasing the finite N_* and reducing the positive tau_*.

## 9. Repeatability boundary and scope limitations

The endpoint belongs to the same marked five-test eligible class, with a smooth complete actual field, a nearby actual transverse zero and a nonzero support annulus. This proves a finite step and its finite costs. It does not give the SAME effective K at the endpoint: E_D, Lambda_D, q_D, chart densities and the residual target have changed. B, V, m_B and W_B stay fixed. New local kernel, inverse, propagation and control prices must be rebuilt at that actual endpoint before another W1-type consumer can be used. A transported mean-zero profile would have to include the ratio of the old and new physical densities; merely copying r as a scalar need not preserve its new mean.

This construction alone supplies no uniform cross-step bound for C_Q, beta, Bhat, q_min^-1, the full inverse, phase constants or tau_*. Formula (6.4) is a positive step for THIS instance, with no numerical lower bound evaluated. It supplies neither divergent total progress sum tau_n nor summable total geometric cost. The post-step optical bound remains a sufficient reserve, but cannot by itself control those prices.

For a fixed alpha and this fixed carrier family,

    G_j=O(N^(j-7))+O(N^(j-11))+O(N^-15).                 (9.1)

Thus orders through six tend to zero as N increases. At j=7 the first upper bound is constant, and at j>7 it can grow. No claim of smallness or summability at j>=7 follows from taking N large. Each finite-N endpoint is C-infinity because all input functions and its ambient map are smooth; this fact is distinct from existence of a C-infinity limit of an iterated sequence. N37's superalgebraic t_N was useful for every-fixed-order convergence but supplied no chosen finite useful amplitude; the present polynomial choice serves a different finite purpose.

One may also see a real normalized cost obstruction for this construction, rather than merely an upper bound: with ||h_N||L2>=c_h>0, the other two height terms have L2 norm/t bounded by O(alpha N^-4)+O(alpha N^-8). For all sufficiently large N, ||rho(1)||L2>=c_h t/2, so ||rho(1)||L2/tau>=c_h N^8/(2alpha). The finite thresholds are obtained by making each of those two explicit terms <=c_h/4; they are not required for W2 success. This concerns these carriers and does not refute every possible controller.

The first open subsequent arrow is exactly: **the newly solved endpoint admits renewed quantitative controls with cross-step progress and all geometric costs compatible along a repeated trajectory.** W3, a C-infinity limiting process, an exact equal-FF4 pair, the original CB conjecture, old Xi/T_QN, and old-state P remain unresolved. No native/Lean or new independent-audit claim is made.

## 10. Local finite theorem, proof status and reproduction

### Statement

Under the explicit frozen W1 mathematical input and the exact historical forward/finite-test interfaces in section 0, the same fixed smooth balanced pair has an actual finite realization at the SAME state. If r!=0, the forward selector (6.4), with alpha=1/2, gives finite N_*, t_*>0, tau_*>0 and the SINGLE real path (4.6). If r=0, (7.4) gives the ordinary path. Both solve the complete original-plane problems, keep B fixed, preserve all five original eligibility tests and the geometry/conormal/zero/support requirements on the whole path, satisfy (7.1)--(7.3), and have every fixed-order cost given in section 8. The original endpoint constants are unchanged. The repeatability boundary is section 9.

### Proof

Sections 1--3 supply the complete inverse, original strong norm and full negative-phase calculation. Section 4 pays all nonlinear and mixed terms for general t. Sections 5--6 give pre-N positive geometric and eligibility thresholds and prove the window nonempty by an explicit finite maximum. Section 7 proves both branches and the actual two-sided endpoint estimate. Sections 8--9 establish the required cost and repeatability conclusions. There is no identified open mathematical implication within this conditional finite theorem in the author's reconstruction. Independent W2 review remains the coordinator's separate gate.

### Reproducibility

Read the exact sources and intervals in READ_SCOPE.md and DEPENDENCIES.json; fix the W1 state and pair without reselection; perform the finite forward definitions in their displayed order; choose N_* or tau_* only at (6.4) or (7.4). The selectors are symbolic finite existence formulas for a non-numerically specified witness, not CERTIFIED_NUMERIC. Check (3.7),(3.9)--(3.13), the general-t inequality (4.1), and every row of PARAMETER_WINDOW.md. The arithmetic script checks rational factors and exponents only; it is not proof verification. The target below is the complete original MATHEMATICAL_TARGET.md, preserved without shortening. Its proposal/status wording is source text, not an assertion of native completion.


# Final target theorem: original complete input

## statement

# W2 候选定理：自由幅度、有限频率与同一实际端点

STATUS = PROPOSAL_NOT_NATIVE_VERIFIED
本文件提供待严格推导、反检验和审查的路线。继承 W1 的公开独立 correct，但不把其受阻的 native 工作流视为已完成。不得把本文件的公式直接登记为新事实。

## 0. 精确问题和当前量词

固定 W1 单次新联合初始化见证 D⊂⊂B，原 k>0,d，p=exp(ik d·x) 且系数一。固定 W1 的实际状态和同一对实光滑 (φ,r)，以及它们全部已付的有限阶价格。其支撑在本实例非零 q_D 图册内，r 对真实 dS 严格零均值。

记
\[
R=\operatorname{Obs}(U_B-U_D),\quad e=\|R\|_X>0,\quad
T=eV/(2\|V\|_X),
\]
\[
K=\mathcal K_D(\varphi,r)
=\operatorname{Obs}[E_D^+(q_D\varphi)+(i/4)E_D^+(r/\overline q_D)].
\]
输入是 \(\|T\|_X=e/2\)、\(\|R+K-T\|_X\le3e/128\)，以及 W1 五项资格和完整正余量。

原空间
\[
X=H^2(\{50/k<|x|<52/k\})\oplus H^2(S^2),\quad
Y_+=H^2(\{46/k<|x|<54/k\})\oplus H^2(S^2).
\]
球面分量完整 FF4，物理面积和范数严格沿用 W1。所有材料起点在 |x|<44/k。

W1 的 n,h 和控制见证是有限存在性选择，未给数值几何。本轮 N_*、τ_* 也是由这个实例的前向常数定义的有限公式；无具体数值计算不得称 CERTIFIED_NUMERIC。

## 1. 先解决两个容易偷换的接口

### 1.1 范数

N37 原 X 是固定复观察集上的 sup 范数；它不等于本轮 X/Y+。必须从 N37 完整物理核重建对应估计，或证明带实际常数的合法有界桥接。

优先直接使用 X/Y+ 值的完整 Poisson/FF4 核。对观察空间变量和球面角变量取至二阶导数，保留整个角球及整个体环带。源变量上构造有界 C^8 测试族以消费 N37 二阶计算，并构造有限 C^9 族以作九次非驻相积分分部。可以使用 Bochner 积分或先逐导数估计再积分；每个空间、常数和观察间距须给出。不能从弱远场小量免费恢复近场或强范数。

目标是以下一般 t 估计在 Y+ 成立，从而可限制到 X。若只能在 X 证明，要明确重写后续 Y+ 范围，不宣称未付强范数。

### 1.2 实际完整形变映射

令
\[
\mathscr O(\rho)=\operatorname{Obs}(U_{D_\rho}-U_D)
\]
为同一完整材料的真实法向图响应；外壁 B 不动。用整个截断自身外域、完整球面 DtN、原固定入射负载建立其在一个明确 C^1 图球中的解析性。完整逆包括全部隐藏流体、微通道和共振。

除了零点处 Taylor 常数，还须给稍小图球内的统一二阶导数上界 M_2，用于普通控制和振荡控制的混合项。由完整弱算子 Neumann 半径、真实 trace/观察界取得；不能用零点 Hessian 的单一界代替整个图球上的界。

一个可核对的候选前向公式如下。若同一缩小图球中完整算子满足 \(\|A(\rho)^{-1}\|\le2M_0\)、一二阶系数导数界为 L_1,L_2，固定完整观察图范数为 C_obs、原负载范数为 P，则可取
\[
M_2=C_{\rm obs}P[2(2M_0)^3L_1^2+(2M_0)^2L_2].
\]
须从完整逆的二阶导数公式证明其作用空间及适用图球；观察面处于变形支撑外，观察图因此固定。该表达保留全部度量、质量及原入射负载，不以无限维球的紧致性论证统一界。

## 2. 同一组载波、总补偿和正确符号

先处理 r≠0。完整消费 N37 修复证明的环带张量、实幅值及有限相位分解。选择负号 U_D 响应，以使残差 U_B-U_D 的变化为 +K。固定这一组载波和包络，不能随 N 重新选择函数族而不支付其半范数。

写
\[
h_N=\sum_j a_j^-\cos(N\vartheta_j),\quad
g_N=Hh_N^2+2h_N\operatorname{Re}\frac{\Lambda_D(q_Dh_N)}{q_D},
\]
所有除法仅在非零 q 的实际支撑邻域内形成，再按原构造零延拓。g_N 是总 h_N 的完整补偿，保留每个交叉载波和完整出射 DtN。

\[
W_N=D\mathscr O(0)h_N=-\operatorname{Obs}E_D^+(q_Dh_N),
\quad
Z_N=D\mathscr O(0)g_N+D^2\mathscr O(0)[h_N,h_N].
\]

在本轮空间重新证明固定前向常数下
\[
\|W_N\|_{Y_+}\le C_9N^{-9},\qquad
\|NZ_N+(i/2)\operatorname{Obs}E_D^+(r/\overline q_D)\|_{Y_+}
\le C_{\rm osc}/N,
\]
以及每个固定 j 的
\[
\|h_N\|_{C^j}\le A_{h,j}N^j,\qquad
\|g_N\|_{C^j}\le A_{g,j}N^{j+3}.
\]
C_9 只需要一个有限阶输入；本轮不需要 m_N 的正下界、单调性或未知逆函数 N(m_N)。

N37 对一般 t 的完整余项给出候选界
\[
\|\operatorname{Rem}(N,t)\|_{Y_+}
\le C[t^3N^5+t^4N^8+(tN+t^2N^4)^3].
\]
在 tN^3≤1 且图球条件满足时，归并为 C_nl t^3N^5。必须核对从历史观察空间转到本轮空间后此界仍成立及其常数；不得只引用已选 t_N 的极限式。

## 3. 自由幅度与单个实际图

固定正 α≤1，例如在既有规范化下取 α=1/2，再选 N。它不同于 ac6 已执行的外壁步长 a，不能混用记号。

令
\[
t=\alpha N^{-7},\qquad \tau=t^2/N=\alpha^2N^{-15},
\quad
\rho_p=t h_N+(t^2/2)g_N,\quad
\rho=\rho_p+\tau\varphi.
\]
这是一个真实实值法向图，不是两个物理响应之差。全部项使用起点同一个实际 q_D、Λ_D 和支撑。

完整解析映射给出的混合估计应为
\[
\|\mathscr O(\rho_p+\tau\varphi)-\mathscr O(\rho_p)
-\tau D\mathscr O(0)\varphi\|_{Y_+}
\le M_2\tau(P_1G_{p,1}+\tau P_1^2/2),
\]
其中 \(P_j=\|\varphi\|_{C^j}\)，
\[
G_{p,1}=A_{h,1}\alpha N^{-6}
+\tfrac12 A_{g,1}\alpha^2N^{-10}.
\]
若精确 Taylor 约定产生不同有限系数，应据实调整并重新支付。

由于 \(D\mathscr O(0)\varphi=-\operatorname{Obs}E_D^+(q_D\varphi)\)，总响应应满足
\[
\mathscr O(\rho)=-\tau K+\mathcal E_{N,\alpha}.
\]
核对所有号：目标在 U_D 增量中为 -τK，在残差中为 +τK。

待证明的可用总误差是
\[
\frac{\|\mathcal E_{N,\alpha}\|_{Y_+}}{\tau}
\le
\frac{C_{\rm osc}+C_9/\alpha+C_{\rm nl}\alpha}{N}
+M_2(P_1G_{p,1}+\alpha^2N^{-15}P_1^2/2).
\]
对 N≥1，可用前向定义的
\[
C_{\rm err}(\alpha)=C_{\rm osc}+C_9/\alpha+C_{\rm nl}\alpha
+M_2P_1(A_{h,1}\alpha+\tfrac12A_{g,1}\alpha^2)
+\tfrac12M_2\alpha^2P_1^2
\]
把右侧上界为 C_err/N。各常数在选择 N 前已定义，允许严重依赖本实例、r、φ；不得定义成“成功控制的最小价格”。

这个选择的意义是：在固定有限 C^6 精度下，泄漏、非线性和几何误差同时具有可处理的幂次；不再把实际步幅绑定到可能超代数小且没有下界的 m_N。

## 4. 完整几何预算先定，再选择有限 N_*

从冻结实例的严格余量前向构造 δ_geom>0 和 τ_elig>0。至少支付：

- 全壁图扩张、Jacobian、法向、真实面积、逆映射和重图；
- 材料、完整边界和自身外域的连通性；嵌套、连通壳域、原拓扑；
- 与固定 B 的正间距、支撑到其它壁片/通道口/保护区域的实际距离、reach 和微几何半径；
- 完整内外弱逆的合法邻域及强 collar 估计，绝不以外壁逆替代内壁逆；
- 实际 q_D 的值/一阶导数拉回控制，原横截零的邻近持续性和非零支撑环带；不能把原零点坐标硬指定不变；
- W1 的五项资格，尤其残差正性、e_*、角度和余量在路径上的保持；
- 全部原物理字段与完整 FF4，保持同一单位平面波。

可将这些条件归结为实际图 C^6 上界和 τ 上界，但必须给产生 δ_geom、τ_elig 的完整正阈值列表及其来源。不能仅说“连续所以小一点”而省略内逆/微几何价格。

\[
G_j(N)=A_{h,j}\alpha N^{j-7}
+\tfrac12A_{g,j}\alpha^2N^{j-11}
+\alpha^2P_jN^{-15}.
\]
因此 N≥1 时
\[
G_6(N)\le C_{\rm geom}(\alpha)/N,\quad
C_{\rm geom}=A_{h,6}\alpha+\tfrac12A_{g,6}\alpha^2+\alpha^2P_6.
\]

在有限载波/核估计的起始门槛 N_0 及实际图球门槛纳入后，候选选择形式为
\[
N_*=1+\left\lceil\max\left\{
N_0,1,\frac{128C_{\rm err}}e,
\frac{2C_{\rm geom}}{\delta_{\rm geom}},
\left(\frac{\alpha^2}{\tau_{\rm cap}}\right)^{1/15}
\right\}\right\rceil ,
\quad
\tau_{\rm cap}\le\min(1/4,\tau_{\rm elig}).
\]
若某一额外资格给出另一幂次门槛，应加入同一有限 max，并证明交集非空。所有阈值都来自已固定状态，不依赖尚未证明成功的 N_*。

此处允许符号前向常数，不允许把“首次发现实际更新成功的 N”当作唯一未解释的选择器。N_* 必须由已付不等式保证成功。

## 5. 全路径和真实端点

使用同一原壁图
\[
\rho(u)=u t h_N+\frac{u^2t^2}{2}g_N+u^2\tau\varphi,
\qquad 0\le u\le1.
\]
各项绝对范数受 G_j(N) 控制。整个材料由同一个合法 ambient isotopy 运送；必须验证全路径图球、逆、间距及实际 conormal 资格。

不要求、也不得从端点结论推出残差全程单调。u tW_N 和 u²τ 主项尺度不同。应直接估计全路径绝对残差变化及角度，再消费起点严格余量。

端点
\[
R_{\rm new}=R-\mathscr O(\rho)=R+\tau K-\mathcal E_{N,\alpha}.
\]
若 \(\|\mathcal E\|_X\le\tau e/128\)，则 W1 输入给
\[
\|R_{\rm new}\|_X
\le(1-\tau)e+\tau e/2+3\tau e/128+\tau e/128
=(1-15\tau/32)e.
\]
而 \(\|K\|_X\le195e/128\) 给
\[
\|R_{\rm new}\|_X\ge(1-49\tau/32)e>0
\quad (0<\tau\le1/4).
\]
这是原始完整 X 中的实际下降，并保留正残差；不构造精确同远场对。

外壁 B 固定，因此其 V、m_B、W_B 不变；端点 e 下降将保留光学占据充分不等式。新内壁的 q 图册、完整逆和控制价格仍须在更新后正确解释，不能据此自动重复同一个 K_D。

## 6. r=0 的普通分支

若 W1 选出的 r 为零，不施加无用的高频背景。令 ρ(u)=uτφ，使用同一完整解析图球与真实几何预算，证明
\[
\|\mathscr O(\tau\varphi)-\tau D\mathscr O(0)\varphi\|_{Y_+}
\le M_2\tau^2P_1^2/2.
\]
前向选定一个正 τ≤1/4，同时满足上述误差≤τe/128、τP_6≤δ_geom/2 和全部 τ_elig 条件。给明确有限 min 公式，处理零范数而不除零。其余端点与范围结论相同。

## 7. 有限费用与 W3 边界审计必须一起交付

输出对同一实际图/路径的完整费用表，包括每个固定 j 的 G_j、实际弱逆/强 conormal、法向面积和重图、零与支撑环带的剩余余量。保留 C_Q、β、Bhat、q 最小值、完整内逆及 α,N_* 的实际依赖。

这个多项式选择只保证约定有限阶（例如 C^6）在 N 增大时变小。j≥7 的 G_j 不普遍趋零；有限 N 下每阶都有限，不等于所有阶同时可求和。原题要求的 C∞ 极限没有因此获得。

同时分析下面一条首个后续箭头：
“这一次真实更新能否在同一可重复类别中得到下一步的定量控制，且跨步残差衰减和全部几何费用相容？”

必须分别回答：
1. 哪些资格在端点保持，哪些常数需重建；
2. 是否有下一步方向/价格的控制，还是只有本次固定数据的有限性；
3. τ_* 是否只有本实例下界；是否知道沿可能轨道的总推进量或费用可求和；
4. 为什么不能把 G_j 的有限性或当前正 τ_* 当成无限迭代证书。

本轮主成功是同一冻结起点上的有限真实更新及其完整费用。没有跨步统一性时，标 W2_FINITE_STEP_PROVED、W3_OPEN，不写“一般反例已接近完成”，不声称旧 Xi 或 T_QN 有进展。

## 8. 研究失败时必须定位什么

先检验上面范数桥接、统一 Hessian、有限 N 幂次以及全路径资格。如果其中一条不成立，给具体反例/缺失假设/量词冲突；保留已证明部分并尝试本实例内的有依据修订。

只得到沿 N37 原序列的某个正下降步，可登记为较窄子结论，但不能因此将本轮显式有限窗口与费用目标标完成。推导后仍无法闭合，则提交精确第一缺口及已检验的选参表，不以运行时长或文档数代替数学判断。


## proof

The complete author proof is sections 0--10 above, with the conditional historical dependency boundary and evidence status stated there. It establishes the finite window, actual whole path, endpoint bounds and costs for this frozen instance; it makes no W3 or native-verification claim.
