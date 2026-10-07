# Flat correction at the dipole shell: an exact range test and two parameter countertests

RH_MODE = RETHLAS_ONLY. Model policy: gpt-6-astra / ultra. Visibility: the current third-pass input, its direct references, and the explicitly supplied complete proofs. This is an independent, bounded auxiliary investigation. It is not a proof of either original fixed-plane alternative. No whole-problem verifier was called.

The new result is a necessary and sufficient range criterion for a block of the **full linearized operator with arbitrary real shape corrections and arbitrary entire incident corrections**. It gives (i) analytic, resonance-compatible flat data outside the range; (ii) a smooth-flat family whose every value has a finite-Herglotz preimage but which has no continuous preimage family in the required global-entire topology. A separate construction exactly removes an actual flat boundary defect in a phase-aligned subclass. These statements distinguish failure of a universal inverse from failure of the particular correlated residual in the proposed Borel construction.

## Scope and definitions

Use auxiliary frequency one. Let a<b be the first two positive zeros of j_1, let Ψ(θ)=θ_x+iθ_y, z=θ_z, and let U_0(x)=j_1(r)Ψ(θ). Write κ_R=j_1'(R)=cos R, R=a,b. Let j_l,y_l be spherical Bessel functions and h_l=j_l+i y_l. Let E_l=(2l+1)!! and D_l=(2l-1)!!.

Let E be the space of globally smooth entire Helmholtz solutions v on R^3, with the C-infinity compact-open topology. Let O_a be the space of outgoing Helmholtz solutions s for r>a, smooth up to r=a. In the parameter statements we require at least continuity of s|_{r=a} in L^2; the usual smooth outgoing topology is stronger. Let H be the subspace of E consisting of distribution-Herglotz fields

    v(x)=<g(ω), exp(i x·ω)>,  g in D'(S^2).

The linearization of the two pulled-back boundary traces at (U_0,a,b) is

    L(v,s,f_a,f_b)_R = (v+s)(Rθ)+κ_R Ψ(θ)f_R(θ),       (1)

where each f_R is an arbitrary real C-infinity function. The freedom in f is not restricted to a finite-dimensional class. All range statements below refer to (1); none asserts a nonlinear inverse near a deformed shell.

## Dependencies inspected and used

1. The direct reference `YOUR_FROZEN_SECOND_PASS_FORMAL_EXTENSION.md`, lemma `shell_resonances`, gives Δ_l=j_l(a)y_l(b)-j_l(b)y_l(a)≠0 exactly for l≠1. Its complete phase proof was read. For clarity, a<b obey π<b−a<3π/2. If α_l is a continuous argument of h_l, then α_l'=1/(r²|h_l|²)>0. The finite formula r²|h_l|²=Σ_{m=0}^l c_{lm}r^{-2m}, c_{l0}=1 and c_{l,m+1}/c_{lm}=(2m+1)(l(l+1)−m(m+1))/(2m+2), shows α_l'<α_1' for l≥2. The α_1 increment between its successive j_1 zeros is π; the α_l increment is strictly between 0 and π for l≥2; the l=0 increment is b−a. This proves the claim without a finite spectral cutoff.
2. Primary source `paper_id=NIST_DLMF_10_19`, `theorem_id=10.19.1–10.19.2`, no arXiv id, [large positive order at fixed nonzero argument](https://dlmf.nist.gov/10.19): J_ν(R)~(2πν)^(-1/2)(eR/(2ν))^ν and Y_ν(R)~−(2/(πν))^(1/2)(eR/(2ν))^(−ν). With j_l(R)=sqrt(π/(2R))J_{l+1/2}(R), and similarly y_l, the exact instance used is

       j_l(R)=R^l/E_l (1+o(1)),
       y_l(R)=−D_l R^(−l−1)(1+o(1)),
       Δ_l=(b/a)^l/[a(2l+1)](1+o(1)).                 (2)

   Only fixed positive radii are used in these asymptotics. Their derivation from the defining series and connection formulas is the source's indicated derivation; the elementary regular-wave series also gives all upper bounds on fixed spatial compacts used below.
3. Primary source `paper_id=Barcelo_FolchGabayet_Luque_PerezEsteva_Vilela_2020`, `arXiv_id=2004.01508`, `theorem_id=Section 1.1, equations (21),(22),(25)`; [paper](https://arxiv.org/abs/2004.01508). The complete used statement is: a spherical harmonic series is a distribution on S^(d−1) iff its coefficients have at most polynomial growth; its Fourier extension has the corresponding regular Bessel expansion. Here d=3 and the extension uses the plus sign exp(i x·ω); changing the paper's Fourier sign only changes unit complex factors and does not affect coefficient growth. The paper and extracted text are retained under the permitted reference directory; Section 1.1, the proof of Theorem 1.2, and the proof of Corollary 1.11 were read. A short direct proof of the precise coefficient consequence is included below. The paper's additional weighted integral characterizations are not used.
4. Primary source `paper_id=NIST_DLMF_14_7`, `theorem_id=14.7.19`, no arXiv id: Σ_{l≥0}η^l P_l(z)=(1−2ηz+η²)^(-1/2) for |η|<1 and −1≤z≤1; differentiation is legitimate locally uniformly. [Source](https://dlmf.nist.gov/14.7). The counterexamples could instead be defined by their convergent series, so this identity is only an explicit closed form.

The retained all-order proof's fixed-trace interpolation obstruction was inspected. The result here adds arbitrary real graph freedom, gives an exact range equivalence, and tests parameter continuity even when every parameter value is in the range. No prior audit verdict is used as a premise.

# lemma FC1: coefficient criteria

## statement

Put Y_l(θ)=Ψ(θ)P_l'(z), l≥1, so Y_l is a degree-l, azimuthal m=1 spherical harmonic, and

    N_l=||Y_l||²_L²(S²)=4π l(l+1)/(2l+1).

A regular m=1 field v=Σ z_l j_l(r)Y_l has an entire realization iff z_l/E_l decreases faster than every geometric sequence. It is distribution-Herglotz iff z_l has at most polynomial growth. For s=Σ d_l h_l(r)Y_l in O_a, its coefficients d_l h_l(a) are rapidly decreasing. The last assertion is a necessary condition, and the usual outgoing Dirichlet spherical series gives its converse.

Here `supergeometric` means sup_l T^l|c_l|<∞ for every T>0. Polynomial normalization factors such as sqrt(N_l) do not change any of these classes.

## proof

The associated Legendre identity and its differential equation show that Y_l has degree l. Integration by parts in the Legendre equation gives ∫_{−1}^1(1−z²)(P_l')² dz=2l(l+1)/(2l+1), hence the norm formula.

Projecting a Helmholtz field onto Y_l gives the radial spherical-Bessel ODE. Smoothness at the origin excludes y_l and leaves z_l j_l; the outgoing condition leaves d_l h_l in the exterior. Orthogonality implies, on any fixed radius r,

    |z_l j_l(r)|sqrt(N_l)≤||v(r·)||_L².

For all large l, (2) bounds |j_l(r)| below by r^l/(2E_l). Since r is arbitrary, z_l/E_l is supergeometric. Conversely the regular solid-harmonic series for j_l(r)Y_l has, on any fixed real or complex spatial compact, a bound C_K^l/E_l times a fixed polynomial in l. One obtains this directly by inserting the defining series of j_l and the homogeneous harmonic polynomial r^lY_l; its degree-l polynomial on a complex compact has at most geometric growth relative to its real-sphere norm. Supergeometric z_l/E_l therefore gives normal convergence with all spatial derivatives on each compact, including at the origin.

For a distribution g on the compact sphere, finite distribution order gives |<g,Y_l/||Y_l||>| bounded by a polynomial in l, because every fixed derivative norm of normalized spherical harmonics has polynomial growth. Conversely any polynomially bounded coefficients act continuously on C-infinity test functions, whose coefficients decay faster than any power; summing degree multiplicities still converges. The plane-wave integral identity

    ∫_S² exp(i x·ω)Y_l(ω)dω=4π i^l j_l(r)Y_l(θ)

then proves the Herglotz assertion. This also derives the precise paper consequence being used.

Finally, smoothness of s(a·) gives rapid decrease of its spherical coefficients. For the converse, the outgoing series is the exterior solution of its smooth Dirichlet data; equivalently h_l(r)/h_l(a) and each fixed radial derivative are bounded by a polynomial in l on a fixed annulus a≤r≤M, and decrease geometrically on annuli bounded away from a. The estimates follow from the Bessel recurrence and (2), uniformly on such compact radial intervals, or from the finite formula for h_l. Thus all local derivatives converge and the outgoing solution has the stated trace. ∎

# theorem FC2: exact range of a shape-invariant phase block

## statement

Let q_l be real and rapidly decreasing, l≥2, and prescribe

    Q_a=0,  Q_b=iΣ_{l≥2}q_l Y_l.                       (3)

Then Q belongs to the range of L with v∈E, s∈O_a, and arbitrary real smooth f_a,f_b **iff q_l is supergeometric**. It belongs to that range with v∈H **iff E_l b^(−l)q_l has at most polynomial growth**.

These data have zero degree-one projection at both boundaries, so they satisfy the entire degree-one shell resonance condition before using shape freedom. They therefore satisfy also the weaker weighted-current compatibility after real shape freedom.

## proof

Project (1) onto azimuthal m=1. Since multiplication by Ψ raises azimuthal index by one, the m=1 projection of Ψ f_R is Ψ times the azimuthal average of f_R. That average is real. Expansion in the real polynomial basis P_l'(z) consequently has real coefficients. **Thus arbitrary real shape corrections do not affect the imaginary m=1 coefficients.** Other angular sectors cannot change this conclusion.

Write the m=1 coefficients of the incident and outgoing fields as z_l and d_l. Since j_l,y_l are real on positive radii,

    Im[z_l j_l+d_l h_l]
      =(Im z_l+Im d_l)j_l+(Re d_l)y_l.

The two imaginary trace equations in (3), for l≥2, force

    Im z_l+Im d_l=A_l:=−q_l y_l(a)/Δ_l,
    Re d_l=B_l:=q_l j_l(a)/Δ_l.                        (4)

The determinant is nonzero by the inspected all-degree phase proof. Formula (2) gives

    A_l=E_l b^(−l)q_l(1+o(1)),
    B_l=q_l a^(2l+1)/(D_l b^l)(1+o(1)).               (5)

The error multipliers in (5) tend to one independently of q_l and are bounded above and away from zero for all sufficiently large l; zeros of q_l cause no difficulty.

Necessity for E: FC1 gives supergeometric z_l/E_l. Smooth outgoing data give |d_l h_l(a)| rapidly decreasing. Because |h_l(a)|~D_l a^(−l−1), d_l/E_l is supergeometric: the double factorial product D_lE_l grows faster than any fixed exponential. By (4), A_l/E_l is supergeometric. By (5), so is q_l b^(−l), equivalently q_l.

Necessity for H: z_l is polynomially bounded. The same outgoing estimate makes d_l bounded, indeed rapidly decreasing for large l. Hence A_l is polynomially bounded; (5) gives exactly the asserted condition.

For sufficiency put

    z_l=iA_l,  d_l=B_l,
    v=Σ iA_l j_lY_l,   s=Σ B_l h_lY_l,
    f_R=−κ_R^(-1)Σ B_l j_l(R)P_l'(z).                 (6)

All A_l,B_l are real. Equations (4) imply that the imaginary part of v+s is zero at a and Σq_lY_l at b. Its real part at R is ΣB_l j_l(R)Y_l, exactly cancelled by the real f_R in (6).

If q_l is supergeometric, (5) and FC1 show v entire. The coefficients of s(a·) satisfy B_l h_l(a)=O(q_l(a/b)^l), apart from a bounded multiplier, so s∈O_a. The coefficients B_l j_l(R) decrease rapidly; the polynomial derivative bounds for P_l' therefore make f_R real smooth. The same estimates give convergence of s on any positive-radius compact when q is supergeometric, although only r≥a was required. If the weighted q sequence in the statement is polynomially bounded, A_l is polynomially bounded, and the same construction gives v∈H. This proves both equivalences.

Finally (3) has only degrees l≥2. Hence P_1(Q_a)=P_1(Q_b)=0 and ∫conj(Ψ)Q_R=0. ∎

## Consequence FC2a: analytic and entire-angular countertests

Fix 0<η<1 and set q_l=η^l, l≥2. Then

    Q_b=iΨ[η(1−2ηz+η²)^(-3/2)−η].                   (7)

The branch singularity lies at z=(η+η^(-1))/2>1, so this is real analytic on a neighborhood of S². It is smooth, satisfies all the stated resonance conditions, and is outside even the E range by FC2. Multiplication by ε(t)=exp(−1/t²), ε(0)=0, gives a C-infinity-flat parameter family in every smooth boundary norm; at each t≠0 it still has no preimage. This is stronger than a generic nonanalyticity countertest.

For a different test choose q_l=(2b)^l/E_l. This sequence is supergeometric, so (3) is in the entire range, with globally convergent angular series. But E_lb^(−l)q_l=2^l is not polynomially bounded, so no distribution-Herglotz correction exists. Multiplying by the same scalar flat function preserves this distinction for every nonzero t.

Neither example has been identified with the actual residual generated by the proposed Borel assembly. It would be incorrect to infer that that special residual fails from these data.

# theorem FC3: pointwise finite-Herglotz range does not imply a continuous correction family

## statement

There is a boundary family Q(t) which is C-infinity and flat at t=0 with values in C-infinity(S²)^2, with zero degree-one projections, such that every Q(t) lies in the range of L with a finite-harmonic smooth-Herglotz incident correction. Nevertheless there is no family of preimages with v(t) continuous at zero in the entire compact-open topology and s(t,a·) continuous at zero in L²(S²). This remains true if the shape corrections are arbitrary and are not themselves assumed continuous.

## proof

Fix η∈(0,1), a real smooth bump ρ supported in [−1,1] with ρ(0)=1, and for n≥2 put

    t_n=2^(−n),  δ_n=t_n/8,  L_n=n².

The closed support intervals [t_n−δ_n,t_n+δ_n] are pairwise disjoint. Define Q(t)=0 for t≤0, Q_a(t)=0, and for t>0

    Q_b(t)=i Σ_{n≥2}ρ((t−t_n)/δ_n)η^(L_n)Y_(L_n).    (8)

At any nonzero t at most one summand is present. For any fixed parameter derivative k and sphere derivative order m, the summand is bounded by

    C_(k,m) 2^(nk) n^M η^(n²),                       (9)

where M is finite and depends on m; fixed derivatives of Y_l have polynomial growth in l. For every further integer p, multiplying (9) by 2^(np) still tends to zero. Since t is comparable to 2^(−n) on the support, all the derivatives extend by zero at t=0 and vanish faster than t^p for every p. This proves smoothness and flatness in each C-infinity seminorm. Each nonzero value is one finite harmonic, so (6) gives a finite-harmonic Herglotz preimage.

Suppose a continuous preimage family existed. Fix a real radius r>b/η. At t=t_n the forced identity (4) for l=L_n gives

    |A_l j_l(r)|sqrt(N_l)
      ≤ ||v(t_n,r·)||_L²
        + ||s(t_n,a·)||_L² |j_l(r)|/|h_l(a)|.          (10)

This follows directly by multiplying |A_l|≤|z_l|+|d_l| by |j_l(r)|sqrt(N_l) and using orthogonality on both spheres. It does not require continuity or any bound for the f_R.

Continuity at zero makes the two L² norms on the right uniformly bounded. By (2), j_l(r)/h_l(a) tends to zero in magnitude, since its size is comparable to a^(l+1)r^l/(D_lE_l). The right side of (10) is thus bounded. On the other hand (2),(5) give

    |A_l j_l(r)|sqrt(N_l)
       ≥ c sqrt(N_l)(ηr/b)^l →∞.

This is a contradiction. ∎

## Interpretation for correction schemes

The data in (8) lie pointwise in the strongest finite-harmonic class. Their inverse coefficients escape every sufficiently large fixed spatial compact as t→0. Thus pointwise membership, density, and flatness in boundary C-infinity norms do not supply a continuous inverse into global entire fields. In particular a Nash–Moser or Banach implicit-function invocation must specify a stronger compatible data scale and prove estimates there; no finite loss of boundary derivatives can repair (10) on the unrestricted smooth range.

This statement is about the fixed base linearization. A nonlinear correction adapted to the particular Borel residual could exploit additional correlations or a stronger topology. FC3 does not rule out such a correction or any exact solution manifold.

# theorem FC4: exact nonlinear removal of an actual flat defect in a restricted auxiliary sector

## statement

There are nonconstant auxiliary entire smooth-Herglotz incidences V(t), approximate nested real analytic graph obstacles with a nonzero flat boundary defect, and real C-infinity-flat graph corrections that remove that defect exactly. The corrected obstacles are distinct and admissible, and have identical complex far fields equal to zero for their common auxiliary incidence. This construction does not have the prescribed first coefficient p−U_0 and does not reach a coefficient-one plane wave.

## proof

For a real scalar e define the finite regular-wave field

    V_e(x)=j_1(r)Ψ+e j_2(r)ΨP_2'(z)
          =Ψ[j_1(r)+3ez j_2(r)].                     (11)

Each summand is an entire Helmholtz field. Its smooth Herglotz density, under the convention in FC1, is

    g_e(ω)=(4π)^(-1)[i^(-1)Ψ(ω)+e i^(-2)Ψ(ω)P_2'(ω_z)].

For R=a,b, consider F_R(g,e,z)=j_1(R+g)+3ez j_2(R+g). At e=g=0 its g derivative is κ_R≠0, uniformly for z∈[−1,1]. The scalar real analytic implicit-function theorem on a neighborhood of this compact interval gives a unique small real analytic g_R(e,z), for one common |e|<e_0, with F_R(g_R,e,z)=0 and g_R(0,z)=0. This use of the theorem is finite dimensional, and its nonzero derivative hypothesis is explicit. Compactness gives uniform derivative bounds of every fixed order in z and e.

The Bessel recurrence and radial ODE give, at a j_1 root,

    j_2(R)=−κ_R, j_2'(R)=3κ_R/R, j_1''(R)=−2κ_R/R.

Substitution into F_R yields

    g_R(e,z)=3ez−18e²z²/R+O(e³),                      (12)

with remainders bounded in each fixed C^m([−1,1]) norm. The approximate graph r=R+3ez therefore has actual trace

    V_e((R+3ez)θ)=(18κ_R/R)e²z²Ψ+O(e³).              (13)

At any θ with z≠0 and Ψ≠0 the leading coefficient is nonzero, so for small nonzero e this defect is not identically zero. The exact graph correction is g_R−3ez=O(e²), and it cancels the full trace, not merely a finite truncation.

After decreasing e_0, both radii stay positive and their separation stays at least (b−a)/2. The sets

    D_R(e)={rθ: 0≤r<R+g_R(e,θ_z)}

are bounded open star-shaped sets (including their common origin), with real analytic boundaries and connected exteriors. They are strictly nested and distinct. Equation (11) vanishes on both exact boundaries. The scattered field s=0 is outgoing and is a valid sound-soft exterior solution for each obstacle under incidence V_e. Uniqueness of the exterior outgoing Dirichlet problem therefore makes it the physical scattered field; both far fields are exactly zero, in every common normalization.

Now set e=ε(t)=exp(−1/t²) for t≠0 and ε(0)=0. The incidence, graphs, and correction are jointly C-infinity in t and spatial variables on each relevant compact. Composition of the analytic maps above with ε is smooth. By (12), each fixed C^m norm of the graph correction is O(exp(−2/t²)), and each parameter derivative has at worst a finite polynomial factor in 1/t multiplying such an exponential. All correction jets vanish at zero. Equation (13) gives a genuine nonzero flat boundary defect which has been removed exactly.

The special hypothesis enabling this repair is visible in (11): both complex components share the phase Ψ, leaving one real scalar zero equation. The construction has vanishing first t derivative instead of p−U_0. Moreover V_e vanishes on the whole z axis, whereas a coefficient-one plane wave is nowhere zero. No e in this family is the original plane incidence. This is solely an auxiliary positive example. ∎

## First unsupported arrow and original scope

The first unresolved implication for the selected nontrivial formal/Borel route is:

    the particular flat, correlated two-boundary defect generated by the
    prescribed formal jets
      => a jet-preserving nonlinear correction in the global-entire,
         pointwise distribution-Herglotz incidence class.

The present range theorems disprove unrestricted replacements for that implication. They do not determine the range membership or the needed estimates for that particular defect. Even if this arrow were proved, reaching the originally specified coefficient-one plane at the fixed k,d while preserving distinct admissible obstacles would still need a separate proof. No claim about alternative A or B is promoted here.

## Reproducibility and verification boundary

The arguments FC1–FC4 are analytic proofs, not conclusions from floating-point experiments. The accompanying `flat_correction/reproduce.py` performs only exact rational checks of the harmonic moment identity and the scalar second-order algebra, and extracts the retained primary HTML into readable text. Its real output is retained in the unique log directory. It does not certify the infinite-dimensional claims. The downloaded paper, extracted text, primary HTML, source manifest, lane output metadata, dependency graph and checksums are retained inside the permitted third-pass directories. An attempted `pymupdf` import failed because the installed interpreter lacks that package; existing Poppler `pdftotext` succeeded, with no installation or runtime modification.

No whole-original candidate exists in this packet, so the whole-original verifier was not invoked. This complete scoped packet is provided to the root for fresh independent review.

Terminal verdict: **CHECKPOINT**.
