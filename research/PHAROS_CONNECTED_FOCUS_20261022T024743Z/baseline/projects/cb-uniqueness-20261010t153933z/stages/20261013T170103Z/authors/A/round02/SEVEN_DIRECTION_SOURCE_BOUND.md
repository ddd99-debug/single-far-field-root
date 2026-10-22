# Up to three antipodal pairs and the seven-direction source count

Stage11 A02, AUTHOR_UNVERIFIED. This is a bounded strengthening of
the exposed MAIN09/MAIN10 mechanism, not a physical construction and
not part of the one released formal-theorem submission.

## 1. A complete-wall lemma including three independent pairs

Fix k>0. Let 1<=q<=3 and let omega_1,...,omega_q be distinct unit
directions modulo sign. For complex coefficients A_j,B_j define

    a(x)=sum_(j=1)^q [A_j exp(ik omega_j.x)
                                      +B_j exp(-ik omega_j.x)]. (1)

Assume a is not identically zero. For EVERY nonempty bounded open
D in R^3, a cannot vanish on all of boundary D. In particular this
statement requires no convexity, symmetry, boundary analyticity,
connectedness, or spectral nonresonance.

Proof. If the omega_j span a space of dimension at most two, choose
a nonzero vector v perpendicular to that span. Then a(x+t v)=a(x).
Choose x in D with a(x)!=0; a nonzero finite exponential sum cannot
vanish on an open set, by analyticity. The interval containing zero
in {t:x+t v in D} has a finite endpoint t_0. Its endpoint is on
boundary D, where the value is still a(x)!=0. This is a contradiction.

The only remaining case is q=3 and omega_1,omega_2,omega_3 linearly
independent. Suppose a vanished on boundary D. Choose a constant
complex phase making

    u(x)=Re(exp(-i phi)a(x))

positive at some point of D. It is a nonzero real function zero on
the entire boundary, and it can be written

    u(x)=sum_(j=1)^3 r_j cos(k omega_j.x+theta_j), r_j>=0. (2)

This follows by combining the two exponentials in each pair after
taking the real part. If some r_j is zero, the active frequencies
span at most a plane and the preceding translation argument applies
directly to u. Otherwise all three r_j are positive. The invertible
real affine coordinates

    t_j=k omega_j.x+theta_j

turn u into sum r_j cos t_j on a bounded open domain. Its positive
maximum on the compact closure is attained at an interior point t^0,
because the whole boundary value is zero. At that interior maximum,

    -r_j sin t_j^0=0,   -r_j cos t_j^0<=0, j=1,2,3.

The first relation is the gradient condition and the second is the
second derivative in the j-th coordinate direction. Hence cos t_j^0=1
for all three indices. Put S=r_1+r_2+r_3 and choose an index i with
r_i=min r_j<=S/3. Along the coordinate line through t^0 varying
only t_i, the EXACT function satisfies

    u=S-r_i+r_i cos t_i>=S-2r_i>=S/3>0.                 (3)

This line must leave the bounded transformed domain. Its first exit
point lies on the zero boundary, contradicting (3). This proves the
lemma for every complex choice of coefficients, including zeros and
degenerate real projections. The use of a maximum is on a real
projection of the finite entire input; it is not a maximum principle
for arbitrary Helmholtz solutions.

## 2. Actual outgoing/conjugate field independence for s<=7

Let D_1,D_2 be original smooth sound-soft obstacles with connected own
exteriors G_j, at the same fixed k. Let Sigma consist of s distinct
real unit directions, 1<=s<=7, for which the full outgoing responses
match on the unbounded common component E. These matched directions
must be mathematically supplied, for example by exact common symmetries
of the given pair from its original one-plane equality. No additional
measured column is assumed. Put

    W=span_C{exp(ik e.x):e in Sigma},
    bar W={bar a:a in W},
    L(a,b)_j=U_j[a]+bar U_j[bar b], (a,b) in W direct-sum bar W. (4)

The double conjugation makes L complex linear, and its values are
actual common field pairs, zero on both complete own walls. The
conjugate scattered response is kept in full. Finite-plane independence
gives dim W=s.

Here is the full kernel calculation, so no unverified earlier source
count is a premise. If L(a,b)=0, the behavior outside one enclosing
ball gives a+b=O(|x|^-1), since the outgoing and incoming scattered
parts are both O(|x|^-1). The ball average of the squared modulus of
a finite distinct plane-wave sum tends to the sum of squared
coefficients: each cross average tends to zero, from

    integral_B_R exp(i xi.x)dx
         =4pi[sin(|xi|R)-|xi|R cos(|xi|R)]/|xi|^3, xi!=0.

The decay makes the same average tend to zero. Thus b=-a and
a belongs to W intersect bar W. The remaining scattered field is
both outgoing and incoming; subtracting the Sommerfeld conditions
gives zero far field and hence zero scattered field by accepted
outgoing uniqueness (edce6d1507222d53, proof Sections 0--2). Its
complete trace is -a. Conversely if a in W intersect bar W vanishes
on the complete first wall, both a and bar a have zero scattered
response there. Matching on E and continuation through the second
connected own exterior give the same property on the second wall.
Consequently the exact kernel is

    ker L={(a,-a):a in W intersect bar W,
                                    a|Gamma_1=0}.       (5)

The intersection is spanned precisely by Sigma intersect(-Sigma).
It has at most six directions when s<=7, hence at most three antipodal
pairs. Section 1 eliminates every nonzero a in (5). Therefore

    dim_C span{(U_1[p_e],U_2[p_e]),
                (bar U_1[p_e],bar U_2[p_e]):e in Sigma}=2s. (6)

All inputs in a possible kernel were retained until the whole-wall
lemma removed them. For eight directions the intersection can contain
four antipodal pairs. Neither the translation argument nor the three
independent coordinate maximum argument covers that case. No assertion
for arbitrary finite plane-wave spans is made.

## 3. Consumers and exact scope of the improvement

For the original exposed orthogonal nowhere-zero-twist D0 geometry
with nonzero P, the necessary finite-origin filtration reconstructed
from accepted 49bf9327e2f93d1d, 5c672a0e2a039ba2 and the general local
boundary lemma in 2c98210dc59fde04 gives dim_C C_C<=r_P<=8. Combining
with (6) gives r_P>=2s for every supplied s<=7. Five directions already
contradict r_P<=8, so the extension from five to seven does NOT enlarge
the A coverage. Its value is a stronger full-source count where the
other complete spectral dimension can exceed eight.

For an original strictly nested pair closure(D_-) contained in D_+,
let E_Omega be the ENTIRE complex Dirichlet eigenspace at k^2 of
Omega=D_+ minus closure(D_-), with complex dimension m (all modes and
multiplicities retained). Every matched inner-exterior field, and its
conjugate, vanishes on both complete shell walls. Its restriction lies
in E_Omega. Restriction of their common span is injective: zero on the
nonempty open shell would imply zero in the connected complete inner
exterior by interior continuation. Thus (6) gives

                            m>=2s, 1<=s<=7.             (7)

For a common exact symmetry orbit of the original d, any chosen s
distinct orbit directions are supplied by transforming the known
fields and correcting their constant incident phases, without new
measurements. Hence m>=2 min{|orbit(d)|,7}. In particular, a supplied
orbit of at least seven directions excludes m<=13; a six-direction
orbit excludes m<=11. The old five-direction proof reached only the
corresponding bound m>=10. No bound on the actual full m, no common
symmetry of arbitrary CB, and no general nested-pair exclusion is
claimed here.

The exact same proof of (6) applies to any finite-dimensional space
containing the actual common pairs, with its FULL dimension in place
of m. No kernel or complementary source is removed. This is one
coherent whole-source extension, not separate facts for each s.

Status: AUTHOR_UNVERIFIED. No mathematical computation, physical
counterpair, new radius/donor, wall deformation, helper, or additional
native call was used. General N/X/CB remains OPEN.
