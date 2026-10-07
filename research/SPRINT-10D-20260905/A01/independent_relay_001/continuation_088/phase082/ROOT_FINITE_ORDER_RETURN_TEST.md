# Candidate finite-order obstruction, beyond the first tangent test

ROOT AUTHOR RESEARCH only; not independently accepted. New bounded follow-through for R4 and the original native lead. This is a proposed proof to attack, not an added assumption or a claimed original result. It reuses finite-angular propagation accurately. It might exclude an entire finite-order incidence-return mechanism, including common algebraic reparameterizations, without excluding flat paths or unrelated isolated counterpairs.

## Candidate statement

Take any concentric radial auxiliary same-data seed B_a, B_b with k(b-a)=n*pi, n a positive integer, and I0=sqrt(4*pi)*j0(kr). Its common actual field is U0=c^{-1} sqrt(4*pi)*sin(k(r-a))/(kr), c=exp(i*k*a). Its full normal traces q_a=c^{-1}sqrt(4*pi)/a and q_b=(-1)^n c^{-1}sqrt(4*pi)/b are nonzero with the same fixed real phase after multiplication by c. No simplicity of the shell eigenspace is assumed.

Let N>=1. Suppose two boundaries are C^N curves of real normal graphs r=a+rho_1(t,theta), r=b+rho_2(t,theta), initially zero, with sufficient spatial smoothness for all stated Eulerian and boundary derivatives through order N. For instance one may require C^N parameter dependence into C^m with m sufficiently large relative to N, or explicitly C^N dependence with values in C-infinity and the corresponding compact-field derivatives. Keep the actual exterior problems and equal full complex far fields for each t. Suppose the common incident family has I^(j)(0)=0 for 1<=j<N and I^(N)(0)=beta*p_d+Hg with beta!=0 and g smooth. Then no such family exists.

This includes I_t=I0+alpha(t)*(p_d-I0), when alpha has a first nonzero derivative of finite order N. It potentially excludes a sqrt-type or finite Puiseux geometry repair if the repair becomes sufficiently differentiable after t=tau^m and the incidence then activates at finite order. Do NOT claim it excludes all Hölder, all nonanalytic, or all flat C-infinity paths.

## Finite-jet proof candidate

Write U_j=partial_t^j U_{D1(t),I_t}|0, the actual Eulerian total derivative on r>a. Exact equality of the physical far fields makes the two total fields equal in a fixed far region; differentiation and continuation yield equality of their jth derivatives on r>b, for each j<=N. All comparisons are within true reference fluid, never inside a material. Each U_j solves the constant Helmholtz equation; its scattered derivative is outgoing with a smooth far field because it is obtained by differentiating the actual fixed-compact-wall representation. For j<N the incident derivative is zero, hence U_j itself is outgoing.

Let rho_{i,j}=partial_t^j rho_i|0. Differentiating the actual scalar boundary equation

 U(t, (r_i+rho_i(t,theta))*theta)=0

j times yields on either reference sphere

 U_j(r_i,theta)+q_i*rho_{i,j}(theta)+P_{i,j}(theta)=0.       (*)

Here P_{i,j} is a finite polynomial in lower derivatives rho_{i,l}, l<j, and radial derivatives of U_m with m<j (including U0); it involves no rho_{i,j} or U_j other than the two displayed leading terms. This follows by the finite chain/product rule, not a convergent Taylor-series assumption. The coefficient of rho_{i,j} is the actual q_i, constant and nonzero.

Use REAL spherical harmonics, so taking Im(c U_j) commutes with each real angular projection. The full seed shell eigenspace is finite angular: any degree l with l(l+1)>k^2*b^2 has no nonzero zero-Dirichlet radial solution on (a,b), by the exact radial energy identity. This is the old finite-angular tool, with ALL resonant degrees retained.

Inductively claim for 1<=j<N that both U_j and rho_{i,j} have finite angular support. Assume the claim for smaller positive indices. U0 is radial, so P_{i,j} has finite angular support: products of finitely many spherical harmonics have finite harmonic expansions, and radial differentiation preserves their finite support. Since c*q_i is real and rho_{i,j} real, equation (*) says w_j=Im(c U_j) has finite angular support in its two boundary values, regardless of the still-unknown angular support of rho_{i,j}.

For l above both that finite boundary support and the shell energy cutoff, the radial coefficient of w_j has zero values at a,b and cannot resonate. It is zero on (a,b); the radial ODE then makes it zero on all r>a. Hence w_j has finite angular support throughout r>a.

For j<N, U_j is outgoing. If a high-degree coefficient u_j,lm is outgoing, it has the form A_lm*h_l^(1)(kr). Since its real-harmonic w coefficient Im(c*A_lm*h_l^(1)(kr)) is zero for every r>a, independence of real j_l and y_l forces A_lm=0. Thus U_j itself has finite angular support. Returning to (*) and dividing by the nonzero constant q_i proves that rho_{i,j} has finite angular support. This closes the induction, beginning with P_{i,1}=0.

At order N, the same finite-polynomial argument for P_{i,N}, followed by the two-boundary energy/ODE step, proves that w_N=Im(c U_N) has finite angular support in the whole exterior r>a. Every surviving fixed-degree real Helmholtz radial function is O(1/r), whether incoming or outgoing. Hence w_N=O(1/r) uniformly at infinity.

But the ACTUAL derivative is U_N=beta*p_d+Hg+an outgoing scattered derivative. Smooth Hg and the outgoing term are O(1/r), so w_N=Im(c*beta*exp(i*k*x.d))+O(1/r), with nonzero constant oscillatory amplitude along an unbounded sequence. Contradiction.

## What must be checked independently

1. Exact parameter/spatial topology sufficient for the Nth physical shape derivative and its outgoing representation; do not bury that regularity assumption.
2. Boundary chain rule (*) and its use for the second reference sphere through common actual exterior equality.
3. Finite harmonic products and real-basis coefficient reasoning.
4. Complete shell energy cutoff with every resonance, not a false simple-eigenvalue premise.
5. Novelty boundary: the old finite-angular theorem is reused; the proposed new application is the finite-order actual incidence/real-wall path obstruction. Use the explicit >=8-dimensional seed in ROOT_HIGH_MULTIPLICITY_SEED_TEST.md so the result is not merely subsumed by the simple-shell exclusion.
6. No conclusion about the original static pair, no required path from an arbitrary pair, no claim that all smooth paths have a first nonzero derivative.

The original paired-normal static question remains open. This candidate does not justify ending the whole C088 stage; it is a precise mechanism test for the lead to compare with the other active directions.
