# Corrected signed C137 candidate: complete statement

Stage11a round14, 2026-10-21 UTC. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED. No native submission or new fact.** This is a standalone
statement of the corrected round12 candidate, with its complete argument in
PROOF.md. It introduces no extension or new theorem. Historical inputs and
their exact source identities are recorded in SOURCE_SCOPE.md. The original
round12 manuscript, finding dd5879b55eb3dcf2 and report remain unchanged.

## Fixed data and reference inputs

Fix k>0 and d in the unit sphere S^2 before choosing any obstacle, and keep
p(x)=exp(ik d.x) with coefficient exactly one. Use FF4: an outgoing scattered
field s has s(r omega)=exp(ikr)F(omega)/(4 pi r)+O(r^-2). The data being
compared are the entire complex function F on S^2 for this same p.

Fix a center c in R^3, real alpha_1,alpha_2,alpha_3 and real s_-<s_+ with
s_-+alpha_i>0, and the complete confocal reference solids

    D_s^0={x:sum_i (x-c)_i^2/(s+alpha_i)<1},
    D_-^0=D_(s_-)^0,             D_+^0=D_(s_+)^0.

Put Gamma_±=boundary D_±^0, Omega=D_+^0\closure(D_-^0), and choose a fixed
ball B with closure B contained in D_-^0 and x0 in B. Choose R>0 with
closure(D_+^0) contained in B_R(c). Set S_R=boundary B_R(c),
O=B_R(c)\closure(D_-^0), A=B_R(c)\closure(D_+^0). Normals nu_± point from
material into its own exterior. The shell outward normal is -nu_- on
Gamma_- and +nu_+ on Gamma_+.

Let L0=-Delta-k^2, A0=-Delta on H2(Omega) intersect H1_0(Omega), and retain
the entire complex kernel E0=ker(A0-k^2). Let Pi be its ordinary L2(Omega)
orthogonal projection, and R0=(A0-k^2)^(-1)(I-Pi) its reduced inverse. Choose
a real L2-orthonormal basis phi_1,...,phi_m of the reference kernel, also a
complex basis of E0, where m=dim_C E0. Thus
Pi f=sum_j phi_j integral_Omega phi_j f. All unbarred products below are
complex bilinear, not Hermitian.

The historical C137 reference input is the following full-kernel test. With
y=x-c and a fixed real unit vector v perpendicular to d, define

    K0=sum_(i<j)(y_i partial_j-y_j partial_i)^2
                                      +sum_i alpha_i partial_i^2,
    P0(lambda)=det(lambda I-K0|E0), Q0=partial_v^(2m)P0(K0),
    gamma=(2m)!(-k^2)^m, ell(f)=(Q0 f)(x0)/(gamma p(x0)),
    Phi_k(x)=exp(ik|x|)/(4 pi |x|),
    G0 e(x)=integral_Gamma+ Phi_k(x-y) partial_nu+ e(y) dS_y.

For m=0 use P0=Q0=gamma=1. The reference input includes K0 E0 subset E0,
the complete source intertwining, ell(p)=1 and ell(G0 e)=0 for every e in
E0. Define Psi(y)=ell_x Phi_k(x-y). It is a smooth Helmholtz field on
closure O and is outgoing outside a ball; its singular sources are inside B.

Let X={v in H1(O;C):v|Gamma_-=0} with the full H1 norm. Let Lambda be the
complete outgoing Dirichlet-to-Neumann operator on S_R, retaining every
spherical harmonic mode, with eigenvalues
mu_l=k h_l^(1)'(kR)/h_l^(1)(kR); h_l^(1) is the spherical Hankel function of
the first kind and prime differentiates its argument. Define

    b_0(v,zeta)=integral_O [grad v.grad zeta-k^2 v zeta]
                              -integral_S_R (Lambda v)zeta,
    f_p(zeta)=integral_S_R [(partial_R-Lambda)p]zeta.

Here partial_R is the outward radial derivative on S_R. Write B0 for the
operator of b_0 on X, and X' for its continuous linear dual in this bilinear
formulation. Conjugation of the second test identifies its norm with the
historical anti-dual formulation. Retain the fixed finite positive reference
constants C_R, M_ext and L_p satisfying

    ||R0 f||H2(Omega)<=C_R||f||L2(Omega),
    ||B0^-1||X'->X=M_ext,             ||f_p||X'<=L_p.

Choose a fixed smooth real chi on closure Omega, zero near Gamma_- and one
near Gamma_+, and put

    H=chi Psi,             z=H-Pi H-R0 L0 H,
    Z0=z on Omega,         Z0=Psi on A,
    j=partial_nu+ z-partial_nu+ Psi on Gamma_+,
    Z_*=||H||H1(Omega)+sqrt(1+k^2)||H||L2(Omega)
                        +C_R||L0 H||L2(Omega)+||Psi||H1(A).

The corrected Green projection is
integral_Omega phi_j L0 H=+integral_Gamma+ Psi partial_nu+ phi_j=0.
Thus z has inner trace zero, outer trace Psi, L0 z=0 and Pi z=0.
The continuous piecewise field Z0 is in X, L0 Z0=j delta_Gamma+,
and ||Z0||X<=Z_*. Here delta_Gamma+ denotes surface measure as a distribution.
No reference kernel projection is suppressed.

## Actual fields and the complete signed identities

Let F be a smooth orientation-preserving global diffeomorphism equal to the
identity near closure B and S_R. Write D_±^F=F(D_±^0),
Gamma_±^F=boundary D_±^F and Omega_F=D_+^F\closure(D_-^F). Let
U_-^F[p]=p+s_-^F be the actual sound-soft total field in the complete own
exterior of D_-^F, with outgoing s_-^F, before any matching assumption.
Define

    w=U_-^F[p] composed with F on O,       h=w|Gamma_+,
    J=det DF, B_F=DF^-1 DF^-T, T_F=J B_F,
    A_F=-J^-1 div(T_F grad), L_F=-div(T_F grad)-k^2 J,
    Psi_F=Psi composed with F,
    a_F=nu_+ dot T_F nu_+, c_F(v)=nu_+ dot T_F grad v on Gamma_+.

The full density pullback is

    (partial_nu_F U_-^F[p])(Fy)dS_F=c_F(w)(y)dS_y,
    c_F(w)=a_F partial_nu+ w+nu_+ dot T_F grad_Gamma h.

The analogous inner formula uses nu_- and its correlated physical source.
The outer tangential term is retained whenever h need not vanish. Set
f=L0 w=(A0-A_F)w on Omega, using the differential expression A0 here.
For any smooth lift H_h with inner trace zero and outer trace h,

    Pi f=+sum_j phi_j integral_Gamma+ h partial_nu+ phi_j,
    w=H_h+Pi(w-H_h)+R0(f-L0 H_h),
    integral_Gamma+ Psi partial_nu+ w
       =integral_Gamma+ h partial_nu+ z-integral_Omega z f.

The last minus sign and the identity
ell(G0 R0 f)=-integral_Omega z(I-Pi)f=-integral_Omega z f remain unchanged.
The positive projection comes from the trace-zero first argument in Green's
identity; the negative boundary pairing comes from its trace-zero second
argument. These are distinct applications of the same convention L0=-Delta-k^2.

On the whole X define

    b_F(v,zeta)=integral_O [T_F grad v.grad zeta-k^2 J v zeta]
                                      -integral_S_R (Lambda v)zeta,
    delta b_F(v,zeta)=integral_O [(T_F-I)grad v.grad zeta
                                             -k^2(J-1)v zeta],
    D_F=delta b_F(w,Z0),
    C_F(w)=integral_Gamma+ (Psi_F a_F-Psi)partial_nu+ w
          +integral_Gamma+ Psi_F nu_+ dot T_F grad_Gamma h
          -integral_Omega z(A0-A_F)w.

The load is fixed: b_F(w,zeta)=f_p(zeta). The full identities are

    1=C_F(w)+integral_Gamma+ h[partial_nu+ z-c_F(Psi_F)],
    D_F=1-integral_Gamma+ j h,
    C_F(w)=D_F+integral_Gamma+ h[c_F(Psi_F)-partial_nu+ Psi].

Let Z_F in X solve the complete outgoing bilinear transpose problem
b_F(v,Z_F)=integral_Gamma+ j v for all v in X. It has continuous interface
trace, zero inner trace, L_F Z_F=0 on both Omega and A, conormal jump j,
and partial_R Z_F=Lambda Z_F on S_R. The Hermitian-adjoint formulation uses
conjugate(Z_F), the conjugated interface source and incoming Lambda^*;
it is not an outgoing Hermitian adjoint. For Y_F=Z0-Z_F one retains

    b_F(v,Y_F)=delta b_F(v,Z0),
    L_F Y_F=-div((T_F-I)grad Z0)-k^2(J-1)Z0
                                             on each of Omega and A,
    nu_+ dot T_F(grad Y_F|Omega-grad Y_F|A)=(a_F-1)j,
    D_F=f_p(Y_F)=1-f_p(Z_F)=1-F_ZF(-d).

Here F_ZF is the complete FF4 far field of the outgoing continuation of Z_F
beyond S_R. No volume, interface, tangential or outer-trace contact term is
discarded. A single value F_ZF(-d) has not been identified with a radiation
norm or assigned a sign by an optical identity.

## Finite remainder and the whole-kernel exclusion quantifier

Let V be a nonzero real smooth vector field compactly supported in B_R(c)
and zero near closure B and S_R. For real t put F_t=id+tV,
w_t=U_-^{F_t}[p] composed with F_t, w0=U_-^0[p]|O and
q0=partial_nu- w0. Define M1=||DV||Linf,op>0 and the fixed reference functional

    M_p(V)=integral_O {[(div V)I-DV-DV^T]grad w0.grad Z0
                                           -k^2(div V)w0 Z0}
          =integral_Gamma- (V.nu_-)q0 partial_nu- z
                           -integral_Gamma+ j V.grad w0.

Both complete walls and the outer tangential displacement occur. This is
the exact complex-valued real-linear first derivative of D_t=D_{F_t}; its
fields are fixed before t and before any data-matching hypothesis. Put

    C1=26+5k^2,                   C2=41+4k^2,
    K_V=M1^2 M_ext L_p Z_* (C2+2 M_ext C1^2)>0.

Whenever |t|M1<=1/2 and M_ext C1 M1|t|<=1/2, the maps F_t are legal global
diffeomorphisms and the candidate's independent bound is

    |D_t-t M_p(V)|<=K_V t^2.

For the cancellation class M_p(V)=0 put

    t_V=min{1/(2M1),1/(2 M_ext C1 M1),1/sqrt(2K_V)}.

Then for every real t with 0<|t|<=t_V the same actual original-p response
satisfies |D_t|<=K_V t^2<=1/2. This estimate contains no unknown current
response norm, moving shell gap or matched-data assumption.

For each such t let E_{F_t} be the ENTIRE complex Dirichlet kernel
{e in H1_0(Omega_{F_t}):(-Delta-k^2)e=0 weakly}. For e in that space define
r_e=partial_nu_+^{F_t} e on Gamma_+^{F_t} and
q_e=partial_nu_-^{F_t} e on Gamma_-^{F_t}, using the material normals and
the shell traces. Let S_±^{F_t} be single-layer potentials with kernel
Phi_k on the respective complete walls, and set g_e^{F_t}=S_+^{F_t}r_e.

The candidate excludes every e in E_{F_t} for which g_e^{F_t}=p throughout
D_+^{F_t}. Indeed each such hypothetical e, with its two correlated sources,
would give the total field p-S_-^{F_t}q_e. Only -S_-^{F_t}q_e is outgoing.
Complete own-exterior uniqueness identifies this total field with
U_-^{F_t}[p], and its shell restriction with that same e. It then forces
h=0 and D_t=ell(g_e^{F_t})=1, contradicting the actual-response bound.
Equal entire complex FF4 data for the actual inner and outer obstacles
would imply precisely such a shell field. Their far-field functions are
therefore different under the stated candidate hypotheses.

This quantifier retains all actual resonances and multiplicities. It is
not an amplitude-independent estimate |ell(g_e^{F_t})|<=K_V t^2 for every
arbitrarily scaled e in E_{F_t}. Away from matching, C_{F_t}(w_t) retains
its displayed contact difference from D_t; the quadratic bound is for D_t.

## Direction class, historical comparison and exact scope

The kernel of M_p in the real space of allowed vector fields has codimension
at most two. Three disjoint real outer-wall normal bump fields, extended
with support away from the inner wall, B and S_R, give a nonzero kernel
member that moves the outer wall. The construction imposes no preservation
of an eigenvalue or finite-parameter resonance.

For the historical comparison, fix a cancellation direction with
S_V=||DV+DV^T||Linf(Omega),Frobenius>0. The wall-bump construction has this
property. Retain the original comparison quantities

    beta_F=div B_F+B_F grad(log J),
    d_A(F)=||B_F-I||Linf(Omega),Frobenius+||beta_F||Linf(Omega),
    epsilon_src(F)=C_reg C_tr [||Psi_F a_F-Psi||L2(Gamma_+)
                              +||Psi||L2(Gamma_+) C_R d_A(F)],
    A_*(F)=M_ext L_p/(1-M_ext C1 delta),
    delta=||F-id||C4,

where (div B_F)_j=sum_i partial_i(B_F)_ij, and the C4 norm is the same
norm as in the original C137 neighborhood theorem. The fixed reference
constants retain their original definitions: choose a smooth reference
vector field N equal to the shell outward normal on both walls; put

    n=max(1,||N||infty), d_N=max(1,||div N||infty),
    h_curv=||div_boundary nu_shell||infty,
    Cg=2 h_curv d_N+4 h_curv^2 n^2, C_ell=sqrt((5+Cg)/2),
    C_tr=sqrt(d_N+2n),             C_reg=2 C_ell(1+k^2).

Here nu_shell is the shell outward normal and div_boundary is surface
divergence. In the original C137 validity neighborhood, for all sufficiently
small nonzero t along this fixed direction,

    epsilon_src(F_t)A_*(F_t)>=c_V|t|,
    c_V=(C_reg C_tr C_R ||Psi||L2(Gamma_+) S_V/2)M_ext L_p>0.

Thus also taking |t|<c_V/K_V makes the independent bound K_V t^2 strictly
smaller than that exact separately estimated historical quantity. This is
a comparison of sufficient bounds for the same hypothetical matching field
through its actual-p identification. It is not a strict inclusion of excluded
geometric classes.

For the same reference and protected neighborhoods let delta_*>0 denote
the original C137 C4 neighborhood radius. Every fixed legal direction has
||F_t-id||C4=|t| ||V||C4, so the old theorem already covers its sufficiently
small tail |t|<=delta_*/||V||C4, independently of M_p(V). No inequality
t_V>delta_*/||V||C4 and no geometry outside the old exclusion class is
established here. The historical Lemma 7 family already preserves multiple
resonance by exact spectral scaling; the newly read scope card does not
identify that curve with any present fixed linear cancellation path or
prove the classes disjoint. This historical comparison is card-level
attribution, without new personal original-proof credit.

No new finite-parameter resonant family, arbitrary nested-pair exclusion,
one-body result against all competitors, different handle topology, C043
capacity extension, automatic positivity or general N/X/CB/SC theorem is
claimed. The extra source-specific condition M_p(V)=0 remains essential to
this quadratic local consumer. The entire corrected candidate, including
its historical carrying inputs, remains AUTHOR_UNVERIFIED.
