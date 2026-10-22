# Actual common fields and the full formal nullity

Stage11 A02, after native acceptance of aa913544e84338bb.
AUTHOR_UNVERIFIED source consumer. This is not part of that accepted
fact and has not received another native review.

## Statement and scope

Fix k>0 and d in S^2 before choosing two original CB sound-soft
obstacles D_1,D_2. Write G_j=R^3 minus closure(D_j), Gamma_j=boundary D_j,
and E for the unbounded common exterior component. All complete own
exteriors, complete walls, and original coefficient-one input
p_d(x)=exp(ik d.x) are retained. Assume the exposed orthogonal closed
curve, nowhere-zero twist, psi(L)=0, and D0 hypotheses of accepted
fact aa913544e84338bb. Let P be its second-period polynomial, assumed
not identically zero; let r be the number of its positive even roots,
and M its exact r-by-r lower-triangular matrix obtained by eliminating
every non-root origin with all forced descendants retained. Define

    N=r-rank M,             0<=N<=r<=8.                    (1)

These are the exact definitions and operations of that accepted fact,
not a new truncated matrix. Let C_C be the complex vector space of
pairs (V_1,V_2), where V_j is smooth up to the complete Gamma_j and
solves (Delta+k^2)V_j=0 on the whole connected G_j, with V_j=0 on
Gamma_j, and V_1=V_2 on E. There is no radiation or growth restriction
in this definition. Let C_R be its real subspace.

Then the following source consumer is proposed:

(a) The complete common-jet map is an injection into the complexified
formal kernel of aa913544e84338bb. In particular,

    dim_C C_C=dim_R C_R<=N.                                (2)

(b) Let Sigma be any set of s distinct unit directions, 1<=s<=7,
whose complete outgoing sound-soft fields match on E for the SAME
pair and fixed k. These matched directions must be supplied by an
actual mathematical consequence, not additional measured data. The
2s pairs consisting of those fields and their complex conjugates are
linearly independent over C. Consequently

    2s<=N.                                                 (3)

In fact the entire set of matched unit-plane directions has cardinal
at most floor(N/2). If a common exact Euclidean symmetry group of the
two original obstacles has orbit O(d) on incident directions, original
equality forces

    2 min{|O(d)|,7}<=N.                                    (4)

Thus the explicit test N<2 min{|O(d)|,7} excludes the original pair.
For example an orbit of size two excludes N<=3, including root counts
larger than three when rank M removes the extra formal dimensions.
An orbit of at least five excludes every P-nonzero case. No common
symmetry, nonzero rank, or nonzero P is asserted for general CB.

(c) If the original fields match and N=2, the ENTIRE spaces satisfy

    C_R=span_R{(Re U_1,Re U_2),(Im U_1,Im U_2)},
    C_C=span_C{(U_1,U_2),(bar U_1,bar U_2)}.                (5)

Thus saturation of the actual field space requires formal nullity two,
not necessarily a root set of size two. This statement itself asserts
no convergence or realization of any other formal tower.

## Proof of the common-jet injection

On the exposed common-fluid sector adjacent to the selected curve,
the two V_j agree. Their smooth derivatives at the curve therefore
agree to every order. The sector is nonempty and locally connected
because the two original walls meet transversely there; its component
is in E by exposure. Conjugate by the real smooth positive factor
(1-rho)^(1/2) from aa913544e84338bb, with rho=x(s)X+y(s)Y in its moving
tube. The degree-l transverse Taylor coefficients W_l(s,X,Y) are
smooth and periodic in s. Applying the actual PDE and original wall
zeros to finite jets gives every coefficient equation defining that
fact's space J. This calculation uses only jets taken from each own
fluid side, with agreement furnished on E. It does not continue a
physical PDE through either material.

All coefficients of the formal equations are real. Hence the complex
formal solution space is J tensor_R C: taking real and imaginary
parts gives both inclusions. The accepted isomorphism J=ker M therefore
makes its complex dimension exactly N.

If a pair maps to zero, all transverse derivatives vanish at every
point of the curve. Their s derivatives vanish as well, so all ordinary
jets of each V_j vanish at any one curve point. The general local
Dirichlet boundary lemma proved in fact 2c98210dc59fde04, proof Section 2,
applies to each real component: a nonzero real smooth solution of
(Delta+k^2)v=0 on a smooth one-sided domain, with zero boundary trace,
has finite boundary vanishing order. The proof there establishes the
general assertion before using a particular incident field, through
the harmonic lift exp(kz)v and boundary doubling. Its hypotheses here
are exactly smoothness from the own-fluid side, the homogeneous
Dirichlet trace, and the real Helmholtz equation. Thus a component with
all jets zero must be zero in a neighborhood, and then throughout its
connected own exterior by interior continuation. This proves that
the pair is zero. It proves (2) without a convergent boundary Taylor
series or any factorial derivative estimate.

Complexification of C_R is C_C because the actual PDE and matching
conditions also have real coefficients. This justifies the equality
of dimensions in (2), not merely an inequality for one chosen pair
of physical phases.

## The exact outgoing/conjugate kernel

For an entire finite plane-wave input a let U_j[a]=a+s_j[a] denote
the full outgoing solution on G_j, with all original wall traces.
Existence, linearity, outgoing uniqueness, and complete boundary
regularity are the carrying direct-source results in
edce6d1507222d53, proof Sections 0--2. Define

    W=span_C{p_e:e in Sigma},  p_e(x)=exp(ik e.x),
    bar W={bar a:a in W},
    L(a,b)_j=U_j[a]+bar U_j[bar b],  (a,b) in W direct-sum bar W. (6)

The double conjugation makes L complex linear. Every value is in C_C
because the matched responses to the finite plane span agree on E;
their conjugates agree there too. Both complete scattered responses
remain in (6).

Distinct finite plane waves are linearly independent. More explicitly,
for a finite sum sum c_e exp(ik e.x), averaging its squared modulus on
B_R and dividing by volume gives limit sum |c_e|^2. The cross terms
vanish, as for a nonzero vector xi,

    integral_(B_R) exp(i xi.x)dx
      =4pi [sin(|xi|R)-|xi|R cos(|xi|R)]/|xi|^3.

If L(a,b)=0, its behavior outside one enclosing ball gives
a+b=O(|x|^-1). The same volume mean tends to zero: the fixed inner ball
contributes O(R^-3), and the squared exterior bound contributes
O(R^-2). Hence a+b=0, so b=-a and a belongs to W intersect bar W.

The remaining scattered solution s_1[a]=bar s_1[bar a] is both outgoing
and incoming. In its outgoing FF4 expansion, the incoming Sommerfeld
condition gives zero outgoing farfield: applying partial_r+ik leaves
2ik exp(ikr)F/(4pi r)+O(r^-2). Outgoing uniqueness from
edce6d1507222d53 then gives s_1[a]=0 on G_1. Its trace is -a, so
a=0 on the ENTIRE Gamma_1. Conversely, if a in W intersect bar W
vanishes there, both its outgoing response and the response to bar a
have zero scattered field on G_1. Thus L(a,-a)_1=0. Since L(a,-a)
is a common pair, its second component vanishes on E and hence in
the connected G_2. This proves the exact identity

    ker L={(a,-a): a in W intersect bar W, a|Gamma_1=0}.    (7)

No possible non-scattering input has been discarded. Independence of
finite distinct frequencies gives

    W intersect bar W=span{p_e:e in Sigma intersect(-Sigma)}. (8)

## A whole-wall lemma for at most three antipodal pairs

A nonzero complex sum
a(x)=sum_(j=1)^q[A_j exp(ik omega_j.x)+B_j exp(-ik omega_j.x)],
with q<=3 and distinct unit omega_j modulo sign, cannot vanish on the
entire boundary of ANY nonempty bounded open D in R^3.

If the active direction span has dimension at most two, choose a
nonzero vector v perpendicular to it. Then a(x+tv)=a(x). Choose x in
D with a(x)!=0, possible since a nonzero analytic finite sum cannot
vanish on an open set. The connected interval containing zero in
{t:x+tv in D} has a finite endpoint because D is bounded. That endpoint
lies on boundary D, where a still equals a(x)!=0, a contradiction.

The remaining case has exactly three independent directions. Multiply
a by a fixed complex phase and take a real projection u positive at
some point of D. Then
u=sum_(j=1)^3 r_j cos(k omega_j.x+theta_j), r_j>=0.
If an amplitude is zero, the preceding line argument applies to u.
Otherwise all r_j>0 and t_j=k omega_j.x+theta_j are invertible affine
coordinates. In the bounded transformed domain, u=sum r_j cos t_j has
a positive maximum at an interior point, because u vanishes on the
whole boundary. At that maximum its coordinate first derivatives
vanish and coordinate second derivatives are nonpositive. Thus
sin t_j=0 and cos t_j>=0, giving cos t_j=1 for all three j.

Put S=sum r_j and take an index i with r_i=min r_j<=S/3. On the line
varying only t_i through that maximum,

    u=S-r_i+r_i cos t_i>=S-2r_i>=S/3>0.

Its finite exit point from the bounded transformed domain contradicts
the zero boundary. This is elementary calculus on the exact finite
input. It is not a maximum principle for arbitrary Helmholtz fields.

For s<=7, Sigma intersect(-Sigma) has at most six elements and hence
at most three antipodal pairs. The lemma eliminates every nonzero a
in (7). Thus L is injective and its image has complex dimension 2s.
Combining with (2) gives (3). The common pair hypothesis itself does
not furnish seven directions; the assertion is conditional on the
specified matched directions being available.

If the set of all matched directions had at least five elements,
choose five and obtain 10<=N<=8, a contradiction. The full matched
set therefore has at most four elements. Applying (3) to all of them
now gives its cardinal bound floor(N/2). This is a count of mathematical
equalities for the fixed original pair, not an interchange of the
fixed-input and obstacle quantifiers.

## Exact symmetry consumer and saturation

A common Euclidean symmetry has form A(x)=R x+b with R orthogonal and
A(D_j)=D_j for both j. It preserves E. Its transformed original plane is

    p_d(A^-1 x)=c_A p_(Rd)(x),
    c_A=exp(-ik (Rd).b), |c_A|=1.

Consequently c_A^-1 U_j(A^-1 x) is the complete outgoing response to
the unit plane p_(Rd), on the SAME G_j, and the two transformed fields
agree on E. Boundary zeros and outgoingness are preserved by the
isometry; the entire scattered response is transformed along with
the incident field. Outgoing uniqueness identifies these transformed
fields with U_j[p_(Rd)]. Thus every orbit direction is actually
matched as a consequence of the original single equality. Choose up
to seven distinct orbit directions and apply (3), giving (4).
No measured incident-angle derivative or full Green kernel has been
inferred from one column.

Finally the original two real phases are independent by the accepted
actual-phase entrance in aa913544e84338bb. They lie in C_R, and their
complex equivalents U,bar U lie in C_C. If N=2, (2) forces equality
with those spans, proving (5). This does not state that all formal
solutions are actual: it identifies the actual space because two
independent actual columns already attain its upper bound.

## Status and the next unpaid arrow

This proof uses only accepted facts aa913544e84338bb,
2c98210dc59fde04, and edce6d1507222d53 at the explicit carrying scopes
above; all new elementary field and finite-input arguments are written
inside this manuscript. The exposed source drafts and the earlier
unverified seven-direction finding are not used as accepted premises.

This is a stronger rank-sensitive consumer of the accepted formal
theorem. It still requires actual common symmetries to obtain more
directions from the original data. For a generic asymmetric original
pair, s=1 supplies only N>=2. Nothing here constructs a third common
field or forces the original farfield F to be a common regular input.
The separate complete-source debt K F=[F_1,F_2]delta_d remains unpaid.
The branch P identically zero has no finite N in this argument.
General CB, SC, and uncovered N/X remain OPEN.

No mathematical computation, physical counterpair, new mode/radius
search, wall deformation, helper, or second native call was used.
