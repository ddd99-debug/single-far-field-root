# Nearby reflection-symmetric physical double-wall exclusion

## Definitions

Use normalized coordinates y, with Helmholtz equation (Delta+1)U=0 and plane
p(y)=exp(iy3). For the originally fixed k>0,d in S2 choose O in SO(3) with
Oe3=d and set y=k O^T x. The inverse map is x=Oy/k.

Let j_l,y_l be spherical Bessel functions, with j0(r)=sin(r)/r,
y0(r)=-cos(r)/r, H_l=j_l+i y_l, and P_l the Legendre polynomial P_l(1)=1.
Put

 T=(-15+sqrt(160pi^2-375))/4,
 a=-pi+sqrt(pi^2+T), b=a+2pi,
 phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a).

The complete source family used in the theorem is

 u in [2/25,9/100], v in [1/20,3/20], chi in R/(2pi Z), z in R,
 zeta=u+i v,
 q0=e^(i chi)[-i H0(a)j0(r)-i zeta H3(a)j3(r)P3(y3/r)],
 q_z(y)=e^(-iz)q0(y+ze3), g=(1-t)q_z+t p, 0<t<=1.

Regular solid modes define q0 at r=0; it is entire, as is q_z. There are no
Q_j controls or other sources. The original fixed v=1/10 is included. Using
the displayed compact v interval in this proof does not assert an extension
of any old fixed-v real inverse or local solution section.

Let S(y1,y2,y3)=(y1,y2,-y3). A smooth function on S2 is axisymmetric when
invariant under all rotations about e3, and even when invariant under S.
For real smooth axisymmetric even rho_A,rho_B, define open materials

 A={r theta:theta in S2,0<=r<a+rho_A(theta)},
 B={r theta:theta in S2,0<=r<b+rho_B(theta)},

including the origin. All C2 norms below are fixed norms controlling the
function and its first two covariant derivatives on the unit sphere.
P_A f denotes the unique outgoing exterior Helmholtz solution with complete
Dirichlet boundary value f on A. U=g+P_A[-g|boundary A] is its actual total
field. Only P_A's output is outgoing. The shell is Omega=B\closure(A).

## Claim

There is delta>0, smaller than min(a/4,(b-a)/4,1), such that for every real
smooth axisymmetric even pair of graph functions and all the source parameters
specified above, if

       ||rho_A||C2+||rho_B||C2+|z|<delta, 0<t<=1,

the actual total field U=g+P_A[-g|boundary A] is NOT identically zero on the
entire boundary of B. All incident and scattered angular modes are retained.
The materials are distinct strictly nested smooth embedded balls, each with
connected exterior, and the true barycenter of A is zero. In original fixed
coordinates the materials are OA/k,OB/k and the source is g(k O^T x), whose
plane component is exactly t exp(ik d.x). At t=1 it is the original plane.
This is a local geometry/source-center exclusion with an existential delta,
not general CB/SC uniqueness, a general axisymmetric exclusion, or a new
state reached outside the old local construction.


No numerical value of delta is asserted. All wall angular modes in this
symmetry class are allowed, with no higher-derivative uniform bound.
The proof also gives, at any putative zero in its forward/spectral neighborhood,
t||M0p||<=C_M eta and eta>=beta/[C_U sqrt(N0^-2+N3^-2)],
where eta is the stated total graph/center distance and beta^2=32/5153.
All constants and observation norms are defined in the proof.
