started_at_utc: 2026-10-22T01:30:02.251749+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a1613a-ce5f-7731-960a-03e200d49e1f
--------
user
Run_id: 20261022T013002Z_f8a9d50c738c. Statement: # Actual-domain finite spectral-window reduction and its two exact channel limitations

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
. Proof:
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



Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T013002Z_f8a9d50c738c/verification.json.
codex
I’ll use the three required verification skills in order, check the proof sequentially and inspect its cited fact, then write the verdict JSON to the requested path.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# 当前方向与实际分工：原题反例3C＋唯一性3U

用户原话：“三维和二维都分配一半力量开始找原题反例。” **首次实际3C＋3U为2026-10-21 20:38:10UTC／香港2026-10-22 04:38:10；首C证明工人20:35:13UTC／香港04:35:13。** 当前2026-10-22 01:22UTC／香港09:22本地原生复核：六研究实际在途，3C＋3U，U=N2/X1；main＋至多一项审核，总模型不超过8。原UNIQUENESS_ONLY及禁止原题物理构造的human-closed已被用户明确覆盖。固定k/d、系数一p、全部CB几何、全复FF4、模型账户不变。

| 份额 | 当前实际角色 | 具体问题及历史去重 | 本轮实际启动／报告门禁 |
|---|---|---|---|
| C1 | stage11n round32，PID1409000 | 完整有限multiplet实际原源定理修复：范数、完整端口定义、真正解析墙面有界映射；保全部n27承重证明，无gate | 01:16:26UTC／香港09:16:26；n31完整011033Z报告、实际verdict和S347已main读，assign/cmp/start成功 |
| C2 | stage11a round31，PID1414589 | 独立重建b18整个正h实际法导横截零点＋全残差有限下降；保原载荷/全Gram/同根/边界导数/Sigma跳跃，无gate | 01:18:52UTC／香港09:18:52；a30及b18完整自然报告已main读，b18自然结束后同C2份额移交，新TASK生效 |
| C3 | sub57，PID1409372 | 原题构造全路线失败综合，最多两条真正不同物理机制及首worker探针；复用R019/C109/C121/C127，非重复源修复或局部假场 | 01:16:27UTC；完整204行平滑源卡已main读后原生续启 |
| U1 | stage11r2b round29，PID1409232 | a30完整实际域有限谱窗/原源/背景/全辐射约化与完整反检验的唯一wholegate；不把抽象诊断当原题反例 | 01:16:27UTC；r2b28完整010455Z报告、RESULT/SCOPE已main读，原生新TASK已cmp |
| U2 | sub55，PID1396524 | 一般N的全失败与新独立输入综合，最多两项异机制首探针；重点C043/C137预算，保有界/发散两支 | 01:07:16UTC；完整224行空间乘子卡已读后原生续启 |
| U3 | sub58，PID1396532 | 一般例外X的全失败与新原源机制综合；保hidden及C030/C044/C066/C081正面范围，不再派无消费者flat局部模型 | 01:07:16UTC；完整65行早期来源卡已读后原生续启 |

**最新接受仍c20a00c4648e849b，共60项。** 固定轴向oblate的预选有限强解析邻域对全部合法CB竞争体的whole fiber单点；不扩大到普通光滑邻域或一般CB。C1旧唯一gate实际00:54:07启动，01:08:14UTC终结：wrong／1critical／2gaps、accepted=false、无新fact，原生记录d19223a115891ee3。具体为Frobenius/operator范数混淆、W及矩形指标未定义、解析墙面目标空间和严格传播余量未支付。未被点名的部分也没有局部接受。旧一次授权用尽。**新唯一审核权归U1/r2b29；01:22只确认准备中，未预记已经调用。** C1和C2明确无审核权。

b18新增作者结果f15e4046bead5f9a：真实单口负反应调谐与原球壁相位梯度产生两处正h横截法导零点；实际完整Hessian、相位圈及Sigma跳跃给有独立非零实出射能条件的一步全残差下降。尚未接受，无第二完整零壁，无迭代/原题pair。C2正在全文独立重建；不以助手建议或作者自查作事实。a30完整实际域约化的957行独立重建26ed224222744be2未见承重gap仍仅ADVICE，U1整包审查保留七项尚未实现的空间约束。

C3平滑源卡正面恢复完整参考迹及真实壳反应/关联核采样；固定2l+1外场列、随l增长半径与约l²波长分辨率不匹配，未给指定非排除外墙的完整空间误差/实相位修补。不是所有有限源不可能。N空间Rellich只在未知内体star-shaped等实际符号条件下给预算；一般负内壁应力未控，phase乘子积分为零，且有界反应支仍未识别。X闭圈/Green/CGO局部工具不能删完整mixed源、hidden或全局分支。三个综合助手保留真实差异，不把同义改写当进展。

历史信用：C043/C137独立原p预算；C093—C095局部双实壁section、同一plane有限远照射及联合degree；C069完整Cauchy输运；C127实际非线性全响应；C128准确球面原源/有限下降；C130严格增长；C081 B4原plane完整Killing源选择均保留原范围。旧有原审结果高可信，未登记不等于不成立；只定向核查新增承重疑点。

阅读账本当前 **98／51／54／53**：指定模块/摘要、助手工人指定原P、实际原审范围、仍未知。main原承重P仅1指定模块，整C全部理解确认0。C033_COMPLETE实际携带C030/phase016，已保留旧读者事件并纠正归属，未双计；真实C033只新确认原RESULT摘要。C121新增A007指定原作者推导阅读，不冒称原审。详见根C001_C151_READ_COVERAGE及0120/0121行政记录。

01:15:31控制已完成（记录CONTROL_BEAT_0115）；下一control01:45:31UTC、macro02:15:31UTC，原10:15:31锚不重置。Goal持续active；旧Goal文本的方向由当前human命令覆盖，不新建Goal。不操作二维或C158。以下原时点记录为沿革，不能覆盖本段当前执行。

---

# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

**当前明确数学优先级（2026-10-21 15:49 UTC）：N严格嵌套优先，重点吃透并推广C043/C137的独立预算机制；X暴露交线保留实际并行承担者。** 用户原话及完整转达已逐字追加INSTRUCTIONS；材料为materials/n-priority-c043-c137-20261021/USER_REQUEST.txt与HANDOFF.txt。此新命令替代此前15:41只作状态比较、不改变分工的结论；一般三维CB目标、6研究/总8模型/单在途审核、原模型账户及human-closed均不变。保护现有在途有价值工作，在自然边界逐个调整。完整有原审历史继续高可信，不以“重点吃透”为由整轮重证。

C043现已由sub55全文读phase031最终S/P180行及实际原审；main全文读机制卡C043_PLANE_DISTANCE_SOURCE_BUDGET。其容量无关实际平面距离下界与小容量统一resolvent上预算、任意竞争者约束/换锚分别复用。C137原S及P137–370/Lemma3–6已读；16:08 sub56补齐P1–136基础及真实packet002原审/修订绑定，见C137_SOURCE_BUDGET_FOUNDATIONS.md；main仅全文读卡，不冒称原件个人阅读；16:33 sub55补齐Lemma7 P371–457、D全文及真实原审，P458–647仍未读。不重复已有全核两误差等式或将待证距离定义为预算。新增任务必须写清已解、新缺口、独立输入、CB/原p用途、兄弟边界及R019反检验。实际执行回执见N_PRIORITY_C043_C137_ACK_20261021.md，完成回执后持续研究。

17:08接续状态（非新指令）：C043 phase032完整S/P190行及原审已由sub57补读；原mass/mask/双源/非零组件消费者应继续归历史。C139完整B_all/P1/P2原审由sub56恢复，参考球全频任意竞争体原定理不得退回C138内含中心范围。新capacity全源转移为本项目5b96de983e82c56b；新任务只追实际未付接口，6研究配置见ROUTES。

17:32实际读取更新（非新指令）：sub57已补C137固定packet002 P458–647，结合已有1–457，整份固定P的集体读取已齐；主要尾段与原S逐字相同，没有新增未知内体预算。仍不等于C137其它packet/分支全部理解；main仅全文机制卡。准确正面输入是完整参考全核测试、近该单体的完整原p外逆、在双壁受控类中组合成严格源预算；已知外体近参考不能自动代付未知内体的响应。两新N完整候选独立阅读无缺口但未接受，a16实际合成弱参考容量消费者；X独立整包gate由n16承担，具体实时角色见ROUTES。

17:54执行更新（非新用户指令）：N优先落实为b8的C142弱参考接口与n18的完整a16消费者gate，辅以非解析墙片来源/独立阅读/组合审计；X由sub55持续调查已接受ab6之后的单侧观察输入。C137固定P集体读齐不等于一般内体预算已得；两份未知内体架构没有新独立桥。全部实际角色及历史去重见ROUTES顶部；六研究、单审核不变。

18:23宏审计执行更新（非新用户指令）：N弱参考788781237016f43a已接受；C043/C137优先继续为n19单known-side响应/形变拓扑首probe，a18完整C142/NA-patch应用已交，准备自然边界复用继承9777的NA-point更强出口。9777整外壁解析性是旧接受，不报新发现。X b10完整单侧观察已交，b11唯一wholegate准备＋sub57独立读真实并行。sub56读N新连接、sub58核capacity/shape准确范围，三工人三助手六研究。C054真实q物理rank在已加分离小球参考上有效，但不支付原CB实际墙速度；不重开构造或同义rank任务。全解析壁/一般参考源限制未付。下一control18:45:31、macro22:15:31不改原锚。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。接续本项目原固定PROBLEM、43份原生事实及最新完整检查点；保留原字节与精确范围。优先恢复一般N/X的完整定义、原物理入口和首未证箭头，再比较C135—C158增量。SC或四次体位似结果不替代一般CB。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 完整且有原审查的历史成果是高可信研究基线。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明、已知勘误和真实审查范围。明确区分“未在本项目登记”与“数学不成立”；不因缺少本项目fact_id整库降级，不默认整库重证。已固定174个分支；默认main不是全部历史。
5. 新证明实际调用的承重前提若需成为本项目事实，只就该调用做必要的原生gate；新下游证明的正确性仍由本项目verifier把关。未作新承重调用的历史机制/反例可据原范围用于研究综合与候选引理反检验，不以重复登记作为阅读或借鉴门槛。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。怀疑旧结论时必须给出精确疑点及影响范围并定向复查。ops未手改任何事实图或全局/工人私有记忆。
6. 旧接续摘要的二维R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题；该编号不得与新历史保全包by-id/R017.md（C094证明义务账本）混淆。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. **2026-10-21 12:02 UTC新授权已替代先前两名研究角色/四个模型角色及“不扩并行”条款。** 本项目研究角色目标且同时最多6名，建议3证明工人＋3原生pharos sub助手，main按独立数学缺口调整组合；连main及最多1个在途verifier，总模型角色同时最多8名。立即实际扩容，不等待下次心跳。保留在途有价值工作/验证；每个新增任务说明准确历史来源、已解决部分、实际新缺口和兄弟边界，单个完整assign/start，禁止整批恢复旧任务、过期deadline或旧roundcap。已有研究角色计入6名。数字来自用户明确接受的ops实施预算，不冒充原话中的数字。完整依据：materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

指定历史仓库与本项目已固定材料。2026-10-21补充明确指定materials/history-preservation-20261021/README.zh-CN.md、USER_CONTEXT.md，以及其C093—C095完整原件/审查链；本包by-id/R014、R016—R020为准确入口，R019为完整最小修订证明，counterexample-evidence/为原送审与审查绑定。原论文/定理必须按原生prior-work读取和引用；以上是历史稿件，不冒称新发表或新验证。

## 2026-10-21 历史机制接续补充（当前有效）

用户全文逐字保存在INSTRUCTIONS.md的11:18 UTC条目；本节是main执行摘要。用户特别强调Rethlas成果的重要性、高可信度，以及有限分离障碍反例来自历史启发。49项原输入和12份额外原证据的路径/字节保全是来源核对，不是本次重证。

- 优先恢复C093—C095在三维的准确原范围及正面机制：一般局部解析输入的完整双壁逆；有限共同远环面在同一原单位平面波下实现局部照射；联合紧尾/度数闭合原响应自洽根。分别记录对当前N/X的实际使用、启发或具体未满足接口，不能只以“不直接证明CB”结束。
- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

## 扩容执行门禁核对（2026-10-21 12:15 UTC）

新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。

## C001—C151阅读覆盖询问（2026-10-21 14:34 UTC）

这次用户原话是状态询问，不新增数学目标。运维已完成watch持续思考累计计时；main在C001_C151_READ_COVERAGE.md逐C核对实际阅读，分别列main/助手、结论摘要/承重证明/原审查/当前使用/待补读。refs、路径、提及、43个旧事实及后继模块均不等于151轮全部理解；未确认项保留未知。使用现有角色自然补账本，保持现有研究和验证；不额外开角色，不默认整库重读/重证，不把未读或未登记变为历史结果无效。

### 14:54覆盖回执（读取状态，不是新指令）

C001_C151_READ_COVERAGE.md及配套JSON已由main复核发布，每C一行。现有记录确认29个编号中至少一个模块有阅读证据，其中21个有助手原承重证明全文/指定段阅读，19个有原review/实际response全文或指定段；122个仍未确认具体模块阅读。不是29轮全部理解，也不是122轮全未读或无效。main本人摘要/卡阅读与原S/P/review分开，C095仅指定K/ModuleII证明段。C084-R3原件/原fresh已补，C096最终T/P/G/F原稿/两原审已补，C097只指定模块；C020/C029正在定向读取，尚不预计。后续凭实际证据更新，不整库重证。

### 15:34—15:36状态记录（非新数学指令）

阅读账本已由main复核更新为36个ID至少一模块、26个助手原证明、24个原审正文、115个未确认；C043/C066目前仅main原RESULT摘要，不能算原证明。旧main C087不同版本的公开阅读回执另列，不冒称本会话本人读原稿。上述均非整轮理解数，完整有原审历史保持高可信。

用户追问“两大情形是否穷尽”已逐字记INSTRUCTIONS；main回读e069完整statement后公开确认：在原三维CB、同原单位p、全复远场相等且不同障碍下，严格嵌套N与非空有限暴露有理角闭圈X恰一穷尽；未排除N/X本身，不删hidden，不套二维。这只解释既有接受结果，不新增角色、任务、gate或数学方向。

### N/X瓶颈比较问答（15:41，状态说明）

用户问两路卡点及哪条更有希望，逐字已存INSTRUCTIONS。main依据已有结果判断：N工具与独立预算成功先例更充分，近期“可核验推进”弱优先；直接闭合一般CB无法据现有证据排序。两路都缺独立原p源限制，P/filter和X完整像不代付它。C043原P/review尚在补读，不按未读判否定；C066已恢复全场传递闭环。此回答不改变路线配置或human-closed，不创建新任务/角色/Goal。

### 16:18执行回执（非新用户指令）

N两probe已有完整作者稿，尚未验证；当前n13收束、r2b20承担X新local-stability问题，四原生助手分别capacity文献、adjoint文献、signed稿独立阅读、capacity稿独立阅读，均在六研究预算内。详ROUTES与N_PRIORITY_ACK。阅读账本54个至少一模块、31个原P指定范围、30个真实原审、97个未确认；C137基础及原审已补，不代表全151轮理解。

18:30实际执行补记：a19已assign/cmp/start，另存完整NA-point修订；sub57全文X新proof独立读完成无所见gap但非接受，继续一个known-side几何供给独立X预算的架构问题。sub58完成capacity/shape范围并恢复C137只需一阶的单体weakform输入，n19仍独立完整首probe。sub55现stage151阅读账本的新实际reader证据，根账由main采用。当前3工人3原生助手=6（N3、X2、历史接续1），未用容量0；唯一gate仍b11，固定目标/模型账户/human-closed不变。


### 2026-10-21 18:50:56 UTC 18:45控制执行（非新用户指令）

N优先已落实为a20完整reference/response/C1合成及sub58/sub55/sub56三项独立N研究，X由n20新known-reference几何消费者与sub57依赖审计并行。2工人4原生助手=6，N4/X2，未用容量0；所有新任务真实启动，n20 TASK逐字回读，b11报告收束自然完成。8608529be8cf69c6已接受单场X观察/原范围消费者，当前无在途审核；a20尚为完整作者整合。n19完整证明独立读无所见gap不等于接受。C043/C137正面质量/完整外逆机制、C142准确C0–C4、旧9777 NApoint出口按原范围复用；一般W/解析outer原p限制未解。详ROUTES当前表及实际任务。151账本已采用五行读取证据，54/35/32/97不变，不冒称全151轮理解。


## 18:58自然返回：X删减前提建议与N完整稿独立阅读

sub57完整一链依赖审计由main全文读：P553/677–678/695–697所有全局函数均为第一自身场，完整D的包围球足够，B的统一尺寸/先限域和第二链未用；B原合法性、完整两局部侧/壁及真实E/exposure仍必需。此为ADVICE，不改860声明；n20已有同一准确审计问题，继续完整新consumer，不打断。GM ec89e761289e0a92供共享接续。

a20公开RESULT已声明完整作者定理，main全读新S405行/RESULT/CHANGE/SOURCE_SCOPE240行；未读完整P1430行、不预记接受。原生publication/report仍在收束。sub57已原生启动helper_n_integrated_whole_independent_read，读整个新proof与原C142承重输入，前后hash绑定，不借其他reader的全文信用。当前N5/X1六研究、单审核仍空闲；X由n20真实推进。只在整包/独立读完成后考虑单次wholegate，不分拆b8/n19/a19审核。


## 19:04已执行的新独立输入：解析已知侧固定内环带FC

来源与选择：sub58 N_ANALYTIC_REFERENCE_FRONTIER及sub56独立审计完整返回，main全读。普适W足以经788781零容量差关闭原链，不能称它显然较易；一般解析outer的内体排除就是strictN核心。没有从旧谱P/filter/Q或全源余项得到新上界，因此不再派同义预算任务。新选择仅为原N主线下一个首probe，非原目标收窄或路线关闭。

FC准确前沿：固定k,d,a,c,L>a与0<rho<a/2，预先选有限复角宽sigma、复实环带tube宽tau、epsilon及趋零模量；对所有在closureQ_sigma邻域全纯、实S²上实值且sup小的已知径向图f，实际同原p声软响应应单值全纯延到整个固定T_tau(rho<=|x-c|<=L)，解Helmholtz并以原幅度在supnorm趋于精确球延拓。没有未知B、匹配或未知H_f范数前件。新信息是材料内的齐次空间延拓；物理零延拓在材料内为零、外域H1连续、形状参数解析均不代付。强解析拓扑不冒充所有有限C^m小的解析墙。

历史接口：C137固定完整逆/原load为正问题起点，C139 P1/P2给精确球全内侧对象/共零germ，C142全product延拓的quartic阻碍保留，有限tube没有因此自动失败。FC若真，还须三复变量除实际已知墙因子后的共同超曲面稳定与真实可达片消费者；不把两变量共同曲线定理直接搬到C3。小rho分支可能用C043旧绝对容量唯一性，不预设未知体小、不增新几何实例。

实际分工为a21完整FC proofprobe，sub58窄读相关primaryanalyticspace/Rayleigh方法，sub56只核下游复解析稳定source，三者边界清晰；b12+sub57完成a20唯一完整审核流程，n20继续真实X几何消费者。3工人3原生助手N5/X1=6，未用0。a20完整报告185818Z已main全读；GM8e8883bc96a2a49f、Ssha d5d58b9af83d39de4688599b2d699a967cdbe0f3758b1fa5c2f08ab47c61d0dd、Psha2a4031a29308468139702bd2fc578517eaef4a42a032ae2b39403202edb00db2与main读取版相同。无新acceptedfact；FC为untested。

C054剩余原P105–193及原review78–157由sub55补齐，整个指定模块P193/R157通过其分次实读齐。§8是同拓扑NA壁输入，§7强横截稳定与AppendixF固定外逆保留原范围；不提供仅W的开放性或全壁非零collar。新consumer只需W(A0)，故不必另证明W(D)才能用NA出口；不另开密度/泛型证明轮。main只读完成卡。次control19:15:31/macro22:15:31原锚不变。


19:14执行补记：sub56复解析稳定primarysource完成并main全读；其研究份额已转为stage11r2b23的完整fixed-tube严格内壁消费者首probe。r2b最新完整报告172028Z已读，新TASK原生assign/cmp/start成功并确认round23工作，非旧X轮恢复。与a21独立解析延拓FC分工，均无gate；b12 N整包准备、n21/sub57 X整包准备/独立读、sub58 FC来源继续。4工人2助手N4/X2=6，未用0；单审核顺序及所有原约束不变。详情见ROUTES及新TASK。


19:26执行接续：N完整整合定理已原生接受f0504a2b98a31670（run191001Z，19:18:15 correct）。实际响应/材料差及通常C1已知侧入口与精确C142、旧NApoint出口现可在原范围引用；一般W/解析outer仍开放。N新问题为a21实际固定内部解析延拓FC与r2b23条件完整内壁消费者，均未验证；sub58续原joint-analytic来源。X完整独立读无所见gap，n21于19:24:11实际唯一wholegate，sub57续一般局部入口缺口审计。四工人两助手N4/X2六份额，b12仍收束必要报告，结束即接续；不改原用户指令或模型账户，未重开human-closed路线。原C043/C137高可信机制及C093–C095反检验持续使用。19:15控制已完成，次19:45:31/macro22:15:31不重置。


19:30自然接续：a21/b12两完整原生报告main全读，均已stopped；其份额已分别转sub56完整FC独立读及sub55精确reading-delta归并。当前2工人4助手=6，N3/X2/history1，未用0。a21 GMdb2094ecc18027c5完整FC候选不预记接受；r2b23继续条件内壁消费者，sub58继续原解析文献，X n21唯一在途gate及sub57局部入口审计保持。原控制/宏锚不变。


19:42实际接续：X56c5c4b65c66dea4已原生接受，main全S/verdict/terminal/193107Z报告读；一般X入口未解。N FC完整独立读无所见gap仍advice；r2b23完整consumer GM0e7f63208c32edc0/193308Z报告main读，sub59独立读中。a22已原生assign/cmp/start整合一个stronganalytic near-sphere fullfiber候选，无gate。当前1worker5helpers=N4/X2=6，未用0；sub55进展/一般化、sub58精确旧范围、sub59consumer、sub57 q_D形变rank、sub56 primarytransversality。1930七行ledgermain19:39:58采用，54/35/32/97/main原P1/整C0不变，任一reader原P并集36为独立补充口径。所有历史正面基线与human-closed保持，次控制19:45:31/宏22:15:31不改。


19:45控制完成：两N模块完整独立读均无所见gap仍ADVICE；a22整合继续，sub59已续最终whole读准备，sub58旧范围卡完成后续C140实际承重原审恢复；sub55难度审计、sub57/sub56 X形变秩/primary继续，N4/X2六份额无gate。次control20:15:31/macro22:15:31UTC不改。详CONTROL_BEAT_1945及完整新事件checkpoint。


### 19:56实际角色接续与整包边界（非新用户指令）

a22强解析近球full-fiber完整作者GMbc7021a966c5320b及194915Z自然报告已完，main全读S201/RESULT/SOURCE_SCOPE/CHANGE/report。两个原模块完整内联，新globalradialmap/参数次序接f0504；只覆盖每固定球的强复域小扰动，不报一般CB或新颖性。b13完整wholegate准备已nativeassign/cmp/start；当前release=false，必须finalsub59whole卡及main实际放行后才可一次提交。sub59此前亲读FC/consumer完整P，不等于最终整合已读。

X由n22实际新任务推进original-wall conormal rank；sub57完整建议main全读，核实三阶奇性、严格正辐射虚部与有限jet奇偶是新具体待证接口。sub56真实域横截性两primary卡main全读后继续精确DtNkernel来源；不能把实标量/谱多重旧定理当本题rank2。sub55独立N架构审计main全读后以同份额stage新实际历史reader增量；sub58定向C140实际原审继续。当前b13/55/58/59=N4，n22/56=X2=6研究，未用容量0，无在途gate；固定Goal/PROBLEM/模型账户、单审核、人类关闭路线均不变。19:45控制已完，checkpoint1947存在；下一control20:15:31UTC/macro22:15:31UTC保持原锚。


### 20:27实际执行更新（沿用N优先，非新指令）

c9b870abbc056ca4整包已原生接受：每固定球的预选强解析邻域对任意合法CB竞争体唯一。C043/C137/C139旧正面机制、C029特定C3邻域、C140/C142旧非球及条件范围保留。新a23全m加权实际延拓、r2b24焦线小容量核心完整消费者均已nativeassign/cmp/start；不是恢复旧数学报告。sub55具体逆估计反检验完成main全卡读，sub56一般原壁流体零点控制screen真实续启动；N四份。X b14原壁rank+有限参数generic消费者完整author任务真实新启动，sub57独立接口审计续启动；X两份。全部六研究、无在途gate，b13实际accepted201729Z自然报告已main全文读，当前三工人皆author-only。无空置份额，完成任务后按自然边界续有用问题；完整当前表见ROUTES顶部。

主账54指定模块/36helper原proof/33原审正文/97unknown，main原proof1、整C0；不等于151全懂。最新用户问答“新结果相比历史新增什么/一般化卡哪里”仅讨论，报告human_report/STRONG_ANALYTIC_INCREMENT_AND_GENERAL_GAPS_20261022.md，不变更优先级、Goal或原human-closed。下一control20:45:31UTC，macro22:15:31UTC。


20:29自然补位：sub55的CP1–CP5完整卡已main全文读、GM1f8db21b9ae81d7c交共享，旧进程自然结束。同一份额实际原生续启动helper_n_positive_capacity_core_screen.md，核C043phase032的正容量零体积极限能否消费任意未知B缩进核心；不重复两个prolate证明、不默认单调/包含K/唯一极限。当前仍N4/X2=6，无在途gate。后端check-codex实际回答ok；近期日志有既往API错误，但工人/助手持续活动，未把它当数学难度或宣称当前断网。


## 20:35实际首个C工人启动

sub56旧U任务自然完成，main全文读N_ORIGINAL_WALL_FLUID_ZERO_RANK_SCREEN：没有新全域rank，平移/观测点/单角Green零/乘积方程均未付缺口，不重复派同义轮。其PID896250已结束，释放一份额。main再次全文读stage11n22报告200730Z，逐个nativeassign新C_CONNECTED_PAIRED_DONOR_CONSTRUCTION_PROBE.md、cmp当前TASK、start成功；不是旧X任务恢复。当前C1=stage11n新round23待状态确认；3U=a23/r2b24/b14保持；sub55/57旧U卡尚在途、各预留C2/C3，合计仍6，实际3C+3U尚未达成。

C-N首构造路线为全部供体都有不同成对零壁的有限耦合网络＋完整连通解析壁完成，目标原单位p、两个完整CB、exact全FF4。新缺口为全网络实际照射/响应和连接修正，不是重证R019局部section/CFIE或把共壁粘管当完成。C-X独立候选为single-filled-block中的交叉零壁seed及完整物理实现，尚待helper自然交接screen；不以C084交换已有块代替第一对的构造。两方案GM4ee75bad94d85beb/16d7cbaeca007b27，当前授权GMab7fc167fc6c9ff1。

当下新的C计划皆untested，不是数学成果。旧源预算/原壁rank/prolate证明继续保留准确结果；新授权并不撤销任何接受数学，只撤销与原题反例构造冲突的方向禁令。下一控制20:45:31，macro22:15:31UTC仍原锚。当前无在途审核。

Recorded 2026-10-21T20:36:04.494495+00:00

21:48已读完成回执的覆盖账本更新：60个编号的指定模块、41助手proof范围、39实际原审范围、91未知；main原proof1、整C0。未读不否定历史；当前任务不预记。

exec
/bin/bash -lc "rg -n '\"(CB|N|S\\.md|V_mu|V_μ)\"|general N|capacitary' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

exec
/bin/bash -lc 'cat ../fact_graph/facts/ccec61f8b1a236b2.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: ccec61f8b1a236b2
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Precisely specialized in proof Section 0: exterior/Sommerfeld definitions (2.9), (2.12), pp.104–105; far-field, flux and Rellich Lemmas 2.5–2.8, pp.105–106; exterior Dirichlet existence/uniqueness Theorem 2.10, p.106; layer bounds Theorem 2.15, p.110; representation Theorem 2.21/(2.48), p.117; compact surface embeddings and combined-potential invertibility Theorem 2.27/Corollary 2.28, pp.126–127; bounded exterior normal map Theorem 2.31, p.129; Lipschitz-open-set conventions pp.273–275; trace/lift, duality, zero-trace kernel and weak Green formula Appendix A.4/(A.24), (A.27)–(A.29), pp.279–281. The p.280 printed H^2=W_2^1 typo is explicitly disclosed; the needed weak-normal map on H^1 with L2 Laplacian is directly proved. No separately uninspected McLean passage is claimed. FF4 conversion is computed in the proof.", "journal": "Acta Numerica 21, 89–305", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Precisely specialized in proof Section 0: harmonic analyticity Theorem 2.10 and connected continuation Corollary 2.11, pp.24–25; compact embeddings Theorem 3.45/proof pp.73–74 and Theorem 3.49(1) p.76, with smooth-domain extension discussion p.75; real symmetric uniformly elliptic divergence-form setup (4.34)–(4.37), pp.110–111, difference-quotient proof Theorem 4.27 pp.112–114, boundary flattening and zero-Dirichlet regularity Theorems 4.30–4.31 pp.114–116; Fourier/Parseval Theorem 5.71 p.171 and Fourier Sobolev definition including negative orders, Definition 5.74/discussion pp.172–173. Real and imaginary parts, localized zero traces, smooth pullback coefficients and the Helmholtz mass term are checked explicitly. Original online passages were opened; a full local PDF archive is not claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Author revision 18 June 2014"}, {"key": "Kirsch1993", "authors": ["Andreas Kirsch"], "title": "The domain derivative and two applications in inverse scattering theory", "year": 1993, "doi": "10.1088/0266-5611/9/1/005", "cited_for": "Bounded connected C2 obstacle, fixed incident plane and k, real C2 vector perturbation: Theorem 2.1 and (2.4)–(2.5), p.83, with full proof pp.83–87, give the uniform far-field derivative as the outgoing field with trace -(a dot nu)partial_nu U. Exact spherical outgoing normal map (2.7) and compact zero-frequency comparison, p.84. The original setup p.82 and remarks p.88 were inspected; Lemma 2.2's finite-zero wording and complex dense-range assertions are not imported. Proof Section 1 additionally reconstructs the fixed-domain derivative and inverse.", "journal": "Inverse Problems 9, 81–96", "url": "https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf"}]
---

## statement
# Real boundary controls at an original nested matching pair

This is an intermediate real boundary-control proposition. It does not
assert exclusion of a fixed matching pair or general CB uniqueness.

Fix k>0 and d in S^2 before choosing the obstacles, and set
p(x)=exp(ik d dot x), with coefficient one. Let D_- and D_+ be nonempty
bounded open subsets of R^3 with complete one-sided embedded C-infinity
boundaries Gamma_- and Gamma_+. Each material, its entire boundary, and
its own exterior G_±=R^3 minus closure(D_±) are connected. Assume
closure(D_-) is compactly contained in D_+; these are the original CB
obstacles. Let U_±=p+s_± solve (Delta+k^2)U_±=0 in G_± and U_±=0 on
Gamma_±, with s_± outgoing. Suppose their complete complex far fields
agree at every theta in S^2 in the convention
s(R theta)=exp(ikR) F(theta)/(4 pi R)+O(R^-2).
Let U=U_-[p]. Thus U=0 on both complete walls and U=U_+[p] outside D_+.
Put Omega=D_+ minus closure(D_-), L=Delta+k^2, and

    q=partial_(nu_-)U on Gamma_-,    r=partial_(nu_+)U on Gamma_+,

where both normals point from the respective material into its own fluid.
Let G(z,x) be the outgoing Dirichlet Green function for G_-, normalized
by L_z G(z,x)=-delta_x, and set

    P(x,y)=partial_(nu_y)G(x,y),  x in Gamma_+, y in Gamma_-.

For every h in C-infinity(Gamma_-;R), let v_h be the unique outgoing
solution with Lv_h=0 in G_- and complete trace v_h=-h q on Gamma_-.
Define the real linear maps

    A h=Im(conjugate(r) v_h|Gamma_+),
    B(h,g)=v_h|Gamma_+ + g r,  g in C-infinity(Gamma_+;R).

All integrals below use the induced surface area measure. C-infinity
spaces have their usual Frechet topology. A complex L2 space used as a
target of a real operator has the real inner product
Re integral a conjugate(b); a product of real L2 spaces has the sum
inner product. A real distribution on a compact wall is a continuous
real linear functional on its real smooth functions. Complex
distributions and their conjugates are defined by complexification.

## Proposition

1. **Exact adjoints and ranges.** The trace is

       v_h(x)=-integral_(Gamma_-) h(y) q(y) P(x,y) dS_y.       (1)

   Consequently A has a smooth real kernel and extends compactly from
   real L2(Gamma_-) to real L2(Gamma_+). The integral in (1), evaluated
   away from Gamma_-, extends the cross-wall trace to real L2 h.
   Multiplication g->g r is bounded on L2, so B extends boundedly as

       B:L2(Gamma_-;R) x L2(Gamma_+;R) -> L2(Gamma_+;C),

   with its target regarded as real. Compactness of B is not asserted.
   For real f in L2(Gamma_+), put

       W_f(z)=integral_(Gamma_+) G(z,x) f(x) conjugate(r(x)) dS_x.

   Its real L2 adjoint is

       A* f=-Im(q partial_(nu_-)W_f).                         (2)

   For complex lambda in L2(Gamma_+), put
   Z_lambda(z)=integral G(z,x) conjugate(lambda(x)) dS_x.
   Then the real Hilbert adjoint on the just specified product domain is

       B*lambda=(-Re(q partial_(nu_-)Z_lambda),
                         Re(r conjugate(lambda))).          (3)

   The L2 closures of the ranges are exactly the orthogonal complements
   of these kernels; the smooth ranges have the same L2 closures as
   the extended L2 ranges. For C-infinity range closure the same
   formulas hold with distributional transposes and all real/complex
   distributions on Gamma_+ as the dual variables. In this assertion
   W_f and Z_lambda near Gamma_- are distributional pairings with the
   smooth, separated Green kernel; Re and Im of distributions and
   multiplication by smooth q,r are taken distributionally. No trace
   on Gamma_+ or finite-energy potential is claimed for an arbitrary
   distributional multiplier. On the open set r!=0, the second
   equation in (3) locally means lambda=i r f with f real. If lambda=i r f
   holds globally with real f in the stated scalar domain, then
   B*(i r f)=(A*f,0). A local quotient need not extend in that domain;
   in particular a quotient of an L2 lambda need not be in L2 near a
   zero of r. No critical-zero distribution is deleted, and no local
   parametrization is substituted for the full adjoint (3). These
   closure statements do not assert exact solvability.

2. **The full smooth matching domain.** B(h,g)=0 is equivalent to equality
   of the complete first shape derivatives of the two far fields, with
   the original k,d and coefficient-one p fixed. It does not assert an
   equal-data path. Precisely, for real compactly supported smooth
   ambient vector fields V_- and V_+ whose normal components on the
   respective walls are h and g, let D_j(t)=(Id+t V_j)(D_j) for small
   real t. Each full complex FF4 far field is differentiable at t=0
   uniformly in observation direction, its derivative depends only on
   that normal component, and the stated equality concerns these two
   derivatives at zero. The set r!=0 is dense in Gamma_+.
   A given real smooth h admits a real smooth g with B(h,g)=0 if and only
   if A h=0 and the real function

       g=-Re(conjugate(r)v_h)/|r|^2 on {r!=0}                (4)

   has a smooth extension to the whole Gamma_+. That extension is unique
   and the equality B(h,g)=0 holds also at every zero of r. In particular
   v_h=0 is necessary at these zeros; it alone does not certify (4).
   The graph ker B in the product C-infinity spaces is closed. No
   closedness of its projection to h, or of the smooth module
   r C-infinity(Gamma_+;R), is asserted.

   Under the additional explicit hypothesis that every zero of r is
   transverse as a map Gamma_+->C=R^2, A h=0 is sufficient for smooth
   matching. In that case the matching domain is exactly ker A. No
   transversality of the actual r is assumed in the general assertion.

3. **A forced physical annihilator and the retained translations.** One has

       W_1=conjugate(U) in Omega,       W_1=0 outside closure(D_+),
       A*1=0,                          B*(i r)=0,
       integral_(Gamma_+) conjugate(r) v_h
                      =-integral_(Gamma_-) h |q|^2 in R.      (5)

   Thus range(A) is contained in the mean-zero real functions. Every
   pair in ker B obeys

       integral_(Gamma_+) g |r|^2=integral_(Gamma_-) h |q|^2.  (6)

   For each constant real b in R^3, the pair
   (h,g)=(b dot nu_-,b dot nu_+) belongs to ker B, including at zeros of r.
   Its field is v_h=ik(d dot b)U-b dot grad U. This is the derivative of
   common translations, whose common far field changes by the factor
   exp(ik t(d-theta) dot b). Equality, rather than the common datum, is
   preserved. In particular

       integral_(Gamma_+) nu_+ |r|^2
                      =integral_(Gamma_-) nu_- |q|^2.         (7)

   Axial rotations are retained as well. For every real skew-symmetric
   3 by 3 matrix K with Kd=0, put R_t=exp(tK). The normal velocities
   h=(Kx) dot nu_- and g=(Kx) dot nu_+ belong to ker B and have
   field v_h=-(Kx) dot grad U. The common far field of the rotated
   pair R_t D_-,R_t D_+ is F(R_t^{-1}theta). This preserves equality
   of the two data. These rotations and translations are not asserted
   to exhaust ker B, nor to give independent nonzero normal velocities
   when a geometry has a stabilizer.

4. **An actual source-sensitive rank statement.** For any nonempty open
   patch Sigma of the complete Gamma_-, the real map

       h in C_c-infinity(Sigma;R) -> F_(v_h)(-d)
                          =-integral_Sigma h q^2             (8)

   is onto C. Here F_(v_h) is the FF4 far field of the mathematical
   shape derivative v_h, not an added measurement. There are two fixed
   real smooth controls h_1,h_2 supported in Sigma such that

       J(x)=Im(v_(h_1)(x) conjugate(v_(h_2)(x)))

   is a nonzero real analytic function on G_-. Therefore point evaluation
   h->v_h(x) has real rank two on an open dense subset of G_-, and its
   exceptional set is contained in the proper real analytic zero set of J.
   At every point of G_- this evaluation has rank at least one.
   This does NOT show that Gamma_+ meets the rank-two subset. For the FULL
   control space C-infinity(Gamma_-;R), at a regular outer point r(x)!=0,
   rank one means precisely range={real multiples
   of r(x)}, since common translations supply a nonzero such value.
   At r(x)=0, A h(x)=0 for all h, although some real h has v_h(x)!=0.

   More precisely, the patch/backscatter, generic-fluid and
   rank-at-least-one statements also hold with D_- replaced by any
   nonempty bounded open D in R^3 with complete one-sided embedded
   C-infinity boundary Gamma and connected exterior
   G=R^3 minus closure(D). Fix the same arbitrary k>0,d in S^2 and
   coefficient-one p; let U=p+s be its complete sound-soft outgoing
   response, q=partial_nu U, and v_h the outgoing field with trace
   -h q, where nu points out of D. For every nonempty open
   Sigma subset Gamma, real controls in C_c-infinity(Sigma) satisfy
   (8) and the two ensuing fluid-rank conclusions on G. This assertion
   requires no nested pair, no matching far fields, and no connectedness
   of the material or of its boundary beyond the stated connected
   exterior. It asserts none of the cross-wall conclusions without
   their pair hypotheses.

5. **The exact radiation pairing left by the adjoint.** Put
   w_f=W_f|Gamma_+ and let mathcal F_f be the FF4 far field of W_f. For
   all real f in L2(Gamma_+),

       (k/(16 pi^2)) ||mathcal F_f||_(L2(S^2))^2
                    =Im integral_(Gamma_+) f r w_f,          (9)
       mathcal F_f(-d)=0.                                   (10)

   Also integral r w_f=integral conjugate(r) w_f=0, both over Gamma_+.
   Thus the weighted pairing in (9), unlike these unweighted pairings,
   is the first unresolved physical quantity for an adjoint annihilator.
   Adding a real constant to f changes neither A*f nor mathcal F_f,
   w_f, or the pairing in (9).

   W_f has zero inner trace and satisfies
   L W_f=-f conjugate(r) delta_(Gamma_+) in G_-; its outer normal jump
   (exterior derivative minus shell derivative) is -f conjugate(r).
   Formula (10) uses only the specified incident plane and its outgoing
   Green reciprocity. It is a single angular zero, not zero far field.

   Here is the full finite-dimensional part of this obstruction. Let
   E_R={e in H_0^1(Omega;R): Le=0}, m=dim_R E_R, and E_C its complexification.
   For e in E_C put q_e=partial_(nu_-)e and r_e=partial_(nu_+)e. Define

       K_0={f in ker A*: mathcal F_f=0},
       Z_r={f in L2(Gamma_+;R): f conjugate(r)=0 a.e.},
       E_U={e in E_C: r_e=f conjugate(r) for some real L2 f,
                                   Im(q q_e)=0 on Gamma_-}.

   Then f -> W_f|Omega induces a real linear isomorphism

       K_0/Z_r  -> E_U,               dim_R E_U <= m-1.       (11)

   The entire eigenspace E_C is retained. With smooth f, division at
   zeros of r must be smooth in the condition r_e=f conjugate(r), and
   Z_r contains no nonzero smooth function. The mode f=1 corresponds
   to e=conjugate(U)|Omega. Thus the nonradiating annihilators are
   explicitly classified, whereas possible radiating annihilators are
   measured by the nonnegative expression in (9).

   The corresponding FULL operator statement requires no division by r.
   For complex lambda in L2, write z_lambda=Z_lambda|Gamma_+ and
   mathcal Z_lambda for its FF4 far field. Then

       k||mathcal Z_lambda||^2/(16pi^2)
                    =Im integral_(Gamma_+) lambda z_lambda,
       mathcal Z_lambda(-d)=0.                               (18)

   Put

       E_B={e in E_C: Re(q q_e)=0 on Gamma_-,
                            Re(r r_e)=0 on Gamma_+}.

   The nonradiating part of ker B* is real-linearly isomorphic to E_B
   by lambda->Z_lambda|Omega, with inverse lambda=conjugate(r_e).
   In particular its real dimension is at most m-1, with no zero-density
   quotient and no restriction at the zeros of r. Its mode lambda=i r
   corresponds to e=-i conjugate(U). This is an L2 statement; the
   distributional range criterion in part 1 remains in full force.

   The strict deficit in both bounds uses the actual plane: r cannot
   have constant complex phase on an open nonzero outer-wall patch.
   In the explicitly conditional case m=2, the nonradiating kernel of
   B* is exactly R(i r), and K_0/Z_r is exactly the constant mode. No
   multiplicity-two hypothesis is imposed in the general proposition.

6. **The first possible collar defect.** Let Z be any smooth Helmholtz
   field in an exterior collar of Gamma_-, zero on that wall, and put
   s=partial_(nu_-)Z. In Fermi coordinates z=y+t nu_-(y), suppose
   Im(c q s)=0 on a wall patch for a fixed nonzero c in C. Then

       Im(c U(y+t nu_-) Z(y+t nu_-))
           =(t^4/3) Im(c grad_Gamma q dot grad_Gamma s)+O(t^5). (12)

   The coefficient is the first possible nonzero defect, not a claim
   that it never vanishes. In particular for Z=W_f and A*f=0, on each
   open patch q!=0 one can write s=mu conjugate(q) with mu real smooth,
   and the coefficient is

       (1/3) j_q dot grad_Gamma mu,
       j_q=Im(conjugate(q) grad_Gamma q).                     (13)

   If such a real smooth mu exists over the whole closed inner wall,
   its integrated coefficient is

       -(1/3) integral_(Gamma_-) mu div_Gamma j_q.            (14)

   No such global division by q is assumed in (2) or (11).

## Exact scope and the next question

The proposition retains the actual fixed plane, outgoing inverse, both
original complete walls, every shell mode, all critical zeros, and the
full real control domain. It gives a forced cokernel mode and genuine
rank two at backscatter and at generic fluid points. It does not prove
rank two on the complete outer wall or density of range(A) in mean-zero
functions. A hypothetical isolated matching pair remains compatible
with every asserted conclusion.

The precise next source-sensitive question for the FULL L2 adjoint is
whether B*lambda=0 forces the radiation pairing in (18) to vanish.
Its scalar restriction lambda=i r f is whether A*f=0 forces (9) to
vanish. A positive answer to the full question would give codimension
at most m-1 for the closure of range(B); the scalar answer gives the
finite-dimensional statement modulo Z_r in (11). Neither would be a
fixed-pair exclusion. The present proof establishes neither implication
nor an alternative fixed-pair consumer. No same-data path is inferred
from finite fibers or derivatives.

## proof
# Proof of the real boundary-control proposition

This proof accompanies the submitted real boundary-control statement.
Its standard analytic inputs, exact sources, and hypothesis checks are
given in Section 0, followed by the complete control argument.

The argument is on the original complete domains. It does not prescribe
new physical sources or differentiate an unprovided incident column.
In particular every occurrence of the physical total field U uses the
one fixed coefficient-one incident plane p.

## 0. Analytic inputs, sources, and limited proofs

This proof uses standard analysis. It is not claimed to be independent of
all external theorems. The carrying sources below were opened at the
stated passages, with their definitions, before this submission. The
mathematical statements actually used and their specialization are given
here. Project fact 2abf707933a28273 was read for overlap and for its source
register; none of its operator conclusions is a premise of this proof.
There are consequently no fact-graph predecessors. Historical C054 and
the Kress/IKS discussions are provenance/comparison only.

The two original walls are compact, disjoint, smooth, and positively
separated. Every bounded truncation used below is a smooth open set with
finitely many boundary components. The exterior is connected. All
constants may depend on the fixed geometry and fixed positive k; no
uniform geometric, spectral, or frequency bound is asserted.

### 0.1 Trace, lifting, weak Green formula, and compactness

Source CWGLS2012 is S. N. Chandler-Wilde, I. G. Graham, S. Langdon, and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89--305,
DOI 10.1017/S0962492912000037. The actual carrying original is the
published author/repository PDF at
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf
(also archived in the project). Its definition of a Lipschitz open set
is Appendix A.2, pp.273--274; unlike its word "domain", that phrase does
not require connectedness. The normal points from the bounded material
into its complement.

The used trace statement is in Appendix A.4, p.279, following (A.24):
on a Lipschitz open set O, the map gamma:H^1(O)->H^{1/2}(boundary O)
is bounded and has a bounded linear right inverse. The kernel of gamma
is H_0^1(O), the closure of compactly supported smooth functions, as
stated on p.280 before (A.27). Equation (A.24), p.279, identifies
H^{-1/2} with the continuous anti-dual of H^{1/2} using the extension
of integral a conjugate(b). Thus for a smooth interior surface Sigma
and sigma in L2(Sigma),

    |integral_Sigma sigma conjugate(gamma z)|
          <= C ||sigma||_L2 ||z||_H1.

The trace on such an interior surface is obtained on either side in a
smooth bounded collar. The two traces agree for a single H^1 function.
Consequently every surface forcing used here is an H^1 dual functional.
We do not make that assertion for arbitrary distributions.

CWGLS2012 (A.27)--(A.29), pp.280--281, gives the used weak normal trace:
if z in H^1(O) and Delta z in L2(O), then partial_n z in H^{-1/2}
is determined by

    <partial_n z,phi> = integral_O
              [grad z dot grad conjugate(L phi)+(Delta z)conjugate(L phi)],

where L is a bounded trace lift. It obeys the bound
C(||z||_H1+||Delta z||_L2), and replacing L phi by any H^1 function with
trace phi gives the same value. These statements apply to the shell,
each truncated exterior, and separate collars. No regularity through a
surface source is inferred. The source's own references to McLean are
not claimed as separately inspected book passages. The introductory
line on p.280 literally prints the inconsistent equality H^2(D)=W_2^1(D);
this was checked in the rendered original, not silently corrected OCR.
Our space is explicitly {z in H^1(O): Delta z in L2(O)}. The displayed
normal-trace formula proves the claimed mapping on that space directly:
two lifts differ by an H_0^1 function, on which the weak equation and
density give zero difference; Cauchy--Schwarz and the bounded lift give
the stated norm estimate. Nothing relies on the misprinted exponent.

For compactness, the exact used theorem is John K. Hunter, *Notes on
Partial Differential Equations*, author's revision 18 June 2014,
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf,
Theorem 3.45 and proof, pp.73--74, and Theorem 3.49(1), p.76.
Specialized to n=3,p=q=2, these give compact H_0^1(O)->L2(O) for
bounded open O, and compact H^1(O)->L2(O) when O is bounded with C^1
boundary. Section 3.11, p.75, explains the finite-chart extension.
These hypotheses hold for the shell and the enclosing truncation.
The theorem is used componentwise for complex functions. The compact
surface embeddings H^t(Sigma)->H^s(Sigma), -1<=s<t<=1, are explicitly
stated and used in CWGLS2012, proof of Theorem 2.27, p.126.

For clarity, the smooth-domain trace construction can also be seen
directly in a flat chart. Put a=(1+|xi|^2)^{1/2}. For a compactly supported
smooth function on t>=0, integration of the derivative of its squared
tangential Fourier transform gives

    a |u_hat(xi,0)|^2 <= integral_0^infinity
                           (|partial_t u_hat|^2+a^2|u_hat|^2)dt.

Integration in xi proves the trace estimate. Conversely
u_hat(xi,t)=exp(-at)g_hat(xi) has that H^1 energy exactly
integral a|g_hat|^2 dxi. Multiplying by cutoffs and summing in smooth
boundary charts gives the bounded lift. The chart definitions of the
fractional norms and duality are precisely those in CWGLS2012 (A.23)--(A.24).
Smooth prescribed data have a smooth lift by constant normal extension
times a collar cutoff. These lifts do not require solving Helmholtz.

### 0.2 Boundary regularity and distributional continuation

Hunter's original Chapter 4 was opened at equations (4.34)--(4.37),
pp.110--111, the difference-quotient proof of Theorem 4.27, pp.112--114,
and Theorems 4.30--4.31 with their preceding change-of-variables argument
and proof, pp.114--116. The precise used boundary assertion is this:
for a bounded C^{j+2} open set O, a real symmetric uniformly positive
matrix a with C^{j+1} coefficients, F in H^j(O), and
z in H_0^1(O) satisfying -div(a grad z)=F weakly, one has

    z in H^{j+2}(O),
    ||z||_{H^{j+2}} <= C (||F||_{H^j}+||z||_L2),  j=0,1,2,... .

The source's j=0 proof estimates tangential difference quotients first;
uniform positivity of the normal coefficient then recovers the second
normal derivative from the equation. Its higher-order statement follows
by iteration. We apply the real theorem separately to real and imaginary
parts. For a fixed Helmholtz field the leading matrix is the identity,
and F=k^2 z; bootstrapping gives every finite order. For the pulled-back
equation the leading matrix is real, smooth and uniformly positive for
small real t. The mass term k^2 n_t z is put on the right-hand side.

Here is the actual localization, so this theorem is never applied to a
nonzero artificial boundary trace. Near a physical wall subtract its
smooth collar lift and multiply by a cutoff that is one near that wall
and vanishes near an enclosing sphere lying in the fluid. The resulting
function has zero trace on every boundary of the bounded truncation.
The cutoff commutators are supported away from the physical wall, where
interior regularity supplies all required orders. Apply the theorem at
j=0 and then at successive j. For shell eigenfunctions no lift is needed:
their full Dirichlet trace is zero. Resonance affects solvability, not
these a priori regularity estimates; no eigenfield is projected out.

The distributional regularity used for zero extension can be proved in
the needed constant-coefficient case. A compactly supported distribution
has finite order, so testing it on exponentials shows that its Fourier
transform grows at most polynomially. It therefore belongs to H^{-N}
for some integer N. The Fourier transform is an L2 isomorphism with the Parseval identity
of Hunter Theorem 5.71, p.171 (normalization constants can be absorbed
in the Sobolev norm). The Fourier definition, including negative
orders, is Hunter, Section 5.C, Definition 5.74 and discussion,
pp.172--173.
If (Delta+k^2)z=0 distributionally, then for a compact interior cutoff chi,

    (1-Delta)(chi z)=(1+k^2)chi z
                         -2 grad chi dot grad z-(Delta chi)z.

When z is locally H^s on a slightly larger set, the right side is
H^{s-1}; multiplication in Fourier space by (1+|xi|^2)^{-1} puts chi z
in H^{s+1}. Repeating on nested cutoffs starts at s=-N and proves every
finite Sobolev order. For s>|alpha|+n/2, the integrability of
|xi|^{2|alpha|}(1+|xi|^2)^{-s} and Fourier Cauchy--Schwarz bound
the sup norm of partial^alpha z. Thus z is smooth. The same argument
starting at H^1 gives bounded higher interior norms on smaller sets.

For analyticity the exact imported statement is Hunter Theorem 2.10,
pp.24--25: a C^2 harmonic function on an open subset of R^n is real
analytic. Its factorial derivative estimate and Taylor-remainder proof
were read, together with Corollary 2.11 and its connectedness proof,
p.25. Apply this to exp(kt)z(x) on a product with an interval in R^4;
its four-dimensional Laplacian is zero. Real and imaginary parts are
treated separately. An analytic function vanishing on an open set is
zero on its connected domain, by the open-and-closed set of points with
zero full jet. Hence a zero value and zero normal trace on a smooth
wall patch imply local zero extension and then continuation: Green's
weak formula above shows that the zero extension has no interface
source. This argument requires no analytic wall.

### 0.3 Hilbert inversion and range closure: proofs of the limited inputs

The following arguments supply the functional-analytic steps instead of
leaving "Fredholm alternative" or "orthogonal closure" as unexpanded
premises. They apply to real or complex Hilbert spaces.

A closed subspace M has an orthogonal projection: the parallelogram law
shows that any sequence in M minimizing distance to a given x is Cauchy;
its limit m lies in M. Varying m by real, and in the complex case
imaginary, multiples of elements of M proves x-m perpendicular to M.
This proves (M^perp)^perp=M. It also proves Riesz representation.
For a nonzero continuous linear functional ell, take u perpendicular to
ker ell with ell(u)!=0. Every x minus ell(x)u/ell(u) lies in ker ell,
so ell(x)=(x,conjugate(ell(u))u/||u||^2) with a linear-first complex
inner product. The anti-linear version follows by conjugation. Thus
the bounded Hilbert adjoints and the isomorphism associated with a
positive form that defines an equivalent Hilbert norm both exist.

Let K be compact on a Hilbert space. Cover the image of its unit ball
by finitely many epsilon-balls and project onto the span of their
centers. This gives a finite-rank F with ||K-F||<1. Consequently

    I+K = (I+K-F)[I+(I+K-F)^{-1}F].

The first factor has a bounded inverse by its norm-convergent Neumann
series. Write J=(I+K-F)^{-1}F and E=range J, a finite-dimensional
subspace invariant under I+J. If I+J is injective, its restriction to
E is invertible. For each y solve (I+J)e=J y in E and put x=y-e;
then (I+J)x=y. This formula gives a bounded inverse. Thus an injective
compact perturbation of an isomorphism between the Hilbert space and
its anti-dual is an isomorphism, after the positive-form identification.
This is exactly the Fredholm implication used below. The printed
standard statement is also visible in CWGLS2012, Appendix introduction,
p.269, but the limited result here has been proved.

For any bounded real Hilbert operator T, y perpendicular to range T
is equivalent to T*y=0 by the defining adjoint equality. The projection
argument then gives closure(range T)=(ker T*)^perp, with closure in the
specified Hilbert norm. In particular this applies to complex L2
regarded as a real Hilbert space, not its complex-linear adjoint.

### 0.4 Smooth range closure: the precise separation argument

Let X be a real locally convex space and M a closed linear subspace.
If x is not in M, choose a continuous seminorm p (the maximum of a
finite number of defining seminorms, with positive weights) for which
delta=inf_{m in M}p(x-m)>0. Such a p exists because an open neighborhood
of x is disjoint from M. On X/M the quotient seminorm
p_bar([z])=inf_{m in M}p(z-m) has p_bar([x])=delta. The functional
ell(t[x])=t delta on the one-dimensional span is dominated by p_bar.

For completeness, the dominated real-linear extension step is as
follows. If ell<=p on a subspace Y and z is not in Y, choose a real c
between

    sup_{y in Y}(ell(y)-p(y-z))
          and inf_{y in Y}(p(y+z)-ell(y)).

The first quantity is no larger than the second: for any y1,y2 use
ell(y1+y2)<=p(y1+y2)<=p(y1-z)+p(y2+z). The bounds obtained at y=0
also show the displayed interval has finite endpoints. Setting
ell(y+t z)=ell(y)+t c gives an extension dominated by p for positive
and negative t, by rescaling these same inequalities. A maximal
extension obtained by the union of a chain (Zorn's lemma) has the whole
space as domain, since this step extends any proper subspace. Applying
it to p_bar and pulling back gives a functional L on X with L(M)=0,
L(x)=delta, and |L(z)|<=p(z). It is continuous. This proves the exact
locally convex separation needed below.

For a compact smooth wall, a distribution is, by definition, a
continuous linear functional on its smooth functions with their usual
seminorms. Every real continuous functional on complex smooth functions
has the form Re<conjugate(lambda),w>: if w=u+iv, set
T(u)=L(u), S(u)=L(iu), and lambda=T+iS. This also proves uniqueness.
Taking X to be the real or complex smooth target regarded as real,
the preceding separation argument proves the distributional transpose
criterion. No closed range, finite energy for a distribution, or
divisibility by a vanishing coefficient follows from it.

### 0.5 Outgoing foundation and the exact shape-derivative convention

For the exterior problem, CWGLS2012 defines the complete exterior and
Sommerfeld condition in (2.9), p.104, and (2.12), p.105. Theorem 2.10,
p.106, gives existence and uniqueness for each f in H^{1/2}(Gamma)
and every real k>0 on a bounded Lipschitz obstacle with connected
exterior. The proof uses Corollary 2.28 and Theorem 2.27, pp.126--127,
with a combined-potential parameter of nonzero real part; no real
interior Dirichlet inverse or nonresonance hypothesis is used.
Theorem 2.31, p.129, gives the bounded exterior normal map
H^{1/2}->H^{-1/2}. Theorem 2.21, (2.48), p.117, gives
w=D_k f-S_k partial_n w. Theorem 2.15 at s=0, p.110, bounds compactly
cutoff single layers H^{-1/2}->H^1(R^3) and double layers
H^{1/2}->H^1 on each side. Here
S_k sigma(x)=integral exp(ik|x-y|)sigma(y)/(4pi|x-y|),
and D_k uses its material-normal y derivative. These maps prove
bounded dependence into H^1 of each fixed exterior truncation, including
its wall collar. Differentiation on separated sets, and Section 0.2
at the wall for smooth data, give the higher norms used below.

The fixed-domain inverse in Section 1 is also proved directly. Its exact
spherical outgoing normal map and the zero-frequency comparison occur
in Kirsch1993, equation (2.7) and the following paragraph, p.84.
Source Kirsch1993 is Andreas Kirsch, *The domain derivative and two
applications in inverse scattering theory*, Inverse Problems 9 (1993),
81--96, DOI 10.1088/0266-5611/9/1/005; the opened publisher scan is
https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf.
It gives the entries k h_ell'(kR)/h_ell(kR), and boundedness
H^{1/2}(S_R)->H^{-1/2}(S_R) with compact difference from
-(ell+1)/R. Thus the spherical expansion is on all angular modes.
Section 1 additionally checks the relevant fixed-argument asymptotic
and sign of its imaginary part.

CWGLS2012 Lemmas 2.5--2.6, p.105, give a smooth far field and its
limiting flux, with uniform
asymptotic w=e^{ikr}F_CW/r+O(r^{-2}) in three dimensions. Our convention
is F=4pi F_CW. Lemmas 2.7--2.8, p.106, give zero far-field/zero-flux
uniqueness on the connected exterior. All far-field limits below use
this conversion. For smooth traces on a separated sphere, (2.48)
also differentiates in angle, giving a bounded map from its H^{1/2}
trace to every fixed angular smooth norm, since the normal trace is
bounded in H^{-1/2}. These estimates justify differentiating the
complete far field after an H^1 shape differentiation.

Kirsch1993 Theorem 2.1 and (2.5), p.83, states, for a bounded connected
C^2 obstacle in dimension two or three, fixed incident plane and k,
and a real C^2 vector perturbation a, that the derivative of the far
field is the far field of the outgoing homogeneous solution with
trace -(a dot nu)partial_nu U. The defining derivative (2.4) is uniform
in observation direction. Its proof, pp.83--87, and Remark (a), p.88,
were read, including the pullback and material/Eulerian distinction;
the displayed trace in the p.83 scan was visually checked. Our two
original connected smooth obstacles and real smooth normal speeds
satisfy exactly these hypotheses. Section 1 retains the fixed-domain
derivation too; it also works for the single-obstacle statement when
the material has more than one component, since it uses only the
connected exterior and smooth compact walls. No topology or interior
nonresonance from a different range theorem is imported. The FF4
normalization simply multiplies this derivative by 4pi.

Finally, the integral Green potentials with L2 density have the claimed
finite-energy meaning without a hidden singular-kernel assumption.
For sigma in L2(Gamma_+), take the free single layer S_{Gamma_+}sigma.
Theorem 2.15 makes it H^1 locally across Gamma_+, because
L2 embeds continuously in H^{-1/2}. Its trace near Gamma_- is smooth,
by the positive gap. Add the outgoing correction with the negative of
that inner trace. The resulting field has zero inner trace, source
-sigma delta_{Gamma_+}, and is H^1 on bounded truncations; uniqueness
identifies it with integral G(z,x)sigma(x)dS_x. It has one common
H^{1/2} trace across Gamma_+, and its normal jump, exterior minus
shell, is -sigma in H^{-1/2}, as follows by applying the weak Green
formula on both sides. The L2-to-H^1 bound, trace bound, and separated
sphere far-field bound justify all L2 limits and products in Section 6.
They make no finite-energy assertion for the distributional multipliers
used only in Section 2.


## 1. Outgoing foundation and the limited shape derivative

We record the needed fixed-domain argument, with the analytic inputs
proved or precisely sourced in Section 0. It also reconstructs the
limited real shape derivative carried by Kirsch1993 Theorem 2.1.
No resonant interior Dirichlet operator is inverted. The historical
C054 fixed outgoing construction and fact 2abf707933a28273 were inspected
as provenance and overlap checks; their conclusions are not premises.

Choose R with closure(D_+) compactly inside B_R, and first consider any
one fixed obstacle D among the originals. Set X=B_R minus closure(D)
and V={w in H^1(X): w=0 on the complete inner wall}. The exact outgoing
Dirichlet-to-Neumann operator on S_R is diagonal on all spherical
harmonics of degree ell, orthonormal for surface measure on S_R, with entry

    T_ell=k h_ell'(kR)/h_ell(kR).

Here h_ell is the outgoing spherical Hankel function. Its real/imaginary
Wronskian gives

    Im T_ell=1/(k R^2 |h_ell(kR)|^2)>0.

There is no exceptional real k in its denominator. The fixed-argument
formula

    h_ell(z)=-i(2ell-1)!! z^(-ell-1) exp(iz) B_ell(z),
    B_ell(z)=sum_(j=0)^ell (-iz)^j/j!
                   product_(a=0)^(j-1) 2(ell-a)/(2ell-a)

shows T_ell=-(ell+1)/R+O(1/(ell+1)). For completeness, at fixed |z|<=M
each product is in [0,1]; its difference from 1 is bounded by
j(j-1)/(2ell) for j<=ell. The omitted tail of exp(-iz) has the same
O_M(1/ell) bound after bounding it by the sum of j^2 M^j/(ell j!).
Thus B_ell=exp(-iz)+O_M(1/ell), and Cauchy's formula on a slightly
larger disk gives the derivative estimate. Finitely many small ell
are bounded separately. Consequently T maps H^(1/2) to H^(-1/2), and
its difference from the diagonal map -(ell+1)/R is compact between
these spaces.

The form

    a(w,z)=integral_X(grad w dot grad conjugate(z)-k^2 w conjugate(z))
                  -<T gamma w,gamma z>

is a compact perturbation of the positive form
integral_X |grad w|^2+sum_(ell,m)(ell+1)|gamma w_(ell,m)|^2/R.
This positive form controls the H^1 norm: otherwise an H^1-normalized
sequence with gradient and outer trace tending to zero would have,
by compactness into L2, a limit constant on each component and with
zero outer trace. The truncated exterior X is connected. Indeed a path
in the connected full exterior can have each excursion outside B_R
replaced by a path in an obstacle-free spherical collar. The constant
limit is therefore zero, contradicting normalization. Compactness into
L2 follows in smooth boundary charts by a bounded extension and Fourier
tail truncation on a containing cube, or by Hunter Theorem 3.49(1) as
specialized in Section 0.1. The trace bound there supplies the upper
bound for the form.

The kernel of a is zero. A homogeneous solution is extended by its exact
outgoing spherical expansion. Its imaginary Green identity is
Im<T gamma w,gamma w>=0. The positive entries above force every outer
trace coefficient to be zero. The outgoing expansion is then zero
outside the sphere, and analytic continuation gives zero in the full
connected exterior. Interior analyticity can be reduced to that of
harmonic functions: exp(kt)w(x) is harmonic in (x,t) in four dimensions.
The finite-rank proof of the compact-perturbation implication in
Section 0.3 now makes a invertible as a map from V to its anti-dual.
This argument uses no inverse for a real interior Dirichlet operator.

Smooth boundary data are handled by a smooth collar lift; H^(1/2) data
by the bounded lift obtained in flattened charts from the Fourier
extension exp(-t sqrt(1+|xi|^2)). A compact volume or surface source is
a continuous functional on V in the cases used here. In particular a
density in L2(Gamma_+) defines a bounded H^1 dual functional by the trace
bound, so the same inverse gives a unique outgoing H^1 solution across
that surface. Smooth data give smooth solutions up to each separate
wall, using tangential difference quotients in flattened charts and the
equation to recover the second normal derivative, followed by iteration.
The same estimates give all fixed higher norms away from the source.

Here is the shape derivative actually required. Extend a real smooth h
to a smooth compactly supported vector field V_0 with V_0=h nu on the
wall, and with V_0=0 near S_R. For small real t, T_t=Id+t V_0 is a
diffeomorphism. Its pullback of the total field on T_t(D) has zero inner
trace and the same exterior forcing on S_R. The pulled-back coefficients
are

    A_t=det(DT_t)(DT_t)^(-1)(DT_t)^(-T),   n_t=det(DT_t).

They depend differentiably in t in the bounded form norm. The same
outgoing operator T occurs on S_R. Explicitly the pulled-back total
field solves a_t(u_t,z)=integral_(S_R)(partial_R p-Tp)conjugate(z);
this forcing is independent of t because V_0 vanishes near S_R. The inverse exists for small t by a
Neumann series about the fixed inverse, and differentiating that inverse
gives a derivative in H^1(X). The boundary estimates in Section 0.2 apply with bounds uniform for
small t: the pulled-back coefficients are uniformly positive and
bounded in each fixed smooth norm. In the equation for the difference
quotient, coefficient differences divided by t converge in every fixed
smooth norm. Starting with its H^1 convergence, the localized
Dirichlet estimates, successively at each derivative order, give
convergence in every fixed local smooth norm for the pulled-back
difference quotient. Outside the support of V_0 the equation has fixed
coefficients. In particular the bounded far-field map in Section 0.5
sends the differentiated outer trace to the uniform derivative of the
entire complex far field.
If dot u is the material derivative, the Eulerian derivative is

    v=dot u-V_0 dot grad U.

On compact fluid sets it satisfies Lv=0, by differentiating the fixed
physical equation. Outside the support of V_0 it is outgoing because
the incident p is fixed and the exact outer radiation condition was
differentiated. Its boundary trace is -h q: dot u has zero trace and
the tangential gradient of U on its zero wall is zero. Outgoing
uniqueness therefore identifies it with v_h in the statement. This
establishes the derivative for each needed real smooth direction; it
does not assume or construct a same-data deformation.

The hypothetical far-field equality has its usual precise consequence:
U_--U_+ is outgoing with zero complete far field on the connected G_+.
The spherical expansion and continuation just used make it zero there.
Since Gamma_+ is a positive distance inside G_-, its zero trace and
normal derivative are therefore those of the same smooth U on both
sides of Gamma_+. This proves the initial identification of r with
the actual outer-obstacle derivative, rather than an unrelated trace.

## 2. Green representation and the two adjoints

Define G(z,x)=Phi_k(z-x)+H(z,x), where Phi_k=exp(ik|z-x|)/(4pi|z-x|)
and H is the outgoing homogeneous correction with trace -Phi_k on the
complete inner boundary. The fixed inverse above proves its smoothness
up to a wall away from its pole. Applying Green's identity with two
small spheres about distinct poles and a large outer sphere gives
G(z,x)=G(x,z). At infinity the leading outgoing products cancel; the
remaining surface integral tends to zero. At each small sphere the
coefficient of the fundamental singularity fixes the sign.

For a smooth exterior Dirichlet solution v, the same identity between
G(x,.) and v gives

    v(x)=integral_(Gamma_-) v(y) partial_(nu_y)G(x,y) dS_y.

The normal of the fluid domain at its inner boundary is -nu_-, which
explains the positive sign with the material normal in this expression.
Taking v=-h q on that boundary proves (1). The two walls have a positive
gap, so P and every derivative needed here are smooth on their compact
product. All exchange of integrals and differentiation between those
walls is consequently justified, including distributional pairings.

The map h->v_h|Gamma_+ is injective on the full smooth real control
space: zero outer trace gives v_h=0 in G_+ by outgoing uniqueness,
then in G_- by continuation, hence hq=0 on Gamma_-. The nonzero set
of q is dense as proved in Section 3, so h=0. Its rank is infinite.
This does not imply infinite rank, or even nonzero rank, after taking
the phase projection that defines A.

For real h,f, substitution gives

    integral f A h
       =-integral_(Gamma_-) h(y)
          Im(q(y) integral_(Gamma_+) f(x) conjugate(r(x)) P(x,y) dS_x)dS_y.

Green symmetry identifies the inner integral with partial_(nu_-)W_f.
This is (2). A smooth kernel maps L2 boundedly into every fixed Sobolev
order; the compact surface embedding in Section 0.1 proves compactness
of A. More explicitly, Cauchy--Schwarz applied to each x derivative
of q(y)P(x,y) bounds the corresponding smooth target seminorm by
C times ||h||_L2. Thus S h=v_h|Gamma_+ extends to L2 controls and
||B(h,g)||_L2 <= ||S|| ||h||_L2+||r||_infinity ||g||_L2.
The target of B is complex L2 regarded as real. This bounded extension
uses the integral for v_h away from Gamma_-; it makes no H^1 trace
assertion at Gamma_- for an arbitrary L2 control h. Smooth controls
are dense in each source L2 space, so the original smooth ranges and
the extended ranges have identical L2 closures.

Likewise, for the real pairing of B(h,g) with lambda,

    Re integral B(h,g) conjugate(lambda)
      =-integral_(Gamma_-) h Re(q partial_(nu_-)Z_lambda)
          +integral_(Gamma_+) g Re(r conjugate(lambda)),

which proves (3). In particular the complex conjugation belongs on the
density in Z_lambda; replacing G by an unrecorded incoming inverse would
change this displayed convention.

An element is orthogonal to a Hilbert-space range exactly when its
adjoint is zero. Taking orthogonal complements a second time gives the
closure of that range. For the smooth spaces, a real continuous linear
functional on complex-valued smooth functions is uniquely represented
as Re<conjugate(lambda),w> with a complex distribution lambda. Applying
the same calculation gives the distributional transpose. The explicit locally convex separation proof in Section 0.4 gives
the smooth closure characterization. This says nothing about membership in a
nonclosed exact range.

On any patch r!=0, Re(r conjugate(lambda))=0 is equivalent locally to
lambda=i r f with f real, for functions or distributions. If this
representation holds globally with f in the stated scalar domain,
substitution gives Z_lambda=-i W_f and
-Re(-i q partial_nu W_f)=-Im(q partial_nu W_f). Thus B*(i r f)=(A*f,0).
This is not a reduction of the general B* kernel by local division:
f obtained from an L2 lambda may fail to be L2 near a zero of r, and
distributional pieces at such zeros remain in the full adjoint (3).
For example, a point distribution at r=0 automatically annihilates
multiplication by r in (3), but its first component still imposes the
point-control phase condition. In contrast A h at that point vanishes
for every h. The full operator has therefore kept a constraint that the
scalar projection alone loses.

## 3. Critical zeros and exact smooth matching

Neither q nor r vanishes identically on a nonempty open wall patch.
To justify the Cauchy statement used here and below, a Helmholtz field
with zero value and zero material-normal derivative on a smooth patch
extends by zero through that patch as a distributional homogeneous
solution. The interface terms in Green's identity vanish. The distributional regularity and harmonic-lift analyticity proved
and sourced in Section 0.2 make the extension analytic, and it is zero on an open side. Unique continuation therefore
makes the original field zero throughout its connected fluid domain.
Applied to U, this contradicts U=p+O(1/|x|) at infinity. At the outer
wall U is already an analytic fluid field on both sides, so the same
argument applies there. Thus the nonzero sets of q and r are open dense.

At a point r!=0, the equation A h=0 says conjugate(r)v_h is real. The
equation v_h+g r=0 then has exactly the real solution (4). If that
solution extends smoothly, the equality extends by continuity from the
dense nonzero set to every critical zero. Conversely any smooth global
matching pair necessarily gives that extension. This proves all parts
of the criterion, including uniqueness.

The complete first-order far-field interpretation is also exact. Let
v_g^+ be the actual outer-obstacle shape derivative, whose trace is
-g r on Gamma_+. If B(h,g)=0, then v_h and v_g^+ have the same trace
there, are both outgoing and homogeneous in G_+, and are equal by
exterior uniqueness. Their full far fields agree. Conversely equality
of these complete derivative far fields implies equality of the
fields on G_+ by Rellich and continuation, and hence B(h,g)=0 on the
whole outer wall. All paths used to define each separate derivative
are small ambient diffeomorphisms; there is no assertion that their
far fields agree at any nonzero parameter.

The distinction between vanishing and divisibility is not technical
wordplay: for smooth scalar functions of one coordinate, r(t)=t^2 and
v(t)=t satisfy Im(conjugate(r)v)=0 and v=0 wherever r=0, while -v/r=-1/t
does not extend smoothly. This is solely a test of the division
inference, not a proposed Helmholtz trace or physical counterpair.

Continuity of B between the smooth Frechet spaces makes ker B a closed
graph in the product. A projection of a closed graph need not be closed;
we do not infer that it is. The full real domain includes every h,
regardless of the zeros of q, and only the displayed matching criterion
restricts which h admits an outer velocity.

There is a useful precise special case at critical zeros. If r has real
rank two at a zero, (x,y)=(Re r,Im r) are smooth coordinates on the wall.
Write v_h=a+ib. The phase constraint is xb-ya=0. Setting x=0 shows
a(0,y)=0, including at y=0 by continuity. The integral form of the
one-variable Hadamard lemma gives a=x A with real smooth
A(x,y)=integral_0^1 partial_x a(tx,y)dt. The constraint then gives
b=y A first for x!=0 and then everywhere by continuity. Hence
v_h=(x+iy)A=r A, proving smooth real division. If every zero is
transverse these local quotients and the quotient on r!=0 agree on
overlaps and yield the global g=-A. This proves the explicitly
conditional refinement; it does not bypass any degenerate zero.

## 4. Complete-wall Green identities and common translations

Let V equal conjugate(U) on Omega and zero outside closure(D_+), as a
function on G_-. Since U has zero outer trace, this extension is H^1
locally and its only interior source in G_- is

    L V=-conjugate(r) delta_(Gamma_+).

Its complete inner Dirichlet trace is zero, and it is outgoing because
it vanishes near infinity. The Green potential W_1 has exactly the same
source and boundary trace, so uniqueness gives W_1=V. Its inner normal
derivative is conjugate(q). This proves A*1=0, including at all zeros.

Equation (3) with lambda=i r also gives B*(i r)=0. This is a nonzero
annihilator because r cannot vanish identically.

Independently, Green's identity between v_h and conjugate(U) on the
whole shell, with shell normals nu_+ and -nu_-, gives

    0=integral_(Gamma_+) v_h conjugate(r)
                    -integral_(Gamma_-) v_h conjugate(q).

Using the complete inner trace gives (5). Inserting v_h=-g r on the
complete outer wall gives (6). No sign was assigned to h or g and no
resonant eigenfield was projected away.

There is an optical-theorem calibration of this forced mode. Write F
for the common physical far field and F_v for that of any smooth outgoing
v with outer trace f_0. Green's identity on the complete outer exterior,
first with the plane conjugate(p) and then with the incoming field
conjugate(s_+), gives

    integral_(Gamma_+) f_0 conjugate(r)
        =F_v(d)-i k/(8pi^2) integral_(S^2) F_v conjugate(F).  (17)

To check the constant, the outgoing/incoming spherical Wronskian is
-2ik times the product of their leading coefficients, each normalized
by 4pi. The plane term is F_v(d), by the exterior Green representation
v=D f_0-S partial_nu v. For a shape derivative the left side is real,
so (17) is precisely the first variation of
Im F(d)=k||F||^2/(16pi^2). Thus the physical annihilator is an expected
source/flux constraint, not a newly obtained positivity contradiction.

For a common translation by t b, the physical total field is exactly

    U_t(x)=exp(ik t d dot b) U(x-tb).

Its incident part remains p. Differentiation yields
ik(d dot b)U-b dot grad U. Because U vanishes on each complete wall,
its gradient there is the corresponding normal derivative times the
normal. This proves the asserted traces on both walls, including zero
values at critical outer points. Its outgoing far field obtains the
factor exp(ik t(d-theta) dot b), from the radial asymptotic of x-tb.
Equation (7) follows by putting these velocities into (6) for every b.
These exact directions cannot be discarded by a putative injectivity
argument for B. They do not keep the common far field fixed.

For the axial rotations stated in part 3, R_t is orthogonal and fixes d.
The exact total field for the rotated obstacle is U_t(x)=U(R_t^{-1}x):
the Laplacian is rotation invariant, its complete boundary value is zero,
the incident part is exp(ik d dot R_t^{-1}x)=p(x), and its scattered
part is outgoing. Outgoing uniqueness identifies it with the physical
response. Differentiating at zero gives v=-(Kx) dot grad U and boundary
value -((Kx) dot nu_j)partial_nu_j U on each original wall. The two
traces therefore form a pair in ker B, including all critical points.
The large-radius expression has |R_t^{-1}x|=|x|, so its far field is
exactly F(R_t^{-1}theta). A compactly supported ambient extension equal
to Kx near both obstacles has the same normal velocities and derivative.
Rotations about an axis parallel to d through a point a have velocity
K(x-a), the sum of this axial velocity and the already retained constant
translation -Ka. No claim that this group orbit is the entire kernel,
or that its velocities are independent at a symmetric geometry, is made.

## 5. Boundary rank from the actual unit-plane source

First, q cannot have a constant complex phase on any nonempty open
patch where it is nonzero. If exp(-i beta)q is real there, then
Im(exp(-i beta)U) has zero value and zero normal derivative there.
The Cauchy argument in Section 3 makes that real Helmholtz field zero
on G_-. But along x=R d,

    Im(exp(-i beta)U(Rd))=sin(kR-beta)+O(1/R),

which is nonzero along arbitrarily large suitable R. This uses the
coefficient-one plane, not a freely adjustable incident field.

The same Cauchy and far-source argument applies to r on the outer
zero wall: it too has no constant complex phase on any nonempty
open patch where it is nonzero.

It follows that q(y)^2, y in any nonempty open Sigma, spans C over R.
Indeed, if a nonzero c made Im(c q^2)=0 throughout Sigma, choose a
connected smaller patch where q!=0. The phase q/|q| would belong to a
finite set of four values determined by c, and hence be constant on
that patch by continuity. This contradicts the preceding paragraph.
Thus two points have real-linearly-independent q^2 values. Smooth real
nonnegative bump functions of integral one in sufficiently small
neighborhoods of the two points have integrals against q^2 still
real-linearly independent. Fix such h_1,h_2, supported inside Sigma.

Only one Green asymptotic is required. For y in any fixed bounded part
of G_-, including smooth boundary derivatives,

    G(y,-R d)=exp(ikR)/(4pi R) [U(y)+O(1/R)].                 (15)

To derive it, expand the free pole Phi_k(y+Rd): its leading plane is
exp(ik d dot y). Its boundary correction, under the fixed bounded
outgoing inverse, has leading term s_-[p]. The boundary remainder is
O(1/R) in each fixed smooth norm after removal of exp(ikR)/(4pi R).
The inverse and boundary estimates preserve that bound. Green symmetry
then also gives (15) with the distant variable first. Differentiating
at y in Gamma_- supplies q(y) as the leading coefficient of P(-Rd,y).
Substitution into (1) proves (8), with no extra 4pi in FF4.

The two chosen controls have independent far-field coefficients at -d.
Therefore, as R tends to infinity,

    Im(v_(h_1)(-Rd) conjugate(v_(h_2)(-Rd)))
       =Im(F_(v_(h_1))(-d) conjugate(F_(v_(h_2))(-d)))
                                     /(16pi^2 R^2)+O(R^-3).

The leading constant is nonzero. Each v_h is analytic in G_-, and so
J is a nonzero real analytic function there. Its nonzero set is open
and dense, proving the rank-two assertion. This proof propagates in
the target fluid variable after fixing two real controls; it does not
assert rank two on every prescribed surface in that fluid.

There is also no rank-zero target point. Otherwise q(y)P(x,y)=0 for
all y in Sigma by testing against real smooth h. Since q!=0 on a
nonempty smaller patch, both the zero trace of G(x,.) and its normal
derivative vanish there. The Cauchy argument makes G(x,.) zero in
G_- minus {x}. This punctured domain is connected: paths avoiding one
point are obtained by a small-ball detour in three dimensions. Zero
throughout contradicts the nonzero fundamental singularity at x.
This proves rank at least one, even for controls in Sigma.

For the full control space, at a regular outer point translations
supply v_b(x)=-r(x)(b dot nu_+(x)), so its real span includes R r(x).
Consequently rank one there is exactly the phase-locking line stated.
At r=0, rank at least one still provides a control with v_h(x)!=0;
this prevents a matching g at that point, although the scalar A has
no pointwise information there. Neither diagnostic excludes the fixed
pair itself: it concerns a changed obstacle.

## 6. Radiation, unweighted cancellations, and the full shell sector

By Section 0.5, W_f is H^1 on bounded truncations, has one common
H^{1/2} trace across Gamma_+, is zero on Gamma_-, and solves
L W_f=-sigma delta_(Gamma_+) for sigma=f conjugate(r). Its normal
jump, exterior minus shell with nu_+, is -sigma in H^{-1/2}.
Apply the weak energy identity on G_- truncated by S_R, with W_f
as the test function and the surface source retained. The inner
trace is zero, so its imaginary part is

    Im integral_(S_R) conjugate(W_f) partial_R W_f
                    =-Im integral_(Gamma_+) sigma conjugate(w_f)
                    = Im integral_(Gamma_+) f r w_f.

The outgoing expansion makes the limit of the left side
k ||mathcal F_f||^2/(16pi^2). This proves (9). Smooth approximation of
L2 f proves the same formula there: the outgoing variational inverse
gives H^1 convergence on the truncation, the trace bound gives L2
convergence on Gamma_+, and the far-field expansion on a separated
sphere is a bounded map. Products on the right therefore converge.

Applying (15) with source x in Gamma_+ gives

    mathcal F_f(-d)=integral_(Gamma_+) f(x) conjugate(r(x)) U(x) dS_x=0.

This proves (10). It does not give any angular derivatives or other
columns. In particular a smooth angular function with one zero need
not vanish identically.

Within the shell, W_f is homogeneous and has zero inner trace. Green's
identity against U and, separately, conjugate(U), both zero on both
walls, gives

    integral_(Gamma_+) r w_f=0,
    integral_(Gamma_+) conjugate(r) w_f=0.                    (16)

All inner terms are zero because both factors there have zero value.
These are complete-wall identities, not local approximations. They
do not cancel the factor f in (9). Since W_1 is the compact shell
field, its outer trace and far field vanish and A*1=0. Thus replacing
f by f+c, with c real, leaves A*f, w_f and mathcal F_f unchanged;
(16) also verifies directly that the pairing in (9) is unchanged.

Now suppose f is in K_0. Zero far field and outgoing uniqueness give
W_f=0 on the whole connected G_+. Its trace on Gamma_+ is zero, while
its trace on Gamma_- already is zero. Hence e=W_f|Omega belongs to
E_C. Homogeneous smooth-boundary Dirichlet regularity makes e smooth
up to each complete wall, including at a resonant k. The normal jump
with zero exterior field says

    r_e=f conjugate(r).

The inner adjoint equation is Im(q q_e)=0. Thus e lies in E_U.
If e=0 then W_f=0 everywhere, and the jump gives f conjugate(r)=0;
this is exactly Z_r. Conversely every f in Z_r has W_f=0 and is
in K_0.

Conversely let e in E_U with the stated real L2 f. Extend e by zero
from the shell into G_+. It is H^1, has zero inner trace, and has
source -r_e delta_(Gamma_+)=-f conjugate(r) delta_(Gamma_+). The
unique outgoing solution is W_f. It is zero outside D_+, so its
far field is zero; its inner phase condition says A*f=0. This proves
the isomorphism (11), including surjectivity and the exact critical-zero
kernel Z_r. The density f is not divided by r at any zero.

The eigenspace E_R is finite dimensional. If it contained infinitely
many orthonormal L2 eigenfunctions, their H^1 norms would be bounded
because their Dirichlet energies are k^2; compactness H_0^1->L2 on
the bounded smooth shell would contradict orthonormality. Let m be
its dimension. The real subspace E_U of E_C has no nonzero vector
whose multiple by i is also in E_U. Indeed if r_e=f conjugate(r)
and i r_e=g conjugate(r) for real f,g, then r_e=0 on the open dense
set r!=0, hence everywhere by smoothness. The zero extension of e
through the outer wall now has zero Cauchy interface data and is a
homogeneous solution in G_-, zero near infinity, hence zero. Thus
E_U intersect i E_U={0}. It follows that 2 dim_R E_U<=2m, proving
the preliminary dimension bound. A smooth f in Z_r vanishes on the dense set
r!=0 and is therefore zero. For smooth f the remaining divisibility
condition is exactly smooth multiplication, with no replacement by
a measurable or formal quotient.

This classification has not assumed that every annihilator radiates
zero. The unproved implication is precisely that (2) would force the
right side of (9) to vanish. Neither (10) nor (16) supplies it.

The same argument gives an undivided statement for the FULL B* domain.
For arbitrary complex lambda in L2, Z_lambda has density
sigma=conjugate(lambda). The preceding energy calculation gives

    k||mathcal Z_lambda||^2/(16pi^2)=Im integral lambda z_lambda,

and (15) gives mathcal Z_lambda(-d)=0 because U=0 on Gamma_+.
Suppose B*lambda=0 and this radiation norm is zero. Exterior uniqueness
makes Z_lambda zero outside D_+, and e=Z_lambda|Omega lies in E_C.
The jump gives r_e=conjugate(lambda). The two adjoint equations become
Re(q q_e)=0 and Re(r r_e)=0. Conversely an e in E_B with these two
conditions, extended by zero outward, is Z_lambda for
lambda=conjugate(r_e) and belongs to the nonradiating kernel of B*.
The map is injective because a zero e gives zero whole Z_lambda and
then zero source density. It is surjective by this construction.

If both e and i e belong to E_B, the two real outer conditions imply
r r_e=0. Since r!=0 on an open dense set and r_e is smooth, r_e=0
on the entire outer wall. Its zero Cauchy extension again gives e=0.
Thus E_B has zero intersection with i E_B and real dimension at most m.
Every nonradiating L2 multiplier lambda is consequently smooth, being
conjugate(r_e). This conclusion did not divide lambda by r, so it also
keeps multipliers for which the putative f=lambda/(i r) is not L2.
General distributional multipliers in the smooth transpose are not
being assigned an unproved finite-energy interpretation.

The actual unit-plane source makes both dimension bounds strict.
We give the finite-dimensional argument without a multiplicity
restriction. Let V stand for E_U or E_B and suppose dim_R V=m.
Its zero intersection with iV implies that a real basis e_1,...,e_m
of V is a complex basis of the FULL E_C: separating real and imaginary
coefficients in a complex linear relation proves independence. Since
the shell equation and boundary conditions are real, there is a fixed
complex matrix C with

    conjugate(e_j)=sum_l C_(lj) e_l.

On an open patch r!=0, write r_(e_j)=a conjugate(r) f_j, where each
f_j is real smooth. Here a=1 for E_U and a=i for E_B. For E_U the
initial L2 quotient agrees on this patch with the smooth quotient of
the two normal derivatives, so this assertion loses no domain.
Let f be the column vector of the f_j. Taking outer normal derivatives
of the fixed conjugation matrix identity gives

    C^T f=(conjugate(a)/a)(r/conjugate(r)) f.                 (19)

This vector f is nonzero at every point of the patch. In E_U, the
field conjugate(U) belongs to V and has outer derivative conjugate(r),
so its real basis combination has f equal to the constant 1. In E_B,
-i conjugate(U) belongs to V and its coefficient is the constant -1
when a=i. Thus not all f_j can vanish where r!=0.

It follows from (19) that (conjugate(a)/a)(r/conjugate(r)) belongs to
the finite spectrum of the single fixed matrix C^T at every point of
the patch. Continuity makes it constant on any connected smaller
patch. Hence r has constant phase there: after choosing a continuous
local phase, a constant value of exp(2i phase) leaves only a discrete
choice for that phase. This contradicts the actual-plane argument
at the start of Section 5. Therefore dim_R E_U and dim_R E_B are
both at most m-1, as stated. If m=2, their respective nonzero physical
modes fill these spaces, proving the conditional one-dimensional
corollaries. This uses conjugation of the real COMPLETE shell
eigenspace, not any unproved conjugation closure of its incident image.

If one could prove the vanishing of this energy for every full B*
annihilator, the Hilbert range-closure theorem from Section 2 would
give codimension at most m-1 for closure range(B). The scalar A*
question is its restriction lambda=i r f. Neither implication is
proved by the unweighted identities or the single backward zero.

## 7. Collar reconstruction and its complete-wall limit

Let t be the material-normal distance into G_- and write the Laplacian
in Fermi coordinates as partial_t^2+b(y,t)partial_t+Delta_(Gamma_t).
Set b_0=b(y,0), b_1=partial_t b(y,0). For any smooth homogeneous
Dirichlet field Z with normal derivative s, the equation at t=0 and
its first t derivative give

    Z=t s-(b_0/2)t^2 s
       +(t^3/6)[(b_0^2-b_1-k^2)s-Delta_Gamma s]+O(t^4).

The identical formula holds for U with s replaced by q. There is no
term from partial_t Delta_(Gamma_t) applied to the zero trace: all
of its tangential derivatives are zero. Multiplying the two formulas,

    U Z=t^2 q s-b_0 t^3 q s
      +t^4[(7b_0^2/12-b_1/3-k^2/3)q s
                        -(q Delta s+s Delta q)/6]+O(t^5).

If Im(c q s)=0 on the patch, the t^2 and t^3 imaginary coefficients
vanish. Applying Delta_Gamma to that same real identity gives

    Im(c(q Delta s+s Delta q))
                  =-2 Im(c grad q dot grad s),

which proves (12). All expansions are finite Taylor formulas for
actual smooth fields, uniform on compact subpatches. No analytic wall
or convergent infinite jet series is used.

For A*f=0 and q!=0, s=partial_nu W_f satisfies q s real, so
mu=s/conjugate(q) is real smooth there. Then

    Im(grad q dot grad(mu conjugate(q)))
       =Im(conjugate(q) grad q) dot grad mu=j_q dot grad mu,

because mu grad q dot grad conjugate(q) is real. This proves (13).
If this real mu extends smoothly across the complete closed wall,
surface integration by parts proves (14). Multiplication by the
parallel-surface Jacobian does not change this leading imaginary
coefficient, since the lower imaginary coefficients already vanish.

The source does not supply div_Gamma j_q=0. In fact direct use of the
same expansion for U gives the normal phase current

    Im(conjugate(U)partial_t U)
           =-(t^3/3) div_Gamma j_q+O(t^4).

Its divergence cancels the leading tangential phase current
t^2 j_q in the ordinary conservation law div Im(conjugate(U)grad U)=0.
Thus that conservation law retains, rather than deletes, the weighted
divergence in (14). If division by q fails at a critical zero, even
the global rewrite (14) is unavailable; the undivided (12) remains valid.

A minimal exact local test makes the loss in the proposed C054 transfer
explicit. In flat coordinates (y_1,y_2,t), choose a,b>0 with a+b<k and
put kappa_0^2=k^2-a^2, kappa_1^2=k^2-(b-a)^2,
kappa_2^2=k^2-(a+b)^2. The local fields

    U_0=exp(i a y_1) sin(kappa_0 t)/kappa_0,
    Z_0=( exp(i(b-a)y_1) sin(kappa_1 t)/kappa_1
                 +exp(-i(b+a)y_1) sin(kappa_2 t)/kappa_2 )/2

solve Helmholtz and vanish on t=0. Their normal derivatives satisfy
q_0 s_0=cos(b y_1), which is real. Nevertheless

    Im(U_0 Z_0)=-(ab/3)t^4 sin(b y_1)+O(t^6),

which is nonzero on appropriate collar points. This is only a local
logical countertest to boundary-phase-locking implying collar-phase-
locking. These fields are not claimed to be the original outgoing
plane response, a complete closed-wall example, or a physical pair.
No global counterexample-construction direction is opened.

## 8. What transfers and what is still missing

For historical comparison only, the source-control mechanism of C054
concerns the product U(z)G(x,z) with z in an open fluid source set: a real analytic identity there continues to infinity and
the unit-plane outgoing phase contradicts a fixed real line. Boundary
control instead samples q(y)partial_(nu_y)G(x,y) with y constrained to
the wall. Equation (12) shows exactly why the leading normal trace
does not carry that fluid identity. The genuine conclusion proved in
Section 5 uses a different argument: the backwards outgoing expansion
produces q^2, whose phase is controlled by the original incident plane.

The full cross-wall map A imposes yet another question. Its physical
constant annihilator is present even before any rank calculation, and
its full matching domain contains the smooth divisibility and critical
zeros of Section 3. An open dense rank-two subset of the fluid does
not force a specified complete two-dimensional zero wall to meet that
subset; a proper analytic zero set can contain a hypersurface. We have
not proved that the exceptional set does, or does not, contain the
actual Gamma_+ in a hypothetical pair.

For a radiating adjoint candidate, the first unsolved complete physical
pairing is the weighted expression in (9). The available complete-wall
Green identities give (16), with no factor f, and the actual plane
gives the single radiation zero (10). The collar equation gives a
signed transport term, not a nonnegative quantity forcing (9) to zero.
These are precise failed transfers, not a proof that a different
source argument cannot control that pairing.

Even a proof that A has only the expected finite cokernel, or that
real controls break equality at every outer point, would still be
infinitesimal control information. It would not eliminate an isolated
equal-data original pair. No same-data path is supplied by finite
fibers, the shape derivative, or the common translations. General
N, X, CB and SC uniqueness remain open.

## intuition
A single fixed physical incident plane forces a constant adjoint mode and full patch backscatter rank, while the complete real adjoint retains smooth divisibility, all shell resonances, and a still-unresolved weighted radiation pairing. This is an intermediate boundary-control result, not a uniqueness theorem.

codex
The cited fact has the required strict-nesting scope and no unproved narrowing assumption in its statement. The sphere estimates, shell identification, and spectral-window argument check out so far. I’m now checking the lift equations and source signs.
codex
The lift, background, and source identities are consistent, including the FF4 normalization and the signs in the ambient residual equation. The phase-rank and diverging-response estimates also check out. I’m now examining the two diagnostics, especially the prescribed physical target construction.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc "rg --files ../fact_graph -g '*glossary*' -g '*symbol*'" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 1 in 0ms:
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
exec
/bin/bash -lc "sed -n '1,330p' ../fact_graph/facts/ccec61f8b1a236b2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: ccec61f8b1a236b2
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Precisely specialized in proof Section 0: exterior/Sommerfeld definitions (2.9), (2.12), pp.104–105; far-field, flux and Rellich Lemmas 2.5–2.8, pp.105–106; exterior Dirichlet existence/uniqueness Theorem 2.10, p.106; layer bounds Theorem 2.15, p.110; representation Theorem 2.21/(2.48), p.117; compact surface embeddings and combined-potential invertibility Theorem 2.27/Corollary 2.28, pp.126–127; bounded exterior normal map Theorem 2.31, p.129; Lipschitz-open-set conventions pp.273–275; trace/lift, duality, zero-trace kernel and weak Green formula Appendix A.4/(A.24), (A.27)–(A.29), pp.279–281. The p.280 printed H^2=W_2^1 typo is explicitly disclosed; the needed weak-normal map on H^1 with L2 Laplacian is directly proved. No separately uninspected McLean passage is claimed. FF4 conversion is computed in the proof.", "journal": "Acta Numerica 21, 89–305", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Precisely specialized in proof Section 0: harmonic analyticity Theorem 2.10 and connected continuation Corollary 2.11, pp.24–25; compact embeddings Theorem 3.45/proof pp.73–74 and Theorem 3.49(1) p.76, with smooth-domain extension discussion p.75; real symmetric uniformly elliptic divergence-form setup (4.34)–(4.37), pp.110–111, difference-quotient proof Theorem 4.27 pp.112–114, boundary flattening and zero-Dirichlet regularity Theorems 4.30–4.31 pp.114–116; Fourier/Parseval Theorem 5.71 p.171 and Fourier Sobolev definition including negative orders, Definition 5.74/discussion pp.172–173. Real and imaginary parts, localized zero traces, smooth pullback coefficients and the Helmholtz mass term are checked explicitly. Original online passages were opened; a full local PDF archive is not claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Author revision 18 June 2014"}, {"key": "Kirsch1993", "authors": ["Andreas Kirsch"], "title": "The domain derivative and two applications in inverse scattering theory", "year": 1993, "doi": "10.1088/0266-5611/9/1/005", "cited_for": "Bounded connected C2 obstacle, fixed incident plane and k, real C2 vector perturbation: Theorem 2.1 and (2.4)–(2.5), p.83, with full proof pp.83–87, give the uniform far-field derivative as the outgoing field with trace -(a dot nu)partial_nu U. Exact spherical outgoing normal map (2.7) and compact zero-frequency comparison, p.84. The original setup p.82 and remarks p.88 were inspected; Lemma 2.2's finite-zero wording and complex dense-range assertions are not imported. Proof Section 1 additionally reconstructs the fixed-domain derivative and inverse.", "journal": "Inverse Problems 9, 81–96", "url": "https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf"}]
---

## statement
# Real boundary controls at an original nested matching pair

This is an intermediate real boundary-control proposition. It does not
assert exclusion of a fixed matching pair or general CB uniqueness.

Fix k>0 and d in S^2 before choosing the obstacles, and set
p(x)=exp(ik d dot x), with coefficient one. Let D_- and D_+ be nonempty
bounded open subsets of R^3 with complete one-sided embedded C-infinity
boundaries Gamma_- and Gamma_+. Each material, its entire boundary, and
its own exterior G_±=R^3 minus closure(D_±) are connected. Assume
closure(D_-) is compactly contained in D_+; these are the original CB
obstacles. Let U_±=p+s_± solve (Delta+k^2)U_±=0 in G_± and U_±=0 on
Gamma_±, with s_± outgoing. Suppose their complete complex far fields
agree at every theta in S^2 in the convention
s(R theta)=exp(ikR) F(theta)/(4 pi R)+O(R^-2).
Let U=U_-[p]. Thus U=0 on both complete walls and U=U_+[p] outside D_+.
Put Omega=D_+ minus closure(D_-), L=Delta+k^2, and

    q=partial_(nu_-)U on Gamma_-,    r=partial_(nu_+)U on Gamma_+,

where both normals point from the respective material into its own fluid.
Let G(z,x) be the outgoing Dirichlet Green function for G_-, normalized
by L_z G(z,x)=-delta_x, and set

    P(x,y)=partial_(nu_y)G(x,y),  x in Gamma_+, y in Gamma_-.

For every h in C-infinity(Gamma_-;R), let v_h be the unique outgoing
solution with Lv_h=0 in G_- and complete trace v_h=-h q on Gamma_-.
Define the real linear maps

    A h=Im(conjugate(r) v_h|Gamma_+),
    B(h,g)=v_h|Gamma_+ + g r,  g in C-infinity(Gamma_+;R).

All integrals below use the induced surface area measure. C-infinity
spaces have their usual Frechet topology. A complex L2 space used as a
target of a real operator has the real inner product
Re integral a conjugate(b); a product of real L2 spaces has the sum
inner product. A real distribution on a compact wall is a continuous
real linear functional on its real smooth functions. Complex
distributions and their conjugates are defined by complexification.

## Proposition

1. **Exact adjoints and ranges.** The trace is

       v_h(x)=-integral_(Gamma_-) h(y) q(y) P(x,y) dS_y.       (1)

   Consequently A has a smooth real kernel and extends compactly from
   real L2(Gamma_-) to real L2(Gamma_+). The integral in (1), evaluated
   away from Gamma_-, extends the cross-wall trace to real L2 h.
   Multiplication g->g r is bounded on L2, so B extends boundedly as

       B:L2(Gamma_-;R) x L2(Gamma_+;R) -> L2(Gamma_+;C),

   with its target regarded as real. Compactness of B is not asserted.
   For real f in L2(Gamma_+), put

       W_f(z)=integral_(Gamma_+) G(z,x) f(x) conjugate(r(x)) dS_x.

   Its real L2 adjoint is

       A* f=-Im(q partial_(nu_-)W_f).                         (2)

   For complex lambda in L2(Gamma_+), put
   Z_lambda(z)=integral G(z,x) conjugate(lambda(x)) dS_x.
   Then the real Hilbert adjoint on the just specified product domain is

       B*lambda=(-Re(q partial_(nu_-)Z_lambda),
                         Re(r conjugate(lambda))).          (3)

   The L2 closures of the ranges are exactly the orthogonal complements
   of these kernels; the smooth ranges have the same L2 closures as
   the extended L2 ranges. For C-infinity range closure the same
   formulas hold with distributional transposes and all real/complex
   distributions on Gamma_+ as the dual variables. In this assertion
   W_f and Z_lambda near Gamma_- are distributional pairings with the
   smooth, separated Green kernel; Re and Im of distributions and
   multiplication by smooth q,r are taken distributionally. No trace
   on Gamma_+ or finite-energy potential is claimed for an arbitrary
   distributional multiplier. On the open set r!=0, the second
   equation in (3) locally means lambda=i r f with f real. If lambda=i r f
   holds globally with real f in the stated scalar domain, then
   B*(i r f)=(A*f,0). A local quotient need not extend in that domain;
   in particular a quotient of an L2 lambda need not be in L2 near a
   zero of r. No critical-zero distribution is deleted, and no local
   parametrization is substituted for the full adjoint (3). These
   closure statements do not assert exact solvability.

2. **The full smooth matching domain.** B(h,g)=0 is equivalent to equality
   of the complete first shape derivatives of the two far fields, with
   the original k,d and coefficient-one p fixed. It does not assert an
   equal-data path. Precisely, for real compactly supported smooth
   ambient vector fields V_- and V_+ whose normal components on the
   respective walls are h and g, let D_j(t)=(Id+t V_j)(D_j) for small
   real t. Each full complex FF4 far field is differentiable at t=0
   uniformly in observation direction, its derivative depends only on
   that normal component, and the stated equality concerns these two
   derivatives at zero. The set r!=0 is dense in Gamma_+.
   A given real smooth h admits a real smooth g with B(h,g)=0 if and only
   if A h=0 and the real function

       g=-Re(conjugate(r)v_h)/|r|^2 on {r!=0}                (4)

   has a smooth extension to the whole Gamma_+. That extension is unique
   and the equality B(h,g)=0 holds also at every zero of r. In particular
   v_h=0 is necessary at these zeros; it alone does not certify (4).
   The graph ker B in the product C-infinity spaces is closed. No
   closedness of its projection to h, or of the smooth module
   r C-infinity(Gamma_+;R), is asserted.

   Under the additional explicit hypothesis that every zero of r is
   transverse as a map Gamma_+->C=R^2, A h=0 is sufficient for smooth
   matching. In that case the matching domain is exactly ker A. No
   transversality of the actual r is assumed in the general assertion.

3. **A forced physical annihilator and the retained translations.** One has

       W_1=conjugate(U) in Omega,       W_1=0 outside closure(D_+),
       A*1=0,                          B*(i r)=0,
       integral_(Gamma_+) conjugate(r) v_h
                      =-integral_(Gamma_-) h |q|^2 in R.      (5)

   Thus range(A) is contained in the mean-zero real functions. Every
   pair in ker B obeys

       integral_(Gamma_+) g |r|^2=integral_(Gamma_-) h |q|^2.  (6)

   For each constant real b in R^3, the pair
   (h,g)=(b dot nu_-,b dot nu_+) belongs to ker B, including at zeros of r.
   Its field is v_h=ik(d dot b)U-b dot grad U. This is the derivative of
   common translations, whose common far field changes by the factor
   exp(ik t(d-theta) dot b). Equality, rather than the common datum, is
   preserved. In particular

       integral_(Gamma_+) nu_+ |r|^2
                      =integral_(Gamma_-) nu_- |q|^2.         (7)

   Axial rotations are retained as well. For every real skew-symmetric
   3 by 3 matrix K with Kd=0, put R_t=exp(tK). The normal velocities
   h=(Kx) dot nu_- and g=(Kx) dot nu_+ belong to ker B and have
   field v_h=-(Kx) dot grad U. The common far field of the rotated
   pair R_t D_-,R_t D_+ is F(R_t^{-1}theta). This preserves equality
   of the two data. These rotations and translations are not asserted
   to exhaust ker B, nor to give independent nonzero normal velocities
   when a geometry has a stabilizer.

4. **An actual source-sensitive rank statement.** For any nonempty open
   patch Sigma of the complete Gamma_-, the real map

       h in C_c-infinity(Sigma;R) -> F_(v_h)(-d)
                          =-integral_Sigma h q^2             (8)

   is onto C. Here F_(v_h) is the FF4 far field of the mathematical
   shape derivative v_h, not an added measurement. There are two fixed
   real smooth controls h_1,h_2 supported in Sigma such that

       J(x)=Im(v_(h_1)(x) conjugate(v_(h_2)(x)))

   is a nonzero real analytic function on G_-. Therefore point evaluation
   h->v_h(x) has real rank two on an open dense subset of G_-, and its
   exceptional set is contained in the proper real analytic zero set of J.
   At every point of G_- this evaluation has rank at least one.
   This does NOT show that Gamma_+ meets the rank-two subset. For the FULL
   control space C-infinity(Gamma_-;R), at a regular outer point r(x)!=0,
   rank one means precisely range={real multiples
   of r(x)}, since common translations supply a nonzero such value.
   At r(x)=0, A h(x)=0 for all h, although some real h has v_h(x)!=0.

   More precisely, the patch/backscatter, generic-fluid and
   rank-at-least-one statements also hold with D_- replaced by any
   nonempty bounded open D in R^3 with complete one-sided embedded
   C-infinity boundary Gamma and connected exterior
   G=R^3 minus closure(D). Fix the same arbitrary k>0,d in S^2 and
   coefficient-one p; let U=p+s be its complete sound-soft outgoing
   response, q=partial_nu U, and v_h the outgoing field with trace
   -h q, where nu points out of D. For every nonempty open
   Sigma subset Gamma, real controls in C_c-infinity(Sigma) satisfy
   (8) and the two ensuing fluid-rank conclusions on G. This assertion
   requires no nested pair, no matching far fields, and no connectedness
   of the material or of its boundary beyond the stated connected
   exterior. It asserts none of the cross-wall conclusions without
   their pair hypotheses.

5. **The exact radiation pairing left by the adjoint.** Put
   w_f=W_f|Gamma_+ and let mathcal F_f be the FF4 far field of W_f. For
   all real f in L2(Gamma_+),

       (k/(16 pi^2)) ||mathcal F_f||_(L2(S^2))^2
                    =Im integral_(Gamma_+) f r w_f,          (9)
       mathcal F_f(-d)=0.                                   (10)

   Also integral r w_f=integral conjugate(r) w_f=0, both over Gamma_+.
   Thus the weighted pairing in (9), unlike these unweighted pairings,
   is the first unresolved physical quantity for an adjoint annihilator.
   Adding a real constant to f changes neither A*f nor mathcal F_f,
   w_f, or the pairing in (9).

   W_f has zero inner trace and satisfies
   L W_f=-f conjugate(r) delta_(Gamma_+) in G_-; its outer normal jump
   (exterior derivative minus shell derivative) is -f conjugate(r).
   Formula (10) uses only the specified incident plane and its outgoing
   Green reciprocity. It is a single angular zero, not zero far field.

   Here is the full finite-dimensional part of this obstruction. Let
   E_R={e in H_0^1(Omega;R): Le=0}, m=dim_R E_R, and E_C its complexification.
   For e in E_C put q_e=partial_(nu_-)e and r_e=partial_(nu_+)e. Define

       K_0={f in ker A*: mathcal F_f=0},
       Z_r={f in L2(Gamma_+;R): f conjugate(r)=0 a.e.},
       E_U={e in E_C: r_e=f conjugate(r) for some real L2 f,
                                   Im(q q_e)=0 on Gamma_-}.

   Then f -> W_f|Omega induces a real linear isomorphism

       K_0/Z_r  -> E_U,               dim_R E_U <= m-1.       (11)

   The entire eigenspace E_C is retained. With smooth f, division at
   zeros of r must be smooth in the condition r_e=f conjugate(r), and
   Z_r contains no nonzero smooth function. The mode f=1 corresponds
   to e=conjugate(U)|Omega. Thus the nonradiating annihilators are
   explicitly classified, whereas possible radiating annihilators are
   measured by the nonnegative expression in (9).

   The corresponding FULL operator statement requires no division by r.
   For complex lambda in L2, write z_lambda=Z_lambda|Gamma_+ and
   mathcal Z_lambda for its FF4 far field. Then

       k||mathcal Z_lambda||^2/(16pi^2)
                    =Im integral_(Gamma_+) lambda z_lambda,
       mathcal Z_lambda(-d)=0.                               (18)

   Put

       E_B={e in E_C: Re(q q_e)=0 on Gamma_-,
                            Re(r r_e)=0 on Gamma_+}.

   The nonradiating part of ker B* is real-linearly isomorphic to E_B
   by lambda->Z_lambda|Omega, with inverse lambda=conjugate(r_e).
   In particular its real dimension is at most m-1, with no zero-density
   quotient and no restriction at the zeros of r. Its mode lambda=i r
   corresponds to e=-i conjugate(U). This is an L2 statement; the
   distributional range criterion in part 1 remains in full force.

   The strict deficit in both bounds uses the actual plane: r cannot
   have constant complex phase on an open nonzero outer-wall patch.
   In the explicitly conditional case m=2, the nonradiating kernel of
   B* is exactly R(i r), and K_0/Z_r is exactly the constant mode. No
   multiplicity-two hypothesis is imposed in the general proposition.

6. **The first possible collar defect.** Let Z be any smooth Helmholtz
   field in an exterior collar of Gamma_-, zero on that wall, and put
   s=partial_(nu_-)Z. In Fermi coordinates z=y+t nu_-(y), suppose
   Im(c q s)=0 on a wall patch for a fixed nonzero c in C. Then

       Im(c U(y+t nu_-) Z(y+t nu_-))
           =(t^4/3) Im(c grad_Gamma q dot grad_Gamma s)+O(t^5). (12)

   The coefficient is the first possible nonzero defect, not a claim
   that it never vanishes. In particular for Z=W_f and A*f=0, on each
   open patch q!=0 one can write s=mu conjugate(q) with mu real smooth,
   and the coefficient is

       (1/3) j_q dot grad_Gamma mu,
       j_q=Im(conjugate(q) grad_Gamma q).                     (13)

   If such a real smooth mu exists over the whole closed inner wall,
   its integrated coefficient is

       -(1/3) integral_(Gamma_-) mu div_Gamma j_q.            (14)

   No such global division by q is assumed in (2) or (11).

## Exact scope and the next question

The proposition retains the actual fixed plane, outgoing inverse, both
original complete walls, every shell mode, all critical zeros, and the
full real control domain. It gives a forced cokernel mode and genuine
rank two at backscatter and at generic fluid points. It does not prove
rank two on the complete outer wall or density of range(A) in mean-zero
functions. A hypothetical isolated matching pair remains compatible
with every asserted conclusion.

The precise next source-sensitive question for the FULL L2 adjoint is
whether B*lambda=0 forces the radiation pairing in (18) to vanish.
Its scalar restriction lambda=i r f is whether A*f=0 forces (9) to
vanish. A positive answer to the full question would give codimension
at most m-1 for the closure of range(B); the scalar answer gives the
finite-dimensional statement modulo Z_r in (11). Neither would be a
fixed-pair exclusion. The present proof establishes neither implication
nor an alternative fixed-pair consumer. No same-data path is inferred
from finite fibers or derivatives.

## proof
# Proof of the real boundary-control proposition

This proof accompanies the submitted real boundary-control statement.
Its standard analytic inputs, exact sources, and hypothesis checks are
given in Section 0, followed by the complete control argument.

The argument is on the original complete domains. It does not prescribe
new physical sources or differentiate an unprovided incident column.
In particular every occurrence of the physical total field U uses the
one fixed coefficient-one incident plane p.

## 0. Analytic inputs, sources, and limited proofs

This proof uses standard analysis. It is not claimed to be independent of
all external theorems. The carrying sources below were opened at the
stated passages, with their definitions, before this submission. The
mathematical statements actually used and their specialization are given
here. Project fact 2abf707933a28273 was read for overlap and for its source
register; none of its operator conclusions is a premise of this proof.
There are consequently no fact-graph predecessors. Historical C054 and
the Kress/IKS discussions are provenance/comparison only.

The two original walls are compact, disjoint, smooth, and positively
separated. Every bounded truncation used below is a smooth open set with
finitely many boundary components. The exterior is connected. All
constants may depend on the fixed geometry and fixed positive k; no
uniform geometric, spectral, or frequency bound is asserted.

exec
/bin/bash -lc "rg -n -A 8 '"'^## Do not cite'"' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
78:## Do not cite / superseded
79-
80-- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
81-- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
82-- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
83-- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。
84-
85-## 当前 main 已接收启动指令
86-

web search: 
web search: Rellich's lemma in three dimensions: an outgoing solution of the Helmholtz equation in the exterior of a bounded obstacle with vanishing far-field pattern is identically zero in its connected exterior.
web search: 
web search: https://oa.tib.eu/renate/server/api/core/bitstreams/acadb14e-dce1-496a-9971-0ac6d5e852fa/content
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

web search: 
web search: "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering" "pdf" ...
web search: 
web search: https://people.math.ethz.ch/~grsam/FS17/MatBiomedImag/MatBiomedImagLecturenotes.pdf
web search: 
web search: 'Lemma 3.28'
web search: 
web search: 
codex
The prescribed-target construction checks out: it supplies two exterior-realizable modes with independent phases and preserves the full operator identity. Both diagnostics support only the stated channel limitation. I found no mathematical error or unresolved gap and am preparing the verification JSON.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T013002Z_f8a9d50c738c/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T013002Z_f8a9d50c738c/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T013002Z_f8a9d50c738c/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a9e379baa86883ece4f7cf6a77ed44081bf1296c
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T013002Z_f8a9d50c738c/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sequentially through Sections 1–10 under the explicit hypotheses (S1). No critical error or unresolved gap was found. The fixed-sphere multiplier calculation establishes the required sign, boundedness and extension estimates. Compactness and min-max give the uniformly finite complete spectral window; retaining all eigenvalues at most 2K gives the full complementary inverse with bound two. The moment-normalized lifts and constrained background satisfy the stated volume-forced equations, complete zero-wall conditions and sphere transmission conditions. Their ambient conormal bounds do not require uniform moving-wall trace constants. The FF4 normalization, linked plane load, real cross-Gram identity, background unitarity and reciprocity, mixed identity and full scattering-operator formula have consistent signs and conjugations. The known-field subtraction yields the actual source vector, complete background difference and exact matching equations. The two shell phases remain independent after moment compression. Strong H1 convergence supplies the stated weak-test source limit, and the complete wall reaction and modal volume cancellation give (S14) on all ambient tests. The estimates in the diverging branch use only the asserted uniform operator bounds. Both diagnostics are valid: the explicit model has the claimed two phases, and the prescribed-target construction produces orthonormal antiunitary-fixed modes with independent evaluations while preserving outgoing realizability. Its cancellation holds on the full angular space and therefore for the complete exterior fields and Cauchy traces. The infinite complementary block has the claimed energy-dual inverse bound. These constructions establish only the stated channel limitation and do not realize the seven actual-domain requirements or identify their coefficients with the physical shifted coefficients. The native statement of ccec61f8b1a236b2 supports exactly the strict-nesting entrance used here and contains no prohibited residual-narrowing premise. The additional diffeomorphism convergence is redundant once the stated containment and strong H1 convergence are assumed. As a supplemental literature check, the exterior uniqueness input agrees with Rellich's lemma, Lemma 3.28 in [Ammari et al., Mathematics of Super-Resolution Biomedical Imaging, June 2016](https://people.math.ethz.ch/~grsam/FS17/MatBiomedImag/MatBiomedImagLecturenotes.pdf#page=77); zero FF4 far field supplies its vanishing sphere-integral hypothesis.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T013002Z_f8a9d50c738c/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T013002Z_f8a9d50c738c/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a9e379baa86883ece4f7cf6a77ed44081bf1296c
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T013002Z_f8a9d50c738c/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sequentially through Sections 1–10 under the explicit hypotheses (S1). No critical error or unresolved gap was found. The fixed-sphere multiplier calculation establishes the required sign, boundedness and extension estimates. Compactness and min-max give the uniformly finite complete spectral window; retaining all eigenvalues at most 2K gives the full complementary inverse with bound two. The moment-normalized lifts and constrained background satisfy the stated volume-forced equations, complete zero-wall conditions and sphere transmission conditions. Their ambient conormal bounds do not require uniform moving-wall trace constants. The FF4 normalization, linked plane load, real cross-Gram identity, background unitarity and reciprocity, mixed identity and full scattering-operator formula have consistent signs and conjugations. The known-field subtraction yields the actual source vector, complete background difference and exact matching equations. The two shell phases remain independent after moment compression. Strong H1 convergence supplies the stated weak-test source limit, and the complete wall reaction and modal volume cancellation give (S14) on all ambient tests. The estimates in the diverging branch use only the asserted uniform operator bounds. Both diagnostics are valid: the explicit model has the claimed two phases, and the prescribed-target construction produces orthonormal antiunitary-fixed modes with independent evaluations while preserving outgoing realizability. Its cancellation holds on the full angular space and therefore for the complete exterior fields and Cauchy traces. The infinite complementary block has the claimed energy-dual inverse bound. These constructions establish only the stated channel limitation and do not realize the seven actual-domain requirements or identify their coefficients with the physical shifted coefficients. The native statement of ccec61f8b1a236b2 supports exactly the strict-nesting entrance used here and contains no prohibited residual-narrowing premise. The additional diffeomorphism convergence is redundant once the stated containment and strong H1 convergence are assumed. As a supplemental literature check, the exterior uniqueness input agrees with Rellich's lemma, Lemma 3.28 in [Ammari et al., Mathematics of Super-Resolution Biomedical Imaging, June 2016](https://people.math.ethz.ch/~grsam/FS17/MatBiomedImag/MatBiomedImagLecturenotes.pdf#page=77); zero FF4 far field supplies its vanishing sphere-integral hypothesis.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T013002Z_f8a9d50c738c/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the statement and proof sequentially through Sections 1–10 under the explicit hypotheses (S1). No critical error or unresolved gap was found. The fixed-sphere multiplier calculation establishes the required sign, boundedness and extension estimates. Compactness and min-max give the uniformly finite complete spectral window; retaining all eigenvalues at most 2K gives the full complementary inverse with bound two. The moment-normalized lifts and constrained background satisfy the stated volume-forced equations, complete zero-wall conditions and sphere transmission conditions. Their ambient conormal bounds do not require uniform moving-wall trace constants. The FF4 normalization, linked plane load, real cross-Gram identity, background unitarity and reciprocity, mixed identity and full scattering-operator formula have consistent signs and conjugations. The known-field subtraction yields the actual source vector, complete background difference and exact matching equations. The two shell phases remain independent after moment compression. Strong H1 convergence supplies the stated weak-test source limit, and the complete wall reaction and modal volume cancellation give (S14) on all ambient tests. The estimates in the diverging branch use only the asserted uniform operator bounds. Both diagnostics are valid: the explicit model has the claimed two phases, and the prescribed-target construction produces orthonormal antiunitary-fixed modes with independent evaluations while preserving outgoing realizability. Its cancellation holds on the full angular space and therefore for the complete exterior fields and Cauchy traces. The infinite complementary block has the claimed energy-dual inverse bound. These constructions establish only the stated channel limitation and do not realize the seven actual-domain requirements or identify their coefficients with the physical shifted coefficients. The native statement of ccec61f8b1a236b2 supports exactly the strict-nesting entrance used here and contains no prohibited residual-narrowing premise. The additional diffeomorphism convergence is redundant once the stated containment and strong H1 convergence are assumed. As a supplemental literature check, the exterior uniqueness input agrees with Rellich's lemma, Lemma 3.28 in [Ammari et al., Mathematics of Super-Resolution Biomedical Imaging, June 2016](https://people.math.ethz.ch/~grsam/FS17/MatBiomedImag/MatBiomedImagLecturenotes.pdf#page=77); zero FF4 far field supplies its vanishing sphere-integral hypothesis.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T013002Z_f8a9d50c738c/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T013002Z_f8a9d50c738c/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a9e379baa86883ece4f7cf6a77ed44081bf1296c
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T013002Z_f8a9d50c738c/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sequentially through Sections 1–10 under the explicit hypotheses (S1). No critical error or unresolved gap was found. The fixed-sphere multiplier calculation establishes the required sign, boundedness and extension estimates. Compactness and min-max give the uniformly finite complete spectral window; retaining all eigenvalues at most 2K gives the full complementary inverse with bound two. The moment-normalized lifts and constrained background satisfy the stated volume-forced equations, complete zero-wall conditions and sphere transmission conditions. Their ambient conormal bounds do not require uniform moving-wall trace constants. The FF4 normalization, linked plane load, real cross-Gram identity, background unitarity and reciprocity, mixed identity and full scattering-operator formula have consistent signs and conjugations. The known-field subtraction yields the actual source vector, complete background difference and exact matching equations. The two shell phases remain independent after moment compression. Strong H1 convergence supplies the stated weak-test source limit, and the complete wall reaction and modal volume cancellation give (S14) on all ambient tests. The estimates in the diverging branch use only the asserted uniform operator bounds. Both diagnostics are valid: the explicit model has the claimed two phases, and the prescribed-target construction produces orthonormal antiunitary-fixed modes with independent evaluations while preserving outgoing realizability. Its cancellation holds on the full angular space and therefore for the complete exterior fields and Cauchy traces. The infinite complementary block has the claimed energy-dual inverse bound. These constructions establish only the stated channel limitation and do not realize the seven actual-domain requirements or identify their coefficients with the physical shifted coefficients. The native statement of ccec61f8b1a236b2 supports exactly the strict-nesting entrance used here and contains no prohibited residual-narrowing premise. The additional diffeomorphism convergence is redundant once the stated containment and strong H1 convergence are assumed. As a supplemental literature check, the exterior uniqueness input agrees with Rellich's lemma, Lemma 3.28 in [Ammari et al., Mathematics of Super-Resolution Biomedical Imaging, June 2016](https://people.math.ethz.ch/~grsam/FS17/MatBiomedImag/MatBiomedImagLecturenotes.pdf#page=77); zero FF4 far field supplies its vanishing sphere-integral hypothesis.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the statement and proof sequentially through Sections 1–10 under the explicit hypotheses (S1). No critical error or unresolved gap was found. The fixed-sphere multiplier calculation establishes the required sign, boundedness and extension estimates. Compactness and min-max give the uniformly finite complete spectral window; retaining all eigenvalues at most 2K gives the full complementary inverse with bound two. The moment-normalized lifts and constrained background satisfy the stated volume-forced equations, complete zero-wall conditions and sphere transmission conditions. Their ambient conormal bounds do not require uniform moving-wall trace constants. The FF4 normalization, linked plane load, real cross-Gram identity, background unitarity and reciprocity, mixed identity and full scattering-operator formula have consistent signs and conjugations. The known-field subtraction yields the actual source vector, complete background difference and exact matching equations. The two shell phases remain independent after moment compression. Strong H1 convergence supplies the stated weak-test source limit, and the complete wall reaction and modal volume cancellation give (S14) on all ambient tests. The estimates in the diverging branch use only the asserted uniform operator bounds. Both diagnostics are valid: the explicit model has the claimed two phases, and the prescribed-target construction produces orthonormal antiunitary-fixed modes with independent evaluations while preserving outgoing realizability. Its cancellation holds on the full angular space and therefore for the complete exterior fields and Cauchy traces. The infinite complementary block has the claimed energy-dual inverse bound. These constructions establish only the stated channel limitation and do not realize the seven actual-domain requirements or identify their coefficients with the physical shifted coefficients. The native statement of ccec61f8b1a236b2 supports exactly the strict-nesting entrance used here and contains no prohibited residual-narrowing premise. The additional diffeomorphism convergence is redundant once the stated containment and strong H1 convergence are assumed. As a supplemental literature check, the exterior uniqueness input agrees with Rellich's lemma, Lemma 3.28 in [Ammari et al., Mathematics of Super-Resolution Biomedical Imaging, June 2016](https://people.math.ethz.ch/~grsam/FS17/MatBiomedImag/MatBiomedImagLecturenotes.pdf#page=77); zero FF4 far field supplies its vanishing sphere-integral hypothesis.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T013002Z_f8a9d50c738c/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T013002Z_f8a9d50c738c/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a9e379baa86883ece4f7cf6a77ed44081bf1296c
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T013002Z_f8a9d50c738c/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sequentially through Sections 1–10 under the explicit hypotheses (S1). No critical error or unresolved gap was found. The fixed-sphere multiplier calculation establishes the required sign, boundedness and extension estimates. Compactness and min-max give the uniformly finite complete spectral window; retaining all eigenvalues at most 2K gives the full complementary inverse with bound two. The moment-normalized lifts and constrained background satisfy the stated volume-forced equations, complete zero-wall conditions and sphere transmission conditions. Their ambient conormal bounds do not require uniform moving-wall trace constants. The FF4 normalization, linked plane load, real cross-Gram identity, background unitarity and reciprocity, mixed identity and full scattering-operator formula have consistent signs and conjugations. The known-field subtraction yields the actual source vector, complete background difference and exact matching equations. The two shell phases remain independent after moment compression. Strong H1 convergence supplies the stated weak-test source limit, and the complete wall reaction and modal volume cancellation give (S14) on all ambient tests. The estimates in the diverging branch use only the asserted uniform operator bounds. Both diagnostics are valid: the explicit model has the claimed two phases, and the prescribed-target construction produces orthonormal antiunitary-fixed modes with independent evaluations while preserving outgoing realizability. Its cancellation holds on the full angular space and therefore for the complete exterior fields and Cauchy traces. The infinite complementary block has the claimed energy-dual inverse bound. These constructions establish only the stated channel limitation and do not realize the seven actual-domain requirements or identify their coefficients with the physical shifted coefficients. The native statement of ccec61f8b1a236b2 supports exactly the strict-nesting entrance used here and contains no prohibited residual-narrowing premise. The additional diffeomorphism convergence is redundant once the stated containment and strong H1 convergence are assumed. As a supplemental literature check, the exterior uniqueness input agrees with Rellich's lemma, Lemma 3.28 in [Ammari et al., Mathematics of Super-Resolution Biomedical Imaging, June 2016](https://people.math.ethz.ch/~grsam/FS17/MatBiomedImag/MatBiomedImagLecturenotes.pdf#page=77); zero FF4 far field supplies its vanishing sphere-integral hypothesis.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
111,920
{
  "verification_report": {
    "summary": "Verified the statement and proof sequentially through Sections 1–10 under the explicit hypotheses (S1). No critical error or unresolved gap was found. The fixed-sphere multiplier calculation establishes the required sign, boundedness and extension estimates. Compactness and min-max give the uniformly finite complete spectral window; retaining all eigenvalues at most 2K gives the full complementary inverse with bound two. The moment-normalized lifts and constrained background satisfy the stated volume-forced equations, complete zero-wall conditions and sphere transmission conditions. Their ambient conormal bounds do not require uniform moving-wall trace constants. The FF4 normalization, linked plane load, real cross-Gram identity, background unitarity and reciprocity, mixed identity and full scattering-operator formula have consistent signs and conjugations. The known-field subtraction yields the actual source vector, complete background difference and exact matching equations. The two shell phases remain independent after moment compression. Strong H1 convergence supplies the stated weak-test source limit, and the complete wall reaction and modal volume cancellation give (S14) on all ambient tests. The estimates in the diverging branch use only the asserted uniform operator bounds. Both diagnostics are valid: the explicit model has the claimed two phases, and the prescribed-target construction produces orthonormal antiunitary-fixed modes with independent evaluations while preserving outgoing realizability. Its cancellation holds on the full angular space and therefore for the complete exterior fields and Cauchy traces. The infinite complementary block has the claimed energy-dual inverse bound. These constructions establish only the stated channel limitation and do not realize the seven actual-domain requirements or identify their coefficients with the physical shifted coefficients. The native statement of ccec61f8b1a236b2 supports exactly the strict-nesting entrance used here and contains no prohibited residual-narrowing premise. The additional diffeomorphism convergence is redundant once the stated containment and strong H1 convergence are assumed. As a supplemental literature check, the exterior uniqueness input agrees with Rellich's lemma, Lemma 3.28 in [Ammari et al., Mathematics of Super-Resolution Biomedical Imaging, June 2016](https://people.math.ethz.ch/~grsam/FS17/MatBiomedImag/MatBiomedImagLecturenotes.pdf#page=77); zero FF4 far field supplies its vanishing sphere-integral hypothesis.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
