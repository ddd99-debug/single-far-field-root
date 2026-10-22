# Exact selected statement: a nonround excited nodal design and its original-plane endpoint exclusion

Fix the ORIGINAL k>0, d in S^2 and p(x)=exp(ik x dot d) with coefficient one. Choose an orthonormal coordinate frame with third axis d and a number c>0; this is a coordinate convention, not a change of k or of the incident wave. For t>1 let

 E_t={ (x_1^2+x_2^2)/(c^2(t^2-1))+x_3^2/(c^2 t^2)<1 }.

These are nonround confocal prolate ellipsoids. On the complement of the focal segment [-cd,cd] set

 xi=(|x-cd|+|x+cd|)/(2c), eta=x_3/(c xi),
 omega=(x_1/(c sqrt(xi^2-1)),x_2/(c sqrt(xi^2-1)),eta) in S^2.

(A) For any 1<a<b and any bounded open one-sided C-infinity common obstacle C (empty is permitted) with closure(C) disjoint from closure(E_b), assume D_a=E_a union C and D_b=E_b union C have connected exteriors. Their ACTUAL outgoing sound-soft scattering solutions for the SAME p have different complete complex far fields. More precisely, the total field U_a for D_a cannot vanish on the WHOLE surface partial E_b, and integral_(partial E_b)|U_a|^2 dS>0. C may have arbitrary allowed components and geometry. No uniform lower bound over C is asserted.

(B) There exist exact 1<a<b<h, at this SAME fixed k,c, for which the complete Dirichlet k^2 eigenspace E of the connected cavity Omega=E_h minus closure(E_a) has

 Z={v in E: v=0 on the WHOLE partial E_b} nonzero.

In fact a may be any number >1. The numbers b,h can be defined as the first two successive zeros after a of a specific real separated radial solution, with simple zeros proved below. An explicit nonzero v in Z changes sign in Omega, so k^2 is an excited, not the lowest, cavity eigenvalue. The finite-dimensional space E here is the FULL cavity eigenspace, not a selected-mode replacement; exhibiting one member proves Z nonzero without assuming the other modes absent.

(C) For the a,b,h from (B), fix ell>h, put Delta=ell-h, and for 0<epsilon<Delta/4 define the ACTUAL common obstacle

 C_epsilon={h<xi<ell, (xi-h)(ell-xi)(1-eta)>epsilon^2}.

It is bounded, one-sided real analytic, has smooth whole boundary and is separated from closure(E_b). Both E_a union C_epsilon and E_b union C_epsilon are original admissible obstacles, with connected exteriors, lying in the fixed ball of radius c ell. Their volume difference is the fixed positive volume of E_b minus closure(E_a). For EVERY such positive epsilon their actual original-plane whole-target residual is positive and their full far fields are unequal, by (A). Thus the explicit excited nodal kernel in the corresponding CLOSED cavity does not provide an attained original-plane endpoint for these positive-aperture designs.

Scope of (A)--(C): this is an exact physical nonattainment test of a specified nonround excited-nodal design. It does not classify its actual resonant limit, prove a positive uniform residual lower bound, construct a second zero wall, exclude nonconfocal designs, prove full original uniqueness, or produce an original counterpair. No general physical implication is inferred from an auxiliary eigenfield alone.

(D) The actual resonant limit for these exact tapered shields does not require Z=0. More generally keep fixed k,d,c, 1<h<ell and the same C_epsilon in(C). Let K be any fixed bounded open one-sided C-infinity obstacle with connected exterior and closure(K) strictly inside E_h. Put Omega=E_h minus closure(K), and let U_epsilon be the ACTUAL total field for K union C_epsilon with the SAME coefficient-one plane. These unions are admissible for every sufficiently small positive epsilon. For every fixed physical ball B_T containing closure(E_ell) strictly inside, their zero extensions u_epsilon into the obstacle obey

 ||u_epsilon||_(H1(B_T))<=C_T,
 ||U_epsilon||_(H1(Omega))<=C_T epsilon^(-2) exp(-gamma/epsilon)             (D1)

for positive constants and sufficiently small epsilon. Constants depend on the fixed geometry,k,T and may change when K changes. No nonresonance, simple spectrum, Z=0 or pointwise nonzero normal derivative is assumed. In particular the FULL Dirichlet k^2 eigenspace of Omega, if nonzero, is included in the estimate. For any fixed compact smooth target surface Sigma strictly inside Omega, integral_Sigma |U_epsilon|^2 tends to zero; the unnormalized mass on any fixed measurable subregion of Omega tends to zero. This applies in particular to the excited Z-nonzero example(B), with K=E_a and Sigma=partial E_b.

The positive-parameter endpoint exclusion in(A)--(C) remains separate. Part(D) concerns the actual prescribed load, not an arbitrary resonance normalization or a claim that k^2 lies outside the closed-cavity spectrum. It does not assert this estimate for arbitrary shielding geometries or for epsilon-dependent tuning of K,h,ell. It does not construct an admissible limiting original pair or a second zero wall.
