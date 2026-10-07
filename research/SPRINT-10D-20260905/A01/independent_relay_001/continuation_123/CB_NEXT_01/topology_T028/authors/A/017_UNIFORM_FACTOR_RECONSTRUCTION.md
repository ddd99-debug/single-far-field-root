# A008: critical reconstruction of the uniform two-translate claim

FULL directed read: inputs/c099/continuation_089/root_checks/USER_ATTACHMENT.md AppendixA1-A5, lines247-369. The whole file was NOT read. Its A2 actual-average optical defect and A3 secant/tangent restriction are OLD; current normalization is s=exp(ikr)f/r, with f_old=4pi f_current. No firstness is claimed for013's optical or positive-average results. The potentially additional restricted deduction is the UNIFORM real-wall factorization below.

Use ONLY the current actual R=7/k sphere field U=V_B, fixed nonzero real a perpendicular to d. For complex c set w=2c-1 and

W_(epsilon,c)=c U(x+epsilon a)+(1-c)U(x-epsilon a).

The already derived complete optical identity, with sphere reflection symmetry and its full tails, forces |w|=1 for epsilon!=0 if any containing material makes this field an actual complete soft-wall field. This step is old optical algebra. Put w=exp(i phi).

Choose a fixed regular ray nu0 with q=partial_r U(R nu0)!=0 and a_n=a.nu0>0. Such a ray exists because the actual complete q is analytic, not identically zero, and a_n>0 is open; explicit construction can choose any regular t0 in(-1,1) and nu0=t0 d+sqrt(1-t0^2)a/|a|. Set alpha=arg q.

F(epsilon,phi,r)=Re(exp(-i alpha)W_(epsilon,phi)(r nu0)) is jointly real analytic and periodic in phi on a common neighborhood of epsilon=0,r=R. Its r derivative at that locus is |q|, independent of phi. Uniform continuity over the compact phi circle gives one interval in epsilon and one annulus in r on which F_r>0 and the endpoint signs are opposite. Hence a UNIQUE real zero r(epsilon,phi) exists for every phase, is locally jointly analytic by IFT, and patches uniquely to a periodic jointly analytic function. This pays uniformity rather than selecting a different unbounded neighborhood for each phase.

Define g(epsilon,phi)=Im(exp(-i alpha)W_(epsilon,phi)(r(epsilon,phi)nu0)). Then:

- g(0,phi)=0 for all phi.
- At phi=0 or pi the fields are EXACT translations. Their sphere intersections are r_+(epsilon)=-epsilon a_n+sqrt(R^2-epsilon^2|a_t|^2) and r_-(epsilon)=+epsilon a_n+sqrt(R^2-epsilon^2|a_t|^2). Both lie in the common annulus for small epsilon and must be the unique real root. Therefore g(epsilon,0)=g(epsilon,pi)=0 EXACTLY.
- Differentiating the real-root equation gives r_epsilon(0,phi)=-a_n cos(phi). Thus g_epsilon(0,phi)=|q|a_n sin(phi).

Now divide in the correct order. Real analyticity and g(0,phi)=0 give g=epsilon g1 with g1 jointly analytic. The exact endpoint identities imply g1(epsilon,0)=g1(epsilon,pi)=0 also at epsilon=0 by continuity. Since sin(phi) has SIMPLE zeros at0 and pi, analytic division in each endpoint chart gives g1=sin(phi)H. Away from the endpoints define H=g1/sin(phi). These definitions agree on overlaps and respect periodicity, so H is a globally jointly analytic function on a smaller product interval times the circle. At epsilon=0, H=|q|a_n away from the endpoints and hence everywhere by continuity. Compactness then gives H>|q|a_n/2 on one UNIFORM epsilon interval.

Therefore g=epsilon sin(phi)H has no further zeros for0<|epsilon|<epsilon0. This remains true when phi=phi(epsilon) approaches either translation arbitrarily rapidly; no regularity of that selected phase path is needed. The earlier fixed-c smallness restriction in013 is replaced by ONE epsilon0 for ALL optical-allowed phases.

Source location is paid independently: choose the common annulus sufficiently narrow, then epsilon0 so both shifted singularities and an optional fixed compact cutoff source translated with them lie inside its inner ball. A containing-origin material with its ENTIRE boundary in that annulus contains that inner ball, by connectedness/no boundary in it. Hence any putative wall is a full source-free exterior obstacle; only scatter is outgoing and the original p has coefficient one. The fixed-ray first exit occurs in the annulus. Its complex zero would require the unique real root and g=0, forcing phi=0 or pi, i.e. c=1 or0.

The exceptions are real: these weights give precisely translated actual sphere fields, whose translated spheres lie in the same annulus for small epsilon. No uniqueness of all zero surfaces for those exceptions is asserted.

This produces a COMPLETE RESTRICTED statement: uniformly for every complex c and sufficiently small nonzero real epsilon, the two-translate field has a containing-origin smooth complete zero wall in the fixed annulus only when c=0 or1. No CB uniqueness, second-wall construction, distant-wall exclusion, general complex-source classification or numeric smallness constant follows. No new role or service was used.
