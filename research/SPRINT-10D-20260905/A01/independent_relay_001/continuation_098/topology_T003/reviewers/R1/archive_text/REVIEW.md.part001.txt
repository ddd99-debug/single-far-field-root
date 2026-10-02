# R1 independent nonauthor reconstruction of submission01_equator

Terminal verdict: **PROVED**.

This verdict concerns only the complete literal K=40 theorem in the frozen
packet, including its geometric and physical corollaries. It is a mathematical
review with exact executable interval evidence and the standard PDE
dependencies stated below. It is not a verifier-service result, formal proof,
root acceptance, canonical claim promotion, or a theorem about general CB/SC
pairs. No service request was issued.

First unsupported mathematical implication: **none found** in this exact object.
No reviewer-added carrying lemma is needed to make the submitted argument work.
The independent checker is additional validation evidence, not a replacement
for any missing author proof step.

## Object, identity and literal scope

- Statement SHA256: `ebf8dd7116e7ac5ecce9aa427ee119926694bab3d7f59caab5d7da31b43b985d`.
- Proof SHA256: `c84a02e4e9976f8f6cf9af3ce1a2ff9bfec1e04df90178ac65e1142142a8d981`.
- Certificate code SHA256: `bba3ec2e3a693a2a08e677e01343554c576df046f310c14f43c98bf555da7045`.
- Coverage code SHA256: `9eca9679886cc5e8d5d91033dda211782e3099f77150d7ca05f323c4e04b6bce`.
- Archived mathematical log SHA256: `d505e1dfe3af9695e56a9c7c46a3db392fbb979b4de67d0b0dfe8cd88bf72145`;
  exact length 1,101,447 bytes.

All 14 file entries in the supplied BINDING.json match their stated byte counts
and hashes. Both executable source files were copied byte-for-byte into the new
R1/reproduction01/code directory before execution; source and copy hashes are
bound separately in reproduction01/INPUT_BINDING.json. The old log was
reassembled by direct byte concatenation of part001 then part002, without an
inserted separator, and matches the required full hash.

The literal statement quantifies over every real k>0 and unit d, fixes the
coefficient-one plane exp(ik d.x), sets R=40/k, and uses the displayed full
spherical series. It asserts Re U_R(x)<0 whenever d.x=0 and 0<k|x|<40. It then
excludes every bounded open E containing 0 with closure compactly contained in
B_R and U_R=0 on its entire boundary, without requiring regularity,
star-shapedness or spherical symmetry. Finally, for smooth bounded such E with
connected exterior, it excludes equality of the complete sound-soft far-field
pattern for the same p and k with that of B_R. This is equality of complex
far-field patterns as functions of observation direction, not phaseless data
or equality at one observation angle.

The theorem statement embedded in PROOF.md section 7 equals STATEMENT.md after
discarding only surrounding whitespace. The submitted proof establishes all
of this literal content, with no change of hypotheses or field. Its numerical
conclusions are dimensionless at kR=40, so rescaling supplies every k>0.
The shorthand reference to the T003 inner wall is accepted only with the
explicit hypotheses in this packet; no inaccessible task file was used to
enlarge the conclusion. Literal mathematical statement and proved conclusion
are equivalent in scope. A proof text is not itself a proposition logically
equivalent to a statement; this assessment means there is no statement/proof
mismatch.

## Source normalization, regularity and all angular orders

I reconstructed the definitions from the given j_0,j_1,y_0,y_1 and order
recurrence. Differentiation gives f_l'=f_(l-1)-(l+1)f_l/t, with f_0'=-f_1,
and (t^2 f_l')'=[l(l+1)-t^2]f_l. The Wronskian has the orientation
j_l y_l'-j_l' y_l=t^-2. It is nonzero, so j_l and y_l cannot vanish
simultaneously at a positive real argument. In particular h_l(40) is never
zero. This is not an assumption of simple shell eigenvalues.

The j power series and finite outgoing h polynomial use precisely the stated
spherical conventions. In particular the highest inverse-power term of h_l
is -i(2l-1)!! t^(-l-1), with that sign for every l. The modulus formula has
coefficient

    s_m=(2m)!(l+m)!/[2^(2m)(m!)^2(l-m)!], 0<=m<=l.

I checked its independent derivation in section 6A: the squared-solution ODE
is H'''+3pH''+(p'+4q+2p^2)H'+(2q'+4pq)H=0. Substitution of p=2/t and
q=1-l(l+1)/t^2 yields exactly
s_(m+1)/s_m=(2m+1)(l-m)(l+m+1)/(2(m+1)). Thus every coefficient is
nonnegative and the final one is D_l^2. This justifies the global positive-real
bound |h_l(t)|>=D_l t^(-l-1), rather than an unquantified asymptotic.

For the other two bounds, the j-series denominator product is at least
(2l+3)^m, giving |j_l(t)|<=t^l exp[t^2/(2(2l+3))]/(2l+1)!!.
Reversing the h polynomial gives relative coefficient
2^j/j! times product_(q=0)^(j-1)(l-q)/(2l-q), which is at most 1/j!.
This gives |h_l(t)|<=D_l t^(-l-1)e^t. Combining these estimates at 40
and t bounds the scattered summand by a constant on a compact annulus times
(2l+1)40^(2l+1)/[(2l+1)!! t^(l+1)]. Its successive-order ratio tends
to zero. Polynomial losses from any fixed number of radial or angular
derivatives preserve summability. Angular derivatives can be taken in regular
sphere coordinates; no pole singularity of an angular coordinate is physical.
Therefore the series and every fixed derivative converge locally uniformly
on punctured space. No assertion of convergence uniformly down to t=0 is used.
The Helmholtz equation follows termwise, and constant-coefficient elliptic
regularity makes this solution real analytic there.

Rodrigues' integration by parts gives the Legendre coefficient
(2l+1)(it)^l/[2^(l+1)l!] times integral exp(it mu)(1-mu^2)^l dmu.
Integrating the even Taylor terms gives exactly (2l+1)i^l j_l(t).
The factorial majorant justifies all interchanges and the full plane
exp(it mu); the incident amplitude and phase are not adjusted.
Uniform convergence at t=40 makes the trace of the entire series zero.

For radiation, write each h_l=e^(it)t^-1 times its finite polynomial in 1/t.
For t>=t0>0 its absolute coefficient sum is bounded by the sum evaluated at
t0. The same factorial majorant, with polynomial factors for derivatives,
permits the full outgoing limit and the Sommerfeld condition uniformly in
direction. This avoids an unjustified interchange of the large-radius limit
with infinitely many angular modes. Only the scattered remainder is outgoing.
These facts plus exterior Dirichlet uniqueness identify the series outside
the original sphere with its actual sound-soft response.

## Exact equatorial sign and the complete infinite tail

With w_l=j_l(t)y_l(40)-j_l(40)y_l(t), direct division gives

    j_l(t)-j_l(40)h_l(t)/h_l(40)=i w_l(t)/h_l(40).

The real part of i/h_l(40) is y_l(40)/(j_l(40)^2+y_l(40)^2).
For l=2n, both i^(2n) and P_(2n)(0)/c_(2n) equal (-1)^n;
their signs cancel. Odd orders vanish. Consequently the exact real field is
sum_(l even) a_l w_l, with a_l=(2l+1)c_l y_l(40)/|h_l(40)|^2 and
c_(2n)=binom(2n,n)/4^n>0. There is no missing incident constant term:
l=0 and the complete plane expansion are already included.

Actual outward intervals, independently recomputed, establish the rational
inequalities

    -0.051 < y_40(40) < -0.050,
    -0.014 < y_41(40)-y_40(40) < -0.013,
     0.022 < j_40(40) < 0.023.

Set z_l=-y_l(40). These imply z_41>z_40>0. If z_l>z_(l-1)>0 with
l>=41, the recurrence gives z_(l+1)>[(2l+1)/40-1]z_l>z_l.
It follows for every integer l>=40 that y_l(40)<0, so every even a_l
in that range is strictly negative. There is no finite upper bound on l.

The Wronskian gives w_l(40)=0 and w_l'(40)=-1/1600, not the opposite
sign. Thus w_l is positive immediately to the left of 40. For l>=40,
l(l+1)-t^2>0 on (0,40). If another zero a>0 existed, integrating the
radial equation against w_l between a and 40, including the zero boundary
terms, would give

    integral t^2(w_l')^2 + integral [l(l+1)-t^2]w_l^2 = 0.

This forces the identically zero solution, contradicting its derivative at
40. Hence w_l>0 everywhere in (0,40). This argument is valid on each
finite interval [a,40] and does not impose a condition at the punctured center.
Every even summand with l>=42 is strictly negative. Absolute convergence
proved above legitimizes the tail sum; at least its l=42 term is strictly
negative. For S=sum_(l=0,2,...,40) a_l w_l, therefore Re U<S pointwise.
It is S that is an upper bound, not a substituted finite physical field.

## Finite coefficients and the center endpoint

All 21 a_l intervals were reproduced, not only the three sign tests. Low
coefficients have mixed signs; no argument falsely makes them all negative.
The independent intervals for every a_l fit inside the original intervals.
For example a_40 is between -168 and -167, and the exact interval for
d0=-(sum a_l)/40 is strictly between 0.7168 and 0.7169.

For 0<t<=0.1, the exponential bounds give |j_l(t)|<=2t^l/(2l+1)!!
and |h_l(t)|<=2D_l t^(-l-1). The low-mode bound follows from c_l<=1
and |j_l(40)/h_l(40)|<=1. It bounds each original complex radial summand's
real part and thus also a_l w_l, even when that quantity is negative.

The reversed h polynomial has constant coefficient 1 after extracting
-iD_l t^(-l-1). Its nonconstant coefficient sum and exp(it)-1 give
|h_l+iD_l t^(-l-1)|<=D_l t^(-l-1)(e^(2t)-1).
Since e^(2t)<=1/(1-2t)<=5/4, this gives -y_40(t)>=3D_40 t^-41/4.
Combining it with j_40(40)>0, y_40(40)<0 and the absolute j_40(t) bound
gives the submitted lower bound on w_40. Multiplication by a_40<0 reverses
the inequality, as required for an upper bound on S.

After multiplication by t^41, the positive terms have exponents l+41,
40-l (l<=38), and 81, while the negative leading constant is
-3|a_40|j_40(40)D_40/4. All exponents are positive. Thus this bound B(t)
is nondecreasing and B(t)<=B(0.1). The scale is t^41 S=t^40 V; confusing
it with t^41 V would be wrong, but the frozen proof and code do not do so.
The reproduced outward upper endpoint of B(0.1) is less than -10^59.
This proves S<0 arbitrarily close to 0; it does not assign a finite pole
order to the infinite field or interchange t->0 with its infinite sum.

## Whole-cell inequality and exact arithmetic audit

For g_l=t w_l, substitution yields g_l''=[l(l+1)/t^2-1]g_l.
On a cell [a,b], v=1+41/a satisfies
|l(l+1)/t^2-1|<=1+1640/a^2<v^2 for every l<=40.
Along a path in either direction from c, the upper derivative of
|g_l'|+v|g_l| is at most v times that norm. Gronwall, followed by
e^(vh)<=1/(1-vh) for vh<1, gives precisely

    |g_l(t)-g_l(c)| <= h[|g_l'(c)|+v|g_l(c)|]/(1-vh).

Taking absolute coefficient weights makes the printed inequality (12) a
whole-cell upper bound on V, regardless of cancellations in V(c). The bound
uses the actual path inside [a,b], not a larger hypothetical symmetric cell.

The original implementation uses S_*=10^100. I checked every primitive:
negative integer division is corrected from truncation to floor; ceiling is
the negated floor of the negative numerator; multiplication checks four
products; division checks all four endpoint quotients after excluding zero;
addition, subtraction, sign reversal and integer constants have correct
scaling. The absolute-value interval [0,max modulus] is wider than necessary
but valid. Repeated multiplication for powers is an enclosure even with
dependent repeated operands. Denominator intervals need not be algebraically
simplified: the code refuses any that might contain zero.

The original sin/cos sums include terms m=0 through 180. The first omitted
terms are computed by the correct next recurrence factors. After that point,
all absolute ratios are bounded by 1600/(361*362)<1/2, so twice a bound on
the first omitted term encloses the entire tail. The recurrence intervals
retain rounding and dependency overestimates even during severe cancellation.
Forward j recurrence is poorly conditioned at some points, but mathematical
inclusion, not numerical conditioning, is what is needed. All conversions of
Number products to BigInt are of small exact integers; no floating-point
special function or rounded floating constant enters acceptance.

The code uses c=floor((lo+hi)/2) on the integer grid and
h=max(c-lo,hi-c). This covers odd widths as well. Exact decimal 0.1 and
39.99 are representable on this grid, so the initial interval endpoints
have no rounding gap. Splitting into [lo,c] and [c,hi] preserves coverage.
All 1,221 logged cells are consecutively ordered with exact common endpoints
and strictly positive widths; center/radius contain each whole cell. Their
union is exactly [1/10,3999/100]. The recorded upper equals center_upper
plus variation_bound in exact scaled integers, with nonnegative variation
and strictly negative upper on every cell. Depth is at most 18; 2,441 visits
equals 2*1,221-1 for the complete binary subdivision. Reaching caps would
throw, not accept. The largest original upper is less than -1/10000.

The copied program and copied coverage checker returned exit 0. All 1,230
JSON rows of the fresh and original logs coincide after deleting only their
top-level utc fields. Their normalized SHA256 is
`95a8c1cee7c1e6cad7812f3e72f22cee6f7e816c56c5731bd2ba25f84fbd7415`.
The fresh full SHA256 is
`5047dd659d12d99fc6c9f7b993b8e1691715bd9de08d3dceaa592015d8fcc65b`.

To avoid accepting only an executable's claim, I also wrote and ran a separate
130-decimal directed interval calculation. It evaluates sine/cosine at x/64
using decreasing alternating series through order 100, bounds by the first
omitted term, then uses six exact double-angle identities. It computes j_l
directly from the entire power series through m=160 with twice-first-omitted
tail, rather than forward j recurrence. On 0<x<=40 the post-160 ratios are
less than 1/2, so this alternative is rigorous too. The y normalization and
order recurrence are retained as mathematical identities. All 21 coefficients,
three high-order inequalities, both endpoint bounds, and every accepted cell
were recomputed. It accepted all cells with largest upper strictly less than
-0.0001825 (cell 1113). The entire independent scalar intervals are inside
the original logged coefficient and endpoint intervals; every independent
center, variation and total upper is no greater than the original upper.
These 1,221 comparisons and 28 scalar inclusions are preserved. This is a
second exact-arithmetic validation, not agreement of sampled floating values.

## The original-wall endpoint

At 40, g_l=0 and g_l'=-1/40 exactly. On [39.99,40], with delta=0.01 and
v=1+41/39.99, v delta<1. The same norm bound gives
|g_l|<=delta/[40(1-v delta)]. Integrating g_l''=A_l g_l then gives
|g_l'(t)-g_l'(40)|<=delta^2 v^2/[40(1-v delta)]. The latter uses
|A_l|<v^2 and an interval of length at most delta; it does not omit a first
derivative or replace a quadratic error by an unproved estimate.

Summing weighted derivatives yields V'(t)>=d0-error. The outward lower bound
is greater than 0.684; the error upper bound is less than 0.032745.
Since V(40)=0, V(t)=-integral_t^40 V'(s)ds<0 for every 39.99<=t<40.
No assertion of strict negativity at t=40 itself is made. Together with the
center endpoint and exact cell cover, this establishes S<0 on all (0,40).
Combining with the signed tail establishes the first theorem assertion.

## Geometry, sources and the physical corollary

For an arbitrary bounded open E containing 0, choose any unit e perpendicular
to d. An initial ray interval belongs to E because 0 is interior. Compact
containment in B_R bounds its initial exit radius r_* strictly below R and
away from 0. Points on that initial interval approach r_*e from E. If r_*e
were interior, openness would extend the interval; hence r_*e belongs to
boundary(E). Its equatorial field has negative real part. Therefore U cannot
vanish on the entire boundary. Re-entry, overhangs, disconnection of E,
multiple ray intersections and lack of boundary regularity do not affect the
initial-exit argument. No global star-shapedness is used.

For the physical corollary, the following standard exact dependencies are
applied with their ordinary complex-valued, three-dimensional conventions:

1. Exterior Dirichlet uniqueness: for real k>0 and a smooth bounded obstacle,
   a homogeneous Helmholtz solution in the connected unbounded exterior,
   with zero Dirichlet trace and the outgoing Sommerfeld condition, is zero.
   The corresponding sound-soft scattering problem for a smooth incident
   Helmholtz field is well posed. This does not require absence of interior
   Dirichlet eigenvalues.
2. Rellich's lemma: an outgoing solution of (Delta+k^2)v=0 outside a ball
   with identically zero full far-field pattern vanishes outside that ball.
3. Unique continuation: a solution of the constant-coefficient Helmholtz
   equation on a connected open domain that vanishes on a nonempty open
   subset vanishes throughout that domain. Solutions are real analytic.
   Smooth boundary regularity supplies the Dirichlet trace used at the wall.

The alleged equal far fields are for the same fixed incident plane, so their
scattered difference is outgoing with zero far field outside the sphere.
Rellich sets it to zero there. Because 0 lies in E, the continued sphere field
has no singular point in the exterior of E. Both total fields solve the same
equation on that connected exterior, and unique continuation identifies
them everywhere in it. Smoothness of E and the exterior zero trace give
U=0 on every boundary point. The previous ray contradiction excludes this.
No evaluation of one physical field in its opponent's solid occurs: the
continuation is defined mathematically beforehand. Connected exterior is
essential to this particular propagation argument, and is present in the
literal physical corollary. The purely geometric no-zero-wall assertion
does not need that hypothesis.

## Source provenance and documentation findings to the lead

The allowed sources are four DLMF equation TeX extracts: 10.53.1,
10.49.6, 10.49.17 and 10.49.18 (paper_id DLMF-Ch10, no arXiv id).
Their content and byte hashes were checked. The h-polynomial coefficient
a_m appearing in the 10.49.6 extract is not defined in that extract alone;
the proof supplies its explicit factorial value and an induction from the
normalization. Thus no undefined imported coefficient is used. Likewise the
modulus identity is derived in the packet. The standard PDE results above
are named and used with valid assumptions; the packet does not supply their
full proofs or a bibliographic edition/theorem number. This is an explicit
standard-dependency/provenance limitation, not a false application. No public
retrieval was performed because the review read boundary is packet-only.

Three documentation observations do not invalidate the mathematics:

- PROOF.md refers to BYTE_BINDING.json; the actual allowed packet contains
  BINDING.json. The latter genuinely binds the stated files and was used.
- Each fenced JavaScript block has one extra terminal newline relative to
  its .cjs file. They are not byte-identical as fenced strings: lengths are
  6,558 versus 6,557, and 2,264 versus 2,263. Removing trailing whitespace
  makes them identical. The advertised code hashes correctly bind the
  actual .cjs files, which were the exact sources executed. No operational
  code difference was found.
- The prose calls the sources downloaded NIST pages and equation TeX;
  the frozen packet supplies equation TeX only. The page context and the
  cited historical repair ledger are not in the permitted packet and were
  not inspected. Historical repairs or labels supply no correctness premise.

These findings are reported to the lead by this review, without altering the
frozen proof or inputs. There is no requested mathematical repair and no
silently added carrying mathematics. All archive/review evidence remains
separate from any future author revision, which would need fresh byte binding.

## Reproduction, exposure and final runtime state

Read EXPOSURE.md for exact unavoidable ambient and packet-internal labels.
The requested role is NONAUTHOR R1, fork none, gpt-6-astra/ultra;
backend execution identity is UNKNOWN and was not falsely attested.
RH_MODE=RETHLAS_ONLY. No other reviewer report, author directory, memory
record, historical verdict, stage RESULT/RESUME or verifier output was read.
No nested agent, model helper, search service, verifier, Goal, Git, GitHub,
Device-B, service/configuration/account/database action or install was issued.
No memory was initialized, read or appended. All writes are inside R1.

The runtime is Node v24.21.0. The initial Python version probe returned
exit 1 without a version; Node was then used throughout. This failure is
recorded, not suppressed. The byte-identical source copies were executed with
an explicit fresh R1 output path, never with their historical default path.
No frozen file was modified. Existing files were not silently replaced.

To reproduce again, first create another new R1-owned directory, copy both
bound .cjs files byte-for-byte and recheck hashes; run Node on the certificate
copy with a previously nonexistent output path there, then run the checker
copy on that path. Both independent_check.cjs and the setup/runner are
also retained as reviewer source; their existing output paths must not be
reused because they intentionally use exclusive creation. A new replication
must select fresh owned output paths rather than deleting old evidence.

Returned requests: setup, copied certificate, copied coverage checker,
independent full arithmetic calculation and enclosure-comparison calculation
all returned exit 0. The sole yielded process was session 76433 for the
independent calculation; it was joined and returned exit 0. No owned author,
reviewer, helper, process or request is pending. No proof-verification service
request exists in this role. RUNTIME_STATUS.json gives the machine-readable
closeout state; BINDING.json, ARCHIVE_TEXT_MANIFEST.json and CHECKSUMS.sha256
bind the review and evidence. Deterministic text aliases preserve mathematical
outputs byte-for-byte in ordered parts smaller than 1,000,000 bytes.

The reviewer task is complete and safe to return to the lead. Root-owned
acceptance, any subsequent verification and archive operations remain separate.

The full original statement, including the complete displayed source series, is also preserved byte-for-byte in EXACT_STATEMENT.md under the statement hash above. No normalization or line-ending change was applied to that copy.
