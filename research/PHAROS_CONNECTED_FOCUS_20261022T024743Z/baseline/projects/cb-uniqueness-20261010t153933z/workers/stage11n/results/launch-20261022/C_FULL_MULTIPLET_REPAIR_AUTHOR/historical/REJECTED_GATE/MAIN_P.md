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

