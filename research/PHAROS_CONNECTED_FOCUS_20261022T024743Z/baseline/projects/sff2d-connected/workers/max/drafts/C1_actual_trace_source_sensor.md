# C1: an exact source sensor for the actual trace, uniform through resonance

Author research, 2026-10-21/22. **UNVERIFIED. No native gate authorized.**
This is one proposed construction-screening result with an internal proof.
It is not a verified premise, an original equal-far-field example, or a
general actual-root index theorem.

The new conclusion is stronger than the previous source-moment exclusion:
the missing original-plane moment is an exact bounded linear functional of
the COMPLETE actual outer trace, even away from a matching root. The
functional is constructed by a full annular boundary problem and remains
bounded as the third member of the triple cluster splits through zero.
This gives a positive lower bound for the ordinary physical trace norm on
one whole neighborhood, not just a nonzero necessary equation at a root.

A source-selected two-state family is also constructed: it locks only the
two real states selected by the prescribed original moments and leaves the
third eigenvalue free. It spends five effective real spectral constraints,
rather than six. This is a useful geometric reduction, but the same exact
trace lower bound excludes its entire sufficiently small parameter box.
Consequently it is not a new original-plane near-root.

## 1. Physical problem, source moments, and shape spaces

Normalize k=1 and d=e1, keeping p(x)=exp(ix1) with coefficient one.
For the original k,d use x=k^(-1)Oy, Oe1=d; the physical far field is
k^(-1/2) times the normalized far field evaluated at O^T theta.

Let Gamma bound a nonempty bounded Jordan interior D, and let Sigma bound
Omega with closure(D) contained in Omega. Set A=Omega\closure(D).
The material normals nu_D,nu_Omega point into the respective exteriors;
the outward normal of A is -nu_D on Gamma and nu_Omega on Sigma.
All integrals below use complete walls and positive arclength.
The actual field is U=p+s_D, with the outgoing s_D determined by the
complete Dirichlet condition U|Gamma=0. Write

    q=partial_nu_D U,       F=U|Sigma.

No annular eigenfunction density is substituted for q. With H_n=H_n^(1)
and S_Gamma q=(i/4) integral_Gamma H_0(|x-y|)q(y)ds_y, the exact identity is

    U=p-S_Gamma q outside D,       S_Gamma q=p inside D.       (1.1)

Indeed, extending U by zero into D gives (Delta+1)U_ext=q delta_Gamma,
whereas (Delta+1)S_Gamma q=-q delta_Gamma. Their sum is a global regular
Helmholtz field with incident p and an outgoing remainder. The remainder
is zero by outgoing uniqueness. This also proves the interior identity;
there is no interior nonresonance assumption.

Assume the origin lies strictly inside D. For n>=1 define the complex
linear functionals of a density z by

    I_0(z)=integral_Gamma kappa_0 z ds,
    I_nc(z)=integral_Gamma kappa_nc z ds,
    I_ns(z)=integral_Gamma kappa_ns z ds,
    kappa_0(y)=(i/4)H_0(|y|),
    kappa_nc(y)=(i/2)H_n(|y|)cos(n arg y),
    kappa_ns(y)=(i/2)H_n(|y|)sin(n arg y).                    (1.2)

The addition formula, for field radius smaller than every source radius,
expands S_Gamma z as J_0 I_0 plus the sum of J_n times the cosine and sine
moments in (1.2). The full source (1.1) therefore obeys

    I_0(q)=1,       I_nc(q)=2i^n,       I_ns(q)=0.             (1.3)

These are exact coefficients of regular fields on an interior disk. They
are not an approximation of the density by a finite angular expansion.

For the local application fix radii 0<a<b and consider all real radial
graphs a+h_a(theta), b+h_b(theta), with

    X=A_sigma^s(R) x A_sigma^s(R),   sigma>0, s>=6,
    ||h||_(A_sigma^s)^2=sum_n e^(2sigma|n|)(1+|n|)^(2s)|h_n|^2.
                                                               (1.4)

Both complete shape spaces are retained. The conditions
||h_a||_infty<a/4 and ||h_a||_infty+||h_b||_infty<(b-a)/2 give positive
radii, embedded analytic Jordan curves, positive separation, and connected
interiors and complete exteriors. A sufficiently small X ball satisfies
these inequalities and the C4 conditions used below. No low mode is
deleted as a gauge; translations remain real geometric variations.

## 2. Whole-cluster operators and a boundary lift with no small denominator

Here is a general finite-cluster construction, used below with dimension
three. On the physical annulus put L=-Delta-1 with Dirichlet realization
on H2(A) intersect H1_0(A). Let P be the real orthogonal spectral projection
onto a finite isolated cluster containing every eigenvalue of L close to
zero. Its rank is m. Set Q=I-P. Suppose the rest of the spectrum is bounded
away from zero, and choose the cluster contour inside |z|<1/2.
Choose a real basis v_1,...,v_m of range P, transported continuously with
the geometry. Write Vc=sum_j c_j v_j and

    G_ij=integral_A v_i v_j,       K_ij=integral_A v_i L v_j.
                                                               (2.1)

G is positive definite, K is real symmetric, and L V=V G^(-1)K.
The complex coefficients c are coefficients in this REAL basis. In
particular Re c and Im c describe the actual two real fields; using a
complex-rescaled basis for this last interpretation would be incorrect.

For completeness, the uniform operator construction is as follows. Use a
fixed C4-small diffeomorphism from a reference annulus and its Jacobian
square root to obtain a unitary pullback to fixed L2. The pulled-back
operator has common domain H2 intersect H1_0 and changes continuously in
operator norm from this domain to L2. On a fixed contour enclosing the
whole cluster, the resolvent identity and the convergent Neumann series
give the full projection P. Its rank remains m because two projections
at norm distance less than one are injective on each other's ranges.

At the reference geometry L+P is invertible: its cluster eigenvalues are
shifted by one, and its other eigenvalues retain their nonzero gap.
After decreasing the geometric ball, its complete inverse is still given
by a norm-convergent resolvent perturbation. Thus

    R=Q(L+P)^(-1)Q : Q L2 -> Q(H2 intersect H1_0)             (2.2)

is uniformly bounded. The graph norm is controlled by the H2 norm and
conversely on this fixed smooth domain; the usual local second-derivative
elliptic estimate, patched over finitely many boundary charts, supplies
this equivalence. At the circular reference it also follows by angular
separation and the one-dimensional radial energy estimate. A sufficiently
small coefficient perturbation absorbs its highest-derivative error.
In particular L R=R L=Q on the relevant domains. NO eigenvalue inside P
is inverted, whether it is zero, positive, or negative.

Let Bf be a bounded H2 lifting of outer data f in H^(3/2)(Sigma), with
zero inner trace. Such a lifting may be made in a fixed outer collar by
Fourier extension in its tangential coordinate and a normal cutoff, then
pulled to the current wall. Define

    Z f=Q B f-R Q L B f.                                    (2.3)

It has the prescribed outer trace, zero inner trace, P Zf=0, and
Q L Zf=0. These assertions follow by applying QL and using L(PB) in
range P. Changing B by a zero-boundary lift changes (2.3) by zero:
for w in the Dirichlet domain, Qw-RQLw=0. Thus Z is intrinsic.
It is uniformly bounded H^(3/2)(Sigma)->H2(A).

Every Helmholtz field u in A with zero inner trace and outer trace f has
the unique decomposition

    u=Vc+Zf,       Kc+Jf=0,
    (Jf)_i=integral_Sigma f partial_nu_Omega v_i ds.          (2.4)

To prove it, u-Zf has zero boundary. Its Q component is killed by the
invertible Q part of L, so it lies in P. Pair Lu=0 with v_i. Green's
identity gives integral_A v_i LZf=integral_Sigma f partial_nu v_i,
because Zf is orthogonal to P. This proves the sign in (2.4).

All these operators retain the entire complementary spectrum. They are
not finite sections. For a shape velocity eta their fixed-coordinate
derivatives can, for example, be written using

    DP[eta]=(2pi i)^(-1) integral_contour
                (z-L)^(-1) DL[eta] (z-L)^(-1) dz,           (2.5)

and the derivative of Q(L+P)^(-1)Q, including BOTH derivatives of Q and
-Q(L+P)^(-1)(DL+DP)(L+P)^(-1)Q. These formulas explain why neither a
three-mode truncation nor a reciprocal of the split third eigenvalue is
an adequate replacement.

## 3. Exact finite source loads and the adjoint boundary sensor

Select m moments from (1.2), collect their kernels in the column vector
kappa_I, and their prescribed plane coefficients in t in C^m. Define

    M_ij=I_i(partial_nu_D v_j),
    (B_I f)_i=I_i(partial_nu_D Zf).                           (3.1)

Assume M is invertible on the chosen neighborhood. For any additional
moment J_* with kernel kappa_* and prescribed plane coefficient t_*, put

    d_j=J_*(partial_nu_D v_j),
    r_*=t_*-d M^(-1)t.                                      (3.2)

The corrected boundary kernel is

    kappa_ann := kappa_* - d M^(-1)kappa_I.                  (3.3)

Its pairing with EVERY cluster inner normal is zero:

    integral_Gamma kappa_ann partial_nu_D v_j ds=0.          (3.4)

There exists a unique W in H2(A) with

    LW=0,  W|Gamma=kappa_ann,  W|Sigma=0,  PW=0.             (3.5)

It is given explicitly by the counterpart of (2.3): take an inner lift
B_in kappa_ann and set W=Q B_in kappa_ann-R Q L B_in kappa_ann.
This initially gives QLW=0 and PW=0. Green's identity with v_j gives

    integral_A v_j LW
       =integral_boundary W partial_n_A v_j
       =-integral_Gamma kappa_ann partial_nu_D v_j=0.

Thus also PLW=0. Uniqueness follows from (2.2) for a zero-boundary
difference orthogonal to P. The bound for W in H2 is uniform whenever
the complement bound, the geometry, M^(-1), and these finitely many
moment kernels are uniformly bounded. It does not involve the smallest
nonzero eigenvalue INSIDE the cluster.

These constructions are independent of the chosen cluster basis:
under V->VC, M->MC and d->dC, the row d M^(-1) is unchanged.
The physical spectral projection P and the condition PW=0 are unchanged
as well. In particular a different smooth real frame does not change
the residual, the boundary kernel or its actual-trace sensor.

The central identity, for the COMPLETE actual fixed-plane field, is

    r_* = -integral_Sigma F partial_nu_Omega W ds.            (3.6)

Indeed (1.3) makes the inner integral of kappa_ann q equal to r_*.
The bilinear, unconjugated Green identity for U and W reads

    0=integral_boundary (U partial_n_A W-W partial_n_A U)
      =integral_Sigma F partial_nu_Omega W
                         +integral_Gamma kappa_ann q.

This proves (3.6), including its sign. Complex kernels are allowed, and
the identity is complex linear in F; its real and imaginary parts are
two real bounded functionals. It is an equality for actual source q,
not a selected eigenfield or an arbitrary free density.

Writing Sigma=X_b(theta), let

    ell_*(f)=-integral_0^(2pi)
                  f(theta) partial_nu W(X_b(theta))|X_b'|dtheta.
                                                               (3.7)

The sensor density belongs to H^(1/2) and hence to L2. With
||f||_2^2=(2pi)^(-1) integral |f|^2 dtheta,

    |r_*|<=C_*||F||_2,
    C_*=sqrt(2pi)|| |X_b'|partial_nu W ||_(L2(dtheta)).       (3.8)

This continuity in the geometric C4 topology is uniform through all
crossings inside P. It makes (3.6) stronger than a root-only necessary
condition. It is NOT a claim that ell_* is a cokernel functional of the
full derivative of the trace map.

For clarity the full finite spectral load is exact as well. For the actual
U, (1.3),(2.4),(3.1) give

    c=M^(-1)(t-B_I F),
    K M^(-1)t=(K M^(-1)B_I-J)F.                             (3.9)

For every unselected source row,

    r_*=(J_* partial_nu_D Z-d M^(-1)B_I)F=ell_*(F).         (3.10)

One may use any finite list of these equations as a screen. The exact
root system is K M^(-1)t=0 together with ALL unselected r_*=0. It has a
converse: V M^(-1)t then solves Helmholtz, vanishes on both walls, and
its whole inner normal has all moments of p. The addition formula gives
S_Gamma q_*=p on an inner disk. Extending V M^(-1)t by zero through
Gamma and adding S_Gamma q_* cancels the distributional source and
equals p on that disk; unique continuation through Omega gives
V M^(-1)t=p-S_Gamma q_* in A. The latter is the actual outgoing
correction of p outside D and vanishes on Sigma. Thus it is an original
matching pair. Finitely many source rows alone are NOT sufficient.

## 4. The triple annulus and an ordinary actual-trace lower bound

Put

    phi_m(r;a)=J_m(r)Y_m(a)-Y_m(r)J_m(a),
    b_(m,j)(a)=the j-th zero to the right of a.

Choose the first intersection b_(0,2)(a)=b_(3,1)(a) and call the common
outer radius b. These are exact definitions. Here is the needed spectral
justification inside this argument. As a decreases to zero the radii
tend to j_(0,2) and j_(3,1), respectively, with j_(0,2)<j_(3,1).
There are no extra zeros before the limiting first Bessel zero: between
successive zeros of J_m the ratio Y_m/J_m is strictly increasing, since
its derivative is 2/(pi r J_m(r)^2), and takes the value Y_m(a)/J_m(a)
exactly once. This also preserves the numbering of later zeros.
At x=j_(0,2), contiguous-order zero interlacing gives J_1(x)<0,
x>pi>sqrt(8), and the recurrence gives J_3(x)=(8/x^2-1)J_1(x)>0.
Since j_(3,2)>j_(0,2), this proves that j_(3,1)>j_(0,2).
The inequality j_(1,1)>pi follows by applying the Dirichlet Poincare
inequality to sqrt(r)J_1, whose potential is 3/(4r^2)>0.

For fixed m,j, after sqrt(r) times the radial field the potential is
(m^2-1/4)/r^2. Hence b_(m,j)(a)-a tends to j pi as a tends to infinity:
on each fixed-length interval the normalized ODE converges to the sine
equation, with the zero count and simple-zero continuity retained.
The difference of the two radii changes sign, so the first intersection
exists and is positive. At that intersection separation and strict
min-max comparison in m^2/r^2 give exactly

    ker L=span_R{phi_0,phi_3 cos3theta,phi_3 sin3theta}.       (4.1)

For m=1,2 the first radial eigenvalue is below one and the second is
above; for m>=4 even the first is above one. Radial simplicity excludes
other m=0,3 states. The high-order lower bound (m^2-9)/b^2 and discreteness
of the finitely many remaining radial states give a positive full gap.
The Hankel Wronskian also gives phi_m'(a)=-2/(pi a).

Take the REAL reference basis in the order displayed in (4.1), transport
it by the whole projection, and select the moments (0,3c,3s). Then

    M_0=D_mu=diag(-iH_0(a),-iH_3(a),-iH_3(a)),
    t=(1,-2i,0)^T,       d_0=0       for J_*=I_1c.           (4.2)

The normalization follows either by (1.2) directly or by the local
regular/outgoing decomposition phi_m=-iH_m(a)J_m+iJ_m(a)H_m.
Put Mhat=M D_mu^(-1), dhat=d D_mu^(-1). Therefore

    r_1=2i-dhat Mhat^(-1)t,
    Im r_1>=2-||dhat||sqrt(5)/(1-||Mhat-I||).               (4.3)

In particular Im r_1>=1 on the exact operator box

    ||Mhat-I||<=1/2,       ||dhat||<=1/(2sqrt(5)).            (4.4)

These quantities depend on the complete transported cluster and its
complete normal traces. Splitting one state does not affect (4.4).

At the circle the adjoint W in (3.5) is completely explicit. Since
Delta_1=J_1(b)-H_1(b)J_1(a)/H_1(a)=i phi_1(b;a)/H_1(a) is nonzero,

    W_0(r,theta)=(i/2)H_1(a)
       [J_1(r)Y_1(b)-Y_1(r)J_1(b)]
       /[J_1(a)Y_1(b)-Y_1(a)J_1(b)] cos theta,
    partial_r W_0(b,theta)=-cos theta/(pi b Delta_1),
    ell_0(f)=f_(1c)/Delta_1,
    f_(1c)=pi^(-1) integral_0^(2pi) f(theta)cos theta dtheta.
                                                               (4.5)

This W is orthogonal to (4.1), so it is precisely the complement-selected
solution. Its norm as a complex linear functional on normalized L2 is

    C_0=sqrt(2)/|Delta_1|.                                  (4.6)

Continuity from Section 3 allows one to impose the additional exact box
condition C_h<=2C_0. Combining it with (4.3)-(4.4) proves

    ||Tr_Sigma(p+s_D)||_2 >= |Delta_1|/(2sqrt(2)) >0.         (4.7)

The combined operator box contains a full positive-radius ball in X.
It retains the separation and analytic-geometry margins of Section 1.
It is uniform when the third eigenvalue tends to zero, changes sign, or
coincides with the other two. No decimal radius of this shape ball has
been enclosed, and none is claimed. The constant on the right is defined
by the exact circular radii, not their earlier floating approximations.

At the circle the actual trace has full Fourier expansion

    F_0(theta)=Delta_0+sum_(n>=1)2i^n Delta_n cos(n theta),
    Delta_n=J_n(b)-H_n(b)J_n(a)/H_n(a).                      (4.8)

Thus ell_0(F_0)=2i directly. This checks the factor, orientation and
normalization in (3.6) against the COMPLETE plane source.

## 5. Positive-width membership and the COMPLETE actual derivative

The preceding sensor construction is an L2 statement and needs no
exponential desmoothing. It consequently cannot inherit an unpaid
full-symbol estimate by notation alone.

There is nevertheless a legitimate positive-width trace domain here.
Choose 0<tau<sigma sufficiently small relative to the fixed reference
wall separation and then decrease the X ball. For real source points
y on Gamma, the squared complex distance from X_b(theta+it) to y stays
in a neighborhood of the positive real axis, bounded away from zero,
for |t|<=tau. This follows from the positive reference separation and
uniform bounds for the holomorphic graph and its first derivative.
The branch of H_0(sqrt(distance squared)) continued from t=0 is therefore
holomorphic there with all fixed theta derivatives bounded.

The complete outgoing Dirichlet problem has a locally uniformly bounded
inverse. One construction uses a fixed enclosing circle with its exact
outgoing Fourier DtN, a fixed-domain variational pullback, outgoing
uniqueness and a Neumann perturbation of the reference exterior inverse.
Equivalently the whole combined-field boundary equation may be used.
In either construction the smooth actual q has a locally bounded weak
trace norm; its complete inner source is never truncated. Pairing q with
the separated outer Hankel kernel just described gives a holomorphic
outer trace. Cauchy estimates at a slightly smaller width, followed by
the Fourier coefficient bound, prove F in A_tau'^s for every tau'<tau,
uniformly in the shape ball. The plane part is entire. The same argument
applies to its outer gradient and to the outgoing response to inner
boundary data. This proves membership in a fixed positive-width space,
but NOT in a modulus-desmoothed mixed target needed for a full inverse.

For actual material normal velocities eta_a,eta_b, the normal-graph
derivative is exactly

    DF[eta_a,eta_b]=-E(q eta_a)+g eta_b,
    g=partial_nu_Omega U_D|Sigma,                            (5.1)

where E is the COMPLETE outgoing Dirichlet transfer from Gamma to Sigma.
The Euler derivative has boundary data -q eta_a and is outgoing, which
proves (5.1) by exterior uniqueness. For the radial chart (1.4), write
eta_j=(e_r.nu_j)h_j and t_b=(e_r.tau_b)h_b. Its pulled-back derivative is

    DF_rad[h]=-E(q eta_a)+g eta_b+t_b partial_s F.            (5.2)

The inner tangential derivative vanishes because the inner trace is
identically zero. The outer term in (5.2) does not vanish away from a
root. Likewise g-q_Omega=Lambda_Omega^+ F; replacing g by the actual
outer-obstacle source without this term would change the derivative.
Equations (5.1)-(5.2) map the full shape spaces into a smaller fixed
positive-width trace space in the neighborhood just described.

Since (3.6) is an identity at EVERY geometry, differentiation gives

    Dr_1[eta]=ell_h(DF[eta])+(D ell_h[eta])F_h.              (5.3)

This is an exact off-root correction. Only at a genuine root does the
second term vanish. In particular the derivative of the normalized
spectral source residual cannot be substituted for the derivative of
the physical trace at the nonzero circular base.

No translation has been spent as a fake normal control. With material
parameters translated together, U_(D+t)(x+t)=exp(it1)U_D(x).
At a root both true translation velocities are in the full kernel;
off-root the moving trace obeys the displayed covariance, including
any reparametrization term used in a radial chart.

## 6. A source-selected two-state geometric family

This section proposes a more economical family than locking the entire
triple spectrum. Its claims are proved inside this author argument and
are not imported from the free-input SECTION.

For the real cluster basis let c_*(h)=M(h)^(-1)t. Its real and imaginary
parts are independent near the circle. At the circle

    c_*=(i/H_0(a), 2/H_3(a), 0)^T.                           (6.1)

To check the independence without a sampled phase, put E_j=H_j(b)/H_j(a).
The endpoint derivative signs give E_0>0>E_3. Also b>j_(0,2)>sqrt(8):
differentiate phi_m in a and integrate the radial Wronskian to get
b_(m,j)'(a)=a phi_m'(a)^2/[b_(m,j) phi_m'(b_(m,j))^2]>0.
The limit at a=0 then proves the asserted strict bound. The recurrence gives

    H_3(b)/H_0(b)=(8/b^2-1)H_1(b)/H_0(b)-4/b.

Nicholson's positive formula for |H_0|^2 is strictly decreasing in b,
so Re(H_1/H_0)=-(log|H_0|^2)'/2>0. Hence Re(H_3(b)/H_0(b))<0.
The negative real ratio E_3/E_0 implies Re(H_3(a)/H_0(a))>0 and thus
Re(H_0(a)/H_3(a))>0. The ratio of the second to the first coefficient
in (6.1) is -2i H_0(a)/H_3(a), with nonzero imaginary part, as required.

Define the real unit vector

    n(h)=[Re c_*(h) cross Im c_*(h)]
                         /|Re c_*(h) cross Im c_*(h)|.       (6.2)

For a real symmetric three by three matrix K,

    Kc_*=0  iff  K=omega n n^T for some omega in R.          (6.3)

Indeed K kills the two independent real vectors Re c_*,Im c_*; symmetry
then makes its image lie in their one-dimensional orthogonal complement.
Conversely that rank-one matrix kills both vectors. This is precisely
five independent real spectral conditions. The extra scalar omega is
a spectral geometric parameter, not an incident coefficient.

Use six real compensating SHAPE coefficients s=(s0,s3c,s3s,s6c,s6s,sb)
and two independent outer coefficients B1,B2:

    h_a=s0+s3c cos3theta+s3s sin3theta
                              +s6c cos6theta+s6s sin6theta,
    h_b=sb+B1 cos theta+B2 cos2theta.                        (6.4)

At zero the differential of the full K is the Hadamard matrix

    DK[h]=a integral h_a j_a j_a^T dtheta
                        -b integral h_b j_b j_b^T dtheta,
    j_a=gamma(1,cos3theta,sin3theta),
    j_b=(alpha,beta cos3theta,beta sin3theta),
    gamma=-2/(pi a), alpha=-2/(pi b E_0), beta=-2/(pi b E_3).
                                                               (6.5)

Terms from differentiating the basis disappear here because L vanishes
on the reference cluster. Differentiating the boundary condition gives
the trace -h partial_n_A v, and Green's identity gives the sign -integral
h_out partial_n v_i partial_n v_j; h_out=-h_a on the inner wall, which
proves (6.5) for these material-normal conventions.

The five inner modes span five dimensions of Sym3: their only annihilator
is diag(-1,1,1), since -j_a0^2+j_ac^2+j_as^2=0 pointwise. The outer mean
adds the missing direction because beta^2>alpha^2. Here is the analytic
check of that strict inequality. Nicholson's formula makes |E_n|^2 the
average of K_0(2b sinh t)/K_0(2a sinh t) under positive weight
K_0(2a sinh t)cosh(2nt)dt. The ratio is strictly decreasing in t, because
x K_1(x)/K_0(x) has derivative x[(K_1/K_0)^2-1]>0; K_1>K_0>0 follows
from their positive cosh integral. Increasing n strictly increases the
likelihood ratio of the weights. The double-integral covariance identity
therefore makes |E_n| strictly decrease with n. Thus |E_3|<|E_0|.
This establishes the complete six-dimensional rank in (6.5).

Apply the finite-dimensional implicit function theorem to

    K(s,B)-omega n(s,B)n(s,B)^T=0.                           (6.6)

Its s derivative at (0,0,0) is the invertible six-by-six map just proved.
All matrix entries depend smoothly, in fact analytically in these finite
parameters, through the full projection and resolvent; n has a fixed
nonzero denominator. There is consequently one local function s(B,omega)
solving (6.6), with s(0,0)=0 and D_B s(0,0)=0. The latter follows because
the two B harmonics are orthogonal to all frequencies 0,3,6 in (6.5).

For omega!=0 the full Dirichlet kernel is exactly two dimensional: K has
rank one, all remaining annular states stay outside the retained cluster,
and the positive Gram matrix G does not change the nullspace. The sole
nonzero cluster eigenvalue of L is omega n^T G^(-1)n, so its sign is the
sign of omega. For omega=0
the whole retained cluster is at eigenvalue zero. The field

    V_*(B,omega)=V_h M(h)^(-1)t                              (6.7)

solves Helmholtz, vanishes on both walls, and has the three selected
source moments EXACTLY equal to the original p moments. No claim is made
that its remaining moments agree with p.

The inner wall in (6.4) has threefold rotation and centroid zero. The
outer wall is even and its x centroid is nonzero for small B1!=0:
its x first moment is pi(b+sb)^2 B1+O(|B1||B|).
Any common Euclidean isometry fixes both centroids, so its linear part
fixes e1. Hence it cannot reverse or rotate the prescribed incident
direction. This removes that particular common-isometry defect by actual
geometry. It does not remove the source equations.

All sufficiently small (B,omega) lie in the exact box of Section 4, so
the COMPLETE physical field of the inner shape still satisfies (4.7).
Thus this source-selected two-state redesign also has no original root
in its whole small parameter box. Leaving the third eigenvalue free does
not provide a singular-amplitude escape: c_*=M^(-1)t stays bounded, and
so do the sensor W and the complementary inverse.

## 7. The finite first-order response and its off-root correction

The local construction permits an explicit check linking the two maps.
At B=omega=0 the regular field associated with (6.7) is

    G_*=J_0(r)-2i J_3(r)cos3theta.                           (7.1)

This auxiliary field records three prescribed source moments. It is not
p and is not an allowed replacement for the incident field.
The derivative of (6.7) in B1,B2 has zero inner boundary data and outer
data minus the auxiliary normal times the chosen outer harmonic. Its
nonresonant radial order n is a combination of J_n and H_n; its regular
coefficient equals outer boundary data divided by Delta_n. Normalization
of the three selected moments removes all added resonant components.
The resulting missing dipole residual therefore satisfies

    partial_B1 r_1=q_b0/Delta_1,
    partial_B2 r_1=q_b3/(2Delta_1),
    q_b0=-2i/(pi b H_0(b)), q_b3=-4/(pi b H_3(b)).           (7.2)

Equivalently the dipole itself has columns
d1=2i/(pi b H_0(b)Delta_1), d2=2/(pi b H_3(b)Delta_1).
Their real determinant is

    Im(conjugate(d1)d2)=-|d1|^2 Re(H_0(b)/H_3(b))>0,        (7.3)

with the sign established in Section 6. They are genuine geometric
directions in the necessary source map. They are not missing incident
controls or an additional pair of columns to add to an already complete
shape derivative.

At fixed inner circle the ACTUAL derivative is outer evaluation alone.
Write the complete original-plane outer normal as

    g_p(theta)=g_0+sum_(n>=1)g_n cos(n theta),
    g_0=J_0'(b)-J_0(a)H_0'(b)/H_0(a),
    g_n=2i^n[J_n'(b)-J_n(a)H_n'(b)/H_n(a)]  (n>=1).        (7.4)

The resonant equalities give g_0=q_b0 and g_3=q_b3. Thus (4.5) and the
FULL actual response yield

    ell_0(DF[B1])=(g_0+g_2/2)/Delta_1,
    ell_0(DF[B2])=(g_1+g_3)/(2Delta_1).                     (7.5)

Comparing (7.2) with (5.3) gives the exact moving-sensor terms

    (partial_B1 ell)_0 F_0=-g_2/(2Delta_1),
    (partial_B2 ell)_0 F_0=-g_1/(2Delta_1).                 (7.6)

Every Fourier mode of p has been included in (7.4); the few coefficients
in (7.5) are selected by the indicated multiplication and integration,
not by truncating the field. No claim that these corrections vanish has
been made. Equations (7.5)-(7.6) state exactly what is lost by treating
the source-map response (7.2) as the physical Newton response at this
nonroot.

The omega direction by itself keeps both walls threefold symmetric in
this family. The entire transported cluster consists of functions fixed
by rotation through 2pi/3, since it starts in that representation and
the commuting projection retains its rank. Therefore d=0 and
r_1(0,omega)=2i identically. In particular freeing the third eigenvalue
does not improve the first-order dipole load. The positive determinant
(7.3) remains useful for finite continuation, but no radius reaching a
zero, no simultaneous smallness of the other moments, and no actual
full phase inverse have been obtained.

## 8. Exact scope, full-cokernel obligations, and construction decision

The sensor ell_1 is not the full real cokernel of DF. Its geometry
derivative appears in (5.3), and r_1 itself varies on the proposed
family. Calling it a cokernel vector away from a root would be a false
identification. The spectral matrix K is likewise not the finite
Schur matrix of the full actual shape derivative.

For a genuine reduced actual-trace calculation one must still retain
both full real shape spaces, use the actual q and g in (5.1), and prove
the full Laurent phase factorization and normalized commutator estimates
on its chosen positive-width target. Conditional on that whole high
inverse B_H, the correct finite shape matrix remains

    S=A_LL-A_LH B_H A_HL,
    ker A={(v,-B_H A_HL v):v in ker S},
    Lambda_l(y)=l dot[y_L-A_LH B_H y_H], l in ker S^T.        (8.1)

Here A denotes the normalized real actual phase derivative, not the
annular domain A or the matrix K of Sections 2 and 6. These Lambdas,
after the actual input/output coordinate transforms, give its entire
real cokernel. The complete low columns are already included in S.
The formula is exact linear elimination, not a claim that the needed
high inverse, the actual rank, or nonlinear fixed-target membership
has now been certified at some nonsymmetric geometry.

The exact flux identity removes at most one real compatibility. It
does not remove the source load (4.3) or all of (8.1). The positive thin
strip membership proved in Section 5 also does not pay the full moving-
modulus inverse domain. No Newton step, high-tail numerical truncation,
or singular-value computation was used this round.

The small triple-annulus family is therefore dropped again as a direct
original-plane launch, now for the quantitative reason (4.7), uniform
through the full third-state splitting. The source-selected family
(6.4)-(6.7) is retained as a geometric continuation mechanism, not a
near-root. A finite continuation would have to leave the exact sensor
box, keep M and the full cluster complement controlled, and make ALL
remaining original source residuals small at the same geometry. It
would then still have to pay (8.1), its complete nonlinear range and
error estimates, and an exact zero. The earlier failed two-harmonic
endpoint supplies no evidence for doing that continuation numerically.

The present result does not classify hypothetical actual roots, settle
the U2 index task, prove C3's general-input SECTION, or construct C2's
connected reflector and arm. Their advisory inputs remain separate.
The original fixed-plane uniqueness/counterexample target is OPEN.

## 9. Source and audit ledger

The whole current C3 author manuscript was read via shared GM
9dd0bb26338ecdfe, including its exact-width estimates, real control
matrix, moving-normal slice, affine anchor and topology boundary.
The earlier complete C3 construction note and the two own C1 manuscripts
were consulted. No unverified C3 assertion is used as a proved brick:
the cluster, source and geometric calculations needed here are internal.

The historical R014 full-Laurent/commutator/Schur mechanism is retained
at its documented scope. The R001/R013 whole-source and topology ledgers
and the C093-C095 positive-interface ledger are retained. No historical
certificate is rerun or relabeled as native acceptance.

Public references consulted:

* NIST DLMF 10.5.2-3: W(J_n,Y_n)=2/(pi r) and
  W(J_n,H_n^(1))=2i/(pi r); 10.6: the exact order recurrences;
  10.23.7: Graf's addition with the source radius larger than the field
  radius. These are used only with integer orders and the branch
  continuous from the real separated source/field geometry.
* DLMF 10.9.30: for x>0,
  J_n(x)^2+Y_n(x)^2=(8/pi^2) integral_0^infinity
  K_0(2x sinh t)cosh(2nt)dt. DLMF 10.32.9 gives
  K_nu(x)=integral_0^infinity exp(-x cosh t)cosh(nu t)dt.
  The phase and order inequalities in Section 6 are derived here from
  these precise real-axis formulas. Positive-zero interlacing and order
  monotonicity use the standard conventions of DLMF 10.21.
* Julian Haddad and Marcos Montenegro, The C^r dependence problem of
  eigenvalues of the Laplace operator on domains in the plane,
  arXiv:1505.02453v4 (latest listed version, 9 April 2016), Section 3,
  proof of Theorem 3, pp. 8-10: fixed-domain bilinear pullback and the
  boundary Hadamard matrix. The exact PDF and extracted text are saved
  under downloads/. Their individual-eigenbranch theorem is NOT invoked:
  its simple-root hypothesis is not the desired triple crossing, and
  its printed multiplicity notation is inconsistent. The entire cluster
  and boundary identities used here are constructed in Sections 2-3.

Matlas searches were made before the new argument. The adjacent-order
query returned unrelated ODE results, none used. The domain-perturbation
query led to the exact Haddad-Montenegro paper just described. The
unrelated layer and foliation hits were not used. There was no new
inverse-scattering theorem or original counterexample supplied by search.

Internal stress tests: (i) L_t=diag(0,0,t) shows why removing only two
states makes a complementary inverse cost 1/|t|; (2.2) avoids this by
retaining all three. (ii) The circular normalized field (7.1) satisfies
the selected moments but fails the dipole exactly, so selected-moment
matching cannot be a sufficient criterion. (iii) The exact family
(6.6) satisfies all source-selected spectral equations yet remains
outside the original source image by (4.7). (iv) The complete response
(7.5)-(7.6) identifies the precise off-root term lost by freezing the
sensor. These are tests of proposed shortcuts, not original physical
counterexamples.

No fact_submit, mathematical computation, actor creation, account/model
change, or outward message/publication was performed. All new results
remain AUTHOR UNVERIFIED pending an individually authorized gate.
