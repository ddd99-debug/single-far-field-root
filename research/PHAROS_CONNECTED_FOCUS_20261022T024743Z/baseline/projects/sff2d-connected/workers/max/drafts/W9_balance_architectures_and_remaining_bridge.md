# The balancing architecture and the remaining complete-pressure bridge

Status: author derivations and route assessment, **unverified**. The complete
actual candidate is `W9_quantitative_glancing_balance.md`. The arguments below
are kept as one application audit, not promoted into separate bookkeeping facts.
The actual candidate has not been used as an accepted premise.

## 1. Decision: use common physical size as the fourth control

For the repaired reference supports H_+,H_- define

    H_0=H_+(0)-H_-(0)=161ε/60>0,
    K=kL, E_K=log(2+K)/K,
    ΔH(s,φ,ψ)=sH_+(φ)-H_-(ψ).

The new actual estimates are an integrated trace-current error
O(log K/K), and a complex backscatter expansion with relative O(K^-1)
error. Their proofs use the full physical current on precisely two
fixed bodies, uniformly in incident direction and frequency. No density
is chosen freely, and no uniformity over a new shape family is assumed.

They make it possible to solve simultaneously

    G_K(s,φ,ψ)=0,
    KΔH(s,φ,ψ)-ζ_K(s,φ,ψ)=πm, |ζ_K|<=C/K,

for each sufficiently large integer m, near

    K_m^0=πm/H_0,
    |K-K_m^0|<=C log(2+K_m^0),
    |s-1|+|φ|+|ψ|<=C E_K.

The map G_K contains both actual force components and the actual
backscatter modulus. The scalar ζ is the continuous argument error
of the actual complex backscatter, not a geometric phase surrogate.
The full proof uses a single Brouwer map on a shrinking three-ball
times a logarithmic-size K interval. It does not first select a
continuous branch of three-component roots.

The original physical k is unchanged. K varies only because the common
obstacle size L=K/k is being selected. This costs existence at every
prescribed L, which is unnecessary for a candidate single family
independent of S. It removes the need for a relative physical translation.
Its positivity/failure at all weights is not settled.

This is the C093--C095 principle at the concrete dimension actually
needed here: solve every physical residual in one finite response map.
No three-dimensional theorem, material realization or extra incident
field is imported from that history.

## 2. What happens if L is prescribed and translation is retained

The same estimates give the older architecture a quantitative improvement:
for each prescribed large L, the three-variable inverse-chart fixed
point yields |s-1|+|φ|+|ψ|=O(E_K). A translation v_K d with
|v_K|<=π/(2k) then aligns the complex backscatter exactly.

If P_+^0 is the unshifted outer pressure and R(β) is the real matrix
of multiplication by exp(iβ), the full exact response is

    P_+(τ,a)=exp(2τv_K a·d) R(kv_K)P_+^0(τ,a)R(kv_K)^T.

In terms of tr and chi(B)=B_11-B_22+2iB_12,

    tr P_+=exp(2τv_K a·d) tr P_+^0,
    chi(P_+)=exp(2τv_K a·d) exp(2ikv_K)chi(P_+^0).

The phase equation is

    kv_K=KΔH(s,φ,ψ)+πm_K+O(K^-1).

Neither kv_K nor the multiplier at σ=Lτ=tK is small in general.
At the creeping scale σ=tK^(1/3), the spatial translation factor is
1+O(K^(-2/3)); the phase rotation is still of order one and must be
retained. The local Airy Gram in the main candidate becomes scalar in
the limit, so it can absorb that rotation, but the full pressure need
not be scalar. In particular the W6 illuminated phase anisotropy is
not erased by the force equations.

The new joint common-size choice is preferable because it pays the
complex phase condition without that extra longitudinal displacement.
Its source estimates already have exactly the parameter scope required.

## 3. Explicit test of the requested shape-control alternative

Let C=cos(θ), Y=sin(θ), and consider a support variation v. The
linear geometric observables at incidence d are

    g(v)=∫_I C^3(v+v'')dθ,
    ℓ(v)=∫_I Y C^2(v+v'')dθ,
    r(v)=v(0)+v''(0), h_f(v)=v(0), I=[-π/2,π/2].

The four analytic, π-periodic controls

    C^4, C^6, C^8, Y C^5

all vanish with their first three derivatives at both glancing points.
Consequently adding any finite linear combination preserves the
glancing positions and the curvature radii exactly. The fourth mode
is odd and the first three are even. For an even integer a>=4,
two integrations by parts give

    g(C^a)=∫_I (6C-8C^3)C^a dθ
          =2(1-a)I_(a+1)/(a+3), I_b=∫_I C^b dθ.

The columns of the map (g,r,h_f) on C^4,C^6,C^8 are therefore

    [ -32/35, -64/63, -512/495 ]
    [     -3,     -5,       -7 ]
    [      1,      1,        1 ].

Its determinant is 64/385. To check this without a machine, subtract
the first column from each of the last two; the two remaining entries
of the first row are -32/315 and -416/3465. Expanding along the last
row gives 128/315-832/3465=64/385.

For the odd mode,

    ℓ(Y C^5)=∫_I (2-8C^2)Y^2 C^5 dθ
             =2I_5-10I_7+8I_9=-32/63.

Its other three observables vanish by parity and evaluation at zero.
Thus the complete four-channel geometric map is nonsingular.

A particularly useful exact phase mode is

    v_phase=(70 C^4-119 C^6+55 C^8)/6.

It satisfies g(v_phase)=ℓ(v_phase)=r(v_phase)=0 and h_f(v_phase)=1.
A support perturbation (ζ/K)v_phase would create the leading backscatter
factor exp(-2iζ), while preserving the listed glancing jets. A pure
longitudinal force mode is

    v_force=(385/32) C^4(1-C^2)^2,

with g(v_force)=1, ℓ=r=h_f=0. These equalities follow from the displayed
linear map, and are not source claims.

This tests the architecture positively at the geometric level. It does
**not** produce a physical four-channel inverse: the inspected source
theorems are stated on a fixed body, with incidence retained. A small
neighborhood of support coefficients is a varying family of bodies.
One must prove common Airy/current remainders and a common outgoing
correction bound there before claiming a uniform actual response map.
Pointwise fixed-body asymptotics plus ordinary compactness do not prove
that statement. The joint common-size construction avoids this unpaid
estimate, so that is the selected route. Shape controls remain useful
if later complete-pressure work requires exact jets at every frequency,
rather than the quantitative preservation already obtained.

## 4. Direct endpoint test for the joint-scale family

This is a geometric integral test along the candidate actual geometries;
it is not a replacement for their actual current. It locates precisely
how the old W8 mechanism has changed.

For a support curve X with radius ρ write

    J(σ,a)=∫_I exp(2σa·X)(a·n) C^2 ρ dθ.

Suppose σ=σ_K->infinity, σ_K E_K^2->0, and let

    a_K=sqrt(1-z^2/σ_K^2)d+(z/σ_K)e,

where z is any fixed real number and K is large enough that the square
root is defined. The glancing positions of the new family obey
d·Y_j(θ_±)=O(E_K^2), their heights tend to ±r_j, and their radii
tend to r_j, where r_+=1+ε,r_-=1. Consequently

    σ_K^4 J_j(σ_K,a_K) -> F_(r_j)(z),
    F_r(z)=z sinh(2rz)/(2r^2)-3 cosh(2rz)/(4r^3).             (26)

Here is a complete endpoint calculation. At the upper endpoint put
θ=π/2-v/σ. Then d·X=-r v/σ+o(1/σ),
e·X=r+o(1), a·n=(z-v)/σ+o(1/σ),
C^2=v^2/σ^2+o(1/σ^2), and ρ dθ=r,dv/σ+o(1/σ).
The possible glancing abscissa contributes o(1) to the exponent by
σ E_K^2->0. The upper contribution tends to

    r exp(2rz)∫_0^∞ (z-v)v^2 exp(-2rv)dv
      =exp(2rz)[z/(4r^2)-3/(8r^3)].

At the lower endpoint replace z by -z; adding the expressions gives
(26). The change of parameters is uniform over the corrected bodies:
their radii have a common positive lower bound and finite derivatives
are bounded. A fixed small endpoint neighborhood supplies an integrable
majorant C(1+v)^3exp(-cv). The complement of both neighborhoods has
d·X<=-c_0<0 once the parameters are small, so its contribution after
multiplication by σ^4 tends to zero exponentially.

The limiting difference is strictly positive for every real z. Indeed,
with w=rz,

    dF_r(z)/dr
       =r^-4[(9/4+w^2)cosh(2w)-(5/2)w sinh(2w)]
       >=r^-4 cosh(2w)[w^2-(5/2)|w|+9/4]
       >=(11/16)r^-4>0.

Thus (F_{1+ε}(z)-F_1(z)>0). In particular (26) applies at every
σ=tK with fixed t>0, since KE_K^2->0. The old mechanism, in which
a fixed longitudinal endpoint displacement competes with the small
transverse component, does not recur in this regime for the new
geometries.

This conclusion is deliberately restricted to this endpoint mechanism.
At σ=tK, the actual shadow current can be exponentially larger than
the illuminated endpoint contribution, and the complete source has
real-phase anisotropy. Equation (26) proves no physical pressure sign.

## 5. The remaining full-source inequality and feasible overlaps

For the actual selected family put

    Π_j(σ,a)=P_j(σ/L,a)/(k^2L),
    T_K=tr(Π_+-Π_-), Z_K=chi(Π_+-Π_-).

The two eigenvalues of the full pressure difference are

    (k^2L/2)(T_K+|Z_K|), (k^2L/2)(T_K-|Z_K|).

The missing assertion is T_K>|Z_K| for all σ>0,a. Exact zero rows
only give T_K(0,a)=Z_K(0,a)=0. The local positive Airy Gram in the new
candidate controls neither the signed normal factor nor the subtraction
of the inner boundary, and is not a substitute for this inequality.

The old W7 analytic continuation candidate would, if accepted, give an
actual all-direction tail at σ>=AK for one fixed A. Its scope already
includes the present compact rotations/scales; no new shape family is
needed. It remains unverified. The new endpoint test shows why it is
meaningful to seek a bridge to that scale for the repaired family:
exact balancing has not generated the previously decisive endpoint
error below it.

For a sharper tail beginning at C K^(1/3), one still needs a uniform
minimum eigenvalue for actual support-cap Grams throughout the shadow.
The local glancing result does not give this. The newly read full
sub3 reports supply actual finite-source complex two-path information,
the outgoing Airy branch, both curvature actions, and formal excitation
coefficients. They do not yet supply the normalized complex remainder
for the coefficient-one plane wave. In particular the printed additive
error lacks the required source-distance factor, and the K^(1/2)
versus K^(1/6) prefactor discrepancy remains unresolved. DGS07's
exponential plane-wave upper estimate remains a valid input at its
stated scope; it does not settle these lower bounds.

Two genuine direct approaches to the remaining sign were screened:

1. Extend the absolute Airy-envelope estimate (12) in the candidate
   through weighted integration. In the nearly forward endpoint regime
   the geometric signal is of order σ^-4, while the illuminated
   cross-error scale is K^-1σ^-1. Their ratio is of order σ^3/K.
   This identifies K^(1/3) as a meaningful transition scale. It does
   not justify dropping the shadow: an algebraically small source
   remainder multiplied by exp(cσ) is not small in this range.
2. Use a two-path exponential expansion and compare the complete
   weighted actions at σ=tK^(1/3). Even granting the normalized
   expansion, the maximum of each action and the signed/phase matrix
   comparison between the two bodies must still be proved. Both path
   amplitudes, their incident phases, and comparable-path interference
   enter Z_K. No action ordering is supplied by support containment
   or by the local force equations alone.

The second is the appropriate successor after the new balance theorem
has been reviewed, because it can overlap both a compact σ region and
a quantitative K^(1/3) cap tail. The first is a useful local component,
not a standalone bridge claim. No new fixed-S family was constructed.
The accepted 0535 quantifiers are unchanged, and its S-dependent
families are not identified with this new selected family.

The auxiliary S_W assertion and the original single-plane-wave
uniqueness target both remain open. W progress is not a reduction of
the original problem, and no full far-field equality has been imposed.
