# C003 — complete-wall reachability of the current continuous axial source

AUTHOR_RESEARCH. This responds to the lead's request to go beyond finite cap tests. It proves a full-boundary source-range closure statement and an exact residual floor for A's density, with optional actual-fluid vortex jets. It is an author analytic diagnostic based on standard elliptic tools, not a new accepted P1/D1 and not an endpoint. No matching state is assumed.

## 1. Exact geometric and physical statement

Fix L>0. Let A⊂⊂B be two smooth axisymmetric positive radial ball-like materials with connected own exteriors, containing the segment S={(0,0,t):|t|<=L} strictly inside A. No reflection, smallness, seed, spectral simplicity or nonresonance is assumed. Normalize p=exp(iz), k=1. Let X=H^(1/2)_ax(∂A), Y=H^(1/2)_ax(∂B), equipped with any fixed Hilbert norms on these ACTUAL surfaces.

For h∈L²(-L,L), define the full source field w_h exactly as A001 and the complete trace operator K_A h=w_h|∂A. Let P_A:X→H¹_loc(G_A) be the actual outgoing exterior Dirichlet solution operator, and E=Tr_B P_A:X→Y. Set

    F = p|∂B - E(p|∂A) = U_A[p]|∂B.                (3.1)

This is the ACTUAL original-plane field of A evaluated only in A's true fluid. It is not arbitrary loading, a free eigenfunction coefficient, or a prescribed q_B.

The conclusions are:

1. K_A is compact, injective, and has dense range in the WHOLE X. Density already holds for h∈C_c^∞(-L,L).
2. The closure in X×Y of the complete pair trace range is exactly

       closure{(K_Ah,K_Bh)} = {(x,Ex):x∈X}.           (3.2)

   The complete TWO-wall range is therefore not dense in X×Y. All its missing directions are retained by this graph.
3. The exact infimum over all complex continuous source densities, with no norm cap, is

       inf_h [||p_A+K_Ah||_X²+||p_B+K_Bh||_Y²]
          = ⟨F,(I+EE*)^(-1)F⟩_Y.                   (3.3)

   It is zero iff the actual original-plane two-wall condition F=0 holds. In particular it is at least ||F||_Y²/(1+||E||²).
4. Even if F=0, an EXACT h exists iff -p_A belongs to the nonclosed range of K_A. The closure statement cannot replace this additional source-realization requirement. If -p_A is not in that range, every sequence with K_Ah_n→-p_A has unbounded source norm (indeed no bounded subsequence).

Thus increasing finite pole-jet order or adding a vortex ring cannot by itself yield two whole walls. For every fixed legal A,B the best complete residual is determined by the actual F, even though C002 can satisfy arbitrarily many finite jets and optical energy exactly. The formula supplies an exact obstacle-dependent obstruction, not a positive value for an as-yet-undetermined geometry.

## 2. Fixed-geometry exterior solve and continuity: no near-sphere import

Only the following standard fixed-domain facts are needed, and their proof boundary is included here. On any fixed smooth compact boundary, the H¹ trace maps to H^(1/2) continuously and has a bounded extension on a collar. In local flattened charts the extension is built in tangential Fourier variables with e^(-sqrt(1+|ξ|²)t); its H¹ energy is bounded by the H^(1/2) boundary norm. A finite partition of unity and smooth coordinate changes give the stated collar result. Compact H¹→L² embedding holds on a bounded smooth domain.

Choose a sphere S_R surrounding B. On G_A∩B_R impose the exact outgoing spherical DtN on S_R. In the complete harmonic basis its eigenvalues are H_l'(R)/H_l(R)=-(l+1)/R+O((l+1)^(-1)), with positive imaginary part 1/(R²|H_l(R)|²). The order-minus-one remainder is compact between the boundary Sobolev spaces. The variational form is

    a(u,v)=∫(∇u·∇conj(v)-u conj(v)) - ⟨T_R u,v⟩_S_R,

on H¹ functions zero on ∂A. Compare it with the coercive form having +|u|² in the volume and +(N+1)/R on S_R. The difference is compact, by the volume embedding and the full harmonic DtN remainder. A homogeneous kernel has zero outgoing far field by imaginary flux, and hence vanishes by full outgoing harmonic expansion and interior unique continuation. Fredholm index zero then gives a bounded inverse. Lift any X datum by the collar extension and solve for its zero-trace remainder. Gluing the whole outgoing spherical expansion gives P_A with a bounded H¹ norm on each fixed bounded exterior piece.

This argument is on the ACTUAL fixed A, without pulling it near a sphere. The C095 near-sphere variational lemma is a method precedent only; its small-embedding hypotheses are not imported or silently removed. Interior regularity on a collar around ∂B, which lies a positive distance from A, gives bounded E:X→Y and indeed smoothing/compactness. The same estimates make all fixed finite jets at points in G_A bounded linear functionals of x∈X.

## 3. Dense continuous-line reachability on the complete inner wall

The kernel is smooth on ∂A×[-L,L] because the segment is strictly internal. Hence K_A is bounded into every boundary Sobolev order and is compact into X. If K_Ah=0, outgoing exterior uniqueness gives w_h=0 on G_A. Its full far field is the entire Fourier transform f(μ)=∫h(t)e^(-itμ)dt. Vanishing for μ∈[-1,1] forces all polynomial moments of h to vanish; polynomial density gives h=0. This proves injectivity.

For density, suppose a continuous complex linear functional φ∈H^(-1/2)_ax(∂A) annihilates every K_Ah for smooth compactly supported h. Use bilinear dual notation (the conjugation can be absorbed into φ). Its single-layer potential

    V(y)=⟨φ(x), exp(i|x-y|)/|x-y|⟩_∂A

satisfies V(0,0,t)=0 for all t∈(-L,L). This follows by interchanging the smooth source kernel and the distributional boundary pairing, then testing arbitrary h. V is axisymmetric, analytic and Helmholtz throughout the connected interior A. Near an open axis segment its convergent expansion is

    V(ρ,z)=Σ[n>=0] (-1)^n ρ^(2n)/(4^n(n!)²)(∂z²+1)^n V(0,z).

Every coefficient is zero there. Thus V vanishes on an open three-dimensional subset, and unique continuation gives V=0 throughout A.

For the Sobolev passage, a surface density in H^(-1/2) defines φδ_∂A in H^(-1)_loc by the trace bound above. The fundamental-solution potential is in H¹_loc on both sides and across the surface, has one continuous H^(1/2) trace, and obeys distributionally

    (Δ+1)V = -4π φ δ_∂A.

These properties follow either by regularizing φ and passing through the local elliptic H^(-1)→H¹ estimate, or by the tangential Fourier single-layer symbol 1/(2sqrt(1+|ξ|²)) in a flattened chart plus its lower-order smooth-chart remainder. The outgoing lower-frequency part is smooth locally; the high-frequency principal symbol supplies the estimate. This is the elementary single-layer mapping used here, not a spectral nonresonance assumption.

Since V is zero inside A, its common trace is zero. It is outgoing outside A, so exterior Dirichlet uniqueness gives V=0 there too. The distributional equation now forces φ=0. The annihilator of the range is zero; the Hahn–Banach/Hilbert duality criterion proves density in X. This argument preserves all axisymmetric angular orders. It would FAIL without the axisymmetric restriction, since vanishing on a line does not determine a general three-dimensional Helmholtz field; no nonaxisymmetric density statement is made.

## 4. Whole-pair graph and exact minimization

For every h, exterior uniqueness identifies w_h=P_A(K_Ah) in G_A, since the source segment is inside A. Consequently K_Bh=E K_Ah on the entire outer wall. Boundedness of E and density from Section 3 prove (3.2), both inclusions.

Write r=p_A+K_Ah. The complete outer residual is exactly

    p_B+K_Bh = F+E r.

As h varies, r ranges over a dense affine subset of X. The infimum therefore equals the minimum over all r∈X of ||r||²+||F+Er||². Its normal equation is (I+E*E)r=-E*F. Since I+E*E is coercive, the unique solution and outer residual are

    r_*=-E*(I+EE*)^(-1)F,
    s_*=(I+EE*)^(-1)F.

Substitution, or completing the square, yields (3.3). The inverse is a bounded positive operator with lower bound (1+||E||²)^(-1)I. No eigenmode is discarded and no shell resonance is divided out. This is an infimum, not an asserted attained density or computed near-root.

If F=0, exact matching is equivalent to K_Ah=-p_A. If such h does not exist yet K_Ah_n→-p_A and a bounded subsequence existed, weak compactness in source L² plus compactness of K_A would give a limit h with K_Ah=-p_A. Contradiction. Consequently every approximating sequence in the infeasible exact-range case loses any uniform source bound. Estimate A002(T), or the weaker C002(2.4), then cannot be used with an N-independent norm without an additional argument.

## 5. The actual-fluid vortex prescription is also constrained

Let x_v=(ρ_v,0,z_v) with ρ_v>0 be a fixed point of G_A away from A. It may be in the proposed shell, as in A003, but that must be checked from the actual geometry. Define J:X→C³ by the meridional value and two first derivatives of P_Ax at x_v. Interior estimates above make J bounded. For the desired TOTAL vortex jet τ=(0,1,i), set

    D_v = jet(U_A[p])(x_v)-τ.

This is an actual own-fluid evaluation, not an arbitrary shell vector. If a source field has the exact A003 vortex jet, its residual r on ∂A must satisfy

    J r = -D_v.                                    (3.4)

In particular ||r||_X >= ||D_v||/||J|| when D_v≠0. Full-wall convergence r→0 with the ring jet held fixed forces the ACTUAL physical U_A to have exactly τ. One cannot independently preserve a hand-selected ring and choose a whole inner wall by the finite interpolation result.

More generally stack C=(E,J):X→Y×C³ and D=(F,D_v). The infimum of the full inner-wall, outer-wall and vortex-jet squared residuals over the same continuous source class is exactly

    ⟨D,(I+CC*)^(-1)D⟩.

The formula has no content through an opponent's solid: x_v must belong to G_A. On a true pair its membership in Ω must be checked separately. No B-field is evaluated inside B.

## 6. Contribution and first open arrow

The nonautomatic closure step established here is that a one-dimensional continuous axial source is dense on one WHOLE axisymmetric wall, yet its simultaneous complete-wall and actual-fluid-jet reachability is precisely the bounded graph of the actual exterior solution. Finite interpolation and exact optical energy in C002/A003 do not alter this graph. The exact residual floor distinguishes a missing full solve from harmless finite algebraic screens.

The original target is still open. For the unknown static geometry, F and D_v have not been evaluated or shown nonzero, and -p_A has not been placed in the exact line-source range. These formulas neither exclude all radial shapes nor construct one matching pair. The first unpaid arrow is a concrete full two-wall solve/obstruction, with exact source-range control if the segment ansatz is retained. This is not C119 endpoint-F: here F is solely the static actual trace (3.1), with no path, predictor, t or inherited estimate.

Reproduction: independently verify the axisymmetric line-annihilator argument, then the complete outgoing graph and Hilbert-space minimization. All claimed equalities are analytic; no computational near-root or numerical scattering is supplied. Fresh/nonauthor acceptance is not asserted.
