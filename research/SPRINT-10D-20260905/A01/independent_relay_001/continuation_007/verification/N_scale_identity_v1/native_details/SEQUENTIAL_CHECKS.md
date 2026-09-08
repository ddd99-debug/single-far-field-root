# Sequential verification record

Run: 20260908T195431Z_6901062942b8

This record follows the submitted markdown order. It contains 56 manually reconstructed hypothesis and deduction checks. The mathematical proof was not parsed or verified by utility code; this file formats the persisted human-readable audit records.

## Statement and Scope and conventions

Critical errors: 0. Gaps: 0.

### H01: k>0 is real and d is a real unit vector.

Needed for physical outgoing uniqueness, conjugate(U) solving the same real-k Helmholtz equation, the forward evaluation a(d), and positive constants.

### H02: D_j are bounded one-sided C-infinity open sets with compact closure; G_j=R^3\closure(D_j) is connected.

One-sided smoothness gives compact embedded boundary manifolds, classical traces, elliptic boundary regularity and regular openness. A compact smooth manifold has finitely many components: connected coordinate neighborhoods form an open cover and a finite subcover meets only finitely many components. Distinct boundary components are compact and disjoint, hence separated; distinct OBSTACLES need not be separated. Exterior connectedness is used by uniqueness and nested positivity.

### H03: Incident wave is exactly exp(ik x dot d) with coefficient one and Dirichlet trace zero on the entire boundary; scattered fields outgoing.

Same incident wave makes U_1-U_2 equal to the difference of scattered waves and cancels incident frequency derivatives. Full zero Dirichlet data makes both traces zero after differentiation. The exact coefficient determines the 4pi term in the pairing.

### H04: Far-field normalization exp(ikr)F/r and usual area measure on S^2.

Fixes both the 4pi forward evaluation and -2ik scattered-pairing coefficient. Alternative normalizations are not used for the displayed identities.

### H05: F_1=F_2 at the given k, all observation directions.

Sufficient for exterior Rellich equality at this one k, and consequently for the cancellation of differentiated layer kernels. No equality at nearby frequencies or derivative data is assumed.

### H06: Proper inclusion D_1 subsetneq D_2 is required only for positivity and quantitative positive lower bounds.

All identities preceding positivity allow nonnested obstacles and allow Q=0 or either sign.

### H07: All c in R^3 are fixed centers; t>0 and fixed original k,d.

The affine scaling calculation must preserve the incident coefficient for every t, and only the FIRST derivative is asserted independent of c. Small h is further restricted to 1+h>0 or k+h>0 as appropriate.

### H08: Target is the separately scoped conditional theorem, not unrestricted fixed-plane uniqueness.

The proof explicitly leaves exclusion/construction of an isolated scale-transverse coincidence outside its conclusion; that is not an unproved premise of this scoped theorem.

## lem:physical-analyticity

Critical errors: 0. Gaps: 0.

### P01: C^{0,alpha} compactness of V_q and K_q.

The smooth surface has finitely many components. The surface normal cancellation makes the double-layer boundary kernel order at most distance^{-1}, as is the single-layer kernel. Their weakly singular mapping gains positive Holder regularity; localization and compact embeddings give compactness. Off-component kernels are smooth. No uniform separation between D_1 and D_2 is involved.

### P02: Displayed trace identities with outward obstacle normals.

Plus denotes the exterior side. Double-layer exterior minus interior trace is +mu, and single-layer exterior minus interior normal derivative is -mu. Normal derivatives of D agree weakly. The representation uses Phi satisfying (Delta+q^2)Phi=-delta, consistently with these signs.

### P03: A_q0 is Fredholm index zero.

A_q0=(1/2)I+compact on the same Banach space; multiplication by 2 is invertible, so the compact-perturbation Fredholm theorem applies.

### P04: The null-density potential is regular enough for uniqueness and Green.

From A_q0 mu=0 one has mu=-2(K_q0-i eta V_q0)mu. The smoothing already established bootstraps the null-density to smoothness on smooth Gamma. This validates classical traces/energy identities; the initially weak interpretation causes no missing regularity assumption.

### P05: Exterior Dirichlet uniqueness for the null potential.

It is outgoing for real positive q0, solves the homogeneous equation in connected G_D and has zero total trace. Finite-domain Green imaginary part gives q0 times the L2 norm of its far field equal to zero. Every outgoing spherical-harmonic radial mode has a nonzero leading coefficient, so all mode coefficients vanish; analyticity extends zero over G_D. The representation at a large sphere supplies uniform field and radial expansions independently of combined-field invertibility.

### P06: Interior impedance condition.

gamma+ w=0 and gamma+ w-gamma- w=mu give v=-mu. The derivative jump of w is i eta mu, so partial_nu v=-i eta mu=i eta v. These are the signs required by the displayed Green formula.

### P07: Interior uniqueness without Dirichlet spectral exclusion.

For real q0, integral_D(|grad v|^2-q0^2|v|^2)=integral_Gamma conjugate(v) partial_nu v=i eta integral_Gamma|v|^2. Its imaginary part gives zero boundary trace; impedance gives zero normal trace. The zero extension is a distributional Helmholtz solution across a boundary patch because both traces vanish, hence smooth/analytic. Each connected interior component has a boundary patch; continuation gives v=0 there. Thus mu=0, even at interior Dirichlet eigenvalues.

### P08: Helmholtz unique continuation used above.

For real q0, Delta_{x,t}(exp(q0 t)w(x))=exp(q0 t)(Delta_x w+q0^2 w)=0. Harmonic analyticity, applied to real and imaginary parts, yields local real analyticity and continuation on each connected domain. No obstacle analyticity assumption is used.

### P09: Norm analytic inverse and density.

Compact Gamma bounds |x-y|. The exponential expansion converges locally in complex q with the kernel estimates needed for the fixed Holder norm; frequency differentiation does not worsen the diagonal singularity. A_q0 invertible and the Neumann series near q0 give analytic A_q^{-1}; the trace of exp(iq y dot d) is analytic. Thus mu(q)=-A_q^{-1}p_q is analytic.

### P10: Identification with the physical field.

The combined-field potential solves Helmholtz off Gamma and has exterior trace -p_q. For real q near q0 it is outgoing, so exterior uniqueness identifies it with the physical scattered wave. No claim of physical uniqueness at arbitrary complex frequency is needed.

### P11: Analytic boundary regularity and differentiated zero trace.

The same smoothing identity mu(q)=-2p_q-2(K_q-i eta V_q)mu(q) bootstraps analytic dependence to each fixed higher Holder class; layer mapping or local Dirichlet estimates then allow differentiation up to the fixed smooth boundary in the finite regularity required for Green. Differentiating L_q U(q)=0 yields L_q0 dot U=-2q0 U, and differentiating identically zero total boundary trace gives dot U=0. Fixed compact collars introduce no moving-boundary term.

### P12: Far-field formula and analyticity.

The far field of Phi is exp(-iq omega dot y)/(4pi) and its y-normal derivative contributes -iq omega dot nu_y. Hence the combined-field coefficient is exactly (-iq omega dot nu_y-i eta)/(4pi), multiplied by that exponential and mu. Integration over compact Gamma gives C(S^2)-valued analyticity and uniform angular/outgoing expansions.

### P13: Empty obstacle.

If admitted, U=p, F=0, and the differentiated equation and all exterior statements hold directly; a boundary integral construction is unnecessary.

## lem:rellich-and-relative-intensity

Critical errors: 0. Gaps: 0.

### R01: Equal far fields imply equality only on the unbounded common exterior component E.

Outside one sphere the difference is outgoing homogeneous with zero far field. The preceding spherical-harmonic proof sets it to zero there; analytic continuation yields equality on E. No equality on other components of G_1 intersection G_2 is inferred.

### R02: The relative zero-extended intensity is compactly supported and integrable.

Each total field is smooth locally and up to its own compact smooth boundary, so zero extension is locally bounded and measurable (indeed continuous across its own zero Dirichlet trace). The fields agree outside one ball. Thus their squared-modulus difference is integrable on that ball and zero outside.

### R03: For D_1 subset D_2, equality holds throughout G_2.

closure(D_1) subset closure(D_2), so G_2 subset G_1. Since G_2 is connected and unbounded, the common exterior is G_2 and equals E.

### R04: The nested partition gives Q=integral_{D_2\closure(D_1)}|U_1|^2.

On G_2 the integrand cancels, inside D_1 both zero extensions vanish, and in D_2 outside closure(D_1) only U_1 remains. Boundaries of each smooth obstacle have measure zero. This partition does not require smoothness of the difference or disjoint boundaries.

### R05: D_2\closure(D_1) is nonempty open for proper inclusion.

Both factors D_2 and R^3\closure(D_1) are open. A one-sided smooth open set is regular open, since every boundary chart contains an open exterior side; hence int(closure(D_1))=D_1. If D_2 lay inside closure(D_1), its openness would imply D_2 subset D_1, contradicting proper inclusion.

### R06: The nested integral is strictly positive.

The nonempty open difference lies in connected G_1. Identical vanishing of U_1 there would extend analytically to all G_1, contradicting the coefficient-one plane wave plus O(1/r) at infinity. A nonzero point and continuity provide a ball on which |U_1| is bounded below by a positive number, so the integral is positive. The argument covers the empty D_1 case directly.

## lem:differentiated-difference-is-outgoing

Critical errors: 0. Gaps: 0.

### O01: L_k W=0 on E.

Subtract L_k dot U_j=-2kU_j and use U_1=U_2 on E. The two incident derivatives are identical, so W is also dot V for V(q)=u_1^s(q)-u_2^s(q).

### O02: The radial-outward sphere representation has the stated sign.

Green identity for the exterior has inward normal on its inner spherical boundary, giving V(x)=integral_{S_R}(V partial_nu Phi-Phi partial_nu V) for the outward normal of the BALL. The far boundary term vanishes for two outgoing solutions.

### O03: Frequency differentiation leaves a fixed-frequency outgoing potential.

At q=k the entire field V vanishes on an open annular neighborhood of S_R, so both V(k)|S_R and partial_nu V(k)|S_R are zero. Thus both terms differentiating the kernel vanish. Differentiation of the Cauchy data is permitted by compact-exterior analyticity. The remaining layer potential uses Phi_k and is outgoing.

### O04: The derivative far field is A.

Take the explicit far-field sphere integral for V(q) and differentiate. Kernel derivative terms again multiply zero Cauchy data, so its derivative is exactly the far field of W, equal to dot F_1-dot F_2. No error term at infinity has been differentiated.

## lem:exterior-pairing

Critical errors: 0. Gaps: 0.

### X01: Exact finite-radius pairing with conjugate(p) is 4pi a(d).

The observation-direction far field of Phi_k(x,y) is exp(-ik omega dot y)/(4pi); its y-normal derivative is partial_nu exp(-ik omega dot y)/(4pi). Insert omega=d in the outward-ball sphere representation of W to obtain the displayed identity. This fixes +4pi and direction d, not -d.

### X02: The conjugated scattered-wave pairing limit is -2ik integral a conjugate(F).

W partial_r conjugate(u^s) has leading coefficient -ik a conjugate(F)/R^2; conjugate(u^s) partial_r W has +ik a conjugate(F)/R^2. Their difference is -2ik a conjugate(F)/R^2. Uniform O(R^-2) errors of fields and radial derivatives give an O(R^-3) product remainder, whose sphere integral is O(R^-1).

### X03: The full pairing is L_F(a).

Add the exact incident identity to the convergent scattered identity. Conjugation uses real k. No stationary-phase estimate or optical-theorem convention is imported.

### X04: Independent symbolic sign control.

For W=e^{ikr}/r one has a identically 1 and integral_{S^2}exp(-ikR omega dot d)=4pi sin(kR)/(kR). Substitution into W times the radial derivative of this plane-wave average minus W' times that average gives exactly 4pi, consistent with the finite-radius formula.

## lem:relative-mass-identity

Critical errors: 0. Gaps: 0.

### M01: Each separate truncated domain has valid smooth Green identity.

For sufficiently large R, each compact obstacle is strictly inside B_R, so the boundary consists of its smooth obstacle boundary and a disjoint outer sphere. Multiple components of Gamma cause no additional assumption. L_k conjugate(U_j)=0 because k is real.

### M02: The interior source coefficient is +2k.

The divergence of dot U_j grad conjugate(U_j)-conjugate(U_j) grad dot U_j is dot U_j Delta conjugate(U_j)-conjugate(U_j) Delta dot U_j=2k|U_j|^2 after cancellation of the k^2 terms.

### M03: Every obstacle-boundary term vanishes.

Both U_j and dot U_j have zero trace on their own ENTIRE boundary. Each product in the Green flux therefore vanishes, irrespective of the inward orientation relative to the obstacle normal. No cross-obstacle boundary match is imposed.

### M04: Subtraction at the common sphere leaves W paired with one base U.

The same-data fields agree on an open exterior neighborhood of S_R, so their values and radial derivatives agree. Hence the difference of boundary forms factors exactly as W partial_r conjugate(U)-conjugate(U) partial_r W.

### M05: The difference of finite-volume integrals is exactly Q.

Writing each volume integral through the zero extension puts them on the same finite ball. Since the relative integrand is zero outside that ball, their difference is Q. There is no subtraction of two divergent infinite integrals.

### M06: L_F(A)=2kQ.

Use the already established outgoing W with far field A in the pairing lemma and take R to infinity. Only the individual smooth truncated domains were used, so nonsmooth overlap/difference regions and bounded common-exterior pockets cause no missing boundary terms.

## lem:fixed-frequency-common-dilation

Critical errors: 0. Gaps: 0.

### D01: Affine scaling preserves the admissible class for every t>0.

x=ty+(1-t)c is a smooth invertible affine map with positive scalar dilation, carrying entire obstacle and boundary to the stated sets. Boundedness, one-sided smoothness and connectedness of the exterior are preserved.

### D02: Scaled total field has exactly the original coefficient-one incident wave.

exp(ik(1-t)c dot d) exp(itk y dot d)=exp(ik[ty+(1-t)c] dot d)=exp(ikx dot d). The multiplicative phase is mandatory and is present.

### D03: Scaled field solves the physical problem at original k.

Delta_x=t^{-2}Delta_y and the original field at frequency tk solves (Delta_y+(tk)^2)U_j=0. Its full zero boundary trace is mapped to the full scaled boundary; its scattered wave remains outgoing. Real-k exterior uniqueness identifies the candidate with U_{j,t}.

### D04: Far field is t exp(ik(1-t)c dot(d-omega)) F_j(omega;tk).

For y=(x-(1-t)c)/t, |y|=|x|/t-(1-t)omega dot c/t+O(|x|^-1), 1/|y|=t/|x|+O(|x|^-2), and hat y=omega+O(|x|^-1). The outgoing phase contributes exp(-ik(1-t)omega dot c), and the incident compensation contributes exp(ik(1-t)c dot d). Smooth angular far fields justify substituting hat y by omega at the leading order.

### D05: B_c=kA at coincidence.

Let H(q)=F_1(q)-F_2(q) in C(S^2). The scaled difference is P_c(t)H(tk), P_c(t)=t exp(ik(1-t)c dot(d-omega)), with P_c(1)=1 and H(k)=0. Its derivative is P_c'(1)H(k)+kP_c(1)H'(k)=kA, independent of c.

### D06: L_F(B_c)=2k^2Q and nonzero Q obstructs first-order persistence.

L_F is complex-linear in its argument, hence L_F(kA)=kL_F(A)=2k^2Q. If Q is nonzero this value cannot arise from B_c=0. No additional measurements or a uniqueness conclusion at t=1 is used.

## thm:relative-intensity-and-scale-separation

Critical errors: 0. Gaps: 0.

### T01: Previous lemmas establish the full identity and nested positivity claims with unchanged hypotheses.

No nestedness is used in analyticity, outgoing cancellation, Green identity, exterior pairing or scaling. It enters only Q=E_mass>0. Here E_mass denotes the theorem's positive scalar, distinct from the earlier unbounded exterior component E; the contextual reuse of the letter does not enter any ambiguous deduction.

### T02: Boundedness of L_F in the supremum norm.

|4pi a(d)-2ik integral a conjugate(F)| is at most 4pi||a||_infinity+2k||a||_infinity integral|F|. F is continuous on compact S^2, so C_F is finite and at least 4pi>0.

### T03: ||A||_infinity>=2kE_mass/C_F and ||B_c||_infinity>=2k^2E_mass/C_F.

For nesting, the right sides of the two exact pairing identities are strictly positive real numbers. Taking absolute values and the functional bound gives precisely the stated inequalities.

### T04: Fixed-shape frequency lower bound for all sufficiently small nonzero real h.

C(S^2)-valued analyticity supplies H(k+h)=hA+R(h) with ||R(h)||<=C h^2 locally. Reverse triangle inequality and ||A||>=2kE_mass/C_F give ||H(k+h)||>=(kE_mass/C_F)|h| after shrinking |h|; choose additionally |h|<k to keep k+h>0.

### T05: Fixed-frequency common-dilation lower bound.

The exact formula makes P_c(t)H(tk) analytic in C(S^2) near t=1 for each fixed c, with derivative B_c. The same Taylor estimate gives >=(k^2E_mass/C_F)|h|; choose additionally |h|<1 to keep t=1+h>0. The radius can depend on c and the pair, as stated; the coefficient and first derivative do not depend on c.

### T06: No overclaim about isolated coincidence or nonnested positivity.

A nonzero derivative at a zero prevents a first-order persistent coincidence but does not contradict the value zero at that single parameter. The theorem explicitly preserves this distinction and makes no sign/nonvanishing assertion for general nonnested Q.

## Dependencies, scope, and first unresolved implication; Reproducibility

Critical errors: 0. Gaps: 0.

### S01: The proof's dependency chain is self-contained relative to its declared classical analytic tools.

Classical smooth layer theory/Fredholm and regularity justify analytic physical dependence; Rellich equality, differentiated cancellation, two separate Green identities, exact exterior pairing and affine scaling supply the asserted conclusions. No numerical certificate, hidden formal axiom, author verdict, auxiliary incident field, or source approximation is needed.

### S02: No unsupported implication remains within the separately frozen theorem.

All asserted conclusions have been traced to stated hypotheses. Excluding or constructing an isolated scale-transverse original coincidence remains an explicitly out-of-scope research problem, not an assumption used in any lemma.

### S03: Reproducibility is symbolic.

An independent reader can reproduce the layer jump signs, impedance identity, fixed-ball Green flux, sphere pairing and dilation incident phase directly. No numerical computation or formal proof is claimed; model agreement is not evidence for the mathematical conclusion.


