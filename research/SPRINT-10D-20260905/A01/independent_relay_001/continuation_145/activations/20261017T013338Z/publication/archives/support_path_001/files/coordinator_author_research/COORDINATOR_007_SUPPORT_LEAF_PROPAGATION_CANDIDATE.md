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
