# Conditional terminal return through actual finite tori

This is a conditional mathematical mechanism, not an original counterexample. It makes the single missing input exact. The compact-feedback idea was proposed by the lead; A2 supplies the following direct finite-dimensional degree closure and physical estimates. No historical inverse is silently strengthened.

## 1. The one carrying input that is still required

Let lambda=(u,chi) range over the compact annulus A=[u_-,u_+] x (R/2pi Z), identified with a planar annulus. Fix a small positive t. Let q_lambda be the historical entire axisymmetric auxiliary target family, for example (1-t)q0(u,chi)+t p. Let Q1(lambda),Q2(lambda) be the two entire regular-mode control fields, with REAL control coefficients c1,c2. The fields themselves may be complex and depend continuously and periodically on lambda. They belong to a common fixed finite span of regular modes and have uniformly bounded coefficients on the compact parameter annulus. Below cQ denotes c1 Q1(lambda)+c2 Q2(lambda).

Required input SECTION: there is a real Banach space X of axisymmetric complex-valued Helmholtz fields regular on a sufficiently large local complex neighborhood, a rho0>0, and a continuous map

 (v,lambda) -> (D_a(v,lambda),D_b(v,lambda),w(v,lambda),c(v,lambda)),
 ||v||_X<=rho0, c=(c1,c2) in R^2,

with these EXACT properties:

1. The two central materials are real smooth, bounded, distinct and uniformly nested/separated near the historical two balls, each with connected exterior.
2. w is a genuine free-space outgoing Helmholtz field on the full exterior of D_a. Its trace and normal derivative on one fixed enclosing sphere are uniformly bounded and continuous in (v,lambda).
3. The field q_lambda+v+c1 Q1+c2 Q2+w vanishes on BOTH whole central walls.
4. The central map is defined for all local analytic v in this neighborhood, not only along the previously proved affine incidence path. The local fields need only extend through the containing ball; v is not required to be globally entire. The outgoing w is defined by its actual Dirichlet data on D_a.
5. The two boundary loops c(0,u_-,chi) and c(0,u_+,chi) avoid zero and have different winding numbers. In the historical small-t setting the claimed loops are perturbations of t C(u_+/-)(cos chi,sin chi), with opposite determinant signs, giving winding difference plus or minus two.

Uniform continuity near the compact set v=0 gives a smaller rho>0 and a positive margin such that c(v,lambda) is uniformly close to c(0,lambda) on the TWO boundary circles for ||v||<=rho. More precisely the straight-line homotopy between them avoids zero there. Continuity plus compactness of the base family also gives the uniform outgoing Cauchy bound after reducing rho. These requirements are substantive: a theorem only about the old affine q_lambda does NOT imply SECTION.

### A concrete analytic Banach space with actual finite-rank projections

The space X can be specified without an abstract approximation-property assumption. Put

 psi_l(x)=(2l+1)!! k^(-l) j_l(k r) P_l(x_3/r), r^2=x_1^2+x_2^2+x_3^2,
 X_L={v=sum_(l>=0) a_l psi_l : ||v||_L=sum |a_l| L^l<infinity},

viewed as a REAL Banach space of complex coefficient sequences. The psi_l are entire. Indeed r^l P_l(x_3/r) is the solid zonal harmonic H_l(x), and the regular Bessel series writes psi_l as H_l times an entire series in r^2. The polynomial identity

 H_l(x)=(1/(2pi)) integral_0^(2pi) [x_3+i(x_1 cos(phi)+x_2 sin(phi))]^l dphi

gives |H_l(x)|<=(sqrt(2)||x||_2)^l for complex x. The Bessel series gives the additional factor at most exp(k^2||x||_2^2/6). Thus X_L controls the holomorphic sup norm, and all slightly smaller compact derivative norms, on every complex ball of radius less than L/sqrt(2). Choose L so this contains the entire central compact required by SECTION with positive room.

Conversely, a regular axisymmetric Helmholtz field bounded by M on a sufficiently larger complex ball has bounded X_(2L) norm. To see this with all modes, choose a real r0 in (4L,5L) such that j_l(k r0)!=0 for every l. Such a choice exists: for all sufficiently large l the regular series is positive with ratio to (k r0)^l/(2l+1)!! bounded below by 1/2, uniformly on that interval; only finitely many remaining orders have zeros there, and each has finitely many. On the real sphere r0 the Legendre coefficient of the field is bounded by (2l+1)M. Dividing by the radial factor of psi_l gives, for large l,

 |a_l|<=2(2l+1)M r0^(-l).

The finitely many low orders are bounded with a fixed constant because the chosen radial factors are nonzero. Therefore ||v||_(2L)<=C_L M. The regular expansion itself follows by separating the radial ODE of each spherical harmonic and excluding its singular solution at the origin. Its resulting series converges on the smaller complex ball by the just-proved majorants.

It follows that the coefficient truncations P_N are actual norm-one projections on X_L and

 ||(I-P_N)v||_L <= 2^(-(N+1)) ||v||_(2L).

The inclusion X_(2L)->X_L is compact. All finite-projection passages below are consequently justified by explicit complete-series tails. These are proof approximations, not altered physical fields at the endpoint.

## 2. Actual torus feedback estimate

Use the tori C_lambda of TORUS_LOCAL_REALIZATION.md to synthesize U_(C_lambda)[p] close to q_lambda in X, uniformly and periodically in lambda. The construction uses the original coefficient-one p. Take the tori sufficiently far away that

 ||U_C[p]-q_lambda||_X<rho/4.

For a central outgoing w with bounded Cauchy data on an enclosing sphere S_L, Green representation gives its remote values as a sum of integrals of Phi_3 and its source-normal derivative against those data. At any remote torus both kernels are O(1/R). Thus

 ||w|boundary C||_X_torus <= C M/R,

where M is its uniform fixed-sphere Cauchy bound. The same estimate holds for c1 Q1+c2 Q2 when c is bounded, since fixed regular spherical modes decay as O(1/r) on real remote spheres.

Let S_C[f] mean the actual outgoing sound-soft correction having trace -f on the whole torus collection. Its definition only requires f to solve Helmholtz near those tori; f may have central singularities inside D_a. The actual torus combined-field inverse gives densities O((M+|c|)/R). Evaluating the resulting fields on ANY fixed larger complex local compact gives

 ||S_C[w+cQ]||_larger <= C_larger (M+|c|)/R.                 (2.1)

This is uniform over the SECTION family, includes every torus interaction, and is linear in the remote load. It does not require a Lipschitz bound on the nonlinear central section.

Choose the larger compact to contain a neighborhood of the one defining X. The output of S_C is holomorphic there; Cauchy estimates and compact analytic restriction make this feedback relatively compact in X. The explicit finite Bessel-mode and local power-series approximations provide finite-rank approximations on its compact range. The geometry family C_lambda is continuous and periodic by the four-phasor construction. Its physical inverse is norm-continuous, so the feedback is continuous as well.

In the concrete space above, evaluate the actual separated torus kernels on the complex ball of radius 6L. The preceding coefficient estimate turns (2.1) into ||S_C[w+cQ]||_(2L)<=C(M+|c|)/R. The illumination quadrature can also be calibrated on this same larger ball, so its error is small in X_(2L), not merely pointwise near one wall. Hence T below has a uniformly bounded X_(2L) image.

Parameter continuity is a genuine operator statement. On each fixed meridian circle, remove a diagonal strip of width epsilon. The remaining same-torus and all cross-torus kernels depend uniformly continuously on the finitely many real radii. The removed diagonal kernels have absolute integrals uniformly bounded by C epsilon(1+|log epsilon|), including the differentiated source-area term. Splitting this way proves C->C norm continuity of every combined-field block. The resolvent identity and its uniform inverse bound give norm continuity of A_R^(-1). On the larger local complex ball the separated kernels and their parameter changes are uniformly continuous, so the output is continuous in its holomorphic sup norm and hence in X_(2L). A central outgoing w is continuous on the remote tori because its fixed-sphere Cauchy data are continuous and its exact Green representation is bounded there. This proves continuity of the complete T, with every true torus interaction retained.

For the controls Q1(lambda),Q2(lambda), the required real-infinity decay follows directly from the finite-order spherical Bessel recurrence starting with j0=sin(kr)/(kr): each fixed j_l is a finite sum of sin(kr) and cos(kr) times inverse powers of kr, with leading size O(1/r). Fixed Legendre factors are bounded on the real sphere. Every linear combination in the common finite span is therefore O(1/R), uniformly over lambda because its coefficients are bounded. No such decay is claimed for an arbitrary local v; it is the outgoing w(v,lambda), not v itself, that illuminates the tori in the feedback.

## 3. Coupled compact equation without a fixedpoint selection

Define

 T(v,lambda)=U_(C_lambda)[p]-q_lambda+S_(C_lambda)[w(v,lambda)+c(v,lambda)Q].

Taking the finite torus distances sufficiently large in (2.1) gives ||T||<=rho/2 on the full product of the closed rho-ball and A. The map is continuous and compact in X. No value of c has been set to zero yet.

We seek the simultaneous equations

 v=T(v,lambda),  c(v,lambda)=0.                             (3.1)

Here is a direct proof from ordinary finite-dimensional Brouwer degree. Choose increasing finite-dimensional subspaces X_N and bounded finite-rank maps P_N:X->X_N such that P_N tends to the identity uniformly on the compact closure of the image of T. In an analytic regular Helmholtz space one may take complete regular spherical partial sums, using the larger analytic neighborhood in section 2 to justify uniform convergence. These are used only inside the existence proof; no finite-mode equality is the endpoint.

For all large N, ||P_N T||<=3rho/4. Consider

 F_N(v,lambda)=(v-P_N T(v,lambda), c(v,lambda))

on the product B_rho(X_N) x interior(A). On the v-boundary the first component is nonzero. On the annular boundary c(v,lambda) and the straight-line homotopy to c(0,lambda) are nonzero. Therefore F_N is homotopic, without zeros on the whole product boundary, to

 (v,lambda) -> (v,c(0,lambda)).

The Brouwer degree of the latter is the degree of c(0,.) on the annulus: the winding on the outer boundary minus that on the inner boundary. It is nonzero by SECTION. Thus there is (v_N,lambda_N) with F_N=0.

Because v_N=P_N T(v_N,lambda_N), uniform approximation to the compact image of T makes {v_N} precompact in X. The annulus is compact. Take a convergent subsequence; continuity and the uniform projection error give a genuine full solution (v,lambda) of (3.1). No continuity in lambda of any separately chosen feedback fixedpoint is needed, and no scalar compatibility row has been discarded.

The only topological input is the usual finite-dimensional Brouwer degree: homotopy invariance under boundary avoidance, the product with identity, nonzero degree implies a zero, and equality of planar degree with the boundary winding difference. Native search returned Mawhin continuation results with related finite-dimensional degree hypotheses; they are not imported. The proof above uses no external compact-operator degree theorem.

## 4. Exact physical original-plane endpoint at a finite radius

At the solution of (3.1), put c=0, g=q_lambda+v, and w=w(v,lambda). The fixedpoint identity says, as local analytic fields,

 g=U_C[p]+S_C[w]=p+S_C[p+w].

SECTION gives g+w=0 on both whole central walls. Consequently the actual globally defined field

 U=p+w+S_C[p+w]

vanishes there. It also vanishes on every whole torus wall, by the defining Dirichlet trace of S_C. Its scattered part s=w+S_C[p+w] is outgoing, smooth on the full exterior of D_a union C, and has no source in that exterior. The same s restricted to the exterior of D_b union C is the other physical scattered field.

Both obstacles are finite unions of smooth one-sided bounded materials; the tori are far away and disjoint, and the central walls remain distinct and nested. Their own exteriors are connected by the meridian path argument. The two total fields have the ORIGINAL fixed coefficient-one plane p, not a residual Herglotz incidence. Their full complex far fields coincide because their scattered fields are the same function on their common unbounded exterior. The obstacles are distinct because their central components remain separated while their torus components coincide. None of these conclusions is an infinite-distance or zero-tube-radius endpoint: after all smallness inequalities are imposed, one sufficiently large FINITE radius parameter is selected once.

Thus SECTION, together with the author torus estimates, would imply a legal original counterpair. Without SECTION this file proves only the conditional implication. The old complete nonlinear proof must establish its general-input version with actual norms, full tail, real controls and continuous physical output. That remains the first unproved original-target arrow; this conditional theorem is not marked PROVED as an answer to the original problem.
