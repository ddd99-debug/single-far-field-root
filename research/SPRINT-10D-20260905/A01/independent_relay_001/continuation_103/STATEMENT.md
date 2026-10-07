# All-real-center nearby mirror-wall exclusion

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

 Fix arbitrary finite constants 0<v_min<=v_max. The parameters are
 u in [2/25,9/100], v in [v_min,v_max], chi in R/(2pi Z), z in R,
 zeta=u+i v,
 q0=e^(i chi)[-i H0(a)j0(r)-i zeta H3(a)j3(r)P3(y3/r)],
 q_z(y)=e^(-iz)q0(y+ze3), g=(1-t)q_z+t p, 0<t<=1.

Regular solid modes define q0 at r=0; it is entire, as is q_z. There are no
Q_j controls or other sources. Any prescribed compact positive-v interval is allowed, with the final graph
neighborhood depending on its bounds. Taking an interval containing 1/10
includes the original source family. This does not extend an old fixed-v
real-wall inverse or local solution section.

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
Define M_(A,B)f=Tr_B f+Tr_B P_A[-Tr_A f] and
M0=M_(Ball a,Ball b), the complete round outer mismatch operator.


## Theorem: complete nearby mirror-wall exclusion for all real source centers

For every prescribed finite interval 0<v_min<=v_max there exists delta>0,
depending on the seed and this interval, such that the following holds.
For all u in [2/25,9/100], v in [v_min,v_max], chi modulo 2pi, ALL real z,
and 0<t<=1, let g and its actual total field U be as defined above. If
rho_A,rho_B are real smooth axisymmetric even functions with

                 ||rho_A||C2+||rho_B||C2<delta,

then U is NOT identically zero on the complete boundary of B. Both additional
controls are identically zero; there is no other incident load. All angular
degrees in the wall class and in the translated incident/scattered fields
are retained. No upper bound on |z| and no uniform higher-derivative wall
bound is imposed. A numerical value of delta is not asserted.

The graphs define distinct strictly nested smooth ball-like materials, each
with connected and simply connected material and exterior, with spherical
connected boundary. Their true inner material barycenter is zero. Thus they
belong to the selected nested SC class and also to CB; those full original
quantified classes have not been reduced to the present symmetry subclass.

In the original fixed coordinates the materials are OA/k,OB/k and the source
is g(k O^T x), with plane component t exp(ik d.x). For t<1 the source is
auxiliary; at t=1 it is precisely the original coefficient-one plane. This
is an exclusion for a near-seed mirror-preserving route, not general CB/SC
uniqueness, a general axisymmetric exclusion, an off-chart state construction,
or an unrestricted continuation/geometry-cost estimate.

