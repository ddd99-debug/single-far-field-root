# Complete actual-field bridge for the rotation candidate

AUTHOR_RESEARCH. This reconstructs the full physical implication; it is not
an independent verification and does not assume W for the unresolved range.
Use the actual moment estimate ROT of ROTATION_DRAFT.md only in its stated
range. All physical normals point out of the obstacle; (Delta+k^2)Phi=-delta.

## 1. Original experiment and complete moments

Let U_D=p+u_D^s solve the exterior sound-soft problem, p=exp(ik d.x),
with its original fixed k>0,d in S2 and coefficient one. Its zero extension
obeys (Delta+k^2)U_D^0=gamma delta_Gamma. Consequently
U_D^0-p+S_Gamma gamma is an entire outgoing homogeneous solution and is zero.
For clarity, an entire outgoing homogeneous solution is zero by applying
Green's imaginary identity on a large ball, obtaining zero far-field
norm, and then all-mode Rellich uniqueness. Thus

    S_Gamma gamma=p in D,
    u_D^s=-S_Gamma gamma outside D.                    (P1)

For |x|>rho Rmax the full spherical addition expansion is

    Phi(x-xi)=ik sum_(l>=0,m) j_l(k|xi|)h_l^(1)(k|x|)
                                 Y_lm(xhat) conjugate(Y_lm(xihat)).

The coefficient ik is fixed by the radial Wronskian
j_l h_l'-j_l' h_l=i/t^2 and (Delta+k^2)Phi=-delta.
P1 gives b_lm=-ik^(l+1)M_lm/(2l+1)!!. With
H_l(t)=i t^(l+1)h_l^(1)(t)/(2l-1)!! (and (-1)!!=1), the exact series is

    u_D^s(r theta)=-sum_(l,m) M_lm H_l(kr)Y_lm(theta)
                                      /[(2l+1)r^(l+1)].           (P2)

No low degree or phase has been discarded.

## 2. Complete infinite tail and continuation of the same outgoing germ

The finite Hankel identity is

    H_l(t)=exp(it) sum_(j=0)^l b_lj(-it)^j,
    b_lj=(1/j!) product_(h=0)^(j-1) 2(l-h)/(2l-h),
    0<=b_lj<=1/j!.

At l=0 the empty polynomial is one. On every fixed bounded real t interval,
every fixed derivative order a is bounded uniformly in l: differentiating
the finite polynomial and using b_lj<=1/j! bounds its a-th derivative by
exp(|t|), and the product with exp(it) costs at most 2^a.

Suppose the actual complete row satisfies ||M_l||<=C sqrt(2l+1) r0^l.
For any R>r0, (P2) and every fixed number of spatial derivatives converge
absolutely and locally uniformly for r>=R. The addition identity
sum_m |Y_lm(theta)|^2=(2l+1)/(4pi), and its differentiated versions (or
the finite-dimensional spherical Laplacian estimate), cost only a fixed
power of (1+l). Radial derivatives of r^(-l-1) likewise cost only powers.
More explicitly a derivative of fixed total order a on a compact annulus
has its tail after L bounded by

    C_(a,R,R') sum_(l>L) (1+l)^(2a+2) (r0/R)^l.        (P3)

The harmless exponent 2a+2 is an overestimate. This is a complete infinite
geometric tail, not a finite fit. It defines a smooth Helmholtz solution
v for r>r0. It agrees with u_D^s in the original region r>rho Rmax by P2,
and therefore continues that actual germ. It is outgoing because it equals
the actual outgoing field outside a large sphere.

In the collision range of ROT, r0=rho b0<r_c. Choose a real s with
r0<s<r_c. The continued v has smooth traces psi=v|_(|xi|=s),
chi=partial_r v|_(|xi|=s). Green's identity in a truncated exterior
and the outgoing condition give the complete representation

    v(z)=int_(|xi|=s) [psi(xi) partial_(nu_xi)Phi(z-xi)
                                      -Phi(z-xi)chi(xi)]dS_xi.   (P4)

Both terms are retained. This sphere represents an already continued
field; it is not a substitute obstacle or a new freely chosen density.

## 3. Exact quartic escape and its minimum

Let P(z)=sum(z_j^4+z_j^2)-1 and Q={P=0}. Q is smooth: if all
P_j=2z_j(2z_j^2+1) vanish, each z_j^2 is 0 or -1/2, and P=-1-m/4!=0.
Define, for b>=0,

    a(b)^2=[6b^2-1+sqrt(32b^4-8b^2+3)]/2,
    Z(b)=(a(b)+ib,a(b)-ib,0).

The roots are positive real. The inner discriminant is >=5/2.
One has a>b, P(Z(b))=0, a(0)=q, and
a(b)=(1+sqrt(2))b+O(b^-1). To check a>b when b^2<1/4, use
32b^4-8b^2+3-(1-4b^2)^2=16b^4+2>0; the other case is immediate.

For completeness the global minimum is determined without a plot.
Let u=a+b,v=a-b. Substitution gives

    -u^4/2+3u^2v^2-v^4/2+2uv-1=0.

The positive v tends to infinity, v(0)=q and v'(0)=-1, so its minimum
is attained at an interior stationary point. There u'=2,v'=0, hence
u^3=3uv^2+v. With w=u/v this implies w>sqrt(3),
v^2=1/[w(w^2-3)], and G(w^2)=0 for G(s)=2s^3-15s^2+24s+1.
Since G'(s)=6(s-1)(s-4), G<0 on [3,4], and G increases thereafter
from G(5)=-4 to G(129/25)=3628/15625>0, there is exactly one root
s_*>3. Every stationary point is therefore the same one, and

    min_(b>=0)(a-b)=c_*=[sqrt(s_*)(s_*-3)]^(-1/2).

Put r_c=sqrt(2)c_*. The strict inequality r_c<r_* follows from
s_*>5: r_c^2<1/sqrt(5)<(sqrt(5)-1)/2.
Thus the WHOLE real outer wall is outside the sphere used in P4.

## 4. One holomorphic representation on the whole path

For any signed coordinate permutation H and z=HZ(b)=X+iY,

    |X|-|Y|=sqrt(2)(a-b)>=r_c>s.

For every source |xi|=s this gives

    Re[(z-xi).(z-xi)]=|X-xi|^2-|Y|^2>0.              (P5)

Define T_s={z: Re[(z-xi)^2]>0 for all |xi|=s}. It is open by compactness.
On T_s use the principal square root w_xi(z) of (z-xi)^2. Both kernels
in P4 are holomorphic there, their derivatives are locally uniformly
bounded over the sphere, and this is the same positive-root physical
branch at every real exterior point. Hence P4 defines one holomorphic
function V on T_s, with no sheet switches or discarded periods.

Under a full far-field collision, the outgoing difference u_D^s-u_K^s
has every spherical outgoing coefficient zero; it vanishes outside K
by Rellich/UCP. Thus U_D=U_K there and U_D=0 on the entire outer Sigma.
The holomorphic function p+V agrees with U_D near this real wall: both
are the same outgoing germ in their common connected real exterior.

Near HZ(0), the smooth complex wall Q has two complex local coordinates
whose real values parametrize a real outer wall patch. The restriction of
p+V vanishes on that real two-dimensional patch. Applying the one-variable
identity theorem in each coordinate proves a full complex surface zero
germ. The path HZ([0,infinity)) lies in a single connected component of
Q intersect T_s; the identity theorem on this complex manifold propagates
that SAME zero germ along the entire path. Therefore

    p(HZ(b))+V(HZ(b))=0 for every b>=0.                (P6)

## 5. Both Green terms versus the original coefficient-one plane

Let Vlead=(1+sqrt(2)+i,1+sqrt(2)-i,0) and
slead=sqrt(Vlead.Vlead)=2sqrt(1+sqrt(2))>0. Uniformly on the compact
source sphere,

    w_xi(HZ(b))=b slead-(HVlead).xi/slead+O(b^-1).

This is the principal root because the normalized radicand is
1+O(b^-1), the leading b slead is positive, and P5 already fixed the
branch. Its modulus is comparable to b and its imaginary part is bounded.
Thus Phi=O(1/b) at fixed original k. Also

    partial_(nu_xi)Phi
      =-exp(ikw)/(4pi w)(ik-1/w) ((z-xi).nu_xi)/w=O(1/b).

Both estimates are uniform on the source sphere; psi,chi have finite
integral norms. The complete V in P4 is therefore O(1/b).

Choose two distinct coordinates i,j with at least one d_i,d_j nonzero.
A signed permutation H can make
d.H(e1-e2)=-|d_i|-|d_j|=-beta<0. This only selects an allowed quartic
path, not a new experiment. Then |p(HZ(b))|=exp(k beta b).
This contradicts P6 and V=O(1/b). Together with the proved steps of the
author ROT derivation, it gives actual noncollision for every
0<rho<=rho_new=(147/125)r_c. The whole new proof remains subject to
independent checking; no earlier acceptance covers this assertion.

## 6. Full resonance-space pairing follows from the actual exclusion

Let E=ker(-Delta^D_(K\D)-k^2) be the entire Dirichlet eigenspace,
T w=partial_(nu_K)w|Sigma, f=U_D|Sigma, h=partial_(nu_K)U_D|Sigma,
and g_K=partial_(nu_K)U_K. Green's identity in the shell gives
int_Sigma conjugate(f)Tw=0 for every w in E, and
Im int_Sigma conjugate(f)h=0. Its inner normal is -nu_D.
For the outgoing exterior difference U_D-U_K, exterior Green flux gives

    Im int_Sigma conjugate(f)(h-g_K)=k||F_D-F_K||_2^2.

Consequently f!=0 in the exclusion range and

    Im int_Sigma conjugate(f)g_K=-k||F_D-F_K||_2^2<0,
    dist_(L2(Sigma))(g_K,T E)>=k||F_D-F_K||_2^2/||f||_2>0.

This quantifies over ALL multiplicities, including all low modes and
accidental crossings. There is no moving-spectrum inverse.

## 7. Calibrations and accurate scope

Applying exactly sections 2-5 to the ONE obstacle K and its own zero wall
shows alpha_K(k,d)>=r_c: otherwise its actual outgoing field would have
a representation sphere below r_c and the same plane contradiction.
Exact physical scaling gives

    gamma_(rho K;k,d)(rho y)=rho^-1 gamma_(K;rho k,d)(y),
    M_l(rho K;k,d)=rho^(l+1) M_l(K;rho k,d),
    alpha_(rho K)(k,d)=rho alpha_K(rho k,d)>=rho r_c.

No frequency independence or noncancellation theorem is inferred.
The rotation estimate is compatible with this lower bound because
b0>r_c: indeed Rb>=Rmax, exp(-1/20)>19/20,
Rmax^2>3/4, so b0^2>(3/4)(19/20)^2>1/2>r_c^2.
At rho=1 the true diagonal collision therefore remains unexcluded.

The coordinator's source-specific failed dual ansatz is now rigorously
diagnosed. If beta_out=gamma_K and a volume beta_in supported in
B_a, a=rho r_*/2, gave a homogeneous dual pair, v=Phi*beta_in would
have v=-p on Gamma because S_Sigma gamma_K=p throughout K.
Exterior uniqueness gives v=u_D^s outside D. Its volume-source moments
are the negatives of M_l, by P1 and uniqueness of each outgoing coefficient.
Their complete rows have root <=a, by the addition theorem and
Cauchy--Schwarz on the compact
volume source, whereas the preceding own-wall argument gives
alpha_D>=rho r_c>a. The strict last inequality follows from
r_*/2<r_c (for example c_*>9/20, r_*<1). Thus this particular actual
outer-density ansatz fails. It proves neither ker T*=0, DC false, nor
collision exclusion by itself. Arbitrary other dual densities remain.

The full C155 target remains open on the portion of the ORIGINAL curved
region with rho>rho_new. This proof does not replace it by a rectangle,
does not assert general atomic-incidence rigidity, and does not infer a
density singularity from the quartic characteristic point.
