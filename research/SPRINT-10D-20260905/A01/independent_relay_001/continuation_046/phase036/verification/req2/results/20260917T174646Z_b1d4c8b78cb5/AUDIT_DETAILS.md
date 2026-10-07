# Sequential verification record

Run: 20260917T174646Z_b1d4c8b78cb5

The input is the Statement and complete markdown Proof supplied in the run message. These records follow that proof's textual order. The opening hypothesis extraction is also retained in the native memory channel.

## Dependency boundary and conventions

- The permitted foundations are ordinary smooth/Sobolev traces, Green identities, spherical harmonic completeness, Fredholm/Neumann inversion and local elliptic regularity. No previous verdict is a premise.
- L Phi=-delta and outgoing normalization e^(ikr)v^infinity/r fix the sign of normal jumps and the 4pi ball capacity coefficient.
- Bilinear identities, unlike the uniqueness identity, have no implicit conjugation.

Critical errors: none. Gaps: none.

## Lemma 1: exterior uniqueness and far-field expansion

- For real k, the volume integral in the sesquilinear Green identity is real; zero Dirichlet trace removes the obstacle flux, so the imaginary outer flux is zero.
- Sommerfeld outgoing expansion makes the outer imaginary flux k times the far-field L2 norm. k>0 forces zero far field.
- Projection outside an enclosing sphere gives outgoing h_l^(1) modes. Their nonzero far-field multipliers imply all coefficients vanish, using completeness.
- Connectedness of the physical exterior permits continuation from the exterior open region to every point. Interior analytic continuation follows the stated constant-coefficient Green representation argument.
- Green representation on a fixed enclosing surface supplies the differentiated far-field expansion independently of any interior obstacle resonance. Entire outgoing homogeneous fields vanish in the empty-obstacle case.

Critical errors: none. Gaps: none.

## Lemma 1: combined-potential Fredholm construction

- On a smooth surface the normal cancellation in the double-layer kernel makes K weakly singular of order at most 1/distance, as for S. Off-component kernels are smooth.
- Cutoff approximation and the O(cutoff) Schur bound prove L2 compactness, so (1/2)I+K-i eta S has Fredholm index zero.
- The stated jumps give v_minus=-mu when v_plus=0, and partial_nu v_minus=-i eta mu=i eta v_minus when the exterior normal derivative vanishes. The Robin sign is consistent.
- The real interior volume energy has imaginary boundary part eta times the squared trace norm; eta real and nonzero forces zero value and zero normal trace.
- Extension by zero plus local elliptic regularity and unique continuation proves zero on every solid component and hence mu=0; no interior Dirichlet nonresonance assumption is required.
- The smoothness bootstrap for the weakly smoothing boundary equation applies also to its homogeneous kernel elements, justifying the preceding classical interior energy argument starting from an L2 Fredholm formulation.
- Fredholm invertibility and smooth-data regularity give the required bounded response on each fixed local smooth norm.

Critical errors: none. Gaps: none.

## Lemma 1: Green kernel, reciprocity, and source trace

- The response to -Phi(.-y) produces zero Dirichlet trace and L_xG=-delta_y. Parameter derivatives of smooth separated boundary data are controlled by the bounded response, giving joint smoothness of H near any fixed exterior diagonal point.
- Bilinear Green's identity for distinct sources has vanishing obstacle terms, asymptotically vanishing outer terms, and oppositely signed point-source evaluations; thus G(x,y)=G(y,x). No conjugate symmetry is substituted.
- The fundamental solution single layer is continuous and has outward derivative jump -eta. The H contribution is smooth across Sigma and changes neither jump nor distributional source.
- Accordingly LZ=-eta delta_Sigma, Z=0 on every D boundary, and the layer is outgoing. Smooth densities have smooth one-sided derivatives.

Critical errors: none. Gaps: none.

## Lemma 1: analyticity and boundary continuation

- On an interior ball the Green representation kernels have no source singularity and obey local analytic derivative bounds, proving interior analyticity.
- Connected open subsets of Euclidean space permit chains of overlapping balls; vanishing on a nonempty open subset propagates throughout.
- Zero value and normal trace remove both potential boundary distributions upon extension by zero, allowing the homogeneous weak-solution regularity argument.

Critical errors: none. Gaps: none.

## Lemma 2: actual residual and exterior vanishing

- Compact containment and disjoint closed sets separate Sigma from A and C, so the actual U_D and f are smooth in a neighborhood of Sigma.
- Reciprocity converts the problem's G_D(x,c) definition to a single layer in the observation variable c with density conjugate(f).
- If Z^infinity=0, the outgoing expansion first gives zero outside an enclosing sphere. Z is homogeneous on the connected G_(O union C), so unique continuation gives zero on all of that domain.
- Every exterior side of Sigma has a local neighborhood in that domain, since C is separated. Thus both plus-side traces vanish on the whole Sigma.
- Continuity and partial_nu Z_plus-partial_nu Z_minus=-conjugate(f) give zero inside value and inside normal derivative +conjugate(f).

Critical errors: none. Gaps: none.

## Lemma 2: full bilinear identity on O minus closure(A)

- Omega=O\closure(A) is a bounded smooth domain, possibly disconnected, with boundary Sigma and the full A boundary; separation prevents boundary intersections.
- Both U_D and the interior restriction of Z solve homogeneous Helmholtz throughout Omega; k is identical.
- The bilinear Green identity is valid summed over all components, regardless of their connectivity.
- Both values vanish on every A boundary, so each inner term vanishes without any requirement on its normal derivative or on a discarded source.
- On Sigma, Z=0 and partial_nuO Z=conjugate(f), so the remaining boundary integral is exactly integral |f|^2=J.
- Thus nonradiation implies J=0. The contrapositive proves (A) only for this actual residual; it does not assert injectivity for arbitrary densities.

Critical errors: none. Gaps: none.

## Lemma 3: exact background-layer representation and scaling

- A fixed c outside closure(D union O) has positive distance from all old surfaces; choose epsilon below that separation.
- The full background kernel makes the correction outgoing and identically zero on the preexisting D boundary. The only new boundary equation is the exact trace -U_D on the finite-radius ball.
- With dS_y=epsilon^2 dS_eta and tau=epsilon sigma, the trace kernel is exactly epsilon G_D(c+epsilon xi,c+epsilon eta), and the off-ball correction equals epsilon integral G_D(x,c+epsilon eta)tau dS.
- The Newton layer eigenvalue 1/(2l+1) follows from radial r^l/r^(-l-1) solutions, continuity and derivative jump -Y_lm. It is bounded above and below by constants times the H1 spectral weight inverse.
- Hence T0 is an isomorphism L2(S2)->H1(S2) on all modes, with T0(1)=1.

Critical errors: none. Gaps: none.

## Lemma 3: operator bound (3) and exact inversion

- For q=|xi-eta|, subtracting the Newton singularity gives (exp(ik epsilon q)-1)/(4pi q)=ik epsilon/(4pi)+O(epsilon^2 q), uniformly for 0<=q<=2.
- The quotient extends continuously to q=0 and has q derivative O(epsilon^2); the weak tangential derivative of q is bounded almost everywhere. Thus the first weak tangential kernel derivative is O(epsilon^2).
- Joint smoothness of H_D gives epsilon H_D=O(epsilon), with xi derivative O(epsilon^2), for this fixed center.
- The kernels and their first tangential derivatives have finite product-space L2 bounds of order O(epsilon), yielding an L2->H1 bound by Cauchy-Schwarz without a mode cutoff.
- Composition with bounded T0^(-1) is I+O(epsilon) on L2, so the Neumann series solves the exact boundary equation for sufficiently small epsilon.
- The data have H1 remainder O(epsilon), including tangential derivatives. Therefore tau=-U_D(c)1+O(epsilon) in L2 and its mean is -4pi U_D(c)+O(epsilon).

Critical errors: none. Gaps: none.

## Lemma 3: physical reconstruction and expansion (5)-(6)

- The constructed correction has exactly the required old-boundary and new-ball traces, satisfies homogeneous Helmholtz on the new exterior and is outgoing.
- A separated small closed ball preserves the connected exterior by local shell detours. Exterior uniqueness therefore identifies the layer solution with the actual original-plane solution.
- For x on Sigma, source differentiation of G_D(x,y) in a fixed neighborhood of c is bounded in any specified C^m_x norm. Taylor expansion is uniform in eta.
- Multiplication of the external epsilon factor by the L2 mean estimate and the O(epsilon) kernel/density remainders gives -4pi epsilon U_D(c)G_D(x,c)+O(epsilon^2) in each fixed C^m(Sigma).
- Squaring the trace gives the bilinear first variation -8pi epsilon Re[U_D(c) integral G_D(x,c)conjugate(f(x))dS], exactly the stated Z with no extra conjugation.
- The quadratic correction has size O(epsilon^2). Bounds depend on fixed c,D,Sigma,k,m and are not used uniformly over remote centers.

Critical errors: none. Gaps: none.

## Lemma 4: nonzero direction and both phase signs

- By (A), Z^infinity is a nonzero continuous function. Its nonzero set is open and cannot consist solely of -d, so choose theta!=-d with a=Z^infinity(theta)!=0.
- Because k>0 and d,theta are unit vectors with theta!=-d, omega=k(1+d dot theta)>0.
- Multiplying the original coefficient-one plane plus O(r^-1) scattering by e^(ikr)a/r+O(r^-2) gives the displayed leading term and O(r^-2). The scattered-field product is included in that remainder.
- Writing a=|a|exp(i beta), the two explicit radius sequences align the leading real term to +|a|/r and -|a|/r. The nonzero leading term dominates the O(r^-2) remainder eventually.
- At each fixed selected center the nonzero linear coefficient in epsilon dominates its fixed O(epsilon^2) remainder for every sufficiently small positive epsilon. No uniform threshold across the radius sequence is needed.

Critical errors: none. Gaps: none.

## Lemma 4: geometric admissibility after adding remote balls

- Centers beyond an enclosing sphere and sufficiently small radii give positive separation from both original obstacles and Sigma.
- Adding one disjoint smooth ball preserves boundedness, openness, one-sided smoothness and a finite component count.
- A slightly larger concentric free shell exists around the new closed ball; any exterior path crossing the ball can be rerouted through that shell. This preserves connectedness for both D and O union C.
- The added ball belongs to the common background C, keeps its closure disjoint from O and leaves A compactly contained in O. The incident wave is unchanged.

Critical errors: none. Gaps: none.

## Main physical application: actual zero residual and far fields

- Nonnegative continuous |f|^2 with zero surface integral is zero everywhere on Sigma.
- Since A is contained in O, G_(O union C) is contained in G_D. Restricting U_D gives the same incident plane and same outgoing scattered field, with zero traces on all O and C boundaries.
- Exterior uniqueness identifies this restricted field with U_(O union C); their full scattered far fields coincide.
- The collar between compactly contained A and the nonempty bounded O has nonempty open portion, so A union C differs from O union C.
- If the common scattered far field were zero, outgoing uniqueness would give total field p on G_(O union C), contradicting its zero trace on the nonempty outer obstacle since |p|=1.

Critical errors: none. Gaps: none.

## Main physical application: attained minimum and limitations

- For fixed A,O in a class closed under separated remote balls, a positive attained minimum contradicts the actual strict descent in (C).
- Therefore every attained global minimum has J=0, and the previous restriction argument applies only at that actually attained configuration.
- This argument does not show existence of a minimizer, infimum zero, convergence, admissibility of a limit, or an original unrestricted counterpair. The proof and statement both explicitly preserve these boundaries.

Critical errors: none. Gaps: none.

## Exact physical countercheck: empty A,C and spherical O

- When D is empty, U_D=p and J=area(Sigma)=4pi b^2.
- The free far-field kernel is exp(-ik theta dot x)/(4pi); multiplying by conjugate(p) produces theta+d, not theta-d.
- The polar integration gives b^2 sin(kb|theta+d|)/(kb|theta+d|), with continuous value b^2 at theta=-d.
- Continuity gives nonzero nearby directions with positive omega; this checks the descent sign and normalization but makes no same-far-field pair claim.

Critical errors: none. Gaps: none.

## Primary literature paragraph: logical dependency boundary

- The one named paper is background for the leading capacity formula, not an invoked premise for the fixed-background estimate, nonradiating-residual contradiction or endpoint claim.
- The supplied proof independently derives its required estimate and explicitly excludes extrapolating the citation to arbitrary backgrounds or counterpairs.
- Claims about prior download logs and tool records are provenance statements, not mathematical premises. This audit will obtain its own primary-source evidence; reference checking is recorded separately.

Critical errors: none. Gaps: none.

## Additional endpoint (E): spherical coefficients and exact finite angular support

- The shell a<|x-o|<b lies entirely in the physical exterior because C is outside closure(O). The two zero traces are obtained from sound-softness at a and the hypothesized J=0 at b.
- Smoothness permits spherical harmonic projection of Helmholtz, yielding -(r^2u')'+l(l+1)u=k^2r^2u with both endpoint values zero.
- Integration against conjugate(u) removes both endpoint terms and gives the nonnegative energy identity stated in (E1).
- For l(l+1)>k^2b^2, that identity forces integral |u|^2=0 and hence u identically zero. Only finitely many degrees and finitely many m survive.
- Completeness gives equality with the finite angular sum in L2 on each sphere, and smoothness upgrades it to pointwise equality. No numerical angular truncation is used.

Critical errors: none. Gaps: none.

## Additional endpoint (E): radial generator and global continuation

- For each l the initial constraint u(a)=0 leaves a one-dimensional radial solution space. The displayed phi_l satisfies that constraint.
- The Wronskian gives phi_l'(a)=k[j_l'(ka)y_l(ka)-y_l'(ka)j_l(ka)]=-1/(k a^2), nonzero since k,a>0.
- Thus each surviving coefficient is a constant multiple of phi_l, even if the annulus is resonant. No assertion of annular nonresonance is needed.
- The finite expression V solves homogeneous Helmholtz on R3\{o}. Since o lies inside A, V is smooth on the entire physical exterior G_(A union C).
- U-V vanishes on the open shell and solves homogeneous Helmholtz on that connected exterior. Unique continuation therefore gives U=V throughout it, retaining the actual C response rather than deleting it.

Critical errors: none. Gaps: none.

## Additional endpoint (E): contradiction at infinity and equivalence of endpoints

- For each of finitely many fixed l, j_l(kr),y_l(kr)=O(r^-1), and every surviving spherical harmonic is bounded. Thus V=O(r^-1) uniformly in direction.
- The shift o changes neither the decay order nor the contradiction: U=p+s_D with |p|=1 and s_D=O(|x|^-1) cannot equal such a V.
- Consequently J=0 is impossible, and J is strictly positive for every admissible C in this concentric geometry.
- Equal full far fields imply equality of total fields first near infinity and then on connected G_(O union C). Smoothness of U across the outer sphere gives its forbidden zero trace.
- Conversely zero outer trace would imply equality by the restriction/uniqueness argument. Thus the excluded zero is exactly the same-plane same-full-far-field endpoint.
- Combining strict positivity with already verified (C) excludes an attained global minimum in the stated ball-closed finite-background class, while making no claim about the value of its infimum or arbitrary original pairs.

Critical errors: none. Gaps: none.

## Final hypothesis and scope audit

- k>0 is used in flux uniqueness, positive phase frequency, radial functions and Wronskian. Unit d ensures |p|=1 and strict omega>0 away from -d.
- Smoothness and separation justify layer kernels, traces, compactness, parameter derivatives and the actual smooth residual.
- Connectedness of G_D is used for physical uniqueness and endpoint continuation; connectedness of G_Dplus is used to reach every exterior side of Sigma and to compare far fields globally.
- Nonempty O ensures distinct obstacles and a genuine outer wall. No connectedness of Omega or of any individual boundary is silently imposed.
- Empty A,C cases fit the construction. The common background is retained in the Green kernel, all boundary identities and the unique-continuation domains.
- All conclusions are exactly scoped to (A)-(E). No original unrestricted uniqueness theorem, original counterpair, attainment or infimum-zero conclusion is promoted.

Critical errors: none. Gaps: none.

## Independent scoped reviews

- endpoint_audit: Independently verified all-mode energy truncation, phi_l'(a)=-1/(k a^2), global continuation on the entire connected exterior, infinity contradiction, far-field equivalence and conditional nonattainment. No errors or gaps. Entire open-complement connectedness is essential and is explicitly defined in the supplied proof; no additional hypothesis is required.
- layer_audit: Independently verified combined-field signs and Fredholm argument, regularity, background Green kernel, exact sphere scaling, L2->H1 perturbation, all-mode inversion, capacity coefficient and physical identification. No errors or gaps. An initial question about layer-density regularity was resolved by the exact supplied sentence specifying a smooth density and by smoothness of conjugate(f). This was not a defect in the proof.

## Reference check

Primary source: [Ramm, arXiv:math-ph/0011034v1](https://arxiv.org/pdf/math-ph/0011034). The native theorem query returned no matching paper; built-in web fallback supplied the version-1 primary text. Equations (3) and (14)-(15) have the stated normalization and leading capacity term. This supports the background attribution. The proof supplies its own fixed-background operator estimate.

Optional PDF screenshot retrieval failed. The mathematical reference check used the successfully returned primary PDF text; no inference of falsity or nonexistent reference was made from retrieval failures.

