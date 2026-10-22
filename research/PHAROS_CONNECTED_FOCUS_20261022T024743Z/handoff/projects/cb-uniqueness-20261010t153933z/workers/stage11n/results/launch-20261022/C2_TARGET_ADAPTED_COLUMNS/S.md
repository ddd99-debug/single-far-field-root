# Fixed three-mode cavity with target-adapted physical receiving columns

Worker stage11n, continuation round, 2026-10-22. Execution backend: PHAROS.
Status: AUTHOR_UNVERIFIED, one integrated proof candidate. No fact_submit
is authorized or made. Nothing in this packet is a new fact-graph predecessor.

## 1. Physical and functional definitions

Fix k>0 and d in the real unit sphere before choosing any geometry. The
only incident field is p(x)=exp(ik d·x), with coefficient exactly one.
A legal CB material is a nonempty bounded path-connected open subset D of
R³ whose entire boundary is compact, connected, embedded, one-sided and
C∞, and whose own fluid R³\closure(D) is connected. Its actual field
U_D=p+s_D solves (Δ+k²)U_D=0 in that entire fluid, vanishes on its entire
wall, and s_D is outgoing. FF4 means

    s_D(rθ)=exp(ikr)F_D(θ)/(4πr)+O(r^-2).

Ordinary far fields below are FF4 divided by 4π. All spatial boundary
integrals use physical area, and angular integrals use area of mass 4π.
Vectors have Euclidean norm. Matrix inverses and Gram errors use the
Euclidean operator norm. The six real tuning coordinates and Sym_3 use
Euclidean and Frobenius norms. Function-valued column maps use their
induced Banach operator norm, never a matrix Frobenius convention.

Let z_1 be the first positive zero of the spherical Bessel function j_1,
and fix, once and for all,

    R=z_1/k,             L=(z_1+1)/k,             C=B_L.

The reference cavity is B_R. Neither R nor L changes with the number of
channels or with the requested approximation accuracy. Put

    Y_a(ω)=sqrt(3/(4π)) ω_a,       a=1,2,3,
    φ_a(x)=N j_1(k|x|)Y_a(x/|x|),       ||φ_a||_L²(B_R)=1,
    q=N k j_1'(z_1)<0.

Extend φ_a by zero. The complete k² eigenspace of the closed cavity is
exactly their span; every other cavity mode is retained in the complement.

For the filled housing C let V=U_C. Its outgoing physical-area Poisson
kernel P_y and ordinary far-field kernel P_y^∞ are

    P_(Lξ)(rω)=L^-2 Σ_(j>=0,n=-j..j)
          h_j^(1)(kr)/h_j^(1)(kL) Y_(j,n)(ω)Y_(j,n)(ξ),
    P_(Lξ)^∞(θ)=(kL²)^-1 Σ_(j,n)
          (-i)^(j+1)/h_j^(1)(kL) Y_(j,n)(θ)Y_(j,n)(ξ).

Here each degree uses a real area-orthonormal basis. Both series are
complete, with no angular truncation. For a finite measure μ on S_L,
Pμ=∫P_y dμ(y); for a density f, Pf means P(f dS).

Fix a compact interval I=[r_-,r_+] with L<r_- and a number Δ>0 with
a_*=r_--Δ>L. Choose σ>0 such that exp(σ)L<a_*. Define

    D_(I,Δ)={z∈C:dist(z,I)<Δ},
    Q_σ={ω∈C³:ω·ω=1, |Im ω|<sinh σ},
    X=H∞(D_(I,Δ)×Q_σ),

with its supremum norm. The dot product in Q_σ is bilinear. The field
realization is x=zω. On this image the branch r(x)=sqrt(x·x), Re r>0,
is used, so the realization is single-valued. X controls the complete
real collar I×S², including any entire target wall in that collar.

For j>=0 write

    M_j=sup_(z∈D_(I,Δ)) |h_j^(1)(kz)/h_j^(1)(kL)|,
    K_0=L^-2 Σ_j M_j(2j+1)exp(σj)/(4π),
    K_1=L^-3 Σ_j M_j sqrt(j(j+1))(2j+1)exp(σj)/(4π).

These finite constants bound y↦P_y in X and its physical tangential
derivative. Define K_(∞,0),K_(∞,1) by the same complete far-field series,
using the C^0(S²) norm and its y derivative. They too are finite.
The field/far-field target space is X⊕C^0(S²), with maximum norm.
Stronger fixed angular C^j far-field norms and smaller complex collars
are allowed separately; no uniformity in derivative order is asserted.

## 2. The finite physical family and its receiving law

Choose any finite m>=1, distinct inner directions ξ_p∈S² and distinct
outer points y_p∈S_L. In dimensionless coordinates z=kx, choose smooth
embedded pairwise disjoint curves γ_p:[0,ℓ_p]→R³, parameterized by
arclength, from z_1 ξ_p to k y_p. Their interiors lie in
z_1<|z|<z_1+1. Require fixed straight radial normal segments at both ends
and positive separation from every other curve and from the two spheres
outside the endpoint neighborhoods. Extend the end segments slightly
through the spheres. Such a finite family exists for every prescribed
pair of finite endpoint lists; P §1 gives a finite selection procedure.

Set a_p=ℓ_p and, for fixed real parameters β_p in a compact box, drill
the actual circular tubes of dimensionless radii

    r_(p,h)=a_p h(1+β_p h),              h>0.

The radius is constant along each tube. Smooth only the tube/sphere
corners by the specified even mollification of the minimum of the
material-side defining functions at width h²/100. The construction and
extensions of the defining functions are specified in P §1. For small
h all widths are positive, all tubes are disjoint, and the resulting
material D_(h,0) is legal, with boundary genus m-1.

Choose six real smooth cavity-wall controls supported in a fixed open
patch disjoint from every inner mouth and its protected neighborhood.
They are χ(ω)Y(ω)^T T_αY(ω), where χ>=0 is a nonzero smooth bump in that
patch and T_α, 1<=α<=6, is a Frobenius-orthonormal basis of Sym_3.
A radial ambient map T_u realizes their normal displacement Rf_u,
is identity near every complete channel and outside a fixed cavity
collar, and is a diffeomorphism for small real u∈R^6.
Write D_(h,u)=T_u(D_(h,0)). These are the only retuning controls.

Fix T>L. Let V_h={v∈H¹(B_T):v=0 a.e. on D_(h,0)}, with its inherited
H¹ norm, and let W_h be the common kernel of the three moments
ℓ_a(v)=∫_(B_R)φ_a v. The bilinear pullback form is

    B_u(v,w)=∫_(B_T)(A_u∇v·∇w-k²J_u v w)
                    -<Λ_T Tr v,Tr w>,
    J_u=det DT_u,       A_u=J_u DT_u^-1 DT_u^-T.

Λ_T is the full outgoing DtN, with every multiplier
k(h_j^(1))'(kT)/h_j^(1)(kT). Let w_a∈φ_a+W_h be B_u-orthogonal to
W_h and put Z_ab=B_u(w_a,w_b). Let w_a^phys=w_a∘T_u^-1 and let F_h
have their ordinary far-field columns. The complement v_h∈W_h solves
B_u(v_h,t)=L_p(t), where
L_p(t)=<∂r p-Λ_T p,Tr t>. All complementary modes are kept.

The candidate asserts a uniform inverse W_h'→W_h for each fixed finite
geometry and a fixed small u ball. In particular, for every bounded
A∈Sym_3, all small positive h admit the SAME real root u_h(A) satisfying

    Re Z(h,u_h)=t_h² A,       |u_h|<=C h³,
    t_h=h³ exp(-μ/h).

For the unit disk let ψ_1>0 be the L²-normalized first Dirichlet
eigenfunction, with eigenvalue μ². On the complete trace energy space

    ||f||_E²=Σ_j sqrt(λ_j)|<f,ψ_j>|²
               +∫_(R²)|ζ||Fourier(E_0 f)(ζ)|²dζ,

let D_0=sqrt(-Δ_D) and Λ_half be the two corresponding positive forms.
All disk eigenfunctions and the entire half-space are included. Put

    f_in=(D_0+Λ_half)^-1 1,       A_in=<f_in,ψ_1>>0,
    f_out=(D_0+Λ_half)^-1(2μψ_1),
    η=A_in∫_D f_out=2μ A_in²,       γ=-qη/k³>0.

The receiving law at that same real root is

    H_a=γ Σ_(p=1)^m a_p³ exp(μβ_p)Y_a(ξ_p)P_(y_p),
    F=(H_1^∞,H_2^∞,H_3^∞),       G=F*F,
    b_a=4πH_a^∞(-d).

The whole aperture trace measures obey

    sup_h max_a ||t_h^-1 Tr_(S_L)w_a^phys dS||_TV <∞,
    t_h^-1 ∫_(aperture p)Tr w_a^phys dS
                    →γ a_p³ exp(μβ_p)Y_a(ξ_p).

Consequently t_h^-1 w^phys→H as an operator C³→X,
t_h^-1 F_h→F as an operator C³→C^0(S²), and t_h^-2 G_h→G in operator
norm, where G_h=F_h*F_h. The limits are uniform on the fixed β box and
bounded A sets, at this fixed finite geometry.

The curvature correction is not an unspecified multiplicative weight.
For each fixed curve the first incoming transverse amplitude transported
from one straight end to the other obeys

    A_out exp(κ_(p,h)ℓ_p)=A_inlet+O(h²),
    κ_(p,h)=sqrt(μ²/r_(p,h)²-1),
    exp(-κ_(p,h)ℓ_p)/exp(-μ/h)→exp(μβ_p).

Here A_inlet=O(h), and the remainder bound is uniform for the three
lifts on a fixed bounded moment set. Thus it is a relative O(h)
transport error for a nonzero leading entrance amplitude, and an
absolute normalized error tending to zero for a vanishing component.
The complete high incoming transverse tail at the exit tends to zero
after the same normalization. Full reflected modes remain in the exit
cell. The proof uses the actual curved Euclidean metric and a corrected
growing test solution, not a metric graph or a low-mode truncation.

For real u the exact identities are

    U_(D_(h,u))=w^phys α_h+v_h^phys,       Zα_h=b_h,
    b_(h,a)=4π(F_h)_a(-d),       Z=Re Z-ikG_h,
    G_h real symmetric,
    -(Δ+k²)w_a^phys=Σ_b Z_ba (φ_b/J_u)∘T_u^-1.

The last identity retains the full cavity volume forcing of the lifts.
No individual port load or Gram entry is independently prescribed.

## 3. One actual original-plane target, with an independent passive margin

Fix δ=π/(2k), A_*=L+δ and B=B_(A_*). Let W be the complete continuation
of the actual field U_B to R³\{0}; it is the sphere continuation in
accepted fact c9b870abbc056ca4. This use is at its stated scope.
Its trace g=W|S_L is smooth and analytic, and W=V+Pg outside C.
For the observation space choose

    I=[A_*-δ/8,A_*+δ/8],       Δ=δ/8,
    σ=(1/4)log((A_*-δ/4)/L)>0.

This is a fixed separated complex observation region containing the
whole target wall S_(A_*), chosen before any quadrature or aperture.

Choose a unit e perpendicular to d and set

    f_1=Re g,       f_2=Im g,       f_3(y)=e·(y/L),
    H^0=(Pf_1,Pf_2,Pf_3),       F^0=(H^0)^∞,
    G^0=(F^0)*F^0,       b^0_a=4π(H^0_a)^∞(-d),
    c^0=(1,i,0)^T.

The first two profiles are real-linearly independent. The full real
Gram satisfies G^0>0. A positive target-dependent margin, fixed before
quadrature, is

    g_*=min{det(G^0_[1,2])/tr(G^0_[1,2]),
                         4π/(3k²|h_1^(1)(kL)|²)} >0,
    E_0=(c^0)*G^0c^0=G^0_11+G^0_22>0.

In particular λ_min G^0>=g_*. The exact original-load identity is

    Im((c^0)*b^0)+kE_0=0.

For each sufficiently accurate finite quadrature, P §7 constructs
nonzero real row vectors r_p∈R³ with distinct normalized directions and
distinct y_p∈S_L such that H^m_a=Σ_p r_(p,a)P_(y_p) approximates H^0
in BOTH X and the whole C^0 far-field norm. After routing those endpoints,
choose the actual geometric parameters

    ξ_p=r_p/|r_p|,
    β_p=μ^-1 log(|r_p|/[γ sqrt(3/(4π)) a_p³]).

This is the preceding physical receiving law exactly; no unknown
prefactor is fitted. All choices are finite before h is taken small.

Let F^m,G^m,b^m be the actual limiting far fields, full Gram and linked
load of these columns. Set

    E_m=(c^0)*G^m c^0,
    ρ_m=-Im((c^0)*b^m)/(kE_m),       c^m=ρ_m c^0.

For sufficiently fine quadrature, G^m>=g_*I/2 and 1/2<ρ_m<3/2.
The SAME G^m,b^m satisfy

    Im((c^m)*b^m)+k(c^m)*G^m c^m=0.

The real two-phase matrix [Re c^m,Im c^m] has smallest singular value
ρ_m>=1/2. The derivative of the optical function along ρ c^0 at its
new root equals kρ_m E_m>=kE_0/4. These are independently proved
nonzero margins, not assumptions equivalent to controllability.

Writing X_m=[Re c^m,Im c^m] and
Y_m=[Re b^m-kG^m Im c^m, Im b^m+kG^m Re c^m], define

    Q_m=X_m(X_m^T X_m)^-1/2,       R_m=Y_m(X_m^T X_m)^-1/2,
    A_m=R_m Q_m^T+Q_m R_m^T-Q_m(Q_m^T R_m)Q_m^T.

This real symmetric matrix satisfies (A_m-ikG^m)c^m=b^m. The proof
includes the complete rank-two symmetric interpolation calculation.
No rank-one optical sufficiency is asserted.

## 4. Final candidate theorem and its endpoint limitation

For every requested ε>0 there is a finite quadrature, finite list of
embedded curved channels, finite β box, and the six protected real
controls just specified, followed by h_ε>0, such that for every
0<h<h_ε the actual legal body D_(h,u_h(A_m)) satisfies

    ||U_(D_(h,u_h(A_m)))-W||_X < ε.

The original k,d and unit plane, reference cavity radius R, housing C,
target B, and complete observation region X are fixed as ε varies.
Only the finite routing, port lists, finite controls and then aperture
threshold may change. All three resonant moments, the full complement,
all transverse modes and every same-scale exterior radiation cross term
are retained. There is no unproved uniform joint m/h limit.

More generally the same proof consumes any actual same-p analytic target
continued to the entire exterior of this fixed C for which its two real
profiles and a third profile have the stated full Gram and optical
margins; the spherical target above supplies these assumptions internally.
No such assumptions are claimed here for an arbitrary toroidal housing.

This is approximation of the WHOLE field in X, hence of the entire
target-wall trace. It is not an exact second-zero-wall theorem. For the
specific spherical B used here, accepted c9b870abbc056ca4 excludes any
distinct finite-h exact zero on that entire wall. The corresponding
accepted strong-analytic prolate and oblate countertests are
536348d713ad1b11 and c20a00c4648e849b, at their exact stated ranges.
No positive-h exact root, real wall-repair inverse, summable continuation,
or original distinct equal-FF4 CB pair is claimed.
