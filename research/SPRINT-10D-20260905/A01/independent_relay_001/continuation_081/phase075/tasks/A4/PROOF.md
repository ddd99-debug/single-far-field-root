# A4: concrete departure budget at the actual second Bernstein pair

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE author support; gpt-6-astra/ultra requested, hidden backend UNVERIFIED. No child, model launch, verifier, Git, Goal or service operation was used. This is a scoped argument, not a resolution of the original alternative.

## Objects and hypotheses

Work at k=1,d=e3 with coefficient-one incident wave exp(ix3). Let c±=±2e3 and let r±=6+sum beta±,j B_j^8((mu+1)/2), with the EXACT beta2 strings in phase_074/SUBMITTED_STATEMENT_REQ2.md and UPDATED_FINITE_RESPONSE.json.review_fixture.json. No coefficients were optimized, rounded or replaced here. A departure is

X±,v(omega)=c±+(r±(omega3)+v±(omega))omega,

where v± are arbitrary real smooth functions. They may be nonzonal and independently chosen. Define

|v|_j=max over the two bodies of the supremum of all spherical covariant derivatives of orders 0,...,j, using the gradient norm and the Hessian operator norm for j=2. Equivalently the order-two term is the supremum of absolute second derivatives along unit-speed great circles.

The exact radial coordinate chart is part of the statement; this is not a normal displacement of the original spheres and not a derivative at those spheres.

For the original fixed k,d, choose R in SO(3) with Re3=d and send y to x=k^-1 Ry. The transformed total field is U(k R^T x), its incident component is exactly exp(ik x dot d) with coefficient one, its scattered component is outgoing, and its far field is k^-1 f(R^T hat x). Thus all displayed lengths and far-field norms divide by k, and the new controls remain real. This normalization introduces no extra incidence or amplitude.

## Proposition 1: a legal neighborhood with numerical margins

For every such pair with |v|_2<=1/40, both bodies belong to the permitted family F of REQ2. Their fixed exclusive balls P± remain strictly in their own bodies and outside the other body. Their own clearances are at least1/40, opposite clearances at least57/40, and each boundary has reach greater than7203/46880>3/20. Individual and common exteriors remain connected. In particular the two bodies remain distinct.

### Proof

Bernstein positivity and the derivative formula, applied to the actual coefficient box, give r in[29/5,39/5], |grad r|<=8 and |Hess r|<=64. Consequently throughout this neighborhood

a=231/40<=r+v<=b=313/40,
|grad(r+v)|<=g=321/40,
|Hess(r+v)|<=h=2561/40.

The material acceleration along a unit-speed great circle satisfies |X''|<=b+2g+h=M=879/10. For two angular points separated by spherical distance l<=pi,

|X(omega')-X(omega)|>=a|omega'-omega|>=2al/pi,
|nu_X dot(X(omega')-X(omega))|<=Ml²/2.

The latter follows by twice integrating X'' after the first derivative pairs to zero with the normal. Therefore

|X'-X|²/(2|nu_X dot(X'-X)|)>=4a²/(pi²M)>4a²/((22/7)²M)=7203/46880.

If a point at smaller distance had two nearest boundary points, subtracting the two equal squared-distance equations would contradict this inequality. A nearest point exists because the boundary is compact. This proves the claimed two-sided reach bound directly from the definition.

For the center-radial graph, the unnormalized outward normal is (r+v)omega-grad(r+v). Its pairing with X is bounded below by

a(a-2)-2g=9201/1600>0.

The origin is inside each body. Every outward ray crosses the boundary transversely with positive sign and therefore cannot subsequently reenter. Thus the bodies and their union are radial about0. Every point of an individual or common exterior can reach a large sphere along its outward radial ray, proving connected exteriors and an open radial route to infinity.

Each body contains B_(151/40)(0), its closure is in B_(393/40)(0), and the union contains B_sqrt(a²-4)(0), with a²-4>25. Indeed choose the center whose projection onto a given point has nonnegative sign. These imply the strict B_(7/2), B10 and union B5 conditions of F.

Points of P± lie at most23/4 from their own center and at least37/4 from the opposite center. Subtracting a and b gives the stated clearances. This establishes every claim without a far-field assumption.

## Proposition 2: actual nonlinear response exclusion and necessary future cost

Let Delta(v) be the difference of the COMPLETE physical far fields at the two departed walls. For |v|_2<=1/40, write delta=|v|_1. The exact rational numbers T,E,L in ENDPOINT_BUDGET.json satisfy

T>15.15340273367, E<0.000085553, L<1726281,

and

||Delta(v)|| >= T-E-L delta.                                      (1)

In particular delta<=10^-6 implies ||Delta(v)||>13.4270. A zero inside this neighborhood requires delta>(8.7780)*10^-6. For every absolutely continuous radial-coordinate path from beta2 to such a zero, its future cumulative C1 cost integral |dot v(t)|_1 dt must exceed that same number. Physical far-field norms and radial lengths scale by1/k.

### Exact dependencies

1. phase_074/SUBMITTED_PROOF_REQ2.md Sections1,2,4 and Appendices F0,F: fixed-domain outgoing solvability, full Hankel amplitude identity, whole-boundary feedback, geometry and normalized trial field.
2. The exact outgoing trial coefficient strings in UPDATED_FINITE_RESPONSE.json.review_fixture.json, row1 (zero based).
3. The complete whole-wall rational enclosures in UPDATED_WHOLE_TRACE_CERTIFICATE.json and the all-angle trial norm enclosure in FINITE_ALL_ANGLE_NORMS_CERTIFICATE.json. Their carrying proofs and prescribed exact arithmetic are in the complete REQ2 proof; the historical acceptance verdict itself is not used as a mathematical premise.

### Proof

Retain the actual beta2 outgoing trial functions V± from REQ2, with all73 radial coefficients. They have singularities only at their own centers, which stay inside every body in Proposition1. Thus they are legitimate whole-exterior trial fields at EVERY departed wall, with the SAME incident plane and unchanged outgoing far field. This reuses fields, not boundary values inside the opposite solid.

Write q_n(r)=h_n(r)/h_n(6), where h_n is outgoing spherical Hankel. The positive amplitude polynomial proved in REQ2 is

|h_n(r)|²=r^-2 sum_(m=0)^n [(n+m)!/(n-m)!] binom(2m,m)/(2r)^(2m).

For all real r>=a=231/40, comparison term by term yields

|q_n(r)|<=Q_n=(6/a)^(n+1).

Positivity also yields |h_(n-1)(r)|<=|h_n(r)|. The recurrence h_n'=h_(n-1)-(n+1)h_n/r, including n=0 directly from h0=-i exp(ir)/r, and the radial ODE give

|q_n'|<=Q'_n=(1+(n+1)/a)Q_n,
|q_n''|<=Q''_n=2Q'_n/a+(1+n(n+1)/a²)Q_n.

For the zonal Legendre polynomial, |P_n|<=1 and |grad_S P_n|<=n. For the latter, use the Laplace representation

P_n(cos theta)=pi^-1 integral_0^pi(cos theta+i sin theta cos phi)^n dphi.

The base and its theta derivative have modulus at most1; differentiating under the finite polynomial integral gives the bound n. The identity itself follows by expanding the binomial and integrating the even cosine powers (equivalently the Legendre generating function).

For side s, put A_s=1+sum |c_sn|_1 Q'_n, B_s=1+sum |c_sn|_1 Q''_n and C_s=1+b+sum n|c_sn|_1 Q'_n. The complex rectangular modulus |c|_1=|Re c|+|Im c| is an upper bound and all these quantities are rational. Then on the entire radial tube

|partial_r V_s|<=A_s, |partial_r² V_s|<=B_s,
|grad_omega partial_r V_s|<=C_s.

The incident term contributes respectively1,1,1+b. No finite-mode truncation is made: V itself is the complete specified finite trial; its difference from the physical field is handled below.

Let W_s(omega)=V_s(c_s+(r_s+v_s)omega) and W_s0 be its old-wall trace. The exact old certificates give sup|W_s0|<=b_s and sup|grad W_s0|<=b1_s, the latter following from the certified meridional derivative and |grad omega3|<=1. The chain rule and the mean-value theorem on the radial segment give

sup|W_s|<=b_s+A_s delta,
sup|grad W_s|<=b1_s+(C_s+8B_s+A_s)delta.

This retains BOTH the change in the radial trace and the angular derivative of the actual departure; the term8B_s comes from grad r_s.

For every new wall, its own-center star constant is at least a²/sqrt(b²+g²)>29/10, its own-center support radius is<8, and its area is<512pi. All three inequalities are checked rationally after squaring positive terms in endpoint_budget.py. The outgoing multiplier and signed Green representation in Appendix F0 therefore give for e_s=U_s-V_s

||e_s^infty||<512[(8/a)(b1_s+(C_s+8B_s+A_s)delta)+8(b_s+A_s delta)].

Here the surface gradient is at most angular gradient divided by a. This estimate is for the outgoing error on the COMPLETE new boundary, including its true unknown normal derivative through the outgoing DtN bound. It is not a sampled fit or a first variation.

Summing over the two bodies defines

E=512[(8/a)sum b1_s+8sum b_s],
L=512[(8/a)sum(C_s+8B_s+A_s)+8sum A_s].

The unchanged difference of trial far fields has full L2 norm at least T, taken as its exact rational lower enclosure. Triangle inequality proves(1). endpoint_budget.py performs every operation with Fraction, writes numerator/denominator pairs, and checks the displayed inequalities. The decimal displays are not the certificate. Its initial looser angular bound and failed target checks were preserved as v1; replacing n(n+1)/2 by the proved n bound is the recorded repair.

Finally delta<=integral|dot v|_1 dt for every such path, independently of its number of steps. This proves the necessary cumulative cost assertion. It provides no sufficient inverse or zero.

## Proposition 3: exact completed-path costs

For the original coefficient-linear segments0->beta1->beta2, use the material velocity in the SAME center-radial chart. Its cumulative pair C0 cost is rigorously enclosed in

(2.52246961330,2.52246961545),

the C1 cost in(4.05495383017,4.05496907049), and its C2 cost is exactly

15.3590762352150148.

### Proof and reproducibility

For a zonal segment increment b(t), t=(mu+1)/2, the squared spherical gradient is t(1-t)b_t². The two Hessian eigenvalues are

t(1-t)b_tt-(2t-1)b_t/2,
-(2t-1)b_t/2.

The interval length of each coefficient segment is1, and its velocity is constant in this chart. Hence its accumulated cost is exactly its indicated pair norm. cumulative_costs.py multiplies and differentiates Bernstein polynomials with rational arithmetic and performs9 dyadic de Casteljau subdivisions. The supremum of the absolute Bernstein coefficients over all cells is an upper bound; endpoint evaluations are lower bounds. The square-root gradient enclosure uses integer square roots with a rational outward increment. Thus no angular sample is used as an upper bound. The original two steps, including all decimal strings, are explicitly fixed in the source. CUMULATIVE_COSTS.json retains exact rational endpoints. In the Hessian calculation both upper and lower endpoints coincide:8 for the first segment and7.3590762352150148 for the second.

This refines the former material upper bound19/5. It does not turn its C0 budget into a future C2 or smoothness budget, and it cannot be concatenated with the unrelated nonrigid branch.

## Proposition 4: the C2-limit trap is present inside the legal neighborhood

There is an explicit sequence of real-analytic allowed walls at beta2 whose total future C2 correction cost is at most1/40 but whose limit is not C3.

### Proof

Keep the minus body fixed and put

v_N(omega)=alpha sum_(j=1)^N 2^(-3j) cos(2^j omega3), alpha=3/160.

Each term is real analytic on S2. For a function f(omega3), |grad f|<=|f'| and |Hess f|<=|f''|+|f'|. Thus the jth increment has C2 norm at most alpha(2^-j+2^-2j), whose sum is4alpha/3=1/40. Every partial wall satisfies Proposition1. The series converges in C2. In the local coordinate t=omega3 its second derivative is the continuous even function

g(t)=-alpha sum_(j>=1)2^-j cos(2^j t).

At t_N=2^-N, all terms of g(t_N)-g(0) are nonnegative, and its j=N term gives

[g(t_N)-g(0)]/t_N>=alpha(1-cos1)>0.

An even function differentiable at0 has derivative0. Therefore g is not differentiable at0, and the limiting wall is notC3. Since radial projection is a C2 diffeomorphism with strictly positive radial normal, a C3 embedded wall would induce a C3 radial function; thus the defect is intrinsic, not a bad parametrization. The limit is not admissible for the original C-infinity target. No far-field equality or contraction is claimed for this hostile example.

A sufficient geometric repair is summability in every smooth seminorm, with total order-two budget at most1/40. Then the radial series converges in C-infinity to two distinct smooth bodies. If actual complete residuals also tend to zero, continuity of the direct problem (pull back and use its fixed-domain inverse) supplies a true equal-data pair. The physical problem is precisely to produce such actual corrections; this statement alone does not supply them.

## Departure-wide envelope and contact screens

The preceding neighborhood has a stronger non-diagonal witness than the original small balls: the closed ball of radius7/5 centered at -(127/20)e3 lies strictly in the minus body and outside the plus body for EVERY |v|_2<=1/40. Its own-center distance plus radius is23/4<a. Its distance minus radius from the plus center is139/20=6.95, whereas the plus radius is at most6+0.8769244502230195+1/40<6.902. These strict margins are in ENDPOINT_BUDGET.json.

Consequently any common inner/outer bracket covering this pair has bracket difference volume at least(4pi/3)(7/5)^3>4pi/3. The exact Stefanov-Uhlmann Theorem1 hypothesis Vol(O+ minus O-)<omega_n k^-n therefore fails THROUGHOUT this allowed departure neighborhood, not just at the original spheres. The full primary proof was read in phase_074/sources/Stefanov_Uhlmann_obst.txt: its domain G carries a nonzero Dirichlet eigenfunction when far fields agree, and the small-volume Poincare inequality supplies the contradiction. Here that small-volume premise is absent. This says nothing about the existence of equal data.

The union still contains B5, so any common containing domain has second eigenvalue no greater than that of B5, which is<1. Each individual body still contains B_(151/40), so containing slabs have width at least151/20>pi and cylinder cross-sections contain a disk of that radius. The trial1-r²/a² in the latter disk has Rayleigh quotient6/a²<1. Thus the same first/second-eigenvalue container screens remain unavailable after departure; no converse is used.

The actual beta2 walls also have an exposed transverse intersection circle. Set a(mu)=r+(mu), b(mu)=sqrt(a²+16+8a mu), w(mu)=(4+a mu)/b and F(mu)=b-r-(w). The exact interval program contact_test.py proves a root mu0 in(-0.240187643104946,-0.240187643104491), with F'>1.932030716826 on its bracket. The circle lies near z=0.57834608999. Its exposure follows from the common radial exterior and the transverse normals, not from extrapolating a field through a solid.

An explicit allowed nonzonal departure is v+=epsilon(omega3-mu0)omega1, v-=0. It leaves this WHOLE circle fixed. Its C2 norm is at most5|epsilon|, so |epsilon|<=1/200 is legal. On the circle its meridional radial derivative changes by epsilon sqrt(1-mu0²) cos(phi), while its value and azimuthal tangential derivative remain zero. Hence for nonzero sufficiently small epsilon the two tangent-plane angles vary along that circle. This is a concrete contact screen for an allowed departure, not a sphere-only remark.

Here is the exact source-free necessary condition. If the full data agree for a pair with such an exposed transverse crossing, then both actual total-field gradients vanish at every point of the crossing: the gradients agree by continuation from the common exterior and are each normal to their own zero wall, whose distinct normals have zero common span. Their Taylor jets also agree. If a first nonzero homogeneous jet exists, the Helmholtz equation makes it harmonic and the two wall conditions make it vanish on both tangent planes. A harmonic polynomial zero on a plane is odd across that plane (reflect and use polynomial Cauchy uniqueness). Two reflections yield invariance under rotation by twice their angle. An irrational angle/pi would force invariance under all rotations about the edge; oddness then forces zero. Thus a finite nonzero jet requires a rational angle/pi. Nonconstant continuous angle necessarily has irrational values, forcing flat common jets there if equality were to hold.

Scope of this contact test: no boundary strong-unique-continuation or analytic-boundary regularity theorem was imported without reading its proof. Such a theorem could exclude the flat-jet alternative and strengthen the test, but this packet does NOT claim that strengthening. Flat jets, absence of an applicable theorem and a false matching claim are kept distinct. Planar corner theorems found by search have planar/polyhedral hypotheses and do not automatically cover these smooth curved departures.

## Failed implications and first open arrow

The false implication demonstrated exactly is: finite accumulated C2 cost plus positive reach implies an admissible smooth endpoint. The preserved v1 response calculation also failed its initially chosen L<2,000,000 target; its correct coarse bound was6,020,724.879. The proved Legendre angular estimate repairs this to1,726,280.974. No failed output was overwritten without preservation.

The nonlinear response bound is quantitatively too weak to exclude the whole1/40 legal ball: L/40 greatly exceeds the initial residual. The exact necessary C1 cost lower bound is much smaller than the available geometric budget. Neither fact establishes that an admissible correction exists. Contact restrictions screen only their stated conditions; they do not replace the actual full-response control problem.

The ONE first open arrow is:

**Construct actual further corrections from beta2 whose complete far-field differences tend to zero while their accumulated smooth control costs produce a distinct C-infinity endpoint.**

There is no proof of that arrow here, no exact counterpair, and no original-class uniqueness theorem.

## Reproduction

Run the installed interpreter C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe on endpoint_budget.py, cumulative_costs.py and contact_test.py in this directory. They use only installed Python standard-library modules and read only the explicitly named phase_074 fixtures inside the workspace. Their outputs and stdout logs are saved beside the sources. No original frozen file is modified. The exact values are numerator/denominator fields, not display floats. No independent verifier was called by this support lane.
