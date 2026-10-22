# Pressure-route coverage on one physical sequence after W10/W11

2026-10-21, sub3. Independent architecture audit; advisory, not a native
acceptance. Progress window: **13:15:51–15:15:51 UTC**. Source readback through
15:37:02 UTC; later activity is separated below. No additional actor,
submission, computation, physical construction, or publication was undertaken.

**Judgment.** W has made modest but real progress on its auxiliary pressure
question. The accepted work now supplies one physically balanced sequence and
a complete signed growing forward band on that sequence. Conditional W11
would remove the previously identified logarithmic-overlap obstruction for a
small fixed Airy-scale interval. These are substantive advances.

Nevertheless, even a positive answer to max's present full signed Fock-profile
question would leave an independent global shadow/phase problem. Neither the
accepted coarse cap lower bound nor W11's weighted upper norm supplies the
needed shadow cap coercivity at the creeping scale. There are also angular
and same-family compact-window transfers to finish. The next Fock question
is bounded and plausible; a full all-weight countertest of S_W is not yet
reduced to that one question. Such a countertest would settle the strength of
an auxiliary necessary condition, not the original uniqueness problem.

## 1. The logical target and the family that must not change

Keep the original physical k,d and incident coefficient one. Fix once the
epsilon, delta, reference bodies and one selection of all roots supplied by
**459d8bd60c5aab79**. Write

    K=K_m, L=K/k, N=K^(1/3), E_K=log(2+K)/K,
    A_-=L R_(psi_K) B_-, A_+=L s_K R_(phi_K) B_+,
    sigma=L tau, Pi_j=P_j/(k^2 L), DeltaPi=Pi_+-Pi_-.

Here K_m=pi m/H_0+O(log m), while s_K-1, phi_K, psi_K are O(E_K).
This is an unbounded sequence of finite physical sizes, not every prescribed
real L. No continuity of the selected roots is assumed. The same roots and
walls are retained for every weight, direction, transverse parameter and
phase in this audit.

The rescaled walls are denoted Y_(K,j), their normalized actual currents
w_j=q_j/k, and W_j=(Re w_j,Im w_j)^T. In these variables

    Pi_j(sigma,a)=int_(boundary B_(K,j))
                    exp(2sigma a.Y_j)(a.nu_j) W_j W_j^T ds.

The uniformly positive support separation required by 51d is available here.
Indeed h(theta)>=1 and |p(theta)|<=16/3, so the reference support gap is
at least epsilon/2 under 459d's stated delta bound. Its O(E_K) support
convergence leaves, for example, a fixed gap g=epsilon/4 after increasing
the sequence threshold. This only checks the scope of an existing theorem;
it does not select a new physical family.

The exact auxiliary proposition, from the original separator task, is

    S_W: every distinct admissible strictly nested actual pair with
         DeltaP(0,a)=0 for all a has some tau>0, a in S^1 and b!=0
         such that b^T DeltaP(tau,a)b<=0.

Thus a refutation needs **one finite actual pair** with DeltaP(tau,a)>0
for every tau>0 and every a. A sequence of separate compact-window witnesses,
or positivity at each fixed parameter with an uncontrolled threshold, does
not supply that quantifier. A finite collection of uniform regime theorems
covering all parameters for every sufficiently large member would suffice:
one could then choose a single member.

Native **f6548348a72fbee7** retains the complete outer trace T, normal terms,
tangential terms and source response. Its zero rows are precisely complex
backscatter equality and equality of the two real momentum components.
Full matching gives T=0 and the strict annular Gram identity. Zero rows do
not give T=0. The Gram identity is a necessary consequence of a hypothetical
match, not independently measured extra data. R017 P002/MAIN003 and the
complete-real-kernel restriction retain their reviewed scope.

For a real symmetric matrix B, positivity means

    tr B > |chi B|,       chi B=B_11-B_22+2i B_12.

Consequently a trace estimate, scalar nonvanishing, or an unsigned local
Gram cannot by itself determine the signed outer-minus-inner pressure.
Native **20f9e688b3a33c06** refutes C_W, not S_W. It establishes some negative
tests after exact zero rows; it does not establish a separator for every pair.

## 2. What the accepted and conditional results actually cover

| Input | Exact family and quantifiers | Paid conclusion | Boundary of use |
| --- | --- | --- | --- |
| 0535d8ff0f63926f | For **each fixed S>0**, an S-dependent family exists for every sufficiently large real L. Constants and reference bodies may depend on S. | All a and 0<sigma<=S: DeltaPi>=c_S sigma I. First moments are positive. | This is **not** the selected 459d family. It supplies no cell of its coverage map without a separate transfer. S cannot grow with L in this theorem. |
| 459d8bd60c5aab79 | One selected sequence, independent of all later weight parameters. | Exact zero rows; quantitative glancing positions/radii; original-complex-current preservation on fixed scaled glancing charts; positive two-real-phase local Gram for each fixed T and 0<=sigma/N<=T. | Its local matrix has no signed a.nu and no inner subtraction. It is not complete pressure positivity. |
| a857c2f17dbf9392, accepted W10 | The **same selected 459d sequence**. Every fixed eta in (0,1/3) and finite Z has fixed S_*,K_*. | For S_*<=sigma<=K^(1/3-eta), a=sqrt(1-z^2/sigma^2)d+(z/sigma)e, abs(z)<=Z: DeltaPi>=c_epsilon sigma^(-4) I, c_epsilon=(11/16)epsilon/(1+epsilon)^4. These are complete signed physical matrices. | No eta=0; no Z=Z(K); no other directions. Its uniform limit with a lower cutoff tending to infinity makes no assertion on an empty interval. |
| 51d952a7eaff5c6e | Finite analytic positive-curvature reference list and compact similarities, all incidence/cap directions. This includes the selected walls and their fixed support gap. | Every fixed support cap has Gram >=c exp(-CK) I; whole-wall int abs(w)^2<=M. Hence DeltaPi>=c/4 exp(2sigma(h_+(a)-r)-CK) I for **all a and sigma>=AK**. | The tail begins at physical tau>=Ak. It is not a sigma>=A K^(1/3) theorem. |
| W11, GM d622fb3d2db8610e | **UNVERIFIED** candidate on the same sequence; for each finite Z, some fixed t_*>0,S_*,K_*. | Conditionally, the same signed lower bound for S_*<=sigma<=t_*N and abs(z)<=Z. Separately claims int exp(2gamma N ell)abs(w)^2 ds<=C K^(7/3) for the actual full current on the finite similarity class. | gamma may be small and nonoptimal. This is an upper norm with polynomial loss, not a lower bound or two-path complex asymptotic. t_* depends on Z and the small pressure margin; it is not all fixed t. |
| FP(I,Z), named conditional W12 input below | Same sequence; compact t interval I and fixed finite transverse Z, with actual-source transfer on that interval. | A positive full signed profile with a uniform margin would cover sigma/N in I and abs(z)<=Z. | No theorem of this name is currently accepted. A formal profile sign without its actual weighted transfer pays no physical regime. |

The physical weight scales should stay visible:

    fixed sigma: tau=O(k/K);
    sigma=tN:    tau=t k K^(-2/3);
    coarse tail: tau>=Ak.

They are not adjoining endpoints merely because each result is described as
a high-frequency estimate.

### A limited signed use of the accepted glancing Gram

There is a useful distinction between the forward direction d and small
fixed neighborhoods U_G of the two transverse directions +e,-e. The accepted
Gram can support a signed cap-domination argument in U_G. The following is
an **advisory implication from the accepted inputs**, not another registered
fact or a claim of general signed positivity.

Choose a fixed nonzero compactly supported smooth cutoff 0<=chi<=1. At the
appropriate OUTER glancing angle theta_g set chi_K(theta)=chi(N(theta-theta_g))
and let J_K be its supporting arc of width O(1/N). The t_0=0 part of 459d gives

    int_(J_K) chi_K W_+ W_+^T ds >= c_0 K^(-1) I.

For a near +e, use the upper glancing point; for a near -e, the lower one.
At the central direction this is the outer support point, and 459d's vertical
separation is epsilon+O(E_K). Strict convexity separates this point also
from the outer negative-normal arcs. Uniform geometric convergence and
continuity therefore permit fixed U_G, alpha_0>0 and g_0>0 such that, for
all sufficiently large members and all a in U_G, throughout J_K,

    a.nu_+ >= alpha_0,
    a.Y_+ >= b_K(a)+g_0,
    b_K(a)=max{h_(K,-)(a), max_(a.nu_+<=0) a.Y_+}.

The 51d whole-wall bounds then give the explicit sufficient comparison

    DeltaPi(sigma,a)
      >= exp(2sigma b_K(a))
          [alpha_0 c_0 K^(-1) exp(2sigma g_0)-2M] I.     (G)

In particular these inputs support positivity on U_G for sigma>=C_G log(2+K),
with **no upper restriction on sigma**. Large weights use the minimum
projection on the same arc, rather than extending 459d's weighted local
limit to unbounded t_0. This is why no illicit T=T(K) is involved.

The two extra ingredients in (G), a positive normal factor and projection
separation from both adverse contributions, are indispensable. At a=d the
glancing normal factor is zero and the glancing point lies behind the inner
forward support; neither ingredient holds. Thus (G) cannot turn the accepted
unsigned Gram into a general pressure theorem. If this implication is used
as a new graph predecessor, its exact statement still belongs to the normal
worker/verifier process; this audit makes no submission.

### Compact complement map on the selected sequence

Choose U_G as above and choose a small fixed kappa_0>0 so that
|a.d|<=kappa_0 is inside U_G. The other directions divide into the backward
illuminated sector a.d<-kappa_0 and the forward sector a.d>kappa_0.
Inside the latter distinguish the fixed-Z cone C_Z(sigma) of W10/W11 from
its complement. For large sigma this covers all directions, with harmless
overlaps. Below any fixed lower cutoff use the compact-weight row instead.

| Weight/direction regime | Present coverage on this sequence | Smallest remaining arrow / new source information |
| --- | --- | --- |
| sigma=0, all a | Accepted 459d exact balance. | None at zero; this does not determine its first derivative. |
| 0<sigma<=S_0, all a, S_0 fixed | Not a conclusion of 459d, a857 or 51d. 0535 cannot be pasted in. | Same-reference positive geometric model plus uniform physical C^1-in-sigma transfer and exact zero rows. C^0 error alone does not control sigma down to zero. Existing fixed-body GO/phase tools plausibly suffice; no new deep-shadow lower theorem is intrinsically needed. |
| S_0<=sigma<=K^(1/3-eta), a in C_Z(sigma) | Accepted a857 after its fixed lower cutoff, for each fixed eta,Z. | Paid at that scope. No eta(K)->0 or Z(K)->infinity substitution. |
| K^(1/3-eta)<sigma<=t_*N, a in C_Z(sigma) | Conditional W11; overlaps a857 for sufficiently large K. | Whole W11 acceptance, not a repeated derivation of its source attachment. |
| sigma/N in a compact interval above t_*, a in C_Z(sigma) | Conditional FP(I,Z), only where actual-source transfer is justified. | Complete signed profile sign with uniform margin and a valid weighted tail range. No new source theorem below an already justified decay ceiling may be needed; above it, one is. |
| a in U_G, sigma>=C_G log(2+K) | Advisory consequence (G) of accepted local Gram and global upper norm. | Only its explicit geometric/matrix application remains to be packaged if needed; no deep-shadow lower estimate. The smaller intervening weights still need the same-family GO transfer. |
| a.d<-kappa_0, sigma above a fixed cutoff but below AK | No complete pressure theorem at this scope among the requested native statements. | A uniform real-phase Gram on a fixed illuminated exposed cap plus cap domination. The actual fixed-body GO expansion already used by 51d is the relevant source input; retain the phase-stationary backward direction. This is a bounded transfer problem, not the global creeping bottleneck. |
| Forward a outside C_Z(sigma) and U_G, sigma below the usable decay ceiling times N | Not covered by a857/W11 as stated. | Uniform one-endpoint/tangency estimates and outer/inner comparison for growing abs(z)=sigma abs(a.e), including the angular overlaps. W11 upper control and the accepted local source information offer a plausible transfer; a theorem for every fixed Z is not that uniform result. |
| Forward sector outside U_G, from the usable local-profile ceiling through sigma<AK | Open, including t near the decay/action transition, t growing with K, and N<<sigma<<K. | Actual shadow excitation/phase coercivity or a complete global signed action comparison. Local Airy positivity and upper decay do not furnish this. |
| sigma>=AK, all a | Accepted 51d on the same sequence. | Paid, with its actual A and K exponent. |

The first row of missing signs has a concrete historical lead, not an
invented new family: max's W8 report, section “A fixed reference geometry
that repairs the defect,” gives an author-level positive tensor for the
same h,p geometry and all model weights. It requires a sufficiently small
fixed delta. The accepted 459d statement allows its entire displayed delta
interval and does not assert this tensor conclusion. Its use must therefore
specify that the already selected delta satisfies the model condition and
complete the actual compact-window transfer. Neither condition is silently
declared paid here.

## 3. What a positive full Fock answer would and would not buy

I read max's task and public plan **af8c24b1419e7e23**, timestamp
15:07:32.566889 UTC. The proposed reciprocal-Airy transform, curvature scaling,
first-pole threshold and radius derivative inequality are max's derivation,
not this audit's. They are used only through the following named conditional
input:

**FP(I,Z).** On a compact I within the actual admissible t-domain, the complete
signed profiles M_j(t,z) satisfy

    sup_(t in I, |z|<=Z)
      ||N^4 Pi_j(tN,a_(tN,z))-M_j(t,z)|| -> 0,
    inf_(t in I, |z|<=Z) lambda_min(M_+(t,z)-M_-(t,z)) > 0.

The first line includes both complete currents, signed normals, original
physical phases, both glancing points and the complete remaining wall. It
is conditional on whatever W11 or stronger actual-source statement is used
to control that wall. A positive scalar formal integral alone is not FP.
This definition specifies the downstream consumer; it asserts no new formula.

FP would replace W11's small-Fock-minus-GO error comparison by the actual
fixed-t sign on I. It would be a meaningful essential reduction of that
technical sign question. It would still leave:

1. **The actual transfer ceiling.** W11 explicitly works below thresholds
   derived from gamma and the local Fock decay rate; its proof chooses
   T<=min(1,gamma/4,lambda/4). A small admissible gamma is not the sharp
   first-mode action. Positivity of a canonical integral up to its first
   pole does not extend an actual-source estimate to that pole.
2. **Parameter boundaries.** Uniform convergence on each compact I does
   not control t=t(K) approaching the first threshold, its transition
   layer, or t growing without bound. A changing dominant shadow location
   requires a new uniform model or a different comparison.
3. **The transverse complement.** Every fixed finite Z leaves sequences
   |z(K)|->infinity. Matching two endpoint dominance to a bounded-z theorem
   needs constants and an overlap, not a union of pointwise limits.
4. **A real overlap with a tail.** The accepted tail starts at AK. Even a
   future A_sh N tail must have a demonstrated overlap with the full
   signed middle range. No inequality A_sh<=T_usable has been proved.

A negative profile with a strict nonzero error margin would also have a
consumer: it would disqualify this selected family as an all-weight-positive
countertest of S_W. It would not prove S_W for every actual pair. A zero
leading eigenvalue alone would require further analysis. No numerical
profile or original physical-counterexample construction is proposed here.

**Dated later author input, 15:32:18.142599 UTC.** Before this audit closed,
max exposed GM **952f6762fe407e30**, a complete UNVERIFIED W12 candidate. I
read its proposed conclusions A–C for scope, not its Fock derivation as a
second correctness review. It supplies a conditional profile/tightness
theorem and a proposed actual first-pole barrier, while explicitly leaving
the full middle profile sign OPEN. Its claimed canonical signs near t=0
and near the first outer pole do not fill the interval between them. Thus
the positive FP input above has not arrived.

Its precise new source interface is, for each compact I below the first
outer threshold and each fixed Z,

    lim_(R->infinity) limsup_(K->infinity) sup_(t in I, |z|<=Z)
      N^4 int_(shadow, ell_j>R/N)
        exp(2tN a.Y_j)|a.nu_j| |w_j|^2 ds = 0, j=+,-.    (TIGHT)

The author claims this is sufficient for the complete profile and necessary
for its complete trace limit. Under the explicit hypothesis W_gamma, the
weighted upper norm with any fixed polynomial loss, the candidate supplies
(TIGHT) on each compact I inside (0,min(gamma,t_c(r_+))). This conditionally
extends the conservative W11 matching range; it still does not extend gamma.
The claimed thresholds are t_c(r)=beta/(2^(1/3)r^(2/3)), with beta the
imaginary part of the outgoing first Airy pole, so t_c(r_+)<t_c(r_-).

The independent author barrier is a lower bound of order (log K)^2 for
N^4 Pi_j at its own threshold, and greater than every fixed K power at each
fixed t above that threshold. If accepted, it would rule out a finite
glancing-profile limit there and also rule out W_gamma with gamma>t_c(r_j).
It would make the need for a new global regime especially concrete. These
logarithmic strips remain near glancing; they are not the fixed deep-shadow
support caps required by (CAP_N). These are also individual-wall lower
bounds: they give neither an inner upper bound
at the outer threshold nor an outer-minus-inner sign beyond it. The accepted
whole-wall upper bound allows exp(CN) weighted growth, which is not dominated
by an arbitrary fixed-power lower bound. No comparison is inferred from two
diverging lower bounds. All these later W12 conclusions remain author-level
conditional information in this audit.

## 4. The independent shadow/phase bottleneck and consumable estimates

### Why the present lower and upper estimates do not close it

The accepted all-direction cap lower bound has loss exp(-CK). W11's proposed
upper estimate implies, for a shadow set with ell>=ell_0,

    int |w|^2 ds <= C K^(7/3) exp(-2gamma N ell_0).

It provides no positive lower bound, no nonzero excitation coefficient, and
no smallest-real-phase-eigenvalue estimate. Retaining the exp(-CK) lower
bound while improving an adverse term by exp(-cN) still leaves an O(K)
loss to overcome in the cap-domination comparison. It cannot move the
all-direction tail to O(N). The polynomial loss is absorbable in a
logarithmic matching strip; the missing inequality direction is not.

W11 does supply genuinely new actual-source information conditionally: it
controls the entire outgoing unit-plane current, rather than a finite-source
Green kernel or a freely selected density. Its complete weighted upper norm
can make the whole shadow an error in a restricted range. This directly
answers the earlier artificial logarithmic error-envelope obstruction.
Repeating the old literature access limitation would not refute that new
source attachment. My prior W11 audit found no concrete gap in its reading
scope, with the qualitative sectorial-domain step accurately identified;
that advisory conclusion remains separate from its pending native gate.

Beyond that range, a shadow contribution may cease to be a small error.
For two creeping paths w_1,w_2, the pressure encodings contain both

    |w_1+w_2|^2,                 (w_1+w_2)^2.

The second contains 2w_1w_2. The optical phases of the two paths can sum to
a constant along the shadow arc; that term cannot be discarded by the
averaging that suppresses a phase difference. A trace comparison is then
insufficient. Moreover O(E_K) perturbations of a wall can make O(K E_K)
changes in a global optical phase. Local original-phase preservation in
459d is valuable but is not a theorem that every global phase change is
small. A source formula must retain the actual balanced geometry and phases.

### A weaker, directly useful replacement for full two-path asymptotics

For the tail consumer it suffices to prove the following actual-source
estimate on the selected **outer** walls; no inner cap lower bound is needed.
Fix the cap depth r from 51d's support-gap argument. With constants
c,C,p independent of K and cap direction, ask for

    inf_(|b|=1) int_(Gamma_(K,+)(a,r)) (b.W_+)^2 ds
       >= c K^(-p) exp(-C N).                           (CAP_N)

It suffices to supply this on directions still uncovered by the easier
illuminated/glancing cap arguments; an all-direction formulation is convenient.
Only the actual coefficient-one currents on this fixed sequence are required,
not a theorem for arbitrary moving shapes. Together with the accepted
whole-wall upper bound and support gap, (CAP_N) would give an all-direction
signed tail sigma>=A_sh N: the extra p log K is absorbed in the N scale.
This is its exact downstream consumer.

This lower estimate has not been obtained from W11. A source-sensitive
propagation/observability estimate with K^(1/3) loss could in principle
supply it, but W11's upper inverse estimate is not such an observability
theorem. Nor would a scalar integral lower bound replace the infimum over b.

The previously stated **SC** hypothesis is a stronger sufficient route:
both actual normalized paths, their physical excitation phases, uniformly
nonzero leading coefficients, and an additive error o(1) relative to the
SUM of path magnitudes. Max's public W10 bridge explains how a subarc away
from the equal-action point gives a dominant oscillating path and a cap
Gram lower bound. It does not require a differentiated remainder, an error
relative to a cancelling sum, or a lower bound on the exponentially weaker
path. That conditional implication is useful advice, not an accepted SC
theorem. The finite-Green versus normalized unit-plane distinction and the
printed normalization discrepancies remain exactly as in the prior audits.

Even (CAP_N) does **not** close the route alone. The resulting A_sh depends
on an attenuation loss and on the small support gap. W11 may allow only a
small gamma; the full local Fock integral has its own first threshold.
No overlap follows just from all these constants being positive. The
intervening signed/action comparison has its own consumer and must be paid.

### The norm that would actually transfer a global signed comparison

Suppose a proposed full-wall model v_j retains both paths and original phases
on the actual Y_(K,j). Put

    dmu_j=exp(2sigma a.Y_j)|a.nu_j| ds,
    E_j=||w_j-v_j||_(L2(mu_j)), B_j=||v_j||_(L2(mu_j)).

The matrix error is bounded by E_j(2B_j+E_j). Thus a sufficient, precise
consumer is a model signed margin m_K(sigma,a)>0 with

    lambda_min(Pi_+^model-Pi_-^model) >= m_K(sigma,a),
    sum_j E_j(2B_j+E_j) < m_K(sigma,a)                  (TRANSFER)

uniformly over the entire missing angular/weight region. This controls
trace and chi together without differentiating an error. An unweighted
algebraic remainder, a shadow upper norm alone, or a formal action ordering
does not satisfy (TRANSFER). The model sign itself is a substantive separate
obligation; naming m_K does not prove it or reduce it to a norm estimate.

The short list of missing arrows is therefore:

    same-family compact and angular transfers
      + FP on its actual uniform domain
      + shadow cap coercivity and a signed overlap/action comparison
      -> one all-weight-positive actual pair
      -> refutation of S_W only.

A direct global signed-pressure inequality could bypass the cap/asymptotic
route, but no such estimate is currently supplied by the full defect identity.

## 5. Architecture judgment and alternatives for main

The current max question remains a reasonable bounded investigation: it has
a concrete canonical profile, a decisive strict sign test, and a specified
conditional transfer to an actual band. It is materially different from
improving W11's small-error constant. This audit does not duplicate it.

An affirmative result would support continuing W as an **auxiliary
compatibility diagnostic**, with a clearer decision point at the global
shadow source theorem and actual overlap. It would not justify describing
the original target as one Fock lemma away. An indefinite sequence of better
local constants, refreshed creeping citations, or ever larger fixed windows
without a full consumer would separate the activity from uniqueness.

The alternatives have different mathematical costs and payoffs:

| Alternative | What a successful result would decide | Remaining cost / reason to compare it with other routes |
| --- | --- | --- |
| Complete the already assigned FP sign/transfer question | Pays or defeats a genuine Airy-scale band on the selected family. | Bounded and informative, but neither outcome proves universal S_W. |
| Seek actual (CAP_N), rather than every detail of a two-path formula | Moves a uniform tail from AK to A_sh N with an explicit consumer. | Requires new lower/phase information and still leaves an overlap; W11 upper estimates cannot replace it. |
| Develop the complete global signed shadow/action model | Could join local bands to the tail and finish the auxiliary all-weight countertest. | Potentially a substantial diffraction problem. Original phases, competing paths and all angles are load-bearing; no short closure is currently established. |
| Preserve the independent M and nonnested/source-singularity investigations | Tests source conditions closer to the original matching hypothesis. | M still needs original-measure moments and complete source correlation; nonnested and focal/Schwarz transfers have their own unpaid entrances. Their existence does not make W valueless or supply a finished competing proof. |

Main owns allocation. Evidence that would materially change this comparison
is an actual FP margin, an actual (CAP_N) with usable constants/overlap, a
strict negative physical pressure margin, or a new original-source exclusion
on another route. Finishing a plan or freeing a role is not such evidence.

C093–C095 remains a positive architectural input: the general local-input
inverse, genuine finite response to the same original plane, and joint
degree/feedback closure explain why finite physical balancing is credible.
459d realizes its own two-dimensional balancing mechanism. Those historical
results do not supply signed two-dimensional pressure, shadow cap coercivity,
or full far-field equality for this sequence. No three-dimensional
counterexample has been imported as a two-dimensional fact, and the closed
original physical-construction route has not been reopened.

## 6. Genuine progress, with the requested time boundary

I applied the assessing-genuine-mathematical-progress skill to mathematical
content in **13:15:51–15:15:51 UTC**, not to file/fact volume.

| Criterion | Evidence and assessment for W |
| --- | --- |
| New understanding | The repaired glancing geometry and joint common-size balancing isolate a real physical-phase issue; 459d supplies one family independent of weights. a857 shows that signed pressure, not merely a local norm, survives on a growing band. |
| Reduction of remaining difficulty | The finite physical balancing and sub-Airy forward sign are paid. The global shadow comparison and source lower estimate remain new problems. No general original-source exclusion, nested uniqueness theorem, or all-weight witness has been obtained. |
| Essential technical advance | 51d establishes actual two-phase cap nonconcentration with exp(-CK) loss; 459d controls the balanced actual glancing source; a857 establishes the complete signed bound with fixed exponent loss. W11 proposes a genuine new actual-source attachment, but remains unverified. |
| Comparison with previous exploration | R017 left full physical compensation and all finite-weight discrimination unresolved. Earlier native 20f9/0535 settled nonredundancy and prescribed fixed windows, not one all-weight family. The current results cross actual balancing and growing-weight interfaces beyond those baselines; they do not remove R017's complete-source compensation in general. |

**W classification: modest but real progress at an auxiliary interface.**
There is no basis for “substantial progress” toward the original universal
uniqueness statement in this window. The global difficulty has not been
converted into a single routine remainder estimate.

Dates/scope used: 51d's completed acceptance report is 13:48:11 UTC;
459d was accepted at 14:14:56.769 UTC; a857's completed gate report is
15:03:04 UTC. These belong to the requested window. 0535 was accepted at
12:14:03 UTC and 20f9/f654 are earlier baselines, not new credit here.
W11 was exposed as a complete unverified candidate at 14:50:25.904474 UTC.
The W12 plan was exposed at 15:07:32.566889 UTC. Its 15:11:53.583442 UTC
numerical screen, GM 986df6d536560473, explicitly claims only uncertified
finite samples; it is not counted as a profile theorem or proof progress.
No computation or numerical profile was made or reproduced in this audit.

For comparison, **M also has modest but real auxiliary progress** in this
window: e4c1af8963ee1d40 gives equality of the full original singular measures,
and f783607d295976c1 gives the complete actual-q paired-product diagnostic,
including roots that fail both individual source equations on the prescribed
sheet. Neither supplies zero common mass, original half-moments or zero
Mixed mass. At the window boundary the two-row common-loss candidate was
pending and max3's moment work was conditional. Its later actual acceptance
is recorded separately below; no moment conclusion is borrowed from that
acceptance or from the continuing source work.

H/T/I/P/O/A/S/Q/G have no new verified terminal source exclusion in this
window according to the current board/control record. Their reviewed R001–R017
restrictions, complete comparison geometry, vortex information, finite fibers,
focal restrictions and full-kernel tests remain positive baselines. This is
a comparison of current progress, not a declaration that these routes died.

**Post-window activity, readback through 15:37:02 UTC.**

- **15:21:42.573215:** common-loss removal was accepted as
  **45afb76ace565c1e**. I fetched its full native statement: both original
  coordinate-log Herglotz singular parts vanish, under its explicit actual-q,
  selected-component, physical-germ and original-disk interface. This is
  additional modest but real M progress after the window. It asserts no
  source-interface existence, endpoint moment, zero Mixed mass or uniqueness.
- **15:25:41:** the current board records max2's actual W11 adoption/gate
  assignment after the complete common-loss report, release and natural stop.
  GM **578a07fe9dbc4740**, timestamp **15:34:42.657789**, records its independent
  adoption as still UNVERIFIED. Thus the task-time “W11 waits” state has moved
  to an actual serialized gate, not to acceptance. This audit grants no turn.
- **15:26:56 report / 15:31 board:** main records that max3's moment attempt
  identified an energy/terminal-tail equivalence but obtained no energy bound;
  the original half-moment remains open. Its subsequent assignment is the
  general physical source-interface package. This is board-level comparison,
  not an independent review of that report or interference with its successor.
- **15:32:18.142599:** W12 candidate **952f6762fe407e30** supplies the proposed
  conditional (TIGHT)/profile and individual-wall pole-barrier results
  described in section 3. The whole middle sign remains open. These are new
  author mathematical claims with a concrete consumer, not accepted results,
  and are not backdated into the two-hour grade.

The 15:19 board also records main's complete reading of the earlier 364-line
W11 advisory audit and this audit's launch at 15:18:55. This audit's (G) and
coverage synthesis are later advisory analysis, not newly accepted facts.

## 7. Source and reading ledger

| Source | Actual reading in this task | Evidence role |
| --- | --- | --- |
| Fixed PROBLEM, current GUIDANCE, OPERATOR's current preferences; launch authorization/entry and history entry | Read in the absolute project directory; no goal restatement or change. | Fixed data/geometric scope, history and conduct boundaries. |
| Native fact_get, with **no project argument** | Full statements of f654,20f9,0535,51d,459d,a857; full statements of e4, f783 and later 45afb for comparison. | Authoritative accepted scope. No renewed correctness audit of their proofs. |
| [ROUTES](../../ROUTES.md), 15:19 then 15:31 front matter and W/global comparison entries | Targeted current-state and route reads. | Current portfolio; older dated scheduling paragraphs are history. |
| [Initial checkpoint](../../checkpoints/sff2d-connected_2610211451.md), verdict/frontier, relevant theorem descriptions and sections 5–9; [latest checkpoint](../../checkpoints/sff2d-connected_2610211527.md), verdict/current interface and rolling-progress passages; [15:15:51 control](../../control/BEAT_20261021T1517.md) | Read these portions; did not claim a new full audit of the copied historical route corpus. | Current board and 15:27 checkpoint supersede earlier W10/gate statuses; 15:31 board supplies the later moment diagnostic. |
| [Original S_W task](../../tasks/max_weight_separator_20261021.md) | Exact proposition, deliverable alternatives and scope. | Logical consumer and quantifier. |
| [Current max task](../../tasks/max_signed_fock_profile_20261021.md), GM af8c24b1419e7e23; later GM 952f6762fe407e30 | Read task and complete public plan, then W12 proposed conclusions A–C and scope. | Conditional FP/(TIGHT) specification and author pole barrier; no duplicate Fock derivation or correctness review. |
| GM d622fb3d2db8610e; [prior W11 audit](w11_actual_source_bridge_audit.md) | Candidate statement/source interfaces and all 364 lines of the prior audit. | Reuses the actual-source attachment, polynomial loss, sectorial-domain distinction and ER version distinction. Does not repeat the W11 correctness review or imply acceptance. |
| [W8 report](../../worker_report/max/20261021T131659Z.md), repaired-geometry and remaining-bridge sections; [W10 report](../../worker_report/max/20261021T142131Z.md), SC/transition/remaining-gap sections | Targeted public report sections, plus relevant scope searches in W9/W11 reports. | Same-reference tensor lead and conditional SC consumer. Unverified author mathematics stays labelled. |
| [W10 adoption report](../../worker_report/max2/20261021T150304Z.md) | Statement/scope, source-adoption and verdict/remaining-gap passages. | Confirms signed scope and that fixed-contour incidence uniformity was actually gated; no repeat of the failed A.2 retrieval. |
| [Creeping constants](creeping_constants_normalization_audit.md), lines 1–100; [two-path source audit](two_phase_creeping_source_audit.md), lines 1–105 | Scope, normalization and actual/finite-source distinctions reread. | Prior primary reading reused explicitly; no new claim to have reread the books or Russian proofs in this task. |
| [C093–C095 positive interfaces](c093_c095_positive_interfaces.md), lines 1–90; SURVEY sections 9–12 and relevant historical obstacles | Read mechanism/scope record, not a new whole-corpus reconstruction. | High-confidence original-scope baseline and positive balancing architecture. |
| assessing-genuine-mathematical-progress/SKILL.md | Read and applied the four criteria to the requested window. | Independent advisory classification for main; no route-board or allocation mutation. |

No new primary web search was needed: this task identifies missing mathematical
interfaces from exact accepted statements, the existing actual-source audit
and the current author plan. In particular the remote Appendix A.2 access
search was not repeated. A future primary-source search would have a named
consumer only if it targeted actual normalized (CAP_N), an actual-source
extension beyond the current decay ceiling, or the full weighted error in
(TRANSFER); collecting another formal creeping coefficient would not fill
one of those arrows by itself.
