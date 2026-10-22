Fix k>0, d in S^1, T0>0, and a closed interval I_theta contained in
(pi/6,pi/3). Let O be the rotation with O(1,0)=d. The definitions below
are in normalized coordinates y=k O^T x, at frequency one; the physical
objects are their images under k^(-1)O. Choose theta in I_theta and
L_minus,L_plus in [1/32,1/16]. All constants below can be chosen uniformly
in these choices and in |tau|<=T0. Put

 phi=theta/2, eta=cos(phi), h=sin(phi),
 n=(eta,h), t=(-h,eta), u=(cos(theta),sin(theta)),
 r=R/(1+cos(theta)), P=r u, ell=sqrt(r)/(4eta), D=2ell,
 A=P-ell t, B=P+ell t,
 e_minus=(1,-1)/sqrt(2), e_plus=(1,1)/sqrt(2),
 M_e=L_e R, V_minus=A, V_plus=B, E_e=V_e+M_e e_e.

Here e ranges over minus,plus, and R is a sufficiently large positive
parameter. Define the complete three-edge arc

 Gamma0=[A,B], Gamma_e=V_e+[0,M_e]e_e,
 T_R=Gamma0 union Gamma_minus union Gamma_plus,
 T_(R,tau)=T_R+tau n, Omega_R=R^2\T_R.

The incident field is p(y)=exp(iy1), with coefficient one. Set
Phi(x,y)=i H_0^(1)(|x-y|)/4, so (Delta_x+1)Phi=-delta_y.
J_l, Y_l, H_l^(1)=J_l+iY_l denote the usual Bessel and outgoing Hankel
functions. For an arclength density q on an arc or ray E, write
S_E q(x)=integral_E Phi(x,y)q(y)ds_y, using the dual pairing for a
distributional density and the outgoing improper/Abel limit on infinite rays.

The common trace space V_R is the range of Tr_T:H^1(R^2)->Tr_T H^1(R^2),
with its quotient norm inf{||v||_H1(R2):Tr_T v=f}. Write V_R' for its
continuous complex-linear dual, with bilinear pairing <q,f> and no
complex conjugation. The single-layer trace map is
A_R:V_R'->V_R, A_R q=Tr_T S_T q. The Dirichlet problem uses the Friedrichs
energy condition: after subtracting a local common H^1 lift, a solution
has zero trace on both faces and, after compact localization, lies in the
closure of C_c^infinity(Omega_R) in H^1(Omega_R). At the nodes and tips
the locally finite-energy branch is required. Outgoing means the
two-dimensional Sommerfeld radiation condition. D_T[f] denotes the
outgoing homogeneous Helmholtz solution with common trace f, and
s_T[p]=D_T[-p]. The existence and uniqueness of these objects for each
finite R, and invertibility of A_R, are included in the assertion below;
no uniform estimate of A_R^(-1) as R grows is asserted. For x off T set
Phi_x=Phi(.,x)|T and mu_(R,x)=A_R^(-1)Phi_x.

Here are the exact canonical fields used to specify the finite source.
At V=A,B define the fluid angular interval (mu_V-a_V,mu_V+a_V) by

 mu_A=9pi/8+phi/2, a_A=5pi/8-phi/2, I_A=-pi/8-phi/2,
 mu_B=7pi/8+phi/2, a_B=5pi/8+phi/2, I_B= pi/8-phi/2,
 nu_V=pi/(2a_V), Omega_V=2a_V.

On that sector, in coordinates s=|x-V| and vartheta=arg(x-V)-mu_V, let

 U_V(x)=4nu_V p(V) sum_(m>=1) exp(-i pi nu_V m/2) J_(nu_V m)(s)
       sin(nu_V m(vartheta-a_V)) sin(nu_V m(I_V-a_V)).

The series converges locally in s. Set U_V=0 in the complementary
sector. It is the exact Dirichlet incoming-plane wedge total field,
including its geometric waves. The rays at A are +t,e_minus and at B
are -t,e_plus. Its current j_V,v(s) is the derivative into its nonzero
fluid sector on the ray V+s v. The shadow-side normals of the panel,
lower leg and upper leg are respectively N0=n,N_minus=e_plus,N_plus=e_minus.
On the corresponding supporting line put j0=-2i(e1.N)p, e1=(1,0), and
define the ray defects

 b_V,v(s)=p(V)^(-1)exp(-is)[j_V,v(s)-j0(V+s v)].

In particular b_A=b_A,t and b_B=b_B,-t.

At a free tip E_e put X=(-e_e).(x-E_e), Y=(-N_e).(x-E_e),
rho=sqrt(X^2+Y^2), and omega=arg(X+iY) in (0,2pi). The two choices
of (X,Y) can have opposite orientation in the global plane. Put

 C_F=exp(-i pi/4)/sqrt(pi),
 F(z)=1/2+C_F integral_0^z exp(iv^2)dv, alpha0=pi/4,
 a_-=sqrt(2rho)cos((omega-alpha0)/2),
 a_+=sqrt(2rho)cos((omega+alpha0)/2),
 U_He(x)=p(E_e)[exp(-i rho cos(omega-alpha0))F(a_-)
                  -exp(-i rho cos(omega+alpha0))F(a_+)].

It is the exact slit total field for the ray H_e=E_e-[0,infinity)e_e.
Its current j_He is the sum of the derivatives into the two fluid sides
of the ray. With c=-1/sqrt(2), beta=1/sqrt(2), it is

 j_He(s)=p(E_e)exp(ics){-2i beta[2F(sqrt((1-c)s))-1]
              +2C_F sqrt((1+c)/s)exp(i(1-c)s)}.

Define b_He(s)=p(E_e)^(-1)exp(-is)[j_He(s)-j0(E_e-s e_e)].
For each of the three full supporting lines L, U_L denotes zero on
its shadow side N.(x-V)>0, and p minus its reflection in L on its
exposed side. The reflected plane is p(x-2[N.(x-V)]N).
Write h_e=(U_He-U_Le)|T_R, where L_e supports Gamma_e.

Define a finite current j_* and field v_*=-S_T j_* by

 j_*(A+s t)=j0(A+s t)+p(A)exp(is)b_A(s)
                          +p(B)exp(i(D-s))b_B(D-s), 0<s<D,
 j_*(V_e+s e_e)=j0(V_e+s e_e)+p(V_e)exp(is)b_Ve,e_e(s)
                     +p(E_e)exp(i(M_e-s))b_He(M_e-s), 0<s<M_e.

Define the two original short-panel continuation potentials and their trace

 E_A(x)=p(A)exp(iD) integral_0^infinity Phi(x,B+w t)exp(iw)b_A(D+w)dw,
 E_B(x)=p(B)exp(iD) integral_0^infinity Phi(x,A-w t)exp(iw)b_B(D+w)dw,
 e_cl=(E_A+E_B)|T_R,

and define the four original leg tails by

 e_far=sum_(e=minus,plus) [
   integral_Me^infinity Phi(.,V_e+s e_e)p(V_e)exp(is)b_Ve,e_e(s)ds
  +integral_Me^infinity Phi(.,E_e-s e_e)p(E_e)exp(is)b_He(s)ds ]|T_R.

We also specify the canonical transfer operator independently of this geometry.
For pi<Omega<2pi set nu=pi/Omega and let W_Omega be the wedge
{s>0,0<vartheta<Omega}. Its Friedrichs outgoing Dirichlet Green kernel is

 G_Omega(s,vartheta;w,beta)
   =i nu sum_(m>=1) J_(nu m)(min(s,w))H_(nu m)^(1)(max(s,w))
                              sin(nu m vartheta)sin(nu m beta),

with the distributional or Abel value when necessary. Put
Q_0(s,w)=s^(-1)partial_vartheta G_Omega(s,0;w,pi) and
Q_Omega(s,w)=-s^(-1)partial_vartheta G_Omega(s,Omega;w,pi).
For D>=1, b in C^infinity([D,infinity)), and nonnegative integer m define

 B_m(b)=max_(0<=l<=m) sup_(v>=D) v^(3/2+l)|b^(l)(v)|,
 f_D(w)=exp(iw)b(D+w),
 q_j(s)=integral_0^infinity Q_j(s,w)f_D(w)dw, j=0,Omega,
 J_N(q)=integral_0^1 |q(s)|ds
    +max_(0<=l<=N) sup_(s>=1) s^(3/2+l)|partial_s^l(exp(-is)q(s))|.

Only B_(N+3)<infinity is needed for the Nth estimate. Constants for this
operator are uniform when Omega ranges in any fixed compact subinterval
of (pi,2pi).

Apply the transfer at B in the orientation whose panel face is -t,
source direction is +t and other face is e_plus, multiplying the two
currents by p(A)exp(iD) and using b_A. Denote the resulting currents by
q_B,0 and q_B,+. Apply it at A with panel +t, source -t, other face
e_minus, multiplier p(B)exp(iD) and b_B; call its currents q_A,0 and q_A,-.
The fluid angular orientation is chosen into the exposed sector at each
node; these two local orientations are opposite. Define the finite correction

 F_R(x)=-integral_0^D Phi(x,B-s t)q_B,0(s)ds
        -integral_0^Mplus Phi(x,B+s e_plus)q_B,+(s)ds
        -integral_0^D Phi(x,A+s t)q_A,0(s)ds
        -integral_0^Mminus Phi(x,A+s e_minus)q_A,-(s)ds.

The new residual e_cl^(1) is the restriction to T_R of the sum of exactly
the following four positive tail potentials:

 integral_D^infinity Phi(.,B-s t)q_B,0(s)ds,
 integral_Mplus^infinity Phi(.,B+s e_plus)q_B,+(s)ds,
 integral_D^infinity Phi(.,A+s t)q_A,0(s)ds,
 integral_Mminus^infinity Phi(.,A+s e_minus)q_A,-(s)ds.

These four tails are additional to, and distinct from, e_far.

For a common continuous edge trace f, ||f||_H1(T)^2 denotes the sum of
integral_edge (|f|^2+|partial_s f|^2)ds over the three edges; finite norm
requires common values at the two nodes. For a regular Helmholtz solution
on a central ball, write its full signed expansion

 f=sum_(j in Z) c_j psi_j, psi_j=2^|j| |j|! J_|j|(|x|)exp(ij arg x),
 ||f||_X_a=sum_(j in Z)|c_j|a^|j|, a>0.

Positive and negative coefficients are independent complex numbers.
Let ||f||_Z_K=sup_(z in C^2, |z|<=K)|f(z)| for the holomorphic extension
given by that series, where |z|^2=|z1|^2+|z2|^2 and K>0 is fixed.
The C^1 norm in tau is the supremum of the value norm plus the first
derivative norm. Set

 m=exp(-i pi/4)/sqrt(2pi) integral_(-1/4)^(1/4) exp(iv^2/2)dv,
 g_R(tau,x)=-m exp(i[R+2eta tau])exp(-iu.x),
 M_R=s_T[p]-v_*.

All plane-generated fields, traces and currents at tau are obtained by
translating their arguments by tau n and multiplying by exp(i eta tau).
The layer operator pulls back to A_R without a phase; specifically
mu_(R,tau,x)(y+tau n)=mu_(R,0,x-tau n)(y).

The exact grazing-source correction theorem is the following.

(i) The canonical sources and finite-screen objects just defined exist
in their stated energy/trace classes. Each primary ray defect is locally
integrable, with |b^(l)(s)|<=C_l s^(-3/2-l) for s>=1. For every fixed
N>=0 the entire two-face transfer satisfies

 J_N(q_0)+J_N(q_Omega)<=C_N D^(-3/2)B_(N+3)(b),
 |q_j(s)|<=C D^(-3/2)B_3(b)s^(-2/3), 0<s<=1.

(ii) The exact complete physical trace and correction identities are

 (p+v_*)|T_R=h_minus+h_plus+e_far+e_cl,
 e_cl+F_R|T_R=e_cl^(1),
 M_R(x)=F_R(x)-<A_R^(-1)Phi_x,h_minus+h_plus+e_far+e_cl^(1)>.

More generally, for every H in V_R,
 -<mu_(R,x),H+e_cl>=F_R(x)-<mu_(R,x),H+e_cl^(1)>.
The inverse in these formulas is on the whole finite three-edge screen.

(iii) For every b>0 and every preselected integer N>=0 there are constants
C_(b,N),R_(b,N) such that, for R>=R_(b,N),

 max_(|gamma|<=N) sup_(|x|<=b)|partial_x^gamma F_R(x)|<=C_(b,N)R^(-5/4),
 ||e_cl^(1)||_H1(T_R)<=C D^(-3/2)(D^(-3/2)+R^(-3/2))sqrt(log(2+R)),
 ||e_far||_H1(T_R)<=C R^(-3/2)sqrt(log(2+R)).

There is a common H^1(R^2) lift with norm at most C||f||_H1(T_R),
uniformly for this family. In particular the second bound controls
||e_cl^(1)||_V_R and is O(R^(-3/2)sqrt(log(2+R))). The material trace
derivative for rigid translation is exactly i eta times the trace after
pullback, so the same trace and lift bounds hold with one such derivative.

(iv) Exactly F_(R,tau)(x)=exp(i eta tau)F_R(x-tau n), and
partial_tau F_(R,tau)=exp(i eta tau)(i eta-n.grad)F_R(x-tau n).
For every fixed a,K>0 these imply

 ||F_R||_C1([-T0,T0];X_a)+||F_R||_C1([-T0,T0];Z_K)<=C_(a,K)R^(-5/4).

There is no mode cutoff. The original primary finite source also satisfies
||v_*-g_R||_C1(X_a)+||v_*-g_R||_C1(Z_K)=O(R^(-1/2)). Consequently

 s_T[p]-g_R=(v_*-g_R)+F_R
              -<A_R^(-1)Phi_x,h_minus+h_plus+e_far+e_cl^(1)>.

M_R is s_T[p]-v_*, not s_T[p]-g_R. It has the same exact translation
covariance as F_R, without an asserted smallness estimate.

(v) All conclusions hold at the originally fixed physical k,d under
y=kO^T x. The physical unit plane remains exp(ikd.x), the physical
fundamental solution is (i/4)H_0^(1)(k|x-z|), and physical densities are
k times their normalized counterparts. Physical displacement is
sigma=tau/k along On; differentiating a field gives
k exp(i eta tau)(i eta-n.grad_y) times its untranslated normalized field.
Every fixed number of physical spatial derivatives, and all fixed
physical X_a or complex-ball observation norms, obey the same powers of R,
with constants also depending on k. No uniformity in k->0, in all derivative
orders at once, or at the excluded angle endpoints is asserted.

This is one finite correction with a three-symbol-derivative loss. It
asserts no contraction on an arbitrary trace Banach space, no O(R) bound
for the full three-edge inverse, no estimate forcing the actual paired
response of h_minus+h_plus to zero, and no limit M_R->0. Those inverse
and tip-response estimates, positive thickness, and a pair of physical
smooth obstacles satisfying the original full-far-field problem are
separate, unpaid conclusions.
