# A definite nonlocal Q path after the proved support crossing

AUTHOR_RESEARCH, outside reviews002/003. This fixes a geometric route,
its far target and the exact remaining field/source arrow. It does not
promote an algebraic path or noncharacteristicity to actual continuation.

## 1. Fix the actual terminal direction; do not restart the old cone

Take the actual support endpoint of009, A=(r,alpha,beta), terminal real
t=(t2,t3), t2^2+t3^2=1, and B_*>0. Keep THIS t fixed. Define

    S(B)=1-[(alpha+iBt2)^4+(alpha+iBt2)^2]
           -[(beta+iBt3)^4+(beta+iBt3)^2],
    x(B)^4+x(B)^2=S(B),
    Y(B)=(x(B),alpha+iBt2,beta+iBt3).                 (N1)

The starting root is x(B_*)=r+B_*>0. The complex implicit theorem
gives its unique local branch, and P(Y(B))=0 identically. This path
starts in the paid endpoint ball and uses the original full Q-zero
germs of review002. It is not a proposed forward ray in the old past
cone, which was already excluded by the coordinator's cone tests.

For B real just beyond B_*, write x=u+iw. At the endpoint N1=2x+4x^3
is positive real, and the exact fixed-t polynomial H(B)=Re P(r+B,
alpha+iBt2,beta+iBt3) has H'(B_*)>0 by009. Differentiating(N1) gives

    Re x'(B_*)-1=-H'(B_*)/(2x_*+4x_*^3)<0.           (N2)

Consequently u-r<B for B>B_* sufficiently close: the path actually
crosses OUT of the support tube in the newly paid Q germ. In endpoint
null coordinates it has s=0, b(B)=x(B)-r-B, with Re b'(B_*)<0.
Thus the new candidate route is attached to the real source-crossing
segment, not merely to an unrelated algebraic Q branch.

## 2. A specified algebraic path to infinity

The only finite branch values of the projection (x,B)->B on the curve
in(N1) occur among the zeros of S(B) or S(B)+1/4: the critical x values
are0 and +/-i/sqrt(2). These are finite sets, and B_* is not one.
Follow the positive real B ray, replacing any encounter with those
finite values by small upper semicircles with disjoint closures and
no other branch value inside. This explicitly chooses the continuation
of x; it is not a new choice of a root at the far end. Equivalently use
the normalization of the algebraic component containing the initial
branch. No bounded component of that finite algebraic covering can
trap the projection: its continuation reaches a point over infinity.

If desired, avoid also the finitely many zeros of grad P.grad P on
that component. This meromorphic function on its compact normalization
is not identically zero because it is nonzero at the endpoint. Avoiding
its zero values merely keeps Q noncharacteristic; it does NOT pay the
missing field germ. No branch or numerical parameter search is used.

Put c4=t2^4+t3^4 in[1/2,1]. On the final positive real B tail,

    x(B)=c B+O(1),  c^4=-c4,
    Y(B).Y(B)=(c^2-1)B^2+O(B),
    c^2=+i sqrt(c4) or -i sqrt(c4).                  (N3)

In particular c^2-1 is nonzero and has a nonzero imaginary part. All
four possible asymptotic roots selected by the actual algebraic lift
have this property; no favorable root is silently chosen.

## 3. Exact compactness of the original-source incidence cloud

For a fixed real source v=(v1,v2,v3), put

    T_v(B)=v1^2+(alpha-v2+iBt2)^2+(beta-v3+iBt3)^2.

The kernel incidence equation is x^2-2v1 x+T_v=0. Reducing
x^4+x^2-S modulo this quadratic gives

    A_v x+B_v=0,
    A_v=2v1(4v1^2+1-2T_v),
    B_v=T_v^2-(4v1^2+1)T_v-S.

Thus every source incidence satisfies the EXACT polynomial

    F_v(B)=B_v^2+2v1 A_v B_v+T_v A_v^2=0.             (N4)

This implication includes A_v=0; no division by v1 or A_v is made.
Its degree-eight leading coefficient is (1+c4)^2>0, independent of v.
All lower coefficients are continuous in the compact real source wall.
The elementary polynomial root bound therefore gives one finite R_inc
such that no original-source incidence occurs for |B|>R_inc on ANY
branch of(N1). This is a bound on the exact original-source quadratic,
not on a fictitious Q-constrained source or a numerical sample.

The union of incidence values over the real two-dimensional source
wall need not be discrete. Near the new crossing it has actual seams
and rank-two source incidences, as012/014 show. A finite bound on that
cloud does not make its complement connected and does not supply a
path through it. It is specifically this compact middle region that
requires a full source-field continuation, not another far norm bound.

## 4. The far endpoint is physically accessible; matching its Q branch is open

For the positive real tail, (N3) implies uniformly for all real sources

    q_v(Y(B))=(c^2-1)B^2+O(B).

Its imaginary part has one strict sign for large B. Hence every source
quadratic avoids the nonpositive real axis and the incidence disk misses
closure(D); the far targets are in the ACTUAL A0 physical source domain.
Their real centers are also in fluid: |Re x| grows linearly in B.
The principal-root physical fields and both full traces at those far
targets are therefore already paid. What is NOT paid is their equality
to the zero branch continued along the compact middle part of(N1).

This route thus has both ends in an identified physical envelope and a
newly crossed initial interval, but not yet a Q-contained bridge across
the remaining source cloud.015's off-Q physical return cannot fill that
bridge, nor can014's pointwise root allocation be substituted for it.

## 5. A concrete terminal consequence if this SAME-Q bridge is paid

This section is a conditional consumer, with its missing premise kept.
It explains why the selected far target is useful despite its complex
bilinear norm. Let r0(B) be the principal root of Y(B).Y(B), chosen on
the far tail. It has |r0| comparable to B and Y/r0 uniformly bounded.
For every original compact real source, uniformly with one source
derivative (and all fixed finite orders if needed),

    r_v=r0-Y.v/r0+O(B^-1).

Therefore the two ORIGINAL single layers have the factorizations

    S_+q_D^+(Y(B))=exp(i kappa r0) O(B^-1),
    S_-q_D^-(Y(B))=exp(-i kappa r0) O(B^-1),           (N5)

with actual constants depending only on the fixed source data and this
tail. The factors from -(Y/r0).v and their derivatives are uniformly
bounded. The potentially large exp(+/-kappa Im r0) factors cancel in
the PRODUCT; bounding them separately and then forgetting cancellation
would be incorrect. Thus the product of the two layers is O(B^-2).

If the actual continued Q-zero branch reaches these PHYSICAL full germs,
both equalities p_sigma=S_sigma q_D^sigma hold there. The original unit
planes obey p_+p_-=1 exactly. Equation(N5) would then give1=O(B^-2),
a contradiction. This is a useful concrete terminal target, not a new
illumination, bounded-entire shortcut, or smallness condition on D.

If instead the actual arrival has source corrections R_sigma, the exact
Q-zero equations are p_sigma=S_sigma q_D^sigma-R_sigma. One must retain

    1=(S_+q_D^+-R_+)(S_-q_D^--R_-).                  (N6)

No decay of that expression follows from(N5) without paying the full
corrections.014 supplies a specific warning: a genuine local zero loop
can have a nonzero C-type contact correction, not an entire J remainder.

## First open arrow

Continue the ACTUAL full two-phase Q-zero germ along the compact middle
portion of the specific curve(N1), and identify its arrival with the
physical A0 far germ or compute and independently constrain its complete
source corrections. The initial segment is paid by review002; the
geometry to infinity and the far physical germs are explicit above.
The middle field/source connection is not proved. This is the current
definite nonlocal test; no new review or accepted premise is requested
for an incomplete route. T_QN remains unresolved.
