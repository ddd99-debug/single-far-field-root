# Independent adoption audit: complete sharp-action actual-current theorem

Worker: max. Date: 2026-10-21 UTC.
Status: complete preparation; the adopted theorem remains UNVERIFIED.
This is an independent proof read and scope audit, not a verifier verdict.
Current route worth continuing: yes, by a later explicitly allocated whole-theorem gate.

## Result retained and precise source

The adopted source is the complete max3 v2 proof_attempt GM7d16dcb69786a56e,
timestamp 2026-10-21T16:34:40.506296+00:00. Its original v1,
GM9f2d3edc60687df3, remains preserved. The statement, proof, four native
predecessors and one direct external reference were fetched through gm_get.
The entire mathematical payload was read, rather than just its abstract.
The 881-line report worker_report/max3/20261021T163440Z.md embeds exactly
the same statement, proof and structured references; those three exact
string comparisons passed. The report's other text was read separately.

The retained conclusion is the full actual coefficient-one plane current bound

    integral exp(2(1-eta)K^(1/3)Gamma)|K^(-1)partial_nu U|^2 ds
        <=C_eta K^(7/3), for each fixed 0<eta<1,

where Gamma is lambda times the smaller of BOTH actual shadow curvature
actions integral kappa^(2/3)ds and is zero on illumination.
The family is a finite list of analytic strictly convex complete Jordan
walls with positive curvature, under a fixed compact scale interval,
arbitrary rotations and bounded translations, uniformly in all incidences.
The tightness consumer for both complete currents on the same once-selected
459d sequence is retained as conclusion (B), on every compact subcritical
interval and bounded transverse cone. No source assumption remains in (A).

The adopted files are W15_sharp_action_actual_current_frozen.md,
W15_sharp_action_submission_frozen.json, and W15_sharp_action_refs_frozen.json
in workers/max/drafts/. The JSON is directly usable as the mathematical
fact_submit arguments after main grants a separate serialized turn.
The future source_id should be the GM entry publishing this adoption.
There has been no fact_submit call in this round.

## Exact dependency audit

| Direct accepted predecessor | What is used | What is not inferred |
| --- | --- | --- |
| 0cd40f0fda527b7d | Proof section 1: exact complex-normal cylinder, periodic/two-end Dirichlet domain, unweighted existence and fixed-width H2 regularity. Proof section 3: complete outgoing single layer, sectorial H2 membership, physical exterior traces, and actual plane/layer cutoff construction. | Its small-gamma norm does not imply the sharp rate by increasing gamma. Its pressure band is not used to infer full subcritical positivity. |
| 51d952a7eaff5c6e | Statement (2): the actual normalized current has uniformly bounded unweighted L2 norm; hence ||q||_2<=CK. | No use of its exp(-CK) cap lower bound as an Airy-scale lower bound. |
| 459d8bd60c5aab79 | The actual same-plane balanced sequence, its fixed support curves, compact similarity membership, normal-angle parametrization, positive curvature and fixed geometric jets. | No root reselection depending on eta, t, z, R, a cutoff, or a desired phase. No equality of full far fields. |
| 4a6b18fc73ef4082 | Statement D: actual W_action implies exact tightness (T). Statement A: (T) implies the complete matrix/trace/chi limits with its accepted canonical normalization. | No unconditional sharp W_action premise taken from this fact. No unproved all-p scalar sign imported. Its first-pole barrier is not re-gated. |

All four complete statements were fetched from the fact graph and read.
The precise proof portions read for the new applications were 0cd sections
1-3 in full, and 4a sections 2.4, 3, 4, 8 and 9 in full. The already
accepted 4a coefficient matching and first-pole proof were not re-proved.
For 51d and 459d their accepted statements supply the used assertions;
no unlisted author argument is needed to strengthen those statements.

The complete native predecessor edges, as returned by fact_get, are

    adopted theorem -> {0cd, 51d, 459d, 4a}
    4a -> {459d, 0cd}
    0cd -> {459d, 51d}
    459d -> {f6548348a72fbee7}
    51d -> {}
    f6548348a72fbee7 -> {}

The last node was fetched only to audit the ancestor edges. No additional
formula is imported directly from it in the new proof. The proposed
coercivity estimates remain internal to this one whole theorem, not
independently accepted bricks. Advisory audits and GM author findings are
not native predecessors. In particular, max's frozen sign theorem
GMa1bf3ea925f32434 is not a premise.

## Full cylinder proof check

The operator is the exact pullback at X(s)+omega t nu(s),
omega=exp(i pi/3), A=1+omega kappa t. The measure is real ds dt;
multiplication by the COMPLEX density A is retained. Both normal ends
have zero Dirichlet trace, and s is periodic. For real psi the exact
integration-by-parts identity has tangential product

    A^(-1)(u_s-g u)[psi conjugate(u_s)+(psi_s+g psi)conjugate(u)].

Its expansion is the one used in (3), including the sign of
2i g Im(u_s conjugate(u)). The g' term is incorporated by integration by
parts. No g' term is silently deleted from the strong operator later.
Curvature derivatives occur in psi_s and the strong lower-order coefficients.

The signs of the coefficient bounds hold uniformly for 0<b<=b_0:
Re A>=1, 1-Cb<=Re(A^(-1))<=1, Im(A^(-1))=O(t),
and Re(omega^(-2)A)=(-1+kappa t)/2<0. Constants in the energy proof
depend only on fixed geometric bounds; no thin-cylinder regularity or
Poincare constant is used there.

With H,D,T,S,V,R and E as in the proof, the psi=kappa^(2/3) test gives

    D<=C(K^2 H+T+R).

The exact negative imaginary part, after absorbing CN^2 V into K^2 V
for K large independently of b and eta, gives

    E<=CN sqrt(DH)+CR.

Substitution costs at most T/2+CN^2 H from the T term and
CR+CN^2 H from the forcing term. It therefore closes as

    E<=C(K^(4/3)H+R), D<=C(K^2 H+R).

No estimate for Q^(-1) is used here. The actual forcing R=||Qu|| sqrt(H)
remains throughout, so these inequalities cover arbitrary forcing and
both arbitrary tangential and normal frequencies.

Returning this coarse bound to the first real test keeps the leading
coefficient and yields

    D<=(1+Cb)K^2 H+CK^(4/3)H+CR,
    2G N sqrt(DH)<=2G(1+Cb)K^(4/3)H+CKH+CR.

The second real test, psi=kappa t, has the needed lower-bound sign:
the normal-square and negative g^2 terms are nonpositive; after moving
them to the other side their nonnegative contributions may be discarded.
Every remaining error has the bound recorded in (12):

    sqrt(TH), (1+bN)sqrt(SV), NV, bR.

Using the coarse estimate gives, respectively,
CK^(2/3)H+CR, CK^(2/3)H+CR, CK^(-1/3)H+CK^(-5/3)R, and CbR.
Thus S>=K^2 V-CK^(2/3)H-CR. In particular the second curvature
potential has been proved from the full equation, rather than asserted
from a selected xi=K mode.

The negative g^2 contribution in the final imaginary equation is
CN^2 V<=CH+CK^(-4/3)R. Combining both real constraints gives

    c(1-C_*b)(T+2K^2 V)
       <=2(1-eta)lambda(1+C_*b)K^(4/3)H+CKH+CR.

Here all constants are uniform in b<=b_0 before b_eta is fixed.
The Dirichlet ground-state factorization yields

    T+2K^2 V>=a_1 2^(2/3)K^(4/3)H,
    c a_1 2^(2/3)=2lambda.

Choose a fixed b_eta with C_*b_eta<=eta/4 and then take K large.
The leading gap is at least lambda eta K^(4/3)H; CKH is lower order.
This proves the stated K^(-4/3) L2 estimate internally, followed by
the K^(-2/3) normal and K^(-1/3) tangential derivative estimates.

For existence, the accepted unweighted inverse is conjugated at each
fixed K on the same H2 Dirichlet domain. This establishes surjectivity;
no exponential multiplication norm is used as a polynomial estimate.
Fixed-width H2 and normal trace estimates are invoked only AFTER the
gap and the fixed choice b=b_eta. Their constants may depend on b_eta.

## The one constant clarification in the adopted text

The source v2 wrote the abstract H2 bound as C_eta while allowing any
fixed C_0 in |Phi''|<=C_0 N^2. The adopted text makes this dependence explicit:

    ||P_Ku||_2<=C_eta[1+(1+C_0)K^(-2/3)]||Qu||_2,
    ||u||_(H2)<=C_eta[K^(2/3)+1+C_0 K^(-2/3)]||Qu||_2
                <=C_(eta,C_0)K^(2/3)||Qu||_2.

The preceding L2/derivative gap did not use C_0. In the actual action
weight, C_0 is uniform once the family and mollifier are fixed.
The full actual theorem therefore retains C_eta and exponent 7/3.
This is a constant-dependence clarification, not a weakened source
statement or a new mathematical result.

Other edits only make existing definitions explicit: J is a positive
integer; Ai uses its standard real-axis normalization; the maximum in
section 2 is explicitly that of Gamma; and the physical arclength,
curvature-action and matrix scaling are displayed in section 4.
The final exclusion now says pressure comparison for all directions,
to distinguish that absent conclusion from the all-incidence upper bound.
Every original estimate (A), (B), and (1)-(28) is retained.

## Action smoothing and full actual source

In the action coordinate dx/ds=kappa^(2/3), distance to illumination
is exactly the minimum of the two shadow path actions. A nonnegative
unit-mass mollifier at width N^(-1) preserves its Lipschitz constant.
The resulting Phi has exact slope allowance
|Phi'|<=(1-eta)lambda N kappa^(2/3), second derivative O(N^2), and
bounded difference from (1-eta)N Gamma. This treats both glancing
corners and the switch of the two actions without another eta loss.
The weight is bounded on illumination and the ell<=2/N strips.

The source is the actual full layer
s_out=-integral (i/4)H_0^(1)(K|x-y|)q(y)ds_y.
Convexity gives positive imaginary part of its complex distance squared,
and native0cd supplies the continued exterior branch, H2 membership and
the traces (p_c+s_c)|_0=0 and partial_t(p_c+s_c)|_0=omega q.
This uses the whole actual q and the original coefficient-one plane.

The exact cutoff U_c=zeta s_c+[(1-chi_N)eta_0+chi_N eta_1]p_c
vanishes at both normal ends and has derivative omega q at zero.
The full commutator contains pure normal and tangential derivatives,
including coefficient derivatives, and no mixed second derivative.
The four exhaustive residual classes were checked separately:

| Class | Weighted L2 estimate and reason |
| --- | --- |
| Fixed-depth outgoing-layer cutoff | poly(K) exp(-c_b K+CN), smaller than every inverse power |
| Short normal plane cutoff eta_0 | Pointwise O(K^2), support depth O(K^(-1)), bounded weight: O(K^(3/2)) |
| Tangential chi_N derivatives | Pointwise O(NK+N^2), two strips of total length O(N^(-1)), bounded weight: O(K^(7/6)) |
| Fixed-depth shadow eta_1 cutoff | alpha.nu>=c ell, Gamma<=C ell, ell>=1/N: poly(K) exp(-c_b K^(2/3)) |

Illuminated complex-plane growth is controlled by the O(K^(-1))
short cutoff. Fixed-depth constants may worsen as b_eta decreases,
but b_eta is fixed independently of K. The residual norm is
O_eta(K^(3/2)); the H2 trace gives ||e^Phi q||_2<=C_eta K^(13/6).
Dividing by K and squaring gives exactly 7/3. Since A(s,0)=1,
the boundary trace measure is ds without an extra metric factor.
The estimate includes all interference of both actual propagation paths.

## Actual consumer and fixed sequence

For each member of the once-selected 459d sequence, u_j(y)=U_j(Ly),
K=kL, and the complete rescaled problem has unit incident plane exp(iKd.y).

    K^(-1)partial_nu_y u_j=(L/K)q_j=q_j/k=w_j,
    ds_physical=L ds_Y, kappa_Y=rho_(K,j)^(-1),
    kappa_physical=L^(-1)kappa_Y.

Thus k^(1/3) times the physical curvature action equals K^(1/3)
times the rescaled action, on each of the two paths. The rescaled
obstacles lie in the fixed B_+,B_- family with scales [1/2,2],
arbitrary rotations and zero translation for every large selected K.
Conclusion (A) supplies precisely 4a-D's W_action with mu_eta=7/3.

Also Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L) is exactly the rescaled
integral of exp(2sigma a.Y_j)(a.n)(Re w_j,Im w_j)^{otimes 2} ds_Y.
The critical value is lambda r_+^(-2/3)=t_c(r_+).
No incident phase, source, root, normal convention or arclength is changed.

The logical order is: fix the sequence; fix I_0 and Z; choose eta with
1-eta>T_0/t_c(r_+); then fix the logarithmic cutoff D and a sufficiently
high but fixed matching order; take K along the sequence and finally R
to infinity. Accepted4a supplies the geometry and logarithmic matching.
The remote tail is bounded by K^(11/3-2c_*D). A bound only beyond R/N
would leave a power of K and is not asserted to prove tightness alone.
No canonical-profile or first-pole package is re-proved or re-submitted.

## Direct references, history, and audit limits

The only direct external reference is the NIST DLMF Airy chapter:
[Airy's equation](https://dlmf.nist.gov/9.2#E1),
[real zero ordering](https://dlmf.nist.gov/9.9#i), and
[positive real asymptotic](https://dlmf.nist.gov/9.7#E5).
The primary pages were opened directly this round, including
zeta=(2/3)z^(3/2), u_0=1 and the sector of (9.7.5).
DLMF's first zero is negative; the theorem's a_1 is its positive modulus.
The finite-interval Dirichlet inequality is proved in the manuscript,
so no nonselfadjoint spectral theorem is being cited without a norm bound.
DLMF is not an arXiv paper; no arXiv identifier is invented.
The year in the metadata is the access year.
Hankel/source references are inherited through native0cd; the source
matching/profile references are inherited through native4a.

The entire 573-line sharp_action_actual_source_upper_audit.md was read.
Its earlier HL complex-spectral-curve mismatch remains valid as a
critique of that shortcut; the adopted proof does not use HL's lemma.
The entire 438-line v1 advisory audit and its newly appended 150-line
v2 delta were read. The delta arrived during this round and confirms
the coarse-bootstrap and scaling checks at advisory level.
Neither audit is treated as a verifier or mathematical predecessor.

The R017 and C093-C095 shared history interface passages were recalled
at the scope stated in TASK: full source compensation and complete
same-plane response must be retained. Their positive mechanism is
respected here by the exact full outgoing-layer attachment. No corpus
reproof or three-dimensional theorem transfer was attempted.

No additional mathematical defect was identified by this independent
read. That is an author judgment, not acceptance. The first unverified
arrow is still the entire new sharp-action theorem, with its actual
consumer, entering the fact graph through a later legal fact_submit.
No global lower/phase/cap bound, supercritical comparison, all-direction
pressure sign, or original unrestricted uniqueness conclusion follows
from this audit alone.

## Reading and operations ledger

Read TASK at the start and after the proof pass, fixed PROBLEM, and current
expert_guidance/GUIDANCE including the do-not-cite/version instructions.
Recalled local notes/events and used indexed gm_search/fact_search,
including the correct verdict traces for 0cd, 51d and 4a.
Read the complete source mathematical payload and report, the exact
native statements and proof portions specified above, both full shared
sharp-action notes, and the indicated history passages.
Skills used: query-memory, direct-proving, search-math-results.

All file hashing, JSON serialization, and exact string comparisons were
document bookkeeping. No mathematical computation or certificate replay
was run, no actor spawned, no Goal/model/account changed, no physical
counterexample constructed, and no outward publication or messaging used.
The task explicitly preserves max2's current M gate and requires a
separate later main assignment before any submission by max.



