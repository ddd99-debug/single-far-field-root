started_at_utc: 2026-10-22T02:30:52.849742+00:00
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
session id: 01a16172-76ea-7922-ba1b-9448122e437e
--------
user
Run_id: 20261022T023052Z_6641978313f5. Statement: # Complete finite-multiplet original-source theorem with its complete carrying theorem

This is one whole submission. Part I is the complete corrected six-port,
three-column carrying statement. Part II is the complete original repaired
556-line finite-multiplet statement, including all its scope restrictions
and its conditional original-pair consumer. Both component texts below are
preserved verbatim. Their symbols are local to the respective component.
The supporting carrying statement is placed before the main theorem.

Historical labels such as AUTHOR_UNVERIFIED and "no gate is invoked" in the
preserved component texts describe their source versions. They are not
premises or current execution instructions. Every mathematical assertion
in both components is submitted together. No author's or independent
reviewer's earlier judgment is a correctness premise.

## Common precision conventions

In both components, k>0 is fixed, d and any body-coordinate direction e
belong to the real unit sphere S², and p_e(x)=exp(ik e·x) has coefficient
exactly one. All physical geometries, coefficients and deformations asserted
as actual bodies are real. A legal CB material is a nonempty bounded
connected open subset of R³ with compact connected embedded smooth boundary,
locally on one side of that boundary, and with connected own fluid
R³ minus its closure. The full total field has zero trace on the entire
wall; its difference from the specified plane satisfies the outgoing
Sommerfeld condition. The complete complex FF4 convention is the one in
Part II. A matrix star is conjugate transpose (or the corresponding Hilbert
adjoint), and a transpose without star is bilinear transpose. All integrals
use physical Lebesgue volume or surface area unless dω on the unit sphere
is explicitly written.

For an open set O, H¹(O) has norm
[∫_O(|u|²+|∇u|²)]^(1/2); H¹_0(O) is the closure of compactly supported
smooth functions in that norm. H^m for an integer m≥0 includes every weak
derivative through order m, with the sum of squared L² norms. The ambient
zero-extension spaces and their moment kernels carry their inherited H¹
norms. Dual form norms are the induced norms for continuous linear
functionals; all Green-form dualities are bilinear, and complex conjugation
in energy estimates is written explicitly. Ordinary C^m norms on a fixed
compact observation set include derivatives through m in a fixed finite
smooth atlas. A Hilbert collar in the carrying Hilbert--Schmidt formula
uses its fixed H^m norm. There is no uniformity in the collar or its
derivative order unless it is explicitly stated.

The common disk-cell notation has the following precise energy realization.
Let D={z' in R²:|z'|<1}. Let (λ_a,ψ_a) be the full real L²(D)-orthonormal
Dirichlet eigenbasis, with λ_a repeated according to multiplicity,
0<λ_1<λ_2≤... and ψ_1>0, and put μ=sqrt(λ_1).
The space X=H^(1/2)_(00)(D) used in both components is realized as the
completion of C∞_c(D) in the norm
  ||f||_X²=Σ_a sqrt(λ_a)|∫_D fψ_a|²
           +∫_(R²)|ξ| |Fourier(E_0 f)(ξ)|² dξ.
Here E_0 is zero extension and the Fourier transform is
(2π)^(-1)∫_(R²)exp(-iξ·z')f(z')dz'. D0 and Λ are the maps X→X'
obtained by complex bilinear extension of the first and second energy
forms respectively. Thus D0+Λ is inverted on the entire X'→X space.
The right sides 1 and ψ_1 mean the functionals f↦∫_D f and f↦∫_D ψ_1f.
This spells out the original full disk/half-space energy convention; no
transverse mode is discarded and no additional physical assumption is made.

## Internal reference concordance

The preserved source statements contain references to their old proof
section numbers. They refer here to the following internal parts of the
complete independent proof, not to unavailable files or accepted facts:
- Main "P §4" (geometry): independent §3.
- Main "P §6" (relative transfer/cells): independent §§6.1–6.5.
- Main "P §7A" (complex propagation and background series): independent §§9–10.
- Carrying "P §10A": independent §§6.1–6.5.
- Carrying "P §11" (source synthesis and wall repair budget): independent §§8, 11–12.
All additional carrying claims are proved internally, with separate
three-column/six-mouth dimensions. The independent proof's reference to
its source files records provenance only and imports no result.

# Part I — complete corrected carrying statement

# The actual tuned unequal-port original-source model

Corrected complete carrying N27 module, stage11n. **AUTHOR_UNVERIFIED.**
The historical source is archived unchanged. This revised module is internal
to the new full multiplet proof; it is not an accepted predecessor. The
paired proof is carrying/N27_P_CORRECTED.md. No original equal-FF4 pair
is established.

Norms in this module: coefficient vectors have Euclidean norm; B, its
increments and geometric targets M_h use Frobenius norm. Schur matrices
Z use Frobenius norm. A is bounded in Frobenius norm when a bounded set
is quantified. An inverse acting on coefficient vectors uses the explicitly
marked operator norm. Linear maps of geometric controls use the induced
Frobenius-to-Frobenius or Frobenius-to-stated-function-space norm. Column
operators use the Euclidean domain norm; HS denotes Hilbert--Schmidt norm.
For a 3-by-3 matrix C, ||C||_op<=||C||_F<=sqrt(3)||C||_op.

## Fixed physical data and actual geometry

Fix the original k>0, d in S² and p_d(x)=exp(ik d·x), with coefficient one.
Let R0 be the first positive zero of j1, L0=R0+1, R=R0/k and L=L0/k.
Fix a compact box K_beta in R^6. Write its parameters as beta_{j,sigma},
j=1,2,3 and sigma=+1,-1. Select a fixed beta with at least one unequal
opposite pair. For 0<h<h_* set a_{j,sigma}=h exp(h beta_{j,sigma}) and
delta=h²/100. If a parameter for every epsilon>0 is needed, use
h=h_* epsilon/(h_*+epsilon).

Fix an even nonnegative smooth density rho supported in (-1,1), of integral
one. For eight arguments let
m_delta(t)=integral min_i(t_i-delta u_i) product_i rho(u_i) du.
Fix a smooth nondecreasing zeta, zero below R0/4 and one above R0/2. Put

    g_in=(|z|²-R0²)/(2R0),       g_out=(L0²-|z|²)/(2L0),
    g_{j,sigma}=(|z|²-z_j²-a_{j,sigma}²)/(2a_{j,sigma})
                  +2L0(1-zeta(sigma z_j)),
    Dhat_{h,beta}={m_delta(g_in,g_out,g_{1,+},g_{1,-},
                         g_{2,+},g_{2,-},g_{3,+},g_{3,-})>0}.

Fix a smooth chi, one for s<=R0+1/4 and zero for s>=R0+1/2. For a small
real symmetric 3-by-3 matrix B and O in SO(3) define

    T_B(x)=x+chi(k|x|)Bx,
    D_{h,beta,B,O}=O T_B(k^{-1} Dhat_{h,beta}).

This map moves the entire inner tube portions and their mouths, as well as
the cavity. It is identity on the outer half of the shell and for |x|>=L.
No closed-eigenvalue=k² constraint is imposed on (I+B)B_R.

A complete geometric outer candidate is the radial wall
Sigma_eta={r=rho0+eta Q(omega)}, rho0=L+pi/(2k),
Q=(5/2)sum_j omega_j^4-3/2, with 0<|eta|<pi/(16k). Its interior is the
outer body. This candidate will not be assumed to be a zero wall.

## Full source objects and the determined limit columns

Let phi_j=c j1(kr)omega_j, c>0, be real L²(B_R)-orthonormal functions,
extended by zero. Set q=c k j1'(kR), so partial_nu phi_j=q omega_j on S_R.
For a fixed T>L, before rotation, set

    V_h={u in H¹(B_T):u=0 a.e. on k^{-1}Dhat_{h,beta}},
    ell_j(u)=integral_{B_R}phi_j u,       W_h=V_h intersect ker ell,
    J_B=det DT_B,       A_B=J_B DT_B^{-1}DT_B^{-T},
    B_B(u,v)=integral(A_B grad u·grad v-k²J_B uv)
                           -<Lambda_k Tr_{S_T}u,Tr_{S_T}v>.

Lambda_k is the complete outgoing sphere Dirichlet-to-Neumann operator;
B_B is bilinear. Define w_j-phi_j in W_h by B_B(w_j,t)=0 for every t in W_h,
and Z_ij=B_B(w_i,w_j). Write w_j^phys=w_j composed with T_B^{-1} and let
f_j be its ordinary far field, with outgoing term exp(ikr) f_j/r.
The FF4 far field is 4pi f_j. Let F_h a=sum_j a_j f_j and G_h=F_h^*F_h.

Let D be the unit disk, with its complete Dirichlet eigenbasis psi_n,
first positive normalized eigenfunction psi_1, and mu=sqrt(lambda_1).
On X=H^{1/2}_{00}(D), let D0=sqrt(-Delta_D) and let Lambda be the positive
half-space Dirichlet-to-Neumann form for disk traces extended by zero to
the plane. Define the full cell data

    f_in=(D0+Lambda)^{-1}1,          A_in=<f_in,psi_1> >0,
    f_out=(D0+Lambda)^{-1}(2mu psi_1),
    M_out=<1,f_out>=2mu A_in,
    gamma=-(q/k³)A_in M_out=-(2mu q/k³)A_in² !=0.              (S3)

These are full energy operators, including every transverse and planar
mode. Let P_y(x) be the outgoing Dirichlet Poisson kernel of the exterior
of B_L, normalized with surface measure dS_y, and let p_y^infinity be its
ordinary far field. With y_{j,sigma}=sigma L e_j and
c_{j,sigma}=exp(mu beta_{j,sigma}), put

    t_h=h³ exp(-mu/h),
    H_j=gamma(c_{j,+}P_{y_{j,+}}-c_{j,-}P_{y_{j,-}}),
    h_j^infinity=gamma(c_{j,+}p_{y_{j,+}}^infinity
                                -c_{j,-}p_{y_{j,-}}^infinity),
    G_ij=integral_{S²}conjugate(h_i^infinity)h_j^infinity,
    Bload_j(e)=4pi h_j^infinity(-e).

H denotes the operator with columns H_j. No column is a finite multipole
truncation. V_e denotes the filled-ball total field for the original
unit plane of direction e, extended by zero inside B_L.

## Supporting author conclusions

1. For every sufficiently small positive h, the material is connected, its
entire boundary is a connected compact embedded one-sided smooth surface
of genus five, and its own fluid is connected. All six positive passages
remain. The actual T_B is a global diffeomorphism for a fixed small B ball
and preserves containment in B_L. The radial outer body is legal and has
distance at least 7pi/(16k) from B_L.

2. The full cavity eigenspace at k² is exactly the three phi_j. The entire
complementary form on W_h has a uniform inverse in a fixed small B ball.
At B=0,

    ||w_j-phi_j||_{H¹}<=C h^{3/2},       ||Z(h,beta,0)||_F<=C h³,
    D_B Re Z[H]=-(2k²/5)(2H+tr(H)I)+O(h^{3/2})||H||_F.

The second B derivative is bounded uniformly. For any real symmetric M_h
with ||M_h||_F<=C0 h³, a real contraction produces an actual B_h(M_h) with
||B_h||_F<=C1 h³ and Re Z(B_h)=M_h exactly. Moreover
||B_h(M)-B_h(N)||_F<=C||M-N||_F. All orders of the real Schur shift are paid.

3. At these geometries the actual total field obeys the full decomposition

    U_{h,e} composed with T_B=w alpha+v_{h,e},
    Z alpha=b_h(e),       b_{h,j}(e)=4pi f_j(-e),
    -Im_H Z=kG_h,
    -(Delta+k²)w_i^phys=sum_j Z_ij rho_j,
    rho_j=(phi_j/J_B) composed with T_B^{-1}.

All cross terms and the actual volume forcing are retained. The complete
complement has ||v_{h,e}-V_e||_{H¹(B_T)}<=C h^{3/2}; the same order holds
in every fixed exterior collar H^m and in C^m scattered far field.

4. The relative aperture interface is established in P §10A at the same
real tuned geometry. If g_{h,j}=Tr_{S_L}w_j^phys and E_{p,h} is its p-th
actual aperture cap, then

    ||g_{h,j}||_{L¹(S_L)}<=C t_h,
    t_h^{-1}integral_{E_{(i,sigma),h}}g_{h,j}dS
          ->gamma sigma delta_ij exp(mu beta_{i,sigma}).      (AP)

The proof uses positivity of the real exterior energy on its actual
receiving solutions, an exponential tube weight with rate mu/h-C, full
entrance/exit energy limits and all-mode spectral separation. It retains
the actual curved smoothed junctions and all exterior port interactions.
An auxiliary holomorphic complex B ball of radius c h² gives
||D_B(column)||<=C t_h/h², both in full collar/far-field norms and in
the aperture L¹ trace norm (domain Sym_3 with Frobenius norm).
The Cauchy constant includes the factor sqrt(6) from an orthonormal
coordinate basis of Sym_3. Thus the actual O(h³) real tuning changes
these columns by O(h t_h). Complex B is only an analytic auxiliary device;
every asserted physical body uses real B.

5. For any bounded real symmetric A, at B_h(t_h²A) the complete columns satisfy

    t_h^{-1}w_j^phys -> H_j in every fixed exterior collar H^m,
    t_h^{-1}f_j -> h_j^infinity in C^m(S²) and L²(S²),
    t_h^{-2}G_h -> G>0.

G is real symmetric. The further t_h²A tuning changes B from the zero root
by O(t_h²) and columns by O(t_h²), hence only O(t_h) after normalization.
All these convergence statements are uniform on the compact beta box and
bounded A sets. In particular the smallest radiation eigenvalue is at
least (lambda_min G)t_h²/2 for sufficiently small h.

6. Independently of the asymptotic expansion, the zero-real-part root has
G_h>0 and the exact original-source identities

    integral_{S²}||F_h alpha(e)||² de=48pi²/k²,               (S1)
    integral_{S²}||Pi_ev F_h alpha(e)||² de
        =16pi² tr(G_h^{-1}F_h^*Pi_ev F_h)/k².                (S2)

Here Pi_ev f(theta)=(f(theta)+f(-theta))/2. These identities use unit-plane
loads, never freely selected modal amplitudes.

## Main author source conclusion and outer-wall interface

For every fixed selected beta with an opposite imbalance, and every fixed
bounded real symmetric A, the original unit-plane total field at the actual
geometry B_h(t_h²A) satisfies, before rotation,

    U_{h,e} -> V_e+H(A-ikG)^{-1}Bload(e)                     (S4)

in every full fixed exterior collar H^m, uniformly in e. If eta_W and eta_F
are the relative column errors just established, the error is bounded by
C[h^{3/2}+eta_W+eta_F+t_h], with eta_W,eta_F->0. Thus no absolute error
is multiplied by an uncontrolled resonant coefficient.

For a centrally symmetric full collar let E=Pi_ev H. Its j-th column is
gamma(c_{j,+}-c_{j,-})(P_{y_{j,+}}+P_{y_{j,-}})/2. Hence E!=0.
Writing M=A-ikG and g_*=lambda_min G, the linked source obeys

    integral_{S²}||E M^{-1}Bload(e)||² de
       =16pi² tr(E M^{-1}G M^{-*}E^*)
       >=16pi² g_* ||E||_{HS}²/||M||_op² >0.                  (S5)

There is a fixed physical direction e with limiting even-correction norm
at least sqrt(4pi g_*)||E||_{HS}/||M||_op. A fixed proper rotation Oe=d
then preserves the original k,d, unit amplitude and complete FF4 data.
The actual even full-collar correction has a positive lower bound and a
finite upper bound for all small h. The positive lower bound depends on
the selected imbalance; it is not uniform as the imbalance tends to zero.

For a complete legal wall Sigma in this collar the remaining residual is
the entire complex trace

    R_0=Tr_Sigma[V_e+H(A-ikG)^{-1}Bload(e)].

The actual trace differs from R_0 by the proved error in (S4). No wall has
been shown to make R_0 zero or small enough for a complete nonlinear
repair. P §11 gives the full real wall derivative and a quantitative
inverse/radius margin such a repair would require. This is a source-level
construction input, author-unverified, with the outer-root problem open.

# Part II — complete original repaired main statement

# Complete repaired finite-multiplet actual original-source synthesis

AUTHOR_UNVERIFIED. One complete repaired statement; no gate is invoked.
All geometry, full complement and relative transfer are internal parts
of the accompanying complete proof, not assumed accepted predecessors.

Fix the original k>0 and d in S², and keep p_d(x)=exp(ik d·x) with coefficient
one. Real spherical harmonics are orthonormal for area dω of mass 4π.
Fix a finite integer l≥1, n=2l+1, and a real orthonormal basis Y_1,...,Y_n
of the complete degree-l space V_l. Put

    E_l = V_0 ⊕ V_2 ⊕ ... ⊕ V_(2l),
    T_l f = (∫ f Y_i Y_j dω)_(i,j),
    z_l = first positive zero of the spherical Bessel function j_l,
    R_l=z_l/k,     L_l=(z_l+1)/k.

Vectors in R^n or C^n have Euclidean norm ||.||_2. Matrix norms are
explicit: ||.||_F is Frobenius and ||.||_op is Euclidean operator norm.
Geometric targets and the Schur map use Frobenius norm; derivatives of
that map use the induced L²(E_l)-to-Frobenius norm (and the corresponding
bilinear norm for second derivatives). Inverses acting on coefficient
vectors use operator norm. In particular ||C||_op<=||C||_F<=sqrt(n)||C||_op
for n-by-n matrices, and a bound 1/(kg) on an inverse in operator norm
permits only sqrt(n)/(kg) in Frobenius norm. Column maps from C^n to
function spaces use their induced Banach operator norm; HS means the
Hilbert--Schmidt norm when the target is Hilbert. Bounded real symmetric
A sets mean bounded in Frobenius norm. Harmonic norms use the stated
area-orthonormal basis.


Additional definitions for this self-contained statement: B_r={x in R^3:|x|<r}
and S_r=partial B_r. A legal CB body here is a bounded connected open material
set with compact connected smooth embedded boundary, locally one-sided, whose
own exterior R^3 minus its closure is connected. Its coefficient-one total
field U is the solution of (Delta+k^2)U=0 in that entire exterior, U=0 on
the entire boundary, and U-p_e outgoing in the Sommerfeld sense. FF4 means
the coefficient in U-p_e=e^(ikr) FF4(theta)/(4*pi*r)+O(r^(-2)).
For every degree a, V_a is the real degree-a harmonic space on S^2;
j_a and h_a^(1)=j_a+i y_a are the spherical Bessel and outgoing Hankel
functions. The closed Schur derivative in (A3) is evaluated in the real
L^2-normalized full cavity frame, with the same fixed moment normalization
used in C.

For the precise smoothing in B, take an even nonnegative smooth probability
density varrho supported in (-1,1). Let m_delta be the convolution of min
on R^(n+2) with the product scaled densities, and delta=h^2/100.
In dimensionless z=kx coordinates choose smooth nondecreasing zeta_l that
is zero below z_l/4 and one above z_l/2, and set
    g_in=(|z|^2-z_l^2)/(2z_l),
    g_out=((z_l+1)^2-|z|^2)/(2(z_l+1)),
    g_p=(|z|^2-(z dot xi_p)^2-a_p^2)/(2a_p)
                       +2(z_l+1)(1-zeta_l(z dot xi_p)),
    Dhat_h={m_delta(g_in,g_out,g_1,...,g_n)>0}.
The actual unrotated body is D_(h,f)=T_f(k^(-1)Dhat_h); all fields and
forms are for this same body. The physical rotated body is O D_(h,f).
The symbols T_f, xi_p, a_p and their parameter ranges are specified in B.

In C, V_h={u in H^1(B_T):u=0 almost everywhere on k^(-1)Dhat_h}.
Extend the phi_j in B by zero. Put J_f=det DT_f and
A_f=J_f DT_f^(-1)DT_f^(-T). The bilinear form denoted B_f is
    B_f(u,v)=integral_(B_T)(A_f grad u dot grad v-k^2 J_f u v)
                           -<Lambda_k Tr_(S_T)u,Tr_(S_T)v>,
where Lambda_k has degree-a multiplier
k h_a^(1)'(kT)/h_a^(1)(kT), for every a>=0.
The physical lift is w_j^phys=w_j composed with T_f^(-1);
its volume density is rho_j=(phi_j/J_f) composed with T_f^(-1).
The exact incident load is
L_e(t)=<partial_r p_e-Lambda_k p_e,Tr_(S_T)t>.
The complementary field v_(h,e) in D is the solution in W_h of
B_f(v_(h,e),t)=L_e(t) for every t in W_h. All reference-space quantities
are pulled back by T_f; in the exterior observation collars T_f is identity.

For the cells in D, let D be the unit disk, psi_1 its positive L^2-normalized
first Dirichlet eigenfunction, and mu the square root of its eigenvalue.
On X_disk=H^(1/2)_(00)(D), the energy trace space for zero extensions to
the plane, D0=sqrt(-Delta_D) uses the full Dirichlet disk spectrum and
Lambda is the positive half-space Dirichlet-to-Neumann form.
    f_in=(D0+Lambda)^(-1)1, A_in=<f_in,psi_1>,
    f_out=(D0+Lambda)^(-1)(2mu psi_1), M_out=<1,f_out>,
    eta=A_in M_out=2mu A_in^2, gamma_l=-eta q_l/k^3.
These symbols are unrelated to a wall deformation or to a far-field column.
P_y is normalized so that an exterior boundary datum g on S_(L_l)
produces integral P_y(x)g(y)dS_y, with physical surface area dS_y.

For rho>L_l, tau>0 and real s>=0, write u_(a,m)(rho) for the coefficients
of u(rho omega) in a real area-orthonormal basis of V_a. The complete
analytic trace norm used below, and denoted (F1), is
    ||u||_(rho,tau,s)=sum_(a=0)^infinity exp(tau*a)(1+a)^s
                                  (sum_m|u_(a,m)(rho)|^2)^(1/2).
A full exterior collar means a compact annulus separated from S_(L_l).
Complete complex collars, radial derivatives and analytic wall spaces
are defined with explicit strict margins in F below. All assertions below
are for each fixed finite l; constants may depend on k, l, the fixed beta
box, the cutoff and port choices, and the specified observation spaces.

## A. Full matrix space and geometric cost

T_l:E_l→Sym_n(R) is an isomorphism. Its squared singular value on V_(2s)
is, with multiplicity 4s+1,

    σ_(l,s)² = n²/(4π) a_(l,s),       0≤s≤l,
    a_(l,s) = [(l+s)!/(s!²(l-s)!)]²
               (2s)!²(2l-2s)!/(2l+2s+1)! >0.                 (A1)

Every σ_(l,s)≥1/sqrt(8π). For every integer r>=0, in particular

    ||T_l^(-1)M||_2 ≤ sqrt(8π)||M||_F,
    ||T_l^(-1)M||_(C^r) ≤ C_r(1+2l)^(r+1)||M||_F.          (A2)

The kernel on all real L²(S²) is exactly E_l^⊥. There are no other matrix
constraints, apart from symmetry. The finite geometric control basis can
be the real harmonics of degrees 0,2,...,2l: precisely (l+1)(2l+1)
controls. A normal velocity R_l f has the closed-cavity derivative

    D Z_closed[f] = -2k² T_l f.                              (A3)

Thus its inverse norm from (Sym_n,Frobenius) to (E_l,L²)
is at most sqrt(2π)/k². All these are first-order
statements at the ball; part C supplies the actual nonlinear open-body map.

## B. The whole cavity spectrum and finite positive ports

The entire Dirichlet k² eigenspace of B_(R_l) is precisely V_l times
j_l(kr), with no other angular or radial modes. Its real orthonormal frame
φ_j=N_l j_l(kr)Y_j has normal derivative q_l Y_j, where
q_l=N_l k j_l'(z_l) and q_l²=2k²/R_l³.

Writing z_(a,b) for the b-th positive zero of j_a, a>=0 and b>=1
integers, the actual complementary
gap and form-inverse cost can be taken as

    Δ_l = min_(a,b)≠(l,1) |k² z_(a,b)²/z_l²-k²| >0,
    J_l = sup_(a,b)≠(l,1)
          (1+k² z_(a,b)²/z_l²)/|k² z_(a,b)²/z_l²-k²| <∞.     (B1)

No l-independent gap is claimed. In fact

    Δ_l ≤ 2k²/l,       J_l ≥ 1+l(1+k²)/(2k²),
    sqrt(l(l+1)) < z_l ≤ 2 sqrt(l(l+1)+π²).                 (B2)

Choose n points ξ_p on S² maximizing |det(Y_j(ξ_p))|. This maximum is
nonzero. With E=(Y_j(ξ_p))_(1<=p<=n,1<=j<=n) in R^(n by n),

    ||E^(-1)||_op ≤ sqrt(4π n),
    dist_S²(ξ_p,ξ_q) ≥ [n l(l+1)]^(-1/2), p≠q.             (B3)

These are mathematical finite choices, not a numerical search. Choose a
fixed compact real box of β_p. Drill n radial circular channels of
dimensionless radii a_p=h exp(hβ_p), length tending to one, through the
shell z_l<|kx|<z_l+1. Smooth each edge by the precise mollified-min
construction in P §4 at width h²/100. For every sufficiently small h>0
this is one bounded smooth legal CB body: its material and entire
boundary are connected, its boundary has genus n-1, and its own exterior
is connected through every positive channel.

Move it by the actual real ambient map

    T_f(rω)=[r+R_l χ_l(r)f(ω)]ω,       f∈E_l,               (B4)

where χ_l is smooth, zero near 0, one near R_l, and zero for
r≥R_l+1/(2k). The same map moves the inner junctions and channel portions;
it is identity near and outside S_(L_l). The small real controls used
below make it a global diffeomorphism. There is no additional closed-
eigenvalue constraint after opening the channels.

The endpoint l=0 has the same construction with n=1, z_0=π and genus
zero. Its product singular value is 1/sqrt(4π); omit the 1/l bounds
and the vacuous distinct-port separation inequality. The other formulas
and conclusions have their displayed l=0 interpretation.

## C. Actual finite-h symmetric Schur control

All cavity indices i,j range from 1 through n. Fix T>L_l.
In the reference zero-extension space V_h⊂H¹(B_T), remove
exactly the n moments ℓ_j(u)=∫_(B_Rl)φ_j u to obtain W_h. Use the full
outgoing spherical DtN at k on S_T and the real pullback of (B4).
Let w_j be the outgoing lifts with ℓ_i(w_j)=δ_ij and full bilinear form
orthogonality to W_h. Let Z_ij= B_f(w_i,w_j).

For each fixed l, ports and β box the entire W_h inverse is bounded for
all sufficiently small positive h and all f in a fixed small ball.
Its bound depends on the complete spectral separation (B1), the filled-
ball exterior inverse, and the indicated geometry. All other cavity,
channel and radiating modes remain in this inverse.

For constants C_l finite at each fixed l,

    ||Re Z(h,0)||_F ≤ C_l h³,
    ||D_f Re Z(h,0)+2k²T_l||_(L²->F) ≤ C_l h^(3/2),
    ||D_f² Re Z||_(L² times L²->F) ≤ C_l.                                   (C1)

Consequently, for every fixed C_0>0, every real symmetric M with ||M||_F≤C_0 h³ is attained
EXACTLY by some real f_h(M) with

    Re Z(h,f_h(M))=M,
    ||f_h(M)||_2 ≤ C_l h³,
    ||f_h(M)-f_h(N)||_2 ≤ 2 sqrt(2π) k^(-2)||M-N||_F.        (C2)

Here h is taken small enough depending on l, C_0 and the displayed
background data. This is a local nonlinear onto statement for the
complete outgoing Schur map, not merely a closed spectral identity.

## D. Linked complete outgoing columns and a new port-rank estimate

The physical lifts have ordinary far fields f_(h,j), meaning outgoing
term exp(ikr)f_(h,j)(θ)/r. Their FF4 columns are 4π f_(h,j). Let F_h be
the operator with these ordinary far-field columns and G_h=F_h*F_h.
For the actual unit plane in body coordinates e, the exact identities are

    Z α_h=b_h(e),   b_(h,j)(e)=4π f_(h,j)(-e),
    Z=Re Z-ikG_h,   G_h is real symmetric,
    U_(h,e)∘T_f = w α_h+v_(h,e),
    ||v_(h,e)-V_e||_(H¹(B_T)) ≤ C_l h^(3/2).                (D1)

V_e is the filled-ball B_(L_l) total field, extended by zero inside that
ball. Each lift has its actual cavity volume forcing; it is not itself
a homogeneous total field. All Gram cross terms in (D1) are retained.

Use the complete disk/half-space cell operators from n27, reproduced in
P §6: μ is the square root of the first disk Dirichlet eigenvalue,
A_in>0 is its entrance coefficient, η=2μ A_in², γ_l=-η q_l/k³, and
t_h=h³ exp(-μ/h). Let P_y be the full outgoing exterior Dirichlet Poisson
kernel of B_(L_l), normalized for physical surface area. Put

    y_p=L_l ξ_p,    w_p=exp(μβ_p)>0,   1<=p<=n,
    W=diag(w_1,...,w_n) in R^(n by n),
    H_j=γ_l Σ_(p=1)^n w_p Y_j(ξ_p) P_(y_p),
    F=(H_1^∞,...,H_n^∞),   G=F*F,
    b_j(e)=4π H_j^∞(-e).                                   (D2)

The fixed-l extension of n27's full relative transfer has no new AP
claim uniform in l: its precisely checked transfer interface is P §6.
At the SAME real root f_h(t_h² A), for any fixed bounded real symmetric A,

    t_h^(-1)w_j^phys → H_j,
    t_h^(-1)f_(h,j) → H_j^∞,
    t_h^(-2)G_h → G>0.                                    (D3)

The first convergence holds in every complete fixed exterior collar,
and also in the full analytic norm (F1) below at its stated positive
width. The second holds in C^m(S²) for every fixed m. They are uniform
on fixed compact β boxes and bounded A sets for this fixed l.

The NEW degree-explicit bound, retaining the full Gram, is

    λ_min G ≥ γ_l² w_min² /
       [(4π n)² k² L_l⁴ |h_l^(1)(kL_l)|²]
      ≥ η² w_min² k /
       [8π² n²(l+1) z_l³(z_l+1)²]
      ≥ c_cell w_min² k (l+1)^(-8).                         (D4)

Here w_min=min_p w_p and c_cell>0 is a universal constant determined
only by the disk cell and the numerical radius bound (B2). Thus the
normalized radiation rank need not suffer an unspecified exponential
loss in l for these chosen ports. This does NOT bound the full cavity
complement or its aperture threshold uniformly in l.

## E. Exact passive coefficient class and source-synthesis conclusion

For fixed D2 data and a fixed physical body-coordinate direction e, let
c=x+iy∈C^n, b=u+iv, and set

    X=[x,y],       Y=[u-kGy, v+kGx].                         (E1)

There exists a real symmetric A with (A-ikG)c=b if and only if

    ker X ⊂ ker Y       and       X^T Y is symmetric.         (E2)

If rank_R X=2, the condition is exactly

    Im(c* b)+k c*G c=0.                                    (E3)

Writing Q=X(X^T X)^(-1/2), R=Y(X^T X)^(-1/2), one choice is

    A=RQ^T+QR^T-Q(Q^T R)Q^T,
    ||A||_op ≤ 3||Y||_op/σ_min(X).                          (E4)

If c=e^(iθ)z with z∈R^n\{0}, the exact condition is instead

    Im(e^(-iθ)b)=-kGz.                                    (E5)

For c=0 one needs b=0. These cases keep dependent phases. In particular
the scalar optical identity alone is insufficient in the rank-one case.

For every finite l and every c satisfying (E2), choose such an A once.
For all sufficiently small positive h the legal finite body of B–C,
with f=f_h(t_h²A), has actual coefficient-one response

    U_(h,e) → V_e+Hc                                       (E6)

in the complete analytic collar spaces specified below, and
t_h α_h→c. This is approximation by actual original-plane responses,
not exact prescription of finite-h coefficients with frozen G,b.
A fixed rotation O with Oe=d writes the result for the preassigned d
without changing its unit amplitude or k.

The attainable class for fixed columns and load is proper. Its necessary
optical locus is the sphere

    ||G^(1/2)c-i G^(-1/2)b/(2k)||²
                       = ||G^(-1/2)b||²/(4k²),             (E7)

with the rank-one and zero-vector restrictions above. The geometrically
implemented theorem uses EXACTLY the n Fekete ports of B. Their complete
port coefficient vector is z_port=gamma_l W E c in C^n; gamma_l W E is
an invertible REAL matrix, so it imposes no further linear restriction.
The passive condition (E2) survives the corresponding real congruence.

The following separate additional-port statement is ALGEBRAIC ONLY.
For any integer m>n, distinct directions zeta_1,...,zeta_m in S² and
positive numbers v_1,...,v_m, define E^(m)_(p,j)=Y_j(zeta_p),
1<=p<=m, 1<=j<=n, W^(m)=diag(v_1,...,v_m), and
R_m=gamma_l W^(m)E^(m) in R^(m by n). For the formal complete columns
H_j^(m)=gamma_l sum_(p=1)^m v_pY_j(zeta_p)P_(L_l zeta_p),
every vector of port coefficients is z^(m)=R_m c and hence lies in
range_C(R_m), the complexification of the real range. Its dimension is
rank(E^(m))<=n<m. This assertion does not implement m additional physical
ports, claim a new geometric theorem for them, or transfer D4 to their
arbitrary evaluation matrix. The full physical source theorem remains
the square n-port construction above.

## F. Complete analytic propagation and fixed-wall restriction

Set L=L_l. All complex dot products below are bilinear; |.| is the
Hermitian Euclidean norm. For every a>=0 choose a real area-orthonormal
basis Y_(a,m), -a<=m<=a, of V_a and extend its homogeneous harmonic
polynomial to C^3. For a real rho>L, let A_(rho,tau,s) be the complete
weighted l1-of-l2 coefficient space with norm

    ||g||_(rho,tau,s)=sum_(a>=0) e^(tau a)(1+a)^s
                           (sum_(m=-a)^a |g_(a,m)|^2)^(1/2),       (F1)

where tau>0, s>=0 and g_(a,m)=int_S² g(rho omega)Y_(a,m)(omega)domega.
The column and response limits hold in this whole space whenever
0<tau<log(rho/L), with no angular truncation.

Here are precise stronger collar and wall versions. Fix a compact radial
interval I=[r_-,r_+] with L<r_-<r_+<infinity, numbers
0<delta_-<delta_+<r_--L, 0<sigma_-<sigma_+, tau>0, epsilon>0, and s>=0
satisfying

    max(tau,sigma_+)+epsilon < log((r_--delta_+)/L).                  (F2)

Put a_*=r_--delta_+, D_(I,delta)={z in C:dist(z,I)<delta},
Q_sigma={omega in C^3:omega·omega=1, |Im omega|<sinh(sigma)}, and

    Omega_(I,delta,sigma)={z omega:z in D_(I,delta), omega in Q_sigma}.
    X_+=H^infinity(D_(I,delta_+) times Q_(sigma_+)),                   (F3)

with the supremum norm. This is a Banach space of bounded jointly
holomorphic functions; the compatible physical realization on Omega is
under the map (z,omega)->z omega. Its inverse uses the principal square
root r(x)=sqrt(x·x), Re r(x)>0, and omega(x)=x/r(x). On this range
x·x avoids the nonpositive real axis. Every kernel uses this branch.

For y=L xi, xi in S², the continuation of the outgoing Poisson kernel is
the COMPLETE series

    P_(Lxi)(z omega)=L^(-2) sum_(a>=0,m=-a..a)
          [h_a^(1)(kz)/h_a^(1)(kL)]Y_(a,m)(omega)Y_(a,m)(xi).         (F4)

The real denominators are nonzero. Let

    M_a(L)=sup_(z in D_(I,delta_+))
                     |h_a^(1)(kz)/h_a^(1)(kL)|,
    K_+=L^(-2) sum_(a>=0) M_a(L) (2a+1)e^(sigma_+ a)/(4pi),
    K'_+=L^(-3) sum_(a>=0) M_a(L)
                            sqrt(a(a+1))(2a+1)e^(sigma_+ a)/(4pi).
                                                                    (F5)

These are finite specified constants. The kernel map from finite complex
Borel measures nu on S_L, with total variation norm, into X_+ has norm
at most K_+; its physical source-tangential derivative has bound K'_+.
No distance-to-Dirac convergence in total variation is asserted.

The complex distance to each real source point also has an unambiguous
branch on F3: for u=omega·xi and q=L/z, define
D(q,u)=sqrt(1-2qu+q^2) by its analytic germ D(0,u)=1 on |q|<e^(-sigma_+).
The distance is zD(L/z,u), positive for real z>L and real omega.
Condition (F2) keeps this branch away from zero. The full kernel series,
rather than an unspecified continuation of separate germs, defines F4.

For every integer j>=0 define the complete radial-derivative norm by

    ||u||_(I,tau,s;j)=sum_(a>=0) e^(tau a)(1+a)^s
       sum_(q=0)^j sup_(r in I)
                   (sum_m |partial_r^q u_(a,m)(r)|^2)^(1/2).        (F6)

The ambient target is the complete weighted l1 sum of the spaces
C^j(I;C^(2a+1)), with the displayed sum of derivative norms.
The norm is finite for the fields in this theorem. The measure-to-F6 constant is

    K_j=L^(-2) sum_(a>=0) e^(tau a)(1+a)^s
       sum_(q=0)^j sup_(r in I)
          |partial_r^q[h_a^(1)(kr)/h_a^(1)(kL)]| sqrt((2a+1)/(4pi)).
                                                                    (F7)

Define K'_j by replacing L^(-2)sqrt((2a+1)/(4pi)) by
L^(-3)sqrt(a(a+1)(2a+1)/(4pi)) in F7. Both series converge by (F2).
Cauchy on the radial delta_+ neighborhood gives the bound
sup_I |partial_r^q ratio|<=q! delta_+^(-q) M_a(L), so the
sum through order j costs sum_(q=0)^j q! delta_+^(-q).
All orders j are allowed, separately; no uniformity in j is asserted.

For clarity, continuation from a spherical analytic trace is also a
bounded map with an explicit loss. Given rho>L and a trace in
A_(rho,tau_0,s_0), tau_0>0, s_0>=0, its outgoing extension to F3 is

    E_rho g(z,omega)=sum_(a,m) g_(a,m)
                    h_a^(1)(kz)Y_(a,m)(omega)/h_a^(1)(krho).         (F8)

It is bounded into X_+ if, for some epsilon_0>0,

    sigma_+ + max(0,log(rho/a_*)) + epsilon_0 < tau_0.                (F9)

The norm is at most
sup_a [M_a(rho)e^(sigma_+ a)sqrt((2a+1)/(4pi))/
                                      (e^(tau_0 a)(1+a)^(s_0))],
where M_a(rho) is F5 with L in its denominator replaced by rho.
Radial derivatives on D_(I,delta_-) cost at most
j!/(delta_+-delta_-)^j times this constant. Thus an inward continuation
to a smaller radial collar spends the explicit logarithmic margin in F9.

Now fix a COMPLETE legal real analytic enclosing wall Sigma in the real
annulus {r_-<|x|<r_+}. The following finite atlas is part of the target
data. For nu=1,...,N choose 0<t_nu<r_nu<R_nu and a holomorphic map
Psi_nu, a holomorphic embedding on a neighborhood of the closed polydisc
D^2_(R_nu)={zeta in C²: |zeta_1|<R_nu, |zeta_2|<R_nu}
into C³, real on its real part. Its real part is an
embedded chart of Sigma, and the images of [-t_nu,t_nu]^2 cover Sigma.
Require on the entire closed polydisc

    r(Psi_nu(zeta)) in D_(I,delta_-),
    |Im(Psi_nu(zeta)/r(Psi_nu(zeta)))| <= sinh(sigma_-).             (F10)

The square root in F10 is the F3 branch; the requirement includes its
existence. Consequently every complex chart has its entire image in
the SAME larger domain Omega_(I,delta_+,sigma_+), with positive radial
and angular margins delta_+-delta_- and sigma_+-sigma_-.

Define A_(Sigma,atlas) to be the closed subspace of
product_(nu=1)^N H^infinity(D^2_(r_nu)) consisting of tuples (g_nu)
such that g_nu(zeta)=g_mu(eta) whenever
Psi_nu(zeta)=Psi_mu(eta) for zeta in D^2_(r_nu) and eta in D^2_(r_mu).
This includes every real overlap and makes the complex chart data
single-valued on their union.
Its norm is max_nu sup_(D^2_(r_nu)) |g_nu|. This is a complete analytic
wall space: each tuple defines the whole complex trace on Sigma through
the covering smaller real patches. Restriction R_Sigma from X_+ is
the tuple u(r(Psi_nu),Psi_nu/r(Psi_nu)); it is bounded with norm <=1.
It even extends to each D^2_(R_nu), and for every multi-index alpha,

    sup_(D^2_(r_nu)) |partial_zeta^alpha(R_Sigma u)_nu|
       <= alpha! (R_nu-r_nu)^(-|alpha|) ||u||_(X_+).                 (F11)

Every fixed compact legal analytic wall separated from B_L admits some
I, margins and finite atlas of this kind, after choosing and then
shrinking its chart widths. The constants and widths depend on that
wall and atlas; there is no uniform assertion over arbitrary analytic
walls. Smooth walls may instead use the complete Sobolev trace spaces.

The actual column convergence (D3) and response convergence (E6) hold
in X_+, in every F6, and after R_Sigma in A_(Sigma,atlas), with the
above FIXED data. More quantitatively, write the normalized actual
aperture measures as nu_(h,j)=t_h^(-1)Tr_(S_L)w_j^phys dS.
Precisely, aperture p is the component E_(p,h) of S_L intersected
with the actual fluid R³ minus closure(D_(h,f)) near y_p, with its
rim included when taking support or maximum distance. These n sets
are in disjoint fixed neighborhoods of the y_p, and the trace is zero
on the rest of S_L. The map T_f is identity there. All source distances
below are the physical geodesic distances on S_L.
Let M_TV be a common bound for max_j ||nu_(h,j)||_TV, let d_h be the
maximum spherical geodesic distance of a point of any aperture from its
center y_p, and put

    epsilon_mass(h)=max_(1<=j<=n) sum_(p=1)^n
       |nu_(h,j)(aperture p)-gamma_l w_pY_j(xi_p)| ->0.
    e_H(h)=sqrt(n)[K_+ epsilon_mass(h)+d_h K'_+ M_TV].               (F12)

Here d_h<=C_l h/k. Then ||t_h^(-1)w^phys-H||_(C^n->X_+)<=e_H(h).
The same bound with K_j,K'_j holds into F6. Use the indicated Banach
operator norms, not Frobenius norms of arrays of functions.

For the complement choose any fixed intermediate radius
L<b<a_* exp[-max(tau,sigma_+)-epsilon/2], possible by F2.
The full outgoing propagation of its sphere trace gives
||v_(h,e)-V_e||_(X_+)<=C_bg h^(3/2), and the corresponding F6 bound.
The constant is finite: multiply the fixed ambient H¹-to-L²(S_b,domega)
trace constant, the full-complement H¹ error constant, and the complete
series bound given in P §7A.
All angular modes of the background are retained. V_e itself is
p_e minus the outgoing Poisson extension of p_e on S_L, so also has
the asserted analytic realization.

Let g=lambda_min G, eta_G=||t_h^(-2)G_h-G||_op and
eta_b=||t_h^(-1)b_h-b||_2. For eta_G<=g/2 the coefficient and full-field
errors obey

    ||t_h alpha_h-c||_2
         <= 2/(kg)[eta_b+k eta_G||c||_2]=:e_c(h),
    ||U_(h,e)-(V_e+Hc)||_(X_+)
         <= C_bg h^(3/2)+e_H(h)||c||_2
                                   +(||H||_(C^n->X_+)+e_H(h))e_c(h).
                                                                    (F13)

The right side tends to zero. Restriction to the whole analytic wall
has norm <=1, so this SAME right side bounds the complete wall error.
No claim exchanges these limits with arbitrary new wall variations.

Every constant is fixed before h: k,l, the finite ports and their
separation, the compact beta box, the smoothing and cutoffs, T and the
full complementary inverse enter C_l, M_TV and the aperture modulus;
k,L,I,delta_+,sigma_+,tau,s and j enter the displayed series and radial
bounds; b and the fixed ambient trace constant enter C_bg; c,A,e and
g enter F13; the chosen wall atlas and its gaps enter F10--F11.
Uniformity on compact beta boxes and bounded Frobenius A sets is only
at this fixed l. No constant here is asserted uniform in l, in shrinking
propagation margins, in degenerating wall atlases or in passive phase
conditioning.

## G. The original-pair gap and final synthesis assertion

There is no l->infinity construction: R_l->infinity, Delta_l->0, and
for fixed physical gap delta the spherical width is at most
log(1+delta/L_l)->0. Taking rho_l>=exp(tau+epsilon)L_l preserves width
only by changing the physical support and observation geometry. The
full complement and aperture-error thresholds have no joint l/h bound.

For a fixed complete wall satisfying F10, the remaining residual is
the ENTIRE element Tr_Sigma(V_e+Hc) of A_(Sigma,atlas), with (E2).
No such residual has been proved zero or within a supplied real
nonlinear repair margin. A finite matrix inverse is not a right inverse
onto all complex wall traces. Changing geometries across l also prevents
a non-density conclusion from the proper passive sphere at one fixed
configuration. R019's historical disconnected construction retains its
exact credit and is not used as a source of a wall inverse here.

For the conditional final consumer, the ACTUAL U_(h,e) at some positive h
must vanish exactly on the ENTIRE boundary Sigma of a legal enclosing
outer obstacle containing closure(D_(h,f)) with positive separation.
Only then does exterior uniqueness give the same coefficient-one plane
and exact full complex FF4 for two distinct legal obstacles. Neither a
model zero wall nor convergence to a model zero wall supplies this premise.

With all preceding definitions, the complete author synthesis assertion
is: for every preassigned k>0,d in S², every fixed finite l (including
the stated l=0 endpoint), every allowed square port profile and direction
e, and every c satisfying (E2), choose a finite real symmetric A with
(A-ikG)c=b and a fixed proper rotation Oe=d. All sufficiently small
positive h give the legal bodies O D_(h,f_h(t_h²A)) and their ACTUAL
coefficient-one responses. Their body-coordinate fields converge to
V_e+Hc in every specified F1, and in every fixed F3, F6 and complete
wall target satisfying F2 and F10. The normalized coefficients converge
to c, the exact identities D1, the same-root limits D3 and full-Gram
bound D4 all hold. This is one complete source theorem candidate;
it is AUTHOR_UNVERIFIED and does not construct the original pair.
. Proof:
# Whole independent proof for both submitted components

The following is the complete independent reconstruction, preserved verbatim.
It proves the complete carrying theorem and the entire finite-multiplet
source theorem together. All new physical proof obligations are internal.
The predecessor list is empty; neither unverified source finding is used
as an accepted premise. The common conventions and internal reference
concordance in the statement make its imported source wording unambiguous.

Historical status, file-location, and authorization sentences in the
preserved reconstruction describe its earlier no-gate round. The present
submission is the sole authorized whole gate. Such sentences neither
restrict the mathematical theorem nor supply any evidence of correctness.

The only non-elementary named external inputs are the exact Bessel
noncoincidence statement and the primary DLMF identities stated with
their applicability and source identifiers in independent §§2 and 7.
No outgoing aperture theorem is borrowed. All physical transfer, full
complement and analytic wall arguments are reproduced internally.

# Complete independent reconstruction begins

# Independent reconstruction of the complete repaired finite-source theorem

Status: INDEPENDENT_PROOF_ATTEMPT_UNVERIFIED. Author: stage11a.
This is an independent reconstruction, not a verifier decision. No
fact_submit is authorized or made. No accepted predecessor is invoked.

The precise main statement is the byte-preserved S.md in this directory
(SHA256 b8de9286264cec4337024b99aa0e3e309dc81956e7cfba2cbc30edbb977b51a4).
CARRYING_STATEMENT.md preserves the complete corrected three-column,
six-port N27 statement. This proof covers both, including the latter's
original-load identities and even correction. It does not assume either
author proof is true. The source packet and prior rejection are preserved
under source/. References to numbered formulas such as F2 refer to the
frozen main statement, not to a previously accepted fact.

The frozen statements retain their original internal P-section references.
Those references resolve to source/P.md (its corrected main block) and
source/N27_P_CORRECTED.md. They are provenance labels, not imported proof
steps. This independent proof instead has the following coverage:
sections 2--5 cover main A--C and exact D1; section 6 proves relative
transfer for both actual geometries; sections 7--10 prove main D2--F;
section 11 proves the additional carrying assertions; section 12 gives G.

## 1. Fixed data, norms, and the two geometries being proved

Fix k>0, the original direction d, and a coefficient-one plane
p_e(x)=exp(ik e·x). Choose a fixed finite l, n=2l+1, and an
area-orthonormal real basis Y_j of V_l. The area of S² is 4pi.
R=z_l/k, L=(z_l+1)/k, where z_l is the first positive zero of j_l.
The main case has exactly n physical mouths at its Fekete points.
In the carrying case l=1, there are exactly six physical mouths
xi_(i,sigma)=sigma e_i, three orthonormal cavity functions
phi_j=c j_1(kr)omega_j, and affine symmetric control B.
These are two specified geometries, not a claim that arbitrary extra
physical ports are obtained by the rectangular algebra in S E.

Vectors have Euclidean norm. Symmetric geometric matrices use Frobenius
norm. The main control space E_l has its L² norm. Every inverse from a
coefficient vector to a coefficient vector uses operator norm. In
dimension n, operator-to-Frobenius conversion costs at most sqrt(n).
A column map is a linear map from Euclidean C^n to its stated full
function space; if its individual column errors are at most e, its
operator error is at most sqrt(n)e. In the carrying case n=3 throughout,
regardless of the six mouths.

For common parts of the proof denote the number of actual mouths by N_p
(N_p=n or N_p=6), and set
a_p=h exp(h beta_p), delta=h²/100, t_h=h³ exp(-mu/h).
All beta parameters lie in a fixed compact real box. Every constant
below is for fixed k,l,N_p, mouth separation, cutoffs and beta box,
unless a displayed formula explicitly supplies a degree bound.

## 2. Complete product map and spectral costs

For M in Sym_n, the Frobenius adjoint of T_l is
T_l^*M=sum_(i,j)M_ij Y_iY_j; both off-diagonal terms occur. Harmonic
decomposition of degree-2l homogeneous polynomials shows that all these
products lie in E_l=V_0+V_2+...+V_(2l).
The addition identity gives the integral kernel
n²P_l(omega·xi)²/(16pi²) for T_l^*T_l. A zonal kernel K acts on V_a
by 2pi int_(-1)^1 K(t)P_a(t)dt, as follows by rotating the evaluation
point to the pole and integrating the azimuthal basis.

The imported exact special-function identity is
(1/2)int_(-1)^1 P_l(t)²P_(2s)(t)dt
=[(l+s)!/(s!²(l-s)!)]² (2s)!²(2l-2s)!/(2l+2s+1)!,
for 0<=s<=l, with zero coefficients in the other degrees.
It is the specialization of DLMF 34.3.5 and 34.3.21 to
j_1=j_2=l, j_3=2s, J=2(l+s), with the triangle/parity conditions
satisfied and every displayed factorial nonnegative.
Sources: https://dlmf.nist.gov/34.3.E5 and
https://dlmf.nist.gov/34.3.E21. No magnetic-index nonvanishing assumption
is involved. These formulas are also determined by the Legendre
three-term recurrence and orthogonality.

It follows that the squared singular values are exactly A1.
All are positive. Since sum_(s=0)^l(4s+1)=(l+1)(2l+1)=dim Sym_n,
T_l maps E_l onto Sym_n. On the full L² space its kernel is E_l^perp.

Here is the quantitative estimate, including the endpoints. Let
C_m=binom(2m,m), C_0=1. For m>=1,
4^m/(2sqrt(m))<=C_m<=4^m/sqrt(3m+1).
Induction uses C_m/C_(m-1)=4-2/m; the lower induction inequality is
m(1-1/(2m))²>=m-1, and the upper one is
(4m²-4m+1)(3m+1)<=4m²(3m-2).
Writing a_(l,s)=C_s² C_(l-s)/[(2(l+s)+1)C_(l+s)], for 0<s<l gives
a_(l,s)>=1/[16s sqrt(l²-s²)]>=1/(8l²).
At s=0 it is 1/(2l+1); at s=l the same binomial bounds give
a_(l,l)>=sqrt(6l+1)/[4l(4l+1)]>=1/(8l²).
Therefore n²a_(l,s)/(4pi)>=1/(8pi). This proves the L² inverse
bound in A2. For an r-fold rotation derivative of a harmonic basis,
the sum of squared evaluations is bounded by
C_r(1+a)^(2r)(2a+1); summing degrees through 2l and applying
Cauchy--Schwarz gives the C^r bound in A2. Rotation fields span the
tangent bundle, so this controls a fixed C^r norm.

For spectral isolation the only imported Bessel noncoincidence result is:
if alpha>=0 is rational and m>=1 is an integer, J_alpha and
J_(alpha+m) have no common positive zero.
Source: G. Negro and D. Oliveira e Silva, Intermittent symmetry breaking
and stability of the sharp Agmon--Hörmander estimate on the sphere,
arXiv:2107.14273v2 (2022), Appendix A, Lemma 8;
https://arxiv.org/html/2107.14273v2#A1.
The appendix defines J by its usual power series and identifies this as
Bourget's theorem, referring to Watson §15.28; it does not prove that
classical theorem. I use this exact external result, not an alleged
new proof in that appendix. Its applicability is immediate after
j_a(z)=sqrt(pi/(2z))J_(a+1/2)(z): distinct integer degrees differ by
a positive integer and the smaller half-integer order is rational and
nonnegative. At a fixed order, a positive zero is simple by uniqueness
for the radial second-order ODE.

Separation into the complete harmonic basis and regular radial
solutions therefore shows that the whole k² kernel of B_R is exactly
the stated n-dimensional space. Compact Dirichlet embedding makes the
remaining eigenvalues discrete and divergent. Consequently Delta_l>0
and J_l<infinity in B1, without deleting any radial or angular mode.
Using the H¹ inner product int(|grad u|²+|u|²), the complementary form
inverse has diagonal ratios (1+lambda)/|lambda-k²|, precisely J_l.

On (0,1), the radial first eigenvalue is that of
-v''+l(l+1)r^(-2)v and equals z_l². Its positive derivative energy
gives z_l²>l(l+1). The sine test supported in (1/2,1) gives
z_l²<=4pi²+4l(l+1).
Testing the degree-(l+1) operator on the degree-l ground state gives
0<z_(l+1,1)²-z_l²<=2z_l²/l when l>=1.
Rescaling to R=z_l/k proves Delta_l<=2k²/l and the lower bound on
J_l in B2. This argument proves no uniform complementary gap.

The radial Wronskian, differentiated with respect to k and integrated
from 0 to R, gives
int_0^R r²j_l(kr)²dr=R³j_(l+1)(z_l)²/2,
j_l'(z_l)=-j_(l+1)(z_l), hence q_l²=2k²/R³.
For cavity functions u,v and velocity V, differentiation of the
pulled-back form is the integral of the divergence of
V(grad u·grad v-k²uv)-(V·grad u)grad v-(V·grad v)grad u.
Its wall flux, where u=v=0, is
-(V·nu)partial_nu u partial_nu v.
For V·nu=Rf this gives -2k²T_l f and inverse norm
a0=sqrt(2pi)/k² from Frobenius to L².

The l=0 case has z_0=pi, one mode, product singular value
1/sqrt(4pi), and the same normalization and complement argument.
Only the 1/l and distinct-point inequalities are omitted.
For the carrying l=1 case there is also an independent elementary
check: the first zero R0 of sin z-z cos z is in (pi,3pi/2);
at that zero j_0,j_2,j_3,j_4 are nonzero by recurrence, and R0²<30
excludes all degrees at least five by radial energy. No extra cavity
mode is concealed by using three moments.

## 3. Port selection and all CB topology

The evaluation vectors Y(xi) span R^n: an annihilating vector would
give an identically zero harmonic with nonzero coefficients. Thus the
determinant maximum in B3 is positive and attained. Replacing row p
by any new evaluation shows that its cardinal harmonic L_p has
supremum at most one, hence L² norm at most sqrt(4pi).
Its coefficient vector is column p of E^(-1). Therefore
||E^(-1)||_op<=||E^(-1)||_F<=sqrt(4pi n).
The addition formula differentiated in a unit tangent direction gives
|D_v L_p|<=sqrt(n l(l+1)).
Since L_p(xi_p)-L_p(xi_q)=1, integration along a shortest geodesic
gives the B3 separation. All constants in subsequent local charts
may depend on that positive separation. The six carrying mouths
already have fixed positive separation.

Use exactly the mollified minimum in the statements. Concavity and
zero mean imply m_delta<=min, while |m_delta-min|<=delta.
Its derivative is a convex combination of the active coordinate
directions; a coordinate separated from the minimum by more than
2delta is inactive. On the shell, the signed cutoff ensures a
channel constraint can be active only near its own positive axis.
In its transition band the transverse squared distance is bounded
below independently of h, making its 1/a_p contribution positive
and large. Distinct axis caps are disjoint for small h.
The inner and outer sphere constraints cannot be active together.
At a sphere-cylinder edge, the sphere normal has an axial component
bounded below and the cylinder normal is transverse. Neither their
convex combinations nor either single active normal vanishes,
including the O(delta) rounding neighborhood. Thus the zero level is
a compact regular smooth hypersurface with a definite material side.

Before rounding, the shell is the product of [0,1] with a sphere
minus N_p disks: disjoint angular changes trivialize the varying cap
radii arcsin(a_p/r). The material is connected. Its boundary is the
double of this punctured sphere and has Euler characteristic
2(2-N_p), hence genus N_p-1 and is connected.
In an edge chart use the two active constraint values as coordinates.
Both min and m_delta increase at unit speed on lines parallel to
(1,1). Their zero graphs meet each such line exactly once and differ
by at most delta. Mapping these intersections with a cutoff to the
identity outside the chart gives the corner-rounding homeomorphism.
The charts are disjoint. The fluid consists of the central cavity,
the positive-width tubes, and the exterior, all connected through
the tubes; this rounding adds only the attached corner collars.
It creates no isolated material or fluid piece.

The main ambient map is x+V_f(x) with the prescribed cutoff, and its
W^(r,infinity) extension norm on finite-dimensional E_l is finite.
The stated coarse K_(l,1) follows from A2 and the radial cutoff
derivatives. For ||DV_f||_infinity<1/2, solving
x=y-V_f(x) by contraction proves global bijectivity; its derivative
is invertible and its smooth inverse follows. The carrying affine
map x+chi(k|x|)Bx has the same property for small Frobenius B.
Both maps move the complete junctions, not just isolated cavity
patches, and both are identity near S_L. All containment, topology,
one-sidedness and own-exterior connectedness survive.
In the carrying case the displayed radial outer wall has
|Q|<=1 and minimum radius at least L+7pi/(16k); it is a legal
embedded sphere with connected interior and exterior. This last
geometric statement says nothing about its trace being zero.

## 4. Full outgoing framework and uniform moment complement

Fix T>L sufficiently large for the collars used in the argument.
On S_T the full outgoing DtN has multipliers
lambda_a=k h_a^(1)'(kT)/h_a^(1)(kT).
The j,y Wronskian gives nonzero denominators and
Im lambda_a=1/[kT²|h_a^(1)(kT)|²]>0.
The finite Hankel formula, or its factorization proved in section 9
below, gives lambda_a=-(a+1)/T+O((a+1)^(-1)).
Consequently Lambda_k-Lambda_0 is compact H^(1/2)->H^(-1/2),
where Lambda_0 has multipliers -(a+1)/T.

The reference form
Q(u)=int|grad u|²-<Lambda_0 Tr u,Tr u>
controls H¹(B_T): failure would give, by compact L² convergence,
a nonzero constant limit with zero outer trace. The mass term and
DtN difference are compact. Restrictions to closed zero-extension
subspaces are therefore Fredholm of index zero.
A homogeneous zero-wall outgoing solution in a connected fluid
has zero imaginary flux, so each positive outgoing spherical term
is zero; the entire exterior solution is zero by analyticity.
One can obtain the latter locally by making exp(kt)u(x) harmonic
in one higher dimension. This proves uniqueness and, by Fredholm,
existence at fixed geometry. No outgoing angular tail is removed.

The unperturbed limiting space is
V_0=H¹_0(B_R) direct-sum H¹_(S_L=0)(B_T minus closure(B_L)),
with zero extensions. It lies in every V_h.
Every H¹-bounded sequence in V_h, h->0, has a weak limit in V_0,
because compact shell subsets away from the finitely many axes
eventually lie in material. The axes have zero volume; global H¹
membership supplies the zero traces on both limiting spheres.
Moments pass to the limit. On W_0 the cavity part has the full
complementary inverse of section 2 and the exterior part has the
filled-ball outgoing inverse. A null vector in the cavity moment
complement is orthogonal to every test; the excluded tests phi_j
give zero by their eigenfunction equation, so no restricted
null vector remains.

If the W_h inverses were unbounded along h->0, choose unit H¹
approximate null vectors with dual residual tending to zero.
Test against every fixed member of W_0 to identify the weak limit
as zero. Compact mass and outgoing perturbations then vanish;
testing the residual against the conjugate vector contradicts
the positive reference form. The argument works along arbitrary
beta sequences in the compact box. It supplies a fixed-l inverse
bound M_l and a positive threshold, without a quantified degree
dependence. Real control in a fixed sufficiently small ball, and
its complexification, preserve this inverse by a norm-small
Neumann series for the pulled-back coefficients. All complementary
cavity, tube and radiation modes remain in this inverse.

## 5. Actual Schur map, exact real root, and original forcing

Let phi_j be extended by zero and solve w_j-phi_j in W_h using the
full bilinear form. Each opening on S_R has area O(h²/k²).
The fixed-sphere trace H¹->H^(1/2)->L⁴ and Holder give
|B_0(phi_c,t)|<=A_l h^(3/2)||c||_2||t||_(H¹),
where one may take
A_l=C_trace(R,T)|q_l|sqrt(n/(4pi))(C n/k²)^(3/4).
Here C_trace is the fixed H¹-to-L⁴ sphere trace norm and C is an
opening-area bound uniform on the fixed beta box. The carrying case
uses its six caps and three fixed normal derivatives in the same
Holder estimate.
Thus ||w-phi||_(C^n->H¹)<=M_l A_l h^(3/2).
The Schur matrix is the residual paired with this correction,
so its operator norm is at most M_l A_l²h³ and its Frobenius
norm at most sqrt(n)M_l A_l²h³.

Because every derivative of a lift has zero moments and is
orthogonal to the lifts for the bilinear form,
DZ[f']_ij=DB_f[f'](w_i,w_j).
The coefficient derivatives and the full inverse are bounded.
Replacing both lifts by their cavity functions costs
O_l(h^(3/2)) in operator norm, and an additional sqrt(n) for
Frobenius norm. Section 2 identifies the remaining derivative
as -2k²T_l. Differentiating again gives the claimed Hessian
bound in the bilinear L²-times-L²-to-Frobenius norm.
No coefficient-matrix inverse norm is used in this geometric
derivative calculation.

Write F_h(f)=Re Z(h,f) and L_h=DF_h(0).
First make ||L_h+2k²T_l||<1/(4a0). Then
||L_h^(-1)||_(F->L²)<=4a0/3.
The equation
f=L_h^(-1)[M-F_h(0)-R_h(f)]
is a contraction on a fixed multiple of the radius-h³ ball
when ||M||_F<=C0 h³: R_h has size C_l||f||² and derivative
size C_l||f||. Reducing h makes the variation of the derivative
over this ball smaller than 1/(4a0). The total deviation from
-2k²T_l is then below 1/(2a0), yielding inverse bound 2a0
along the solution path for every target segment. This proves
the exact root and the precise Lipschitz constant in C2.
In particular t_h²A is admissible for any fixed finite A since
t_h²||A||_F=o(h³). A bound on ||A||_op pays sqrt(n) first.

For affine carrying control H, the velocity is Hx on the inner
sphere. Its fourth spherical moment gives
L(H)=-(2k²/5)(2H+tr(H)I).
The trace and traceless subspaces are Frobenius-orthogonal, with
multipliers -2k² and -4k²/5. Therefore its inverse norm is
5/(4k²). The same contraction gives all stated carrying roots
B_h(M), their Lipschitz dependence, and uniform second derivatives.
This is a six-dimensional geometric map, not a three-by-three
coefficient inverse.

For every t in V_h, subtract sum_j ell_j(t)phi_j to obtain a
member of W_h. Bilinear symmetry gives
B_f(w_i,t)=sum_j Z_ij ell_j(t).
In physical coordinates this is precisely
-(Delta+k²)w_i^phys=sum_j Z_ij rho_j,
rho_j=(phi_j/J_f) composed with T_f^(-1).
The Jacobian is essential. The lifts are actual volume-forced
outgoing functions, not homogeneous total fields.

The complementary field v solves the exact original load on W_h.
The filled-ball coefficient-one field V_e, zero-extended inside
B_L, lies in W_0. Its equation has only the exterior-cap residual
-int_(S_L)partial_nu V_e t. This is O_l(h^(3/2)) in the full dual
norm by the same L⁴ estimate, uniformly in e.
Thus ||v-V_e||_(H¹)<=C_l h^(3/2).
For any exterior collar the difference is homogeneous and outgoing,
so fixed-domain interior estimates and the full outgoing sphere
map give all asserted Sobolev and C^m far-field estimates.

The total field decomposes as w alpha+v and satisfies Z alpha=b_h.
The Wronskian with p_e on S_T, outside all volume forcing, is
L_e(w_j)=4pi f_(h,j)(-e). This fixes the full physical load and
the FF4 normalization. Testing the lift equations against
conjugate lifts and polarizing flux gives
(Z-Z*)/(2i)=-k F_h^*F_h.
Since Z^T=Z, its Hermitian imaginary part has real symmetric
entries. Thus the full Gram is real symmetric and
Z=Re Z-ikG_h. Every cross term is retained.
If Z alpha=0, the combination w alpha is homogeneous in the
entire own fluid, hence zero by outgoing uniqueness; its moments
then give alpha=0. This proves actual finite-h invertibility.


## 6. Relative aperture transfer, reconstructed on the actual domains

Work in z=kx, so the tube equation has mass one. For either of the
two specified geometries choose a fixed M>4 and cut each cylinder at
distance Mh from its inner and outer pole. For small h the two cuts
and fixed scaled neighborhoods lie in the exact cylindrical region.
The common between-cut length is ell=1-2Mh. The reference cross
sections are disks of radius a_p. The ambient perturbation is identity
in the entire receiving region, including every outer stub and lip.

### 6.1 Receiving coercivity is a statement about solutions

Let X_h^out be the part between the outer cut disks and S_T, with all
outer junctions, exterior port interactions and the full outgoing DtN.
For any admissible cut traces let u be the homogeneous outgoing
zero-side-wall solution there. We claim
Re a_out(u,u)>=c||u||_(H¹(X_h^out))² uniformly for small h.

Here is why no arbitrary-exterior coercivity is being smuggled in.
Reflect u across each cut into a length-h cylindrical strip and taper
it to zero over a further strip. On every disk transverse Poincare
bounds the squared cutoff-gradient contribution h^(-2)int|u|² by
C int|grad u|². The disjoint strips and zero material extension give
an H¹ extension to one fixed ball, with norm at most C_M||u||_(H¹).
The same construction bounds its gradient by the original gradient.
Thus gradient plus the outer-sphere trace controls its H¹ norm
uniformly, using the fixed-ball Poincare/trace argument.

If the asserted solution estimate failed, normalize a sequence to
unit H¹ norm. Extract a weak limit of these extensions. Its support
is outside the limiting filled ball and its inner trace is zero.
For fixed tests away from the finitely many limiting mouth points
the homogeneous equations and exact outgoing condition pass to
the limit. Such tests are dense in the full zero-wall energy space:
a cutoff removing radius-r balls about those points has
int|grad cutoff|²=O(r); apply it first to smooth bounded tests
and then use energy approximation. The limit is therefore a
homogeneous outgoing filled-ball solution, so it is zero.
Ambient compactness makes the mass term vanish; compactness of
Lambda_k-Lambda_0 makes that term vanish as well. But the gradient
plus negative Laplace-DtN form remains bounded below on the unit
sequence. This contradiction proves the claim. It works uniformly
along every beta sequence in the compact box. No port-decoupling
assumption was used.

### 6.2 A true exponential estimate in a complex control ball

Use the complexified control space with its L² norm in the main
case and Frobenius norm in the affine case. Pullback coefficients
J and A are holomorphic functions of these finitely many parameters;
the moment complement remains the same fixed space. Its inverse
is holomorphic by a norm-convergent Neumann series. For parameters
of norm at most c_l h² the coefficients are I+O_l(h²), and
||w_j-phi_j||_(H¹)<=C_l(h^(3/2)+h²)<=C_l h^(3/2).

At an inlet cut phi_j=0. Rescale a neighboring cylindrical strip
by h and the function by h^(-1). The scaled energy is bounded.
The zero side trace and transverse Poincare bound its L² norm.
On a smaller fixed strip, difference-quotient elliptic estimates
for the uniformly smooth coefficients, and Dirichlet estimates
on the fixed smooth circular side wall, give bounded H² norm.
Consequently the physical inlet flux pairing has modulus at most
C_{l,M} h³. This is a bound for the full trace and conormal;
no first-mode restriction is made.

Set b_h=mu/h-C_* with C_* larger than
mu max_(p,beta)beta_p plus a fixed positive margin. Put the weight
exp(b_h s) on each between-cut tube, s=0 at its inlet, and the
constant exp(b_h ell) on the receiver. The weights match at every
outlet. Test the homogeneous equation on tubes and receiver by
weight² times the conjugate field. Fluxes at all internal cuts
cancel. Writing v=weight w, the identity-coefficient real tube
energy is int(|grad v|²-(1+b_h²)|v|²).
The complex metric changes its real part by at most
C_l h² int(|grad v|²+(1+b_h²)|v|²).
Transverse Poincare therefore leaves
(1-C_lh²)mu²/a_p²-(1+C_lh²)(1+b_h²)>=c_l/h>0.
Indeed mu/a_p=mu/h-mu beta_p+O(h); the metric loss is only O_l(1),
whereas choosing C_* gives a strictly positive 1/h term.
One can retain a nonnegative axial gradient term and absorb the
remaining perturbation in this transverse margin.

The receiver is unperturbed and contributes at least
c exp(2b_h ell)||w||_(H¹(receiver))² by 6.1. The only boundary input
is the inlet flux of size C h³. Hence, throughout this complex ball,
||w_j||_(H¹(receiver))<=C_{l,M}h^(3/2)exp(-mu/h).
The finite factor exp(C_*+2Mmu+O(h)) is absorbed in C_{l,M};
there is no remaining exp(epsilon/h) loss.

Apply the receiver extension and the fixed S_L trace estimate.
The aperture area is O_l(h²/k²), so Holder with the L⁴ trace gives
||Tr_(S_L)w_j||_1<=C_l h³exp(-mu/h)=C_l t_h.
The exterior Poisson map is bounded from these L¹ traces into
every separated complete H^m collar and C^m far-field space:
its complete spherical series has geometric decay on collars
and factorial decay in the far field. Thus all those column
norms are at most C_l t_h on the same complex control ball.
The exponential bound is obtained before taking either cell limit.

### 6.3 The full entrance and exit cells

Let X=H^(1/2)_(00)(D), the trace space for zero extension of disk
data to the plane. Write D0=sqrt(-Delta_D) using the complete
Dirichlet disk eigenbasis and Lambda for the positive half-space
Dirichlet energy form. Their sum is coercive on X.
Both 1 and psi_1 are continuous functionals there, so
f_in=(D0+Lambda)^(-1)1 and
f_out=(D0+Lambda)^(-1)(2mu psi_1) exist uniquely and are real.

In the entrance cell (half-space s<0 joined to a disk tube s>0),
a field with behavior -s on the half-space side has disk derivative
-1+Lambda f, while its decaying tube extension has derivative -D0 f.
Matching gives the f_in equation. Equivalently the finite-energy
correction has positive disk source 1. Testing its negative part
in the joined-domain energy makes it nonnegative; the nonzero
source and interior maximum principle give positivity in the
connected cell. In particular A_in=<f_in,psi_1>>0.

In the exit cell (tube s<0 joined to half-space s>0), prescribe
the growing incident tube mode exp(-mu s)psi_1. The derivative
from the tube at its mouth is D0 f-2mu psi_1, and the half-space
derivative is -Lambda f. This gives f_out. Self-adjointness yields
M_out=<1,f_out>=2mu A_in, and eta=A_in M_out=2mu A_in².
Thus the complete transverse and planar operators determine
one fixed nonzero coefficient. No scalar truncation defines it.

At an inner mouth xi_p write Q_jp=partial_nu phi_j(Rxi_p).
It is q_lY_j(xi_p) in the main case and q sigma delta_ij
in the six-port case. At zero geometric control, blow up that
pole by a_p in dimensionless coordinates and divide the field
by h. The ambient zero extension of w_j-phi_j has energy O(h³);
a fixed extension across S_T and cutoff preserves that estimate.
The scaled correction is therefore bounded in D^(1,2)(R³)
and L^6(R³).

On every fixed scaled compact set, the spherical graph differs
from the tangent plane by O(h) in C¹ and the rounding width is
O(h). Compact subsets of the limiting material are eventually
material. Weak limits of the zero extensions have zero trace on
the limiting Lipschitz entrance wall. Compactly supported smooth
tests in the limiting open cell are admissible on the actual
domains for small h; their closure in the zero-wall energy space
gives the weak cell equation. Its mass coefficient is O(h²).
The actual volume source also disappears: Z=O(h³), the cavity
functions have first-order zeros at the pole, and the rescaled
equation multiplies its physical right side by h.

The scaled cavity part tends locally to
(Q_jp/k) min(s,0). Hence the limiting total field is the harmonic
entrance solution with this slope and a finite-energy correction.
Uniqueness follows by subtracting two limits and testing the
resulting zero-wall finite-energy harmonic difference against
large cutoffs of itself; the D^(1,2) and L^6 bounds control the
cutoff errors. The limit is
-(Q_jp/k) Phi_in.
On each fixed positive cylindrical slice, fixed-strip elliptic
estimates make the trace convergence strong in L² and bounded
in the complete energy trace norm. In particular its first
decaying-mode amplitude, measured from the inner pole and divided
by h, tends to -(Q_jp/k)A_in. If Q_jp=0 the limit is zero;
nothing is divided by this possibly vanishing number.

### 6.4 All-mode transport and normalization at the actual outer mouth

At zero control the exact cylindrical equation separates in the
complete disk basis. With s measured from the inner pole,
u_n(s)=A_(n,h)exp(-kappa_n s)
       +C_(n,h)exp(kappa_n(s-1)),
kappa_n=sqrt(lambda_n/a_p²-1).
The two end traces determine these coefficients through the
two-end DtN with diagonal kappa_n coth(kappa_n ell) and
off-diagonal -kappa_n csch(kappa_n ell).

For precision about the infinite tail, identify the energy trace
space with sequences weighted by kappa_n. The operator from one
end trace to the opposite conormal has diagonal
kappa_n csch(kappa_n ell); between the energy space and its dual
the weights cancel the kappa_n factor. Away from the first disk
eigenspace the normalized bound is at most a polynomial in 1/h
times exp[-(sqrt(lambda_2)-mu)(1-2Mh)/a_p].
This tends to zero. Bounds at the inlet come from 6.3 and at the
outlet from 6.2; solving the two-end equations also shows that
the reflected contribution at the inlet is exponentially o(h).
Thus the entrance limit determines A_(1,h)/h, and all incoming
higher modes vanish after the first-mode exponential normalization.
The reflected modes remain present at the exit.

Blow up the outer pole and divide the receiving field by
h exp(-mu/h). The energy scaling is exactly
h^(-3)exp(2mu/h) times the physical energy, so 6.2 bounds the
scaled receiver energy, not merely its unnormalized version.
Extend across its cut by the controlled reflection and use the
outgoing extension to a fixed larger sphere followed by a cutoff.
This gives a bounded scaled D^(1,2) family. The outer cutoff and
the other finitely many mouths escape to infinity. Weak lower
semicontinuity gives a finite-energy half-space limit. It cannot
contain a nonzero zero-trace finite-energy harmonic half-space
addition generated by those remote mouths.

For every fixed negative scaled tube slice the modal formula is
valid for small h. Its sole incoming growing coefficient tends to
-(Q_jp/k)A_in exp(mu beta_p), because
kappa_1=mu/h-mu beta_p+O(h).
The reflected component has finite energy on the half-cylinder:
its energy is controlled by the complete trace sequence at a
fixed slice and the decaying exponential series. After subtraction
of the prescribed growing mode, the limiting exit problem is
therefore precisely the one in 6.3. Its unique solution is
-(Q_jp/k)A_in exp(mu beta_p) Phi_out.
For uniqueness, the difference has neither growing modes nor
nonzero wall trace; its half-space and tube energies are finite,
and the cutoff energy identity forces it to vanish.

It remains to justify that a complete aperture mass, not a
pointwise value, has been determined. The scaled extensions are
bounded in H¹ on fixed boxes across the mouth. Compactness of
the H¹ trace into L² on the limiting planar disk supplies strong
trace convergence. Replacing that disk by the actual C¹-small
spherical graph changes the L² trace by a quantity tending to
zero: the normal displacement estimate follows by integrating
the normal derivative and Cauchy--Schwarz, with uniform local
H¹ bound. Outside the limiting disk the rounded rim has area
tending to zero and the uniform L⁴ trace controls its integral.
The physical surface measure contributes a_p²/k², and a_p/h->1.
Consequently
t_h^(-1)int_(aperture p)Tr_(S_L)w_j dS
  ->-(eta/k³)Q_jp exp(mu beta_p).
Together with the total-variation bound from 6.2 this is the
entire aperture interface for both specified geometries.

This proof applies to arbitrary sequences of beta in the compact
box. Passing to a convergent beta subsequence and using uniqueness
of both cell limits proves uniformity. It supplies no quantitative
rate uniform in l, the number of mouths, or their separation.

### 6.5 Transport to the same real Schur root

For each fixed h the collar, far-field and S_L L¹ trace maps are
Banach-valued holomorphic in the finite control coordinates, with
norm at most C_l t_h on the complex radius-c_l h² ball.
Use an orthonormal control basis. Coordinate disks of radius
c_l h²/2 lie in that ball when the base point is in its half-ball.
Cauchy's formula bounds each partial derivative by
2C_l t_h/(c_l h²). Combining d_l=(l+1)(2l+1) main coordinates
costs sqrt(d_l), and combining the six affine coordinates costs
sqrt(6). Thus the control derivative is O_l(t_h/h²) in the
specified induced operator norm, including the full aperture L¹ norm.

The exact real Schur root has size O_l(h³), so integrating this
derivative along its real segment changes the aperture traces and
full exterior columns by O_l(h t_h). The limiting masses just
proved therefore hold at the actual root f_h(t_h²A) or B_h(t_h²A).
One may also separate the zero root and the subsequent O(t_h²)
target change by the Lipschitz root estimate. Its ordinary bounded
column derivative produces O(t_h²) change, which is O(t_h) after
normalization. Neither argument multiplies a merely algebraic
absolute error by an exponential inverse.

Since T is identity near S_L, the aperture locations and supports
there are unchanged by this tuning. This completes the relative
transfer for the actual tuned geometry. The full column limit is
the Poisson extension of the limiting atomic measure, with masses
-(eta/k³)Q_jp exp(mu beta_p). It is exactly D2 in the main case and
exactly the signed six-kernel columns in CARRYING_STATEMENT.md.

## 7. Radiation rank and the full physical source classification

For a source point Lxi the ordinary far-field kernel is
P_(Lxi)^infinity(theta)
=(kL²)^(-1)sum_(a,m)[(-i)^(a+1)/h_a^(1)(kL)]
                         Y_(a,m)(theta)Y_(a,m)(xi).
The complete kernel Gram is real because its addition kernels
are real and its degree multipliers are squared moduli.

In the main square case W=diag(exp(mu beta_p)) is n by n,
E_pj=Y_j(xi_p), and the port map is the real invertible matrix
R0=gamma_l W E. The degree-l block of the full far-field column
map is
gamma_l(-i)^(l+1) E^T W E/[kL²h_l^(1)(kL)].
The Fekete estimate gives
sigma_min(E^TWE)>=w_min/(4pi n).
Retaining this positive block as a lower bound on F^*F proves
the first D4 inequality. All other degrees add a positive matrix.

For real z>0 the full finite identity
|h_l^(1)(z)|²=z^(-2)sum_(a=0)^l
 binom(2a,a)4^(-a)(l+a)!/(l-a)! z^(-2a)
is DLMF 10.49.17--18, with h=j+iy.
Source: https://dlmf.nist.gov/10.49.E17 and
https://dlmf.nist.gov/10.49.E18.
It is a real-argument sum of squares, not a complex modulus identity.
If z²>=l(l+1), each factorial ratio equals
product_(r=1)^a[l(l+1)-r(r-1)]<=z^(2a).
Hence |h_l^(1)(z)|²<=(l+1)/z².
With z=kL=z_l+1, q_l²=2k^5/z_l³ and
gamma_l²=2eta²/(k z_l³), substitution gives the middle D4 bound.
The radius bound in section 2, and n=2l+1, give its
c_cell w_min² k(l+1)^(-8) consequence. This is a bound on the
normalized complete Gram, not on M_l or the aperture threshold.

In the carrying case, zero far field of a combination implies
zero exterior field by the full outgoing expansion. Its
distributional Dirichlet trace is a combination of Dirac masses
at six distinct points. These distributions are independent;
their positive weights and the three signed coordinate columns
force the coefficient vector to vanish. Thus its full G is
positive without borrowing the square-case estimate D4.

For any positive real G and real symmetric A,
|z*(A-ikG)z|>=k z*Gz>=k lambda_min(G)||z||_2².
Cauchy--Schwarz yields
||(A-ikG)^(-1)||_op<=1/[k lambda_min(G)].
The Frobenius bound has the additional sqrt(n), with n=3 in the
carrying case. At A=0 the exact Frobenius value is
k^(-1)(sum_j lambda_j(G)^(-2))^(1/2), confirming the necessity
of the correction to the rejected packet.

Let c=x+iy, b=u+iv. The coefficient equation is equivalent to
AX=Y with X=[x,y], Y=[u-kGy,v+kGx].
A real symmetric A implies ker X subset ker Y and X^TY symmetric.
Conversely the kernel inclusion makes Xv->Yv a well-defined
linear map on span(X). The symmetry condition makes its
compression symmetric; its orthogonal off-diagonal block can
be filled with its transpose and the remaining diagonal block
chosen symmetric. This constructs A.

When X has rank two, Q=X(X^TX)^(-1/2) and
R=Y(X^TX)^(-1/2) give
A=RQ^T+QR^T-Q(Q^TR)Q^T.
Here Q^TQ=I and Q^TR is symmetric. Multiplication verifies
AX=Y, and its operator norm is at most 3||Y||_op/sigma_min X.
The Frobenius cost is at most sqrt(n) times this.
The one off-diagonal symmetry equation is
Im(c*b)+k c*Gc=0.
If rank X=1, write c=exp(i theta)z with real nonzero z.
The necessary and sufficient imaginary equation is
Im(exp(-i theta)b)=-kGz. The remaining real equation Az=r is
solved by
A=(rz^T+zr^T)/||z||²-(z·r)zz^T/||z||⁴.
For c=0 the condition is b=0. These cover all ranks.

Completing the square gives E7. The scalar optical equation
alone is insufficient for a rank-one vector: at k=1, G=I,
c=e_1 and b=-i e_1+i e_2 it holds but the full vector condition
fails. This is an algebraic countertest, not a new physical pair.
For fixed columns the attainable class is proper; it does not
imply a nondensity theorem as l, the domains and columns vary.

Real congruence by R0 maps the square physical equation to
(R0^(-T) A R0^(-1)-ikK)z_port=b_port.
Thus there is no extra linear restriction in square port
coordinates, but the same passive restrictions remain.
For the separately defined m>n formal columns,
R_m=gamma_l diag(v_p)(Y_j(zeta_p))_(p=1..m,j=1..n)
and z^(m)=R_m c. Its complex range dimension is rank E^(m)<=n<m.
There is no inverse congruence and no claim that m ports have
been physically implemented or inherit D4.


## 8. Actual normalized coefficients and response errors

Define Gtilde_h=t_h^(-2)G_h and btilde_h=t_h^(-1)b_h.
The aperture theorem and complete far-field kernel give
Ftilde_h=t_h^(-1)F_h -> F in every fixed C^m far-field norm.
In induced Euclidean-to-L² norm,
||Gtilde_h-G||_op
 <=(||Ftilde_h||_op+||F||_op)||Ftilde_h-F||_op.
For the load, the Euclidean norm of the evaluation row is the
norm of its scalar functional, so
||btilde_h-b||_2
 <=4pi||Ftilde_h-F||_(C^n->C^0).
If one starts with separate column estimates, sqrt(n) is paid
before using these inequalities. A Frobenius Gram bound requires
another sqrt(n); the coefficient estimate needs only operator norm.

At the actual root Re Z=t_h²A, the exact equation is
(A-ikGtilde_h)(t_h alpha_h)=btilde_h.
Choose A once for a compatible c. Put g=lambda_min G>0.
Once eta_G=||Gtilde_h-G||_op<=g/2, the actual inverse has
operator norm at most 2/(kg). Subtraction of the limiting
equation gives exactly
||t_h alpha_h-c||_2
 <=2/(kg)[||btilde_h-b||_2+k eta_G||c||_2]=e_c(h).
This is the first estimate F13, and also the corrected carrying
coefficient estimate.

For any of the complete exterior Banach targets below, write
Htilde_h=t_h^(-1)w^phys. The exact error identity is bounded by
||v_h-V_e||+
||Htilde_h-H|| ||c||_2+
||Htilde_h|| ||t_h alpha_h-c||_2.
Thus only bounded normalized coefficients multiply relative
column errors. This identity proves the source limit when the
column and background estimates in the target have been supplied.
It gives no exact prescription of unnormalized finite-h coefficients.

## 9. Complete complex kernel, singularities, and propagation

Use exactly the fixed data of F2:
I=[r_-,r_+], a_*=r_--delta_+>L,
max(tau,sigma_+)+epsilon<log(a_*/L),
and the strictly smaller positive delta_-,sigma_-.
Let D_+=D_(I,delta_+) and Q_+=Q_(sigma_+).

For clarity, an explicit bound for every Hankel degree follows
from its finite elementary expression. Write
h_a^(1)(w)=-i(2a-1)!!w^(-a-1)B_a(w),
B_a(w)=exp(iw)sum_(m=0)^a(-iw)^m b_(a,m)/m!,
b_(a,m)=product_(q=0)^(m-1)2(a-q)/(2a-q).
For a=0 use B_0=exp(iw) and (-1)!!=1.
This expression follows by factoring the highest inverse power
out of the finite spherical Hankel formula; equivalently it
satisfies the three-term spherical recurrence and the two
elementary initial functions.

For a>=1, all factors in b lie in [0,1], and
0<=1-b_(a,m)<=sum_(q=0)^(m-1)q/(2a-q)
                    <=m(m-1)/(2a).
On |w|<=W, comparison with exp(-iw), including the omitted
m>a tail bounded by a^(-1)sum_m mW^m/m!, gives
sup|B_a(w)-1|<=C(W)/a,
C(W)=exp(2W)(W²/2+W) being sufficient.
This is uniform on a complex disk. Applying Cauchy to this
difference on a slightly larger disk also controls derivatives.
It justifies the full DtN compact perturbation used in section 4.

For each real b>0 all denominators h_a^(1)(kb) are nonzero by
the Wronskian. For sufficiently large a the preceding bound
makes B_a(kb) bounded away from zero and B_a(kz) bounded on
the closed D_+. Every remaining degree is a finite rational-
exponential function with no pole in D_+ because z stays away
from zero. Taking the maximum of those finitely many suprema
and the large-degree bound yields
M_a(b)=sup_(z in D_+)|h_a^(1)(kz)/h_a^(1)(kb)|
 <=C_rad(k,b,I,delta_+)(b/a_*)^(a+1)
for every a>=0. Thus low outgoing degrees are explicitly paid.
Cauchy on disks inside D_+ gives
sup_I|partial_r^q ratio|<=q!delta_+^(-q)M_a(b);
on the smaller radial tube the denominator is instead
(delta_+-delta_-)^q.

For omega in the complex quadric write t=asinh|Im omega|.
The bilinear equation omega·omega=1 gives
|Re omega|=cosh t and Re omega perpendicular to Im omega.
Polynomial continuation of the addition formula gives
sum_m|Y_(a,m)(omega)|²
 =(2a+1)P_a(cosh(2t))/(4pi)
 <=(2a+1)exp(2at)/(4pi).
The last inequality can be verified from
P_a(cosh v)=(2pi)^(-1)int_0^(2pi)
                   (cosh v+sinh v cos theta)^a dtheta.
Its generating series integrates to
(1-2q cosh v+q²)^(-1/2), which identifies the polynomial.
This proves the needed complex angular estimate for every degree.

At a real source xi the sums of squared evaluations and
spherical gradients are respectively
(2a+1)/(4pi), a(a+1)(2a+1)/(4pi).
The second is rotation invariant, and its integral is the
eigenvalue times the L² norm of the complete basis.
Cauchy--Schwarz and the physical source derivative factor 1/L
therefore give the constants K_+, K'_+ in F5 exactly.
Their series converge: the terms have a polynomial factor
times exp[-(log(a_*/L)-sigma_+)a].
The strict F2 margin pays this exponential gap, including the
first source derivative. Locally all further observation
derivatives follow by Cauchy on smaller tubes.

Consequently F4 defines a bounded jointly holomorphic full
kernel on D_+ times Q_+, with its physical source-tangential
derivative bounded by K'_+. Integration against any finite
complex measure gives a bounded map of norm at most K_+.
All modes are retained. On the real exterior it is the usual
outgoing Poisson solution by its harmonic coefficients and
uniqueness, so it is the continuation of the actual kernel.

There is also a single physical complex domain. For x=z omega
in this product, x·x=z² with Re z>0. Such a square never lies
on the nonpositive real axis. The principal square root r(x)
equals z and omega=x/r(x), giving a holomorphic inverse of
the product map. Hence the physical image Omega in F3 is
one domain, without independently chosen incompatible germs.

The distance to a real source is equally controlled. If
u=omega·xi, then u lies in the filled ellipse with semiaxes
cosh t and sinh t. The roots lambda,lambda^(-1) of
lambda²-2u lambda+1=0 have moduli between exp(-t) and exp(t).
Indeed a root of modulus R>exp(t) would express u on an
ellipse with both semiaxes strictly larger; it lies outside
the filled allowed ellipse. At t=0 the interval case has
unit-modulus roots. For |q|exp(sigma_+)<1, set
LogD²=-sum_(m>=1)q^m(lambda^m+lambda^(-m))/m.
The parentheses are polynomials in u, as follows from their
second-order recurrence, and are bounded by 2exp(m sigma_+).
The series converges on the entire required range. Its
exponential is 1-2qu+q², and
D=exp(LogD²/2) is nonzero and equals 1 at q=0.
F2 ensures the strict inequality for q=L/z uniformly.
Thus zD(L/z,omega·xi) is a single nonvanishing distance
branch, agreeing with the positive real distance.
The Poisson kernel is defined by its full convergent series;
neither hidden numerator singularities nor extra branch
choices are being excluded by declaration.

The coefficient space F1 is the weighted l1 sum of complete
finite-dimensional l2 spaces and is Banach. The radial space
F6 is the weighted l1 sum of C^j(I;C^(2a+1)), with every
derivative from 0 through j included, so it too is Banach.
The measure-to-coefficient estimate is
||u_a(r)||_2<=L^(-2)||nu||_TV
 |h_a^(1)(kr)/h_a^(1)(kL)|sqrt((2a+1)/(4pi)).
Summing its derivative versions gives exactly K_j in F7;
physical source differentiation gives K'_j. The strict gap
log(a_*/L)-tau pays all fixed polynomial weights and all
finitely many derivatives. No uniformity in j is claimed.
For any rho>L and tau<log(rho/L), choose I short around rho
and then small delta_+,sigma_+,epsilon to obtain all of F1's
claimed single-sphere range.

For the continuation F8, degreewise evaluation gives the
operator constant
sup_a M_a(rho)exp(sigma_+a)sqrt((2a+1)/(4pi))
                  exp(-tau_0a)(1+a)^(-s_0).
It is finite under F9, since the inward radial ratio can
spend at most max(0,log(rho/a_*)) of exponential width.
The remaining epsilon_0 margin pays the polynomial factor.
The full series is holomorphic and agrees with the outgoing
solution on a real exterior overlap, hence supplies its
continuation. Radial Cauchy estimates on D_- cost
j!/(delta_+-delta_-)^j. This is not a bounded continuation
assertion for arbitrary smooth data.

## 10. Transport of actual errors into the complete wall space

At the same real tuned root let
nu_(h,j)=t_h^(-1)Tr_(S_L)w_j^phys dS.
Section 6 proves a common total-variation bound, convergence
of the mass on each actual aperture, and support within
geodesic distance d_h<=C_l h/k of the corresponding center.
Those are separate facts about a measure; convergence to
Dirac in total variation is not asserted.

For each column the exact Poisson representation and a
short real source-sphere geodesic give
||Htilde_(h,j)-H_j||_(X_+)
 <=K_+ epsilon_mass(h)+d_h K'_+ M_TV.
The first term compares the full aperture masses, and the
second compares the kernels on the aperture; neither is a
norm of the measure difference to a Dirac mass.
Combining the n columns costs sqrt(n), exactly F12.
Using K_j,K'_j instead gives the full radial-derivative
target estimate. This establishes positive-h complex
column errors, rather than only analytic regularity of
the limiting columns.

The complementary difference q_h=v_h-V_e is homogeneous
and outgoing for r>L with ambient H¹ norm O_l(h^(3/2)).
Choose the fixed b specified after F12:
L<b<a_*exp[-max(tau,sigma_+)-epsilon/2].
F2 makes this interval nonempty. A fixed-sphere trace bound
gives ||q_h(b omega)||_(L²(domega))<=C_trace C_l h^(3/2).
The full outgoing expansion and Cauchy--Schwarz over every
degree and magnetic index bound its X_+ norm by that
quantity times
[sum_a M_a(b)²(2a+1)exp(2sigma_+a)/(4pi)]^(1/2).
This series is finite since b exp(sigma_+)<a_*.
For F6 the corresponding multiplier is
[sum_a exp(2tau a)(1+a)^(2s)
 (sum_(q=0)^j sup_I|partial_r^q
     [h_a^(1)(kr)/h_a^(1)(kb)]|)²]^(1/2).
Here no angular evaluation factor is needed, because the
target already uses coefficient-vector l2 norms.
This proves the specified C_bg h^(3/2) estimates, with all
low and high background modes retained.

The background itself is V_e=p_e-P_L[p_e|S_L].
The plane is entire and bounded on the fixed tube.
Its F6 membership follows by expanding
sum_(v>=0)(ikr)^v(e·omega)^v/v!: its degree-a projection
vanishes for a>v and each projection has L² norm at most
sqrt(4pi). After q radial derivatives, the remaining
factorial (v-q)! dominates the sum of all weights for a<=v,
bounded by (v+1)^(s+1)exp(tau v).
The Poisson term has already been treated. Thus the actual
full field, including the original incident plane, belongs
to the declared spaces.

Now take the complete finite wall atlas in F10.
Its closed larger chart images lie in the smaller common
radial/angular tube, so the one inverse r,omega is valid
on every chart. Composition of u in X_+ with a chart
is holomorphic on D²_(R_nu), bounded by ||u||_(X_+),
and equal on every complex overlap.
Restriction to D²_(r_nu) therefore has norm at most one.

For completeness, H^infinity on any of these polydiscs
is Banach by uniform convergence and local holomorphic
convergence. Their finite product is Banach. Each equality
at an overlap is the kernel of a continuous difference
of point evaluations. The intersection of all these
kernels is closed. This proves completeness of
A_(Sigma,atlas), even if there are infinitely many overlap
conditions. The smaller real patches cover the entire
wall. A holomorphic function vanishing on a real open
patch of its two chart variables vanishes identically,
by applying one-variable uniqueness successively;
hence the complex chart data are uniquely determined
by the whole real trace. Cauchy on each larger polydisc
gives the mixed derivative bound F11 with
alpha!/(R_nu-r_nu)^(|alpha|).

Every fixed compact analytic wall outside B_L has such an
atlas, with wall-dependent widths. Enclose its radii in
the interior of I and choose sufficiently small positive
tube widths for F2. At every real point, a real analytic
parametrization has a holomorphic extension. An invertible
two-coordinate derivative minor yields a locally injective
holomorphic coordinate projection and thus an embedding.
A sufficiently small closed polydisc has image inside
the smaller common tube by continuity and the positive
radial branch. Choose still smaller real neighborhoods,
extract a finite cover, and take nested radii
t_nu<r_nu<R_nu. This gives exactly the atlas in the
statement. It supplies no common atlas width for arbitrary
analytic walls. Uniform statements require a family with
the supplied common margins and chart bounds.

Finally insert F12, the C_bg estimate and section 8 into
the response error identity. It yields
||U_h-(V_e+Hc)||_(X_+)
 <=C_bg h^(3/2)+e_H(h)||c||_2
                    +(||H||+e_H(h))e_c(h).
All constants are fixed before h, and the right side
tends to zero. Applying the bounded whole-wall restriction
gives exactly the same right side in A_(Sigma,atlas).
The F6 and F1 versions follow from their corresponding
column and background bounds. A fixed smooth wall uses
its complete Sobolev trace operator instead; its trace
constant need not be one. No moving-wall derivative or
uniform family estimate follows from this restriction
argument without further hypotheses.

## 11. Additional carrying claims and their precise source scope

For the six-port construction set Re Z=0. Then Z=-ikG_h,
and the finite-h invertibility already proved makes G_h
positive. Reciprocal loading and its reality give
int_(S²)b_h(e)b_h(e)^*de=16pi²G_h.
Consequently, for alpha=(i/k)G_h^(-1)b_h,
int alpha alpha^*=(16pi²/k²)G_h^(-1).
Taking traces after F_h and after the even projection
Pi_ev gives exactly carrying S1 and S2:
int||F_h alpha||²=48pi²/k² and
int||Pi_ev F_h alpha||²
 =(16pi²/k²)tr(G_h^(-1)F_h^*Pi_ev F_h).
The trace fraction lies in [0,3] because the even projection
is a positive contraction. These are actual original-plane
averages, not independent choices of modal amplitudes.
A continuous function on connected S² takes its average
value; thus the stated finite-h directional consequence
and rotation are legitimate. Nonvanishing at each h would
not alone supply a uniform even fraction.

The exact six-port limiting column is
H_j=gamma(c_(j,+)P_(Le_j)-c_(j,-)P_(-Le_j)).
On a centrally symmetric collar its even part is
gamma(c_(j,+)-c_(j,-))(P_(Le_j)+P_(-Le_j))/2.
If one opposite pair is imbalanced the even column operator
E is nonzero, since its boundary Dirac distribution is
nonzero and the outgoing Poisson map is injective.

Let M=A-ikG and g_*=lambda_min G. The reciprocal load
covariance gives
int||E M^(-1)Bload(e)||²de
 =16pi²tr(E M^(-1)G M^(-*)E^*).
Positivity of G and
||E||_HS=||E M^(-1)M||_HS
 <=||E M^(-1)||_HS||M||_op
give the carrying lower bound
16pi²g_*||E||_HS²/||M||_op².
A fixed direction therefore has norm at least
sqrt(4pi g_*)||E||_HS/||M||_op.
The coefficient inverse has operator bound 1/(kg_*)
and Frobenius bound sqrt(3)/(kg_*).
The complete normalized response convergence makes this
an actual positive even correction and finite upper bound
for all sufficiently small h, in the stated Hilbert collar.
The lower bound depends on the imbalance.

The further target shift from zero to t_h²A changes B by
O(t_h²); the bounded ordinary column derivative gives
relative O(t_h). The relative column errors eta_W,eta_F
from section 6 and the separate background error therefore
give the carrying S4 bound
C[h^(3/2)+eta_W+eta_F+t_h].
This preserves its entire source conclusion. No assertion
about the candidate quartic wall being zero has entered it.

The historical DGM, AFT and AO discussion in the source
is not a premise here. No logarithmic resonance result,
single simple real mode theorem, or sealed-tube theorem
has been transferred as a black box to these complex
outgoing multiplets. Sections 6.1--6.5 supply the required
replacement in its actual receiving solution space.

## 12. Order of choices and the conditional second-wall consumer

The legal finite source result has the following order.
First fix the original k,d, finite l, complete cavity frame,
ports and their separation, beta box, actual smoothing,
cutoffs, and enclosing truncation sphere. Then fix a
compatible c and one finite real symmetric A, and choose
a proper rotation O with Oe=d. Fix the observation tube,
its strict margins, every derivative order and polynomial
weight, and the entire wall atlas if used. Only then take
h sufficiently small for the complement, root, relative
aperture error, Gram inversion and observation tolerance.
Compact beta boxes and bounded Frobenius A sets allow
the uniformity stated at this fixed l.

A phase-conditioned construction of A may diverge as
rank(X) degenerates. Neither its small-h threshold nor
the complement threshold has a degree-uniform bound.
R_l grows at least linearly with l/k, Delta_l<=2k²/l,
and for a fixed physical offset delta the available
sphere width satisfies tau<log(1+delta/L_l)->0.
Enlarging the observation radius proportionally changes
the physical target. The polynomial radiation estimate
does not resolve these separate costs. Thus there is
no joint l/h construction and no whole-family density
or nondensity theorem.

For any fixed complete candidate wall in the allowed
collar the remaining residual is the whole complex
trace of V_e+Hc, in its declared target. The proof gives
the actual positive-h error relative to that residual.
A model residual of zero would only imply convergence
of the actual residual to zero, not its exact vanishing.

The usual sufficient Newton budget would require a
separately supplied real Banach-space right inverse
with norm C_inv, derivative Lipschitz constant C_der,
and legal parameter radius r, with
||R_0||+error(h)<r/(2C_inv), C_inv C_der r<=1/2,
plus its complete-range and geometric hypotheses.
These are explicit conditional data, not consequences
of the Schur inverse.
The full shape derivative consists of the outgoing
response to -v_- partial_nu U on the moving inner wall
and the evaluation term v_+ partial_nu U on the candidate
outer wall, with real velocities and every source and
wall part included.

There is an independent linear range warning. On a
regular zero-wall patch, q=partial_nu U is nonzero.
The real projection r->Im(conjugate(q)r) kills q v_+
for any real outer-wall velocity. The variations from
a finite number of inner parameters have a finite-
dimensional image under this projection. A nonzero
smooth real test on that patch annihilating those
finitely many functions gives a nonzero cokernel
functional on all smooth complex traces.
This prevents an unrestricted smooth complex-trace
right inverse for that finite-parameter-plus-outer-wall
map. It does not rule out isolated nonlinear roots or
a compatible-residual construction. No division by q
at its critical zeros is performed.

Finally suppose, as an additional premise, that for
some actual positive h the actual coefficient-one
field U_h vanishes on the entire boundary Sigma of
a legal outer obstacle containing closure(D_h) with
positive separation. Its restriction to the full
outer exterior solves the same homogeneous Helmholtz
equation, is zero on the whole wall, and has exactly
the original plane plus its outgoing part.
Full exterior uniqueness identifies it with the outer
obstacle's total field. The two distinct legal bodies
then have equal entire complex FF4.
This implication is the complete conditional consumer;
none of the preceding approximation or classification
arguments supplies its premise.

All main conclusions A--F and the bounded source synthesis
in G, as well as the complete carrying source conclusions,
have now been reconstructed within this proof attempt.
The original pair remains open. This is an independently
written unverified proof, not an accepted graph fact and
not an authorization to call a gate.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T023052Z_6641978313f5/verification.json.
codex
I’ll use the three required verification skills in order, check the proof and its cited sources, and write the verdict to the specified JSON file.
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
/bin/bash -lc 'rg --files -g AGENTS.md -g GUIDANCE.md -g SKILL.md .agents ../expert_guidance /home/ddd/src/Pharos/agents/skills/verify' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md

exec
/bin/bash -lc 'cat AGENTS.md ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
# 当前方向与实际分工：原题反例3C＋唯一性3U

用户原话：“三维和二维都分配一半力量开始找原题反例。” **首次实际3C＋3U为2026-10-21 20:38:10UTC／香港2026-10-22 04:38:10；首C证明工人20:35:13UTC／香港04:35:13。** 当前2026-10-22 02:28UTC／香港10:28按本地原生复核继续3C＋3U，U=N2/X1；五证明工人＋一原生助手，main＋至多一审核，总模型不超过8。原UNIQUENESS_ONLY及禁止原题物理构造的human-closed已被明确覆盖。固定k/d、系数一p、全部CB条件、全复FF4、模型账户不变。

| 份额 | 当前实际角色 | 具体问题及历史去重 | 实际启动／报告门禁 |
|---|---|---|---|
| C1 | stage11a round33，PID1499155 | 完整有限multiplet修订的唯一wholegate：全部norm/port/complexwall接口及整个承重证明；一次调用 | 02:23:47UTC／香港10:23:47；a32完整021926Z报告/RESULT/NORM/SOURCE已读，assign/cmp/start；C2实际终态释放后接slot |
| C2 | stage11n round34，PID1501373 | 固定三模腔、按一个实际原p目标设计外场列：多条真实管道独立内外口、完整被动约束/整墙误差；无gate | 02:24:58UTC／香港10:24:58；n33完整022044Z报告及接受全文已读，原生新TASK已cmp；非重复finite下降 |
| C3 | stage11r2b round30，PID1465852 | 两端同时共振的真实内连接，在同一两条外泄漏乘积尺度上的相对C¹传输；完整补空间/外反馈/实调谐 | 01:57:10UTC／香港09:57:10；r2b29完整报告已读，sub57来源卡全文已读，原生assign/cmp/start，新C任务生效 |
| U1/N | sub55，PID1484810 | 凸性到一般CB的真实几何闭合接口：星形/细丝/容量极限，区分响应界与完整弱壁识别；不重复U2整证明 | 02:13:27UTC／香港10:13:27；空间延拓来源卡完整已读，原生同份额续启 |
| U2/N | stage11r2n round13，PID1484760 | 整个凸实际域闭合＋普通C⁰球壳夹逼消费者独立重建，保全部退化极限/weaktrace/实际原源，无gate | 02:13:27UTC；b19完整020132Z报告/S/RESULT/SCOPE已读，r2n最新完成151818Z报告全读，native报告门禁通过、assign/cmp/start，新round确认，非旧N11恢复 |
| U3/X | stage11b round20，PID1505289 | C045实际正宽CB临界圈＋单侧局部零壁刚性的完整独立重建；全参数一致原响应/容量/壁导数/degree | 02:26:59UTC／香港10:26:59；b19及r2a11完整报告/S/RESULT/SOURCE已main读，r2a自然完成后逐个assign/cmp/start |

**最新接受710f3a7e2925744b，共62项。** 实际正h、原单位p、完整合法CB体的横截法导零点及在明确能量条件下的一次全墙残差严格下降已整包接受；没有第二完整零墙或原题pair。run20261022T020411Z_ab44dfab2505，02:17:45UTC correct/0critical/0gap，verificationffc1267b8a610493；完整022044Z自然报告释放slot。此前5548完整实际域/原源/背景/反力约化及两个channel反检验继续保留，不给一般响应界。**唯一新审核权归C1/a33，完整修订有限multiplet一次gate；其他五任务均无gate。**

C1 n32修订8ff0b1033bc06564及a32完整独立重建b219a03c618ee327仍未接受，原n31wrong/1critical/2gaps不改写。C2有限下降现有真实接受，但若观察体留在c9已覆盖stronganalyticfamily，distinctstrictnested精确根仍不可能。新C2是main提出的target-adapted receiving columns首probe：维数仍三，允许针对一个实际目标改变几何列像，必须支付独立内外口/曲管/全补/同根/Gram及整体被动修正；当前没有新定理，不用秩三偷换全空间逆。C3两端共振相对传输保持独立，不提前称任意Sym₃或secondwall已得。

X/r2a11新增完整作者ed94f40646303ef3：真实轴对称正宽CB连接、完整原响应参数一致H1/法导C²、旧degree与ratio余量、实际流体侧局部无第二零壁。尚未接受，b20整包独立重建；不把这一单体物理countertest记作C原题反例。

N独立源预算仍以C043/C137正面机制为重点；强解析球/prolate/oblate原接受范围保留，一般CB及普通光滑推广不冒称闭合。X新任务只反检验“CB禁止临界圈”的捷径，并保留C045严格局部零集刚性，不替代真正双壁源选择，也不计入C成果。所有旧parked路线和返回条件留存。

历史信用：C093—C095局部双实壁section、同一plane有限远照射、联合degree；C069完整Cauchy输运；C081 B4完整原plane刚性；C127/C128实际非线性响应/有限下降均保留原范围。完整有原审历史高可信，未登记不等于不成立，只定向核新增承重输入。

阅读账本当前 **98／52／55／53**：指定模块/摘要、助手工人指定原P、实际原审指定范围、仍未知编号。main原承重P仅1指定模块，整C全部理解确认0。新增sub58对C045 phase034指定S17/P626及真实原审/绑定阅读；未重放证书、不转授main。C033别名归C030的纠正和C121作者原件范围继续保留。

01:45:31控制已完成；02:15:31控制与四小时宏审完成，下一control02:45:31UTC、macro06:15:31UTC，原10:15:31锚不重置。Goal持续active，不新建Goal，不操作二维/C158。以下旧时点记录为沿革，不能覆盖当前执行。


02:15宏审最新：b19完整候选a49597edbc8a3010已自然交付，拟对每个固定球、原k/d，普通C⁰ filled-core夹逼内的任意合法known D排除所有不同凸竞争体，无曲率/内球/间隙/复宽附加界。完整证明声称支付convex Mosco全退化、真实全逆及弱墙消费者；这是AUTHOR_UNVERIFIED结构子类，非一般CB。U2现在独立重建整个对象。U1原文来源卡只有条件调和→Helmholtz延拓和带辅助迹前件的平面定量Cauchy机制，没有一般core证书，已转不同几何闭合接口调查。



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
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/contracts/verifier.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
/bin/bash -lc "rg -n -i -C 4 'do not cite|do.not.cite|禁止引用|不可引用|不得引用' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
81-- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
82-- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
83-- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。
84-
85:## Do not cite / superseded
86-
87-- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
88-- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
89-- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
codex
The preliminary algebra, spectral separation, geometry, and Schur reduction look consistent so far. I’m now checking the aperture-transfer argument, which supports the exponentially small column limits, and verifying the external identities.
web search: 
web search: site:dlmf.nist.gov 34.3.21 Legendre integral 3j ...
codex
The cited Bessel lemma and DLMF identities match the statements used here. I’m checking whether the receiver-energy and cell-limit arguments justify the aperture constants and limits at the tuned geometry, then checking the propagation and wall conclusions.
web search: 
web search: https://dlmf.nist.gov/34.3.E5
web search: 
web search: '34.3.5'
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
I found a conflict with the stated bilinear convention: the positive reference energy in §4 omits conjugation in its boundary term. The coercivity formula in §6.1 has a similar ambiguity. I’m checking their effect on the proof before finalizing the report.
codex
Under the explicit bilinear convention, the §4 formula is false: for \(u\equiv i\), it gives \(Q(u)=-4\pi T<0\). The proof needs a conjugated boundary trace in that energy estimate and a consistent receiver-form convention. I’ll record this as a critical error and write the rejection report.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T023052Z_6641978313f5/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T023052Z_6641978313f5/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T023052Z_6641978313f5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..4bcd77e7c7516467959d0afadfc465929b8a1eb3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T023052Z_6641978313f5/verification.json
@@ -0,0 +1,14 @@
+{
+  "verification_report": {
+    "summary": "The complete proof was checked sequentially for both the six-port carrying construction and the finite-multiplet construction, including the endpoint, complementary inverse, aperture transfer, passive coefficient classification, analytic propagation, and conditional second-wall consumer. One critical error prevents acceptance under the submission's explicit bilinear conventions: the reference energy used for coercivity is not positive on complex-valued functions as written. The cited Bessel noncoincidence statement matches [Lemma 8 of arXiv:2107.14273v2](https://arxiv.org/html/2107.14273v2#A1); the special-function identities match [DLMF 34.3.5 and 34.3.21](https://dlmf.nist.gov/34.3) and [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49). No additional external-reference or prohibited-premise finding was identified. The final equal-FF4 implication is appropriately conditional; existence of an exact second zero wall is not asserted or established.",
+    "critical_errors": [
+      {
+        "location": "Common precision conventions; independent §4, definition and coercivity of Q; related receiver-energy notation in §6.1",
+        "issue": "The common conventions explicitly make Green-form dualities bilinear and require conjugation to be written in energy estimates. Nevertheless, §4 defines Q(u)=integral |grad u|^2-<Lambda_0 Tr u,Tr u> and asserts that it controls the complex H^1(B_T) norm. This is false. Take u identically i. Since Lambda_0 has constant-mode multiplier -1/T and the pairing uses physical surface area, <Lambda_0 i,i>=4*pi*T, so Q(i)=-4*pi*T<0, whereas ||i||_{H^1(B_T)}^2=4*pi*T^3/3>0. The boundary trace in the second slot must be conjugated for the claimed positive reference energy. The subsequent Fredholm and uniform-complement arguments explicitly rely on this positivity. Section 6.1 also writes Re a_out(u,u) for its receiving coercivity without separately defining a sesquilinear form: a bilinear receiving form cannot satisfy that inequality for all complex cut-data solutions, because replacing u by i*u reverses its diagonal value. These energy expressions must be reconciled with the stated convention before they support the transfer proof."
+      }
+    ],
+    "gaps": []
+  },
+  "verdict": "wrong",
+  "repair_hints": "Replace the boundary term in §4 by <Lambda_0 Tr u,overline{Tr u}>. Alternatively, explicitly define the reference quadratic form only on real functions and use Q(Re u)+Q(Im u) for complex functions. Define the receiving form in §6.1 explicitly and write Re a_out(u,overline u) if it is bilinear, or state its sesquilinear convention with the conjugation shown in its definition. Then verify the compactness/coercivity arguments in §§4 and 6.1 and the weighted identity in §6.2 using these consistent energy formulas. Resubmit the complete corrected proof; this finding concerns the written proof, not a counterexample to its source-theorem conclusion."
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T023052Z_6641978313f5/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T023052Z_6641978313f5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..4bcd77e7c7516467959d0afadfc465929b8a1eb3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T023052Z_6641978313f5/verification.json
@@ -0,0 +1,14 @@
+{
+  "verification_report": {
+    "summary": "The complete proof was checked sequentially for both the six-port carrying construction and the finite-multiplet construction, including the endpoint, complementary inverse, aperture transfer, passive coefficient classification, analytic propagation, and conditional second-wall consumer. One critical error prevents acceptance under the submission's explicit bilinear conventions: the reference energy used for coercivity is not positive on complex-valued functions as written. The cited Bessel noncoincidence statement matches [Lemma 8 of arXiv:2107.14273v2](https://arxiv.org/html/2107.14273v2#A1); the special-function identities match [DLMF 34.3.5 and 34.3.21](https://dlmf.nist.gov/34.3) and [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49). No additional external-reference or prohibited-premise finding was identified. The final equal-FF4 implication is appropriately conditional; existence of an exact second zero wall is not asserted or established.",
+    "critical_errors": [
+      {
+        "location": "Common precision conventions; independent §4, definition and coercivity of Q; related receiver-energy notation in §6.1",
+        "issue": "The common conventions explicitly make Green-form dualities bilinear and require conjugation to be written in energy estimates. Nevertheless, §4 defines Q(u)=integral |grad u|^2-<Lambda_0 Tr u,Tr u> and asserts that it controls the complex H^1(B_T) norm. This is false. Take u identically i. Since Lambda_0 has constant-mode multiplier -1/T and the pairing uses physical surface area, <Lambda_0 i,i>=4*pi*T, so Q(i)=-4*pi*T<0, whereas ||i||_{H^1(B_T)}^2=4*pi*T^3/3>0. The boundary trace in the second slot must be conjugated for the claimed positive reference energy. The subsequent Fredholm and uniform-complement arguments explicitly rely on this positivity. Section 6.1 also writes Re a_out(u,u) for its receiving coercivity without separately defining a sesquilinear form: a bilinear receiving form cannot satisfy that inequality for all complex cut-data solutions, because replacing u by i*u reverses its diagonal value. These energy expressions must be reconciled with the stated convention before they support the transfer proof."
+      }
+    ],
+    "gaps": []
+  },
+  "verdict": "wrong",
+  "repair_hints": "Replace the boundary term in §4 by <Lambda_0 Tr u,overline{Tr u}>. Alternatively, explicitly define the reference quadratic form only on real functions and use Q(Re u)+Q(Im u) for complex functions. Define the receiving form in §6.1 explicitly and write Re a_out(u,overline u) if it is bilinear, or state its sesquilinear convention with the conjugation shown in its definition. Then verify the compactness/coercivity arguments in §§4 and 6.1 and the weighted identity in §6.2 using these consistent energy formulas. Resubmit the complete corrected proof; this finding concerns the written proof, not a counterexample to its source-theorem conclusion."
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T023052Z_6641978313f5/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The complete proof was checked sequentially for both the six-port carrying construction and the finite-multiplet construction, including the endpoint, complementary inverse, aperture transfer, passive coefficient classification, analytic propagation, and conditional second-wall consumer. One critical error prevents acceptance under the submission's explicit bilinear conventions: the reference energy used for coercivity is not positive on complex-valued functions as written. The cited Bessel noncoincidence statement matches [Lemma 8 of arXiv:2107.14273v2](https://arxiv.org/html/2107.14273v2#A1); the special-function identities match [DLMF 34.3.5 and 34.3.21](https://dlmf.nist.gov/34.3) and [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49). No additional external-reference or prohibited-premise finding was identified. The final equal-FF4 implication is appropriately conditional; existence of an exact second zero wall is not asserted or established.",
    "critical_errors": [
      {
        "location": "Common precision conventions; independent §4, definition and coercivity of Q; related receiver-energy notation in §6.1",
        "issue": "The common conventions explicitly make Green-form dualities bilinear and require conjugation to be written in energy estimates. Nevertheless, §4 defines Q(u)=integral |grad u|^2-<Lambda_0 Tr u,Tr u> and asserts that it controls the complex H^1(B_T) norm. This is false. Take u identically i. Since Lambda_0 has constant-mode multiplier -1/T and the pairing uses physical surface area, <Lambda_0 i,i>=4*pi*T, so Q(i)=-4*pi*T<0, whereas ||i||_{H^1(B_T)}^2=4*pi*T^3/3>0. The boundary trace in the second slot must be conjugated for the claimed positive reference energy. The subsequent Fredholm and uniform-complement arguments explicitly rely on this positivity. Section 6.1 also writes Re a_out(u,u) for its receiving coercivity without separately defining a sesquilinear form: a bilinear receiving form cannot satisfy that inequality for all complex cut-data solutions, because replacing u by i*u reverses its diagonal value. These energy expressions must be reconciled with the stated convention before they support the transfer proof."
      }
    ],
    "gaps": []
  },
  "verdict": "wrong",
  "repair_hints": "Replace the boundary term in §4 by <Lambda_0 Tr u,overline{Tr u}>. Alternatively, explicitly define the reference quadratic form only on real functions and use Q(Re u)+Q(Im u) for complex functions. Define the receiving form in §6.1 explicitly and write Re a_out(u,overline u) if it is bilinear, or state its sesquilinear convention with the conjugation shown in its definition. Then verify the compactness/coercivity arguments in §§4 and 6.1 and the weighted identity in §6.2 using these consistent energy formulas. Resubmit the complete corrected proof; this finding concerns the written proof, not a counterexample to its source-theorem conclusion."
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T023052Z_6641978313f5/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T023052Z_6641978313f5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..4bcd77e7c7516467959d0afadfc465929b8a1eb3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T023052Z_6641978313f5/verification.json
@@ -0,0 +1,14 @@
+{
+  "verification_report": {
+    "summary": "The complete proof was checked sequentially for both the six-port carrying construction and the finite-multiplet construction, including the endpoint, complementary inverse, aperture transfer, passive coefficient classification, analytic propagation, and conditional second-wall consumer. One critical error prevents acceptance under the submission's explicit bilinear conventions: the reference energy used for coercivity is not positive on complex-valued functions as written. The cited Bessel noncoincidence statement matches [Lemma 8 of arXiv:2107.14273v2](https://arxiv.org/html/2107.14273v2#A1); the special-function identities match [DLMF 34.3.5 and 34.3.21](https://dlmf.nist.gov/34.3) and [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49). No additional external-reference or prohibited-premise finding was identified. The final equal-FF4 implication is appropriately conditional; existence of an exact second zero wall is not asserted or established.",
+    "critical_errors": [
+      {
+        "location": "Common precision conventions; independent §4, definition and coercivity of Q; related receiver-energy notation in §6.1",
+        "issue": "The common conventions explicitly make Green-form dualities bilinear and require conjugation to be written in energy estimates. Nevertheless, §4 defines Q(u)=integral |grad u|^2-<Lambda_0 Tr u,Tr u> and asserts that it controls the complex H^1(B_T) norm. This is false. Take u identically i. Since Lambda_0 has constant-mode multiplier -1/T and the pairing uses physical surface area, <Lambda_0 i,i>=4*pi*T, so Q(i)=-4*pi*T<0, whereas ||i||_{H^1(B_T)}^2=4*pi*T^3/3>0. The boundary trace in the second slot must be conjugated for the claimed positive reference energy. The subsequent Fredholm and uniform-complement arguments explicitly rely on this positivity. Section 6.1 also writes Re a_out(u,u) for its receiving coercivity without separately defining a sesquilinear form: a bilinear receiving form cannot satisfy that inequality for all complex cut-data solutions, because replacing u by i*u reverses its diagonal value. These energy expressions must be reconciled with the stated convention before they support the transfer proof."
+      }
+    ],
+    "gaps": []
+  },
+  "verdict": "wrong",
+  "repair_hints": "Replace the boundary term in §4 by <Lambda_0 Tr u,overline{Tr u}>. Alternatively, explicitly define the reference quadratic form only on real functions and use Q(Re u)+Q(Im u) for complex functions. Define the receiving form in §6.1 explicitly and write Re a_out(u,overline u) if it is bilinear, or state its sesquilinear convention with the conjugation shown in its definition. Then verify the compactness/coercivity arguments in §§4 and 6.1 and the weighted identity in §6.2 using these consistent energy formulas. Resubmit the complete corrected proof; this finding concerns the written proof, not a counterexample to its source-theorem conclusion."
+}

codex
{
  "verification_report": {
    "summary": "The complete proof was checked sequentially for both the six-port carrying construction and the finite-multiplet construction, including the endpoint, complementary inverse, aperture transfer, passive coefficient classification, analytic propagation, and conditional second-wall consumer. One critical error prevents acceptance under the submission's explicit bilinear conventions: the reference energy used for coercivity is not positive on complex-valued functions as written. The cited Bessel noncoincidence statement matches [Lemma 8 of arXiv:2107.14273v2](https://arxiv.org/html/2107.14273v2#A1); the special-function identities match [DLMF 34.3.5 and 34.3.21](https://dlmf.nist.gov/34.3) and [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49). No additional external-reference or prohibited-premise finding was identified. The final equal-FF4 implication is appropriately conditional; existence of an exact second zero wall is not asserted or established.",
    "critical_errors": [
      {
        "location": "Common precision conventions; independent §4, definition and coercivity of Q; related receiver-energy notation in §6.1",
        "issue": "The common conventions explicitly make Green-form dualities bilinear and require conjugation to be written in energy estimates. Nevertheless, §4 defines Q(u)=integral |grad u|^2-<Lambda_0 Tr u,Tr u> and asserts that it controls the complex H^1(B_T) norm. This is false. Take u identically i. Since Lambda_0 has constant-mode multiplier -1/T and the pairing uses physical surface area, <Lambda_0 i,i>=4*pi*T, so Q(i)=-4*pi*T<0, whereas ||i||_{H^1(B_T)}^2=4*pi*T^3/3>0. The boundary trace in the second slot must be conjugated for the claimed positive reference energy. The subsequent Fredholm and uniform-complement arguments explicitly rely on this positivity. Section 6.1 also writes Re a_out(u,u) for its receiving coercivity without separately defining a sesquilinear form: a bilinear receiving form cannot satisfy that inequality for all complex cut-data solutions, because replacing u by i*u reverses its diagonal value. These energy expressions must be reconciled with the stated convention before they support the transfer proof."
      }
    ],
    "gaps": []
  },
  "verdict": "wrong",
  "repair_hints": "Replace the boundary term in §4 by <Lambda_0 Tr u,overline{Tr u}>. Alternatively, explicitly define the reference quadratic form only on real functions and use Q(Re u)+Q(Im u) for complex functions. Define the receiving form in §6.1 explicitly and write Re a_out(u,overline u) if it is bilinear, or state its sesquilinear convention with the conjugation shown in its definition. Then verify the compactness/coercivity arguments in §§4 and 6.1 and the weighted identity in §6.2 using these consistent energy formulas. Resubmit the complete corrected proof; this finding concerns the written proof, not a counterexample to its source-theorem conclusion."
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T023052Z_6641978313f5/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T023052Z_6641978313f5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..4bcd77e7c7516467959d0afadfc465929b8a1eb3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T023052Z_6641978313f5/verification.json
@@ -0,0 +1,14 @@
+{
+  "verification_report": {
+    "summary": "The complete proof was checked sequentially for both the six-port carrying construction and the finite-multiplet construction, including the endpoint, complementary inverse, aperture transfer, passive coefficient classification, analytic propagation, and conditional second-wall consumer. One critical error prevents acceptance under the submission's explicit bilinear conventions: the reference energy used for coercivity is not positive on complex-valued functions as written. The cited Bessel noncoincidence statement matches [Lemma 8 of arXiv:2107.14273v2](https://arxiv.org/html/2107.14273v2#A1); the special-function identities match [DLMF 34.3.5 and 34.3.21](https://dlmf.nist.gov/34.3) and [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49). No additional external-reference or prohibited-premise finding was identified. The final equal-FF4 implication is appropriately conditional; existence of an exact second zero wall is not asserted or established.",
+    "critical_errors": [
+      {
+        "location": "Common precision conventions; independent §4, definition and coercivity of Q; related receiver-energy notation in §6.1",
+        "issue": "The common conventions explicitly make Green-form dualities bilinear and require conjugation to be written in energy estimates. Nevertheless, §4 defines Q(u)=integral |grad u|^2-<Lambda_0 Tr u,Tr u> and asserts that it controls the complex H^1(B_T) norm. This is false. Take u identically i. Since Lambda_0 has constant-mode multiplier -1/T and the pairing uses physical surface area, <Lambda_0 i,i>=4*pi*T, so Q(i)=-4*pi*T<0, whereas ||i||_{H^1(B_T)}^2=4*pi*T^3/3>0. The boundary trace in the second slot must be conjugated for the claimed positive reference energy. The subsequent Fredholm and uniform-complement arguments explicitly rely on this positivity. Section 6.1 also writes Re a_out(u,u) for its receiving coercivity without separately defining a sesquilinear form: a bilinear receiving form cannot satisfy that inequality for all complex cut-data solutions, because replacing u by i*u reverses its diagonal value. These energy expressions must be reconciled with the stated convention before they support the transfer proof."
+      }
+    ],
+    "gaps": []
+  },
+  "verdict": "wrong",
+  "repair_hints": "Replace the boundary term in §4 by <Lambda_0 Tr u,overline{Tr u}>. Alternatively, explicitly define the reference quadratic form only on real functions and use Q(Re u)+Q(Im u) for complex functions. Define the receiving form in §6.1 explicitly and write Re a_out(u,overline u) if it is bilinear, or state its sesquilinear convention with the conjugation shown in its definition. Then verify the compactness/coercivity arguments in §§4 and 6.1 and the weighted identity in §6.2 using these consistent energy formulas. Resubmit the complete corrected proof; this finding concerns the written proof, not a counterexample to its source-theorem conclusion."
+}

tokens used
180,222
{
  "verification_report": {
    "summary": "The complete proof was checked sequentially for both the six-port carrying construction and the finite-multiplet construction, including the endpoint, complementary inverse, aperture transfer, passive coefficient classification, analytic propagation, and conditional second-wall consumer. One critical error prevents acceptance under the submission's explicit bilinear conventions: the reference energy used for coercivity is not positive on complex-valued functions as written. The cited Bessel noncoincidence statement matches [Lemma 8 of arXiv:2107.14273v2](https://arxiv.org/html/2107.14273v2#A1); the special-function identities match [DLMF 34.3.5 and 34.3.21](https://dlmf.nist.gov/34.3) and [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49). No additional external-reference or prohibited-premise finding was identified. The final equal-FF4 implication is appropriately conditional; existence of an exact second zero wall is not asserted or established.",
    "critical_errors": [
      {
        "location": "Common precision conventions; independent §4, definition and coercivity of Q; related receiver-energy notation in §6.1",
        "issue": "The common conventions explicitly make Green-form dualities bilinear and require conjugation to be written in energy estimates. Nevertheless, §4 defines Q(u)=integral |grad u|^2-<Lambda_0 Tr u,Tr u> and asserts that it controls the complex H^1(B_T) norm. This is false. Take u identically i. Since Lambda_0 has constant-mode multiplier -1/T and the pairing uses physical surface area, <Lambda_0 i,i>=4*pi*T, so Q(i)=-4*pi*T<0, whereas ||i||_{H^1(B_T)}^2=4*pi*T^3/3>0. The boundary trace in the second slot must be conjugated for the claimed positive reference energy. The subsequent Fredholm and uniform-complement arguments explicitly rely on this positivity. Section 6.1 also writes Re a_out(u,u) for its receiving coercivity without separately defining a sesquilinear form: a bilinear receiving form cannot satisfy that inequality for all complex cut-data solutions, because replacing u by i*u reverses its diagonal value. These energy expressions must be reconciled with the stated convention before they support the transfer proof."
      }
    ],
    "gaps": []
  },
  "verdict": "wrong",
  "repair_hints": "Replace the boundary term in §4 by <Lambda_0 Tr u,overline{Tr u}>. Alternatively, explicitly define the reference quadratic form only on real functions and use Q(Re u)+Q(Im u) for complex functions. Define the receiving form in §6.1 explicitly and write Re a_out(u,overline u) if it is bilinear, or state its sesquilinear convention with the conjugation shown in its definition. Then verify the compactness/coercivity arguments in §§4 and 6.1 and the weighted identity in §6.2 using these consistent energy formulas. Resubmit the complete corrected proof; this finding concerns the written proof, not a counterexample to its source-theorem conclusion."
}
