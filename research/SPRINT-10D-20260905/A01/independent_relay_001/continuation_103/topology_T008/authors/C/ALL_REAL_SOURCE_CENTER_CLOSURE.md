# Separate author reconstruction: close the real source-center escape

AUTHOR_RESEARCH. This file responds only to the latest explicitly requested source-center closure. It preserves the previous small-z reconstruction, additive scope note and submission01 boundary. ROOT_SOURCE_CENTER_ESCAPE_CLOSURE.md was read in full as a proposed argument, not as an accepted result. No lead draft of the stronger argument was read. No new numerical computation, search context, descendant, reviewer or verifier was used for this extension.

## 1. Precise stronger statement

Fix compact intervals 0<u_min<=u<=u_max<infinity and 0<v_min<=v<=v_max<infinity; fix the original exact seed a,b=a+2pi and the normalized incident plane p_+(x)=exp(ix3). The source is EXACTLY

    q_z(x)=exp(i chi-iz)[-i H0(a)j0(r_z)
                  -i zeta H3(a)j3(r_z)P3(mu_z)],
    zeta=u+i v, r_z=|x+z e3|, mu_z=(x3+z)/r_z,
    g=(1-t)q_z+t p_+, 0<t<=1,

with real z arbitrary and chi modulo 2pi. The regular solid modes define the entire source at its translated origin. Both added controls are zero.

There exists delta_*>0, depending only on the seed and the prescribed compact parameter intervals, such that no actual field

    U=g+P_A[-g|boundary A]

has zero trace on the entire boundary B when both A and B are smooth axisymmetric reflection-symmetric radial graphs over the seed balls with

    ||rho_A||_(C2(S2))+||rho_B||_(C2(S2))<delta_*.

Here reflection is x3->-x3. The small graphs are embedded strictly nested balls, have connected exteriors, and the actual barycenter is zero by rotation/reflection symmetry. Every even wall harmonic is allowed. The source center z is not a material coordinate and is NOT bounded in the statement.

The current carrying special case is u in [2/25,9/100], v in [1/20,3/20]. The more general compact-positive intervals are explicitly part of the proposed source theorem and are supported below without any old fixed-v inverse. No numerical delta_* is claimed. The result is confined to this mirror-preserving near-seed subclass; original CB/SC and unrestricted continuation remain unresolved.

## 2. Complete seed and forward interfaces actually used

The exact recurrence and elementary pi proof in MIRROR_SCOPE_AND_EXACT_RADIAL_ADDENDUM.md give

    0<T=ab<5, b<7,
    phi_l(b)=0 exactly for l=0,3,
    phi_1(b)=(b-a)/(a^2 b^2)>0,
    phi_2(b)=3(b-a)(3+ab)/(a^3 b^3)>0.

Its proof includes every l>=7 by the radial energy identity and explicitly gives full 3D multiplicity eight and real axisymmetric parity multiplicities one each. This is a proved algebra/ODE input, not an old interval verdict. Also a=T/(a+2pi)<5/6, using pi>3.

For any entire axisymmetric input f, write V_A[f]=f+P_A[-f]. At the sphere A0=Ball(a), its complete outer mismatch M0 f=V_A0[f]|_(r=b) acts on a regular radial expansion f=sum alpha_l j_l(r)P_l(mu) by

    (M0 f)_l=alpha_l beta_l,
    beta_l=j_l(b)-H_l(b)j_l(a)/H_l(a)
          =i phi_l(b)/H_l(a).                           (Z1)

All H_l(a) are nonzero by the real Wronskian. Thus every nonresonant beta_l is nonzero. This statement uses the complete expansion of the actual entire input; it does not replace an incident plane by finitely many modes.

We need the following LOCAL-input, full physical forward interface. If real C2 inner graphs rho_n tend to zero and entire inputs f_n converge in C1 on a fixed compact neighborhood of the closed seed shell and inner sphere to f, then their actual total fields converge to V_A0[f] on fixed exterior compact sets, and their traces on any C2 outer graphs tending to b converge to M0 f. Inputs may have been multiplied by arbitrarily large constants before satisfying this convergence assumption.

To verify this interface, pull the actual combined-field operator T_n=1/2 I+K_n-i V_n to S2, retaining

    N_r=r^2 omega-r grad_S r, J_r=sqrt(N_r.N_r).

Its kernels are N_r.grad_y G and G J_r with G(x,y)=exp(i|x-y|)/(4pi|x-y|). The full an:cfie proof in the read C095 analytic_foundations establishes ||T_n-T_a||_(L2->L2)<=C||rho_n||_C2: the true weakly singular kernel differences are bounded by C||rho_n||_C2/|theta-omega|, and both Schur integrals are finite. The exact spherical eigenvalues i a^2 H_l(a)[j_l'(a)-i j_l(a)] are nonzero and approach 1/2, by the radial series/Wronskian proof. Hence K=||T_a^(-1)|| is finite and ||T_n^(-1)||<=2K for large n.

For the COMPLETE actual density mu_n=-T_n^(-1)(f_n composed with X_n), convergence of the pulled trace and the resolvent identity give mu_n->mu_0 in L2(S2). No uniform bound for f_n at infinity is needed. The true source surface is bounded and stays positively separated from the fixed observation compacts and all outer graphs. Kernel and observation convergence, including N_r,J_r, then give uniform convergence of the outgoing potentials there by Cauchy-Schwarz; the incident terms converge as well. Their outgoing nature and exterior uniqueness identify these potentials with P_A, not a free wall load. This proves the interface, also for normalized inputs, and includes all angular modes and the full actual inner response.

## 3. Source expansion for BOTH real escape directions

Write R=|z|, sigma=sign(z), and p_-(x)=exp(-ix3). On each fixed real compact, for every fixed spatial derivative order m,

    q_z(x)=sigma exp(i chi)/R
                  [A_+ p_+(x)+A_- exp(-2iz)p_-(x)]
                  +O_(C^m)(R^(-2)),                    (Z2)
    A_+=-(H0(a)+i zeta H3(a))/2,
    A_-=(H0(a)-i zeta H3(a))/2.

The remainder is uniform on the fixed u,v intervals and all chi. This is an expansion of the exact regular source, not of a truncated scattered field.

Here is a direct sign and derivative check. On a compact |x|<=M, the binomial expansion of

    r_z=R[1+2sigma x3/R+|x|^2/R^2]^(1/2)

gives r_z=R+sigma x3+O_(C^m)(R^(-1)), 1/r_z=1/R+O_(C^m)(R^(-2)), and mu_z=sigma+O_(C^m)(R^(-2)). These hold for large R with constants depending on M,m. The finite exact formula

    j3(r)=cos r/r-6sin r/r^2-15cos r/r^3+15sin r/r^4

and j0=sin r/r therefore give

    q_z=exp(i chi-iz)/R
          [-i H0(a)sin(R+sigma x3)
                   -i sigma zeta H3(a)cos(R+sigma x3)]
          +O_(C^m)(R^(-2)).

For z=+R, converting sine/cosine to exponentials yields A_+p_++A_-exp(-2iR)p_-. For z=-R, the p_+ coefficient is +(H0+i zeta H3)/2=-A_+, and the exp(2iR)p_- coefficient is (-H0+i zeta H3)/2=-A_-. This is precisely the overall sigma=-1 and exp(-2iz) in (Z2). Differentiating the binomial and finite trigonometric formulas preserves the displayed orders because each fixed spatial phase derivative stays bounded. No derivative with respect to the unbounded parameter z is required.

## 4. The backward coefficient cannot disappear on positive v

Put C=15-6a^2 and D=a^3-15a. The bound a<5/6 gives C>65/6>0. The exact outgoing formulas are

    H0(a)=-i exp(ia)/a,
    H3(a)=(D-i C)exp(ia)/a^4.

Consequently the sole zero of A_- as a function of zeta is

    zeta_*=-i H0(a)/H3(a)
           =-a^3/(D-i C)=-i a^3/(C+i D),
    Im zeta_*=-a^3 C/(C^2+D^2)<0.                       (Z3)

The conjugate/sign in this computation matters. For our actual zeta=u+i v,

    |A_-|=(|H3(a)|/2)|zeta-zeta_*|
       >=(|H3(a)|/2)(v_min-Im zeta_*)
       > (|H3(a)|/2)v_min >0.                          (Z4)

All coefficients A_+ and A_- have finite uniform upper bounds by parameter compactness. The lower bound is source-specific. It is not a free backward-wave choice, and it is not justified for arbitrary sign-indefinite source intervals containing zeta_*.

## 5. Exclude unbounded z using the NORMALIZED full response

Assume toward contradiction that exact two-wall states exist with graph sizes epsilon_n->0. If their centers have an unbounded subsequence, pass to one with R_n=|z_n|->infinity and fixed sign sigma. Put e_n=1-t_n and

    L_n=max(t_n,e_n/R_n)>0,
    tau_n=t_n/L_n, eta_n=(e_n/R_n)/L_n.

Both normalized coefficients belong to [0,1], with max(tau_n,eta_n)=1. After subsequences the compact source parameters, exp(i chi_n), exp(-2iz_n), tau_n and eta_n converge. Dividing the EXACT source expansion by L_n gives

    g_n/L_n
      =[tau_n+eta_n sigma exp(i chi_n)A_+(zeta_n)]p_+
       +eta_n sigma exp(i chi_n)A_-(zeta_n)
                              exp(-2iz_n)p_-
       +O_(C^m)(eta_n/R_n).

The error tends to zero. This last factor explicitly checks that division by a possibly vanishing L_n has not destroyed the source estimate. Hence g_n/L_n converges on the fixed central neighborhood in every fixed derivative norm to

    f=c_+p_++c_-p_-.

This f is NOT zero. If eta_*>0, (Z4) implies |c_-|>=eta_* |H3(a)|v_min/2>0. If eta_*=0, the max normalization forces tau_*=1 and therefore c_+=1. The independent entire waves p_+,p_- cannot cancel identically when c_-!=0. Their values on the x3 axis already prove independence.

Complex linearity of the actual forward Dirichlet solver gives U_n/L_n=V_An[g_n/L_n]. The verified forward interface in section 2 applies to these bounded CONVERGENT normalized central inputs, although their unnormalized size tends to zero in some regimes. Every outer trace is exactly zero before and after division, so its limit is the complete equation

    M0 f=0.

The regular coefficients of p_+ and p_- are (2l+1)i^l and (2l+1)(-i)^l. By (Z1), the l=1 and l=2 coefficients of this exact full mismatch are

    3i beta_1(c_+-c_-),
    -5 beta_2(c_++c_-).

Both beta_1,beta_2 are nonzero. Thus c_+=c_-=0, contradicting the nonzero normalized limit. This eliminates every unbounded-center subsequence of near-seed exact zeros. The two coefficients are necessary tests of a full zero equation; no tail was dropped from that equation. No uniform bound on arbitrary moving geometries or on path cost follows.

## 6. Bounded centers: keep the plane as a finite-measure atom

Pass now to a bounded subsequence z_n->z_*, with all compact parameters and t_n->t_* in [0,1]. The source and the complete forward response converge. The limit satisfies M0 g_*=0. We classify this exact seed equation, without assuming small z_*.

The source density on S2 is zonal and smooth:

    d_z(mu)=exp(i chi-iz)exp(iz mu)
                  [-i H0(a)+zeta H3(a)P3(mu)]/(4pi).

Define a finite complex measure on [-1,1] by

    dnu(mu)=2pi(1-t_*)d_(z_*)(mu)dmu+t_* delta_1.

This is the correct axial marginal: the smooth measure includes the azimuthal factor 2pi, whereas the unit plane gives exactly one atom of weight t_* at mu=1. The regular coefficient of the corresponding entire field is

    alpha_l=(2l+1)i^l m_l, m_l=integral_[-1,1] P_l(mu)dnu(mu).

For the smooth density this follows by integrating the exact plane-wave Legendre expansion on the sphere; the plane atom supplies (2l+1)i^l t_* because P_l(1)=1. Compact support of the finite measure and regular-series convergence justify coefficient extraction. No L2 norm of an atom is taken.

By (Z1) and the exact all-degree nonresonance, m_l=0 unless l=0 or3. The polynomial density

    w(mu)=m_0/2+(7m_3/2)P3(mu)

has exactly the same Legendre moments by integral P_l P_j=2delta_lj/(2l+1). Hence nu-w dmu integrates every polynomial to zero and, by uniform polynomial approximation, every continuous function to zero.

For completeness the needed approximation can be obtained from Bernstein polynomials after mapping [-1,1] to [0,1]. For continuous h, their error is at most its modulus of continuity at delta plus 2||h||_infinity/(4N delta^2), by splitting the binomial sum into |j/N-x|<=delta and its complement and using variance x(1-x)/N<=1/(4N). Fix delta and then let N grow; afterwards let delta decrease. Finite total variation of our explicit finite measure allows this uniform approximation inside its integrals.

Take continuous triangular functions h_j(mu)=max(0,1-j(1-mu)). Their support shrinks to mu=1, with h_j(1)=1. The integrals of both bounded smooth densities against them tend to zero, whereas the atom contributes t_*. Their equality forces

    t_*=0.                                             (Z5)

Now the continuous density 2pi d_(z_*)-w has zero integral against every continuous function. Testing against its complex conjugate proves its squared L2 norm is zero, and continuity proves equality at every mu. After removing its nonzero constant phase, this says

    exp(iz_* mu)P(mu) is a polynomial of degree <=3,
    P(mu)=-i H0(a)+zeta_*^{source} H3(a)P3(mu),

where zeta_*^{source}=u_*+i v_* (not the coefficient zero zeta_* of section 4). The polynomial P is nonzero because H0(a)!=0 and 1,P3 are independent. If z_*!=0, differentiate four times on (-1,1):

    0=exp(iz_* mu)(D+iz_*)^4 P(mu).

The operator D+iz_* on polynomials of degree at most three is triangular with nonzero diagonal iz_*, hence invertible. Equivalently its repeated action preserves the degree of each nonzero polynomial and multiplies its leading coefficient by (iz_*)^4. This is a contradiction. Therefore

    z_*=0.                                             (Z6)

This closes the bounded-center step without distributional asymptotics, a hidden L2 assumption, or a finite-mode representation of the translated source. It also shows why merely taking t_*=0 without classifying its translated smooth density would have left a real gap.

## 7. Finish with the actual mirror phase argument

For sufficiently small reflection-symmetric axisymmetric graphs the real eigenspace at frequency one in either parity sector has dimension <=1. The complete proof in MIRROR_WALL_RECONSTRUCTION.md section 3 pulls two hypothetical L2-orthonormal eigenfunctions by the equivariant radial diffeomorphism, retains the exact transformed matrix A_n=J_n D Psi_n^(-1)D Psi_n^(-T) and weighted L2 inner products, and uses H1 weak/strong L2 compactness on the fixed annulus. Two same-parity limits would contradict the exact seed dimensions. No eigenvalue is assumed to persist on arbitrary graphs and no simple full 3D eigenvalue is asserted.

For each hypothetical state n, parity parts U_n^+=(U_n+U_n composed with S)/2 and U_n^-=(U_n-U_n composed with S)/2 are defined on the actual same exterior, solve Helmholtz and vanish on both walls. They are axisymmetric by physical uniqueness. Neither is zero, since for each FIXED finite z_n their far behavior is

    U_n^+=t_n cos x3+O(1/|x|),
    U_n^-=i t_n sin x3+O(1/|x|).

The real and imaginary parts of each lie in its one-dimensional real shell eigenspace. Thus each has constant phase there. Unique continuation of the appropriate real linear combination extends its phase reality only in the connected exterior of A_n. Evaluation along (R,0,0) and (R,0,pi/2) as R->infinity proves U_n^+ is real and U_n^- purely imaginary, because t_n>0. Reflection preserves the outgoing condition of the scattered part. We take R->infinity SEPARATELY FOR EACH n; no uniform far-zone estimate or exchange of n and R limits is needed.

Sections 5--6 ensure a subsequence with t_n->0,z_n->0 and compact source parameters converging. Forward convergence on a fixed spherical subannulus K gives the actual seed limit

    U_0=exp(i chi_*)[phi_0+(u_*+i v_*)phi_3 P3].

The exact parity reality conditions pass to this L2(K) limit. Nonzero real phi_0 and phi_3 P3 yield

    sin chi_*=0,
    Re(exp(i chi_*)(u_*+i v_*))=0.

The second expression is then either +u_* or -u_*, impossible since u_*>=u_min>0. This contradicts the assumed sequence of arbitrarily small graph exact zeros. By the sequential characterization of failure of a uniform neighborhood exclusion, section 1 follows. No regular t parametrization, path, lambda root, fold or core minor is used.

## 8. Hostile reconstruction result and remaining boundary

The proposed closure survives the stated checks: both escape signs in (Z2), the location of the possible backward cancellation in the LOWER zeta half-plane, normalization of the COMPLETE actual response, nonresonant l1/l2 injectivity, and the bounded-center finite-measure/plane-atom argument are all supplied above. Within its stated class there is no unproved physical implication in this author's derivation; independent review has not occurred.

The positive-v lower bound is used in the real-center escape step, the positive-u lower bound in the final phase contradiction, bounded parameter intervals in uniformity and subsequence extraction, axial symmetry in parity multiplicities, and reflection symmetry in the common-domain parity trace equations. No hypothesis is removed implicitly. The source center conclusion concerns only exact zeros approaching the seed; it gives no control for arbitrary geometries and no budget for an unrestricted continuing full zero set.

For the original research objective, the first open arrow remains a uniform complete tail/core and legal-geometry budget on an attained unrestricted zero-control set beyond the old section. The present result excludes a concrete entire mirror-preserving near-seed route for all real source centers; it does not supply that passage or prove it impossible outside the symmetry subclass.

Dependencies are the fully read ROOT_SOURCE_CENTER_ESCAPE_CLOSURE.md as proposal/exposure, C's exact radial additive proof and successful small algebra record, and the fully read C095 radial/physical CFIE foundations. Neither a historical interval verdict nor the root/lead's author agreement is used as a premise. No new executable was run for (Z1)--(Z6); the sign and normalized-source checks are direct derivations. The small-z files are unchanged. Only lead may select this stronger candidate for submission02 or schedule review; this file is NOT_SUBMITTED author material.
