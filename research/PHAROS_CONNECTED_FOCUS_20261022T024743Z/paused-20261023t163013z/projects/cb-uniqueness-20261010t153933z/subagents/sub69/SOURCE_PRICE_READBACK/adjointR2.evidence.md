
<!-- FILE: actual_adjoint_round2/S.md -->

# Actual-source annihilator bound on the qualified seed and its first outer path

execution_backend: PHAROS. Worker closureadjoint, continuation round 2.
Status: AUTHOR_RESEARCH / UNVERIFIED. One complete candidate, with internal
supporting arguments in P.md. No fact_submit is authorized or performed.
The native first-H fact is ac6edaca56e3ddfa. Nothing here upgrades its first
reuse to an invariant iteration or an exact original counterexample.

## Fixed objects, complete controls and duals

Fix k>0 and d in S² before geometry, and p(x)=exp(ik d·x) with coefficient
one. Legal CB materials are nonempty, bounded and path connected, with
complete connected compact embedded one-sided C∞ boundary and connected
own exterior. Every material normal points into its own fluid. Physical
area is used in all wall integrals. For an outgoing field w use FF4,
w(rω)=exp(ikr)F_w(ω)/(4πr)+O(r^-2), and w∞=F_w/(4π).

Let e3=d, R0=32/k, a0=8/k and let B be the actual outer solid torus
{(sqrt(x1²+x2²)-R0)²+x3²<a0²}. Set Σ=∂B, ν=ν_B, q=∂ν U_B, and
Y0(θ,φ)=((R0+a0 cosθ)cosφ,(R0+a0 cosθ)sinφ,a0 sinθ),
J0(θ)=a0(R0+a0 cosθ). The native be009316fe50f7a8 continuation of U_B
through its complete wall is denoted W. For a sufficiently small INITIAL
gap δ>0, Cδ is the torus of minor radius a0-δ, Γδ=∂Cδ,
Yδ=Y0-δν, Jδ=(a0-δ)(R0+(a0-δ)cosθ), and gδ=W|Γδ.
Eδ and Pδ,y are the complete outgoing Dirichlet solver and its kernel per
unit physical area for Cδ; δ=0 means B. Λ0 is the scalar outgoing DtN of B.

The fixed master observation spaces are

 A={50/k<|x|<52/k}, A+={46/k<|x|<54/k},
 X=H²(A;C)⊕H²(S²;C), Y+=H²(A+;C)⊕H²(S²;C).

Obs w=(w,F_w) on these sets. Cartesian multiindices through order two
occur once. The sphere norm is the sum of the squared L² norms of the
function, covariant gradient and covariant Hessian. The sphere has ordinary
area 4π. Inner products are conjugate-linear in the first entry; real
pairings mean their real parts. Restriction Y+→X has norm at most one.

For every material E, U_E=p+s_E is its actual solution of
(Δ+k²)U_E=0 on its complete own exterior, U_E=0 on its complete wall,
with s_E outgoing. E_E denotes the complete outgoing exterior Dirichlet
solver, P_E,y its physical-area Poisson kernel, and G_E⁺ its Dirichlet
Green function normalized by (Δ+k²)G_E⁺=-δ_y.

Let D=Dδ,n,h be an actual τ=0 inner seed of the ac6/affc/be009 construction,
with n finite even, s=2π/n and h>0. It has all n² channels, the whole
three-dimensional cavity kernel, all six real tuning coordinates, full
complement, original load and full radiation Gram. Its gap from Σ is at
least δ. All geometry lies inside |x|<44/k. No limiting h=0 material is used.
Write t_h=h³exp(-μ_ch/h), where μ_ch² is the lowest Dirichlet eigenvalue
of the unit disk. A_m is this design's fixed real symmetric 3-by-3 Schur
target. The complete lifts w_1,w_2,w_3 have unit coordinate moments in the
three real orthonormal degree-one cavity eigenfunctions and are orthogonal
to the entire zero-moment space for the full outgoing bilinear weak form.
Their Schur matrix is Z_h, with Re Z_h=t_h²A_m at the actual six-root.

For any actual strictly nested pair (D,Ba) below write Γ=∂D, Σa=∂Ba,
qa=∂ν_Ba U_Ba, qD=∂ν_D U_D, Ra=Obs(U_Ba-U_D), ea=||Ra||X.
The ordinary derivative for REAL smooth normal velocities is

 La(fD,fB)=Obs E_D(qD fD)-Obs E_Ba(qa fB).                 (S1)

The control norm is the direct sum of the physical H^r wall norms, for one
fixed integer r≥4; H^r uses all covariant derivatives through r. For a
continuous REAL functional λ on the ENTIRE product X put
λC(v)=λ(v)-iλ(iv), KE,y=Obs P_E,y, aE(y)=conj(λC(KE,y)), and ηa=aBa.
These are the actual pullbacks of λ, not freely chosen densities. The full
ordinary annihilator equations are

 Re(qD conj(aD))=0 on Γ,  Re(qa conj(ηa))=0 on Σa.         (S2)

All zeros are retained in these product equations. Define the outgoing
field on the complete G_D by

 za(x)=∫Σa G_D⁺(x,y)conj(ηa(y))dS_y.                    (S3)

It has zero complete trace on Γ and distributional equation
(Δ+k²)za=-conj(ηa)δΣa. The exact source identity, reconstructed in P, is

 λ(Ra)=-Re F_za(-d).                                    (S4)

No assertion of zero whole adjoint radiation is needed.

## The actual leading source and its internally proved cancellation

Choose θ* as in native ac6 before δ: Im(conj(q)q')(θ*)≠0 and
q(θ*+π)≠0. Put θb=θ*+π, y=Y0(θb,π), yδ=Yδ(θb,π), J=J0(θb),
c0=(1,i,0)^t, fδ=(Re gδ,Im gδ,cosφ), Hδ0=Eδ fδ and Fδ0=Hδ0∞.
For a three-column source map H set b(H)=4πH∞(-d) and G(H)=(H∞)*H∞.
The exact leading source retained from ac6 is

 Dδsrc=Jδ(θb)Pδ,yδ fδ(θb,π)^t,
 rδ=[-Im(c0* b(Dδsrc))-2k Re〈Fδ0c0,Dδsrc∞c0〉]
                                            /(k||Fδ0c0||²),
 Lδ=Dδsrc c0+rδ Eδgδ.                                  (S5)

The superscript src distinguishes a source map from the material D.
Every far field inside this quotient is ordinary, not FF4.
Set Q=E0q, γQ=||Q∞||²L²(S²)>0, and

 r*=J/(kγQ){Im(conj(q(y))(Λ0q)(y))
                    -2k Re[q(y)〈Q∞,P0,y∞〉]},
 Z=-J q(y)Obs P0,y-r*Obs Q.                             (S6)

The half-turn T=diag(-1,-1,1) is an isometry of this exact Cartesian norm.
Let Z-= -J q(y)Obs(P0,y-P0,Ty)/2, z=||Z-||X>0 and c=z/2.
There are δ0>0 and finite C_L,C_U, depending only on B,p, the original
collar and selected point, for which every 0<δ≤δ0 satisfies

 |rδ-r*|≤C_rδ,  ||Obs Lδ-δZ||Y+≤C_Lδ²,
 cδ≤||Lδ||X≤||Lδ||Y+≤C_Uδ.                             (S7)

This includes the even passive part. It is reconstructed internally from
native shape calculus and the original reciprocal load; closureprice
GM3a0cce39b5685d4f receives method credit, not predecessor status.

For the actual finite source design there is a finite C_R(δ), independent
of sufficiently large n, such that the full source bias is ≤C_R(δ)s³.
The COMPLETE positive-h transfer modulus Eδ,n(h) is specified in P§4;
it includes aperture measures, all three coefficients, full Gram, original
load and background. It tends to zero for each fixed δ,n. Put

 Δ=C_R(δ)s³+Eδ,n(h),  ω=Δ/(s²δ).                         (S8)

Then the actual initial residual obeys

 ||R0-s²Obs Lδ||Y+≤Δ,
 (c-ω)s²δ≤e0≤(C_U+ω)s²δ.                               (S9)

Here e0 means the actual initial residual norm, not a projection threshold.
Assume ω≤c/2. For EVERY λ satisfying BOTH actual equations (S2) at a=0
(with λ≠0 for the relative quotient),

 |Re F_z0(-d)|≤[C_Ls²δ²+Δ]||λ||X',
 |λ(R0)|/(e0||λ||X')≤(C_Lδ+ω)/(c-ω).                   (S10)

The proof uses the outer equation as a sufficient cancellation. It does
not replace the full two-wall annihilator by an arbitrary outer density.

## Actual first outer path, with no updated-source hypothesis

Let f* be the one fixed real T-odd trigonometric polynomial selected in
native ac6 before δ,n,h. Let Ψa be its fixed collar map of height a f*;
Ba=Ψa(B), D stays EXACTLY fixed. Set

 f*,a(Ψa y)=f*(y)ν(y)·ν_Ba(Ψa y),
 Va=Obs E_Ba(qa f*,a), v0=||V0||X,
 a*=t0(R0,V0)_R/v0², t0=1/4.                            (S11)

We use only the accepted first path 0≤a≤a*. All of its native source,
geometry, first-reuse and reserve tests are intersected with the extra
initial choices in this statement. No previously frozen instance is
changed. Native ac6 gives actual derivative dRa/da=-Va, the path
Lipschitz constant Lresp, Taylor constant M and nonincrease ea≤e0.
Its response reserve gives the explicit lower bound

 ea≥κ e0, κ=47/64, for all 0≤a≤a*.                      (S12)

Let ℐa(y) be the physical area Jacobian Σ→Σa and define the reference
kernel of the ACTUAL outer derivative

 Ka(y)=qa(Ψa y)[ν(y)·ν_Ba(Ψa y)]ℐa(y)Obs P_Ba,Ψa y,
 Za=-J Ka(y)-r*∫Σ Ka(x)dS_x.                            (S13)

The same original point y occurs in the first term. A fixed outer constant
C_tr satisfies ||Za-Z||Y+≤C_tr|a| throughout a preselected small chart.
It depends on B,f*, all required finite derivatives and the complete outer
inverse, not on n,h or the inner inverse. Za is a mathematical test of the
actual outer wall equation; it is not a newly chosen physical source.

For every actual full two-wall annihilator at this MOVED pair,

 |λ(Ra)|≤N_a||λ||X',
 N_a=C_Ls²δ²+Δ+C_tr s²δ a+(Lresp/2)a².                  (S14)

Only the initial actual source representation is used. The new wall qa,
normal, area and Green kernel in (S13) are all current. No continuation of
U_B through the moved material, new passive solve, or differentiated h-limit
is assumed. This covers the actual first returned state a=a*, and does not
cover an arbitrary infinite sequence of later states.

Since a≤A0s²δ with A0=t0(C_U+c/2)/v0, (S14) gives

 N_a/ea≤[C_Lδ+ω+C_step s²δ]/[κ(c-ω)],
 C_step=C_tr A0+(Lresp/2)A0².                            (S15)

## Optical debit and exact constrained-retuned scope

At each actual Ba put γ=k/(16π²), χa=iqa, Waχ=Obs E_Baχa,
ma=||qa||²L²(Σa), and

 ℓ_D(v)=Im F_v(d)-2γ Re∫S² F_v conj(F_D),
 da=ℓ_D(Waχ), αa=γ||F_Ra||²/da,
 Ra,proj=Ra-αa Waχ.                                    (S16)

On one fixed small outer chart there are a uniform positive residual cap
e_proj and a finite C_proj such that ea≤e_proj implies
da≥ma/2>0 and ||Ra,proj-Ra||X≤C_proj ea². These constants depend only
on the outer chart and original p. The projection is not an ordinary
physical control. In particular nonradiating adjoints can acquire this
charged error. Combining (S4),(S14),(S16) proves

 |Re F_za(-d)+αa Re∫Σa iqa conj(ηa)|
       ≤[N_a+C_proj ea²]||λ||X'.                       (S17)

For a LOCAL R35 retuned inner map, use only a native-admissible exposed
support P separated from every mouth, route, cavity and tuning support.
Let τj be the six actual tuning normal velocities, κi=∂ν w_i|P for the
full lifts, C(f,u)=coordinates(Re Z(f,u)-t_h²A_m),
M_u=D_uC at the actual root, and C_f[f]=∫P f c_h dS,
where c_h=coordinates(Re[κiκj]). For
b_j=∫Γ τj Re(qD conj(aD))dS and μ=M_u^-T b, the retuned inner equation is

 Re(qD conj(aD))=μ·c_h on P,
 μ=M_u^-T(∫Γ τj Re(qD conj(aD)))_j.                     (S18)

Adjoin INDEPENDENT ordinary outer velocities, so the second equation in
(S2) still holds. This product is physical: C concerns only D; changing
the separate comparison material Ba does not enter D's source problem.
The candidate (S17) holds for every dual satisfying (S18) AND that outer
equation. All six columns are retained. No complete-wall retuned extension,
signed phase slot or unretuned N37 slot is inserted. For a different
constraint coupling the outer wall, (S17) is not asserted without proving
its actual outer admissible subspace.

## Near-annihilator coefficient and parameter order

Fix a nonnegative smooth bump β of integral one in a coordinate disk at y.
For 0<σ≤σ0 let βσ be its σ-scaled version, normalized by PHYSICAL area,
and let uσ=-Jβσ-r*. Its smooth ordinary outer response approximates Z:

 ||Obs E_B(q uσ)-Z||Y+≤C_b σ,
 ||uσ||H^r≤B_r(σ)≤C_r(1+σ^(-r-1)),
 ||uσ||C^j≤C_j(1+σ^(-j-2)).                            (S19)

Let T_r be a finite upper bound for physical H^r reference-vector transport
along the first path. For an arbitrary continuous λ, set
ρa=||La*λ|| in the declared control dual; use the actual retuned product
operator instead when (S18) is the control model. Then

 |λ(Ra,proj)|≤T_r[s²δ B_r(σ)+a||f*||H^r]ρa
       +[N_a+C_b' s²δσ+C_proj ea²]||λ||X'.              (S20)

C_b' is a uniform Lipschitz kernel bound on that path. This is an explicit
test coefficient for near-annihilators; it does not bound an inverse on all
targets. Its costs are separate from the exact-annihilator bound (S17).
The candidate test height s²δuσ has fixed-order geometric size at most
C_j s²δ(1+σ^(-j-2)); no such new motion is executed here. The native first
path's complete costs and strictly positive inner scales remain those of
ac6, including its potentially large full inner inverse.

For every desired 0<ε≤1/4 one may choose a sufficiently small INITIAL δ,
then a sufficiently large finite n, then ONE sufficiently small positive
h*, satisfying all native ac6 qualification tests and, uniformly along its
accepted first path,

 |Re F_za(-d)+αa Re∫Σa iqa conj(ηa)|≤ε ea||λ||X'.        (S21)

The inequalities selecting this common instance are explicit in P§8 and
PARAMETER_LEDGER.json. This is relative compatibility for a refined initial
subfamily with its actual first path. It is not a statement that any
already frozen seed meets an arbitrarily chosen ε. At fixed δ,n the only
vanishing h-term is Eδ,n(h); the gap and finite-grid terms remain. No
ε_h→0 at fixed design, O(e²) total ordinary defect, radiating witness,
invariant renewal, arbitrary moving-inner extension, or exact CB pair is
claimed. All assertions added here remain AUTHOR until whole verification.

<!-- FILE: actual_adjoint_round2/P.md -->

# Complete author proof and parameter audit

AUTHOR_RESEARCH / UNVERIFIED. The statement is S.md. Every new argument
below is internal to this single candidate. Native accepted predecessors
are ac6edaca56e3ddfa, be009316fe50f7a8, edce6d1507222d53,
9c6765dbbdd8695f and edd0edcc980e8fcc, at the scopes identified below.
The finite source expansion used from ac6 is its proof §8.1, which cites
its accepted predecessor affc6ad13adab66d. No author manuscript is used as
a mathematical premise. In particular our R1 and closureprice R1 are
credits and leads, not graph predecessors.

## 1. The actual master-X dual and source identity

At a fixed positive-h body the complete outgoing inverse, Green symmetry
and physical-area Poisson kernel are those of native 9c, Part I §§0–2.
The observation annuli are separated from every wall by a positive gap.
Every fixed wall derivative of the kernel is smooth as a function with
values in X; this follows by differentiating its separated Green formula
in the observation variables through order two and the full FF4 angular
variables through order two. There is no finite angular cutoff. For each
λ∈X'_R, λC is complex linear, has real part λ, and satisfies
|λC(v)|≤||λ|| ||v||: choose a complex phase making λC(v) real and use
that multiplication by that phase is an isometry of the given X norm.
Thus aE=conj(λC(KE,·)) is smooth on the entire physical wall and

 λC(Obs E_E g)=∫∂E g conj(aE)dS.                        (P1)

This identity is for every master-X dual, with both H² components present.
It does not represent an arbitrary smooth wall density as such a dual.
Taking real parts with g=qD fD and g=qa fB gives exactly (S2), with
opposite signs for the two terms in the derivative. Smooth real tests on
the complete walls detect the two densities everywhere, including their
values at conormal zeros. The H^r completion has the same annihilators.

Put P_DBa g=(E_Dg)|Σa. Exterior uniqueness gives the operator identity
Obs E_D=Obs E_Ba P_DBa. Consequently

 aD(y)=∫Σa conj(P_D,y(x))ηa(x)dS_x.                     (P2)

For za defined by (S3), Green symmetry implies
∂ν_D za(y)=conj(aD(y)). The outgoing Green kernel vanishes on Γ and has
(Δ+k²)G_D⁺=-δ in the complete G_D, so its layer has the complete source
and zero-wall equations in (S3). In particular this z uses all connected
fluid, mouths and cavity, even though no separate cavity mode occurs in
this representation.

For x on Σa set Ta(x)=U_D(x). The actual exterior field difference has
trace -Ta and is outgoing, hence Ra=-Obs E_Ba Ta. The FF4 expansion of the
Dirichlet Green function from native 9c Part I §2 is

 F_{G_D⁺(·,y)}(ω)=U_D(y;-ω),

where the right side is the total field for the mathematical indexed plane
exp(-ikω·x). At ω=-d it is EXACTLY the original coefficient-one U_D.
It follows that

 F_za(-d)=∫Σa Ta conj(ηa)dS,
 λ(Ra)=-Re∫Σa Ta conj(ηa)dS=-Re F_za(-d).               (P3)

The indexed kernel identity does not add a physical illumination. It is
merely the exact reciprocal kernel for the one source pairing being used.
The factor is one in FF4. Had ordinary far field been used here, the
right side would have required division by 4π.

This proof of the source identity avoids any unproved reconstruction of
an arbitrary interior adjoint field from a trial density. It remains valid
if λ satisfies the native retuned rather than the ordinary inner equation.
If za is nonradiating, its original pairing is zero immediately by (P3),
with no shell eigenspace deleted. The estimate below treats radiating and
nonradiating adjoints together.

## 2. Actual small-gap trace, conormal and kernel expansions

Use the initial outer body B only in this section. Native ac6 proof §1
chooses θ* from its original q before δ: the phase derivative is nonzero
there and q(θ*+π)≠0. This uses the analyticity of the actual collar and the
impossibility of a globally constant phase for q. Both source conditions
for gδ then hold for every sufficiently small positive δ. We retain this
same θ* throughout.

Let H=divΣ ν. Since W vanishes on Σ, its tangential derivatives there
vanish. The Helmholtz equation in normal coordinates gives
∂ν²W=-Hq on Σ. Taylor along the fixed normal line, with the required
tangential derivatives on a compact subcollar, yields

 gδ=-δq-(δ²/2)Hq+O_C1(δ³).                             (P4)

The C1 bound is finite because the corresponding derivatives of the fixed
analytic W are bounded on that collar; the error involves no n or h.
Let qδ=∂ν_Cδ U_Cδ pulled back to Σ by the parallel map. Native 9c Part I §1
gives the scalar material derivative under normal velocity f as
-Λ0(fq)-Hfq. Its Part II (R21)–(R28) supplies a quadratic H4 remainder,
followed by the scalar normal trace into C1. Apply this to f=-1 to obtain

 qδ=q+δ(Λ0q+Hq)+O_C1(δ²).                              (P5)

For specificity the parallel map in a fixed collar is
Ψδ(y+rν)=y+rν-δχ(r)ν, with χ=1 near zero and fixed compact support.
At the wall DΨδ^-Tν=ν. Thus (P5) is a scalar conormal expansion with no
extra area factor. Multiplying it by the physical measure is a different
operation; that measure transforms by Jδ/J0.

The full kernel expansion is the accepted conclusion (2.14) of ac6:

 ||Obs Pδ,Ψδ(·)-Obs P0,·||C1(Σ;Y+)≤C_Pδ.                (P6)

Here is its carrying weak-problem scope. On the fixed truncated complete
exterior of B at radius 45/k the pulled form has coefficients
Jδ=det DΨδ and Aδ=Jδ DΨδ^-1DΨδ^-T, with the ENTIRE outgoing sphere DtN.
Its difference from the reference form is O(δ) in H1→H1-dual and in
the coefficient W3,infinity norms. The reference full inverse has finite
norm K_B; a form Neumann series bounds the perturbed inverse by 2K_B.
For separated Green loads and their observation derivatives through order
two, the H4 collar estimate gives an O(δ) difference in H4 and hence C1
normal traces. For angular derivatives use the full mathematical plane
loads exp(-ikω·x) and differentiate through order two on the sphere. This
gives the two actual H² observations in (P6). No bound on an inward trace
from X, truncated outgoing kernel, or inverse on a thin shell is involved.

Using (P4),(P6) and dSΓδ=(Jδ/J0)dSΣ in the physical Poisson integral gives

 Obs Eδgδ=-δ Obs Q+O_Y+(δ²),
 Obs(Dδsrc c0)=-δ J q(y)Obs P0,y+O_Y+(δ²).              (P7)

The compact wall has fixed area. Each pulled integrand is a product of a
uniformly bounded Y+-valued kernel, gδ and Jδ/J0, so the O(δ²) errors in
(P7) follow directly. The point-column formula has just the single Jδ
already present in Dδsrc; it receives no additional area multiplier.

## 3. Original reciprocal load and full passive coefficient

The exact original-load identity in native be009 proof §2 is

 4πPδ,x∞(-d)=qδ(x),
 4π(Eδu)∞(-d)=∫Γδ u qδ dS.                             (P8)

It is bilinear in u and qδ, not an energy pairing. Since fδ is a real
three-vector and c0*fδ=conj(gδ), (P8) gives exactly

 c0*b(Dδsrc)=Jδ(θb)conj(gδ(yδ))qδ(yδ).                 (P9)

Multiply (P4) and (P5) at the selected point:

 conj(gδ)qδ=-δ|q|²
       -δ²{conj(q)Λ0q+(3/2)H|q|²}+O(δ³).

Both the linear term and the curvature term are real. Therefore

 -Im(c0*b(Dδsrc))
       =δ²J Im(conj(q(y))(Λ0q)(y))+O(δ³).               (P10)

This is the essential physical cancellation. A mere first-order convergence
of gδ/δ and qδ would not justify its O(δ³) remainder.

Q∞ cannot vanish: full exterior Rellich uniqueness would give Q=0 and
then q=0, contradicting the actual original plane and its zero-wall Cauchy
data. Thus γQ>0. The full far-field part of (P7) gives

 ||Fδ0c0||²=δ²γQ+O(δ³),
 2k Re〈Fδ0c0,Dδsrc∞c0〉
       =2kδ²J Re[q(y)〈Q∞,P0,y∞〉]+O(δ³).               (P11)

This is the ordinary far-field convention used in the full Schur identity
Z=Re Z-ikG. Its sphere integrals contain every cross term. Choose δ small
enough that the first denominator in (P11) is at least δ²γQ/2.
Substituting (P10),(P11) into (S5) proves rδ=r*+O(δ).
It proves boundedness, not smallness, of rδ. In particular the second term
in (S6) must remain. For a useful sign check, integrating the point-row
direction over the parameter torus produces Hδ0 itself. The exact passive
identity ρ(Hδ0)=1 gives the integrated derivative -1, since scaling H by
a positive real t changes ρ to 1/t. A discarded passive term would fail
this check.

Combining this bounded quotient with (P7) proves the Y+ estimate in (S7).
The half-turn T is an isometry because each Cartesian derivative acquires
only a sign, and its sphere action preserves the metric and measure. The
fields Q and Eδgδ are even. Thus Z- is exactly as stated. Native ac6 proof
§3 proves z=||Z-||X>0 from the distinct point-column singularities; that
proof uses no rotational averaging. Hence, after C_Lδ≤z/2,
||Lδ||X/δ≥||Z-||X-C_Lδ≥c. The upper bound follows with
C_U=||Z||Y++C_Lδ0. This completes (S7).

The third coordinate of c0 vanishes in these contractions because of the
original prescribed c0. Neither its column nor its equation is removed.
The finite-h third coefficient is generally nonzero and is retained next.

## 4. Finite quadrature and the complete positive-h debit

Use native ac6 proof §8 at τ=0. For each fixed δ and all sufficiently
large even n the ACTUAL source construction, including its removed row,
real row perturbation, feedback row and passive rescaling, satisfies

 Rsrc=Obs(U_B-[U_Cδ+Hc])=s²Obs Lδ+εsrc,
 ||εsrc||Y+≤C_R(δ)s³.                                  (P12)

Here H is its full real three-column finite point-source map,
F=H∞, G=F*F, b=4πF(-d), c=(A_m-ikG)^-1b=ρc0. The finite real symmetric
A_m is the one implemented by the actual six cavity controls. We neither
choose c independently nor alter a completed finite design. The constant
C_R can deteriorate with δ; no bound uniform in δ is imported.

Fix that entire design, including routes, physical clearances, all three
profiles and its compact source/target box. At the ACTUAL six-root
Re Z_h=t_h²A_m, t_h=h³exp(-μ_ch/h), the complete weak equations are

 B_h(w_j,t)=Σ_i (Z_h)_ij ℓ_i(t),
 B_h(v_h,t)=L_p(t)-Σ_i(b_h)_iℓ_i(t),
 L_p(t)=〈∂r p-Λ45p,Tr t〉,
 U_D=v_h^phys+w_h^phys α_h, Z_hα_h=b_h.                  (P13)

The moments are all three real cavity moments. The test space is the full
zero-material H1 space, with its entire zero-moment complement. In physical
coordinates the lifts have sources -Σ_i(Z_h)_ij σ_i, and the background
has the opposite source Σ_i(b_h)_iσ_i. Equation Z_hα_h=b_h cancels them
exactly. They are never discarded before forming U_D. All exterior and
hidden-fluid boundary conditions remain the complete physical ones.

The same complete sphere identity gives

 b_h=4πF_h(-d), G_h=F_h*F_h,
 Z_h=Re Z_h-ikG_h.                                     (P14)

All entries and cross terms of G_h are included. Native be009 receiver
energy and aperture-cell transfer, as used in ac6 §8.2, provide the
normalized actual aperture measures μ_h,j=t_h^-1Tr w_j^phys dS, uniformly
bounded in total variation by M_TV. Let e_mass(h) be the maximum summed
absolute row-mass error, and d_ap(h) the maximum aperture distance from
its specified center. Both tend to zero at this fixed design. Let K0+,K1+
bound the Y+-valued Poisson kernel and its first source derivative on Γδ.
Set

 e_H=√3[K0+ e_mass+K1+ d_ap M_TV],
 Δb=||t_h^-1b_h-b||, ΔG=||t_h^-2G_h-G||,
 g_K=the positive full Gram lower bound on the fixed box,
 C_c=sup|c|, H_K=sup||H||_(Euclidean C^3→Y+),
 e_c=2(Δb+kΔG C_c)/(k g_K),
 Eδ,n(h)=C_bg K0+ h³+e_H C_c+(H_K+e_H)e_c.              (P15)

The domain in H_K is the three-dimensional complex coefficient space,
not a derivative norm. For ΔG≤g_K/2, the imaginary
part of the normalized full matrix equation gives the inverse bound
2/(kg_K), so |t_hα_h-c|≤e_c. The field reconstruction then gives

 ||Obs U_D-Obs[U_Cδ+Hc]||Y+≤Eδ,n(h).                    (P16)

For clarity the notation Obs in (P12),(P16) is applied to the outgoing
DIFFERENCE of the two total fields; their incident planes are identical.
The first term of E is the full complementary background. The e_c term
contains the actual third coefficient, receiver, linked load and Gram
errors. The e_H term controls whole aperture densities by weak concentration
with bounded total variation, not false total-variation convergence to atoms.
No raw inverse leakage t_h^-2 is discarded: it cancels with the two
normalizing transmission factors in this explicit reconstruction.

Combining (P12),(P16) proves (S8),(S9). Only the physical transfer moduli
vanish as h→0. The fixed finite source bias remains. No C0 limit in this
section is differentiated with respect to a wall or a control.

## 5. Exact-annihilator estimate at the actual initial pair

For a full ordinary annihilator λ, the complete outer equation implies

 λ(q(x)Obs P0,x)=Re(q(x)conj(η0(x)))=0 for every x∈Σ.

Integration with physical area also gives λ(Obs Q)=0, using the real
constant outer velocity one. Evaluation at the fixed point y gives
λ(Jq(y)Obs P0,y)=0. The real number r* therefore gives λ(Z)=0.
These are consequences of the physical outer equation, not extra
controllable complex directions.

Equations (S7),(S9) now give

 |λ(R0)|≤|λ(R0-s²Obs Lδ)|+s²|λ(Obs Lδ-δZ)|
          ≤[Δ+C_Ls²δ²]||λ||.

The lower bound in (S9) proves (S10). Although the estimate only needs
the outer equation, λ has throughout been the dual of the complete master
observation and may be required to satisfy both actual wall equations.
No nonphysical density or enlarged phase profile is used to infer the
annihilator condition. The outgoing za of §1 consequently gives exactly
the requested source quantity, with its normalization intact.

## 6. Transport to the actual accepted first path

This section uses ONLY the native ac6 first path, keeping D and all its
root coordinates fixed. It is not a construction of a new update.
The fixed outer collar map of height af* has derivative with respect to a
equal to f*ν in reference coordinates. Its physical normal component is
f*,a. Thus the full physical shape formula gives dRa/da=-Va exactly.

We first justify the parameter dependence of Ka. Use the same complete
pulled weak problem as in §2, now with Ψa instead of Ψδ. In its preselected
small C6 coefficient ball, the full inverse is uniformly finite. The
resolvent identity gives a Lipschitz bound C|a-b| for each fixed separated
Green load; the collar H4 difference equation and its normal trace give
the corresponding Lipschitz C1 wall kernel bound in Y+. The angular part
again uses all plane-index derivatives through order two. The scalar
qa∘Ψa is Lipschitz in C1 by native 9c (R18)–(R29). The factors
ν·ν_Ba and ℐa=det DΨa|DΨa^-Tν| are smooth matrix functions with bounded
derivatives on the same chart. The finite product rule therefore proves

 ||Ka-Kb||C0(Σ;Y+)≤K_tr|a-b|,
 ||Za-Z||Y+≤K_tr[J+|r*||Σ|]|a|=:C_tr|a|.               (P17)

The same argument supplies a uniform C1 source-kernel bound for later
bump tests. Constants include f* and its finite derivatives; they do not
use the inner inverse or small channel reach. In particular the outer
map is not required to be an ambient map applied to D.

At an actual annihilator for the MOVED pair, physical change of area in
(S13) gives λ(Ka(x))=0 pointwise on the fixed reference Σ. It follows
that λ(Za)=0 and λ(Va)=0. With a now fixed in [0,a*], integrate the exact
actual derivative and subtract the endpoint tangent:

 λ(Ra)=λ(R0-s²δZ)+s²δλ(Z-Za)
                       -∫0^a λ(Vt-Va)dt.              (P18)

The first term is bounded by Δ+C_Ls²δ². Equation (P17) bounds the second.
The accepted full response bound ||Vt-Va||Y+≤Lresp|a-t| integrates to
Lresp a²/2. This proves (S14), for each actual moved dual independently.
No identity between λ at different states has been assumed.

For the lower residual bound, native ac6 gives
||Ra-R0+aV0||X≤Ma² and a*≤t0e0/v0. Its initial response reserve is
M t0 e0/v_-²<1/16, where v0≥v_-. Therefore throughout the first path

 ea≥e0-a v0-Ma²
    ≥[1-t0-t0/16]e0=(47/64)e0.                         (P19)

The accepted nonincrease gives ea≤e0. Using (S9) also bounds
a≤A0s²δ. Substitution into (S14) proves (S15). These bounds apply to
the actual first returned state, with its new complete conormal and
wall equation, and require no description of a new passive source family.

## 7. Projection, retuning and near-annihilator costs

The complete Green identity of native edce proof §2, at original center
and unit plane, says for an outgoing v with wall trace g on Σa

 ∫Σa g conj(qa)=F_v(d)-2iγ∫S² F_v conj(F_Ba).

Taking imaginary parts gives ℓ_Ba(v)=Im∫g conj(qa). The optical identity
for the original total field is Im F_E(d)=γ||F_E||². Subtracting the
two actual optical identities gives

 ℓ_D(Ra)=γ||F_Ra||²,
 (ℓ_D-ℓ_Ba)(v)=2γ Re∫ F_v conj(F_Ra),
 ℓ_Ba(Waχ)=ma.                                        (P20)

H²(S²) controls evaluation at d, so all these are continuous functionals
on the full master X. On a compact small outer parameter interval let
m_min=inf ma>0, Kχ=sup||Waχ||X, Hχ=sup||F_Waχ||L². These are finite
outer-only constants; positivity follows by continuity from m0>0.
Take e_proj≤m_min/(4γHχ) and C_proj=2γKχ/m_min. Equations (P20) give
da≥ma/2 and ||αaWaχ||≤C_proj ea². Also (P1) gives
λ(Waχ)=Re∫iqa conj(ηa). Combining with (P3),(S14) proves (S17).
If a denominator used to select the cap vanishes, its associated upper
restriction is omitted; in the present nonzero q case exterior uniqueness
in fact gives Hχ>0.

For retuning, freeze the native R35 local product at this actual inner
body, with its support separation and same full moments. Differentiating
C(f,u_h(f))=0 gives du=-M_u^-1C_f[f]. The true wall velocity is
f+Σ_jτj du_j. Its real λ pairing is

 ∫P f gD-b·M_u^-1C_f[f],
 gD=Re(qD conj(aD)), b_j=∫Γτj gD.                       (P21)

The exact R35 formula C_f[f]=∫P f coordinates(Re[κiκj])dS proves (S18).
M_u and its transpose refer to all six physical coordinates. The full
field derivatives retain db, dG, dc=Z^-1(db-dZc), receiver and background;
(P21) is the shape expression of that whole physical map, not a replacement
by a freely controlled coefficient. The separate comparison body Ba
does not enter the inner weak problem or C, so its independent ordinary
velocities keep the exact outer equation. The proof in §§5–6 therefore
applies without removing μ. Inner-only retuning or constraints that remove
outer velocities do NOT have this conclusion from this proof.

For (S19), in the fixed angular chart let β≥0 have support in the unit
disk and ∫R²β=1. Normalize βσ(θ,φ)=σ^-2β((θ-θb)/σ,(φ-π)/σ)/Nσ,
where Nσ=∫β(u)J0(θb+σu1)du. Thus ∫ΣβσdS=1 and Nσ lies between fixed
positive bounds. The Lipschitz Y+-valued function q(x)Obs P0,x differs
from its value at y by at most Cσ on this support. Its physical integral
proves the first estimate in (S19). The constant term -r* exactly
produces the even term -r*Obs Q. In two surface dimensions, derivatives
of order j of βσ are bounded by C_jσ^-j-2 and supported in area ≤Cσ².
Their L² norms are at most C_jσ^-j-1. Fixed coordinate/covariant norm
comparisons prove the H^r and C^j bounds in (S19).

At the moved wall set Atilde_a u=∫Σ Ka(x)u(x)dS. This is precisely the
actual response to real velocity u_a(Ψa x)=u(x)ν·ν_Ba. Uniform source
Lipschitz bounds give ||Atilde_a uσ-Za||Y+≤C_b'σ. For each fixed r,
the chain and product rules and the uniformly invertible smooth Ψa give
||u_a||H^r(Σa)≤T_r||u||H^r(Σ), with finite constants along this fixed path.
All required f* derivatives are part of T_r; no h dependence enters.

For arbitrary λ rewrite (P18) with the previously subtracted zero terms
restored:

 λ(Ra)=λ(R0-s²δZ)+s²δλ(Z-Za)
          -∫0^aλ(Vt-Va)dt+s²δλ(Za)-aλ(Va).

Approximate Za by Atilde_a uσ and bound its error by C_b'σ||λ||.
The actual adjoint norm bounds the last two ordinary outer responses by
T_r[s²δB_r(σ)+a||f*||H^r]ρa. This proves (S20), after adding the optical
debit. In the R35 product, use input f=0 for these outer tests, so their
retuning velocity is exactly zero and the identical estimate applies.

The physical extension of a test velocity uσ uses a fixed outer normal
cutoff. Its ambient C^j norm is bounded by C_j(1+σ^-j-2). A height
s²δuσ is an actual small real outer graph whenever its C1 extension
norm is <1/4 and its displacement is <δ/4; for example the respective
explicit sufficient bounds are C_1s²δ(1+σ^-3)<1/4 and
C_0s²(1+σ^-2)<1/4. Higher forward/inverse coordinate derivatives have
the usual finite product-rule bounds on this chart. These are costs of
the diagnostic smooth test, not a claim of a new executed update.
The accepted first path itself keeps the inner channels ≥c_m h/k and
reach ≥c_m h²/k, has outer gap >15δ/16, and pays every fixed C^j cost
through ac6. Its full inner inverse may be of order 1+t_h^-2/g_K and
is not called uniformly cheap here.

## 8. One common positive instance and exact limits of the quantifiers

First fix B,k,d,θ*, the accepted odd polynomial f*, its outer chart and
all constants in (S7),(P17),(P20). These do not depend on n,h. In particular
δ may be shrunk within the same initial collar without changing f*.
Let 0<ε≤1/4 be the desired final relative tolerance and κ=47/64.
Choose an initial δ satisfying every ac6 small-gap requirement, δ≤δ0 and

 C_Lδ≤κ ε c/16.                                       (P22)

Now all fixed-δ source constants, Lδ, its native angle η, and the native
residual cap e_* are defined. Choose a sufficiently large finite even n
satisfying ALL original ac6 source/qualification predicates and, with
t=s²δ, the additional finite inequalities

 C_R(δ)s/δ≤κ ε c/32,
 C_step t≤κ ε c/16,
 (C_U+c/2)t≤e_proj,
 C_proj(C_U+c/2)t≤ε/4.                                 (P23)

Each right side is strictly positive after δ is fixed. No uniform control
of C_R(δ) is needed to make the finite intersection nonempty. Routes,
weights, protected charts, six target entries, g_K and clearances are now
frozen. Only then choose ONE positive dyadic h* small enough for all the
native same-root, receiver, Gram, exposed-conormal and geometric thresholds
and, in addition,

 Eδ,n(h*)/(s²δ)≤κ ε c/32.                              (P24)

The complete fixed-design transfer in §4 tends to zero, so this intersection
contains positive h values. The h-dependent inner inverse and geometric
constants are recorded at the chosen h*, not silently used to tighten
earlier outer constants. This is the same finite actual instance used
in the accepted first path; there is no successive h_n→0 process.

Equations (P23),(P24) give ω≤κ ε c/16<c/2. The numerator in (S15) is
at most 3κ ε c/16, while its denominator is at least κc/2. Hence its
raw relative bound is at most 3ε/8. The projection costs at most ε/4 by
(P23), so (S17) is at most (5ε/8)ea||λ||, in particular at most the
claimed εea||λ||. This proves (S21) simultaneously for every actual dual
at every point of the one accepted first path. No compactness of a family
of adjoints or unproved limit interchange is needed.

For an ALREADY fixed δ,n,h, the honest estimate is (S17), with its actual
constants. Shrinking only h leaves C_Lδ and C_R(δ)s/δ in the relative
bound. A small upper certificate is sufficient; a large one is not an
annihilator or an impossibility proof. The argument gives neither a
uniform h-only limit at a frozen design nor an O(e²) total ordinary
compatibility defect. It also supplies no identification of every
annihilator with the optical one, and no actual non-optical witness.

The first accepted endpoint is included because its entire preceding path
and nonvanishing relative residual are controlled. Iterating this proof
would require new actual source estimates or uniform accumulation control
for the transport terms and a common lower relative residual scale. Those
are not consequences of (P18). General independent inner movements alter
the actual source and are outside the estimate proved here. Thus the
specific R1 source question advances on an explicit actual subfamily;
invariant renewal and the exact original pair remain open.

<!-- FILE: actual_adjoint_round2/RESULT.md -->

# Bounded round result

execution_backend: PHAROS. closureadjoint round 2.
AUTHOR_RESEARCH / UNVERIFIED. No new native fact, gate, actor, computation,
Goal mutation or external publication. The sole verifier remains reserved
to closuredeep by the current TASK.md. Native ac6edaca56e3ddfa already
establishes first H at its exact finite-instance scope; this packet neither
repeats that achievement nor extends it to invariant renewal.

The previous R1 backscatter identity is now coupled to a quantitative
actual-source estimate. Internally reconstructing the original reciprocal
load and scalar conormal expansion gives rδ=r*+O(δ), including the complete
radiation cross term. Consequently the WHOLE leading source satisfies

 Obs Lδ=δ[-Jq(y)Obs P_B,y-r*Obs E_Bq]+O_Y+(δ²).

The bracket is annihilated by the actual ordinary outer-wall equation.
This is a real distributional test of that equation, not a free density
or a new physical phase actuator. The full master-X functional is still
required to satisfy both actual wall equations. The exact positive-h
source/receiver/Schur reconstruction then gives, with s=2π/n,

 |Re F_z(-d)|≤[C_Ls²δ²+C_R(δ)s³+Eδ,n(h)]||λ||,
 e≥s²δ[c-(C_R(δ)s³+Eδ,n(h))/(s²δ)].

Eδ,n(h) is displayed in the proof through all three aperture measures,
actual cavity coefficients, the linked original load, the full Gram and
the complementary background. It vanishes for a fixed finite design.
No uniform rate in h, δ or the design is fabricated.

An additional exact adjoint transport identity covers the ACTUAL accepted
first outer path and its returned state. It uses that path's new q_B,
normal, physical area and Poisson kernel, and adds only

 C_tr s²δ a+(Lresp/2)a²

to the numerator, where a is the actual outer height parameter and
a=O(s²δ). The residual stays at least 47/64 of its initial norm on that
path. No new moved-housing continuation or updated passive source formula
is assumed. This is distinct from a primal new-source reconstruction.

The optical projection adds the explicit C_proj e² debit. Therefore for
each chosen ε>0, one can first choose a sufficiently small INITIAL gap δ,
then one sufficiently large finite n, then the SAME positive h that pays
all native ac6 thresholds, so every normalized actual ordinary annihilator
along that first path has the requested projected backscatter pairing at
most εe. The exact selection inequalities are P(22)–P(24).

For native R35 local retuning plus independent ordinary outer controls,
the same estimate applies while retaining
g_D=μ·coordinates(Re[κ_iκ_j]) on P and μ=M_u^-T(∫τ_jg_D)_j.
It is not an extension to arbitrary complete-wall retuning, inner-only
controls, or constraints that remove ordinary outer velocities.

The near-annihilator test has a separate explicit coefficient:
T_r[s²δ B_r(σ)+a||f*||H^r], with B_r(σ)≤C_r(1+σ^(-r-1)).
Its smoothing error is C s²δσ. Fixed-order geometric test costs are
C_j s²δ(1+σ^(-j-2)). These are diagnostic linear test and geometric
costs, not an inverse for arbitrary targets or a newly realized nonlinear
update. The accepted first path retains all of its original complete costs.

At a frozen δ,n, decreasing h does NOT remove the gap/grid contributions.
An arbitrary already frozen seed need not meet a newly requested ε. The
estimate is not O(e²) in all parameters, does not prove full nonradiation,
and constructs no radiating separating witness. A failed upper bound would
not establish such a witness. All statements added here await whole review
and native verification before downstream use.

Route worth continuing: yes, at this bounded actual-source scope. The next
useful question is whether the relative source defect can be renewed after
the first accepted path under a quantified nonstagnating update family,
with accumulated transport and complete geometry costs controlled. The
current argument alone cannot do that. Do not repeat phase-augmented
closure or treat the first-path estimate as an invariant-class theorem.

Attribution: closureprice GM3a0cce39b5685d4f supplied the full passive-limit
lead, reconstructed inside this proof. Our R1 GM48ce06dec26a6d49 supplied
the source question; its needed identity is rederived here. Both retain
AUTHOR status and are not cited as verified predecessors.

<!-- FILE: actual_adjoint_round2/PARAMETER_LEDGER.json -->

{
  "execution_backend": "PHAROS",
  "worker": "closureadjoint",
  "round": 2,
  "status": "AUTHOR_RESEARCH_UNVERIFIED",
  "goal_owned_by_main": "01a164e4-53c6-7d53-bb49-b5b5923e9447",
  "native_first_H": "ac6edaca56e3ddfa",
  "selection_order": [
    "Fix original k,d, coefficient-one p, B, master X and Yplus.",
    "Select theta_star from actual q_B and retain native ac6 odd polynomial f_star, complete outer chart and response constants before delta,n,h.",
    "Define Q,gamma_Q,r_star,Z,z,c,C_L,C_U,C_tr,C_step and the outer-chart projection constants from the actual outer problem.",
    "Choose desired epsilon in (0,1/4], then one initial delta satisfying all ac6 small-gap tests and C_L*delta <= kappa*epsilon*c/16.",
    "At this delta fix the native source constant C_R(delta), leading source L_delta, angle eta and original ac6 residual cap e_star.",
    "Choose one sufficiently large finite even n satisfying all native ac6 tests and the additional grid, transport and projection inequalities below.",
    "Freeze every actual row, endpoint, route, source box, three profiles, six tuning coordinates, full Gram margin and geometric clearance.",
    "Choose one strictly positive dyadic h_star satisfying all native physical root/transfer/geometry/chart thresholds and E_delta,n(h_star)/(s^2*delta) <= kappa*epsilon*c/32.",
    "Record the complete inner inverse and all positive geometric scales at this same instance. Use only its already accepted first outer path.",
    "For near-annihilator testing only, choose sigma independently and charge its H^r and C^j costs; no additional physical update is executed."
  ],
  "definitions": {
    "s": "2*pi/n",
    "t": "s^2*delta; the leading observed scale, distinct from t_h",
    "t_h": "h^3*exp(-mu_channel/h)",
    "Delta": "C_R(delta)*s^3 + E_delta,n(h)",
    "omega": "Delta/(s^2*delta)",
    "c": "||Z_minus||_X/2 > 0",
    "kappa": "47/64",
    "A0": "t0*(C_U+c/2)/||V0||_X, t0=1/4",
    "C_step": "C_tr*A0 + Lresp*A0^2/2",
    "N_a": "C_L*s^2*delta^2 + Delta + C_tr*s^2*delta*a + Lresp*a^2/2",
    "m_min": "inf over the preselected small outer path chart of integral |q_Ba|^2 dS > 0",
    "K_chi": "sup over that chart of ||Obs E_Ba(i*q_Ba)||_X",
    "H_chi": "sup over that chart of ||F_(E_Ba(i*q_Ba))||_L2",
    "e_proj": "a positive cap no larger than m_min/(4*gamma*H_chi), gamma=k/(16*pi^2)",
    "C_proj": "2*gamma*K_chi/m_min"
  },
  "additional_n_inequalities": [
    "C_R(delta)*s/delta <= kappa*epsilon*c/32",
    "C_step*s^2*delta <= kappa*epsilon*c/16",
    "(C_U+c/2)*s^2*delta <= e_proj",
    "C_proj*(C_U+c/2)*s^2*delta <= epsilon/4"
  ],
  "finite_h_source_ledger": {
    "e_H": "sqrt(3)*(K0_plus*e_mass + K1_plus*d_ap*M_TV)",
    "Delta_b": "||t_h^-1*b_h-b||, original b_h=4*pi*F_h(-d)",
    "Delta_G": "||t_h^-2*G_h-G||, entire Gram G_h=F_h^*F_h",
    "e_c": "2*(Delta_b+k*Delta_G*C_c)/(k*g_K), requiring Delta_G <= g_K/2",
    "E_delta,n": "C_bg*K0_plus*h^3 + e_H*C_c + (H_K+e_H)*e_c",
    "normalization": "Z_h=t_h^2*A_m-i*k*G_h; Z_h*alpha_h=b_h; c_h=t_h*alpha_h",
    "whole_field": "U_D=v_h_phys+w_h_phys*alpha_h; all three moment sources cancel only after Z_h*alpha_h=b_h",
    "unproved_rate": "e_mass and related fixed-design moduli tend to zero; no explicit uniform h-power or design-independent rate is claimed"
  },
  "costs_and_uniformity": {
    "outer_constants": "Depend on B,k,d,selected theta_star,f_star,finite derivatives and complete outer inverse. Independent of n,h and inner inverse.",
    "finite_source": "C_R may depend on delta. No joint delta/n bound is imported.",
    "positive_h_transfer": "All E components depend on the fixed finite design and actual roots. Smallness is chosen only after that design is frozen.",
    "exact_annihilator": "No bump norm appears: N_a + C_proj*e_a^2 is the full bound.",
    "near_annihilator": "T_r*(s^2*delta*B_r(sigma)+a*||f_star||_H^r), B_r <= C_r*(1+sigma^(-r-1))",
    "bump_error": "C_b_prime*s^2*delta*sigma",
    "test_geometry_Cj": "<=C_j*s^2*delta*(1+sigma^(-j-2)); diagnostic test only",
    "test_geometry_sufficient": "C_1*s^2*delta*(1+sigma^-3)<1/4 and C_0*s^2*(1+sigma^-2)<1/4",
    "native_first_path": "Every fixed C^j ambient/inverse/normal/area/regraph cost is the native ac6 cost. D and all its six root values are unchanged along this path.",
    "inner_geometry": "Channel radius >=c_m*h/k and reach >=c_m*h^2/k, both strictly positive at the single chosen h.",
    "inner_inverse": "Retained as a finite design-dependent full inverse, with the native form C_m*(1+2/(k*g_K*t_h^2)); not h-uniform.",
    "retuned_scope": "Native R35 exposed patch plus independent real ordinary outer motion only; every physical tuning column and full constraint transpose retained.",
    "projection": "Analysis-target change only, charged as C_proj*e_a^2; not declared a physical control."
  },
  "limits_not_claimed": [
    "epsilon_h tends to zero at fixed delta,n by changing h alone",
    "every previously frozen seed satisfies a newly prescribed epsilon",
    "total ordinary source defect is O(e^2) in all parameters",
    "all ordinary annihilators are optical or nonradiating",
    "arbitrary outer-coupled retuning, complete-wall retuned phase or moving-inner source law",
    "an inverse for all targets, invariant renewal, summable all-order geometry or an exact distinct original pair"
  ],
  "external_refs": [],
  "fact_submit_calls": 0,
  "mathematical_computations": 0,
  "new_actors": 0
}

<!-- FILE: actual_adjoint_round2/SOURCE_LEDGER.md -->

# Native scope and actual reading ledger

This is a source and reading record, not a correctness verdict.

TASK.md was read first. The complete task-referenced PARALLEL12_COMMON.md,
current PROBLEM.md, current OPERATOR opening, all expert_guidance/GUIDANCE.md,
and the complete pinned PHAROS_LONG_TERM_TASK.md were read. Historical
direction clauses were interpreted under the current TASK override: one
bounded continuation, first H is natively accepted as ac6, no fact_submit
release, no automatic successor, no new actors. The previous natural
report 20261023T093015Z and all R1 packet components were read.

Shared recall used gm_search/gm_get and fact_search/fact_get. No truth-store
file scan or another worker's private memory was used. Tool-returned native
objects were saved under this worker's source_reads_round2 directory for
targeted reading; their retained historical AUTHOR headings do not change
their actual native membership. The source-read cache is documentary and
is not an independently writable truth store.

| Native fact | Actual scope read and used |
|---|---|
| ac6edaca56e3ddfa | Entire native statement; proof §§0–4, §8 in full and part of §9.1. It supplies the actual initial phase point, full moving Poisson estimate in Yplus, odd nonzero signal, original finite source expansion, full positive-h error formula and parameter intersection. Its statement supplies the actual first path, actual response bounds and first identical-input reuse. No frozen R29 author file is used as a fact. |
| be009316fe50f7a8 | Entire native statement; proof §2, §§4–5 and §8 in full, plus the aperture-measure statement at the end of §7. Complete original load, full weak complement, three-dimensional kernel, six roots, radiation Gram, background and actual transfer are retained. The receiver/cell proof is not claimed newly read in full this round; its accepted transfer is consumed through native ac6 §8.2 and the explicit native be009 formulas. |
| 9c6765dbbdd8695f | Entire native statement; relevant Part I §§0–2 passages and complete Part II §§II.3–II.4. The exact scalar conormal derivative, quadratic H4 remainder, physical normal pullback, complete Green reciprocity and FF4 kernel are used. The unrelated appended historical/source/review corpus was not read in full or used. |
| edce6d1507222d53 | Complete proof §2, original single-exterior Green pairing, source representation and FF4 signs/constants. The original optical law is the same accepted complete-source identity. The rotational and other later assertions are not imported. |
| edd0edcc980e8fcc | Entire native statement; proof §5 and the carrying source/radiation/reconstruction portion of §6; proof §8 through its exact first retuning equation, physical boundary formula, full chain rule and complementary derivative equations. Only the native local exposed-support branch is used, with all six actual columns and constraints. |

The full finite-source ac6 statement cites accepted affc6ad13adab66d. Its
source expansion is consumed here at ac6 proof §8.1's exact native scope;
this round did not claim a fresh complete reading of the entire affc proof.

AUTHOR leads and credit:

- GM48ce06dec26a6d49 and the frozen actual_adjoint_round1 packet: prior
  source/backscatter question and its scope distinctions. The carrying
  master-X kernel pullback, complete source identity and projection used
  now are proved again inside this one candidate. R1 is not a predecessor.
- GM3a0cce39b5685d4f, closureprice R1: complete statement and proof §§1–3
  were read. Its full passive coefficient cancellation is explicitly
  credited and reconstructed internally from native sources. This round
  does not claim to have read its entire later price/geometry proof.
  Its newer primal updated-source work is neither read nor imported.
- Indexed searches for sub66's R1 whole review were made during the round;
  no substantive returned correction to closureadjoint R1 was found in
  those search results. This is a retrieval status, not a claim that no
  review exists. If one arrives, main should reconcile it with the direct
  kernel proof in P§1 before any whole gate.

No external paper is used as a new mathematical premise. All carrying
analytic scopes above come from accepted native objects, and the added
arguments are internal. Therefore external_refs is empty; no publication
or literature query receives false native credit.

Skills used: query-memory, obtain-immediate-conclusions, direct-proving,
construct-counterexamples for scope stress tests. The task-specific no-gate
rule supersedes the general verification workflow for this bounded author
probe. No new lemma is treated as a fact or used outside this candidate.

<!-- FILE: actual_adjoint_round2/SELF_AUDIT.md -->

# Internal stress tests, not independent verification

1. Exact physical dual. λ is in the real dual of the entire master X.
   Its actual Poisson pullbacks determine both wall densities. No freely
   chosen η or phase quotient replaces them. The ordinary kernel requires
   BOTH complete equations, even though the upper estimate uses only the
   outer one. No quotient at q=0 appears.
2. Source sign and factor. R|Σ=-U_D|Σ; FF4 of G_D at -d is exactly U_D.
   Therefore λ(R)=-Re F_z(-d). The positive-h source uses ordinary far
   fields in b=4πF(-d), G=F*F and Z=Re Z-ikG. These conventions are not
   interchanged.
3. Passive coefficient. gδ=-δq-(δ²/2)Hq and
   qδ=q+δ(Λq+Hq) give the real curvature term -(3/2)δ²H|q|².
   The surviving imaginary load is -δ² Im(conj(q)Λq). The Gram product
   has two minus signs and a positive leading product before subtraction.
   The resulting r* retains the full sphere cross term. Its integrated
   point-row derivative equals -1, so setting r*=0 globally would be false.
4. Physical area. A point Poisson column has unit mass in physical area.
   Its source-side normal transform is distinct from the area Jacobian.
   Jδ occurs once in the removed row. The moved dual kernel includes qa,
   the reference normal component and the physical area Jacobian once each.
5. Full weak problem. All three moment sources cancel only after the
   actual equation Zα=b is used. The background, third coefficient, full
   Gram and receiver/aperture errors are present in Eδ,n(h). No inverse
   leakage factor is silently discarded or declared harmless on all loads.
6. Distribution test. The Dirac expression Z is used only after the smooth
   actual wall density is known to vanish. Near-annihilator tests replace
   it by a genuine smooth REAL outer velocity with an explicit H^r cost.
   No point density is asserted to be a legal physical actuator.
7. Fixed design test. With δ,n fixed the bound has the nonvanishing upper
   floor C_Lδ+C_R(δ)s/δ. The candidate does not infer a lower obstruction
   from that floor, nor claim ε_h→0 by changing h alone. Tolerance is chosen
   before initial δ,n,h, not after freezing a qualified seed.
8. First path. λ at the final state is not identified with λ at the initial
   state. It annihilates the actual current kernel K_a. Equation P(18)
   bounds the difference of fixed and current kernels and integrates the
   actual current forward response. The lower residual factor 47/64 is
   derived from t0=1/4 and the native 1/16 response reserve.
9. No free retuning. The exact six-column equation and transpose remain.
   Independent outer motion does not change the inner root equation.
   Inner-only or outer-coupled constraints are excluded from the claimed
   extension. The unretuned N37 phase response is never inserted.
10. Optical projection. The debit is C_proj e² in X, even for nonradiating
    shell adjoints. χ=i q_B is an analytical datum and is not a real
    ordinary velocity. The new bound does not prove that all non-optical
    annihilators vanish.
11. Counterexample screens. Neither a nonradiating shell eigenmode nor the
    accepted finite-endpoint witness refutes the candidate: the former
    pairs to zero with raw R; the latter need not annihilate all ordinary
    outer motion. A freely selected variable phase η=i bq is not a valid
    counterexample without its full master-X realization and inner wall
    equation. No actual radiating witness has been produced. These screens
    are inconclusive about exact ordinary compatibility, not proof of it.
12. Renewal test. Summing finite-path transport errors without controlling
    the next relative residual could lose the bound. No infinite sum,
    arbitrary moving-inner source law, invariant controller, final positive
    geometric scales or exact distinct pair is supplied. First H remains
    native ac6's established result; our new claims remain AUTHOR.

<!-- FILE: actual_adjoint_round2/STATE_DELTA.json -->

{
  "execution_backend": "PHAROS",
  "worker": "closureadjoint",
  "round": 2,
  "status": "AUTHOR_RESEARCH_UNVERIFIED",
  "previous_assignment_result": "R1 had the exact actual source pairing but no ordinary relative source bound.",
  "new_candidate": "Quantitative projected backscatter bound on a refined actual ac6/be009 positive-h initial family, carried to its actual first outer path using current physical adjoints.",
  "raw_initial_numerator": "C_L*s^2*delta^2 + C_R(delta)*s^3 + E_delta,n(h)",
  "first_path_addition": "C_tr*s^2*delta*a + Lresp*a^2/2",
  "projected_addition": "C_proj*e_a^2",
  "near_annihilator_cost": "Explicit finite real smooth outer test coefficient, separately charged in S20.",
  "retuning": "Exact native six-column inner condition retained; conclusion only with independent complete ordinary outer controls.",
  "new_actual_witness": false,
  "native_fact_created": false,
  "first_H_already_accepted": "ac6edaca56e3ddfa",
  "invariant_renewal": "unproved",
  "exact_original_pair": "unproved",
  "route_worth_continuing": "yes",
  "recommended_next_step": "Whole review of this one source-bound consumer, then study whether source defect and accumulated adjoint transport can renew beyond the first accepted path; do not infer an h-only limit or invariant class from this packet.",
  "goal_changed": false,
  "automatic_successor": false,
  "fact_submit_calls": 0,
  "mathematical_computations": 0,
  "new_actors": 0
}

<!-- FILE: actual_adjoint_round2/DEPENDENCY_GRAPH.mmd -->

flowchart TD
    INV["9c: complete inverse, scalar shape derivative, Green kernel"] --> CANC["AUTHOR internal: full passive cancellation and L_delta expansion"]
    PHYS["be009: original source, complete kernel, all three coefficients"] --> CANC
    SRC["edce: exact source reciprocity and FF4 work"] --> DUAL["AUTHOR internal: actual master-X source identity"]
    INV --> DUAL
    H["ac6: accepted finite positive-h source and actual first path"] --> FIN["AUTHOR: explicit finite-h source debit"]
    CANC --> FIN
    FIN --> BND["AUTHOR: relative ordinary annihilator bound"]
    DUAL --> BND
    H --> TRANS["AUTHOR: current-wall adjoint transport along first path"]
    INV --> TRANS
    TRANS --> BND
    R35["edd0: native local six-root retuning"] --> RT["Exact constrained inner equation plus independent ordinary outer controls"]
    RT --> BND
    SRC --> PROJ["Paid outer-chart optical debit C_proj e^2"]
    PROJ --> BND
    BND --> LIMIT["OPEN: invariant renewal and exact legal original pair"]


