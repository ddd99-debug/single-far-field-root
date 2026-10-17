# Complete new carrying proof — C145 packet002

SUBMITTED_AUTHOR_CANDIDATE. Exact scope: STATEMENT_PACKET_002.md. Historical status sentences in the complete derivation records below describe the time each was written. Sections011-012 now supply the endpoint left open in009;013 corrects the exclusive-single-layer reading. No verdict is inherited and T_QN is not proved.

---

Complete source: DERIVATION_009_ACTUAL_SUPPORT_Q_APPROACH.md
# An actual Q approach to a single global support contact

AUTHOR_RESEARCH. This is a new actual open Q path, with a specified
physical field and root lift. Its contact endpoint is NOT yet a paid full
germ. It is not an exclusion of an original pair and does not inherit
review_001. No extra condition on D is imposed.

## Statement and hypotheses

Keep the fixed P, K, kappa, original unit plane and hypothetical equal-data
pair of the TASK. Let r=max{|v_j|: v in closure(D), j=1,2,3}. Then r>0.
Choose an attaining point A and a signed coordinate permutation so that

    A=(r,alpha,beta),     r>=alpha>=beta>=0,
    closure(D) subset {v_1<=r}.

This coordinate change preserves P exactly. The incident direction and
both full phases are transformed covariantly; they are not replaced.
Smoothness gives nu_D(A)=e1. Other points can attain v_1=r; no uniqueness
of the support point, strict convexity, or curvature condition is assumed.

There is an explicit continuous path Y in Q, starting at a real point of
Gamma_K, with the following properties up to a finite endpoint:

    Y=(x,alpha+i B t2,beta+i B t3),
    t2^2+t3^2=1, B>=0, x>r+B.

At the endpoint x=r+B, B>0. Throughout the open path all actual real
sources have their physical principal roots and full U+ and U- germs.
Both continued fields vanish on the local Q germ. At the endpoint the
only real source incidence, even for the whole material closure, is A.
The endpoint quartic is noncharacteristic and its restriction to the
support null leaf has nonzero derivative with positive real part.

The endpoint field germ itself is not included in this statement.

## 1. A source gap for the full supporting tube

In real orthonormal coordinates based at any global support point, write
z_n=nu.(Y-A), z_t for the two tangential coordinates. The open convex set

    T_A={Re z_n > |Im z_t|}

has no restrictions on Im z_n or Re z_t. For any real source v in the
supporting halfspace, set d=Re Y-v and I=Im Y. Then
d_n>=Re z_n>|I_t|. If q_v=(Y-v)^2 were nonpositive real, we would have
d.I=0 and |d|<=|I|. Orthogonality gives

    d_n^2 <= |d|^2 |I_t|^2/|I|^2 <= |I_t|^2,

when I!=0, a contradiction. For I=0, q_v=|d|^2>0 directly.
This inequality is also valid when I_t=0: orthogonality then forces
d_n=0 if I_n!=0. Thus q_v avoids the entire nonpositive real axis.
On every compact subset of T_A the compact actual source wall has a
uniform positive distance from that cut. The principal square root is
therefore holomorphic, with its real positive normalization unchanged.

The original full Green representation, or its already justified exterior
reduction U_sigma=p_sigma-S_sigma q_D^sigma, consequently defines the
actual holomorphic physical fields throughout T_A. This follows by
imaginary contraction to real fluid points and differentiation under the
compact source integral. It includes all source components and densities.
The same argument applies to the full two-layer representation if it is
retained. No replacement of the actual source field is made.

## 2. Explicit imaginary curve

If beta=0, take t=(0,1) in the (2,3) plane and let B increase from0 to
infinity. If alpha=beta>0, take t=(1,-1)/sqrt(2) and again increase B.
In both cases Im P(x,alpha+i B t2,beta+i B t3)=0 identically for real x.

For alpha>beta>0 define

    L(t)=alpha(1+2alpha^2)t2+beta(1+2beta^2)t3,
    C(t)=alpha t2^3+beta t3^3,
    theta0=-atan[alpha(1+2alpha^2)/(beta(1+2beta^2))],
    thetaInf=-atan[(alpha/beta)^(1/3)].

Then -pi/2<theta0<thetaInf<0. Let theta decrease continuously from
theta0 towards thetaInf-pi, set t=(cos theta,sin theta), and put

    B(theta)^2=L(t)/(2 C(t)),   B(theta)>=0.             (1)

On this open angular interval L and C are both negative. Indeed each
has exactly one zero modulo pi: the displayed theta0 and thetaInf,
respectively. Their signs immediately below theta0 are negative.
At theta0, L=0 and C<0; at thetaInf-pi, C tends to0 from below and
L has a negative nonzero limit. Thus B is continuous, starts at0, and
tends to infinity. Monotonicity of B is neither claimed nor needed.
The full exact imaginary part is

    Im P(x,alpha+i B t2,beta+i B t3)
      =2 B [L(t)-2 B^2 C(t)]=0.                        (2)

All three cases give a specified continuous unbounded imaginary curve.
The special cases are essential, not limits with divided zero coefficients.

## 3. The first support contact on Q

At the prospective support boundary x=r+B define

    H(B,t)=Re P(r+B,alpha+i B t2,beta+i B t3)
      =P(A)+(4r^3+2r)B
       +6[r^2-alpha^2 t2^2-beta^2 t3^2]B^2
       +4r B^3+(1+t2^4+t3^4)B^4.                     (3)

Here P(A)<0, r>0, and every coefficient after the constant is
nonnegative, with the linear coefficient strictly positive. Along the
continuous curve of section2, H begins negative and is positive for
large B. Stop at its first zero along that parameter curve. This is a
finite parameter before its unbounded end; B_*>0 there. Before that
first zero H<0. This definition does not assume differentiability of
a contact front or a monotone imaginary radius.

For each preceding parameter put

    S=1-alpha^4-alpha^2-beta^4-beta^2
       +B^2[1+6(alpha^2 t2^2+beta^2 t3^2)]
       -B^4(t2^4+t3^4),
    x=sqrt[(sqrt(1+4S)-1)/2].                          (4)

Equation(3) with H<=0 says
S>=(r+B)^4+(r+B)^2>0. Thus (4) is well defined and continuous, and
x>=r+B, with strict inequality before the endpoint. Equations(2),(4)
give P(Y)=0 exactly. At B=0, x>r and Y is a real Gamma_K point in the
physical fluid. The entire preceding path is in T_A by x-r>B.

The actual fields and both normal traces in full neighborhoods therefore
continue by the original fixed-source formula. The initial physical
Q zero propagates along this path by holomorphic identity on Q. To
justify the use of smooth Q charts everywhere, note the following bound.
Let I_j=B t_j, j=2,3, and N=grad P(Y). Then

    N1=2x+4x^3,
    |Im(N2,N3)| <= B(2+12r^2+4B^2),
    N1 >= 2(r+B)+4(r+B)^3
        > B(2+12r^2+4B^2).                            (5)

Hence Re(N.N)=|Re N|^2-|Im N|^2>0, in particular Q is smooth and
noncharacteristic throughout, including the endpoint. The same path
can be joined to the previous physical starting germ through the real
Gamma_K collar; no new illumination or independent branch is selected.

## 4. The exact endpoint and the unpaid step

At Y_*=(r+B_*,alpha+i B_*t2,beta+i B_*t3), any real v in closure(D)
has d1=r+B_*-v1>=B_*. If q_v is nonpositive real, then d.I=0 and
|d|<=B_*. Equality forces d=(B_*,0,0), so v=A and q_A=0.
Thus A is the ONLY incidence and all other sources avoid the root cut.
The complete incidence disk lies in {v1>=r}, touching that plane only
at A. Its radial normal is exactly nu_D(A)=e1.

For the fixed terminal t, write a=e1+i(0,t2,t3). The restriction
F(zeta)=P(A+zeta a) has the coefficients of (3) as its real coefficients,
while its imaginary part at real B is 2B[L-2B^2 C]. Consequently

    Re F'(B_*)=(4r^3+2r)
       +12[r^2-alpha^2t2^2-beta^2t3^2]B_*
       +12rB_*^2+4(1+t2^4+t3^4)B_*^3 >0.             (6)

This pays transversality of Q with the support null leaf, as well as
noncharacteristicity(5). It does NOT pay a full germ at the incident
endpoint. The source gap is not uniform as v approaches A and the
target approaches Y_*. There has been no evaluation of the singular
source integral there, removal of a density component, or assignment
of a new root sign.

The C143005 real Wick timelike mixed construction cannot simply be
invoked here: at general alpha,beta the fixed Wick slice of P is
complex-valued, rather than its proved real timelike wall. Inequality(5)
does not by itself supply that missing mixed problem or all its traces.
The first remaining step for this specific path is a full actual germ
at this single support contact, or another justified transport past it.

## Scope, dependencies, reproducibility

The path is a real new arrival construction up to its contact endpoint,
not a full contact crossing and not a new incident-period constraint.
It uses the actual original density and unit plane from the complete
C143002/C048 physical foundations, the fixed polynomial, compactness
and elementary algebra. It does not use C144008 or an external theorem.
Check (2) by expanding the two tangential quartics, (3) by substituting
x=r+B, (4) by solving x^4+x^2=S, and (5) componentwise from
Im(2(A_j+iI_j)+4(A_j+iI_j)^3)=I_j(2+12A_j^2-4I_j^2).

The coordinator's inner-representation countercheck remains decisive:
T_A and this source-gap path do not themselves exploit the full zero
wall of D. The same method can approach a support point of an inner
analytic representation surface for U_K. No contradiction follows
without an additional step that uses the actual D zero wall.

Correctness: author derivation only. Novelty: a specified physical Q
approach with one globally supported contact, replacing the earlier
arbitrary-contact direction-count inference. Actual state increment:
the open path, its full phase/root lift and its single-contact geometry
are paid. T_QN contribution: an entry construction, no pair exclusion.


---

Complete source: DERIVATION_011_SUPPORT_ENDPOINT_ELLIPTIC_REAL_FORM.md
# Candidate full endpoint germ through an elliptic real form

AUTHOR_RESEARCH. This is a complete author proof candidate for the specific
endpoint of009. It has not been independently reviewed. It does not prove
T_QN, a nonzero incoming-period obstruction, or arbitrary Q-root connectivity.
The actual full original fields and the original unit planes are retained.

## 1. Exact candidate statement and inputs

Use the endpoint Y_* of DERIVATION_009, its real unique support contact A,
the support tube T_A, and its two physical holomorphic fields U_sigma.
009 pays their Q zero on the actual open approach, proves that A is the
only endpoint incidence, and proves N.N!=0 and N.(nu+i t)!=0.
Here nu=e1, t is the terminal tangential imaginary direction and l is a
real unit vector perpendicular to nu,t. Coordinates centered at A are

    a=z_n-i z_t, b=z_n+i z_t, s=z_l,
    T_A={Re a>0, Re b>0, Re a Re b>(Im s)^2},
    Y_*=(a0,0,0), a0=2B_*>0,
    L=4 partial_a partial_b+partial_s^2+kappa^2.

Write P in THESE coordinates, with all translations and original
coefficients pulled back. Put p_a=P_a(Y_*), p_b=P_b(Y_*), p_s=P_s(Y_*),
chi=4p_a p_b+p_s^2. Both p_a and chi are nonzero by009. The letter p_a
here is a derivative of P, not the incident field p_sigma.

Candidate conclusion: both actual U_sigma have compatible full
holomorphic Helmholtz germs at Y_*, zero on the full local Q. This pays
a local Q segment across the support-tube boundary. The now paid seed
also meets the exact initial-germ hypothesis of coordinator007, so the
same full fields extend near every compact part of the support leaf
{(a,0,0):Re a>0}. No zero trace is inferred at unrelated Q roots on that
leaf. Sections2-5 prove the endpoint claim; section6 records the actual
new Q segment and the still open period/terminal step.

## 2. Smooth boundary values from the ACTUAL source representation

On T_A the actual Dirichlet-D field is

    U_sigma(Y)=p_sigma(Y)-int_GammaD Phi_sigma(q_v(Y)) q_D^sigma(v) dS(v),
    Phi_sigma(q)=exp(sigma i kappa sqrt(q))/(4pi sqrt(q)),

with the principal root fixed by009. The actual q_D^sigma is smooth on
the smooth real wall. This formula uses the full zero D trace, not a
freely chosen representation surface. No density analyticity is assumed.

At the sole endpoint source A, a smooth real surface chart v(xi,eta)
can be chosen so that eta points in t. Then

    partial_eta q_v(Y_*) at v=A = -2i B_* !=0.

Shrink a real source patch and a complex target neighborhood so this
complex derivative never vanishes and its imaginary part is bounded
away from zero. Outside that patch all original sources have a uniform
root-cut gap by009 and compactness. Use a smooth partition of unity in
the actual source wall; the patch density includes its surface Jacobian.

The patch kernel is uniformly locally integrable up to closure(T_A):
on compact target sets |Phi_sigma(q)|<=C|q|^(-1/2). With xi fixed, change
the real eta variable to Im q, using the uniformly nonzero derivative.
The estimate int_J |u|^(-1/2)du<=4 sqrt(length(J)) gives a uniform bound
on small source patches. It also gives uniform integrability by first
excluding |Im q|<epsilon and then letting epsilon decrease to0.
For closure(T_A), q_v cannot be negative real; at possible zeroes its
zero set has surface measure zero, since the same eta derivative is
nonzero. Dominated truncation therefore gives a continuous boundary
value of the integral.

In fact ALL holomorphic target derivatives have continuous finite
boundary values. If A_0(v,Y) is a smooth compactly supported patch
amplitude, differentiation under the integral in T_A and integration
by parts in eta give exactly

    partial_Yj int A_0 Phi(q) dxi deta
      =int [partial_Yj A_0
             -partial_eta(A_0 partial_Yj q/partial_eta q)] Phi(q) dxi deta.
                                                               (7)

There is no boundary term. Iterating(7) leaves the same integrable
kernel, with a smooth compact source amplitude and denominators bounded
away from zero. For each finite derivative order this supplies a finite
bound and a continuous limit on the target closure. No factorial bound
on the source density was claimed. Along smooth real target submanifolds
these derivative limits give smooth one-sided restrictions by the chain
rule and the fundamental theorem of calculus in the tube.

Since p_a!=0, Q is a=phi(b,s) near Y_*. Its intersection with T_A is a
connected local epigraph after shrinking: the defining function
Re phi(b,s) Re b-(Im s)^2 has derivative a0>0 in Re b at the endpoint.
The actual Q approach of009 enters this local component, so U_sigma=0
on it by holomorphic identity. The continuous boundary values just
proved are consequently zero on Q intersect partial T_A nearby.

## 3. A real analytic boundary and an elliptic ambient slice

The complex Euclidean bilinear metric in (a,b,s) coordinates is

    g(V,W)=(V_a W_b+V_b W_a)/2+V_s W_s.

Choose a local square root sqrt(chi), and set

    lambda=sqrt(chi)/(2p_a),  mu=lambda^2,
    V0=(p_b/p_a, 1, p_s/(2p_a)),
    V1=(-i p_b/p_a-i p_s^2/(2p_a^2), i, i p_s/(2p_a)),
    V2=(-p_s lambda/p_a, 0, lambda).                    (8)

Direct substitution gives g(Vj,Vk)=mu delta_jk. V1,V2 are complex
tangent to Q, V0 is normal to Q, and their b components are i,0,1,
respectively. Thus V1,V2 are also real tangent to partial T_A, while
V0 points into it. The three vectors are complex linearly independent.

Here is an actual real analytic two-dimensional surface Sigma in
Q intersect partial T_A with tangent vectors V1,V2. For real u,v put

    s(u,v)=i p_s u/(2p_a)+lambda v,
    b(u,v)=h(u,v)+i u,
    a(u,v)=phi(b(u,v),s(u,v)),                          (9)

where the REAL function h solves

    Re phi(h+i u,s(u,v))*h=(Im s(u,v))^2.

The real analytic implicit theorem applies at0 because the h derivative
is a0>0. It gives h(0)=0 and dh(0)=0, hence precisely the vectors in(8).
After shrinking, Re a>0, h>=0, and Sigma is in the actual tube boundary.

Complexify the real analytic parametrization(9) in u,v. On this
complexification Sigma lies in Q by analytic identity. The complex unit
normal is n=grad_g P/sqrt(grad_g P.grad_g P), with the branch fixed at
Y_*. Define the full analytic Gaussian normal map

    Psi(r,u,v)=Sigma(u,v)+r lambda n(Sigma(u,v)),         (10)

where lambda is the CONSTANT value in(8). At0 its columns are V0,V1,V2,
so it is a local holomorphic coordinate map. For real r>0 and real u,v
sufficiently small, Psi lies in T_A: the derivative of its defining
function in r is positive at0, hence uniformly positive near Sigma.

The normal metric coefficient in(10) is the constant mu, and all
normal-tangential metric coefficients vanish identically. This follows
from n.n=1, n.dSigma=0 and n.dn=0, with the bilinear metric retained.
At0 the tangential metric is mu times the identity. The pulled-back
operator, multiplied by mu, therefore has the form

    L0=partial_r^2+sum_(j,k=1,2) a_jk partial_j partial_k
         +b_r partial_r+sum_(j=1,2)b_j partial_j+c,     (11)

with analytic complex coefficients, a_jk(0)=delta_jk, no mixed second
normal terms, and constant second normal coefficient1. On a small real
half box it is uniformly strongly elliptic: the real part of its
principal quadratic form is bounded below by a positive multiple of
the real Euclidean form. All analytic coefficient derivative bounds
come from the actual P, implicit map(9) and normal map(10) on a larger
complex polydisk, not from a desired solution germ.

By section2, u_sigma=U_sigma composed with Psi is smooth on this closed
half box, solves L0 u_sigma=0 inside, and has u_sigma=0 at r=0.

## 4. Analytic boundary estimate, including its proof boundary

We give the local estimate used here to avoid importing an unread
reflection theorem. For an analytic complex operator of the form(11),
uniformly strongly elliptic on a real half box, every smooth solution
with zero trace on its flat face has factorial bounds on a smaller
closed half box. The proof uses only the following elementary local
Dirichlet estimate, whose constants depend on coefficient bounds and
the ellipticity margin:

    ||v||_(H2(Omega_r))
      <=C[||L0 v||_(L2(Omega_R))+(R-r)^(-2)||v||_(L2(Omega_R))]. (12)

Here 0<R-r<=1 and v vanishes on the flat face; the remaining faces are
handled by cutoffs. To obtain(12), integrate the divergence principal
form against a real cutoff squared times bar(v), take its real part,
and absorb the first-order terms with Cauchy's inequality. This gives
the H1 estimate with cost (R-r)^(-1). Apply the same energy estimate to
tangential difference quotients; their flat-face traces remain zero.
Integrate the difference quotient on L0 v onto the test function, so
only its L2 norm is needed. Bounded first coefficient derivatives give
the mixed and tangential H2 bounds. Equation(11), with constant normal
coefficient1, then gives partial_r^2 v and completes(12). Shrinking the
cutoff twice yields the displayed squared cost. The argument works for
complex coefficients because its only coercivity step uses their real
principal part. Smooth v suffices; no existence theorem is being used.

Here are the factorial details. On a fixed larger half box, coefficient
derivatives obey |D^gamma a|+|D^gamma b|+|D^gamma c|<=C0 A^|gamma| |gamma|!.
Fix a desired tangential order m and write M=m+2. Use M+2 nested half
boxes between two fixed positive sizes, with consecutive separation
comparable to1/M. Apply(12) to D_tan^alpha u, |alpha|=j. Its commutator
is a sum over 0<beta<=alpha of coefficient derivatives times derivatives
of D_tan^(alpha-beta)u of order at most2. No second normal coefficient
is differentiated. The lower derivative in the cutoff term is bounded
by the H2 norm at tangential order j-2 for j>=2. At j=0 use(12) itself;
at j=1 first use the H1 estimate and then(12).

Inductively these estimates give, with K independent of M and j,

    max_(|alpha|=j) ||D_tan^alpha u||_(H2(Omega_(j+2)))
       <= C (K M)^(j+2) ||u||_(L2(Omega_outer)), 0<=j<=m.       (13)

For clarity, the relevant absorption is finite and uniform: a
commutator term of derivative order h has
binom(j,h) h!<=M^h, while the inductive factor is
K^(j-h+2) M^(j-h+2). Relative to the desired right side it costs at
most C(C1 A/K)^h, including the two-dimensional multi-index count.
Choose K so the geometric sum is less than1/2. The cutoff term costs
C/K^2 because its M^2 is paid by the j-2 bound. Base constants are
absorbed by enlarging K once. There is no unaccounted M-dependent
constant. Since M^M<=e^M M!, (13) gives factorial bounds for every
tangential derivative with up to two additional derivatives on a fixed
smaller half box.

Higher normal derivatives follow directly from(11). Differentiate it
l times normally and alpha times tangentially and solve for
partial_r^(l+2) D_tan^alpha u. Every term on the right has normal order
at most l+1. The terms with two tangential derivatives have the same
total order but two fewer normal derivatives. Induction in normal order,
using the already obtained tangential factorial estimates and Leibniz's
formula, gives constants H>K1>A and C such that

    ||partial_r^l D_tan^alpha u||_L2
      <= C H^l K1^|alpha| (l+|alpha|)!.                 (14)

To check the induction, divide each Leibniz term by the right side:
undifferentiated second-tangential terms cost C K1^2/H^2; each normal
coefficient derivative contributes a factor at most A/H, and each
tangential coefficient derivative at most A/K1. Binomial coefficients
times the split factorials are bounded by the total factorial. The
remaining sums are convergent geometric sums. Choose K1 first larger
than the tangential bound and A, then H sufficiently larger than K1.
First-order and zeroth-order terms are smaller. This proves(14) with
constants independent of derivative order.

On a further fixed half box, the elementary H2-to-continuous Sobolev
bound, applied to each derivative using its next two orders, converts
(14) to pointwise C B^n n! bounds after increasing B. Taylor's formula
then supplies a convergent real analytic extension across the flat
face. Its holomorphic complexification solves(11) by analytic identity.
This proves the asserted local analytic boundary estimate and pays a
full germ; it is not merely a smooth boundary assertion.

## 5. Same-branch identification and the actual two phases

Apply section4 to the two u_sigma from section3. Inverting the local
holomorphic coordinate map(10) gives full holomorphic Helmholtz germs
at Y_*. On the totally real open part Psi(r>0,u,v) these agree with
the actual physical U_sigma. Holomorphic identity identifies them on
the connected tube overlap, so there is no new field-label choice.
Their zero trace on Q follows from the already matched local Q part
inside T_A and the identity theorem on the smooth Q germ.

All target derivatives, including both complete Green traces on any
chosen small smooth source surface in this full neighborhood, are now
paid. The original p_sigma keeps coefficient one. U- is treated as its
independently supplied full sharp holomorphic field; no pointwise
complex-target conjugation of U+ is used. The same-germ identification
also fixes the appropriate conjugate-path sharp relation.

## 6. New local Q crossing and exact remaining scope

The graph

    b=-epsilon, s=0, a=phi(-epsilon,0),  0<epsilon sufficiently small

is a concrete new Q segment inside the full endpoint ball and outside
the support tube. Both actual continued phases are zero on it. This is
a same-branch crossing paid by the full endpoint germ, not a scalar
algebraic continuation of zero. A separate check is needed before
calling any target outside ALL previously paid source neighborhoods;
being outside T_A alone is the domain fact proved here.

The supplied seed also makes coordinator007's explicit Taylor/two-
constants propagation applicable on the same support leaf. That
propagation pays full ambient germs and both traces along compact leaf
paths, while preserving the original plane. It does not make U zero
at other Q roots on the leaf and does not identify a new far return.

To relate the construction to the old complete double-disk system, use
the already constructed004 physical return, with its full spherical
collar, both traces, whole K exterior, radiation identity and complete
K wall. Continue that same physical source label through the real K
collar to the start of009, then along009 and the above endpoint germ.
Thus the common new Q targets of the two phases have a specified
branch path from the original actual system. No radiative coefficient
is assigned to an unconstructed later return.

The inner two-layer representation of U_K remains a hostile check:
none of the foregoing claims excludes such a representation or proves
T_QN. Although section2 uses the actual zero-D reduction, the local
extension mechanism is not itself a new two-wall obstruction. The next
required step is a nonautomatic two-wall/incident-period consequence of
this new crossing, or a further actual same-Q connection that yields
a direct incompatibility. No residual R has been set to zero, and no
unknown correction has been assigned to the bounded-entire class.

Dependencies: the exact actual path009 and its original physical source
foundations; the explicit elementary local analytic estimate proved in
section4; the complete coordinator007 proof only for the final leaf
corollary; and the scoped accepted004 return only for the final old-cycle
identification. No external paper theorem is imported. This entire new
candidate remains AUTHOR_RESEARCH pending an independent reconstruction.


---

Complete source: DERIVATION_012_ENDPOINT_REGULARITY_AND_SOURCE_CROSSING.md
# Actual endpoint regularity and the first source-crossing Q segment

AUTHOR_RESEARCH. This supplements, and sharpens the proof boundaries of,
DERIVATION_011. No independent acceptance is claimed. The target remains
T_QN with its unchanged hypotheses and original unit incident field.

## 1. Moving source zeros: the exact uniform-integrability argument

Use the endpoint and source chart of009/011. Write the two real source
coordinates as (xi,eta), with eta tangent to t at A. On a slightly larger
chart and target neighborhood, after possibly reversing eta,

    d_eta Im q_v(Y) <= -c < 0,  |d_eta Im q_v(Y)| <= C.

The surface density, Jacobian, cutoffs and all fixed finite derivatives
are bounded. For each fixed (xi,Y), eta -> w=Im q_v(Y) is therefore a
one-to-one real change of variables with uniformly bounded inverse
Jacobian. Its zero eta0(xi,Y), if present, MOVES with both variables.
On the chart |q|^(-1/2)<=|Im q|^(-1/2); the right side may be infinite
on the measure-zero level set. In particular, uniformly in the target,

    int_(|Im q|<epsilon) |Phi_sigma(q)| dxi deta <= C sqrt(epsilon).
                                                               (R1)

For arbitrary measurable source sets E, splitting at |Im q|=epsilon
gives

    int_E |Phi_sigma(q)| dS
        <= C sqrt(epsilon)+C epsilon^(-1/2) area(E).             (R2)

This is uniform integrability, not a fixed pointwise dominator. The
same estimates hold for any of the bounded amplitudes obtained by a
fixed finite number of the integration-by-parts operations (7) in011.

For targets in closure(T_A), q_v is never strictly negative real. To
check the equality case omitted from the strict-tube proof, suppose
d.I=0 and |d|<=|I| with d_n>=|I_t|. The orthogonal-projection inequality
d_n^2<=|d|^2 |I_t|^2/|I|^2 forces equality at every step unless I_t=0;
the latter case follows directly as well. Thus |d|=|I| and q_v=0.
On the small source patch the zero set has measure zero by the displayed
eta derivative. Outside the patch there is a compact uniform cut gap.

If Y_j tends to Y in the closed tube, the principal-root kernels converge
at every source except that measure-zero set. (R2), with bounded moving
amplitudes, gives L1 convergence by truncation/Vitali. This proves joint
continuity, including moving source zeros. Iterating011(7) proves the
same for every finite holomorphic target derivative. One-sided chain
rules on the real analytic slice give C-infinity up to its flat boundary.
In particular the starting regularity for the Dirichlet estimate is
H2 locally, and indeed smooth; no analytic regularity of q_D is assumed.

The exact use of the true D zero wall occurs BEFORE (R1): the full Green
formula reduces to U_sigma=p_sigma-S_sigma q_D^sigma. A general inner
representation surface has the additional double layer involving its
nonzero field trace. Its kernel has a q^(-3/2) contribution; (R1)-(R2)
cannot be asserted for that layer as written. This does not prove that
no other extension argument could handle it. It identifies precisely
the premise used by this proof, without excluding U_K by its inner
two-layer representation.

## 2. What analytic boundary theorem is actually proved in011

The theorem used is local, for a scalar complex operator

    L0=d_r^2+sum a_jk(r,u,v)d_j d_k+sum b_j d_j+c,

on a real half box r>0, with analytic complex coefficients on a full
complex neighborhood, symmetric tangential principal matrix, constant
normal coefficient1, no second-order mixed normal terms, and

    Re[eta_r^2+sum a_jk eta_j eta_k]>=c0 |eta|^2

for every REAL covector eta on a sufficiently small real closed half
box. A smooth solution of L0 u=0 with zero trace on r=0 has a real
analytic extension to a smaller full box, hence a holomorphic extension.
Only this special theorem is consumed. It is proved by011(12)-(14),
not cited to an unread theorem for a different domain or boundary data.

Some details of the estimates are made explicit here for reconstruction.
For fixed tangential order m choose nested boxes with spacing d/M,
M=m+2, including enough fixed extra outer boxes for the base estimates.
If E_j is the H2 norm of the order-j tangential derivatives, applying
the local H2 estimate on successive boxes gives, for j>=2,

    E_j <= C sum_(h=1)^j (C1 A M)^h E_(j-h) + C M^2 E_(j-2).

The norms on the right are on larger boxes: the h=1 term uses exactly
the preceding box. The combinatorial inequality is
binom(j,h)h!<=M^h after summing the multi-indices (a factor C1^h
absorbs the two tangential directions). The j=0 base costs M^2;
the j=1 base uses the energy H1 bound costing M before the H2 bound,
and costs M^3. Thus E_j<=C(KM)^(j+2) follows with K independent of M.
In particular no second power of j is paid at EACH derivative step.

For higher normal derivatives, let n be the desired total order and
use bounds C H^ell K1^(n-ell) n!. Solve the differentiated equation
for the term with ell>=2 normal derivatives. The undifferentiated
second-tangential terms have relative cost C K1^2/H^2; first-normal
terms have cost C/H. Terms with h normal and k tangential derivatives
on an analytic coefficient have additional weights (A/H)^h(A/K1)^k.
Grouping multi-indices of the same orders uses Vandermonde's identity;
the binomial coefficient times the split factorials divided by n! is
at most1. Increasing A by a dimension-dependent constant absorbs all
index counts. Choosing K1 first and H afterwards makes the resulting
geometric sum bounded by a fixed constant less than1. This induction
is in normal order for ALL tangential orders simultaneously; it is not
a circular induction in total order. These are the claimed011(14)
bounds. Local Sobolev embedding then gives the Taylor remainder bound
and the extension across r=0.

The local H2 estimate in011 follows from the real part of the complex
energy identity. For a real symmetric principal matrix its usual
coercivity proof applies separately to real and imaginary gradients;
here the real part of the complex symmetric matrix is positive definite,
so the same sesquilinear estimate holds. Tangential difference quotients
preserve the zero boundary trace. Finally the equation recovers the
second normal derivative because its coefficient is identically1.
No analyticity of an unproved solution extension enters the coefficients
or their Cauchy bounds: they come from the explicit analytic map Psi.

Thus011's explicit Sigma and Psi pay the ACTUAL analytic 2-surface,
maximally real 3-slice, and uniform ellipticity after multiplication by
mu. Section1 above pays the required starting regularity. The index -1
calculation of coordinator008 is not used as a removability premise.

## 3. The new Q segment has genuine original-source incidences

We now prove more than being outside the tube. Let

    Y_epsilon=(a_epsilon,-epsilon,0),
    a_epsilon=phi(-epsilon,0)=a0+O(epsilon),  epsilon>0.

This is the same local Q branch as the actual approach, via the full
germ in011. Both actual continued U_sigma vanish there. Use a real
surface chart of Gamma_D at its supporting point A in the frame
(nu,t,l):

    v(eta,xi)=A-f(eta,xi) nu+eta t+xi l,
    f>=0, f(0)=0, df(0)=0, f smooth.

The inequality f>=0 follows from GLOBAL support; no curvature lower
bound or analytic wall is assumed. In null coordinates the exact
original-source quadratic is

    q_v(Y_epsilon)
       =(a_epsilon+f+i eta)(-epsilon+f-i eta)+xi^2.       (S1)

At epsilon=eta=xi=0 its imaginary eta derivative is -a0. The real
implicit theorem therefore gives a unique smooth eta=h(epsilon,xi)
near0 on which Im q=0. It gives

    h(epsilon,xi)=O(epsilon^2+epsilon xi^2),
    Re q(Y_epsilon,v(h(epsilon,0),0))=-a0 epsilon+O(epsilon^2)<0.
                                                               (S2)

For completeness, write a_epsilon=a_R+i a_I, where a_R=a0+O(epsilon)
and a_I=O(epsilon). The EXACT imaginary equation from(S1) is

    a_I(f-epsilon)-(a_R+epsilon) eta=0.

Since f=O(eta^2+xi^2), it proves the asserted bound on h. Its real part
on that graph is

    (a_R+f)(f-epsilon)+a_I eta+eta^2+xi^2.

At xi=+C sqrt(epsilon) and xi=-C sqrt(epsilon), for any fixed C with
C^2>2a0 and sufficiently small epsilon, this real part is positive:
the nonnegative a_R f and xi^2 dominate -a_R epsilon; the term
-epsilon f is O(epsilon^2), and all remaining errors are smaller.
The intermediate value theorem on each side of xi=0 gives two distinct
nearby REAL sources v_epsilon^+ and v_epsilon^- on Gamma_D with

    q_(v_epsilon^+)(Y_epsilon)=q_(v_epsilon^-)(Y_epsilon)=0.       (S3)

There is also an interval of real sources on the Im q=0 graph for
which Re q<0. Thus the actual original-source root gap has truly failed,
not merely the sufficient tube inequality. These targets are outside
the old fixed-real-source incidence-free class A0. No assertion that
they lie outside EVERY earlier A1 chart is needed or made.

This is a concrete new zero-branch consequence of the endpoint proof:
the actual full U+ and U- cross to Q targets where their unchanged real
source wall has actual kernel incidences. A fixed-root formula cannot
be silently substituted for this continued germ. The values are fixed
by009 ->011, retaining the original plane, all densities and the sharp
field separately. No arbitrary choice of new square-root signs at(S3)
defines that continued field.

## 4. Complete local Green successor and its exact scope

Choose epsilon small enough that the segment and its endpoint lie in
the full holomorphic ball supplied by011. Around Y_epsilon choose a
smaller complex Euclidean ball, and inside it the real 3-ball
v=Y_epsilon+x, |x|<rho, x real, with its outward-oriented sphere S_rho.
Both complete traces of the continued U_sigma on this sphere are paid.
The root on the radial fundamental kernel is +|x|, continuously fixed
from the local full ball. For the convention

    I_S[f](Y)=int_S(f partial_nu Phi-Phi partial_nu f),

the full local Green formula gives I_(S_rho)[U_sigma](Y)=-U_sigma(Y)
for every Y in the smaller local ball. Hence the inward-oriented source
sphere is an actual successor representing U_sigma, and its value at
the specified new Q target is0. This includes both traces and the whole
sphere, not a single value or a punctured cap.

For every regular entire Helmholtz test jcal_lm (all l,m retained),

    int_(S_rho)(U_sigma partial_nu jcal_lm
                    -jcal_lm partial_nu U_sigma)=0.             (S4)

This follows on the complete real ball from the two PDEs. It is a
LOCAL closed-source period, with no incoming-radiation coefficient
assigned to an unconstructed far return. With the original plane kept,
the same formula for U_sigma-p_sigma is also zero. In particular(S4)
does NOT imply a new condition on the old two-wall moments mu_lm.

The branch path from the original full double disk/annulus is004's
complete physical return, then the physical real K collar, the actual
Q path009, and the compatible full endpoint germ011. Each source label
on the new sphere is the continuation on this path. Its radial positive
root is distinct from assigning roots to the original Gamma_D sources
at(S3). The latter representation has failed its gap and requires a
separate correction calculation; it is not declared unchanged.

## 5. First open arrow and reproducibility

The new local zero branch and its complete local Green successor are
author-derived actual objects. They do not supply a full K-wall return,
a new far radiation identity, or a nonautomatic incoming constraint.
The first open arrow is: connect this ACTUAL source-crossing Q branch
to a complete return or another target relation that yields a new
two-wall/incident-period constraint, with the newly encountered source
contributions retained. No R=0 or bounded-entire correction is assumed.

Reproduce by differentiating(S1), using global support f>=0 in(S2)-(S3),
checking011's explicit metric vectors and Gaussian map, and reconstructing
the estimates in sections1-2. Dependencies are009,011 and the previously
scoped004 physical return for identification with the original cycle.
The conditional leaf corollary additionally uses the full coordinator007
proof. No external theorem or floating computation is imported here.


---

Complete source: AMENDMENT_013_TWO_LAYER_SCOPE.md
# Scope amendment before review002: both Green layers at the contact

AUTHOR_RESEARCH. This amendment is part of the proposed review002
proof boundary. It preserves009/011/012 as derivation records and
corrects any reading that makes the zero-D single-layer reduction an
ESSENTIAL removability premise. The correction does not negate the
endpoint construction or its same-branch Q crossing.

On the unique contact source chart of011, let eta be the real tangential
coordinate with q_eta bounded away from0. Include a compact source
cutoff, the surface Jacobian and the actual smooth source density in a.
For the actual source normal derivative, the local double layer is

    int a(v) q_nu(v,Y) Phi_sigma'(q(v,Y)) dxi deta
      = int [a q_nu/q_eta] partial_eta Phi_sigma(q) dxi deta
      = -int partial_eta[a q_nu/q_eta] Phi_sigma(q) dxi deta. (D1)

All factors in the new amplitude are smooth in the real source and
holomorphic in the target on a fixed neighborhood, and every fixed
finite derivative is bounded. There is no boundary term because the
cutoff is compactly supported. Terms from differentiating the cutoff
are retained; their sources are away from the sole contact and have a
uniform kernel gap. The complementary source chart is also gap-safe.

Thus the moving-zero/Vitali estimates of012 apply after(D1), and
repeated target differentiation uses011(7) exactly as for the single
layer. Full smooth compact TWO-LAYER data also have the same C-infinity
one-sided boundary regularity at this contact. No analytic source density
or holomorphic source-wall parametrization is required for this step.

The zero trace on the ACTUAL D wall does make its original exterior
formula exactly p_sigma-S_sigma q_D^sigma, and that formula is what
009-012 use. However, the endpoint mechanism would ALSO apply to a
smooth inner two-layer representation of U_K whenever the same support
geometry, noncharacteristic Q trace and transversality premises hold.
Accordingly it is false to infer a new original-pair exclusion merely
from this germ, or to say that a nonzero representation-surface trace
necessarily obstructs its proof.

The genuinely additional data at the endpoint are the actual Q-zero
trace, the explicit analytic elliptic slice, and its boundary estimate.
They give a useful new continuation, but have not yet used the two
complete physical zero walls to obtain a new incident-period condition.
No statement of that stronger kind is included in review002.

This amendment supersedes any implication of exclusive necessity in011
section2 or012 section1. In particular012's sentence that(R1)-(R2) do
not apply to the UNREDUCED double-layer expression is a statement about
that expression only; (D1) pays the reduction and the estimates do apply
afterwards. The inner-collar hostile test is preserved in full.


---

Complete conditional leaf proof: COORDINATOR_007_SUPPORT_LEAF_PROPAGATION_CANDIDATE.md
# An explicit support-tube leaf propagation candidate

AUTHOR_RESEARCH; unreviewed. This is a conditional transfer tool for the
current support-contact attempt, not T_QN or a claim of first arrival.
It is proved here by homogeneous Taylor series and a two-constants bound;
no unread CR propagation theorem is a premise.

## 1. The actual source tube

Let A be a real supporting point and nu its real unit support normal, so
(v-A).nu<=0 for every original real source v. Choose an orthonormal frame
(nu,t,l), and write target coordinates z_n,z_t,z_l relative to A.
The physical source root has one holomorphic choice throughout

    T={Re z_n > sqrt((Im z_t)^2+(Im z_l)^2)}.

Indeed put x=Re(y-v), beta=Im(y)_tangent, eta=Im z_n. Then
x_n>=Re z_n>|beta|. If Im((y-v)^2)=0, x_tangent.beta=-x_n eta.
For beta!=0, Cauchy--Schwarz yields

    Re((y-v)^2) >= (x_n^2-|beta|^2)*(1+eta^2/|beta|^2)>0.

For beta=0, the zero-imaginary-part condition forces eta=0 and the
real part is positive. Thus every q_v avoids the nonpositive real axis.
On each compact target/source set there is a uniform strict gap.
The principal square root, both actual Green layers if present, their
source/target derivatives, and the original plane therefore give the
same holomorphic physical field in T. This statement alone does not use
the zero D wall and cannot prove T_QN.

Put a=z_n-i z_t, b=z_n+i z_t, s=z_l. Then exactly

    T={Re a>0, Re b>0, Re a Re b>(Im s)^2}.

The proposed boundary leaf is L={(a,0,0):Re a>0}; its original points are
A+(a/2)(nu+i t). No Q-zero trace along this leaf is asserted.

## 2. Precise conditional conclusion

If the SAME holomorphic field f in T has an actual compatible full
three-variable extension near one (a0,0,0), Re a0>0, then it extends
compatibly near every compact portion of L. The conclusion is full
ambient holomorphy, including all derivatives and any PDE already true
on T. It is NOT a statement that any of those points is reached with a
Q-zero branch. In particular it does not supply the initial extension.

## 3. Finite propagation proof and actual bounds

Fix a desired compact path of a values in the right half-plane, including
a0. Choose a bounded smooth simply connected plane domain G containing
that path with closure(G) in Re a>0. Put m=min_closure(G) Re a>0.
The given initial full germ supplies a small closed disk G0 around a0
strictly inside G and a radius r0>0 on which f extends jointly for
a near closure(G0), |(b,s)|<r0. Choose

    0<epsilon<min(m/4,r0/4),    R=2 epsilon.

Use transverse variables w=(b-epsilon,s) in C2. For every a in G,
the entire open transverse ball |w|<epsilon lies in T. In fact Re b>0,
and writing q=Re b, the ball inequality implies

    |s|^2 < epsilon^2-|b-epsilon|^2 <= 2 epsilon q,

so (Im s)^2<m Re b<=Re a Re b. Over G0 the already given extension
contains |w|<R, since |(b,s)|<3epsilon<r0.

Expand the SAME f about w=0 in homogeneous polynomials:

    f(a,epsilon+w1,w2)=sum_(n>=0) H_n(a,w).

Each H_n has holomorphic coefficients on G and is homogeneous of degree n.
Let h_n(a)=sup_(|v|=1)|H_n(a,v)|. Its logarithm is subharmonic (with
the usual -infinity value at zero): it is a locally bounded supremum
of logarithms of moduli of holomorphic functions, and is continuous
where h_n>0 because the unit sphere is compact. Alternatively one can
apply the submean inequality to a maximizing unit vector at each point.

For every 0<r<epsilon there is an ACTUAL finite M_r from the supremum
of f on a neighborhood of closure(G) times |w|=r. There is also an
ACTUAL finite M_R from the given extension near closure(G0) times |w|=R.
Homogeneous Cauchy estimates give

    h_n<=M_r*r^(-n) on boundary G,
    h_n<=M_R*R^(-n) on boundary G0.

Let omega be harmonic on G minus closure(G0), zero on boundary G and
one on boundary G0. It satisfies 0<omega<1 inside. The two-constants
principle, applied to log h_n, gives the FINITE-n estimate

    h_n(a) <= M_r^(1-omega(a))*M_R^omega(a)
                  *[r^(1-omega(a))*R^omega(a)]^(-n).       (L1)

On every fixed compact subset C of G minus closure(G0), omega has a
positive minimum. As r increases to epsilon, the radius

    rho(a)=r^(1-omega(a))*R^omega(a)

has limit epsilon*(R/epsilon)^omega(a)>epsilon uniformly on C.
Choose one r<epsilon sufficiently close that rho_C=min_C rho>epsilon.
With M=max(M_r,M_R), (L1) proves normal convergence for |w|<rho_C.
For any r'<rho_C the sum has the actual bound

    |f| <= M/(1-r'/rho_C),   |w|<=r'.                       (L2)

Take epsilon<r'<rho_C. The new domain includes a full neighborhood of
(b,s)=(0,0), since that point has |w|=epsilon. Cauchy estimates on any
strictly smaller polydisk pay every derivative. A small enlargement of
C gives holomorphy also in a, rather than only pointwise convergence.
Near G0 use the original extension. Repeating for compact a paths proves
the stated conclusion; no uniform neighborhood on the noncompact leaf
is claimed.

Every new germ agrees with the original f on a nonempty open part of T,
as it was constructed from its Taylor coefficients there. Overlapping
constructions agree on those open parts and then by analytic uniqueness.
Thus no arbitrary branch has replaced the actual field. Differential
identities such as (Delta+kappa^2)f=0 extend by the same uniqueness.
The full sharp is handled as its separately supplied holomorphic field;
complex target values are not pointwise conjugated.

## 4. Unpaid physical conditions and hostile test

The quantities M_r,M_R in (L1)-(L2) belong to a specified actual compact
tube and a specified paid initial germ. This proof cannot turn an
unreached Q root into that initial germ. Nor does it prove a uniform
competitor bound, a path inside Q, or the trace U=0 at another Q root.
Those remain exactly the central tasks. The ability to continue off Q
does not identify its endpoint with a separately continued Q-zero branch.

The actual reference field U_K has a complete two-layer representation
on a real inner analytic collar of K. Its compact source support is
strictly inside K, although its Dirichlet data on that representation
surface are generally nonzero. Therefore any putative exclusion using
only compact inner sources, this tube, and the original Q-zero patch
would wrongly exclude U_K itself. The actual zero D wall must enter an
additional proved arrow. This candidate is preparation for that arrow,
not a replacement for it or a new excluded class of original pairs.


# Exact conclusion boundary

This proves only the new scoped author candidate A/B/C and identifies its branch by the separately supplied old004 complete return. It does not prove a new far return, a nonautomatic incident-period relation, or T_QN. The full physical and old-cycle dependencies are supplied as immutable files and listed in DEPENDENCY_PROVISION.json.
