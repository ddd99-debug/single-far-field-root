# Author reconstruction of the exposed full-source orbit count

Stage11 A02. AUTHOR_UNVERIFIED; this is a mathematical reconstruction
after exposure to main's drafts, not an independent review or a native
verdict. MAIN09_SCATTERING_RANK_SHELL_COUNT.md and
MAIN10_FIVE_DIRECTION_SOURCE_BOUND.md were both read in full. The
complete elementary proof below is written out; neither draft is used
as a verified predecessor.

## 1. The exact kernel for finite plane-wave inputs

Fix the same two original obstacles, same k>0, own connected exteriors
and complete zero Dirichlet walls. Let E be the unbounded common-fluid
component. Let Sigma={e_1,...,e_s} be s distinct unit directions whose
outgoing responses match on E. This is a mathematical property, for
example deduced by exact common symmetries from the original response;
it is not an assumption of additional observations. Put

    W=span_C{p_e(x)=exp(ik e dot x): e in Sigma},
    bar W={bar a:a in W}.

The response map a->U_j[a] is complex linear. Define into the complex
space C_C of all smooth common field pairs

    L(a,b)_j=U_j[a]+conjugate(U_j[conjugate b]),
    (a,b) in W direct-sum bar W.                         (R1)

The second term is complex linear in b because both the input and
the output are conjugated. It is a genuine field in G_j, zero on the
complete wall, and matching on E. Its incoming scattered term is not
silently called outgoing for the bare incident b.

The complete kernel is

    ker L={(a,-a): a in W intersect bar W,
                              a|Gamma_1=0}.             (R2)

To verify (R2), suppose L(a,b)=0. In the complete own exterior G_1,
write U_1[a]=a+s_1[a], with s_1[a] outgoing. Then

    a+b=-s_1[a]-conjugate(s_1[conjugate b])=O(|x|^-1)

uniformly outside a ball. Combine coincident frequencies in this
finite sum. If it is sum_l c_l exp(ik omega_l dot x) with distinct
omega_l, then

    |B_R|^(-1) integral_B_R |a+b|^2 -> sum_l |c_l|^2.

Indeed each diagonal term is constant; each distinct-frequency cross
integral is 4pi[sin(lambda R)-lambda R cos(lambda R)]/lambda^3 with
lambda=k|omega_l-omega_t|>0, hence its average is O(R^-2). The given
decay makes the averaged integral tend to zero, since the outer part
is O(R)/|B_R| and the fixed inner ball contributes O(R^-3). Therefore
every c_l is zero, b=-a, and a belongs to W intersect bar W.

The remaining identity is s_1[a]=conjugate(s_1[conjugate a]). The same
field is outgoing and incoming. Subtracting its two radiation
conditions gives 2ik s_1[a]=o(R^-1), so its FF4 far field is zero.
Accepted outgoing uniqueness/continuation (edce6d1507222d53, proof
Sections 0--2) gives s_1[a]=0 on G_1. Its wall trace -a then vanishes
on the WHOLE Gamma_1. Conversely an a in the right side of (R2)
has zero scattered response in G_1, as does its conjugate. Since every
input in W matches, continuation on G_2 also gives U_2[a]=a and
zero scattered response there. Its conjugate has the same property.
Thus L(a,-a)=0 on both own exteriors, proving (R2).

For the converse on G_2 one can also argue directly: U_2[a]=a on E
by matching U_1[a], hence on G_2 by interior continuation. Its whole
wall trace is zero, so a vanishes on Gamma_2 as well. No equality in
a hidden common-fluid component was assumed.

Finite-plane independence, established by the same mean-square
calculation, gives dim W=s and

    W intersect bar W
       =span_C{p_e:e in Sigma intersect(-Sigma)}.         (R3)

No possible non-scattering input has been deleted in (R2).

## 2. The whole-wall argument paying for that kernel

Let a be a nonzero finite sum of real plane waves whose frequencies
lie in an affine plane of dimension at most two. Choose a nonzero
real vector v and real c with omega dot v=c for every frequency.
Then for all real t,

    a(x+t v)=exp(ik c t)a(x).                            (R4)

For any nonempty bounded open material D choose x in D with a(x)!=0;
otherwise analyticity and finite-plane independence would make a
identically zero. The connected interval of {t:x+t v in D} containing
zero has a finite endpoint t_0. That endpoint lies on the COMPLETE
boundary of D. By (R4), a(x+t_0 v) is nonzero. Consequently a cannot
vanish on the entire boundary. This argument neither needs convexity
nor assumes anything about the Dirichlet spectrum or material topology.

If 1<=s<=5, the antipodally symmetric set Sigma intersect(-Sigma)
has at most four points, hence at most two antipodal pairs. All its
frequencies lie in the linear span of at most two real vectors.
Applying the preceding argument to (R3) gives zero kernel in (R2).
Thus

    dim_C span{(U_1[p_e],U_2[p_e]),
               (bar U_1[p_e],bar U_2[p_e]): e in Sigma}=2s. (R5)

This is doubling of ACTUAL complete field pairs. It is not inferred
from bare independence of incident profiles. The essential extra
work is the outgoing/incoming kernel calculation and the bounded
whole-wall test. Six directions could contain three antipodal pairs
spanning R^3; (R4) is then unavailable, and no unrestricted extension
of (R5) is asserted.

## 3. The finite-root consumer on the original A geometry

Keep the exposed orthogonal nowhere-zero-twist D0 geometry from the
accepted facts 49bf9327e2f93d1d and 5c672a0e2a039ba2, with P nonzero.
Let A_P be its full positive even root set, r_P=|A_P|<=8. The necessary
bound

    dim_R C_R<=r_P,   dim_C C_C<=r_P                     (R6)

does not require the unverified formal isomorphism. To reconstruct it,
use the general one-sided finite-order lemma proved in accepted
2c98210dc59fde04 Section 2 for every nonzero real common pair. Equality
of actual one-sided jets only on the exposed quadrant supplies both
full original wall substitutions. Every nonzero pair therefore has
a first transverse degree. The accepted leading transport makes that
degree positive even with amplitude in R h_l, and the complete
second forced row makes P(l)=0. Filtering through the FINITE set
A_P, each leading quotient has dimension at most one. A field in
the last kernel would have a later first origin, a contradiction.
This proves (R6). For r_P=0 there is no nonzero common field at all.
The proof retains all lower forcing and uses no analytic boundary
series or rank assertion about a newly defined matrix.

Combine (R5)--(R6): any s<=5 distinct matched directions obey

                           r_P>=2s.                    (R7)

In particular the TOTAL set of matched plane directions for a given
pair satisfying this geometry has at most floor(r_P/2)<=4 elements.
If it had more, choose floor(r_P/2)+1 of them; that number is at most
five, so (R7) gives a contradiction. This finiteness for each fixed
pair is not uniqueness for the prescribed direction and does not
interchange the original order of quantifiers k,d then obstacles.

Suppose a common exact Euclidean symmetry group of the TWO original
obstacles has orbit O(d). For A(x)=o+R(x-o), the known original fields
transform to c_A^(-1)U_j(A^(-1)x) with
c_A=exp(ik d dot(o-R^(-1)o)); their incident terms are exactly p_(Rd).
The domains, complete boundary conditions, outgoing property and E
are preserved. The transformed matching fields therefore establish
the additional directions mathematically, using only the original
measured equality. Thus

    2 min{|O(d)|,5}>r_P  =>  F_1(.;d)!=F_2(.;d).         (R8)

An infinite orbit is handled by choosing any five distinct directions.
An orbit with at least five points excludes the entire P-nonzero
branch, independent of root spacing or the unverified matrix rank.
An orbit with at least two points excludes r_P<=3. This includes and
strengthens the r_P=2 symmetry consumer of CONTINUING_PHYSICAL.md.
There is no assertion that a general CB pair has such a symmetry.

## 4. Audit outcome and limits

The complete main09/main10 derivation was reconstructed above; no
substantive gap was found at this author-check level. In particular:
the map is complex linear, the full incoming correction is kept by
conjugating the complete field, its non-scattering kernel is retained
before elimination, and the <=5 cutoff is logically essential to the
whole-wall line test. The A application uses the general accepted
boundary lemma, not a fabricated uniform analytic trace estimate.

This does not substitute for fact_submit. No native call was made or
new helper requested. The general pair with orbit {d}, P=0, other X
geometry, and unrestricted N/CB remain open. The source doubling
and orbit count form one coherent candidate mechanism, not a set of
small facts to submit separately. Main controls its possible later
integration or whole review after the existing released queue.
