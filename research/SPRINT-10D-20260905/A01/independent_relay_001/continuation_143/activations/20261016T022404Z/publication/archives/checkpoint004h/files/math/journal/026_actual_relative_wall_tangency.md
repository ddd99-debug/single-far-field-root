# Actual relative-wall tangency: a new local-to-global attempt

AUTHOR_RESEARCH, written after the four-hour time mark in the SAME activation.
No independent acceptance is asserted. This changes the internal method,
not the reference K, original plane wave, competitor class of T_Q1, or clock.
The proposed result is an explicitly restricted competitor exclusion.

## 1. Exact candidate and the input absent from the source-cut equivalence

Keep P(y)=sum(y_i^2+y_i^4)-1, K={P<0}, the fixed kappa>0 and coefficient-one
p=exp(i kappa delta.y). Suppose an actual task-admissible smooth CB D has
the same full complex far field. The candidate is:

    [D subset K OR K subset D] AND [partial D meets partial K]
                       => D=K.                            (T1)

Containment here concerns open materials and permits boundary contact.
No such containment is added to T_Q1. Proper strictly separated nested
competitors, disjoint walls, transverse crossing competitors and hidden
patches are not settled by (T1).

The new input is the REAL elliptic leading Taylor polynomial of the
ACTUAL reference field at a contact, after analytic boundary regularity
has been proved. It is not a compact-source identity. On the real quartic

    grad P=(2y_i+4y_i^3)_i,  Hess P=diag(2+12y_i^2),
    chi=sum_i(2y_i+4y_i^3)^2>0.                           (T2)

Indeed grad P=0 over the reals only at0, where P=-1. The real surface is
analytic and regular, and K is strictly convex. Locally the actual field
then has u_K=P A, with gamma_K=sqrt(chi) A|_(P=0). No nonvanishing of
gamma_K at the contact will be assumed. The analytic premise in this
sentence is paid in section2, not borrowed from C048's smooth regularity
or from the excluded quotient supplement of packet001.

## 2. Paying actual analytic boundary regularity

The complete C048 Appendix F supplies the actual H1 exterior solution,
smoothness up to this fixed wall, outgoing decay and Rellich. It does not
supply the analytic upgrade. Here is a direct local upgrade for this use.

At any real point of partial K, choose an orthogonal real frame with
nonzero normal derivative of P. The analytic implicit chart follows from
the polynomial P and (T2). Its Euclidean normal map

    X(t,r)=X_0(t)+r nu(t),             t in R2,

is analytic with nonzero Jacobian on a sufficiently small box. The real
normal satisfies nu.nu=1; after decreasing the complex box the same
analytic square root used to define nu remains nonzero. The coefficients
therefore have Cauchy bounds A B^j j! for all total orders j, for finite
A,B determined by this explicit polynomial chart and its nonzero Jacobian.
This is ordinary local chart geometry, not an unknown field continuation
norm. On the real half box the metric is uniformly positive definite.

Write v(t,r)=u_K(X(t,r)), r>=0. It is the ACTUAL smooth solution, with
v(t,0)=0, of a divergence-form elliptic equation

    partial_i(a^{ij} partial_j v)+c v=0,                 (T3)

where a is real positive definite, c=kappa^2 J, J is the positive metric
Jacobian, and all coefficients have the preceding analytic bounds. Its
nondivergence form has coefficient1 on partial_r^2 and no mixed normal
second derivative:

    v_rr+b v_r+g^{ab}v_ab+c^a v_a+kappa^2 v=0.           (T4)

All constants below depend on the fixed chart, fixed kappa and its real
ellipticity bound. The input field norm is M=||v||_(H1(Q_R^+)), bounded
by the actual fixed-annular H1 norm from the positive exterior problem.
No estimate of an already continued complex field is an input.

For E_m(s)=max_(|alpha|=m)||D_t^alpha v||_(H1(Q_s^+)), tangential
differentiation of (T3), a cutoff between Q_s^+ and Q_S^+, and testing
against the conjugate cutoff solution give

 E_m(s) <= C[(S-s)^(-1)+1+kappa] E_(m-1)(S)
          +C sum_(j=1)^m binom(m,j) A B^j j! E_(m-j)(S). (T5)

Here m>=1; E_0 is bounded by M. To verify the derivative orders, the
commutator is the divergence of

    sum_(0<beta<=alpha) binom(alpha,beta)
              (D_t^beta a^{ij}) partial_j D_t^(alpha-beta) v,

plus the corresponding zeroth-order coefficient terms. Its H^(-1) norm
uses only E_(m-|beta|), not an extra normal derivative. The tested
principal term controls the gradient; cutoff terms are absorbed by
Young's inequality. The possibly negative Helmholtz energy contributes
only C(1+kappa)||D_t^alpha v||_L2. This L2 norm is bounded by E_(m-1)
by taking one tangential derivative last. Summing coefficients at fixed
|beta| uses sum_(|beta|=j,beta<=alpha)binom(alpha,beta)=binom(m,j).
Tangential differentiated traces are zero on r=0, so there is no wall
boundary term. Cutoffs vanish on the other faces. These observations give
(T5) directly from integration by parts for the actual smooth solution.

Fix r<R and an integer N. Use N nested half boxes with spacing
eta=(R-r)/N. Induction for 0<=m<=N in (T5) gives

    E_m(R-m eta) <= M [C_0 N/(R-r)]^m.                   (T6)

Choose C_0 large compared with C,A,B(R-r),1+kappa, independently of N.
Indeed binom(m,j)j!<=N^j, and each j-th commutator divided by the proposed
right side is bounded by C A[B(R-r)/C_0]^j. This is a geometric sum made
less than, say,1/2; the cutoff and zeroth-order terms consume the other
half. Lower-index norms may be taken on their larger inductive boxes.
At m=N, N^N<=e^N N! yields

    E_N(r) <= M [e C_0/(R-r)]^N N!.                    (T7)

Next recover ALL normal orders from (T4). On a fixed smaller half box,
write H for an enlarged constant in (T7). Differentiating (T4) l-2 times
normally and alpha times tangentially gives, by induction on l,

 ||partial_r^l D_t^alpha v||_L2
       <= M_1 a^l H^(l+|alpha|) (l+|alpha|)!,            (T8)

for fixed a,H and every l,alpha. The cases l=0,1 follow from (T7).
The undifferentiated g^{ab} v_ab term uses normal order l-2, the same
total order, and costs a^(-2); choose a sufficiently large. A coefficient
derivative of total order j costs B^j j! but lowers the field's total
order by j. Summing its normal and tangential splits uses Vandermonde;
the factorial ratio is at most

    binom(n-2,j) j! (n-j)!/n! <=1,     n=l+|alpha|.

Thus H sufficiently large compared with B makes these terms a convergent
geometric sum. The first- and zeroth-order terms gain at least one power
of H^(-1). There is no term of normal order l or l+1 on the right of the
normal-recovery equation. This proves (T8), including all coefficient
derivatives and the kappa^2 term.

Fixed-box Sobolev embedding applied with two further derivatives gives
supremum bounds M_2 C_2^n n! for every derivative of total order n on a
still smaller CLOSED half box. The factors (n+2)!/n! are absorbed in C_2^n.
Taylor's formula along segments in the half box now has a remainder
tending to zero geometrically in a sufficiently small neighborhood of a
boundary point. The Taylor series therefore extends v across r=0 as a
real analytic function, and then as a holomorphic germ in three complex
variables. It solves the original Helmholtz equation by the identity
theorem and agrees with the original actual field on the exterior side.
Its zero trace gives analytic division by the regular defining function P.

This proof uses actual smoothness and H1 input, a real elliptic boundary,
and factorial estimates. It does not use a Wick solution, a future imposed
zero trace, analytic D, or a source-cycle continuation. It does not revive
the unproved all-Q or quotient-pole supplement of packet001.

## 3. A real harmonic polynomial cannot have a repeated real normal factor

If a nonzero homogeneous polynomial H over C is harmonic for the real
Euclidean Laplacian, no nonzero REAL linear form l can satisfy l^2|H.
Rotate and scale so l=x_3. If H=x_3^m Q, m>=2, then the coefficient of
the lowest possible power x_3^(m-2) in Delta H is m(m-1)Q(t,0).
It follows that x_3 divides Q. Repeating increases the power indefinitely,
contradicting finite degree. This proof also applies to complex coefficients.

The word REAL is essential: (x_1+i x_2)^2 is harmonic. Thus this argument
is not transferred to a complex characteristic wall or to chi(Y)>0.

## 4. One-sided contact lemma without analyticity of the second wall

Let u be a nontrivial analytic solution of (Delta+kappa^2)u=0 on a real
neighborhood of a regular analytic zero hypersurface S. Let a C1 zero
hypersurface T be locally a graph on one side of S and touch S. Then T
and S coincide in a neighborhood of the contact. Smoothness in the task
is more than is needed for this local lemma.

Use an analytic graph coordinate tau transverse to S, so S={tau=0} and
u=tau A(t,tau) with analytic A. Write T={tau=f(t)}, with f C1, of one sign,
and f(t*)=0. Suppose f is not identically zero on any neighborhood of t*.
Let U={f!=0}. Pick a in U sufficiently close to t*, and take a nearest
point b in the closed zero set Z={f=0}. The distance is positive and at
most |a-t*|. By taking a close enough, the closed distance ball is wholly
inside the graph chart. Its open ball B(a,|a-b|) is contained in U.

Since f has one sign, f(b)=0 implies Df(b)=0. For every tangent vector
v with (a-b).v>0 and all sufficiently small s>0, b+s v lies in that open
ball. Therefore f(b+s v)!=0 and

    A(b+s v, f(b+s v))=0,        f(b+s v)=o(s).           (T9)

The analytic function A has a first nonzero homogeneous Taylor polynomial
A_m at b. It cannot vanish to all orders, since that would make u zero on
an open set and hence identically zero. Equation(T9) gives

    A_m(v,0)=0 for every v in an open half-space.         (T10)

Thus the polynomial A_m(t,0) vanishes identically and A_m is divisible
by the real normal linear coordinate. Choose physical orthonormal
coordinates at b. The analytic graph coordinate has leading term a
nonzero multiple of that same real normal coordinate. Consequently the
first nonzero homogeneous Taylor polynomial of u is divisible by its
square. The Helmholtz equation makes that first polynomial harmonic:
the kappa^2 term has two orders higher than its leading Laplacian. This
contradicts section3. The assumed noncoincidence arbitrarily near t*
was impossible, proving the lemma.

The interior distance ball is important. It avoids an unproved claim that
an arbitrary open noncoincidence set has a cone at the originally chosen
contact. It supplies a nearby contact b with the needed open cone. No
analytic stratification or analyticity of f is invoked. Z may have a flat
part, a complicated boundary, or contain an open set; all are retained.

## 5. Actual-fluid identification for the two nested cases

Suppose first D subset K. Then G_K is the legitimate common unbounded
fluid component, so Rellich and unique continuation give u_D=u_K there.
At any contact b choose the full analytic u_K neighborhood from section2.
Both walls are smooth graphs in one physical box; use the reference graph
coordinate tau with K on tau<0. The competitor graph is tau=f(t)<=0.
The local set tau>f(t) is connected to the open set tau>0 by vertical
segments. On this entire local fluid set, u_D and the actual continuation
of u_K agree by unique continuation from tau>0. Continuity to the smooth
D wall gives u_K(t,f(t))=0. The contact lemma therefore applies to the
ACTUAL field. This comparison crosses no material and deletes no hidden
fluid or source. It uses nesting only for the separately stated class.

Suppose instead K subset D. The common unbounded component is G_D,
which is connected by task admissibility. The same argument gives
u_D=u_K there. Near a contact the D graph has f(t)>=0; u_K is physical
on its exterior and has zero trace at that D graph. Its analytic extension
at the reference wall again supplies the lemma.

In either case every point of partial D intersect partial K has a whole
neighborhood where the two surfaces coincide. Their intersection is thus
open and closed in the connected CB boundary partial D, and is nonempty.
It is all of partial D, and local graph equality makes it open and closed
in the connected reference boundary as well. Hence partial D=partial K.
The bounded one-sided materials are then equal: K is connected and its
exterior is connected, while membership in D is constant on each component
off its common boundary; boundedness excludes the exterior component.

Finally, the actual u_K used in section4 is nontrivial at every chart.
If it vanished on a chart, continuation in connected G_K would give
u_K=0 outside K, contradicting u_K=p+O(1/|y|) with |p|=1 on real infinity.
This is where the ORIGINAL coefficient-one incident wave and actual
outgoing solution enter the nontriviality argument. Gamma_K is the actual
normal quotient from section2; it is never replaced by a freely chosen
function and is not assumed nonzero at individual contacts.

## 6. Hostile tests and exact scope

Transverse zero walls of u=x_1 x_2 at kappa=0 do not satisfy one-sided
tangency and are not excluded by section4. More generally a real harmonic
leading polynomial can have several DISTINCT real normal factors; the
proof only forbids a repeated one. Complex repeated null factors are also
allowed and were explicitly excluded from the lemma's real argument.

Two separated nested nodal walls are not contradicted. The proof needs an
actual contact, and says nothing about the intervening eigenfield when the
walls have positive distance. No small kappa, simple eigenvalue, convex D,
star shape, near-reference condition or analytic D has been used.

The quartic enters through the exact (T2), its paid real analytic wall and
the actual reference problem. The local contact argument in fact works
for other analytic elliptic zero walls; it is not claimed to characterize
this quartic or to be globally new. It is a different actual relative-wall
mechanism from universal compact-source identities (H8)-(H10) of024.

For T_Q1 the first remaining arrow is unchanged in substance: a proper
strictly separated or nonnested/hidden competitor still requires an
actual global relative-wall or source-branch obstruction. This candidate
does not identify the post-contact Wick branch or give a far-cycle bound.
No new review is requested by this journal; a complete separate freeze,
including the analytic estimate and actual-fluid comparisons, is required
before any scoped independent verdict.
