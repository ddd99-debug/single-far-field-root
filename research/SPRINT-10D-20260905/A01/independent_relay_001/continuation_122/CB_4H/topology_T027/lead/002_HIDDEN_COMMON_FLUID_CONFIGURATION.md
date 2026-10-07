# M002/v1 — legal hidden-common-fluid configuration and its exact limitation

Author calculation, 2026-10-07. No same-data pair is asserted. This tests only the implication from individual CB topology to common-fluid access. Local construct-counterexamples skill is used; denied memory tools are not retried.

## Unperturbed complete geometry

Normalize length only for this geometric example. Fix 0<epsilon<1/10. Put mu=omega_3 and q^2=(1-mu)/(1+mu), the squared north-pole stereographic radius. Define eta(s)=0 for s<=1, and for s>1
eta(s)= integral_1^s (s-v) exp(-1/(v-1)) dv.
Then eta is smooth, nondecreasing, convex, unbounded, strictly increasing on (1,infinity), and flat at 1. Define
D_+={x=r omega: ((r-1)/epsilon)^2+eta(q^2)<1};
D_- is its equatorial reflection. The formula defines no points at the missing opposite pole and extends as the empty set on a whole angular neighborhood of it.

In stereographic coordinates (q1,q2,t=(r-1)/epsilon), each material is the image of the smooth convex bounded set t^2+eta(q1^2+q2^2)<1. Its boundary gradient is nonzero: if t=0 on the boundary, eta=1 occurs at q^2>1 where eta'>0; otherwise the t derivative is nonzero. This set is a smooth ball, for example by its radial parametrization from the origin; each ray reaches level 1 once with positive radial derivative. The coordinate map is a smooth diffeomorphism on its compact closure. Hence each material is ball-like with connected whole boundary.

Each own exterior is connected explicitly. At an annular fluid point, increasing the stereographic radius at fixed r cannot lower t^2+eta(q^2), so it stays in fluid until it reaches a direction with no material. Radial motion there connects the inner and outer fluid. The axial/polar limit follows through a neighboring direction; points with |r-1|>=epsilon already have free angular motion. Thus these materials qualify SC and CB.

Their union is EXACTLY the annulus 1-epsilon<|x|<1+epsilon: at least one of mu>=0 or mu<=0 places the direction on the eta=0 half of the corresponding material, and neither material leaves that annulus. Therefore the common fluid has a bounded central component and an unbounded component.

This unperturbed pair is NOT a plausible same-data candidate: the common exposed outer equator is tangential and C033 excludes it under same data. That fact does not invalidate its purely topological counterexample.

## A modification paying the exposed-angle screen

Choose a smooth even nonnegative angular cutoff chi, supported in |mu|<w and equal to 1 near 0, and a radial cutoff lambda equal to 1 on a neighborhood of [1-epsilon,1+epsilon] and 0 near 0 and outside a larger containing sphere. Let c=1+epsilon. Choose w so small that
|c mu chi(mu)|<epsilon/4 and |c mu chi(mu) lambda'(r)|<1/2
everywhere. Such a w exists for a fixed bounded cutoff profile scaled to width w. Define
Psi_+(r,omega)=(r+c mu chi(mu)lambda(r))omega,
Psi_-(r,omega)=(r-c mu chi(mu)lambda(r))omega.
They are smooth signed global diffeomorphisms, identity near 0 and infinity: radial derivative is positive and the displacement is supported away from 0. Set D'_+=Psi_+(D_+), D'_-=Psi_-(D_-).

Both remain smooth ball-like, with connected own exteriors. Their union contains the complete annulus 1-epsilon/2<r<1+epsilon/2 because on the corresponding eta=0 hemisphere the interval endpoints move by less than epsilon/4. It leaves a ball about 0 and the far exterior free. Hence their common fluid still has a bounded component.

Near the equator their outer graphs are r_+=1+epsilon+c mu and r_-=1+epsilon-c mu. Their outer normals there are proportional to e_r-(c/(1+epsilon))e_3 and e_r+(c/(1+epsilon))e_3. Thus they meet transversely at angle pi/2. The sign of their outer-radius difference away from the equator is the sign of mu wherever both outer graphs exist: eta contributes in that same direction and so does 2c mu chi. Thus their only outer-sheet intersection is the equatorial circle. This removes the exposed tangent-angle obstruction in this example, not every C033 hypothesis or every other physical obstruction. Inner-sheet/contact geometry must remain in any use.

## Physical fields and first unpaid arrow

For each D'_j the actual original-plane field U_j exists on its own complete exterior. Both are defined in the hidden central fluid. Under hypothetical equal far fields, Rellich gives U_1=U_2 only in the unbounded common-fluid component; it supplies no equality in that hidden component. Each hidden field is linked to the outside through its OWN fluid route around the respective cap, not through a common route.

No physical equality, unequal-data proof, field estimate, or free hidden loading is supplied. In particular this is NOT a counterexample to CB uniqueness. It invalidates only using individual connected exteriors as a proof that the common fluid is connected. C1/C2 must reconstruct the actual hidden-cell trace relations if this geometry is used to test a global propagation argument.

Scope: M/preparation; novelty not investigated. C033 is an old source-screen dependency read in full by the lead. The exposed rational-angle modification is elementary geometry, not a new scattering mechanism.

