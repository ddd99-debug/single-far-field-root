# Fresh independent verification

Run_id: 20260909T061726Z_1bec7f4651ae

RH_MODE = AUDIT_RH.

Terminal verdict: PROVED, confined to the submitted four-part local statement and its full proof.

JSON verdict: correct. Critical errors: 0. Gaps: 0.

## Frozen scope and evidence boundary

The input is the user-supplied statement and full markdown proof, including the final clarification that the optional graph-normal correction is for the upward normal. All claims were checked in textual order. The exact hypotheses are recorded in check 1 below. No prior verifier result or author-side report was read as a premise. Independent helpers used gpt-6-astra / ultra in separate task contexts. Only fresh primary literature and the allowed input packet were provided.

The complete finite local identities, coefficient-extraction countertest, exact local Dirichlet repair, and curvature diagnostics are accepted. Physical scattering realizability and the original unrestricted uniqueness theorem are outside this result. No Git branch, canonical control state, other workspace, runtime, or Goal status was changed.

## Sequential reconstruction

### 1. Statement hypotheses and verification scope

1. k>0; bilinear complex dot product; Re rho_j<0; full positive-quadrant faces with outward normals -e3,-e2,-e1; constants a,eta,b; positive tau tending to infinity.
2. CGO directions real, unit, perpendicular, with d strictly inside negative dual cone; the explicit example has d_j=-1/sqrt3.
3. Finite-domain f analytic Helmholtz on a neighborhood of closure(P_h), decomposition f=P_N+delta with homogeneous harmonic P_N; graph h is C3 and tangent to x3=0; U analytic Helmholtz near0.
4. The local fields are never assumed to be physical incident-plane scattering fields. The final geometric normal expansion is explicitly UPWARD by user's fresh boundary clarification.

Every quantitative scaling uses strict decay. Harmonicity of P_N follows from the lowest-degree part of Helmholtz, or is given. Green G,D themselves need only sufficient regularity and Helmholtz; no hidden impedance/Dirichlet assumption is used in G.

Finding: checked; no critical errors or gaps.

### 2. Section 1: completed Green identity (1)

1. On each unit cone direction xhat, Re rho·xhat ≤ -c<0, by compactness and strict componentwise decay. Polynomial volume/face integrals converge absolutely.
2. Green on epsilon<|x|<R yields boundary(P∂nu v-v∂nu P)=integral(P Delta v-v Delta P)=-k² integral P v.
3. At R the boundary terms are bounded by a polynomial in R times exp(-cR); at epsilon the worst bound is O(epsilon²). Both limits vanish.
4. F equals the completed three-face Green flux plus integral_S1 v∂nu P+eta*a integral_S1 v; ∂nu1 P=-b3, yielding (eta*a-b3)surface-k²volume.
5. For any strictly decaying trihedral cone with anchored normal nu1, the invariant factor is eta*a+b·nu1. In the stipulated same anchored orientation nu1=-e3 it is eta*a-b3. Tangential b has zero dot product with nu1.

No sign change or geometric surrogate; coordinate-free extension uses actual normals.

Finding: checked; no critical errors or gaps.

### 3. Section 1: exact moments and limit (2)

1. Integrating exp(rt) gives -1/r and integrating t exp(rt) gives 1/r² for Re r<0.
2. The two negative factors in each orthant linear volume moment multiply to plus, giving b_j/(rho_j rho1 rho2 rho3). Surface moment is 1/(rho1rho2).
3. rho/tau=zeta_tau=d+i sqrt(1+k²/tau²)dperp=zeta+O(tau^-2), with all relevant denominators bounded away from zero by their negative real parts.
4. Rescaling a two-dimensional face gives tau^-2 and a three-dimensional linear volume integral tau^-4. Thus tau²F tends to (eta*a-b3)/(zeta1zeta2).
5. For the general cone the same rescaling gives the anchored surface moment and no tangential tau^-2 contribution; no nonvanishing of an arbitrary complex geometric moment is assumed.

Finding: checked; no critical errors or gaps.

### 4. Section 2: exact admissible phase and Helmholtz witness

1. phi0=pi/2 is in (0,pi/2]; psi1=acos(-1/sqrt3) lies strictly in (pi/2,pi); psi2=5pi/4 is strictly in (pi,3pi/2).
2. sin psi1=sqrt(2/3), cos psi2=sin psi2=-1/sqrt2, giving d=(-1,-1,-1)/sqrt3; (-sin psi2,cos psi2,0)=(1,-1,0)/sqrt2.
3. The vectors have squared lengths1 and dot0. Bilinear rho²=tau²-(tau²+k²)=-k².
4. For x in closure(C), sum_j x_j≥|x|, hence -d·x≥|x|/sqrt3; the smaller positive strict decay constant is valid.
5. Each cosine or sine summand has Laplacian=-k² times itself, so f is an entire Helmholtz field. Its value is1 and gradient is(1,0,1).
6. Putting eta=a=b3=1 cancels the complete surface term exactly, and b1=1,b2=0 gives (3), hence zero tau² limit.

Finding: checked; no critical errors or gaps.

### 5. Section 2: spherical coefficients (4) and extraction scope

1. PDF (3.5),(6.25),(6.26) fix the displayed normalization, including the signs of Y1^±1. Substituting the four stated coefficients returns f(0)=1 and P=x1+x3 exactly.
2. The coefficient of x3 equals (4pi i k/3)sqrt(3/(4pi))[-i sqrt3/(2k sqrtpi)]=1.
3. Writing c=sqrt3/(2k sqrt(2pi)), the tangential bracket with a_-=-ic,a_+=ic is -2ic x1, with its x2 terms cancelling; the prefactor makes its x1 coefficient1.
4. a1^0+sqrt3 i eta a0^0/k=0; |a1^1|+|a1^-1|=2c=sqrt3/(k sqrt(2pi))>0.
5. This refutes only the proposed local coefficient-extraction inference from the stated local assumptions and exact F. It does not establish the global physical assumptions of Proposition6.3 or a physical counterexample.

Finding: checked; no critical errors or gaps.

### 6. Section 3: every finite-face/tail/cap term of (G)

1. Both f and v solve the same Helmholtz equation, so integral_boundary(f∂nu v-v∂nu f)=0, including the radial outward cap.
2. On finite faces write f=P_N+delta. Solving for sum_all P_N∂nu v-sum_2,3 v∂nu P_N gives +integral_S1 v∂nu f -sum_all delta∂nu v +sum_2,3 v∂nu delta +cap(v∂nu f-f∂nu v).
3. Adding polynomial flux tails on all three faces and subtracting polynomial normal-derivative tails only on faces2,3 converts the finite left side to Atilde.
4. Thus each term and domain of G is correct. The S1 derivative is the actual full derivative of f, not the derivative of its leading part alone.
5. For f=u', split ∂nu f=∂nu(u'-u)+∂nu u. Both signs in(5) are positive; u=0 on the face places no zero condition on ∂nu u.

Finding: checked; no critical errors or gaps.

### 7. Section 3: printed B.2 comparison and exact residual (7)-(8)

1. Direct visual inspection of original PDF p58 confirms first anchored RHS +(u'-u)∂nu v-v∂nu u', including the prime; p39 states outward-P_h normals and p43 equation6.20 gives them.
2. The remaining finite remainder, three polynomial tails, two derivative tails, finite derivative remainders on faces2,3, and cap exactly match G.
3. Subtracting G gives printedRHS-correctRHS=integral_S1[(u'-u)∂nu v-2v∂nu u'].
4. With u'=u=sin(kx3)/k, P_N=x3 and delta=u'-x3, both traces vanish and ∂nu u'=-1; therefore printedLHS-printedRHS=-2 integral_S1^h v, with no omitted tail/cap error.
5. zeta1=-1/sqrt3+i/sqrt2,zeta2=-1/sqrt3-i/sqrt2, so zeta1zeta2=1/3+1/2=5/6.
6. Upon y=tau*x, the domain is the positive-quadrant disk of radius tau*h and absolute integrand equals exp(-(y1+y2)/sqrt3). Dominated convergence gives 6/5, hence the residual limit -12/5.

Finding: checked; no critical errors or gaps.

### 8. Section 3.1: changed Dirichlet identity (D) and full-cone (10)

1. Starting from full finite Green, isolate sum_2,3 f∂nu v-sum_all v∂nu f= -integral_S1 f∂nu v+cap(v∂nu f-f∂nu v).
2. Splitting f=P_N+delta moves -sum_2,3 delta∂nu v+sum_all v∂nu delta to RHS, including the S1 derivative of the Taylor remainder.
3. Since u=0 on S1, replace f by f-u only in the anchored trace term. Add exactly Tail_D: polynomial flux tails2,3 minus derivative tails all3. This proves D term by term.
4. Thus D removes the leading unknown anchored normal load; it retains the explicitly displayed normal derivative of delta. No far-field bound on it is claimed.
5. Full-cone Green for harmonic P_N gives L_D=-k² integral_C P_Nv-integral_S1 P_N∂nu v.
6. integral_S1 P_Nv=-b1/(rho1²rho2)-b2/(rho1rho2²), and ∂nu1 v=-rho3v. Consequently the stated explicit -rho3 bracket is correct.
7. Its tangential term is O(tau^-2); its normal linear term occurs only in the O(tau^-4) volume term. In particular P_N=x3 has zero trace. This is an algebraic repair only.

Finding: checked; no critical errors or gaps.

### 9. Section 4: curved graph derivatives and complete Taylor polynomial (9)

1. Boundary U(y,h(y))=0 implies U(0)=0. First chain rule gives Ui+U3 hi=0, hence Ui(0)=0 for i≤2.
2. Second chain rule yields Uij+Ui3 hj+Uj3 hi+U33 hi hj+U3 hij=0; hi(0)=0 leaves Uij=-q Bij.
3. At0 Helmholtz gives U33=-U11-U22-k²U(0)=q trB.
4. Taylor through degree2 includes q x3, the mixed terms Ui3 yi x3, -(q/2)y^TBy, and (q/2)trB x3², with no constraint on Ui3.
5. Even trace-free B can give a nonzero tangential quadratic term. Nothing asserts q or this polynomial is nonzero for every U.

Finding: checked; no critical errors or gaps.

### 10. Section 4: flattening (H), reflection, and exact Bessel example

1. Under V(y,s)=U(y,s+h(y)), physical derivatives are Di=∂yi-hi∂s and D3=∂s.
2. Di²V=Vii-2hi Vis+hi² Vss-hii Vs. Sum and add D3²+k² gives H with the displayed negative Delta h term.
3. At0 hi=0 and Vs=q, so (Delta_y+∂ss+k²)V=q trB. Since V(y,0)=0, Vss(0)=q trB.
4. For an odd extension across s=0, second normal derivatives from the two sides are opposite; a nonzero q trB obstructs C2 flat odd reflection. This demonstrates non-portability in general, not failure in every curved special case.
5. j0(t)=sin(t)/t has its removable analytic value at0; radial j0(k r) satisfies Helmholtz by w''+2w'/r+k²w=0, hence the translated field is analytic near the sphere.
6. At r=R=pi/k, w(R)=0,w'(R)=-1/R,w''(R)=2/R². h has Hessian -I/R. At x3=0, r=R+|y|²/(2R)+O(|y|⁴), giving U(y,0)=-|y|²/(2R²)+O(|y|⁴).

Finding: checked; no critical errors or gaps.

### 11. Section 5: tangent-face Laplace moment (M) and error bounds

1. Set x3=0 in (9). Analytic Taylor remainder on a fixed sufficiently small disk is bounded by C|y|³; the quadratic term is -(q/2)(B11 y1²+2B12 y1y2+B22 y2²).
2. With alpha=-zeta1,beta=-zeta2 having positive real parts, the separable quadratic moments are 2/(tau⁴ alpha³beta),1/(tau⁴ alpha²beta²),2/(tau⁴ alphabeta³), respectively.
3. Multiplying by the quadratic coefficients gives every sign and factor in M. Truncating/extending the quadratic integral has exponentially small polynomial tails.
4. The absolute remainder integral is bounded by C integral_0^infty r⁴ exp(-c tau r)dr=O(tau^-5), uniformly for zeta in compact strictly decaying sets.
5. On the tangent plane ∂nu v=(rho·nu)v=O(tau)v, so the curvature flux is O(tau^-3). No universal nonzero coefficient is asserted: q or the displayed combination can vanish.
6. For y=z/tau, h(y)=z^TBz/(2tau²)+O(|z|³/tau³). rho3=tau*zeta3+O(tau^-1) gives the displayed first relative phase correction zeta3*z^TBz/(2tau). This is a local Taylor/scaled-integral expansion, not a uniform pointwise expansion for all unbounded z.
7. sqrt(1+|grad h|²)=1+O(|z|²/tau²). The UPWARD unit normal (-grad h,1)/sqrt(1+|grad h|²) has tangential correction -Bz/tau; outward cone normal in earlier sections remains -e3.
8. For fixed compact decaying phases, choose h small enough that Re rho'·y dominates the O(tau|y|²) graph-height term; exponential tails then justify integrated expansions. No physical contrast or curved global reflection is inferred.

Finding: checked; no critical errors or gaps.

### 12. Section 6: actual portability, unbounded zeros, and ancillary references

1. In three spatial dimensions the outgoing scattered field of a bounded obstacle is O(1/r) uniformly in direction, while a coefficient-one real-direction incident plane wave has modulus1. Thus |u|≥1-C/r>0 at sufficiently large r, ruling out any unbounded zero set and in particular a complete affine exterior zero plane.
2. The restriction of an analytic exterior field to Pi minus the obstacle is analytic on each connected component. Vanishing on a relatively open patch extends by the analytic identity theorem on that component; it does not by itself cross the missing obstacle portion or reach another component.
3. Fresh reading of Liu-Zou2006 Definition2/Lemma4 confirms their 'Dirichlet hyperplane' means the corresponding connected open component of Pi minus D. Fresh reading of Diao-Liu-Tao2026 Definition2.1 confirms it instead explicitly says an affine hyperplane Pi contained in G.
4. Liu-Zou's reflection construction and sound-soft Theorem2 use reflected domains bounded by finitely many planar cells and their reflections, construct new planar pieces on an exterior curve, and preserve the constant-coefficient Helmholtz equation by plane isometries. A curved local patch does not supply those premises.
5. The ancillary Malgrange statement is accepted only in its C-infinity smooth-graph context: a nonzero real-analytic germ Phi(y,t) and C-infinity h with Phi(y,h(y))=0 imply h analytic, as in Malgrange ChapterVI Proposition3.11/Example3.11.2. For a nontrivial complex physical total field use a nonzero real or imaginary germ. This is not applied to arbitrary C3 graphs of Sections4-5 and requires no assumed nonzero normal derivative.
6. The original smooth boundary does not provide analytic extension through itself. A separate smooth zero surface inside the analytic exterior may be analytic, but neither Malgrange nor the analytic identity theorem forces it to be planar.
7. The final scope disclaimers follow: no physical local-jet realization, equal-data distinct physical pair, uniform extraction, or unrestricted obstacle uniqueness has been proved. The original Goal state is untouched.

Finding: checked; no critical errors or gaps.

## Primary-source checks

The required arXiv theorem search preceded built-in web fallback. Unrelated retrieval results were not treated as evidence that the cited equations did not exist. The exact v1 PDF was fetched, retained, extracted, and visually read. Root source images are in sources/; the independent source lane has additional full-page views and raw retrieval logs.

### Section 6, classical polyhedral proof and component terminology

Hongyu Liu and Jun Zou (2006), Inverse Problems 22, 515–524, DOI 10.1088/0266-5611/22/2/008

Entire 10-page paper; component Lemma 1 p.518; reflection construction pp.520–522; Dirichlet Definition 2 and Lemma 4 p.522; entire Theorem 2 proof p.523.

Matched. The word hyperplane denotes the connected component of an affine plane minus the obstacle.

### Section 6, original hidden-path reflection source

Giovanni Alessandrini and Luca Rondi, arXiv:math/0307004v2; published Proc. AMS 133 (2005), 1685–1691; corrigendum arXiv:math/0601406v1

Entire main arXiv paper and entire 3-page corrigendum, including Lemma 3.7 and Theorem 2.4 proof.

Matched reflection and finite-cell mechanism. The old nodal-domain ordering gap is repaired in the separate corrigendum; it is not a failure of the submitted summary.

### Section 6, arXiv:2604.12835v1 terminology

https://arxiv.org/html/2604.12835v1#S2.SS2

Definition 2.1 and surrounding definitions/statements; complete Proposition 7.2 proof; Section 7.2.3 and Lemma 7.2; source bibliography entries 31 and 32.

Definition 2.1 explicitly requires an affine hyperplane wholly contained in G. The audit accepts the submitted terminology distinction and does not infer that this source establishes a curved continuation theorem.

### Section 6, M32/Malgrange

Bernard Malgrange, Ideals of Differentiable Functions, Chapter VI, Proposition 3.11 and Example 3.11.2, original marginal pp.96–97; official retypeset PDF pp.106–107 (printed 100–101). Official PDF title page says 1966; Thilliez bibliography cites 1967.

Thilliez complete Theorem 1 and surrounding introduction, its two referenced bibliography entries; Malgrange complete Proposition 3.11 proof and Example 3.11.2, contextual formal-ideal definitions and dependency statements (3.3), Theorem 3.5, Proposition 3.6.

For a nontrivial complex-valued analytic Helmholtz field on connected exterior, select a nonzero real or imaginary germ. The C-infinity graph lies in its zero set. The nonzero-germ and full-neighborhood conditions are satisfied for the additional interior surface.

Exact imported assumptions: A nonzero real-analytic germ phi in n+1 real variables; a real C-infinity graph germ h; phi(x,h(x))=0. Then h is real analytic. The manifold version requires dim(X)=dim(V).

The token M32 is not identified as a source label. The mathematical theorem itself is located and matched, so this is a citation-clarity note rather than a false reference or mathematical gap.

## Additional source observations and lane labels

The independent source-comparison lane identifies errors in the original paper; its terminal label concerns those source formulas. It does not reject the submitted proof, whose local source comparisons are confirmed. The portability lane's checkpoint label preserves the separate original physical problem. Neither lane label overrides the present explicit root verification verdict.

- Primary paper (6.29): Printed f4 has the opposite sign to outward -e2 applied to the displayed Cartesian polynomial. In the submitted witness a_-+a_+=0, so it has no effect.
- Primary paper immediately after (6.40): The asymptotic expansion alone gives a lower bound with any fixed factor below1, not necessarily the same exact leading coefficient. The submitted proof does not use this bound.
- Primary paper (6.7) versus (3.18): The entire open angular rectangle has no one uniform positive decay constant; the submitted proof uses one interior direction and proves its strict decay explicitly.
- Primary paper (3.2): The literal vanishing-order formula does not give ordinary order0 for a nonzero value. The submitted proof relies on the explicit nonzero-value setup of pp38-39 and directly computes its Taylor coefficients.
- Primary paper (1.4) versus (6.4): Obstacle-outward and test-domain-outward normals differ on the anchored face; Robin conversion must account for the sign. The submitted proof fixes its outward cone normals and tests the defined functional (6.37), without claiming physical realization.

All these observations remain recorded in source_audit/RESULT.md and reference_checks. None is used as a valid premise of the submitted proof. M32 is an unexplained local label, but the mathematical Malgrange reference was located and verified; this is a citation-clarity note, not an unresolved theorem application.

## First unsupported implication and completion

No unsupported implication remains in the submitted scoped proof. The declared verification done_when condition is met by successful schema validation and writing results/20260909T061726Z_1bec7f4651ae/verification.json.

Exactly one open arrow remains outside the accepted scope: the established local identities and portability diagnostics -> a valid physical nonvanishing/continuation argument for the original unrestricted fixed-plane-wave uniqueness problem.

## Reproducibility

1. Read statement_checks.json and reference_checks.json in their recorded order; they preserve every deduction and reference-context check.
2. Recompute the four orthant moments from integral exp(rt)=-1/r and integral t exp(rt)=1/r². Apply the divergence identity to get the completed cancellation.
3. Substitute the exact phase and spherical coefficients, then use zeta1*zeta2=5/6 and dominated convergence for the anchored residual.
4. Rebuild G and D directly from the complete boundary Green identity before passing to full faces. Do not discard the cap or tails.
5. Differentiate the graph identity twice, apply Helmholtz at0, and apply the coordinate derivative operators to reconstruct H. Integrate the three monomial moments in M exactly.
6. Inspect the original PDF pages, not only extracted text. Existing commands: pdftotext -layout INPUT.pdf OUTPUT.txt; pdftoppm -f 58 -l 58 -scale-to 1800 -png -singlefile INPUT.pdf page58.
7. Check CHECKSUMS.sha256 against the retained artifacts. No floating-point calculation, numerical PDE certificate, downloaded runtime, formal proof, or hidden axiom is a premise. These are exact analytic derivations; there is no numerical computation source required to reproduce them.

Files include verification.json, this RESULT.md, STATE_DELTA.json, DEPENDENCY_GRAPH.mmd, the structured sequential/reference checks, original primary PDFs, rendered visual evidence, and raw retrieval logs in the two independent lanes.

