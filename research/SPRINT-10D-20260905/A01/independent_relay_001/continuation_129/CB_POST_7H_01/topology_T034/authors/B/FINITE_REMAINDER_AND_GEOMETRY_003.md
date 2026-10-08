# Uniform finite remainder and strong geometry on J034/v1

AUTHOR_RESEARCH. This is a cost estimate for exactly the real-direction interface in A/INTERFACE_001, FULL read after M explicitly shared it. M001_COMPLETE_RADIAL_PHASE_SCREEN was also FULL read. No other current peer work was read. The source-annihilator proposal is NOT a premise. The estimate is conditional on the ACTUAL value of a(h), with no inserted positive gain constant. It supports but does not establish a new favorable-response mechanism.

## 1. One path, physical scaling, and geometric witness

Let eta_j=k h_j be any specified smooth real normal direction from A's interface, and

    N_j=||eta_j||_C^{6,1/2}(S2),  N=N1+N2.

The wall pullback is the fixed ellipsoid parametrization y=L_j omega. The C^{6,1/2} norm here includes the supremum and first two round-sphere covariant derivatives; switching an equivalent atlas norm requires its explicit norm-comparison constant. For N=0 the response is zero and no descent is asserted.

Use the STRAIGHT normal graph on each full wall,

    F_j,s(y)=y+s eta_j(y)nu_j(y),

extended to the fluid by the following fixed ambient construction. This path has exactly the requested initial real normal velocity. It is not the confocal-level path for positive s. At later s its velocity has both normal and tangential components relative to the moved wall; those are included in the pullback PDE below, not discarded.

The normalized spheroid semiaxes are (3/2,3/2,5/2) and (4sqrt(2),4sqrt(2),6). Their reaches are respectively

    r1=9/10,  r2=16/3.

For these convex ellipsoids this is the smallest principal radius, attained at the poles; the normal chord characterization also gives the global reach. The safe separating gap is gamma0=4sqrt(2)-5/2, since D1 lies in the radius-5/2 ball and D2 contains the radius-4sqrt(2) ball. The ball B_1(4 e3) lies strictly inside D2 minus closure(D1), with an additional positive margin. These are lower bounds, not a claim that gamma0 is the exact closest-wall distance.

Choose a signed normal collar of width rho=1/5 around each wall; these collars are disjoint. Let pi_j(y) be nearest projection, t_j(y) signed distance, and

    chi(z)=exp[-z^2/(1-z^2)] for |z|<1, and 0 otherwise,
    V_j(y)=chi(t_j(y)/rho) eta_j(pi_j(y)) nu_j(pi_j(y)).

Set V_j=0 outside its collar. Then F_j,s=Id+sV_j on all space, preserving the straight graph on the wall. All V_j are supported inside normalized radius 7, hence inside the permitted fixed sphere10. The elementary derivative bound |chi'|<=8/e<3 follows by setting u=(1-z^2)^-1 and maximizing 2u^2 exp(1-u).

The largest base curvature is 10/9, so ||Dpi||<=9/7 on the collars. Since the smallest semiaxis is3/2, the round-to-surface gradient factor is at most2/3. Consequently

    ||V_j||_infinity<=N_j,
    D_j:=||DV_j||_infinity <= [15+10/7+6/7]N_j <18N_j.

Here D_j is also available as its exact supremum, which is usually sharper. Write Z_j=||D^2 V_j||_infinity, another exact analytic geometric quantity computed from the displayed fixed collar formula and the same eta_j. It is finite and bounded linearly by ||eta_j||_C2; no field norm is used to infer it.

If sD_j<=1/2, the ambient map is a global bi-Lipschitz diffeomorphism: |F(x)-F(y)|>=(1-sD_j)|x-y|, and properness follows from compact support. Its image preserves each material, full boundary, exterior connectivity and SC topology. If sN<=1/4, the two images remain strictly nested with gap at least gamma0-sN, and B_(3/4)(4e3) still gives a protected non-diagonal witness. The inward/outward distance estimates follow from the global inverse as well as the displacement bound; they do not presume radial monotonicity of the new wall.

There is also an explicit finite reach lower bound. For a C^{1,1} diffeomorphism F with lower Lipschitz constant l and derivative norm L, Taylor's theorem and the normal chord inequality imply

    reach(F Gamma) >= l^2/[L/reach(Gamma)+Lip(DF)].

Indeed n'_x DF_x annihilates every old tangent, so its pairing with an old chord is bounded by L times the old normal chord bound; the Taylor error contributes Lip(DF)|chord|^2/2. Dividing by the square of the new chord and using the normal-chord characterization proves the inequality. Here it gives

    reach(Gamma_j,s)>= (1-sD_j)^2/[(1+sD_j)/r_j+sZ_j].

Thus sD_j<=1/2 and sZ_j<=1/(2r_j) give reach>=r_j/8. The strong geometry allowance used below is

    s_geom=min{1/(4N), 1/(2D1),1/(2D2),
                         1/(2r1 Z1),1/(2r2 Z2)},

with a zero-denominator bound interpreted as infinity. This is an explicit same-direction allowance. Physical gap/reach/witness radii are the stated normalized values divided by k; support radius is at most7/k. The dimensionless step parameter is not rescaled. A smooth eta gives smooth legal materials throughout; a bounded C^{6,1/2} norm alone is not falsely called a uniform C-infinity bound.

## 2. Exact full radial resolvent used for the finite PDE estimate

Choose one common enclosing confocal surface xi=b=9/2 (maximum radius9). Both collar extensions are identity near it. Let Omega_j={a_j<xi<b}. On its outer wall impose the COMPLETE outgoing DtN for the scattered field; equivalently, for the total field use the actual fixed right side (partial_nu-Lambda_b)p. Since the deformation is identity there, this right side is constant along s. It is never replaced by zero.

Let V_j^0 be H1(Omega_j) with zero inner trace. In full spheroidal coordinates use the equivalent Hilbert norm

    ||u||_Vj^2=c sum_nm integral_aj^b
            [P(xi)|u_nm'|^2+(lambda_nm+1+m^2/P(xi))|u_nm|^2] dxi.

The sum has every n>=|m|. The exact normalized Helmholtz weak form is diagonal at s=0:

    A_j,0(u,v)=c sum_nm {integral [P u' conj(v')
               +(lambda_nm+m^2/P-c^2 xi^2)u conj(v)]dxi
               -P(b)H_nm'(b)/H_nm(b) u(b)conj(v(b))}.

It includes every outgoing radial mode and every shell resonance; no Dirichlet spectral denominator has been discarded. The full standard Euclidean H1 norm obeys

    ||u||_H1(Omega_j)^2 <=81 ||u||_Vj^2.

To check it, the gradient form equals c times the separated expression with lambda_nm replaced by the angular Laplacian eigenform (subtract c^2 t^2); the volume mass is c^3(xi^2-t^2)|u|^2. The V norm adds c(c^2t^2+1)|u|^2 to the gradient. Their ratio is bounded by c^2b^2=81. Conversely a fixed explicit bound such as max(1,(c^2+1)/(c^2(a_j^2-1))) gives the opposite norm comparison.

This inverse is specified by complete radial kernels, not an unspecified matching inverse. For each n,m, let l_j,nm solve the homogeneous radial equation with l(a_j)=0 and P(a_j)l'(a_j)=1. Then

    l_j,nm(xi)=[H_nm(a_j)conj(H_nm(xi))
                  -conj(H_nm(a_j))H_nm(xi)]/(-2ic),
    G_j,nm(xi,zeta)=l_j,nm(min(xi,zeta))H_nm(max(xi,zeta))/H_nm(a_j).

The derivative jump is -1 for -partial_xi(P partial_xi)+lambda_nm+m^2/P-c^2xi^2, and the outer logarithmic derivative is precisely H'/H. This is the full Green kernel, including its action on weak source/trace functionals. Let

    M_j=||A_j,0^-1||_(Vj* -> Vj).

Equivalently, M_j is the supremum over ALL n,m of the induced radial energy norms of these kernels; normalization factors c are inherited from the displayed form/norm. Thus M_j is an exact analytic quantity determined by known ODEs on the specified pair. Sampling finitely many modes would not compute it.

Finiteness does not require a nonresonant bounded shell. Enlarge to an enclosing sphere10 and use its full spherical outgoing DtN. The coercive-shift/Fredholm argument, imaginary flux, Rellich expansion and unique continuation reconstructed in T025/PROOF_A section1 apply also to weak volume forcing. A bounded functional on V_j^0 acts on the larger H1 space by restriction to Omega_j. Its unique outgoing solution has homogeneous equation outside xi=b and hence exactly the prolate outer DtN there. This proves existence, uniqueness and boundedness of the displayed prolate-shell inverse; angular diagonalization identifies it with the kernels above. No eigenvalue simplicity or low-mode truncation enters.

For the outer trace-to-farfield map K, put t_nm=4pi c/H_nm(b). If e_j,nm is the exact norm of endpoint evaluation u_nm->u_nm(b) in the radial energy space used above (including its c factor), then

    K_j=||K:V_j^0->L2(S2)||=sup_nm |t_nm|e_j,nm <infinity.

Each e_j,nm^2 is the boundary value of the positive Riesz Green kernel for the radial energy norm; it involves the same fixed interval and no physical control inverse. The all-mode supremum and the outgoing factors ensure the exact complete farfield, not an outer monopole approximation.

The actual initial total-field size is also explicit and SOURCE dependent:

    U_j=||u_j,0||_Vj,
    (u_j,0)_n(xi)=sqrt(2pi)[I_n(xi)-I_n(a_j)H_n(xi)/H_n(a_j)],
    (u_j,0)_nm=0 for m!=0.

The exact integral in the V norm determines U_j. The source tail in report002 ensures its convergence, also on the larger fixed interval up to b by using that interval in its threshold. No arbitrary loading replaces this actual original-plane solution.

## 3. Finite parameter perturbation, with explicit constants

Pull the true total field on the moved own exterior back by Id+sV_j. The inner trace is still zero, the outer source is unchanged, and the exact weak equation is

    A_j,s u_j,s=b_j,
    A_j,s(u,v)=integral_Omega_j [C_j,s grad u.grad(conj v)-J_j,s u conj v]dy
                           -unchanged complete outer DtN form,
    J_j,s=det(I+sDV_j),
    C_j,s=J_j,s(I+sDV_j)^-1(I+sDV_j)^-T.

This retains the normal, surface measure, off-zero transport, original incidence and all angular mode mixing at finite s. The only field called outgoing is the scattered part outside the unchanged outer surface.

For t=sD_j<=1/2, elementary matrix differentiation gives

    ||C_s-I||<=25t,       |J_s-1|<=5t,
    ||C_s'||<=150 D_j,    |J_s'|<=21 D_j,
    ||C_s''||<=1700 D_j^2, |J_s''|<=162 D_j^2.

For example ||(I+sDV)^-1||<=2 and |J|<=27/8. The exact identities J'=J tr(B^-1DV), J''=J[(tr(B^-1DV))^2-tr((B^-1DV)^2)], and Q'=-Q DV Q, Q''=2Q DV Q DV Q imply the bounds. They are intentionally conservative, explicit over the entire interval, and independent of a finite modal truncation.

Using the H1/V comparison gives bounded maps V->V* with

    ||A_s-A_0||<=2025 sD_j,
    ||A_s'||<=C1 D_j,  C1=12150,
    ||A_s''||<=C2 D_j^2, C2=137700.

Take the actual finite allowance

    s0=min{s_geom, 1/(4050 M1 D1), 1/(4050 M2 D2)}.

The Neumann inverse then satisfies ||A_s^-1||<=2M_j on [0,s0]. Differentiating the exact bounded-operator equation, between V and its dual, gives

    ||u_j,s||_V <=2U_j,
    ||u_j,s'||_V <=4 M_j C1 D_j U_j,
    ||u_j,s''||_V <=(16 M_j^2 C1^2+4M_j C2)D_j^2 U_j.

These are X-to-H1/complete-farfield estimates. This is not a same-space Gronwall estimate for the order-one DtN; its domain and codomain are explicit and the volume perturbation is a bounded weak map. Nor is H1 field control silently promoted to strong normal-trace control. No such promotion is needed for the finite farfield remainder. Strong GEOMETRY is controlled independently above by the actual C^{6,1/2} direction. Smoothness of each actual solution follows from ordinary elliptic regularity for each smooth moved material; this does not assert a uniform unestimated high normal-trace norm.

Set the exact normalized residual r=||R_y,0||_L2, and the explicit nonnegative bounds

    L1=sum_j 4 K_j M_j C1 D_j U_j,
    L2=sum_j K_j(16 M_j^2 C1^2+4M_j C2)D_j^2 U_j.

Then ||R_y,s'||<=L1, ||R_y,s''||<=L2 and ||R_y,s||<=r+sL1. Therefore the UNIFORM finite energy upper remainder is

    B_x=k^-2 [L1^2+(r+s0 L1)L2],
    E_x(s)<=E_x(0)-a_x s+(B_x/2)s^2,  0<=s<=s0,
    a_x=-k^-2 Re<L_y eta,R_y,0>.

The actual pairing a_x is exactly A's complete mode-product expression (and report002's specialization when that specific diagnostic is chosen). It has not been replaced by a norm upper bound or an unspecified positive constant. This B controls the SAME straight graph as the geometry estimate. The graph Hessian in001 is its exact value at zero, but was not used as if it were a bound at all finite s.

## 4. What comparison is and is not proved

All quantities here belong to the original fixed k and actual pair. The factor k^-2 occurs in E, a and B, while k^-1 occurs in geometric lengths. Thus a/B and the relative energy budget are dimensionless; small or large k cannot be introduced as a hidden control after the target is fixed.

For a_x>0, the largest decrease CERTIFIED BY THIS BOUND is at

    s_cert=min(s0,a_x/B_x),
    Delta_cert=a_x s_cert-(B_x/2)s_cert^2.

The exact necessary comparison for a desired relative decrease 1-theta is Delta_cert >=(1-theta)E_x(0). Equivalently, if a_x/B_x<=s0 it is a_x^2/(2B_x E_x(0)) >=1-theta; otherwise it is [a_x s0-(B_x/2)s0^2]/E_x(0)>=1-theta. B=0 has the separate linear interpretation.

This supplies a fully source-dependent finite upper cost and a checkable ratio, but NOT a positive lower bound for that ratio. Even proving nonannihilation qualitatively only implies a_x>0 for a suitable exact direction; it does not evaluate these ratios or establish a protected multi-step range. The constants M_j,K_j and U_j are specified by full radial operators/series, but their sizes relative to the actual phase-product gain have not been enclosed. The current large conservative B may be far above the true finite curvature. Failure of this bound to certify a chosen theta would mean insufficient evidence, not physical impossibility.

At this report there is no specified single A direction beyond its complete real-response interface. The natural level and quartic diagnostics in002 remain diagnostics. Once M/A freezes eta, the exact same formulas apply without choosing a new pair, new incidence or favorable surrogate.

FIRST OPEN ARROW: certify a quantitatively favorable actual full source-correlated direction, with the displayed ratio compared on the SAME direction. No CB/SC endpoint, nonlinear inverse, near-root or uniform efficiency is asserted.

## 5. Dependencies and reproduction

Read proof-bearing dependencies in full: the prolate packet cited in001/002 and T033 source-chain file. Current A/INTERFACE_001 and M001 were shared by M and checked algebraically against001; their formulas agree after A's S_n normalization is converted to Phi_n=S_n/sqrt(2pi). No peer verdict is imported. Standard elementary matrix identities, the full outgoing uniqueness/Fredholm argument and the normal chord characterization are stated where used. No paper search, numerical scattering, finite angular solution, Lean or service submission was performed.

Reproduce the budget by constructing the specified collar from the exact ellipsoids and eta; compute/bound D,Z in its strong norm; form every radial Green/trace block and its full supremum; compute U_j and r from the actual complete coefficients; insert the actual a_x pairing. Any finite-head implementation must append a tail proof and exact error, not silently replace these full quantities.
