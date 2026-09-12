# Incomplete working blueprint — original target unresolved

Terminal verdict: CHECKPOINT. This file is not a complete proof and must not be submitted as one.

# Lead research: the general physical gap

Terminal verdict: CHECKPOINT. Original target: UNRESOLVED.
RH_MODE=RETHLAS_ONLY. Exposure=FRESH_CONTEXT_POST_REVEAL_REASSESSMENT.
All mathematical roles were requested as gpt-6-astra / ultra. Effective backend identity is UNVERIFIED.
This is fresh work on the supplied statement and reference packet. It is not a blind or final nonauthor audit.

## Scope and input integrity

The fixed k>0, d in S², incident coefficient one, full complex far field, smooth whole obstacle boundary, and connected individual exteriors are unchanged. Neither obstacle nor its boundary is assumed connected. No finite-source representation is imposed.

The problem and reference ORIGINAL_STATEMENT.md have identical SHA256:
842743f38b9623da11fbfd14577aced17d6bbc5c34be78e94111ab6fd5d26011.

Actual native memory_init preceded mathematical reasoning. Actual search_arxiv_theorems was used for the spectral, current, source, crossing, and time-reversal claims. The two support roles were bounded and did not spawn further agents. All produced artifacts and downloaded literature are inside this workspace.

## Definitions

L=Δ+k². Write p(x)=exp(ik d·x).
For a physical obstacle D, ν is the unit normal pointing from D into its exterior, q_D=∂ν U_D is the exterior normal derivative, and T_D is U_D in G_D and zero in D. Its continuous value on ∂D is zero.

The outgoing fundamental solution is Φ(x,y)=exp(ik|x−y|)/(4π|x−y|), so L_x Φ=−δ_y. Let S_Σ q(x)=∫_Σ Φ(x,y)q(y)dS_y.

For formulas in this note normalize the far field by u^s(rω)=exp(ikr) A(ω)/r+O(r⁻²). This merely fixes the same normalization for both obstacles; equality is preserved if the original normalization multiplies both patterns by the same nonzero constant.

## General reduction reconstructed, including nonnested configurations

Let E be the unbounded component of G_1∩G_2. Equal far fields imply U_1=U_2 in E by exterior Rellich uniqueness and analytic continuation. They are not assumed equal in bounded common-exterior holes.

Define Ω_j=G_j\closure(E). These are bounded open sets. If D_1≠D_2, at least one Ω_j is nonempty. On every ∂Ω_j, U_j has continuous zero values: a point either lies on its own obstacle boundary or, while inside G_j, is approached through E at the other obstacle's boundary. The latter uses equality only in E.

On each connected component C of Ω_j, both Re U_j and Im U_j belong to H_0¹(C), even when crossing or tangent boundaries make C non-Lipschitz. Indeed scalar truncations sign(v)(|v|−ε)_+ have compact support inside C and converge in H¹; this gives the claim without assuming a trace theorem on C.

Both components solve the weak Dirichlet eigenvalue problem at k². A real linear relation a Re U_j+b Im U_j=0 on C analytically continues to connected G_j. Along x=t e and x=t e+πd/(2k), e perpendicular to d, the physical asymptotics give a=0 and b=0. Thus every C carries two independent real eigenfunctions. There can be only finitely many such components: normalize one eigenfunction on each component and zero-extend to a containing ball; infinitely many would contradict compactness of H_0¹ into L².

The complete geometric and Sobolev proof is in ../support_mismatch_20260912/RESULT.md. This reconstructs established mismatch/eigenfunction ideas. It is not claimed as a new solution, and k² need not be a simple eigenvalue.

## Exact general physical source formulation

### Distributional source identity and its converse

The zero extension has
    L T_D=q_D δ_{∂D}.
To check the sign, integrate T_D Lψ over the exterior for a compactly supported test ψ. Its boundary normal is −ν, so the Dirichlet boundary term is +q_D ψ.

Consequently
    T_D=p−S_{∂D}q_D                                           (1)
throughout R³ in distributions and pointwise away from the boundary. Indeed the difference between the two sides solves L globally and is outgoing outside a ball, hence vanishes by global regularity and radiating uniqueness. In particular,
    S_{∂D}q_D=p throughout D.                                (2)

Conversely, for an admissible smooth D and a smooth density q, (2) makes p−S q vanish in D and, by continuity of the single layer, on ∂D. In G_D it solves L=0 with outgoing scattered part −S q, so exterior Dirichlet uniqueness identifies it with the physical solution. The normal-derivative jump then identifies q with its physical density. Thus the interior reproduction condition is an exact way to retain coefficient-one physical incidence; it is not just a generic boundary source condition.

For two obstacles define μ=q_1δ_{∂D_1}−q_2δ_{∂D_2}. Equal far fields imply
    μ̂(kω)=0 for every ω∈S²,
    w=T_1−T_2=−S μ,
    Lw=μ.                                                    (3)
Rellich makes w zero outside a sufficiently large ball. Each zero extension is locally H¹, so w is a compactly supported H¹ function. These formulas remain valid at crossings and for disconnected obstacles; no common analytic continuation through the obstacles is used.

The equations also force w=0 in D_1∩D_2. This does not imply w=0 elsewhere: Lw has sources on the two boundary sheets, across which unique continuation of a source-free equation is inapplicable.

### What the radiation quadratic form actually says

For a compact smooth surface density q,
    Im ∫ bar(q) S q
       = k/(16π²) ∫_{S²}|∫ exp(−ikω·y)q(y)dS_y|² dω ≥0.       (4)
This follows directly from
    Im Φ(x,y)=k/(16π²)∫_{S²}exp(ikω·(x−y))dω.
For a sum of surface densities use the same formula with distributional surface integrals. For μ in (3), its right side is exactly zero. Therefore positivity in (4) is semidefinite, not an injection of all surface sources.

For physical q_D, (2) and A(ω)=−(4π)⁻¹∫exp(−ikω·y)q_D(y)dS give
    4π Im A(d)=k∫|A(ω)|²dω.
This is the optical theorem in the normalization above. Equal A makes these identities equal and provides no strictly positive norm of w.

For compact w in (3), the distributional energy is
    ∫ bar(w) μ = −∫|∇w|²+k²∫|w|².                           (5)
It is real and indefinite on compact H¹. On the same smooth ball of radius R=2π/k, the radial functions φ_n(r)=sin(nπr/R)/r, with removable values at zero, have λ_n/k²=n²/4 and squared L² norm 2πR. The right side of (5), divided by k²||φ_n||², is respectively 3/4, 0, and −5/4 for n=1,2,3. These n=1,3 tests alone allow volume forcing, so they do not test the full surface-only source class of (3).

A stronger exact test was then constructed and proved in EXACT_SURFACE_ENERGY.md. With the same fixed k and outer radius R=3π/(2k), set u_a(r)=sin(kr)/sin(ka) for r≤a and sin(k(R−r))/sin(k(R−a)) for a≤r≤R, and zero outside; put w_a=u_a/r. Choosing a=π/(4k) or 3π/(4k) gives continuous compact H¹ fields, with Helmholtz forcing only on the two smooth spheres, and zero exterior radiation. Their energies in (5) are exactly −8πk and +8πk. Thus sign indefiniteness survives the genuine surface-only source equation. These are still auxiliary sources, not physical obstacle counterpairs: simultaneous interior plane-wave reproduction has not been supplied.

### An exact kernel and a necessary distinction

If Ω is a smooth bounded domain and φ is a Dirichlet eigenfunction with Lφ=0, let q=∂νφ with ν outward from Ω. Green's identity gives
    ∫_{∂Ω}exp(−ikω·y)q(y)dS_y=0   for every ω,
    S_{∂Ω}q=φ in Ω, and S_{∂Ω}q=0 outside closure(Ω).           (6)
The sign in the interior formula is positive: L(φ 1_Ω)=−qδ and L S q=−qδ. The difference is entire outgoing and zero.

Thus nonzero eigen-normal densities have exactly zero radiation. However adding such a density at a fixed obstacle changes S q inside by φ, and fails the interior condition (2). This distinguishes two statements:

- A bare radiation-kernel exclusion is false.
- Exclusion for the two different physical supports subject to (2) has not been proved or refuted here.

The second is the relevant general physical problem. A fixed-support uniqueness argument does not remove the differently supported mismatch potential.

## Exact time reversal: a second field but no infinite family

Define H a(x)=∫_{S²}exp(ikω·x)a(ω)dω and R A(ω)=overline(A(−ω)). Since
    S−bar(S) = 2i Im(S),
conjugating (1) in the physical exterior gives
    bar(U_D)=f_A−S_{∂D}bar(q_D),
    f_A=p_{−d}−ik/(2π) H(RA).                                (7)
The scattered field in (7) is outgoing with far field RA. It vanishes on the same whole obstacle boundary because bar(U_D) does. Thus two obstacles sharing A also share the actual entire incident field f_A and its outgoing response. This auxiliary illumination is deduced from the given data; it is not substituted for the original target.

For a general entire incident field f and far field B, the same operation sends
    (f,B) ↦ (bar(f)−ik/(2π)H(RB), RB).
Now overline(H(RA))=H A and R²A=A. Applying the operation again to (7) gives
    p_d+ik/(2π)HA−ik/(2π)HA=p_d.
It returns exactly to the original pair. Repeated conjugation and complex linear combinations therefore generate only span_C{U_D,bar(U_D)}. These two are independent by the physical argument above. This route stops at two eigenfunctions; it cannot invoke the contradiction obtained from infinitely many incident directions.

An additional exact algebraic counterattack tests whether reciprocity/unitarity alone repairs the step. Set
    S1=[[0,1,0],[1,0,0],[0,0,1]],
    S2=[[0,1,0],[1,0,0],[0,0,−1]].
Both matrices are symmetric unitary, share their first two columns, and differ. With F_j=(S_j−I)/(2i), both satisfy the normality and optical identity F_j−F_j*=2i F_j*F_j. The exact Fraction computation is in exact_tests.py. These are explicitly auxiliary matrices; no realizability as obstacle scattering operators is asserted.

## Direct comparison, phase, and stress attacks

### Why dividing by the incident wave loses positivity

For V=U/p,
    div(p²∇V)=0.
On a bounded Dirichlet eigenregion, integration against bar(V) gives
    ∫ exp(2ikd·x)|∇V|²=0.                                    (8)
There is no positive weight. Taking real parts inserts cos(2kd·x), with no sign at arbitrary size.

A nonzero real Dirichlet eigenfunction on a ball, divided by the same nonvanishing plane p, satisfies (8) exactly. Thus nonvanishing of a complex p is insufficient to replace positivity of a real comparison function.

Away from zeros, writing U=R exp(iφ) gives
    (Δ+k²)R=R|∇φ|²≥0,
the opposite sign to the needed positive supersolution. Moreover a positive supersolution of L on an entire physical exterior is impossible for k>0: the exterior contains balls of arbitrarily large radius. On such a ball a positive supersolution would force k²≤λ_1=π²/R² by the ground-state transform, a contradiction for large R.

### What current and stress leave open

The current J=Im(bar(U)∇U) is divergence free. On a smooth complete Dirichlet wall it vanishes, but that does not exclude circulation inside. The tensor
    T_ij=2 Re(∂iU ∂jbar(U))−δ_ij(|∇U|²−k²|U|²)
is divergence free. On a smooth bounded Dirichlet region,
    ∫_{∂Ω}|∂νU|²ν=0,
    ∫_{∂Ω}(x·ν)|∂νU|²=2k²∫_Ω|U|²,
    ∫_{∂Ω}x×ν |∂νU|²=0.                                    (9)
These follow by integrating div T, div(Tx), and the angular-momentum current; at the boundary Tν=|∂νU|²ν and in the interior the trace integrates to 2k²||U||². None is contradictory. Translation has normals of both signs; dilation has a positive right side. We do not assume the actual mismatch boundary is smooth enough to use these surface formulas without a separate weak argument.

At the original fixed k, take a root ρ∈(π,3π/2) of sinρ−ρcosρ=0. Then
    F(x)=j_1(k|x|)(x_1+i x_2)/|x|
is an exact entire Helmholtz field vanishing on |x|=ρ/k. Its real and imaginary parts are independent and its current is
    [j_1(kr)/r]²(−x_2,x_1,0).
This is a nonzero circulating current with zero boundary flux; its phase winds around the axis. It refutes the phase-lift and zero-current shortcuts. It is not physical for the original illumination: F=O(1/r), whereas U=p+O(1/r).

### Crossing is a genuine additional issue

The exact local solution sin(kx/√3)sin(ky/√3)exp(ikz/√3) has independent real/imaginary parts and two complete zero planes crossing at a right angle. It is not a one-plane-plus-outgoing field.

For a solution analytic in a full neighborhood, two transverse smooth zero surfaces force a rational dihedral angle through the leading homogeneous harmonic polynomial. The full proof and the primary literature applicability check are in ../support_mismatch_20260912/CROSSING.md. This does not remove rational crossings; nor may full-neighborhood continuation be assumed at every physical intersection. The filled-mismatch argument above already avoids this continuation assumption.

## Why the finite-multicentre suggestion was not selected

The arbitrary physical representation is the continuous layer integral (1), with density constrained by (2). It is not a finite sum of algebraic coefficients times finitely many distance exponentials. Even the plane-wave scattering solution for a sphere uses infinitely many angular modes. There is no established finite transcendence-degree or finite differential-rank boundary for the actual layer integral. Thus the proposed finite-multicentre Ax mechanism has no justified general bridge in this run. It was not pursued as the primary research object.

## Primary literature: what was actually used

Masaru Ikehata, “On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation,” arXiv:1912.05139, paper_id=Ikehata2012. The PDF and extracted text were downloaded inside downloads/general_physical_20260912 and read in full, including the proofs.

Theorem 1.2: in dimensions 2 or 3, a sound-soft C² obstacle with connected exterior, whose closure is contained in a known connected open Ω, is determined among such obstacles by one plane-wave far field at k≤k0 if there is real v∈C²(Ω) with v>0 and (Δ+k0²)v≤0. The definitions require real positivity, not complex nonvanishing. Proposition 1.1 states that on bounded connected Ω such a v exists exactly when k0²≤λ1(Ω). The proof uses div(v²∇(u/v)) and a maximum principle/positive energy. Therefore it imposes genuine spectral information absent from our target. Its Section 1.1 already describes the mismatch region, non-Lipschitz H_0¹ step, and conjugate-field independence. These reconstructed facts are not claimed as newly discovered theorems.

The support reports document their own downloaded/extracted primary sources and their exact scope checks. No claimed full-uniqueness abstract was accepted as a proof or used to settle the original target.

## First open arrow and next action

Exactly one first open arrow is retained:
    For arbitrary admissible D1,D2, physical densities satisfying
    S_{∂D_j}q_j=p_d throughout D_j and
    μ̂(kω)=0 for every ω
    imply D1=D2.

Equivalently for the current sufficient route, exclude every nonempty filled mismatch region carrying the restriction of the genuine physical field, rather than an arbitrary Dirichlet eigenfunction. The source formulation preserves nonnested/disconnected geometry and the full original incidence; it does not itself prove the arrow.

A concrete next mathematical action is to analyze the two interior reproduction constraints jointly on the source sheets: obtain an identity involving the mismatch potential w whose vanishing forces its full Cauchy data to vanish on an accessible sheet. Such an identity must distinguish the interior conditions (2) from the automatic nonradiating relation (3), survive non-Lipschitz filled mismatches, and avoid reducing to the indefinite energy (5) or the two-dimensional conjugation orbit. Alternatively construct supports/densities satisfying exactly these displayed equations; arbitrary nonradiating eigenlayers are insufficient.

## Verification and reproducibility

No complete proof of A or exact admissible pair for B was assembled. No original proof was submitted to the native verifier, and no blueprint_verified.md is created or claimed. No scoped verification was performed merely to accumulate auxiliary results. The exact analytic derivations above are research claims with explicit proofs and limitations, not a native-verifier pass or a final nonauthor audit.

Run exact_tests.py with the installed interpreter:
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe.
It uses only the Python standard library; exact_tests_output.json and exact_tests.log preserve the actual results. Existing pdftotext extracted the downloaded papers. Missing sympy/pypdf were not installed or replaced. Checksums cover the output files. Native append-only memory contains plans, direct attempts, counterexamples, failed paths, decisions, and branch state.


# Exact hostile test for the compact surface-source energy

Status: auxiliary exact counterattack within the general source route. Not an original physical counterpair.

Fix the original k>0. Let R=3π/(2k), and choose either a_−=π/(4k) or a_+=3π/(4k). For a chosen a define

    u_a(r)=sin(kr)/sin(ka),                         0≤r≤a,
           sin(k(R−r))/sin(k(R−a)),               a≤r≤R,
           0,                                    r≥R,

and w_a(x)=u_a(|x|)/|x|, with the removable value k/sin(ka) at x=0.

Both denominators are nonzero. The field is continuous at r=a since both formulas give 1 there, and at r=R since u_a(R)=0. At zero, sin(kr)/r has an even analytic power series. Hence w_a belongs to H¹(R³), has compact support, is smooth away from the two spheres, and solves (Δ+k²)w_a=0 away from those spheres. Its distributional source μ_a consists only of the normal derivative jumps on r=a and r=R; there is no volume source and no point source at zero. It is an exact nonradiating surface source, since w_a is identically zero outside r=R and −Sμ_a=w_a.

For any real radial w=u/r with u(0)=u(R)=0 and this regularity, direct expansion gives

    ∫|w|² dx=4π∫_0^R u² dr,
    ∫|∇w|² dx=4π∫_0^R (u')² dr.

Indeed r²(w')²=(u')²−(u²/r)', and the boundary terms vanish. Integration by parts separately on (0,a) and (a,R) therefore gives

    Q_a:=k²||w_a||²−||∇w_a||²
        =4π u_a(a)[u_a'(a+)−u_a'(a−)]
        =−4πk [cot(ka)+cot(k(R−a))].

For a_−, the angles are π/4 and 5π/4, so Q_−=−8πk.
For a_+, the angles are 3π/4 and 3π/4, so Q_+=+8πk.

Thus the form has both signs even on compact, piecewise Helmholtz fields whose entire forcing consists of smooth surface densities. The outer sphere and k are the same in both examples; both sources can be regarded as supported on the common union of the three spheres a_−,a_+,R, with zero density on the unused sphere.

This is stronger than testing the form on arbitrary compact H¹ functions: it retains the exact surface-only source equation relevant to a difference of zero-extended physical fields.

It still does NOT satisfy the two physical reproduction conditions S_{∂D_j}q_j=p_d inside two obstacles. No such densities or admissible physical counterpair are asserted. Consequently this test refutes coercivity derived solely from compactness, zero radiation, surface support, and the Helmholtz equation off the sources. It does not refute coercivity that genuinely exploits both nonlinear physical reproduction constraints.

Reproduce by the displayed radial differentiations and the exact cotangent values. exact_surface_energy.py checks the rational coefficients; no floating point values are used.



# theorem original_fixed_incidence_target

## statement

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.


## proof

Not established. No exact admissible pair for alternative B has been constructed. The preceding general reduction and physical source identities leave exactly one first open arrow: the simultaneous interior plane-wave reproduction constraints on two arbitrary admissible supports, together with their equal radiation, imply equality of those supports. Neither the semidefinite radiation form, the indefinite compact-source energy, nor the two-dimensional time-reversal orbit proves that implication. See RESEARCH_CHECKPOINT.md for the researched impasse and concrete next action.
