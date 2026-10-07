# Actual nonrigid compensation threshold — post-submission follow-through
AUTHOR_RESEARCH; OUTSIDE frozen req1. This is a dependent extension of the same comparison mechanism, not a new original completion.

## Claim and exact scope
Assume an actual distinct same-unit-plane same-full-data pair at original k,d, and the complete nonempty bounded comparison defect Ω from req1. Let X be one common real C∞ velocity, defined on a neighborhood of both solids and closure Ω and extended compactly to R³. Actual deformations Φ_t=Id+tX are admissible for sufficiently small |t|; both direct problems retain the original p. Let w_j be their outgoing Eulerian responses and z_j=w_j+X·∇U_j.

If the full far-field derivative difference is zero, then for u=U2|Ω:
 Q_X(u):=∫Ω[2 sym(DX)∇u·∇conj u−divX(|∇u|²−k²|u|²)]=0.       (1)
Every term concerns the actual Ω and actual U2; no boundary smoothness of Ω is assumed.

Suppose on Ω, X(x)=M x+b+Y(x), S0=sym M≥s I with s>0, and
 ε=sup_Ω ||sym DY||op < s/4.
Then Q_X(u)≥(2s−8ε)k²||u||²>0. Consequently the full physical derivative difference cannot vanish. In particular exact first-order compensation of common dilation by a common nonrigid perturbation requires ε≥1/4 in this sufficient norm test. This does not bound separate unrelated wall controls, and it is not an endpoint exclusion.

## Derivation retaining the complete response
Smooth dependence for Φ_t follows from the same exact combined-layer pullback as req1: the transformed normal and surface measure are retained; the C∞ map is a diffeomorphism for small t by the bounded derivative condition. One can choose the extension equal to the specified X around all bounded geometry and zero far away. Fixed-k Eulerian derivatives are outgoing, solve Lw_j=0, and have WHOLE wall values −(X·ν_j)q_j. Thus z_j vanish on their own walls and
 Lz_j=(ΔX)·∇U_j+2 DX:D²U_j.                                  (2)
If their complete derivative far fields match, w1=w2 on E by Rellich. U1=U2 there already, so z1=z2 there. The req1 rough distance-cutoff proof, applied only to original-wall smooth zero extensions, gives z2∈H01(Ω), as well as u∈H01(Ω).

Test (2) against conj u and integrate once against the H01 function. With indices,
 I=∫Ω [(ΔX_i)u_i+2(∂jX_i)u_ij]conj u
   =−2∫Ω sym(DX)∇u·∇conj u−∫Ω ∇(divX)·∇u conj u.
The weak equation Lu=0 tested with (divX)u∈H01 gives
 ∫Ω ∇(divX)·∇u conj u
       =−∫Ω divX(|∇u|²−k²|u|²).
Hence −I=Q_X(u). All integrations are justified by H01 approximation; U2 and X are smooth on the bounded physical-side closure, and original-wall sources were not set to zero. Hermitian pairing gives
 B(z2,u)=−I=Q_X(u).
Since z2∈H01 and Lu=0, this is zero, proving (1). The material derivative z is NOT claimed outgoing; that property was used only for w.

For the bound, ∫|∇u|²=k²||u||². Constant div(Mx+b)=tr M drops out exactly by this energy identity, so
 Q_{Mx+b}(u)=2∫S0∇u·∇conj u≥2s k²||u||².
On Ω, |divY|≤3ε and |∫sym(DY)∇u·∇conj u|≤ε k²||u||². Thus
 |Q_Y(u)|≤2ε k²||u||²+3ε(∫|∇u|²+k²||u||²)
         =8ε k²||u||².
This yields the stated threshold. The constant is a transparent sufficient bound, not an optimized sharp threshold.

Without derivative-data equality, the same computation provides the genuine rough quotient-trace lower bound
 dist_k(z2,H01(Ω))≥|Q_X(u)|/(√2 k||u||)
                  ≥√2(s−4ε)k||u||.
It is NOT a uniform L² far-field inverse, since recovering this material boundary class from the far field still depends on the actual geometry and propagation.

## Hostile scope tests and remaining physical arrow
1. If Y=−Mx−b, then X=0, the derivative vanishes; ε≥s. Thus finite compensation is logically possible and the smallness condition matters.
2. A common rigid rotation has sym DX=0 and Q_X=0. If it preserves d, covariance indeed preserves any conditional equality. No false all-velocity obstruction is claimed.
3. A deformation path with independent X1,X2 does NOT satisfy z1=z2 on E automatically. This proof requires one common ambient X; deleting that requirement is invalid.
4. A hypothetical exact pair at t=0 remains allowed: nonzero derivative merely makes the tested path leave equality. Neither a connecting path nor existence of that pair has been inferred.
5. Bound (1) can be zero for indefinite strain or sufficiently large nonrigid compensation. Full Cauchy matching, not only Q_X=0, remains necessary.

First open arrow: rule out or realize an isolated original full-data coincidence after genuinely unrestricted real geometric corrections; the actual derivative cone and its compensation cost do not settle that arrow.
