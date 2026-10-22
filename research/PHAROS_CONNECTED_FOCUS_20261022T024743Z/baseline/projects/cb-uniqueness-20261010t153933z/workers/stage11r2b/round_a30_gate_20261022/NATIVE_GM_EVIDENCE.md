# Complete whole-gate candidate: actual-domain finite spectral window

execution_backend: PHAROS. stage11r2b. AUTHOR_UNVERIFIED pending the sole native review.

Statement SHA256 f8a9d50c738c4cb5e8e1582f3d48167ef8e2f4566283cc5f21f9990b31ed534a.
Proof SHA256 59a8fa67fc5a89d745b0a364da4eca6b69b7388afcde2d38bdf61742f712897b.
The author 406a122bd52a9ad9 and independent 26ed224222744be2 are preserved unchanged as sources, not predecessors. Sole predecessor ccec61f8b1a236b2 is invoked only for exact strict-nesting field identification. S1 is fully assumed. Both full diagnostics and all seven unrealized geometric requirements are stated. Norms, dimensions and exterior observation spaces have been audited. No inner-response bound or general CB result is asserted.

## Complete statement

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

## Complete proof

# Complete proof of the actual-domain finite-window theorem and both diagnostics

This proof includes all carrying arguments internally. The only accepted
predecessor used is ccec61f8b1a236b2 for the original strictly nested
field identification in Section 1. Its complete native statement was read;
no boundary-control or adjoint conclusions of that fact are invoked.
All of (S1) is assumed. In particular no additional reference-neighborhood
claim is imported from f0504a2b98a31670.

The statement specifies Euclidean coefficient norms and induced operator
norms throughout. The form inverse in Section 2 maps the continuous
bilinear q-dual into the q-energy space. The finite dimension may vary
with j; all bounds below either act on coefficient columns directly or
use the fixed ambient upper bound M. No estimate silently changes from
operator norm to Frobenius norm.

All notation below has the meaning defined in S.md. We use \(\nu_B\)
pointing out of material into fluid; \(\partial_r\) on the enclosing sphere
points away from the center. Boundary pairings are bilinear unless a
conjugate is displayed. Norms on angular space use ordinary area.

**1. Fixed-sphere estimates and the complete nested entrance.**

Put \(Q=B_L\), \(Q^+=B_{2L}\), \(K=k^2+1\), and
\(\eta=k/(16\pi^2)\). For a real orthonormal spherical harmonic \(Y_{\ell m}\),
the outgoing radial multiplier is
\[
 \tau_\ell=k\frac{h_\ell^{(1)\prime}(kL)}{h_\ell^{(1)}(kL)}.
 \tag{R1}
\]
The denominator is nonzero on the positive real axis. Indeed the real
solutions \(j_\ell,y_\ell\) have Wronskian \(1/z^2\), so cannot vanish
simultaneously. Their outgoing combination has the finite expression
\[
 h_\ell^{(1)}(z)=(-i)^{\ell+1}\frac{e^{iz}}z
 \sum_{r=0}^{\ell}\frac{(\ell+r)!}{r!(\ell-r)!}
                         \left(\frac{i}{2z}\right)^r.
 \tag{R2}
\]
This expression can also be checked by substitution in the spherical
radial equation and its leading outgoing asymptotic. Thus it is not a
truncated approximation to the DtN map.

Here is a direct check of the sign needed in the proof. With
\(f=zh_\ell^{(1)}(z)\), \(W_\ell=f\bar f\) on the real axis, and
\(n=\ell(\ell+1)\), the equation \(f''+(1-n/z^2)f=0\) gives
\[
 W_\ell'''+4(1-n/z^2)W_\ell'+4nW_\ell/z^3=0.
\]
Expression (R2) makes \(W_\ell\) an even polynomial in \(z^{-1}\)
with constant coefficient one and degree \(2\ell\). Substitution gives
\[
 W_\ell(z)=\sum_{r=0}^{\ell}A_r z^{-2r},\quad A_0=1,\qquad
 A_r=\frac{(2r-1)(\ell+r)(\ell-r+1)}{2r}A_{r-1}>0.
 \tag{R3}
\]
The logarithmic derivative of \(|h_\ell|\), and then the Wronskian,
give respectively
\[
 \operatorname{Re}\tau_\ell
 =-\frac1L\left(1+
    \frac{\sum_r r A_r(kL)^{-2r}}{W_\ell(kL)}\right),\qquad
 \operatorname{Im}\tau_\ell=\frac{k}{W_\ell(kL)}.
 \tag{R4}
\]
Hence
\[
 -(\ell+1)/L\le\operatorname{Re}\tau_\ell\le-1/L,\qquad
 0<\operatorname{Im}\tau_\ell\le k.
\]
These bounds show that the full \(T_k\) maps \(H^{1/2}(\partial Q)\)
to \(H^{-1/2}(\partial Q)\). In this real harmonic basis its real
and imaginary parts are real self-adjoint diagonal operators; its
bilinear transpose is itself. In particular, on the fixed ambient
space \(H^1(Q)\),
\[
 \|v\|_{H^1}^2\le q(v,v)\le C\|v\|_{H^1}^2,\qquad
 |a(u,v)|\le C_a\|u\|_q\|v\|_q.
 \tag{R5}
\]
The constants here depend only on \(k,L\).

The outgoing extension of a sphere trace has a uniform \(H^1\) bound
on \(Q^+\setminus Q\). For completeness this need not use an inverse
on the unknown obstacle. For each radial mode and \(r\ge L\), (R3) gives
\[
 \left|\frac{h_\ell^{(1)}(kr)}{h_\ell^{(1)}(kL)}\right|
 \le L/r.
\]
Thus its annular \(L^2\) norm is controlled by the \(L^2\) norm of its
trace on \(\partial Q\). On finite harmonic sums Green's identity on
the annulus gives
\[
 \int|\nabla v|^2
 =k^2\int|v|^2+
   \operatorname{Re}\int_{\partial B_{2L}}\partial_rv\,\bar v
   -\operatorname{Re}\int_{\partial B_L}T_k\gamma v\,\overline{\gamma v}.
\]
The first boundary term is nonpositive by (R4) at radius \(2L\).
The last is bounded by the squared \(H^{1/2}\) trace norm. Apply the
same bound to differences of finite sums to obtain the complete
extension by convergence in \(H^1\). This proves the required
fixed-sphere bound with no angular truncation.

For an outgoing field with this trace, exterior Green representation
gives its FF4 far field as
\[
 F_z(\theta)=\int_{\partial Q}
 \{z\,\partial_r e^{-ik\theta\cdot x}
                   -e^{-ik\theta\cdot x}\partial_rz\}.
 \tag{R6}
\]
The expression is interpreted in trace duality. Its angular derivatives
of every fixed order are bounded by the \(H^{1/2}\) trace norm, since
the plane kernels are smooth on this fixed sphere and
\(\partial_rz=T_k\gamma z\). No evaluation functional on arbitrary
angular \(L^2\) is being used. The outgoing asymptotic in the flux
identity gives
\[
 \operatorname{Im}\langle T_k\gamma z,\overline{\gamma z}\rangle
       =\eta\|F_z\|_2^2.
 \tag{R7}
\]
Indeed \(\partial_r z\,\bar z\), integrated over a large sphere, has
imaginary limit \(k\|F_z\|_2^2/(16\pi^2)\). Polarization retains every
mixed term.

Apply the strict-nesting identification in accepted fact
\(\texttt{ccec61f8b1a236b2}\) to \(D_-=B_j,D_+=D_j\).
Its fixed \(k,d\), coefficient-one plane, full FF4 equality,
smooth complete walls and connected own exteriors are exactly (S1).
It gives equality on \(G_{D_j}\) and zero trace of the inner
field on the entire outer wall. Here is also its direct entrance
argument, retained to make all subsequent source restrictions explicit.
Equal far fields
make the outgoing difference zero outside a ball: its full outgoing
sphere expansion has every coefficient zero. Unique continuation for
the constant-coefficient Helmholtz equation extends equality over the
connected \(G_{D_j}\). Nesting makes that a common fluid region.
The inner total field is therefore zero on the entire outer wall.
Its difference from the outer material-zero field is the zero
extension of an element of
\(H_0^1(D_j\setminus\overline B_j)\), on every shell component.
This is also the exact nested entrance stated in accepted fact
\(\texttt{ccec61f8b1a236b2}\); no later boundary-control conclusion
of that fact is needed here.

The shell is nonempty. If \(w_j=0\), the inner total field vanishes
on a nonempty open subset of its connected exterior and hence on the
whole exterior, contradicting its plane-plus-outgoing behavior.
Thus \(t_j>0\). Testing its shell equation gives
\[
 \|\nabla w_j\|_2^2=k^2t_j^2.
 \tag{R8}
\]
If its two real phases were dependent, a constant phase rotation of
\(U_{B_j}\) would have imaginary part zero on this open shell.
That real Helmholtz solution would vanish throughout \(G_{B_j}\).
Along sequences \(x=rd\) with \(r\to\infty\), the imaginary part of
the rotated unit plane takes a fixed nonzero value, while the outgoing
scattered part tends to zero. This contradiction proves independence.
Every real linear combination \(h\) of these shell phases has zero
sphere trace and \(q(h,h)=K\|h\|_2^2\).

For a material-zero extension the distributional sign is
\[
 L_ku_D=(\partial_{\nu_D}U_D)\,dS_{\partial D}=T_D.
 \tag{R9}
\]
It follows by integrating twice on the fluid, whose inner normal is
\(-\nu_D\); the zero wall trace deletes the term containing the
test's normal derivative. The full weak identity on \(Q\) is
\[
 a(u_{D_j},\psi)=L_d(\psi)-\langle T_{D_j},\psi\rangle
                    \quad(\psi\in H^1(Q)).
 \tag{R10}
\]
All these sources are supported in \(B_R\). Choose a fixed cutoff
equal to one near \(\overline B_R\) and zero near \(\partial Q\).
Applied to \(\psi\), it defines their actions on \(H^1(Q)\).
The continuity \(L_k:H^1\to H^{-1}\) and (S1) prove strong
convergence of these functionals to \(T_0\), as well as a uniform
bound. Their ambient \(H^{-1}(Q^+)\) norms are bounded too, by the
fixed outgoing extension estimate and the fixed incident plane.
No pointwise convergence of wall derivatives is needed.

**2. The entire real window and its full complement.**

For one \(j\), write \(V=V_j\). It is a closed, conjugation-invariant
subspace of \(H^1(Q)\). Its \(L^2\) closure is the functions zero
in \(B_j\), since compactly supported smooth functions in the
fluid are dense in that \(L^2\) space. Define on real \(V\) the
compact self-adjoint positive operator \(K_V\) by
\[
 q(K_Vu,v)=\int_Q uv.
\]
Compactness follows from the compact \(H^1(Q)\to L^2(Q)\)
embedding and bounded Riesz inverse for \(q\). Its kernel is zero.
The compact self-adjoint spectral theorem therefore supplies a
complete real \(L^2\)-orthonormal \(q\)-eigenbasis with positive
eigenvalues increasing to infinity. This concerns the full \(V\);
it does not require density of \(V\) in all \(L^2(Q)\).

By min-max, each \(n\)-dimensional trial subspace of \(V\) is a
trial subspace of ambient \(H^1(Q)\), so
\(\lambda_n(V)\ge\lambda_n(H^1(Q),q)\).
Consequently the number of all eigenvalues at most \(2K\), counting
multiplicity and the endpoint, is at most the fixed finite ambient
count \(M\). Let \(E\) consist of all these eigenvectors and let
\(W=V\cap\ker M_j\). Realness of the basis makes \(W\) invariant under
conjugation. The complete complementary expansion gives
\[
 q(h,h)\ge2K\|h\|_2^2,\qquad
 \operatorname{Re}a(h,\bar h)=q(h,h)-K\|h\|_2^2
                                      \ge\tfrac12q(h,h)
                  \quad(h\in W).
 \tag{R11}
\]
The sesquilinear form \(a(h,\bar v)\) on \(W\) is bounded and
coercive. The coercive-form inverse has norm at most two with
the \(q\) norm and its dual. This inverts the whole \(W\). There
is no inverse estimate for the entire physical space \(V\).

No eigenvalue continuity in \(j\), simplicity, or fixed dimension
is used. In particular it would be invalid to replace \(E\) by
only eigenvectors very close to \(K\); all the lower eigenvalues
are needed to retain (R11). The physical sphere condition of a
real reference eigenfunction is
\(\partial_r\phi=R_k\gamma\phi\), with
\(-\Delta\phi+\phi=\lambda\phi\) in fluid and complete zero trace
on \(\partial B_j\). This is the eigenproblem of the actual
geometry, not a closed cavity approximation.

**3. Moment lifts, the physical field, and every spatial source.**

Solve \(\chi_a\in W\) by
\[
 a(\chi_a,h)=-a(\phi_a,h)\quad(h\in W),\qquad z_a=\phi_a+\chi_a.
\]
Solve \(v_e\in W\) by \(a(v_e,h)=L_e(h)\). These equations use
(R11), after conjugating the second argument. For
\(\Phi_E x=\sum x_a\phi_a\) one has
\(\|\Phi_E x\|_q\le\sqrt{2K}|x|\). Thus, for example,
\[
 \|zx\|_q\le\sqrt{2K}(1+2C_a)|x|,\qquad
 \|v_e\|_q\le2\|L_e\|_{W'},
 \qquad M_j(zx)=x.
 \tag{R12}
\]
The plane loads and every fixed angular derivative of them are
bounded uniformly in \(e\). None of these estimates uses a
physical-response norm or \(Z^{-1}\).

Set \(Z_{ab}=a(z_b,z_a)\), \(b_a(e)=L_e(z_a)\). Bilinear
symmetry gives \(Z^t=Z\). Decompose any \(\psi\in V\) as
\(\psi=zM_j(\psi)+h\), \(h\in W\). Because
\(a(zx,h)=0\) and \(a(v_e,z_a)=a(z_a,v_e)=0\), this yields
\[
 a(zx,\psi)=(Zx)^tM_j(\psi),\qquad
 a(v_e,\psi)=L_e(\psi)-b(e)^tM_j(\psi).
 \tag{R13}
\]
This also proves uniform operator bounds for \(Z,b(e)\).
In particular the modal load includes the complementary correction
to each \(\phi_a\).

Compact fluid tests in (R13) give
\[
 -L_kzx=\Phi_jZx,\qquad L_kv_e=\Phi_j b(e)
                 \quad\hbox{in }Q\setminus\overline B_j.
 \tag{R14}
\]
Tests in a fixed fluid collar of \(\partial Q\), with arbitrary
outer trace, give
\[
 \partial_rzx=T_k\gamma zx,\qquad
 (\partial_r-T_k)v_e=(\partial_r-T_k)p_e .
 \tag{R15}
\]
Extend \(zx\) outward by its outgoing solution and \(v_e\) by
\(p_e\) plus the outgoing extension of \(\gamma(v_e-p_e)\).
The value and weak normal traces agree across \(\partial Q\).
Consequently this sphere carries neither a single layer nor a
double layer source. The volume source in (R14) is extended by
zero past the sphere; it may jump there as an \(L^2\) function.
That jump does not introduce a surface distribution, because
the field and its normal derivative match. No homogeneous
interior collar for \(z_a\) has been assumed.

Extend by zero in the material as well. The complete distributional
identities on \(Q^+\), and equally on all of space, are
\[
 L_kzx=R_jx-\Phi_jZx,\qquad
 L_kv_e=R_j^{\rm bg}(e)+\Phi_jb(e).
 \tag{R16}
\]
Here \(R_jx\) and \(R_j^{\rm bg}\) are the weak conormal
distributions on the complete actual inner wall. Equivalently
define them by (R16): the fluid equation and (R15) show that
their support is precisely restricted to \(\partial B_j\),
and Green's formula identifies the sign as
\(+\partial_{\nu_B}zx\) and \(+\partial_{\nu_B}v_e\).
This definition handles weak conormals without a uniform
boundary-chart estimate.

The map \(\Phi_j:\mathbb C^{m_j}\to L^2(Q^+)\), zero off \(Q\),
is an isometry. Equations (R12), the fixed-sphere extension bound,
and the uniform bounds for \(Z,b\) imply
\[
 \|R_jx\|_{H^{-1}(Q^+)}\le C|x|,\qquad
 \|R_j^{\rm bg}(e)\|_{H^{-1}(Q^+)}\le C.
 \tag{R17}
\]
These are ambient bounds on all \(H_0^1(Q^+)\) tests. They do
not contain the trace constant of the moving inner wall.

If \(Zx=0\), (R13)--(R16) say that \(zx\) is an outgoing
homogeneous solution on \(G_{B_j}\) with zero complete wall
trace. Its energy flux and (R7) give zero far field; its full
sphere expansion then vanishes outside \(Q\), and unique
continuation in connected \(G_{B_j}\) gives \(zx=0\).
The moment condition gives \(x=0\). Thus the finite matrix is
invertible, with no asserted uniform inverse bound.

Now \(v_e+zZ^{-1}b(e)\) satisfies the entire weak problem
with the original plane load. In (R16) its volume sources
cancel exactly. Its own-wall trace is zero and its exterior
is \(p_e\) plus an outgoing field. Homogeneous uniqueness
therefore identifies it with the actual material-zero
response \(u_{B_j}[e]\). All fluid regions are retained.

**4. The original plane, all radiation cross terms, and the background.**

Apply (R6) at \(\theta=-e\) to \(z_a\). The bilinear symmetry
of \(T_k\) and (R15) give
\[
 (C_je_a)(-e)=
 \langle\partial_rp_e,\gamma z_a\rangle
       -\langle p_e,T_k\gamma z_a\rangle=L_e(z_a)=b_a(e).
 \tag{R18}
\]
Only the homogeneous exterior of \(Q\) was used; the interior
volume source has not been removed.

Because \(M_j(\overline{zx})=\bar x\), (R13) and (R7) imply
\[
 a(zx,\overline{zx})=x^*Zx,\qquad
 -\operatorname{Im}(x^*Zx)=\eta\|Cx\|_2^2
                       \quad(x\in\mathbb C^{m_j}).
 \tag{R19}
\]
Polarization yields \(-(Z-Z^*)/(2i)=\eta C^*C\).
Since \(Z^t=Z\), its Hermitian imaginary part is its entrywise
imaginary part, a real symmetric matrix. Therefore
\[
 Z=A-i\eta G,\qquad A=\operatorname{Re}Z,\qquad
 G=C^*C\ \hbox{real symmetric and nonnegative}.
 \tag{R20}
\]
This proves reality of the full cross-Gram. It does not diagonalize
it, prove strict positivity, or replace invertibility of \(Z\).

For the background, superpose smooth angular densities:
\(p_h(x)=\int p_e(x)h(e)\,de\), and let \(v_h\in W\) be the
corresponding constrained solution. Its volume equation is
\(L_kv_h=\Phi_j b(h)\), but
\[
 \int_Q\Phi_jb(h)\overline{v_h}
      =\sum_a b_a(h)\overline{M_j(v_h)_a}=0.
 \tag{R21}
\]
Its complete material boundary has zero trace. Thus its net
Hermitian flux is zero. Stationary phase for smooth \(h\) gives
\[
 p_h(r\theta)=\frac{2\pi}{ikr}
       \{e^{ikr}h(\theta)-e^{-ikr}h(-\theta)\}+O(r^{-2}).
 \tag{R22}
\]
This asymptotic follows directly by writing the sphere integral
as \(\int_{-1}^1 e^{ikr t}A_\theta(t)\,dt\), where
\(A_\theta(t)\) is the azimuthal average of the smooth density
on the circle with \(e\cdot\theta=t\), using its angular measure.
The average extends smoothly to both endpoints, with
\(A_\theta(1)=2\pi h(\theta)\) and
\(A_\theta(-1)=2\pi h(-\theta)\). Two integrations by parts
give (R22) uniformly in \(\theta\). Apply the same procedure
to the differentiated integral with density \(ik t A_\theta(t)\)
to control its radial derivative, as required for the flux.
The outgoing angular coefficient of \(v_h\), in units \(2\pi/(ik)\),
is \([I+2i\eta F^{\rm bg}]h\); the incoming coefficient has norm
\(\|h\|_2\). The imaginary flux of the incoming/outgoing cross
terms is zero. Hence \(S^{\rm bg}=I+2i\eta F^{\rm bg}\) is
isometric. Angular differentiability of the load, (R11), and
(R6) give a smooth kernel for \(F^{\rm bg}\). It is compact on
angular \(L^2\). An identity plus a compact operator is Fredholm
of index zero; isometry then implies surjectivity and unitarity.
Density extends the identity from smooth densities to all \(L^2\).

For reciprocity, \(v_e,v_f\in W\) give
\(L_e(v_f)=a(v_e,v_f)=L_f(v_e)\).
Also \(L_e(p_f)=L_f(p_e)\): the \(T_k\) terms cancel by
bilinear symmetry and the remaining Wronskian is zero for
the two entire planes. Formula (R6) for \(v_f-p_f\) now yields
\[
 F^{\rm bg}(-e;f)=L_e(v_f-p_f)=F^{\rm bg}(-f;e).
 \tag{R23}
\]
This is exactly the reciprocal kernel, with no measured second
incidence assumed.

Finally integrate the second Green identity for \(z_a,\bar v_e\)
over \(B_r\setminus\overline B_j\), \(r>L\). Inner boundary
terms vanish by both zero traces. Equations (R14) and the real
moment conditions give
\[
 \int_{\partial B_r}
       (\partial_rz_a\,\bar v_e-z_a\partial_r\bar v_e)
 =-\sum_b Z_{ba}\int\phi_b\bar v_e
       -\sum_b\bar b_b(e)\int z_a\phi_b
 =-\bar b_a(e).
 \tag{R24}
\]
The plane contribution is \(-F_{z_a}(e)\) by (R6).
The outgoing/outgoing contribution is
\(2i\eta\int F_{z_a}\overline{F^{\rm bg}(\,\cdot\,;e)}\).
Therefore
\[
 (S^{\rm bg})^*C=\operatorname{Rev}C.
 \tag{R25}
\]
Every volume term in this identity was included before the moment
cancellations. This supplies the mixed background relation, not
just the diagonal energy law.

The modal load operator for a Herglotz density is \(C^tJ\), by
(R18). Taking far fields of the full physical solution proves
\[
 S_{B_j}=S^{\rm bg}+2i\eta CZ^{-1}C^tJ.
 \tag{R26}
\]
If \(D_c=\operatorname{Rev}C\), then
\(D_c^*=C^tJ\), \(S^{\rm bg}D_c=C\), and
\(D_c^*D_c=G\), the last equality using the reality of \(G\).
The bracket \(I+2i\eta D_cZ^{-1}D_c^*\) is unitary: use
\[
 Z^{-1}-Z^{-*}=2i\eta Z^{-1}GZ^{-*}
\]
in its product with its adjoint. Thus (R26) also passes the
complete operator normalization check.

**5. The actual outer source, finite-j phase rank, and exact matching.**

Return to the original direction \(d\). The known material-zero
field belongs to the same \(V_j\), by strict nesting. Let
\[
 \beta=M_j(u_D),\quad g=v_d-u_D+z\beta,\quad
 f=b(d)-Z\beta,\quad c=\alpha(d)-\beta .
 \tag{R27}
\]
Then \(M_j(g)=0\), so \(g\in W_j\). Its norm, and \(|\beta|\),
are bounded by the known-side \(H^1\) bound and (R12).
Testing (R10) with \(z_a\) and using (R13) and symmetry gives
\[
 \langle T_D,z_a\rangle
 =L_d(z_a)-a(u_D,z_a)=b_a(d)-(Z\beta)_a=f_a.
 \tag{R28}
\]
Thus \(f\) is this actual outer-wall source tested on these
actual lifts. It is not a freely chosen bounded vector.

For every \(\psi\in V_j\), subtract (R10) from the second
identity in (R13) and add the first with coefficient \(\beta\).
The result is
\[
 a(g,\psi)=\langle T_D,\psi\rangle-f^tM_j(\psi).
 \tag{R29}
\]
In particular \(g\) is precisely the full \(W_j\) solution
to \(T_D|_{W_j}\). The physical inner solution from Section 3
and exact matching yield
\[
 w=g+zc,\qquad Zc=f,\qquad Cc=-H,\qquad
 H=F^{\rm bg}(\,\cdot\,;d)-F_D(\,\cdot\,;d)+C\beta.
 \tag{R30}
\]
Here \(g\) is outgoing outside \(Q\), because the two incident
planes in \(v_d-u_D\) cancel. The far-field identity is an
identity of complete angular functions. Its right side is
bounded, but need not vanish.

There is an exact converse on this same geometry. If a vector
\(c\) satisfies the two equations in (R30), then
\(\alpha=c+\beta\) satisfies \(Z\alpha=b(d)\). Section 3
identifies \(v_d+z\alpha\) as the actual inner field. Its
scattered far field equals \(F_D\) by the second equation.
Thus this elimination is equivalent to matching once all the
actual definitions are imposed; it is not a geometric realization
theorem for abstract arrays.

The constants for \(\beta,f,g,H\) use only the known-side bound,
the fixed sphere, and (R12)--(R17). For example \(f\) is bounded
by (R28) in the ambient \(H^1\) dual, and \(H\) by the outgoing
trace of \(g\). This tracks both uniformity and the common domain.

We check that moment compression has not lost one physical
phase. Since \(M_j(w)=c\) and the basis is real, a relation
between \(\operatorname{Re}c,\operatorname{Im}c\) would give
a nontrivial real combination \(h\) of the two shell phases
with \(M_j(h)=0\). It would belong to \(W_j\). But Section 1
gives \(q(h,h)=K\|h\|_2^2\), while (R11) gives
\(q(h,h)\ge2K\|h\|_2^2\). Since \(K>0\), \(h=0\),
contrary to phase independence. Hence
\[
 m_j\ge2,\qquad
 \operatorname{rank}_{\mathbb R}
           [\operatorname{Re}c_j,\operatorname{Im}c_j]=2.
 \tag{R31}
\]
This uses an injectivity argument on the actual two-dimensional
real shell span; it does not provide a uniform phase angle,
uniform lower singular value, or independent limiting phases.

The three asserted mixed scalar identities also follow without
changing conjugation conventions:
\[
 f^tx=(Cx)(-d)-\beta^tZx,\qquad
 b^t\alpha=(F_D-F^{\rm bg})(-d),\qquad
 \operatorname{Im}(c^*f)=-\eta\|H\|_2^2.
 \tag{R32}
\]
For the first use (R18) and \(Z^t=Z\); for the second evaluate
the entire correction \(C\alpha=F_D-F^{\rm bg}\); for the
third apply (R19) to \(c\) and then \(Cc=-H\).

**6. The amplified residual and all ambient wall reactions.**

Combining (R29) with \(Zc=f\) gives, exactly for every finite \(j\),
\[
 t_j a(w_j/t_j,\psi)
 =a(g_j,\psi)+f_j^tM_j(\psi)=\langle T_{D_j},\psi\rangle
                      \quad(\psi\in V_j).
 \tag{R33}
\]
Let \(\psi_j\in V_j\) be bounded and weakly convergent in the
fixed \(H^1(Q)\) to \(\psi\). Strong convergence of the
cutoff source functionals proved in Section 1 gives
\[
 \langle T_{D_j},\psi_j\rangle-\langle T_0,\psi\rangle
 =\langle T_{D_j}-T_0,\psi_j\rangle
       +\langle T_0,\psi_j-\psi\rangle\longrightarrow0 .
 \tag{R34}
\]
There is no multiplication of an unspecified error by \(t_j\):
the left side of (R33) was first replaced by its exact finite-j
right side. No recovery rate, separate convergence of its two
modal/complementary terms, or nonzero restriction \(T_0|_{V_\mu}\)
is inferred. In particular a future limiting admissible domain
could annihilate the full nonzero ambient source.

Now apply \(L_k\) to the globally defined fields before taking
any limiting domain. Equations (R16), (R27) give
\[
 \begin{split}
 R_j^g&=R_j^{\rm bg}(d)+R_j\beta_j-T_{D_j},\\
 L_kg_j&=R_j^g+\Phi_j f_j,\\
 L_kw_j&=R_j^g+\Phi_j f_j+R_jc_j-\Phi_jZ_jc_j
             =R_j^g+R_jc_j .
 \end{split}
 \tag{R35}
\]
The support of \(R_j^g\) is contained in the two actual walls.
Its \(H^{-1}(Q^+)\) norm is uniformly bounded by (R17) and
the known source norm. In particular the \(-T_{D_j}\)
outer-wall contribution has survived. Dividing the final
identity by \(t_j\) proves
\[
 L_k(w_j/t_j)=R_j^g/t_j+R_j(c_j/t_j)
                              \quad\hbox{in }H^{-1}(Q^+).
 \tag{R36}
\]
This is an identity on every \(H_0^1(Q^+)\) test. It has no
capacitary energy-domain qualification. If \(t_j\to\infty\),
the first term tends to zero in the stated ambient dual norm;
the second term need not do so.

The distinction from radiation is also exact. With
\(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\), \(L_k\Phi_k=-\delta\).
For a compact source \(S\) the outgoing potential is
\(-\Phi_k*S\), so its FF4 far field is
\(-\langle S,e^{-ik\theta\cdot x}\rangle\).
Use this on the complete lift source in (R16) to obtain
\[
 C_{ja}(\theta)
 =-\langle R_{ja},e^{-ik\theta\cdot x}\rangle+
       \sum_b(Z_j)_{ba}\int_Q\phi_{jb}e^{-ik\theta\cdot x}.
 \tag{R37}
\]
The tests here are defined using a compact cutoff equal to
one near the source support. Thus \(C\) measures the wall
reaction minus the modal volume source, not the unweighted
wall reaction alone. The latter volume term is removed in
(R35) only by the actual equation \(Zc=f\).

On admissible tests in \(V_j\), the \(B_j\)-wall conormals
annihilate the zero inner trace; this follows alternatively
by testing (R13) with cutoff admissible functions in (R16).
Consequently \(\langle L_kw_j,\psi\rangle=-\langle T_D,\psi\rangle\)
there, consistent with the plus sign in (R33).
On an arbitrary fixed ambient test those conormals remain.
This proves the complete barrier-reaction assertion with
both test spaces kept distinct.

**7. All quantitative consequences in the diverging branch.**

Orthonormality and \(M_j(w_j)=c_j\) give
\(|c_j|\le t_j\). Equation (R30) and the independently bounded
lift operator and complement give
\[
 t_j\le C|c_j|+C.
 \tag{R38}
\]
For \(t_j\to\infty\), \(y_j=c_j/t_j\) therefore obeys
\(\liminf |y_j|>0\) and \(|y_j|\le1\).
No basis convergence is required, since each inequality is
within its own Euclidean space of dimension at most \(M\).
The exact equations and their bounds are
\[
 Z_jy_j=f_j/t_j,\qquad C_jy_j=-H_j/t_j,\qquad
 \|C_jy_j\|_2\le C/t_j,
\]
\[
 -\operatorname{Im}(y_j^*Z_jy_j)
          =\eta\|H_j\|_2^2/t_j^2.
 \tag{R39}
\]
Because \(\|C_j\|\) is uniformly bounded,
\(\|G_jy_j\|\le\|C_j\|\|C_jy_j\|\le C/t_j\).
From \(A_j=Z_j+i\eta G_j\) it follows that
\[
 \|A_jy_j\|\le C/t_j.
 \tag{R40}
\]
These estimates do not invert \(G_j\), \(C_j\), or \(Z_j\).
They give necessary conditions for a diverging physical
sequence, not the existence or exclusion of that sequence.
The bound for \(R_jy_j\) is only \(O(1)\) on ambient tests.
Neither (R39) nor (R40) controls that complete source by
its radiation alone.

**8. First diagnostic: an explicit two-phase full-channel model.**

This section tests only the channel inference stated in S.md.
It does not impose the spatial realizations in Sections 2--6.
Fix the original \(k,d\), and define two real even orthonormal
angular functions
\[
 h_1=(4\pi)^{-1/2},\qquad
 h_2=(5/(4\pi))^{1/2}P_2(d\cdot\theta),\qquad
 P_2(t)=(3t^2-1)/2.
\]
Let \(H:\mathbb C^2\to L^2(S^2)\) have these columns,
\(A_0=\operatorname{diag}(0,\eta)\),
\(M_0=A_0-i\eta I\), and, for \(\varepsilon>0\), set
\[
 C_\varepsilon=\varepsilon H,\quad
 Z_\varepsilon=\varepsilon^2M_0,\quad
 b_\varepsilon(e)=\varepsilon h(-e),\quad S^{\rm bg}=I.
 \tag{R41}
\]
Both entries of \(h(-d)\) are nonzero real numbers.
Direct substitution gives
\[
 -\operatorname{Im}_{H}Z_\varepsilon
 =\eta C_\varepsilon^*C_\varepsilon=\eta\varepsilon^2 I,
 \qquad (S^{\rm bg})^*C_\varepsilon
                        =\operatorname{Rev}C_\varepsilon.
\]
Here \(\operatorname{Im}_H Z=(Z-Z^*)/(2i)\).
The linked load is the evaluation of these same columns,
with coefficient-one plane input. The background is unitary
and reciprocal on the full angular space.

At the fixed direction \(d\),
\[
 \alpha_\varepsilon=\varepsilon^{-1}M_0^{-1}h(-d),\qquad
 C_\varepsilon\alpha_\varepsilon
                  =HM_0^{-1}h(-d).
 \tag{R42}
\]
The two coefficients are
\(i h_1(-d)/(\eta\varepsilon)\) and
\((1+i)h_2(-d)/(2\eta\varepsilon)\).
Their real and imaginary vectors are independent and their
norm is a positive constant times \(\varepsilon^{-1}\).
Nevertheless the full scattering operator is the fixed
\[
 S_*=I+2i\eta HM_0^{-1}H^*.
 \tag{R43}
\]
Its eigenvalues on these two channels are \(-1,i\), and it
is the identity on their entire infinite-dimensional
orthogonal complement. Thus it is unitary. Its far-field
kernel is reciprocal because the two columns are real and
even and \(M_0\) is diagonal. The complete background
difference from this target at the measured plane is
\(-HM_0^{-1}h(-d)\); the correction in (R42) cancels it.
The correction itself does not have zero radiation.

One can add an infinite real reference block with eigenvalues
\(2K+n\), \(n\ge1\), and shifted physical real part \(K+n\).
On the two displayed modes take reference eigenvalues
\(K+\varepsilon^2(A_0)_{aa}\). For all sufficiently small
\(\varepsilon\) these are positive and at most \(2K\);
all complementary eigenvalues exceed \(2K\), and their
shifted real part is at least half their reference value.
Thus even this full abstract spectral separation and positive
infinite complement are compatible with the example. It is
not the reference form on an actual \(V_B\).

For completeness the finite harmonic radiation fields have
actual outgoing Helmholtz representatives outside \(Q\).
For FF4 coefficient \(f_{\ell m}\), the representative is
\[
 \frac{k\,i^{\ell+1}}{4\pi}
       f_{\ell m}h_\ell^{(1)}(kr)Y_{\ell m}(\theta).
 \tag{R44}
\]
Its leading coefficient is
\(f_{\ell m}e^{ikr}/(4\pi r)\), since
\(h_\ell^{(1)}(kr)\sim(-i)^{\ell+1}e^{ikr}/(kr)\).
Finite sums therefore supply the fields and their entire
exterior Cauchy data. The target equality is exact there
for every \(\varepsilon\). No complete Dirichlet walls,
actual spatial moments, or actual outer-wall loading have
been constructed.

**9. Second diagnostic: any fixed physical known-side target.**

Let \(D_*\) be any fixed legal known obstacle as in S.md,
inside the enclosing sphere, with its actual full angular
scattering operator \(S_*=I+2i\eta F_*\). Smoothness of its
kernel follows by applying Sections 2--3 to this single fixed
obstacle, independently of any matching assumption: its
finite matrix is invertible, and its fixed inverse together
with the complementary inverse controls every angular
derivative of the plane response. Unitarity follows
from the incoming/outgoing flux computation of Section 4
with zero fluid volume source; reciprocity follows from
the bilinear Green identity for the two actual total
fields, whose entire wall traces vanish. These statements
use the full physical operator as an auxiliary mathematical
object, not extra measured incident columns.

Write \(\mathcal R=\operatorname{Rev}=J\circ\)complex conjugation.
Kernel reciprocity gives
\[
 \mathcal R S_*\mathcal R=S_*^* .
 \tag{R45}
\]
The conjugation of \(i\) in this relation matters. For the
far-field term it reads \(J\overline{F_*}J=F_*^*\).
Consequently \(\mathcal K=S_*\mathcal R\) is antiunitary
and \(\mathcal K^2=I\). Its fixed space is a real Hilbert
space: the inner product of two fixed vectors equals its
complex conjugate. Every vector \(f\) splits as
\[
 f=f_++if_-,\quad
 f_+=(f+\mathcal Kf)/2,\qquad
 f_-=(f-\mathcal Kf)/(2i),
 \tag{R46}
\]
where both summands are fixed.

We must choose two smooth fixed vectors with independent
complex values at \(s=-d\), and must preserve outgoing
realizability. Smoothness alone would not suffice for the
latter. We now verify both requirements.

Start with finite spherical harmonic functions \(f\).
Both \(f\) and \(\mathcal Rf\) have the finite outgoing
representatives (R44), while
\[
 \mathcal Kf=\mathcal Rf+(S_*-I)\mathcal Rf
            =\mathcal Rf+2i\eta F_*(\mathcal Rf).
 \tag{R47}
\]
The second term is the far field of \(2i\eta\) times the
actual scattered Herglotz response of the fixed obstacle.
It has an outgoing \(H^1\) representative outside \(Q\).
Thus both fixed parts (R46) are smooth far fields with
such representatives.

Antipodal conjugation also preserves this realizability
class. In a real spherical harmonic basis it replaces a
far-field coefficient \(f_{\ell m}\) by
\((-1)^\ell\bar f_{\ell m}\). The outgoing expansion (R44)
has the same coefficient magnitudes after this replacement.
All annular \(H^1\) sums, radial derivative sums and sphere
Sobolev trace sums are diagonal in these real harmonics.
They therefore remain finite at exactly the same enclosing
radius. Finite real combinations and real orthogonalization
preserve the class as well. This checks the needed operations
without claiming that arbitrary smooth angular functions
have outgoing extensions at a prescribed radius.

Suppose, for contradiction, that values at \(s\) of all fixed
parts obtained from finite harmonic \(f\) lie in a single real
line \(\zeta\mathbb R\), \(|\zeta|=1\); a zero image can also
be placed in such a line. From (R46) we then have
\[
 (\mathcal Kf)(s)=\zeta^2\overline{f(s)}
                    \quad\hbox{for every finite harmonic }f.
 \tag{R48}
\]
Finite harmonic approximation converges in \(C^\infty\) for
any smooth function. The point evaluation of \(\mathcal Rf\)
is continuous in this topology, and evaluation of
\((S_*-I)\mathcal Rf\) is bounded by a constant times
\(\|f\|_2\), since its kernel row is smooth and hence in
\(L^2\). Therefore (R48) extends to every smooth \(f\).

Choose smooth bumps \(f_n\) near \(-s\), with
\(f_n(-s)=1\), \(f_n(s)=0\), and \(\|f_n\|_2\to0\).
This is possible because \(s\ne-s\) on \(S^2\).
The left side of (R48) is
\[
 \overline{f_n(-s)}+((S_*-I)\mathcal Rf_n)(s)\longrightarrow1,
\]
while its right side is zero. This contradiction proves
that two fixed parts have real-linearly independent values
at \(s\). This argument uses actual smooth test functions,
not evaluation of \(L^2\) equivalence classes, and it
requires neither the bump functions nor all smooth
functions to be outgoing-realizable.

Choose two such fixed parts and apply real Gram--Schmidt.
Their Hilbert inner product is real, so the resulting
orthonormal \(h_1,h_2\) remain fixed by \(\mathcal K\).
Their evaluations remain independent: Gram--Schmidt
acts by an invertible real triangular two-by-two matrix.
They retain smoothness and outgoing realizability by
(R47) and finite linear combination. With \(H\) their
column map and \(D_c=\mathcal RH\) columnwise,
\[
 H^*H=D_c^*D_c=I,\qquad S_*D_c=H,\qquad
 D_c^*=H^tJ,\qquad
 \operatorname{Im}(\overline{h_1(s)}h_2(s))\ne0.
 \tag{R49}
\]

Choose any real \(a_1,a_2\) and put
\[
 \rho_a=(a_a^2+\eta^2)^{1/2},\quad
 \tau_a=(a_a-i\eta)/\rho_a,\quad
 \mathcal T=\operatorname{diag}(\tau_1,\tau_2),\quad
 M=\operatorname{diag}(a_1-i\eta,a_2-i\eta).
\]
Define
\[
 C_\varepsilon=\varepsilon H\mathcal T,\qquad
 Z_\varepsilon=\varepsilon^2M,\qquad
 S^{\rm bg}=S_*+H(\mathcal T^2-I)D_c^*.
 \tag{R50}
\]
This background is fixed as \(\varepsilon\) varies.
Using \(S_*D_c=H\), rewrite it as
\[
 S^{\rm bg}=S_*\{I+D_c(\mathcal T^2-I)D_c^*\}.
\]
The bracket multiplies the two orthonormal incoming
channels by unit phases \(\tau_a^2\) and is the identity
on their full orthogonal complement. Hence the background
is unitary on all angular \(L^2\).
The added kernel is
\(\sum_a(\tau_a^2-1)h_a(\theta)h_a(-e)\); it is invariant
under \((\theta,e)\mapsto(-e,-\theta)\), so reciprocity
is preserved.

On these same channels,
\[
 (S^{\rm bg})^*C_\varepsilon
   =\varepsilon D_c\overline{\mathcal T}
   =\mathcal R C_\varepsilon,\qquad
 -\operatorname{Im}_{H}Z_\varepsilon
   =\eta\varepsilon^2I=\eta C_\varepsilon^*C_\varepsilon.
 \tag{R51}
\]
The original-plane load is prescribed by the columns:
\[
 b_{\varepsilon,a}(e)=\varepsilon\tau_a h_a(-e),\qquad
 \alpha_{\varepsilon,a}(d)
       =\varepsilon^{-1}h_a(-d)/\rho_a.
 \tag{R52}
\]
Thus the coefficient norm diverges as \(\varepsilon^{-1}\).
Its two real phase vectors are independent by (R49),
since the real diagonal scaling \(1/\rho_a\) is invertible.
There is no separately selected complex load or damping.

The cancellation of the entire target operator, including
its unchanged infinite-dimensional remainder, follows from
the scalar identities
\[
 \frac{\tau_a^2}{a_a-i\eta}=\frac1{a_a+i\eta},\qquad
 \tau_a^2-1=-\frac{2i\eta}{a_a+i\eta}.
\]
In fact \(C_\varepsilon^tJ=\varepsilon\mathcal T D_c^*\),
and hence
\[
 S^{\rm bg}
   +2i\eta C_\varepsilon Z_\varepsilon^{-1}C_\varepsilon^tJ
 =S_*+H[\mathcal T^2-I+2i\eta\mathcal TM^{-1}\mathcal T]D_c^*
 =S_* .
 \tag{R53}
\]
The added background far fields are finite linear combinations
of the outgoing-realizable \(h_a\); the target term is the
actual physical scattered field. Thus both the background
and the lifted columns have Helmholtz representatives
outside \(Q\). Equation (R53), or its smooth kernel identity
at \(e=d\), proves exact equality of the resulting total
field to the known target outside \(Q\), with both Cauchy
traces. The sum consequently has the known target's
continuation wherever that total field exists. This does
not provide common-domain continuations of the separate
background and columns.

As in Section 8, a positive abstract full complementary
block can be attached. With reference modal values
\(K+\varepsilon^2a_a\), take \(\varepsilon\) sufficiently
small that they are positive and at most \(2K\).
This is a Hilbert-space construction, not a construction
of the original Dirichlet fluid, its real q eigenvectors,
or its two complete zero walls.

**10. What the complete reconstruction proves and leaves open.**

Sections 1--7 establish every actual-domain assertion in
S.md from (S1), including the whole spectral window, all
source terms, the original plane load, mixed background,
finite-j phase rank and every ambient test in (S14).
Sections 8--9 establish exactly the stated abstract
limitation with realizable exterior fields.

The latter diagnostic does not satisfy all the hypotheses
of the actual-domain reduction. It supplies no legal
\(B_\varepsilon\), no actual \(V_{B_\varepsilon}\), no
reference eigenfunctions from its real q form, and no
moment-normalized zero-wall fields solving (R14).
In particular it does not place the actual known
material-zero \(u_D\) into that same space and compute
\(\beta=M(u_D)\), \(f=\langle T_D,z\rangle\), or the
unique complementary \(g\) from its wall source.
Nor does it produce the complete conormals in (R35)
or an actual compactly supported shell field with
both complete zero walls.

It follows that the diagnostic refutes a response estimate
derived only from its displayed channel identities,
even with a prescribed physical target. It does not refute
an estimate using these additional same-domain source
conditions. No absolute response bound, off-core source
budget, exclusion of a matched sequence, or general CB
uniqueness follows here. The true equation for the
correction remains \(Cc=-H\), not \(Cc=0\).

A separately established uniform bound for the actual
joint solution \(c_j\) would give
\(\|w_j\|_{H^1}\le C(1+|c_j|)\) from (R12),(R30) and
exclude the diverging alternative. It would still leave
the bounded-response source issue. The present proof
does not supply that new input, and no inverse leakage
has been renamed as an independent source constant.

For completeness, the explicit statement of the diagnostic's
sequence-space block uses the form domain
\(\{(x,v)\in\mathbb C^2\oplus\ell^2(\mathbb N):
\sum_n(2K+n)|v_n|^2<\infty\}\).
On its complementary summand,
\[
 \operatorname{Re}a_{\rm comp}(v,\bar v)
   =\sum_n(K+n)|v_n|^2
   \ge\tfrac12\sum_n(2K+n)|v_n|^2.
\]
The bounded inverse from the reference-energy dual to that space
has norm at most two by exactly this inequality. This is the full
infinite block, not a finite truncation. The positive retained
reference values are \(K+\varepsilon^2 a_a\); for each fixed pair
of real \(a_a\), take \(\varepsilon\) small enough that they lie
in \((0,2K]\). No physical Dirichlet geometry is assigned to this
abstract reference form.

The observation class \(Y_L\) in the statement is paid by (R44),
(R47), and their finite linear combinations. Finite harmonic fields
are smooth near the closed exterior of \(Q\). The scattered
Herglotz responses of \(D_*\), whose closure lies strictly inside
\(Q\), are smooth in a full neighborhood of \(S_L\) and have
finite \(H^1\) norm in \(B_{2L}\setminus\overline Q\).
The coefficient-magnitude argument after (R47) preserves this
annular \(H^1\) class under \(\operatorname{Rev}\).
For a solution with \(L_kz=0\) in that annulus, its Dirichlet
trace is in \(H^{1/2}(S_L)\), and its weak radial conormal trace
is in \(H^{-1/2}(S_L)\): integration by parts against an
\(H^1\) extension of a sphere trace defines the latter functional,
bounded by \(\|z\|_{H^1}\). A cutoff near the other annular
boundary makes this definition independent of the chosen extension.
These same arguments apply on every larger fixed sphere. Equal
FF4 fields in (R53) are equal outgoing solutions by their complete
sphere expansions, so both weak Cauchy traces agree exactly.
There is no claimed analytic-wall norm or positive complex-width
estimate requiring a further propagation margin.


## Source and scope ledger

# Source, scope and whole-submission ledger

execution_backend: PHAROS. Worker stage11r2b. UTC 2026-10-22.
This is the single whole native review authorized by the current TASK.md.
No author or independent-reading judgment is treated as acceptance.

The complete current TASK was read first. The current top of the named
expert_guidance/GUIDANCE.md and the complete fixed PROBLEM.md were read.
The current assignment overrides the older gate allocation in the guidance
top: C1 has returned and this worker owns the exclusive next slot.
No private memory, including this worker's, was read or written.
The query-memory and verify-proof skills were read at their provided paths.

## Preserved source versions and actual reading

sources/independent/ is an unchanged copy of the entire previous public
round_a30_independent_20261022 packet. Its frozen/ directory contains
the unchanged complete author version, copied in that earlier round.
This round used the copies already in this worker's own public directory,
not another worker's private files.

- Original author S: 261 lines, read completely; SHA256
  1941137616ac5bfbf7eb96cd4ff1919544ac59e9bf595c8bd2576235340e1089.
- Original author P: all 621 lines, freshly read as 1--230,
  231--450, 451--650; SHA256
  ea1889b46bfdd0a96984b030881f6f1068b2e2cd3627172adebe778b64e1f372.
- Full independent P: all 957 lines, freshly read consecutively as
  1--250, 251--520, 521--760, 761--1000; SHA256
  7fa02ac8fc9b98ee5d90179d6688362178635c62cf01557cda2377cd1079f326.
- Previous independent RESULT, SOURCE_SCOPE and CHANGE_MAP were read.
  Their older statements about no gate remain unchanged as source history;
  they do not govern this round's new explicit authorization.
- The author SELF_AUDIT was inspected as advice. Its claims have been
  checked against both full proofs; it is not a predecessor.
- Fresh native gm_get of author 406a122bd52a9ad9 returned the complete
  60,801-character evidence, status unverified, fact_id null.
- Fresh native gm_get of independent 26ed224222744be2 returned complete
  71,555-character evidence, status unverified, fact_id null.
  Both whole native envelopes are preserved in native/. Their file-body
  bindings are checked in audit/SOURCE_BINDING.json.

The author and independent versions remain byte-identical in sources/.
S.md and P.md at the top of this new packet are separately assembled
submission versions, not silently substituted into either source.

## Accepted inputs and actual invocation

Native fact_search preceded the proof audit. It returned related facts,
not an accepted copy of this whole finite-window/source theorem.
The exact search result is preserved in native/fact_search.json;
unrelated full statements were not adopted.

ccec61f8b1a236b2: complete 14,346-character native statement read.
This is the sole declared predecessor. The proof applies only its
strict nested original-field identification, with D_-=B_j and D_+=D_j.
The fixed k,d, coefficient-one plane, all CB conditions, full complex
FF4 equality and strict nesting are exactly those in S1.
No later real-control, rank, adjoint or boundary-derivative conclusion
of that fact carries this proof. The elementary entrance derivation is
also retained internally for the source-sign and shell restrictions.

f0504a2b98a31670: complete 21,064-character native statement read,
including a second consecutive two-part read after combined output
truncated. It is contextual, not a declared predecessor. Its parts
0/2/4 only describe actual response/nesting neighborhoods at their
own reference hypotheses; arbitrary A is not certified to satisfy
(W) or C0--C4. The new statement assumes every clause of S1 rather
than deriving it from this fact. Its contextual reference was removed
from the mathematical statement to avoid suggesting an additional
application. No accepted strong-analytic neighborhood is enlarged.

The original author GM, the independent reconstruction GM, all old
review judgments, a29, n27, and the U2 spatial-multiplier card are not
predecessors. No separate C1 source theorem or repair is imported.

## External sources and foundations

No published-paper theorem is invoked as a carrying black box.
external_refs is therefore empty; no theorem-search credit or invented
bibliographic dependence is claimed. The fixed-sphere Hankel formula,
positive coefficient recurrence, FF4 normalization, source equations,
Gram, mixed reciprocity, prescribed-target construction and all matrix
estimates are derived within P.md. The Herglotz asymptotic is further
expanded by an explicit one-dimensional integration-by-parts argument.
The foundational tools are the fixed smooth-ball Sobolev trace and
compact embedding theorems, Hilbert-space Riesz representation,
compact self-adjoint spectral theorem/min-max, coercive-form theorem,
Fredholm alternative for identity plus compact, and local analytic
unique continuation for constant-coefficient Helmholtz solutions.

## Scope corrections and precision added to the submission

Every original S1 hypothesis and every S2--S15 conclusion is retained.
The statement now explicitly defines the original physical fields,
complete CB geometry, all Sobolev/source spaces, plane and matrix maps,
Euclidean coefficient norm, induced operator norms, test conventions,
and the sole predecessor's exact use. It no longer contains the obsolete
author-era no-gate header or prose instructions about ending that round.

Both diagnostics are now completely stated by formula, including
the prescribed-target phase construction, full angular operator equality,
both independent real phases, and the positive infinite sequence-space
complement. Their exterior realization class Y_L and exact Cauchy
trace spaces H^(1/2) x H^(-1/2) on the enclosing sphere are explicit.
The fixed physical target is strictly inside its enclosing sphere.
No analytic-wall norm, complex observation width, or interior
continuation of separate diagnostic fields is promised.
All seven missing actual-domain/source requirements are listed in S.

The new P is the complete independent reconstruction with its obsolete
status framing removed and these specification details proved explicitly.
Its R1--R53 mathematical derivation remains intact. No carrying source
has been replaced by a citation to an unverified result. The complete
original author and independent proofs are separately frozen.

No inner-response bound, off-core source estimate, bounded-response
exclusion, general N/X/CB/SC theorem, or physical counterpair is claimed.
The fixed target diagnostic refutes channel-only inference. It does
not provide a legal inner wall, the actual source load f=<T_D,z>,
the same-domain beta/g, or the full two-wall realization.

## Gate and operations

Exactly one fact_submit call is authorized. There will be no retry or
post-verdict repair/successor task in this round. The full request, S/P,
hashes, call start time and cell receipt, actual native run/session/log,
native final verdict, returned statement binding, and (if accepted)
native fact readback will be preserved. Embedded-heading truncation in
fact_get, if observed, will be recorded as display behavior; no graph edit
or duplicate submission will be used.

The current exclusive TASK, C1's full native terminal wrong verdict
d19223a115891ee3, and its native slot-release direction
602aa20c6ffd8ad1 establish release of the prior run. A project-filtered
process census found no verifier-run process. A worker CLI
pharos verify status query was rejected as role-restricted; it was not
bypassed by changing directory. pharos usage showed the service as ours,
which is not treated as evidence of a running review.

Writes are confined to this public packet, native GM APIs, and the
mandatory timestamped worker_report/stage11r2b report. No root control,
fact/GM backing store, private memory, other project, C158, Goal, actor,
model/account, or external message/publication is changed. No mathematical
computation was needed. String comparisons and SHA256 hashing below are
provenance checks, not numerical mathematical evidence.
