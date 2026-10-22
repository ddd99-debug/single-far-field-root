# A2 continuation02 — joint source matrix and variational sphere comparison

AUTHOR-UNVERIFIED working derivation. No fact submission, descendant, computation,
or new physical input. Same Stage08; the superseded wall-clock stop is not used.
All previous A2 bodies are preserved.

## First formulas and fixed sign convention

We work ONLY at the strict-nesting entrance of accepted facts
4cd51a75ed22d09d and ccec61f8b1a236b2: closure(D_-) compactly contained
in D_+, both original complete smooth Dirichlet walls, their own connected
exteriors, and equality of the complete FF4 fields for the coefficient-one
plane p=exp(ik d.x). Let Omega=D_+ minus closure(D_-), u=U_-|Omega,
N=||u||^2, T=partial_d-ik, Jz=p^2 conjugate(z), r=partial_nu+ U_+.
To match the negative source sign in this continuation's task, set

    e=u-Ju,  f=Le=-4ik JTu,  kappa=r-Jr=2ip beta,
    alpha+i beta=conjugate(p)r,  L=Delta+k^2.

This simultaneously reverses e, f, and kappa relative to continuation01;
the source quadratic and every real boundary quadratic are unchanged.
Let G be the full outgoing inner-Dirichlet inverse normalized by LG=-Id,
S its trace on Gamma_+, H=Re G, and V=G(1_Omega f). Then

    S r=S conjugate(r)=0,    H r=H conjugate(r)=0,
    Re(V,f)=4k^2 N+4j,
    j=(K_c beta,beta),
    K_c(x,z)=H(x,z)cos(k d.(z-x)).                         (2.1)

Here real wall pairings use surface area. The entire antisymmetric sine
kernel K_s(x,z)=H(x,z)sin(k d.(z-x)) is retained. The stronger ACTUAL
source relations, to be proved below, are

    K_c alpha=K_s beta,     K_c beta=-K_s alpha,
    (K_c alpha,alpha)=(K_c beta,beta)=j,
    (K_c alpha,beta)=0,
    j=integral H(x,z)sin(k d.(z-x))alpha(x)beta(z).        (2.2)

Fix an admissible auxiliary sphere R and let K_R be the positive
Dirichlet Laplace Green kernel on X_R=B_R minus closure(D_-), zero on
BOTH Gamma_- and S_R. Define E_R=K_c-K_R,
Lambda_R=sup_x integral_Gamma+ |E_R(x,z)|, and the actual 2 by 2 matrices

    Q_R=((K_R sigma_i,sigma_j)), M=((sigma_i,sigma_j)),
    (sigma_1,sigma_2)=(alpha,beta).

The complete two-wall identities and the Schur estimate then give

    Q_R-Lambda_R M <= j I <= Q_R+Lambda_R M,
    L_R:=lambda_max(Q_R-Lambda_R M) <= j
                <= U_R:=lambda_min(Q_R+Lambda_R M).     (2.3)

These are signed joint bounds; Z and alpha/beta source correlations
will be printed explicitly, rather than replaced by separate norms.
If eta_R is the complete condenser potential and C_R=||grad eta_R||^2,
m_beta=integral beta=-Im F(d), then the exact scalar comparison gap is

    Re(V,f)+4Lambda_R||beta||^2
       -4k^2N-4m_beta^2/C_R
     =4||grad(Y_beta-(m_beta/C_R)eta_R)||^2
       +4[(E_R beta,beta)+Lambda_R||beta||^2].          (2.4)

The second square bracket has a nonnegative exact integral-square
decomposition. The full derivation below will preserve its signed
kernel and both boundary corrections, sharpen the first square using
the joint alpha/beta Gram, and give the explicit variational rule for R.

The immediate candidate frontier is that an upper source estimate must
control this actual complete remainder. No unconditional opposite
inequality or general N/CB/SC theorem is asserted.

## 1. Exact physical entrance and the real sine coupling

All complex volume inner products are conjugate-linear in the first
entry. G has LG=-Id, not +Id. Zero extension from Omega into G_- gives

    L(1_Omega u)=-r delta_Gamma+,
    L(1_Omega conjugate(u))=-conjugate(r) delta_Gamma+,
    L(1_Omega e)=1_Omega f-kappa delta_Gamma+.

Each extension has zero trace on the original inner wall and is zero
outside a compact set. Uniqueness of the fixed outgoing Dirichlet
inverse therefore gives, with W=G(kappa delta_Gamma+),

    1_Omega e=W-V,  S r=S conjugate(r)=0.

There is no interior delta on Gamma_- because it is a boundary of the
open domain G_-. Its conormal is retained below; it is not set to zero.
Green's identity on the whole shell, with e=0 on both walls and W=0
on Gamma_-, gives

    (W,f)_Omega=(S kappa,kappa)_Gamma+.

The accepted modulation identity, with e and f both reversed, remains
(e,f)=-4k^2N. Taking real parts proves (2.1). Surface singularities are
integrable and smooth-source approximation justifies the volume Green
pairings through the fixed inverse of ccec61f8b1a236b2, proof sections
0.1, 0.2, 1, and 2. No Helmholtz shell inverse or nonresonance is used.

G is reciprocal, hence H is real symmetric. Conjugating S conjugate(r)=0
and adding S r=0 proves H r=0. Since r=p(alpha+i beta), multiplication
by conjugate(p(x)) and real/imaginary separation give exactly

    K_c alpha-K_s beta=0,   K_s alpha+K_c beta=0.

K_s is a REAL SKEW-symmetric kernel, while K_c is real symmetric.
Pairing these two equations with alpha and beta proves all of (2.2).
Thus the sine contribution is the common signed number j, not zero.
An equivalent formula that exposes the earlier double-angle sine term is

    4j=integral_Gamma+^2 H(x,z){[cos(2kt)-1] Re B(x,z)
                                      -sin(2kt) Im B(x,z)},
    t=d.(z-x),  B(x,z)=r(x)conjugate(r(z)).             (2.5)

Both sin(2kt) and Im B change sign under x/z exchange, so their product
is symmetric. Dropping it changes the actual real source work.

Every source in these equations is determined by the original inner q:

    u=p-S_-q,  f=+4ik p^2 conjugate(T S_-q),
    alpha+i beta=ik(d.nu_+)-conjugate(p)partial_nu+ S_-q,
    S_-q(x)=integral_Gamma- exp(ik|x-y|)q(y)/(4pi|x-y|).
                                                               (2.6)

In particular the sign in (2.6) is positive precisely because this
continuation uses f=-4ik JTu. Nothing replaces q by a free source.
The original FF4 identities, at their accepted scope in 4cd, give

    m_alpha=integral alpha=-Re F(d),
    m_beta=integral beta=-Im F(d)
           =-k||F||^2/(16pi^2)<0.                    (2.7)

## 2. The complete positive-kernel phase matrix

Choose a fixed center o, a number rho with closure(D_+) inside B_rho(o),
and any R>rho. X_R=B_R(o) minus closure(D_-). The auxiliary inverse
R_0,R=(-Delta_D,X_R)^(-1) exists by the positive Dirichlet form. Its
zero conditions are on the COMPLETE Gamma_- and S_R, not on the physical
field U at S_R. A trace source sigma delta_Gamma+ is in H_0^1(X_R)^*
by the smooth-surface trace estimate in ccec proof 0.1. Define

    Y_sigma,R=R_0,R(sigma delta_Gamma+),
    Q_R(sigma,tau)=integral_XR grad Y_sigma,R.grad Y_tau,R.

Testing the weak equation gives the K_R kernel formula used above.
No Helmholtz resonance enters this inverse. Write u/p=a+ib, and extend
a,b by zero from Omega to X_R. The extensions a_0,b_0 are in H_0^1(X_R).
The exact distributional equations are

    -Delta a_0=-2k partial_d b_0+alpha delta_Gamma+,
    -Delta b_0= 2k partial_d a_0+beta delta_Gamma+.
                                                               (2.8)

Put Z_a=R_0,R(2k partial_d a_0), Z_b=R_0,R(2k partial_d b_0).
Then a_0=Y_alpha-Z_b, b_0=Y_beta+Z_a. If P_R is the orthogonal
projection in real L2(X_R;R3) onto gradients of H_0^1(X_R), then

    grad Z_a=-2k P_R(a_0 d), grad Z_b=-2k P_R(b_0 d).

The inner wall costs remain, with material-to-fluid normal nu_-:

    Re(conjugate(p)q)=partial_nu- Y_alpha-partial_nu- Z_b,
    Im(conjugate(p)q)=partial_nu- Y_beta+partial_nu- Z_a. (2.9)

These are smooth conormals in a collar separated from Gamma_+; weak
conormals already suffice. All three auxiliary potentials have zero
trace on S_R, but their sphere conormals need not vanish. The zero
extensions a_0,b_0 vanish in a sphere collar, so on S_R one has
partial_n Y_alpha=partial_n Z_b and
partial_n Y_beta=-partial_n Z_a. These are retained corrections.

The full shell eigen-equation gives

    ||grad a||^2=||grad b||^2=k^2N,  (grad a,grad b)=0.

Indeed Pi partial_d u=0 from coordinate multiplication, while the
bilinear test of Delta(u/p)+2ik partial_d(u/p)=0 gives
integral grad(u/p).grad(u/p)=0. Zero boundary traces justify both.
Also grad Y_sigma is orthogonal to grad a_0 and grad b_0, since the
source is paired with their zero trace on Gamma_+.

Let

    Z=integral_Omega (u/p)^2,
    S_a=||(I-P_R)(a_0d)||^2, S_b=||(I-P_R)(b_0d)||^2,
    S_ab=((I-P_R)(a_0d),(I-P_R)(b_0d)).

These quantities depend on R except N and Z. Squaring and polarizing
the preceding identities yields the FULL actual wall matrix

    Q_R = [ k^2(N-2Re Z)-4k^2 S_b, -2k^2 Im Z+4k^2 S_ab
            -2k^2 Im Z+4k^2 S_ab, k^2(N+2Re Z)-4k^2 S_a ].
                                                               (2.10)

Let eta_R minimize ||grad eta||^2 over real H_0^1(X_R) with trace 1
on the whole Gamma_+, and put C_R=||grad eta_R||^2. This is a closed
nonempty affine set in the Dirichlet Hilbert space. With
m=(m_alpha,m_beta)^T, its Riesz pairing gives

    H_R:=Q_R-mm^T/C_R >=0.                             (2.11)

More precisely H_R is the Gram matrix of
grad(Y_sigma_i-(m_i/C_R)eta_R). Thus every source cross correlation
in (2.10)-(2.11) is exact. In the volume coordinates the same inequality
is

    4k^2(G_vol-S_vol)-k^2N I >= ell ell^T/C_R,
    G_vol=[||a||^2,(a,b);(a,b),||b||^2],
    S_vol=[S_a,S_ab;S_ab,S_b], ell=(Im F(d),-Re F(d)).
                                                               (2.12)

S_vol is positive definite. A zero quadratic combination would make
z d the gradient of a zero-extended H_0^1 function, where z is a
nonzero real combination of a,b. Commuting derivatives then gives
grad z cross d=0 on R3. Compact support forces z=0, contrary to
||grad z||^2=k^2N times the squared coefficient norm. Consequently

    |Z|<N/2,
    k^2 C_R(N^2-4|Z|^2)
       >N|F(d)|^2+2Re(Z conjugate(F(d))^2).             (2.13)

This is a joint phase constraint, not permission to discard Z. Its
full version (2.10)-(2.12), including S_ab, is used below.

## 3. Explicit signed estimate using the actual source correlations

Near Gamma_+ squared, with h=|x-z| and t=d.(z-x), write

    G(x,z)=exp(ikh)/(4pi h)+H_k(x,z),
    K_R(x,z)=1/(4pi h)+H_0,R(x,z).

H_k is the outgoing homogeneous correction on the complete inner wall.
H_0,R is the harmonic correction with minus Newton trace on both
Gamma_- and S_R. Both are smooth near the entire product Gamma_+^2.
Therefore the EXACT transfer error is

    E_R(x,z)=[cos(kh)cos(kt)-1]/(4pi h)
                  +Re H_k(x,z)cos(kt)-H_0,R(x,z).       (2.14)

Its first term is O(h); E_R is real symmetric and continuous. The
remaining terms are not assigned a sign or dropped. Define

    b_s=||beta||^2, a_s=||alpha||^2, c_s=(alpha,beta),
    M=[a_s,c_s;c_s,b_s],
    Lambda=Lambda_R=sup_x integral |E_R(x,z)|.

For every real t, the symmetric Schur inequality on sigma=t_1 alpha+
t_2 beta is |(E_R sigma,sigma)|<=Lambda t^T M t. Using the exact
source compression (2.2) proves (2.3). This retains all correlations.

Here are the scalar endpoints WITHOUT an unevaluated matrix eigenvalue.
Put

    q_0=k^2N-2k^2(S_a+S_b),
    q_z=-2k^2Re Z+2k^2(S_a-S_b),
    q_x=-2k^2Im Z+4k^2S_ab,
    m_0=(a_s+b_s)/2, m_z=(a_s-b_s)/2, m_x=c_s,
    qv=(q_z,q_x), mv=(m_z,m_x).

Then

    L_R=q_0-Lambda m_0+|qv-Lambda mv|,
    U_R=q_0+Lambda m_0-|qv+Lambda mv|,                 (2.15)

and the requested ACTUAL volume-source estimate is

    4k^2N+4(L_R+Lambda b_s)
      <= Re(Gf,f)+4Lambda||beta||^2
      <= 4k^2N+4(U_R+Lambda b_s).                      (2.16)

The Green pairing in (2.16) integrates the fixed f over Omega in both
variables. No unbounded non-L2 defect source has been substituted.
These are the sharp endpoints supplied by the joint Loewner conditions
(2.3): a real number j satisfies those conditions if and only if it
belongs to [L_R,U_R]. This is sharpness for this stated matrix/Schur
relaxation, not attainability by physical obstacles or a claim that the
full-kernel inequality is optimal for a prescribed actual beta.

The original two-wall condition supplies the necessary nonempty interval

    |qv-Lambda mv|+|qv+Lambda mv| <= 2Lambda m_0.       (2.17)

This is already a quantitative lower price for kernel comparison.
If det M=m_0^2-|mv|^2>0, the elementary ellipse equation for (2.17) is

    Lambda^2 >= [m_0^2|qv|^2-(qv.mv)^2]
                         /[m_0^2 det M].              (2.18)

For mv=0 this reads Lambda>=|qv|/m_0. To verify (2.18), resolve qv
parallel and perpendicular to mv; the ellipse with foci +/-Lambda mv
has semiaxes Lambda m_0 and Lambda sqrt(det M). Squaring, or adding
the two focal distances, gives exactly (2.17), including the filled
ellipse. If det M=0, (2.17) instead requires qv parallel to mv and
|qv|<=Lambda m_0. Here m_0>0 by m_beta!=0. No inverse of a possibly
singular source Gram is used. Thus making the comparison error small
requires explicit cancellation of the actual Z and S cross entries;
the auxiliary sphere alone does not justify such a cancellation.

## 4. Exact positive slack, sharpened with both source phases

Let h_aa=(H_R)11, h_ab=(H_R)12, h_bb=(H_R)22. In particular

    h_ab=-2k^2Im Z+4k^2S_ab-m_alpha m_beta/C_R.         (2.19)

If h_aa>0, orthogonal regression in the Dirichlet Hilbert space gives

    h_bb=h_ab^2/h_aa+W_R,
    W_R=||grad[Y_beta-(m_beta/C_R)eta_R
           -(h_ab/h_aa)(Y_alpha-(m_alpha/C_R)eta_R)]||^2>=0.

If h_aa=0, positivity gives h_ab=0; define the regression term to be
zero and W_R=h_bb. This covers all phase degeneracies.

Write l_R(x)=integral |E_R(x,z)|. Direct expansion gives the EXACT
signed-kernel slack

    J_R(beta):=(E_R beta,beta)+Lambda_R b_s
      =1/2 integral_Gamma+^2 |E_R(x,z)|
             [beta(x)+sgn(E_R(x,z)) beta(z)]^2
        +integral_Gamma+ [Lambda_R-l_R(x)] beta(x)^2 >=0.
                                                               (2.20)

Set sgn(0)=0; the corresponding weighted term is zero. Symmetry of
E_R proves the coefficient of each beta(x)^2 is exactly l_R(x).
Combining the source identity, (2.11), and (2.20) gives the final exact
comparison remainder

    D_R:=1/4{Re(Gf,f)+4Lambda_R b_s
                   -4k^2N-4(Im F(d))^2/C_R}
       = h_bb+J_R(beta)
       = h_ab^2/h_aa+W_R+J_R(beta) >=0,               (2.21)

with the stated zero-denominator convention. This is stronger than
the earlier single beta capacity inequality: its first term records
the actual alpha/beta phase correlation and its second and third
terms are explicit energies. It keeps the whole sine cross term
through j, not a diagonal approximation to the Helmholtz kernel.

For the computable signed upper endpoint in (2.16), define

    A_R=U_R+Lambda_R b_s-m_beta^2/C_R.

The actual two-wall condition says even more precisely

    A_R=(U_R-j)+h_ab^2/h_aa+W_R+J_R(beta),
    U_R-j>=0.                                        (2.22)

Thus this particular paid comparison cannot yield A_R<0 merely by
discarding correlations, choosing R, or reusing a Schur inequality.
An independent upper estimate must add information beyond exactly
these relaxations. This is a limitation of this comparison, not a
universal-source sign countertest or an impossibility theorem for
actual-source uniqueness arguments.

## 5. A further explicit bound that retains the real sine channel

There is a useful extra bound before choosing R. Define the fixed,
fully corrected sine constant

    kappa_s=sup_(x in Gamma_+) integral_Gamma+
                       |H(x,z)sin(k d.(z-x))| dS_z.

It is finite: the free singular part times sin is bounded by k/(4pi),
and the inner-wall correction is smooth. The absolute kernel is
symmetric, so ||K_s||<=kappa_s by the same Schur estimate. Since K_s
is skew and (alpha,K_s alpha)=0, subtracting the alpha projection
from beta and applying Cauchy--Schwarz proves

    |j| <= kappa_s sqrt(a_s b_s-c_s^2)
          =: J_max.                                  (2.23)

If a_s=0 or det M=0 this gives j=0 directly. No division by a vanished
source component is required. Thus define the improved endpoints

    Lhat_R=max(L_R,-J_max), Uhat_R=min(U_R,J_max).

Replacing L_R,U_R in (2.16) by Lhat_R,Uhat_R is valid. It still
includes the actual signed sine integral (2.2), not an assertion
that its sign is positive or negative. The extra bound is sharp as
the elementary skew-operator-norm estimate with this source Gram;
the row constant kappa_s itself need not equal the operator norm.

Together with capacity it proves another explicit comparison price:

    Lambda_R >= max(0,[m_beta^2/C_R-J_max]/b_s).        (2.24)

Here b_s>0 by (2.7). When det M>0, both (2.18) and (2.24) hold,
so the larger of their right sides is a paid lower bound on the
error constant. These bounds include Z, S_ab, and c_s. There is no
assumption that any original geometric length times k is small.

## 6. Sphere choice by an exact variational comparison

We now choose the auxiliary R using proved energy differences, not by
declaring an unknown minimum small. All radii here move only the
MATHEMATICAL outer sphere, never either physical obstacle.

For R2>R1>rho, extend H_0^1(X_R1) functions by zero to X_R2. The R2
condenser minimizer is Dirichlet-orthogonal to every variation with
zero trace on Gamma_+. Consequently

    C_R1-C_R2
      =||grad(eta_R1^0-eta_R2)||^2=:E_cap(R1,R2)>0.   (2.25)

Strictness follows because eta_R2 is positive in the outer annulus,
where the zero extension eta_R1^0 vanishes. The maximum principle
used here follows from testing a harmonic weak solution by its
negative part, followed by the local strong principle; alternatively
its vanishing on an annulus and harmonic continuation contradict
the trace one on Gamma_+.

Likewise grad Y_sigma,R1^0 is the orthogonal projection of
grad Y_sigma,R2 onto the smaller gradient space. Polarization yields

    (Q_R2-Q_R1)ij
       =(grad(Y_sigma_i,R2-Y_sigma_i,R1^0),
         grad(Y_sigma_j,R2-Y_sigma_j,R1^0)),
    Q_R2-Q_R1 >=0.                                    (2.26)

These identities include the entire outer annulus and the full inner
Dirichlet response. No boundary normal work is silently set to zero.

The exact source work j is independent of R. Thus, for the actual
comparison gap D_R, the larger sphere R2 is at least as good as R1
if and only if

    b_s(Lambda_R2-Lambda_R1)
          <= m_beta^2 E_cap(R1,R2)/(C_R1 C_R2).        (2.27)

This is the explicit variational comparison: its right side is the
condenser energy decrease divided by the two full capacities. If
Lambda decreases, enlarging R strictly improves the gap. If Lambda
increases, that growth must be paid by the displayed capacity gain.
No monotonicity of Lambda is asserted.

For the proved upper estimate, put

    Ahat_R=Uhat_R+Lambda_R b_s-m_beta^2/C_R.

Its comparison rule is, exactly,

    Ahat_R2-Ahat_R1
       =Uhat_R2-Uhat_R1+b_s(Lambda_R2-Lambda_R1)
                    -m_beta^2 E_cap(R1,R2)/(C_R1 C_R2). (2.28)

Here Uhat is given by the radicals in (2.15) and the fixed sine bound
(2.23); Q increments in those radicals are the explicit energy Gram
(2.26). Equations (2.27)-(2.28) decide which candidate sphere is better
with no guessed sign and no change of the original source.

## 7. Large-sphere limit with explicit error and an optimal choice

For completeness the above comparison is quantitatively controlled
at infinity. This prevents an unpaid claim that sending R to infinity
removes the whole kernel remainder.

K_R increases pointwise with R and obeys 0<=K_R<=Phi_0, by the weak
maximum principle applied after removing the common Newton singularity.
Let K_infinity be its limit. It is the positive exterior Laplace
Dirichlet kernel for G_- with zero inner trace and decay at infinity.
The correction B_R=K_infinity-K_R is harmonic across x=z, zero on
Gamma_-, and has the K_infinity trace on S_R. For x,z on Gamma_+,

    0<=B_R(x,z)<=1/[4pi(R-rho)],
    delta_R:=area(Gamma_+)/[4pi(R-rho)],
    |Lambda_R-Lambda_infinity|<=delta_R,
    0<=Q_infinity-Q_R<=delta_R M.                     (2.29)

The bound on S_R is K_infinity(y,z)<=Phi_0(y-z) and |y-z|>=R-rho;
the maximum principle proves the first line throughout X_R. The
matrix lower bound follows from (2.26), and the upper bound from
the symmetric Schur estimate. Thus every limit used here is paid.
In particular E_R=E_infinity+B_R; the Helmholtz and inner-wall error
E_infinity does not disappear.

The condenser separates at its trace-one interface:

    C_R=C_inner+C_outer(R),
    C_infinity=C_inner+C_outer(infinity)>0.            (2.30)

C_inner is the harmonic energy on the fixed whole shell with traces
zero on Gamma_- and one on Gamma_+. C_outer(R) is the outer Laplace
energy with traces one on Gamma_+ and zero on S_R. Equations (2.25)
show that the extended eta_R have Cauchy gradients; their limit has
energy C_infinity. The outer limit v is harmonic, equals one on the
whole Gamma_+, decays, and obeys v(x)<=rho/|x-o| for |x-o|>=rho.

Here is a sharp radial comparison without any geometry-smallness
assumption. Put a_R=rho/R. The test
(v-a_R)_+/(1-a_R) has zero trace on S_R and one on Gamma_+.
The harmonic energy pairing with (v-a_R)_+ gives

    integral_{v>a_R}|grad v|^2
                       =(1-a_R) C_outer(infinity).

This pairing is justified by finite-energy truncation, or by first
using a smooth Lipschitz approximation to the positive part. It
follows that

    C_infinity<=C_R
       <=C_inner+C_outer(infinity)/(1-rho/R),
    0<=C_R-C_infinity
       <=C_outer(infinity) rho/(R-rho).               (2.31)

The upper comparison is an equality for the auxiliary radial exterior
capacitor with inner sphere rho. That observation verifies the constant
in the scalar variational comparison; it is not a physical pair or
source construction. Also C_outer(infinity)<=4pi rho by domain
comparison. A contained ball of radius a>0 in D_+ gives the lower
bound C_outer(infinity)>=4pi a if a purely geometric denominator is
desired; no center alignment is needed for that capacity monotonicity.

Define ||M|| as the largest eigenvalue of the actual surface Gram and

    K_gap=area(Gamma_+) b_s/(4pi)
             +m_beta^2 C_outer(infinity)rho/C_infinity^2,
    K_upper=area(Gamma_+)(2||M||+b_s)/(4pi)
             +m_beta^2 C_outer(infinity)rho/C_infinity^2.

Equations (2.29)-(2.31), and the Rayleigh quotient for the smallest
eigenvalue in U_R, prove

    |D_R-D_infinity|<=K_gap/(R-rho),
    |Ahat_R-Ahat_infinity|<=K_upper/(R-rho).           (2.32)

Indeed ||Q_R+Lambda_R M-Q_infinity-Lambda_infinity M||
<=2delta_R||M||; taking min with the fixed J_max is 1-Lipschitz.
The reciprocal capacity difference is at most
C_outer(infinity)rho/[(R-rho)C_infinity^2]. This verifies every
constant in (2.32), including the complete boundary corrections.

An explicit lawful variational choice is now available. Fix any
R0>rho. Use (2.28) and the printed radical to minimize Ahat_R on
[R0,infinity], with infinity included by (2.32). On every finite
radius interval its continuity follows by pulling the variational
Dirichlet forms through a smooth radial deformation that is fixed
near both original walls, and estimating the coercive forms; boundary
regularity gives uniform continuity of their smooth kernel corrections
near Gamma_+ squared. The error in (2.32) supplies continuity at the
compactified endpoint. Hence a minimizing R_* exists in [R0,infinity].

If R_* is finite, use that sphere. If it is infinity, then for any
epsilon>0 the explicit FINITE choice

    R_epsilon=max(R0, rho+2 K_upper/epsilon)           (2.33)

is within epsilon/2 of the optimal upper estimate. This is an actual
error-controlled choice, not an assumption that the minimum is small.
The analogous rule with K_gap minimizes the exact scalar comparison.
For all admissible spheres rather than one chosen R0, take infima as
R0 decreases to the enclosing radius. No existence of a smooth
tangent-sphere minimizer is asserted or needed. The nonnegative
limitations below persist under all these infima.

The phase inequality (2.13) also passes to infinity with the projection
onto the L2 closure of the increasing zero-extended bounded-domain
gradient spaces. Nested orthogonal projections converge strongly to
this projection: approximate any vector in the closure by one from
a fixed bounded-domain space, and use contraction of the projections.
Its complement Gram remains positive definite. Indeed every gradient
in that closure is curl-free distributionally; membership of a compact
vector z d would therefore force grad z cross d=0 and then z=0, as
before. This avoids assuming an unsourced inverse at zero frequency on
an unbounded L2 space. Thus

    k^2 C_infinity(N^2-4|Z|^2)
          >N|F(d)|^2+2Re(Z conjugate(F(d))^2).         (2.34)

This is the strongest capacity-only choice in this family. It still
contains the actual N and Z, and gives no source upper bound on them.

## 8. Quantitative limitation after optimal R and first unpaid input

At every admissible R, including infinity,

    Ahat_R=(Uhat_R-j)+h_ab^2/h_aa+W_R+J_R(beta)>=0,
    D_R=h_ab^2/h_aa+W_R+J_R(beta)>=0.                 (2.35)

All three nonnegative terms in D_R are explicit in (2.19)-(2.21).
For instance D_R>=h_ab^2/h_aa whenever h_aa>0. The exact kernel
slack additionally retains every outer-sphere and inner-wall
correction in (2.14), and both appearances of the actual sine
coupling remain in (2.2) and (2.5). The lower prices (2.18) and (2.24)
apply at the selected R_* or its limit, as does the full phase
constraint (2.34). Therefore the optimized comparison obeys

    inf_R Ahat_R >= inf_R D_R >=0.                  (2.36)

There is no claim that the infimum is strictly positive for all
physical geometries. Equality would require the exact regression
and Schur slack conditions in (2.20)-(2.21), as well as saturation
of the retained signed upper endpoint when Ahat_R=0. Calling any
of those conditions impossible would be another unpaid theorem.
The conclusion is specific: THIS condenser-plus-paid-Schur
comparison, even with the joint source matrix and an optimized
sphere, has the wrong-direction nonnegative remainder. It cannot
be promoted to an opposite inequality by eliminating R or Z.
No universal-source sign countertest is used or repeated here.

The first genuinely unpaid implication is an independent restriction
from the original plane/source equation strong enough to give, for
some admissible R (or a limit with a paid error),

    j < m_beta^2/C_R-Lambda_R b_s,                  (2.37)

or a stronger full source estimate with the same consequence.
This is exactly the desired strict opposite comparison to
4k^2N+4(Im F(d))^2/C_R. The complete two-wall condition has already
been spent in (2.2), (2.17), and (2.35); reusing it without new
information just recovers the same positive remainder.

A concrete unused next input is the signed inner-source form of j.
Put xi=conjugate(p)partial_nu+ S_-q and delta=d.nu_+. Equation (2.6)
gives alpha=-Re xi and beta=k delta-Im xi, hence

    j=-k integral_Gamma+^2 H(x,z)sin(kt) Re xi(x)delta(z)
       + integral_Gamma+^2 H(x,z)sin(kt) Re xi(x)Im xi(z).
                                                               (2.38)

The same actual q obeys S_-q=p on the COMPLETE Gamma_-, with its
original outgoing field, and xi is its full differentiated transfer
to Gamma_+. A next source argument must control the signed sum in
(2.38), using that affine inner equation, without bounding its two
terms independently or dropping the inner response. Neither the
optical mean nor the joint phase inequality supplies that control.
This is a concrete unused source correlation, not a free density,
an extra incidence, or a material extension.

Natural proof boundary: the requested explicit signed estimate,
variational sphere selection, and quantitative limitation of this
comparison have been derived. The opposite source implication
(2.37) is OPEN. All new claims here remain AUTHOR-UNVERIFIED;
no native submission was made. General N, X, CB, and SC remain OPEN.

## 9. Scope-checked integration of main's new backward-force input

At 04:35 UTC the new FOLLOWUP and all of
math-main/MAIN_08_BILINEAR_BACKWARD_FORCE.md were actually read.
That document is unverified advice. Its used identity can be checked
directly at the accepted compact-source entrance, as follows.
On the original outer obstacle let W_R(v,w)=integral_SR
(v partial_R w-w partial_R v), without conjugation. For a compact-source
outgoing z, Green with the ORIGINAL p gives W_R(p,z)=-F_z(-d).
Thus W_R(p,s)=-F(-d), W_R(p,partial_e s)=ik(d.e)F(-d), while
W_R(s,partial_e s)=0 (its value is radius-independent and its
differentiated outgoing expansion tends to zero). Therefore
W_R(U,partial_e U)=2ik(d.e)F(-d). The fluid's inner normal is -nu_+;
its complete wall term is +(e.nu_+)r^2. Consequently

    integral_Gamma+ nu_+ r^2=-2ik F(-d)d.             (2.39)

This sign agrees with main's note. With z_r=(Re r,Im r)^T and
B_phys=integral delta z_r z_r^T, it implies

    B_phys=1/2[-Fwd+Re c, Im c; Im c,-Fwd-Re c],
    c=-2ik F(-d),  spec B_phys=-Fwd/2 +/- k|F(-d)|.

The positive and negative delta hemisphere Grams are positive definite:
an annihilated constant real phase has zero Cauchy data on a nonempty
open own-wall patch, hence is zero in the connected own exterior,
contradicting its original plane cosine/sine at infinity. The two
hemispheres contain open patches at extrema of d.x. If eta_*>0 is
the minimum of their least eigenvalues, diagonalizing B_phys and
using A_phys+/-B_phys>=2eta_*I proves

    tr M=integral|r|^2
       >=integral|delta||r|^2
       >=max(Fwd,2k|F(-d)|)+4eta_*.                  (2.40)

This supplies another ACTUAL total-source lower cost. It gives no
upper bound for the beta source norm appearing in the comparison.
The distinction between the two phase systems is essential. Let
R(theta)=[cos theta,-sin theta;sin theta,cos theta]. Then

    z_r=R(k d.x)(alpha,beta)^T,
    B_phys=integral delta R(k d.x)
                      [alpha;beta][alpha,beta] R(k d.x)^T,
    integral delta p^2(alpha+i beta)^2=-2ik F(-d).    (2.41)

This spatial rotation cannot be replaced by a constant matrix when
using (2.10)-(2.18). In particular the two positive definite physical
hemisphere Grams do NOT justify assuming det M>0 for the modulated
source. For any chosen constant theta_0 the full conversion price is

    ||B_phys-R(theta_0) B_demod R(theta_0)^T||
       <=integral |delta||r|^2|sin(k d.x-theta_0)|,
    B_demod=integral delta [alpha;beta][alpha,beta].   (2.42)

The rank-one matrix difference under a rotation has eigenvalues
+/-|r|^2|sin(k d.x-theta_0)|, proving this bound by integration.
No permitted geometry makes its right side automatically small.

Equations (2.39)-(2.42) are the lawful new source input to the present
calculation. They do not change (2.35)-(2.37). A next source comparison
can impose (2.41) together with the actual affine inner equation in
(2.38); it must retain the spatial phase and the two correlated terms.
Their further use to sign that complete nonlocal sum remains unpaid.
