Current status: packet005 has an actual scoped correct response, bound05:48:54Z. See ACCEPTANCE_PACKET_005.json. Acceptance covers only the exact visible-start local full-germ theorem; later branch/source-cycle research and T_Q1 remain unproved.

# Actual full-germ continuation through the first source contact

Complete author proof of T_first_contact_continuation_Q1 in the accompanying
statement. AUTHOR_RESEARCH; no independent acceptance is inherited. The
result is local and retains exactly the visible-start hypothesis. It is
not T_Q1, general CB uniqueness, or a new excluded competitor class.

## I. Physical foundation and the first-contact setting

The imported physical theorem is local-C048, Appendix F section2,
data/c143.refs/C048_P.md lines1-46, complete proof supplied and read.
For a fixed smooth bounded obstacle with connected exterior, at every
fixed real kappa>0 the outgoing exterior Dirichlet problem is uniquely
solvable for H^(1/2) data, with fixed-annular H1 and H^(-1/2) normal-trace
bounds; smooth data have smooth traces, differentiated radiation holds,
and a zero full far field forces a zero outgoing field. No interior
nonresonance or uniform inverse over varying obstacles is assumed.

The COMPLETE carrying PROOF_PACKET_002.md sections1-2 supplies normalization,
the initial full two-variable wall germ, and the physical formulas below.
Its sections4-6 prove existence of a finite first source incidence under
the exact visible-start hypothesis. Its actual proof is a dependency;
its review verdict is not a replacement for that proof. All new arguments
are given below. No theorem from packet003 or004 is imported to fill a gap.

Write nu_D for the normal from D into its own exterior, gamma_D=partial_nu u_D,
s_D=u_D-p, p=exp(i kappa delta.y). With (Delta+kappa^2)Phi_+=-delta and
Phi_+=exp(i kappa r)/(4pi r), the complete physical exterior formula is

    s_D=-D_+p-S_+gamma_D+S_+(partial_nu p).

The whole-plane identity D_+p-S_+(partial_nu p) is0 in the exterior and
-p in the interior. Only its exterior germ is continued; the interior
real-source evaluation is not silently substituted. Thus the initial
exterior total germ is p-S_+gamma_D. Its FULL sharp is defined first by
u_D^sharp(y)=conjugate(u_D(conjugate y)); initially it is
p^- -S_-bar(gamma_D), with p^-=exp(-i kappa delta.y). All later source
deformations retain both scattered Green terms. The original phases are
unchanged by the construction.

Reduce the signed permutation Q to I by the same real coordinate change
on the complete obstacle and incident direction. The following further
real orthogonal coordinates are only a calculation device; the polynomial
and incident direction are transformed exactly. Let z_* be the first
source contact, and set z=z_* where no parameter is displayed. Before
that parameter the initial full germs have the same principal roots:
for a real source with nonzero third adapted coordinate the imaginary
part of q never vanishes, while on its zero plane q stays positive until
first contact. The whole original source wall is retained throughout.

# II. Exact first-contact geometry and the forward arc
## 1. Coordinates adapted to the supplied escape curve

Take Q=I; a signed permutation gives the identical calculation. Use the
real orthonormal coordinates

    X1=y1, X2=(y2-y3)/sqrt2, X3=(y2+y3)/sqrt2.

Write b=z L(z)>0. Then the SAME Y becomes

    Y=(z,b,i b),  b^4=(z^4+z^2-1)/2, z>rho,
    P(X)=X1^2+X2^2+X3^2+X1^4
                     +(X2^4+6X2^2X3^2+X3^4)/2-1.

The actual quartic normal is

    N=grad P(Y)=(n,m,i ell),
    n=2z+4z^3, m=2b-4b^3, ell=2b+4b^3,
    chi=N.N=n^2-32b^4=4(4-3z^2+4z^6)>0.                (G1)

The final equality follows by substituting b^4; it is the same supplied
noncharacteristic identity. The curve derivative obeys

    b'=n/(8b^3), N.Y'=0.                                (G2)

Real source incidence q_Y(v)=0 means EXACTLY

    v=(x,s,0), (x-z)^2+(s-b)^2=b^2,
    s>=0.                                               (G3)

If s=0 the source is v=(z,0,0), outside closure(K), since z>rho. For every circle point other than that endpoint, s>0 and one has the rational parameter

    theta=(x-z)/s,
    x=z+2b theta/(1+theta^2), s=2b/(1+theta^2).           (G4)

This parameter is a real coordinate on the SAME incidence circle, not a
new angular source assumption on D.

## 2. The first-contact inequality is essential

Retain the exact visible-start equal-data hypothesis, without nesting.
Packet002 supplies the full starting zero germ and forces a first
incidence z_*. Every source v at that first incidence has X3=0, so
q_(Y(z))(v) is real for every real z>rho, and is strictly positive for
rho<=z<z_*. No assumption that v belongs to K is used in this inequality.
Consequently its derivative, with v held fixed, satisfies at z_*

    partial_z q_(Y(z))(v)=2(z-x)-2b's
                         =-2s(theta+b') <=0.

Thus every finite-parameter actual first-contact source has

    theta>=-b'=-n/(8b^3).                               (G5)

This does not require a nondegenerate fold, an isolated contact, or a
nonzero actual density. Omitting (G5) loses the conclusion below.

## 3. Exact opposite null direction and its real source

Set w=v-Y, so w.w=0. The two roots of the Helmholtz principal symbol with
the same restriction to the complex tangent plane of P=0 are w and

    w_ref=w-2(N.w)N/chi.                                (G6)

This is a purely algebraic orthogonal reflection of a covector, NOT a
claimed reflection law for the actual field. It preserves the bilinear
square and the tangent restriction. Here

    d=N.w=n(x-z)+m s+8b^4 is real.

Write w_ref=(X_ref,T_ref,-i b_ref). Then

    b_ref=b+2d ell/chi>0.                               (G7)

Indeed, if r_N=sqrt(n^2+m^2)>ell, the range of d on the circle is
b[ell-r_N,ell+r_N]. Hence b_ref>=b(r_N-ell)/(r_N+ell)>0.
The rescaled null direction (b/b_ref)w_ref therefore corresponds to a
REAL source on the SAME incidence circle:

    v_ref=Y+(b/b_ref)w_ref.                              (G8)

Thus the proposed shortcut that the reflected direction is never real is
FALSE for this actual quartic path. A stronger use of FIRST contact is
required. Scaling is positive, so (G2) also gives

    partial_z q_(Y(z))(v_ref)
        =(b/b_ref) partial_z q_(Y(z))(v).                (G9)

For the finite rational parameter, direct substitution into (G8) gives

    theta_ref=-(n theta+4b)/(8b^3 theta+n).              (G10)

One direct check is to put g=4b^3 theta^2+n theta+2b and d=s g. The ratio
for theta_ref has numerator chi theta-2ng and denominator chi+16b^3g.
They factor as -(n theta+4b)(n+8b^3theta) and (n+8b^3theta)^2.
At theta=-b' the image is the omitted circle point v_ref=(z,0,0).

The fixed parameters are

    theta_-=-b'-sqrt(chi)/(8b^3),
    theta_+=-b'+sqrt(chi)/(8b^3)
            =-4b/(n+sqrt(chi)).                         (G11)

theta_- is incompatible with (G5). The other fixed source will be shown strictly outside K. In particular the only possible first-contact glancing point is on that forward arc.

## 4. The outward fixed source and its entire forward arc are outside K

First, -1/2<theta_+<0. Here is an exact convenient bound, not a scan.
Set t=z^2 and L=b/z. We have t>61/100 because (61/100)^2+61/100<1,
and L<89/100 because L^4<=5/8<(89/100)^4. Therefore

    n-4b-2b^3
      =2z[1+2t-2L-tL^3]
      >2z[(1295031/1000000)(61/100)-78/100]
      =2z(996891/100000000)>0.

If 8b<=n then n+sqrt(chi)>8b immediately. Otherwise, squaring the two
positive quantities shows the same conclusion from
chi-(8b-n)^2=16b(n-4b-2b^3)>0. Hence
4b/(n+sqrt(chi))<1/2, as asserted.

For any real circle point put X=x-z. Direct expansion, using
X^2+s^2=2bs, gives the EXACT identity

    P(v)-d
      =X^2[(X+2z)^2+2z^2]+s^4/2+4b^3s-6b^4.           (G12)

At theta=theta_+ one has d=0 and s/b=2/(1+theta_+^2)>8/5.
The last three terms in (G12) consequently exceed

    b^4[(8/5)^4/2+4(8/5)-6]=(2298/625)b^4>0.

The first term is nonnegative. Thus P(v(theta_+))>0. For
theta_+<=theta<=0, both x and s increase with theta: x'>0 and s'>=0.
Also x>=z-b>0, since L<1. The real partial derivatives
P_x=2x+4x^3 and P_s=2s+2s^3 are positive. P(v(theta)) therefore increases
on that interval. For theta>=0, x>=z>rho already gives P(v)>0. We have proved

    theta>=theta_+  ==>  v(theta) is outside closure(K).  (G13)

No assertion was made about the other arc, which may contain actual
reference and competitor incidence points.


# III. Actual forward visibility and source norms

## 1. The initial visibility hypothesis and the entire planar disk

Retain exactly packet002's initial visible patch at b0=rho e1 and its same
escape Y. Do not assume an arbitrary D has this patch. Work in Part II above
orthonormal coordinates, with Y=(z,b,i b), R=(z,b,0), b^4=(z^4+z^2-1)/2.
Let z_* be the first Gamma_D source incidence, and in the remainder put
z=z_*, b=b(z_*). The closed planar disk C(z) is centered at R(z), has radius
b(z), and lies in X3=0.

For rho<=z<z_* this entire CLOSED disk is disjoint from closure(D).
Indeed C(rho)={b0} is disjoint from closure(D), with a positive distance.
If a disk first met closure(D) at an earlier parameter, compactness and
Hausdorff continuity of the disks give a first intersection. It cannot be
in the open disk, since a strict disk inequality persists at slightly
earlier parameters. It cannot be an interior material point either:
openness of D and continuity of the disk give an earlier intersection.
Thus the intersection is a point of Gamma_D on the circle, exactly a q=0
incidence, contrary to the definition of z_*. The same argument gives

    interior C(z_*) is disjoint from closure(D).                    (A1)

The center path R(z) lies in G_K, since its first coordinate z>rho makes
P(R)>0, and it lies in G_D by (A1). It starts in the paid common infinity
component. Thus its entire path belongs to that SAME component. No
accessibility through a hidden fluid component is inferred.

Every first source is in X3=0 and has q_(Y(t))(v)>0 for rho<=t<z_*.
If s=v2>0, Part II gives theta=(v1-z)/s>=-b'. The exceptional circle
point s=0 is v=(z,0,0) and will be included explicitly below.

## 2. Whole-segment visibility of the forward arc

Use n=2z+4z^3, m=2b-4b^3, chi=n^2-32b^4 and

    theta_+=-4b/(n+sqrt(chi)),  -1/2<theta_+<0.

The FORWARD closed arc consists of theta>=theta_+ together with (z,0,0).
For theta_+<=theta<=0, write v=(z+X,s,0), d=nX+ms+8b^4>=0,

    v_lambda=(z+lambda X, b+lambda(s-b),0),
    u=[b+lambda(s-b)]/b,  0<=lambda<=1.

Using X^2+s^2=2bs and z^2+z^4-1=2b^4, direct expansion gives

    P(v_lambda)=lambda d+b^2(1-lambda)^2
      +b^4[-2-4lambda+4u+u^4/2]
      +(lambda X)^2[(lambda X+2z)^2+2z^2].              (A2)

Here s/b>8/5, so u>=1+3lambda/5 and u^4>=1+12lambda/5. The bracket
is at least 5/2-2lambda/5>=21/10. Every other term is nonnegative.
For theta>=0 the segment has first coordinate >=z>rho. The endpoint
(z,0,0) is handled by this same first-coordinate argument. Consequently

    every R-to-forward-arc segment is wholly in G_K;
    P(v)>=2b^4 on the ENTIRE closed forward arc.        (A3)

If a forward point v is an actual first Gamma_D source, its OPEN segment
from R lies in the fluid disk (A1) and in G_K. It therefore approaches v
from the common infinity component. Smooth one-sidedness of Gamma_D makes
its sufficiently small fluid half-ball connected, so that whole local
fluid collar is in the same component. Rellich/unique continuation from
the legitimate common infinity component gives u_D=u_K in that collar.
Since v is strictly in G_K, u_K is an ACTUAL analytic ambient extension
across v. Both Cauchy traces of s_D coincide there with those of s_K.
This assertion does not require analytic Gamma_D or nonzero gamma_D.

Every backward first source, -b'<=theta<theta_+, has the opposite
projective null-line source on the forward arc or at (z,0,0), by Part II.
That opposite point is either absent from Gamma_D, or is itself a visible
first source and has the actual ambient extension just proved. The other
glancing parameter theta_- is incompatible with first contact. The
remaining glancing parameter theta_+ is forward-visible. These statements
retain all simultaneous and degenerate contacts.

## 3. A uniform actual reference-field neighborhood of the WHOLE forward arc

Put M=max(1,z+2b). Every forward-arc point a has |a|<=M, and closure(K)
has radius <1. In the original orthonormal coordinates
|grad P(x)|<=2|x|+4|x|^3 for real x. Applying the mean-value inequality on
the segment from a to a closest point of closure(K), and using (A3), gives

    dist(a,closure(K)) >= d0 := 2b^4/(2M+4M^3)>0.       (A4)

Also d0<=b/2. For |h|<d0/8 and any original reference source w in Gamma_K,
let r=|a-w|>=d0. Then

    Re[(a+h-w).(a+h-w)]
      >=r^2-2r|h|-|h|^2 >=(47/64)r^2.                (A5)

Thus the same principal roots and the actual reference formula
s_K(v)=-<gamma_K,Phi_+(v-.)> are holomorphic on the union of these FULL
three-variable balls. All overlaps agree from this SAME real-source
formula. The analogous full sharp is -<bar gamma_K,Phi_-(v-.)>.
This is an actually paid ambient field, not a replacement of the moved
source trace by zero, and not an all-Q continuation assumption.

For completeness explicit finite source-field bounds are available here.
Set R0=3M and m0=sqrt(47)d0/8. Define

    C0=e^(kappa R0)/(4pi m0),
    C1=e^(kappa R0)(kappa R0+1)R0/(4pi m0^3),
    C2=e^(kappa R0)/(4pi) [kappa/m0^2+1/m0^3
                  +kappa^2 R0^2/m0^3
                  +3kappa R0^2/m0^4+3R0^2/m0^5].      (A6)

These bound Phi, its gradient, and its Hessian respectively, by direct
differentiation of e^(+/- i kappa sqrt(q))/(4pi sqrt(q)). Let A_K be the
real area of Gamma_K and N_K=||gamma_K||_(H^-1/2), with the actual fixed
positive-problem bound from C048/packet002. On the displayed balls,

    |s_K| <= N_K sqrt(A_K)(C0+C1),
    |grad s_K| <= sqrt(3) N_K sqrt(A_K)(C1+C2).          (A7)

The same estimates hold for the full sharp. They use the H1 bound for
the H1/2 kernel norm as in packet002. All constants in (A4)-(A7) are
explicit geometry and the already paid actual positive-problem norm.
They do not involve an unknown continuation norm for gamma_D.


# IV. The actual causal past and its full zero-wall trace

## 3. A whole actual causal-past domain, not merely the escape curve

Use the real Wick variables (x,s,t), embedded as (x,s,i t). Let

    L_M=partial_x^2+partial_s^2-partial_t^2+kappa^2,
    P_M=x^2+s^2-t^2+x^4+(s^4-6s^2 t^2+t^4)/2-1.

At Y_M=(z,b,b) the real wall normal is (n,m,-ell), with
n=2z+4z^3, m=2b-4b^3, ell=2b+4b^3 and

    n^2+m^2-ell^2=chi>0.                              (J9)

The wall is timelike. The escape tangent (1,b',b') instead has Lorentz
square 1: the z-first contact must not be called a chronological first
contact.

Part III proves that the open planar disk B_b(R), R=(z,b), is D-fluid
and connected back to the paid common infinity component. Consider

    0<t<b, |X-R|<b-t, X=(x,s).                         (J10)

Its closed source-plane disk B_t(X) lies strictly inside B_b(R). For each
real source v with v3=0, therefore |X-v_parallel|>t. For v3!=0 the kernel
has nonzero imaginary part -2t v3. All original source q values avoid
zero and the negative real axis. Compactness gives a full complex target
neighborhood at every point of (J10), with compatible principal roots.
The path from t=0 at X to this point stays in the same source-gap domain.
Its real starting point is actual D-fluid in the first-contact disk.
It follows that the real-source formula on (J10) is the SAME actual
physical germ, not an arbitrary smooth extension through D. It solves
L_M u=0 there and is real analytic in all three Wick variables.

## 1. Connectedness of the actual past-wall patch

Near Y_M=(z,b,b), write the wall as x=f(s,T), with f_s=-m/n and
f_T=ell/n<89/100 at Y. Shrink so |f_T|<9/10. For a past time lag tau>0
put s=b+tau w. The condition that the wall point belongs to the strict
past cone of Y is

    F(tau,w)=[(f(b+tau w,b-tau)-z)/tau]^2+w^2-1<0.     (W1)

The quotient extends analytically to tau=0, where

    F(0,w)=(f_s w-f_T)^2+w^2-1.

This strictly convex quadratic has negative minimum because
1+f_s^2-f_T^2=chi/n^2>0. For small tau, F_ww remains positive on |w|<=1,
the minimum remains negative, and its two endpoint zeros remain simple.
Thus each wall section inside the cone is one interval. Their smoothly
varying endpoints show that the small whole past-wall patch is connected.

It contains a paid zero germ. Start at Y(z_*-delta), hold its wall
coordinate s=b(z_*-delta) fixed, and move backward in T along x=f(s,T).
The spatial speed is <9/10. Its source-plane disks are therefore nested
strictly inside the initial source-free disk at that starting point.
The actual principal-root formula is paid along the whole wall path,
and its full zero restriction propagates from the known starting germ.
At T=b-tau, let delta tend to0. The endpoint tends to
(f(b,b-tau),b,b-tau), whose spatial distance from R is <(9/10)tau.
For delta sufficiently small the endpoint lies strictly inside the past
cone. Analytic identity on the connected wall patch just proved makes
the actual trace zero on that whole patch. This supplies the wall trace
used in the later energy-uniqueness comparison, not a future trace.


# V. One complete source deformation and closed initial patch

## 1. Compact separation of the remaining backward sources

Put Y=(z,b,i b), R=(z,b,0), and let S={v in Gamma_D:q_Y(v)=0}.
The first-contact disk gives q_Y(v) outside the negative real axis, with
q_Y(v)>=0 whenever it is real. The compact set S lies on the real circle

    v3=0, (v1-z)^2+(v2-b)^2=b^2.

Every point of S obeys the first-contact inequality theta>=-b'. Its
forward subset, theta>=theta_+ plus the endpoint (z,0,0), is compact.
Part III supplies actual common-fluid collars there, equality of BOTH
scattered Cauchy traces with s_K, and full complex neighborhoods where the
same actual s_K is holomorphic with the displayed positive-problem bounds.
These facts persist on relatively open source patches around that compact
forward subset; no analytic regularity of Gamma_D is assumed.

Choose a real smooth function psi on Gamma_D with 0<=psi<=1, equal to1
near all forward first sources, and with compact support in those paid
source collars. This is a deformation function, not an analytic density.
Shrink its support to the common forward-arc neighborhood of Part III.
Let S_0=S intersect {psi=0}. If S_0 is nonempty, it is a compact set of
strictly backward sources. Part II's exact factorization therefore gives

    d(v)=grad P(Y).(v-Y) <= -eta <0 on S_0,             (C1)

where eta=-max_(S_0)d is a positive number determined by the actual compact
source geometry. If S_0 is empty, the source deformation below already
removes every first incidence in a full target neighborhood of Y.

## 2. One explicit positive-q deformation, with both Green terms

For targets y near Y and real source v in supp(psi), write r0=y3-v3.
The source collars can be chosen with |v3|<b/8, and the target ball with
|y3-i b|<b/8. Thus |r0|>3b/4. Choose a fixed lambda>0 small enough that
lambda<b^2/16 and the displacements below stay in the paid actual ambient
reference neighborhoods. Define, for 0<=s<=1,

    T_(y,s)(v)_1=v1, T_(y,s)(v)_2=v2,
    T_(y,s)(v)_3=y3-sqrt[(y3-v3)^2+s lambda psi(v)].     (C2)

The root in (C2) is the holomorphic root near r0, NOT a newly selected
principal root of that source expression. It is fixed by value r0 at
s=0. The complete small product has |s lambda psi/r0^2|<1/8, so that
this root is single valued and nonzero. Extend T as the identity off
supp(psi). The vanishing of psi near the patch boundaries makes a smooth
deformation of the entire real source cycle. Its central property is EXACT:

    q_y(T_(y,s)(v))=q_y(v)+s lambda psi(v).              (C3)

The displacement is bounded by 2lambda/b. Choose lambda additionally so
this is smaller than a fixed eighth of the paid ambient source radius on
the support. All moved sources, not merely their endpoints, then carry
the SAME actual s_K and its gradient. For fixed real v the map (C2) is
holomorphic in all three target variables; it remains smooth in v.

The original complete exterior representation is

    s_D(y)=integral_(Gamma_D)
                 [s_D(v) partial_nu_v Phi_+(y-v)
                           -Phi_+(y-v) partial_nu_v s_D(v)]dS_v,
    s_D|Gamma=-p, partial_nu s_D=gamma_D-partial_nu p.    (C4)

On the moved support use the complete ambient two-form

    alpha_y[w]=iota_(w grad_v Phi_+ - Phi_+ grad_v w)
                                      (dv1 wedge dv2 wedge dv3),
    w=s_K.                                            (C5)

Both functions solve Helmholtz, so d_v alpha=0 off q=0. Its restriction
to the original oriented real source patches is exactly (C4), by the
actual collar trace equality. On the unmoved complement keep the original
two traces in (C4). No moved value trace is set to -p, no normal trace is
discarded, and no cutoff is inserted into w.

For every incoming target with all original q values avoiding the
negative real axis, (C3) avoids zero along the whole deformation: adding
a nonnegative real number cannot create zero from a value off that axis.
The target kernel roots therefore lift continuously from their original
positive-real-source roots. The real three-chain swept by (C2) lies in
the paid ambient source region wherever it moves. Stokes with (C5), and
the unchanged matching boundaries, proves EXACT equality of the deformed
integral with (C4) for the full incoming target germ.

The orientation on the new chain is its pushforward from Gamma_D. For
fixed y the actual differential in a real source tangent direction is

    d(T_3)=(r0/r_s)dv3-(s lambda/(2r_s))dpsi,
    r_s=sqrt[r0^2+s lambda psi].                       (C6)

Thus the whole surface Jacobian and both trace factors are transported;
this is not a scalar-density prescription. For example its surface area
factor is at most L^2 with

    L=3+2lambda ||dpsi||_infinity/b.                    (C7)

The estimate is deliberately loose. It follows from |r_s|>b/2 and
|r0/r_s|<2 on the chosen product.

The same construction, with Phi_- and w=s_K^sharp, applies to the FULL
sharp field. Its original traces are -p^- and bar(gamma_D)-partial_nu p^-.
The root deformation is identical, not a new illumination or phase choice.

## 3. The whole closed exterior past disk has a positive source gap

Fix 0<h<1 and let T=hb. In Wick coordinates let

    Sigma_T={ (X,t0): t0=b-T, |X-(z,b)|<=T,
                                P_M(X,t0)>=0 }.        (C8)

This is the CLOSED exterior part of the past Cauchy disk. Its strict
disk interior is paid by Part IV(J10). A rim point has the unique form

    y_h(a)=(1-h)Y+h a

with a on the original real incidence circle. For EVERY real source v,

    q_(y_h(a))(v)=(1-h)q_Y(v)+h|a-v|^2.                (C9)

If its imaginary part is zero then v3=0, and both summands are nonnegative.
Therefore q_(y_h(a))(v)=0 if and only if v=a in S. In particular, each rim
target has at most ONE incident source, even when S at Y is nonisolated.
On the entire closed past disk, all q values avoid the negative real axis.

For v=a in S_0, the Wick polynomial along this null segment satisfies

    P_M(y_h(a))=h d(a)+h^2 R(h,a), |R(h,a)|<=H b^2,    (C10)
    H=2+12(||Y||+sqrt(2)b)^2.

Indeed the Hermitian norm of a-Y is sqrt(2)b. The original diagonal
quartic Hessian has operator norm at most 2+12||y||^2, unchanged in norm
by the real orthogonal and Wick coordinate maps. Taylor's integral
remainder gives (C10). Choose

    h<min(1/2, eta/(2H b^2))                            (C11)

and also small enough for the complete disk and its collars to lie in
the already chosen local target neighborhood. Then every source in S_0
has its rim point strictly on P_M<0. None is in Sigma_T.

For all targets of Sigma_T and all original real sources, the modified
kernel argument is

    q_new(y,v)=q_y(v)+lambda psi(v).                    (C12)

It cannot be negative real. It cannot be zero in the strict disk interior.
On the rim, zero would require v=a in S and psi(a)=0, but (C10)-(C11)
exclude that point from Sigma_T. Compactness therefore pays the actual
strict gap

    g= min_(Sigma_T x Gamma_D)
           dist(q_new(y,v),(-infinity,0]) >0.           (C13)

This is a concrete positive minimum over the explicitly constructed
actual source cycle and compact initial patch. Positivity has been proved;
it is not a renamed unknown continuation norm. The case S_0 empty uses
the same argument directly at Y and a small full target ball.

Let R1>=1 bound ||y-v|| for the displayed real-source product and a unit
target collar. From (C12), a full complex target displacement e changes
q_new by at most 2R1||e||+||e||^2. Hence a full neighborhood of Sigma_T
of radius less than min(1,g/(8R1+4)), further reduced only to preserve
the paid source neighborhoods of (C2), has all modified arguments away
from the cut and with modulus at least g/2. The same principal kernel
roots work on that ENTIRE neighborhood. It supplies one consistent
holomorphic deformed-source integral, rather than separate balls with
unpaid overlap choices.

## 4. Actual analytic data, norms, wall corners and entry matching

The deformed integral is holomorphic in all target variables on that
neighborhood: parameterize its chain by the original compact real source
surface, use (C2) and (C6), and differentiate under a uniform gap. On moved
patches the actual s_K is holomorphic; the original smooth traces on the
unmoved complement are fixed amplitudes. Holomorphic dependence of a
family of smooth chains is enough here; no analytic Gamma_D is asserted. Every initial-patch neighborhood meets
the strict incoming past in an open set. There the deformed expression
equals the actual Helmholtz germ by Stokes. The holomorphic identity
theorem therefore proves its Helmholtz equation throughout the initial
neighborhood as well; no target-dependent-chain differentiation term is
silently omitted.

For a fully explicit finite majorant, let Q and R2 bound respectively
|q_new| and ||y-T_(y,1)(v)|| on the resulting compact target-source collar.
Set g0=g/2 and

    K0=exp(kappa sqrt(Q))/(4pi sqrt(g0)),
    K1=exp(kappa sqrt(Q))(kappa sqrt(Q)+1)R2/(4pi g0^(3/2)). (C14)

These bound the complete kernel and its source gradient. Let M0,M1 be
the actual reference-field bounds (A7) of Part III, on the chosen moved
source support; those bounds are already expressed in N_K, area(Gamma_K)
and explicit source geometry. The integral (C4)-(C5) is bounded by

    area(Gamma_D)[K1+kappa K0]+||gamma_D||_L1 K0
      +L^2 area(supp psi)[M0 K1+M1 K0].                (C15)

This overcounts the moved part and is harmless. The finite L1 norm is of
the SAME actual smooth positive-problem trace, not a free density. The
full sharp satisfies the same bound. Add the original entire p or p^-
to bound the total fields. Their coefficient-one phases remain intact.
Cauchy estimates on the supplied full target collar now give genuine
factorial bounds for this INITIAL patch. This use of analyticity is
different from Part IV's finite-jet estimates at the unresolved target.

On the strict past disk this field equals the actual incoming full germ,
by (C3)-(C5). The full zero restriction on the local two-variable quartic
there was paid in Part IV. At every initial-wall corner of Sigma_T,
the deformed field is holomorphic on a full target ball and the wall is
a connected analytic graph after shrinking the ball. That wall graph
contains points from the strict past disk. The identity theorem therefore
continues zero to the entire local wall graph. This pays ALL initial
Dirichlet compatibility conditions, not only u=0 at a corner point.

The closed initial patch can be enlarged slightly within these paid
neighborhoods. In particular choose a small later apex neighborhood of Y
whose past intersections with t=t0 and the exterior stay in this enlarged
patch. Compactness and the strict source gap pay such an enlargement.
This is the domain needed for a local exterior mixed problem whose
solution is to be shown analytic near Y. Initial derivatives and corner
data come from the actual holomorphic field just constructed.


# VI. Analytic Lorentz normal coordinates

The real wall is x=f(s,T), and at the target

    f_T=ell/n=(b/z)(1+2b^2)/(1+2z^2)<b/z<89/100.       (E1)

Shrink the real chart so |f_T|<9/10. Thus its fixed-s time tangent is
future timelike. This supplies the time parameter for the following map.
## 3. Analytic coordinates that prevent loss of normal derivatives

For the analytic commutator estimate use Lorentzian Gaussian normal
coordinates (r,theta,t) around N. Parameterize N analytically by (theta,t),
with its t vector future timelike, and let n_L be its analytic unit
spacelike normal. The map is explicitly

    Psi(r,theta,t)=X_N(theta,t)+r n_L(theta,t).          (E4)

Its Jacobian is nonzero at r=0. The normal lines are straight Lorentz
geodesics. Since n_L has constant Lorentz square1 and is orthogonal to
the wall tangents, the metric in this chart has

    g_rr=1, g_ra=0, a in {theta,t}.

Shrinking keeps the tangential metric Lorentzian and partial_t timelike.
The pulled-back equation is therefore exactly of the form

    L U=partial_r^2 U+g^{ab}partial_a partial_b U
                         +h^r partial_r U+h^a partial_a U+kappa^2 U. (E5)

The coefficients are analytic in all three variables. Crucially the
second normal coefficient is the CONSTANT1 and there are no mixed
normal-tangential second derivatives. Tangential differentiation of (E5)
therefore has no uncontrolled second-normal commutator.

All analytic geometry bounds are paid from the actual polynomial wall.
For the quartic, solve P_M=0 for x using P_x=n>0, choose the branch of
sqrt(chi) positive at Y, and use (E4). A sufficiently small closed complex
chart has P_x away from0, chi away from0, and the Jacobian of (E4) away
from0. These are explicit polynomial/analytic functions of z,b and the
chosen chart, not unknown field data. On a smaller chart Cauchy estimates
give constants A,B>0 such that for every multiindex beta,

    ||partial^beta g^{ab}||_infinity,
    ||partial^beta h^j||_infinity <= A B^|beta| |beta|!. (E6)

One may obtain A as a finite coefficient bound on the larger complex
chart and B as its reciprocal margin. The strict margins n>0, chi>0 and
(E1) prove existence of that chart before any continuation of the field.
These geometry constants have no dependence on an unknown analytic
normal trace. The initial analytic field norm and radius are supplied by
Part V(C13)-(C15), using the actual source data and deformed cycle.


# VII. The final closed initial footprint

## 2. Use the Gaussian time slice itself as the initial surface

Part V used a physical-time disk because its rim formula is simple.
The same proof works on any sufficiently close spacelike slice: a rim
point on the past cone is still (1-h)Y+h a for a real circle point a,
with h>0 now depending on that point. The exact all-source identity

    q_((1-h)Y+h a)(v)=(1-h)q_Y(v)+h|a-v|^2             (F2)

and the uniform bad-source inequality P_M((1-h)Y+h a)<0 hold for EVERY
sufficiently small h, not just a fixed h. Thus the positive-q source
deformation pays the closed exterior patch on the new slice as well.

For specificity use the Gaussian normal chart Psi(r,theta,t) of
Part VI, with X_N(theta,t)=(f(theta,t),theta,t). At Y its physical
time-coordinate differential is

    dt=[-n ell dx-m ell ds+(n^2+m^2)dT]/chi.            (F3)

This follows by evaluating dt on partial_r=(n,m,ell)/sqrt(chi),
partial_theta=(-m/n,1,0), and partial_t=(ell/n,0,1).
For a future unit-time causal vector (e1,e2,1), |e|<=1, put
r_N=sqrt(n^2+m^2). Then

    r_N/(r_N+ell) <=dt(e1,e2,1)<=r_N/(r_N-ell).        (F4)

The lower bound exceeds1/2. In a small fixed chart it may be weakened
to1/4, and the upper bound doubled. Hence t is a genuine time function.
The closed past-cone footprint on t=b-tau is compact, has diameter O(tau),
and every rim parameter satisfies 0<h<=4tau/b. Choosing tau so that
4tau/b obeys Part V(C11) and the chart margins pays its ENTIRE
exterior initial patch with precisely the same actual source deformation.
Its modified arguments have a positive compact distance from the cut.

This choice puts both the initial data and the analytic energy estimate
on the flat coordinate slice t=b-tau. The wall corners are paid as before.
The wall section has strict cone-interior points near each corner; this
also follows from transversality of a timelike wall with the null cone
on a nearby spacelike slice. In the graph description it follows from
the simple endpoint zeros in Part IV(W1). Full holomorphic zero restriction then
supplies every compatibility condition there.

Enlarge the paid initial patch by a positive collar. A sufficiently small
future target neighborhood of Y has its whole past initial footprint
inside that collar. This follows from compactness and continuity of the
spacelike-slice intersections of the causal cones; an escaping sequence
as the apex tends to Y would have a limit in the original compact patch.
The analytic energy region can therefore have a nonzero width around Y,
not a vanishing apex volume.


# VIII. Smooth mixed solution with actual initial data

## 3. Smooth construction in a structure-preserving global cylinder

The Gaussian-coordinate principal part is

    partial_r^2+g^{tt}partial_t^2
                       +2g^{t theta}partial_t partial_theta
                       +g^{theta theta}partial_theta^2,           (S5)

with g^{tt}<0 and g^{theta theta}>0. The latter follows because partial_t
is timelike and the two-dimensional tangential metric is Lorentzian.
Extend its smooth coefficients outside the paid causal chart to a
cylinder 0<=r<=R with periodic theta, preserving these strict inequalities
and the CONSTANT normal coefficient1. Extend the lower coefficients
smoothly as well. There are no mixed normal principal terms. Dirichlet
conditions are imposed at r=0,R. The artificial face and periodic seam
can be chosen outside the entire causal lens.

Construct W as follows, with the initial time t0=b-tau flat. On
the local wall the actual initial germ is divisible by r; extend this
quotient smoothly to construct W=0 at r=0,R. Extend the local quotient by r with smooth real cutoffs, supported away from r=R and the periodic seam. The resulting W agrees with the actual analytic initial germ in a full neighborhood of the compact initial patch. Let chi(t) be1 near t0 and0 a little later, with its transition
inside the initial slab where LW=0 on the causal lens. Solve

    LZ=(chi-1)LW, Z(t0)=Z_t(t0)=0, Z|_(r=0,R)=0.

The forcing is identically zero near t0. Use finite Fourier modes in
theta and sine modes in r. Tangential derivatives preserve these spaces
and both Dirichlet faces. The Galerkin mass matrix -g^{tt} is positive.
Multiplication by bar(Z_t) gives a coercive energy with the positive
spatial coefficients1 and g^{theta theta}; the mixed time-theta term is
integrated by parts periodically. Its contribution has only bounded
coefficient derivatives. All lower terms are treated by Cauchy-Schwarz
and the added positive ||Z||^2 term.

For higher tangential derivatives the EXACT commutator has the form
(E7). In particular it has no second normal term, even in this merely
smooth global extension. Every fixed tangential order is controlled by
its own first-derivative energy and lower orders, with finite C^m
coefficient/forcing norms. These estimates are uniform in the Galerkin
dimension because Fourier projection commutes with the tangential
derivatives, and test functions stay in the projected space. A weak limit
has all these tangential derivatives and one normal derivative in L2.
The distributional equation then recovers all higher normal derivatives
inductively, using its constant normal coefficient1. Thus the limit is
C-infinity up to the wall. Energy uniqueness removes the subsequence
choice. This supplies the smooth solution used by the analytic estimate
without an unprovided analytic mixed-problem theorem.

U=W+Z solves LU=chi LW, which is zero on a full neighborhood of the
causal lens, and has zero Dirichlet trace. Its initial field and all PDE
jets there are the actual holomorphic ones. The extensions outside the
lens are smooth construction devices only; they do not supply analytical
data or alter the actual incoming-germ comparison.


# IX. Exact causal flux with the original mass sign

## 4. Exact causal flux and the negative mass

Use the physical signature (-,+,+) with coordinates (T,x,s), and for a
complex scalar v define the positive-mass stress tensor

    T_mn=Re(partial_m v conjugate(partial_n v))
       -(1/2)eta_mn[eta^ab partial_a v conjugate(partial_b v)+|v|^2]. (S6)

This is an ENERGY device; it does not change the PDE. Its divergence is

    partial^m T_mn=Re[(Box v-v)conjugate(partial_n v)]. (S7)

For the actual commuted equation (Box+kappa^2)v=F, the right side is
Re[(F-(kappa^2+1)v)conjugate(partial_n v)]. The extra term is bounded by
a fixed multiple of the positive energy. The Wick equation has therefore
kept its negative mass in v_TT-Delta v-kappa^2 v=0 exactly.

Contract (S6) with V=partial_t of the Gaussian chart. This is future
timelike and tangent to the wall. On the wall v=0 makes all tangential
derivatives zero, so grad v is normal and T(n,V)=0. On a null lateral
boundary the flux has the nonnegative outgoing sign: in an orthonormal
frame its quadratic part is a sum of squared null/tangential derivatives
and the nonnegative |v|^2 contribution, paired with a future timelike V.
The same positivity gives coercivity on each spacelike t slice. The
deformation tensor of V contributes only bounded coefficient multiples
of the energy. Integration of (S7) is therefore the localized inequality
used in (E8), with NO analytic cutoff and no loss in the causal speed.

This calculation also proves uniqueness/domain of dependence on the
actual Minkowski lens. The artificial global extension cannot introduce
incoming influence through its null boundary. It is applied separately
to every tangentially commuted field, which still has zero wall trace.


# X. Factorial estimates and full analyticity

## 4. Tangential analytic energy estimate

Let D^alpha=partial_theta^(alpha1) partial_t^(alpha2), m=|alpha|.
The tangential fields commute and preserve r=0. Thus D^alpha U also has
homogeneous Dirichlet boundary data on the FULL constructed time slab.
Commuting (E5) gives

    L D^alpha U
      =-sum_(0<beta<=alpha) binom(alpha,beta)
             [(D^beta g^{ab}) partial_a partial_b D^(alpha-beta)U
                  +(D^beta h^j) partial_j D^(alpha-beta)U].        (E7)

The potential is constant. The identity (E7) retains all coefficient
derivatives. When |beta|=1, its highest derivative is a FIRST derivative
of a tangential derivative of order m; when |beta|=j>=2 it is controlled
by the energy of tangential order m-j+1. This is the key absence of loss.

Use the spacelike Gaussian-time slices of a slightly larger causal lens whose apex
is AFTER the target. For each D^alpha U use the stress-energy multiplier
partial_t of (E4), which is uniformly future timelike and tangent to N.
The resulting energy is equivalent to its L2 first-derivative norm plus
its L2 norm. Dirichlet wall flux is zero and lateral causal flux is
nonnegative. Smooth coefficient bounds and coercivity give, with E_m the
maximum square-root energy over |alpha|=m, the upper Dini inequality

    E_m' <= C(m+1)E_m
       +C sum_(j=2)^m binom(m,j) B^j j! E_(m-j+1)
       +C sum_(j=1)^m binom(m,j) B^j j! E_(m-j).       (E8)

Increase C and B to absorb all finite coefficient counts and the j=1
principal term. This estimate has constants independent of m. The
multivariate binomial identity
sum_(|beta|=j,beta<=alpha)binom(alpha,beta)=binom(m,j)
justifies the displayed coefficients. The lower-order sum can be absorbed
in the same majorant as the principal sum. Taking the maximum of finitely
many energies is legitimate with an upper Dini derivative.

All initial derivatives in (E8), including time derivatives, are the
actual initial holomorphic derivatives. The Gaussian-time surface is
noncharacteristic, so its higher time jets are fixed recursively by LU=0
and the Cauchy data; they agree with the given initial germ. Its corner
compatibility was paid in Part V. Cauchy estimates therefore give

    E_m(t0)<=M L0^(m+1)(m+1)!                         (E9)

with M,L0 finite and determined by (C13)-(C15), the chart and the initial
patch volume. No C^m source norm without factorial control is used here.

For clarity a convergent majorant follows directly. Choose L0>=max(1,2B)
and let L(t)=L0 exp(C1(t-t0)), with C1 sufficiently large in terms of C,B.
Set

    F_m(t)=M exp(C1(t-t0)) L(t)^(m+1)(m+1)!.           (E10)

For the principal lower-index term the exact ratio is

    binom(m,j)B^j j! F_(m-j+1)/F_m
      =[(m-j+2)(m-j+1)/(m+1)] B^j L^(1-j)
      <=(m+1)B^j L^(1-j).                            (E11)

For j>=2 the geometric sum is at most (m+1)B^2/(L-B), bounded by
(m+1)B since L>=2B. The lower-order sum has an even smaller factorial
ratio and is bounded by a constant times (m+1)F_m. Since
F_m'/F_m=C1(m+2), comparison and induction in m in (E8) prove

    E_m(t)<=F_m(t)                                    (E12)

throughout the finite local slab. The analytic radius decreases at most
exponentially; it does NOT have to survive by comparing an initial
complex radius with the elapsed travel time. This is why a very small
but paid initial source gap still suffices.

## 5. Normal derivatives and full analyticity up to the wall

Choose a fixed small spacetime half-box near the target, inside the larger
causal lens and the analytic chart. Integrating (E12) in Gaussian time
gives L2 factorial bounds for D^alpha U and partial_r D^alpha U there.
The Jacobians and time foliations are uniformly equivalent on this box.

Recover all further normal derivatives from (E5). Here is a quantitative
majorant argument, avoiding an appeal to formal Taylor convergence. Let
C0,B0 bound all analytic coefficients and their derivatives as in (E6),
enlarging C0 to include their finite number and the potential. Choose
constants a>=2 and H>=1 sufficiently large that H>=2B0 and

    2C0/a^2+2C0/(aH)+2C0/(a^2 H)+2C0/(a^2 H^2)<1.    (E13)

Also enlarge H and M1 to dominate the two base normal orders0 and1 from
(E12). Induction in the normal order l gives, for every tangential alpha,

    ||partial_r^l D^alpha U||_L2
          <= M1 a^l H^(l+|alpha|)(l+|alpha|)!.         (E14)

To verify the induction, differentiate (E5) l times normally and alpha
times tangentially, and solve for partial_r^(l+2)D^alpha U. Every term on
the right has normal order at most l+1, so it is already bounded. For a
principal tangential term with k derivatives on its coefficient, the
ratio to the proposed order-N=l+|alpha|+2 bound is at most

    (C0/a^2)(B0/H)^k
         binom(N-2,k) k!(N-k)!/N! <=(C0/a^2)(B0/H)^k.

Summing over all splittings uses the same multivariate binomial identity.
Normal derivatives on that coefficient supply additional factors a^-j<=1.
The first-normal, first-tangential and zero-order terms similarly have
the other three prefactors in (E13). Their geometric sums are at most2.
Thus (E13) closes the induction. There is no normal derivative loss or
uncontrolled order-dependent constant in (E14).

On a smaller fixed half-box, the ordinary H2 Sobolev inequality in three
variables applied to each derivative, and (E14) two orders higher, give

    sup |partial^alpha U|<=M2 C2^|alpha| |alpha|!.      (E15)

The Sobolev constant is for a FIXED box and independent of alpha; the
factor (|alpha|+2)! is absorbed into C2^|alpha| |alpha|!. Taylor's formula
with remainder on this convex half-box then proves convergence to U,
with a positive radius controlled by C2. The same series at boundary
points extends across r=0. Hence U is real analytic on a full neighborhood
of the target, and has a holomorphic full three-variable extension.
Its PDE and zero boundary restriction continue by the identity theorem.

All field-dependent quantities in this estimate originate in the actual
initial source bound (C15). C,C0,B0,a,H depend only on the specified local
analytic quartic geometry, kappa, time slab and energy coercivity. No
unknown post-contact analytic norm is used to close the estimate.


# XI. Agreement with the actual germ and the local conclusion

Use the Gaussian initial patch from Parts V-VII and construct U by Part VIII.
The source formula pays a full holomorphic neighborhood of the entire
closed initial footprint, its enlargement and all wall corners. Hence
all initial Cauchy derivatives in the energy argument are actual field
derivatives. The boundary quotient by r used for the smooth initial
extension is paid THERE by the full holomorphic zero identity; no such
quotient is assumed at the target.

On a sufficiently small exterior open portion of the strict causal past
of Y, the actual field of Part IV is defined throughout the past domain
of dependence to the initial slice. It has the same Cauchy data and the
same zero wall trace. The causal energy uniqueness in Part IX therefore
identifies the constructed U with this actual field there. Part X proves
that U is analytic in a full target neighborhood at Y. Equality on this
open set of three real Wick variables identifies the full holomorphic
germs, by the iterated identity theorem. Thus the analytic extension of U
is continuation of the SAME incoming Helmholtz germ, not merely a
solution with a newly stipulated future trace.

The constructed trace vanishes on a real analytic open piece of the
timelike wall on both sides of the target time. Its full holomorphic
extension consequently vanishes on the full two-complex-variable
quartic germ. The same construction applies independently to the FULL
sharp initial field, with its original p^- and actual conjugate source
trace. Both functions solve the complexified original Helmholtz equation.
Returning through the real orthogonal coordinates, the signed permutation,
and the physical scaling gives exactly the statement. A small full ball
about the target contains a finite part of the escape curve on both sides,
so compatible transverse germs cover that segment.

The output radius is positive and paid: it comes from the explicit
modified source gap, the known ambient source bounds, the analytic
quartic coordinate margins, the factorial majorant and a fixed-box
Sobolev constant. No uniform competitor or frequency radius is asserted.
After this analyticity is proved, local division by P is legitimate;
no pole type, global quotient, or analytic-D premise is added.

# XII. Hostile tests, limits and the first open arrow

The CLOSED initial rim is essential. For a flat wave wall x=0, the
Dirichlet solution f(t-x)-f(t+x) can have a smooth nonanalytic reflected
front when f is flat but nonanalytic at0. Its past initial data fail to
be analytic at the incoming rim. The proof above pays precisely that
rim using the actual forward source traces and a full two-form deformation.
Finite incoming jets alone would not suffice.

The analytic commutator uses the exact constant normal coefficient1.
Discarding a variable second-normal commutator in a generic flattened
chart would invalidate the proof. All mixed coefficient derivatives
and normal-order factors are retained in (E7)-(E15). The physical Wick
operator has negative mass in the usual time-evolution form; (S6)-(S7)
use a positive modified ENERGY without changing that operator.

Multiple, nonisolated and degenerate first contacts are retained. Bad
sources are separated by a compact strict sign d<0; each rim target has
at most one incident source; the explicit positive-q deformation handles
all good patches together. No arbitrary tiny-collar removability or
source analyticity of D is assumed. The entire moving source form has
both traces and the original orientation, and its entry lift is paid
by the explicit nonzero homotopy. No source period is silently reset.

Schapira's reflection paper was read and context-checked, but no theorem
from it is imported. The analytic mixed construction and its regularity
are proved here. This is not claimed as new general PDE regularity theory.
Prior native correctness verdicts do not supply any step of this new proof.

The theorem is LOCAL first-contact continuation under the exact visible
start. The newly continued field need not equal a pointwise principal-root
evaluation of the original real-source integral after crossing. No
eventual fixed compact actual cycle, far outgoing branch identity, period
vanishing or new excluded competitor class is proved. No all-Q product
domain or hidden-patch accessibility is inferred.

First open arrow: the continued actual zero-wall germ -> a paid
source-cycle/branch law through the subsequent incidence interval with
an actual far two-phase bound. T_Q1 and general CB remain UNRESOLVED.

# theorem T_first_contact_continuation_Q1

## statement

The statement is exactly STATEMENT_PACKET_005.md, including its visible
start, complete actual field, first contact and local scope.

## proof

Parts I-V pay the original field, all source geometry and full initial
source data. Parts VI-IX give the actual initial footprint, smooth mixed
solution and exact localized energy. Part X proves factorial tangential
and normal estimates and full analyticity. Part XI identifies the actual
germ and its full wall restriction. Part XII preserves the unresolved
global branch and hidden-start limitations. Independent review is a
coordinator-owned later gate; this text is an author candidate.