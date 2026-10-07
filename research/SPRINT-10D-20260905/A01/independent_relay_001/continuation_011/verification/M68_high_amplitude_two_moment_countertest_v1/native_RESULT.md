# Independent verification result

Run_id: `20260909T042232Z_36d52f15f1f3`

Terminal verdict: **PROVED**, restricted to the submitted auxiliary-incidence theorem.

Verification JSON verdict: `correct`. RH_MODE: `AUDIT_RH`. Dependency tag: `UNCONDITIONAL_AUXILIARY_COUNTERTEST`.

## Theorem and frozen hypotheses

For every real k>0 and real unit d, choose Q in SO(3) with Qe3=-d. With the exact submitted y1, j1, j2 and h1 formulas, every consecutive j2-zero interval beginning at any selected zero z0>2 supports a globally real-analytic increasing quotient inverse for h=y1/j2. For every fixed real E, the radii R_(j,E)(t)=h_j^(-1)(-Et) produce whole nested analytic radial spheres with bounded one-sided ball interiors and connected exteriors. They are nonconstant if E is nonzero.

At E=5, the common entire Herglotz incident field H and common outgoing s form exact sound-soft scattering pairs on all these domains. Their far field is F(omega)=(i/k)[(Q^T omega)_1+i(Q^T omega)_2]. With the outward obstacle normal, integral |q|^2 nu=-(16pi/3)d=2k^2 integral(omega-d)|F|^2 and integral q^2 nu=0=-8pi i k d F(-d). The pressure is half the first vector, -(8pi/3)d.

The same construction has H(0)=0, F(d)=F(-d)=0 and integral |F|^2=8pi/(3k^2). Its far field fails the coefficient-one plane-wave optical theorem; U minus that plane wave fails Sommerfeld radiation.

## Audit boundary and dependencies

Allowed history was the current submitted statement/proof and the verifier contract/skills. No author-side result, previous verdict, c007 conclusion, retained draft, or repository status was accepted as a premise. The current runtime input is retained in prompt.md. Both independent component reviewers inherited the required gpt-6-astra / ultra policy.

Mathematical dependencies are the explicit elementary radial formulas and their differentiated identities; harmonic homogeneous polynomials; the elementary sphere exponential integral; IVT and isolated analytic zeros; uniqueness for a nonsingular linear ODE; analytic inverse and implicit-function theorems; compactness and explicit radial homeomorphisms; divergence/Green identities; outgoing spherical expansions; and continuation for constant-coefficient Helmholtz solutions. Every application is checked with its hypotheses below. There are no external-paper theorem citations to retrieve; the required reference-check stage records that fact.

The proof is accepted on exact mathematical reconstruction. There are no numerical roots, residuals, series truncations, software algebra outputs, or model votes serving as proof premises. No formal proof or numerical certificate is asserted.

## Sequential checks

### 1. Input assumptions and dependency boundary

1. Proof is nonempty and supplies all nine mathematical sections.
2. k is a positive real frequency; d is a real unit vector; Q is a real positively oriented orthogonal matrix with Qe3=-d. Such a Q exists by extending -d to an oriented orthonormal frame.
3. E is an arbitrary fixed real number for the construction and is set to 5 only for moment matching; no uniformity in E or domain diameter is assumed.
4. The origin is excluded from the auxiliary total/scattered field PDE domain but lies inside every constructed obstacle. H alone must extend through the origin.
5. The conclusion is scoped to an auxiliary incident Herglotz field. No coefficient-one plane-wave incidence or optical-theorem satisfaction is a hypothesis or positive conclusion.

Critical errors: none. Gaps: none.

### 2. Section 1 — Statement and conventions

1. Normal points out of the obstacle; far-field normalization has leading exp(ik|x|)F/|x| with no extra 4pi factor.
2. Equations (1.1)–(1.4) are announced conclusions and comparisons, checked at their later derivations, not assumed.
3. The force is one half of the conjugated boundary moment; nonconjugated moment uses q squared without conjugation.
4. All scope exclusions match the submitted statement, including original inverse-problem nonresolution.

Critical errors: none. Gaps: none.

### 3. Section 2 — Radial identities and Helmholtz equations

1. y1=i j1-i(j1+i y1), so W_E=H_E+s1 exactly.
2. Differentiating sin(r)/r, j1, j2 and y1 gives the five stated recurrence identities.
3. j1 and y1 solve the degree-one radial equation; j2 solves the degree-two radial equation on r>0.
4. P1=X1+iX2 and P2=(X1+iX2)X3 are harmonic and homogeneous of their claimed degrees.
5. The polar Laplacian formula with angular eigenvalues -l(l+1) therefore gives (Delta+1)W_E=(Delta+1)s1=0 on r>0. Entire extension of H_E is justified next by its actual integral.

Critical errors: none. Gaps: none.

### 4. Section 2 — Herglotz density, entire extension, outgoing expression

1. The sphere integral of exp(i X.omega) is 4pi sin(r)/r by integration over the polar angle.
2. Let D=partial_1+i partial_2. D exp(iX.omega)=i(omega1+i omega2)exp(iX.omega), and D j0=-j1 Psi. Hence the first angular moment is 4pi i j1 Psi.
3. D partial_3 j0=(j0''-j0'/r)t Psi=j2 t Psi, while two derivatives of the exponential contribute minus the second angular moment. Its sign is therefore -4pi j2 t Psi.
4. Multiplying that second moment by -E gives the positive E j2 t Psi term and exactly the density (omega1+i omega2)(1-E omega3)/(4pi).
5. Compact integration of entire exponentials with polynomial density proves a holomorphic function on C^3 and validates differentiation under the integral; no positivity of the complex density is needed.
6. Directly combining j1 and i y1 gives h1=-exp(ir)(1+i/r)/r; thus s1=i exp(ir)(1+i/r)Psi/r, with uniform outgoing asymptotic and far field i Psi.
7. The expressions are smooth for r>0. Their nonremovable singularity is only at r=0.

Critical errors: none. Gaps: none.

### 5. Section 3 — Exact ratio numerator (3.1) and bound (3.2)

1. Direct derivatives are A'=(2/r^3-1/r)cos r+2sin r/r^2 and B'=(-1/r+9/r^3)cos r+(4/r^2-9/r^4)sin r.
2. Expanding A'B-AB' gives cos² coefficient 2/r^3+3/r^5, sin² coefficient 2/r^3-3/r^5, and sin cos coefficient 2/r^4-3/r^6, exactly as displayed.
3. Using cos²+sin²=1, cos²-sin²=cos(2r), and 2sin cos=sin(2r) gives (3.1).
4. Termwise lower bounds yield r^-3[2-r^-1-3r^-2-(3/2)r^-3]. The derivative of the bracket is r^-2+6r^-3+(9/2)r^-4>0.
5. At r=2 the bracket is 2-1/2-3/4-3/16=9/16. Thus the claimed strict positive bound holds on the full closed half-line r>=2.

Critical errors: none. Gaps: none.

### 6. Section 3 — Infinitely many simple zeros and endpoint residues

1. B(n pi)=3(-1)^(n+1)/(n pi)^2 is nonzero and alternates for integers n>=1; IVT gives roots in infinitely many disjoint intervals (n pi,(n+1)pi).
2. B is analytic and nonzero on (0,infinity), so roots are isolated and there are finitely many in each compact subinterval. The sequence of all roots from any selected z0>2 is well defined, unbounded and has consecutive elements.
3. At a positive root z, B(z)=B'(z)=0 would give the identically zero solution by uniqueness for the nonsingular second-order linear ODE near z and continuation on (0,infinity), contradicting the values at n pi. All positive roots are simple.
4. At z>2, A'B-AB'=-A(z)B'(z)>0, implying A(z)/B'(z)<0 and A(z)!=0.
5. B'=j1-3B/r gives B'(z)=j1(z). B(z)=0 implies 3z cos z=(3-z²)sin z, and sin z cannot be zero.
6. Substitution gives j1(z)=sin z/3, y1(z)=-(2z²+3)sin z/(3z³), and the residue A(z)/B'(z)=-(2z²+3)/z³ as in (3.4).

Critical errors: none. Gaps: none.

### 7. Section 3 — Global analytic inverse on each consecutive interval

1. There are no B zeros inside a consecutive interval I_j, so A/B is real analytic there.
2. h'=(A'B-AB')/B²>0 by (3.2). At each endpoint the numerator A is nonzero and the denominator has a simple zero, hence h(r)=c/(r-z)+O(1) with c<0.
3. Approaching the left endpoint from inside gives -infinity; approaching the right endpoint gives +infinity. Strict monotonicity, continuity and these limits prove bijectivity onto R.
4. The real-analytic inverse theorem applies at every point since h' is nowhere zero. The unique local inverses agree on overlaps, giving a global real-analytic inverse on R. No complex/global holomorphic inverse or amplitude uniformity is asserted.

Critical errors: none. Gaps: none.

### 8. Section 4 — Arbitrary-amplitude graphs, analyticity at the poles

1. For each fixed real E, composition h_j^-1(-Et) is defined and real analytic for every real t; its range lies in (z_j,z_{j+1}).
2. A(R)+EtB(R)=B(R)[h(R)+Et]=0, with B(R)!=0. Continuity on [-1,1] gives a positive distance from both interval endpoints.
3. Implicit differentiation gives R'=-E/h'(R), nonzero for E!=0; at E=0 it is the constant h_j^-1(0).
4. The map theta->R(theta3)theta is analytic and injective by radial projection. Its tangent derivative is Rv+dR(v)theta, with squared norm R²|v|²+|dR(v)|²; since R>0 it is an immersion, and compactness yields an embedding.
5. g(X)=A(|X|)+E X3 B(|X|)/|X| is Cartesian real analytic on a neighborhood of the compact graph, as all radii are positive.
6. On g=0, partial_r g=A'+EtB'=(A'B-AB')/B=B h'!=0. Thus grad g is nonzero even at the two poles and the analytic level-set theorem applies there.

Critical errors: none. Gaps: none.

### 9. Section 4 — Domain, nesting and whole boundary vanishing

1. Positive continuous R gives an open radial interior; the origin is interior because a positive minimum radius exists. Boundedness follows from a finite maximum radius.
2. The radial map x->R(x3/|x|)x for 0<|x|<=1, extended by 0, is a continuous bijection of the closed unit ball onto the closure, with continuous radial inverse. Its interior is the claimed topological ball.
3. The entire boundary is exactly r=R(theta3), and the nonzero radial derivative gives local one-sidedness. An exterior point can move radially outward without entering the domain to a common sphere larger than max R; this establishes connectedness of the exterior.
4. max R_{j,E}<z_{j+1}<min R_{j+1,E} follows separately from compactness on [-1,1]. This gives strict closure inclusion and positive separation of adjacent boundaries.
5. W_E=Psi g vanishes on the whole constructed surface, without dividing by Psi. Its Cartesian expression shows smoothness near all boundary points.
6. Tangential derivatives vanish since the boundary trace is identically zero. At an off-axis point, Psi!=0 and grad g is a nonzero real normal, so the normal derivative of W_E is nonzero. At either pole Psi=0 and q may vanish, without a defect in the boundary.
7. All domains use the same fixed E and field. The unbounded root sequence permits infinitely many domains without any claimed uniform diameter bound.

Critical errors: none. Gaps: none.

### 10. Section 5 — Stress conservation and boundary traction

1. Differentiation gives (div T)_b=Re[(Delta W+W) conjugate(partial_b W)]=0 on r>0. Symmetry handles either conventional tensor divergence indexing.
2. On a smooth zero-trace boundary, all tangential derivatives vanish for both real and imaginary parts, so grad W=q nu. With W=0, T nu=|q|² nu/2 exactly.
3. For a rotation O_phi around e3, W(O_phi X)=exp(i phi)W(X). The quadratic real stress consequently transforms as O_phi T(X)O_phi^T. A sphere's integrated flux is fixed by all such rotations, so its transverse components are zero.

Critical errors: none. Gaps: none.

### 11. Section 5 — Full spherical stress calculation (5.2)–(5.3)

1. With t=cos theta, differentiating exp(i phi)sin theta(A+EB cos theta) gives all three stated spherical derivatives, including W_theta=exp(i phi)[At+EB(2t²-1)].
2. Using partial_3=t partial_r-sqrt(1-t²)partial_theta/r in Re(partial_3 W conjugate(W_r)) minus the isotropic stress term gives (5.2) with its signs and powers of r.
3. In the E^0 and E^2 terms the axial integrands are odd in t and integrate to zero. No incoming/outgoing term is discarded; the exact W and its exact derivatives are used.
4. The E coefficient expands to t²(1-t²)(A'B'+AB)-2ABt^4/r²-(1-t²)[AB't²+BA'(2t²-1)]/r.
5. Direct polynomial antiderivatives give integral t²(1-t²)=4/15, integral t^4=2/5, and integral (1-t²)(2t²-1)=-4/5 on [-1,1].
6. Multiplying by sphere area factor 2pi r² yields (8pi E/15)[r²(A'B'+AB)-3AB-rAB'+3rBA']e3 exactly.

Critical errors: none. Gaps: none.

### 12. Section 5 — Bracket equals one and transfer to zero graphs

1. Substitution B'=j1-3B/r cancels -3r A'B with +3r BA' and -3AB with +3AB, leaving r²(A'j1+AB)-r A j1.
2. Substitution A'=y0-2A/r and B=3j1/r-j0 cancels the three A j1 terms and leaves r²(y0j1-Aj0).
3. With y0=-cos r/r, j0=sin r/r, j1=sin r/r²-cos r/r, and A=-cos r/r²-sin r/r, y0j1-Aj0=(cos²r+sin²r)/r²=1/r².
4. Thus the sphere stress flux is (8pi E/15)e3 for every positive radius and every real E, without asymptotic or small-amplitude errors.
5. A sphere with radius less than min R lies inside the obstacle. The shell up to the analytic graph avoids the origin and has outer normal nu_j on the graph and minus the radial normal on the inner sphere.
6. The divergence theorem therefore equates the graph flux and the positively outward sphere flux. Using the zero-boundary traction proves (5.5) with positive sign in direction E e3.

Critical errors: none. Gaps: none.

### 13. Section 6 — Nonconjugated vector

1. The graph depends only on t and is invariant under rotations about e3. Its defining function g and normal are real. On the graph q=Psi partial_nu g, so q=exp(i phi)Q_j(t) with Q_j(t) real.
2. The real normal has components n_rho(t)cos phi, n_rho(t)sin phi, n_z(t), and its surface measure has no phi dependence.
3. For the first and second components q²nu has Fourier frequencies 2+1 and 2-1; its third component has frequency 2. Each is a nonzero integer frequency and integrates to zero.
4. The Cartesian smoothness of q, nu and the surface on a compact analytic sphere ensures integrability. Excluding the measure-zero poles during the coordinate calculation does not change the integral.
5. Thus integral q²nu=0 for all real E, independently of any plane-wave moment theorem.

Critical errors: none. Gaps: none.

### 14. Section 7 — Rotation/scaling, density and common scattering solution

1. For Q in SO(3), |kQ^T x|=k|x| and the dimensionless polar variable X3/|X| equals (Q^T x)3/|x|, matching the physical domain definition.
2. The chain rule gives grad_x=kQ grad_X and Delta_x=k² Delta_X. The Helmholtz PDEs and all geometric properties therefore transfer for k>0.
3. Changing the integration variable from eta to omega=Q eta in the Section 2 integral preserves sphere measure and gives exactly (7.1) with exp(ik x.omega).
4. The explicit physical scatterer is i exp(ik rho)(1+i/(k rho))Psi(Q^T omega)/(k rho), where rho=|x|. Its leading coefficient is exactly F=(i/k)Psi(Q^T omega), its next term is O(rho^-2), and its Sommerfeld defect is O(rho^-2) uniformly.
5. The singular origin is strictly inside every D_j; s is smooth on each exterior and up to each boundary, solves the correct PDE, is outgoing, and has trace -H.
6. For a homogeneous outgoing zero-trace difference, the imaginary Green identity on a truncated exterior implies zero far-field norm. The outgoing spherical harmonic expansion outside a containing ball then has all coefficients zero, so the difference vanishes there. Analytic continuation propagates zero through the connected exterior. This validates uniqueness and the claim of actual scattered fields.

Critical errors: none. Gaps: none.

### 15. Section 7 — Force scaling and both exact moment matches

1. T_k(U)=k² Q T_1(W_5)Q^T, the normal is Q nu*, and the area element is k^-2 dS*. Equivalently q_x=k q_X. Thus either conjugated or nonconjugated vector integral is the rotation of its dimensionless value, with no residual k factor.
2. At E=5, pressure is Q(8pi E e3/15)=(8pi/3)a=-(8pi/3)d and the full conjugated boundary integral is -(16pi/3)d.
3. |F(omega)|²=k^-2[1-(omega.a)²] is even, so integral omega|F|²=0. Its norm is k^-2 2pi integral_{-1}^1(1-t²)dt=8pi/(3k²).
4. Therefore 2k² integral(omega-d)|F|²=-(16pi/3)d, exactly the independently calculated boundary value, proving (1.1).
5. Both d=-a and -d=a are poles, hence F(d)=F(-d)=0. The independently calculated nonconjugated vector remains zero after scaling/rotation, giving (1.2).
6. No coefficient-one plane-wave incidence is inferred from these two numerical-vector matches.

Critical errors: none. Gaps: none.

### 16. Section 8 — Direct plane-wave optical identity

1. The derivation assumes a real positive k, coefficient-one incident p=exp(ikd.x), a sound-soft total field p+s with zero trace, and an outgoing s on a smooth connected exterior. These are hypotheses of the comparison identity, not claims about the auxiliary H.
2. Applying the imaginary Green identity to p+s on a truncated exterior leaves only the outer sphere because the inner trace is zero. The pure-p flux is k integral(d.omega)dS=0.
3. The pure-s imaginary flux converges to k integral|F|² using the uniform outgoing expansion and its derivative.
4. With the sphere normal radially outward, exterior Green representation has integrand s(y)partial_nu Phi(x,y)-Phi(x,y)partial_nu s(y). Its leading coefficient yields J(d)=integral[s partial_nu conjugate(p)-conjugate(p)partial_nu s]=4pi F(d), with the stated sign.
5. Writing A=integral conjugate(p)partial_nu s and B=integral conjugate(s)partial_nu p gives J=conjugate(B)-A. Thus Im(A+B)=-Im J exactly at every enclosing sphere.
6. Passing to infinity yields 0=k integral|F|²-4pi Im F(d), or precisely (1.4). No obstacle-difference geometry or unstated plane-wave property of H is used.

Critical errors: none. Gaps: none.

### 17. Section 8 — Optical failure, incident failure, and no outgoing relabeling

1. For the constructed F, 4pi Im F(d)=0 whereas k integral|F|²=8pi/(3k)>0. This violates the necessary plane-wave optical identity, so this F cannot arise from a sound-soft coefficient-one plane-wave obstacle under those hypotheses.
2. H(0)=0 follows either by integrating the polynomial density (each required first/cross second angular moment is zero) or from the regular homogeneous modes. The plane wave equals 1 at 0.
3. The factor X1+iX2 makes H and U zero on the real a-axis (U only where r>0), while the origin remains interior.
4. On the outward physical ray x=r a=-r d beyond any obstacle, U-p=-exp(-ikr). Differentiating yields (partial_r-ik)(U-p)=2ik exp(-ikr), which does not tend to zero, much less satisfy the three-dimensional Sommerfeld condition.
5. For fixed U and prescribed p, the only possible scattered remainder is U-p. Its radiation failure excludes reinterpreting this total field via a different decomposition.

Critical errors: none. Gaps: none.

### 18. Section 9 — Delta and final scope

1. The positive theorem depends entirely on Sections 2–8, which rederive the field, entire incident integral, force, geometry and both moments. It does not rely on a previous verification outcome or a historical c007 calculation.
2. The new mechanism relative to the described local small-E construction is explicitly the global ratio inverse on consecutive high j2-zero intervals. This supplies every finite real E, including 5, without perturbative estimates.
3. For the general physical axis a=Qe3, matching the full force requires (16pi E/15)a=-(16pi/3)d, equivalently E a=-5d. Because a,d are unit, |E|=5; this is consistent with a prior sufficiently-small-|E| force mismatch.
4. The exhibited auxiliary fields and domains satisfy both full moment expressions while failing coefficient-one plane incidence and the optical condition. Thus they establish the scoped auxiliary countertest only.
5. There is no conclusion of a same-plane-wave pair, a uniqueness theorem for the original problem, a backward-current component along d, or a uniform bound on diameters.
6. The local filenames and c007 references are provenance acknowledgments, not imported mathematical premises. This verification does not independently certify the historical priority or byte identity of those non-submitted files.

Critical errors: none. Gaps: none.

### 19. Whole-proof hypothesis-use audit

1. k>0 is used for the invertible physical scaling and outgoing normalization; real unit d and real orthogonal Q provide the axis, plane-wave direction and angular measure transformation.
2. Real E is used to produce real radii and real meridional coefficients. E=5 and Qe3=-d are used exactly at simultaneous moment matching.
3. The selected z0>2 and consecutive-root requirement are used to ensure the explicit positive lower bound and zero-free inverse intervals. Fixed rather than uniformly unbounded E is enough for compact radius bounds.
4. The harmonic factors, whole-boundary trace, outgoing condition and connected exterior are all verified with their exact formulas; there is no substitution of a different target object or hidden plane-wave assumption.
5. Positive orientation of Q is a permitted conventional choice, though reflection would not obstruct the displayed scalar PDE and force transformation. This harmless redundancy does not hide a missing argument.

Critical errors: none. Gaps: none.

### 20. Supplemental normalization audit — general plane-wave moment constants

1. An independent reconstruction checks the bilinear cross stress B_ab(f,g)=partial_a f partial_b g+partial_a g partial_b f-delta_ab(grad f.grad g-k²fg).
2. For a closed enclosing sphere, integral B(s,g)nu=integral[(grad g)partial_nu s-s partial_nu grad g]. The difference is the flux of D_ab=partial_a(s partial_b g)-delta_ab div(s grad g), whose b-divergence vanishes identically. Extending boundary-neighborhood data smoothly inside the sphere justifies its zero flux without assuming s solves Helmholtz inside the obstacle.
3. The same sphere representation gives J(omega)=4pi F(omega). For p=exp(ikd.x), the bilinear mixed flux is -ikd J(-d)=-4pi i k d F(-d). The pure outgoing bilinear stress has zero limiting flux, and the entire plane-wave stress has zero flux. Doubling the boundary traction gives -8pi i k d F(-d).
4. For real conjugated stress the mixed flux is Re[ikd J(d)]=-4pi k d Im F(d), while the pure-s flux tends to k² integral omega|F|². Thus the extinction form is integral |q|²nu=2k² integral omega|F|²-8pi k d Im F(d).
5. Using the separately derived plane-wave optical identity converts this extinction form into exactly 2k² integral(omega-d)|F|². The submitted formula is therefore correctly identified, while the auxiliary example does not satisfy the pre-optical extinction identity for a plane incident field.
6. Detailed independent derivation is retained in audit_force_optical/REVIEW.md. The root checked it directly; agreement is not substituted for evidence.

Critical errors: none. Gaps: none.

## External reference checks

### Entire proof — external-paper reference inventory

The submitted proof contains no cited theorem, lemma or definition from an external paper. All special-function formulas, Herglotz coefficients, stress-force constants, geometry, and optical signs used in the positive theorem are derived in the nine submitted sections.

### Sections 3, 4, 5, 7 and 8 — standard mathematical tools

These are standard background tools rather than external-paper citations. IVT is applied to continuous real B between opposite nonzero endpoint values; analytic zero isolation holds on (0,infinity); ODE coefficients are smooth near every positive root; h' and grad g are nonzero at every claimed inverse/level-set point; shell boundaries are smooth, compact and avoid the only singularity; Green identities use smooth zero-trace or outgoing Helmholtz fields; outgoing expansion is outside a containing ball and zero continuation occurs in a connected exterior.

### Preamble and Section 9 — retained local-source acknowledgments

The proof explicitly supplies independent derivations of every mathematical ingredient reused from these named local sources. No prior verdict, source audit, or provenance statement is a premise. The separately retained drafts are outside the submitted verification boundary; their historical attribution and byte identity are not independently certified.

## First unproved or false line

None in the submitted scoped mathematical theorem. All nine sections pass. Historical priority and byte identity of the separately named c007 files are outside this mathematical verification and do not support its verdict.

## Scope limitations

This result does not provide an original coefficient-one same-plane-wave obstacle pair, does not satisfy the optical theorem, and does not resolve the original inverse problem. It establishes that the two displayed translation moments alone do not prohibit the stated auxiliary construction. It makes no diameter-uniformity or backward-current-along-d claim. The conjugated extinction formula before substitution of the optical theorem is a further plane-wave identity; the auxiliary example does not satisfy it. These limitations agree with the submitted claims and are not proof gaps.

## Reproducibility and evidence

Read the supplied nine proof sections in order, then repeat the exact differentiations, coefficient expansions, root-residue substitution, compactness/radial-map arguments, and polynomial integrations recorded above. In the stress bracket, use B'=j1-3B/r, A'=y0-2A/r, and B=3j1/r-j0 to reduce it to r^2(y0j1-Aj0)=1. For the optical sign use J=conjugate(B_cross)-A_cross, giving Im(A_cross+B_cross)=-Im J. The separate force review independently derives both general plane-wave moment constants, including the pre-optical extinction form.

Evidence files: verification.json; audit_zero_graphs/REVIEW.md; audit_force_optical/REVIEW.md; raw_logs/ statement/reference/report/failure/event memory snapshots; STATE_DELTA.json; DEPENDENCY_GRAPH.mmd; CHECKSUMS.sha256. The live runtime log.md is excluded from the checksum manifest because the runtime may append to it after this audit; the frozen raw_logs snapshots are included.

No runtime or dependency was installed, downloaded, replaced or upgraded. The allowed installed interpreter was only inspected; SymPy was absent and was not needed. No computational mathematical claim was made, so no executable mathematical source is required. No branch, control state, external workspace, goal, publication, or merge was changed.

