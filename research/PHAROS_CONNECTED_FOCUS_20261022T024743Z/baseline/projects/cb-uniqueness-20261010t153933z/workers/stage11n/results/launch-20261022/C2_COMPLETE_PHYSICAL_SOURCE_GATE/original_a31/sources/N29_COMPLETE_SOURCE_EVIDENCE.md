# Complete multiplet control and its passive original-plane synthesis class

stage11n, round29. execution_backend: PHAROS. **AUTHOR_UNVERIFIED**.
One integrated bounded source candidate. No fact_submit is authorized or made.
This is neither a fact-graph predecessor nor an original equal-data pair.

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

Consequently every real symmetric M with ||M||_F≤C_0 h³ is attained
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
candidate at every finite order, with the original second-wall and
equal-FF4-pair questions still open. R019's historical disconnected
construction and all of its common physical sources are preserved.
# Integrated author proof and exact remaining whole-wall budget

AUTHOR_UNVERIFIED; no native correctness status is claimed. All new local
steps below belong to this one candidate, and are not separately adopted
as facts. The n27 source argument is copied unmodified in sources/N27_P.md
and sources/N27_S.md. Its allowed internal reuse is isolated in §6, with
the new finite-degree inputs proved here. No additional AP calculation,
small-degree table, numerical computation or verifier call is made.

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
    ρ_j=J_f^(-1)φ_j∘T_f^(-1).                              (5.3)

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
matrix of all aperture masses after division by t_h, their total
variations, and the associated full receiving columns. Its threshold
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
degree is claimed. If an exact full zero wall were obtained, the actual
field outside it would be the same unit plane plus the same outgoing
field, yielding the larger obstacle's field by exterior uniqueness and
thus exact complete FF4 equality. Both obstacles would be legal and
distinct by positive separation. That conditional last implication
explains the intended original-pair consumer; it does not supply the
missing wall. No special sphere/ellipsoid uniqueness is promoted to a
general obstruction. This is the natural bounded endpoint required by
the assignment.
# Bounded result: complete finite multiplets, actual passive sources, no outer root

**AUTHOR_UNVERIFIED. No fact_submit. No original equal-FF4 pair.**

The proposed wall map reaches the entire real symmetric matrix space
for every finite spherical degree. Its inverse from Frobenius matrices
to L² wall functions has the degree-independent bound sqrt(8π); the
physical fractional-wall Schur derivative has inverse cost at most
sqrt(2π)/k². The proof gives every positive Gaunt coefficient explicitly,
all even degrees through 2l, and the exact kernel on arbitrary wall
functions. It does not assume independent matrix entries from counting.

The new independent port estimate uses 2l+1 determinant-maximizing
evaluation points. The resulting full radiation Gram, with every cross
term and every outgoing angular degree, obeys

    λ_min G ≥ c_cell w_min² k(l+1)^(-8).

These are quantitative additions to the old three-mode construction.
The actual finite body is a smooth connected perforated shell with
connected boundary of genus 2l and connected own exterior. All positive
channels and all cavity/complement modes remain. Exact nonlinear real
Schur tuning is reconstructed at the general finite multiplet. The
complete n27 receiving/cell argument is reused only through its checked
fixed-l interfaces; no new uniform AP theorem is claimed.

For the actual coefficient-one plane, the complete columns, Gram and
load remain linked. A complex vector c is realizable in the limiting
source system precisely when real symmetric interpolation AX=Y is
consistent. On the two-independent-phase stratum this is the optical
identity Im(c*b)+k c*Gc=0; on the one-phase stratum a stronger vector
condition remains. The old three-mode phase distinction is credited to
sub56's source screens. The general extension formula supplies the
explicit inverse cost 3||Y||/σ_min X. Each permissible vector is
approximated by actual finite positive-h original-plane fields, with
full analytic trace convergence at every fixed width
τ<log(ρ/L_l). No independent complex forcing is introduced.

The degree-growth test is unfavorable to a naive infinite-order endpoint:
R_l>sqrt(l(l+1))/k, Δ_l≤2k²/l, and a fixed physical collar gap gives
an angular analytic width tending to zero. A proportional collar gap
can preserve positive angular width, but then the full geometry grows.
The complete complement constants and relative aperture error modulus
have no joint degree estimate here. Polynomial Gram control does not
remove these missing inputs.

There is also a persistent finite-l repair obstruction: even at a
hypothetical model zero wall, a real outer-wall function plus finitely
many source/geometric parameters has an infinite-dimensional phase
cokernel. This is the general finite-l form of the already known
six-port obstruction, not a new uniqueness theorem. Thus small full
analytic source error alone does not pay an exact finite-h zero wall.

The first unpaid arrow is still a complete legal enclosing zero wall,
or a genuinely compatible residual with an independently proved
functional/nonlinear repair or joint degree. The packet states the
complete residual and the inverse/radius inequalities and explicitly
notes why the finite controls do not supply that inverse. It supplies
no physical counterpair and no blanket impossibility claim.

Route worth continuing toward the original pair: **uncertain**.
The finite-order controllability input is useful and ready for independent
mathematical reading at its author status. The next meaningful consumer
must address a full wall/phase mechanism with these linked sources;
another higher-l instance, finite root scan, or formal l→∞ is not enough.
This bounded assignment ends here; no next route is started.
# Source scope and actual reading ledger

PHAROS stage11n round29. AUTHOR_UNVERIFIED. This is a source ledger,
not a verification verdict. There are no native predecessors for the
new synthesis candidate and no new fact_id. The task explicitly forbids
fact_submit and permits internal reuse of the complete n27 proof where
its finite-dimensional generalization is justified.

## Steering and indexed recall

Read current TASK.md first and again before completion. Read the original
project PROBLEM.md, including the current 3C+3U override, and the current
expert_guidance/GUIDANCE.md. A first attempted ../../GUIDANCE.md path
did not exist; it was corrected to the named expert_guidance path.
The task's natural bounded stop overrides the general free-next-route
instruction. No original theorem or equality target was altered.

Used query-memory, obtain-immediate-conclusions, search-math-results,
direct-proving, and construct-counterexamples. The no-verifier/no-helper
assignment controls their default promotion and delegation suggestions.
Indexed fact_search was run before proving, for spherical-harmonic
multiplet/Schur/shape-control claims. It did not identify an applicable
accepted general multiplet synthesis theorem. Unrelated native hits were
not used as premises. This absence is not a literature novelty claim.

Indexed gm_search recovered n27 GM535eeb81ecc5d821 and its exact
AUTHOR_UNVERIFIED scope, the complete-source obstacle, C070/C086 scope
directions, and historical source controls. Findings are awareness only.
Plan 4f654b88863a94b0 records this round's precise mathematical scope.

## Internal source mechanisms

* n27: read S.md and P.md by sections, including full geometry and
  complementary argument, real tuning and source identities, full
  Poisson/cell/transfer sections 7–10A, and §11's remaining wall gap.
  Exact unchanged S/P copies are under sources/N27_S.md and N27_P.md.
  P §6 of the present packet isolates the finite-l migration. Its
  original author status is not promoted by copying or by this reuse.
* C_TUNED_ACTUAL_SOURCE_WHOLE_INDEPENDENT_REVIEW.md: read the complete
  public review in chunks, including the ending after combined output
  truncation. Its 'no carrying gap found' is ADVICE_ONLY. It verifies
  neither this new degree dependence nor native correctness.
* n28: read the current RESULT.md for exact failure scope. No n28
  exposed-function, finite-jet cusp or full-response analytic estimate
  is reused as a mathematical premise or re-proved.
* C_TUNED_PORT_WHOLE_ZERO_WALL_SCREEN.md: read the parameter elimination,
  full Gram, optical sphere and dependent-phase discussion, followed by
  the complete-wall range obstruction and source scope. The earlier
  three-mode classification is credited in P §8. Its special sphere/
  known-reference exclusions are not imported as general impossibility.
* C_PORT_MODEL_NONSPHERICAL_ROOT_SCREEN.md: read the complete public
  card, including full-column singularities, exact passive parameters,
  missing whole wall, and actual source ledger. The present analytic
  norm stays strictly below ordinary propagation width and does not
  claim continuation through port singularities.

## Historical mathematical sources

C049/C050 use the fixed public copies in
../C_RESONANT_POCKET_ORIGINAL_SOURCE/sources/. Read both full S2
statements and both original VERIFICATION_RESULT reports. Their old
actual unit-plane excitation, full reduced inverse, real Schur control,
full Gram/load and C050's two-phase physical response retain their
original accepted scopes. The present proof reconstructs the used
source identities on the new complete spaces; an old verdict is not
a premise. Ordinary far fields there are converted to FF4 by 4π.

C070: read the public HISTORY_SOURCE_C067_C072_SCREEN.md scope card
and, from the fixed repository mirror at commit
5afeef3da02a27edf671e3b35f90083fd504ec03, original
research/SPRINT-10D-20260905/A01/independent_relay_001/
continuation_070/phase064/SUBMITTED_PROOF_REQ1.md lines 1–100.
This includes the actual doublet product-rank proof, full cluster
construction, genuine shape controls and all-order degree mechanism.
Its generic Sym2 argument does not prove the present Sym_(2l+1)
surjectivity: quadratic relations can occur for larger spaces. The
present positive Gaunt spectrum is the new required input. No claim
to have reread C070's entire appended dependency proof or its original
review is made.

C086: from the same immutable mirror read the full original RESULT.md
and phase080/SUBMITTED_STATEMENT_REQ1.md. These are source/symmetry
scope checks. They do not create new incident waves or turn coordinates
into source controls. The new controls here are actual real wall
diffeomorphisms. C086's original proof was not reread this round.

R019 remains the supplied positive benchmark: complete real functional
section, finite same-unit-plane illumination and joint degree. No
original R019 proof is claimed newly read this round. No common source
from that construction has been deleted or declared impossible.

## External literature, exact definitions, and use

The current GUIDANCE do-not-cite/superseded section was checked first.
Native search_arxiv_theorems preceded web fallback. The exact known
shared-paper filenames were checked; exact version PDFs were then saved
and extracted once under this worker's downloads/.

1. Nathan Schroeder, Weaam Alhejaili, Chiu-Yen Kao, *Steklov Eigenvalue
   Problems on Nearly Spherical and Nearly Annular Domains*,
   arXiv:2310.19585v1 (2023). The arXiv page shows v1 as current.
   Read Proposition 2.2, addition/triple-product context on page 5,
   equation (6.3) and its discussion on page 16. Their harmonics are
   homogeneous harmonic polynomials restricted to the unit sphere;
   the present problem has ambient dimension three. Their Steklov
   eigenvalue problem is NOT imported as a Helmholtz-cavity theorem.
   Proposition 2.2 gives product inclusion, not by itself full matrix
   surjectivity. That distinction is explicitly paid in P §1.
2. Giuseppe Negro and Diogo Oliveira e Silva, *Intermittent symmetry
   breaking and stability of the sharp Agmon–Hörmander estimate on
   the sphere*, arXiv:2107.14273v2 (10 March 2022). Current version
   confirmed on its arXiv page. Read Appendix A's definitions, recurrences,
   zeros and Lemma 8, together with nearby context. The imported result
   is rational-order Bourget noncoincidence only. j_l=sqrt(π/(2z))
   J_(l+1/2), α=min(l,a)+1/2 and integer order difference verify its
   exact applicability. That appendix cites Watson rather than proving
   the general theorem; this limitation is disclosed in the proof.
3. NIST DLMF, current version displayed 1.2.8 (2026-09-15): read
   34.3.5, 34.3.19–22 and normalization/triangle conventions; read
   10.49.17–18 and their surrounding sum-of-squares definitions.
   The exact factorial expressions are reproduced in P. In particular
   no assertion that every magnetic-index Gaunt coefficient is nonzero
   is used. The Hankel identity is for real positive argument when
   interpreted as a modulus square. Links are listed in EXTERNAL_REFS.json.

An additional native query about Hermite–Lindemann returned indirect
papers; those were not used. No claim to have read their proofs is made.
Broad web query hits outside the identified primary sources were not
used. All quantitative new bounds, Fekete estimates, real interpolation
and analytic-norm comparisons are the author's argument within this
single candidate, not literature claims or separate accepted lemmas.

## Scope and execution boundaries

No fact_submit, actor, helper, Goal/model/account change, numerical or
symbolic mathematical computation, other-project/C158 access, external
publication or direct GM/truth edit occurred. Native gm_add is used for
the authorized full findings and gm_get for their actual readback.
Shell operations are source retrieval, text extraction, file writing
and artifact integrity checks only. There is a disclosed initial read
of this worker's OWN private notes/events; see SELF_AUDIT.md. No other
worker's private memory was read. This exception is not concealed by
the general workflow's normal recall rule.
# Author audit, not mathematical acceptance

Status: AUTHOR_UNVERIFIED. Zero fact_submit. The verifier remains the
only authority for promotion to facts. No peer-review opinion is used
as a correctness certificate. This audit records the checks and limits
of one bounded source candidate.

## Mathematical stress tests completed

1. **Complete matrix image.** The adjoint-kernel calculation uses the
   Frobenius norm, with off-diagonal entries counted twice as required.
   Exact Gaunt squares are positive for all 0≤s≤l; dimensions alone
   are not used to infer nonvanishing. The endpoint coefficients and
   central-binomial bounds are checked symbolically in written algebra.
   No finite l table or machine arithmetic was used.
2. **No missing eigenspace.** The rational-order Bessel theorem excludes
   accidental radial/degree coincidences. The fixed-l gap is the full
   spectral minimum. The explicit adjacent-degree test proves it cannot
   be uniform. The actual W_h inverse removes only the complete chosen
   multiplet and retains all other modes.
3. **Geometric controls are real and physical.** The even harmonic basis
   is implemented by an ambient diffeomorphism of the whole inner wall,
   mouths and supported channel pieces. Smooth connected material,
   connected genus-(n-1) complete boundary and connected own fluid are
   checked for every finite positive h. The limiting sealed shell is
   never declared an admissible endpoint.
4. **Source normalization.** The lifts have their explicit full volume
   forcing. Only the combined solution is the physical homogeneous total
   field. b=4πf(-e) uses ordinary far fields; FF4 is 4π times those
   ordinary columns. The incident plane coefficient is always one.
5. **Every radiation cross term.** G=F*F is the full Gram. The degree-l
   block supplies a lower bound, not a finite-mode model. Positive port
   weights are retained. The l^(-8) bound follows from the stated
   finite Hankel square identity and Fekete evaluation estimate.
6. **No independent complex load.** AX=Y is solved only with A real
   symmetric. Rank two, rank one and zero are all treated. The explicit
   c=e1, b=-ie1+ie2 algebraic test demonstrates why scalar optical
   compatibility alone is insufficient in rank one. It is not described
   as a physical counterexample.
7. **Same actual tuning and transfer.** The reused n27 argument is tied
   to the exact root f_h(t_h²A), through its complex-parameter Cauchy
   estimate. Zero mouth jets are handled by additive column convergence.
   No absolute remainder is multiplied by a divergent resonant amplitude.
8. **One full analytic norm.** The infinite kernel series in (7.4) is
   convergent at a strict positive propagation margin. It proves a
   common norm for all angular tails at fixed l; it does not extrapolate
   n28's false stronger width or pass through a port singularity.
9. **No false density/endpoint claim.** Each finite-l passive class is
   proper; changing l changes the full background and its load. No
   non-density theorem for their union follows. The radius and gap
   bounds expose the lack of a fixed bounded infinite-order limit.
   Unknown joint constants are explicitly left unknown.
10. **Whole-wall gap is substantive.** There is no complete seed wall,
    no certified small compatible residual and no functional repair.
    Finite source controls plus real outer-wall speed have an infinite
    phase cokernel at a regular zero wall. The old three-mode argument
    is credited; increasing finite l does not cure it. Neither this
    linear obstruction nor the special known-shape exclusions proves
    general physical impossibility.

## Actual-source reuse and novelty limits

The strongest new inputs here are the general product-map spectrum and
uniform L² inverse cost, the complete finite-l open-body realization
with explicit nonuniform spectral costs, and the Fekete/full-Gram
polynomial bound. C049/C050's actual source machinery, n27's relative
transfer and sub56's passive sphere/phase distinction are credited.
The packet's generalized transfer is an author-level internal reuse,
not a second independent proof of AP or native acceptance of n27.
No historical paper-wide originality claim is made.

The source functionals are self-contained in S; P includes definitions
before their consumers. The ordinary/FF4 factor and the sign of the
optical sphere were checked at A=0, where c=iG^(-1)b/k. No arbitrary
control of both A and the same geometry's G,b is asserted at finite h.
Only normalized finite-h coefficients converging to c are concluded.

## Execution disclosure

At startup I followed the general AGENTS recall rule and ran
`tail -n 12 local_memory/notes.jsonl` and
`tail -n 3 local_memory/events.jsonl` on THIS worker's files.
The narrower current TASK says no private-memory reading. Those two
reads should have been omitted under that instruction. They supplied
only earlier route/status awareness and are not used as proof premises.
No other worker's private data was accessed, and no further private
memory read was made after identifying the mismatch. The later own
local-memory entry is a write required by the standing reporting workflow.

Combined source outputs initially truncated some sections. Needed n27
and review passages were read again in narrower chunks. Unread history
is not credited as read. Missing guessed GUIDANCE/source-map/card paths
were read-only errors, corrected through named task/public sources.
One apply_patch failed its context check and was rerun with the correct
context; no mathematical result depends on the failed edit.

No math compute, fact gate, new actor, external communication, Goal or
model/account action occurred. Native publication and readback are
recorded separately after packet completion. The mandatory timestamped
round report is written under ../../worker_report/stage11n/.
[
  {
    "key": "NOeS22-Bourget",
    "authors": ["Giuseppe Negro", "Diogo Oliveira e Silva"],
    "title": "Intermittent symmetry breaking and stability of the sharp Agmon–Hörmander estimate on the sphere",
    "arxiv": "2107.14273v2",
    "year": 2022,
    "theorem_id": "Lemma 8",
    "cited_for": "Rational nonnegative Bessel orders separated by a positive integer have no common nonzero zero; applied to orders l+1/2.",
    "url": "https://arxiv.org/abs/2107.14273v2",
    "grounding": "Native search_arxiv_theorems returned the complete Lemma 8 statement; exact v2 Appendix A read."
  },
  {
    "key": "SAK23-products",
    "authors": ["Nathan Schroeder", "Weaam Alhejaili", "Chiu-Yen Kao"],
    "title": "Steklov Eigenvalue Problems on Nearly Spherical and Nearly Annular Domains",
    "arxiv": "2310.19585v1",
    "year": 2023,
    "theorem_id": "Proposition 2.2; equation (6.3)",
    "cited_for": "Product-inclusion and triple-harmonic context only; not arbitrary symmetric controllability or a Helmholtz cavity result.",
    "url": "https://arxiv.org/abs/2310.19585v1",
    "grounding": "Native search_arxiv_theorems returned Proposition 2.2; relevant exact PDF sections read."
  },
  {
    "key": "DLMF-Gaunt",
    "authors": ["NIST Digital Library of Mathematical Functions"],
    "title": "Chapter 34, 3j symbols, equations 34.3.5 and 34.3.21",
    "year": 2026,
    "cited_for": "Exact zero-magnetic-index factorial coefficient and triple-Legendre integral with the complete triangle/parity conditions.",
    "url": "https://dlmf.nist.gov/34.3",
    "version": "1.2.8"
  },
  {
    "key": "DLMF-Hankel-squares",
    "authors": ["NIST Digital Library of Mathematical Functions"],
    "title": "Chapter 10, Spherical Bessel explicit formulas, equations 10.49.17–18",
    "year": 2026,
    "cited_for": "Complete finite positive coefficient expansion of j_l(z)^2+y_l(z)^2 at real positive z, used for the full-Gram lower bound.",
    "url": "https://dlmf.nist.gov/10.49",
    "version": "1.2.8"
  }
]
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
