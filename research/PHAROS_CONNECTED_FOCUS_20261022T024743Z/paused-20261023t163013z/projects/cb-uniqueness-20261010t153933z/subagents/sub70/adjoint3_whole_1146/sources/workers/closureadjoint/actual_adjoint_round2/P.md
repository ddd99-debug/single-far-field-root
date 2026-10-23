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
