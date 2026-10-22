# A2 continuation01: inner matching and the real two-wall quadratic

Advice/source-author candidate only. No native submission or acceptance.
The latest direct human override and its two named control records have
actually been read. The former absolute stop is superseded; no replacement
deadline is imposed. The original A2 body is preserved unchanged.

Fix k>0 and d in S2 before choosing the original obstacles, and fix the
coefficient of p=exp(ik d.x) to be exactly one. Each D_-,D_+ is a
nonempty bounded path-connected material with complete connected
one-sided embedded C-infinity boundary Gamma_-,Gamma_+ and connected
own exterior G_-,G_+. Assume closure(D_-) is compactly contained in
D_+ and the original sound-soft outgoing fields have the same complete
complex FF4 far field F. The normals nu_-,nu_+ point from the respective
materials into their own fluid. Put Omega=D_+ minus closure(D_-),
q=partial_nu- U_-, r=partial_nu+ U_-=partial_nu+ U_+, and
gamma=k/(16 pi^2). No convexity, genus, analytic-wall, nonresonance or
simple-eigenvalue assumption is imposed.

Set Fwd=2 gamma k integral_S2(1-d.omega)|F(omega)|^2 and
E_D=gamma k^2 integral_S2(1-d.omega)^2|F(omega)|^2. On Gamma_+ put
delta=d.nu_+ and d_T=d-delta nu_+. Norms without a boundary subscript
below are shell-volume L2 norms unless their region is specified.

We retain the original notation. Put
L=Delta+k^2, u=U_- on Omega, p=exp(ik d.x), T=partial_d-ik,
e=p^2 conjugate(u)-u, f=4ik p^2 conjugate(Tu), and
kappa_+=p^2 conjugate(r)-r. The full outgoing Dirichlet Green kernel of
G_- is G_-. Write S for its complete outer-wall single-layer trace.

The starting identities from the preserved A2 body are

    S r = S conjugate(r) = 0,
    W=G_-(kappa_+ delta_Gamma+),  V=G_-(1_Omega f),
    1_Omega e=W-V,
    Re(V,f)-Re(W,f)=4 k^2 ||u||_Omega^2.

In particular with H=Re G_-, beta=Im(conjugate(p) r),

    Re(W,f)=4 integral_Gamma+^2 H(x,z)
                    cos(k d.(z-x)) beta(x) beta(z),
    integral_Gamma+ beta = -k/(16 pi^2) ||F||_S2^2 < 0.

For B=r(x)conjugate(r(z)), t=d.(z-x), the same full boundary work is

    integral_Gamma+^2 H [(cos(2kt)-1) Re B - sin(2kt) Im B].

Both factors in the sine product reverse under x/z exchange, so that
term is symmetric and will be retained. Also, with delta=d.nu_+,
j_(r/p)=Im(conjugate(r) grad_Gamma+ r)-k|r|^2 d_T,

    integral_Gamma+ delta d_T.j_(r/p)
       =E_D+k integral_Gamma+ delta^3 |r|^2.

The continuation will test concrete sign implementations against the
complete inner-wall response, then derive a different estimate. These
starting identities alone establish no contradictory inequality.

For completeness these starting identities have the following short
full-domain proof, so the unverified old draft is not used as an
unproved mathematical premise. Accepted 4cd51a75ed22d09d gives
u in ker L_Omega subset H_0^1(Omega), u nonzero, L e=f and
(e,f)=-4k^2||u||^2. All inner products are conjugate-linear in the
first variable. Extending u by zero into G_+ gives
L(1_Omega u)=-r delta_Gamma+ in the open domain G_-, with zero inner
trace. The full outgoing inverse from ccec61f8b1a236b2 then identifies
that extension with the Green layer of r. Apply the same argument to
conjugate(u); it proves S r=S conjugate(r)=0 while keeping every mode
in ker L_Omega. Applying it to e gives

    L(1_Omega e)=1_Omega f-kappa_+ delta_Gamma+,
    1_Omega e=W-V.

These equations are valid in H1 and distributions. Smooth volume-source
approximation under the fixed outgoing inverse defines the volume
potential and its pairings, so no unproved diagonal differentiation is
used. Green between W and e on the shell gives

    C:=(W,f)_Omega=integral_Gamma+ conjugate(w) kappa_+,
    w=trace W=S kappa_+.

Thus C=(S kappa_+,kappa_+). Symmetry of G_- and
kappa_+=-2ip beta prove the real beta quadratic printed above.
Using S r=S conjugate(r)=0 gives its exactly equivalent cosine-minus-
sine expression. Finally (e,f)=(W,f)-(V,f) proves the stated positive
source-work difference. This proof also fixes all source signs and
both complete walls; there is no inner delta in the open set G_-.

Every volume and wall source here is fixed by the ORIGINAL q:

    S_-q(x)=integral_Gamma- exp(ik|x-y|)q(y)/(4pi|x-y|)dS_y,
    u=p-S_-q,
    f=-4ik p^2 conjugate(T S_-q),
    r=ik(d.nu_+)p-partial_nu+ S_-q.                 (C1.0)

These are the accepted original-source formulas of 4cd, using its
edce predecessor. No free density is substituted for q or r.

## 1. A particular universal sign implementation fails

One possible implementation would assert that the real outgoing
inner-Dirichlet volume Green form is nonpositive after imposing ALL
shell compatibility conditions. That statement is false, with the
original geometry and k held fixed. This is a test of an operator claim,
not a new physical source or counterpair.

Take a nonzero real smooth w compactly supported in a small ball in
Omega and let g=Lw. Green against every shell eigenfunction gives
Pi g=0. The outgoing Dirichlet Green potential of g on G_- is exactly
-w, since its equation is L(-w)=-g and it vanishes near BOTH walls and
near infinity. Therefore

    Re(G_- g,g)=||grad w||^2-k^2||w||^2.             (C1.1)

Choose w(x)=psi((x-x0)/epsilon), for any fixed nonzero real compact
smooth psi supported in a unit ball. The right side is

    epsilon ||grad psi||^2-k^2 epsilon^3||psi||^2>0

for sufficiently small positive epsilon. This is an analytic scaling
argument, not computation or a physical radius/root search. The test
has zero complete Cauchy data near both walls, includes the ENTIRE
shell kernel, and has zero far field. Thus kernel compatibility,
inner matching and radiation alone cannot justify that universal
nonpositive volume-form step. It does not refute a statement restricted
to the actual f=4ik JTu, and does not settle its sign.

## 2. A different estimate: positive kernel with both inner and outer costs

Fix any ball B_R containing closure(D_+) in its interior, and set
X=B_R minus closure(D_-). This is only an auxiliary bounded domain;
no artificial boundary condition is placed on the physical field.
Let R_0=(-Delta_D,X)^(-1), with ZERO trace on Gamma_- and S_R.
It exists by the positive Dirichlet form and Poincare inequality.
Its real symmetric kernel is denoted K_0. Every constant below depends
on this fixed original geometry and chosen R; no uniform smallness is
asserted. No Helmholtz resonance is inverted by R_0.

Here the auxiliary analytic construction needs no new spectral input.
Zero extension of an H_0^1(X) function into a containing cube and
one-dimensional integration along d prove the Poincare bound. Riesz
representation for integral grad z.grad w then supplies R_0 on the
H_0^1 dual. The surface-source trace bound and smooth-boundary
regularity are exactly the interfaces read in ccec §§0.1--0.2.
The Green kernel is the Newton kernel plus its harmonic correction
with negative Newton trace on Gamma_- and S_R; solve that correction
by a smooth lift and the same positive inverse. Green's formula gives
its symmetry. This also justifies the K_0 expansion used in §5.

Set g=p^-1 u=a+ib, with a,b real, and extend a,b by zero from Omega
into X, denoting the extensions a_0,b_0. They belong to H_0^1(X).
Define the ACTUAL complete outer-wall source components

    alpha=Re(conjugate(p) r), beta=Im(conjugate(p) r).

Their exact equations, including every outer-wall point, are

    -Delta a_0=-2k partial_d b_0+alpha delta_Gamma+,
    -Delta b_0= 2k partial_d a_0+ beta delta_Gamma+.   (C1.2)

The inner-wall conormals remain boundary conormals of X; they are not
interior deltas. The derivatives on the right are L2 functions, since
the zero traces make the extensions H1. The signs follow from
Delta a=2k partial_d b and Delta b=-2k partial_d a, and from
Delta(1_Omega b)=1_Omega Delta b-beta delta_Gamma+ in the open set X.

For a real surface density sigma define

    Y_sigma=R_0(sigma delta_Gamma+),
    Q_0(sigma,tau)=integral_X grad Y_sigma . grad Y_tau,
    Q_0(sigma)=Q_0(sigma,sigma).

The surface source is a bounded H_0^1(X) dual functional by the trace
bound, so these definitions apply directly to the actual smooth
alpha,beta. Testing its weak equation with Y_tau also proves

    Q_0(sigma,tau)=integral_Gamma+ sigma Y_tau
       =integral_Gamma+^2 K_0(x,z)sigma(x)tau(z)dS_x dS_z.

The Newton surface singularity is integrable for the actual smooth
densities, and this identity also follows by weak source approximation.
Also put

    Z_a=R_0(2k partial_d a_0),
    Z_b=R_0(2k partial_d b_0).

Equation (C1.2) is the exact full-domain representation

    a_0=Y_alpha-Z_b,       b_0=Y_beta+Z_a.           (C1.3)

For the actual inner source q put alpha_-=Re(conjugate(p)q) and
beta_-=Im(conjugate(p)q). Taking weak inner conormals in (C1.3) gives

    alpha_-=partial_nu- Y_alpha-partial_nu- Z_b,
    beta_-=partial_nu- Y_beta+partial_nu- Z_a.       (C1.3a)

These are the complete original inner-wall matching equations. All
terms have the needed weak conormal: their Laplacians are L2 in a
collar of Gamma_-, which is separated from Gamma_+. The actual smooth
data and elliptic regularity make these equalities smooth up to the
inner wall. Thus inner Dirichlet correction has not removed its normal
response or replaced it by zero.

Because a_0 and b_0 have zero trace on Gamma_+,

    integral_X grad a_0 . grad Y_sigma
      =integral_X grad b_0 . grad Y_sigma=0          (C1.4)

for EVERY such sigma. In particular the entire wall response is
orthogonal, in this POSITIVE auxiliary energy, to the compact actual
quadratures. This is not orthogonality in the outgoing Helmholtz form.

The full shell eigen-equation gives

    ||grad a||^2=||grad b||^2=k^2 N,
    integral_Omega grad a . grad b=0,
    N=||u||^2=||a||^2+||b||^2.                       (C1.5)

To check this without a phase or simplicity assumption, the gauge
equation is Delta g+2ik partial_d g=0 and g has zero complete trace.
Its bilinear test against g gives integral grad g.grad g=0. Also
(u,partial_d u)=0 follows from L((d.x)u)=2 partial_d u and Green with
u. Hence integral|grad g|^2=2k^2 N, proving all of (C1.5).

Let P be the orthogonal projection in real L2(X;R3) onto
{grad z:z in H_0^1(X)}. That subspace is closed by Poincare. Put

    S_a=||(I-P)(a_0 d)||^2,
    S_b=||(I-P)(b_0 d)||^2.

The weak equations for Z_a,Z_b give

    grad Z_a=-2k P(a_0 d),
    grad Z_b=-2k P(b_0 d).

Combining this with (C1.3)--(C1.5) yields the exact actual-source costs

    Q_0(beta)+k^2 N=4k^2(||a||^2-S_a),
    Q_0(alpha)+k^2 N=4k^2(||b||^2-S_b).              (C1.6)

Thus, in particular,

    0<=Q_0(beta)<=k^2(3||a||^2-||b||^2),
    0<=Q_0(alpha)<=k^2(3||b||^2-||a||^2).           (C1.7)

The nonnegative remainders S_a,S_b are specified projections of the
ACTUAL fields. They have not been discarded in (C1.6).

## 3. The original plane pays a strictly positive capacity cost

Let eta be the unique minimizer of integral_X |grad eta|^2 among real
H_0^1(X) functions with trace one on the WHOLE Gamma_+. The admissible
set is nonempty by a smooth cutoff and closed by the trace theorem.
Projection in the Dirichlet Hilbert space gives the minimizer. Define

    Cap=integral_X |grad eta|^2>0.

This is a condenser capacity with zero potential on both Gamma_- and
S_R. It contains the full original inner-wall response. It is neither
the free-space capacity nor a new physical experiment. Since

    integral_Gamma+ sigma
       =integral_X grad eta . grad Y_sigma,

Cauchy--Schwarz gives Q_0(sigma)>=(integral sigma)^2/Cap for every
real sigma. Original-source FF4 representation gives

    integral alpha=-Re F(d),
    integral beta=-Im F(d)=-gamma ||F||_S2^2<0.

Consequently the new complete inequalities are

    (Im F(d))^2/Cap
      <=Q_0(beta)=k^2(3||a||^2-||b||^2)-4k^2 S_a,
    (Re F(d))^2/Cap
      <=Q_0(alpha)=k^2(3||b||^2-||a||^2)-4k^2 S_b. (C1.8)

In particular

    |F(d)|^2/Cap+4k^2(S_a+S_b)<=2k^2 N.            (C1.9)

This controls both actual source quadratures, with the nonzero optical
term retained. It is a necessary original-pair inequality; no upper
bound on N making it contradictory has yet been proved.

## 4. All real source combinations and a strengthened spectral bound

The preceding calculation is joint, not two unrelated scalar estimates.
Let t=(t_1,t_2) be any real vector, and set

    sigma_t=t_1 alpha+t_2 beta,
    z_t=t_2 a_0-t_1 b_0,
    S_t=||(I-P)(z_t d)||^2.

Using (C1.2) for w_t=t_1 a_0+t_2 b_0, and the gradient orthogonality
in (C1.5), gives the ENTIRE quadratic inequality

    (t_1 Re F(d)+t_2 Im F(d))^2/Cap
       <=Q_0(sigma_t)
       =4k^2(||z_t||^2-S_t)-k^2 N |t|^2.          (C1.10)

Thus no cross pairing between alpha and beta has been discarded.
For example its polarized wall term is

    Q_0(alpha,beta)
      =-4k^2[(a,b)-((I-P)(a_0d),(I-P)(b_0d))].    (C1.11)

Here (a,b) in (C1.11) is the real volume integral of ab. A useful
explicit source-phase consequence follows by writing

    Z=integral_Omega (p^-1u)^2,
    G=[[||a||^2,(a,b)],[(a,b),||b||^2]],
    S=[[S_a,((I-P)a_0d,(I-P)b_0d)],
       [((I-P)a_0d,(I-P)b_0d),S_b]],
    ell=(Im F(d),-Re F(d))^T.

With s=(t_2,-t_1), the full matrix form of (C1.10) is

    4k^2(G-S)-k^2 N I >= ell ell^T/Cap,             (C1.11a)

where >= means nonnegative real quadratic form. The proof below that
S_a,S_b are positive applies to every nonzero combination of a,b:
such a combination has gradient norm squared k^2 N times the squared
coefficient norm by (C1.5). Thus S is positive definite. It follows that

    D:=4G-NI
       =[[N+2Re Z,2Im Z],[2Im Z,N-2Re Z]]
       >ell ell^T/(k^2 Cap).

Taking this two-by-two determinant, or expanding the rank-one update,
gives the concrete strict ORIGINAL-source phase inequality

    k^2 Cap (N^2-4|Z|^2)
       >N|F(d)|^2+2Re(Z conjugate(F(d))^2).         (C1.11b)

The right side is strictly positive: D>0 gives |Z|<N/2 and F(d)!=0
by the optical theorem. In particular this is a bound on a specified
shell-volume phase moment and the actual complete forward coefficient,
not a newly defined distance to a response range.

All terms in (C1.10) refer to the same physical field; t only selects
a real mathematical test combination. It does not change the physical
incident coefficient or assume additional observations.

Both S_a and S_b are strictly positive. In fact if (I-P)(a_0 d)=0,
there is psi in H_0^1(X) with grad psi=a_0d. Extend both functions by
zero to R3. The extension of psi is H1, so the identity still holds
distributionally. Commuting its mixed derivatives gives
grad a_0 cross d=0 on R3. Compact support then forces a_0=0: its
Sobolev restrictions to almost every transverse plane are constant
and compactly supported. This contradicts ||grad a||^2=k^2N>0.
The b case is identical. Thus (C1.9) has strict inequality if the
positive S terms are omitted.

There is also a purely spectral corollary, recorded with its exact
limited scope. For any nonzero complex shell eigenfunction u, the
same argument gives

    ||Re(p^-1u)||^2>N/4,
    ||Im(p^-1u)||^2>N/4.

It applies after any constant mathematical phase rotation of u.
For Z=integral_Omega p^-2 u^2, the minimum of either rotated real
quadrature norm is (N-|Z|)/2. Hence

    |integral_Omega p^-2 u^2|<N/2.                  (C1.12)

On the ENTIRE finite-dimensional eigenspace E=ker L_Omega this implies

    ||Pi J Pi||<1/2                                (C1.13)

for the fixed bounded smooth shell. Here the strict margin can depend
on the shell. To check the operator statement, let
B(u,v)=integral p^-2 uv. It is a complex symmetric bilinear form and
|B(u,u)|<=c_*||u||^2, with c_*<1/2 by compactness of the unit sphere
of E. Polarization gives

    |B(u,v)| <= c_*(||u||^2+||v||^2)/2,

and rescaling u,v by reciprocal positive numbers gives
|B(u,v)|<=c_*||u||||v||. Since B(u,v)=(Ju,v) on E, this is (C1.13).
This improves the earlier non-strict 1/sqrt(2) spectral estimate at
this smooth-shell scope. It is NOT a contraction of any physical
matching map; the full conormal and volume sources remain in (C1.10)
and in the original A2.25.

For the ORIGINAL defect this also yields an explicit source-sensitive
cost, without treating it as a homogeneous solution:

    ||Ju-u||^2=4||b||^2
      >=N+(Re F(d))^2/(k^2 Cap)+4S_b>N,
    ||Pi Ju-u||>(1/2)||u||.                         (C1.13a)

The first line is (C1.8), and the second is the triangle inequality
with (C1.13). These are lower bounds on corrections still owed by the
physical comparison. They do not make those corrections disappear.

## 5. Returning to the COMPLETE outgoing Helmholtz wall kernel

Write rho=|x-z| and t=d.(z-x), for x,z on Gamma_+, and define

    K_k(x,z)=Re G_-(x,z) cos(kt),
    E_R(x,z)=K_k(x,z)-K_0(x,z),
    Lambda_R=sup_(x in Gamma_+) integral_Gamma+ |E_R(x,z)|dS_z.

The kernel E_R is real symmetric and continuous on the complete
compact product, including its diagonal. Indeed

    G_-(x,z)=exp(ik rho)/(4pi rho)+H_k(x,z),
    K_0(x,z)=1/(4pi rho)+H_0(x,z),

where H_k and H_0 are smooth near Gamma_+ times Gamma_+: the boundaries
Gamma_- and S_R used for these kernel corrections are positively
separated from that product. The singular part of E_R is

    [cos(k rho)cos(kt)-1]/(4pi rho)=O(rho).

The remaining part is Re H_k cos(kt)-H_0 and keeps the ENTIRE inner
wall and outer-sphere corrections. In particular replacing E_R by
only the free-space cosine difference would be incorrect.

Symmetry and 2|beta(x)beta(z)|<=beta(x)^2+beta(z)^2 give the explicit
Schur bound

    |integral_Gamma+^2 E_R(x,z)beta(x)beta(z)|
         <=Lambda_R ||beta||_L2(Gamma+)^2.           (C1.14)

Consequently the ACTUAL full quadratic in A2.24--A2.26 obeys

    4(Im F(d))^2/Cap-4 Lambda_R||beta||^2
        <=Re C
        <=4k^2(3||a||^2-||b||^2)-16k^2 S_a
                                      +4 Lambda_R||beta||^2. (C1.15)

This is a proved-in-draft inequality, rather than an assigned sign to
Re G_-. Both the symmetric sine term and all off-diagonal contributions
are in K_k and therefore in the displayed estimate. None has been
deleted to obtain the positive capacity term.

Together with the original exact source work it gives the new necessary
whole-source comparison

    Re(V,f)+4 Lambda_R||beta||^2
        >=4k^2 N+4(Im F(d))^2/Cap.                  (C1.16)

The optical term is strictly positive. The right side has been paid by
an explicit positive-kernel estimate and inner-wall capacity; however,
no independent upper bound on the left side below that right side is
proved. A sign theorem on the physical source still needs such control.

## 6. Paying a bound on the entire cubic pressure moment

The remaining local current in the original A2.30 is kept exactly:

    I_phase=integral_Gamma+ delta d_T.j_(r/p)
        =E_D+k M_3,
    M_j=integral_Gamma+ delta^j |r|^2,
    delta=d.nu_+,   M_1=-Fwd.                      (C1.17)

Here M_0>0, 0<Fwd<=M_0, and E_D<k Fwd by the accepted original-source
identities. This time the cubic term is bounded rather than renamed.
To verify (C1.17) directly, the outgoing original derivative v=TU_+
has trace delta r and conormal
d_T.grad_Gamma+ r-(div_Gamma+ nu_+)delta r-ik r.
Its radiation flux E_D is therefore
integral delta d_T.j_r-k M_1. Subtracting the demodulation term
k integral delta(1-delta^2)|r|^2, and using M_1=-Fwd, gives
E_D+k M_3 exactly. The full cubic wall term survives this calculation.

For every real x in [-1,1], direct polynomial factorization gives

    x^3-(3/4)x+1/4=(x+1)(x-1/2)^2>=0,
    x^3-(3/4)x-1/4=(x-1)(x+1/2)^2<=0.

Therefore, without deleting ANY part of the actual wall,

    -(M_0+3 Fwd)/4 <= M_3 <= (M_0-3 Fwd)/4.       (C1.18)

There is a sharper upper bound in the backward-pressure regime. Put
s=Fwd/M_0. If 1/2<=s<=1, set c=-s; then for every x in [-1,1],

    x^3-3c^2x+2c^3=(x-c)^2(x+2c)<=0.

Integration and M_1=c M_0 give M_3<=-Fwd^3/M_0^2. Thus the complete
actual cubic-current estimate is

    E_D-k(M_0+3Fwd)/4 <= I_phase
      <= E_D+k U_3,

    U_3=(M_0-3Fwd)/4,                 if Fwd<=M_0/2,
    U_3=-Fwd^3/M_0^2,                 if Fwd>=M_0/2. (C1.19)

These upper envelopes are optimal for the scalar moment relaxation
that retains only nonnegative pressure, total mass and first moment:
equality in the upper linear bound is supported at -1/2 and 1, while
the tangent bound in the second case is attained by the scalar mass
at x=-s. The lower bound uses -1 and 1/2. This observation concerns
only equality of scalar polynomial inequalities. No such scalar
measure is asserted to be an original physical normal source, and no
obstacle, donor, root or counterpair is being constructed.

For example the explicit ACTUAL-source condition

    Fwd>=M_0/2 and E_D<k Fwd^3/M_0^2                (C1.20)

is sufficient for I_phase<0. None of the allowed CB hypotheses has
been shown to imply (C1.20). Even when it holds, it signs the weighted
diagonal coefficient in A2.31, not the complete off-diagonal quadratic
in A2.25. That full quadratic remains controlled only as in (C1.15).

The two estimates address different previously unpaid pieces:
(C1.15) retains the whole Helmholtz kernel with an explicit Schur price,
and (C1.19) bounds the ENTIRE cubic moment with sharp scalar constants.
They do not supply an independent contradiction to (C1.16).

## 7. Scope, comparison and remaining physical consumer

The principal result is the actual two-quadrature source inequality
(C1.10), its optical/capacity consequence (C1.9), and its full outgoing
Green transfer (C1.15)--(C1.16). They use inner matching (C1.3a), both
zero walls, and the whole shell eigenspace. The isolated corollary
(C1.13) is stronger spectral loss, but is not promoted to source
contraction. The old resonant correction c=Pi Ju-u and full complement
h=4ik R_Omega JTu still occur in the original A2 body unchanged.

Compared with the exposed A1 source decomposition, a compatible test's
original-plane channel can be entirely consumed by its inner correction.
Here the positive Laplace energy and condenser test instead retain the
nonzero original optical channel as the explicit lower term
(Im F(d))^2/Cap. The cost of transferring it back to the real Helmholtz
quadratic is the full E_R kernel, bounded in (C1.14). This does not
contradict A1 or remove its own original-wall correction. R1's full
conormal bookkeeping is consistent with (C1.3a). Both comparisons
are advice from exposed drafts, not mathematical predecessors.

First unpaid arrow: an additional original-source estimate on
Re(V,f)+4 Lambda_R||beta||^2 strong enough to lie below the strictly
positive right side of (C1.16), or sharper signed control of E_R
coupled to V. No such estimate has been established. Negative mean
beta, improved spectral compression, the cubic bound and radiation
positivity do not by themselves give it. General N, CB and SC remain
open, and this strict-nesting task does not address X.

## 8. Late comparison with main's correlated nonlinear Gram note

At the natural report point the 03:48 FOLLOWUP was actually read,
including the complete MAIN_03_CORRELATED_NONLINEAR_SOURCE_GRAM.md.
Its finite Gram elimination and denominator-cleared continuation are
consistent CONDITIONALLY on its E2 entrance (M3.1), finite amplitude
measure, and weighted-space definitions. This continuation has not
read/reverified E2's whole amplitude/H^-1 entrance, and does not use
it as a mathematical premise.

In particular, multiplying the finite nonlinear identity by
rho^(M+4) does clear the differentiated odd phase-power denominators:
M-|m| is even and nonnegative for every retained m. The continued
identity involves only the actual U and its derivatives. Its plane
limit tests a finite Laurent polynomial, so that argument does not
require continuing a shell eigenfunction into the own exterior.
This checks that specific comparison step, not the full E2 theorem.

Our matrix (C1.11a) is a real two-dimensional constraint in a positive
Dirichlet gradient space, involving individual actual outer-wall source
moments. Main's matrix is a complex Gram matrix in the amplitude
measure and uses nonlinear differences of both wall moments. Their
norms, right sides and projections are different; neither can be
substituted into the other. In particular the m=1 full-wall moment
difference vanishes by the original plane Green balance, whereas
the individual moment in this proof is -F(d)!=0. Inserting m=1 into
main's quotient B_m/(m^2-1), or identifying that quotient with the
individual optical moment, would not be a valid new lower bound.
Both complete candidates currently give necessary inequalities, with
no independently proved opposite comparison.
