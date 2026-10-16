# C143 derivation 002: an explicit full-germ return and a quartic wall defect

Author research. No independent response. No T_Q1 conclusion.

## The two physical traces are retained before simplification

Use normalized variables, Gamma=partial{P<0}, outward normal nu, p=exp(i kappa
delta.y), u=p+s, gamma=partial_nu u, t=partial_nu s=gamma-partial_nu p.
For Phi_+(y-v)=exp(i kappa r)/(4pi r), r=|y-v| at real exterior points,
the outgoing exterior Green identity is

    s=D_+(-p)-S_+t=-D_+p-S_+gamma+S_+(partial_nu p).

Green's identity for the entire original plane on the bounded material is

    D_+p-S_+(partial_nu p)=0 outside, and =-p inside.

Thus, ONLY on the actual exterior branch initially,

    u=p-S_+gamma.                                      (SR1)

The same entire-plane identity holds for Phi_-=exp(-i kappa r)/(4pi r).
Both kernels satisfy (Delta+kappa^2)Phi=-delta; their bounded-domain Green
identities have the same signs. Smooth physical traces are supplied by the
full C048 Appendix F section 2, read in this workspace. On the real interior,
the original two-trace representation of the outgoing s is zero (apply
exterior Green without a puncture). Consequently S_+gamma=p inside. That
piecewise interior identity is NOT exterior analytic continuation.

## A specified loop, with a full three-variable tube

All actual normalized source points satisfy |v|<1. Start at b=4e1. First
follow y=4 exp(i theta)e1, 0<=theta<=pi, ending at -4e1. Then follow the
real semicircle y=4(-cos theta e1+sin theta e2), 0<=theta<=pi, ending at b.
Call this loop L. Along its complex half,

    q_v(y)=(y-v).(y-v)=16 exp(2i theta)-8 exp(i theta)v1+|v|^2,
    |q_v-16 exp(2i theta)|<=9,
    |q_v|>=7.

On its real half q_v>=9. For any complex displacement h with ||h||<1/8,

    |q_v(y+h)-q_v(y)|<=2(4+1)/8+1/64=81/64.

Hence q_v never vanishes in these full complex balls; |q_v|>367/64.
Each ball has a holomorphic square root after selecting its sign. Overlap
continuation fixes the sign along L. Kernels and their source derivatives
are uniformly bounded there. With m=sqrt(367)/8 and M=41/8,

    |r_v|>=m, |r_v|<=M,
    |Phi_+|<=exp(kappa M)/(4pi m),
    ||grad_v Phi_+||<=exp(kappa M)/(4pi m)
                           (kappa+1/m) M/m.             (SR2)

These give C1 source bounds and hence H^(1/2)(Gamma) bounds with a fixed
geometric atlas constant. Pairing with the ACTUAL gamma in H^(-1/2)
therefore continues a full three-variable field germ, not only a scalar
restriction. The source form gamma dS is never replaced, truncated or moved.
The real positive-problem norm, not a norm of a desired continued density,
pays its bound. The loop radius 1/8 is independent of that norm.

The winding number of q_v on L is one: continuously scale v to zero. The
above lower bounds remain true throughout this homotopy. For v=0 the first
half has q=16 exp(2i theta), winding once; the real half has q=16. Thus every
source distance changes from r_v to -r_v. No local deletion of real-cycle
incidence points is assumed; this particular loop avoids ALL incidences.

Since Phi_+(r)->Phi_+(-r)=-Phi_-(r), and the source derivative transforms
with the same global minus sign, the complete two-trace return is

    s^L=D_-p+S_-(gamma-partial_nu p)=S_-gamma,
    u^L=p+S_-gamma.                                    (SR3)

The exterior simplification in the second equality uses the incoming
entire-plane Green identity; it is not deletion of the double layer.

## The returned defect is entire and observable

Put H_gamma=(S_+-S_-)gamma. Its kernel is

    J_kappa(q)=i/(2pi) sum_(n>=0) (-1)^n kappa^(2n+1) q^n/(2n+1)!.

This is entire in q and is sin(i-free notation): i sin(kappa sqrt(q)) /
(2pi sqrt(q)), with its removable value at q=0. The source pairing defines
an entire Helmholtz field. Define

    E=2p-H_gamma.                                      (SR4)

Then u^L=E-u on the exterior, and a second traversal returns u. This is
actual nontrivial monodromy: if u^L=u, then s is both outgoing and incoming,
so its far field and then s vanish; u=p cannot have zero boundary trace.

For the far-field convention s(r theta)=exp(i kappa r)F(theta)/r+O(r^-2),

    F(theta)=-(1/(4pi))<gamma, exp(-i kappa theta.v)>,
    E(y)=2p(y)+(i kappa/(2pi)) integral_S2 F(theta)
                                            exp(i kappa theta.y) dtheta.
                                                               (SR5)

The factor follows from integral_S2 exp(i kappa theta.w)dtheta
=4pi sin(kappa sqrt(w.w))/(kappa sqrt(w.w)), initially for real w and then
by entire identity. In physical variables F_norm(theta)=exp(-ik d.c)
F_phys(O theta)/a. The coefficient-one original phase is unchanged.

## A quartic-specific strengthening: E has no open zero patch on Gamma

If E vanished on a nonempty open real patch of Gamma, its real analytic
trace on the connected analytic Gamma would vanish everywhere. E^sharp,
defined in FULL y variables, would vanish there too. At the axial point
rho e1, use the two independent complex parameters (y2,y3) to complexify
that identity, then restrict to (y2,y3)=(z Lambda,i z Lambda). This gives
E(Y(z))=E^sharp(Y(z))=0 for real z>rho sufficiently close to rho. The root
Lambda is holomorphic in Re z>rho as in the fully read C142 extension proof.
Since E and E^sharp are entire, the identities continue along the WHOLE
positive ray without continuing the unknown A0 or the original u.

For z>48 real and ||omega||<=2, |v|<=1, take
h^2=1-2omega.v/z+|v|^2/z^2, h near 1, r=z h. Then |h|>1/2,
|z(h-1)|<5, and both normalized source kernels

    z exp(-i kappa z)Phi_+=exp(i kappa z(h-1))/(4pi h),
    z exp(+i kappa z)Phi_-=exp(-i kappa z(h-1))/(4pi h)

have actual real-source H^(1/2) bounds. Thus, for a finite constant B paid
by ||gamma||H^(-1/2), kappa and the fixed real boundary geometry,

    |H_gamma(Y(z))|<=2B/z, |H_gamma^sharp(Y(z))|<=2B/z

on the quartic tail, where ||omega(Lambda(z))||<2. The two entire zero
identities would give 2p=H_gamma and 2p^sharp=H_gamma^sharp, whence

    4=|4p p^sharp|=|H_gamma H_gamma^sharp|<=4B^2/z^2.

Taking z>max(48,B) contradicts this. Therefore E|Gamma is not identically
zero, its nonzero set is relatively open dense, and the returned actual
field u^L has no zero trace on ANY nonempty open reference wall patch.
The proof needs no interior nonresonance hypothesis, no continued complex
source density, and no product-domain extension of the original field.

## Consequence for any original equal-far-field competitor

Normalize a TASK-admissible D in the same coordinates. Equality of full
far fields gives equality of actual exterior germs only in the infinity
component of the common fluid. At a base point outside a ball containing
both obstacles, repeat the same scaled loop (radius R>4 max(1,source radii)).
Their returned germs coincide. Formula (SR5) gives the SAME entire E.
The returned germ has the continuation E-u_D on connected G_D and its
ACTUAL trace on the complete wall partial D is exactly E|partial D.
This uses D's own field and own sources for that assertion, not a comparison
of u_K and u_D in hidden fluid. Thus any assertion that this loop preserves
the second full zero wall requires the independently checkable condition
E|partial D=0. It is not automatic from equality of far fields.

If that condition held, E would be a nonzero interior Dirichlet eigenfunction
on D, so kappa^2 would be an eigenvalue. E is nonzero because (SR4) has
E=2p+O(1/|y|) on real infinity. This is a necessary spectral constraint,
not a nonresonance assumption added to T_Q1. For example it rules out a
return-preserved complete wall whose material lies in a slab of width
strictly less than pi/kappa, by the elementary one-dimensional Dirichlet
Poincare inequality applied to its zero extension.

## Quotient interpretation and exact remaining gap

After analytic boundary regularity is independently paid, (SR4) gives
u^L/P=E/P-A near Gamma. At every real point with E!=0 the returned quotient
has a simple pole on P=0. This shows why a holomorphic quotient cannot be
assumed to return unchanged. This pole is in the quotient; neither u^L nor
E is thereby singular at that point. The pole assertion is supplementary
until the analytic collar dependency is archived. The trace and return
theorems above need only the supplied smooth physical problem.

First unproved arrow for T_Q1: the exact return defect and actual source data
-> exclusion of a distinct complete real zero wall on the ORIGINAL physical
branch. Equal far fields do not imply return preservation. No proof of that
missing statement has been found; the present result must not be promoted
to uniqueness. The explicit loop alone is generic to compact obstacles;
the open-patch nonvanishing of its defect on this quartic is the shape-specific
part. No world-first claim has been investigated or made.
