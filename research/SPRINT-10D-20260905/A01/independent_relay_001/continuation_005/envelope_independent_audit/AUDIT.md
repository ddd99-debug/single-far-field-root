# Independent hostile audit: finite common exteriors and finite envelope

Contract `A_INDEPENDENT_RELAY_V1_20260908`; A only, configured Astra/ultra.
This review concerns the complete copied statement and proof, not a
native verdict and not completion of the original uniqueness Goal.

**Finding:** no substantive mathematical error or bearing proof gap was
found in conclusions (A), (B), and (C) as actually stated. In particular,
the proof does not identify fields on bounded common-exterior pockets,
does not assume an arbitrary nodal boundary is regular, and does not
claim that the finite envelope is an admissible smooth obstacle.
Mandatory corrections to the audited mathematical claims: none.

## Frozen inputs and review method

The lead-controlled files were hashed before reading and copied into
this directory. Source hashes before and after copying agree with the
copy hashes:

- `statement.md`: `957a2d0c7a61a029bf7c0cf8542e92ae5403085e2524f64ed67495192559b624`.
- `blueprint.md`: `36aceebf04bad536fcfb4547a0f67b726a512ca1352f9dedb0ba02e7cf35b588`.

`SNAPSHOT_BINDING.json` records the source location and time. All audit
arguments refer to these copies, so later lead revisions cannot silently
change the reviewed input. The originals were not edited. No native
verification, recursive worker, publication, or B operation was performed.

Both copied files were read in full. The only external paper mentioned
in the proof is explicitly diagnostic and not used as a premise; this
audit therefore does not recertify its literature summary. The bearing
mathematical steps are checked below from the displayed arguments.

## 1. Exterior matching and the uniform containing ball

For a pair of obstacles, the difference of their scattered fields is
outgoing in the complement of a sufficiently large ball. Each spherical
harmonic projection satisfies the displayed radial ODE. At fixed angular
degree the Sommerfeld condition selects the outgoing Hankel solution;
the zero far field forces its coefficient to vanish. Completeness then
gives equality outside that ball. Analytic continuation on the unbounded
connected component gives exactly `U_D=U_H` on `E(D,H)`.

No equality on another component follows or is used. The analytic
continuation invokes the constant-coefficient Helmholtz equation in an
open connected set, not analyticity of a smooth obstacle boundary.

The uniform radius argument is valid despite each competitor initially
having its own unknown size. Choose a with `closure(D0) subset B_a` and
`|u_D0^s|<1/2` for `|x|>=a`. If the farthest point q of a competitor H
has `rho=|q|>=a`, then q lies on its boundary and the whole ray
`{tq:t>1}` lies outside both closed obstacles and connects to infinity.
It therefore lies in the component on which equality has been proved.
The exterior trace of `U_H` tends to zero at q, whereas `U_D0` is
continuous there and has modulus greater than 1/2. Contradiction.

Taking any `R>a` supplies one strict containing margin for all members,
and every point with `|x|>=R` lies in every common unbounded exterior.
The argument retains the coefficient-one plane wave through `|p|=1`.
It also covers an empty reference obstacle if that interpretation is
allowed: then the scattered field is zero and the same argument applies.

## 2. Rough nodal domains: the H10 truncation is legitimate

Fix one reference D and a real nontrivial solution v smooth up to its
boundary, with zero trace. In each one-sided smooth boundary chart,
zero trace factors v by a local defining coordinate. Extending by zero
to the obstacle side is locally Lipschitz. On the compact region needed
here, finitely many such charts and a compact interior cover bound v
and its exterior gradient. No constant uniform in D is needed for this
local regularity step; the later dimension bound is uniform for a
different reason.

Let O be a connected component of `{v != 0}` in `G_D`, contained in
`B_R`. Its sign is constant. Its boundary has zero continuous trace:
inside `G_D`, a nonzero value would provide a ball in the same nodal
component; at `partial D`, the physical trace is zero. No boundary point
of O can lie in the interior of D. Consequently the zero extension
described in the proof is continuous on `closure O`.

After changing the sign if needed, let

    w_epsilon = (v-epsilon)_+ on O, zero elsewhere.

The support is contained in the compact set
`closure O intersect {V>=epsilon}`. This set lies entirely in O:
every point of `partial O` has V=0. Thus its distance from `R3 minus O`
is positive. This is the essential compact-support fact, and it holds
for every positive epsilon without a regularity assumption on `partial O`.

The function is locally Lipschitz in O, while in a neighborhood of each
boundary point of O it vanishes. Compactness gives the needed H1 bound
on its zero extension. Convolution after extension to a neighborhood of
its compact support yields compactly supported smooth approximations in
O. Hence `w_epsilon` belongs to `H_0^1(O)` and its zero extension belongs
to `H_0^1(Q)`, where `closure B_R` is compactly contained in Q.

The Lipschitz chain rule gives

    grad w_epsilon = 1_(O intersect {v>epsilon}) grad v.

The gradient of a Sobolev function vanishes almost everywhere on a fixed
level set, so no exceptional positive-measure level set changes this
formula. Since v is strictly positive in O and its gradient is bounded
on the required compact exterior region, dominated convergence gives

    w_epsilon -> 1_O v in H1(Q).

Equivalently the restrictions converge in H1(O), proving the stronger
membership `1_O v in H_0^1(O)` as used by the proof. There is no implicit
extension-by-zero theorem for arbitrary rough boundaries here; the
explicit compact truncations prove the required membership.

Testing the weak Helmholtz equation with these approximants is valid in
O itself. The limit gives

    integral_O |grad v|^2 = k^2 integral_O |v|^2.

For a negative nodal domain replace v by -v during the construction.
Different nodal domains yield disjoint indicators for both functions
and gradients, so the two orthogonalities used later are exact.

## 3. The uniform cube spectral count is sufficient

For `Q=(-L,L)^3`, the normalization `L^(-3/2)` is correct: each squared
one-dimensional sine integrates to L. The eigenvalues are exactly
`pi^2 |n|^2/(4L^2)` for positive integer triples. The displayed Parseval
and energy identities for `H_0^1(Q)` follow by sine expansion and H1
density. Only finitely many eigenvalues are at most the fixed k squared.

If f is nonzero and orthogonal to all those low modes, every nonzero
coefficient belongs to an eigenvalue strictly greater than k squared.
Thus its energy is strictly greater than `k^2 ||f||_2^2`. This remains
true if k squared is itself an eigenvalue: all eigenfunctions with that
eigenvalue are included among the low modes. No eigenvalue simplicity
is assumed.

For M+1 nodal domains, disjointness makes every nonzero linear combination
of their truncation limits have Rayleigh quotient exactly k squared.
The M-dimensional low-mode projection has a nonzero kernel on this
(M+1)-dimensional span, producing the contradiction. The argument is
therefore valid for both positive and negative nodal domains together,
and rules out an infinite collection by selecting M+1 of them.

The same k and the same Q work for every reference D because the first
lemma supplied a common R. Smoothness bounds may depend on D; none
enters the integer M. This is the precise source of uniformity.

## 4. Encoding the common exterior does not discard pockets

For `v=Re U_D`, the sequence `x=r d` with `kr` a multiple of `2pi`
has `v(x)=1+O(1/r)`, so v is nontrivial. Analyticity on connected `G_D`
makes its zero set have empty interior.

Take `q in partial E intersect G_D`. If q were in `G_H`, a small ball
in both exteriors meeting E would place q in the same component, hence
inside E. If q were in H, openness would prevent it from being a limit
of E. Thus `q in partial H`. Matching on E and the exterior zero trace
of `U_H` imply `U_D(q)=0`, since `U_D` is defined continuously across
q inside `G_D`.

An open connected nodal domain is path connected. If it met E and its
complement, a path inside it would cross the relative boundary just
shown to be a zero set. Therefore each whole nodal domain is either
inside E or excluded from E. Every excluded domain lies in `B_R`, since
all points of `G_D` outside that ball already lie in E. Bounded pockets
may contain excluded nodal domains, but they are never added to E by
analytic continuation or by definition.

The relative regular-open argument is also correct. At any
`q in partial_(G_D) E`, the proof places q on `partial H`. Every small
neighborhood of q within `G_D` contains an open piece of H. Such a piece
is disjoint even from `closure E`, because H is open and disjoint from E.
Hence q is not interior to `closure_(G_D) E`. This proves

    E = int_(G_D) closure_(G_D) E.

A graph box ensures the exterior half-neighborhood is connected if
that auxiliary sentence is used. In fact the open obstacle piece alone
already suffices for the regular-open conclusion. The reasoning never
passes through `partial D`.

The selected union of nodal domains is exactly `E intersect {v!=0}`.
It is dense in E, because v has no open zero set. Thus its relative
closure is the relative closure of E, proving the reconstruction formula
with relative closure and relative interior. The reconstruction is of E,
not of H. Two different hidden fillings with the same E remain possible
at the level of this argument.

## 5. Global regular-open filled unions and the boundary trace

For a finite family let `C=union closure A_j` and let O be the unbounded
component of `R3 minus C`. There is exactly one unbounded component,
since the entire outside of `B_R` is connected and lies in this set.

If `q in partial O`, then q lies in C; otherwise a ball in its complement
would put q into O. It cannot be interior to an A_j. Since C is a finite
union, q belongs to the boundary of at least one A_j. Every neighborhood
of q contains an open piece of this A_j, disjoint from `closure O`.
Thus O is regular open globally. Finiteness matters here in the assertion
that a boundary point is on an actual member boundary, rather than only
on a limit of boundaries.

For regular-open O, its regular complement

    K = R3 minus closure O

is regular open, and `R3 minus closure K=O`. Its boundary equals that
of O. O contains the outside of `B_R`, so K is bounded. Each open A_j
is disjoint from O and hence lies in `int(R3 minus O)=K`.

O is connected, unbounded and contained in every pair of exteriors.
It therefore lies in the unbounded component of each pair, where the
physical fields match. At a boundary point q choose one fixed A_j
whose boundary contains q. For every x in O near q the common field
equals `U_Aj(x)`; the latter approaches zero at q from its smooth
exterior side. This proves continuity of the common field extended by
zero to the entire boundary of K, including junctions, regardless of
which other boundary faces meet q. It does not require assigning a
single globally fixed j to all boundary points.

The restriction retains the same incident plane and outgoing scattered
field. No smooth-boundary solvability or uniqueness theorem is invoked
for K, and no claim that this trace furnishes an original admissible
obstacle is made. These limitations are mathematically necessary.

## 6. Finite representatives really cover the entire fiber

Fix D0. There are q<=2^M attained values of `E(D0,H)`. Select one actual
competitor per attained value and form the finite intersection exterior
together with D0. Its unbounded component E* is contained in each
selected pair exterior, because it is connected and joins infinity.

For an arbitrary H, take a representative D_j with
`E(D0,H)=E(D0,D_j)`. Then `E* subset E(D0,H) subset G_H`, so H is
disjoint from E*. Because H is open, this implies

    H subset int(R3 minus E*) = R3 minus closure E* = K.

This argument needs neither equality of H and its representative nor
equality of their fields in hidden pockets. It also does not require
choosing a representative field for an unattained abstract index set.

There is a harmless numerical sharpening: the value `E(D0,D0)=G_D0`
is attained, and D0 itself can be its representative. Therefore one
can take only `s<=q-1<=2^M-1` additional competitors. The stated weaker
bound `s<=2^M` is true and requires no correction.

## 7. Inclusion and chain bounds

If `D subset H`, then `G_H subset G_D`, and the exterior of H is
connected by admissibility. Consequently `E(D,H)=G_H`. A one-sided
smooth obstacle is regular open, so its exterior determines H exactly
by `H=R3 minus closure G_H`. This proves the stated finite upper cone.
Exterior connectedness is used here; it is not silently dropped.

For a finite strict chain, using its smallest selected member as the
reference makes the corresponding exteriors strictly decrease.
Their excluded nodal index sets increase, and equality of two index
sets would reconstruct equal exteriors. Each strict step therefore adds
at least one of at most N<=M indices. The chain contains at most M+1
members. An infinite total order would contain M+2 distinct members,
which can be sorted into such a finite chain. No global least member
or unproved compactness of an infinite chain is used.

Conclusion (A)'s equivalent filled-union count also follows: Section 5's
finite-union topology, applied to two members, makes E regular open in
the ambient space, so its filled union determines E back exactly.

## 8. Bounded attempts to strengthen the envelope conclusion

The supplementary `EXTENSION_TESTS.md` records actual tests of two
tempting implications. A finite union of smooth sets need not have a
smooth filled envelope. An exact local Helmholtz field can vanish on two
transversely crossing smooth faces while their union has a corner.
These are geometric/local-PDE countertests only, not original physical
same-data examples. They identify the additional global physical
argument that would be needed to prove K smooth.

Even if smoothness of K were supplied, the proven finite upper-cone
and finite-height statements do not logically bound the number of
members below K. An explicit infinite-height-one antichain with a top
element demonstrates that logical gap. Physical constraints may yet
exclude such behavior; this audit provides no such exclusion.

There is one immediate restrictive corollary: if the displayed M is
zero, the original fiber has only one member. For then there is only
one common exterior for every reference. In particular,
`E(D0,H)=G_D0`, which implies `H subset D0`; a distinct H would form a
two-member inclusion chain, contradicting the M+1=1 chain bound.
This is a conditional consequence with an extra small-cube spectral
condition, not a substitute for the unrestricted original theorem.

## Review outcome

The audited proof establishes its finite exterior list, finite upper
cones, uniform chain bound and finitely generated regular-open envelope.
No proof of envelope smoothness, unrestricted finite fiber, uniqueness,
or a physical counterexample was obtained in this audit. No native
verdict is asserted. The original Goal remains unresolved.
