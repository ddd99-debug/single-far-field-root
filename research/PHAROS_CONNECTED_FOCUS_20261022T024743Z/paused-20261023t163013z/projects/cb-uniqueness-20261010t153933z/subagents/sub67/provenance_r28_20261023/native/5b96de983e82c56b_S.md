# Capacity transfer about a nonempty reference pair

This is one conditional transfer theorem. The reference condition (R) is
an independently provided hypothesis, not a conclusion for arbitrary
reference geometry. The proof retains every current shell eigenfield,
the entire reference kernel, and each complete signed wall source.

## Definitions and the independently supplied reference test

Fix k>0 and d in S^2 before any obstacles and put p(x)=exp(ik d·x), with
coefficient exactly one. Write L=Delta+k^2 and
Phi_k(x)=exp(ik|x|)/(4pi|x|). Let B_R and B_{L_ext} be concentric open balls in R^3,
with 0<R<L_ext. Every obstacle considered has closure in B_R, is a nonempty
bounded open set with complete embedded one-sided C-infinity boundary, and
has connected own exterior. The moving pairs are original CB pairs:
material path connected, complete boundary connected, and
closure(D_-) compactly contained in D_+. No uniform boundary-chart,
curvature, separation, or topological bound is imposed.

Fix smooth strictly nested reference obstacles A_-^0,A_+^0 of the same type.
Set Omega_0=A_+^0 minus closure(A_-^0), let
E_0=ker(-Delta^D_{Omega_0}-k^2) be its ENTIRE complex Dirichlet eigenspace,
and let Pi_0 be the L2(R^3) orthogonal projection onto its zero extensions.
When a projected field is supplied to a reference conormal map, its
restriction to Omega_0 is understood.
For e_0 in E_0 set r_0=partial_{nu_+^0}e_0 and
G_0e_0=Phi_k*(r_0 dS_{Gamma_+^0}). Material normals point from material into
its own fluid; outer derivatives of shell fields use this same direction.

The reference input is the following independently established condition:

(R) There are a ball B compactly contained in A_-^0, a finite-order smooth
linear differential operator Q_0 near closure(B), and a nonzero constant
 gamma such that

    Q_0p=gamma p,       Q_0(G_0e_0)=0 on B for EVERY e_0 in E_0.

For provenance, the original confocal C136/C137 input specifies
y=x-c, where c is a fixed center, real alpha_1,alpha_2,alpha_3 and
s_-<s_+ with s_-+alpha_i>0, and
A_±^0={x:sum_i y_i^2/(s_±+alpha_i)<1}. Its supplied (R)-data are

    K_0=sum_(i<j)(y_i partial_j-y_j partial_i)^2
                                     +sum_i alpha_i partial_i^2,
    m=dim_C E_0,  P_0(z)=det(zI-K_0|E_0),
    Q_0=partial_v^(2m)P_0(K_0),  gamma=(2m)!(-k^2)^m,

where v is a fixed real unit vector perpendicular to d. If m=0,
P_0=Q_0=gamma=1. The exact historical source is C137 packet002,
STATEMENT_PACKET_002.md and PROOF_PACKET_002.md Lemma 3, at commit
99e34bc1c748dda09f0130ed9220dc87be4813da; its full source path and binding
are given in the proof's source note. The historical all-region identities
are used here only as an eligible independent input (R). No existence
assertion for another reference geometry or unknown current gap is made.
This paragraph identifies only that historical instance; the theorem
applies to any fixed reference satisfying the explicit condition (R).

Choose once and for all rho in C_c^infinity(B;R), rho>=0, integral rho=1.
Using the formal BILINEAR transpose, set

    f=Q_0^t(rho/(gamma p)),
    ell_f(h)=integral f(x)h(x) dx,
    H_f(y)=integral f(x)Phi_k(x-y) dx.

Then f is a fixed smooth compactly supported complex function,
H_f is smooth on all R^3, and

    ell_f(p)=1,        ell_f(G_0E_0)=0.                  (R1)

These are mathematical tests of the fixed fields, not additional incidence
or measurement data.

Capacity has the C043 normalization

    cap(K)=inf integral_R3 |grad eta|^2,

where eta ranges over real compactly supported smooth functions at least
one near the compact set K. For a moving pair define

    K_±=closure(D_± triangle A_±^0),
    t=cap(K_-)+cap(K_+),       K=K_- union K_+.

In particular cap(K)<=t. A superscript 0 on a shell field denotes its zero
extension to R^3. H^{-1}(R^3) is the dual of the usual H^1(R^3); surface
sources below are distributions in this fixed ambient space, rather than
moving trace-space coordinates.

## Transfer and exclusion theorem

There are positive constants delta_inv, M_inv, C_rsp, C_E, C_mu, depending
only on the fixed reference data, k,R,L_ext (and on the specified p where a
response is involved), with the following properties for t<=delta_inv.

**1. Entire outgoing inverses and actual original-p responses.**
On H=H^1(B_{L_ext}) put

    V_D={w in H : w=0 a.e. in D},
    a(w,z)=integral_{B_{L_ext}} (grad w·grad conjugate(z)-k^2 w conjugate(z))
                         -<T_k Tr_extw,Tr_extz>,
    b_p(z)=<(partial_r-T_k)p,Tr_extz>,

Here L_ext is the outer radius, distinct from the operator L=Delta+k^2;
Tr_ext is the trace on the sphere boundary(B_{L_ext}), and T_k is its
COMPLETE outgoing Dirichlet-to-Neumann operator.
For each of the two reference obstacles, every legal D within capacity
 delta_inv has its entire restricted inverse bounded by M_inv:

    ||(a|V_D)^(-1)||_{V_D' -> V_D} <= M_inv.           (1)

Here V_D' is the complex anti-dual with its induced H^1 norm. No shell or
interior resonance is removed from the physical outgoing problem.

Let U_D=p+s_D be the actual total Dirichlet field and u_D its zero extension
into D. Set Sigma_D=L u_D=(partial_nu U_D)dS_{Gamma_D}. Use FF4,
s_D(r theta)=exp(ikr)F_D(theta)/(4pi r)+O(r^-2). Then, for j in {-,+},

    ||u_{D_j}-u_{A_j^0}||_{H1(B_{L_ext})}
      +||Sigma_{D_j}-Sigma_{A_j^0}||_{H^-1(R3)}
      +||F_{D_j}-F_{A_j^0}||_{L2(S2)}
        <= C_rsp sqrt(cap(K_j)).                    (2)

The same far-field estimate holds in each fixed C^q(S^2) norm, with its own
fixed constant. In particular the original-p bound

    ||u_{D_-}||_{H1(B_{L_ext})} <= A_*:=max(1,M_inv||b_p||_{H'})       (3)

is obtained without assuming matching data. This is a bound for the actual,
unrenormalized field. Equation (1) is uniform boundedness, not a claim of
operator-norm convergence of arbitrary moving trace maps.

**2. All shell modes and both separate signed sources.**
For Omega=D_+ minus closure(D_-), retain the full space

    E_D={e in H_0^1(Omega;C):Le=0 weakly}.

For every e in E_D define the two correlated signed measures

    mu_-(e)=(partial_nu_- e)dS_{Gamma_-},
    mu_+(e)=(partial_nu_+ e)dS_{Gamma_+},
    g_e=Phi_k*mu_+(e) on R^3.

Thus L e^0=mu_-(e)-mu_+(e). Let mu_±^0(Pi_0e^0) be the corresponding
reference conormals of the SAME projected reference field. Then

    ||e^0-Pi_0e^0||_{H1(R3)} <= C_E sqrt(t)||e||_{L2(Omega)},   (4)

    ||mu_±(e)-mu_±^0(Pi_0e^0)||_{H^-1(R3)}
                           <= C_mu sqrt(t)||e||_{L2(Omega)}. (5)

Consequently (5) controls every signed weak source pairing with a fixed
H^1(R^3) test, and every bounded family of such tests. All current modes,
all reference multiplicities, and both wall sources occur. No equality of
kernel dimensions is assumed.

The estimate paying for source pieces on the defects is explicit. If
w=|e^0| and nu_e=Lw, then nu_e is a finite positive measure and

    |mu_-(e)|+|mu_+(e)| <= nu_e,
    nu_e(R3)=k^2 integral_Omega |e|,
    0<=N nu_e=k^2Nw-w<=M_{k,R}||e||2,
    ||e||infinity<=M_{k,R}||e||2,                     (6)

where N is convolution with 1/(4pi|x|), and one possible constant is
M_{k,R}=k^2 sqrt(12pi R)/(4pi). Potentials are read in their finite-energy
representatives; the pointwise bound also gives the a.e. bounds used here.
For any compact H contained in B_R and any signed or complex measure sigma
with |sigma|<=1_H nu_e,

    ||sigma||_{dot H^-1(R3)}<=M_{k,R}sqrt(cap(H))||e||2,
    |sigma|(R3)<=M_{k,R}cap(H)||e||2.                 (7)

The homogeneous norm in (7) is dual to the gradient norm on
 dot H^1(R^3), the completion of C_c^infinity for that norm. This supplies
(5) without a common collar between the actual walls. In particular,

    ||g_e||_{Linf(R3)}<=M_{k,R}||e||2.                (8)

**3. A transferred C137 test with the missing-core term retained.**
For a fixed cutoff zeta=1 near closure(B_R) with compact support in B_{L_ext},
put C_src=C_mu||zeta H_f||_{H1(R3)}. Equations (R1) and (5) give

    |ell_f(g_e)|<=C_src sqrt(t)||e||2,     e in E_D.   (9)

No assumption that B lies in D_- or even in D_+ is made. If a particular e
were to satisfy the full source reproduction g_e=p throughout D_+, the
EXACT remaining comparison would instead be

    1=ell_f(g_e)+integral_{B minus D_+} f(x)(p(x)-g_e(x)) dx.  (10)

Let S be any fixed constant in the Euclidean Sobolev inequality
||v||6<=S||grad v||2 on dot H^1(R^3), and set C_def=S^6||f||infinity.
Then (8) and the capacity-volume inequality give

    1 <= C_src sqrt(t)||e||2
                    +C_def t^3(1+M_{k,R}||e||2).     (11)

Source reproduction identifies this e with the restriction of the ACTUAL
U_{D_-}[p], by the complete two-wall layer identity and outgoing uniqueness.
It therefore obeys (3). Equal actual FF4 data imply exactly such a source
reproduction, with the actual shell field.

It follows that any positive tau satisfying

    tau<=delta_inv,
    C_src A_* sqrt(tau)+C_def(1+M_{k,R}A_*)tau^3<1     (12)

excludes every matching pair in the stated class with t<=tau. For example
one can choose

    tau_*=min(delta_inv,
              [4 max(1,C_src A_*)]^(-2),
              [4 max(1,C_def(1+M_{k,R}A_*))]^(-1/3)). (13)

The right side of (11) is then at most 1/2. Thus
F_{D_-}(.;d,k) is not identical to F_{D_+}(.;d,k), and no element of the
complete E_D reproduces p through its outer source on the whole D_+.
Every constant in this budget is fixed before hypothesizing current
matching. The uniform-inverse threshold is existential, and no numerical
value or optimized exponent is asserted.

## Exact scope

This is a capacity neighborhood of an independently excluded NONEMPTY
reference pair. It is not the fixed general CB theorem and does not control
arbitrary competitors to a single near-reference obstacle. No unproved
path between neighborhoods is used. It provides a full-source transfer in
addition to the weaker direct far-field-continuity proof of openness.

A fixed reference cutoff is used in the proof, but its being a separator
for the moving walls is NOT assumed: (7) pays its misassigned wall pieces.
The original C137 point-jet functional is replaced by the smooth volume
representative (R1); (10) pays the part of that test lying outside current
material. If one insists on using the original point evaluation with no
such correction, a uniformly separated evaluation region in D_+ is an
additional interface to check. That interface is unnecessary for the
present weak-source certificate.

Small capacity of the CLOSED symmetric difference controls localized
changes; it is not weaker than C^4 closeness in every direction. A thin
layer covering a fixed surface patch can retain positive capacity as its
thickness tends to zero. No family of new geometries or physical
counterexamples is constructed here.
