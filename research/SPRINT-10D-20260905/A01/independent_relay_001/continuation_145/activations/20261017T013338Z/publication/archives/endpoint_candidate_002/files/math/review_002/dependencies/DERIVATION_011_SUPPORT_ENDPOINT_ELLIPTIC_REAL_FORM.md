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
