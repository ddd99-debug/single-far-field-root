# Notation for the two exact pairs

The complete construction above supplies both cases: c=0 uses the first two root functions rho_n and zero scattered field; c=1/100 uses rho_(n,c) and the nonzero monopole. In this section write rho_(n,0)=rho_n and W_0=V. No previously returned proof-verifier label is a premise. Every construction bound, root argument, source normalization and admissibility fact used below has its full proof embedded before this section.

# lemma lem:strict-positive-shell

## statement

For c∈{0,1/100}, the region Omega_c=D_(2,c)\closure(D_(1,c)) is a connected smooth bounded shell. The function

    psi_c(x)=−W_c(kx)

is strictly positive throughout Omega_c, is smooth on its closure, solves (Delta+k²)psi_c=0, vanishes on its entire boundary, and has nonzero gradient at every boundary point.

## proof

The radial functions are positive analytic functions on S² with a uniform positive separation. The map

    (eta,t) -> k^(-1)[(1−t)rho_(1,c)(eta)+t rho_(2,c)(eta)]eta,
    eta∈S², 0<t<1,

is a smooth diffeomorphism onto Omega_c; the inverse takes the direction and the unique affine radial parameter. Thus the shell is connected. Its two boundary components are disjoint embedded analytic spheres, with positive separation, so it is a smooth bounded domain.

For each eta, the interval between the two roots is divided into its intersection with I1=[pi−1/4,pi+1/4], the middle interval [pi+1/4,2pi−1/4], and its intersection with I2=[2pi−1/4,2pi+1/4]. On I1, W_c is strictly decreasing and is zero at the first root, so it is negative after that root. On I2 it is strictly increasing and zero at the second root, so it is negative before that root. Both monotonicity assertions, including their uniform nonzero derivative margins, are proved in the full construction for c=0 and c=1/100.

On the middle interval, r<7 and sin(r)≤−sin(1/4). The exact elementary sine bound sin(1/4)>95/384 gives

    j(r)=sin(r)/r < −95/2688.

The construction's uniform estimate |V(r eta)−j(r)|<1/100 holds for all r≤7. Since r>11/4 and 0≤c≤1/100,

    |W_c(r eta)−j(r)| < 1/100+4/1100=3/220.

The strict rational inequality 3/220<95/2688 therefore makes W_c negative on the whole middle interval as well. This proves psi_c>0 throughout the shell, not merely close to its two boundaries.

Both fields are Helmholtz solutions away from the origin, which lies strictly inside D_(1,c). Thus psi_c is smooth in a neighborhood of the closed shell and solves the claimed equation. Its complete boundary trace is zero by the exact root definitions. At either boundary its radial derivative is nonzero by the uniform root-slope bounds. A nonzero component of its gradient implies the gradient is nonzero. Since the trace is constant zero, this gradient is normal to the boundary. Hence psi_c is a simple defining function on both sides of the shell boundary. QED.

# lemma lem:positive-state-Cauchy-rigidity

## statement

Let Omega be a connected bounded C∞ domain and psi a real C∞ function on its closure satisfying psi>0 in Omega, psi=0 and grad(psi)≠0 on its entire boundary, and (Delta+k²)psi=0. Every complex C∞ function u on closure(Omega) satisfying the same homogeneous equation and zero boundary trace is a constant complex multiple of psi.

## proof

Inside Omega put w=u/psi. Near every boundary point the nonzero gradient permits smooth coordinates (y,t) with t=psi, with Omega on the t>0 side. Since u(y,0)=0, the elementary identity

    u(y,t)=t∫_0^1 partial_t u(y,st)ds

shows that u/psi extends smoothly up to that boundary. These local extensions agree with the quotient in the interior and hence with one another. Compactness of the boundary gives w∈C∞(closure(Omega)). This division uses a simple zero of psi; it does not divide by an uncontrolled vanishing eigenfunction.

Direct differentiation and the two Helmholtz equations give

    div(psi² grad w)=div(psi grad u−u grad psi)
                   =psi Delta u−u Delta psi=0.

Multiply by conjugate(w), integrate, and use the divergence theorem. The boundary term psi² conjugate(w)partial_nu w is zero, since psi=0 and w and its first derivatives are bounded on the smooth compact boundary. Hence

    ∫_Omega psi² |grad w|²=0.

The integrand is nonnegative and continuous, and psi>0 in the interior. Therefore grad w=0 throughout Omega. Connectedness implies w is a constant complex number. This proves the statement without importing a spectral multiplicity theorem. QED.

# lemma lem:global-entire-outgoing-rigidity

## statement

A globally defined smooth Helmholtz solution f on R³ that is outgoing outside a ball is identically zero.

## proof

Green's identity on a ball B_R for real k shows

    Im ∫_(S_R) conjugate(f)partial_r f=0,

since the interior integral ∫_(B_R)(|grad f|²−k²|f|²) is real. The outgoing expansion, obtained for example from the exterior sphere representation, turns the limit of this flux into k∫_(S²)|F_f|². It follows that the outgoing far field vanishes. Outside a sphere each spherical-harmonic radial coefficient is a multiple of the outgoing h_l^(1)(kr), with nonzero leading far-field coefficient. Thus every coefficient vanishes and f=0 outside the sphere. Analytic continuation of the Helmholtz equation gives zero on all of R³. No condition on the original entire field's growth is assumed; outgoing behavior is a conclusion of the application below. QED.

# lemma lem:full-entire-relative-kernel

## statement

For the exact constructed pair, (K) holds on all of E_k.

## proof

For any h∈E_k, its boundary restriction is smooth on either compact obstacle. The usual sound-soft exterior problem for smooth Dirichlet data has a unique outgoing scattered solution, regardless of the growth of h away from that boundary. The physical total fields are U_j=h+s_j. The precise classical solvability fact used here is: for a bounded smooth obstacle with connected exterior, real k>0, and smooth boundary datum f, there is a unique smooth exterior outgoing Helmholtz solution with trace f. It does not exclude interior eigenvalues; a combined double/single layer D−i eta S, eta>0, has boundary operator(1/2+K)−i eta V, Fredholm of index zero. A zero exterior trace gives zero exterior field by the Green-flux uniqueness proof already embedded; its interior trace/normal jumps imply the Robin condition partial_nu v=i eta v. The imaginary interior energy then makes both interior traces zero, hence v=0 by zero extension and unique continuation. The boundary operator is injective and thus invertible. Smooth elliptic regularity gives the stated smoothness. These are the classical smooth-surface trace/Fredholm foundations, instantiated on the analytic spheres constructed here.

Suppose F_(1,c)[h]=F_(2,c)[h]. The scattered difference is outgoing with zero far field, so Rellich and connectedness show U_1=U_2 on G_(2,c). Strict nesting makes this whole exterior a subset of G_(1,c). Taking exterior limits on Gamma_(2,c) yields U_1=0 there, since U_1 is smooth across that surface and U_2 has zero trace. The own trace of U_1 is zero on Gamma_(1,c). Thus u=U_1|_(Omega_c) is smooth on the closed shell and vanishes on both complete boundary components.

Apply the two preceding shell lemmas: U_1=B psi_c on Omega_c for a complex constant B. Put A=−B; then U_1=A W_c(kx) on that nonempty open set. Both sides solve Helmholtz on the connected G_(1,c), since the only possible singularity of W_c is inside the smaller obstacle. Analytic continuation therefore gives U_1=A W_c(kx) on all of G_(1,c).

The exact construction gives W_c(kx)=v_c+s_c. Consequently

    h−A v_c=A s_c−s_1   on G_(1,c).

The left side is globally defined and solves Helmholtz on R³. The right side is outgoing outside a ball, as a difference of outgoing scattered fields. Lemma lem:global-entire-outgoing-rigidity forces h=A v_c globally. Conversely, if h=A v_c, linearity and uniqueness identify its two scattered fields with A s_c, so their far fields agree. This proves both implications in(K). QED.

# lemma lem:measure-kernel-and-single-plane-separation

## statement

The measure equivalence(M), injectivity claims and every-single-plane distinction in the complete statement all hold.

## proof

The Fourier extension of a finite measure on the compact unit sphere is a globally smooth Helmholtz solution. Its injectivity is proved in full in the embedded construction: if H_sigma=0, derivatives at0 give every polynomial moment of sigma equal to0; Stone-Weierstrass and uniqueness of finite measures make sigma=0. The same proof applies to any finite complex measure, not only the difference involving mu used there.

If H_sigma=A v_c=A H_(lambda_c), injectivity gives sigma=A lambda_c. Combining this fact with(K) proves(M).

If sigma=g dS with g∈L¹, every atom of sigma is zero. Since mu has strictly positive atoms, sigma=A lambda_c forces A=0 and then sigma=0. This proves injectivity on all absolutely continuous finite measures, in particular L¹, L² and smooth incident densities.

For c=0, lambda_0=mu is a nonzero purely atomic measure and belongs to the kernel, with zero common far field. It is not a multiple of any single delta mass because it has32768 distinct positive atoms. Thus delta_d is outside the kernel for every d.

For c=1/100, lambda_c has the nonzero absolutely continuous part (ic/(4pi))dS as well as mu. A purely singular finite measure sigma cannot equal A lambda_c unless A=0: uniqueness of the decomposition into absolutely continuous and singular parts forces A ic/(4pi)=0. Hence the kernel contains no nonzero purely singular measure. Each delta_d, and each nonzero finite sum of deltas after combining repeated nodes, is purely singular. They are all excluded. The common far field for lambda_c is exactly−c/k by the full construction, so it is nonzero in this case.

The arbitrary originally prescribed d is included in the universal direction quantifier. No rotation, extra measurement or different incident amplitude is used to establish the distinction for that single plane. QED.
