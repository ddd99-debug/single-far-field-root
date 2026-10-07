# Independent complete-proof verification

Run: `20260908T172442Z_057183c3824b`

Terminal verdict: `PROVED`

Native verification verdict: `correct`. Critical errors: 0. Gaps: 0.

RH_MODE: `AUDIT_RH`.

Allowed history: the user-supplied statement and complete proof, the current verification contract and skills, mathematical primary literature, and evidence freshly produced in this isolated workspace. Prior author verdicts and earlier drafts were not premises. Mathematical helpers were explicitly requested as `gpt-6-astra` with `ultra` reasoning.

## Theorem statement and hypotheses

Fix real k>0, a real unit vector d, three pairwise distinct real centers a_j on a line parallel to d, and three nonzero complex coefficients c_j. The exact field

    U(x) = exp(ik d.x) + sum_{j=1}^3 c_j exp(ik |x-a_j|)/|x-a_j|

has no embedded C1 two-dimensional zero patch away from its centers. Consequently it cannot vanish on a nonempty compact smooth boundary disjoint from those centers. Frequency, direction, incident coefficient one, all nonzero complex source coefficients, and all distinct center heights are retained.

## Audit conclusion

PROVED within the stated three-axial-monopole scope. Sequential verification of the complete proof found no critical errors or gaps. The minimum-vanishing-order argument extracts an analytic zero arc even at singular zeros. The projective cubic is smooth at all torus and boundary points under the stated large-radius condition. With physical parameters fixed, the residual has real part -k/rho+O(rho^-2) after division by 2i. The explicit degree-padded Sylvester determinant, its degree bound, nonvanishing, polynomial Bezout identity and specialization are valid; b1*b2*(1-b1) prevents collapse of the second phase equation. Ax's exact formal theorem was independently checked in the [original ICM proceedings, p. 483](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf), following arXiv theorem search. Its centered-germ application, the nonzero sign-product spatial polynomial, both Nash-arc lemmas and the complete algebraic-exponential finishing argument are valid. The supplied exact polynomial checks and supplementary adjugate/specialization checks passed. No nonsingular phase Jacobian is assumed. This establishes the stated zero-patch exclusion and boundary corollary; it does not resolve the general inverse-obstacle problem. Detailed checks, sources, scripts and logs are retained in results/20260908T172442Z_057183c3824b/.

First unproved or false line: none in the submitted theorem proof.

## Ordered deductions and dependency checks

### Section 1. Statement and scope

Status: checked.

1. Axis-parallel distinct centers and nonzero coefficients are retained exactly.
2. An embedded C1 surface is locally two-dimensional; a nonempty smooth boundary disjoint from the centers contains such a patch.
3. No limiting or physical inverse-obstacle claim is inferred.

### Section 2. Ax's precise theorem and source access

Status: checked.

1. Original ICM volume freshly downloaded from the cited IMU host; printed pages 483-485 independently rendered and read.
2. SF on printed page 483 agrees with the exact formula (2.1), including zero constant terms, Q independence, base C and lower bound m+1.
3. The page states SF follows from Theorem 1; the numerical conjecture S is a separate statement.
4. The exact use in Section 10 and the Annals bibliography were both verified; all source checks are complete.

### Section 3. Coordinates and exact phase equations

Status: checked.

1. An axis parallel to unit d has a single transverse displacement a_perp and distinct real heights A_j; |x-a_j|^2=rho^2+(z-A_j)^2 exactly.
2. On M={rho>0}, all r_j are strictly positive, analytic and algebraic. Hence divisions by r_j, and by nonzero actual v_j, are legitimate.
3. U=p(1+sum v_j), and at real points b_j/v_j equals conjugate(v_j) because b_j=|c_j|^2/r_j^2 and r_j,z,k are real.
4. Differentiating the original U, rather than its normalized value, yields precisely G_rho=p^-1 U_rho and G_z=p^-1 U_z; the incident contributions are +ik and -ik.
5. For two complex columns the real 2x2 rank is at most one iff G_rho conjugate(G_z)-conjugate(G_rho)G_z=0. This determinant condition is valid even at rank zero.
6. Formal conjugation keeps coefficients fixed while replacing v by b/v; it is not conjugation of a complex curve parameter.

### Section 4. Singular-zero analytic arc extraction

Status: checked.

1. A two-dimensional embedded C1 patch cannot be contained in the one-dimensional axis. Off the axis the cylindrical projection has a one-dimensional kernel.
2. Some surface tangent vector therefore projects nontrivially. A C1 coordinate curve in that direction projects to a locally regular embedded arc after restriction.
3. Re U is real analytic and not identically zero: at z=0 the incident real part is one and the three source terms are O(1/rho). Connectedness and the analytic identity theorem imply finite order at every zero.
4. The set of positive finite vanishing orders along an open arc has a minimum attained at a point. All derivatives of order below that minimum vanish everywhere on the arc.
5. Deleting one derivative from a nonzero derivative of minimum order produces g vanishing on the arc with nonzero gradient at the chosen point.
6. The analytic implicit function theorem gives a regular analytic curve. The projected C1 arc is locally open in it since its tangent is nonzero; U consequently vanishes on a regular analytic subarc.
7. Real analytic parametrizations complexify locally, and U restricted to the arc has zero derivative, giving both zero equations and the rank equation with no rank-one assumption.

### Section 5. Cubic expansion and projective smoothness

Status: checked.

1. Multiplication of 1+sum b_j/v_j=0 by XYZ and substitution Z=-1-X-Y yields exactly F in (5.2)-(5.3). On the torus this multiplication is reversible.
2. The projective equation C in (5.4) is the homogenization in the chart S!=0 under v_j=-V_j/S.
3. At a torus singularity the plane constraint's gradient and gradient of 1+sum b_j/v_j are dependent, forcing b_j/v_j^2=tau!=0. The two constraints then force (sum epsilon_j sqrt(b_j))^2=1.
4. Positive b_j and sum sqrt(b_j)<1 exclude every sign pattern, also over C since the only square-root sign choices are epsilon_j=+/-1.
5. On any coordinate side the only points are two coordinate vertices and the side's S=0 point; S=0 contributes no further points. There are three vertices and three side points in total.
6. The gradients at [1:0:0] and [0:1:-1] are (0,-b_3,-b_2) and (b_1-1,b_1,b_1); cyclic permutations cover all six points and are nonzero.
7. Over algebraically closed C, distinct projective plane components of positive degree intersect. Product differentiation makes each intersection singular; a repeated factor is also singular. Therefore a smooth cubic is irreducible, as is the nonempty affine chart F.

### Section 6. Actual fixed-parameter large-radius rank test

Status: checked.

1. At z=A_2 the constants alpha_j=A_2-A_j are fixed and b_j=beta_j s^2/(1+alpha_j^2 s^2) is analytic in s^2. No independent adjustment of b_j is made.
2. At X=T!=0,-1 and s=0, Z=0 is a simple root with derivative -T(1+T). The real analytic implicit function theorem produces the stated even branch.
3. At Z=-b_3, the first and b_3 terms cancel exactly and the remaining b_1,b_2 terms are O(s^4). The derivative stays away from zero, proving Z=-b_3+O(s^4).
4. All v_j are nonzero for sufficiently small positive s; w_1,w_2=O(s^2), w_3=-1+O(s^2), and both phase sums equal -1 exactly.
5. Direct expansion gives m_j^+=ik-s+O(s^2), m_j^-=-ik-s+O(s^2), n_j^+=ik alpha_j s+O(s^2), n_j^-=-ik alpha_j s+O(s^2).
6. Keeping both incident terms yields R=k^2 s(S_v-S_w)-2ik s+O(s^2). On this real branch S_v-S_w=(alpha_1-alpha_2)T+alpha_3-alpha_2+O(s^2).
7. At T=1 the bracket is real, so Re(R/(2i))=-ks+O(s^2)!=0 for all sufficiently small positive s because k>0.
8. The same small s also makes sum sqrt(b_j)<1, hence supplies a smooth irreducible cubic and a torus point where H=XYZ R is nonzero.

### Section 7. Polynomial rank residual, resultant and Nash exceptional set

Status: checked.

1. Expanding the determinant Rcal and multiplying by XYZ gives all three terms and signs in (7.1). Each XYZ/v_l is a polynomial product of the other two variables.
2. After Z substitution, F has separate X,Y degrees at most two, and H at most three. The first H term has total degree at most four; the other terms have total degree at most three.
3. The only contribution to [X Y^3]H is ik(m_2^+-m_3^+). At z=A_2, r_2=rho<r_3 because A_2!=A_3; imaginary parts k rho/r_j therefore differ.
4. At the large-radius sample H really has Y-degree three, while F has Y-degree two and leading coefficient -(X+b_1).
5. F irreducible in C[X,Y] and positive Y-degree implies irreducibility over C(X) by Gauss's lemma. Its nonzero value of H at a point on F rules out F dividing H, so their true-degree Sylvester resultant is nonzero over C(X).
6. The displayed five rows represent Y^2 F,YF,F,YH,H in the monomial basis Y^4,...,1. The adjugate provides a polynomial combination giving the determinant times 1, with no coefficient divisions. Thus the Bezout identity survives every specialization and every degree drop.
7. Every determinant summand has three F coefficients and two H coefficients, giving X-degree at most 3*2+2*3=12.
8. Coefficients are globally analytic Nash functions on M; fixed complex conjugate constants do not enlarge their algebraic dependence. Their real and imaginary parts are real Nash.
9. The real sum of squared coefficient parts is positive at the large-radius sample and (1-b_1)^2 is nonzero there. Hence D is a single nonzero global analytic Nash function; D!=0 implies b_1!=1 and a nonzero specialized polynomial R.

### Section 8. Lemma 1: nonzero Nash zero set

Status: checked.

1. Every analytic Nash function is algebraic over R(rho,z). Its irreducible minimal polynomial has nonzero constant coefficient unless the function itself is zero.
2. Clearing all rational-function denominators produces a polynomial relation with a nonzero polynomial constant term.
3. The cleared relation is an identity on a nonempty open subset and extends to all connected M by real analyticity. At any zero of the Nash function its constant term vanishes.

### Section 8. Lemma 2: polynomial zero arc has a Nash subarc

Status: checked.

1. Composition of the finite factorization with a connected analytic parametrization is a product of analytic functions identically zero; one factor is therefore identically zero.
2. A real irreducible factor is geometrically square-free in characteristic zero, even if it splits into conjugate complex factors.
3. A square-free plane curve over C has only finitely many affine singular points: each component has a nonzero partial of lower degree, and distinct components have only finitely many intersections.
4. The regular nonconstant real arc cannot be contained in a finite set, so it contains a nonsingular real point of the curve.
5. At that point an implicit polynomial graph is analytic and algebraic. The original regular arc is open in this graph locally, giving a nonconstant Nash subarc with the same zero identity.

### Section 9. Specialization and algebraicity on the actual curve

Status: checked.

1. Analytic D composed with the arc is either identically zero, invoking both lemmas, or nonzero at some point, permitting restriction to a D!=0 subarc.
2. Local meromorphic germs form a field. K=C(rho(t),z(t)) is generated by two elements, so trdeg_C K<=2 even when the analytic parametrization is transcendental.
3. Adjoining each r_j is algebraic because its square lies in K. All F,H,R coefficients are rational expressions in these germs and fixed complex constants, hence lie in K'.
4. Actual phase germs are holomorphic and nonzero at the base point. Their real identities extend holomorphically; formal conjugates are b_j/v_j, not parameter conjugates.
5. A coefficient a_nu nonzero at the real base point is a nonzero germ, so R in K'[X] is not the zero polynomial. The universal Bezout identity forces R(v_1)=0 and v_1 is algebraic.
6. F(v_1,Y) cannot vanish identically: its leading coefficient either is nonzero or v_1=-b_1, in which case its constant coefficient is b_1 b_2(1-b_1), a nonzero germ.
7. Thus v_2 is algebraic over K'(v_1), and v_3=-1-v_1-v_2 is algebraic as well. No genericity or nonsingular phase Jacobian enters this specialization.

### Section 10. Ax specialization and explicit spatial polynomial

Status: checked.

1. h_j=ik(r_j-z) belongs to K'; e^(h_j)=r_j v_j/c_j is algebraic over K' since c_j!=0. The field generated by the three h_j and exponentials consequently has transcendence degree at most two.
2. Subtracting h_j(0) gives Taylor series in t C[[t]]; adjoining or subtracting constants and multiplying exponentials by nonzero constants leaves this field unchanged.
3. Conditional on the verified SF source, Q-linear independence of all three centered series would force transcendence degree >=4. Its negation gives a single fixed q in Q^3\{0} whose centered combination vanishes.
4. Dividing by ik is legitimate since k>0. The resulting constant B in sum q_j(r_j-z)=B is real, by evaluation on the real arc.
5. Treating the three radicals first as independent formal indeterminates, the eight-factor product is invariant under each sign flip. Only even radical powers remain. Substitution of quadratic squares yields a real polynomial of total degree <=8.
6. The all-positive factor vanishes on the zero arc.
7. If any factor vanished identically on M, the large-rho expansion at every fixed z first gives sum epsilon_j q_j=0, then Qz+B=0 for all z, so Q=B=0.
8. The 1/rho coefficient next gives sum epsilon_j q_j A_j=0 and sum epsilon_j q_j A_j^2=0. Together with the zeroth moment, distinct A_j give an invertible 3x3 Vandermonde matrix and contradict q!=0.
9. None of the eight analytic factors is identically zero. The analytic functions on connected M have no zero divisors, so their product polynomial is nonzero. Lemma 2 therefore supplies a Nash zero subarc.

### Section 11. Algebraic-exponential independence and conclusion

Status: checked.

1. Finitely many algebraic meromorphic germs lie in a common finite algebraic function-field extension; its smooth projective normalization is a compact connected curve on which all relevant phases and coefficients are single-valued meromorphic.
2. From any relation among distinct phase classes choose a relation of minimum positive length over the algebraic meromorphic coefficient field. A one-term relation is impossible.
3. Dividing by the last nonzero term gives 1+sum b_j e^(g_j)=0 with all b_j nonzero and each g_j a nonconstant phase difference.
4. Differentiation with respect to a nonconstant meromorphic coordinate keeps coefficient derivatives meromorphic on the same compact curve and removes the constant term. If any new coefficient were nonzero it would give a shorter relation, contradicting minimality.
5. Hence db_j/b_j=-dg_j as meromorphic one-forms. A logarithmic differential has only simple poles; a nonconstant meromorphic g_j has a pole on a compact curve and dg_j has order at least two there. This contradiction proves independence.
6. A Nash subarc can be parametrized by the nonconstant coordinate of its algebraic implicit graph. Its rho,z,r_j and c_j/r_j are algebraic meromorphic germs in this parameter.
7. Grouping the four phases ikz,ikr_j by constant differences, independence makes each class coefficient vanish. The incident coefficient is one, so its class must include at least one source.
8. On the real arc, membership in the incident class is precisely r_j-z=b_j^* for a real constant. No modulo-2pi ambiguity changes this constant-difference assertion.
9. The incident-class identity is a rational function in z with constant term one. The corresponding rational function of an independent variable tends to one at infinity and is therefore nonzero, regardless of repeated b_j^* values or cancellations.
10. If z were nonconstant on a connected real subarc, its image would contain an interval, impossible for the zero set of this rational function. Thus z is constant.
11. One source in the class then has constant r_j; the defining square relation and rho>0 force rho constant. This contradicts the regular nonconstant meridian subarc and rules out the original surface.

### Section 12. Scope, assumptions and accompanying computation

Status: checked.

1. The conclusion is exactly the coefficient-one finite-source theorem, with no extension to the original physical inverse-obstacle problem.
2. Strict positivity of k is used for the nonzero fixed-radius residual and division by ik. The three positive beta_j come from the three nonzero coefficients. Axis-parallel geometry is used for azimuthal independence and the height-distance equations.
3. Pairwise distinct heights are used in the actual Y-degree test (A_2!=A_3) and in the three-moment Vandermonde contradiction.
4. All stated substantive hypotheses have identified uses; no unused assumption indicates a missing proof step.
5. Historical NOT_RUN and frozen-draft statements are administrative assertions, not dependencies of this proof. No claim status is promoted in canonical project state.

### Section 12. Accompanying exact computations

Status: checked.

1. The supplied Fraction script was transcribed (docstring provenance added) and run using the sole authorized installed interpreter; every assertion passed.
2. The supplementary universal adjugate computation passed: displayed 5x5 matrix gives R=A F+B H over the independent coefficient ring, symbolic common finite roots force R=0, and H-only as well as simultaneous degree drops preserve the identity.
3. Both scripts and raw outputs were read and checked by the root auditor; none substitutes for the analytic argument or Ax's theorem.

## External source verification

### Section 2, applied in Section 10

For m>=1 and f_1,...,f_m in t C[[t]] linearly independent over Q, trdeg_C C(f_1,...,f_m,exp(f_1),...,exp(f_m)) >= m+1.

Source: [primary record](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf).

Built-in web search was used after theorem search. Built-in PDF open returned an internal error; direct original-host download succeeded. Fresh Poppler OCR and rendered PDF pages 521-523 (zero-based 520-522) were independently inspected. The first page shows >= n+1, not > n+1, and states SF follows from Theorem 1.

Ax defines dim_E F as field transcendence degree. SF uses one-variable zero-constant formal power series t C[[t]], rational linear independence, ordinary formal exponentials and base field C. It is a consequence of a stated theorem, distinct from numerical Schanuel S earlier on the page.

The proof's centered holomorphic germs h_j-h_j(0) are such formal series. Their exponentials differ by nonzero complex constants from e^(h_j), preserving the field and its <=2 bound. If all three were Q-linearly independent SF would give >=4. Negation gives fixed rational coefficients with zero centered sum; division by nonzero ik and evaluation on the real arc gives real B. No differential closure of K' or phase-Jacobian assumption is needed.


### Section 2. Annals bibliographic record

James Ax, On Schanuel's conjectures, Annals of Mathematics 93 (1971), pp. 252-268, DOI 10.2307/1970774.

Source: [primary record](https://annals.math.princeton.edu/1971/93-2/p03).

Official publisher record read; full Annals article not read or claimed to have been read.

Publisher title, author, volume, pages, year and DOI match. The abstract identifies proved differential-algebraic exponential results. The exact SF theorem was verified directly in the ICM primary source instead.


### Sections 4,5,7,8,11. Standard background dependencies

Each is used in its ordinary analytic or characteristic-zero algebraic setting. The derivative and polynomial calculations needed for each specialization were reconstructed in the statement checks. No further external-paper theorem is cited or used; the algebraic-exponential independence assertion is proved in Section 11 itself.

- Real analytic identity and implicit function theorems on a connected open domain
- One-dimensional C1 inverse function theorem
- Positive-degree projective plane components intersect over C; finite affine intersections without common factors
- Characteristic-zero square-freeness and finite singular locus for reduced plane curves
- Gauss's lemma and Sylvester resultant common-factor criterion at true degrees
- Universal polynomial adjugate identity for specialization
- Smooth projective normalization of a one-variable algebraic function field
- A meromorphic function without poles on a compact connected curve is constant

## Independent supplementary reviews

The root reconstructed the full proof in textual order. The supplementary algebra review covered Sections 5, 6, 7 and 9; the supplementary analytic review covered Sections 3, 4, 8, 10 and 11. Both reported empty error and gap lists. The root separately discharged their incoming dependencies and read their reports, source code and raw outputs. Acceptance rests on these checked deductions and source evidence, not on agreement among reviewers.

- [Algebra report](algebra_audit/RESULT.md)
- [Analytic report](analytic_audit/REPORT.md)
- [Exact polynomial output](algebra_audit/POLYNOMIAL_CHECK_OUTPUT.txt)
- [Exact padded Sylvester output](algebra_audit/PADDED_SYLVESTER_OUTPUT.txt)

## Reproducibility

From this run directory, execute the existing authorized interpreter only:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'algebra_audit/check_polynomial_identities.py'
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'algebra_audit/check_padded_sylvester.py'
```

Both scripts use exact fractions.Fraction arithmetic from the standard library. The universal fixed-physical-parameter asymptotic argument is checked analytically; it is not inferred from a numerical sample. There is no numerical certificate claim.

The original ICM PDF is preserved under literature/. Its downloaded size is 47,490,685 bytes. Reproduce the text and images using the installed Poppler tools:

```powershell
& pdftotext -f 521 -l 523 -layout 'literature/ICM1970.1.ocr.pdf' 'literature/ax_icm_pp483_485.txt'
& pdftoppm -f 521 -l 523 -r 115 -png 'literature/ICM1970.1.ocr.pdf' 'literature/ax_icm'
```

The three rendered pages were visually inspected. The printed SF inequality on p. 483 reads >= n+1; OCR drops the equality stroke. The Annals publisher record was inspected for bibliography; its full article was not claimed as read.

The source, detailed record snapshots, executable checks and reports are covered by CHECKSUMS.sha256. Rebuilding this audit packet uses build_audit_packet.py; it aggregates existing verification records and does not parse the proof or manufacture mathematical findings.

## Scope limitations and authority

This is an independent paper-proof audit of the exact three-source axial theorem. No Lean proof or axiom audit was performed or claimed. There is no conclusion about nonparallel center axes, noncollinear centers, general multipoles, infinitely many sources, or general physical inverse-obstacle uniqueness. The original full problem remains open in the supplied scope statement.

All new files are inside the isolated verification workspace. No installation, runtime replacement, branch manipulation, canonical-state promotion, publication, merge or Goal-status action was performed. STATE_DELTA.json reports this lane's finding only.

Done conditions: the complete proof and its external dependency were checked; all findings were persisted; the strict JSON was validated and written with write_verification_output; required lane artifacts and reproducibility evidence are present.
