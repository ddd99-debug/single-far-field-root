---
fact_id: 5b96de983e82c56b
problem_id: cb-uniqueness-20261010t153933z
author: stage11n
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CHHMB2021", "authors": ["Simon N. Chandler-Wilde", "David P. Hewett", "Andrea Moiola", "Jeanne Besson"], "title": "Boundary element methods for acoustic scattering by fractal screens", "arxiv": "1909.05547v2", "year": 2021, "doi": "10.1007/s00211-021-01182-y", "cited_for": "Definition 2.2 and Lemma 2.5, published pp. 792–794, with complex anti-dual definitions on pp. 790–791: Mosco-convergent closed subspaces of a fixed complex Hilbert space, a continuous compactly perturbed coercive form, and invertibility on the limit subspace imply eventual uniform invertibility and strong convergence of fixed ambient-load solutions. Both Mosco conditions and the capacity-neighborhood contradiction are supplied internally; no screen geometry or quantitative rate is imported.", "grounding": "Exact local published text read at lines 252–490; native theorem search returned unrelated hits, so identification was checked against the exact primary paper and current official arXiv record (v2).", "paper_id": "arXiv:1909.05547v2", "theorem_id": "Lemma 2.5"}, {"key": "C137_PACKET002_REFERENCE_PROVENANCE", "authors": [], "title": "C137: quantitative full-kernel source separation and a paid nonconfocal triple-resonant family", "year": 2026, "cited_for": "Unpublished historical provenance only for independently assumed condition (R). Original packet002 Lemma 3 states K_0E_0 subset E_0, K_0G_0z=G_0(K_0z) throughout the confocal outer material, Q_0G_0z=0 for every full-kernel z, and Q_0p=gamma p, including m=0. The transfer implication does not assume this for arbitrary reference geometry and does not use the historical review as a native predecessor.", "logical_role": "provenance of an optional supplied reference instance, not a native fact predecessor", "proof_sha256": "143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38", "publication_status": "Unpublished project history; no arXiv identifier; original author attribution not established", "source_commit": "99e34bc1c748dda09f0130ed9220dc87be4813da", "source_path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_137/activations/20261015T031630Z/publication/archives/final_001/files/math/PROOF_PACKET_002.md", "statement_sha256": "62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4", "theorem_id": "Lemma 3 (lines 157–203)"}]
---

## statement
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

## proof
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

## intuition
A full complex Dirichlet shell eigenfield has a positive modulus measure whose bounded Newton potential controls every complex defect subsource by the square root of capacity. This pays the complete reference residual and each signed wall source separately. A smooth reference annihilator and its explicit missing-current-material integral then consume an independent bound for the actual unnormalized plane-wave response.
