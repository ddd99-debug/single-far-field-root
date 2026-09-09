# Actual tests and their mathematical scope

None of the tests below constructs alternative B or disproves alternative A.

## 1. Spectral reality is false

Claim tested: a complex Dirichlet eigenfunction of the real Laplacian must be real, or at least have a fixed phase.

Let j₁(t)=sin(t)/t²−cos(t)/t and w(x)=j₁(k|x|)(x₁+i x₂)/|x|. Its singularity at zero is removable by its power series. The spherical Bessel equation gives (Δ+k²)w=0. For every positive root α of j₁, the entire sphere |x|=α/k is a common zero of Re w and Im w. The real components are independent. Thus the fixed-phase claim is false, even on a smooth ball with analytic boundary. Every real phase projection changes sign. The circulating current is

    Im(conjugate(w)∇w) = (j₁(kr)/r)²(−x₂,x₁,0).

It is nonzero and tangent to the concentric spheres. Zero normal flux does not force zero current. This field is O(r⁻¹), so it cannot be the prescribed plane wave plus an outgoing O(r⁻¹) field. Details and the separate incoming-spectrum test are in PHYSICAL_BRIDGE_ATTACK.md.

The public withdrawn paper arXiv:1610.03237v7 makes the false real-eigenfunction implication in the proof of Theorem 1.1, Case 2 immediately after (3.3). Its v8 arXiv page independently records withdrawal and a proof gap. The failure of that proof is not a counterexample to the original inverse problem.

## 2. Radiation does not rule out phase winding

For the exact fixed k,d and any R>0, define on R³\{0}

    F(x)=exp(ik x·d)−R exp(ik(|x|−R))/|x|.

The second term is an outgoing spherical wave, solving Helmholtz away from the origin; its Sommerfeld defect is O(r⁻²). The incident plane-wave coefficient is exactly one. Multiplying by exp(−ik x·d), which has a global phase and hence contributes zero closed-loop winding, gives

    exp(−ik x·d)F(x)=1−(R/r)exp(ik(r−R−x·d)).

A zero therefore requires r=R and x·d=2πn/k for an integer n. The full zero set is finitely many latitude circles, with possible degenerate polar points. In particular it contains the equatorial circle r=R, x·d=0.

Near any equatorial point, choose transverse coordinates s=r−R, t=x·d. Their gradients are independent there. The displayed expression is

    s/R+ik(t−s)+O(s²+t²).

The real Jacobian from (s,t) to (Re,Im) is [[1/R,0],[−k,k]], with determinant k/R>0. On a sufficiently small positively oriented transverse circle the linear map is nonzero and has degree +1; the quadratic remainder is smaller than its minimum modulus, so the straight-line homotopy preserves that degree. Thus a loop with exact winding +1 exists.

This is an exact counterexample to **radiation ⇒ no winding**, including the prescribed single plane wave. It is not a sound-soft scattering construction: its zero set contains no two-dimensional boundary patch, so it cannot supply any nonempty smooth sound-soft obstacle boundary. The pole at the origin is another explicit distinction from an entire field.

## 3. Two nodal spheres cannot carry the same single-plane-wave field

The spherical construction above invites replacing its incident field by the prescribed plane wave while retaining two concentric zero spheres. The exact degree-0 and degree-1 angular projections already preclude this. The complete calculation appears in PHYSICAL_BRIDGE_ATTACK.md; no finite-mode matching is offered as a positive construction. A contradiction from necessary modes is sufficient to reject this particular mechanism, but says nothing about arbitrary nonspherical obstacles.

## 4. Actual exploratory physical-sphere computation

The first executable probe failed immediately because the installed permitted interpreter lacks numpy. Its source and real error were preserved in sphere_vortex_probe.py and logs/relay001/continuation_009/sphere_vortex_probe_failed.txt. No package or interpreter was installed or replaced.

A separate standard-library implementation evaluated truncated spherical harmonic series for the genuine coefficient-one sound-soft ball solution. The computation used dimensionless a=kR, r=k|x| and μ=d·x/|x|; this changes variables only in an auxiliary test, with physical reconstruction U(x)=F_a(k|x|,d·x/|x|). It searched for charged phase-grid cells at a=0.5,1,2,5,10,20 on a 170×230 grid with r∈[a+0.02,a+22.02] and μ∈[−0.999,0.999]. It found zero charged cells in all six cases.

This result has no rigorous error or tail bound, no exhaustive search, and no interval certificate. It does not prove that any of these fields is zero-free. It does not establish anything about general smooth obstacles. The complete code is sphere_vortex_probe_stdlib.py; actual output is logs/relay001/continuation_009/sphere_vortex_probe_stdlib.json.

## Surviving gap

The necessary winding theorem survives these attacks, and the radiation-only exclusion is false. A stronger exclusion would have to use the full smooth sound-soft obstacle boundary condition together with the incoming plane wave. No such exclusion or exact ambiguous physical pair has been obtained.
