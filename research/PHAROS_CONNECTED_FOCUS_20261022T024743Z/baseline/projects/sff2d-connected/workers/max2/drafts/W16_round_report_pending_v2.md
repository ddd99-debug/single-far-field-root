# max2 continuation round — SAME459d compact-weight theorem, v2 repair

First submission: 2026-10-21 17:49:40 UTC.
Repair submission: 2026-10-21 18:13:40 UTC.
Status at preparation: second native verdict pending. This staging
document is not a claim of acceptance. The final timestamped report
will include the full second verdict and native text/metadata readback.

## Work completed and exact scope

Independently read and adopted all 718 lines of the frozen manuscript
from GM aeb2011742690b84 and its complete original exact certificate.
Read both direct native predecessors with full proofs. Published the
initial full adoption as GM 7b162d272d9b388a and submitted one coherent
theorem, containing all three conclusions and both sign clauses.

The first verifier rejected it with zero critical errors and one gap:
the final Taylor-sum enclosure was not derived in sufficient written
detail. It did not find an error in the compact C1 transfer, exact
zero-row quotient or fixed-small-delta positivity, but no fragment
was accepted as a fact and none was submitted separately.

The repair was developed within the same theorem. A full rational
endpoint-residual certificate now supplies exact polynomial coefficients,
every residual coefficient, intermediate block sums, rational exponential
bounds and explicit positive endpoint margins. It proves (D) directly and
also derives the original short Taylor enclosure (20) by retaining the
sharper already proved analytic-tail constant. The old terminal output
is retained as provenance, not an assumed calculation. The entire
statement (A)--(E), supports, delta values, actual currents and sequence
quantifiers are unchanged. The repaired full adoption is GM
9193eb30742dbc76 and is the source_id of the second submission.

For epsilon=1/1000 and each fixed 0<delta<=epsilon/40000, every fixed
finite S>0 has an eventual complete actual pressure margin
DeltaP>=c_S k^2 L sigma I_2, c_S=21pi epsilon exp(-4S)/25600,
for all 0<sigma<=S and all unit directions on the SAME once-selected
459d sequence. The quotient convergence includes sigma=0.
At fixed permitted delta=9/100000, the fixed witness sigma=sqrt(226),
a=(15d-e)/sqrt(226) has the stated negative signed integral and eventual
negative-definite actual pressure DeltaP<=-k^2 L I_2/20000000.

These are auxiliary pressure conclusions, with exact four zero rows.
They do not assert equal full far fields and do not refute or establish
the original uniqueness theorem. No sign classification of intermediate
delta values or all-weight result is obtained.

## Evidence, provenance and computation

Original candidate: GM aeb2011742690b84.
Initial adoption: GM 7b162d272d9b388a.
Initial native rejection: GM 2fbfa66e0948c8be.
Published obstruction: GM e724758736ae9071.
Repair plan: GM 6049ab94d407e466.
Complete repaired adoption and current source_id: GM 9193eb30742dbc76.
Direct predecessors: 459d8bd60c5aab79, 0535d8ff0f63926f.
No predecessor or new external reference was added in the repair.

Four bounded DEFAULT computations, all via pharos compute, generated
the new certificate and its written arithmetic. The first was only a
floating degree diagnostic; all proof inequalities are written rational
identities and bounds. The old 256-cell certificate was not replayed.
The specific justification was the native text-only certificate gap.
No heavy run, sub-agent, external publication or change of Goal/model/
account occurred.

Frozen manuscript SHA256:
9d9ba38077fede500729a4cc97eaf9b593dbe1ec1925159a6d2fe0b0c8e6695d.
Original certificate SHA256:
58c24b95415d8847914d05b994c2f578e53192997e8e65ff800906a5a277594e.
Full submitted v2 payload SHA256:
21813edf30842c22efc7f8e22201d1f976b47010672f4fd941a311bc781eae2b.
V2 adoption document SHA256:
b57f906cee6586df92093a3fb10d0236f759175ded75af95c4746dc5a6affd81.
Degree160 rational data SHA256:
2687f28c46a333a25d37f303aa1d1180de9b57ab2489af65c2dc11178aeb4a06.

## Route judgment and next step

Route worth continuing: yes.
This is genuine compact-regime auxiliary progress and a precise
correction to the permitted-delta scope if the whole theorem is accepted.
The subsequent mathematical bridge is comparison on weight ranges
growing with K and the needed all-direction source estimates; the
quantifier forall S exists K_S cannot be exchanged for one actual
member satisfying all weights. The intermediate delta range remains
open. Preserve sharp-action fact 16c7be934476f547 without resubmission.

Finish native readback and the complete structured report, publish the
final timestamped round report, explicitly RELEASE the sole turn, and
end naturally. No autonomous successor and no positive-only split.

## Full first structured verdict

```json
{
  "accepted": false,
  "verdict": "wrong",
  "repair_hints": "Supply a complete written rational-inequality certificate deriving (20) from the stated recurrences, with intermediate bounds sufficient to check the aggregate enclosure and rounding errors without executing code, or cite a specific accepted fact_id establishing the required enclosure for these exact parameters. An analytic enclosure proving (D) would also repair the gap. Alternatively, submit conclusions 1 and 2 separately and omit conclusion 3 until its quantitative integral enclosure has been established.",
  "verification_report": {
    "summary": "The proof was checked sequentially, and both cited facts were read. No self-containment defect or inherited unproven conditional premise was found. The current normalization and expansion are consistent with [Ecevit-Reitich, Theorem 2.1](https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf) and [Dominguez-Graham-Smyshlyaev, Corollary 5.3](https://api.newton.ac.uk/website/v0/events/preprints/NI07004). No error was found in the uniform C1 transfer, the exact-zero-row argument proving conclusion 1, or the tensor identities and quantitative bounds proving conclusion 2. Section 3 correctly bounds the analytic Taylor truncation error, but its evaluated Taylor-sum enclosure (20) remains an unsupported computational assertion under the required text-only verification standard. Consequently conclusion 3 is not established, and the full proof must be rejected. This does not establish that its claimed numerical enclosure is false.",
    "critical_errors": [],
    "gaps": [
      {
        "location": "Section 3, 'The finite Taylor calculation', the asserted integer endpoints and equation (20); Appendix; downstream conclusion 3",
        "issue": "The passage from the recurrences and formula (19) to the displayed integer endpoints over 2^256 is not reconstructed as a complete written calculation. The interval operations and exponential remainder describe a valid enclosure procedure, but the proof does not derive bounds showing that the sum of its 512 local contributions lies in [-573007/10^12, -573005/10^12]. The appendix's final assertions test this claim; their presence does not prove that the computed values satisfy it. Reported prior execution and the two terminal integers do not discharge this missing verification, and no signed fact is cited for the enclosure. AGENTS.md prohibits executing the calculation to fill this gap. Bound (18) controls the difference between the integral and the Taylor sum, but does not establish the value or sign of that sum. Thus (D), and consequently (E) and the claimed failure at S=16, remain conditional on the unverified finite calculation. The inference from (D) to (E) is otherwise valid."
      }
    ]
  },
  "verify_log": "/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T174945Z_e437cb2edcf2/log.md"
}
```

## Complete initial adoption audit (historical, before repair computations)

# W16 complete independent adoption audit

UTC: 2026-10-21. Worker: max2. Branch: SAME459d compact weights.
Status before native submission: complete author-level adoption, unverified.

## Exact object and reading

The source is GM aeb2011742690b84, fetched in full through gm_get.
Its evidence.proof is the entire 718-line frozen manuscript. I read all
of it in consecutive displayed segments, including every statement,
proof section, scope clause, recurrence, endpoint integer, and all 154
lines of the certificate. The exact source is preserved locally as
drafts/W16_compact_frozen_source.md, SHA256
9d9ba38077fede500729a4cc97eaf9b593dbe1ec1925159a6d2fe0b0c8e6695d.
No other worker's private files or local memory were read.

I fetched native 459d8bd60c5aab79 and 0535d8ff0f63926f through fact_get
with proofs and read their complete statements and complete proofs.
Their only direct ancestor is f6548348a72fbee7; I fetched its proof and
read its full statement, especially the exact four real zero-row
equivalence and the signed complete-source pressure identity. I do
not claim to have reread that ancestor's complete proof this round.
The new theorem's direct predecessors remain exactly 459d and 0535.

The independent static audit literature/notes/compact_same_sequence_full_audit.md
was read completely. It is advisory, not native acceptance, and its
reported API access limitations are not inherited by this round:
the gm_get and fact_get calls here succeeded. The negative finding
cc7e6bda206e4a80 and dead-end 0b9aa849c2c66ed4 were fetched completely.
Prior own notes/events and targeted global searches were read. A fresh
fact_search before adoption found no accepted duplicate of this whole
compact theorem.

The shared certificate computation/max3_compact_rational_certificate.py
was read completely. Its SHA256 is
58c24b95415d8847914d05b994c2f578e53192997e8e65ff800906a5a277594e.
Its bytes are exactly the manuscript's Python appendix. Its original
DEFAULT execution is reported in the source and bound in the advisory
audit. I did not replay it, inspect another worker's private execution
log, or claim fresh independent generation of its endpoint integers.
The written arithmetic procedure and analytic remainder are fully
included in the adoption and native submission.

## Quantifiers and source dependency

Fix k,d,epsilon=1/1000 and delta in (0,min(1/192,3epsilon/32)).
Choose one entire 459d sequence first, then quantify over each finite S.
Each eventual threshold may depend on the fixed delta, sequence and S;
there is no uniformity as delta decreases to zero and no K threshold
covering all S. The four exact real zero rows are retained. They do not
assert equality of the complete far fields.

459d Sections B--C establish the full-boundary, incidence-uniform
demodulated estimate on each of the two fixed smooth positive-curvature
bodies. Section E gives exact scale/rotation covariance. Consequently
q(LsRx)/k=exp(isK(R^-1 d).x)V_B(sK,R^-1 d,x), with no extra amplitude
factor and no independent rephasing. The relevant frequencies are K and
s_K K, and the rotations change only the reference incidence direction.
Only these exact similarities of the two fixed bodies are involved.

0535 is retained only for its fixed-body compact C1 transfer mechanism,
not its final S-dependent family, different inner deformation, or
translation used for phase balancing. The entire transfer is rewritten
for 459d's fixed once-selected sequence. No new external theorem is
imported; external_refs is empty because the source estimates are used
through the declared native predecessors, with their accepted provenance.

## Independent mathematical checks

1. Full current and anisotropy:
V=V_0+O(K^-1/3) uniformly on the entire wall, V_0=-2i C 1_I.
Both trace=|w|^2 and chi=w^2 are retained. The absolute replacement error
is O_S(K^-1/3) before and after one sigma derivative, since that derivative
inserts 2a.Y with uniform theta bounds. It covers shadow and both
glancing regions. The remaining chi phase derivative is 2K rho sin(theta).
Removing width eta around theta=0 costs O_S(eta); integration by parts
off it costs C_(eta,S)/K. C^2 kills endpoint terms. The argument is uniform
in a and sigma and includes the sigma derivative. Thus both matrix entries,
not merely trace, converge to 2J_j I_2 in C1.

2. Division at zero:
The displayed odd/even integral identities give the exact model
DeltaJ(0,a)=0. Actual D_K(0,a)=0 is the accepted four-row balance, not a
model approximation. Applying the fundamental theorem to their difference
gives formula (5), uniformly through sigma=0. This proves the exact
positive-minimum criterion. Its converse passes a fixed actual c_S to
the limit, then to sigma=0 by continuity.

3. Complete geometry variation:
For f_v=v+v'', A_v'=C^2 n f_v and A_v vanishes at both ends when its
force variation is zero. Differentiating J_r with H_r=H_-+rv and
integrating the radius contribution by parts gives
DeltaJ/sigma=2 integral_0^1 integral_I exp(2sigma a.X_r)rho_r a^T T_v a.
The minus sign in -sym(A_v t^T) comes from the weight derivative along
theta. Every signed term is retained.

4. Endpoint-normalized positive tensor:
D=diag(C,C^2) removes the precise endpoint degeneracy. The determinant
certificate is
14400 det B_h=(120+445u^2-243u^3)(10+183u-135u^2)
 -(1-u)(189u^2-341u+20)^2=Q(u).
Its Bernstein coefficients are exactly the six displayed rationals;
their minimum is 2769/10. Together with h>=1 and trace<7 this gives
lambda_min(B_h)>=2769/1008000>1/400.

For the p primitive, direct differentiation gives
(A_p)_x'=32Y C^4(8-56u+63u^2) and
(A_p)_y'=-32Y^2 C^3(8-56u+63u^2), exactly C^2 n f_p.
Its projections are
A_p.n=(32/5)C^4(10-47u+40u^2),
A_p.t=-(32/5)Y C^5(5u-2).
Using p'=(32/15)u(162u^2-215u+60) gives every entry in (9), including
the cross entry (32/15)C(21u^2-37u+15).
The quadratic has minimum -109/84 and maximum 15; the two absolute row
sums are <=112/3 and <=208/5, so norm<=42.
For delta<=epsilon/40000 the relative matrix margin is at least
(1/400-42/40000)epsilon=29epsilon/20000>=epsilon/800.

The interpolation has rho>=3/4 and |X|<2. Expanding in the d,e basis
gives integral_I[C^2(a.n)^2+C^4(a.t)^2]=7pi|a|^2/16, using the three
even integrals pi/2,3pi/8,5pi/16. Therefore DeltaJ/sigma>=c_S with
c_S=21pi epsilon exp(-4S)/25600. The model matrix coefficient is twice
that, so convergence with error below c_S leaves precisely c_S in the
actual inequality. This delta is fixed before S.

5. Exact negative certificate:
delta=9/100000 lies below 3/32000=3epsilon/32. The witness has
b=15d-e=sigma_0 a_0, sigma_0^2=226 and sigma_0<16.
The certified scalar is sigma_0 DeltaJ, not DeltaJ/sigma_0.
The complete signed factor b.n=-15C-Y changes sign and is never replaced
by its absolute value or truncated. The rational half-angle change covers
all of I, including both endpoints, and retains its Jacobian.

For |z-m|<=1/32, the denominator is bounded below by
(991/1024)(1+m^2), and both rational-coordinate derivatives have modulus
less than 5. This gives |C|,|Y|<6/5. Termwise bounds reproduce the six
strict polynomial bounds in (16). The real-center base exponent is at
most 2, its disk increment at most 5, and the inner support correction
is less than 9, so Re calQ<16. Radii are <2 and |calA|<128.
Consequently |calF|<2^34 on each complex disk.

256 cells of half-width 1/256 cover [-1,1]. Degree 24 with radius 1/32
gives the omitted coefficient ratio 1/8 and total two-function integrated
tail at most (32/7)2^-41<2^-38<10^-11. The recurrence for the inverse
denominator is the exact coefficient identity, the exponential recurrence
comes from e'=q'e, and even Taylor coefficients integrate with exactly
2/[(n+1)256^(n+1)].

All interval operations round outwards; negative numerators are covered
by floor/ceil and all denominators have positive lower endpoints.
Repeated variables can widen the enclosure but cannot invalidate it.
The scalar exponential is enclosed using degree 32 at q_0/128, the
2^-150 analytic error, and seven squarings. On the real centers
|q_0|<32+9<64, and the interval check in the code also enforces this.
No floating values, sampled sign inference, or numerical derivative enters.

The reported endpoint integers, the full recurrence, and the analytic
tail enclose the integral in (-574/10^9,-572/10^9).
The complete matrix limit gives
2DeltaJ<-2(572/10^9)/16<-1/20000000, leaving strict room for the
eventual actual negative-definite bound. This controls both real phases.

## Changes from the frozen author manuscript

No support function, allowed delta range, positive sufficient range,
witness, matrix bound, tensor formula, certificate integer, or executable
certificate line was changed. The complete three-part theorem is retained.

The standalone statement now spells out K_m's index/root bound and
C_*>0, the exterior PDE and radiation condition, the continuous quotient
at sigma=0, the supremum including zero, and the exact quantified estimate
in the equivalence (B). These are explicit versions of the original
statement/proof, not stronger mathematical claims. The undefined informal
label S_W is replaced by the precise all-positive-weights scope.

The proof preface lists the two direct native predecessors and used
scopes. It replaces the author's unverified-status/history paragraphs;
I do not falsely claim that I read the separate GM59aca lead in full.
The stale sharp-action candidate status and task-specific unpaid-gate
language are removed. B_p and J_r are now defined explicitly. The
force-zero condition is written as its vector integral. The elementary
real-center bound |q_0|<41<64 is spelled out. The appendix introduction
distinguishes its original DEFAULT execution from this static adoption.
The complete appendix itself is byte-identical.

## Historical reuse and remaining scope

The R009 actual-response/root-transport and R017 complete signed
source/stress interfaces are retained as high-confidence historical
context, not additional unverified predecessors. I read the specified
history notes at their relevant interfaces; long concatenated retrievals
were truncated and I do not claim a new full-corpus reread. The full
static compact audit and the C093-C095 positive-interface discussion
were used only as advisory provenance. Their linked original 3D proofs
were not imported as planar facts.

The positive architecture used here is one actual response/geometry,
simultaneous exact zero constraints, and strict margins on that same
response. Native 459d has already paid the physical balance. A negative
allowed-delta member does not revoke 459d or refute the original
single-plane-wave uniqueness problem.

Route worth continuing: yes, for the fixed-small-delta compact regime.
The first remaining mathematical bridge beyond this theorem is comparison
on weight ranges growing with K and the appropriate all-direction source
control; forall S exists K_S does not produce one actual member valid at
all weights. Intermediate delta signs remain unclassified. This task has
one complete native gate only, followed by full readback, report, explicit
RELEASE and natural end; no autonomous successor is authorized.


## Complete same-theorem repair audit

# W16 v2 repair audit — complete theorem retained

UTC: 2026-10-21 18:12. Worker max2.
Status: complete repaired proof, UNVERIFIED pending native resubmission.

The first complete submission, source_id 7b162d272d9b388a, was rejected
in run 20261021T174945Z_e437cb2edcf2; verification finding
2fbfa66e0948c8be. It had zero critical errors and one gap: the recurrences,
old code and reported two terminal integers did not give a written
derivation of the evaluated Taylor sum. The positive parts were not
written as separate facts. The entire statement (A)--(E) is unchanged.

This repair follows the verifier's analytic-enclosure option. No claim
that the reported old enclosure was false is made. The old exact
procedure, analytic tail, displayed final integers and short interval
are retained, but its terminal integers are now explicitly provenance
rather than mathematical premises.

## New self-contained certificate

For each sign, construct a rational polynomial R_j of degree 160
in the Chebyshev basis. Every coefficient is explicitly given as an
integer divided by 10^30. Q and A from the original signed integral
are the same rational functions, with four complete low-degree integer
numerator arrays. The original signed amplitude is unchanged.

The residual S_j=D^10(A_j-R_j'-Q_j'R_j), D=1+z^2, is expressed by
all 180 exact Chebyshev coefficients per sign, with explicit common
denominators. A complete coefficient formula (21a), derived from
monomial/Chebyshev conversion, the product identity and derivative
identity, specifies each finite rational linear combination. The
highest two coefficient rows are expanded numerically in the proof.
No fitted-value accuracy or numerical linear-solve premise is used:
the listed rational polynomials are the objects of the proof.

The written block sums and total absolute coefficient sums give
|A_j-R_j'-Q_j'R_j|<10^-18 on [-1,1]. A real exponent bound Q_j<4
gives exp(Q_j)<81. Therefore the full signed integral differs from
the exact endpoint expression by <324*10^-18<10^-15.

All four rational endpoint values, their intermediate coefficient
sums, all 21 Taylor-term floor bounds for each of exp(2.002) and exp(2),
the positive Taylor-tail bound, and the final exact fractional margins
are included. This gives
-57300605/10^14<E<-57300595/10^14
and hence
-5730061/10^13<I<-5730059/10^13.
This directly implies the original negative enclosure (D).

The original analytic Taylor remainder is sharpened without changing
its cells or degree: retain M=128*3^16 from (17), which gives
|I-Taylor_sum|<=3^16/(7*2^63)<7/10^13. Together with the new direct
integral bound this derives the original short enclosure (20).
Thus both (D) and (20) now have written support independent of the
old terminal output assertions.

The actual-matrix transfer, same roots, fixed delta, all zero rows,
positive tensor and Bernstein arguments are unchanged. Both real
phases and complete actual original-plane sources remain included.
No new external result or predecessor was added.

## Reading, manual checks and computation scope

I read all 454 lines of the generated exact tables, all four short
polynomial arrays, all coefficient and endpoint tables, and the complete
new written argument. I checked the residual-denominator formula,
degree 179, the two highest residual rows, the Chebyshev coefficient
rules, sign of each endpoint interval substitution, real exponent bound,
integrated residual factor 324, positive-tail estimate, and the stronger
Cauchy-tail factor 3^16/(7*2^63). The coefficient tables and grouped
sums are explicit checkable rational identities in the proof, not
claims of independent manual recomputation of every large integer.

The native failure supplies a concrete reason for computation: a
different, shorter written certificate was needed. The old 256-cell
certificate was NOT replayed. Four bounded DEFAULT calls were made,
sequentially, all via pharos compute and all within computation/:

1. max2_W16_endpoint_probe.py: floating diagnostic to choose a degree.
   Excluded as mathematical evidence for the sign.
2. max2_W16_endpoint_certificate.py: degree 128 candidate; exact
   Fraction residual identities were evaluated after coefficient choice.
   Its residual already sufficed for (D), but not the tighter retained
   (20) using the prescribed tail.
3. max2_W16_endpoint_certificate_v2.py: degree 160; high precision is
   used only to choose rational coefficients, then exact Fraction
   arithmetic produces the complete residual tables.
4. max2_W16_serialize_residual_certificate.py: exact arithmetic only,
   writing coefficient blocks, endpoint sums, positive exponential
   Taylor intervals and exact positive margins.

All computations are evidence, not accepted truth. The verifier is
asked to check the displayed polynomial identities and rational
inequalities without executing code. No heavy tier, new actor, extra
external publication, or positive-only verification was used.

## Binding and changes

Full v2 adoption document SHA256:
b57f906cee6586df92093a3fb10d0236f759175ded75af95c4746dc5a6affd81.
Local v2 JSON before source_id SHA256:
1bffa3513d497ec10db60f225d187e994bc8cdd15efa649dc61fbbb742608de0.
Degree160 exact data SHA256:
2687f28c46a333a25d37f303aa1d1180de9b57ab2489af65c2dc11178aeb4a06.
Generated raw written tables SHA256:
f780b50c370c80bdbe33c25ec020cc94f702cc0070deb571cb24f01a1e507b67.

The table notation was changed before submission to avoid collisions
with the physical currents, obstacles and fields: qpoly/apoly,
calQ/calA, Lambda denominators, and named exponential bounds. Primes
on z-functions are explicitly z derivatives. The numbers are unchanged.

The frozen original source and v1 audit remain preserved. Their
statements that no computation had yet run refer to the initial
adoption stage and are superseded for this repair by this explicit
four-call ledger.

Route worth continuing: yes. Native acceptance of this one complete
theorem remains the immediate gate. After a verdict, read the whole
record and structured report, finish the complete timestamped round
report, explicitly RELEASE the sole turn and end naturally. All-weight
comparison and the original uniqueness theorem remain open.


## Complete submitted statement (unchanged)

Fix k>0 and a unit vector d in R^2, and let e be its counterclockwise
quarter-turn. Set epsilon=1/1000. For real theta write

    C=cos(theta), Y=sin(theta),
    n(theta)=-C d+Y e, t(theta)=Y d+C e,
    h(theta)=1+(89/24)C^4-(81/40)C^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' t, rho_j=H_j+H_j'', j in {+,-},
    I=[-pi/2,pi/2].

Here a prime denotes theta differentiation. Fix
0<delta<min(1/192,3epsilon/32), and let B_j be the bounded interiors of
these support curves. Choose once any sequence provided by
fact_id 459d8bd60c5aab79, at these fixed k,d,epsilon,delta. In its notation,
K=K_m>0 for integers m>=m_0, L=K/k, E_K=log(2+K)/K, and
C_*>0,m_0 are fixed constants. The root sequence satisfies
|K_m-pi m/(161epsilon/60)|<=C_*log(2+pi m/(161epsilon/60)),
so K_m tends to infinity. The actual obstacles are

    A_+=Ls_K R_(phi_K) B_+, A_-=L R_(psi_K) B_-,
    |s_K-1|+|phi_K|+|psi_K| <= C_* E_K.

The rotation R_omega is counterclockwise. The selected sequence, including
all its roots and its value of delta, is fixed before every S below.
It has strict nesting and exact zero-weight matrix balance by that fact.

Let U_j=exp(ik d.x)+s_j be the independently solved sound-soft total
field in the complete exterior G_j=R^2\closure(A_j), satisfying
(Delta+k^2)U_j=0 there, with zero trace on the whole boundary and
s_j satisfying the outgoing two-dimensional Sommerfeld condition. The normal nu_j points from the obstacle
into its exterior. Define

    q_j=partial_(nu_j) U_j, Q_j=(Re q_j,Im q_j)^T,
    P_j(tau,a)=integral_(boundary A_j)
                   exp(2tau a.x)(a.nu_j) Q_j Q_j^T ds,
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L),
    D_K(sigma,a)=Pi_+(sigma,a)-Pi_-(sigma,a),
    J_j(sigma,a)=integral_I
                   exp(2sigma a.X_j)(a.n) C^2 rho_j dtheta,
    DeltaJ=J_+-J_-.

Here a is a unit vector, sigma,tau>=0, ds is positive arclength,
and matrix inequalities are inequalities of real quadratic forms.
The real identity matrix is I_2; ||.|| denotes its operator norm.
Define the continuous scalar function

    M_delta(sigma,a)=2 DeltaJ(sigma,a)/sigma, sigma>0,
    M_delta(0,a)=2 partial_sigma DeltaJ(0,a).

The following conclusions form one compact-weight diagnosis of this
fixed parameterized family.

1. For every finite S>0,

    sup_(0<=sigma<=S, |a|=1)
       ||D_K(sigma,a)/sigma-M_delta(sigma,a)I_2|| -> 0.       (A)

   At sigma=0 the quotient D_K(sigma,a)/sigma means
   partial_sigma D_K(0,a), its continuous extension. In particular,
   there exist c_S>0 and a threshold such that every sufficiently large
   selected K satisfies
   P_+(sigma/L,a)-P_-(sigma/L,a)>=c_S k^2 L sigma I_2
   simultaneously for 0<sigma<=S and every unit a, if and only if

    min_([0,S] x S^1) M_delta > 0.                          (B)

2. If the already fixed delta satisfies

    0<delta<=epsilon/40000,

   then (B) holds for every finite S. One may take

    c_S=(21 pi epsilon/25600) exp(-4S)                       (C)

   in the actual estimate

    P_+(sigma/L,a)-P_-(sigma/L,a)
          >=c_S k^2 L sigma I_2,
    0<sigma<=S, |a|=1,

   for all sufficiently large selected K. The choice of delta and of
   the sequence does not depend on S. The bound on delta is sufficient;
   it is not claimed to be sharp.

3. At the allowed fixed value delta=9/100000, put

    sigma_0=sqrt(226), a_0=(15d-e)/sqrt(226).

   The complete signed model satisfies the strict enclosure

    -574/10^9 < sigma_0 DeltaJ(sigma_0,a_0) < -572/10^9.      (D)

   Consequently, for every already chosen 459d sequence at this delta,
   and all sufficiently large selected K,

    P_+(sigma_0/L,a_0)-P_-(sigma_0/L,a_0)
               <=-(1/20000000) k^2 L I_2.                  (E)

   Thus the requested compact-weight assertion fails for S=16 for
   this allowed member of the same family, despite all four exact real
   zero-weight rows. This refutes an assertion covering every delta
   permitted by 459d; it does not refute the small-delta conclusion 2.

No sign classification is asserted for all the delta values between the
explicit sufficient range in 2 and the witness in 3. No assertion about
a single actual member at all positive weights, or the original
single-plane-wave uniqueness problem, follows from this result.


## Complete submitted proof (v2)

The direct predecessors are fact_id 459d8bd60c5aab79 and fact_id
0535d8ff0f63926f, including the fixed-body source estimates established
inside their accepted proofs. Fact_id 459d8bd60c5aab79 supplies the exact
sequence, its zero rows, its similarity bounds, and the uniform
demodulated-current estimates in its Sections B--C. Section 4 of
fact_id 0535d8ff0f63926f establishes compact-weight C1 transfer for fixed
reference bodies and compact similarities; its S-dependent choice of
bodies is not imported. The complete transfer is supplied again below
for the present fixed sequence. All new model, tensor and certificate
calculations are internal to this proof; no unverified finding is used
as a predecessor and no new external result is imported.

### 1. The complete actual current gives uniform C1 convergence

In laboratory normal angle put

    Y_(K,+)(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_(K,-)(theta)=R_(psi_K)X_-(theta+psi_K),
    rho_(K,+)=s_K rho_+(theta+phi_K),
    rho_(K,-)=rho_-(theta+psi_K).

Then Y_(K,j)'=rho_(K,j)t and the physical normal at LY_(K,j) is n.
The finite-jet convergence in native 459d gives Y_(K,j)->X_j and
rho_(K,j)->rho_j, uniformly with every fixed number of derivatives.

Define the actual demodulated envelope by

    q_j(LY_(K,j)(theta))/k
       =exp(iK d.Y_(K,j)(theta)) V_(K,j)(theta).             (1)

This is an identity in the original coefficient-one physical phase;
neither field is independently rephased. The fixed-body result in the
accepted proof of native 459d, Sections B--C, and exact similarity
covariance give

    V_(K,j)=V_0+O(K^(-1/3)),
    V_0(theta)=2i min(d.n(theta),0)=-2i C 1_I(theta),
    ||V_(K,j)||_infinity <=C,                               (2)

uniformly on the complete boundary for both bodies. On the fixed
reference bodies the relevant frequencies are K and s_K K and the
incident directions are the corresponding inverse rotations of d;
these lie in the compact parameter sets of the native estimates.
Thus (2) does not assume arbitrary shape-uniform high-frequency theory.
In particular it retains both glancing regions and the entire shadow.

For a real symmetric matrix B put

    chi(B)=B_11-B_22+2i B_12.

For Q(w)=(Re w,Im w)^T one has
tr(Q(w)Q(w)^T)=|w|^2 and chi(Q(w)Q(w)^T)=w^2. Therefore the exact trace
and anisotropy of Pi_j are

    tr Pi_j = integral exp(2sigma a.Y_(K,j))(a.n)
                         |V_(K,j)|^2 rho_(K,j) dtheta,
    chi(Pi_j) = integral exp(2sigma a.Y_(K,j))(a.n)
         exp(2iK d.Y_(K,j)) V_(K,j)^2 rho_(K,j) dtheta.     (3)

Both integrals are over the complete normal-angle circle. A sigma
derivative multiplies each integrand by 2a.Y_(K,j). On [0,S] x S^1
this factor, all weights, and their first theta derivatives are
uniformly bounded. Equation (2) gives O_S(K^(-1/3)) errors, also after
one sigma derivative, when |V_(K,j)|^2 is replaced by 4C^2 1_I and
V_(K,j)^2 by -4C^2 1_I. The estimate is absolute over the complete
wall and uses the signed a.n without changing its sign or removing it.

The resulting trace is 4J_(K,j), where J_(K,j) uses Y_(K,j),rho_(K,j)
instead of X_j,rho_j. It tends to 4J_j in C1 with respect to sigma,
uniformly in a, by the stated geometric convergence.

The remaining anisotropy is an oscillatory integral over I. Its phase
is 2K d.Y_(K,j), whose theta derivative is

    2K rho_(K,j) sin(theta).

The radii have fixed positive lower bounds. Remove a smooth interval
of width O(eta) around theta=0. The removed integral is O_S(eta),
including one sigma derivative. On its complement the phase derivative
has magnitude at least c_eta K. Integration by parts bounds the
remaining integral by C_(eta,S)/K. The amplitude and its first theta
derivative are uniformly bounded for fixed eta; the factor C^2 makes
the endpoint terms at +/-pi/2 vanish. Thus first K->infinity and then
eta->0 give uniform convergence to zero. The same proof applies to
the sigma derivative because its additional factor has bounded first
theta derivative. There is no shadow stationary-point term: the
replacement error on the shadow was already included in (2)--(3),
and the replaced leading amplitude is zero there.

The trace and chi determine a real symmetric matrix through

    B=(1/2) [[tr B+Re chi(B), Im chi(B)],
             [Im chi(B), tr B-Re chi(B)]].

We have proved, uniformly on [0,S] x S^1,

    Pi_j ->2J_j I_2,
    partial_sigma Pi_j ->2 partial_sigma J_j I_2.          (4)

This proves actual two-phase control, not merely trace convergence.

For completeness the model zero row vanishes exactly. Differentiation
of the supports gives

    f_h=h+h''=1+(89/2)C^2-(931/8)C^4+(567/8)C^6,
    f_p=p+p''=5sin(2theta)-28sin(4theta)-63sin(6theta).

The integrals of C^3,C^5,C^7,C^9 over I are respectively
4/3,16/15,32/35,256/315. They give integral_I C^3 f_h=0;
integral_I Y C^2 f_h=0 by parity. The longitudinal integral for f_p
vanishes by parity; its transverse integral is

    5(8/15)-28(16/105)-63(-8/315)=0.

Consequently DeltaJ(0,a)=0 for every a. The actual identity
D_K(0,a)=0 is the exact four-row balance in native 459d. Subtract
these two zero rows and use the fundamental theorem of calculus:

    D_K(sigma,a)/sigma - M_delta(sigma,a) I_2
      = integral_0^1 [partial_sigma D_K(u sigma,a)
                  -2 partial_sigma DeltaJ(u sigma,a)I_2] du.   (5)

The uniform convergence of the derivatives in (4) proves (A), including
sigma=0. If the minimum in (B) is positive, use half of it for c_S
once the error in (A) is smaller than that half. Conversely, a fixed
positive c_S in the actual inequalities passes to the limit in (A),
and continuity at zero gives M_delta>=c_S on the compact set. This
proves (B). A pointwise o(1) estimate at positive sigma alone would
not prove (5).

### 2. A fixed sufficiently small delta pays all compact intervals

The following calculation is internal to this proof. For a smooth support
deformation v with integral_I C^2 n(v+v'')dtheta=0, define

    f_v=v+v'',
    A_v(theta)=integral_(-pi/2)^theta C(u)^2 n(u) f_v(u) du,
    V_v=v n+v' t,
    T_v=C^2 sym(n V_v^T)-sym(A_v t^T),
    sym(B)=(B+B^T)/2.

The zero force variation means A_v vanishes at both endpoints. In the
moving orthonormal basis (n,t) the entries are

    (T_v)_nn=C^2 v,
    (T_v)_nt=(C^2 v'-A_v.n)/2,
    (T_v)_tt=-A_v.t.                                      (6)

For h the explicit primitives, with x,y denoting d,e components, are

    (A_h)_x=Y C^4(1-C^2)(63C^2+2)/8,
    (A_h)_y=-C^3(945C^6-1995C^4+1068C^2+40)/120.

Differentiating using C'=-Y,Y'=C gives A_h'=C^2 n f_h, and the
endpoint values are zero. Substitution into (6) gives

    (T_h)_nn=C^2 h,
    (T_h)_nt=Y C^3(189C^4-341C^2+20)/120,
    (T_h)_tt=C^4(10+183C^2-135C^4)/120.                    (7)

Let D=diag(C,C^2) in this basis for theta in the interior of I.
The normalized matrix B_h=D^(-1)T_hD^(-1) extends continuously to
both endpoints. Its determinant is Q(C^2)/14400, where

    Q(u)=800+36000u-149231u^2+331744u^3-269163u^4+68526u^5
        =sum_(j=0)^5 binomial(5,j)b_j u^j(1-u)^(5-j),
    (b_0,...,b_5)=(800,8000,2769/10,108051/10,94632/5,18676).

The last equality is a polynomial identity obtained by expanding the
six displayed terms. All its coefficients in the Bernstein basis are
positive and that basis sums to one. Thus det B_h>=2769/144000.
Its first diagonal entry h is at least one, so B_h is positive definite.
Its trace is at most

    (1+89/24)+(10+183)/120=379/60<7.

For its two positive eigenvalues, the smaller is the determinant divided
by the larger; the larger is at most the trace. Consequently

    B_h >=(1/400)I_2.                                    (8)

For p, use p=(32/15)Y C^3(27C^2-20) and u=C^2. Exact primitives are

    (A_p)_x=-(32/5)C^5(8-40u+35u^2),
    (A_p)_y=-32Y^3 C^4(7u-2).

They vanish at both endpoints and differentiate to C^2 n f_p.
Define B_p=D^(-1)T_pD^(-1) on the interior of I, continuously extended
to the endpoints. Equation (6) gives its complete matrix:

    (B_p)_nn=p,
    (B_p)_nt=(32/15)C(21u^2-37u+15),
    (B_p)_tt=(32/5)Y C(5u-2).                             (9)

Here |p|<=16/3. The quadratic 21u^2-37u+15 has minimum -109/84
at u=37/42 and maximum 15 on [0,1], so its absolute value is at
most 15. Also |YC|<=1/2 and |5u-2|<=3. Thus the absolute row sums
of B_p are bounded by 16/3+32 and 48/5+32, both smaller than 42.
Symmetry implies ||B_p||<=42.

For v=epsilon h-delta p, linearity of (6), (8), and (9) shows that
when delta<=epsilon/40000,

    D^(-1)T_vD^(-1)
       >=(epsilon/400-42delta)I_2
       >=(epsilon/800)I_2.                               (10)

Interpolate supports by H_r=H_-+r v, 0<=r<=1, and set
X_r=H_r n+H_r't, rho_r=H_r+H_r''. The crude bounds
|f_h|<=931/4 and |f_p|<=96 give rho_r>=3/4. The bounds
|h|<5, |h'|<27, |p|<6, |p'|<22, together with the allowed
epsilon,delta, give |X_r|<2. These inequalities hold by convex
combination for the whole interpolation.

Define J_r(sigma,a)=integral_I exp(2sigma a.X_r)(a.n)C^2 rho_r dtheta.
Differentiate J_r with respect to r. The derivative of its radius
contribution is (a.n)C^2 f_v=a.A_v'. Integrating that contribution
by parts has zero endpoint terms, and X_r'=rho_r t. The complete
identity is

    DeltaJ(sigma,a)/sigma
       =2 integral_0^1 integral_I
          exp(2sigma a.X_r)rho_r a^T T_v a dtheta dr.       (11)

It extends to sigma=0 through its right side. No positive or negative
signed-pressure term has been dropped. Direct expansion and parity give

    integral_I [C^2(a.n)^2+C^4(a.t)^2] dtheta
       =(7pi/16)|a|^2.                                   (12)

Indeed the d coefficient is 2 integral C^4-integral C^6,
the e coefficient is integral C^2-integral C^4+integral C^6,
and the cross term is odd. The three even integrals are
pi/2,3pi/8,5pi/16. Using (10)--(12), rho_r>=3/4 and
exp(2sigma a.X_r)>=exp(-4S), gives

    DeltaJ(sigma,a)/sigma
       >=(21pi epsilon/25600) exp(-4S),
       0<=sigma<=S, |a|=1.                               (13)

Apply (A) with an error smaller than half of the lower bound on
M_delta=2DeltaJ/sigma. The resulting actual inequality has exactly
the c_S in (C). This proves conclusion 2 on the same selected sequence.

### 3. A negative complete signed model inside the stated delta range

Now fix delta=9/100000. This is strictly between zero and
3epsilon/32=3/32000 and is smaller than 1/192. We do not move it
as S or K changes. Put b=15d-e=sigma_0 a_0. Then

    sigma_0 DeltaJ(sigma_0,a_0)
       =integral_I (b.n)C^2
          [exp(2b.X_+)rho_+-exp(2b.X_-)rho_-] dtheta.      (14)

This is the full signed integral, including both illumination endpoints.
The factor b.n=-15C-Y changes sign on the illuminated arc. Keeping
that change of sign is essential to the witness.

The following is an exact rational-arithmetic enclosure of (14) with
an analytic error bound, rather than numerical sampling. It is stated
in enough detail to check the finite calculation without a scattering
solver, a numerical derivative, or a quadrature library.

Use z=tan(theta/2), so -1<=z<=1 and

    C(z)=(1-z^2)/(1+z^2), Y(z)=2z/(1+z^2),
    dtheta=2 dz/(1+z^2).

Use the following rational polynomials, with u=C^2:

    h=1+(89/24)u^2-(81/40)u^3,
    h'=-Y[(89/6)C^3-(243/20)C^5],
    p=(32/15)YC^3(27u-20),
    p'=(32/15)u(162u^2-215u+60),
    f_h=1+(89/2)u-(931/8)u^2+(567/8)u^3,
    f_p=-32YC(8-56u+63u^2).

Set H_+=1+h/1000, H_-=1+9p/100000 and use the corresponding
H_j', rho_+=1+f_h/1000, rho_-=1+9f_p/100000. In d,e coordinates set

    x_j=-H_j C+H_j'Y, y_j=H_jY+H_j'C,
    calQ_j(z)=2(15x_j-y_j),
    calA_j(z)=(-15C-Y) C^2 rho_j 2/(1+z^2),
    calF_j(z)=calA_j(z) exp(calQ_j(z)).                    (15)

These are auxiliary scalar functions for the integral certificate;
calQ_j is an exponent, not a physical boundary current.
Then (14)=integral_(-1)^1(calF_+-calF_-) dz.

#### Analytic truncation bound

For every real m in [-1,1], consider |z-m|<=1/32. Writing w=z-m,

    |1+z^2| >=(1+m^2)(1-1/32-1/1024)
               =(991/1024)(1+m^2).

The derivatives with respect to z are dC/dz=-4z/(1+z^2)^2 and
dY/dz=2(1-z^2)/(1+z^2)^2; their absolute values are below 5 on the disk.
Consequently |C|,|Y|<=37/32<6/5 there. Substitution into the
six polynomials in (15) gives

    |h|<15, |h'|<68, |p|<261, |p'|<2168,
    |f_h|<519, |f_p|<10105.                              (16)

These bounds use the triangle inequality term by term; for example
|p'| is at most
(32/15)(36/25)[162(36/25)^2+215(36/25)+60]<2168.

At real m, -30C(m)-2Y(m)<=2. Its real part on the disk is at most
2+(30+2)5/32=7. The outer support correction changes this exponent
by less than (192/5)(15+68)/1000<4. The inner correction changes
it by less than (192/5)(9/100000)(261+2168)<9. Thus

    Re calQ_j(z)<16.

Both radii in (15) have modulus less than 2 by (16), and

    |calA_j| <=(96/5)(36/25)2(2048/991)<128.

It follows from exp(1)<3 that each calF_j is analytic on this disk and

    |calF_j|<128*3^16<2^34.                               (17)

Divide [-1,1] into 256 equal cells. Their midpoints are
m_l=(2l+1-256)/256, 0<=l<256, and their half-width is h_0=1/256.
Let T_(j,l) be the Taylor polynomial of calF_j at m_l of degree 24.
By Cauchy's coefficient estimate, (17), and h_0/(1/32)=1/8,

    |calF_j(z)-T_(j,l)(z)|
       <=2^34 (1/8)^25/(1-1/8)

on that real cell. Integrating over all cells and both signs gives

    | integral_(-1)^1(calF_+-calF_-)
        -sum_l integral_cell(T_(+,l)-T_(-,l)) |
       <=(32/7)2^(-41)<2^(-38)<1/10^11.                  (18)

#### A written endpoint-residual certificate for the evaluated integral

The evaluated integral is now certified by finite polynomial identities
and rational inequalities written below and in Appendix B. The old
program's returned endpoint integers are not premises of this argument.

Continue to use the functions calA_j,calQ_j in (15), and put D(z)=1+z^2.
In this subsection and Appendix B, primes on functions of z mean z
differentiation; h' and p' in (15) keep their theta-derivative meanings.
Here D is a scalar polynomial, distinct from the earlier normalization
matrix. Appendix B lists integer polynomials qpoly_j and apoly_j, with

    calQ_j=qpoly_j/(beta_j D^7),
    calA_j=apoly_j/(alpha_j D^10),
    (beta_+,alpha_+)=(2000,1000),
    (beta_-,alpha_-)=(15625,3125).

Multiplying (15) by these denominators gives the four listed polynomials;
they have degrees 14 and 18. They preserve the full signed amplitude.

Define T_0(z)=1,T_1(z)=z and
T_(n+1)(z)=2zT_n(z)-T_(n-1)(z). Thus T_n(cos t)=cos(nt), and
|T_n(z)|<=1 on [-1,1]. Let r_(j,n), 0<=n<=160, be exactly the integers
in the first table of Appendix B, and define the rational polynomials

    R_j(z)=10^(-30) sum_(n=0)^160 r_(j,n)T_n(z).

No approximate-solution or fitted-value assertion is needed: these
displayed coefficients define R_j exactly. Put

    S_j=apoly_j/alpha_j-D^10 R_j'
          -D^2(D qpoly_j'-14z qpoly_j)R_j/beta_j.

The second coefficient table in Appendix B gives the complete identity

    S_j=Lambda_j^(-1) sum_(n=0)^179 s_(j,n)T_n,           (21)
    Lambda_+=65536000000000000000000000000000000000,
    Lambda_-=1638400000000000000000000000000000000000.

Here is an explicit coefficient rule for checking all of (21), without
running a program or recovering any hidden fitted coefficient. If
P=sum p_n T_n, define [P]_n=p_n, with coefficients outside the degree
range equal to zero. Use the exact identities

    z^m=2^(-m) sum_(l=0)^m binomial(m,l)T_(|m-2l|),
    T_r T_s=(T_(r+s)+T_(|r-s|))/2,
    [T_m']_t =
       2m, if 1<=t<m and m-t is odd;
       m,  if t=0 and m is odd;
       0,  otherwise.

The first identity follows by expanding
((exp(it)+exp(-it))/2)^m and setting z=cos t; both sides are
polynomials and therefore agree identically. The second follows by
multiplying cos(rt)cos(st), and differentiating the defining recurrence
gives the third. For finite coefficient arrays define

    H(n;r,s)=(1_(n=r+s)+1_(n=|r-s|))/2.

Let d_r=[D^10]_r, let u_(j,n)=[apoly_j/alpha_j]_n, and let
v_(j,r)=[D^2(D qpoly_j'-14z qpoly_j)/beta_j]_r.
Their exact coefficients are obtained from the four short monomial
arrays using the first identity and D^h=sum_l binomial(h,l)z^(2l).
Every entry in the residual table is the following explicit rational
linear combination of the first table:

    s_(j,n)=Lambda_j { u_(j,n)
       -10^(-30) sum_(m=0)^160 r_(j,m) [
          sum_(r=0)^20 sum_(t=0)^159
                 d_r [T_m']_t H(n;r,t)
          +sum_(r=0)^18 v_(j,r)H(n;r,m) ] }.             (21a)

The degrees show that there are no omitted coefficients. In particular,
the highest two coefficient checks simplify to
s_(+,179)=-20000 r_(+,160)=-4642280000 and
s_(-,179)=-500000 r_(-,160)=-241539500000, and

    s_(+,178)=-125(159 r_(+,159)+8r_(+,160))=4640719250,
    s_(-,178)=-3125(159 r_(-,159)+8r_(-,160))=1022989671875.

The remaining coefficients, and intermediate sixteen-index sums, are
all written in Appendix B. Their absolute sums are exactly

    sum |s_(+,n)|=1669990688927148600 < Lambda_+/10^18,
    sum |s_(-,n)|=269511602892387701884 < Lambda_-/10^18.

Since D>=1 on the integration interval, identity (21) proves

    |calA_j-R_j'-calQ_j'R_j|<10^(-18), -1<=z<=1.       (22)

There is no numerical rounding error in (21)--(22): every coefficient
is a specified integer divided by a specified positive integer.

On the real interval, |h|<5,|h'|<27,|p|<6,|p'|<22. The base exponent
-30C-2Y is <=2. Its outer support correction is bounded in modulus by
32(5+27)/1000=128/125, and its inner correction by
32(9/100000)(6+22)<1. Consequently calQ_j<4 for both signs and
exp(calQ_j)<81, using exp(1)<3.

The exact derivative (R_j exp(calQ_j))' is
(R_j'+calQ_j'R_j)exp(calQ_j). Integrate (22) over [-1,1], and
subtract the two bodies. With

    mathcalI=integral_(-1)^1 (calF_+-calF_-)dz,
    E=[R_+exp(calQ_+)-R_-exp(calQ_-)]_(z=-1)^(z=1),

one obtains

    |mathcalI-E|<324/10^18<1/10^15.                    (22a)

The endpoint numerators of R_j are given with intermediate sums in
Appendix B. Substitution at z=+/-1 in the four short polynomials gives
calQ_+(1)=-1001/500, calQ_+(-1)=1001/500,
calQ_-(1)=-2 and calQ_-(-1)=2.

For clarity, the transcendental constants in E are also bounded by a
written rational certificate. For x in {1001/500,2}, Appendix B lists
all 21 integers f_(x,n), 0<=n<=20, satisfying

    f_(x,n)<=10^16 x^n/n!<f_(x,n)+1.

Each row is an integer inequality after multiplication by n!500^n
or n!, respectively. The positive exponential tail is less than
10^(-13): for x<=201/100 the ratios after degree 20 are <1/10, so
the tail is at most (10/9)(201/100)^21/21!. The elementary bound
(1+1/200)^21<=1/(1-21/200)=200/179 and 2^21=2097152
give (201/100)^21<3000000; also
21!=51090942171709440000>5*10^19. These inequalities give the asserted
tail bound. Adding the 21 floor errors contributes less than 21/10^16.

The listed sums and integer comparisons consequently prove

    74038489990/10^10 < exp(1001/500) < 74038489991/10^10,
    73890560989/10^10 < exp(2) < 73890560990/10^10.

The final four positive endpoint integers and the displayed exact
rational bounds E_lo,E_hi in Appendix B then prove

    -57300605/10^14 < E < -57300595/10^14.              (23)

Both positive margins in these two rational comparisons are explicitly
given as fractions with positive numerator and denominator. Combining
(22a) with (23) gives the stronger direct integral enclosure

    -5730061/10^13 < mathcalI < -5730059/10^13.          (24)

This proves (D) directly, independently of any execution of the old
Taylor-sum algorithm.

It also proves the precise short Taylor-sum enclosure (20) retained
below. To see this, retain the sharper constant 128*3^16 in (17)
rather than enlarging it to 2^34. The same Cauchy-tail calculation
for both functions over the whole interval gives

    |mathcalI - Taylor_sum|
       <= 3^16/(7*2^63) < 7/10^13.                     (18a)

The last strict inequality is the integer comparison
430467210000000000000 < 451945229805884014592.
By (24) and (18a), the Taylor sum is between
-5730068/10^13 and -5730052/10^13, a strict subinterval of
[-573007/10^12,-573005/10^12]. Thus (20) now follows from a complete
written polynomial identity and rational inequality certificate.

#### The finite Taylor calculation

The entire integer procedure is reproduced in the appendix. The
following recurrences specify its mathematical content.

At a midpoint m use the local variable s=z-m. For the coefficients
v_n of (1+(m+s)^2)^(-1), set

    v_0=1/(1+m^2),
    v_n=-(2m v_(n-1)+v_(n-2))/(1+m^2), n>=1,
    v_(-1)=0.

Then C=2v-1, Y=2(m+s)v. Polynomial convolution gives the coefficients
A_n and q_n of calA_j and calQ_j in (15) through degree 24. For the
coefficients e_n of exp(calQ_j(m+s)-q_0), use

    e_0=1,
    e_n=(1/n)sum_(r=1)^n r q_r e_(n-r), 1<=n<=24.

Put g_n=sum_(r=0)^n A_r e_(n-r). The integral of the Taylor polynomial
is exactly

    exp(q_0) sum_(0<=n<=24, n even)
                    2g_n/[(n+1)256^(n+1)].               (19)

Every arithmetic operation in the appendix rounds outwards to the
dyadic grid with denominator 2^256. Integer addition, subtraction,
multiplication and division specify these intervals exactly. To enclose
exp(q_0), compute the degree-32 Taylor polynomial at q_0/128 and
add the interval [-2^(-150),2^(-150)], then square seven times.
At the real midpoint the base exponent has absolute value at most 32,
and (16) bounds either support correction by less than 9. Thus
|q_0|<41<64. The code also checks that its enclosing interval lies
inside (-64,64). For |x|<=1/2 the exponential Taylor
remainder is at most 2(1/2)^33/33!<2^(-150), since 33!>2^122.
Thus the exponential enclosure and every subsequent interval operation
are rigorous. Positivity of all denominators used is explicit in the
recurrences. The program includes no floating-point arithmetic.

The original execution record reported the following endpoints over
2^256 for its outward-rounded total interval. They are retained as
provenance data and are not assumptions in the proof; the independent
written argument (21)--(24) and (18a) already proves (20):

    lower = -66349562655016870159960659572863081332231284136172755280932823897101325,
    upper = -66349562655016870159960659572863081332213695407632539520557432057933790.

The independently established short enclosure is

    -573007/10^12 <= sum_l integral_cell(T_(+,l)-T_(-,l))
                              <= -573005/10^12.           (20)

The displayed recurrences and original code specify a reproducible
alternative calculation, while (21)--(24) and (18a) are the written
certificate for the short enclosure. No conclusion depends on accepting
the program's final assertions or its reported terminal integers.
Combining (18) and (20) also yields (D).

### 4. Actual-source consequence and precise scope

At this fixed sigma_0,a_0, equation (4) yields

    D_K(sigma_0,a_0) -> 2 DeltaJ(sigma_0,a_0) I_2.

Since sqrt(226)<16, (D) gives

    2 DeltaJ(sigma_0,a_0)<-2(572/10^9)/16<-1/20000000.

The inequality is strict, so operator-norm convergence gives (E) for
all sufficiently large selected K. This includes both real phases:
the entire anisotropy tends to zero, and the limiting scalar is
strictly negative. The rotations, scales, zero rows, complete actual
currents, and root sequence are exactly those of native 459d. In
particular no altered physical phase, artificial density, omitted
shadow term, or root selection depending on S is involved.

For S=16, sigma_0 lies in (0,S); the negative definite matrix (E)
precludes the requested positive lower bound. This is an obstruction
to the assertion under its full allowed delta range, not a failure of
the C1 transfer. For the sufficiently small fixed delta range of
conclusion 2, the same transfer proves the desired lower bound.

The original inverse-scattering uniqueness problem, comparison over all
weights, and comparisons outside compact sigma intervals remain
unresolved by this theorem. The intermediate delta range is also not
classified here. Both the sufficient positive range and the negative
witness concern delta fixed before the sequence and before every S.

## Appendix: complete exact-arithmetic procedure for (20)

The complete exact-arithmetic procedure follows. Its original execution
was through pharos compute in the default tier; this adoption does not
repeat that computation. The proof of its analytic tail is (16)--(18);
that tail is not a numerical estimate. The final integer comparisons
in the code are the checks reported in (20).

```python
"""Exact dyadic Taylor certificate for one signed model integral.

All arithmetic is integer arithmetic with outward rounding.  No floating
point values, quadrature nodes, numerical derivatives, or external packages
are used.  The analytic Taylor-tail bound is proved in the accompanying text.
"""
from dataclasses import dataclass

BITS = 256
UNIT = 1 << BITS
DEG = 24
CELLS = 256

def ceildiv(a,b):
    return -((-a)//b)

@dataclass(frozen=True)
class IV:
    lo: int
    hi: int

    @staticmethod
    def q(p,q=1):
        assert q > 0
        return IV((p*UNIT)//q,ceildiv(p*UNIT,q))

    def __add__(self,other):
        return IV(self.lo+other.lo,self.hi+other.hi)

    def __neg__(self):
        return IV(-self.hi,-self.lo)

    def __sub__(self,other):
        return self+(-other)

    def __mul__(self,other):
        p=(self.lo*other.lo,self.lo*other.hi,
           self.hi*other.lo,self.hi*other.hi)
        return IV(min(p)//UNIT,ceildiv(max(p),UNIT))

    def __truediv__(self,other):
        assert other.lo>0
        p=((self.lo,other.lo),(self.lo,other.hi),
           (self.hi,other.lo),(self.hi,other.hi))
        return IV(min(a*UNIT//b for a,b in p),
                  max(ceildiv(a*UNIT,b) for a,b in p))

ZERO=IV.q(0)
ONE=IV.q(1)
def const(q):
    return [q]+[ZERO]*DEG

def add(a,b):
    return [x+y for x,y in zip(a,b)]

def neg(a):
    return [-x for x in a]

def sub(a,b):
    return add(a,neg(b))

def scale(a,p,q=1):
    c=IV.q(p,q)
    return [c*x for x in a]

def mul(a,b):
    return [sum((a[j]*b[n-j] for j in range(n+1)),ZERO)
            for n in range(DEG+1)]

def exp_scalar(x):
    # |x| < 64; hence |x/128| < 1/2.
    assert x.lo > -64*UNIT and x.hi < 64*UNIT
    z=x/IV.q(128)
    term=ONE
    total=ONE
    for j in range(1,33):
        term=term*z/IV.q(j)
        total=total+term
    err=1 << (BITS-150)
    total=IV(total.lo-err,total.hi+err)
    assert total.lo>0
    for _ in range(7):
        total=total*total
    return total

def exp_jet(q):
    out=[ONE]
    for n in range(1,DEG+1):
        v=sum((IV.q(j)*q[j]*out[n-j] for j in range(1,n+1)),ZERO)
        out.append(v/IV.q(n))
    return out

def local_jets(m):
    d0=ONE+m*m
    d1=IV.q(2)*m
    inv=[ONE/d0]
    for n in range(1,DEG+1):
        t=d1*inv[n-1]
        if n>=2:
            t=t+inv[n-2]
        inv.append((-t)/d0)
    c=sub(scale(inv,2),const(ONE))
    z=const(m)
    z[1]=ONE
    y=scale(mul(z,inv),2)
    u=mul(c,c); u2=mul(u,u); u3=mul(u2,u)
    c3=mul(c,u); c5=mul(c,u2)
    h=add(const(ONE),sub(scale(u2,89,24),scale(u3,81,40)))
    hp=neg(mul(y,sub(scale(c3,89,6),scale(c5,243,20))))
    p=scale(mul(mul(y,c3),sub(scale(u,27),const(IV.q(20)))),32,15)
    pp=scale(mul(u,add(sub(scale(u2,162),scale(u,215)),const(IV.q(60)))),32,15)
    fh=add(add(const(ONE),scale(u,89,2)),sub(scale(u3,567,8),scale(u2,931,8)))
    fp=scale(mul(mul(y,c),add(sub(const(IV.q(8)),scale(u,56)),scale(u2,63))),-32)
    return inv,c,y,u,h,hp,p,pp,fh,fp

def local_integral(jets,outer):
    inv,c,y,u,h,hp,p,pp,fh,fp=jets
    if outer:
        H=add(const(ONE),scale(h,1,1000))
        Hp=scale(hp,1,1000)
        rho=add(const(ONE),scale(fh,1,1000))
    else:
        H=add(const(ONE),scale(p,9,100000))
        Hp=scale(pp,9,100000)
        rho=add(const(ONE),scale(fp,9,100000))
    x=add(neg(mul(H,c)),mul(Hp,y))
    yy=add(mul(H,y),mul(Hp,c))
    q=scale(sub(scale(x,15),yy),2)
    amp=mul(mul(sub(scale(c,-15),y),u),mul(rho,scale(inv,2)))
    fj=mul(amp,exp_jet(q))
    integ=ZERO
    for n in range(0,DEG+1,2):
        integ=integ+fj[n]*IV.q(2,(n+1)*CELLS**(n+1))
    return exp_scalar(q[0])*integ

total=ZERO
for j in range(CELLS):
    midpoint=IV.q(2*j+1-CELLS,CELLS)
    jets=local_jets(midpoint)
    total=total+local_integral(jets,True)-local_integral(jets,False)

# A short rational enclosure of the polynomial integrals, prior to the
# analytic tail. The printed assertions are part of the written certificate.
lower=IV.q(-573007,10**12)
upper=IV.q(-573005,10**12)
assert total.lo >= lower.hi
assert total.hi <= upper.lo
print('EXACT_INTEGER_CERTIFICATE_PASS')
print('Taylor_polynomial_sum in [-573007/10^12, -573005/10^12]')
print('sum_lower_numerator=',total.lo)
print('sum_upper_numerator=',total.hi)
print('common_denominator=2^256')
print('analytic_total_tail < 2^-38 < 1/10^11')
print('complete_signed_integral in (-574/10^9, -572/10^9)')
```


## Appendix B: complete rational endpoint-residual certificate

### Exact polynomial data for the endpoint-residual certificate

All coefficient arrays below are in increasing degree; all integers are exact.
RUNIT=10^30. The polynomials qpoly_j and apoly_j are in monomials z^n.
calQ_j=qpoly_j/(beta_j (1+z^2)^7), calA_j=apoly_j/(alpha_j (1+z^2)^10).
(beta_+,alpha_+)=(2000,1000); (beta_-,alpha_-)=(15625,3125).

qpoly_+ = [-60161, -8000, -301127, -47740, -549231, -121424, -269385, -158184, 269385, -121424, 549231, -47740, 301127, -8000, 60161]

apoly_+ = [-30000, -4000, -87075, -15610, -43275, -21380, 413505, 33754, -144615, 14472, 144615, 33754, -413505, -21380, 43275, -15610, 87075, -4000, 30000]

qpoly_- = [-468792, -62500, -2341344, -429000, -4234032, -548700, -2309640, -1919600, 2309640, -548700, 4234032, -429000, 2341344, -62500, 468792]

apoly_- = [-93750, -4400, -280170, -201200, -19080, 764320, 839496, -1976080, 381852, 2834720, -381852, -1976080, -839496, 764320, 19080, -201200, 280170, -4400, 93750]

The exact polynomial is R_j=RUNIT^(-1) sum_(n=0)^160 r_(j,n) T_n(z).

| n | r_(+,n) | r_(-,n) |
|---:|---:|---:|
| 0 | -67113836302026509208760395843 | -66883769288100269434026352091 |
| 1 | -139942407307756618349704204313 | -139930180734795951418798733471 |
| 2 | 117746614813646651818024776737 | 117300301507803801082989317946 |
| 3 | 353825687291932604664459554756 | 353742172907698453110505751773 |
| 4 | -80903056937446188106615454947 | -80502346146432158230748322393 |
| 5 | -439678087632032715331870574809 | -439478663764161372227110707051 |
| 6 | 41935707966184055586517602985 | 41569746387628037138083893355 |
| 7 | 432693482352852890222119088259 | 432415141003252741731390720657 |
| 8 | -8676933580742120063959393867 | -8289692715129507266093317506 |
| 9 | -384835666502363356989628197262 | -384544912938792198310118296582 |
| 10 | -16574085723055085592071763104 | -17000446368357596449837590628 |
| 11 | 323854624845426909525323908914 | 323589347196732695623407527560 |
| 12 | 33138725277255534812086978399 | 33550145561579707799790249802 |
| 13 | -261389723893828578835490481427 | -261157968646830599846367779937 |
| 14 | -41661014240437816113422109207 | -41975357709906780066498836868 |
| 15 | 203240420217487323620876188871 | 203041561458206128646377397272 |
| 16 | 43665864497153114448948592610 | 43822231250314449177473993412 |
| 17 | -152545099193951770320114565353 | -152381793935618876220429826742 |
| 18 | -41066940650075894410322671587 | -41044853215922065204302180736 |
| 19 | 110681907391650461340245933697 | 110560183940319448840653702513 |
| 20 | 35745929876184122906584010546 | 35561644150924952426354525884 |
| 21 | -77732486293264512609812957174 | -77657458307326969206746109945 |
| 22 | -29273132732926311215088696330 | -28966695652075148615836347758 |
| 23 | 52906685391937793429216267291 | 52879048741114835709380073068 |
| 24 | 22781192856858080854028003619 | 22402359897490624458744076774 |
| 25 | -34939651159382112567685353838 | -34954608931705281180967988686 |
| 26 | -16962621443956831531996553608 | -16559391942489137865414813413 |
| 27 | 22414332768917337925042065140 | 22462647499221062872513328244 |
| 28 | 12144016666059297919234426033 | 11755229804990690713360799310 |
| 29 | -13983290092786207122353428218 | -14053460496282567590375268960 |
| 30 | -8391424693682364389624890254 | -8043480120841845214050064375 |
| 31 | 8492214330497567112176308820 | 8572774774815279853325803224 |
| 32 | 5613597257433156196674965095 | 5320495949254773332434153698 |
| 33 | -5025556861122017804740660400 | -5106826512439431766125526400 |
| 34 | -3644888507280008799782521902 | -3410386780908184106658184923 |
| 35 | 2900628671478223723515483872 | 2975638959983149863654225227 |
| 36 | 2302019521563794666890298481 | 2122696813894848848924054694 |
| 37 | -1634197900149715149535325290 | -1698847807905766150664432040 |
| 38 | -1416900231608991165822676536 | -1285216858276559215187410299 |
| 39 | 899384741769649655394604336 | 952052154677206801357127862 |
| 40 | 851344984209182448259827387 | 758140357603123076063058881 |
| 41 | -483836709405434150494155556 | -524718873861333919724494484 |
| 42 | -500108613824178122210958531 | -436331526579372853262514429 |
| 43 | 254568200796488354302571195 | 284979773184783614103847182 |
| 44 | 287615016305052346985232016 | 245317235252666854818334717 |
| 45 | -131053969485175140016777620 | -152828302779203109692649362 |
| 46 | -162141068817586691182267197 | -134891816022062867722535537 |
| 47 | 66033697285028913117552630 | 81090870248085131241386490 |
| 48 | 89704023490160284048965822 | 72618549349013942965168101 |
| 49 | -32569161166659376894569990 | -42653641424261835123552472 |
| 50 | -48756733283570098949641402 | -38311767258159683474937548 |
| 51 | 15723107679521126722305264 | 22280003252324015960231567 |
| 52 | 26061244655723246387872039 | 19825218043776353973914423 |
| 53 | -7426923785340447681087368 | -11574126666983203360211267 |
| 54 | -13711940888921399809057786 | -10070277910049202048275694 |
| 55 | 3430115283228913904340497 | 5986291315947561188236891 |
| 56 | 7107638769951609017029337 | 5024488849371863291011887 |
| 57 | -1547063987852619651286213 | -3084806102681662876669176 |
| 58 | -3632704807934728451450678 | -2463783293960739555974613 |
| 59 | 680076462616830157988852 | 1584230307713486236796065 |
| 60 | 1832090969545825066660417 | 1187784427470899734307253 |
| 61 | -290479198853798696170202 | -810737312271443136549242 |
| 62 | -912408944991979570797072 | -563085543657935322784394 |
| 63 | 119959327607351105927486 | 413262782976218223550907 |
| 64 | 449005696565633877890439 | 262468519426769283569001 |
| 65 | -47505930595116052108107 | -209687354022436220994917 |
| 66 | -218479209491098596484108 | -120243619348601052782915 |
| 67 | 17778755520994683855657 | 105822741263564226605643 |
| 68 | 105177606464943638541006 | 54093369239251346725944 |
| 69 | -6106206883316646656301 | -53075205216387245743041 |
| 70 | -50122644704257147950385 | -23859357261086757047177 |
| 71 | 1790671236066823441097 | 26434405911670118384240 |
| 72 | 23657524014050147905561 | 10292842766830956870133 |
| 73 | -337784621884881202476 | -13064906383131853960432 |
| 74 | -11064748190169973567109 | -4325925354846928494123 |
| 75 | -70601593094043242632 | 6403842922425450294601 |
| 76 | 5130373833514884449964 | 1760215150941976003404 |
| 77 | 135105436516125695234 | -3111424690434545690581 |
| 78 | -2359265123986887482380 | -686132625853645685046 |
| 79 | -107718478514480687128 | 1497937453966794731910 |
| 80 | 1076458390662398228868 | 251299561249342563127 |
| 81 | 69342844603110680862 | -714353682140645088858 |
| 82 | -487496209758736938621 | -82993238019164998072 |
| 83 | -40303643638106832330 | 337377590073693961486 |
| 84 | 219203984578636230033 | 22021974379499941746 |
| 85 | 22026496217354202425 | -157767928045514814913 |
| 86 | -97896749336094933086 | -2288467935635696213 |
| 87 | -11541534529296175800 | 73037165723389833992 |
| 88 | 43437075931711110662 | -2680842821242258503 |
| 89 | 5861959909902606402 | -33466512925368831670 |
| 90 | -19153421655413623861 | 2977685844435681628 |
| 91 | -2905558265842830412 | 15174724834177334312 |
| 92 | 8395342775177383594 | -2169637229439996291 |
| 93 | 1411858652130413705 | -6806892749886913818 |
| 94 | -3658828138601899013 | 1357764132240608006 |
| 95 | -674706900538774058 | 3019440766619353108 |
| 96 | 1585825428021628438 | -783067808856886271 |
| 97 | 317850115309770954 | -1323815390880531841 |
| 98 | -683707583708922462 | 428507441014606514 |
| 99 | -147873514928742105 | 573254411045195473 |
| 100 | 293273642544302638 | -225817540444016033 |
| 101 | 68034344484544897 | -244949908075143053 |
| 102 | -125182556491665801 | 115594600893189600 |
| 103 | -30990181265346469 | 103148857972518322 |
| 104 | 53181217045819584 | -57790425198196771 |
| 105 | 13988706216110341 | -42732123358421436 |
| 106 | -22489888724483739 | 28319845993266796 |
| 107 | -6262111658278328 | 17373944006548930 |
| 108 | 9468857097645759 | -13637838556046139 |
| 109 | 2781854699576071 | -6908694419634934 |
| 110 | -3969645583779347 | 6465683745622728 |
| 111 | -1227038975184017 | 2673092970574230 |
| 112 | 1657329497588114 | -3021904793497908 |
| 113 | 537650431435911 | -998246176924501 |
| 114 | -689167177678364 | 1393718517112991 |
| 115 | -234121078510678 | 354875879389647 |
| 116 | 285464035602226 | -634763670705146 |
| 117 | 101353670147828 | -116959555610766 |
| 118 | -117798256360344 | 285636555146735 |
| 119 | -43635357441380 | 33595940412222 |
| 120 | 48432154338152 | -127035128373204 |
| 121 | 18688063393235 | -6779096494364 |
| 122 | -19841771452029 | 55848989378569 |
| 123 | -7963988495656 | -541189029843 |
| 124 | 8100665643126 | -24271351546437 |
| 125 | 3377850892276 | 1763583842965 |
| 126 | -3296053295997 | 10425494783027 |
| 127 | -1426222883762 | -1424928479797 |
| 128 | 1336714171159 | -4424717616627 |
| 129 | 599593249405 | 898060797633 |
| 130 | -540367572988 | 1854540050924 |
| 131 | -251030511857 | -506193849715 |
| 132 | 217761029055 | -767040732637 |
| 133 | 104681046422 | 267231570845 |
| 134 | -87486940050 | 312727086480 |
| 135 | -43485658138 | -134974584969 |
| 136 | 35043616326 | -125494809936 |
| 137 | 17997722556 | 65980203829 |
| 138 | -13996073893 | 49463425326 |
| 139 | -7422132342 | -31431702580 |
| 140 | 5573948523 | -19091091668 |
| 141 | 3050041470 | 14655981648 |
| 142 | -2213635749 | 7183356514 |
| 143 | -1248914481 | -6707707886 |
| 144 | 876724612 | -2616760448 |
| 145 | 509443178 | 3018235699 |
| 146 | -346309248 | 912272426 |
| 147 | -206845403 | -1335762456 |
| 148 | 136441648 | -297943812 |
| 149 | 83417264 | 580587228 |
| 150 | -53625271 | 87007537 |
| 151 | -33231093 | -246530526 |
| 152 | 21029274 | -19782218 |
| 153 | 12891732 | 100790206 |
| 154 | -8228334 | 1098790 |
| 155 | -4681804 | -38110819 |
| 156 | 3191535 | 2446886 |
| 157 | 1408879 | 11786631 |
| 158 | -1112794 | -1751013 |
| 159 | -245174 | -2083153 |
| 160 | 232114 | 483079 |

The exact residual numerator is
S_j=calA_j*(1+z^2)^10-(1+z^2)^10 R_j'-
    (1+z^2)^2[ (1+z^2)qpoly_j'-14z qpoly_j ]R_j/beta_j.
It has S_j=Lambda_j^(-1) sum_(n=0)^179 s_(j,n) T_n(z), where
Lambda_+=65536000000000000000000000000000000000 and Lambda_-=1638400000000000000000000000000000000000.

| n | s_(+,n) | s_(-,n) |
|---:|---:|---:|
| 0 | 4435866723967570 | 990363448648077386 |
| 1 | -19443371612852 | -699710432200720 |
| 2 | -8742121855973376 | -1977922508281668477 |
| 3 | -19345887264856 | -705080880833600 |
| 4 | 8871601364040071 | 1980726435233915519 |
| 5 | -19280055064848 | -710110581863800 |
| 6 | -8742113112616650 | -1977922072525966464 |
| 7 | -19200609218368 | -710815312141076 |
| 8 | 8871818387937783 | 1980728842228652717 |
| 9 | -18989277213088 | -707796058809232 |
| 10 | -8741802234736299 | -1977916889373095641 |
| 11 | -18760967318914 | -703779168100374 |
| 12 | 8872234248120245 | 1980738071172747760 |
| 13 | -18716143137580 | -699921855304230 |
| 14 | -8741192653478235 | -1977904327161350942 |
| 15 | -18846601346766 | -695861712864976 |
| 16 | 8873084940107878 | 1980748771461630965 |
| 17 | -19022675351526 | -692620869761960 |
| 18 | -8740105319156207 | -1977902311208733871 |
| 19 | -19181062647552 | -691390192359554 |
| 20 | 8874261478817853 | 1980740945963357569 |
| 21 | -19339192443662 | -692045040188514 |
| 22 | -8739175608776212 | -1977912149209890854 |
| 23 | -19420619499662 | -692984855931882 |
| 24 | 8874584036410285 | 1980738208859562984 |
| 25 | -19160387942476 | -692738616508186 |
| 26 | -8739610379802235 | -1977906110208226380 |
| 27 | -18428285498024 | -691972766236608 |
| 28 | 8873527252906761 | 1980753061814268127 |
| 29 | -17453134431808 | -695558679334520 |
| 30 | -8740855895293660 | -1977878126950925871 |
| 31 | -16701296387216 | -709498461634942 |
| 32 | 8872745501305980 | 1980794138687266729 |
| 33 | -16626005601088 | -732779521209582 |
| 34 | -8740822653702645 | -1977834239572371254 |
| 35 | -17316727598988 | -756870365309820 |
| 36 | 8873158618185984 | 1980828228083852957 |
| 37 | -18428837013822 | -772482808713108 |
| 38 | -8740954323509380 | -1977814318665301019 |
| 39 | -19564554582668 | -775998774890856 |
| 40 | 8871997246801653 | 1980838273300867880 |
| 41 | -20624839094378 | -771926734466368 |
| 42 | -8742591614474655 | -1977810742748992794 |
| 43 | -21764452858676 | -769350161102742 |
| 44 | 8870894167993039 | 1980836512804391826 |
| 45 | -22969673174168 | -774882686420526 |
| 46 | -8742857524131451 | -1977811473605315057 |
| 47 | -23909832254056 | -789559447867190 |
| 48 | 8870903649740842 | 1980843817912538804 |
| 49 | -24314166478402 | -812408840479058 |
| 50 | -8742980926002903 | -1977799470691509691 |
| 51 | -24436074745176 | -841653529459228 |
| 52 | 8870857927010760 | 1980845773561702570 |
| 53 | -24870688927920 | -873726873340828 |
| 54 | -8742792460845087 | -1977822501400225465 |
| 55 | -25938408666380 | -900779415675492 |
| 56 | 8871178246882497 | 1980799080136186394 |
| 57 | -27467075446734 | -915213220021376 |
| 58 | -8742265675292544 | -1977875594384644432 |
| 59 | -29026828784524 | -918030891484842 |
| 60 | 8871723902269309 | 1980753016274197588 |
| 61 | -30094526862066 | -915537531182890 |
| 62 | -8742666749845477 | -1977910111793498058 |
| 63 | -30343782405396 | -911540723849526 |
| 64 | 8869442814629834 | 1980737145578523274 |
| 65 | -29992614505868 | -901375222404886 |
| 66 | -8746676564745547 | -1977899768153345363 |
| 67 | -29494026069846 | -880085979658990 |
| 68 | 8864964976546942 | 1980770834213412866 |
| 69 | -28907631653388 | -856143343066734 |
| 70 | -8750163027829641 | -1977858602155431572 |
| 71 | -28102951709860 | -844571682245212 |
| 72 | 8863025861655159 | 1980801060086643792 |
| 73 | -27108309307948 | -851274566199104 |
| 74 | -8751136676408333 | -1977844791895608076 |
| 75 | -26188314326808 | -868329474096834 |
| 76 | 8862359580859120 | 1980809321008376432 |
| 77 | -25728403492414 | -883411860655050 |
| 78 | -8751167119744698 | -1977827081503915080 |
| 79 | -25660011404582 | -883461957431706 |
| 80 | 8863630632770770 | 1980836935746930943 |
| 81 | -25315813441336 | -862026214267702 |
| 82 | -8749033042079921 | -1977809771195433555 |
| 83 | -24337210174724 | -825359374799148 |
| 84 | 8865225499749027 | 1980821721156423156 |
| 85 | -23118238699760 | -780644555940084 |
| 86 | -8748946337513449 | -1977854852491604850 |
| 87 | -22209622103848 | -732592382049360 |
| 88 | 8863641254702629 | 1980772129630586919 |
| 89 | -21828127174206 | -687302731696984 |
| 90 | -8752476997024290 | -1977888626201190284 |
| 91 | -21836888313998 | -644361642758162 |
| 92 | 8857792867853085 | 1980760984115468336 |
| 93 | -22243524934532 | -599281519206546 |
| 94 | -8760192052437139 | -1977878583651152131 |
| 95 | -23049252841622 | -556403915780306 |
| 96 | 8849244673940247 | 1980779889028954779 |
| 97 | -23925440955146 | -531601828538278 |
| 98 | -8768723633895887 | -1977871252349565067 |
| 99 | -24535690000894 | -542781076093442 |
| 100 | 8841584437470944 | 1980757550072130277 |
| 101 | -24983891792216 | -590878602372314 |
| 102 | -8774266052375996 | -1977929830492194616 |
| 103 | -25409683964872 | -653086176999106 |
| 104 | 8839293302107330 | 1980667898312365940 |
| 105 | -25388828778790 | -692250900142234 |
| 106 | -8773270516228994 | -1978042906228443262 |
| 107 | -24425345223216 | -683020834195300 |
| 108 | 8842127369326630 | 1980541589370477815 |
| 109 | -22881691180166 | -635927446860260 |
| 110 | -8770588226034924 | -1978164617977392191 |
| 111 | -21555407767608 | -581041815880334 |
| 112 | 8843790093709468 | 1980437890127264830 |
| 113 | -20745555666778 | -527148302272054 |
| 114 | -8768968324635954 | -1978250338176645503 |
| 115 | -20410567296286 | -456169972127356 |
| 116 | 8846623206244329 | 1980361407000281197 |
| 117 | -20569043581488 | -365335271267116 |
| 118 | -8765399227627917 | -1978334413447505168 |
| 119 | -20946837082128 | -284723210887956 |
| 120 | 8849390036211067 | 1980247888610385766 |
| 121 | -20837131843000 | -249269467679992 |
| 122 | -8764018875359839 | -1978492768371241716 |
| 123 | -19667208076100 | -264259639530052 |
| 124 | 8849574821125946 | 1980050628837302557 |
| 125 | -17709861961594 | -300320889877516 |
| 126 | -8765455457570666 | -1978696408977218046 |
| 127 | -16019542702928 | -329455653668994 |
| 128 | 8845709517284719 | 1979892949053762241 |
| 129 | -15467068832834 | -354194065856670 |
| 130 | -8771641160194750 | -1978755489046617495 |
| 131 | -15708700058668 | -388558560157586 |
| 132 | 8838598372713987 | 1979944287916981175 |
| 133 | -15719804523386 | -436035684430386 |
| 134 | -8777976491426345 | -1978635125543990213 |
| 135 | -14832236796590 | -488816608050450 |
| 136 | 8833634972897414 | 1980088876287694672 |
| 137 | -12735595029634 | -536515075552942 |
| 138 | -8782183597290151 | -1978483568528797616 |
| 139 | -9967151925144 | -571582554933310 |
| 140 | 8830221497417792 | 1980217086186599604 |
| 141 | -7705522562518 | -597362692831854 |
| 142 | -8783650460003378 | -1978445251854269081 |
| 143 | -6244666797034 | -612660956637144 |
| 144 | 8830525711333761 | 1980065750158483712 |
| 145 | 1151166628512 | -277416354184288 |
| 146 | -8790051465583322 | -1980182761585177881 |
| 147 | 103331735848442 | 5356797952041096 |
| 148 | 8723242712059116 | 1957014201068357732 |
| 149 | 1052271451040328 | 59582718079935968 |
| 150 | -9789276027033469 | -2193828508773954858 |
| 151 | 6818547846828202 | 400610816599431948 |
| 152 | 2629619196708860 | 649006092103307097 |
| 153 | 29405132320714586 | 1804640717615525296 |
| 154 | -33757827846073140 | -7354733113156342586 |
| 155 | 81645486484142964 | 5259971487995402084 |
| 156 | -53006803957552067 | -11344219666634415225 |
| 157 | 130419520427272408 | 8815807876304533340 |
| 158 | -85869101472811581 | -18678211739027821589 |
| 159 | 76442295916100124 | 5575014137773991916 |
| 160 | 4405879413008236 | 989729894926584481 |
| 161 | -76446560732439542 | -5575239598240023196 |
| 162 | 77068029172426620 | 16699046762194331981 |
| 163 | -130423823466401404 | -8816075339290575430 |
| 164 | 61822151371522260 | 13323761763600414079 |
| 165 | -81649631358730426 | -5260326376529667350 |
| 166 | 24963043417477512 | 5375696408908804556 |
| 167 | -29408988426226960 | -1805112996513960898 |
| 168 | 6193266987148819 | 1330689651802332271 |
| 169 | -6822586164145790 | -401199027742139674 |
| 170 | 1001980667219930 | 214973770397465502 |
| 171 | -1057072564324476 | -60249619211589626 |
| 172 | 106111540179411 | 22886760609207347 |
| 173 | -108885078366090 | -6045335479564106 |
| 174 | 7105934050715 | 1547136847500155 |
| 175 | -7172134386260 | -387042183602490 |
| 176 | 274830092335 | 59852998744160 |
| 177 | -274883064500 | -14543973407530 |
| 178 | 4640719250 | 1022989671875 |
| 179 | -4642280000 | -241539500000 |

The following intermediate sums group sixteen successive indices, with the last group shortened.

| indices | sum abs(s_+) | sum abs(s_-) |
|---|---:|---:|
| 0--15 | 66171333493047501 | 14849855670627592914 |
| 16--31 | 70603911565473017 | 15840138495158552787 |
| 32--47 | 70617226572282631 | 15840711777968339708 |
| 48--63 | 70671861090206017 | 15841738257179996242 |
| 64--79 | 70680118884889988 | 15841517258681014971 |
| 80--95 | 70644877361814336 | 15840311576525288466 |
| 96--111 | 70652204191043860 | 15839666122512605215 |
| 112--127 | 70610125790695488 | 15837648425955155819 |
| 128--143 | 70561996815754344 | 15838448360617162439 |
| 144--159 | 537284185737730882 | 68058523801182906616 |
| 160--175 | 501492288428054451 | 59882967484477763142 |
| 176--179 | 558996156085 | 75661501323565 |

sum abs(s_+)=1669990688927148600 < Lambda_+/10^18.
sum abs(s_-)=269511602892387701884 < Lambda_-/10^18.

| indices | sum r_+ | sum (-1)^n r_+ | sum r_- | sum (-1)^n r_- |
|---|---:|---:|---:|---:|
| 0--15 | 65660450645096981657885524142 | -109876208098339935394285041836 | 65445077710395131882944921838 | -109907915252224662735626838604 |
| 16--31 | -66062502480768228231523508606 | 103348271231994657395047950664 | -65645622543070547046316298186 | 103499710887855586798976276382 |
| 32--47 | 176508229147469281355191980 | 6484568486813372478268605646 | -9636364673276466441558723 | 6369283113111742605259472327 |
| 48--63 | 35810840574230736707029003 | 79571579345694778772132351 | 19387602816568636674262688 | 75106650511042362450596142 |
| 64--79 | 266521623390281472398332 | 335369043346978414207644 | 40719949232641902786644 | 318279874754168455531798 |
| 80--95 | 782507301107788849370 | 696071869010362267782 | -296261294863499320933 | 671310894063571011789 |
| 96--111 | 1322701644082996414 | 890097296318093726 | -1423381852147353885 | 420529769330434733 |
| 112--127 | 1543146462922658 | 795299725847110 | -2796060930595810 | -1328629844806936 |
| 128--143 | 1373163385418 | 528893699348 | -2545809622819 | -3679051040429 |
| 144--159 | 990269001 | 265953843 | 155500958 | -4022324662 |
| 160--160 | 232114 | 232114 | 483079 | 483079 |

R_+(1)=-189465460494609001614710174/10^30; R_+(-1)=36539265819898371783948392/10^30.
R_-(1)=-190753172270365673466795149/10^30; R_-(-1)=36504350858554719498795619/10^30.

### Rational exponential and endpoint arithmetic

In the next table f_(x,n)=floor(10^16 x^n/n!) for x=1001/500 or x=2.
Each row means f_(x,n) <= 10^16 x^n/n! < f_(x,n)+1, except that
equality on the left is permitted. These are integer cross-multiplication inequalities.

| n | f_(1001/500,n) | f_(2,n) |
|---:|---:|---:|
| 0 | 10000000000000000 | 10000000000000000 |
| 1 | 20020000000000000 | 20000000000000000 |
| 2 | 20040020000000000 | 20000000000000000 |
| 3 | 13373373346666666 | 13333333333333333 |
| 4 | 6693373360006666 | 6666666666666666 |
| 5 | 2680026693346669 | 2666666666666666 |
| 6 | 894235573346672 | 888888888888888 |
| 7 | 255751373977148 | 253968253968253 |
| 8 | 64001781337781 | 63492063492063 |
| 9 | 14236840693137 | 14109347442680 |
| 10 | 2850215506766 | 2821869488536 |
| 11 | 518739222231 | 513067179733 |
| 12 | 86542993575 | 85511196622 |
| 13 | 13327621010 | 13155568711 |
| 14 | 1905849804 | 1879366958 |
| 15 | 254367420 | 250582261 |
| 16 | 31827723 | 31322782 |
| 17 | 3748182 | 3685033 |
| 18 | 416881 | 409448 |
| 19 | 43926 | 43099 |
| 20 | 4397 | 4309 |

For x=1001/500: sum f=74038489990976654, and
74038489990*10^6 <= 74038489990976654 < 74038489990977675 < 74038489991*10^6.
Hence 74038489990/10^10 < exp(x) < 74038489991/10^10.

For x=2: sum f=73890560989306041, and
73890560989*10^6 <= 73890560989306041 < 73890560989307062 < 73890560990*10^6.
Hence 73890560989/10^10 < exp(x) < 73890560990/10^10.

Write c_+=189465460494609001614710174, b_+=36539265819898371783948392, c_-=190753172270365673466795149, b_-=36504350858554719498795619.
Set E_2002=exp(1001/500), E_2=exp(2). Their lower and upper bounds are
E_(2002,lo), E_(2002,hi), E_(2,lo), E_(2,hi), respectively, as just displayed.
The endpoint difference E is (-c_+/E_2002-b_+E_2002+c_-/E_2+b_-E_2)/10^30.
The rational lower and upper bounds are
E_lo=(-c_+/E_(2002,lo)-b_+E_(2002,hi)+c_-/E_(2,hi)+b_-E_(2,lo))/10^30 = -313477007658321915052267158102195654684197156112904181/547074556021359949010000000000000000000000000000000000000000,
E_hi=(-c_+/E_(2002,hi)-b_+E_(2002,lo)+c_-/E_(2,lo)+b_-E_(2,hi))/10^30 = -3134770032820610535480846307908658825153778478721950373/5470745560213451561099000000000000000000000000000000000000000.
Their exact positive margins are
E_lo+57300605/10^14 = 22742981264958154352397804345315802843887095819/547074556021359949010000000000000000000000000000000000000000,
-57300595/10^14-E_hi = 275882219520934330768858658825153778478721950373/5470745560213451561099000000000000000000000000000000000000000.


