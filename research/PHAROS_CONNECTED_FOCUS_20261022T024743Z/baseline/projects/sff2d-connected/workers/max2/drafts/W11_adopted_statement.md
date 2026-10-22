Let J be a positive integer and let B_1,...,B_J be nonempty bounded strictly
convex open subsets of R^2 whose complete boundaries are real-analytic embedded
Jordan curves with everywhere positive curvature. Fix real constants
0<s_0<=s_1<infinity and Z_0>=0. Let calC consist of the bodies
B=s R B_j+v, where 1<=j<=J, s_0<=s<=s_1, R belongs to SO(2), and |v|<=Z_0.
For B in calC, K>0 and alpha in S^1, let
u_(B,K,alpha)(x)=exp(iK alpha.x)+s_(B,K,alpha)(x) be the actual total
sound-soft field: (Delta+K^2)u=0 in R^2\closure(B), its trace on the
complete boundary is zero, and s satisfies the outgoing two-dimensional
Sommerfeld radiation condition. Let nu_B point from B into its exterior and set

    w_(B,K,alpha)=K^(-1) partial_(nu_B) u_(B,K,alpha),
    I_(B,alpha)={x in boundary(B):alpha.nu_B(x)<=0},
    ell_(B,alpha)(x)=dist_(boundary(B))(x,I_(B,alpha)).

Here dist_(boundary(B)) is intrinsic arclength distance on the complete closed
curve, so ell is zero in illumination and in shadow is the distance to the
nearer of its two tangencies. There are constants gamma,C,K_0>0, depending
only on the finite reference list, s_0,s_1,Z_0, such that uniformly in B and alpha,

    integral_boundary(B) exp(2gamma K^(1/3)ell_(B,alpha)(x))
                          |w_(B,K,alpha)(x)|^2 ds(x)
        <= C K^(7/3),  K>=K_0.                                  (S)

The current in (S) is the complete actual current, including both directions
of propagation on shadow. No lower bound or asymptotic formula is asserted
by (S).

For the signed-pressure consequence, fix k>0 and d in S^1, and let e be the
counterclockwise quarter-turn of d. For theta in R define

    n(theta)=-cos(theta)d+sin(theta)e,
    t(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000,
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' t, rho_j=H_j+H_j'', j in {+,-},

where delta is any fixed real number with 0<delta<min(1/192,3epsilon/32),
and a prime denotes differentiation in theta. Let B_+,B_- be the bounded
open interiors of these support curves; these are analytic strictly convex
bodies with positive curvature. Set r_+=1+epsilon, r_-=1 and
H_0=161epsilon/60. The notation B_+,B_- in this part specifies two bodies;
the finite-list estimate (S) applies to their compact similarities.

Choose once any exact-balanced sequence supplied by fact_id 459d8bd60c5aab79
for these fixed data. Explicitly, for every sufficiently large integer m,
write K=K_m>0, L=K/k, E_K=log(2+K)/K; the sequence has real parameters
s_K>0, phi_K, psi_K and a fixed constant C_*>0 with

    |K_m-pi m/H_0|<=C_* log(2+pi m/H_0),
    |s_K-1|+|phi_K|+|psi_K|<=C_*E_K,
    D_L=L R_(psi_K) B_-,
    Omega_L=L s_K R_(phi_K) B_+,
    closure(D_L) contained in Omega_L,

where R_omega is counterclockwise spatial rotation through omega.
For A=D_L or Omega_L let U_A(x)=exp(ik d.x)+s_A(x) be its independently
solved total field, with (Delta+k^2)U_A=0 in the complete exterior,
zero trace on the complete boundary and outgoing s_A. Every incident
coefficient is exactly one. Let nu_A be the material-to-fluid unit normal
and put

    q_A=partial_(nu_A)U_A, Q_A=(Re q_A,Im q_A)^T,
    P_A(tau,a)=integral_boundary(A)
                    exp(2tau a.x)(a.nu_A) Q_A Q_A^T ds,

for tau>=0 and a in S^1, where ds is positive arclength. This same sequence
has the exact identities P_(Omega_L)(0,a)=P_(D_L)(0,a) for every a.
Its selection is independent of all weight and cone parameters below.

For every fixed finite Z>=0 there exist constants t_*>0, S_*>=2Z+1 and
K_*>0, depending on the fixed data and Z but independent of m, sigma and z,
such that for every member of the sequence with K>=K_*, every
S_*<=sigma<=t_*K^(1/3) and every real z with |z|<=Z, setting

    a_(sigma,z)=sqrt(1-z^2/sigma^2)d+(z/sigma)e,
    c_epsilon=(11/16)epsilon/(1+epsilon)^4,

one has

    P_(Omega_L)(sigma/L,a_(sigma,z))
       -P_(D_L)(sigma/L,a_(sigma,z))
        >=c_epsilon k^2 L sigma^(-4) I_2.                         (T)

Here I_2 is the real two by two identity and matrix inequalities mean
inequalities of real quadratic forms. The positive t_* is fixed before K
tends to infinity. This is the complete signed pressure of the actual
unit-plane currents on the same selected sequence. It asserts neither a
sign for every fixed positive sigma/K^(1/3) nor a sign in all directions,
and it does not assert equality of the full far fields.
