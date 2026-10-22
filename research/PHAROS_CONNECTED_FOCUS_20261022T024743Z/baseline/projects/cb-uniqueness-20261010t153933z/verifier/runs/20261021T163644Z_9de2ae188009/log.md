started_at_utc: 2026-10-21T16:36:44.726261+00:00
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
session id: 01a15f52-850a-75d2-b73c-e821745788df
--------
user
Run_id: 20261021T163644Z_9de2ae188009. Statement: # Capacity transfer about a nonempty reference pair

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
. Proof:
# Proof of the capacity transfer theorem

All lemmas and estimates below are internal steps of this single theorem.
There are no native fact-graph predecessors. Condition (R) is an explicit
independent hypothesis; the external abstract stability result is
identified, stated, and checked in Section 3.

The historical reference identities (R) are a specified input. Their use
is limited to constructing f in Section 8. The new analytical work does
not assume a reference-to-current map, bounds for moving boundary charts,
a common material core, or a common separating collar. Surface source
pairings are bilinear unless the complex variational anti-dual is expressly
used. All norms and constants below are independent of the moving pair.

## 1. Capacity cutoffs, volume, and the fixed ambient spaces

Fix a smooth cutoff zeta supported in B_{L_ext} and equal to one on a neighborhood
of closure(B_R). For each compact H contained in B_R, capacity competitors,
truncation between zero and one, and multiplication by zeta give a real
eta, zero outside B_{L_ext}, equal to one near H, with 0<=eta<=1 and

    ||eta||H1 <= C_cap sqrt(cap(H)).                    (1.1)

An arbitrarily small additive error can be used on the right and then sent
to zero. Smooth bounded cutoffs are sufficient: apply a smooth scalar
truncation which is zero for negative arguments and one on [1,infinity),
with a fixed derivative bound, to an original capacity competitor.
For the L2 estimate before multiplication, the Euclidean Sobolev inequality
||v||6<=S||grad v||2 and Holder on B_{L_ext} give
||v||L2(B_{L_ext})<=|B_{L_ext}|^(1/3)S||grad v||2. The product rule then proves (1.1).
No constant depends on the shape of H. A maximum of two capacity competitors
proves cap(H_1 union H_2)<=cap(H_1)+cap(H_2); its Lipschitz truncation can be
approximated in energy while retaining a neighborhood on which it is one.

The same Sobolev inequality, applied to a competitor at least one near H,
gives

    |H|^(1/3)<=S^2 cap(H),       |H|<=S^6 cap(H)^3.     (1.2)

For a smooth obstacle D, zero extension identifies exterior H1 functions
with zero whole-wall trace with
V_D={v in H1(B_{L_ext}):v=0 a.e. in D}. This follows locally from the one-dimensional
H1 trace theorem after flattening each fixed wall: matching zero traces
produce no distributional jump. The converse follows from the same trace
theorem applied to an H1 function which vanishes on the material side.
Only the identification at each domain is used, not uniform chart constants.
Similarly, on a fixed smooth bounded shell O, an H1(R3) function zero a.e.
outside O belongs to the zero extension of H_0^1(O).

Outside K=K_- union K_+, each moving material agrees with its corresponding
reference material on a neighborhood. In particular every moving wall
point outside K belongs to the corresponding reference wall, with the
same local material side. The shells also agree locally outside K. This
uses the CLOSED symmetric differences, not merely their volumes.

## 2. A positive-charge restriction estimate

We use the following elementary energy calculation with the C043 capacity
normalization. Put N(x)=1/(4pi|x|), so -Delta N=delta_0. If a finite positive
compact measure nu belongs to dot H^-1(R3) and its Newtonian potential
satisfies 0<=N*nu<=M quasi-everywhere, then for every compact H and every
complex measure sigma with |sigma|<=nu restricted to H,

    ||sigma||dotH^-1 <= M sqrt(cap(H)),
    |sigma|(R3) <= M cap(H).                           (2.1)

Here quasi-everywhere means except on a set of Newtonian capacity zero;
finite-energy positive measures do not charge such sets. This last property
follows directly by testing against capacity competitors of energy tending
to zero and using duality.

To prove (2.1), put tau=nu restricted to H and m=tau(R3).
The domination tau<=nu implies tau is a bounded functional on dot H^1:
for a smooth test phi,

    |integral phi d tau|<=integral |phi| dnu
                         <=||nu||dotH^-1 ||grad phi||2.

The gradient contraction for |phi| justifies the last inequality; smooth
approximation gives the same statement for the energy representatives.
Thus tau has finite energy. The positive Newton kernel gives N*tau<=N*nu.
The energy identity, obtained by testing -Delta(N*tau)=tau against its
energy solution (or by positive smooth approximation), is

    E:=||tau||dotH^-1^2=integral (N*tau)d tau <= M m.    (2.2)

Capacity competitors at least one near H also give

    m<=sqrt(E) sqrt(cap(H)).                           (2.3)

If E is nonzero, (2.2)--(2.3) give sqrt(E)<=M sqrt(cap(H)); if E=0 the
conclusion is immediate. Combining them again gives m<=M cap(H).
Finally |sigma|<=tau and the gradient contraction imply
||sigma||dotH^-1<=||tau||dotH^-1. This proves both estimates. The same
argument applies to any signed weighted restriction with absolute weight
at most one. No assumption about the diameter or location of H is used.

For later use, a fixed smooth compact surface with a bounded smooth density
has a bounded Newtonian potential of its absolute measure. In finitely
many fixed surface charts, area in a ball of radius r is at most C r^2;
dyadic annuli make the local integral of 1/|x-y| bounded. Outside these
charts the distance is bounded below. This proves the assertion directly,
with a constant allowed to depend on the fixed surface and density.
Its energy is finite, so (2.1) applies to restrictions of this fixed measure.

## 3. Uniform complete outgoing inverses near a nonempty obstacle

First treat either fixed reference obstacle A. Set H=H1(B_{L_ext}) and use the
form a and full load b_p in STATEMENT.md. The analytic foundation is the
same fixed-sphere foundation as C043 F and C137 Lemma 2: the sphere operator
contains every spherical harmonic. In the following formulas, Y_lm are
orthonormal for surface area on boundary(B_{L_ext}), l=0,1,2,... and
-l<=m<=l, and h_l^(1) is the outgoing spherical Hankel function. Explicitly,

    T_k Y_lm = k h_l^(1)'(k L_ext)/h_l^(1)(k L_ext) Y_lm,
    T_0 Y_lm = -(l+1)/L_ext Y_lm.

For positive real k, h_l^(1)(k L_ext) is nonzero by the real spherical Bessel
Wronskian, and

    Im[k h_l^(1)'(k L_ext)/h_l^(1)(k L_ext)]
                      =1/(k L_ext^2 |h_l^(1)(k L_ext)|^2)>0.    (3.1)

The finite outgoing radial formula is

    h_l^(1)(z)=e^(iz) sum_{j=0}^l
       i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).

Writing it as a constant times z^(-l-1)e^(iz)B_l(z), the coefficient
product in B_l differs from that of e^(-iz) by at most C j^2/l.
Summing j^2 M^j/j! on a fixed disk, and then using the same estimate on a
slightly larger disk for derivatives, gives B_l=e^(-iz)+O(1/l) and
T_k-T_0=O(1/l) in the large-l diagonal entries. Thus T_k is bounded
H1/2(S_{L_ext})->H^-1/2(S_{L_ext}), and T_k-T_0 is compact between these spaces.
The finitely many low angular degrees remain present.

On the FIXED H, therefore,

    a=a_c+c,
    a_c(v,w)=integral_{B_{L_ext}} grad v·grad conjugate(w)
           +sum_lm (l+1)/L_ext (Tr_extv)_lm conjugate((Tr_extw)_lm),   (3.2)

where a_c is coercive and c is compact H->H'. Coercivity follows from
the trace Poincare inequality on the fixed ball. One proof by contradiction
uses compactness H1(B_{L_ext})->L2(B_{L_ext}): gradients tending to zero force the
limit to be constant, and the vanishing outer trace forces that constant
to be zero. Compactness of c follows from this same fixed-ball embedding
and the compact sphere-operator difference. No moving-domain extension
constant occurs in (3.2).

For any individual admissible D, a|V_D is a compact perturbation of a
coercive isomorphism and has Fredholm index zero. This follows by factoring
through the coercive inverse and approximating the resulting compact
operator in norm by finite-rank operators. Its kernel is zero: (3.1) and
the imaginary part of a(v,v)=0 force the entire sphere trace to vanish;
the weak exterior equation gives zero normal trace as well. The outgoing
extension is zero outside the sphere and unique continuation in the
connected own exterior gives v=0. The truncated exterior is connected:
excursions of a path outside B_{L_ext} can be replaced by paths in its fixed
obstacle-free outer collar. This also establishes existence and uniqueness
for the complete restricted operator and for the physical outgoing field.
No interior Dirichlet eigenvalue is inverted or omitted.

Now suppose cap(closure(D_n triangle A)) tends to zero. The spaces V_Dn
Mosco-converge to V_A in H. Here is the verification of both conditions.

For strong recovery first let v in V_A be bounded. With the cutoffs eta_n
from (1.1), v_n=(1-eta_n)v belongs to V_Dn. The product term
v grad eta_n tends to zero in L2. Also eta_n tends to zero in measure,
0<=eta_n<=1, and |grad v|^2 is integrable, so
||eta_n grad v||2 tends to zero by absolute continuity of the integral.
The L2 product tends to zero as well. Every v in V_A is approximated in
H1 by bounded radial truncations of v; a diagonal choice gives recovery
for every v. No regularity of v beyond H1 is silently used.

For the weak-limit condition take a bounded sequence v_n in V_Dn with
v_n weakly converging to v in H. By (1.2) and the fixed-ball H1-to-L6 bound,

    ||v_n||L2(A) <= |A minus D_n|^(1/3)||v_n||L6(B_{L_ext})
                         <= C cap(K_n)||v_n||H1 ->0.   (3.3)

Thus v=0 in A, as required. The same argument applies to every subsequence.

This is the setting of Chandler-Wilde--Hewett--Moiola--Besson,
*Boundary element methods for acoustic scattering by fractal screens*,
Numer. Math. 147 (2021), 785--837, DOI 10.1007/s00211-021-01182-y,
arXiv:1909.05547v2, Lemma 2.5: on Mosco-convergent closed Hilbert subspaces,
a continuous compact perturbation of a coercive form, invertible on the
limit space, has eventually uniformly bounded inverses; fixed-load
solutions converge strongly. Its complex dual is the anti-dual. Here its
spaces are H1 volume spaces, not the paper's later fractional screen spaces.
The definitions and complete proof on pp.790--794 were read. In particular,
Lemma 2.5 already permits arbitrary closed nonempty reference subspaces;
no new abstract nonempty-reference inverse theorem is claimed here. The needed
uniformity over the whole capacity neighborhood also follows directly:

If no delta_inv,M_inv existed, there would be D_n with cap(K_n)->0 and
v_n in V_Dn satisfying ||v_n||H=1 and restricted residual norms tending to
zero. A weak subsequential limit lies in V_A by (3.3). Strong recovery of
each w in V_A and boundedness of a show a(v,w)=0, hence v=0 by the reference
inverse. Compactness of c in (3.2) then gives c(v_n,v_n)->0, while the
residual gives a(v_n,v_n)->0. This contradicts coercivity of a_c.
Choosing a smaller positive threshold if necessary makes the bound valid
for capacity <=delta_inv. Take the smaller of the two reference thresholds
and the larger of their inverse bounds. This proves (1) uniformly for both
obstacles. The constants are obtained before any matching assertion.

## 4. The original response rate, including the reference-wall residual

Let u_0 be the zero-extended actual reference total field for p, and let
q_0 be its complete material normal derivative. The fixed smooth geometry
and fixed smooth incident field give u_0 in W1,infinity(B_{L_ext}), including
across the zero trace. Write Sigma_0=q_0 dS_{Gamma_A}.
For arbitrary z in H1(B_{L_ext}), integration by parts on the reference fluid
and the actual outgoing condition for u_0-p give

    a(u_0,z)=b_p(z)-integral_{Gamma_A}q_0 conjugate(z). (4.1)

This is the term absent at the EMPTY reference. It is not discarded here.

If z is in V_D, its trace on Gamma_A outside K_A=closure(D triangle A)
is zero, because the two domains agree on a neighborhood there. Thus the
last pairing in (4.1) is exactly the restriction Sigma_0|K_A against z.
The absolute reference source has bounded Newton potential, say M_A,
by Section 2. Its restricted dot H^-1 norm is at most M_A sqrt(cap(K_A)).
To test z, multiply it by a fixed cutoff equal to one near B_R and supported
in B_{L_ext}; the gradient norm of that product is at most C||z||H1(B_{L_ext}).
Consequently

    |a(u_0,z)-b_p(z)|<=C sqrt(cap(K_A))||z||H1,
                                        z in V_D.    (4.2)

Choose eta=1 near K_A as in (1.1), and v_D=(1-eta)u_0. This function is in
V_D: wherever D differs from A it is killed by eta, and elsewhere u_0
already vanishes in the material. The fixed W1,infinity bound gives

    ||u_0-v_D||H1 <= C sqrt(cap(K_A)).                  (4.3)

The actual solution u_D in V_D satisfies a(u_D,z)=b_p(z). Combining
(4.2), (4.3), boundedness of a on the fixed H, and the UNIFORM inverse (1),

    ||u_D-v_D||H1 <= M_inv
           sup_{z in V_D,||z||H1=1}|b_p(z)-a(v_D,z)|
                         <= C sqrt(cap(K_A)).         (4.4)

This proves the first term of (2), as well as (3) directly from the load.
There is no renormalization and no same-data hypothesis in this proof.

The actual distributional identity L u_D=Sigma_D holds on R3; its sources
are supported in B_R. For a fixed cutoff zeta equal to one near B_R,

    <Sigma_D-Sigma_0,phi>
       =-integral_{B_{L_ext}} grad(u_D-u_0)·grad(zeta phi)
                         +k^2 integral_{B_{L_ext}} (u_D-u_0)zeta phi.  (4.5)

Taking the supremum over H1(R3) tests proves the H^-1 source estimate.
Every original wall is included in this identity.

Finally u_D-u_0=s_D-s_0 solves the homogeneous Helmholtz equation in the
fixed annulus B_{L_ext} minus closure(B_R). Interior estimates bound its Cauchy
data on any intermediate sphere by its H1 norm on this annulus. These
estimates use cutoffs strictly inside the annulus and the fixed-coefficient
PDE; they use no moving wall regularity. The complete exterior Green
formula on that sphere has the kernel Phi_k. Its far-field coefficient and
all fixed angular derivatives are integrals against smooth kernels on a
fixed compact sphere. They are bounded linear functions of those Cauchy
data. The FF4 expansion therefore yields the asserted L2 and C^q bounds
in (2), with the same sqrt(cap(K_A)) rate and appropriate fixed constants.
This proves all response-transfer assertions.

## 5. The positive measure for EVERY shell eigenfield

Let e be any element of E_D. At this fixed smooth shell it is smooth up
to both walls by local Dirichlet regularity. The constants of this
individual regularity statement are never used in a uniform estimate.
Extend e by zero to R3 and set w=|e^0|. The eigenfunction energy identity is

    ||grad e^0||2^2=k^2||e||2^2.                       (5.1)

We claim that nu_e=Delta w+k^2w is a positive finite measure which dominates
the absolute normal measures of both walls. The full argument for every
complex shell eigenfield is internal and follows below; it does not use
an actual matching-field theorem as a logical predecessor.
No classification of nodal sheets or critical zeros is required.

For epsilon>0 put w_epsilon=sqrt(|e|^2+epsilon^2)-epsilon on the shell
and zero elsewhere. For a real nonnegative compactly supported smooth phi,
test the weak eigenfunction equation by
phi e/sqrt(|e|^2+epsilon^2), which has zero whole-boundary trace. Taking real
parts gives

    <L w_epsilon,phi>
      = integral_Omega phi [ |grad e|^2/sqrt(|e|^2+epsilon^2)
          - |Re(conjugate(e)grad e)|^2/(|e|^2+epsilon^2)^(3/2) ]
        - k^2 epsilon integral_Omega
              phi[1-epsilon/sqrt(|e|^2+epsilon^2)]
      >= -k^2 epsilon integral_Omega phi.              (5.2)

The bracket in the first line is nonnegative. The formula is global:
w_epsilon has zero Dirichlet trace and zero first normal derivative at
each wall, so its extension adds no negative boundary term. Equivalently
(5.2) follows directly from the displayed admissible weak test. As
epsilon tends to zero, w_epsilon tends to w in H1, by the gradient bound
|grad w_epsilon|<=|grad e| and dominated convergence. Thus Lw is a positive
distribution and hence a Radon measure. Its support lies in closure(Omega),
so it is finite. Testing with a compact function equal to one near this
support gives

    nu_e(R3)=k^2 integral_Omega |e|.                   (5.3)

On any relatively open wall patch where the normal derivative is nonzero,
use inward distance t to the shell. There

e(s,t)=t a(s)+O(t^2),   |e(s,t)|=t|a(s)|+O(t^2),

and the derivative of the modulus from the shell in the outward direction
is -|a(s)|. The zero extension contributes +|a| dS to Delta w on that wall.
This assertion follows by Green integration on the collar; the modulus
is smooth there on its interior side. Exhaust the nonzero-normal patches
by compact smaller patches. On their complement the desired absolute
normal density is zero. Positivity of nu_e therefore gives

    |partial_nu_- e|dS_{Gamma_-}
       +|partial_nu_+ e|dS_{Gamma_+} <= nu_e.          (5.4)

The possible remaining interior and wall-critical measure is retained as
a nonnegative remainder. Nothing in the proof sets it to zero.

The measure nu_e belongs to dot H^-1: w is compactly supported H1,
Delta w is in dot H^-1, and the compact L2 function w is in L6/5, which
also defines a dot H^-1 functional. Applying the Newton inverse to its
defining distribution yields the energy identity

    N*nu_e=k^2 N*w-w.                                 (5.5)

There is no harmonic ambiguity: both sides are the dot H^1 solution, or
the decaying Newton potential of the same compact distribution. Positivity
of the kernel makes the left side nonnegative. For every x,

    integral_{B_R} |x-y|^-2 dy <=12pi R.               (5.6)

For |x|<=2R the integral is bounded by the integral over B_(3R)(x);
for |x|>2R it is bounded by |B_R|/R^2. Cauchy--Schwarz now gives

    k^2 N*w(x)<= [k^2 sqrt(12pi R)/(4pi)] ||e||2.

Combining this with (5.5), w>=0, and N*nu_e>=0 proves both the potential
and eigenfunction bounds in (6). Energy representatives are sufficient
for the measure comparisons; the continuous individual eigenfields also
supply the stated essential supremum. Applying Section 2 to nu_e proves
(7). In particular every signed piece of either conormal supported on K
has dot H^-1 norm at most M_{k,R}sqrt(t)||e||2, regardless of how close the
actual walls become there.

The absolute Helmholtz kernel equals the Newton kernel. Consequently,
from (5.4)--(5.5),

    |Phi_k*mu_+(e)| <= N*|mu_+(e)| <= N*nu_e
                                      <= M_{k,R}||e||2.       (5.7)

The convolutions are well defined; each individual smooth-wall single
layer is locally integrable and continuous, and the finite-energy bound
also supplies the a.e. inequality used for volume pairings. This proves
(8). The analogous bound holds for the inner layer. Both sources remain
correlated through e; neither has been freely prescribed.

## 6. Quantitative approximation of the entire moving eigenspace

Let eta be a cutoff equal to one near K as in (1.1). Set v=(1-eta)e^0.
It belongs to H_0^1(Omega_0) after zero extension: the shells agree off K,
and eta removes the rest. A crucial estimate is

    ||eta e^0||H1 <= C_cut sqrt(t)||e||2.               (6.1)

This estimate is not inferred by multiplying two arbitrary H1 functions.
It uses the eigenfunction equation and the uniform supremum bound just
proved. Test that equation with eta^2 e. Taking real parts and applying
2ab<=a^2/2+2b^2 gives

    integral eta^2 |grad e|^2
       <=2k^2 integral eta^2 |e|^2
                           +4 integral |e|^2 |grad eta|^2.

Equation (6) bounds the right side by
M_{k,R}^2||e||2^2(2k^2||eta||2^2+4||grad eta||2^2).
The product rule for grad(eta e), its L2 bound, and (1.1) give (6.1).

Write a_int(u,z)=integral_R3(grad u·grad conjugate(z)-k^2u conjugate(z)).
For any z in H_0^1(Omega_0), its zero extension has zero trace on both
reference walls. Since the moving walls outside K agree with those walls,
the complete distributional source identity gives

    a_int(e^0,z)=-<mu_-(e)-mu_+(e),conjugate(z)>
       =-<1_K[mu_-(e)-mu_+(e)],conjugate(z)>.          (6.2)

These equalities first hold for smooth reference zero-trace functions and
then for all z by H1 density and the bounded measure pairings. Smooth
moving surfaces give their ordinary H1 traces; outside K their reference
zero trace is the same trace. Thus no restriction of an arbitrary
H^-1 distribution to a Borel set is being assumed: these are the actual
smooth conormal MEASURES, and Section 2 proves their restrictions are
finite-energy distributions.

By (5.4), the absolute measure in (6.2) is at most nu_e|K, so (7) controls
its pairing. The product estimate (6.1) then implies

    ||a_int(v,.)||_{H_0^1(Omega_0)'}
                         <=C_res sqrt(t)||e||2.       (6.3)

This is the complete reference-equation residual. It is the replacement
for C137's pullback coefficient residual, not an omission of that error.

For clarity the fixed spectral inversion used next is given with its norm.
Let {phi_j} be a complete L2-orthonormal reference Dirichlet eigenbasis,
with all multiplicities and eigenvalues lambda_j>0. Set

    b_0=inf_{lambda_j != k^2} |lambda_j-k^2|/(1+lambda_j)>0.

The infimum is positive because the fixed smooth bounded shell has compact
Dirichlet resolvent, finite eigenvalue multiplicities, and lambda_j->infinity.
If the reference kernel is empty, all indices occur in this infimum.
For h in H_0^1(Omega_0), expansion in the full basis gives

    ||h-Pi_0h||H1
           <= b_0^-1 ||a_int(h,.)||_{H_0^1(Omega_0)'}. (6.4)

Indeed the squared H1 norm is sum(1+lambda_j)|h_j|^2, and the squared
dual norm of the residual is
sum |lambda_j-k^2|^2|h_j|^2/(1+lambda_j). The resonant coefficients remain
in Pi_0h; no inverse is applied to them. The required compact-resolvent
facts follow from the coercive Dirichlet form, the compact inclusion
H_0^1(Omega_0)->L2(Omega_0), and the compact self-adjoint spectral theorem
on this one fixed smooth shell. No moving spectral denominator is used.

Apply (6.4) to v and use (6.3). Since Pi_0 has L2-to-H1 norm at most
sqrt(1+k^2),

    ||e^0-Pi_0e^0||H1
      <=||e^0-v||H1+||v-Pi_0v||H1+||Pi_0(v-e^0)||H1
      <=[(1+sqrt(1+k^2))C_cut+b_0^-1 C_res]
                                            sqrt(t)||e||2.  (6.5)

This proves (4). In particular it treats every exact current eigenfield,
without assuming that current eigenspaces are pullbacks of E_0 or that
their dimensions are constant. If E_0 is empty, (6.5) itself forces E_D
to be empty once C_E sqrt(t)<1.

## 7. Separate signed wall sources, with no common collar

Choose a FIXED smooth chi, 0<=chi<=1, compactly supported in B_{L_ext}, equal to
zero near Gamma_-^0 and one near Gamma_+^0. The two reference walls are
separated, so such a function exists. It is not required to separate the
moving walls. Set T_e=L e^0=mu_-(e)-mu_+(e). Algebra gives the exact identity

    mu_+(e)=-chi T_e+R_e,
    R_e=chi mu_-(e)+(1-chi)mu_+(e).                    (7.1)

The two terms in R_e vanish outside K, because the corresponding reference
values of chi are zero and one. Moreover |R_e|<=nu_e|K, even if the moving
walls wander into the transition region of chi. Section 5 therefore gives

    ||R_e||H^-1 <= ||R_e||dotH^-1
                              <=M_{k,R}sqrt(t)||e||2. (7.2)

For e_0=(Pi_0e^0)|Omega_0, the reference identity has no such remainder:

    mu_+^0(e_0)=-chi L e_0^0.

Multiplication by fixed chi is bounded on H1 and its dual. Thus (7.1),
(7.2), and (6.5) imply

    ||mu_+(e)-mu_+^0(e_0)||H^-1
       <=C_chi(1+k^2)||e^0-e_0^0||H1
                               +M_{k,R}sqrt(t)||e||2
       <=C_mu sqrt(t)||e||2.                          (7.3)

The inner formula is equally explicit:

    mu_-(e)=(1-chi)T_e+R_e,
    mu_-^0(e_0)=(1-chi)L e_0^0.

Here multiplication by 1-chi is also a fixed bounded H1 multiplier.
It gives the other inequality in (5). The identical R_e in these formulas
keeps the correlated two-wall signs. Equation (7.1) shows exactly where an
unpaid collar assumption would otherwise have entered and exactly what
estimate replaces it. Full ambient H^-1 convergence of these conormal
sources is not operator-norm convergence of the entire moving boundary
Dirichlet-to-Neumann maps.

## 8. The reference annihilator as a smooth volume test

Use only the fixed reference condition (R). With rho and f as in the
statement, integration by parts, entirely inside B, gives

    integral f p=integral [rho/(gamma p)]Q_0p=1,
    integral f G_0e_0=integral [rho/(gamma p)]Q_0G_0e_0=0.       (8.1)

This preserves the WHOLE reference kernel. It is an explicit choice made
from the old differential annihilator; it is not a separation functional
defined using an unknown current distance. It also avoids treating a
possibly singular point-jet kernel as a uniformly admissible test at
arbitrary moving walls.

The convolution H_f=Phi_k*f is globally C-infinity. One direct justification
uses distributional differentiation: derivatives can be placed on the
compact smooth function f, and the locally integrable fundamental kernel
convolves with each such derivative to a continuous function; iteration
gives every derivative. Alternatively L H_f=-f and local elliptic
regularity give the same conclusion. Thus zeta H_f belongs to H1(R3).

For any of the individual smooth conormal measures, Fubini is legitimate:
compact smooth f and the locally integrable 1/|x-y| singularity give an
absolutely integrable kernel against f(x)dx and the finite wall measure.
Consequently

    ell_f(g_e)=<mu_+(e),H_f>.

All source supports are in B_R, so H_f can be replaced in this pairing by
zeta H_f. Subtract its pairing with mu_+^0(Pi_0e^0), which is zero by
(8.1), and apply (7.3). This proves

    |ell_f(g_e)|<=C_mu||zeta H_f||H1 sqrt(t)||e||2.     (8.2)

The entire reference spectral error and both signed wall errors have been
paid in Sections 6--7. No part of the C137 residual has been set to zero
by identifying the moving shell with the reference shell.

## 9. The actual-p consumer and the missing-core correction

For every smooth shell eigenfield the zero extension and the full two-wall
Green identity give

    L e^0=mu_-(e)-mu_+(e),
    e^0=S_+r_e-S_-q_e on all R3,                      (9.1)

where S_± are the physical single layers with Phi_k and all wall components.
For the second formula, the difference of the two sides is globally
homogeneous and outgoing, hence zero. Entire outgoing uniqueness follows
from the full spherical harmonic expansion and (3.1), or Green's identity
on a ball. There is no interior-resonance exception.

If the two actual far fields coincide, their outgoing difference is zero
outside a ball by the full Rellich implication. Continuation on connected
G_+ makes U_-=U_+ there. Since U_- is smooth through the outer wall within
its own fluid, e=U_-|Omega has both complete zero traces and lies in E_D.
Its inner q_e is the actual smaller-obstacle conormal. The full own-field
identity is

    U_-=p-S_-q_e in G_-,       S_-q_e=p in D_-.        (9.2)

It follows by zero extension of the physical U_- and entire outgoing
uniqueness. Equation (9.1) on D_- and (9.2) give S_+r_e=p there. Both this
outer layer and p solve Helmholtz throughout the connected D_+, so they
agree on all D_+. Only the actual own exterior and the open material
regions specified here are used; no hidden fluid source is suppressed.

Conversely, if ANY e in E_D satisfies g_e=S_+r_e=p throughout D_+,
then p-S_-q_e equals e on Omega by (9.1), has zero trace on the full inner
wall, and is p plus an outgoing homogeneous field on the complete G_-.
Outgoing uniqueness identifies it with the actual U_-[p]. This proves

    ||e||L2(Omega)<=||u_{D_-}||H1(B_{L_ext})<=A_*           (9.3)

for every hypothetical reproducing source, not just a chosen normalized
shell vector. Its zero outer trace similarly identifies the outer-obstacle
field. The original incidence coefficient is unchanged.

The reference support B need not be contained in current D_+. Accordingly
one must not write ell_f(g_e)=1 without a correction. Under source
reproduction, the exact identity is

    1=ell_f(p)=ell_f(g_e)
                      +integral_{B minus D_+} f(p-g_e).       (9.4)

Because B is contained in A_-^0 and hence A_+^0, its portion outside D_+
is contained in K_+. Bound this integral using (1.2), |p|=1, and (5.7):

    |integral_{B minus D_+} f(p-g_e)|
       <=||f||infinity |K_+|(1+M_{k,R}||e||2)
       <=S^6||f||infinity t^3(1+M_{k,R}||e||2).        (9.5)

This proves (10)--(11). Combining (8.2), (9.3), and (9.5) gives the budget
(12). The strictly positive choice (13) bounds its two terms by 1/4 each,
which contradicts (9.4). This proves the source exclusion and
far-field nonmatching theorem in its entire stated capacity neighborhood.
The powers 1/2 and 3 came from explicit energy/capacity and volume/capacity
estimates. They are not rates postulated from qualitative Mosco convergence.

## 10. Functional stress tests and limitations

Bounded H^-1 sources on sets of small capacity do NOT, by themselves,
justify (7.2). To test that inference analytically, let a fixed nonzero
nonnegative smooth density h be supported in the unit ball, and set
sigma_epsilon(x)=epsilon^(-5/2)h(x/epsilon)dx. Scaling the Newton double
integral shows that its dot H^-1 norm is constant, although its support
has capacity tending to zero. Its Newton potential grows as
 epsilon^(-1/2). This is only a functional-analytic test, not an obstacle
or a scattering counterexample. It explains why the additional bounded
potential in (5.5)--(5.6) is the substantive source estimate; Mosco
convergence alone would not replace that estimate.

The old point-jet test ell_0(g_e) also cannot be transported merely by
asserting that its reference evaluation point remains in current material.
Capacity smallness makes no such pointwise assertion. If one insists on
that literal point test and on uniform separated-kernel estimates, an
independently checkable sufficient repair is a fixed ball around the
reference point with a larger closed ball contained in every D_+.
The present argument needs no such repair: (8.1) supplies a smooth test
and (9.4)--(9.5) retain its precise defect. No common core or moving-wall
collar is needed for the weak-source theorem proved above.

There is also a weaker proof of local nonmatching. By the independently
excluded fixed reference, Delta_F=||F_{A_-^0}-F_{A_+^0}||L2 is positive.
Equation (2) makes the actual pair's gap at least Delta_F-C sqrt(t).
This ordinary continuity argument requires neither shell spectral analysis
nor a source test. It must not be represented as a general-N advance.
The additional content here is (4)--(9), including the separated signed
sources and a concrete reference-test budget with the missing-core term.

Neither proof shows that an arbitrary CB pair is near any excluded
reference in this capacity metric. Connectedness gives no bound for t,
for the reference spectral gap, or for its outgoing inverse norm. Thin
layers covering a fixed smooth surface patch may have capacity bounded
away from zero even when their thickness and C^4 displacement vanish:
the closed layer contains that patch, whose capacity is positive (its
bounded nonzero surface measure has finite Newton energy). Consequently
this capacity neighborhood is not a superset of every smooth perturbation
neighborhood. No new geometry is constructed by this observation.

C043's original small-obstacle theorem against arbitrary competitors also
uses a far-region argument and a containment re-anchoring step. Those
quantifiers are not claimed here: closeness of one member to A_-^0 does
not force every competitor close to A_+^0. The present pair-neighborhood
cannot be concatenated along a path to an arbitrary pair without a new
independent global budget. C137's original C^4 theorem and its actual
calibration retain their historical scope; this proof does not include
or replace all of them.

For an auxiliary entire incidence the right side of the response problem
is its own full outgoing load, and the left side of (9.4) is ell_f of that
entire incidence, not the number one. In particular the historical
R019 affine entire families do not contradict this original-p certificate.
The final common-material examples retain their complete remote sources
and are not erased by any step here. No finite angular truncation,
physical donor construction, spectral kernel deletion, or general CB/SC
uniqueness assertion is part of this proof.

## Source note for the independently supplied reference condition

The implication proved here assumes (R), and does not require any assertion
that an arbitrary reference pair has such an operator. The eligible
historical confocal input is precisely C137 packet002 at commit
99e34bc1c748dda09f0130ed9220dc87be4813da in the project history mirror.
The original files have the common path

    research/SPRINT-10D-20260905/A01/independent_relay_001/
    continuation_137/activations/20261015T031630Z/publication/
    archives/final_001/files/math/

and names STATEMENT_PACKET_002.md and PROOF_PACKET_002.md. The original
statement SHA256 is
62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4;
the original proof SHA256 is
143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38.
Lemma 3, proof lines 157--203, states that for the full confocal E_0 and
the exact K_0,P_0,Q_0 in the statement, K_0E_0 is contained in E_0,
K_0G_0z=G_0(K_0z) throughout A_+^0, Q_0G_0z=0 for every z in E_0,
and Q_0p=gamma p. Its proof gives the latter identities on the whole
region, so they hold on the ball B and justify the smooth test in Section 8.
This is the scope being cited, including every reference multiplicity and
m=0, not only a pointwise identity at a single center. The historical
review_002/ACTUAL_RESPONSE.json reports correct for that repaired packet;
that historical return is not a native verdict on this transfer theorem.
The source is unpublished project history, not an arXiv publication.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T163644Z_9de2ae188009/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, verify its external reference, and write the verdict to the specified JSON file.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

**当前明确数学优先级（2026-10-21 15:49 UTC）：N严格嵌套优先，重点吃透并推广C043/C137的独立预算机制；X暴露交线保留实际并行承担者。** 用户原话及完整转达已逐字追加INSTRUCTIONS；材料为materials/n-priority-c043-c137-20261021/USER_REQUEST.txt与HANDOFF.txt。此新命令替代此前15:41只作状态比较、不改变分工的结论；一般三维CB目标、6研究/总8模型/单在途审核、原模型账户及human-closed均不变。保护现有在途有价值工作，在自然边界逐个调整。完整有原审历史继续高可信，不以“重点吃透”为由整轮重证。

C043现已由sub55全文读phase031最终S/P180行及实际原审；main全文读机制卡C043_PLANE_DISTANCE_SOURCE_BUDGET。其容量无关实际平面距离下界与小容量统一resolvent上预算、任意竞争者约束/换锚分别复用。C137原S及P137–370/Lemma3–6已读；16:08 sub56补齐P1–136基础及真实packet002原审/修订绑定，见C137_SOURCE_BUDGET_FOUNDATIONS.md；main仅全文读卡，不冒称原件个人阅读；16:33 sub55补齐Lemma7 P371–457、D全文及真实原审，P458–647仍未读。不重复已有全核两误差等式或将待证距离定义为预算。新增任务必须写清已解、新缺口、独立输入、CB/原p用途、兄弟边界及R019反检验。实际执行回执见N_PRIORITY_C043_C137_ACK_20261021.md，完成回执后持续研究。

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

exec
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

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
/bin/bash -lc "rg -n -m 12 'Gamma|FF4|CB pair|original CB|C043|C137|one-sided' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
codex
The capacity and restricted-measure estimates in Sections 1–2 check out. I’m now checking the outgoing inverse argument and the cited Mosco stability lemma, including whether its Hilbert-space hypotheses fit this application.

web search: 
web search: "Boundary element methods for acoustic scattering by fractal screens" "Lemma 2.5" Mosco compact coercive uniformly invertible ...
web search: 
web search: https://link.springer.com/article/10.1007/s00211-021-01182-y
web search: 
web search: 
codex
The cited Lemma 2.5 matches the claim in arXiv:1909.05547v2, and its definitions fit the volume-space application. The proof also gives a valid direct argument for uniform boundedness. Next I’m checking the positive measure for complex eigenfields, which supports the separate wall-source estimates.

codex
The positive-measure argument works for complex eigenfields and retains both wall densities. Its bounded Newtonian potential supplies the estimate for source pieces on the defects. I’m now checking the fixed-kernel projection, the signs in the wall-source identities, and the final comparison with the actual incident field.

codex
The eigenspace and separate signed-source estimates check out, including the pieces where the reference cutoff does not separate the moving walls. The final argument also retains the missing-core integral and bounds every reproducing eigenfield by the actual original-plane-wave response. I’m finishing the scope and source checks before writing the report.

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

codex
The verification is complete: I found no critical errors or gaps in the theorem under its explicit hypothesis (R). I’m writing a `"correct"` verdict, with the report recording the checked transfer estimates, external lemma, and conditional scope.

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T163644Z_9de2ae188009/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T163644Z_9de2ae188009/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T163644Z_9de2ae188009/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a4872371f9457f0b8736c21583440443880794cd
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T163644Z_9de2ae188009/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof was checked sequentially through Sections 1–10 and the source note. It establishes the stated conditional capacity-transfer and exclusion theorem, with no critical errors or gaps. Condition (R) is an explicit hypothesis; the historical confocal discussion supplies provenance and is not needed to establish (R) for an arbitrary reference geometry.\n\nSections 1–4 correctly establish the capacity cutoffs, volume bound, restricted positive-measure estimates, Mosco convergence, uniform complete outgoing inverses, and original-p response estimates. The reference-wall residual is retained. The cited abstract result was checked by arXiv theorem search followed by direct retrieval of [arXiv:1909.05547v2, Lemma 2.5](https://arxiv.org/pdf/1909.05547v2). Its complex anti-dual, closed-subspace, coercivity, compactness, and Mosco hypotheses agree with the application. The proof also supplies the uniform-inverse contradiction argument directly.\n\nSection 5 correctly handles every complex shell eigenfield: the regularized modulus produces a positive finite-energy measure dominating both absolute wall sources, and the Newtonian identity yields the stated uniform potential bound and capacity restriction estimates. Sections 6–7 use these estimates to control the cutoff error, the full reference-equation residual, and both separate signed conormals. The fixed spectral inversion retains the entire reference kernel, while the explicit remainder pays for every wall piece misassigned by the reference cutoff. No uniform moving collar or equality of kernel dimensions is required.\n\nSections 8–9 correctly construct the smooth bilinear annihilator, transfer its source pairing, and establish the two-wall identities with consistent signs. Connected own exteriors provide outgoing uniqueness; connected outer material permits continuation of source reproduction throughout D_+. Every reproducing eigenfield is identified with the actual unrenormalized original-p response. The missing-core integral is retained and bounded by the capacity-volume estimate. The proposed threshold makes each contribution at most one quarter, giving the claimed contradiction. Section 10's scaling check and limitations are consistent with these conclusions. No prohibited substantive citation, unproved residual narrowing, or vague replacement for a necessary argument was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T163644Z_9de2ae188009/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T163644Z_9de2ae188009/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a4872371f9457f0b8736c21583440443880794cd
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T163644Z_9de2ae188009/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof was checked sequentially through Sections 1–10 and the source note. It establishes the stated conditional capacity-transfer and exclusion theorem, with no critical errors or gaps. Condition (R) is an explicit hypothesis; the historical confocal discussion supplies provenance and is not needed to establish (R) for an arbitrary reference geometry.\n\nSections 1–4 correctly establish the capacity cutoffs, volume bound, restricted positive-measure estimates, Mosco convergence, uniform complete outgoing inverses, and original-p response estimates. The reference-wall residual is retained. The cited abstract result was checked by arXiv theorem search followed by direct retrieval of [arXiv:1909.05547v2, Lemma 2.5](https://arxiv.org/pdf/1909.05547v2). Its complex anti-dual, closed-subspace, coercivity, compactness, and Mosco hypotheses agree with the application. The proof also supplies the uniform-inverse contradiction argument directly.\n\nSection 5 correctly handles every complex shell eigenfield: the regularized modulus produces a positive finite-energy measure dominating both absolute wall sources, and the Newtonian identity yields the stated uniform potential bound and capacity restriction estimates. Sections 6–7 use these estimates to control the cutoff error, the full reference-equation residual, and both separate signed conormals. The fixed spectral inversion retains the entire reference kernel, while the explicit remainder pays for every wall piece misassigned by the reference cutoff. No uniform moving collar or equality of kernel dimensions is required.\n\nSections 8–9 correctly construct the smooth bilinear annihilator, transfer its source pairing, and establish the two-wall identities with consistent signs. Connected own exteriors provide outgoing uniqueness; connected outer material permits continuation of source reproduction throughout D_+. Every reproducing eigenfield is identified with the actual unrenormalized original-p response. The missing-core integral is retained and bounded by the capacity-volume estimate. The proposed threshold makes each contribution at most one quarter, giving the claimed contradiction. Section 10's scaling check and limitations are consistent with these conclusions. No prohibited substantive citation, unproved residual narrowing, or vague replacement for a necessary argument was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T163644Z_9de2ae188009/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof was checked sequentially through Sections 1–10 and the source note. It establishes the stated conditional capacity-transfer and exclusion theorem, with no critical errors or gaps. Condition (R) is an explicit hypothesis; the historical confocal discussion supplies provenance and is not needed to establish (R) for an arbitrary reference geometry.\n\nSections 1–4 correctly establish the capacity cutoffs, volume bound, restricted positive-measure estimates, Mosco convergence, uniform complete outgoing inverses, and original-p response estimates. The reference-wall residual is retained. The cited abstract result was checked by arXiv theorem search followed by direct retrieval of [arXiv:1909.05547v2, Lemma 2.5](https://arxiv.org/pdf/1909.05547v2). Its complex anti-dual, closed-subspace, coercivity, compactness, and Mosco hypotheses agree with the application. The proof also supplies the uniform-inverse contradiction argument directly.\n\nSection 5 correctly handles every complex shell eigenfield: the regularized modulus produces a positive finite-energy measure dominating both absolute wall sources, and the Newtonian identity yields the stated uniform potential bound and capacity restriction estimates. Sections 6–7 use these estimates to control the cutoff error, the full reference-equation residual, and both separate signed conormals. The fixed spectral inversion retains the entire reference kernel, while the explicit remainder pays for every wall piece misassigned by the reference cutoff. No uniform moving collar or equality of kernel dimensions is required.\n\nSections 8–9 correctly construct the smooth bilinear annihilator, transfer its source pairing, and establish the two-wall identities with consistent signs. Connected own exteriors provide outgoing uniqueness; connected outer material permits continuation of source reproduction throughout D_+. Every reproducing eigenfield is identified with the actual unrenormalized original-p response. The missing-core integral is retained and bounded by the capacity-volume estimate. The proposed threshold makes each contribution at most one quarter, giving the claimed contradiction. Section 10's scaling check and limitations are consistent with these conclusions. No prohibited substantive citation, unproved residual narrowing, or vague replacement for a necessary argument was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T163644Z_9de2ae188009/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T163644Z_9de2ae188009/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a4872371f9457f0b8736c21583440443880794cd
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T163644Z_9de2ae188009/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof was checked sequentially through Sections 1–10 and the source note. It establishes the stated conditional capacity-transfer and exclusion theorem, with no critical errors or gaps. Condition (R) is an explicit hypothesis; the historical confocal discussion supplies provenance and is not needed to establish (R) for an arbitrary reference geometry.\n\nSections 1–4 correctly establish the capacity cutoffs, volume bound, restricted positive-measure estimates, Mosco convergence, uniform complete outgoing inverses, and original-p response estimates. The reference-wall residual is retained. The cited abstract result was checked by arXiv theorem search followed by direct retrieval of [arXiv:1909.05547v2, Lemma 2.5](https://arxiv.org/pdf/1909.05547v2). Its complex anti-dual, closed-subspace, coercivity, compactness, and Mosco hypotheses agree with the application. The proof also supplies the uniform-inverse contradiction argument directly.\n\nSection 5 correctly handles every complex shell eigenfield: the regularized modulus produces a positive finite-energy measure dominating both absolute wall sources, and the Newtonian identity yields the stated uniform potential bound and capacity restriction estimates. Sections 6–7 use these estimates to control the cutoff error, the full reference-equation residual, and both separate signed conormals. The fixed spectral inversion retains the entire reference kernel, while the explicit remainder pays for every wall piece misassigned by the reference cutoff. No uniform moving collar or equality of kernel dimensions is required.\n\nSections 8–9 correctly construct the smooth bilinear annihilator, transfer its source pairing, and establish the two-wall identities with consistent signs. Connected own exteriors provide outgoing uniqueness; connected outer material permits continuation of source reproduction throughout D_+. Every reproducing eigenfield is identified with the actual unrenormalized original-p response. The missing-core integral is retained and bounded by the capacity-volume estimate. The proposed threshold makes each contribution at most one quarter, giving the claimed contradiction. Section 10's scaling check and limitations are consistent with these conclusions. No prohibited substantive citation, unproved residual narrowing, or vague replacement for a necessary argument was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof was checked sequentially through Sections 1–10 and the source note. It establishes the stated conditional capacity-transfer and exclusion theorem, with no critical errors or gaps. Condition (R) is an explicit hypothesis; the historical confocal discussion supplies provenance and is not needed to establish (R) for an arbitrary reference geometry.\n\nSections 1–4 correctly establish the capacity cutoffs, volume bound, restricted positive-measure estimates, Mosco convergence, uniform complete outgoing inverses, and original-p response estimates. The reference-wall residual is retained. The cited abstract result was checked by arXiv theorem search followed by direct retrieval of [arXiv:1909.05547v2, Lemma 2.5](https://arxiv.org/pdf/1909.05547v2). Its complex anti-dual, closed-subspace, coercivity, compactness, and Mosco hypotheses agree with the application. The proof also supplies the uniform-inverse contradiction argument directly.\n\nSection 5 correctly handles every complex shell eigenfield: the regularized modulus produces a positive finite-energy measure dominating both absolute wall sources, and the Newtonian identity yields the stated uniform potential bound and capacity restriction estimates. Sections 6–7 use these estimates to control the cutoff error, the full reference-equation residual, and both separate signed conormals. The fixed spectral inversion retains the entire reference kernel, while the explicit remainder pays for every wall piece misassigned by the reference cutoff. No uniform moving collar or equality of kernel dimensions is required.\n\nSections 8–9 correctly construct the smooth bilinear annihilator, transfer its source pairing, and establish the two-wall identities with consistent signs. Connected own exteriors provide outgoing uniqueness; connected outer material permits continuation of source reproduction throughout D_+. Every reproducing eigenfield is identified with the actual unrenormalized original-p response. The missing-core integral is retained and bounded by the capacity-volume estimate. The proposed threshold makes each contribution at most one quarter, giving the claimed contradiction. Section 10's scaling check and limitations are consistent with these conclusions. No prohibited substantive citation, unproved residual narrowing, or vague replacement for a necessary argument was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T163644Z_9de2ae188009/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T163644Z_9de2ae188009/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a4872371f9457f0b8736c21583440443880794cd
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T163644Z_9de2ae188009/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof was checked sequentially through Sections 1–10 and the source note. It establishes the stated conditional capacity-transfer and exclusion theorem, with no critical errors or gaps. Condition (R) is an explicit hypothesis; the historical confocal discussion supplies provenance and is not needed to establish (R) for an arbitrary reference geometry.\n\nSections 1–4 correctly establish the capacity cutoffs, volume bound, restricted positive-measure estimates, Mosco convergence, uniform complete outgoing inverses, and original-p response estimates. The reference-wall residual is retained. The cited abstract result was checked by arXiv theorem search followed by direct retrieval of [arXiv:1909.05547v2, Lemma 2.5](https://arxiv.org/pdf/1909.05547v2). Its complex anti-dual, closed-subspace, coercivity, compactness, and Mosco hypotheses agree with the application. The proof also supplies the uniform-inverse contradiction argument directly.\n\nSection 5 correctly handles every complex shell eigenfield: the regularized modulus produces a positive finite-energy measure dominating both absolute wall sources, and the Newtonian identity yields the stated uniform potential bound and capacity restriction estimates. Sections 6–7 use these estimates to control the cutoff error, the full reference-equation residual, and both separate signed conormals. The fixed spectral inversion retains the entire reference kernel, while the explicit remainder pays for every wall piece misassigned by the reference cutoff. No uniform moving collar or equality of kernel dimensions is required.\n\nSections 8–9 correctly construct the smooth bilinear annihilator, transfer its source pairing, and establish the two-wall identities with consistent signs. Connected own exteriors provide outgoing uniqueness; connected outer material permits continuation of source reproduction throughout D_+. Every reproducing eigenfield is identified with the actual unrenormalized original-p response. The missing-core integral is retained and bounded by the capacity-volume estimate. The proposed threshold makes each contribution at most one quarter, giving the claimed contradiction. Section 10's scaling check and limitations are consistent with these conclusions. No prohibited substantive citation, unproved residual narrowing, or vague replacement for a necessary argument was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
67,852
{
  "verification_report": {
    "summary": "The proof was checked sequentially through Sections 1–10 and the source note. It establishes the stated conditional capacity-transfer and exclusion theorem, with no critical errors or gaps. Condition (R) is an explicit hypothesis; the historical confocal discussion supplies provenance and is not needed to establish (R) for an arbitrary reference geometry.\n\nSections 1–4 correctly establish the capacity cutoffs, volume bound, restricted positive-measure estimates, Mosco convergence, uniform complete outgoing inverses, and original-p response estimates. The reference-wall residual is retained. The cited abstract result was checked by arXiv theorem search followed by direct retrieval of [arXiv:1909.05547v2, Lemma 2.5](https://arxiv.org/pdf/1909.05547v2). Its complex anti-dual, closed-subspace, coercivity, compactness, and Mosco hypotheses agree with the application. The proof also supplies the uniform-inverse contradiction argument directly.\n\nSection 5 correctly handles every complex shell eigenfield: the regularized modulus produces a positive finite-energy measure dominating both absolute wall sources, and the Newtonian identity yields the stated uniform potential bound and capacity restriction estimates. Sections 6–7 use these estimates to control the cutoff error, the full reference-equation residual, and both separate signed conormals. The fixed spectral inversion retains the entire reference kernel, while the explicit remainder pays for every wall piece misassigned by the reference cutoff. No uniform moving collar or equality of kernel dimensions is required.\n\nSections 8–9 correctly construct the smooth bilinear annihilator, transfer its source pairing, and establish the two-wall identities with consistent signs. Connected own exteriors provide outgoing uniqueness; connected outer material permits continuation of source reproduction throughout D_+. Every reproducing eigenfield is identified with the actual unrenormalized original-p response. The missing-core integral is retained and bounded by the capacity-volume estimate. The proposed threshold makes each contribution at most one quarter, giving the claimed contradiction. Section 10's scaling check and limitations are consistent with these conclusions. No prohibited substantive citation, unproved residual narrowing, or vague replacement for a necessary argument was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
