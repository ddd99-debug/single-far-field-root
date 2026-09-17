# Independent Appendix F audit

Run: `20260917T214214Z_25017aebc1fc`  
Role: independent mathematical helper; `RH_MODE=AUDIT_RH`  
History visibility: supplied statement/proof and local verification contract/required sequential skill only. No historical verdict or author-side result was used.  
Model policy: inherited `gpt-6-astra` / `ultra`, confirmed by the parent from the local configuration.  
Scope: Appendix F and the specific outgoing-inverse, regularity, and analytic-dependence consequences used in the main proof. This is not the final verification report and makes no promotion of the original uniqueness target.

## Hypotheses and dependencies

The obstacle is bounded, smooth, with connected exterior; the frequency k is real and positive. The enclosing sphere has positive separation from the entire obstacle. All estimates are for one fixed obstacle and fixed enclosing sphere; no uniformity over moving geometries is required. Basic spherical harmonic completeness, Green identities, Sobolev trace construction, and Fourier compactness are the standard tools being reconstructed or used here. The full exterior inverse is not assumed as a premise.

## Ordered checks

1. **Appendix F, first paragraph: trace and compactness.** A finite family of smooth charts and reflection extensions gives a bounded H1 extension to a fixed cube. Fourier truncation bounds the high-frequency L2 tail by a constant times M^-2 times the squared H1 norm. This proves the asserted compact embedding. The stated local trace construction has the correct H1 to H^(1/2) regularity. Smoothness and boundedness supply the finite charts and fixed constants. Pass.

2. **Reference form and connectedness of X.** The outer trace term is an equivalent H^(1/2) norm squared, up to fixed radius-dependent constants. It is bounded by the H1 norm squared. For the reverse bound, a sequence of unit H1 norm with reference form tending to zero has a strongly convergent L2 subsequence and gradients tending to zero. Its limit is constant on the connected set X, and the H1 convergence then forces its outer trace to be zero; the constant is zero, contradicting unit norm. Connectedness follows by replacing each exterior excursion of a path by a path in an obstacle-free spherical collar. This uses connectedness of the whole exterior and positive sphere-obstacle separation. Pass.

3. **Finite formula for h_l.** Substitution of h_l(z)=exp(iz) times a finite Laurent polynomial into the radial ODE gives the displayed coefficients and leading coefficient (-i)^(l+1). The formula gives h_0=-i exp(iz)/z and h_1=-exp(iz)(z+i)/z^2, with the correct outgoing normalization. Reversing the coefficient index gives exactly the displayed B_l product formula. Pass.

4. **Uniform large-l bounds for B_l.** Each factor is 1-h/(2l-h), lies in [0,1], and the product differs from 1 by at most the sum h/(2l-h), bounded by m(m-1)/(2l) when m<=l. The omitted tail m>l has coefficient discrepancy 1<=m^2/l for l>=1. Summing against M^m/m! gives O_M(1/l), uniformly on the complex disk. Cauchy estimates on a larger disk give all fixed derivative bounds. Since exp(-iz) is bounded away from zero on a fixed compact disk, the quotient B_l'/B_l=-i+O_M(1/l) is valid for sufficiently large l. The separately defined l=0 case causes no issue. Pass.

5. **No positive-real zeros and the Wronskian.** For j_l=Re h_l and y_l=Im h_l on the positive real axis, the radial ODE implies that z^2(j_l y_l'-j_l' y_l) is constant. The outgoing leading term at infinity fixes the constant to 1; the l=0 formula gives the same normalization. Hence j_l and y_l cannot vanish together. The proof's alternate reference to a positive-amplitude identity in a missing section 5 is unnecessary: its Wronskian argument independently proves the needed assertion. This dangling optional cross-reference is editorial, not a carrying gap. Pass.

6. **DtN definition, analyticity, and compactness.** Differentiating the factored h_l formula gives T_lambda,l=-(l+1)/R+lambda[i+B_l'/B_l], exactly as stated. Finitely many low h_l(lambda R) denominators stay nonzero on a neighborhood of the fixed real k. The B_l estimate provides a common neighborhood and estimates for every remaining l. Thus the entries are analytic and uniformly O(l+1), giving the bounded H^(1/2) to H^(-1/2) operator. The difference from the static diagonal -(l+1)/R is O(1/l); its tail operator norm is O(1/l^2), because the quotient of the two Sobolev weights contributes another inverse power of l. Uniform tails also justify analytic operator dependence. Pass.

7. **Variational compact perturbation.** The volume mass term is compact from V to its dual through compact V to L2 embedding. The boundary perturbation is compact by the preceding DtN estimate and the bounded trace map. Identifying the dual through the coercive reference form therefore produces I plus a compact operator. The stated closed-range and finite-rank approximation argument gives Fredholm index zero. No interior-obstacle spectral exclusion is introduced or needed. Pass.

8. **Construction of the exterior continuation.** For any H^(1/2) outer trace, the radial ratios h_l(kr)/h_l(kR) and the B_l estimates give convergence, with all fixed derivatives, on every compact annulus r>R. The normal derivative is T_k times the trace. The inner variational solution and this continuation therefore glue as a weak Helmholtz solution across the sphere. The claim that this continuation is genuinely outgoing can also be checked independently from the proof's suggested sphere representation: on a larger sphere its two traces are smooth; insert them into the outgoing free-kernel representation. Mode by mode, the coefficient is unchanged because ik r0^2 k(h_l j_l'-j_l h_l')=1. Thus the representation equals the constructed series outside that sphere and supplies the Sommerfeld condition and uniform radial asymptotics. This avoids assuming that local annular convergence alone proves radiation at infinity. Pass.

9. **Real-frequency kernel is zero.** The identity Im(h_l'/h_l)=(j_l y_l'-j_l' y_l)/|h_l|^2 gives Im T_k,l=1/(k R^2 |h_l(kR)|^2)>0. The imaginary part of the variational identity therefore annihilates every trace coefficient. The continuation vanishes outside the sphere, and matched normal traces permit continuation into the inner annulus. Unique continuation is justified by the harmonic extension exp(kt)v(x) in one extra real variable: its full Laplacian is exp(kt)(Delta_x v+k^2v)=0, and harmonic functions are analytic. Connectedness then gives zero throughout. Pass.

10. **Invertibility and parameter analyticity.** The real-k kernel calculation and index zero give a bounded inverse. The displayed Neumann-series argument is local at this fixed inverse and proves analytic dependence for complex lambda close to k. It does not assert a uniform resolvent estimate for moving obstacles or all frequencies. Pass.

11. **Total incident-field equation.** For an entire incident Helmholtz solution p_lambda (in the main proof, the coefficient-one plane wave), the right side <partial_r p_lambda-T_lambda p_lambda,gamma w> is the correct outer boundary forcing. The resulting U_lambda has zero inner Dirichlet trace and U_lambda-p_lambda satisfies the outgoing DtN condition. Nonhomogeneous smooth inner data are covered by the collar lift described in the main proof: its forcing is compactly supported and the same bounded variational inverse applies. Pass.

12. **Local smoothness and analytic dependence.** Tangential difference quotients and the equation recover successive Sobolev orders in a fixed flattened chart with homogeneous inner Dirichlet trace. Interior estimates give the analogous local statement. Applying these fixed estimates to the parameter equations, or to the analytic H1 Cauchy formula, upgrades analytic dependence to all fixed local smooth norms. Smooth boundary, fixed geometry, and fixed compact parameter neighborhoods are exactly the assumptions needed. Pass.

13. **Full far field and Rellich.** The asymptotic h_l(kr)=(-i)^(l+1)exp(ikr)/(kr)+lower powers shows that the far-field coefficient is the trace coefficient times (-i)^(l+1)/(k h_l(kR)). The reciprocal denominator decays factorially with l, uniformly on a complex neighborhood of k, so all fixed angular derivatives converge absolutely. Uniform radial asymptotics can be obtained from the actual sphere representation in check 8; Taylor expansion of its free kernel keeps a controlled remainder and avoids an unjustified infinite exchange of asymptotic expansions. A zero full far field then annihilates every spherical coefficient, after which connected-domain unique continuation applies. Pass.

14. **Angular analyticity used before Appendix F.** The inverse for the scattered boundary problem is bounded and independent of the incident direction. The boundary data exp(ik alpha dot z) are entire in the ambient complex alpha parameters on fixed compact z sets, so their images under the inverse are analytic in the same local smooth norms. Restriction to sphere charts proves the stated real analyticity on S2 and analytic dependence of the far field. The total incident field need only solve Helmholtz on the sphere (or its complex quadric); extending the boundary data to ambient alpha for the analyticity argument creates no extra physical assumption. Pass.

## Findings

Critical errors: none detected in this assigned dependency block.  
Mathematical gaps: none detected in this assigned dependency block.  
First unsupported implication within the assigned block: none identified.

The outgoing-series justification is compressed in the submitted text but is supplied by its explicit alternative of Green representation on a larger sphere; check 8 records the coefficient identity needed to reconstruct that step. The missing optional section-5 cross-reference does not support any necessary inference.

## Reproducibility

Reproduce the audit by reading Appendix F in order and checking the radial ODE, the product estimate, the Sobolev-weight quotient, and the Wronskian sign as recorded above. No floating-point computation, model consensus, formalization, historical verdict, or external uniqueness theorem is used as a mathematical certificate. This helper made no change to canonical state, branches, runtime, or the final verification JSON.
