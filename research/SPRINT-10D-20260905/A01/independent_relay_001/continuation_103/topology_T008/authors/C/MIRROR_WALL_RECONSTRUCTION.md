# Hostile reconstruction: a full-neighborhood mirror-wall exclusion

AUTHOR_RESEARCH, independently reconstructed in author C from the proposed mechanism and primary staged proofs. This is not a nonauthor review or verifier result. The lead's draft was not read. The proposal in the user messages and a subsequently retrieved shared-memory abstract were exposed; neither supplies a premise. No SECTION, real-wall inverse, analytic zero-set selection, fixed finite wall expansion, or simple full shell eigenvalue is used below.

## 1. Exact statement and scope

Normalize k=1,d=e3. Let a,b be the frozen C095 radii, b-a=2pi, and define real radial functions

    phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a), H_l=j_l+i y_l.

Set zeta=u+i v and, for real z,chi,

    q_z(y)=exp(i chi-iz)[-i H0(a)j0(|y+z e3|)
             -i zeta H3(a)j3(|y+z e3|)P3((y3+z)/|y+z e3|)],
    g=(1-t)q_z+t exp(i y3).

The regular solid modes give the entire interpretation at y=-z e3. The coefficients of both additional controls are EXACTLY zero.

Fix u in [2/25,9/100], chi modulo 2pi and v=1/10. There is delta_*>0 such that no smooth real pair of radial graphs

    boundary A={(a+rho_A(omega))omega},
    boundary B={(b+rho_B(omega))omega}

can satisfy all the following:

* rho_A,rho_B are axisymmetric and invariant under S(y1,y2,y3)=(y1,y2,-y3);
* ||rho_A||_(C2(S2))+||rho_B||_(C2(S2))+|z|<delta_*;
* 0<t<=1;
* the actual total field U=g+P_A[-g|boundary A] vanishes on the whole boundary B.

Choose delta_* small enough that the graphs are smooth embedded strictly nested ball boundaries. The field is the actual one on the entire connected exterior of A, and its scattered part is outgoing. Every even angular wall harmonic is allowed, without a cutoff or a bound on higher derivatives. Rotations plus S force the actual material barycenter of A to be zero. They do NOT force z=0; the theorem includes small independent real z.

The same proof works for any FIXED bounded interval |v|<=V, with delta_* depending on V, because the source-specific bounds in section 5 below are actually proved uniformly for that interval. This extension does not transport the fixed-v nonlinear certificate or any real-wall inverse. The primary stated case remains v=1/10.

The exclusion is qualitative: delta_* is positive but no numerical lower bound is certified. This is a seed-geometry SUBCLASS exclusion, not a general CB/SC result, not an exclusion of arbitrary axisymmetric nearby states, and not an attained interval beyond the old section.

## 2. Complete seed spectrum and exact plane mismatch

The radial ODE, entire Legendre expansion and the complete Dirichlet traces show that an axisymmetric eigenfunction of -Delta at eigenvalue 1 on a<r<b has each angular coefficient equal to a scalar multiple of phi_l(r). This follows by solving the second-order radial ODE with its zero value at a. Its derivative there is nonzero, since phi_l'(a)=-a^(-2). The other zero trace requires phi_l(b)=0.

The two exact resonances are l=0,3. Degree zero follows from b-a=2pi. For degree three the recurrence gives

    r^4 j3=(15-6r^2)sin r+(r^3-15r)cos r,
    r^4 y3=-(15-6r^2)cos r+(r^3-15r)sin r.

The common zero condition reduces to

    15(a^2+b^2)-75ab-225-6a^2b^2=0.

Writing T=ab, a^2+b^2=2T+4pi^2 gives 2T^2+15T+75=20pi^2, exactly the defining equation of the frozen seed. The radial Wronskian gives nonzero phi_0 and phi_3.

There are NO further degrees. The original radial source and its exact recorded directed output give the signs of phi_l(b) for l=1,2,4,5,6 as +,+,-,-,-, and b^2<49. These are old data, read directly and not rerun for credit. For every l>=7, a nonzero radial double-zero function would obey

    0=integral_a^b [r^2 (phi_l')^2+(l(l+1)-r^2)phi_l^2]dr>0,

because l(l+1)>=56>b^2. Thus all higher coefficients vanish. This energy proof handles the entire infinite tail.

Since P_l(-mu)=(-1)^l P_l(mu), the REAL AXISYMMETRIC eigenspaces at 1 are

    E_0^+=span_R{phi_0}, E_0^-=span_R{phi_3 P3}.             (R1)

The full nonaxisymmetric eigenspace has the seven degree-three angular functions plus the monopole. We do not label it simple. Axisymmetry is essential to (R1).

For later use, the exact round outer trace of the actual plane total field has coefficients

    f_l=(2l+1)i^l [j_l(b)-H_l(b)j_l(a)/H_l(a)].

The complete plane is retained in this formula. ONE coefficient gives a lower bound for its full norm. Direct l=1 algebra gives

    phi_1(b)=(b-a)/(a^2 b^2)>0,
    j_1(b)-H_1(b)j_1(a)/H_1(a)=i phi_1(b)/H_1(a),
    f_1=-3 phi_1(b)/H_1(a) !=0.

With reference measure dOmega on the unit sphere, put m=||M_0 p||_(L2(S2)). Orthogonality yields

    m >= sqrt(4pi/3)|f_1|
       =2 sqrt(3pi)(b-a)/(b^2 sqrt(a^2+1)) >0.             (R2)

Here M_0 is evaluation at b of the actual round inner-obstacle total field. The last equality uses |H_1(a)|=sqrt(a^2+1)/a^2. We have not approximated M_0 p by its first mode.

## 3. Parity multiplicity persists as an upper bound

Claim: for all sufficiently small C2 graphs as in the statement, the real axisymmetric even and odd Dirichlet eigenspaces of the actual shell B minus closure(A) at eigenvalue 1 each have dimension at most one. The dimensions may be zero. We need neither differentiable eigenbranches nor a statement that eigenvalue 1 persists for arbitrary perturbations.

Proof by contradiction, separately for either sign. Suppose shells Omega_n converge to Omega_0 with two real L2(Omega_n)-orthonormal eigenfunctions v_n^1,v_n^2 in the same axisymmetric parity subspace. Their energy identity is

    integral_Omega_n |grad v_n^j|^2=integral_Omega_n |v_n^j|^2=1.

Use disjoint smooth radial collar cutoffs eta_a,eta_b, equal to one near the appropriate boundary, and the explicit shell map

    Psi_n(r omega)=[r+eta_a(r)rho_A,n(omega)
                     +eta_b(r)rho_B,n(omega)]omega.

For small C1 norms this is a diffeomorphism Omega_0 onto Omega_n; its derivative is uniformly close to I and radial derivative is positive. It commutes with every axial rotation and S. All normal and Jacobian changes are therefore retained by the exact pullback. Set

    J_n=det D Psi_n,
    A_n=J_n(D Psi_n)^(-1)(D Psi_n)^(-T),
    w_n^j=v_n^j composed with Psi_n.

The w_n^j lie in H1_0(Omega_0), have uniform H1 bounds, and solve, for every eta in H1_0(Omega_0),

    integral A_n grad w_n^j . grad eta = integral J_n w_n^j eta.

Moreover A_n->I and J_n->1 uniformly. Weak H1 and strong L2 subsequences exist. For this fixed spherical annulus, the compact embedding can be proved by controlling the angular tail with l(l+1) energy and using one-dimensional H1 compactness for the finite remaining radial coefficients; this is the full compactness argument supplied in C095 analytic_foundations, not a compactness assumption about moving states.

The limits w^1,w^2 have zero boundary trace, solve the seed eigen-equation, and preserve parity and axial invariance since these are closed linear conditions and Psi_n commutes with the symmetries. Crucially, weighted orthonormality passes to the limit:

    integral J_n w_n^i w_n^j=delta_ij
       implies integral w^i w^j=delta_ij.

Thus they are TWO independent seed eigenfunctions in a parity sector of (R1), a contradiction. This proves the claim uniformly on a neighborhood. It also controls arbitrarily high even harmonics of the walls in the specified C2 norm. QED.

## 4. Actual phase forcing, with no distributions

Consider a purported zero state in that neighborhood with finite real z and t>0. Axisymmetry of U follows from uniqueness of the actual outgoing Dirichlet problem and invariance of g under axial rotations. Define

    U_+=(U+U composed with S)/2, U_-=(U-U composed with S)/2.

Both solve Helmholtz on the SAME actual exterior, vanish on both complete walls and belong in the shell to their respective parity eigenspaces. Reflection preserves outgoingness of w because it preserves radius and the radial derivative. It does not complex-conjugate an outgoing field.

For each finite z the exact fixed-order source is O(1/|y|) at infinity. For example j0=sin r/r and the explicit j3 recurrence above give this uniformly in direction once |y|>2|z|+2. The actual scattered field and its reflection are O(1/|y|), directly from their compact-surface outgoing layer representation. Consequently

    U_+(y)=t cos y3+O(1/|y|),
    U_-(y)=i t sin y3+O(1/|y|).                          (R3)

The constants here need only be finite for the individual state. This step imposes no uniform large-z estimate and assigns no L2 norm to a plane-wave delta.

Neither shell field can vanish identically: unique continuation in the connected exterior would make it zero globally, contrary respectively to (R3) along y=(R,0,0) and y=(R,0,pi/2). By the at-most-one real dimensions in section 3, its real and imaginary parts are real multiples of the same real eigenfunction. Hence each nonzero U_+ and U_- has a constant complex phase on the shell.

The real field Im(exp(-i theta)U_+) vanishes on the open shell, solves Helmholtz on the connected exterior of A and therefore vanishes there. The same holds for the analogous odd phase. This uses only interior unique continuation: exp(s) times a real solution in three variables is harmonic in four, hence real analytic. It never continues a field through a material.

Now evaluate the two transverse rays in (R3). If exp(-i theta)U_+ is real, then -t sin theta=0 in the limit; so U_+ itself is real throughout the exterior. If exp(-i psi)U_- is real, then t cos psi=0; so U_- itself is purely imaginary. We obtain the exact, phase-free identity

    Im U_+=0, Re U_-=0 in the entire actual exterior.     (R4)

No choice of phases varying continuously with state was required. Normalization of eigenfunctions and signs of real factors do not enter (R4).

## 5. Actual forward estimates and a direct all-t reduction

We give the estimates behind the continuity step rather than assume a full nonlinear inverse. Let epsilon=||rho_A||_C2+||rho_B||_C2 and delta=epsilon+|z|, with delta<1 and geometry sufficiently small. Constants below depend only on a,b, the chosen fixed observation compact set, u in [2/25,9/100] and a FIXED bound |v|<=V. They do not depend on t in [0,1] or chi.

The exact Herglotz density is

    a_z(omega)=exp(i chi+iz(omega3-1))/(4pi)
                   [-i H0(a)+zeta H3(a)P3(omega3)].

Thus Q=|H0(a)|+sqrt((9/100)^2+V^2)|H3(a)| bounds the L1 density norm. On real space every Cartesian derivative of q_z has norm <=Q, and every fixed Cartesian derivative of q_z-q_0 has norm <=2Q|z|: apply the fundamental theorem of calculus in z to the multiplier exp(iz(omega3-1)), whose derivative has absolute value <=2. The actual full source g and its fixed derivatives are bounded by G=1+Q. These estimates include ALL translated angular degrees and are uniform on the bounded-v extension just stated.

For the actual inner radial graph, pull the combined-field equation to S2 in reference measure. Its kernels have exactly

    N_r=r^2 omega-r grad_S r, J_r=sqrt(N_r.N_r),
    G(X_r(theta),X_r(omega))J_r(omega),
    N_r(omega).grad_y G(X_r(theta),X_r(omega)).

The full C095 proof of an:cfie shows, on L2(S2),

    ||T_r-T_a||<=C_T ||rho_A||_C2,
    T_r=1/2 I+K_r-i V_r,
    K_a=||T_a^(-1)||<infinity.

Its proof retains the actual normal and area: kernel differences are bounded by C epsilon/|theta-omega|, then Schur bounds their operator norm. The sphere eigenvalues are i a^2 H_l(a)[j_l'(a)-i j_l(a)], nonzero for each l by the real radial Wronskian, and converge to 1/2 by the complete radial series. For C_T epsilon K_a<1/2 the actual forward inverse has norm <=2K_a by its ordinary Neumann series. This is a forward Dirichlet inverse, not the inverse for moving real zero walls.

Let g^0=(1-t)q_0+t p, let mu_r=-T_r^(-1)(g composed with X_r), and mu_a=-T_a^(-1)(g^0 composed with X_a). The complete source/area/normal estimate gives

    ||mu_a||_2 <= K_a sqrt(4pi)G,
    ||mu_r-mu_a||_2
       <=2K_a[sqrt(4pi)(2Q|z|+G||rho_A||_C2)
                   +C_T||rho_A||_C2 ||mu_a||_2]
       <=C_mu delta.                                    (R5)

For observations on the outer graph or on any fixed compact K strictly inside the seed shell, all relevant kernels are away from their source surface by a fixed positive distance. Their changes under the true source position, N_r,J_r and observation displacement are bounded by C epsilon; their unperturbed kernels are uniformly bounded. Cauchy-Schwarz applied to the reference-surface integrals and (R5), with the direct source bound above, therefore give

    ||U(X_B(.))-V_a[g^0](b .)||_(L2(S2))<=C_M delta,
    ||U-V_a[g^0]||_(L2(K))<=C_K delta.                   (R6)

Here V_a[h]=h+P_(Ball a)[-h] is the full actual round total field. These estimates concern the COMPLETE fields, not finite traces. All source, observation, surface-measure and normal perturbations have been included. The constants are finite by the explicit kernel separation; a numerical value is not claimed.

At an exact outer zero, the first line and M_0 q_0=0 yield

    t m=||M_0 g^0||_2<=C_M delta,
    t <= (C_M/m)delta.                                  (R7)

This is a definite physical estimate for the proposed class. It proves that EVERY possible zero with 0<t<=1 near the seed has small t; no small-t assumption is inserted. Equivalently a convergent zero sequence must have t_*M_0 p=0 and hence t_*=0 by (R2).

Since V_a is complex linear,

    V_a[g^0]=(1-t)U_0+t V_a[p],
    U_0=exp(i chi)[phi_0+zeta phi_3P3].

The fields V_a[p] and U_0 have uniformly finite L2 norms on K. Combining this identity, (R6) and (R7) gives a genuine uniform bound

    ||U-U_0||_(L2(K))<=C_U delta.                        (R8)

Choose K to be a fixed closed spherical subannulus with a<inner(K)<outer(K)<b. For small delta it lies in the true shell, is invariant under S and rotations, and the constants

    N0=||phi_0||_(L2(K))>0,
    N3=||phi_3P3||_(L2(K))>0

are positive by radial ODE uniqueness. Parity projections are contractions in L2(K). From (R4) and (R8),

    |sin chi| <= C_U delta/N0,
    |Re(exp(i chi)zeta)| <= C_U delta/N3.                (R9)

This completes the quantitative physical convergence step, with no implicit reliance on SECTION regularity.

## 6. Uniform incompatible phases and completion

For zeta=u+i v the two left sides of (R9) are the absolute values of

    L_(u,v)(cos chi,sin chi)^T,
    L_(u,v)=[[0,1],[u,-v]].

The vector on the right has length one. The determinant has absolute value u, and the Frobenius norm is sqrt(1+u^2+v^2). Consequently

    sin^2 chi+[u cos chi-v sin chi]^2
       >= u^2/(1+u^2+v^2)
       >= (2/25)^2/[1+(9/100)^2+V^2] =: beta^2>0.      (R10)

For the stated v=1/10 case beta^2=64/10181 exactly. Equations (R9)-(R10) imply the lower bound

    delta >= beta/[C_U sqrt(N0^(-2)+N3^(-2))].           (R11)

Choose delta_* smaller than this positive quantity and the spectral, geometry, forward-inverse and fixed-K neighborhood sizes already established. Then no claimed zero state can exist. This proves section 1 in full. It requires no derivatives of t, no regular parametrization, no simple lambda root and no division by a core minor.

## 7. Hostile scope checks and comparison with older routes

* Removing axial symmetry is invalid here: the seed degree-three space has seven real directions, and the reflection sectors are no longer the two one-dimensional spaces in (R1). The real/imaginary proportionality argument then fails. No generic simplicity is substituted.
* Removing mirror symmetry is invalid: parity pieces need not vanish on the same walls or even be defined on the same reflected exterior. An arbitrary nearby axisymmetric state is not excluded.
* Removing small z is not justified. The phase-forcing lemma itself allows every finite z, but (R5)-(R8) compare to the seed q_0 and cost |z|. Centering the material does not set the physical auxiliary center to zero.
* The statement excludes t>0 only. At t=0 the actual seed is legal; the transverse-ray phase forcing has no nondecaying plane amplitude. There is no contradiction with that seed or the old exact concentric auxiliary families.
* The lower bound u>=2/25 is essential to the displayed uniform phase margin. At u=0, chi=0 and zeta=i v satisfy both limiting phase conditions; this is a countertest to claiming the SAME argument excludes that parameter. It is not a constructed positive-t zero.
* The wall class includes infinitely many even angular modes. Only C2 smallness is used for forward convergence and the equivariant spectral compactness step. No finite-inner curve selection, high-order jet activation, differentiable launch or analytic path is assumed.
* C088_ROOT_HIGH_MULTIPLICITY_SEED_TEST.md is the complete old high-multiplicity radial/constant-phase derivative test. It propagates a finite angular seed eigenspace for a specified C1 launch. Here the ACTUAL deformed-shell parity spaces control the ACTUAL total fields, and an entire neighborhood of states is excluded without a path. The old full-seed multiplicity warning is respected.
* C069_PROOF_REQ2.md supplies compatible old physical forward foundations and a different cross-wall high-frequency cost test. Its cost conclusion is not a premise. C088_RADIAL_OPTICAL_COMPATIBILITY.md was read for comparison; no optical projection theorem is used.
* No separate historical finite-group parity proof is among the staged dependency filenames inspected. No claim of novelty over an unseen historical group argument is made. The elementary parity reduction and its full compactness proof are written above and do not require that missing historical comparison to establish their stated scope.

The first unsupported arrow toward the ORIGINAL objective remains passage on an attained unrestricted full zero set beyond the old section with an actual complete tail/core and geometry budget. The mirror subclass cannot supply that passage in the neighborhood just excluded. This result does not prove the missing unrestricted passage impossible.

## 8. Dependencies, reproduction and exposure

Read the exact C095 seed and all-degree proof in infinite_inverse.tex, the complete radial and an:cfie proofs in analytic_foundations.tex, the complete finite-certificate specification, radial_original.py, and the literal radial_replay.json. The correction ERRATUM_1364.md remains part of the source boundary, but none of its real-wall analytic inverse estimates is used for this theorem. The local section, its degree, C(u) and its high-mode inverse are NOT premises here. No old certificate was executed.

The core derivation is reproducible by (i) the explicit radial identities and the stored finite exclusions plus the all-degree energy identity; (ii) pulling two hypothetical normalized same-parity eigenfunctions to the fixed annulus; (iii) the exact two-ray phase test; (iv) the physical CFIE estimates (R5)-(R8); and (v) the positive determinant bound (R10). exact_checks.py records only the finite polynomial/rational identities and the phase lower-bound arithmetic. It is not a PDE solver or a proof-verifier call.

A generic theorem search on equivariant Dirichlet spectral continuity returned mostly unrelated results, including a NEUMANN generic symmetry-splitting theorem (arXiv:1310.5178, Theorem 11). That theorem is not imported: its boundary condition, generic conclusion and group setting do not supply our fixed-eigenvalue Dirichlet claim. The web fallback is background exposure only. No newly retrieved paper theorem is needed, because section 3 proves the required compactness result. Original k,d are restored by y=k O^T x, Oe3=d, scaling all geometric radii by 1/k.

This is an author derivation of a restricted carrying lemma only, NOT_SUBMITTED and NOT_FORMALIZED. The lead owns any decision to freeze, schedule independent reviews or promote claims. No acceptance follows from this file.
