# Role B: strictly nested shell and cyclic-sector obstruction

Author checkpoint, 2026-10-02. RH_MODE=RETHLAS_ONLY. Requested model gpt-6-astra, effort ultra; backend UNKNOWN. Branch C097-B-shell-cauchy. No verification has been requested by this author.

## Actual geometry and fixed experiment

Fix k>0, d in S², p(x)=exp(ik d·x) with coefficient one. Let D1,D2 be smooth bounded embedded-ball interiors, with connected own exteriors, cl(D1) compactly contained in D2. Every actual material wall is sound soft. Let Gamma_j=boundary D_j, nu_j the material outward normal, and Omega=D2\cl(D1). Strict separation makes this a smooth bounded shell; no wall is shared. Its outward normal is -nu1 on Gamma1 and +nu2 on Gamma2. Uj=p+sj is the actual exterior field, and only sj is outgoing.

If full far fields agree, Rellich and connectedness of G2 give U1=U2 in G2. Thus u=U1 restricted to Omega is a Dirichlet eigenfunction at k², with complete Cauchy data

    (u,partial_nOmega u)|Gamma1=(0,-q1),
    (u,partial_nOmega u)|Gamma2=(0,+q2),
    qj=partial_nu_j Uj on Gamma_j.

Both qj are actual densities under the same p. U1 is never evaluated in D1; U2 is never evaluated inside D2. Smoothness of U1 across Gamma2 in its own fluid and equality outside identify the second normal derivative. For any complete orthonormal real Dirichlet eigenbasis phi_a of Omega, u is the sum over the ENTIRE eigenspace lambda_a=k², and the same coefficient vector gives both normal datasets. Spectral resonance or multiplicity alone is insufficient.

## Declared substantial subclass

Choose a line L=c+R e, unit e, with d not parallel to e. Suppose BOTH materials are invariant under the same rotation Q through 2pi/N around L, N>=2. Continuous axial symmetry is not assumed. Put R=max_{cl D2} dist(x,L), finite positive, and mu=floor(N/2).

For the pullback T v(x)=v(Qx), let

    P_r=(1/N) sum_{j=0}^{N-1} exp(-2pi i r j/N) T^j,
    mu_r=min_{ell in Z}|r+ell N|.

These are exact projections on all residue-class angular modes, not finite angular truncations. Normals and Dirichlet operators commute with the projections because the entire actual geometry has the symmetry.

## First nonautomatic calculation

For v in H_0^1(Omega) with Tv=exp(2pi i r/N)v, extend v by zero to R³. Its cylindrical Fourier expansion has ALL angular indices m congruent to r mod N, including both signs and the full tail. Parseval gives

    integral_Omega |grad v|² >= integral rho^(-2)|partial_theta v|²
                           >= (mu_r²/R²) integral_Omega |v|².

Zero extension is crucial: a merely C_N-invariant shell need not contain entire angular circles. The complete zero trace on BOTH walls makes the extension H¹ and justifies this calculation. No extension of a physical Helmholtz field through solid is asserted.

If mu_r>kR, the shell has no eigenfunction at k² in sector r. Yet P_r p is a nonzero sum of N distinct oblique plane waves, so the actual projected total field cannot vanish on any fluid open set: otherwise continuation would make -P_r p outgoing. Establishing this latter contradiction and checking all trace identifications is the current direct-proof task.

## Scope and first open arrow

Candidate finite-symmetry exclusion: equality is impossible if floor(N/2)>kR and d is oblique to L. It permits large bodies, nonaxisymmetric lobes, all shell multiplicities, and no shared walls. It is a declared subclass, not general SC/CB uniqueness. Continuous axial symmetry would imply the criterion by choosing arbitrarily large N.

The first open arrow beyond this mechanism is obtaining a comparably coercive sector for arbitrary nonsymmetric strictly nested geometries while keeping the actual fixed p; no such sector is presently available. Axial incidence has no nontrivial cyclic incident sectors and is not covered.
