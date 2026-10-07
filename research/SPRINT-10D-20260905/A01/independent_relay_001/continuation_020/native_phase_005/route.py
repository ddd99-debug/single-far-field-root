from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
put('REPAIR.md',r'''# Physical repairs considered after the exact analytic-wall pole test

## 1. Enclosing the new singularity is not prohibited by the original class

The original obstacles may be disconnected. The P3 pole exclusion concerns its displayed fixed near-origin walls, which leave z_* in the exterior. It cannot be promoted to a general obstruction against constructions that place all real singularities inside their obstacles.

For the explicit P3 field, write Phi_z=exp(i|x-z_*|)/(4pi|x-z_*|) and J_z=Im Phi_z=sin(|x-z_*|)/(4pi|x-z_*|). The latter is globally entire. Since C=Phi_z-i J_z, the same complete field has the exact alternative decomposition

 U=(1+i epsilon)u_0+i epsilon(partial_x+i partial_y)J_z
       +[-i epsilon h_1(r)Psi-epsilon(partial_x+i partial_y)Phi_z].

The first bracket-free part is a globally entire incident field. The square bracket is outgoing with sources at 0 and z_*. If a different pair of whole zero-wall obstacles enclosed both sources, this would be an admissible physical decomposition. This algebra does not itself construct those additional zero walls, and no such new auxiliary pair is claimed here. In particular it explains exactly why the original problem's disconnected-obstacle allowance matters; leaving z_* outside is a property of P3's chosen pair, not a universal constraint.

## 2. Why that repair is not the next original-target route

Every term of the displayed entire incidence is O(1/r), uniformly on real spheres as r tends to infinity: j_1(r)Psi=O(1/r), and the transverse derivative of sin(|x-z_*|)/|x-z_*| is O(1/r) for a fixed finite source point. Its finite complex linear combinations and finite translated-source variants have the same decay. The required coefficient-one plane has modulus one on all real space. Thus no member of this finite-source standing-wave incidence class equals the prescribed plane, regardless of any additional obstacle components.

The canonical first direction W=p-u_0+S_1 has a nondecaying plane term. The repaired finite-source incidence class therefore does not carry it through a differentiable path with bounded fixed source data. Allowing sources to escape to infinity or unbounded distributions would require a new exact global construction and all original bounded-obstacle and outgoing conditions; a limiting angular delta or approximate plane is not an endpoint proof.

Accordingly I retain the analytic six-control spectral family, whose first source derivative is the exact coefficient-one plane insertion, as the main unexcluded candidate. I do not spend the continuation building another auxiliary finite-source equal-data pair merely to increase a result count. P3's exact construction is used only to refute the attempted local-analytic-to-global implication on actual analytic walls.

## 3. Current real impasse

For the analytic six-control family, the actual normalized cosine-source matrices M_l(t) are known exactly as integrals of the Schur eigenbasis normal densities. The available direct bound is exponential with a finite radius set by the source surface. It does not prove the zero root-limsup defining the entire-extension subspace A_t. The exact local spectral inverse is bounded on the fixed shell; it supplies no all-radius bound for these integrals. Full complex eigenfield freedom only gives A_t+iA_t and cannot cancel a failed real tail between real and imaginary parts. The two explicit physical repairs above do not resolve this actual matrix tail.

First open arrow: establish a nonzero-parameter globally entire incidence for the actual analytic spectral family, retaining the prescribed first field and admissible real walls, by proving its complete moment condition (or a justified coupled repair's corresponding condition).

The pure-plane moment equations are an additional downstream requirement. The local endpoint test excludes the plane in a whole small neighborhood of this dipole base, so any successful auxiliary continuation must subsequently leave that neighborhood. No original success is claimed.
''')
put('RESEARCH_MAP.md',r'''# Short phase005 research map

The corrected phase004 RESEARCH_MAP.md is retained by reference. Its four unconditional groups and source/proof-status distinctions are unchanged: ROUND013/C017 nested time-reversal/multiplicity overlap; ROUND027 full source reproduction; C008 M46/C016 matching affine dipole obstruction with different evidence; C012 M70 singular kernel without a plane atom. ROUND005/C010 and C015 are not reopened. No whole-history read or novelty count is imposed.

| Exact comparison | Relation and proof status | Use toward original target |
|---|---|---|
| M47/M48, committed e08bc68db9459223029c051b941d75ec139c69c1, staged additional curve/order statements and carrying cores: entire finite-order jets and actual O(t^(N+1)) far-field agreement, compatible formal sequence, endpoint polynomials. | Phase005 S/P is an exact NONLINEAR REAL-SHELL eigenvalue/eigenfield construction for all small t, conditional on a complete compatible first field. Its six-control Schur equation is not a finite-mode solve or a new name for formal recursion. The general implicit-function method is standard; this is a new application within the current construction, not a claim of a new general perturbation theorem. Fresh resp1 is correct with no gaps. | Removes the actual real-shell spectral/PDE compatibility step. It does NOT provide the globally entire incidence at nonzero t, so it is not an exact physical counterpair. |
| M48's all-m normalized linear interpolation and growth test; ROUND027's interior source reproduction. | S/P's factorial-normalized moment criterion uses the same basic regular-wave growth distinction. Its use is on the ACTUAL curved shell normal density, with a necessary-and-sufficient physical outgoing reconstruction. No new foundational harmonic criterion is counted. | Identifies the remaining global condition without phase004's global radial complex field restriction. |
| Phase004 A2 and the flat tangency repair: actual LOG obstructions in a global C* times Q field class. | Phase005's actual flat-bump spectral family has an exact real PDE solution and identical parameter jets. S2/P2 excludes ALL nonzero physical common fields from the specific nonanalytic patch using real analyticity, without the global complex-domain hypothesis or a normal derivative assumption. This is a different scope and mechanism, not a generalization to the whole original class. | A real-domain counterattack on inferring physical continuation from exact spectrum and jets; it leaves the analytic unbumped family unclassified. |
| Phase003 FLAT and M48's prescribed analytic shell-trace counterexamples. | S3/P3 builds actual analytic zero walls and proves their complete eigenspace has dimension two. Every eigenspace combination has a real exterior dipole pole. This tests ACTUAL obstacles, PDE and source reproductions, unlike a freely prescribed residual. It has the stationary flat dipole jet, not the canonical nonzero plane tangent. Its fresh verdict is recorded separately in resp3 when returned. | Refutes the proposed repair that real-analytic walls and required spectral multiplicity ensure global incident continuation. It cannot be used to decide the canonical analytic six-control family's moment tail. |
| Corrected time reversal and shell multiplicity-two requirements already in the history. | S2/P2's admissible source space A+iA is an explicit real entire-extension subspace of the actual eigenspace. The need for two independent real directions for a plane is not a new underlying multiplicity theorem. | Prevents pretending that arbitrary complex eigenfield mixing repairs a real tail failure. |

The selected S/P verifier assumes W and does not reverify its existence. The canonical application uses the full frozen first-field derivation in phase004 F.md, with core.py/core.json (derived from phase002's complete proof), not its historical verdict. Those carrying files remain accessible and unchanged. No unchanged old certificate is resubmitted as a new phase005 claim. The early explicit W hypothesis keeps the independent new theorem review separate from that application boundary.

Original fixed k,d, coefficient-one plane problem remains UNRESOLVED. All conclusions have their stated nested or local hypotheses; none replaces the original admissible class. No historical missing-evidence label is treated as a false theorem.
''')
print('saved repair decision and bounded comparison')
