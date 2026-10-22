# Actual-domain finite spectral-window reduction and its two exact channel limitations

All assertions are in three spatial dimensions. For r>0 let
B_r={x in R^3:|x|<r}, S_r=partial B_r, and S^2={theta:|theta|=1}.
Fix k>0 and d in S^2 before choosing any obstacles, and retain
p=p_d, where p_e(x)=exp(ik e.x) has coefficient exactly one for e in S^2.
Only the d-column of scattering data is assumed matched; the other
planes used below are mathematical tests.

A legal CB obstacle C is a nonempty bounded open material with
path-connected material, compact connected complete C^infinity embedded
one-sided boundary partial C, and connected own exterior
G_C=R^3 minus closure(C). One-sided means that material and fluid
occupy opposite sides of the boundary in every wall chart.
For every e in S^2, U_C[e]=p_e+s_C[e] is the actual sound-soft total
field on the entire G_C: (Delta+k^2)U_C[e]=0, its trace is zero on
all of partial C, and s_C[e] is outgoing in the Sommerfeld sense
(partial_r-ik)s_C[e]=o(r^-1), uniformly in angle. Let u_C[e] be
its material-zero extension, an element of H^1_loc(R^3;C).
Omitting [e], or the incident-direction argument of F_C, means e=d. FF4 means
s_C[e](r theta)=exp(ikr)F_C(theta;e)/(4 pi r)+O(r^-2).
Let mathsf F_C be the integral operator with this complete smooth
kernel on angular L2, and S_C=I+2i eta mathsf F_C, where
eta=k/(16 pi^2) and I denotes the identity on its stated space.

All spatial integrals use Lebesgue volume or induced surface area.
Angular L2=L2(S^2;C) uses ordinary area of total mass 4 pi.
H^1(O;C) has squared norm int_O(|v|^2+|grad v|^2);
H_0^1(O;C) is the closure of C_c^infinity(O;C) in that norm.
H^-1(O) is its continuous distributional dual, with test pairings
taken complex bilinearly. H^(1/2) and H^(-1/2) on a fixed smooth
sphere are the usual Sobolev trace space and its dual. C^s norms,
when used for smooth angular kernels or functions, mean supremum
norms of all tangential derivatives through a fixed integer s>=0.
Weak convergence of tests below is in the fixed space H^1(Q;C).

Every coefficient column has its Euclidean norm |x|=(sum |x_a|^2)^(1/2).
Every matrix norm and every norm of a map between Hilbert spaces is
the induced operator norm, unless a different domain/range norm
is explicitly displayed. No Frobenius-norm estimate is asserted.
The superscript t denotes bilinear transpose, * Hilbert adjoint,
Re denotes entrywise real part on matrices, and
Im_H Z=(Z-Z^*)/(2i). The vector e_a is the a-th standard coordinate
vector in the finite coefficient space in question.
A bare positive constant C in an estimate denotes a finite bound,
and is not the obstacle label C. For the actual-domain assertions
these bounds depend only on k,L,R and, where the known field occurs,
the finite number C_D=sup_j ||u_Dj||_H1(Q) from (S1); they never
depend on the unknown inner response, an inverse Gram matrix,
or a minimum radiation leakage. Constants for every fixed angular
derivative may additionally depend on that derivative order.

## Setting

Let Q=B_L and Q^+=B_(2L). Fix 0<R<L and a sequence indexed by integers j>=1 of actual distinct legal pairs satisfying

    closure(B_j) compactly contained in D_j compactly contained in B_R,
    R<L,   F_Bj=F_Dj on all S^2,
    D_j=Psi_j(A),  Psi_j -> Id in C^infinity,
    u_Dj -> u_0=u_A strongly in H^1(Q).                       (S1)

Here A is a fixed smooth legal reference. Each Psi_j is a real
smooth ambient diffeomorphism of R^3, identity near partial Q;
convergence to Id is C^infinity on compact sets. The strong
H^1 convergence in (S1) is an explicit hypothesis. No uniform geometry, topology type, separation, capacity or
response bound is assumed for B_j. The theorem assumes all of (S1). No reference-neighborhood
or arbitrary-reference nesting theorem is inferred here.

Write L_k=Delta+k^2, interpreted distributionally by
<L_k v,psi>=-int grad v.grad psi+k^2 int v psi on compact tests.
Set T_Dj=L_k u_Dj, w_j=u_Bj-u_Dj, and t_j=||w_j||_L2(Q).
The complete material-outward conormal source is
T_Dj=(partial_nu_Dj U_Dj)dS_(partial D_j); all material normals nu
point from that material into its own fluid.
Under exact matching w_j is the zero extension of an element of
H_0^1(D_j\closure(B_j)), and t_j>0. All hidden fluid is retained. The full nested-field identification uses accepted fact
ccec61f8b1a236b2 at this exact strict-nesting scope.
Moreover ||grad w_j||_2^2=k^2 t_j^2, and its real and imaginary parts
are independent real shell eigenfunctions. No lower bound on their
relative sizes is assumed.

Let gamma:H^1(Q)->H^(1/2)(S_L) be the trace and let T_k be the
full outgoing sphere Dirichlet-to-Neumann map
H^(1/2)(S_L)->H^(-1/2)(S_L), with radial outward normal.
Let R_k=(T_k+T_k^*)/2 and I_k=(T_k-T_k^*)/(2i), where the adjoint uses
surface L2 duality. On a sphere R_k and I_k are real self-adjoint
operators, and T_k is symmetric for bilinear duality. All integrals
below without conjugates are complex bilinear. Define

    V_j={v in H^1(Q;C): v=0 a.e. on B_j},
    a(u,v)=int_Q(grad u.grad v-k^2 uv)-<T_k gamma u,gamma v>,
    L_e(v)=<(partial_r-T_k)exp(ik e.x),gamma v>,
    q(u,v)=int_Q(grad u.grad conjugate(v)+u conjugate(v))
                         -<R_k gamma u,gamma v>.             (S2)

q is Hermitian and is the complexification of one real form. In (S2)
the boundary pairings for a and L_e are bilinear, whereas that for q
is sesquilinear. Put K=k^2+1. Source pairings <T,v> below are bilinear.
For sources supported near the material, a fixed cutoff inside Q
defines their action on H^1(Q). Complete ambient source norms are
H^-1(Q^+), tested on H_0^1(Q^+), after outgoing extension past Q.

## Complete conditional proposition

**1. An entire, uniformly finite real spectral window.** q is equivalent
to the H^1(Q) norm, with q(v,v)>=||v||_H1(Q)^2. On V_j^R={v in V_j:v is real almost everywhere}
take the complete real L2 eigenbasis of q. Retain EVERY eigenfunction whose
eigenvalue lambda satisfies lambda<=2K, including all multiplicities:

    q(phi_ja,v)=lambda_ja int_Q phi_ja conjugate(v),
    int_Q phi_ja phi_jb=delta_ab,      a=1,...,m_j.

Let E_j be their complex span, M_j:V_j->C^m_j with M_j(v)_a=int_Q phi_ja v, and
W_j=V_j intersect ker M_j. There is a fixed M with m_j<=M. On W_j,

    Re a(v,conjugate(v)) >= q(v,v)/2.                         (S3)

Thus the FULL complementary operator has an inverse of norm at most 2
from the continuous bilinear dual of W_j to W_j, both with
the norm ||v||_q=q(v,v)^(1/2) and its dual norm. This does not assert a uniform inverse on V_j.
The window contains every real reference direction near lambda=K;
it also retains lower negative-shift directions needed for (S3).
No spectral-continuity or simplicity assumption is made.

**2. Actual lifts and the original-load background.** For each finite j
define z_ja in phi_ja+W_j and v_je in W_j by

    a(z_ja,h)=0,                 h in W_j,
    a(v_je,h)=L_e(h),            h in W_j.                    (S4)

Let Z_j, the column field map z_j, and the vector b_j(e) be

    (Z_j)_ab=a(z_jb,z_ja),   z_j c=sum_a c_a z_ja,
    b_ja(e)=L_e(z_ja).

Then Z_j is complex symmetric and invertible, and the actual response is

    u_Bj[e]=v_je+z_j alpha_j(e),   Z_j alpha_j(e)=b_j(e).      (S5)

All the lifts and v_je have uniform H1 bounds, in operator norm for the
lifts and uniformly in e. These bounds depend on k,L (and the fixed
incident amplitude), not on an unknown response or inverse leakage.
The physical field in (S5) is identified by its full weak equation and
outgoing condition; the matrix is not assumed to represent an obstacle.

More precisely, writing Phi_j c=sum_a c_a phi_ja on Q and zero outside,
the extensions defined by the outgoing or affine plane sphere
conditions satisfy in their actual fluid

    -L_k z_j c=Phi_j Z_j c,       L_k v_je=Phi_j b_j(e),      (S6)

with zero trace on the complete original B_j wall. At partial Q the
lifts satisfy the outgoing DtN condition, and v_je satisfies the
original affine plane condition. There is no artificial sphere source.
Their COMPLETE material-zero-extension sources are

    L_k z_j c=R_j c-Phi_j Z_j c,
    L_k v_je=R_j^bg(e)+Phi_j b_j(e),                         (S7)

where R_j c=sum_a c_a R_ja, R_ja=(partial_nu_Bj z_ja)dS_(partial B_j), and
R_j^bg(e)=(partial_nu_Bj v_je)dS_(partial B_j), interpreted as weak
conormal distributions. Here R_j:C^m_j->H^-1(Q^+) is uniformly bounded in operator norm,
and ||R_j^bg(e)||_H^-1(Q^+) is uniformly bounded in e and j.
The distributions are equivalently defined by (S7), with support
on partial B_j; this definition does not require a uniform moving-wall
trace constant. The volume map Phi_j is the displayed L2 function,
including its full support to S_L, and has operator norm one.
Thus the volume terms cancel at precisely the solution of (S5).

**3. Radiation, the linked plane load, and mixed background reciprocity.**
Let C_j:C^m_j -> L2(S^2) have as columns C_ja=C_j e_a the complete
FF4 far fields of the outgoing z_ja. Put eta=k/(16 pi^2) and G_j=C_j^*C_j. Then

    b_ja(e)=(C_j e_a)(-e),
    Z_j=A_j-i eta G_j,    A_j=Re Z_j real symmetric,
    G_j real symmetric positive semidefinite.               (S8)

All cross terms are retained. No positive lower bound on G_j is claimed,
and it need not be invertible. Point evaluation in (S8) is of the actual
smooth far field, not of an arbitrary L2 representative.

The background v_je defines a smooth far-field kernel F_j^bg(theta;e)
for v_je-exp(ik e.x), and its integral operator on angular L2. Write

    S_j^bg=I+2i eta F_j^bg,
    (Jg)(theta)=g(-theta),   (Rev g)(theta)=conjugate(g(-theta)).

S_j^bg is unitary and its kernel is reciprocal:
F_j^bg(theta;e)=F_j^bg(-e;-theta). Its exact mixed identity is

    (S_j^bg)^* C_j=Rev C_j,                                  (S9)
    (C_j e_a)(e)-2i eta int_S2 (C_j e_a)(theta)
                      conjugate(F_j^bg(theta;e)) dtheta
                     =conjugate((C_j e_a)(-e)).

Here Rev C_j means columnwise application of the antiunitary Rev. These
all-direction mathematical tests prove reciprocity; the matched data
used in this packet remain only the originally fixed direction d.
For completeness the full scattering operator identity is

    S_Bj=S_j^bg+2i eta C_j Z_j^-1 C_j^t J.                  (S10)

C_j^t is the bilinear transpose: C_j^t g has components int C_ja g.

**4. Matching keeps the full background and the actual known source.**
In the following formulas e=d, v_j=v_jd, b_j=b_j(d),
alpha_j=alpha_j(d), and F_Dj=F_Dj(.;d). Define

    beta_j=M_j(u_Dj),
    g_j=v_j-u_Dj+z_j beta_j in W_j,
    f_j=b_j-Z_j beta_j,    c_j=alpha_j(d)-beta_j.

g_j is a uniformly bounded H1 field and extends as an outgoing field
outside Q. It retains the complete background difference from u_Dj.
Let H_j be its full FF4 far field. Then, on this SAME geometry,

    f_ja=<T_Dj,z_ja>,       Z_j c_j=f_j,
    w_j=g_j+z_j c_j,        C_j c_j=-H_j,                    (S11)
    H_j=F_j^bg(.;d)-F_Dj(.;d)+C_j beta_j.

The last equality in (S11) is equality of complete angular functions.
The finite-dimensional reduction retains both actual phases:

    m_j>=2,   rank_R[Re c_j,Im c_j]=2.                      (S11a)

This rank assertion has no uniform quantitative lower bound.
Equivalently C_j alpha_j=F_Dj-F_j^bg. There is no reason for the
resonant correction itself to have zero radiation.
In addition to the vector original-load identity, its mixed tests give

    f_j^t x=(C_j x)(-d)-beta_j^t Z_j x,
    b_j^t alpha_j=(F_Dj-F_j^bg)(-d),
    Im(c_j^* f_j)=-eta ||H_j||_2^2.                         (S12)

The bounds are |beta_j|+|f_j|+||g_j||_H1(Q)+||H_j||_L2(S^2)<=C.
Also z_j:C^m_j->H^1(Q), C_j:C^m_j->L2(S^2), and
Z_j:C^m_j->C^m_j are uniformly bounded in their indicated operator
norms. The formulas involving x in (S12) hold for every x in C^m_j. Such a bound is not claimed for c_j.

**5. The complete amplified residual and barrier reaction.** For every
psi in V_j, without any recovery-rate assumption,

    t_j a(w_j/t_j,psi)
          =a(g_j,psi)+f_j^t M_j(psi)=<T_Dj,psi>.             (S13)

For any psi_j in V_j that are H1-bounded and converge weakly in
H^1(Q) to psi,
the right side tends to <T_0,psi>, T_0=L_k u_0. This is a finite-j
resolution of the amplified residual, with its original source retained.

Define the COMPLETE residual wall source

    R_j^g=R_j^bg(d)+R_j beta_j-T_Dj
         =L_k g_j-Phi_j f_j.

It is supported on the actual walls partial B_j union partial D_j and
has a uniform H^-1(Q^+) bound. The exact unweighted source identity is

    L_k(w_j/t_j)=R_j^g/t_j+R_j(c_j/t_j).                    (S14)

It applies to all H_0^1(Q^+) tests, including tests outside a limiting
capacitary energy domain. It keeps the possible complete barrier reaction.
Radiation C_j monitors R_j-Phi_j Z_j, not R_j alone; the volume term
cannot be deleted before using Z_j c_j=f_j.

If t_j -> infinity and y_j=c_j/t_j, then constants independent of j give

    |c_j|<=t_j<=C|c_j|+C,       liminf |y_j|>0,
    Z_j y_j=f_j/t_j,           C_j y_j=-H_j/t_j,
    ||C_j y_j||_2<=C/t_j,
    -Im(y_j^* Z_j y_j)=eta ||H_j||_2^2/t_j^2,
    ||A_j y_j||<=C/t_j.                                     (S15)

Thus a diverging response must inhabit a uniformly finite, genuinely
weakly radiating space, with the precise affine cancellation (S11),
mixed source law (S12), and complete wall reaction (S14). This is
stronger than the leading trapped-mode equation alone. It is not an independent upper bound for t_j or an exclusion
of any limiting barrier supported by the complete ambient reaction.

**6. Two exact limitations of inference from reciprocal/passive channels.**

Define Y_L to be the class of smooth FF4 far fields of outgoing
solutions z of L_k z=0 on R^3 minus closure(Q) such that
z belongs to H^1(B_(2L) minus closure(Q)) and to H^1 on every
compact exterior annulus. Such a solution is unique. Its exterior
Cauchy traces on S_L lie in H^(1/2)(S_L) x H^(-1/2)(S_L),
with radial normal; the same holds on every S_r, r>L.
In both diagnostics below the columns and every scattered-background
plane column belong to Y_L. Exterior equality means equality of the
entire outgoing fields and both these Cauchy traces, not just a
finite angular projection. No analytic-wall norm, holomorphic width,
or analytic continuation of the separate fields into Q is asserted.

**6A. Explicit two-mode target.** Let P_2(t)=(3t^2-1)/2 and
h_1(theta)=1/sqrt(4pi),
h_2(theta)=sqrt(5/(4pi)) P_2(d.theta).
They are real even orthonormal functions in angular L2.
Let H:C^2->L2(S^2) be their column map,
h(e)=(h_1(e),h_2(e))^t, A_0=diag(0,eta),
M_0=A_0-i eta I_2, and for epsilon>0 set
C_epsilon=epsilon H, Z_epsilon=epsilon^2 M_0,
b_epsilon(e)=epsilon h(-e), and S^bg=I.
Here I_2 is the two-dimensional identity. Then
Z_epsilon is symmetric and invertible,
-Im_H Z_epsilon=eta C_epsilon^*C_epsilon,
b_epsilon,a(e)=(C_epsilon e_a)(-e), and
(S^bg)^*C_epsilon=Rev C_epsilon. The complete target
S_*=I+2i eta H M_0^(-1)H^* is unitary and reciprocal and
satisfies exactly on all angular L2
S^bg+2i eta C_epsilon Z_epsilon^(-1)C_epsilon^t J=S_*.
For the original d,
alpha_epsilon=Z_epsilon^(-1)b_epsilon(d)
=epsilon^(-1)M_0^(-1)h(-d) has norm a fixed positive constant
times epsilon^(-1), and rank_R[Re alpha_epsilon,Im alpha_epsilon]=2.
Its complete radiating correction cancels the background difference
from this fixed target exactly.

**6B. Any prescribed physical known-side target.** Fix any legal D_*
with closure(D_*) compactly contained in Q, and prescribe its actual
full scattering operator S_*=I+2i eta mathsf F_(D_*).
There exist fixed h_1,h_2 in Y_L, orthonormal in angular L2, such that
S_* Rev h_a=h_a and Im(conjugate(h_1(-d))h_2(-d))!=0.
Let H:C^2->L2 have these columns and D_c=Rev H columnwise.
For arbitrary fixed real a_1,a_2 define
rho_a=sqrt(a_a^2+eta^2), tau_a=(a_a-i eta)/rho_a,
Tau=diag(tau_1,tau_2), and M_diag=diag(a_1-i eta,a_2-i eta).
For epsilon>0 set
C_epsilon=epsilon H Tau, Z_epsilon=epsilon^2 M_diag, and
S^bg=S_*+H(Tau^2-I_2)D_c^*.
Then S^bg is a fixed unitary reciprocal operator on the entire
angular L2 space with smooth far-field kernel
(S^bg-I)/(2i eta). Its mixed reciprocity, complete real Gram
identity and linked plane load are precisely
(S^bg)^*C_epsilon=Rev C_epsilon,
-Im_H Z_epsilon=eta C_epsilon^*C_epsilon=eta epsilon^2 I_2, and
b_epsilon,a(e)=epsilon tau_a h_a(-e).
The identity
S^bg+2i eta C_epsilon Z_epsilon^(-1)C_epsilon^t J=S_*
holds on all angular L2 for every epsilon, with no change to
the infinite orthogonal remainder. At the same original plane,
alpha_epsilon,a=epsilon^(-1)h_a(-d)/rho_a,
so its norm diverges exactly as epsilon^(-1) and its two real
phase vectors are independent. Its background-plus-correction total
field equals the actual U_(D_*)[d] on the entire exterior of Q,
with the complete Cauchy traces just specified. All other operator
columns are auxiliary mathematical tests, not additional matched data.

Both diagnostics admit the following explicitly defined positive
infinite complementary block. On C^2 direct-sum ell^2(N), where
N={1,2,...} and ell^2(N) is the Hilbert space of square-summable
complex sequences, use the real reference form whose eigenvalues are
K+epsilon^2 a_a on the two retained coordinates, and 2K+n on
the complementary coordinate n. Its form domain consists of
(x,v) with sum_n(2K+n)|v_n|^2 finite. In 6A use
(a_1,a_2)=(0,eta); in 6B use its stated real a_a.
For all sufficiently small epsilon the retained eigenvalues
are positive and at most 2K. The full complementary bilinear
physical form is sum_n(K+n)v_n w_n; evaluated at (v,conjugate(v)),
its real part is at least half its reference energy. Its inverse has the same
q-dual-to-q bound two. This is an abstract sequence-space block;
it is not identified with the actual space V_j.

The following seven simultaneous geometric requirements of parts
1--5 are not supplied by either diagnostic, even by 6B:
(1) a legal inner obstacle B strictly inside the same known D,
with its complete smooth zero wall and connected own exterior;
(2) the real q spectrum and full complementary inverse on the
actual zero-material space V_B;
(3) moment-normalized fields z in V_B solving the actual volume-forced
PDE, and the same constrained original-plane background v in W;
(4) the actual material-zero u_D in that same V_B, with
beta=M_B(u_D) and f=<T_D,z>, where M_B is its real spectral
moment map from part 1;
(5) the full complementary g obtained from T_D on W, together
with its actual full background difference H;
(6) the complete inner conormals R_B, the outer source -T_D in R^g,
and the ambient distributional identities on all tests;
(7) a complete shell field g+zc with both complete zero walls,
the exact k^2 shell equation, and two independent real shell
eigenfunctions. The symbols in this list are the corresponding
actual objects of parts 1--5 for the proposed common geometry.

Thus the diagnostics only disprove an inference from the stated
passive/reciprocal channel conditions to a uniform internal coefficient
bound. They neither construct an original CB pair nor refute an
estimate that uses these seven actual-domain/source requirements.
In particular their alpha_epsilon is not asserted to be the shifted
physical c_j of part 4, because no actual known-field moment beta
has been realized.

## First unpaid arrow and consumer

The exact remaining actual-pair equation is (S11), together with the
wall-supported, common-domain origin of f_j,g_j in (S6),(S7),(S13),(S14).
To rule out the unbounded alternative, one needs an independent
geometric/source estimate forbidding the simultaneous realization of
these objects with |c_j| -> infinity, or controlling R_j y_j on the
fixed off-core tests needed by the original source consumer. A lower
radiation bound divided by its own unknown minimum leakage is not such
an estimate. Neither scalar positivity nor (S8),(S9) supplies it.

For example, a separately proved uniform bound on the solution c_j of
the actual joint equations Z_j c_j=f_j and C_j c_j=-H_j would give an
H1 response bound through (S11). This is only the precise consumer,
not a proposed theorem: its missing input is exposed by the diagnostic.
Further bounded-response source exclusion would still be needed to
close general N.
