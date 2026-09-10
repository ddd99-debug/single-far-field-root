# Independent author-side audit of the complete explicit-source lower

This is a bounded mathematical CROSS-CHECK, not a fresh Rethlas verifier
result, acceptance label, or certification of the original physical problem.

## Result and exact qualification

I found no fatal contradiction in B17 after independently reconstructing
the all-shift cutoff estimate, the complete radial Borel bound, the maximal
normalization, and the actual remainder comparison. The detailed arguments
are in ELABORATIONS.md and form part of this audit; this conclusion is not
based on a leading-term diagnostic alone.

There is a real presentation issue in ADVERSE_CHECKS item 12: a fixed-order
Borel pole is generally NOT bounded near b. The explicit counterexample is
B(exp(bw))(b+iy)=1/(iy). The main H5 estimates can absorb every fixed pole,
and I traced the proof so that no needed bounded term has to use that false
reading. The text should distinguish the three types of finite objects
listed in E6, or say 'bounded by fixed inverse powers and absorbed by H5'.
I have not edited the native text or silently accepted the literal wording.

K12 and B8--B10 are compressed enough to merit the explicit elaborations
E1--E5 for subsequent fresh review. I classify them here as reconstructible
steps, not as a demonstrated unrepairable gap. A later verifier may assess
whether the original wording by itself sufficiently specifies them.

## Complete reviewed source and boundary

Read order was SOURCE_DEFINITION (c76032), PROOF_KERNELS (82dbdb),
PROOF_BOREL (2b4436), PROOF_TELESCOPES (1c0b99), with SOURCE_BINDINGS
(2c3a74), then the complete staged new/PROOF_NEW and new/SOURCE_AUDIT.
A combined response for the latter was truncated inside PROOF_NEW;
the full suffix from line 361 was actually retrieved in 0b48ff, overlapping
the earlier complete prefix, so the source definition/reduction text was
read in full. ADVERSE_CHECKS was read in cc2f30. Exact native and staged
bytes are snapshotted and bound in SOURCE_RECEIPT.json.

The target here is the EXPLICIT function defined by N9--N18/N21 and the
universal B19 error statement. The frozen SOURCE_DEFINITION matches the
complete defining formulas: high cutoffs 128/130/132, positive sign in
phi1's N e/(2s^2), all P/J neighbors, theta transport, the complete parity
commutator, both reflections and the full Q on S_l'. The remainder is
literal subtraction.

The older SOURCE_AUDIT has many further forced-solution and M02 inverse
references. I did not re-certify that inverse or every historical source
named by that context document. The explicit-source B17 theorem does not
require existence of the old recurrence solution. Applying its universal
B19 theorem to a specific actual solution still requires the corresponding
complete error identity and existence premises. No previous verifier
verdict or separate strong-angular/algebra theorem is a premise here.

## K1--K8: scalar calculus and complete integer Bessel symbol

The finite algebra uses the actual finite-cutoff representation. Polynomial
multiplication is integrated by parts at a larger cutoff; the residual
polynomial times exp(-nT1) is then controlled at T<T1. The entire Volterra
resolvent has the simplex factorial bound and the exact convolution
identity; multiplying the actual sequence by its truncated inverse proves
the reciprocal error. Thus no global Laplace transform of a rapidly
growing entire kernel is needed.

For K5, write a_nk=1/[k! product_(j=1..k)(n+1/2-j)] and nu=n+1/2.
For k>=1,
  a_(n+1),k/a_nk=(nu-k)/nu,
  a_(n-1),(k-1)/a_nk=k(nu-1).
Since 4/[(2n+1)(2n-1)]=1/[nu(nu-1)], these equations prove the exact
normalized Y recurrence coefficient by coefficient, including coefficients
after the half-integer denominator changes sign. Absolute convergence
follows from the term ratio tending to zero. The base n=0,1 series are
cos r and cos r+r sin r. They determine the original Y recurrence, not
a separate approximation to it.

For K6 and k>=floor(n/2), k+1>=n/2 and the nonzero half-integer factor
has modulus at least 1/2. Hence (k+1)|n-1/2-k|>=n/4 throughout the
integer crossing and beyond. The claimed ratio bound and geometric
majorant follow. Every retained positive denominator is at least n/2.
This proves the entire tail estimate, not just the pre-crossing tail.

The finite beta identity and the change t=exp(-s) give exactly
k_B=u exp(s/2)Phi1(u(exp(s)-1)) and
k_J=-u exp(-3s/2)Phi1(-u(1-exp(-s))). Their entire character and
all-fixed-cutoff remainder follow from the stated factorial bounds.
The beta power and dt Jacobian are consistent. Fixed low eigenvalues
are retained separately; they do not require division by y_l(b).
The inner divisors are nonzero by the stated low-mode signs and
the positive ratio induction.

## K9--K17: complete shifts and all actual coefficient scales

E1 supplies an explicit common estimate
  sum_s |a_s| integral_0^infinity exp(-nv/2)(|G_s|+|H_s|)dv<=C
for n above one fixed threshold. The angular weights carry 1/s!;
the parity weights use a geometric series once n is sufficiently
large. Pulling exp(-nU/2) from the FULL region u+v>U closes the
entire convolution remainder, for U>2T. This handles every shift,
all finite-degree polynomial losses, and one entire output kernel
for every T. It repairs no denominator identity and introduces no
extra input hypothesis.

The application scales also check out. The two comparison scales are
gamma_r and c gamma_r. Multiplication by the two eta scales and
the fixed shifts produces exactly the three radiation scales
b^4/r, c b^4/r and c^2 b^4/r. For sigma_r U, the scales r^2 gamma_r
and r^2 c gamma_r lie in that same set at r=a,b. The plane term
j_r sigma_r also has one of those scales. The lambda difference
is the actual H(lambda V)-lambda H(V), and neither sigma term
has been dropped. The exact Taylor conversion K15 and gamma
normalization K16 retain all shells, derivatives and finite heads.

## B1--B6: sectorial core and parameter endpoint estimates

The double-beta core has the correct coefficient 1/[2sqrt(pi)]
and power lambda^(-3/2). The I0 local Gaussian estimate is uniform
on a closed right-half-plane sector, and its two endpoint moments
in B2 give one further factor lambda^(-1). Euler differentiation
then gives lambda^d, with its error differentiated on slightly
larger sectors after normalizing out the exponential.

For the actual scalar error choose one sufficiently large fixed cutoff
so exp(-T/2) is below the sector's minimum cosine. This makes the error
exponentially smaller than the endpoint value; formal inverse powers
alone would not justify that step.

E3 proves the carrier-loss inequality by differentiating the exact
real part. Its local integration width is y^(3/2). Remote parameter
parts use the actual B2 phase bound or the separately controlled
scalar cutoff error, not an invalid near-sector estimate at the
negative axis. All parameter constants are on fixed compact intervals;
no uniformity for a cutoff tending to infinity is required.

## B7--B10: every spectral j and the lower endpoint u=0

E2 identifies the polynomial formula with the actual entire spectral
action, not merely a newly defined continuous operator. The full
j sum has the Cauchy bound j/4^j on compact sets.

E4 treats u<=1/2 with ONE absolutely convergent real Laplace integral
for the whole derivative, bounded by C A0^(2j). The finite subtraction
is not separated near u=0. On u>=1/2 and fixed positive t intervals,
both the polynomial subtraction and its prefactor have geometric-j
bounds. The full factorial-j majorant then sums before the endpoint
integration. The analytic extension need only be on the right-hand
exterior intersection stated in E4; it includes b+iy. It is not
necessary to claim the real-Laplace bound on an entire exterior disk.

E5 retains all Q eigenvalues, the essential exp(s) factor, and the
all-j divided-difference estimate. The true spectral cutoff error has
strictly smaller output type. The other integral terms are estimated
on whole compact parameter rectangles. This proves the needed
O(y^(3/2)H_(d,k))+O(1) Q-minus-dilation bound on the actual blocks.

## B11--B17: both-radius surviving coefficient and complete R1

E7 independently computes
  h_r=pi a^4/[b^2 r^3(1-c)^2]
and recovers the degree-five cancellation and the nonzero degree-four
coefficient h*kappa. The first two b-commutator terms combine to the
exact 1/n coefficient 2/(cb); the inner term contributes alpha^(-3)/A_a
and cannot be dropped. All other terms in the source ratios are bounded
at the required relative order before the angular conversion.

The comparison subtraction leaves constant polynomial parts, so E_b
and Q E_a are O(H5). The inner leading block has radiation degree four
and one w factor; Q-minus-dilation gives O(y^(1/2)H5). These include
the full radial and scalar remainders, not an assumed E7 assignment
for R1. The main Borel term is H5/y, making that complete remainder
relatively O(y). The leading derivative has the native positive
delta^(-2)lambda^(7/2) factor; no sign or half-power mismatch was found.

## B18--B19 and physical limits

The exterior path |b+iy|>b is correct. The complete admitted error
sum gives log max(1,|BE|)=O(y^(-1/3)), whereas the proposed full
source lower has positive constant times y^(-1/2). The comparison
is therefore on the full error, not its first term. A negative
polynomial exponent in an input envelope can simply be enlarged
to a nonnegative integer before using the geometric-moment bound.

The coefficient limsup/exponential-type equivalence is justified
by Cauchy and the reverse exponential-series estimate. Even-degree
conclusions for an even actual error follow directly; the universal
type statement itself need not assume E even.

This does not prove uniqueness for all admissible obstacles or
supply an equal-farfield counterpair. It only bears on the designated
explicit auxiliary source and any error satisfying the stated bound.

## Exact finite diagnostics and current status

One independent exact-check run e06a5a exited 0:
820 Y recurrence identities, 640 K11 cancellations, 294 B7
barycentric/Beta comparisons, 360 B12 subleading identities, and
6 B13 scale constants; total 2120. Complete code and the actual
JSON output are retained. These tests are finite algebra diagnostics,
not certificates for analytic tails or B17.

No native model, verifier, helper or publication action was invoked.
No native or public file was changed. All known qualifications,
the fixed-pole counterexample, and the small author-draft domain
precision correction are preserved. Fresh verification remains
a separate task.

