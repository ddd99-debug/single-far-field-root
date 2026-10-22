started_at_utc: 2026-10-22T00:54:07.876963+00:00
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
session id: 01a16119-e412-7c63-b142-f7352ef92b27
--------
user
Run_id: 20261022T005407Z_ab6456367a3a. Statement: # Complete fixed-finite-multiplet actual passive source synthesis

Fix the original k>0 and d in S², and keep p_d(x)=exp(ik d·x) with coefficient
one. Real spherical harmonics are orthonormal for area dω of mass 4π.
Fix a finite integer l≥1, n=2l+1, and a real orthonormal basis Y_1,...,Y_n
of the complete degree-l space V_l. Put

    E_l = V_0 ⊕ V_2 ⊕ ... ⊕ V_(2l),
    T_l f = (∫ f Y_i Y_j dω)_(i,j),
    z_l = first positive zero of the spherical Bessel function j_l,
    R_l=z_l/k,     L_l=(z_l+1)/k.

Matrices have the Frobenius norm unless an operator norm is specified.
Harmonic function norms on S² use the stated orthonormal basis.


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
Norms on compact radial intervals and derivatives require the strict
propagation margins specified in F and in the proof. All assertions below
are for each fixed finite l; constants may depend on k, l, the fixed beta
box, the cutoff and port choices, and the specified observation spaces.

## A. Full matrix space and geometric cost

T_l:E_l→Sym_n(R) is an isomorphism. Its squared singular value on V_(2s)
is, with multiplicity 4s+1,

    σ_(l,s)² = n²/(4π) a_(l,s),       0≤s≤l,
    a_(l,s) = [(l+s)!/(s!²(l-s)!)]²
               (2s)!²(2l-2s)!/(2l+2s+1)! >0.                 (A1)

Every σ_(l,s)≥1/sqrt(8π). In particular

    ||T_l^(-1)M||_2 ≤ sqrt(8π)||M||_F,
    ||T_l^(-1)M||_(C^r) ≤ C_r(1+2l)^(r+1)||M||_F.          (A2)

The kernel on all real L²(S²) is exactly E_l^⊥. There are no other matrix
constraints, apart from symmetry. The finite geometric control basis can
be the real harmonics of degrees 0,2,...,2l: precisely (l+1)(2l+1)
controls. A normal velocity R_l f has the closed-cavity derivative

    D Z_closed[f] = -2k² T_l f.                              (A3)

Thus its inverse L² cost is at most sqrt(2π)/k². All these are first-order
statements at the ball; part C supplies the actual nonlinear open-body map.

## B. The whole cavity spectrum and finite positive ports

The entire Dirichlet k² eigenspace of B_(R_l) is precisely V_l times
j_l(kr), with no other angular or radial modes. Its real orthonormal frame
φ_j=N_l j_l(kr)Y_j has normal derivative q_l Y_j, where
q_l=N_l k j_l'(z_l) and q_l²=2k²/R_l³.

Writing z_(a,b) for the b-th positive zero of j_a, the actual complementary
gap and form-inverse cost can be taken as

    Δ_l = min_(a,b)≠(l,1) |k² z_(a,b)²/z_l²-k²| >0,
    J_l = sup_(a,b)≠(l,1)
          (1+k² z_(a,b)²/z_l²)/|k² z_(a,b)²/z_l²-k²| <∞.     (B1)

No l-independent gap is claimed. In fact

    Δ_l ≤ 2k²/l,       J_l ≥ 1+l(1+k²)/(2k²),
    sqrt(l(l+1)) < z_l ≤ 2 sqrt(l(l+1)+π²).                 (B2)

Choose n points ξ_p on S² maximizing |det(Y_j(ξ_p))|. This maximum is
nonzero. With E=(Y_j(ξ_p))_(p,j),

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

Fix T>L_l. In the reference zero-extension space V_h⊂H¹(B_T), remove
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
    ||D_f Re Z(h,0)+2k²T_l|| ≤ C_l h^(3/2),
    ||D_f² Re Z|| ≤ C_l.                                   (C1)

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

    y_p=L_l ξ_p,    w_p=exp(μβ_p)>0,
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

with the rank-one and zero-vector restrictions above. The n Fekete ports
have an invertible real matrix of weights W E, so no additional linear
restriction on their complex port coefficients remains; (E2) survives
that real change of coordinates. For more than n ports their coefficients
also have to belong to the complexification of range(W E).

## F. Full analytic interface and the original-pair gap

For ρ>L_l, τ>0 and s≥0, define the complete spherical trace norm

    ||u||_(ρ,τ,s)=Σ_(a=0)^∞ e^(τa)(1+a)^s
                    (Σ_m |u_(a,m)(ρ)|²)^(1/2).             (F1)

There is no angular truncation. The column and response approximation
above is valid whenever

    0<τ<log(ρ/L_l).                                       (F2)

For each fixed l and any fixed margin in (F2), every desired positive
error tolerance is achieved by some finite h>0. Explicit full-kernel
norm series, the complete column errors and a finite-matrix perturbation
bound are given in P §§7–8. Analytic continuation to a smaller full
collar and to analytic walls in that collar uses a further stated width
margin. Smooth arbitrary walls may instead use complete Sobolev traces.

There is NO claim of an l→∞ construction. Already R_l→∞ and Δ_l→0.
For a fixed physical separation δ, the common angular width available
from (F2) is at most log(1+δ/L_l)→0. One can retain a positive angular
width by taking ρ_l≥e^(τ+ε)L_l, but both the physical support and
observation geometry then grow. The remaining constants include Δ_l,
full receiver/complement estimates and the fixed-l aperture error modulus;
no usable joint degree/aperture estimate for a single whole-wall root is
proved. Nor does a family of distinct finite optical spheres prove any
non-density statement across changing geometries.

For an enclosing complete legal candidate wall Σ the residual to be
consumed is the WHOLE complex function Tr_Σ(V_e+Hc), with (E2).
No such residual has been proved zero, or below a supplied real nonlinear
repair margin. P §9 records the exact remaining full-function right-
inverse/degree budget. Thus the bounded outcome is a new quantitative
matrix-and-radiation controllability input and an actual passive synthesis
theorem at every finite order, with the original second-wall and
equal-FF4-pair questions still open. R019's historical disconnected
construction and all of its common physical sources are preserved.

For the conditional final consumer, the actual U_(h,e) at some positive h
must vanish exactly on the entire boundary Sigma of a legal enclosing
outer obstacle containing closure(D_(h,f)) with positive separation.
Only then does exterior uniqueness give the same coefficient-one incident
plane and exact full complex FF4 for two distinct legal obstacles. Neither
a model zero wall nor convergence to a model zero wall supplies this premise.

The main synthesis assertion, with all preceding definitions, is therefore:
for every preassigned k>0 and d in S^2, every fixed finite l (including the
specified l=0 endpoint), every fixed allowed port profile and direction e,
and every c satisfying (E2), choose one finite real symmetric A with
(A-ikG)c=b and one rotation Oe=d. Then all sufficiently small positive h
give the legal bodies O D_(h,f_h(t_h^2 A)) and their actual coefficient-one
responses whose body-coordinate fields converge to V_e+Hc in every fixed
complete norm (F1) with 0<tau<log(rho/L_l), with the stated additional
margins for collars and analytic walls. The normalized coefficients obey
t_h alpha_h -> c, the linked actual source/load/full-Gram identities (D1)
hold exactly, and the same-root column limits (D3) and bound (D4) hold.
. Proof:
# Complete carrying proof for fixed-finite-multiplet actual passive synthesis

# Submission clarifications and source binding

This packet submits the whole fixed-finite-l actual-source theorem. The original
n29 packet and its n27 carrying appendices are preserved byte for byte under
original_n29/ and sources/. They are supplied proof, not accepted predecessors.
The independent whole review is advice only. No historical verdict or author
finding is used as an accepted premise.

The following conventions govern the assembled statement and proof, including
the unchanged historical appendix text.

1. In N27_P equation (10A.8), the blow-up is of the dimensionless function
   u_j(z)=w_j^phys(z/k), defined at the start of §10A. Thus its left side is
   h^(-1)u_j(z_inner+a_p z); equivalently, in physical coordinates it is
   h^(-1)w_j^phys(x_inner+(a_p/k)z). The slope is q/k and physical surface
   measure supplies k^(-2). No power of k is changed.
2. In N27_P after (10A.12), “all six columns” means all THREE lift columns
   at all SIX ports. In the n29 construction there are n=2l+1 lift columns
   and n ports; n27's six-dimensional B parameter space is also distinct
   from its three lift columns.
3. The normalized aperture measures converge weakly to their stated finite
   sum of Dirac masses. Their total variations have a SEPARATE uniform bound.
   The error modulus tending to zero controls mass errors and complete output
   errors. It does not bound total-variation distance to the Dirac limit.
   In particular, ||output error|| <= K*(mass error)
   + O(h/k)*K'*(uniform total-variation bound), as in main P §7.
4. Every physical forcing density is the full pullback:
   rho_j(x)=phi_j(T_f^(-1)x)/J_f(T_f^(-1)x)
           =(phi_j/J_f) composed with T_f^(-1)(x).
   The same convention applies to T_B in the n27 appendix.
5. The final conditional equal-FF4 implication requires an ACTUAL positive-h
   geometry and its ACTUAL coefficient-one total field U_(h,e) to vanish on
   the ENTIRE boundary Sigma of a complete legal enclosing obstacle, with
   positive separation. A model root Tr_Sigma(V_e+Hc)=0 plus convergence
   alone is insufficient. With that actual zero trace, exterior uniqueness
   identifies the actual field outside Sigma with the enclosing obstacle's
   field, giving exact full complex FF4 equality under the same p. This is
   a conditional consumer only; existence of such a wall is not asserted.

The four notation clarifications and the final consumer condition do not
change the fixed-finite-l source theorem. The new main S expands definitions;
the new main proof directly clarifies its Jacobian, measure, and consumer
wording. The verbatim n27 appendices retain their original historical status
lines; those describe their creation, not the status of this new submission.
Their internal S.md/P.md references are to the paired N27_S/N27_P blocks.
The main proof's section numbers refer to the new n29 main-proof block.

No joint l/h bound, arbitrary analytic width, arbitrary real phase inverse,
infinite-port body, n30 certification, original counterexample, or general
uniqueness conclusion is submitted.

The internal proof is ordered as follows: the complete N27 definitions,
the complete N27 proof, and the n29 main proof with all new finite-l steps.
The final main conclusion uses only these supplied arguments and the
explicit external results identified in the main proof. All mathematical
claims are submitted together in this one gate. No accepted fact
predecessor is invoked. Source-status lines inside the unchanged N27
blocks are historical quotations, not a statement about this gate.

# BEGIN VERBATIM CARRYING SOURCE N27_S.md

# The actual tuned unequal-port original-source model

Worker stage11n, continuation round27. PHAROS. **AUTHOR_UNVERIFIED.**
This is one complete author proof attempt for the source-construction input.
It has not been submitted to the verifier or entered as a fact. No
mathematical computation was used. It does not establish an original
equal-far-field obstacle pair. The complete argument is P.md.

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

    ||w_j-phi_j||_{H¹}<=C h^{3/2},       ||Z(h,beta,0)||<=C h³,
    D_B Re Z[H]=-(2k²/5)(2H+tr(H)I)+O(h^{3/2})||H||.

The second B derivative is bounded uniformly. For any real symmetric M_h
with ||M_h||<=C0 h³, a real contraction produces an actual B_h(M_h) with
||B_h||<=C1 h³ and Re Z(B_h)=M_h exactly. Moreover
||B_h(M)-B_h(N)||<=C||M-N||. All orders of the real Schur shift are paid.

3. At these geometries the actual total field obeys the full decomposition

    U_{h,e} composed with T_B=w alpha+v_{h,e},
    Z alpha=b_h(e),       b_{h,j}(e)=4pi f_j(-e),
    -Im_H Z=kG_h,
    -(Delta+k²)w_i^phys=sum_j Z_ij rho_j,
    rho_j=J_B^{-1}phi_j composed with T_B^{-1}.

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
the aperture L¹ trace norm. Thus the actual O(h³) real tuning changes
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
       >=16pi² g_* ||E||_{HS}²/||M||² >0.                  (S5)

There is a fixed physical direction e with limiting even-correction norm
at least sqrt(4pi g_*)||E||_{HS}/||M||. A fixed proper rotation Oe=d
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

# END VERBATIM CARRYING SOURCE N27_S.md

# BEGIN VERBATIM CARRYING SOURCE N27_P.md

# Complete author source argument and the outer-wall interface

AUTHOR_UNVERIFIED. One internally developed source probe; zero fact_submit.
Definitions and quantifiers are those in S.md. No new assertion below is a
fact-graph predecessor. The historical source calculations are reconstructed
at their used interfaces rather than promoted from a past verdict.

## 1. Ambient topology of the specified finite positive body

Work first in dimensionless coordinates. Concavity of min and the zero mean
of rho give m_delta(t)<=min_i t_i. Also |m_delta(t)-min_i t_i|<=delta.
The partial derivatives of m_delta are nonnegative and sum to one; only
indices within 2delta of the minimum can have nonzero derivative. If the
minimum is separated from every other entry by more than 2delta, integration
of its affine expression gives m_delta=min_i t_i exactly.

Thus the material is contained in R0<|z|<L0. Its unsmoothed version is this
shell with six disjoint radial cylinder holes removed. On the shell, a tube
constraint can be close to zero only near its own signed axis. If
sigma z_j<=R0/4, its cutoff term is 2L0 and its first term is at least
-a_{j,sigma}/2, so the constraint is bounded positively. In the transition
range R0/4<=sigma z_j<=R0/2, the transverse squared distance on |z|>=R0
is at least 3R0²/4, while a_{j,sigma}<=2h; the first term is then much
larger than delta. Near
the corresponding axis zeta=1. Distinct signed-axis neighborhoods have
fixed separation, so only one tube constraint can be active at a point.
The two sphere constraints cannot both be active since their spheres have
fixed separation one.

At a spherical/cylindrical edge the sphere normal has an axial component
bounded away from zero, while the cylinder normal is transverse. Their
scalar product is O(h); neither a convex combination nor their two-vector
span degenerates. For sufficiently small h these statements remain true
through the entire O(delta) smoothing neighborhood. Hence grad m_delta is
nonzero on its zero set: either a single constraint is active, or a convex
combination of these two independent normals is active. The whole boundary
is a regular compact level set with a definite material side. This proves
smooth embedded one-sided boundary, including every junction.

Here is also the topology, rather than just a picture of it. At fixed
r in [R0,L0], the unsmoothed material section is a sphere minus six disjoint
open caps with radii arcsin(a_p/r). Choose disjoint fixed larger cap charts.
Inside each chart a smooth radial angular change, identity at its outer
edge, sends arcsin(a_p/r) to a fixed small reference radius. Its dependence
on r is continuous and smooth away from the corners. This trivializes the
unsmoothed shell as F times [0,1], where F is a sphere minus six disks.
F is connected. Its double, obtained by joining the two copies along their
six boundary circles, is connected and has Euler characteristic
2 chi(F)=2(2-6)=-8, hence genus five.

Rounding does not change this topology. In each of the twelve disjoint
edge collars, use the two active constraint values as transverse coordinates
(s,t); their independent gradients justify these coordinates. Translation
in direction (1,1) increases both min(s,t) and its smoothed version at unit
speed. For each line parallel to (1,1), the equations min=0 and m_delta=0
have one intersection, displaced by at most delta. Sending these graph
intersections to one another, with an interpolation to the identity outside
the edge collar, is a local homeomorphism of the material with its rounding.
The charts are disjoint and the rest of the boundary is fixed. This supplies
the required topology identification without a singular limit obstacle.

The unsmoothed fluid consists of the ball, six tubes and the outer fluid;
every piece connects through an open tube. Rounding only enlarges this
fluid by the connected corner collars just described, and creates no extra
component. Thus the complete own exterior is connected. The complete
material remains connected by the topology identification.

For small fixed ||B||, ||DT_B-I||_infinity<=C||B||<1/2.
Injectivity follows from the Lipschitz estimate for T_B-I. For each target
y, x=y-(T_B(x)-x) is a contraction equation, proving surjectivity. The
inverse function theorem gives a global smooth inverse. In particular the
map moves the *whole* inner tube and its junction, not just a cavity wall
with disconnected interface data. It is affine on |x|<=R+1/(4k), and
identity for |x|>=R+1/(2k). Its support is separated from S_L; by shrinking
the B ball it maps its supported region into B_L. All topology and the
fixed positive separation from any enclosing wall outside B_L follow.

For the specified Sigma_eta, sum omega_j^4 lies in [1/3,1], hence
|Q|<=1 and its radius is at least L+7pi/(16k). A positive smooth radial
graph is an embedded one-sided sphere; radial segments connect its
interior, and outward radial paths connect its exterior. Thus this is a
complete legal outer body with an explicit positive gap, independently of
any unproved field-matching assertion.

## 2. Full ball kernel and outgoing functional framework

The numerator sin x-x cos x of j1 has derivative x sin x; it is positive
through pi and strictly decreases to a negative value at 3pi/2. Its first
zero R0 is simple and belongs to (pi,3pi/2). At that zero j0=cos R0!=0,
j2=-j0, j3=-5j0/R0 and j4=(1-35/R0²)j0, none zero. The elementary bound
pi<16/5 gives R0<24/5 and R0²<30. In a spherical harmonic degree l>=5,
the radial energy identity for a Dirichlet k² eigenfunction would give

    integral_0^R (r²|u'|²+l(l+1)|u|²)dr
             =k² integral_0^R r²|u|² dr,

which is impossible since l(l+1)>=30>k²R². For l<=4 the H¹-regular radial
solution is j_l(kr), so only l=1 occurs. The complete kernel is exactly
span(phi_1,phi_2,phi_3). Compactness of H¹_0(B_R) in L², for example by
zero extension to a fixed cube and its Fourier tail estimate, gives a
positive spectral gap from the rest of the full Dirichlet spectrum.

For clarity, the outgoing facts used below involve all angular degrees.
On S_T the DtN multiplier in degree l is
lambda_l=k (h_l^{(1)})'(kT)/h_l^{(1)}(kT). The Wronskian
j_l y_l'-j_l' y_l=1/z² gives both nonzero denominators and
Im lambda_l=1/(kT² |h_l^{(1)}(kT)|²)>0. The finite radial formula

    h_l^{(1)}(z)=e^{iz} sum_{a=0}^l
      i^{a-l-1}(l+a)!/[2^a a!(l-a)!] z^{-a-1}

gives lambda_l=-(l+1)/T+O((l+1)^{-1}) at fixed kT. One way to control
the tail is to factor out -i(2l-1)!! z^{-l-1}e^{iz}; the remaining
polynomial has coefficients (-iz)^m/m! times
product_{a=0}^{m-1} 2(l-a)/(2l-a), and differs from e^{-iz} by O(1/l)
on each fixed complex disk, with the same derivative estimates by Cauchy's
formula. This also gives factorial decay of 1/h_l^{(1)}(kT).

Consequently Lambda_k-Lambda_0 is compact from H^{1/2} to H^{-1/2},
where Lambda_0 has multiplier -(l+1)/T. The form

    Q_B(u,u)=integral A_B grad u·grad conjugate(u)
                       -<Lambda_0 Tr_{S_T}u,Tr_{S_T}u>

is uniformly coercive on H¹(B_T). To see the lower bound, a sequence of
unit H¹ norm whose gradients and outer traces tend to zero has, by L²
compactness, a constant limit with zero outer trace, a contradiction.
The remaining mass form and outgoing multiplier difference are compact.
Restrictions to a closed subspace are therefore Fredholm of index zero.
This can be seen directly after identifying the subspace with its dual by
Q_B: it is I plus a compact operator, approximable by finite rank operators.

A homogeneous outgoing zero-wall solution on a connected own fluid is zero:
its imaginary energy identity gives zero positive outgoing flux, so every
outer spherical coefficient is zero, and interior unique continuation
propagates zero. For this constant-coefficient equation, unique continuation
follows from analyticity: e^{kt}u(x) is harmonic in one extra variable.
This proves fixed-geometry existence by the same Fredholm alternative.
The factorial tail proves bounded fixed-sphere maps to every C^m far-field
norm and the Rellich implication. Interior elliptic estimates on any fixed
fluid collar follow by localization and the constant-coefficient equation;
no uniform boundary estimate at a shrinking lip is used.

## 3. Uniform inverse after removing the entire resonance

Let V_0 be the functions vanishing in the whole shell R<r<L. The global
H¹ condition forces zero traces on both spheres, so

    V_0=H¹_0(B_R) direct-sum H¹_{S_L=0}(B_T minus closure(B_L)),

with zero extensions. V_0 is contained in every V_h. Every H¹-bounded
sequence u_h in V_h with h->0 has weak limits in V_0: a compact subset of
the shell away from the six axes is eventually material, uniformly for beta
in its compact box; the axes have measure zero. The ambient H¹ condition,
not a claim of continuation through the solid, retains the zero traces.

On W_0=V_0 intersect ker ell, the form at B=0 has zero kernel. Its cavity
part is orthogonal to the entire eigenspace. Testing against the excluded
phi_j gives zero automatically by their eigenfunction identity, so a
restricted null vector is a full cavity eigenfunction, and is zero. Its
exterior part vanishes by filled-ball outgoing uniqueness. Index zero gives
an inverse.

Suppose W_h inverses were unbounded. Select normalized approximate null
vectors u_n, h_n->0, whose restricted dual residuals tend to zero. A weak
limit lies in W_0; testing every fixed W_0 vector identifies it as zero.
Testing the approximate equation with conjugate(u_n), the compact part
tends to zero, while Q_0 is uniformly coercive. This contradicts unit norm.
Uniformity in beta follows by the same sequential argument. A fixed small
B ball is then handled by the Neumann series, since the pulled-back forms
change in operator norm by O(||B||), uniformly in h,beta.

The lift and complementary equations are therefore solved on the complete
W_h. Differentiating in B on this fixed space and using the uniformly
bounded coefficient derivatives proves uniform first and second lift
derivative bounds in H¹. These estimates keep every complementary mode.
There is no inverse of the entire resonant problem in this argument.

## 4. Aperture residual bounds and exact real tuning

The intersection of S_R with the fluid is contained in six caps of area
O(h²); the smoothed edge only enlarges their radius by O(h²). For t in V_h,
the trace on the rest of S_R is zero. The fixed-sphere trace embedding
H¹(B_T)->H^{1/2}(S_R)->L^4(S_R) and Holder give

    |integral_{caps} q omega_j t| <= C h^{3/2} ||t||_{H¹}.       (4.1)

The L^4 trace inequality can also be obtained in fixed flattened sphere
charts from the Fourier H^{1/2}(R²) Sobolev inequality; its constant has
no shrinking-domain dependence. Integrating phi_j by parts in B_R gives
exactly B_0(phi_j,t)=integral_{S_R}q omega_j t. Set R_j(t) equal to this
functional. If z_j=w_j-phi_j, its complete W_h equation is

    B_0(z_j,t)=-R_j(t).

Thus ||z_j||<=C h^{3/2}. Since B_0(phi_i,phi_j)=0,

    Z_ij=B_0(w_i,phi_j)=R_j(z_i),       ||Z(h,beta,0)||<=C h³. (4.2)

This is an absolute upper bound. It neither asserts a negative leading
coefficient nor uses a thin-torsion asymptotic.

Differentiation of the Schur matrix gives the exact identity

    D_B Z[H]_ij=(D_B B_B[H])(w_i,w_j),                         (4.3)

because both differentiated lifts have zero moments and their pairings
with any lift vanish. The bounded second derivatives give a uniform
quadratic Taylor remainder. At B=0 replace w_i,w_j by phi_i,phi_j in
(4.3); (4.1) makes the error O(h^{3/2})||H||.

To evaluate the limit derivative, put V(x)=chi(kr)Hx. The differentiated
volume integrand for two cavity Helmholtz functions u,v is the divergence
of

    V(grad u·grad v-k²uv)-(V·grad u)grad v-(V·grad v)grad u.

Expansion verifies this identity using Delta u=-k²u and Delta v=-k²v.
Since u=v=0 on S_R, the boundary flux is
-(V·nu) partial_nu u partial_nu v. Therefore

    L(H)_ij=-R³ q² integral_{S²}(omega^T H omega)omega_i omega_j
            =-c0(2H_ij+tr(H)delta_ij).

The fourth spherical moment is 4pi/15 times the sum of the three Kronecker
products. Evaluating the same derivative at H=I by uniform cavity scaling
gives -2k²I, hence c0=2k²/5. Its inverse is

    L^{-1}(Y)=-(5/(4k²))Y+(tr(Y)/(4k²))I.                     (4.4)

Let F_h(B)=Re Z(h,beta,B), L_h=DF_h(0). Equations (4.2)--(4.4) give
uniformly bounded L_h^{-1}, ||F_h(0)||<=C h³ and

    F_h(B)=F_h(0)+L_h B+R_h(B),
    ||R_h(B)||<=C||B||²,       ||DR_h(B)||<=C||B||.

For ||M_h||<=C0 h³ solve

    B=L_h^{-1}(M_h-F_h(0)-R_h(B)).                            (4.5)

On a ball of radius C1 h³, a sufficiently large fixed C1 makes the map
invariant, and its Lipschitz constant is at most C h³<1/2. The contraction
limit is a real symmetric B_h satisfying F_h(B_h)=M_h **exactly**. This
absorbs all polynomial and exponentially small real corrections at once.
The construction did not prescribe the closed spectrum as a second target.
At these roots, the lift bound is still C h^{3/2}, since
||w(B_h)-w(0)||<=C||B_h||.

For two targets in this ball, subtract their equations and absorb the
quadratic remainder to get

    ||B_h(M)-B_h(N)||<=C||M-N||.                              (4.6)

In particular M=t_h²A with bounded A and t_h²=o(h³) changes B from the
zero-real-part root by O(t_h²), and the full fixed-collar and C^m far-field
columns by O(t_h²), using the differentiated full-space equations.

## 5. Complete complementary field, loading and volume forcing

Let L_e(t) be the exact boundary load
<partial_r p_e-Lambda_k p_e,Tr_{S_T}t> on S_T. Define v_{h,e} in W_h by
B_B(v_{h,e},t)=L_e(t) for t in W_h. The filled-ball total field V_e, zero
extended in B_L, belongs to W_0 subset W_h. Integration in the annulus gives

    B_B(V_e,t)=L_e(t)-integral_{S_L} partial_nu V_e t.          (5.1)

T_B is identity on the support of V_e. The last integral is supported in
the six exterior caps, and partial_nu V_e is uniformly smooth in e on the
fixed sphere. The same L^4 trace estimate proves

    ||v_{h,e}-V_e||_{H¹(B_T)}<=C h^{3/2}.                     (5.2)

On fixed external collars the difference is homogeneous, so localization
gives every fixed H^m bound with the same rate. The far-field difference is
the outgoing one, since the incident planes cancel. It has the same rate
in every fixed C^m norm via a fixed outer sphere.

Every t in V_h has t-sum_j ell_j(t)phi_j in W_h. Consequently

    B_B(w_i,t)=sum_j Z_ij ell_j(t).                           (5.3)

In physical coordinates this says, with rho_j=J_B^{-1}phi_j composed with
T_B^{-1}, supported in (I+B)B_R,

    -(Delta+k²)w_i^{phys}=sum_j Z_ij rho_j.                   (5.4)

Thus a lift is an outgoing zero-wall *volume-forced* function. It is never
called a homogeneous total field. Moment decomposition of the actual total
solution and (5.3) give

    U composed with T_B=sum_i alpha_i w_i+v_{h,e},
    Z alpha=b_h(e),       b_{h,j}(e)=L_e(w_j).                (5.5)

Symmetry of the full outgoing form and its DtN makes the last load
integral_{S_T}(w_j partial_r p_e-p_e partial_r w_j). The exterior outgoing
representation with Phi_k=e^{ik|x-y|}/(4pi|x-y|) gives, on taking its far
field at -e,

    b_{h,j}(e)=4pi f_j(-e).                                  (5.6)

This uses only the source-free region outside S_T, so no cavity forcing
term has been silently dropped. If Z alpha=0 then w alpha is homogeneous
on the full own fluid by (5.4), hence zero by outgoing uniqueness, and its
moments give alpha=0. This proves the exact finite-h invertibility used in
(5.5), without a uniform resonant inverse bound.

Testing (5.3) against conjugate(w_j) and polarizing the radiation flux gives

    (Z_ij-conjugate(Z_ji))/(2i)
                    =-k integral_{S²} f_i conjugate(f_j).    (5.7)

Z is complex symmetric, so the matrix in this Gram identity is real
symmetric; it agrees with the usual operator Gram F_h^*F_h. All cross
terms are retained, with ordinary spherical area 4pi. In FF4 convention
the Gram coefficient is k/(16pi²).

## 6. What exact tuning already does for the original source

Set M_h=0. Then Z=-ikG_h. If G_h a=0, (5.7) gives F_h a=0 and Za=0.
The preceding uniqueness proof forces a=0. Thus G_h>0 for every positive h.
From (5.6), and the reality of G_h,

    integral_{S²} b_h(e)b_h(e)^* de=16pi² G_h.

The actual coefficients alpha=(i/k)G_h^{-1}b_h therefore satisfy

    integral alpha(e)alpha(e)^* de=(16pi²/k²)G_h^{-1}.

Taking the trace after multiplication by G_h proves (S1). The continuous
function e -> ||F_h alpha(e)||² has average 12pi/k²; since S² is connected
it takes that value somewhere. This chooses a real physical direction,
not a modal vector. Rotation O_h e_h=d retains k,d and the coefficient-one
incident plane. By (5.2), the ordinary scattered far-field difference from
the filled ball has norm sqrt(12pi)/k+o(1) at these directions. The FF4
difference is 4pi times that norm. This is actual total radiation at finite h,
independent of any proposed leakage prefactor.

Replacing G_h in the trace by G_h^ev=F_h^*Pi_ev F_h proves (S2).
Since 0<=G_h^ev<=G_h, theta_h lies in [0,3]. If theta_h>=theta_*>0, some
direction has even resonant radiation norm at least sqrt(4pi theta_*)/k.
This is a sufficient exact source criterion. This identity alone does not
verify it for the unequal ports; sections 10A--11 establish the stronger
full-column limit and an even lower bound. Nonzero theta_h at each h alone would not give a uniform
lower bound, and no claim that the average criterion is necessary for an
exceptional sequence of directions is made.

Also, a far-field lower bound only gives a lower bound for a surrounding
Dirichlet trace through the bounded trace-to-far-field map. It supplies no
upper bound for the near field. Thus (S1) is not the requested full-collar
source model and is not an outer zero-wall seed.

## 7. Full exterior Poisson reduction and exact error size

The physical lifts are homogeneous for r>L. Since T_B is identity there,
their traces g_{h,j} on S_L vanish outside six caps E_{p,h}. Their radii
are at most a_p/k+C h²/k. All higher derivatives of the filled-ball Poisson
kernel in its boundary variable are bounded in H^m(K) for any fixed full
exterior collar K. For a real orthonormal spherical harmonic basis the
kernel and its ordinary far field are

    P_{L omega_a}(r omega)=L^{-2} sum_{l,m}
      [h_l^{(1)}(kr)/h_l^{(1)}(kL)]Y_lm(omega)Y_lm(omega_a),
    p_{L omega_a}^infinity(theta)=(kL²)^{-1} sum_{l,m}
      [(-i)^{l+1}/h_l^{(1)}(kL)]Y_lm(theta)Y_lm(omega_a).

The first series converges with all needed derivatives on r>=L+c, the
second factorially. These are complete kernels, not truncated fields.
Uniqueness of the exterior Dirichlet problem yields the exact integral
formulas in S.md. Since phi_j has zero S_L trace, (4.1)--(4.5) and the
fixed trace theorem give ||g_{h,j}||_{L^4(S_L)}<=C h^{3/2} and

    ||g_{h,j}||_{L¹(S_L)}<=C h³.                             (7.1)

For any cap center y_p, use the fundamental theorem of calculus along
short sphere arcs to bound ||P_y-P_{y_p}||_{H^m(K)} by C_K h; the same
bound holds for p_y^infinity in C^m(S²) and L²(S²). Therefore, with the
actual complex masses m_{p,j},

    ||w_j^{phys}-sum_p m_{p,j}P_{y_p}||_{H^m(K)}
       +||f_j-sum_p m_{p,j}p_{y_p}^infinity||_{C^0 intersect L²}
       <=C_K h ||g_{h,j}||_1 <=C_K h^4.                     (7.2)

This supplies, in particular, ||f_j||_{C^m}<=C h³ and G_h=O(h^6)
at the tuned roots. By itself it does not supply a positive lower width or
its exponential scale; section 10A supplies the needed improvement.

The quantitative loss in trying to use (7.2) for the proposed scale is
explicit: h^4/(h³e^{-mu/h})=h e^{mu/h}->infinity. Likewise (7.1) divided
by that scale only gives e^{mu/h}. These bounds do not say the actual
remainders grow; they say these algebraic estimates do not control them.
Once (AP) is proved in section 10A, the first bound in (7.2), before replacing
||g||_1 by h³, is O(h t_h), and its masses give the desired full columns
with relative o(1) errors. This is a sufficient aperture interface; more
delicate distributional estimates could replace it.

## 8. The canonical full cells and their determined coefficient

This calculation fixes the cell constant. Its identification with the actual
finite-h trace is proved separately in section 10A. Let D be the unit disk, psi_1 its positive
normalized ground eigenfunction, and mu its square-root eigenvalue. Work
on the energy trace space X=H^{1/2}_{00}(D), understood as the traces on
the separating disk of finite-energy zero-wall functions in a half-space
joined to a half-cylinder. The transverse spectral operator D0 has form

    <D0 f,f>=sum_n sqrt(lambda_n)|<f,psi_n>|²,

and the half-space operator Lambda has form equal to the Dirichlet energy
of the harmonic extension of the zero extension of f to the plane. Both
are positive; their sum is coercive in this energy trace norm. The linear
functionals 1 and psi_1 are continuous there by the trace inequality on a
fixed unit neighborhood and the homogeneous Sobolev inequality. Thus the
two equations defining f_in and f_out in (S3) have unique real solutions.

In the entrance domain {s<0} union {|z'|<1}, the harmonic field with
linear behavior -s in the half-space and finite-energy correction has
trace f_in on the disk. The derivatives at the disk are
-1+Lambda f_in on the half-space side and -D0 f_in on the tube side.
Matching them gives (D0+Lambda)f_in=1. Its correction is the finite-energy
solution with positive disk source; testing its negative part proves
nonnegativity, and the nonzero disk source plus interior maximum principle
proves positivity in the connected cell. Hence A_in=<f_in,psi_1>>0.

In the exit cell {s>0} union {|z'|<1}, prescribe the incident growing
tube mode e^{-mu s}psi_1 for s<0 and a finite-energy reflected correction.
If its trace is f_out, the derivative from the tube equals
D0 f_out-2mu psi_1, since the reflected modes decay towards s=-infinity.
The half-space derivative is -Lambda f_out. Matching gives
(D0+Lambda)f_out=2mu psi_1. Self-adjointness of this positive energy form
now gives the exact reciprocity identity

    <1,f_out>=2mu <(D0+Lambda)^{-1}1,psi_1>=2mu A_in.          (8.1)

The half-space Poisson kernel in three dimensions is
s/(2pi(s²+|z'|²)^{3/2}). Its far expansion for compactly supported trace
has coefficient M_out=integral_D f_out. This verifies the normalization of
the candidate exterior point Poisson kernel. Since the physical incident
cavity slope is q sigma delta_ij and the unit-cell entrance is -s,
the candidate entrance factor is -q/k, and the physical mouth area adds
k^{-2}. Thus gamma=-(q/k³)A_in M_out, exactly as (S3).

No transverse mode was dropped in D0 and no planar mode was dropped in
Lambda. The scalar constant is fixed and nonzero. The uniform identification
of these cell traces in the actual six-port complex outgoing problem after
exponential transport is the content of section 10A.

## 9. Tube actions and the precise transfer problem

At B=0 there is an exact circular cylinder in each passage for
R0+2h²<s<L0-2h². Its length is ell_h=1-4h². For every unit-disk
Dirichlet eigenpair (lambda_n,psi_n), the dimensionless Helmholtz equation
has rate kappa_n=sqrt(lambda_n/a_p²-1) and its two-end DtN block is

    kappa_n [[coth(kappa_n ell_h),-csch(kappa_n ell_h)],
             [-csch(kappa_n ell_h),coth(kappa_n ell_h)]].      (9.1)

The exact operator is the infinite direct sum on the energy trace space.
For n=1,

    kappa_1 ell_h=mu/h-mu beta_p+O(h).                       (9.2)

At B_h=O(h³), T_B moves a tube centerline by O(h³) and changes its speed
and the metric of its transported transverse sections by O(h³), uniformly
along the fixed length. The min-max comparison of transverse energies
gives a relative O(h³) change of their frozen first square-root eigenvalue.
Its integral along the centerline therefore changes by O(h³/h)=O(h²).
At either junction the scaled displacement is O(h³/h)=O(h²), and the
original smoothing scale divided by h is O(h). Outer junctions are fixed.
Thus the limiting unit cells and the geometric action differences are
unchanged. This is solely a statement about the geometry/frozen action.
The deformed tube is not an exact cylinder, and (9.1) is **not** its exact
DtN after tuning.

To exhibit the complete transfer interface without suppressing any term, cut each
tube at the two transported disks corresponding to the endpoints above.
Let xi_i,xi_o denote the complete inlet and outlet traces, in all six
H^{1/2}_{00} spaces. Let T_{ab}(h,B) be the blocks of the exact DtN of
the six deformed finite tube interiors. Their bounded Dirichlet problems
are coercive for small h by transverse Poincare, also after the small
diffeomorphism. Let N_out be the complete outgoing DtN of the exterior
piece including every actual curved/smoothed outer junction; it is a full
six-by-six matrix of operators, with off-diagonal port interactions. Let
E_out map xi_o to its trace on S_L through that exterior problem. Then
flux matching gives exactly

    (T_oo+N_out)xi_o=-T_oi xi_i,
    g=E_out (T_oo+N_out)^{-1}(-T_oi)xi_i.                    (9.3)

The inverse exists at each h because the capped exterior-with-stubs has
connected fluid and outgoing uniqueness. Equation (9.3) alone supplies
no claimed uniform *exponentially normalized* norm for it. The inner traces
xi_i are those of the actual moment lifts, with the source (5.4), not
independently prescribed endpoint data. The interior moment complement
and all inner port interactions are thus still part of the problem.

To conclude (AP) one needs a uniform leading rank-one transmission in each
long passage inside (9.3), compatible with the h-scaled inlet slopes,
the common outgoing cell, and the all-mode remainder. The literal local
coefficient required is gamma sigma delta_ij exp(mu beta_p); for i!=j,
the whole cross-column contribution must be o(t_h), not merely small in
an absolute norm. The finite outer interaction is part of N_out and cannot
be omitted on the ground that the apertures are far apart.

## 10. Why the direct literature transfers are insufficient

**Attempt A: ordinary compactness, small aperture residuals and logarithmic
widths.** Sections 3--7 yield exact tuning and full algebraic error bounds.
DGM 1504.05425v1 Theorem 2.2 and Remark 2.3 give
epsilon log|Im rho(epsilon)| -> -2mu length for a single straight neck
and ground cavity mode. DGM 1709.00894v1 Theorem 2.1 gives the same
logarithmic conclusion for a simple excited cavity eigenvalue whose
junction avoids the closure of its interior nodal set. These are
complex-resonance statements, with their own normalization. The latter
paper's section 4 compares separated resolvents and cavity eigenfunctions;
the former's section 6 retains all tube modes and uses positivity to
exclude too-small transmission. Neither statement gives a relative
prefactor for the present real-frequency three-moment forced columns.
Even for an applicable simple mode, a logarithmic bound cannot determine
a polynomial factor or a finite nonzero opposite-port ratio. This attempt
does not reach (AP), as quantified after (7.2).

**Attempt B: the exact AFT prefactor and a direct port elimination.**
AFT 1302.2865v1 Theorem 1.3 is stronger than logarithmic tunnelling. In
their two half-spaces joined by one straight disk tube of length one, let
p be a real nonnegative bounded C¹ weight in L^{N/2}, with the specified
integrable derivatives, zero in a fixed neighborhood of both junctions
and throughout the tube. Assume a simple weighted eigenvalue in the
source half-space, absent from the receiving half-space spectrum, and a
nonzero first normal derivative of its real eigenfunction at the junction.
For the real normalized weighted eigenfunction u_epsilon converging to
that source eigenfunction, their theorem gives

    epsilon^{-N} exp(sqrt(lambda_1)/epsilon) u_epsilon -> C U

strongly in every exterior finite-energy space H_t^- and in C² on fixed
receiving-half-space annuli. U is the uniquely normalized singular
weighted solution there; C is the product of the entrance fundamental
projection, exit-cell singular coefficient and the source derivative.
This is an actual relative full-field result for its hypotheses.

Its proof supplies the relevant route: local entrance blow-up, normalized
transverse-mode dominance (Lemma 3.1/Corollary 3.2), exact first-mode ODE
and reflected coefficient comparison (Proposition 3.3), complete exit-cell
normalization (Propositions 3.6 and 3.8), and matching to a fixed receiving
field (Proposition 3.9). Sections 8--9 above reconstruct the cell and tube
algebra relevant here. A Helmholtz mass in a still straight tube merely
replaces mu/a by sqrt(mu²/a²-1); it is not itself a reason to reject the
mechanism.

The first step of that proof which requires a replacement for this object is the
**receiving-side energy bound after normalization by the exponentially
small tube trace**. In AFT Lemma 3.1, (53)--(58) bound that energy using
a real Almgren quotient and the receiving-side weighted spectral
separation; Propositions 3.4--3.6 retain the corresponding normalized exit
profile. The present functions are complex outgoing lifts with (5.4),
multiple coupled ports, nonzero wave number, and noncylindrical tuned
inner segments. A finite-h inverse or the unnormalized inverse in section
3 is not this normalized estimate. A bounded exterior truncation removes
infinite radiating energy, but leaves its full complex DtN and all six
port couplings in (9.3); no positive real Almgren quotient has been
established for that system. One can instead try to prove a scaled
coercive limit for its full end admittance and a relative perturbation
estimate for T_oi. That is a concrete alternative proof obligation,
not a consequence already contained in the paper.

AO 2301.11729v2 Theorems 1.3, 1.6, 2.8 and Lemma 3.4 concern bounded
Dirichlet domains with a flat attached sealed tube, including multiple
eigenvalues and torsion energy blow-up. Their method motivates the
entrance energy scale and the cell form. It does not provide the missing
outgoing receiving-side normalization. The present exact tuning did not
need its signed leading shift, and that shift is not asserted as an
imported theorem for six curved mouths.

**Stress tests.** No counterexample to (AP) for the specified actual body
has been found. The immediate logical shortcuts do have countermodels:
t_h and 2t_h have the same h-logarithm but different relative coefficients;
more generally multiplication by h^r or exp(sin(1/h)) preserves that
logarithmic limit. Opposite multipliers can cancel prescribed exp(mu beta)
weights without changing the log scale. These are scalar logical tests,
not claimed physical solutions. Also a bounded absolute B derivative is
consistent with f(B)=t_h f_0+B f_1; its O(h³) change at B_h can overwhelm
t_h. This refutes inference from that derivative bound alone, without
claiming this affine example is a radiation column of our body. Finally
nonzero finite-h even fractions theta_h=h pass pointwise nonvanishing
but fail the required uniform original-source lower bound.

Thus these two direct transfers alone leave the normalized end transfer open.
The fixed-cavity negative-Schur objection is not the obstruction in this
permitted family: section 4 actually retunes it. Nor is lack of total
original-plane excitation the obstruction: section 6 computes it exactly.
The following independent argument supplies the missing estimate; no
unproved extension of the quoted theorems is invoked.

## 10A. Receiving solutions, exponential transport, and actual relative columns

Throughout this section use dimensionless z=kx, so the equation outside the
cavity is Delta_z w+w=0. Constants can depend on the fixed k. Write
u_j(z)=w_j^{phys}(z/k) when B is real, and use the corresponding pulled-back
function when B is complex. The parameter h is still dimensionless. Fix a
number M>4 and cut each reference cylinder at axial distances Mh from its
inner pole and Mh from its outer pole. For all sufficiently small h both
cuts and an h-neighborhood of each lie in the exact cylindrical part. The
six between-cut lengths are all ell=1-2Mh. At the outer cuts T_B is identity.

### 10A.1. A uniform positive real energy on the receiving solution space

Let X_h^out be the bounded exterior portion from the six outer cuts to S_T,
including the six terminal stubs and every actual smoothed outer junction.
For any admissible H^{1/2}_{00} traces on the cut disks let u be its homogeneous outgoing solution,
zero on the material wall. Denote its full sesquilinear form by a_out. For
all sufficiently small h, uniformly in beta,

    Re a_out(u,u) >= c ||u||_{H¹(X_h^out)}².                  (10A.1)

This is an estimate on these actual solutions, not on arbitrary test
functions in the exterior. Its proof is as follows. Extend u through each
cut by reflection in a cylindrical strip of length h, and multiply the
reflected part by a cutoff vanishing one further h inward. The side-wall
Dirichlet condition and transverse Poincare inequality control the cutoff
gradient: h^{-2} integral_strip |u|² <= C integral_strip |grad u|².
Zero extension through the remaining material produces an H¹ function
on a fixed ambient ball, with norm bounded by C_M ||u||_{H¹(X_h^out)}.
The same construction bounds the extended gradient by the original
gradient. Thus gradient plus outer sphere trace controls the H¹ norm
uniformly, by the fixed ambient Poincare/trace argument of section 2.

If (10A.1) failed, normalize such solutions to H¹ norm one and take
h_n->0. Their extensions have a weak H¹ limit supported outside B_L,
with zero trace on S_L. On every compactly supported test away from the
six limiting mouth points the limit solves the homogeneous exterior
equation and its complete outgoing S_T condition. These tests are dense
in the appropriate zero-wall energy space: remove a ball of radius r
about each point by a cutoff whose squared gradient integral is O(r),
first for smooth tests and then by approximation. Hence the limit solves
the entire filled-ball outgoing Dirichlet problem and is zero.
The compact mass term and Lambda_k-Lambda_0 term tend to zero on this
sequence. The positive reference gradient/outer-trace form, however,
is bounded below by a uniform positive multiple of its unit H¹ norm.
This contradiction proves (10A.1). The compactness argument also proves
uniformity over beta sequences in their compact box. In particular it
retains every exterior interaction and every outgoing low mode.

### 10A.2. An exponential upper bound, also in a complex B neighborhood

For fixed h,beta the pulled-back complementary equation is holomorphic
in the six complex entries of symmetric B in a fixed small complex ball.
Indeed J_B and A_B are holomorphic there, and the complete W_h inverse
persists by the same norm-small Neumann series. This is an auxiliary
analytic operator family, not a family of complex physical bodies. Its
lift bound for ||B||<=c0 h² is

    ||w_j(B)-phi_j||_{H¹} <= C(h^{3/2}+||B||)<=C h^{3/2}.     (10A.2)

In a cylinder neighborhood of each inlet cut phi_j=0. Rescale this
neighborhood by h and the function by h^{-1}. Transverse Poincare and
(10A.2) bound its H¹ norm on a fixed cylinder. The rescaled complex
coefficients are uniformly strongly elliptic and have bounded fixed
derivatives, since they differ from identity by O(h²) and chi varies on
a fixed physical scale. Interior and zero-side-wall elliptic estimates on
a smaller strip bound H². Consequently the full inlet boundary flux obeys

    |integral_cut (A_B grad w_j·n) conjugate(w_j)|<=C_M h³.    (10A.3)

This includes all transverse modes. It does not assume an inlet trace is
the fundamental mode.

Choose C_* greater than mu max_{beta,p} beta_p+2, enlarging it for the
fixed coefficient constants if necessary, and put b_h=mu/h-C_*>0.
On every between-cut tube use the real weight exp(b_h s), where s=0 at
its inlet cut. On the entire receiving piece use the same constant weight
exp(b_h ell). It is a single continuous piecewise smooth weight, with
matching values at all six outlet cuts. Let v be weight times w_j.
Integrate the homogeneous pulled-back equation over the tubes and receiving
piece, with test weight² conjugate(w_j), retaining the exact outgoing
boundary form. Internal conormal terms cancel. The inlet flux is (10A.3).
For real identity coefficients the tube integrand becomes exactly
|grad v|²-(1+b_h²)|v|². For the complex metric its real part differs by
at most C||B||(|grad v|²+(1+b_h²)|v|²), by expansion of the two weighted
gradients. Transverse Poincare in the radius-a_p disk gives

    (1-Cc0h²)mu²/a_p²-(1+Cc0h²)(1+b_h²) >= c/h,             (10A.4)

for small h. In fact mu/a_p=mu/h-mu beta_p+O(h), so the positive
1/h margin is uniform; the complex metric loss in (10A.4) is only O(1).
The axial energy is nonnegative after the same small perturbation. The
receiving part has B=0 and, by (10A.1), contributes at least
c exp(2b_h ell)||w_j||²_{H¹(X_h^out)}. We conclude

    ||w_j||_{H¹(X_h^out)}<=C_M h^{3/2}exp(-mu/h),
                     ||B||<=c0 h².                         (10A.5)

The finite factor exp(C_*+2Mmu+O(h)) is included in C_M. No loss
exp(delta/h) remains. The construction of the receiver extension and the
fixed S_L L^4 trace estimate now give

    ||Tr_{S_L} w_j||_1<=C h³ exp(-mu/h)=C t_h.               (10A.6)

The complete Poisson formula gives, for every fixed collar K and m,

    ||w_j||_{H^m(K)}+||f_j||_{C^m(S²)}<=C_{K,m}t_h           (10A.7)

throughout this complex B ball. These estimates include the true smoothed
ends: they are in X_h^out, not removed from the form. The tube weighting
is applied only where the reference geometry is exactly cylindrical.

### 10A.3. Entrance normalization at B=0

Fix a mouth p=(i,sigma). Blow up about its inner pole with scale a_p,
using the axial coordinate increasing towards the exterior. At B=0,
the correction w_j-phi_j, extended through the material by zero and
across S_T by a fixed bounded extension followed by a cutoff, has squared
gradient norm O(h³), by (4.1). Dividing its value by h and rescaling space by h
therefore gives a uniformly bounded homogeneous D^{1,2}(R³) family;
the L^6 bound follows from the same scaled Sobolev inequality. Replacing
h by a_p changes these bounds by 1+o(1).

Every weak limit vanishes off the limiting entrance cell, because compact
subsets of its complement are eventually solid. The zero-wall energy
space on that cell is obtained by smooth compact tests: away from the
edge the domains converge smoothly, and a shrinking neighborhood of the
edge can be removed in the energy approximation of a fixed smooth test.
Equivalently, first use tests compactly inside the open limiting cell,
and the zero-extension characterization of D^{1,2} on this Lipschitz cell.
The actual rounding width divided by a_p is O(h), and the sphere graph
in these coordinates has C¹ size O(h) on each fixed compact set.
Thus it introduces no different limit domain or boundary trace.

The rescaled zero-extended phi_j tends to
(q/k)sigma delta_ij min(s,0). The rescaled homogeneous equation for w_j
has a mass coefficient O(h²). Its volume forcing from (5.4) tends to
zero locally: Z=O(h³) here and the smooth cavity functions vanish to
first order at the pole. Hence the limit is harmonic, with precisely
that linear half-space behavior and a finite-energy correction.
The unique cell problem of section 8 identifies it as

    h^{-1}w_j(inner pole+a_p z)
       -> -(q/k)sigma delta_ij Phi_in(z).                   (10A.8)

All unit factors tend to one since a_p/h->1. The uniqueness removes
subsequence dependence. On any fixed positive cylinder slice s=M,
compactness of the H¹ trace into L² and the fixed smooth-cylinder
elliptic estimates give convergence of the fundamental projection and
bounded complete H^{1/2} traces. In particular the first decaying-mode
coefficient, measured from the inner pole, divided by h tends to
-(q/k)sigma delta_ij A_in. No uniform boundary regularity at the rounded
lip has been invoked.

### 10A.4. All-mode transport to the receiving cell at B=0

On each actual exact cylinder the complete expansion has coefficients

    u_n(s)=A_{n,h}exp(-kappa_n s)
                     +C_{n,h}exp(kappa_n(s-1)),             (10A.9)

where s is axial distance from the inner pole and
kappa_n=sqrt(lambda_n/a_p²-1). Both endpoint traces are those of the
actual lift. The inlet scaled energy bounds and (10A.5) at the outlet
bound the coefficients in their energy-weighted sequence spaces.
Solving the two endpoint equations in (10A.9) shows that the reflected
part contributes o(h) at the inlet; its round-trip factor is exponential.
Thus (10A.8) determines A_{1,h}/h with the limit just stated.

For completeness the higher-mode control here is an operator estimate,
not termwise omission. Between two cuts separated by ell>1/2 the
off-diagonal cylinder block, after the natural energy trace scaling, has
multipliers kappa_n csch(kappa_n ell). Removing the first eigenspace,
its norm relative to the first exponential is bounded by a polynomial
in h^{-1} times

    exp(-(sqrt(lambda_2)-mu)(1-2Mh)/a_p),                   (10A.10)

which tends to zero. The energy weights cancel the extra kappa_n factors;
the remaining supremum over all n is bounded by the first available gap
for small h. The same estimate applies on every fixed scaled exit
slice. Thus every incoming growing mode at the exit other than the
fundamental has zero normalized limit. Reflected modes are not deleted.

Normalize the receiving field by h exp(-mu/h), and blow up the p-th
outer mouth by a_p. From (10A.5), its Dirichlet energy is bounded on the
whole receiving half-space and each fixed portion of its tube. A cutoff
in a fixed physical annulus beyond S_T, using its exact outgoing extension,
gives a global D^{1,2} bound for the needed receiver extensions; the
cutoff escapes to infinity under blow-up. The other five mouths escape
to infinity too. Their possible effects remain in the energy bound;
they cannot generate a nonzero zero-trace finite-energy harmonic
addition in the limiting half-space.

The local limit solves the harmonic exit-cell problem, including the
zero wall and its limiting disk. In the tube its only growing component,
by (10A.8)--(10A.10), is

    -(q/k)sigma delta_ij A_in exp(mu beta_p)
                                  exp(-mu s)psi_1(z').      (10A.11)

Here exp(-kappa_1)/exp(-mu/h)->exp(mu beta_p). Every other tube
component decays towards s=-infinity. Their finite energy follows from
the complete trace norm on one fixed slice and the decaying modal series.
The half-space component has finite Dirichlet energy by (10A.5).
Subtracting two candidate limits would therefore give a zero-wall
finite-energy harmonic function on the entire exit cell. Testing it
against itself by cutoffs proves it is zero. The unique limit is
[-(q/k)sigma delta_ij A_in exp(mu beta_p)] Phi_out.

The scaled spherical aperture trace converges in L² on fixed disks:
bounded ambient H¹ gives compact trace in L², the sphere is a C¹-small
graph, and its part beyond the limiting disk has vanishing area and a
uniform L^4 trace bound. This also handles the O(h)-scaled rounded rim.
Restoring physical surface measure gives

    t_h^{-1} integral_{E_{p,h}}g_{h,j}dS
        -> -(q/k³)sigma delta_ij A_in M_out exp(mu beta_p)
         = gamma sigma delta_ij exp(mu beta_p).              (10A.12)

Together with (10A.6), this proves (AP) at B=0. The proof used all six
columns and all ports simultaneously through the receiver estimate.
Uniformity in the compact beta box follows by taking an arbitrary beta
sequence, extracting its convergent subsequence, and repeating these
unique-limit arguments; the displayed weights vary continuously.

### 10A.5. Relative stability under the actual affine tuning

The collar and far-field maps in (10A.7) are Banach-valued holomorphic
functions of the six complex B entries. Cauchy's integral formula on
coordinate disks of radius c h², inside the complex ball above, gives

    ||D_B w_j||_{H^m(K)}+||D_B f_j||_{C^m}
           +||D_B Tr_{S_L}w_j||_{L¹}<=C t_h/h²,             (10A.13)

for real ||B||<=c h²/2; the constant includes the fixed six-dimensional
norm equivalence. Since the real root satisfies ||B_h||=O(h³), integrating
(10A.13) along its real segment from zero gives an O(h t_h) change in
the complete columns. This is the needed **relative** estimate. An
ordinary absolute derivative bound was insufficient; the shrinking
complex neighborhood and (10A.5) supply the extra information.

Apply (7.2) before its last algebraic upper bound, now using (10A.6) and
(10A.12). Uniformly at the actual root B_h(0),

    t_h^{-1}w_j^{phys}->H_j in every fixed full collar H^m,
    t_h^{-1}f_j->h_j^infinity in C^m(S²) and L²(S²).         (10A.14)

The full candidate H_j and gamma are those in sections 8 and 11. Further
bounded A tuning has B_h(A)-B_h(0)=O(t_h²) by (4.6), so either the
ordinary derivative bound or (10A.13) makes its relative effect tend
to zero. Therefore (10A.14) holds at the *same* geometry where
Re Z=t_h²A exactly. This completes the author proof of the full relative
source columns. No assumption of an exponentially normalized remainder
is left in this step; (10A.5), compact trace convergence and Cauchy's
formula establish it.

## 11. Actual limiting source field and the remaining outer-wall interface

Section 10A provides at B_h(0) the actual columns t_h H+errors with relative
operator errors eta_W in a whole fixed collar H^m and eta_F in C^0 intersect
L² far field, both tending to zero, uniformly in the fixed beta box.
The resulting six-kernel limit
has H_j=gamma(c_{j,+}P_{y_{j,+}}-c_{j,-}P_{y_{j,-}}),
c_{j,sigma}=exp(mu beta_{j,sigma})>0. Its full far-field Gram is G>0:
a zero combination would have zero far field, hence zero outgoing field,
and its boundary Dirac coefficients at the six distinct points must all
vanish. Its load is Bload_j(e)=4pi h_j^infinity(-e), also equal to
the corresponding signed weighted evaluations of partial_nu V_e.

Bounded real A is implemented by section 4 at cost O(t_h²), so
the additional relative column error is O(t_h). No separate closed-spectrum
constraint is imposed. With g_*=lambda_min G>0 and h small enough that
the relative errors are small compared with g_*, finite matrix inversion
of the exact (5.5)--(5.7) gives

    t_h alpha=(A-ikG)^{-1}Bload(e)+O(eta_F+t_h),
    ||U-[V_e+H(A-ikG)^{-1}Bload(e)]||_{H^m(K)}
           <= C[h^{3/2}+eta_W+eta_F+t_h].                   (11.1)

The constant depends on a fixed bound for A, the fixed beta box/profile,
g_* and the collar. All remainders have been divided by their scale
before multiplication by alpha. The errors tend to zero by section 10A;
no unknown absolute remainder is multiplied by a large alpha.

Even one imbalanced opposite pair makes the candidate even-column
operator E=Pi_ev H nonzero. With M=A-ikG, the linked original load does
satisfy

    integral ||E M^{-1}Bload(e)||² de
       =16pi² tr(E M^{-1}G M^{-*}E^*)
       >=16pi² g_* ||E||_{HS}²/||M||² >0.                  (11.2)

For this finite-rank calculation one can use the full far-field or a
centrally symmetric full collar Hilbert norm. It supplies a direction e
with squared limiting even-correction norm at least
4pi g_* ||E||_{HS}²/||M||². Choose that fixed e and a proper rotation Oe=d.
Equation (11.1) proves an order-one even full-collar correction of the
actual original unit-plane response for all small h. Only one imbalanced
opposite pair is needed. The entire correction also has a uniform upper
bound, since ||M^{-1}||<=1/(k g_*), H is bounded on the fixed collar and
Bload is bounded in C^0.

For any legal outer wall Sigma in the certified collar the candidate
residual is the entire complex function

    R_0=Tr_Sigma[V_e+H(A-ikG)^{-1}Bload(e)].

The available parameters are beta in its fixed compact real box, bounded
real symmetric A, e in S² and a complete real wall Sigma enclosing B_L
with positive separation. The coefficient gamma is fixed, G is determined
by those same columns and Bload is determined by e; none is an extra
amplitude, phase or loss control. In H^{m-1/2}(Sigma), for m>=1, the actual
residual estimate is ||Tr_Sigma U||<=||R_0|| plus a fixed trace constant
times the right side of (11.1). For a Newton or degree argument, its residual
would have to fall below that argument's proved radius and inverse-cost
margin. More explicitly, a supplied real wall-control map with a right
inverse of norm C_inv and derivative Lipschitz constant C_der would need a
controlled radius r, a residual smaller than r/(2C_inv), and C_inv C_der r<=1/2,
together with its full-range/right-inverse hypotheses. None is provided
by the six real Schur entries alone. The actual derivative has both full
complex terms

    E_{D_-}[-h_- partial_nu U] on Sigma
                  +h_+ partial_nu U on Sigma,

with real shape velocities and every own-wall piece retained. Point zeros,
averages and total radiation do not establish this complete equation.

No candidate full outer residual has been shown small in this probe.
Sub56's independent outer-wall classification is not assumed or duplicated.
The natural endpoint is the complete author source model (11.1), its
actual even correction, and this unresolved complete outer-wall equation.
It is an intermediate construction input, not an original equal-data pair,
and it does not settle the CB inverse problem.

# END VERBATIM CARRYING SOURCE N27_P.md

# BEGIN N29 MAIN PROOF (CLARIFIED WORDING)

# Integrated author proof and exact remaining whole-wall budget

This is the complete n29 main argument. All carrying n27 definitions and
proofs are included verbatim in the preceding appendix blocks, with the
explicit notation clarifications at the beginning of this assembled proof.
They are internal proofs and are not accepted predecessors. Section 6
checks every fixed-finite-degree transfer interface. No external theorem
is invoked for the outgoing aperture limit.

## 1. The full wall product map, with a uniform inverse cost

Use real area-orthonormal harmonics. The product Y_iY_j is the restriction
of a homogeneous polynomial of degree 2l. Harmonic decomposition of such
a polynomial gives only degrees 0,2,...,2l: repeatedly subtract |x|²
times a homogeneous polynomial to kill its Laplacian; the formula
Δ(|x|^(2r)H_a)=2r(2a+2r+1)|x|^(2r-2)H_a for a harmonic H_a
shows at each positive r that the subtraction coefficient is nonzero.
This also proves that T_l vanishes on E_l^⊥, without a group-theory
multiplicity assumption.

The adjoint of T_l for the Frobenius product is

    T_l* M(ω)=Σ_(i,j)M_ij Y_i(ω)Y_j(ω).

The addition kernel is K_l(ω,ν)=Σ_iY_i(ω)Y_i(ν)
=n P_l(ω·ν)/(4π), where P_l(1)=1. Consequently T_l*T_l has kernel
n² P_l(ω·ν)²/(16π²). A zonal integral kernel with polynomial profile
K(t) acts on V_a by 2π∫_(-1)^1 K(t)P_a(t)dt. This follows by first
rotating the evaluation point to the north pole, integrating the
azimuthal modes, and using the addition formula; it applies to every
member of V_a, not just the zonal one.

For reference, the exact classical triple-Legendre formula at the needed
indices is

    (1/2)∫_(-1)^1 P_l(t)²P_(2s)(t)dt
      =[(l+s)!/(s!²(l-s)!)]²
             (2s)!²(2l-2s)!/(2l+2s+1)!.                    (1.1)

It is zero for odd degrees and for degrees exceeding 2l. This is the
zero-order Gaunt formula with the triangle condition 0≤2s≤2l;
all factorial arguments displayed in (1.1) are nonnegative. Exact
identifiers are DLMF 34.3.21 and 34.3.5, with j1=j2=l, j3=2s,
J=2(l+s). No magnetic-index Gaunt nonvanishing is assumed. The same
formula can be checked without 3j notation by Rodrigues' formula and
the recurrence

    (a+1)I(a+1,b,c)+a I(a-1,b,c)
     = (2a+1)[(b+1)I(a,b+1,c)+b I(a,b-1,c)]/(2b+1),
    I(0,b,c)=2δ_bc/(2b+1),

where I(a,b,c)=∫P_aP_bP_c. These equations induct on a and determine
the triple integrals. The factorial formula with half-sum
(a+b+c)/2 satisfies this recurrence and the triangle/parity zero cases.
The external formula is stated in full here to specify normalization.
Schroeder–Alhejaili–Kao, arXiv:2310.19585v1, Proposition 2.2 and
equation (6.3), supply related product/shape context, not the claimed
surjectivity or the quantitative inverse bound below.

Thus T_l*T_l has precisely the positive eigenvalues (A1) on E_l.
Since dim E_l=Σ_(s=0)^l(4s+1)=(l+1)(2l+1)=dim Sym_n,
injectivity there proves surjectivity onto the entire symmetric space.
There is no missing even irreducible component and no parameter-counting
substitute for the positive coefficient calculation.

Here is a uniform quantitative bound. Set C_m=binom(2m,m), C_0=1.
For m≥1,

    4^m/(2sqrt m) ≤ C_m ≤ 4^m/sqrt(3m+1).                  (1.2)

For the lower inequality, induction uses
m(1-1/(2m))²≥m-1 and equality at m=1. For the upper inequality use
(4m²-4m+1)(3m+1)≤4m²(3m-2), again starting at m=1.
Formula (1.1) can be rewritten exactly as

    a_(l,s)=C_s² C_(l-s)/[(2(l+s)+1)C_(l+s)].               (1.3)

For 1≤s<l, (1.2) gives

    a_(l,s) ≥ sqrt(3(l+s)+1)/
           [8s sqrt(l-s)(2(l+s)+1)]
       ≥ 1/[16s sqrt(l²-s²)] ≥ 1/(8l²).

The middle inequality follows by squaring
sqrt(3t+1)/(2t+1)≥1/(2sqrt t), t=l+s≥1.
The last uses s sqrt(l²-s²)≤l²/2. At s=l, (1.2) gives
a_(l,l)≥sqrt(6l+1)/[4l(4l+1)]≥1/(8l²), using
sqrt(6l+1)≥5/2 and 4l+1≤5l. At s=0, a_(l,0)=1/(2l+1)
also exceeds 1/(8l²). Multiplication by n²/(4π) proves
σ_(l,s)²≥1/(8π). These deliberately coarse constants cover every l≥1.

For fixed integer r≥0, the sum of squared order-r rotation derivatives
of an orthonormal harmonic basis of degree a is bounded by
C_r(1+a)^(2r)(2a+1). Apply Cauchy–Schwarz to the complete finite
expansion through degree 2l. This yields
||f||_(C^r)≤C_r(1+2l)^(r+1)||f||_2 and (A2).
Equivalently, diagonalize T_l*T_l in the explicit harmonic basis and
apply T_l* followed by its reciprocal positive eigenvalues to obtain
T_l^(-1). This specifies an actual finite real control basis.

## 2. Whole spectral isolation, and why its cost is not uniform

The regular radial solution in degree a of (Δ+k²)u=0 is j_a(kr).
For Dirichlet eigenvalues of B_R the full spectrum is
z_(a,b)²/R² with multiplicity 2a+1, before possible coincidences.
The identity j_a(z)=sqrt(π/(2z))J_(a+1/2)(z) identifies the orders
exactly. Negro–Oliveira e Silva, arXiv:2107.14273v2, Appendix A,
Lemma 8 (Bourget hypothesis), states: for rational α≥0 and integer
m≥1, J_α and J_(α+m) have no common nonzero zeros. For two distinct
nonnegative integer degrees, take α=min(a,l)+1/2 and
m=|a-l|. These are precisely its hypotheses. Positive zeros at one
fixed order are simple by uniqueness for its second-order radial ODE.
Hence z_l is not any other radial/degree zero. This checks accidental
coincidences, including arbitrarily high radial indices.

The external input is the noncoincidence theorem, not a generic spectrum
assertion. Its cited appendix explicitly identifies its classical source
as Watson §15.28 and does not supply a new proof. No claim to have read
Watson's proof is made. Only this exact known Bessel theorem is imported;
all spectral-gap and geometric consequences here are derived next.

Separation of variables on the ball and compactness of its Dirichlet
H¹ embedding show that the eigenvalues tend to infinity. Therefore Δ_l
is positive and J_l is finite. They retain every radial and angular
eigenfunction in (B1).
The form inverse in the H¹ norm has diagonal multipliers
(1+λ)/|λ-k²|, so its exact norm is J_l. In particular
J_l≤1+(1+k²)/Δ_l. For any fixed energy ceiling, the search for the gap
is finite: a(a+1)<R_l² times that ceiling, and b²π²/R_l² is a lower
bound for the radial eigenvalue. This is a specification, not a finite
scan purporting to prove an infinite spectral claim.

For additional degree information put v(r)=r u(r). The radial operator
on (0,1) is -v''+l(l+1)r^(-2)v. Its lowest eigenvalue is z_l².
The strictly positive derivative energy gives z_l²>l(l+1).
A sine test supported on 1/2<r<1 gives
z_l²≤4π²+4l(l+1). Both bounds hold for all l.

Let v_l be its normalized first eigenfunction. Testing the (l+1) operator
with v_l gives

    z_(l+1,1)²-z_l²
        ≤2(l+1)∫ r^(-2)|v_l|²
        ≤2z_l²/l.

The difference is strictly positive by the variational principle because
the potential increases strictly. On the physical ball of radius z_l/k
this yields a complementary eigenvalue in (k²,k²+2k²/l]. Thus (B2)
follows, including the stated lower bound on J_l. There is no hidden
uniform spectral gap as l grows.

The radial normalization identity at a zero is
∫_0^R r² j_l(kr)²dr=R³ j_(l+1)(z_l)²/2 and
j_l'(z_l)=-j_(l+1)(z_l). It follows either by differentiating the
radial equation in k and applying its Wronskian at R, or by integrating
that Wronskian from zero. These identities give q_l²=2k²/R³.
For velocity R f, differentiating the full Dirichlet form and integrating
the divergence of

    V(∇u·∇v-k²uv)-(V·∇u)∇v-(V·∇v)∇u

over the ball gives boundary integrand -(V·ν)∂νu∂νv. The zero
Dirichlet trace removes tangential derivatives. The resulting matrix is
-R³q_l² T_l f=-2k² T_l f. All entries of the full multiplet occur.

## 3. Finite port choices with an explicit evaluation inverse

The linear span of vectors Y(ξ)=(Y_1(ξ),...,Y_n(ξ)) is R^n:
a vector orthogonal to them all would define a zero harmonic function
with a nonzero coefficient vector. Select independent vectors one at a
time, then maximize their determinant on the compact product (S²)^n.
The positive maximum is attained and defines the points in S.

Let L_p∈V_l be the cardinal function with L_p(ξ_q)=δ_pq. Replacing
one row in a maximizing determinant shows |L_p(ξ)|≤1 on S².
Consequently ||L_p||_2≤sqrt(4π). Its coefficient vector is the p-th
column of E^(-1), so ||E^(-1)||_op≤||E^(-1)||_F≤sqrt(4π n).

For a unit tangent vector v at ξ, Cauchy–Schwarz and the differentiated
addition formula give

    |v·∇L_p(ξ)| ≤ ||L_p||_2
           (Σ_j |v·∇Y_j(ξ)|²)^(1/2)
       ≤sqrt(n l(l+1)).

Integrating along a shortest geodesic from ξ_p to ξ_q proves (B3).
In particular all channels can be disjoint at some positive h. No
symmetry of the full chosen body, and no direction-orbit amplification,
is used. C086's coordinate/symmetry restrictions therefore remain intact.

## 4. Actual smooth finite geometry and the complete complementary inverse

Here is a precise drilling/smoothing definition. In z=kx coordinates,
put z0=z_l, z1=z_l+1. Choose an even nonnegative smooth probability
density ϱ supported in (-1,1). For n+2 variables let m_δ be min
convolved with the product of the scaled densities. Then
m_δ≤min, |m_δ-min|≤δ, its partial derivatives are nonnegative and
sum to one, and it equals the unique separated minimum when all other
arguments exceed it by 2δ. Choose smooth nondecreasing ζ_l with value
zero below z0/4 and value one above z0/2. Set

    g_in=(|z|²-z0²)/(2z0),    g_out=(z1²-|z|²)/(2z1),
    g_p=(|z|²-(z·ξ_p)²-a_p²)/(2a_p)
                              +2z1[1-ζ_l(z·ξ_p)],
    Dhat_h={m_(h²/100)(g_in,g_out,g_1,...,g_n)>0}.

For fixed l and β in its compact box, choose h small compared with the
strict separation in (B3). On the shell at most one channel constraint
can be active near any boundary point. In the cutoff transition its
transverse squared distance from the axis is bounded below, so g_p
cannot be active there. A spherical and cylindrical normal at a genuine
edge have independent axial/transverse directions. Their nonnegative
convex combinations do not vanish. Thus the smoothed boundary is a
regular compact C∞ level set with an actual material side.

Before rounding, the material is (S² minus n open disks)×[0,1].
The disks can be fixed by disjoint radial angular changes as the radius
varies through the shell. Rounding moves the minimum-zero graph in
each two-constraint corner chart along the (1,1) direction by at most
h²/100. It is a homeomorphic corner rounding. The boundary double is
connected and has Euler characteristic 2(2-n), hence genus n-1.
The material is connected. The cavity connects to the outside by each
positive tube, and rounding creates no isolated fluid piece. These are
the full CB conditions for every positive h under consideration.

Use B4 with a radial cutoff supported away from the origin. For example,
it is zero for r≤R/3, one near [R-1/(8k),R+1/(8k)], and zero for
r≥R+1/(2k), with smoothly bounded transitions. For fixed l this
defines a linear extension V_f of the wall velocity. Let

    K_(l,r)=sup_(||f||_2=1,f∈E_l)||V_f||_(W^(r,∞)(R³)).

It is a finite constant specified by finite harmonics and this cutoff.
In particular K_(l,1)≤C(1+k^(-1))(1+z_l)(1+2l)² is a
sufficient coarse bound for this cutoff choice. If ||DV_f||∞<1/2,
x↦x+V_f(x) is globally
invertible by the contraction equation x=y-V_f(x), and is a smooth
diffeomorphism. It is identity near S_L. Every junction is moved by
this same map; no unphysical independent mouth data are prescribed.

Choose a sphere S_T outside the intended observation collar. On H¹(B_T)
use the complete outgoing DtN multiplier
k h_a^(1)'(kT)/h_a^(1)(kT) for every a≥0. Its imaginary part is
positive by the j_a,y_a Wronskian, and its difference from the Laplace
multiplier -(a+1)/T is compact H^(1/2)→H^(-1/2). The positive form
∫|∇u|²-⟨Λ_0u,u⟩ controls the H¹ norm on B_T; otherwise compact
L² convergence of a unit sequence with vanishing gradient/trace would
give a nonzero constant with zero trace. Mass and the DtN difference
are compact perturbations. This is the full Fredholm framework, with
all low outgoing modes retained. A zero-wall outgoing homogeneous
solution on the connected fluid has zero flux, hence zero outer
spherical coefficients and is zero by continuation. This gives the
fixed-geometry exterior inverse without a nonresonance assumption.

Let V_h be the functions zero almost everywhere on k^(-1)Dhat_h,
and W_h their n-moment kernel. The limiting zero-extension space is

    V_0=H_0¹(B_R) ⊕ H¹_(S_L=0)(B_T\overline B_L).

It is included in every V_h. A bounded H¹ sequence in V_h has weak
limit in V_0: away from the finite axes every compact shell subset is
eventually material. The global H¹ condition gives zero traces on both
spheres; the axes have zero volume. Its moment-zero limit belongs to W_0.
On W_0 the cavity inverse is exactly the full complement described by
J_l, and the exterior inverse is the filled-ball one. Restricted
homogeneous cavity vectors are zero because testing against the excluded
φ_j gives zero automatically; they would otherwise be full resonant
eigenfunctions orthogonal to the whole eigenspace.

If the W_h inverse norms were unbounded as h→0, take unit approximate
null vectors with dual residual tending to zero. Test their weak limit
against every fixed W_0 vector to get zero. Compact terms then tend to
zero, whereas the positive reference form evaluated on the sequence
stays bounded below. This is a contradiction. This argument includes
all cross-port interactions and every complementary mode. A small
f ball is handled by form-norm perturbation controlled by K_(l,1).

Denote a valid uniform W_h inverse bound by M_l. Its dependencies are
k,R,L,T, Δ_l/J_l, the filled-ball inverse, the fixed ports/separation,
cutoffs and β box. The compactness argument supplies a positive
threshold h_l, not an evaluated bound on its growth in l. Neither M_l
nor h_l is declared polynomial or uniform in l. This explicit limitation
will matter in §9.

## 5. Exact nonlinear Schur tuning on the real geometric controls

For a unit coefficient vector c, the normal derivative of φ_c is bounded
on S_R by |q_l|sqrt(n/(4π)). The total opening area is at most
C n h²/k². The fixed-sphere trace embedding H¹→H^(1/2)→L⁴ gives
the aperture residual functional bound

    |B_0(φ_c,t)|=|∫_(open caps)q_l Y_c t|
      ≤ A_l h^(3/2)||t||_(H¹),
    A_l=C_trace(R,T)|q_l|sqrt(n/(4π))(C n/k²)^(3/4).        (5.1)

This uses the full trace on the actual caps, with their rounded rims.
Solving in W_h gives ||w-φ||_(C^n→H¹)≤M_l A_l h^(3/2).
Pairing the residual once more with the correction gives the O_l(h³)
bound on Z, including the finite Frobenius/operator norm conversion.

The pulled-back coefficients are J_f=det DT_f and
A_f=J_f DT_f^(-1)DT_f^(-T). Their first two derivatives are bounded
on the chosen f ball by the explicit finite extension norms K_(l,1).
Differentiating the full W_h inverse shows the same for w and Z with
constants involving M_l. Since derivative lifts have zero moments,

    D Z[f']_ij=(D B_f[f'])(w_i,w_j).

At f=0 replace w_i,w_j by φ_i,φ_j using (5.1); the error is
O_l(h^(3/2))||f'||_2. The remaining derivative is (A3).
This proves (C1), with C_l depending on the quantities just listed,
not on a deleted spectral tail.

Put a0=sqrt(2π)/k², the upper bound for the inverse of -2k²T_l.
Make h small enough that its derivative perturbation is less than
1/(2a0); then L_h=D Re Z(h,0) has inverse norm at most 2a0.
Write F_h(f)=F_h(0)+L_h f+R_h(f). The second derivative bound gives
||R_h(f)||≤C_l||f||² and ||DR_h(f)||≤C_l||f||.
For ||M||≤C0 h³ solve the exact real equation

    f=L_h^(-1)[M-F_h(0)-R_h(f)].                            (5.2)

On a ball of radius C'_l h³ this is invariant and contracts for all
sufficiently small h. Its limit is real and gives (C2). By decreasing
h further, the inverse of the derivative throughout this ball is at
most 2a0; integration along the target segment gives the Lipschitz
constant in (C2). No second constraint fixes the perturbed closed
spectrum. In particular M=t_h²A with fixed A is always in the allowable
ball once h is small enough.

For completeness, the finite-h identities are actual source identities.
Moment decomposition gives

    B_f(w_i,t)=Σ_j Z_ij ℓ_j(t),
    -(Δ+k²)w_i^phys=Σ_j Z_ij ρ_j,
    ρ_j=(φ_j/J_f)∘T_f^(-1).                              (5.3)

The density is supported in the actual deformed cavity. For the exact
unit-plane outer load L_e(t), solve the W_h equation for v_(h,e).
Then Zα=L_e(w). The exterior Wronskian between p_e and the outgoing
lift, outside the entire volume forcing, is 4π f_(h,j)(-e).
Taking the full imaginary Green identity in (5.3) gives
(Z-Z*)/(2i)=-kF_h*F_h. Bilinear symmetry Z^T=Z makes this Gram real
symmetric. These prove (D1) with the stated signs and ordinary/FF4
conversion. If Zα=0, (5.3) makes wα homogeneous on the entire own
fluid; uniqueness and its moments give α=0. Thus Z is always invertible.
At the zero-real-part root this also proves G_h>0 directly.

The filled-ball field V_e has zero moments. Its failure to solve the
W_h equation is the complete exterior-aperture load
∫_(S_L)∂νV_e t, again supported in caps of total area O_l(h²).
The same L⁴ estimate gives v_(h,e)-V_e=O_l(h^(3/2)) in ambient H¹.
In a fixed exterior collar elliptic estimates give all fixed Sobolev
orders. The incident field is never divided by t_h or otherwise changed.

## 6. Precisely bounded reuse of n27's full relative column proof

No independent uniform-in-l AP theorem is asserted. The reused argument
is sources/N27_P.md §§8–9 and 10A, in its entire energy/trace form.
Here are the exact inputs it needs, and why each remains available.

* The closed kernel is finite and fully removed; the complete moment
  complement is invertible. §§2 and 4 above establish this for each l.
* There are finitely many distinct ports, smooth spherical junctions,
  the same disk cross-section and physical length 1/k. §4 supplies them,
  including the actual rounded rims. Constants now depend on n, R and
  the minimum separation in B3. The other ports escape to infinity in
  each fixed-h rescaling limit h→0 at this fixed l.
* At the p-th inner mouth the linear cavity jet is q_lY_j(ξ_p) times
  the inward normal coordinate. It replaces the special σδ_ij of n27.
  A vanishing value is allowed: the normalized column limit there is
  zero, and convergence is additive in the whole finite column norm.
  No division by a possibly zero mouth derivative is made.
* The ambient geometric map is real and smooth, supported away from
  S_L, with holomorphic pullback coefficients for complex f. Its finite
  extension norm K_(l,1) replaces the six-dimensional affine bound.
  On a complex L² parameter ball c_l h² those coefficients differ from
  identity by O_l(h²). Thus n27's weighted cylinder inequality has the
  same positive 1/h margin, with only an O_l(1) perturbation. The source
  moments and their forcing are still those of (5.3).

More explicitly, let D be the unit disk, D0=sqrt(-Δ_D) on its complete
Dirichlet basis, Λ the positive half-space DtN for traces extended by
zero, and ψ1 its positive normalized first disk eigenfunction. On
H^(1/2)_(00)(D) define

    f_in=(D0+Λ)^(-1)1,    A_in=⟨f_in,ψ1⟩>0,
    f_out=(D0+Λ)^(-1)(2μψ1),
    M_out=⟨1,f_out⟩=2μA_in.

These are full energy operators. Positivity follows from the Dirichlet
energy and testing the negative part; the positive nonzero forcing and
harmonic continuation make f_in nonzero and positive on an interior
disk. Reciprocity of D0+Λ gives the displayed equality for M_out.

The unchanged receiver estimate is a positive real energy bound ON
ACTUAL homogeneous outgoing receiving solutions, not on arbitrary
exterior functions. Its compactness proof has limit the full filled-
ball exterior with zero trace, hence zero solution. Removing finitely
many mouth points costs vanishing three-dimensional capacity. This
argument works at each fixed R_l and finite n. It pays all receiving
cross interactions before any local cell limit is taken.

The weighted full-cylinder estimate on the same complex f ball yields
||w_j||_(H¹(receiver))≤C_l h^(3/2)e^(-μ/h) and
||Tr_(S_L)w_j||_1≤C_l t_h. Entrance blow-up and the complete disk
expansion then give, at f=0,

    t_h^(-1)∫_(p-th aperture)Tr_(S_L)w_j dS
         → -(q_l/k³)Y_j(ξ_p) A_in M_out e^(μβ_p).           (6.1)

The higher transverse-mode operator is bounded by a polynomial in 1/h
times exp[-(sqrt(λ2)-μ)(1-2Mh)/a_p], after division by the first
exponential; this controls the full tail and reflected modes. The
half-space receiving limit is unique in its full finite-energy class.
Thus a zero leading jet produces zero leading outgoing mass as well;
cross columns are not retained as arbitrary extra sources.

Cauchy's formula in the finite-dimensional complex f ball gives
||D_f(column)||≤C_l t_h/h², including the S_L L¹ trace. Since the
ACTUAL root of §5 has norm O_l(h³), its effect is O_l(h t_h).
Changing its target by t_h²A gives a still smaller change. Equation
(6.1) therefore holds at that very real root. This explains exactly
which inputs were generalized; it does not replace n27's complete
transfer proof by a new formal index or an absolute O(h³) error.

The error modulus from this reuse is denoted ε_l(h)→0. It controls the
errors in the matrix of all aperture masses after division by t_h and
in the associated full receiving columns. The normalized trace measures
converge weakly to the stated Dirac masses and have a separate uniform
total-variation bound; total-variation convergence to Dirac is not claimed.
Its threshold
and rate are not known uniformly in l. This is recorded explicitly as
the unresolved joint degree/aperture input, not hidden in a claim of
arbitrary-order convergence. Combining (6.1) with the complete Poisson
formula gives exactly the columns (D2).

## 7. Full radiation Gram and its polynomial lower bound

For y=Lξ the ordinary far-field Poisson kernel is the complete series

    P_y^∞(θ)=1/(kL²) Σ_(a,m)
        [(-i)^(a+1)/h_a^(1)(kL)]Y_(a,m)(θ)Y_(a,m)(ξ).       (7.1)

The full field on r=ρ>L has multiplier
L^(-2)h_a^(1)(kρ)/h_a^(1)(kL). All degrees are present.
By orthogonality, the inner products of two Poisson columns are real:
their degree-a multiplier is replaced by its squared modulus and their
addition kernel is real. Thus G in D2 is real symmetric independently
of its derivation as a limit of the actual Schur Gram.

Let W=diag(w_p). Extracting ONLY A LOWER BOUND from the degree-l rows
of the full operator F gives the square matrix

    F|_(degree l)=γ_l (-i)^(l+1)
                         E^T W E/[kL² h_l^(1)(kL)].        (7.2)

Since W≥w_min I and σ_min(E)≥1/sqrt(4π n),
σ_min(E^TWE)≥w_min/(4πn). This yields the first bound in D4.
The other radiation degrees add a positive semidefinite matrix; none is
replaced or set to zero by (7.2).

For real z>0 the exact finite identity is

    |h_l^(1)(z)|² = z^(-2) Σ_(a=0)^l
       binom(2a,a)4^(-a) [(l+a)!/(l-a)!] z^(-2a).           (7.3)

This is DLMF 10.49.17–18 with h=j+iy, stated with all coefficients.
It also follows from the finite spherical Hankel formula by multiplication
with its conjugate. If z²≥l(l+1), then

    (l+a)!/(l-a)! = Π_(r=1)^a [l(l+1)-r(r-1)] ≤ z^(2a),

and binom(2a,a)/4^a≤1, hence |h_l^(1)(z)|²≤(l+1)/z².
Use z=kL=z_l+1 and γ_l²=2η²/(k z_l³) to obtain the second D4 bound.
The radius upper bound in B2 then gives its final c_cell k(l+1)^(-8)
bound, with positive weights kept. This supplies a degree cost that was
not present in the six-port n27 packet.

This also proves injectivity of H and F by a quantitative argument.
Alternatively, a zero outgoing combination has zero field by Rellich;
its boundary point masses at distinct ports then vanish, and E is
invertible. That alternative confirms that the full field is essential,
not just a selected multipole matching system.

Here are explicit full analytic kernel constants. Let

    K_(ρ,τ,s)=L^(-2) Σ_(a=0)^∞ e^(τa)(1+a)^s
        |h_a^(1)(kρ)/h_a^(1)(kL)| sqrt((2a+1)/(4π)),
    K'_(ρ,τ,s)=L^(-3) Σ_(a=0)^∞ e^(τa)(1+a)^s
        |h_a^(1)(kρ)/h_a^(1)(kL)|
                             sqrt(a(a+1)(2a+1)/(4π)).       (7.4)

The second is a bound on physical tangential differentiation in y.
For fixed k,L,ρ the ratio is asymptotic, as a→∞, to
(L/ρ)^(a+1)(1+O(1/a)); this follows by factoring the leading term
-i(2a-1)!! z^(-a-1) from the exact finite Hankel polynomial. The
remaining series converges to 1 at fixed z with error O(1/a).
Consequently both series converge exactly at every strict margin
τ<log(ρ/L). They are explicit constants, not an assumed analytic
norm of an unknown physical response. Radial derivatives or a compact
radial interval are included by their exact Hankel derivatives and a
strict additional margin.

The trace measures t_h^(-1)Tr_(S_L)w_j dS have uniformly bounded total
variation and converge, aperture by aperture, to the point masses in
D2. The error in the norm F1 is bounded by the mass error times K plus
the aperture diameter O(h/k) times K' and that total variation. This
proves D3 in a SINGLE full analytic norm, rather than convergence at
every fixed derivative order with incompatible constants. It is valid
away from all the ports at the stated margin; no claim crosses their
complex singularities. The same complete-kernel argument applied to
the O_l(h^(3/2)) ambient complementary difference, on an intermediate
fixed sphere, gives a full analytic bound for v_(h,e)-V_e.

## 8. Real symmetric synthesis and the exact phase restrictions

The rank-two optical condition and the rank-one exception were already
identified for three modes in sub56's public
C_PORT_MODEL_NONSPHERICAL_ROOT_SCREEN.md §1. They are credited here.
The argument below extends that exact classification to arbitrary finite
n and records an explicit symmetric extension and its phase-conditioning
cost. It is not claimed as a new three-mode mechanism.

Fix the limiting columns. For c=x+iy and b=u+iv,
(A-ikG)c=b is exactly Ax=u-kGy and Ay=v+kGx, or AX=Y.
If A is real symmetric, any real relation among the columns of X must
hold among those of Y, and X^TY is symmetric. Conversely these two
conditions define a linear map on span(X) whose compression to that
space is symmetric. Extend it symmetrically to the orthogonal complement.
In the rank-two case the explicit extension is E4: Q^TQ=I,
Q^TR=R^TQ follows from X^TY symmetry, and multiplication by X
shows AX=Y because the extra two terms cancel. Its norm is at most
3||R||≤3||Y||/σ_min X. An arbitrary symmetric operator on span(X)^⊥
may be added, explaining all the remaining matrix freedom.

The off-diagonal equality in X^TY is
x·v+kx·Gx=y·u-ky·Gy, exactly E3. If rank X=1, write
c=e^(iθ)z, z real nonzero. Its imaginary equation is E5, and the
real equation Az=r=Re(e^(-iθ)b) has the symmetric solution

    A=(rz^T+zr^T)/||z||²-(z·r)zz^T/||z||⁴,
    ||A||≤3||r||/||z||.

The zero case is immediate from the original equation. This proves the
full if-and-only-if claim including every dependent phase. For example,
with n≥2, k=1, G=I, c=e_1 and b=-i e_1+i e_2, the scalar optical
identity holds, but a real A would have Ae_1=i e_2. Thus dropping
E5 is a genuine algebraic error, not a technical degeneracy. This is
only a countertest to the matrix inference, not a physical CB pair.

The endpoint l=0 is included by the same construction with n=1, z_0=π,
E_0=V_0, one positive channel and genus zero. Its product singular value
is 1/sqrt(4π), so (A2) still holds. Port separation and the 1/l bounds
are omitted; the entire complementary spectrum is still isolated by
the same Bessel statement. All other source, Gram and analytic estimates
have the displayed l=0 interpretation. No sequence of small-l examples
is needed for this endpoint.

Completing the square in E3 gives E7. Every attainable vector lies on
that closed sphere, hence cannot fill an open subset of C^n at fixed
G,b. When n=1 the rank-one vector condition is the full scalar condition;
the l=0 variant of this candidate is the corresponding one-mode case.
Increasing the number of controls never supplies independent complex b.

To pass from a permissible c to actual fields, choose A by the displayed
formula once. Write the actual root equations in normalized variables:

    (A-ik Gtilde_h)(t_h α_h)=btilde_h,
    Gtilde_h=t_h^(-2)G_h,    btilde_h=t_h^(-1)b_h.

D3 and exact reciprocal evaluation give Gtilde_h→G and btilde_h→b.
For a real symmetric A and a real positive G,
||(A-ikG)^(-1)||≤1/(k g), g=λ_min G: take the imaginary part
of z*(A-ikG)z and apply Cauchy–Schwarz. If
||Gtilde_h-G||≤g/2, the same bound is 2/(kg) for the actual matrix.
In particular

    ||t_hα_h-c|| ≤ 2/(kg)
       [||btilde_h-b||+k||Gtilde_h-G||||c||].               (8.1)

For any full analytic collar norm in §7 the actual response error is
bounded by

    ||v_h-V|| + ||Htilde_h-H||||c||
                          +||Htilde_h||||t_hα_h-c||,        (8.2)

where Htilde_h=t_h^(-1)w^phys in that collar. Each term tends to
zero at fixed l, A, e and analytic margin. No absolute error is multiplied
by an uncontrolled diverging α_h. Equations (8.1)–(8.2) prove E6 for
every compatible fixed c and every positive prescribed tolerance.

For n ports, z_port=γ_l W E c is an invertible REAL change of coordinates.
Let R0=γ_lWE. Then F=P^∞R0, G=R0^T K R0 and b=R0^T b_port,
where K is the complete Poisson-column Gram and b_port,p=4πP_(y_p)^∞(-e).
Multiplying the equation by R0^(-T) gives

    (R0^(-T) A R0^(-1)-ikK) z_port=b_port.

Congruence preserves precisely real symmetric matrices. This identifies
the full passive port class, not independent prescribed complex port
forcing. With more than n ports, R0 is rectangular and range(R0)
is an additional exact restriction. Positive widths/weights have never
been replaced by negative or complex geometric parameters.

## 9. Degree growth, complete-wall consumer, and the first unpaid arrow

There is a substantive positive finite-order statement: for any fixed
l and target c in the exact passive class, choose a strict analytic
margin and a tolerance, then choose a finite positive h for (8.2).
All geometry is bounded and CB at that actual instance. Matrix inversion
in L² costs at most sqrt(2π)/k²; geometric C^r costs are polynomial
in l; the chosen normalized radiation inverse has the explicit polynomial
upper bound following D4. These are useful quantified inputs, not just
the dimension identity for Sym_n.

They do not establish a common infinite-order body. B2 forces the body
diameter to grow at least linearly with l/k, and the complement gap to
shrink. For fixed physical collar distance δ,
τ_l<log(1+δ/L_l)→0. Choosing ρ_l=e^(τ+ε)L_l avoids this angular
width loss, but changes the entire physical domain and target. It does
not provide a fixed analytic Banach space with a single convergent
sequence of legal bounded geometries. Moreover M_l, h_l and ε_l(h)
have not received joint bounds. Polynomial Gram control does not pay
those costs. Thus neither a useful positive-terminal-width infinite
limit nor a universal density claim follows from mode counting.

The limiting source class at EACH fixed configuration is exactly E2,
equivalently E3 on the rank-two stratum with E5 on the rank-one stratum,
together with the full columns D2. It is proper at fixed G,b. Since
these data and the domain vary with l, this observation is NOT a proof
that the union cannot approximate a particular local physical field.
In particular it does not contradict R019's complete disconnected
construction, which uses different actual common materials and pays
a full real functional section and joint original-load closure.

Here is the exact remaining consumer. Choose a complete smooth enclosing
wall Σ outside B_L and a source tuple satisfying E2. Let

    R_0=Tr_Σ[V_e+Hc].                                      (9.1)

It is the ENTIRE complex trace. For a smooth Σ, (8.2) supplies the
corresponding Sobolev trace error; for an analytic Σ inside the controlled
collar it supplies a full analytic trace error after a width loss.
If a real nonlinear original-geometry wall map has a proved right
inverse of norm C_inv on the appropriate complete target space, derivative
Lipschitz constant C_der and admissible radius r, a sufficient local
Newton budget is

    ||R_0||+error_l(h) < r/(2C_inv),
    C_inv C_der r ≤ 1/2,                                  (9.2)

together with its full-range and legal-geometry hypotheses. Such a
right inverse must include the actual two real phases, every source
column, common-source feedback and all old wall pieces. The true linear
wall equation is the full outgoing response to -v_-∂νU on the moving
inner material plus v_+∂νU on the candidate wall, with REAL velocities.
It is not the finite matrix equation AX=Y. The matrix controls alone
have finite-dimensional range in that full trace space.

There is a sharper warning about this specific finite-control consumer,
already present in sub56's six-port whole-wall screen and equally valid
for every finite l. At a hypothetical regular patch of a complete zero
wall let q=∂ν(V_e+Hc) be nonzero. It cannot vanish on every open patch,
since zero Cauchy data would force the entire field zero, contradicting
its incident plane. For a trace residual r define the real phase map
J_q r=Im(conjugate(q)r). It annihilates q v_+ for every real outer-wall
velocity v_+. The variations from f∈E_l, finite port parameters and
orientation span only a finite-dimensional image under J_q. Choose a
nonzero smooth real test supported in the regular patch and orthogonal
to those finitely many images. Its pairing with J_q r annihilates the
entire proposed derivative, yet not every smooth complex r. Thus that
finite-parameter-plus-outer-wall map has NO right inverse onto all
complex traces, for any finite l. A larger l does not remove this fact.
One needs an additional full real inner-wall mechanism, or a proved
special compatibility of the ACTUAL residual and a corresponding
nonlinear existence argument. This is only a first-derivative range
obstruction, not a claim that no isolated nonlinear root exists.

No candidate tuple and whole wall with (9.1) below an independently
proved (9.2) has been found here, and no full nonlinear inverse or joint
degree is claimed. If for some ACTUAL positive h the ACTUAL field U_(h,e) vanishes exactly
on the ENTIRE boundary Sigma of a legal enclosing outer obstacle with
positive separation from the actual inner body, then its restriction
outside Sigma is the same unit plane plus its same outgoing field.
Exterior uniqueness identifies this restriction with that outer obstacle's
field and gives exact complete FF4 equality for the two distinct legal
bodies. A model zero wall plus convergence alone does not imply this premise. That conditional last implication
explains the intended original-pair consumer; it does not supply the
missing wall. No special sphere/ellipsoid uniqueness is promoted to a
general obstruction. This is the natural bounded endpoint required by
the assignment.

# END N29 MAIN PROOF



Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T005407Z_ab6456367a3a/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, verify its external references, and write the verdict JSON to the specified path.

exec
/bin/bash -lc "cat '/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md'" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
/bin/bash -lc "cat '/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md'" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
/bin/bash -lc "cat '/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md'" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# 当前最高方向与实际分工：原题反例3C＋唯一性3U

用户原话（2026-10-22）：“三维和二维都分配一半力量开始找原题反例。” **首次实际3C＋3U：20:38:10UTC／香港04:38:10；首C证明工人20:35:13UTC／香港04:35:13。** 当前00:34UTC自然接续核实如下。研究最多6＋main＋单项审核最多8；旧UNIQUENESS_ONLY及禁止原题物理反例的human-closed已明确覆盖。固定k/d、系数一p、完整CB及全复FF4、模型账户不变。U仍N2/X1。

| 份额 | 当前实际角色 | 具体问题、历史复用与边界 | 实际交接 |
|---|---|---|---|
| C1 | stage11n，running round30，PID1305105 | 原题构造：从完整实际被动源族寻找整个包围零壁seed及正h完整实函数修补，停止仅增source模块 | 00:07:50UTC assign/cmp/start；n29完整235858Z报告已读，multiplet整稿作者未验 |
| C2 | stage11b，running round17，PID1320934 | 原题构造：完整第二壁非零残差的实际全局驻点/单调phase-lock，保Sigma伴随源和全部壁 | 00:16:15UTC新TASK assign/cmp/start；旧b16报告全文读，sub56 C067卡自然结束释放本份额 |
| C3 | sub57，PID1325909 | 原题构造输入：n29完整任意finite-multiplet源稿独立全文审读，含所有actual aperture/补空间/原load/全Gram，非只审矩阵 | 00:22:41UTC原生续启；fixedincoming nodal/Runge卡自然完成/main全读，保单壁值密度正面工具 |
| U1 | stage11a，running round30，PID1298385 | 一般N：有限j原载荷/完整辐射Gram/近陷获核/背景差联动，约束1/t放大恢复残差 | 00:03:08UTC assign/cmp/start；a29完整235506Z报告及S/RESULT已读，共同measure整稿未验 |
| U2 | sub55，PID1334915 | N原源：定向恢复C126—C130五份未确认原结论，至多一项承重证明/原审，寻找C043/C137独立原源预算输入 | 00:28:23UTC原生续启；旧新leakage完整250行比较已main全读，未给新严格预算，不重复U1 |
| U3 | sub58，PID1343487 | 例外X：先恢复C081原闭圈机制，核exact Euclidean闭合/曲率是否增加独立原源限制；非新物理构造份额 | 00:33:56UTC原生续启；CGO完整146行卡main全读，保平方根相位正面工具与真实双源抵消 |

**最新接受仍c20a00c4648e849b，共60项，0在途审核。** 每固定轴向oblate预选有限Q_S强解析邻域对ALL合法CB竞争体wholefiber单点；非普通C∞邻域或一般CB。其正容量焦盘jump、零体积核心全逆、实际all-mode延拓和任意B消费者内部全付，唯一直接前件f0504parts2/4。原生唯一run20261021T231143Z_662ab3ec6ea8、23:23:12UTC记录correct/0/0；main全S/verdict/terminal/报告已读，未冒称全P。

作者进展：n29完整任意有限multiplet的实Sym控制及全辐射Gram定量界a7ad7c098eff198c已交付；没有完整零壁，l增长/正宽/全补逆仍欠。n28全文独立读未见承重gap仍ADVICE；精确完整强宽失败不能当实相位无解。a29共同正容量measure、两相缺陷/至少两实内核、完整屏障反力及原load残差43115859d9ef054f已交付；其两模有效壁诊断仍满足极限仿射数据，非实际CB匹配对。一般N/X和原题反例仍未解决。新轮成效untested，派工本身不算数学进展。

历史正面基线保持：C043/C137独立原p预算与全核/全源，R019局部双壁section/同plane照射/jointdegree；C105/C111已得辅助零控弧/简单核心和限定全残差修正；C109非小几何全复前向逆；C069实际Cauchy分级/收敛延拓/全支撑填充及原分支识别。新卡不否定其准确原审。阅读账本已采用 **91/50/52/60**（指定模块或摘要/助手原P范围/实际原审范围/未知），main原P仅1指定模块、整C确认0；非151全懂。

00:15:31控制已完成；下一control2026-10-22 00:45:31UTC，macro02:15:31UTC，原锚不重置。持续Goal active，不建新Goal。完整接续GMab17acccee55ebd5/45ec646eea69ca92/1e027b9202d996f8。以下原时点历史不覆盖本段当前角色与状态。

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

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: 
web search: 
web search: https://dlmf.nist.gov/34.3
web search: 1504.05425v1 Theorem 2.2 Remark 2.3 epsilon logarithm imaginary resonance -2 alpha length ...
web search: 2301.11729v2 Theorem 1.3 Theorem 1.6 2.8 thin tubes eigenvalues torsional rigidity ...
codex
The finite-dimensional matrix arguments and the Schur identities are checking out so far. I’m now checking the exponentially small aperture-transfer estimate, since the source-synthesis conclusion depends on its relative error bound.

web search: 
web search: https://arxiv.org/pdf/2301.11729v2
web search: 
web search: 'Theorem 2.1' in https://arxiv.org/pdf/1709.00894v1
exec
/bin/bash -lc "rg -n -A 8 'Do not cite' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
74:## Do not cite / superseded
75-
76-- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
77-- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
78-- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
79-- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。
80-
81-## 当前 main 已接收启动指令
82-

web search: 
web search: https://arxiv.org/pdf/1302.2865v1
web search: 
web search: https://arxiv.org/html/2107.14273v2
exec
/bin/bash -lc "rg -n -m 12 '\"W\"|\"W E\"|\"R019\"|\"Z_closed\"|\"p_e\"' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

web search: 
web search: 'Theorem 2.2' in https://arxiv.org/pdf/1504.05425
codex
The Bessel noncoincidence theorem and the two DLMF formulas match the cited sources. I’m finishing the checks on the aperture limits, analytic trace claims, and final statement’s definitions.

web search: 
web search: 'Theorem 1.3.' in https://arxiv.org/pdf/2301.11729v2
exec
/bin/bash -lc "rg --files ../fact_graph -g '*glossary*'" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 1 in 0ms:
web search: 
web search: 'Lemma 3.1.' in https://arxiv.org/pdf/1302.2865v1
web search: 
web search: https://arxiv.org/html/2107.14273v2
codex
I found a norm mismatch in the final inversion estimate: the argument proves an operator-norm bound, but the declared convention makes the displayed Frobenius-norm bound false. I’m also recording the undefined weight matrix in the statement and the unspecified analytic-wall norm and width margin.

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T005407Z_ab6456367a3a/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T005407Z_ab6456367a3a/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T005407Z_ab6456367a3a/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..7f6eef8450fa1e8517d5f911efe766bb0ccd8159
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T005407Z_ab6456367a3a/verification.json
@@ -0,0 +1,23 @@
+{
+  "verification_report": {
+    "summary": "Rejected as written after sequential review of the carrying appendices and main proof. The final matrix inverse estimate is false under the declared Frobenius-norm convention, and two specification gaps remain. The cited noncoincidence theorem and special-function identities match their uses: [Bourget Lemma 8](https://arxiv.org/html/2107.14273v2), [DLMF 34.3.5 and 34.3.21](https://dlmf.nist.gov/34.3), and [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49). No additional defect was identified in the finite-degree product map, spectral isolation, geometry, complementary inverse, Schur tuning, receiving-energy argument, relative aperture transfer, radiation lower bound, or passive coefficient classification. Existence of an enclosing zero wall is explicitly left open and is not counted as a gap in the claimed synthesis theorem.",
+    "critical_errors": [
+      {
+        "location": "N27_P §11, inverse bound following (11.2); N29 main proof §8, inverse bound preceding (8.1)",
+        "issue": "The statement specifies Frobenius norms for matrices unless an operator norm is specified. Under that convention, the displayed bound ||(A-ikG)^(-1)|| <= 1/(k g), where g=lambda_min(G), is false. Indeed, the allowed choice A=0 gives ||(-ikG)^(-1)||_F = k^(-1)(sum_j lambda_j(G)^(-2))^(1/2) > 1/(k g) whenever n>1. The imaginary-part/Cauchy–Schwarz argument proves the operator-norm bound. The same unqualified inverse estimate occurs in the carrying proof. Estimate (8.1) can be justified using the operator norm, but the stated matrix inequality must be corrected."
+      }
+    ],
+    "gaps": [
+      {
+        "location": "Statement E, weighted-port assertions following (E7)",
+        "issue": "Hard Prohibition P6: statement is not self-contained. The matrix W in W E and range(W E) is not defined in the statement. The definition W=diag(w_1,...,w_n) appears only in main-proof §7; the prescribed project glossary was unavailable. This definition must be included in the statement, including the corresponding rectangular evaluation matrix when discussing more than n ports."
+      },
+      {
+        "location": "Statement F and final synthesis assertion; N29 main proof §§7 and 9",
+        "issue": "The promised additional analytic-wall interface is not specified. The statement refers to a 'further stated width margin', but the proof supplies only the phrases 'a strict additional margin' and 'after a width loss'. It defines neither an analytic norm on the wall nor an admissible complex neighborhood or a width-loss inequality for restriction to that wall. The precise spherical-trace conclusion in (F1)–(F2) and the kernel series do not identify these additional target spaces or establish the advertised bounded restriction/continuation estimate."
+      }
+    ]
+  },
+  "verdict": "wrong",
+  "repair_hints": "Label the inverse estimates explicitly with the operator norm; retain the bound 1/(k g) in that norm, or use sqrt(n)/(k g) for a Frobenius estimate. Define W=diag(w_p) in the statement and define the evaluation matrix for any additional-port assertion. For the analytic-wall conclusion, define the target analytic space and complexified wall charts, state explicit propagation and restriction margins, and prove the corresponding bounded maps from the complete kernel series. For a radial interval with minimum radius rho_min, a condition such as tau+epsilon<log(rho_min/L_l) makes the radial margin explicit. Alternatively, restrict the statement to the already specified spherical analytic norms and complete Sobolev wall traces."
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T005407Z_ab6456367a3a/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T005407Z_ab6456367a3a/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..7f6eef8450fa1e8517d5f911efe766bb0ccd8159
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T005407Z_ab6456367a3a/verification.json
@@ -0,0 +1,23 @@
+{
+  "verification_report": {
+    "summary": "Rejected as written after sequential review of the carrying appendices and main proof. The final matrix inverse estimate is false under the declared Frobenius-norm convention, and two specification gaps remain. The cited noncoincidence theorem and special-function identities match their uses: [Bourget Lemma 8](https://arxiv.org/html/2107.14273v2), [DLMF 34.3.5 and 34.3.21](https://dlmf.nist.gov/34.3), and [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49). No additional defect was identified in the finite-degree product map, spectral isolation, geometry, complementary inverse, Schur tuning, receiving-energy argument, relative aperture transfer, radiation lower bound, or passive coefficient classification. Existence of an enclosing zero wall is explicitly left open and is not counted as a gap in the claimed synthesis theorem.",
+    "critical_errors": [
+      {
+        "location": "N27_P §11, inverse bound following (11.2); N29 main proof §8, inverse bound preceding (8.1)",
+        "issue": "The statement specifies Frobenius norms for matrices unless an operator norm is specified. Under that convention, the displayed bound ||(A-ikG)^(-1)|| <= 1/(k g), where g=lambda_min(G), is false. Indeed, the allowed choice A=0 gives ||(-ikG)^(-1)||_F = k^(-1)(sum_j lambda_j(G)^(-2))^(1/2) > 1/(k g) whenever n>1. The imaginary-part/Cauchy–Schwarz argument proves the operator-norm bound. The same unqualified inverse estimate occurs in the carrying proof. Estimate (8.1) can be justified using the operator norm, but the stated matrix inequality must be corrected."
+      }
+    ],
+    "gaps": [
+      {
+        "location": "Statement E, weighted-port assertions following (E7)",
+        "issue": "Hard Prohibition P6: statement is not self-contained. The matrix W in W E and range(W E) is not defined in the statement. The definition W=diag(w_1,...,w_n) appears only in main-proof §7; the prescribed project glossary was unavailable. This definition must be included in the statement, including the corresponding rectangular evaluation matrix when discussing more than n ports."
+      },
+      {
+        "location": "Statement F and final synthesis assertion; N29 main proof §§7 and 9",
+        "issue": "The promised additional analytic-wall interface is not specified. The statement refers to a 'further stated width margin', but the proof supplies only the phrases 'a strict additional margin' and 'after a width loss'. It defines neither an analytic norm on the wall nor an admissible complex neighborhood or a width-loss inequality for restriction to that wall. The precise spherical-trace conclusion in (F1)–(F2) and the kernel series do not identify these additional target spaces or establish the advertised bounded restriction/continuation estimate."
+      }
+    ]
+  },
+  "verdict": "wrong",
+  "repair_hints": "Label the inverse estimates explicitly with the operator norm; retain the bound 1/(k g) in that norm, or use sqrt(n)/(k g) for a Frobenius estimate. Define W=diag(w_p) in the statement and define the evaluation matrix for any additional-port assertion. For the analytic-wall conclusion, define the target analytic space and complexified wall charts, state explicit propagation and restriction margins, and prove the corresponding bounded maps from the complete kernel series. For a radial interval with minimum radius rho_min, a condition such as tau+epsilon<log(rho_min/L_l) makes the radial margin explicit. Alternatively, restrict the statement to the already specified spherical analytic norms and complete Sobolev wall traces."
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T005407Z_ab6456367a3a/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Rejected as written after sequential review of the carrying appendices and main proof. The final matrix inverse estimate is false under the declared Frobenius-norm convention, and two specification gaps remain. The cited noncoincidence theorem and special-function identities match their uses: [Bourget Lemma 8](https://arxiv.org/html/2107.14273v2), [DLMF 34.3.5 and 34.3.21](https://dlmf.nist.gov/34.3), and [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49). No additional defect was identified in the finite-degree product map, spectral isolation, geometry, complementary inverse, Schur tuning, receiving-energy argument, relative aperture transfer, radiation lower bound, or passive coefficient classification. Existence of an enclosing zero wall is explicitly left open and is not counted as a gap in the claimed synthesis theorem.",
    "critical_errors": [
      {
        "location": "N27_P §11, inverse bound following (11.2); N29 main proof §8, inverse bound preceding (8.1)",
        "issue": "The statement specifies Frobenius norms for matrices unless an operator norm is specified. Under that convention, the displayed bound ||(A-ikG)^(-1)|| <= 1/(k g), where g=lambda_min(G), is false. Indeed, the allowed choice A=0 gives ||(-ikG)^(-1)||_F = k^(-1)(sum_j lambda_j(G)^(-2))^(1/2) > 1/(k g) whenever n>1. The imaginary-part/Cauchy–Schwarz argument proves the operator-norm bound. The same unqualified inverse estimate occurs in the carrying proof. Estimate (8.1) can be justified using the operator norm, but the stated matrix inequality must be corrected."
      }
    ],
    "gaps": [
      {
        "location": "Statement E, weighted-port assertions following (E7)",
        "issue": "Hard Prohibition P6: statement is not self-contained. The matrix W in W E and range(W E) is not defined in the statement. The definition W=diag(w_1,...,w_n) appears only in main-proof §7; the prescribed project glossary was unavailable. This definition must be included in the statement, including the corresponding rectangular evaluation matrix when discussing more than n ports."
      },
      {
        "location": "Statement F and final synthesis assertion; N29 main proof §§7 and 9",
        "issue": "The promised additional analytic-wall interface is not specified. The statement refers to a 'further stated width margin', but the proof supplies only the phrases 'a strict additional margin' and 'after a width loss'. It defines neither an analytic norm on the wall nor an admissible complex neighborhood or a width-loss inequality for restriction to that wall. The precise spherical-trace conclusion in (F1)–(F2) and the kernel series do not identify these additional target spaces or establish the advertised bounded restriction/continuation estimate."
      }
    ]
  },
  "verdict": "wrong",
  "repair_hints": "Label the inverse estimates explicitly with the operator norm; retain the bound 1/(k g) in that norm, or use sqrt(n)/(k g) for a Frobenius estimate. Define W=diag(w_p) in the statement and define the evaluation matrix for any additional-port assertion. For the analytic-wall conclusion, define the target analytic space and complexified wall charts, state explicit propagation and restriction margins, and prove the corresponding bounded maps from the complete kernel series. For a radial interval with minimum radius rho_min, a condition such as tau+epsilon<log(rho_min/L_l) makes the radial margin explicit. Alternatively, restrict the statement to the already specified spherical analytic norms and complete Sobolev wall traces."
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T005407Z_ab6456367a3a/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T005407Z_ab6456367a3a/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..7f6eef8450fa1e8517d5f911efe766bb0ccd8159
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T005407Z_ab6456367a3a/verification.json
@@ -0,0 +1,23 @@
+{
+  "verification_report": {
+    "summary": "Rejected as written after sequential review of the carrying appendices and main proof. The final matrix inverse estimate is false under the declared Frobenius-norm convention, and two specification gaps remain. The cited noncoincidence theorem and special-function identities match their uses: [Bourget Lemma 8](https://arxiv.org/html/2107.14273v2), [DLMF 34.3.5 and 34.3.21](https://dlmf.nist.gov/34.3), and [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49). No additional defect was identified in the finite-degree product map, spectral isolation, geometry, complementary inverse, Schur tuning, receiving-energy argument, relative aperture transfer, radiation lower bound, or passive coefficient classification. Existence of an enclosing zero wall is explicitly left open and is not counted as a gap in the claimed synthesis theorem.",
+    "critical_errors": [
+      {
+        "location": "N27_P §11, inverse bound following (11.2); N29 main proof §8, inverse bound preceding (8.1)",
+        "issue": "The statement specifies Frobenius norms for matrices unless an operator norm is specified. Under that convention, the displayed bound ||(A-ikG)^(-1)|| <= 1/(k g), where g=lambda_min(G), is false. Indeed, the allowed choice A=0 gives ||(-ikG)^(-1)||_F = k^(-1)(sum_j lambda_j(G)^(-2))^(1/2) > 1/(k g) whenever n>1. The imaginary-part/Cauchy–Schwarz argument proves the operator-norm bound. The same unqualified inverse estimate occurs in the carrying proof. Estimate (8.1) can be justified using the operator norm, but the stated matrix inequality must be corrected."
+      }
+    ],
+    "gaps": [
+      {
+        "location": "Statement E, weighted-port assertions following (E7)",
+        "issue": "Hard Prohibition P6: statement is not self-contained. The matrix W in W E and range(W E) is not defined in the statement. The definition W=diag(w_1,...,w_n) appears only in main-proof §7; the prescribed project glossary was unavailable. This definition must be included in the statement, including the corresponding rectangular evaluation matrix when discussing more than n ports."
+      },
+      {
+        "location": "Statement F and final synthesis assertion; N29 main proof §§7 and 9",
+        "issue": "The promised additional analytic-wall interface is not specified. The statement refers to a 'further stated width margin', but the proof supplies only the phrases 'a strict additional margin' and 'after a width loss'. It defines neither an analytic norm on the wall nor an admissible complex neighborhood or a width-loss inequality for restriction to that wall. The precise spherical-trace conclusion in (F1)–(F2) and the kernel series do not identify these additional target spaces or establish the advertised bounded restriction/continuation estimate."
+      }
+    ]
+  },
+  "verdict": "wrong",
+  "repair_hints": "Label the inverse estimates explicitly with the operator norm; retain the bound 1/(k g) in that norm, or use sqrt(n)/(k g) for a Frobenius estimate. Define W=diag(w_p) in the statement and define the evaluation matrix for any additional-port assertion. For the analytic-wall conclusion, define the target analytic space and complexified wall charts, state explicit propagation and restriction margins, and prove the corresponding bounded maps from the complete kernel series. For a radial interval with minimum radius rho_min, a condition such as tau+epsilon<log(rho_min/L_l) makes the radial margin explicit. Alternatively, restrict the statement to the already specified spherical analytic norms and complete Sobolev wall traces."
+}

codex
{
  "verification_report": {
    "summary": "Rejected as written after sequential review of the carrying appendices and main proof. The final matrix inverse estimate is false under the declared Frobenius-norm convention, and two specification gaps remain. The cited noncoincidence theorem and special-function identities match their uses: [Bourget Lemma 8](https://arxiv.org/html/2107.14273v2), [DLMF 34.3.5 and 34.3.21](https://dlmf.nist.gov/34.3), and [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49). No additional defect was identified in the finite-degree product map, spectral isolation, geometry, complementary inverse, Schur tuning, receiving-energy argument, relative aperture transfer, radiation lower bound, or passive coefficient classification. Existence of an enclosing zero wall is explicitly left open and is not counted as a gap in the claimed synthesis theorem.",
    "critical_errors": [
      {
        "location": "N27_P §11, inverse bound following (11.2); N29 main proof §8, inverse bound preceding (8.1)",
        "issue": "The statement specifies Frobenius norms for matrices unless an operator norm is specified. Under that convention, the displayed bound ||(A-ikG)^(-1)|| <= 1/(k g), where g=lambda_min(G), is false. Indeed, the allowed choice A=0 gives ||(-ikG)^(-1)||_F = k^(-1)(sum_j lambda_j(G)^(-2))^(1/2) > 1/(k g) whenever n>1. The imaginary-part/Cauchy–Schwarz argument proves the operator-norm bound. The same unqualified inverse estimate occurs in the carrying proof. Estimate (8.1) can be justified using the operator norm, but the stated matrix inequality must be corrected."
      }
    ],
    "gaps": [
      {
        "location": "Statement E, weighted-port assertions following (E7)",
        "issue": "Hard Prohibition P6: statement is not self-contained. The matrix W in W E and range(W E) is not defined in the statement. The definition W=diag(w_1,...,w_n) appears only in main-proof §7; the prescribed project glossary was unavailable. This definition must be included in the statement, including the corresponding rectangular evaluation matrix when discussing more than n ports."
      },
      {
        "location": "Statement F and final synthesis assertion; N29 main proof §§7 and 9",
        "issue": "The promised additional analytic-wall interface is not specified. The statement refers to a 'further stated width margin', but the proof supplies only the phrases 'a strict additional margin' and 'after a width loss'. It defines neither an analytic norm on the wall nor an admissible complex neighborhood or a width-loss inequality for restriction to that wall. The precise spherical-trace conclusion in (F1)–(F2) and the kernel series do not identify these additional target spaces or establish the advertised bounded restriction/continuation estimate."
      }
    ]
  },
  "verdict": "wrong",
  "repair_hints": "Label the inverse estimates explicitly with the operator norm; retain the bound 1/(k g) in that norm, or use sqrt(n)/(k g) for a Frobenius estimate. Define W=diag(w_p) in the statement and define the evaluation matrix for any additional-port assertion. For the analytic-wall conclusion, define the target analytic space and complexified wall charts, state explicit propagation and restriction margins, and prove the corresponding bounded maps from the complete kernel series. For a radial interval with minimum radius rho_min, a condition such as tau+epsilon<log(rho_min/L_l) makes the radial margin explicit. Alternatively, restrict the statement to the already specified spherical analytic norms and complete Sobolev wall traces."
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T005407Z_ab6456367a3a/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T005407Z_ab6456367a3a/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..7f6eef8450fa1e8517d5f911efe766bb0ccd8159
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T005407Z_ab6456367a3a/verification.json
@@ -0,0 +1,23 @@
+{
+  "verification_report": {
+    "summary": "Rejected as written after sequential review of the carrying appendices and main proof. The final matrix inverse estimate is false under the declared Frobenius-norm convention, and two specification gaps remain. The cited noncoincidence theorem and special-function identities match their uses: [Bourget Lemma 8](https://arxiv.org/html/2107.14273v2), [DLMF 34.3.5 and 34.3.21](https://dlmf.nist.gov/34.3), and [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49). No additional defect was identified in the finite-degree product map, spectral isolation, geometry, complementary inverse, Schur tuning, receiving-energy argument, relative aperture transfer, radiation lower bound, or passive coefficient classification. Existence of an enclosing zero wall is explicitly left open and is not counted as a gap in the claimed synthesis theorem.",
+    "critical_errors": [
+      {
+        "location": "N27_P §11, inverse bound following (11.2); N29 main proof §8, inverse bound preceding (8.1)",
+        "issue": "The statement specifies Frobenius norms for matrices unless an operator norm is specified. Under that convention, the displayed bound ||(A-ikG)^(-1)|| <= 1/(k g), where g=lambda_min(G), is false. Indeed, the allowed choice A=0 gives ||(-ikG)^(-1)||_F = k^(-1)(sum_j lambda_j(G)^(-2))^(1/2) > 1/(k g) whenever n>1. The imaginary-part/Cauchy–Schwarz argument proves the operator-norm bound. The same unqualified inverse estimate occurs in the carrying proof. Estimate (8.1) can be justified using the operator norm, but the stated matrix inequality must be corrected."
+      }
+    ],
+    "gaps": [
+      {
+        "location": "Statement E, weighted-port assertions following (E7)",
+        "issue": "Hard Prohibition P6: statement is not self-contained. The matrix W in W E and range(W E) is not defined in the statement. The definition W=diag(w_1,...,w_n) appears only in main-proof §7; the prescribed project glossary was unavailable. This definition must be included in the statement, including the corresponding rectangular evaluation matrix when discussing more than n ports."
+      },
+      {
+        "location": "Statement F and final synthesis assertion; N29 main proof §§7 and 9",
+        "issue": "The promised additional analytic-wall interface is not specified. The statement refers to a 'further stated width margin', but the proof supplies only the phrases 'a strict additional margin' and 'after a width loss'. It defines neither an analytic norm on the wall nor an admissible complex neighborhood or a width-loss inequality for restriction to that wall. The precise spherical-trace conclusion in (F1)–(F2) and the kernel series do not identify these additional target spaces or establish the advertised bounded restriction/continuation estimate."
+      }
+    ]
+  },
+  "verdict": "wrong",
+  "repair_hints": "Label the inverse estimates explicitly with the operator norm; retain the bound 1/(k g) in that norm, or use sqrt(n)/(k g) for a Frobenius estimate. Define W=diag(w_p) in the statement and define the evaluation matrix for any additional-port assertion. For the analytic-wall conclusion, define the target analytic space and complexified wall charts, state explicit propagation and restriction margins, and prove the corresponding bounded maps from the complete kernel series. For a radial interval with minimum radius rho_min, a condition such as tau+epsilon<log(rho_min/L_l) makes the radial margin explicit. Alternatively, restrict the statement to the already specified spherical analytic norms and complete Sobolev wall traces."
+}

tokens used
192,773
{
  "verification_report": {
    "summary": "Rejected as written after sequential review of the carrying appendices and main proof. The final matrix inverse estimate is false under the declared Frobenius-norm convention, and two specification gaps remain. The cited noncoincidence theorem and special-function identities match their uses: [Bourget Lemma 8](https://arxiv.org/html/2107.14273v2), [DLMF 34.3.5 and 34.3.21](https://dlmf.nist.gov/34.3), and [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49). No additional defect was identified in the finite-degree product map, spectral isolation, geometry, complementary inverse, Schur tuning, receiving-energy argument, relative aperture transfer, radiation lower bound, or passive coefficient classification. Existence of an enclosing zero wall is explicitly left open and is not counted as a gap in the claimed synthesis theorem.",
    "critical_errors": [
      {
        "location": "N27_P §11, inverse bound following (11.2); N29 main proof §8, inverse bound preceding (8.1)",
        "issue": "The statement specifies Frobenius norms for matrices unless an operator norm is specified. Under that convention, the displayed bound ||(A-ikG)^(-1)|| <= 1/(k g), where g=lambda_min(G), is false. Indeed, the allowed choice A=0 gives ||(-ikG)^(-1)||_F = k^(-1)(sum_j lambda_j(G)^(-2))^(1/2) > 1/(k g) whenever n>1. The imaginary-part/Cauchy–Schwarz argument proves the operator-norm bound. The same unqualified inverse estimate occurs in the carrying proof. Estimate (8.1) can be justified using the operator norm, but the stated matrix inequality must be corrected."
      }
    ],
    "gaps": [
      {
        "location": "Statement E, weighted-port assertions following (E7)",
        "issue": "Hard Prohibition P6: statement is not self-contained. The matrix W in W E and range(W E) is not defined in the statement. The definition W=diag(w_1,...,w_n) appears only in main-proof §7; the prescribed project glossary was unavailable. This definition must be included in the statement, including the corresponding rectangular evaluation matrix when discussing more than n ports."
      },
      {
        "location": "Statement F and final synthesis assertion; N29 main proof §§7 and 9",
        "issue": "The promised additional analytic-wall interface is not specified. The statement refers to a 'further stated width margin', but the proof supplies only the phrases 'a strict additional margin' and 'after a width loss'. It defines neither an analytic norm on the wall nor an admissible complex neighborhood or a width-loss inequality for restriction to that wall. The precise spherical-trace conclusion in (F1)–(F2) and the kernel series do not identify these additional target spaces or establish the advertised bounded restriction/continuation estimate."
      }
    ]
  },
  "verdict": "wrong",
  "repair_hints": "Label the inverse estimates explicitly with the operator norm; retain the bound 1/(k g) in that norm, or use sqrt(n)/(k g) for a Frobenius estimate. Define W=diag(w_p) in the statement and define the evaluation matrix for any additional-port assertion. For the analytic-wall conclusion, define the target analytic space and complexified wall charts, state explicit propagation and restriction margins, and prove the corresponding bounded maps from the complete kernel series. For a radial interval with minimum radius rho_min, a condition such as tau+epsilon<log(rho_min/L_l) makes the radial margin explicit. Alternatively, restrict the statement to the already specified spherical analytic norms and complete Sobolev wall traces."
}
