# Uniform critical-norm remainder for the actual outgoing far field

Complete standalone scoped statement prepared for independent verification. Standalone scoped forward-response theorem; original inverse problem UNRESOLVED.

Fix k>0,d in S² and p(x)=exp(ik x dot d) with coefficient one. Let D0 be any nonempty bounded open one-sided C-infinity obstacle in R³ with connected exterior; its whole boundary Γ0 may have multiple components. Normals point from material into fluid. Normalize the actual scattered far field by s(rθ)=exp(ikr) f(θ)/(4πr)+O(r^-2).

There exist ε>0 and finite C depending only on D0,k and a fixed finite smooth atlas/tubular construction, with the following properties. A sufficient safety norm is C^{6,1/2}(Γ0). For every real smooth g with ||g||C^{6,1/2}<ε, the whole graph Xg(x)=x+g(x)ν0(x) is the boundary of Dg=Tg(D0), where Tg is a compactly supported ambient diffeomorphism equal to identity near a fixed enclosing sphere. All these Dg have connected exteriors, the same component topology, uniformly bounded support, positive uniform reach and nondegenerate graph/Jacobian bounds. Set S(g)=f_(Dg) for the actual SAME-plane sound-soft response on ALL its walls.

For every such basepoint g and every real smooth h, the actual second derivative on this fixed graph chart obeys

 ||D²S(g)[h,h]||L²(S²) ≤ C ||h||H^{1/2}(Γ0)².

The constant is independent of h's oscillation frequency, higher smooth norms, and the choice of g in this one safety neighborhood. The Hessian is taken on finite smooth parameter slices; its continuous H1/2 bilinear extension does NOT assert that arbitrary H1/2 graphs define obstacles. For every real smooth g,h whose whole segment g+t h,0≤t≤1, remains in that neighborhood,

 ||S(g+h)-S(g)-DS(g)h||L² ≤ (C/2)||h||H1/2².

The first derivative is the full outgoing response with wall value -a_g(h composed Xg^-1) q_g, where a_g=(ν0 composed Xg^-1) dot ν_g and q_g=partial_νg U_g for the actual unit-plane total field. No trace is divided by and no zero set is excluded.

For two fixed admissible base obstacles, apply the theorem to each OWN graph chart and actual total field. Their full residual R(g1,g2)=S1(g1)-S2(g2) has a remainder bounded by (C1||h1||H1/2²+C2||h2||H1/2²)/2. At current-normal coordinates the derivative is exactly F1(-h1 q1)-F2(-h2 q2); in original-base coordinates the respective a factors must remain. If the initial obstacles are distinct, neighborhoods can be further restricted to retain distinctness, without requiring nesting or access through the other solid.

This is a forward remainder tool. It gives no residual-direction solution, bounded right inverse, affordable high-regularity control, entry into a contraction regime, cumulative elimination, or distinct smooth zero endpoint. C is proved finite by explicit operator/geometric bounds but is not numerically certified small. It imposes no stationarity and gives no sign for the objective Hessian. No claim of literature priority is made.
