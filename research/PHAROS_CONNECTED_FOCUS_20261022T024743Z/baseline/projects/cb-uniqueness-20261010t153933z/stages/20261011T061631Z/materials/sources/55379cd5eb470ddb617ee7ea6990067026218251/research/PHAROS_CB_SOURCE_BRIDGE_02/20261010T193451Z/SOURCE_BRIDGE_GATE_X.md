# X source-bridge gate: NO_MATURE_BRIDGE

Worker: max2. Stage: 20261010T193451Z. Execution backend: PHAROS.
Gate assessment completed at 2026-10-10 20:04:30 UTC, before the
21:04:51.210 UTC deadline.
The single selected interface is the exterior-sphere exact incoming channels
X1–X2, retaining the entire-material source condition X3. No pocket spectral
reduction was selected.

**Decision: NO_MATURE_BRIDGE.** The complete two-wall calculations are finished,
but they do not supply a new estimate on the surviving common incoming source.
The general N/X/CB/SC uniqueness problem remains UNRESOLVED. This is a completed
negative gate assessment, not GATE_INCOMPLETE, not a refutation of uniqueness,
and not a new verified result. Every new calculation is an **UNVERIFIED AUTHOR
METHOD NOTE**. No fact_submit was authorized or made.

Detailed deductions are in
[TWO_WALL_CHANNEL_AUDIT.md](results/max2/TWO_WALL_CHANNEL_AUDIT.md).
Precise imports, reading limits, and actual full fact readbacks are recorded in
[SOURCE_REGISTER.md](results/max2/SOURCE_REGISTER.md) and
`results/max2/readbacks/`.

Published awareness: initial derivation `cc54ae74487bc185`; completed failure
synthesis `8933e478db03390f`. Neither is a fact. The native completed round
report is `worker_report/max2/20261010T200430Z.md` relative to project root.

## 1. Quantified candidate, spaces, and original geometric scope

Fix any k>0 and d∈S² before choosing the obstacles, and keep the incident field
p(x)=exp(ik d·x) with coefficient exactly one. For j=1,2 let D_j be an original
CB obstacle: a nonempty bounded connected open subset of R³ with complete
connected one-sided embedded C∞ boundary Γ_j and connected own exterior
G_j=R³\closure(D_j). Let E be the unbounded component of G_1∩G_2. The scope
tested here is X: Γ_1∩Γ_2∩∂E contains a smooth transverse closed curve.
No regularity or finite-component assumption on the rest of the intersection
set or hidden common fluid is added.

Let U_j=p+s_j be the actual outgoing sound-soft solution, U_j=0 on the entire
Γ_j, with FF4 normalization s_j(rθ)=exp(ikr)F_j(θ)/(4πr)+O(r^-2). Let ν_j
point from material into its own fluid and q_j=∂ν_j U_j∈H^-1/2(Γ_j).
Transversality gives a nonempty common material quadrant. For every
z∈D_1∩D_2, define the complete source moments

    N_j,lm(z)=∫Γ_j h_l^(1)(k|y-z|) conjugate(Y_lm((y-z)/|y-z|)) q_j(y)dS_y,

where l≥0, -l≤m≤l, and Y_lm are area-orthonormal spherical harmonics. The test
function is smooth on each wall, so the integral is a valid distributional
duality. The screened endpoint is:

    (K_X) For every such fixed k,d and distinct original pair D_1≠D_2,
    if F_1=F_2 on all S², then for every z∈D_1∩D_2,

             k² Σ_m |N_1,lm(z)|²/(2l+1) → 0 as l→∞.

This endpoint would contradict the exact unit-plane value 4π derived below.
It is NOT proved, and is NOT presented as an independent reduction or a
mature new lemma. Without a new estimate it merely states the missing source
restriction. The present calculation supplies no reason that (K_X) holds.

## 2. Exact roles of both complete zero walls, the unit plane, and outgoingness

Use L=Δ+k² and Φ_k(x)=exp(ik|x|)/(4π|x|), so LΦ_k=-δ. The complete source
conditions, including all real-frequency kernels, are

    U_j=p-S_Γ_j q_j in G_j,       S_Γ_j q_j=p throughout D_j.          (A)

They follow from the interior representation of the entire p and the exterior
representation of outgoing s_j, with s_j=-p on all Γ_j. No first-kind layer
inverse is used. The coefficient of p is never changed, including when an
analysis sphere is centered at z.

For u_j,lm(r)=∫S² U_j(rω)conjugate(Y_lm(ω))dω outside a containing sphere,
outgoingness yields u_j,lm=a_lm j_l(kr)+b_j,lm h_l^(1)(kr). The Wronskian
W(j_l,h_l^(1))=i/t² gives the exact extractor and source block:

    a_lm=ikR²[h_l^(1)(kR)u'_j,lm(R)-k(h_l^(1))'(kR)u_j,lm(R)],
    a_lm=4π i^l conjugate(Y_lm(d)),    Σ_m|a_lm|²=4π(2l+1).            (B)

At center z, a_lm^z=exp(ik d·z)a_lm and F_j^z(θ)=exp(ik θ·z)F_j(θ).
Both phases are retained.

Bilinear Green identity on each genuine own-fluid domain
B_R(z)\closure(D_j), with inner normal -ν_j and the zero trace on the entire
Γ_j, gives

    ikN_j,lm(z)=a_lm^z,     k²Σ_m|N_j,lm(z)|²/(2l+1)=4π.              (C)

This is where each complete zero wall enters. Crucially, (C) holds for both
individual obstacles before far-field equality. The second wall duplicates
the same prescribed incoming vector; it does not yet restrict that vector.

Define J_j,lm by replacing h_l^(1) with j_l in N_j,lm. The corresponding
identity and FF4 coefficient are

    b_j,lm^z=-ikJ_j,lm(z),       F_j,lm^z=-4π(-i)^l J_j,lm(z).         (D)

Consequently the full equal-far-field assumption adds J_1,lm=J_2,lm for every
l,m. This is exact new information, but it is precisely the outgoing matching
already assumed. No further restriction on the common N vector was obtained.

## 3. Completed derivation and exact imported inputs

Audit §§2–7 contain the full sign calculations and both complete source
quadratic forms. They are not claimed as a new uniqueness lemma. The main
diagnostic calculation beyond the exterior extractor is the complete
finite-degree incoming kernel. Put

    C_ij,l=k²/(2l+1) Σ_m N_i,lm(z) conjugate(N_j,lm(z)).

The addition formula writes this as the double wall integral

    C_ij,l = k²/(4π) ∫Γ_i∫Γ_j q_i(y)conjugate(q_j(x))
      h_l^(1)(k|y-z|)conjugate(h_l^(1)(k|x-z|))
      P_l(hat(y-z)·hat(x-z)) dS_x dS_y.

Every kernel here is smooth on both complete walls. Formula (C) shows that
each of the four blocks equals 4π, including both cross blocks. Thus the
signed source difference gives 4π+4π-4π-4π=0 before matching. Discarding either
cross block would discard the same incoming mass one is trying to control.

The independent outgoing-kernel check retains its diagonal and all cross
terms. Let ρ=q_1δ_Γ_1-q_2δ_Γ_2, Q_j(θ)=∫Γ_j exp(-ikθ·y)q_j(y)dS_y, and
E_ρ=⟨conjugate(ρ),Sρ⟩, defined by global H¹ layer traces. Then F_j=-Q_j and

    Im E_ρ = k/(16π²)||Q_1-Q_2||²
           = k/(16π²)(||Q_1||²+||Q_2||²-2Re(Q_1,Q_2)).              (E)

This follows from Im Φ_k(x-y)=k/(16π²)∫S² exp(ikθ·(x-y))dθ; this kernel is
smooth even at x=y. Equal far fields make the whole expression zero.

For the own-wall zero extensions W_j, the written proof gives W_j∈H¹_loc,
LW_j=q_jδ_Γ_j, and W_j=p-S_jq_j globally. Under matching V=W_1-W_2 is
compactly supported H¹, LV=ρ, Sρ=-V, and

    E_ρ=∫R³(|∇V|²-k²|V|²)
       =∫Γ_1 conjugate(q_1)γW_2 + ∫Γ_2 conjugate(q_2)γW_1.           (F)

Thus the remaining identity is an indefinite Helmholtz energy, with hidden
cross-wall traces retained. It is not a positive norm.

Precise imports and applicability are in the source register. The primary
inputs actually read are DLMF 10.50.1 (Wronskian), 10.60.7 (plane expansion),
14.30.8–9 (harmonic normalization/addition), 10.47 (radial functions), and
10.19.2 (fixed-argument large-order behavior); and Chandler-Wilde–Graham–
Langdon–Spence, Acta Numerica 21 (2012), Theorems 2.14–2.15, 2.19–2.21,
Lemmas 2.5/2.7, and Appendix A.4, in the supplied primary text. These pay
outgoing layer maps, smooth-own-domain Green identities, full interior/exterior
representations, weak traces, and Rellich outside a ball. No pocket-domain
regularity, real-frequency inverse, or new global rigidity theorem is imported.

Actual complete fact_get(with_proof=true) readbacks of e134fee5ad2d6fa8,
9f9202935386ed39, f240adcc527d81d1, 4438cebb4584682f, and 2abf707933a28273
are saved. Their use is scope/obstruction comparison below, not a claim that
they imply (K_X). No lemma buried only in an old proof is silently imported.
The full historical T030 and C088 source proofs were read as interface checks;
the needed extension/source identities are written in the new audit itself.

## 4. First OPEN arrow and why this gate fails

The first OPEN arrow is from (A), both complete zero walls, and full outgoing
matching (D), to a bound on the common incoming block in (C) that tends to zero
after normalization. One possible quantitative form would bound that block by
ε_l times the complete H^-1/2 source norm squared, with ε_l→0, while preserving
the entire-material condition (A) and the radiation-zero source class. No such
ε_l, coercive remainder, or applicable external estimate was found.

There is therefore **no checked carrying estimate mechanism** here. The
existing operations subtract equal incoming vectors or square an already zero
outgoing difference. The all-four-block calculations above explain the failure;
they do not pay the missing arrow by themselves.

The minimal regularity test also fails the proposed shortcut: p has analytic
Cauchy data on every fixed sphere but incoming angular density δ_d. It is not
L² and not H^-1, since Σ_l(2l+1)/(4π[1+l(l+1)]) diverges. More precisely, for
λ_l^out(R)=k(h_l^(1))'(kR)/h_l^(1)(kR),

    u'_lm(R)-λ_l^out(R)u_lm(R)=-i a_lm/(kR²h_l^(1)(kR)).             (G)

At fixed positive kR, |h_l^(1)(kR)| grows faster than every power of l. Smooth
small Cauchy residuals do not control this inverse multiplier. The plane is a
logical test of that inference, not a physical counterpair or extra data.

## 5. Distinction from the accepted limitations and the Bessel test

- Fact 4438cebb4584682f does not eliminate a negative angular atom from its
  stated conditional positivity/continuity assumptions. Its bounded detector
  sign is negative mass. This gate does not invert that conclusion or claim
  abstract positivity as source regularity; it retains the exact unit-plane
  incoming coefficients and diagnoses their cancellation directly.
- Fact 2abf707933a28273 retains the nonzero actual source vector η_d=T*δ_d
  in the corrected zero space and obstructs source-preserving strict-coercivity
  projection. No such vector is deleted here or identified with q_j. The full
  radiation-zero source and indefinite form (E)–(F) remain.
- The supplied local solution J_n(κr)exp(inφ)sin(βz), with κ²+β²=k² and
  nontrivial angular dependence, defeats universal local phase-rank rigidity.
  This gate does not pursue that false target or convert the local diagnostic
  into a physical pair. The accepted orthogonal and planar all-order facts
  retain their explicit twist, alignment, period, potential, and sign
  hypotheses. None is promoted to a universal X statement.

These distinctions keep the audit faithful to the actual source, but do not
themselves provide the missing positive bridge.

## 6. All kernels, hidden fluid, complete walls, and complete sources retained

No inverse, nonresonance assumption, bad-mode deletion, or strict-coercivity
projection occurs. The full S_jq_j=p condition holds throughout D_j. Green
integration is over each entire own-fluid truncation, never only E. The
surface source is on all Γ_j, with both self and both cross interactions.

Off the walls, V has the exact values 0 on D_1∩D_2, U_1 on G_1∩D_2,
-U_2 on D_1∩G_2, and U_1-U_2 on G_1∩G_2. Only the unbounded common-fluid
component E has a known zero difference. Every hidden component and the
cross-wall traces facing it are retained, without a finiteness assumption.

No PDE through material is asserted: W_j is a mathematical zero extension
with its distributional surface source. No global H², pocket H¹_0, pocket
trace theorem, compact pocket embedding, or source recovery from accessible
patches is claimed. The proof uses H¹ only where justified on smooth own
domains or by the global layer map. Real-frequency kernels remain in (A),
(E), and (F).

## 7. Recommendation, smallest next step, and release

**NO_MATURE_BRIDGE.** The assessment is complete: exact channels and full-wall
source conditions were reconstructed; both complete quadratic kernels were
checked; none controls the common incoming vector. There is no new fact and
no advancement of the verified general N/X/CB/SC coverage.

The smallest meaningful input for a future separately authorized task is a
concrete two-wall kernel identity or estimate controlling the common N vector
itself, with all cross terms, full interior source conditions, and real-frequency
kernels retained. A renamed range exclusion, ordinary sphere smoothness, or
another zero-difference identity is insufficient. The present route should
not continue without that new input. No optional drift work or next author
round is triggered.

No fact_submit was authorized, attempted, or left in flight by this worker.
The worker never owned a submission turn in this gate and releases control
to main for comparison with the N gate. This is not a submission handoff to
either author. Project/Goal stopping, final stage assembly, and any subsequent
assignment remain main's responsibility.
