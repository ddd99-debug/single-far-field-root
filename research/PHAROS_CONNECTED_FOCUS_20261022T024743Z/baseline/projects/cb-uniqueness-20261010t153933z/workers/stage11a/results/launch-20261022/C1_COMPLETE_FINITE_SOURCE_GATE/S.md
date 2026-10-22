# Complete finite-multiplet original-source theorem with its complete carrying theorem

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
