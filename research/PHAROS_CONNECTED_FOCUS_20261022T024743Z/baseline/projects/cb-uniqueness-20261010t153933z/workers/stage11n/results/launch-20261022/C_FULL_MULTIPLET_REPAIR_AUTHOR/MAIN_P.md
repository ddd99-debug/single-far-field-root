# Integrated author proof and exact remaining whole-wall budget

This is the complete corrected main argument. Both full CORRECTED N27
modules are included in the assembled proof and retain all geometry,
spectrum, source, receiver and transfer arguments. Original N27, N29 and
the rejected gate bytes are preserved only as historical sources; they
are not carrying proof steps of this revision. No accepted predecessor
is assumed. The norm convention is S: geometric matrix spaces use
Frobenius norm, coefficient inverses use Euclidean operator norm, and
column operators have Euclidean domain. Section 6 checks every finite-l
transfer interface; §7A proves the complete new analytic interface.
The outgoing aperture limit invokes no external transfer theorem.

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
Pairing the residual once more with the correction gives
||Z(h,0)||_op<=M_l A_l² h³, then
||Z(h,0)||_F<=sqrt(n) M_l A_l² h³. Thus the C1 constant includes this
explicit sqrt(n); it is not declared independent of l.

The pulled-back coefficients are J_f=det DT_f and
A_f=J_f DT_f^(-1)DT_f^(-T). Their first two derivatives are bounded
on the chosen f ball by the explicit finite extension norms K_(l,1).
Differentiating the full W_h inverse shows the same for w and Z with
constants involving M_l. Since derivative lifts have zero moments,

    D Z[f']_ij=(D B_f[f'])(w_i,w_j).

At f=0 replace w_i,w_j by φ_i,φ_j using (5.1); the error is
O_l(h^(3/2))||f'||_2 in matrix operator norm, and at most sqrt(n)
times this in Frobenius norm. The remaining derivative is (A3).
The Hessian is likewise measured as a bilinear map L² times L² to
Frobenius, with this finite matrix conversion paid in C_l. This proves
(C1), using the entire complement and not a deleted spectral tail.

Put a0=sqrt(2π)/k², the inverse bound from (Sym_n,Frobenius) to
(E_l,L²) for -2k²T_l. Make the derivative perturbation at zero less
than 1/(4a0) in the L²-to-Frobenius norm. Then
||L_h^(-1)||_(F->L²)<=4a0/3, in particular <=2a0.
Write F_h(f)=F_h(0)+L_h f+R_h(f). The second derivative bound gives
||R_h(f)||_F<=C_l||f||_2² and
||DR_h(f)||_(L²->F)<=C_l||f||_2.
For ||M||_F<=C0 h³ solve the exact real equation

    f=L_h^(-1)[M-F_h(0)-R_h(f)].                            (5.2)

On a ball of radius C'_l h³ this is invariant and contracts for all
sufficiently small h. Its limit is real and gives (C2). By decreasing
h further, the derivative variation from zero on this ball is less
than 1/(4a0), so its total difference from -2k²T_l is less than
1/(2a0). Its inverse norm from Frobenius to L² is at most 2a0;
integration along the target segment gives the Lipschitz
constant in (C2). No second constraint fixes the perturbed closed
spectrum. In particular M=t_h²A with fixed A is always in the allowable
ball once h is small enough. If only an operator-norm bound on the
chosen A is available, use ||A||_F<=sqrt(n)||A||_op: at this FIXED n,
t_h²sqrt(n)||A||_op=o(h³). This does not alter the l-independent
Frobenius-to-L² inverse constant a0.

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
is carrying/N27_P_CORRECTED.md §§8–9 and 10A, in its entire energy/trace form.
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

Cauchy's formula in the complex L²(E_l) ball gives a bound from that
parameter space to each stated column target, including S_L L¹ trace.
In an L²-orthonormal basis of d_l=(l+1)(2l+1) controls, coordinate
disks of radius c_l h²/2 give each partial derivative at most
2C_l t_h/(c_l h²). Summing by Cauchy--Schwarz costs sqrt(d_l),
so ||D_f(column)||_(L²->target)<=C'_l t_h/h² with that factor
explicitly included. It is not a dimension-free degree estimate. Since the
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

### 7A. Complete complex propagation, branches, and wall targets

This section supplies the entire analytic interface of S, part F. It
does not use the rejected phrase "after a width loss" as an assumption.
Write L=L_l and use exactly the data I,delta_-,delta_+,sigma_-,sigma_+,
tau,s,epsilon,a_* and the finite wall atlas of F2--F10.

**Uniform radial estimates, including the low degrees.**
For an integer a>=0 the finite spherical Hankel identity from carrying
N27 §2 can be written

    h_a^(1)(w)=-i(2a-1)!! w^(-a-1) B_a(w),
    B_a(w)=e^(iw) sum_(m=0)^a (-iw)^m b_(a,m)/m!,
    b_(a,m)=product_(q=0)^(m-1) [2(a-q)/(2a-q)].                    (7A.1)

Use (-1)!!=1 and the empty product=1; for a=0 the sum is 1.
For a>=1, 0<=b_(a,m)<=1 and

    0<=1-b_(a,m)<=sum_(q=0)^(m-1) q/(2a-q)
                                   <=m(m-1)/(2a).                 (7A.2)

On |w|<=W the difference between the polynomial in (7A.1) and e^(-iw)
is bounded by (1/(2a))sum_m m(m-1)W^m/m! plus the exponential tail
sum_(m>a) W^m/m!. The latter is at most
(1/a)sum_m m W^m/m!. Thus

    sup_(|w|<=W) |B_a(w)-1| <= C(W)/a,                             (7A.3)

with the explicit finite bound
C(W)=e^W[(W²/2)e^W+We^W] sufficient. This proves the needed uniform
complex estimate rather than a real-ray asymptotic alone.

For every real b>0, h_a^(1)(kb) is nonzero: j_a and y_a cannot vanish
together because their Wronskian is 1/(kb)^2. For all sufficiently large a
(7A.3) bounds B_a(kb) away from zero and bounds B_a(kz) on the CLOSED
radial neighborhood. The finitely many remaining ratios are bounded
there because z stays away from zero. Consequently there is a finite
C_rad(k,b,I,delta_+) such that, for ALL a>=0,

    M_a(b):=sup_(z in D_(I,delta_+))
                  |h_a^(1)(kz)/h_a^(1)(kb)|
            <= C_rad (b/a_*)^(a+1).                               (7A.4)

This definition of the constant includes the finitely many low outgoing
degrees, without a large-degree threshold hidden in a uniform formula.
It may be evaluated as the maximum of those finite suprema and the
large-degree bound from (7A.3). No computation is used here.

For r in I the open disk |z-r|<delta_+ lies in D_(I,delta_+).
Cauchy's formula with radii increasing to delta_+ gives
sup_I |partial_r^j ratio|<=j! delta_+^(-j)M_a(b).
For z in D_(I,delta_-) the same argument has radius
delta_+-delta_-. These estimates pay every stated radial derivative
and compact radial interval.

**Every complex angular mode.**
For omega in Q_sigma write t=asinh|Im omega|. The quadric equation gives

    |Re omega|=cosh t,    Re omega·Im omega=0.

The polynomial continuation of the addition identity, with its second
argument conjugate(omega), yields

    sum_m |Y_(a,m)(omega)|²
       =(2a+1) P_a(omega·conjugate(omega))/(4pi)
       =(2a+1) P_a(cosh(2t))/(4pi)
       <=(2a+1)e^(2at)/(4pi).                                    (7A.5)

Here the elementary integral
P_a(cosh v)=(2pi)^(-1)int_0^(2pi)(cosh v+sinh v cos theta)^a dtheta
proves the last inequality. To verify that integral, sum its coefficients
against q^a near q=0, integrate the resulting geometric series and use
the substitution tan(theta/2); the integral is
(1-2q cosh v+q²)^(-1/2), the Legendre generating function. Thus no
complex spherical harmonic bound is being imported without its proof.

At a real source xi the addition identity gives
sum_m |Y_(a,m)(xi)|²=(2a+1)/(4pi).
The sum of squared spherical gradients is rotation invariant; integrating
it and using -Delta_S² Y_(a,m)=a(a+1)Y_(a,m) gives
sum_m |grad_S² Y_(a,m)(xi)|²=a(a+1)(2a+1)/(4pi).
Cauchy--Schwarz and physical tangential scaling by L^(-1) now give
exactly the two majorants K_+,K'_+ in F5.

By (7A.4), each term of either majorant is bounded by a fixed polynomial
in a times exp[-(log(a_*/L)-sigma_+)a]. F2 gives a strictly positive
exponent gap. The Weierstrass criterion therefore gives uniform absolute
convergence of the COMPLETE kernel and of its source-tangential
derivative in the X_+ norm. It gives bounded maps from measures by
integration of this majorant. Holomorphy follows from locally uniform
convergence; all derivatives needed for the Helmholtz equation converge
on smaller neighborhoods by Cauchy's formula. Every summand solves the
complexified Helmholtz equation. Hence the sum gives one holomorphic
Helmholtz field. On real r>L it agrees with the outgoing exterior
Dirichlet kernel, by its full harmonic expansion and uniqueness.
All degrees a=0,1,... and all m=-a,...,a are retained.

For the coefficient norm F6, a measure of variation at most M has
degree-a coefficient-vector norm at most
L^(-2)M |ratio| sqrt((2a+1)/(4pi)).
Sum the derivative versions through q=j using the previous Cauchy
bound. The result is precisely K_j M, and source differentiation is
bounded by K'_j M. The weighted l1 sum of the C^j(I) spaces is Banach,
so F6 is a complete norm, not a highest-derivative seminorm. The positive gap log(a_*/L)-tau pays any fixed factor (1+a)^s.
This proves F6--F7, including full radial derivatives. The single-sphere
case F1 with ANY 0<tau<log(rho/L) follows by choosing a sufficiently short nondegenerate I around rho and
delta_+,sigma_+,epsilon small enough. No positive angular width is lost
from the stated single-sphere range.

**One physical domain and explicit distance branches.**
The radial neighborhood lies in Re z>0. If x=z omega, then x·x=z².
The square of a number with positive real part is never on the
nonpositive real axis. The principal square root gives z uniquely,
and omega=x/z. Thus F3's product map is a biholomorphism onto the
specified Omega, with that single inverse; it is not a collection
of independent continuations at different real points.

For a real xi set u=omega·xi. If t>0, the orthogonality of Re omega and
Im omega shows that u lies in the filled ellipse with semiaxes
cosh t and sinh t: write u=cosh t alpha+i sinh t beta,
alpha²+beta²<=1. The roots lambda,lambda^(-1) of
lambda²-2u lambda+1=0 both have modulus between e^(-t) and e^t.
Indeed, a root of modulus R>e^t would write u as
[(R+R^(-1))/2]cos theta+i[(R-R^(-1))/2]sin theta,
outside that ellipse; the root product is one. At t=0 the interval
[-1,1] gives roots of modulus one.

For |q|e^(sigma_+)<1 define

    LogD2(q,u)=-sum_(m>=1) q^m[lambda^m+lambda^(-m)]/m,
    D(q,u)=exp(LogD2(q,u)/2).                                         (7A.6)

The bracket is a polynomial in u (its recurrence is
S_(m+1)=2uS_m-S_(m-1), S_0=2,S_1=2u).
The bound 2e^(m sigma_+) proves uniform convergence on every smaller
q disk; the expression does not depend on the choice of either root.
Its exponential squares to 1-2qu+q², by the logarithm series of the
two factors. It is nonzero and equals 1 at q=0. Since F2 implies
|L/z|e^(sigma_+)<1 with a strict uniform margin, zD(L/z,u) is the
claimed nonvanishing distance branch. For real geometry its value
is the positive distance. Thus the radial factors and the fundamental
distance branch both avoid their possible complex singularities.
The Dirichlet kernel itself is the normally convergent F4 series;
no further branch or unknown singularity is assumed away.

**Bounded outgoing continuation from a whole trace.**
Let g be in A_(rho,tau_0,s_0). Multiplication of its degree-a coefficient
vector by the radial ratio and evaluation using (7A.5) proves

    ||E_rho g||_(X_+)
       <= [sup_a M_a(rho)e^(sigma_+ a)sqrt((2a+1)/(4pi))
                         e^(-tau_0 a)(1+a)^(-s_0)]
                                                    ||g||_(rho,tau_0,s_0).
                                                                    (7A.7)

By (7A.4) and F9 the bracket is finite: a polynomial times
exp(-epsilon_0 a) is bounded. The same majorant proves joint holomorphy,
so the operation is an actual continuation of the complete outgoing
series. If the source field is an outgoing exterior solution, equality
on a real outer annulus follows coefficient by coefficient; continuation
then gives this same realization throughout Omega. The radial derivative
bound stated after F9 follows from Cauchy on the nested radial domains.
This proves a bounded restriction/continuation operator with a declared
domain and codomain. It does not claim that unrestricted analytic
continuation from an arbitrary smooth trace is bounded.

**Full columns at the same tuned root.**
The relative aperture proof of §6 and corrected carrying N27 §10A gives
uniform variation bounds for nu_(h,j), convergence of every aperture
mass, and d_h<=C_l h/k, all at f_h(t_h²A).
For each j the exact representation is

    t_h^(-1)w_j^phys=sum_p int_(aperture p) P_y dnu_(h,j)(y).

Subtract H_j, first replace each P_y by P_(y_p), then subtract its
limiting mass. The first error has X_+ norm at most d_h K'_+ M_TV,
using the shortest source-sphere arc and the full source derivative.
The second has norm at most K_+ epsilon_mass(h).
For an arbitrary vector c, sum |c_j| times these bounds and use
sum |c_j|<=sqrt(n)||c||_2. This proves F12 with its explicit dimension
factor. The same reasoning with K_j,K'_j proves the F6 version.
No norm of a measure difference to Dirac is used. The full analytic
output converges although total-variation convergence of such measures
would generally be false.

For the background choose the b in S after F12 and put
q_h=v_(h,e)-V_e. It is outgoing and homogeneous for r>L and
||q_h||_(H¹(B_T))<=C_l h^(3/2), with T chosen beyond b.
Its trace g_h(b omega) has
||g_h||_(L²(S²,domega))<=C_trace(b,T) C_l h^(3/2).
The complete outgoing expansion outside S_b, continued by (7A.4),
has X_+ norm at most

    C_b ||g_h||_2,
    C_b=[sum_(a>=0) M_a(b)^2 (2a+1)e^(2sigma_+ a)/(4pi)]^(1/2).
                                                                    (7A.8)

This is Cauchy--Schwarz over ALL degree and magnetic coefficients.
The chosen b makes b e^(sigma_+)<a_*, so the series is finite.
For F6 replace C_b by

    [sum_(a>=0) e^(2tau a)(1+a)^(2s)
       (sum_(q=0)^j sup_(r in I)|partial_r^q
                  (h_a^(1)(kr)/h_a^(1)(kb))|)^2]^(1/2).               (7A.9)

It is finite for the same reason. These formulas specify C_bg completely
in terms of a fixed trace constant, the already established full
complement bound and convergent known-kernel series. They are independent
of h. The continued fields agree with the actual fields on a nonempty
real outer region and hence on their common real exterior. V_e has
the representation p_e-P_L[p_e|S_L], with physical area measure in
P_L; this proves its analytic realization. The incident term is entire
and bounded here, for example by
exp(k(r_++delta_+)sqrt(cosh(2sigma_+))). For completeness, its F6
norm is finite as well. Expand the plane as
sum_(v>=0)(ikr)^v(e·omega)^v/v!. The degree-a projection vanishes
when a>v, and has L² norm at most sqrt(4pi) for the polynomial
(e·omega)^v on the real sphere. After q radial derivatives its
coefficient is bounded by k^v r_+^(v-q)/(v-q)! for v>=q.
Summing the F6 weights first over a<=v costs at most
(v+1)^(s+1)e^(tau v). The remaining factorial series converges
for every fixed q<=j. The Poisson part is already covered by F7.

The full far-field convergence remains in every fixed C^m(S²) by the
factorial tail in carrying N27 §2/§7. In the Euclidean-to-L² operator
norm it implies

    ||Gtilde_h-G||_op
       <= (||Ftilde_h||_op+||F||_op)||Ftilde_h-F||_op ->0,
    ||btilde_h-b||_2
       <=4pi ||Ftilde_h-F||_(C^n->C^0(S²)) ->0,                    (7A.10)

where Ftilde_h=t_h^(-1)F_h. The latter evaluation bound uses the
Euclidean norm of the row (f_1(-e),...,f_n(-e)); its norm equals the
norm of the associated scalar linear functional even without conjugates.
If a Frobenius Gram estimate is desired, multiply the first bound by
sqrt(n). No dimension-free Frobenius estimate is inferred.

**Finite complex wall atlas and completeness.**
Take the fixed charts of F10. Their images are all inside the same
Omega_+ and their inverse coordinates are the same holomorphic r,omega
just proved. Thus the pullbacks of any u in X_+ are holomorphic on
D^2_(R_nu), bounded by ||u||_(X_+), and agree whenever two complex chart points
have the same physical image.
Restriction to D^2_(r_nu) proves ||R_Sigma||<=1.

A uniform Cauchy sequence in H^infinity converges uniformly to a bounded
function and locally uniformly to a holomorphic function, so H^infinity
is Banach. Its finite product is also Banach. The conditions
of equality at complex overlap points are intersections of kernels of
continuous evaluation differences, hence closed. A tuple determines
one function on the complete wall because the smaller real patches
cover it; holomorphic uniqueness on the real chart prevents any
extra arbitrary complex extension for a fixed trace. This proves
the claimed complete target is a Banach space. Cauchy's formula in
each complex chart variable, with radii approaching R_nu-r_nu,
gives exactly F11, retaining mixed derivatives and every angular mode.

To justify the quantified per-wall statement, first enclose any fixed
compact analytic Sigma outside B_L in the INTERIOR of a compact radial
interval I. Choose positive delta_+ and sigma_+ sufficiently small for
F2, with smaller positive delta_-,sigma_-. Real analytic local
parametrizations extend holomorphically near each real point. A nonzero
two-by-two derivative minor remains nonzero locally; the holomorphic
inverse of that coordinate projection gives a local embedding. Shrink
to such an embedding chart before choosing its closed polydisc.
At that point the radial coordinate is a positive real number in
int(I), and the angular coordinate has zero imaginary part.
Continuity, the positive radial branch and a further shrinking of
each complex polydisc enforce F10 on its closure. Start with smaller
real neighborhoods that still cover Sigma and use compactness to
extract finitely many; shrink extensions while retaining that cover,
then choose t_nu<r_nu<R_nu. This supplies a finite atlas satisfying
all conditions. It gives no common width over an unrestricted family
of analytic walls. A family with a supplied common atlas bound and
the same strict inclusions does inherit these same constants.

Finally apply this bounded restriction to the actual column and
background differences. The finite-vector inverse estimate in §8
then gives F13 in X_+ and the identical bound in the ENTIRE wall
space. Thus no new analytic regularity of the moving source boundary
is being assumed; analyticity comes from full exterior propagation
to a fixed separated tube. A smooth nonanalytic wall can use the
already established full Sobolev traces, with its own fixed trace
constant. A whole-wall zero or a nonlinear phase repair is a separate
hypothesis, as retained in §9.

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
3||R||_op<=3||Y||_op/sigma_min X. Its Frobenius bound is at
most sqrt(n) times this operator bound. An arbitrary symmetric operator on span(X)^⊥
may be added, explaining all the remaining matrix freedom.

The off-diagonal equality in X^TY is
x·v+kx·Gx=y·u-ky·Gy, exactly E3. If rank X=1, write
c=e^(iθ)z, z real nonzero. Its imaginary equation is E5, and the
real equation Az=r=Re(e^(-iθ)b) has the symmetric solution

    A=(rz^T+zr^T)/||z||²-(z·r)zz^T/||z||⁴,
    ||A||_op<=3||r||_2/||z||_2,
    ||A||_F<=3sqrt(n)||r||_2/||z||_2.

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
For a real symmetric A and real positive G put M=A-ikG and
g=lambda_min G. For every z in C^n,
kg||z||_2²<=|Im(z*Mz)|<=|z*Mz|<=||z||_2||Mz||_2.
Thus M is invertible and

    ||M^(-1)||_op<=1/(kg),   ||M^(-1)||_F<=sqrt(n)/(kg).

At A=0 the exact Frobenius value is k^(-1)(sum_j lambda_j(G)^(-2))^(1/2);
this checks why the second estimate cannot be replaced by the first.
If ||Gtilde_h-G||_op<=g/2, then Gtilde_h>=gI/2 and the actual
inverse has operator bound 2/(kg). Subtract the exact equations at c
and t_h alpha_h to obtain

    ||t_h alpha_h-c||_2 <= 2/(kg)
       [||btilde_h-b||_2+k||Gtilde_h-G||_op||c||_2].        (8.1)

The convergence of these two errors is (7A.10), including its full
point-evaluation load. A Frobenius upper bound on the Gram error may
replace its operator norm because ||.||_op<=||.||_F, without an
extra dimension loss. The displayed inverse itself is always operator
norm when acting on the load.

For any full analytic space X in §7A the actual response error is
bounded by

    ||v_h-V||_X + ||Htilde_h-H||_(C^n->X)||c||_2
               +||Htilde_h||_(C^n->X)||t_h alpha_h-c||_2.   (8.2)

These are Banach operator norms of column maps, not Frobenius matrix
norms. F12 supplies the sqrt(n) conversion when columnwise bounds are
used. The explicit X_+ version is F13; restriction to the whole fixed
analytic wall has norm <=1 by §7A.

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
forcing. For the separate algebraic m-port definition in S E, R_m is the
m-by-n real matrix gamma_l W^(m)E^(m), with p=1,...,m and j=1,...,n.
For any c its port coefficient vector is R_m c, so its range has
complex dimension rank(E^(m))<=n<m. No inverse congruence is used for
this rectangular matrix. This is only the stated coefficient restriction;
it is not an additional geometrically implemented m-port theorem. Positive widths/weights have never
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
corresponding full Sobolev trace error, with the fixed wall trace constant.
For a fixed analytic Sigma with the F10 atlas, §7A supplies the full
A_(Sigma,atlas) error by a map of norm <=1 under F2. An inward trace
continuation uses F9 explicitly. No assertion about an arbitrary wall
with an unspecified complex width is used.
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
