# SCOPED proof: rank-one physical kernel and spectral-exception obstruction

Status: complete candidate for precisely STATEMENT.md. It is not a proof of the original problem.

## Dependencies and conventions

Angular pairing is linear, with no conjugation. L² inner products are linear in the first variable. F_D uses the normalization in STATEMENT.md. The Hilbert adjoint is denoted F_D*. The usual smooth-boundary physical scattering facts used below are:

- A smooth compact sound-soft obstacle with connected exterior has a unique radiating solution for each smooth Dirichlet boundary datum. An outgoing solution with zero far field vanishes outside a containing ball (Rellich uniqueness); analytic unique continuation propagates that equality on the connected exterior.
- Helmholtz solutions are real analytic in their open domains. On smooth bounded Dirichlet domains, weak Dirichlet eigenfunctions are smooth up to the boundary.
- The physical far-field kernel is smooth in both angular variables. On L²(S²), the physical lossless scattering operator S_D=I+ikF_D/(2π) is unitary.

These are standard direct-problem facts, not inverse uniqueness assumptions. A primary source for the exterior problem and scattering-operator convention is Albicker and Griesmaier, “Monotonicity in inverse obstacle scattering on unbounded domains,” Inverse Problems 36 (2020) 085014, DOI 10.1088/1361-6420/ab98a3, paper_id=Albicker-Griesmaier-2020, arXiv id not provided. Its Lemma 2.1 gives the unique radiating exterior mixed solution for H^{1/2} Dirichlet data and H^{-1/2} Neumann data on disjoint Lipschitz obstacle parts with connected exterior; the present application has no Neumann part and smooth boundaries. Section 2 defines its far-field operator and states unitarity. Its three-dimensional convention is u^s=(1/(4π))exp(ikr)F_article/r+O(r⁻²), so F_article=4πF_D and its S=I+2ik|1/(4π)|²F_article is exactly I+ikF_D/(2π). The source's definitions and these statements were read from both the downloaded preprint and published PDF. No monotonicity inequality is assumed in this proof.

For completeness, an entire Helmholtz solution that is outgoing is zero: Green's identity in a ball has zero imaginary interior term, so the outgoing asymptotics give k times the squared far-field norm equal to zero in the limit; Rellich then gives exterior zero and analytic unique continuation gives global zero.

For any distribution g on the compact sphere, v_g is entire real analytic in x and solves Helmholtz. A distribution has finite order, which permits differentiation of exp(ikx·ω) under the pairing on compact spatial sets. It therefore provides smooth data on every fixed compact boundary. The physical solution and far field for such g are well-defined by the same exterior problem, and agree with application of the smooth far-field kernel to g. All distributional extensions below are only of smoothing operators or of identity plus a smoothing operator.

The map g↦v_g is injective. Indeed v_g is the inverse Fourier transform, up to a nonzero convention-dependent constant, of the pushforward of g under the smooth embedding ω↦kω. Fourier transformation is injective on tempered distributions; pushforward under this embedding is injective because each smooth test function on the sphere extends to an ambient smooth test function near the radius-k sphere. Thus v_g=0 implies g=0.

## 1. Geometry and the sign of the annular field

Antipodal invariance makes V real valued on real space. Finite atomicity makes it real analytic and gives (Δ_y+1)V=0.

At r equal to any endpoint of I1 or I2,

    |sin r/r| = sin(1/4)/r > sin(1/4)/7 > 1/32.

Here sin(1/4)≥95/384 and 95/2688>1/32. The endpoints lie in (0,7). The assumed error <1/50 therefore preserves the endpoint signs: positive then negative on I1, negative then positive on I2. The radial derivative assumptions give one and only one zero in the interior of each band. The analytic implicit-function theorem gives analytic r_a on every spherical chart; uniqueness glues the chart functions.

The graphs are positive, embedded analytic radial graphs, and their entire bounded interiors are D_a. Since π+1/4<2π−1/4, closure(D1)⊂D2. Their exteriors are connected by outward radial paths to a large sphere. The annulus C is diffeomorphic to S²×(0,1) by interpolation between its two positive radial graphs; in particular it is connected and smooth.

We now prove a stronger sign conclusion than the existence of the two zero surfaces. For

    π+1/4 ≤ r ≤ 2π−1/4,

one has sin r≤−sin(1/4) and r<7. Consequently

    sin r/r ≤ −sin(1/4)/7 < −1/32,

and V(rθ)<−1/32+1/50<0. On the part of I1 beyond its zero, strict decrease makes V negative; on the part of I2 before its zero, strict increase also makes V negative. These three intervals cover every radius strictly between r1(θ) and r2(θ). Thus V(kx)<0 throughout C.

Set φ=−V(kx). It is a smooth strictly positive solution of (Δ+k²)φ=0 on C, with zero whole-boundary values. The nonzero radial derivative on each zero surface implies ∇φ≠0 there. Because φ is constant zero tangentially, its gradient is normal, so ∂νφ≠0 on every boundary point. Scaling by k>0 preserves these statements.

## 2. The exact principal eigenspace

For η∈C_c^∞(C), direct expansion and integration by parts give the ground-state identity

    ∫_C (|∇η|²−k²|η|²)
      = ∫_C φ² |∇(η/φ)|² ≥0.                     (1)

The quotient is smooth on the compact support since φ>0 there. Density extends the inequality to all H_0¹(C). Since φ∈H_0¹(C) and testing its equation against itself gives equality, the Rayleigh infimum is k². Thus k² is the first Dirichlet eigenvalue, and there are no eigenvalues of −Δ−k² below zero.

We prove simplicity explicitly. Let z∈H_0¹(C) be a complex weak eigenfunction at k². Smooth-boundary elliptic regularity gives z∈C^∞(closure C). The quotient q=z/φ extends smoothly to the boundary. To see this locally, choose smooth boundary normal coordinates with signed distance t. Both z and φ vanish at t=0, so the elementary integral division formula gives z=t z1 and φ=t φ1 with smooth z1,φ1. The boundary nonzero normal derivative says φ1≠0, hence z/φ=z1/φ1 is smooth in a collar. Interior positivity covers the rest.

The equations for z and φ imply

    div(φ²∇q)=φΔz−zΔφ=0.

Multiplying by bar(q) and integrating over the smooth bounded C yields

    ∫_C φ²|∇q|²
       = ∫_{∂C}φ² bar(q)∂νq =0.

The boundary term vanishes because q and its derivative are bounded and φ=0. Therefore ∇q=0 inside C. Connectedness makes q constant, so z is a complex multiple of φ. This proves the first assertion without assuming spectral simplicity.

## 3. Classification of the full physical distributional difference kernel

Let g∈D'(S²) satisfy (F_D1−F_D2)g=0. Both physical fields use the same entire incidence v_g. Their outgoing scattered parts have equal full far fields. Rellich and connectedness of G_D2 imply that their total fields agree throughout G_D2, because D1 is strictly inside D2.

The field U_D1,g is defined smoothly on an open neighborhood of closure C except for its own smooth inner Dirichlet boundary, where it is smooth up to the boundary. It is zero on ∂D1 by its physical condition. On ∂D2 its trace is zero because its exterior values agree with U_D2,g. Thus U_D1,g restricted to C belongs to H_0¹(C) and solves the Dirichlet eigenvalue problem at k². The preceding simplicity result gives

    U_D1,g = c V(kx) on C

for some complex c. Both sides solve Helmholtz on connected G_D1; unique continuation gives the equality throughout G_D1.

It follows that the scattered field for g is

    u_D1,g^s = cV(kx)−v_g(x)

throughout G_D1. The right side is an entire Helmholtz solution. Its exterior restriction is outgoing because it is the physical scattered field. The entire-outgoing uniqueness fact above makes it zero everywhere. Hence v_g=cV(kx)=v_{c g0}, and angular injectivity gives g=cg0.

Conversely, V(kx) vanishes on both whole boundaries. For incidence g0 the zero scattered field satisfies all exterior conditions for each obstacle, so physical uniqueness gives F_D1g0=F_D2g0=0. Linearity proves the full kernel equality.

A nonzero multiple of g0 cannot be an L² density, since it assigns nonzero mass to an atom and surface measure does not. Nor can it equal one delta: g0 has positive mass on at least two distinct atoms. This proves both stated exclusions. They hold for every d, including a direction that happens to be one of g0's atoms.

This exclusion is specific to the rank-one kernel proved here. It is not an assertion that distributional physical kernels are generally regular.

## 4. H annihilates the standing distribution

Write F=F_D1, α=k/(2π), and S=I+iαF. The smooth kernel lets these operators act on D'(S²). The identity S*S=SS*=I on L² also holds on distributions: subtracting I leaves a smoothing operator whose kernel is zero if it vanishes on all smooth densities.

Since Fg0=0, we have Sg0=g0. Applying S* gives S*g0=S*Sg0=g0. Because S*=I−iαF*, it follows that F*g0=0. Hence

    H g0 = −(F+F*)g0/2 =0.                         (2)

If Hψ=λψ with λ≠0, then ψ is smooth because H is smoothing and ψ=λ⁻¹Hψ. Self-adjointness and (2) give

    ⟨g0,bar(ψ)⟩=0.                                (3)

This is a weighted cancellation over the many atoms of g0. It does not assert that ψ vanishes at each atom separately.

## 5. Actual spectral-exception obstruction

The ball B of radius 1/k lies strictly inside D1 since r1>π−1/4>1. On its boundary,

    V(kx)>sin(1)−1/50 ≥ 5/6−1/50 =61/75>0.

Thus

    ||v_g0|∂B||_{L²(∂B)}>0.                        (4)

Suppose the inequality in assertion 3 holds for some c>0 and some indicated E. Choose an orthonormal basis ψ1,…,ψm of E. Each vector is a finite linear combination of nonzero-eigenvalue eigenfunctions; it is smooth and satisfies (3).

Let g_ε be smooth positive approximate-identity regularizations of the finite measure g0, preserving bounded total mass, so g_ε→g0 in D'. Define

    f_ε = g_ε − P_E g_ε.

Every f_ε lies in E^⊥∩L². By (3), the finitely many coefficients of P_E g_ε tend to zero. Hence f_ε→g0 in D', and f_ε has uniformly bounded distribution order (indeed the regularizations have bounded measure norm, and the subtracted finite smooth term tends to zero).

Because H has a smooth kernel, Hf_ε→Hg0=0 in C^∞. Pairing against the uniformly bounded distributions f_ε therefore gives

    ⟨Hf_ε,f_ε⟩ → 0.

The Herglotz trace map sends distributions continuously into C^∞(∂B): differentiate its smooth compact-boundary kernel under the pairing. Hence

    v_fε|∂B → v_g0|∂B in L²(∂B).

Taking the limit in the assumed inequality gives

    0 ≥ c ||v_g0|∂B||²,

contradicting (4). This proves assertion 3.

The contradiction concerns an exception space built solely from nonzero spectral modes of H. It leaves intact a valid finite-rank monotonicity estimate with a different, PDE-dependent exception space. It also does not identify an exception space for H−A*A with the negative spectral space of H.

## 6. Exact application and scope boundary

The supplied T1 proof gives exactly the assumed error bound and derivative bounds for its explicit M=N=2048 grid and weights. That proof has unchanged SHA256 338a53945708326898be2c51c2df5797394b8831ca9187c7dafd3048e2284a60, and its supplied response is correct/0 critical errors/0 gaps for T1 only. The present selected theorem treats the zero-band properties as explicit hypotheses; its new content is the exact annular resonance, complete distributional kernel classification, and spectral-exception obstruction. It does not re-establish the grid estimates or promote any unsupplied T1b/T2 assertion.

No step concerns an arbitrary original obstacle pair beyond the standard physical solution theory. For general pairs a mismatch eigenspace may have dimension at least two and its exteriorly extendible modes may have different angular data. The original fixed-single-plane-wave problem remains unresolved.
