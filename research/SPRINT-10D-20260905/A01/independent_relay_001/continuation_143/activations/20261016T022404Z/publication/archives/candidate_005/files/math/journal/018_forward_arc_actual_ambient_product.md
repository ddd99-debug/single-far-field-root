# The first-contact forward arc: actual visibility and one paid source product

AUTHOR_RESEARCH after frozen001-004. This is a concrete source input to the
same first-incidence reflection problem, not a new uniqueness assertion or
a separately frozen geometry result. Coordinator018 suggested the segment
identity; the proof and common actual-source product below are checked here.
Coordinator013-017 supply diagnostic context only. Schapira's full proof has
not yet been read or imported; two publisher-PDF fetches timed out.

## 1. The initial visibility hypothesis and the entire planar disk

Retain exactly packet002's initial visible patch at b0=rho e1 and its same
escape Y. Do not assume an arbitrary D has this patch. Work in journal017's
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
If s=v2>0, journal017 gives theta=(v1-z)/s>=-b'. The exceptional circle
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
projective null-line source on the forward arc or at (z,0,0), by journal017.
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

## 4. One full divisor-coordinate product, including all forward contacts

Write theta=tan(eta/2). The forward arc is

    a(eta)=(z+b sin eta, b+b cos eta,0),
    eta in I=[2 arctan(theta_+), pi].                   (A8)

Its angular length is less than 2pi. Set e=d0/1024. Use the product

    |y-Y|<e, |xi|<b e, |sigma|<e,
    Re eta in (inf I-e/b, sup I+e/b), |Im eta|<e/b.

For r(xi,sigma)=sqrt[xi-(b+sigma)^2] choose the holomorphic root near i b.
It exists on the complete indicated product since

    |xi-(b+sigma)^2+b^2|<4b e<b^2/2.

Define the AMBIENT source chart, for every full target y, by

    v1=y1+(b+sigma)sin eta,
    v2=y2+(b+sigma)cos eta,
    v3=y3-r(xi,sigma).                                 (A9)

Then q_y(v)=xi EXACTLY. The full Jacobian and volume form are

    det d(v1,v2,v3)/d(xi,eta,sigma)=-(b+sigma)/(2r),
    dv1 wedge dv2 wedge dv3
        =-(b+sigma)/(2r) dxi wedge deta wedge dsigma.    (A10)

The determinant never vanishes. The chart is one-to-one after the stated
small margins: the angular interval has width <2pi, b+sigma stays near
positive b, and r uses the specified root. For eta in this rectangle pick
eta0 in I with |eta-eta0|<=2e/b. Elementary sin/cos derivative bounds for
|Im eta|<e/b<1/2048, and |r-i b|<4e, give

    |v(y,xi,eta,sigma)-a(eta0)|<12e<d0/8.              (A11)

Thus the ENTIRE product has the SAME actual ambient s_K and full sharp
from (A5), with (A7). This pays all source directions, both independent
source variables, and all full target coordinates. It is stronger than
separate noncharacteristic charts at isolated contacts. No chart of D is
asserted analytic: its actual real patches are smooth two-chains embedded
in this holomorphic ambient chart.

## 5. What is paid for the actual full Green form, and what is not

Use the complete source form

    alpha_y^sigma[w]
      =iota_(w grad_v Phi_sigma - Phi_sigma grad_v w)
                               (dv1 wedge dv2 wedge dv3),          (A12)

where w=s_K is the ACTUAL continuation of s_D on the paid forward source
patches. Both physical source terms and the original orientation remain.
Since both w and Phi solve Helmholtz away from xi=0, d_v alpha=0.
On xi=zeta^2, pull (A12) back using the FULL Jacobian (A10). The base
(eta,sigma) is a convex rectangle times a disk. Contracting those two
variables to a base point gives an explicit holomorphic homotopy operator
K with alpha=d(K alpha): its pullback to the one-dimensional zeta fiber
has no two-form. This is precisely the full-product argument of packet003,
now with this complete forward-arc product actually supplied. In particular
every closed lifted two-cycle inside this SAME product has zero full-Green
period. Matching lifted boundaries are required when two source patches
are compared. A sign change of zeta is not silently reset.

At each actual forward contact the source traces really equal (A12), by
section 2. Compactness provides finitely many real source collars where
this equality holds. Deformations supported in these collars must carry
the entire true source chain and both traces. A smooth localization of a
deformation is allowed as a chain construction; multiplying a free cutoff
into an invented holomorphic density is not. Their entry and exit branches
and matching boundaries are governed by packet003, with the common
product (A9) now available even for nonisolated forward contact sets.

This does NOT by itself deform the entire original Gamma_D through all
remaining backward contacts, establish a full one-sided hyperfunction at
y=Y, or identify any post-contact germ with the physical far branch.
The product is only a neighborhood of the forward arc, not all sources.
No global cycle or new unconditional competitor exclusion is inferred.

## 6. An additional exact approach to the opposite real source

For a backward contact let a be its projective opposite point. It lies on
the forward arc. If a is absent from Gamma_D, consider the null segment

    y_h=(1-h)Y+h a,  0<h<=1.

For EVERY original real source v, not only the incident one,

    q_(y_h)(v)=(1-h)q_Y(v)+h|a-v|^2.                  (A13)

At first contact q_Y(v) is never negative real: being real forces v3=0,
and the first-root property then gives q_Y(v)>=0. If v3!=0, the imaginary
part in (A13) has its fixed nonzero sign for h<1. If v3=0, (A13)>0 because
a is absent from the compact Gamma_D. At h=1 every source gap is positive.
Hence the SAME principal-root actual source formula pays compatible full
germs all along this open-ended segment, joined to the physical germ at
the real point a in G_D intersect G_K. The real segment R-to-a and (A1)
pay that common-fluid identification, including when a lies on the circle.

This is a concrete branch statement at the actual opposite source, not a
uniform tube at the endpoint h=0. It does not yield a power-law lower bound
for all kernel gaps as h tends to zero. Near a smooth degenerate source
contact (F3 of journal016), a displacement can cancel the linear real
part while the remaining imaginary part depends on uncontrolled higher
derivatives of the actual source graph. Thus no analytic-wavefront or
boundary-trace conclusion is claimed from (A13) alone. If a itself is a
source, use its paid actual ambient field from sections 2-5 instead.

## First open arrow and hostile tests

The unresolved compact first-source set can only matter through its
backward contacts; the forward contacts have actual ambient source fields
and the common product above. Backward contacts are nonglancing, and their
opposite real characteristic sources are absent or actual-common-fluid
analytic. The unpaid arrow is STILL to turn the known FULL quartic zero
germ and these actual source facts into the required microlocal trace /
reflection / removability statement for the SAME original germ.

The Wick substitution X3=i t gives partial_x^2+partial_s^2-partial_t^2+
kappa^2 and a timelike quartic wall with symbol chi>0. It does not permit
an arbitrary extension of the real initial data through D, or imposition
of a future zero boundary condition on a newly chosen wave solution.
Holomorphy of the restricted scalar trace is not transverse holomorphy.
Kernel incidence, source-cycle periods, and actual target monodromy remain
distinct. All later work here is unreviewed; T_Q1 and general CB unresolved.
