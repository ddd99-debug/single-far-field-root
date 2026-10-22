# B2: actual-fluid phase-current propagation

Status: exploratory candidate; no native submission or accepted-fact claim.
Absolute stop: 2026-10-13T03:33:50.871359Z.

## First saved formula (2026-10-13T03:12 UTC)

Let U solve (Delta+k^2)U=0 in its actual connected exterior, U=0 on
a smooth wall patch. Choose the wall normal nu into the fluid, signed
normal coordinate t>0, H=div(nu), and q=partial_nu U. Then

    U(y,t)=t q(y)-(H(y)/2)t^2 q(y)
      +(t^3/6)[(H^2+|A|^2-k^2)q-Delta_Gamma q](y)+O(t^4).

Writing J=Im(conj(U) grad U), the first phase-sensitive wall coefficients are

    J_parallel(y,t)=t^2 Im(conj(q) grad_Gamma q)+O(t^3),
    J_nu(y,t)=-(t^3/3) div_Gamma Im(conj(q) grad_Gamma q)+O(t^4).

These follow by differentiating the Fermi-coordinate Helmholtz equation;
the coefficients multiplying q are real and hence drop out of the current.
The expansion is one-sided in real fluid. It does not continue U into material.

First intended consumer: if the entire tangential source current
Im(conj(q) grad_Gamma q) vanished on a nonempty open wall patch where q is
nonzero, q would have constant complex phase there. Boundary Cauchy uniqueness
would force the corresponding real phase of U to vanish throughout the actual
connected exterior, contradicting the unit plane wave at infinity.

First unpaid arrow: the two-wall transverse jet conditions have not been shown
to force this source-current vanishing on an open two-dimensional wall patch.
Vanishing on the one-dimensional intersection curve is insufficient.

Later refinement, proved below in §§2–3: flatness of the whole source-current
jet at even ONE original wall point is already impossible. The opening
paragraph records the first saved formula, not the final strength of the consumer.

## 1. Complete physical scope and an existing dependency

Fix k>0 and d in S^2 before choosing a nonempty bounded smooth one-sided
obstacle D, with connected G=R^3 minus closure(D). Let

    U(x)=exp(ik d.x)+s(x),  (Delta+k^2)U=0 in G,  U=0 on Gamma,

where s is the actual outgoing scattered field and s=O(|x|^-1).
All derivatives below are actual fluid-side limits at the original wall.
No analyticity of Gamma, nonresonance, topology beyond this scope, or
additional incidence is imposed. The CB class is included.

We use the finite-boundary-order lemma proved in C044/P, reproduced also
in the locally stored accepted fact f240adcc527d81d1, proof §1:
a real nonzero Helmholtz solution, smooth to a smooth zero-Dirichlet wall,
cannot have zero full Taylor jet at any wall point. The complete weighted
frequency proof was read; its local statement is independent of the
third-angle hypotheses of that fact's main theorem. The proof uses the
harmonic lift and actual one-sided domains, not analytic walls.

For every theta, w_theta=Im(exp(-i theta)U) is nonzero on every nonempty
open subset of G. Otherwise interior unique continuation in connected G
would make it identically zero, while on x=r d,

    w_theta(r d)=sin(kr-theta)+O(r^-1).

Choosing r=(theta+pi/2+2 pi n)/k with n sufficiently large contradicts
this identity. Thus the finite-boundary-order lemma applies separately
to EVERY constant real phase of this one actual U. It introduces no new
measured incident field.

## 2. Finite-jet rank of the complete original source

**Candidate proposition.** At each y in Gamma the complex tangential
Taylor coefficients of q=partial_nu U span C over R. Equivalently there
are finite tangential multiindices alpha,beta, in any smooth wall chart,
such that

    Im(conj(partial^alpha q(y)) partial^beta q(y)) != 0.       (2.1)

The finite order may depend on y and on U. On the entire compact Gamma
there nevertheless exist a finite N and c>0, depending on this actual
field and geometry, such that for every y and every real theta,

    sum_(r=0)^N |nabla_Gamma^r Im(exp(-i theta)q)(y)|^2 >= c. (2.2)

These are qualitative necessary conditions, not a geometry-uniform
estimate or a uniqueness theorem for two obstacles.

*Proof.* Use a fluid collar F(y,t)=y+t nu(y), t>=0. In any smooth chart,

    U_tt+H_t U_t+Delta_(Gamma_t) U+k^2 U=0.                 (2.3)

All coefficients are real and smooth. The t=0 data are U=0 and U_t=q.
If all tangential jets of Im(exp(-i theta)q) vanish at y, differentiating
(2.3) recursively in t expresses every higher t-derivative jet through
these zero data and lower derivatives. Induction on the number of normal
derivatives, with arbitrary tangential differentiation, makes the complete
jet of w_theta zero at y. Coordinate changes preserve this flatness.
The finite-boundary-order lemma contradicts §1.

If the span of all complex q-jets were a real line, or zero, some theta
would annihilate their imaginary parts, giving precisely this contradiction.
This proves (2.1). For compactness, let q_R=Re q, q_I=Im q and define the
2 by 2 real Gram matrix

    G_N(y)_(ab)=sum_(r=0)^N <nabla^r q_a,nabla^r q_b>,
    a,b in {R,I}.                                        (2.4)

At each y, some finite N gives a positive definite matrix by (2.1).
Positivity persists in a neighborhood. A finite cover and increasing N
give one positive definite G_N on Gamma. Its least eigenvalue has a
positive minimum c, proving (2.2). Covariant and coordinate derivatives
generate the same finite-jet span because their transition is triangular
with real coefficients. This argument never requires convergence of jets.

## 3. First surviving phase-current determinant, including critical points

Use the intrinsic one-form

    kappa_q=Im(conj(q) d_Gamma q),  K=kappa_q^sharp.        (3.1)

**Candidate consequence.** kappa_q cannot be flat at ANY y in Gamma.
In particular it cannot vanish on an open wall patch. There exist finite
M and c_K>0 for this entire physical wall such that

    sum_(r=0)^M |nabla_Gamma^r kappa_q(y)|^2 >= c_K
    for every y in Gamma.                               (3.2)

Here is an explicit first nonzero term rather than merely a rank assertion.
Center smooth wall coordinates z=(z1,z2) at y and let P_m be the first
nonzero homogeneous Taylor term of q. Set

    Omega_(2m-1)=Im(conj(P_m) dP_m).                       (3.3)

If this polynomial one-form is nonzero, it is the first nonzero homogeneous
term of kappa_q. For m=0 it is zero and the next case applies. If (3.3)
is zero, P_m has a single constant complex phase. To see this, write
P_m=A+iB with real homogeneous polynomials. On any open ball where A!=0,
A dB-B dA=0 makes B/A constant; polynomial identity makes B=cA globally.
If A=0 identically, rotate by pi/2 first.

Choose a constant phase so that the leading term is a nonzero real
polynomial A_m. By §2 the imaginary Taylor series is not identically zero.
Let B_n be its first nonzero homogeneous term; necessarily n>m. Then

    kappa_q=A_m dB_n-B_n dA_m+terms of degree >=m+n,
    i_Euler(kappa_q)=(n-m)A_m B_n+terms of degree >m+n,     (3.4)

where E=z1 partial_z1+z2 partial_z2. The displayed product is nonzero
because n>m and real polynomial rings have no zero divisors. Thus the
one-form has a nonzero finite homogeneous term of degree m+n-1.
Taylor's theorem for smooth functions, not analyticity, justifies all
degree comparisons. Compactness exactly as in §2 gives (3.2).

This supplies a precise original-source consumer: if a geometric two-wall
argument forces all jets of (3.1) to vanish at even ONE original wall point,
it contradicts the fixed unit plane. An open-patch condition suffices too,
but is not required once the finite-boundary-order dependency is retained.

## 4. Actual-fluid current and the wall-to-fluid identity

Set J=Im(conj(U) grad U). Since k is real,

    div J=Im(conj(U) Delta U+grad(conj(U)).grad U)=0        (4.1)

throughout the actual G. Let S=d nu be the wall shape operator,
H=tr S, and Gamma_t its parallel wall. The collar metric is
g_t(v,w)=g((I+tS)v,(I+tS)w), so H_t=tr[S(I+tS)^-1] and
partial_t H_t|_0=-tr(S^2)=-|A|^2. Differentiating (2.3), using
U|_0=0 and all its tangential derivatives zero, gives

    U_t|_0=q,
    U_tt|_0=-Hq,
    U_ttt|_0=(H^2+|A|^2-k^2)q-Delta_Gamma q.              (4.2)

This proves the first saved expansion. All remainders hold smoothly on
compact wall patches, with as many fixed tangential derivatives as needed.
The collar pullback of the tangential current one-form satisfies

    Im(conj(U) d_y U)=t^2 kappa_q+O(t^3),                 (4.3)
    J.n(y)=Im(conj(U) U_t)
           =-(t^3/3) Im(conj(q) Delta_Gamma q)+O(t^4)
           =-(t^3/3) div_Gamma K+O(t^4).                 (4.4)

Indeed in U=tq+t^2 a+t^3 b+..., a=-(H/2)q has a real multiplier,
and the cubic current coefficient is 2 Im(conj(q)b); (4.2) yields (4.4).
In (4.3) conversion from covectors to physical tangential vectors changes
only higher powers of t. Equation (4.4) also checks (4.1): the first
normal divergence 3t^2[-div K/3] cancels tangential t^2 div K.

Therefore a mandatory finite mixed source jet produces a genuine current
coefficient on the real fluid side. This statement does not assert that
the sign of div K is fixed, that its surface integral is nonzero, or that
a source density may be freely prescribed.

## 5. Arbitrary exposed transverse curves: complete source coefficient identities

Now assume an actual same-far-field original pair and an exposed transverse
curve C. Equality is used only in the unbounded common exterior E.
Approaching the curve through its actual common-fluid quadrant makes all
one-sided Cartesian jets agree. On each own zero wall the gradient is
q_j nu_j. Distinct normals therefore imply

    grad U_1=grad U_2=0 on C, and q_1=q_2=0 on C.         (5.1)

Use smooth wall coordinates (s,r), s arclength on C and r=0 the curve.
A signed tubular coordinate r exists around the whole closed C in each
oriented wall, since the conormal is given globally by nu_j cross gamma'.
No analyticity is used. Define the actual coefficient functions

    a_l(s)=(1/l!) partial_r^l q(s,0), l>=1.

For every finite Taylor order the following coefficient identities are
exact; the infinite notation names jets, not a convergent expansion:

    q(s,r) ~ sum_(l>=1) a_l(s) r^l,
    kappa_q,r ~ sum_(i<j) (j-i)D_ij(s) r^(i+j-1),
    kappa_q,s ~ sum_(i,j>=1) E_ij(s) r^(i+j),              (5.2)
    D_ij=Im(conj(a_i)a_j), E_ij=Im(conj(a_i)a_j'),
    D_ij'=E_ij-E_ji.                                     (5.3)

These are intrinsic source-current components as a one-form, so there is
no suppressed inverse-metric term. They follow by multiplying finite Taylor
polynomials and differentiating the actual q. In differential-form language,

    d kappa_q=2 d(Re q) wedge d(Im q).                     (5.4)

Equations (5.2)–(5.4) retain all orders, including higher resonant amplitudes.
The requirement from §§2–3 is: at EVERY point of C, at least one finite
mixed s,r derivative of (5.2) survives. The identity kappa_q|_C=0 is
automatic from q|_C=0 and has no exclusion content.

If on a connected arc a fixed phase rotation gives

    Re q=A(s)r^a+O(r^(a+1)),
    Im q=B(s)r^b+O(r^(b+1)),    1<=a<b, A B !=0,

then the FIRST two-phase source determinant has the explicit form

    kappa_q,r=(b-a)AB r^(a+b-1)+O(r^(a+b)),
    kappa_q,s=(AB'-BA') r^(a+b)+O(r^(a+b+1)).              (5.5)

In particular a constant phase of the first amplitude has not erased the
source current: a higher surviving phase produces a nonzero transverse
wall component. This remains a finite-order statement of the actual source.

## 6. What a genuine curve transport propagates, and its retained forcing

This section tests the proposed B1 recurrence mechanism after author exposure.
Its general Fermi formula and recurrence have real smooth coefficients.
Suppose a particular scalar amplitude equation on a regular arc has been
proved in the form

    sum_(j=0)^r c_j(s) A^(j)(s)=F(s), c_r(s)!=0,

with all c_j real. Put Y=(A,A',...,A^(r-1))^T and
f=e_r F/c_r. Then Y'=B Y+f for the real companion matrix B.
The complete two-phase antisymmetric matrix

    W_ab=Im(conj(Y_a)Y_b)

satisfies the exact transport equation

    W'=B W+W B^T+Im(conj(f)Y^T+conj(Y)f^T).              (6.1)

For two separate amplitudes obeying Y_m'=B_m Y_m+f_m and
Y_n'=B_n Y_n+f_n, their mixed determinant matrix obeys

    M_mn'=B_m M_mn+M_mn B_n^T
          +Im(conj(f_m)Y_n^T+conj(Y_m)f_n^T),
    M_mn=Im(conj(Y_m)Y_n^T).                              (6.2)

These follow directly by the product rule and reality of the coefficient
matrices. They hold for the actual amplitudes whenever their full equations
hold; no fictitious homogeneous replacement is made for a forced higher row.

When f=0, a real fundamental matrix Phi yields

    W(s)=Phi(s,s0) W(s0) Phi(s,s0)^T.                     (6.3)

Thus zero two-phase rank propagates on that regular connected arc, and
nonzero rank cannot disappear there. For a whole regular closed curve,
periodicity imposes W(0)=M W(0) M^T, with M the real monodromy.
For a second-order scalar equation,

    w=Im(conj(A)A'),
    w'=-(c_1/c_2)w+Im(conj(A)F)/c_2.                    (6.4)

In the homogeneous case its full-loop condition is
[exp(-integral_C c_1/c_2)-1]w(0)=0. For r=1 every homogeneous
amplitude has constant phase, but (6.2) allows a mixed determinant between
different onset degrees. Zeros of c_r cannot be crossed by division; the
undivided smooth equations and actual jets must be retained there.

Applied to B1: the first nonzero normal degree of a fixed real phase
projection has a homogeneous leading equation. A later resonant amplitude
of the original complex field generally has lower-state forcing. Hence
(6.3) alone does NOT propagate rank one through the complete coefficient
tower; the last terms of (6.1)–(6.2) and new homogeneous freedoms remain.

One exact sufficient but unpaid criterion can be formulated without any
analytic continuation. Let V be the real two-dimensional span of Re U and
Im U, and filter V by vanishing of its normal sections through each degree
on the WHOLE C. The first-section map on each successive quotient is
injective into the real smooth periodic kernel of its leading compatibility
operator L_n. The intersection of this descending filtration is zero:
otherwise a nonzero real phase would have every section zero on C, all
its tangential derivatives zero, and a zero full jet at every point, forbidden
by §1. Thus

    2=dim_R V <= sum_(n admissible) dim_R ker_per(L_n).    (6.5)

In particular a proved upper bound of one would exclude the actual pair.
This is a precise physical consumer, not a proved bound for arbitrary geometry.
B1's displayed recurrence itself supplies no such bound or pointwise rank-one
conclusion. Its operator-order refinement, still being checked by B1, is not
used as a premise here.

## 7. Explicit first surviving source determinant along an entire old orthogonal loop

We now apply the already accepted exact statement e134fee5ad2d6fa8, part B;
this is a scoped consequence, not a reproof or resubmission of that fact.
Assume its exposed orthogonal closed curve and nowhere-zero frame twist tau.
Write delta=beta_1-beta_2 in its exact wall graph coordinates. After one
constant phase rotation the real and imaginary physical components have
distinct even transverse orders m<n, with nonzero real amplitudes a_m,a_n
everywhere on C. The accepted leading equations give

    a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau), l=m,n.        (7.1)

The leading sources on wall 2 have coefficients A=m a_m, B=n a_n
and source exponents a=m-1, b=n-1. On wall 1 the coefficients are
A=-m(-1)^(m/2)a_m, B=-n(-1)^(n/2)a_n. In each case the constant real
multipliers leave (7.1) unchanged. Let D=AB. Then

    D'=[-tau'/tau+(m+n+2)delta/(6tau)]D,                 (7.2)
    AB'-BA'=(n-m)delta D/(6tau),                         (7.3)

and the complete first surviving source-current coefficients are

    kappa_q,r=(n-m)D r^(m+n-3)+O(r^(m+n-2)),
    kappa_q,s=(n-m)delta D/(6tau) r^(m+n-2)
                 +O(r^(m+n-1)).                        (7.4)

Every term here is attached to the actual physical source on the original
wall. D is nowhere zero on the WHOLE closed curve. The explicit solution is

    D(s)=D(0)|tau(0)|/|tau(s)|
       * exp[(m+n+2)/6 * integral_0^s delta/tau].          (7.5)

Thus periodicity recovers only the existing condition integral_C delta/tau=0.
It supplies no new exclusion after that condition has been met. More strongly,
at every point on either original wall curve the mandatory determinant is

    Im(conj(partial_r^(m-1)q) partial_r^(n-1)q)
       =(m-1)!(n-1)! D !=0.                             (7.6)

The possible real higher terms at degree n-1 do not affect (7.6).
This explicitly shows why the first-amplitude constant-phase condition does
not force source rank one. No assumption that arbitrary amplitudes in (7.1)
realize a physical pair is made. The original conditional physical pair is
the only source of these amplitudes.

## 8. Local audit against the exact C055 smooth-wall model

C055/P §§7–10 already supplies the full local field
U=e^(iks)v(x,y), v=xy+h(x,y), with h flat at (0,0), on both actual local
exterior sides of its smooth sheets. This is not a bounded scattering pair,
and its intersection is a local line rather than the required closed C.
It is used here only as a minimal check of a purported LOCAL recurrence
implication. On its first wall, in the coordinate r=x,

    q(s,r)=e^(iks)[r+flat(r)],
    Im(conj(q_r(s,0)) q_sr(s,0))=k,
    kappa_q,s=k[r+flat(r)]^2, kappa_q,r=0.                (8.1)

The square-root normal factor in C055 is 1+flat and is included in the flat
term. Thus the exact local two-wall PDE and all common jets coexist with
rank-two source jets at EVERY point of the edge. The complete two-phase
recurrence cannot force local rank one in arbitrary smooth geometry alone.
This does not disprove a global closed-curve or original outgoing argument.

## 9. Propagation domains and the remaining original-pair arrow

The actual-domain logical chain established here is

    original unit plane + outgoing O(1/r)
      -> every nonzero real phase is nontrivial on connected G
      -> finite boundary order on each original smooth wall
      -> source jets have rank two at every wall point
      -> finite nonzero phase-current jet there
      -> actual one-sided fluid-current coefficient via (4.3).

Boundary Cauchy uniqueness is used only on an original fluid side; interior
continuation runs through that same connected G. Equal fields are asserted
only on E, never on a hidden common-fluid component. Smooth Taylor devices
across a wall are not Helmholtz fields in material. C055 prevents promoting
these edge jets to an analytic full neighborhood. C076's successful
closed-restriction-space propagation is a different, stronger premise and
cannot be applied to this unclosed general coefficient system.

The full-wall compactness in (2.2) and (3.2) retains every original source
point, but its constants depend on U. It does not transport a relation
from C to a wall patch or remove source terms in other fluid components.

FIRST UNPAID ARROW, now sharpened: derive from the complete arbitrary-angle
two-wall geometry and the original global matching a relation which forces
rank one of the whole source jet at some point, or prove an equivalent
dimension bound such as the upper bound one in (6.5). The existing first
amplitude transport does not do this; (7.4) gives its precise surviving mixed
source current. General X, general N, CB and SC remain unresolved by this body.

## 10. A quantitative whole-wall consequence of the finite source jets

The compactness conclusion is not merely a pointwise nonzero assertion.
There are constants C,epsilon_0>0 and integers N_0,M_0>=1, depending on
this particular actual U and its entire wall, such that, for every theta
and 0<epsilon<=epsilon_0,

    area{y in Gamma: |Im(e^(-i theta)q(y))|<=epsilon}
         <= C epsilon^(1/N_0),                          (10.1)
    area{y in Gamma: |kappa_q(y)|<=epsilon}
         <= C epsilon^(1/M_0).                          (10.2)

Consequently the source cannot lie in any fixed complex phase line on
a positive-area subset of the wall, and kappa_q!=0 at almost every wall
point. This does NOT say it is nonzero on C: C has surface area zero and
(5.1) forces the opposite. The constants are not uniform over CB and do
not supply the still-missing source budget or rank-collapse condition.

Here is a proof without boundary analyticity or a statement about nodal
strata. For a real C^r function f on an interval with |f^(r)|>=a>0,
r>=1, the elementary sublevel estimate is

    length{|f|<=epsilon} <= C_r (epsilon/a)^(1/r).        (10.3)

To verify it, let the set on the left have length ell>0. Select r+1
points from its closure at successive measure quantiles, perturbed if
needed, so every two consecutive selected points are at least ell/(2r)
apart. The order-r divided difference is bounded above by
(r+1)epsilon(2r/ell)^r. Repeated Rolle's theorem identifies it with
f^(r)(xi)/r! at some intermediate xi, whose modulus is at least a/r!.
Rearrangement gives (10.3). Approximation handles measure-zero endpoints.

For (10.1), every (y,theta) in the compact Gamma times circle has some
nonzero finite coordinate derivative of f_theta=Im(e^(-i theta)q), by §2.
If its order is r>=1, a nonzero symmetric derivative polynomial supplies
a fixed direction v for which partial_v^r f_theta!=0. Shrink to a
rectangular coordinate patch and theta interval where its modulus is
bounded below. If a derivative of order zero suffices, |f_theta| already
has a positive lower bound on that patch. Finite product patches cover
Gamma times circle; their orders have a finite maximum N_0. For fixed
theta, integrate (10.3) along the chosen direction, using the uniform
lower derivative bound and then Fubini in the other wall coordinate.
The smooth surface Jacobians are uniformly bounded on these finitely
many smaller rectangles. Summing, and using epsilon^(1/r)<=epsilon^(1/N_0)
for epsilon<=1 and r<=N_0, proves (10.1), with zero-order patches empty
below a common positive threshold.

For (10.2), apply the same argument on the compact wall using §3 to find
a finite directional derivative of some real coordinate component of
kappa_q at every point. On each rectangle |kappa_q|<=epsilon implies
that this coordinate component has modulus <=C_patch epsilon. This
changes the constant in (10.3) only. A finite cover proves (10.2).
Taking epsilon down to zero gives the two area-zero conclusions by
continuity from above of finite surface measure.

This addition concerns the same original source current, and has not yet
received the R2 reconstruction that checked §§1–7. It remains a candidate.

## Appendix A. Exact finite-boundary-order premise, carried for downstream checking

This is the carrying local argument from C044/P and f240/P §1, included so
a downstream package does not cite a planar-third-angle main statement as
though it stated the general lemma used in §2. It is not a new theorem claim.

Let v be real harmonic and smooth on a one-sided smooth graph domain
Omega={x_n>f(x')}, with v=0 on its graph, f(0)=Df(0)=0, and |D^2 f|<=M.
Assume v is nonzero on every interior open subset of this chart. For an
interior center y and a radius t remaining in the chart, write X=x-y,
w=t^2-|X|^2 and integrate only over Omega intersect B_t(y). Set

    H_y=integral v^2 w,
    I_y=integral |grad v|^2 w^2,
    J_y=integral (X.grad v)^2 w.

The graph zero trace and the spherical zero weight remove the corresponding
boundary terms. Integrating div(v grad v w^2) and div(X v^2 w) gives

    I_y=4 integral v(X.grad v)w,
    H_y'=(n+2)H_y/t+I_y/(2t).                             (A.1)

Use div(|grad v|^2 X-2(X.grad v)grad v)=(n-2)|grad v|^2
and the zero-Dirichlet graph identity grad v=(partial_nu v)nu, where nu is
outward from Omega. Integration against w^2 gives

    t I_y'=(n+2)I_y+8J_y+B_y,
    B_y=integral_(graph intersect B_t(y))
                (X.nu)|grad v|^2 w^2.                  (A.2)

The sign is essential: the displayed Rellich vector has graph flux
-(X.nu)|grad v|^2, which produces the PLUS B_y in (A.2).
These formulas can first be taken at regular radii and then integrated,
since the weighted integrals are absolutely continuous. H_y>0. Cauchy–
Schwarz gives I_y^2<=16 H_y J_y. Thus where X.nu>=0 on the graph,

    (I_y/H_y)'=B_y/(tH_y)+8J_y/(tH_y)-(I_y/H_y)^2/(2t)>=0.

Together with (A.1), log H_y is convex in log t.

To obtain signed ranges at all small scales about the original boundary
point, fix A>M+1, put a=A r^2 and y=a e_n. At graph points with |x|<=r,

    (x-y).nu=[x'.Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0,

since |x'.Df-f|<=M|x'|^2/2. Therefore the frequency monotonicity holds
for this center up to t=r-a. Define

    G(r)=integral_(Omega intersect B_r(0)) v^2(r^2-|x|^2).

The pointwise weight comparison
(t^2-|x-y|^2)_+ <= ((t+a)^2-|x|^2)_+
and its reversed-center version imply, with
t1=r/4-a, t2=r/2+a, t3=r-a,

    H_y(t1)<=G(r/4), H_y(t2)>=G(r/2), H_y(t3)<=G(r).

All these radii are positive and ordered for small r. Convexity yields

    log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)],
    L(eps)=log[(1/2+eps)/(1/4-eps)]
           /log[(1-eps)/(1/2+eps)] <= 1+C eps.            (A.3)

For r_j=2^-j r0, F_j=log[G(r_j)/G(r_(j+1))]>=0 obeys
F_(j+1)<=L(A r_j)F_j. The product of these factors is bounded by
exp(C A sum_j r_j)<infinity. Hence F_j<=C_* uniformly, and
G(r_j)>=G(r0)exp(-j C_*). Monotonicity interpolates a fixed lower
power bound G(r)>=c r^N at all sufficiently small r.

If the full Taylor jet of v at 0 vanished, smoothness would instead give
G(r)=O(r^(2q+n+2)) for every q. This contradicts the fixed power lower
bound. Thus v has finite boundary vanishing order.

For a real Helmholtz w in three dimensions, v(x,z)=exp(kz)w(x) is harmonic
in the four-dimensional product one-sided chart. It is smooth to the
product graph and zero there; a zero full jet of w would give one for v.
The same argument therefore proves the precise lemma used above. Every
phase w_theta in §1 meets its nontriviality hypothesis by the original
unit-plane asymptotic and connected actual-fluid continuation. No analytic
wall, extension through material, spectral gap, or simple eigenvalue is
part of this premise.
