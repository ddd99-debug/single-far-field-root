# max2 continuation round — complete SAME459d compact-weight theorem

Native gate dispatched: 2026-10-21 17:49:40 UTC.
Status at preparation: verdict pending. This is a staging report, not a
claim of native acceptance. Final report will be written in
worker_report/max2/<UTC timestamp>.md after the full verdict/readback.

## Work and exact scope

The entire frozen GM aeb2011742690b84 manuscript was independently
adopted and published as GM 7b162d272d9b388a. The sole native submission
contains the complete compact theorem: the uniform continuous quotient
criterion, the fixed-small-delta positive bound on the same sequence,
and the permitted-delta negative witness with actual matrix consequence.
The source_id is bound to that actual full adoption, not the author's
earlier finding.

The positive sufficient range is 0<delta<=epsilon/40000,
epsilon=1/1000. For every finite S>0 the same sequence eventually has
DeltaP>=c_S k^2 L sigma I_2 simultaneously for 0<sigma<=S and all unit a,
with c_S=21pi epsilon exp(-4S)/25600. Delta and the complete root sequence
are fixed before S. The convergence of D_K/sigma is uniform on
[0,S] times S^1, with its exact continuous value at zero.

The allowed fixed delta=9/100000 has sigma_0=sqrt(226),
a_0=(15d-e)/sqrt(226) and the complete signed enclosure
-574/10^9<sigma_0 DeltaJ<-572/10^9. It yields
DeltaP<=-k^2 L I_2/20000000 for every sufficiently large selected K
on every 459d sequence at this delta. Thus the overbroad whole-delta
compact assertion fails at S=16. Four zero rows are retained throughout.

Neither clause assumes or supplies equal complete far fields. This is
not a counterexample to PROBLEM. No all-weight theorem or general
uniqueness result is obtained. The interval between the sufficient
positive range and the specified negative witness is not classified.

## Recorded evidence and provenance

- Original complete author candidate: GM aeb2011742690b84.
- Full independent adoption and native source_id: GM 7b162d272d9b388a.
- Direct native predecessors: 459d8bd60c5aab79 and 0535d8ff0f63926f.
- f6548348a72fbee7 is their already verified ancestor; its full statement
  was read to check zero-row/full-source scope, not resubmitted.
- Advisory static audit: literature/notes/compact_same_sequence_full_audit.md.
  Its lack of native/API readback is not presented as acceptance.
- Complete local adoption: workers/max2/drafts/W16_compact_adoption.md.
- Complete local audit: workers/max2/drafts/W16_adoption_audit.md.
- Exact certificate: computation/max3_compact_rational_certificate.py.
  The script is byte-identical to the source and submitted appendices.
  It was not replayed this round. No mathematical computation was run.

Frozen source SHA256:
9d9ba38077fede500729a4cc97eaf9b593dbe1ec1925159a6d2fe0b0c8e6695d.
Adopted statement/proof document SHA256:
93e8222588c5506d7f85f23e5029b2217a06f61d2c6d827173caa95986577c0d.
Local JSON payload before adding source_id SHA256:
07a900571071adb01b21cda97b2546943b5655222a104ad1ee8b9addc71bbcdd.
Exact certificate SHA256:
58c24b95415d8847914d05b994c2f578e53192997e8e65ff800906a5a277594e.

All mathematical clauses, support curves, tensor formulas, exact
integer endpoints, actual-source consumers and the whole certificate
were retained. The adoption changes only explicit definitions,
quantifier/zero-extension wording and stale author/gate-status prose.
The complete edit and independent reasoning ledger is reproduced below.

## Route judgment and recommendation

Route worth continuing: yes.
The fixed-small-delta theorem provides genuine compact-regime progress
for one once-selected physical sequence and corrects the allowed-delta
scope. The next mathematical question is comparison on weight ranges
growing with K, including the required full-direction source control;
forall S exists K_S cannot be exchanged for one all-weight actual member.
Preserve accepted sharp-action fact 16c7be934476f547 without resubmission,
and keep other assigned source/pole/endpoint questions separate.

The worker is to finish readback, write the final timestamped report,
explicitly RELEASE this sole native turn, and end naturally. No
autonomous successor or extra submission is authorized outside repairs
to this coherent theorem.

## Complete independent adoption audit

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


## Complete submitted statement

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


## Complete submitted proof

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

The resulting total interval for the sum in (19), outer minus inner,
has the following integer endpoints over the common denominator 2^256:

    lower = -66349562655016870159960659572863081332231284136172755280932823897101325,
    upper = -66349562655016870159960659572863081332213695407632539520557432057933790.

Multiplication by 10^12 and comparison with integer multiples of 2^256
give the simpler enclosure

    -573007/10^12 <= sum_l integral_cell(T_(+,l)-T_(-,l))
                              <= -573005/10^12.           (20)

The recurrences, outward-rounding rules, rational parameters, truncation
degree, cell count, and endpoint integers specify the finite check
itself. Its role is to enclose one integral, not to infer a universal
sign from sampled values. Combining (18) and (20) yields (D).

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

