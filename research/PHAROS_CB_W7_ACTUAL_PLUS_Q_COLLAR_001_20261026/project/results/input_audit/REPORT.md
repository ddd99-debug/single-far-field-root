# W7 bounded input audit

2026-10-26 · sub1 · **Source analysis and advice only; no new theorem or review.**

The sources supply the original safe source prefix, its finite prices, and the
entrance error packet at the same `D_in=D_src(3/5)`, with `B=B_a` fixed. They
do **not** supply a useful-amplitude response estimate for the proposed collar
flow, or its actual stopping endpoint's reentry. This audit establishes no
second half and creates no accepted fact. Its main finding is a precise
division between the fixed-housing estimates that are available and the new
operator estimates the collar author must supply.

The complete W6 proof and its required evidence records were read directly.
W4's complete submitted proof, mathematical statement and accepted statement
scope were read; W5 §7, its rejection, and both required architecture reports
were read. The affected AC6/AFFC and underlying cavity/receiver arguments were
read in the ranges recorded in [READING_LEDGER.md](READING_LEDGER.md).
[READING_LEDGER.json](READING_LEDGER.json) binds each whole local file's bytes
and hash separately from personal reading coverage.

For exact locations below, these abbreviations refer only to W7-local copies:

| Name | Source |
|---|---|
| W6-P | [Frozen complete proof](../../materials/W6_FIXED_81d3c9c3/files/math/frozen/packet001/PROOF.md) |
| W4-P | [Submitted proof, including dependency scope](../../materials/W4_FIXED_3e77d171/project/archives/mathematics_001/submission/SUBMITTED_PROOF.md) |
| W5-P | [Original rejected assembled proof](../../materials/W5_FIXED_b9a22aff/project/archives/mathematics_001/submission/SUBMITTED_PROOF.md) |
| AC6 | [Bound macro source](../../materials/W5_FIXED_b9a22aff/project/materials/W4_FIXED_3e77d17/project/materials/history/HISTORICAL_CORPUS/20e70b323da6fa057ad2c598f9c218ea7d424935318fd8576546b48c7645a18c.md) |
| AFFC | [Bound finite-source construction](../../materials/W5_FIXED_b9a22aff/project/materials/W4_FIXED_3e77d17/project/materials/history/HISTORICAL_CORPUS/564e8b7342aed0d9816ad4a33cc72e218f1a5336e0ecd9ea7997baa16cdc20b4.md) |
| BE009 | [Bound cavity, complement and transmission source](../../materials/W5_FIXED_b9a22aff/project/literature/sources/be009316fe50f7a8.bound.md) |

**Evidence boundary.** W4's [actual return](../../materials/W4_FIXED_3e77d171/project/archives/mathematics_001/review/RAW_TOOL_RETURN.json)
says `accepted=true`, `fact_id=bd62f7fad5a34b2f`. Its historical scope includes
the original family's applicability at the frozen parameters, first half,
path safety/cost and restart at `D_src(3/5)`; it does not recertify all original
source/six-root existence. The accepted file and submitted representations are
not byte-identical: the supplied [readback](../../materials/W4_FIXED_3e77d171/project/archives/mathematics_001/accepted/FACT_READBACK.json)
reports agreement after line-end normalization.

W5's [actual return](../../materials/W5_FIXED_b9a22aff/project/archives/mathematics_001/review/RAW_TOOL_RETURN.json)
is `accepted=false`, `verdict=wrong`. The defect is the appeal to the task for
the logarithmic comparison in appended W3 §9, W5-P line 4266. The review's
favorable discussion of other parts grants no partial accepted fact. W6-P
Part IV, lines 1008–1058, supplies a self-contained replacement with constants
`15/32` and `196/79`; this repairs the new lemma, not the historical W5 packet.
W6's [public report](../../materials/W6_FIXED_81d3c9c3/files/review/frozen/review001/REPORT.md)
and [JSON](../../materials/W6_FIXED_81d3c9c3/files/review/frozen/review001/PUBLIC_REVIEW.json)
say `correct` only for R1–R4 and supporting deductions within the declared
inherited interfaces. Its [native status](../../materials/W6_FIXED_81d3c9c3/files/review/NATIVE_REGISTRATION_STATUS.json)
remains `BLOCKED_INHERITED_NOT_RETRIED`; native accepted is false, fact ID null.

**Available estimates and their usable range.**

| Input and exact proof location | What is available | Boundary on transfer to the collar |
|---|---|---|
| W6-P Part II §4, (4.1)–(4.3), lines 283–328; original selectors AC6 §8, (8.2), (8.5), lines 983–1107; applicability W4-P §1 and lines 488–552 | `R(t)=S[(1-t)l-bw]+epsilon_t-H_out`, `sup ||epsilon_t||_Y <= alpha S`, `alpha=min(eta/16,1/32)`, `(eta-alpha)/4 <= b <= (eta+alpha)/4`, `||H_out||_Y/S <= b^2/15 <= eta^2/192`, `e_in >=203S/1920`. At `E1`, `R(E1)=epsilon_1-Q`, `||epsilon_1||_Y<=S/32`. | Original source interval only. No derivative of `epsilon_t` is supplied. If the old `eta S/6 <= ||R(E1)|| <= eta S/3` is used, rederive it from this packet rather than citing W5's label. |
| W4-P §§4–5, lines 288–434; AFFC §§6–8, lines 763–1197 | Original family: gap `>255delta/256`, channels `>=c_geo h/k`, reach `>=c_geo h^2/k`, complete topology and physical q charts. Forward price `C_src,m=Pi_m[J_L F_10(h)+C_rad,m,k h^(2-2m) B_beta,1]`, with complement/root/map/inverse factors. | Pays the rebased source prefix, at most `(2/5)C_src,m`. It is a certificate for this family, not an unrestricted ambient safety ball or a moved-housing field estimate. |
| AC6 §5, (5.2)–(5.10), lines 671–789; §7.2 lines 935–954; W4-P H2 | Full fixed-load outer shape response, physical normal and area transport, `Q_lambda=integral_0^lambda V_u du`, original `a||f||_C0<delta/256`. | These outer constants precede the microscopic design. They are not bounds for the perforated inner body's inverse or conormal. The old outer path is a comparison family; current physical B stays fixed. |
| AFFC §6, (6.2)–(6.7), lines 805–902; W6-P Part II §5.2, (5.3)–(5.7), lines 370–439 | Complete linked system `U=w_phys alpha+v_phys`, `Z=Re Z-ik F_h^*F_h`, `b_h=4pi F_h(-d)`. On the old box `Ghat>=g_K I/2`, hence normalized inverse norm `<=2/(k g_K)`. Complete C0 error includes background and the actual third coefficient. | The box varies strengths and symmetric targets with fixed housing/routes/endpoints. It has no housing-coordinate interval. Its C0 anchored error is at most `2E_plus(h)`; differentiating that error or transferring its Gram reserve to the collar is unjustified. |
| W6-P Part II §§5.3–5.4, (5.9)–(5.14), lines 448–535 | Actual physical-area aperture measures and an equivalent full weak-operator secant, with all loads, roots, complement and transverse residual retained. | Fixed housing gives a common Poisson kernel in the aperture formula. Moving housing requires rebuilding its representation or using a complete fixed-space pullback; the identities alone supply no favorable signed estimate. |
| W6-P Part III §§3–6, lines 660–969 | Incoming-DtN passive identity at the original housing; nonzero-trace lift, nested-collar regularity, curvature cancellation and auxiliary finite-error formulas. | The new `t_rad` need not cover frozen delta and is not a collar-flow radius. Parallel-wall normal identity (14) is not the general nonconstant-graph identity. No new endpoint incoming56 price follows. Equation (10) is the **unnormalized integral** `integral r/J dS=-1`, not a normalized area average or pointwise sign. |

The source-prefix map remains
`Theta_t=Phi_src(t) Phi_src(3/5)^(-1)`. Its Eulerian velocity is unchanged by
rebasing. On the collar leg the map relative to `D_in` is `Xi_lambda Theta_1`,
and physical area factors compose as `(J_Xi composed Theta_1) J_Theta`.
Scalar normal conversion uses `|D Phi^(-T)nu|`; area additionally uses
`det D Phi`. W4-P §5, lines 390–432 supplies the exact distinction and the
finite flow/inverse recursions. Old executed debits remain in the ledger.

**Actual support geometry.** AC6 lines 31–43 fixes the torus core circle and
minor radius `8/k`; lines 623–626 gives `delta<1/(2k)`. The collar support
has toroidal distance from the core circle
`8/k+r > 8/k-3delta/2 >29/(4k)`. The original outer graph has
`r=a f(y)>-delta/256`, so this support misses current B's boundary. Points
starting on `r=-delta` move by at most `a||f||<delta/256`, inside the specified
`delta/8` plateau. This checks the exposed housing wall. Mouth rims and
terminal channel portions are transported by the full flow; their motion
must not be replaced by a housing-only graph. If a proof needs every rounded
lip on the plateau too, it must additionally compare its actual rounding
offset with the plateau margin.

The cavity and moments are specified in AFFC lines 92–151 and BE009 lines
66–76, 398–407, 490–503, 509–512 and (5.1). Their reference support is
`K0=B_(z1/k)(x0)`, where `x0=(32/k)e1` lies on the core circle and
`pi<z1<3pi/2<5`. Thus K0 and its boundary lie strictly below this collar;
BE009 explicitly gives more than `2/k` clearance to the housing. The physical
moment densities are `sigma_j=(phi_j/J_u) composed T_u^(-1)`, supported in
`T_u(K0)`, not automatically K0. The same source makes `T_u` identity near
x0 and `||D T_u-I||<1/2` on its permitted small control range. These recorded
bounds give `|T_u x-x0|<3z1/(2k)<9pi/(4k)<29/(4k)` on K0. Therefore the
physical moment region, including the deformed cavity surface, also misses
the collar within the inherited root-map range. This is a source-level
geometric inference for the author to include, not a newly verified fact.

There is a narrower unresolved support issue: BE009 describes `chi_rad` only
as a cutoff near the cavity and says `T_u` is identity near tubes, junctions,
housing and polar charts. It does not give an outer radius for the **entire
ambient six-control cutoff support**. Being zero in some neighborhood of the
housing does not quantify a separation of `delta/2`. Consequently the audited
texts certify the moment/cavity region as above but do not, by themselves,
certify disjointness of every control-extension support from the full collar
band. Do not infer that the two ambient maps commute. Bind that cutoff if
disjointness is consumed; otherwise retain the general pushforward velocity.

**What the response author can use next.** W5-P §7, lines 536–637, is an
unaccepted blueprint for this exact flow. Its complete response and secant
formulas (7.5)–(7.8) identify the quantities to estimate, without proving their
needed sizes. Fixed moments can justify cancellation of the lift-derivative
terms in `Z'_ij=B'_lambda(w_i,w_j)` only where the full moment complement
remains invertible and the differentiable orthogonal lifts exist. Support
separation alone does not pay that inverse.

The useful finite-difference organization retains
`Delta gamma=Zhat_lambda^(-1)[Delta bhat-Delta Zhat gamma_0]` and
`Delta U=Delta v_phys+Delta Hhat gamma_0+Hhat_lambda Delta gamma`, with the
actual third component. Pair this complete change with the outer one before
taking norms. W7's comparison is `F_lambda=Obs(U_Blambda-U_Elambda)`:
`F_a-F_0=C_corr(a)-Q` and `F_a=R_phys(a)`. For intermediate lambda,
`R_phys(lambda)=F_lambda-Q_tail(lambda)`; small `F_lambda` does not authorize
stopping. The sufficient target `||F_a-F_0||_Y<=S/48` combines with the
reviewed entrance packet to give `5S/96<e_in/2` with margin at least `S/1280`.
It is a target, not an estimate already present in W5/W6.

The [normalized-transfer advice](../../materials/W5_FIXED_b9a22aff/project/results/main/NORMALIZED_TRANSFER_METHOD_REPORT.md)
correctly points to a potentially useful mechanism in BE009 §§6–7 (directly
read here): a common exponential weight, full coupled receiver, transverse
corrector and Wronskian retain relative transmission; full entrance/exit
cells retain reflected modes and physical-area masses. Its limitations are
specific. Receiver coercivity (6.2) is stated for homogeneous solutions;
parameter differences create forcing. The cell identification uses compactness
and uniqueness, not a quantitative moving-mouth modulus. The control Cauchy
bound (7.4) gives a normalized charge of order `h^(-2)|Delta u|`, which still
needs the actual same-root increment. These mechanisms were proved on the
old finite geometry and do not supply a collar estimate at frozen h.

If compensation is used, the same branch and allowed range must be justified
over the required amplitude. The six controls already implement all six real
symmetric entries; they are not spare response controls. For
`Psi_lambda=Xi_lambda composed Y_lambda`, charge and integrate the complete
velocity `W_mac+(Xi_lambda)_*v_Y`, including changes of loading, Gram, lifts
and background. The collar-only debit `lambda||W_mac||_Cm` is then incomplete.

The [W5 consumer](../../materials/W5_FIXED_b9a22aff/project/results/max2/CONSUMER_INTERFACE.md)
provides an unaccepted blueprint for sign-independent optical completion and
one finite positive inner step. Its actual q annuli, separate incoming56,
strong Y2 numerator, physical density/reciprocal and finite realization must
be rebuilt at the true stop. W4's restart at `D_src(3/5)` cannot supply those
numbers there. Old-q preservation along the entire collar is needed only if
an along-path lemma consumes it; W5 (7.10) is one sufficient test, not a
universal necessary condition. After a genuine endpoint half-threshold and
path continuity are proved, the first half-level of the complete source-plus-
collar path gives positive residual `e_in/2>=203S/3840`; this conditional
stopping device does not itself provide reentry.

The three highest-value unresolved questions for the author are:

1. Can the actual **paired, fully loaded** change be bounded by `S/48` on the
   needed interval, or can a sharper direct actual-residual comparison reach
   `e_in/2`? Which correlated background/load/Gram/lift terms provide the gain?
   A sufficient derivative tolerance is `v0/(48b)`, not an unnecessarily
   imposed `O(S)` derivative error.
2. What complete complement, moment and normalized radiation bounds hold on
   this **same frozen collar path** up to the useful amplitude? If a specific
   detuning term warrants compensation, what same-branch range and total
   price cover it, including the actual radial-cutoff support and all linked
   load changes? Local smoothness and the old strength box alone do not answer
   this question.
3. Which next consumer will be used at the **first actual half-level**, and
   which of its q, incoming56, density, strong-observation, optical and finite
   realization requirements are proved there? Specify which conditions are
   consumed along the path and which are reconstructed only at that endpoint.

No mathematical computation, new actors, fact submission, independent review,
truth-store mutation, historical source edit or outward publication occurred.
All historical files were read through this W7 project's supplied copies.
