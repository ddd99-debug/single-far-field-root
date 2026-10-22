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
