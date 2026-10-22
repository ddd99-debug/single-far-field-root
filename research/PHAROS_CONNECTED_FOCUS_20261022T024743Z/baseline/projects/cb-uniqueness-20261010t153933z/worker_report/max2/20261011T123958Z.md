# max2 controlled round15 — natural report

Project cb-uniqueness-20261010t153933z; stage20261011T061631Z.
Report timestamp2026-10-11T12:39:58UTC. The current assignment has been
handled at its stated intermediate-result scope. General N/X/CB/SC and
the full canonical signed-column bound remain OPEN.

## 1. One whole queued theorem accepted

The complete frozen X12 Goursat v2 was accepted on this round's sole
native fact_submit as **acf7acdfa8c9fb8b**. Its predecessors are exactly
9186596065d1c965 and c3b12ad171482057.

It establishes all five original assertions: full variable-coefficient
PDE synthesis with an analytic strip loss; both complete bounded wall
maps and their exact formal/analytic kernel; the all-kernel reachable
bandwidth and improved reconstruction bound; quantitative arc and
positive-measure lifting; and the full-circle/measure-zero convergence
dichotomy. This is a conditional lifting theorem. It does not establish
analytic convergence of a normalized canonical seed, a general smooth-X
relation, or a fixed-source physical uniqueness theorem.

The round12 author correction M=j to M=2j in the last level-set argument
is preserved. The statement and all mathematical scope remained frozen.
The exact payload SHA256 is
869bff7d83ed827be2e3cfc07bc08e3d5547e0f92cc6cb3303a862cb2d93510d.

The call was made ONLY after reading the main-created
control/X15_VERIFIER_TURN_RELEASED.json. It explicitly names the same
stage, max2 round15, release from max12, terminal prior accepted response,
and no previous call in flight. There were zero speculative/early calls.
The marker was copied into the round15 results.

Native receipt: accepted=true, fact_id=acf7acdfa8c9fb8b.
Verifier run20261011T122254Z_d45dab5227c1;
session01a12aea-86cc-7753-8ab1-635916703b5b.
The complete terminal verdict is correct, critical_errors=[] and gaps=[],
with empty repair hints. No repair, service error or write_error occurred.
Native fact_get(with_proof=true) and the graph file were read back and
saved. Statement and proof equal the frozen payload after precisely TWO
final LF bytes are removed from each by storage; all mathematical bytes
and predecessors match.

The complete119153-byte actual verifier log is retained and byte-compared
with its original. SHA256:
c2f69a042f879c15c8683a744a01f945e4f537980cc1954796d71d906d3f409f.
The exact statement and proof occur in that log. Full receipt, native
readback, graph copy, verification.json and ACCEPTANCE_BINDING.json are
under stages/20261011T061631Z/results/max2/round15/.
Automatic verification memory: ac3e68ab53bdb062.

The sole submission turn was explicitly RELEASED to MAIN via
a649f470e5c7ef9b. No call is in flight; no second call is authorized or
attempted. This round's new mathematics was NOT added to that submission.

## 2. New signed-operator mechanism, still UNVERIFIED

Complete derivation:
stages/20261011T061631Z/results/max2/round15/SIGNED_CONJUGACY_WORKING.md.
Its finite-row portions continue the unchanged whole rounds13--14
algebra; none of those findings is promoted to a fact by author checking.

The starting calculation groups the two raw residual blocks before
norms, with the entire older pair(R,C), and keeps Eraw=(I-Q)Ered together
with the forcing covariance. No later amplitude is replaced by a
homogeneous solution.

A separate-variable analytic coordinate change
Phi_±(z)=z±i a1 z^4 straightens the EXISTING first wall exactly. The
complete second wall is its inverse composition with the original
a2t4+epsilon cos(r theta)t5 wall; the PDE coefficient is transformed
exactly as well. Both pure outputs obey explicit binomial coordinate
formulas and fixed-radius bounds. The inverse coefficient is
(p/d)binom(d+j-1,j)(∓i a1)^j for d=p+3j. These bounds are independent
of cutoff and of the canonical origin. They preserve every kernel
coordinate of both signs and do not replace the model by a1=0 or g=0.

On the complete resonant state, tilde A=M A with
M_(p+3,p)=0 and M_(p+6,p)=a1²p(p+7)/2. Transforming the ENTIRE residual
as tilde E=M Ered yields the all-order identity

    Bstar=([diag(T),M]+M Bred)M^-1,
    Eraw=(I-Q)M^-1 tilde E.

In particular the gap-six row gains
3a1²kappa²b p(p+7)(2p+9). Its leading +6a1²kappa²b p³ cancels the
complete -6a1²kappa²b p³ scalar responsible for the old unsigned
factorial path. The full four nonzero cosine shifts remain. This
explains an actual signed cancellation mechanism; it is not a lower
bound for fields or a proof that all later coefficients are bounded.
The first two transformed strips now admit an exponential-in-origin
majorant for general a1. Higher gaps remain uncontrolled.

The scalar a1² coefficient was checked independently by handwritten
rational algebra in AUTHOR_AUDIT.md. Its old cubic and quadratic
coefficients are -6 and -358 times kappa²b; the coordinate correction
leaves quadratic -289. No mathematical computation was used.

## 3. All-order first-wall estimate and exact remaining kernel

The same coordinate makes a complete first-wall/PDE estimate possible.
For a theta frequency ell and exact transformed potential c_ell,

    S_ell h=sum_j(-R c_ell)^j[h(xi)-h(upsilon)],
    R F=(1/4)int_upsilon^xi ds int_0^upsilon dt F(s,t).

This comes from combining the two original square integrals BEFORE
absolute values. In x=xi-upsilon,y=upsilon, the matrix of R on monomials
has explicit nonnegative beta-integral coefficients. A uniform bound on
the potential at every point of the nested integration triangle then
reduces the majorant to the constant-potential antisymmetric input.
The square integral vanishes on that input at every iterate, preserving
both denominator factors j! and(p+1)_j. Thus

    ||S_ell h||_rho <= sum_p |h_p|(3rho)^p
                sum_j(3 M_ell rho²/4)^j/[j!(p+1)_j].

The manuscript gives explicit M_ell, angular loss Sigma_rho and constants.
This is a cutoff-independent analytic estimate from ONE pure axis to
the full first-wall/PDE solution, including the other pure axis. The
reachable bandwidth also gives an exponential-in-p radius estimate.

The SECOND wall is retained exactly as Bwall h=(S h)(xi2,upsilon2)=0.
This scalar equation is equivalent to the entire original formal
two-wall/PDE problem. Its bounded forward trace map does not bound the
canonical parametrization of its kernel.

The precise remaining signed family is equation(31): for every EXISTING
admissible q and both signs sigma, the pure plus axis h^(q,sigma) of
the transformed canonical column must satisfy, uniformly in N,

    sum_(d=q)^N s0^d ||h_(d;q,sigma)||_(tau')
                      <= C R^q exp(tau mu(q)).

The new one-axis estimate and the bounded inverse coordinate change
would turn this into the requested bound for BOTH original pure outputs,
then the complete PDE/chart reconstruction. Conversely a two-pure
canonical estimate implies this one after fixed radius loss. No
analytic convergence or divergence of these columns has been established.

The equivalent unaveraged scalar equation is
(I-Cwall)h=Jwall h. Multiplication by I+Cwall+Cwall² gives a necessary
threefold return equation, with exact return

    beta_wall³(z)=z-6i eta D z^4+O(z^7), D<0.

All theta derivatives and cosine composition stay in their stated order.
The threefold equation is NOT substituted for the full scalar equation,
since that would risk losing character conditions. The nonidentity return
rules out simultaneous CONFORMAL straightening of both existing walls;
it does not rule out a general real analytic map or analytic fields.
Its first nonzero equation recovers the accepted leading resonance.

## 4. Published evidence, source and audit status

Global memory:

- 5ed541074fa5fa8c: signed-column plan.
- 74657e2761e4e185: exact coordinate/residual conjugacy and cubic cancellation.
- a13d1c43a59c3b71: full single-axis first-wall estimate and exact remaining kernel.
- e89739d5c3d56915: precise open columns and simultaneous-conformal obstruction.
- ac3e68ab53bdb062: automatic accepted verification.
- a649f470e5c7ef9b: complete acceptance binding and slot release.

READING_AND_SCOPE.md records the actual file/fact reads and exposed advice.
MAIN19 was read in full. Its analytic own-wall theorem concerns already
existing actual fields and supplies necessary input bounds only in the
exact analytic model. It was not used to assume canonical inverse
boundedness or analytic walls in general CB.

Targeted Matlas searches were weak, not outages. For geometry context
only, the author's January2006 Rousseau PDF was read through the web on
printedpp19--21, including Definitions5.1--5.2 and Lemma5.3/proof.
No theorem from that paper is imported. Local download attempts failed
TLS and thenHTTP502, so no local PDF or completed extraction is claimed.
The new internal proofs and accepted Goursat payload have no external
theorem dependency.

The complete new mathematical manuscript and audit were fully read back.
Prior round14's10 manifest entries pass unchanged. Round13 math hashes
and round12 frozen hashes match. The first manifest check used the wrong
working directory, returned missing relative files, and was corrected;
there was no hash mismatch. Historical computation mistakes and raw
outputs were preserved unchanged. There were ZERO mathematical compute
calls this round, ZERO helpers, no Git/outward messages, new physical
seeds, arithmetic instances, root/mode/donor search, or counterpairs.

## 5. Route decision and next step

Route worth continuing: **yes**.

Reason: the exact previously isolated cubic term has a controlled
coordinate cancellation, and the full first-wall reconstruction is now
handled in a signed all-order representation. The remaining problem is
sharper and concerns the actual complete coupled operator.

Recommended next mathematical step: obtain a uniform bound for the
canonical kernel functions of(26)/(33), retaining the full integral
source, all characters, every higher inherited row and both kernel signs.
Alternatively establish the corresponding all-gap bound for Bstar and
the complete pure reconstruction. The first two strips alone are
insufficient. Do not revive the disproved arbitrary-input complement
inverse or take absolute values before the required signed sums.

The new operator argument is UNVERIFIED and requires an expressly
allocated later native verification before it can be used as a fact.
The sole round15 call was the whole queued Goursat v2. No extra call or
automatic next round/stage is launched. Original reserve14:18:05.888300UTC
and hard stop14:21:05.888300UTC remain unchanged.

General N/X/CB/SC: OPEN. No general uniqueness, expert-final, independent
review or formalized claim is made.
