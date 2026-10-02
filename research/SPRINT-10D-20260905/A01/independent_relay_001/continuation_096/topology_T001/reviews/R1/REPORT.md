# R1 independent review of C096 submission01

Review evidence status: **CORRECT** for the frozen scoped theorem T/P/G/F, under its stated energy-trace convention. This is a nonauthor mathematical assessment, not a verifier-service result or canonical promotion.

Project terminal verdict: **CHECKPOINT**. CB = **UNRESOLVED**. SC = **UNRESOLVED**.

## Identity, isolation and exact binding

Role: fresh NONAUTHOR R1, first of at most two. RH_MODE = AUDIT_RH; no Lean. The instructed model/effort pair is gpt-6-astra / ultra, fork none. No model, subagent, theorem-search model, or verifier was invoked by R1. Runtime configuration was not inspected or changed, and this report makes no independent backend-identity attestation.

Review began at 2026-10-02T06:29:24Z. The freeze appeared during the initial permitted source reads. All conclusions below concern the following exact frozen bytes, copied into R1/frozen and hashed independently. Mutable author/lead source files are not the object of the verdict.

| File under evidence/submission01 | SHA256 | Bytes |
|---|---|---:|
| STATEMENT.md | cc37a3f4b593dc5b3d3a39dfec53a6cd6b0635781a7954e36f55d693f8102cb9 | 3282 |
| PROOF.md | d9a1ea3c3e4dd1cff95aa9085fda5205d2c9b29405167793c9505fd17c0c199a | 41904 |
| BINDING.json | c594165647db3ea757b95b2236d27b39f4c0a90706a99e61573474ba47ae3aaa | 1057 |

The first two computed hashes agree with BINDING.json. The complete frozen statement remains available verbatim in frozen/STATEMENT.md. Line numbers below refer to frozen/PROOF.md, whose final theorem reproduces that statement.

I read no author verdict file, other reviewer report, verifier response, historical acceptance record, or canonical control state. SOURCES.md was consulted to locate primary originals; its claims of prior checking were not evidence. Source originals were read directly. All ordinary writes are under reviews/R1; the sole additional write mechanism was the specifically requested append to native memory channel verification_reports, with role R1. No native memory reinitialization occurred.

## Scope and decision

T is uniqueness for **nested** smooth bounded connected materials with connected exteriors and a nonempty relatively open common material wall. P is emptiness of the **complete** edged-port matching relation for a proper pair in that class, and equivalence of that relation with actual same-data fields. G supplies the embedded-category topology and tree-handle calculation. F supplies positive-radius examples to which P applies, in both SC and CB-minus-SC.

I reconstructed the carrying chain for all four components. I found no unsupported implication in that chain. In particular this assessment is not restricted to a weaker collar assertion or to the topology result alone.

There are wording defects and unused overstatements in the frozen proof. They are itemized below, rather than silently repaired. None is needed to prove T/P/G/F. The energy interpretation of the exterior relation is essential and is expressly present in P1; a different interpretation allowing merely interior-local, non-energy singular solutions is not covered.

The one first open target arrow is:

> Scoped nested/shared-wall rigidity and its port obstruction -> resolution of unrestricted original CB or SC.

For nonnested pairs, equality is initially known only in the unbounded common-fluid component. For nested pairs with no open common wall, the closed common-wall set needed by the flat-contact step need not exist. These are two reasons the same extension arrow is open, not additional claimed theorems.

## Independent reconstruction of T

### 1. Connected boundary and a genuine transition chart

Let M=cl(D) and N=S^3\D. Smooth one-sided compact boundary supplies collars; M and N are compact orientable 3-manifolds with common boundary. The interiors and the closures have the same homotopy type. In particular no zero-thickness graph is substituted for material.

For a collar-open cover of S^3, the low-degree Mayer–Vietoris sequence gives

    0 -> H0(∂M) -> H0(M) ⊕ H0(N) -> H0(S^3) -> 0.

If M is connected, writing b=#π0(∂M), c=#π0(N) gives b=c. The boundary has finitely many components by compactness and its manifold charts. Thus connected exterior implies connected boundary. Conversely, connected M and boundary imply connected N; the interior is connected by the collar, and removal of infinity from a connected 3-manifold does not disconnect it.

Now put S_j=∂D_j and E0=int_{S1}(S1∩S2). If cl_{S1}(E0)=S1, then S1⊂S2 since S2 is closed. The inclusion of embedded two-dimensional surfaces is locally open, and compactness makes its image closed. Connectedness of S2 gives S1=S2. Since ∂D1∩D2 is then empty, D1 is both open and relatively closed in connected D2; hence D1=D2.

For a proper pair, F1=cl_{S1}(E0) is consequently nonempty, closed and proper. Connectedness gives a boundary point b of F1. This is the global-to-local step; it does not follow merely from a diagram of an attached tube.

At b, restrict a local defining function ρ2, negative inside D2, to S1. Because cl(D1)⊂cl(D2), this restriction is nonpositive and attains zero. Its tangential differential is zero. The normal orientation is fixed by D1⊂D2; the two surfaces cannot bound their material on opposite sides there. Projection along the outward normals of S1 therefore represents S2 as t=h(y), with h smooth and h≥0, on a smaller normal chart of S1.

Shrink the chart inside a tubular neighborhood so it contains only the relevant sheets. Then S1 is t=0, the exterior of D1 is t>0, and local coincident points are exactly h=0. Since b is a boundary point of F1, the chart contains points of E0 and points outside F1. Local interior/closure operations agree after shrinking away from the chart edge. This proves the local transition hypothesis actually used at lines 173–187.

### 2. Equality on the second wall and physical normal segments

For w=U1-U2=s1-s2 outside a large sphere, expand in every spherical harmonic Y_lm. Outgoingness gives

    w_lm(r)=c_lm h_l^(1)(kr),
    (f1-f2)_lm = (4π/k)(-i)^(l+1)c_lm.

Equality of the whole complex far field kills every coefficient, including all m≠0. Completeness gives zero outside the sphere; constant-coefficient elliptic analyticity propagates this into the unbounded common-fluid component. Nesting makes that component exactly G2, since G2 is connected.

In the normal chart, h(y)>0 puts the point Φ(y,h(y)) strictly in G1. Approach it from G2: U1=U2 there and U2 has zero trace, so U1(Φ(y,h(y)))=0. U1 also vanishes at t=0. The entire segment 0<t<h(y) lies in G1, not merely in a formal comparison coordinate set. It lies inside the fixed tubular chart and has no other D1 boundary sheet crossing it.

With v=U1∘Φ and g=v_t(·,0), the integral Taylor identity is therefore legitimate:

    0 = h g + h² ∫_0^1 (1-s)v_tt(y,sh) ds.

The bound is |g(y)|≤(sup|v_tt|/2)h(y), for h>0. The supremum is finite on a fixed smaller chart because U1 is smooth up to its own smooth zero-Dirichlet boundary. No regularity of D2\cl(D1), which can have a flat cusp, is used.

The boundary regularity assertion is applicable to the actual finite-energy scattering field: flatten the smooth wall, use tangential difference quotients in a smaller homogeneous Dirichlet half-ball, and recover second normal derivatives from the uniformly elliptic equation. Repeating gives arbitrary local H^m regularity, then C∞ up to the boundary by Sobolev embedding. There is no corner at the selected physical wall.

### 3. Selected tangent-ball contact, including thin positive sets

This is the delicate point, and it works as stated.

In the chart set F=cl(int{h=0}). Choose δ with a closed ball of radius 4δ about a boundary point of F inside the estimate region. Take q outside F within δ of that point. Then r=dist(q,F)>0 and r<δ; a minimizer p lies in the compact chart portion of F. Thus the tangent open ball B(q,r) avoids F and remains inside the region where the estimate holds. This local compactness justifies the nearest-point attainment even though F was originally only relatively closed.

The set {h>0} is dense in B(q,r): otherwise a nonempty open subset of B would lie in {h=0}, hence in int{h=0}⊂F. By continuity, |g|≤Ch on all of B. It is not necessary that {h>0} itself contain a cone.

Every derivative of h vanishes at p, since p is approached by interior zero points. Taylor estimates give h(y)=O(|y-p|^N) for each N. Writing e=q-p, for every direction ξ with e·ξ>0,

    |p+tξ-q|²-r² = t²|ξ|²-2t(e·ξ) < 0

for sufficiently small positive t. Hence g(p+tξ)=O(t^N) for all N in every direction of an open half-space.

If a derivative of g were nonzero, choose its least order j. The degree-j Taylor polynomial would vanish on that open half-space, so be identically zero, a contradiction. This argument also covers the order-zero term and complex g, by taking real and imaginary parts or the complex polynomial directly.

Thus the proof obtains a selected contact point with the full tangential zero jet of the physical Neumann datum. It does not assert this at every preselected cusp tip.

### 4. Full jet, harmonic lift and weak reflection

Normal coordinates give

    J v_tt + J_t v_t
      + ∂_α(JG^{αβ}v_β) + k²Jv = 0,     J>0.

All tangential derivatives of v(y,0) vanish, and all tangential derivatives of v_t vanish at p. Solve this equation for v_tt. After applying ∂_t^r ∂_y^α, the right-hand side uses v derivatives with at most r+1 normal derivatives. Induction on r, simultaneously for every tangential multi-index α, proves the full jet vanishes at (p,0). The increase of tangential derivative order is harmless because each induction level includes all α.

Introduce an additional coordinate ζ and set W(y,t,ζ)=e^{kζ}v(y,t). With

    A = diag(JG^{-1}, J, J)

in the order (y1,y2,t,ζ), the tangential/normal divergence contributes -k²J e^{kζ}v, while the ζ divergence contributes +k²J e^{kζ}v. Thus div(A∇W)=0, exactly, with no remaining potential. The positive exponential and its sign are correct.

For reflection write R=diag(1,1,-1,1). On t<0 put W_o(X)=-W(RX) and A_e(X)=R A(RX) R. Because A has no mixed t entries, this is exactly the even block extension prescribed in the submission. It is real, symmetric, locally uniformly elliptic and Lipschitz across t=0; smoothness across the reflection plane is not needed.

The trace of W is zero, so W_o is H¹. For a test function φ, changing variables on the negative half-ball combines the two weak integrals into the upper-half integral with test φ(X)-φ(RX), which has zero trace at t=0. That integral vanishes. Equivalently, J W_t has equal traces from the two sides and the outward interface normals have opposite signs. There is no surface delta term. This establishes the weak reflected equation, not just its two pointwise half-equations.

The flat jet gives |W_o(X)|≤C_N|X-X0|^N for every N. In dimension four, its squared L² integral is therefore O(r^{2N+4}), hence decays to every required order.

### 5. Exact GL86 import and completion of T

The original source is Garofalo–Lin, *Monotonicity Properties of Variational Integrals, A_p Weights and Unique Continuation*, Indiana Univ. Math. J. 35 (1986), 245–268; paper_id=DOI:10.1512/iumj.1986.35.35015; theorem_id=Theorem 1.2(i), assumptions (1.1)–(1.3); arXiv id: none.

Complete used statement: on a connected open Ω⊂R^n, n≥3, a real symmetric coefficient matrix A whose entries satisfy a common Lipschitz bound and whose quadratic form satisfies λ|ξ|²≤ξ·A(x)ξ≤λ^{-1}|ξ|² for some λ∈(0,1) has this property: every real H¹_loc weak solution of div(A∇u)=0 which satisfies ∫_{B_r(x0)}u²=O(r^N) for every natural N at an interior point x0 is identically zero.

I checked the original printed assumptions/theorem pages 245–246 and the relevant proof, pages 250–257, including the scanned pages. In the proof the metric-adjusted frequency has an exponential-factor monotonicity estimate. The height identity gives a fixed local doubling constant C; iteration gives I(R)≤C^j I(2^{-j}R). Choosing an infinite-order exponent greater than log_2 C forces I(R)=0. This requires no sign hypothesis on u and no coefficient differentiability beyond Lipschitz. The paper's convenient normalization that the domain contains a fixed ball is local and obtained by rescaling.

All hypotheses hold on a small connected four-dimensional reflected ball. Apply the theorem separately to Re W_o and Im W_o. The real matrix does not mix these equations. Therefore U1 is zero in an exterior open set. Analytic continuation through connected G1 gives U1≡0. Then s1=-p, impossible since |p|=1 whereas the outgoing scattered field is O(1/r). This proves T with the original unit plane wave.

## Independent reconstruction of P

### 6. Edge-energy trace space

For V_j={u∈H¹(Ω_j):Tr u=0 on W_j}, the kernel of Tr_S is exactly H¹_0(Ω_j): zero traces on S and W_j together mean zero trace on the complete Lipschitz boundary. The quotient is a Hilbert space and the orthogonal complement of the kernel provides a bounded linear lift.

The ordinary Lipschitz trace theorem used here is the H¹ -> H^{1/2} onto trace theorem with bounded lift and kernel H¹_0. Its half-space lift is the Fourier multiplier e^{-t sqrt(1+|ξ|²)}; integration of the H¹ energy gives the H^{1/2} boundary norm. Bi-Lipschitz flattening and a partition of unity transfer both bounds and the lift to the present finite Lipschitz boundary charts. This theorem requires no spectral inverse.

Near Γ, flatten the folded Lipschitz partition boundary and straighten its smooth edge. For a point at distance t from the edge, the opposite-half-plane integral in the fractional seminorm is, in the flat infinite model,

    ∫_0^∞ ∫_R ((t+s)²+z²)^(-3/2) dz ds = 2/t.

On finite charts this yields comparable 1/t terms, with the remaining bounded terms absorbed by L². Thus the **squared** quotient norm is equivalent to

    ||v||_{H^{1/2}(S)}² + ∫_S |v|²/dist_S(x,Γ) dS.

This proves necessity and sufficiency of the edge weight. Applying the same calculation to Σ proves that zero extension over the material cap is in H^{1/2}(Σ). A constant nonzero trace right up to Γ is excluded. There is no unrestricted multiplication of an arbitrary sphere H^{1/2} function by a discontinuous indicator.

Identical material in a collar gives the same two interior trace spaces; the same zero-extension characterization identifies the exterior trace space. A local boundary chart supplies a bounded transfer across the port where needed. The constants depend on fixed geometry and need not stay bounded as ε tends to zero.

### 7. Resonance compatibility and every hidden mode

Let a_j be the stated Hermitian Helmholtz form and H_j its kernel on H¹_0(Ω_j). Shift by a positive L² term to obtain a coercive operator; compactness of H¹_0 -> L² gives the Fredholm alternative.

For u=R_jv+z, z∈H¹_0, solvability is equivalent to

    a_j(R_jv,h)=0 for every h∈H_j,

or, by Hermitian symmetry, <N_jh,v>=0. All solutions then differ by the entire finite-dimensional H_j. Orthogonal projection in L² selects u_j^0(v), giving exactly

    C_j={(v,Λ_j^reg v+N_jh): v annihilates N_jH_j, h∈H_j}.

This covers both the compatibility conditions and the multivalued part. No eigenspace multiplicity or cokernel is deleted. N_j is injective: if both its port conormal and the Dirichlet trace vanish, extension by zero through an open smooth portion of S is a weak Helmholtz solution. Analyticity and connectedness of Ω_j make h zero.

The comparison source is Behrndt–ter Elst, arXiv:1403.3167v1, paper_id=BehrndtTerElst2015, Proposition 4.1, identity (4.1), Lemma 4.2. I read its definitions, weak Green identity, statements and their proofs. Its setting is a bounded Lipschitz domain and L=-Δ+V with real bounded V. For D(λ)⊂H^{1/2}(∂Ω)×H^{-1/2}(∂Ω), the domain is the annihilator of normal traces of ker(A_D-λ); the multivalued part is precisely those normal traces; it is single-valued iff λ is outside the Dirichlet point spectrum. Here V=0, λ=k². The partial-port conclusion follows from the separate lift/Fredholm argument above, not from silently restricting a full-boundary operator by an indicator.

### 8. Exterior load, outgoingness and normalization

Interpret the exterior relation in the energy sense explicitly stipulated at frozen line 206: solutions have finite H¹ energy on each bounded boundary collar, as needed by its trace and weak Green definitions. Interior-only H¹_loc(E) by itself would not define those energy traces; see the notation concern below.

For the actual exterior domain E, let b_p be zero on its whole boundary with b_p-p outgoing; let z_v be outgoing, zero on W_E, with trace v on S. Exterior Dirichlet solvability at every positive k follows directly from truncation by a large sphere and its exact outgoing operator. Its eigenvalues are

    t_l=k h_l^(1)'(kR)/h_l^(1)(kR).

No denominator vanishes for positive real kR, because j_l and y_l cannot have a common zero by their Wronskian. At fixed kR, t_l=-(l+1)/R+O(1/(l+1)). The difference from the decaying Laplace operator is compact H^{1/2}->H^{-1/2}. The shifted volume form plus the negative Laplace boundary term is coercive, so the Helmholtz exterior problem is Fredholm of index zero.

The outgoing flux and homogeneous zero-boundary condition kill its kernel. For completeness, each outgoing coefficient c_lm contributes |c_lm|²/k to the integrated imaginary flux, by the same Bessel Wronskian. Since |f_lm|=4π|c_lm|/k, the sum is k||f||²/(16π²), with all l,m included. Thus zero flux gives zero far field, then Rellich/analytic continuation gives zero solution. This establishes uniqueness and hence Fredholm solvability for fixed geometry.

Consequently E_p is precisely the affine graph

    η = η_p + Λ_E^+ v,
    η_p = ∂_{n_E}b_p,      Λ_E^+v = ∂_{n_E}z_v.

Only z_v and b_p-p are outgoing. The unit coefficient of p is never varied. If η_p were zero, b_p would have zero Cauchy data on an open smooth port patch, hence vanish throughout connected E, contradicting b_p=p+O(1/r). Its nonzero load cannot be replaced by a free tuning parameter.

The outward normal of E on S points into B_σ. Green's identity on a large truncation therefore gives

    Im <Λ_E^+v,v> = -k ||f_{z_v}||²/(16π²).

I checked this sign against the positive outward flux on the remote sphere.

### 9. Exact gluing at the edge, necessity and sufficiency

Suppose (v,η)∈E_p and (v,-η)∈C_1∩C_2. Choose its actual witnesses u_j and U_E.

Zero extension of u_j through material into B_σ is H¹ because all actual wall traces are zero. Zero extension of U_E through material in an exterior collar is likewise H¹. On the whole Σ the two traces agree: v on S and zero on the cap; section 6 established that this combined trace is H^{1/2}(Σ). Distributional first derivatives across the full sphere have no jump term, since the two trace terms cancel. The glued field is H¹ locally, including bounded neighborhoods that approach Γ, with zero trace on the complete smooth physical boundary.

For the PDE, a compactly supported test in G_j stays a positive distance from Γ, since Γ is part of the material boundary. Its port trace belongs to X. Interior and exterior Green formulas give the opposite terms <-η,φ_S> and <η,φ_S>. Hence the glued field is weakly Helmholtz in all of G_j. The zero extension is used only for H¹ gluing, not asserted to solve Helmholtz inside material. A physical wall source is not erased.

Outside B_σ the field is the same U_E=p+outgoing for both j. Exterior uniqueness makes the glued fields the actual scattering fields, and their complete far fields coincide.

Conversely, equal far fields imply equality in connected E, which reaches infinity. Restriction of the actual energy fields gives v∈X, zero traces on every W_j and W_E, and opposite interface conormals. Thus it produces exactly the relation system. This proves both directions, including the edge, without assuming interior nonresonance.

Inserting the full C_j decompositions yields the frozen equations

    (Λ_1^reg+Λ_E^+)v + N_1h_1 + η_p = 0,
    (Λ_2^reg-Λ_1^reg)v + N_2h_2 - N_1h_1 = 0,

with v in both annihilator domains and every h_j∈H_j allowed. The signs are correct.

A solution would give a same-data proper nested pair with an open common wall, contradicting T. Hence P is empty. Retuning parameters while retaining these hypotheses, or exactly eliminating variables from this same relation, cannot alter emptiness. This is a whole-field obstruction, not a finite-dimensional residual argument.

## Independent reconstruction of G and F

### 10. Topology

For SC, π1(D)=0 gives H1(M;Z)=0 by the collar and abelianization. Universal coefficients give H^1(M;Z)=0, and orientable Poincaré–Lefschetz duality gives H^2(M,∂M;Z)=H1(M;Z)=0. The exact sequence of the pair forces H^1(∂M;Z)=0. Each closed orientable boundary surface therefore has genus zero. The already proved connectedness of ∂M leaves one sphere.

In the smooth embedded category, that sphere bounds a smooth embedded ball. Since D is bounded, connected and has just that boundary, D is its interior. Conversely an embedded ball has simply connected interior and connected exterior. The torus example deformation-retracts onto its core circle, giving π1=Z, not merely a nonzero homology group. Thus SC⊊CB.

For finitely many ball and solid-torus nodes joined along a tree, remove a leaf and thicken the two pieces across a middle handle section. The overlap is contractible D²×(-δ,δ). Van Kampen gives a free product at each attachment: a ball contributes 1, a torus contributes Z. This produces F_m, with no relations killing existing handle generators. Boundaries undergo connected sum and their genera add to m. Equivalently tree handles merge the zero-handles, leaving one zero-handle and m one-handles. This is an abstract genus-m handlebody even if its embedding is knotted; connected exterior follows from the collar/MV argument and does not require an unknotted-complement assertion.

Thus every such connected construction is CB, and it is SC precisely when m=0.

Primary checks: Hatcher, Algebraic Topology, Theorem 1.20 and its two-set proof, MV §2.2 pp.149–150, and Theorem 3.43; Hatcher, Notes on Basic 3-Manifold Topology, C∞ category declaration, Theorem 1.1 and proof with Lemmas 1.2–1.3, pp.1–3; Souza et al., arXiv:1110.5961v1, Lemma 2.3 and full cohomology proof. The Souza lemma is a compact connected orientable 3-manifold statement, with no Milnor-fiber hypothesis. Hatcher's embedded-sphere theorem concerns smooth embeddings, not wild spheres. No use is made of the converse “H1=0 implies π1=0”.

### 11. Actual finite profiles and nesting

All dimensional parameters are positive. Write r_a(z)=sqrt(a²-z²), r_b(z)=sqrt(b²-z²) where defined. Because the mollifier is even, R(t)≥|t| by convexity and equals |t| outside its support. Also -1≤R'≤1, so M is nondecreasing. Consequently

    M(s)=s for s≥5/4,
    1≤M(s)≤5/4 for 0≤s≤5/4.

Choose ε small enough that 2ε<sqrt(b²-a²), 2ε<b, and (5/4)ε<a, in addition to the positive-clearance bounds for the remote attachments.

For z≤0 on their common range, the profiles are r_a<r_b. For 0≤z≤a, r_b(z)≥sqrt(b²-a²)>2ε, so f2=r_b. If r_a≥(5/4)ε, f1=r_a<f2; otherwise f1≤(5/4)ε<f2. For z≥a the inner profile is ε and the outer profile is ≥ε. The portion below -a and above -b is present only in D2. The common remote completion preserves this inclusion. This independently establishes proper nesting at each chosen fixed ε>0.

The M transition is already constant for r_a/ε≤3/4, and the P transition is already constant for r_b/ε≤5/4. Hence the square-root singular derivatives at the north poles are never differentiated through the join: the profile is exactly constant on a neighborhood before each pole. At z=0 the unchanged spherical pieces agree on a whole neighborhood. The surviving lower pole and the remote upper pole are genuine smooth spherical caps. All intermediate positive-radius surfaces of revolution are smooth embedded surfaces. No zero-radius endpoint is introduced.

At z=0, ((a+b)/2,0,0) lies in D2 and outside cl(D1). Both profiles equal ε near σ=b+3/k, producing an actual common open cylindrical wall.

On Σ the material cap is the north cap ρ≤ε. Its edge is at z_Γ=sqrt(σ²-ε²)>0. Cylinder and sphere normals are independent there because the cylinder normal has zero z component and the sphere normal does not. The crossing is transverse, so the two partition domains have Lipschitz edges.

The interior fluid Ω_j is connected: for every height with nonempty fluid cross-section, the interval of allowable radial values is f_j(z)<ρ<sqrt(σ²-z²), or the whole disk below the material pole. Those nonempty sections range over a single height interval ending at z_Γ. Radial and angular paths, then a continuous choice of an intermediate radius as z varies, join them.

### 12. Remote ball and torus; connected exterior partition

The common remote ball has radius c=1/k and center height L=b+10/k. Its reflected M rounding occurs far outside B_σ; its finite cylinder attachment joins two ball nodes by a single tree edge. G gives a smooth ball, hence both SC and CB.

For the displayed torus centerline, in the meridional plane its squared distance from the torus core point is

    (ρ-2/k)²+(z-L)² = (8/k²)(1-sin t).

The first torus-boundary crossing therefore satisfies sin t=31/32. The derivative is -(8/k²)cos t≠0 there, proving transversality; the remaining end lies inside the torus. The initial straight/curved junction has matching tangent and can be smoothed in a ball disjoint from the torus and B_σ. A sufficiently small fixed tubular radius gives one attachment disk and no unintended intersection. All modified arc portions have z≥L-2/k=b+8/k>σ. The same smoothing is used for both j and cannot break their nesting. The resulting ball-plus-torus tree has π1=Z and connected torus boundary, hence CB but not SC.

For either completion, the artificial obstacle cl(B_σ) union the common remote material is a compact ball-node/remote-node tree with a transverse edge at Σ. Rounding that edge is a local collar homeomorphism and preserves the complement components. The rounded union has connected boundary by the same handle calculation; the collar/MV argument makes its exterior connected. Thus the actual unsmoothed E is connected as well. This supplies an explicit justification beyond the phrase “paths around the thin connector”. Its only partition edges are transverse and Lipschitz.

All P hypotheses therefore hold for these finite geometries. Their comparison difference can have a C∞ flat cusp; P never treats that difference as its Lipschitz domain. The relevant Lipschitz domains are Ω_j and E. Applying P proves F at each admissible fixed positive ε and every k>0. No uniform ε estimate, limiting tube theorem, axial forcing assumption, or numerical mode truncation enters.

## Concerns, attacks and disposition

| Concern | Frozen location | Disposition |
|---|---|---|
| Nearest point to a relatively closed F might fail to exist | 103 | Resolved by localization in a compact ball strictly inside the chart; derivation above. |
| A thin positive set need not contain a tangent cone | 105–115 | Resolved: density in the selected ball is enough; the open half-space of rays belongs to the ball, not necessarily to {h>0}. |
| Common patch might not reach a genuine separated region in one chart | 171–173 | Resolved by connected boundary and properness of cl(E0), then a chart at its boundary. |
| Taylor segment might cross material or an unproved continuation region | 175–185 | Resolved: it lies in the actual D1 exterior tubular chart; endpoint equality is obtained from G2. |
| Full-flat-jet induction might lose tangential derivative control | 145–147 | Resolved by simultaneous induction over all tangential multi-indices. |
| Even reflection might introduce a coefficient jump or delta source | 149–157 | Resolved: normal coordinates remove mixed normal entries; the reflected matrix is Lipschitz, and the odd weak reflection identity cancels flux. |
| GL86 might need analytic coefficients, positivity, or tolerate an unremoved potential | 123–130,149–157 | Resolved against the original: real symmetric Lipschitz coefficients and H¹ weak solutions suffice; the lift removes the potential exactly. |
| The displayed energy expression is called a “norm” although it is squared | 212–214 | Literal scaling typo: it is equivalent to the squared quotient norm, not the norm. Space, lifts and subsequent derivation are unchanged. |
| H¹_loc(E) alone does not define boundary energy traces | 206,242–245 | Notation should be made explicit as H¹ on bounded boundary collars (often H¹_loc(cl E)). The frozen text already requires energy traces and defines the conormal through those lifts; under that stated convention the proof is valid. Without that convention, this would be a formulation gap. |
| Resonances might leave missing kernels or compatibility conditions | 226–234,265–267 | Resolved: full H_j and its conormal image, as well as their annihilator conditions, are retained. |
| Arbitrary incident load or missing nonaxisymmetric response | 247–255 | Resolved: η_p is fixed by the original unit p; exterior solves and all spherical harmonics are retained. |
| Gluing might hide an edge or physical-wall source | 269–275 | Resolved by full-sphere zero-extension H¹ gluing, then conormal cancellation only across the true port. The PDE is not asserted inside material. |
| “Both differ from their original spherical profiles only within O(ε) of K” | 307 | Literally false if read globally for the individual completed materials: their common cylinder beyond b and remote body lie far from K. The valid comparison-difference locality at 309–311 does not have this problem. This individual-locality sentence is unused by T/P/G/F and should be narrowed or deleted. |
| “Useful resonant example” and “same spectral comparison” | 294,327 | These do not certify resonance or spectral facts for the finite ε geometry. The round comparison shell has a radial mode when k(b-a)=2π, but the altered domain's resonance is not established here. No finite-domain resonance or spectral-comparison assertion is used in T/P/G/F. |
| Wording “hence CB and SC exactly if m=0” can be misread | 351 | The proved meaning is: CB for all m; SC iff m=0. The body and F make this clear. |
| Knotted handlebody complement need not itself be a standard handlebody | 327 | No such stronger claim is needed: connectedness follows from the independently reconstructed MV argument. |
| No fully explicit ε threshold or torus rounding formula | 294,325 | Not a missing existence step: the inequalities above and compact positive separation give a nonempty fixed ε interval; a transverse local chart admits the specified positive-radius corner rounding. F claims sufficiently small admissible ε, not every ε or a numerical threshold. |

The first literal wording defect in the port part is the norm/squared-norm phrase. The false global individual-locality sentence is distinct from a missing proof of the theorem. Neither is a first unsupported **carrying implication**. There is no exact legal counterpair in this review, and no refutation of CB or SC is claimed.

## Evidence, reproducibility and operational limits

The mathematical proof is analytic/topological; no numerical computation or residual is offered as certification. The only executed computations are byte hashes and source-page rendering. BINDINGS.json records source/copy equality and SOURCE_BINDINGS.json records the primary PDF/text hashes. CHECKSUMS.sha256 binds this review packet after completion.

Primary original locations:

- authors/TOPOLOGY/downloads/hatcher_AT.{pdf,txt}: Theorem 1.20, MV §2.2, Theorem 3.43.
- authors/TOPOLOGY/downloads/hatcher_3M.{pdf,txt}: smooth category and Theorem 1.1, pp.1–3.
- authors/TOPOLOGY/downloads/1110.5961.{pdf,txt}: Lemma 2.3 and proof.
- authors/TOPOLOGY/downloads/garofalo_lin_1986.{pdf,txt}: pp.245–246 and 250–257, Theorem 1.2(i) and relevant proof.
- downloads/lead/1403.3167.{pdf,txt}: weak trace conventions, Proposition 4.1, identity (4.1), Lemma 4.2.

Paths beginning authors/ here are relative to results/c018_topology/T001; downloads/lead is workspace-relative. The primary bibliographic identifiers and assumptions are stated in the reconstruction above. No public search was necessary because the complete primary texts were staged locally.

To reproduce the key scan check, from the workspace run:

    pdftoppm -f 7 -l 14 -scale-to 1700 -png results/c018_topology/T001/authors/TOPOLOGY/downloads/garofalo_lin_1986.pdf results/c018_topology/T001/reviews/R1/source_pages/GL86

The render emitted “Syntax Error: No display font for 'Symbol'” but exited 0 and produced all eight legible scanned pages, which were inspected. The raw warning is preserved in logs/017_render_GL86.txt. Initial tool displays were sometimes truncated; complete captured responses were saved where available and the critical statements/proofs were reread in smaller portions or as scans. The first freeze check preceded file creation and returned no entries.

The lead's reported Python-alias failure/Node assembly is provenance information supplied in the user message, not independently reproduced by R1. R1 did not run Python or rely on an assembly-success label: it hashed and reviewed the completed bytes directly.

No source theorem-search failure, archive result, CI state, reviewer consensus, or verification output was used as a premise. No Goal action, private archive operation, service change, installation, Git/GitHub action, public release, external contact, or write to canonical state was performed. This report contains no worldwide novelty assertion.

The assigned bounded review is complete. No R1 child thread or model/verifier request is pending. Root adjudication and any required separate actual verification remain outside this report's authority.

