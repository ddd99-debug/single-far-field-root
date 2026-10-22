# A1: full-shell Green elimination (working candidate; no native submission)

First formula saved at the first derivation point, by 2026-10-13 03:12:36 UTC. Complete candidate body (1)–(22) saved by 03:23:58 UTC, before the 03:25:50 target. No native submission.
Fix k>0 and the original p(x)=exp(ik d·x), |d|=1. Let D_- compactly contained in D_+ be a hypothetical strictly nested smooth original pair, and Ω=D_+\overline{D_-}. Write ν_Ω for the outward normal of Ω, so ν_Ω=ν_+ on Γ_+ and ν_Ω=-ν_- on Γ_-. Let E=ker(-Δ_D,Ω-k²), retaining its entire finite multiplicity.

For every φ∈E, Green's identity with the original p gives the exact formula

    ∫_{Γ_+} p ∂_{ν_+} conjugate(φ) dS
      − ∫_{Γ_-} p ∂_{ν_-} conjugate(φ) dS = 0.                 (1)

For the physical total field U on the shell, if U vanishes on both original walls, q_+=∂_{ν_+}U and q_-=∂_{ν_-}U therefore satisfy

    ∫_{Γ_+} conjugate(p) q_+ dS
      − ∫_{Γ_-} conjugate(p) q_- dS = 0.                      (2)

These are automatic Green orthogonalities; neither is source exclusion. The task is to eliminate the complete compatible response while retaining an independently controlled nonzero original-p term. The full multiplicity and complementary conormal have not been dropped.

Read status: exact role TASK and sole formal stage TASK read; PROBLEM read. Native fact_search/get attempts returned tool errors. Direct accepted-graph bodies at the used interfaces and the complete Stage07 round32 statement/proof have now been read; exact scope is in SOURCE_LEDGER.md. This file is exploratory mathematical advice, not a verified fact.

Analytic scope used throughout: equality of the original far fields and connected own exteriors give U=U_- on Ω and U=U_+ in G_+ as in ccec61f8b1a236b2. Therefore U has zero trace on both complete walls and belongs to E. It is nonzero: otherwise continuation in the connected G_- contradicts its coefficient-one plane plus outgoing asymptotic. Smooth-shell elliptic regularity gives smooth eigenfunctions and z up to both walls. The free volume potentials below have compact L² volume sources, hence belong to H² locally; their traces are at least H^{3/2}. The bounded outgoing Dirichlet inverse and Green identities extend from smooth traces to these traces by approximation. Thus no pointwise normal trace of an arbitrary nonsmooth distribution is assumed.

## Concrete full-multiplicity test and its exact first residual

Use the inner product ⟨v,w⟩=∫Ω conjugate(v)w. Let φ_1,…,φ_m be any real L²-orthonormal basis of the ENTIRE E, and write

    a_l=⟨φ_l,p⟩, Πp=Σ_(l=1)^m a_l φ_l,
    T=Qp=p−Σ_(l=1)^m a_l φ_l, Q=I−Π.                    (3)

The actual volume test v↦⟨T,v⟩ eliminates every e∈E and hence every compatible physical shell field U, while

    ⟨T,p⟩=||T||²=|Ω|−Σ_(l=1)^m |a_l|²=:C_p>0.          (4)

Strict positivity follows without a simplicity hypothesis: C_p=0 would make p belong to H_0¹(Ω), contrary to its nonzero complete trace. This is the complete Dirichlet eigenspace projection, not a newly defined distance to a physical source range.

Let A=−Δ_D,Ω and R=(k²−A)^(−1)Q on its complete orthogonal complement. Put

    z=RT,  z∈H²(Ω)∩H_0¹(Ω),  Πz=0,  Lz=T.             (5)

Both signs of k²−λ and every nonresonant eigenvalue are retained. For the whole outward conormal functional

    N_z(ψ)=∫Ω [Tψ+∇z·∇ψ−k²zψ]
           =∫Γ+ ψ ∂ν+z−∫Γ− ψ ∂ν−z,                   (6)

the original plane gives the exact equality

    N_z(conjugate(p))=C_p>0.                            (7)

Indeed the last two volume terms in (6) vanish at ψ=conjugate(p), since Lp=0 and z has zero trace. Thus no zero-Dirichlet correction is free of Neumann cost.

For the ACTUAL scattered field s=U−p in the entire shell, the eliminated identity is

    ⟨T,s⟩=−C_p,
    ∫Γ+ conjugate(p)∂ν+z−∫Γ− conjugate(p)∂ν−z=C_p.      (8)

The first equality follows from U∈E. The second is also exactly the full Green boundary contribution from s|Γ±=−p; terms involving the actual q_± multiply z|Γ±=0. Dropping either wall or the complementary conormal would manufacture the false contradiction 0=C_p.

First unpaid arrow: prove a further restriction, independent of these identities, on the ACTUAL outgoing response which is incompatible with ⟨T,s⟩=−C_p (equivalently with its full two-wall conormal realization). No such restriction has yet been derived. N uniqueness is not proved.

## Both actual sources: the free-space test and the wall correction

Let Φ_k(x)=exp(ik|x|)/(4π|x|), with LΦ_k=−δ. Define the concrete outgoing volume potential

    η(x)=∫Ω Φ_k(x−y) conjugate(T(y))dy.                  (9)

Its FF4 far field is F_η(θ)=∫Ω exp(−ikθ·y)conjugate(T(y))dy. In particular

    F_η(−d)=C_p>0.                                    (10)

This is a mathematical forced test, not a new incident measurement. Both ACTUAL source equations from edce6d1507222d53 give, by Fubini and symmetry of Φ,

    ∫Γ+ η q_+ = ⟨T,S_+q_+⟩ = ⟨T,p⟩ = C_p,
    ∫Γ− η q_- = ⟨T,S_-q_-⟩ = ⟨T,p−U⟩ = C_p,           (11)

where S_j q_j(x)=∫Γj Φ_k(x−y)q_j(y)dS_y. On Ω the first equality uses the genuine material-side identity for D_+, S_+q_+=p; the second uses the genuine own-fluid identity for D_-, S_-q_-=−s_-=p−U. No physical U_+ is extended into its material. The integrable volume/surface singularity causes no Fubini problem for these smooth densities.

For every e∈E, with q_e=∂ν−e and r_e=∂ν+e, the same calculation gives

    ∫Γ+ η r_e − ∫Γ− η q_e = ∫Ω e conjugate(T)=0.         (12)

Thus the complete two-source annihilation is real, but each ACTUAL individual source pairing equals the positive C_p; subtracting them deletes p too.

Let H_-f denote the unique homogeneous outgoing Helmholtz field on G_- with complete Dirichlet value f. Correct (9) at the original inner wall:

    h=H_-(η|Γ−),    v=η−h.                             (13)

Then Lv=−1_Ω conjugate(T) in G_-, v|Γ−=0, and the original-plane Green reciprocity, normalized exactly as ccec61f8b1a236b2 §5, gives

    F_h(−d)=∫Γ− η q_-=C_p,
    F_v(−d)=0.                                        (14)

Equivalently v(x)=∫Ω G_-(x,y)conjugate(T(y))dy, and its backward coefficient is ∫Ω U conjugate(T)=0. The uniform large-distance Green expansion on the compact source region justifies this coefficient; the zero inner wall trace extends that expansion to the boundary. Correcting the mathematical test to satisfy the original wall consumes its entire retained p channel, not a small unknown remainder.

The zero in (14) is ONE angular coefficient; v need not have zero far field in other directions and is not declared nonradiating.

For EVERY e∈E, Green on Ω further yields

    ∫Γ+ v r_e=0.                                      (15)

The reason is ∫Ω e Lv=−⟨T,e⟩=0, v|Γ−=0 and e|∂Ω=0. Hence v|Γ+ really annihilates all outer normal traces of the full shell eigenspace; its actual original-plane channel is nevertheless zero by (14).

This is the conormal annihilator of the complete finite-dimensional shell eigenspace. It is not an assertion that v defines a full B* shape-control annihilator from ccec61f8b1a236b2; that different operator has further actual-source conditions.

## Exact spectral and conormal realization of the correction

Write b_+=∂ν+ conjugate(z) and b_-=∂ν− conjugate(z), with z from (5). Distributional zero extension gives

    L(1_Ω conjugate(z))
      =1_Ω conjugate(T)−b_+δΓ+ +b_-δΓ−.

Outgoing uniqueness in all of R³ consequently gives the full identity

    η=−1_Ω conjugate(z)+S_+b_+−S_-b_-.                 (16)

Every boundary contribution is present. Its original-plane coefficient is

    ∫Γ+ p b_+−∫Γ− p b_-=C_p,                          (17)

the conjugate of (7). In the inner Dirichlet Green realization, (16) becomes

    v=−1_Ω conjugate(z)+∫Γ+ G_-(x,y)b_+(y)dS_y.         (18)

The full inner conormal in (16) has been absorbed into the nontrivial original-wall correction (13); it has not been declared zero. The outer Green layer in (18) has backward amplitude ∫Γ+ U b_+=0 because U=0 on the actual complete Γ_+.

These formulas compute the residual exactly: the free-space test keeps C_p, the inner-wall homogeneous correction has the SAME backward coefficient C_p, and the wall-compatible all-mode annihilator has coefficient zero. This closes the bookkeeping for this concrete test; it does not prove that every other source-separating test must fail.

## Full spectral expansion, strict costs, and the class covered

For an entire real orthonormal Dirichlet eigenbasis (φ_j,λ_j), including every multiplicity at every eigenvalue, put a_j=⟨φ_j,p⟩. Then

    z=Σ_(λ_j≠k²) a_j/(k²−λ_j) φ_j,
    ||z||²=Σ_(λ_j≠k²)|a_j|²/(k²−λ_j)²,
    ||∇z||²=Σ_(λ_j≠k²)λ_j|a_j|²/(k²−λ_j)².             (19)

The series converges in the graph norm of A: λ_j/|k²−λ_j| is bounded away from the finitely many removed resonant indices. Smooth-shell elliptic regularity identifies that graph norm with the H² norm here, so the conormal converges in H^{1/2}(∂Ω), in particular in H^{-1/2}. No unsupported pointwise differentiation of an eigenfunction series is used. C_p is strictly positive for the reason in (4), although no geometry-uniform lower bound is asserted.

Several exact positive costs now follow without any radiation-sign assumption:

    (||∂ν+z||²_L²(Γ+) + ||∂ν−z||²_L²(Γ−))^(1/2)
        ≥ C_p / (|Γ_+|+|Γ_-|)^(1/2),

    ||η||_L²(Γ−) ≥ C_p/||q_-||_L²(Γ−),
    ||η||_L²(Γ+) ≥ C_p/||q_+||_L²(Γ+).                 (20)

The source densities in the denominators are nonzero by original-source uniqueness; alternatively (11) already proves that they cannot be zero. The first bound is Cauchy–Schwarz in (17), and the last two are Cauchy–Schwarz in (11). Thus η cannot have zero trace on either wall. Its required inner-wall correction h is nonzero and radiates: F_h(−d)=C_p and continuity of its far field imply ||F_h||_L²(S²)>0. No quantitative far-field L² lower bound follows just from one point value without an additional angular estimate, and none is claimed.

The cancellation is not special to a chosen basis or to this one forcing. For every smooth f on closure(Ω) satisfying

    ∫Ω e f=0 for ALL e∈E,                              (21)

let z_f=Rf, η_f(x)=∫ΩΦ_k(x−y)f(y)dy, h_f=H_-(η_f|Γ−), and v_f=η_f−h_f. Because E is conjugation-invariant, (21) is exactly the complete spectral compatibility required to define Rf. The already proved calculations give

    F_ηf(−d)=∫Ω p f,
    ∫Γ+ η_f q_+=∫Γ− η_f q_-=∫Ω p f,
    F_hf(−d)=∫Ω p f,
    F_vf(−d)=0,       ∫Γ+ v_f r_e=0 for every e∈E,
    η_f=−1_Ω z_f+S_+(∂ν+z_f)−S_-(∂ν−z_f),
    ∫Γ+ p∂ν+z_f−∫Γ− p∂ν−z_f=∫Ω p f.                (22)

The explicit positive test (3)–(20) is f=conjugate(T), for which z_f=conjugate(z) and ∫p f=C_p. Equation (22) is an exact result for this entire compatible-volume-test class. It says exactly where its original source channel is spent when imposing the original wall. It is not a claim that all possible distributions, nonlinear tests, or source inequalities reduce to this class.

## Consumer and first unpaid inference, after the full calculation

This candidate gives a concrete all-mode eliminator and an explicit, non-small residual. It does NOT give an original-pair exclusion. The free-space test has a nonzero original-plane channel C_p, but the complete actual source pairing and complementary conormal each pay precisely C_p; making the test satisfy the inner zero wall deletes the channel itself. A proof that discards h, either conormal, or the complete eigenspace would be changing this calculation.

The first missing step for a uniqueness consumer is an independent constraint on the actual q_-,q_+ (or on a different test outside the class (21)) contradicting the jointly evaluated equalities (11)/(22). In particular a hypothetical bound |F_h(−d)|<C_p must be proved from further geometry/source information; it cannot be inferred from shell compatibility or complement inversion because the exact value is C_p. This is a statement of the remaining arrow, not a conjectured estimate or a definition of source distance. General N remains open; X/CB/SC are not covered by this strictly nested-shell calculation.
