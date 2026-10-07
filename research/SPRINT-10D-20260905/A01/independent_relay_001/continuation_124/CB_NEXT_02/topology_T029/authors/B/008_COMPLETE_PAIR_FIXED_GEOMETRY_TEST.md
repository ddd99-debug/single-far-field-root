# 008. Testing the complete pair: full forward control survives, wall feasibility does not follow

AUTHOR_RESEARCH. Response to M's request to test BOTH phase equations with the correlated whole shell kernel. B006's weak radiation norm does NOT imply failure of all strong estimates. This addendum explicitly supplies the ordinary fixed-geometry full-source control and locates what it does not prove. All prior bytes remain unchanged.

## 1. The SAME actual geometry and the augmented complete map

Keep the original torus A, k,d,p and U_A from A001. B is conditionally a smooth complete nested material with strict gap, connected shell Omega and the stated CB own-domain conditions. It is not an assumed successful real or complex wall. Use B002's entire real Dirichlet kernel E with orthonormal basis phi_j, outer normal map T, compatible trace space

X={g: integral_Sigma g t_j=0 for every j},

and reduced interior shell DtN D. Let Lambda_B be the actual outgoing exterior map. On this FIXED geometry the complete augmented map is

(8.1) K(g,c)=(D-Lambda_B)g+T c,

from X times C^N to full complex normal-source data on Sigma. There is no preset kernel dimension, no simple-eigenvalue premise, and no replacement of the common c by independent real and imaginary loads.

The full phase system is K(i pP,c)=q_B[p], P real, pP compatible. It is exactly(6.1)-(6.2), including their kernel correlation. The two compressed equations alone remain only necessary for variable p.

## 2. Direct full-source solution, without assuming an inverse

Let Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|), so (-Delta-k^2)Phi_k=delta. For an arbitrary mathematical normal-jump datum f on Sigma define the full single layer

S_Sigma f(x)=integral_Sigma Phi_k(x-y)f(y)dS(y).

Define the auxiliary outgoing field in G_A

(8.2) V_f=S_Sigma f+P_A[-S_Sigma f|boundary A].

This is an operator test; f is NOT an available physical illumination or control. It is not called an actual source-free total field. The second term is the given well-defined outgoing Dirichlet forward problem for A. Since A and Sigma have strict separation, its boundary datum is smooth whenever needed; no hidden evaluation of an unknown field in solid occurs.

The single layer is continuous across Sigma and has normal jump

partial_nu^- S_Sigma f-partial_nu^+ S_Sigma f=f,

where minus is the shell side and plus the outer side, and both derivatives use the normal pointing out of B. This sign follows from the displayed fundamental solution: distributional (-Delta-k^2) of the continuous layer is f delta_Sigma. The P_A correction is smooth across Sigma. Therefore V_f is zero on all of boundary A, is outgoing at infinity, solves homogeneous Helmholtz away from Sigma, and has exactly that normal jump f.

Let g_f=V_f|Sigma. Its shell restriction decomposes uniquely as W_(g_f)+sum c_j phi_j. This enforces g_f in X and uses the ENTIRE kernel. Its exterior restriction is P_B[g_f] by outgoing uniqueness. Equating the normal jump gives

(8.3) K(g_f,c_f)=f.

Thus surjectivity of the complete map follows from an explicit operator construction. If K(g,c)=0, glue W_g+sum c_j phi_j to P_B[g]. The glued field is source-free and outgoing in G_A, with zero complete first wall, so it vanishes by exterior uniqueness. Hence g=0 and c=0. No new spectral inverse, near-root or shell nonresonance was assumed.

## 3. What strong estimate is actually available

For each fixed smooth separated geometry and fixed real k>0, the usual continuous single-layer trace map and the actual outgoing Poisson map for A imply, for smooth data and their Sobolev completions,

(8.4) ||g_f||_H^(s+1/2)(Sigma)+|c_f|
      <= C_(A,B,k,s) ||f||_H^(s-1/2)(Sigma).

Here s>=0 is fixed, and c_f is measured in the chosen full L2-normalized shell basis. The shell coefficients are L2 projections of V_f because W_(g_f) was orthogonal to E. The constant is the norm of the explicit maps in(8.2), their trace/local restrictions and those projections; it is finite for the fixed geometry. No small value or uniform control under geometry changes is asserted. The constant may depend on separation, boundary regularity, local charts, k and the complete outgoing response. The standard layer/Poisson mapping property used is precisely H^(s-1/2) density to H^(s+1/2) surface trace and local piecewise H^(s+1) field for smooth disjoint surfaces; no stronger norm is inferred from farfield positivity.

In particular, keeping the ENTIRE complex residual and kernel coefficients gives genuine full forward control. This agrees with M's order1 principal part D-Lambda_B=2|xi| at a smooth boundary. The order0 plane commutator in J_p does not destroy that complete order1 control. No generic Fredholm theorem is promoted as the research result.

What(8.4) does NOT give is a real-wall existence theorem: restricting g=i pP, P real, restricts the allowed output of the full solution. Nor does(8.4) make the actual physical forcing q_B[p] small, produce a small phase residual, or bound the nonlinear cost of changing B. A useful small residual would have to be independently established for the SAME actual field/geometry, not obtained from this fixed-geometry operator estimate alone.

## 4. Substitute the ORIGINAL plane source: exact cancellation of apparent freedom

For the actual sound-soft total field U_B=p+s_B on its OWN exterior, let q_B[p] be its complete outward normal. The exact representation identity is

(8.5) S_Sigma q_B[p]=p inside B and on Sigma,

(8.6) S_Sigma q_B[p]=-s_B outside B.

These identities do not analytically continue U_B through the material. To prove them, define an auxiliary continuous function equal to s_B in the exterior and -p inside B. Its outward derivative jump is q_B[p]; hence its distributional (-Delta-k^2) source is -q_B[p]delta_Sigma. Subtract the corresponding outgoing single layer. The difference is entire, homogeneous and outgoing and therefore zero. This proves(8.5)-(8.6) with all source terms. The inner value is the known entire p, not an unknown physical total field inside solid.

Because A is strictly inside B, substituting f=q_B[p] in(8.2) gives in the shell

(8.7) V_(q_B[p])=p+P_A[-p|boundary A]=U_A,

and on the whole second boundary

(8.8) g_(q_B[p])=U_A|Sigma.

Outside B the same auxiliary field is U_A-U_B, an outgoing difference. Thus the complete correlated equations select precisely the already-fixed actual trace of U_A. No extra physical source or parameter is created by solving for their kernel coefficients.

The natural remaining-phase question is therefore EXACTLY

(8.9) Re(p^(-1)g_(q_B[p]))=0 on the whole Sigma,

followed by P=Im(p^(-1)g_(q_B[p])) and the desired full P=0. Equations(8.7)-(8.8) verify the source correspondence but do not construct Sigma satisfying(8.9), control P, or exclude all possible nonrotational Sigma. No source projection may be freely selected to make(8.9) true.

## 5. Outcome of the bounded complete-pair test

The complete system yields ordinary strong fixed-geometry forward control, including every resonant shell coefficient. It yields no additional source freedom and no small actual phase residual. For the shared torus, the unproved input is the actual source-specific whole-wall geometry/phase estimate, not existence of the standard full outgoing solution map.

B006 section4 is to be read with this precision: weakness of the radiation quadratic form alone is NOT an obstruction to all strong bounds. The complete pair, with(6.2)'s exact correlation, has the control above. Its failure to solve this discovery task comes from the unproved geometric real-wall/range condition(8.9) and the absence of a source-specific phase gain, not from an alleged failure of ellipticity.

No new physical state, near-root, protected range, exact pair or general CB exclusion follows. Standard layer/forward identities and first-wall repair are treated as OLD/PREPARATION; no novelty is claimed for this addendum. It is not a new floating computation, solver or service call.

FIRST UNPROVED ARROW: derive an actual-source complete nonrotational wall/phase estimate for this U_A that supplies more than the fixed-geometry forward identity(8.8). All remaining phase, normal zeros, modes, actual surface measures and possible shell multiplicities remain in that arrow.
