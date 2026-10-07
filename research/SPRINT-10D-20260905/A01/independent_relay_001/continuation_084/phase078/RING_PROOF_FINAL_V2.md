# Complete proof of Part III

## Coordinates and complete local equation

A real translation x=b+y multiplies p by exp(ik d dot b). Dividing the equality W=0 by this unit constant only replaces c by c exp(-ik d dot b); the plane in the y coordinates still has coefficient one. Choose an orthonormal frame with third axis n, write y=(rho cos(phi),rho sin(phi),z), and rotate only the transverse coordinate axes so d=(d_perp,0,d_z). This is a coordinate calculation for the already fixed physical incidence, not a second incident field.

Assume first a>0 and c!=0. Write R=s+it. Away from the rotation axis and the zero root, the identities

 z=-st/a,   rho^2=(s^2+a^2)(1-t^2/a^2),   |t|<a

hold. The Jacobian of (s,t)->(rho,z) is -(s^2+t^2)/(a rho), so these are valid local coordinates. On the part s!=0, the modulus equation W=0 is

 A(s,t)=one-half log(s^2+t^2)+kt-log|c|=0,

with A_s=s/(s^2+t^2)!=0. Thus A=0 is a regular two-surface, locally parametrized by (t,phi). An embedded regular C1 two-surface on which W=0, contained in A=0, is locally open in A=0: the inclusion in a local A-surface chart has rank two, so the inverse function theorem applies. This dimension step uses a whole patch, not a nodal curve or a stationary point.

Choose a local argument of the nonzero R. The phase equation is

 B=ks-k d_z z-k d_perp rho cos(phi)-arg(s+it)+arg c = pi modulo 2pi.

On a connected sufficiently small zero patch the integer is constant. If d_perp!=0, differentiation along phi at fixed t on A=0 gives k d_perp rho sin(phi). This cannot vanish throughout an open interval in phi with rho>0. Therefore no such patch exists in this case.

## Both aligned incidence signs

Otherwise d_z=sigma is +1 or -1. Put Q=s^2+t^2. Then

 B=ks(1+sigma t/a)-arg(s+it)+constant,
 A_s=s/Q,  A_t=t/Q+k,
 B_s=k(1+sigma t/a)+t/Q,  B_t=sigma ks/a-s/Q.

Constancy of B along the amplitude curve s=s(t) requires A_s B_t-A_t B_s=0. Expanding, without division by a field normal trace, gives exactly

 Q(A_s B_t-A_t B_s)
 =Q(sigma k/a-k^2-sigma k^2 t/a)-2sigma k t^2/a-2kt-1.

On A=0, Q=|c|^2 exp(-2kt). The free amplitude coordinate t ranges over an open interval. Hence the explicit entire real-analytic scalar function

 H(t)=|c|^2 exp(-2kt)(sigma k/a-k^2-sigma k^2 t/a)
      -2sigma k t^2/a-2kt-1

would vanish on that interval, and thus on all of R by the identity theorem. As t tends to positive infinity the exponential term tends to zero and the quadratic coefficient -2sigma k/a is nonzero. Contradiction. The identity theorem is applied to this explicit scalar expression, not to a physical field extended through a solid.

## Exceptional coordinate sets and the real-source limit

The axis and branch circle have dimension one, so cannot contain an embedded regular two-dimensional patch. Suppose a hypothetical zero patch has no point with rho>0 and s!=0. Away from those one-dimensional sets it lies in s=0, which is an open part of the planar branch disk with R=it, t!=0 and |t|<a. It is locally open in that plane. Its amplitude relation is log|t|+kt=log|c|. On a planar open set rho varies over an interval, and t=+/-sqrt(a^2-rho^2) varies over an interval away from the axis. The derivative 1/t+k cannot vanish on an interval. This is again impossible. If the patch has a point off the exceptional sets, the preceding ordinary coordinate calculation already contradicts it.

At the branch circle R=0, |c exp(ikR)/R| diverges while |p|=1. No finite smooth physical Dirichlet trace can hide that singularity.

For a=0, on a connected local set away from b the root is R=epsilon r, r=|x-b|>0 and epsilon in {+1,-1}. Modulus forces r=|c|. Any putative two-surface is open in this sphere. On it the only nonconstant phase contribution is -k d dot (x-b), which is not constant on any open spherical patch for a real unit d and k>0. Both root signs therefore fail. If c=0, p never vanishes and there is no patch.

## Physical whole-wall implication without illicit continuation

Suppose an original actual field had this form on its true exterior. At a material-wall point where the defining polynomial for R is nonzero, choose a small ball with a local analytic square root. On the connected exterior half-ball the physical branch is one of its two determinations, so it extends smoothly to that wall patch. The local no-zero-surface result then contradicts the physical whole Dirichlet condition. At a point of the zero polynomial the divergence established above contradicts smooth finite trace. A nonempty smooth two-dimensional boundary cannot be contained in the zero locus (a circle for a>0 or a point for a=0). Thus no original obstacle realizes the ansatz.

For clarity the complex-distance expression does solve homogeneous Helmholtz wherever R!=0: grad R=(x-b-ia n)/R, grad R dot grad R=1, Delta R=2/R, and f(R)=exp(ikR)/R solves f''+2f'/R+k^2 f=0. With r=|x-b| and theta=(x-b)/r, its branch with R=r-i a n dot theta+O(r^-1) near infinity has outgoing expansion exp(ikr) exp(ka n dot theta)/r+O(r^-2), including differentiated Sommerfeld decay. Adding p retains the exact nonhomogeneous outer-sphere Cauchy datum. The no-wall result is stronger than this outgoing subclass and uses no omitted source. If one zero-extends a pre-WALL homogeneous Helmholtz field, smooth on the whole true exterior of a chosen smooth solid, through that solid, BOTH terms integral_boundaryD[partial_nu W psi-W partial_nu psi] remain; they are not replaced by a normal layer alone.

All calculations are direct. The Kaiser and Hansen-Kaiser literature is contextual for the complex-distance response and its cut sources; no external theorem from it is required here. No value at a physical point inside an obstacle is used. The original full-class uniqueness/counterpair alternative remains unresolved.
