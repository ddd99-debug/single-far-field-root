# G-001 theorem and hypothesis instantiation map

The records below cover every load-bearing lemma or theorem.  Packet
citations are not load-bearing; all mathematical records use
`COMPLETE_DERIVATION`.

## Record TOP-SELF-001

```text
RESULT_ID = TOP-SELF-001
EXACT_STATEMENT = If D1,D2 are bounded and H=(R^3\closure(D1)) intersect (R^3\closure(D2)), then H is open, its connected components are open, there is exactly one unbounded component G_infinity, and for any ball B_R containing closure(D1 union D2), R^3\closure(B_R) is contained in G_infinity.
EXACT_HYPOTHESES = D1,D2 are bounded open subsets of R^3; closures are taken in R^3.
EVIDENCE_MODE = COMPLETE_DERIVATION
EVIDENCE_PATH_OR_PACKET_MEMBER = G001_EXACT_STATEMENT.md
SOURCE_SHA256 = b334b9f6dec67d3eb8b62708f710316d8c0a05ab831be0cae988338859f49f6b
EXACT_LOCATION = "Common domain", equations (1)--(2)
PROJECT_OBJECT = H=G_D1 intersect G_D2; G_infinity=its unbounded connected component; E_R=R^3\closure(B_R)
HYPOTHESIS_BY_HYPOTHESIS_INSTANTIATION = Charter admissibility makes each D_j bounded. Complements of their closed closures are open. Boundedness gives one R containing both closures. E_R is connected, unbounded, and contained in H. Any unbounded H-component meets E_R, so component disjointness makes that component unique.
CONCLUSION_USED = G_infinity is open and connected and E_R is contained in G_infinity.
SCOPE_NOT_USED = No obstacle connectedness, boundary connectedness, nesting, smoothness, convexity, symmetry, or bounded-component claim.
```

## Record LIN-SELF-001

```text
RESULT_ID = LIN-SELF-001
EXACT_STATEMENT = On a common PDE domain, the complex difference of two H^1_loc solutions of (Delta+k^2)u=0 is an H^1_loc solution; the difference of two outgoing fields is outgoing; and in the same FF1 convention its far field is the complex difference of the two far fields.
EXACT_HYPOTHESES = Both fields solve the same constant-coefficient Helmholtz equation at the same real k>0 on the common domain; both satisfy the same linear Sommerfeld condition and FF1 normalization.
EVIDENCE_MODE = COMPLETE_DERIVATION
EVIDENCE_PATH_OR_PACKET_MEMBER = G001_EXACT_STATEMENT.md
SOURCE_SHA256 = b334b9f6dec67d3eb8b62708f710316d8c0a05ab831be0cae988338859f49f6b
EXACT_LOCATION = "G001-A" and "G001-B", equations (6)--(9)
PROJECT_OBJECT = w=u_D1^s-u_D2^s on G_infinity
HYPOTHESIS_BY_HYPOTHESIS_INSTANTIATION = Both scattered fields use the authority-fixed k and are defined on G_infinity. Subtraction commutes with Delta+k^2, with r(partial_r-ik), and with the FF1 leading-coefficient limit. The assumed data equality is pointwise complete complex equality for every observation direction.
CONCLUSION_USED = w is a complex radiating Helmholtz solution and w^infinity=0.
SCOPE_NOT_USED = No phaseless data, approximate equality, several incidences, changed normalization, or obstacle boundary condition for w.
```

## Record SH-SELF-001

```text
RESULT_ID = SH-SELF-001
EXACT_STATEMENT = Restrictions of homogeneous harmonic polynomials give a complete orthogonal decomposition of L^2(S^2) into the degree-n spherical harmonics, with -Delta_S2 eigenvalue n(n+1); a smooth spherical trace has a series converging in every finite Sobolev norm.
EXACT_HYPOTHESES = Unit sphere S^2 with its surface measure; complex-valued L^2 functions, and smoothness for the strengthened convergence statement.
EVIDENCE_MODE = COMPLETE_DERIVATION
EVIDENCE_PATH_OR_PACKET_MEMBER = G001_RELLICH_COMPONENT.md
SOURCE_SHA256 = c873fcd678a649c42d16de9f42ef26ae5537d99da4ae299d5f1967e3cf9b5dec
EXACT_LOCATION = Section 2, equations (R3)--(R5), including the Fischer-decomposition and polynomial-density argument
PROJECT_OBJECT = The trace omega -> w(r,omega) for each r>R
HYPOTHESIS_BY_HYPOTHESIS_INSTANTIATION = AN-SELF-001 makes the exterior trace smooth. The Euclidean polar Laplacian supplies the eigenvalue. Fischer decomposition reduces coordinate polynomials to harmonic restrictions; the explicit lattice approximation argument makes those polynomials dense; orthogonality and Gram--Schmidt give the stated basis.
CONCLUSION_USED = Coefficientwise radial ODEs are legitimate, and vanishing of all spherical coefficients reconstructs a zero trace.
SCOPE_NOT_USED = No finite-mode truncation, numerical completeness claim, or unproved interchange of the far-field limit with an infinite series.
```

## Record RAD-SELF-001

```text
RESULT_ID = RAD-SELF-001
EXACT_STATEMENT = For every integer n>=0 and real z>0, the two explicitly defined finite sums H_n^+ and H_n^- solve z^2 H''+2z H'+(z^2-n(n+1))H=0; have W(H_n^+,H_n^-)=-2i/z^2 under W(f,g)=fg'-f'g; obey the derived n=0,1 formulas and three-term recurrence; form a basis for every solution on an interval in z>0; and have the stated fixed-n leading and differentiated asymptotics with outgoing phase (-i)^(n+1), incoming phase i^(n+1), and FF1 factor 1/k after z=kr.
EXACT_HYPOTHESES = n is a nonnegative integer; z>0; k>0 for the change z=kr; all coefficient sums are finite.
EVIDENCE_MODE = COMPLETE_DERIVATION
EVIDENCE_PATH_OR_PACKET_MEMBER = G001_RELLICH_COMPONENT.md
SOURCE_SHA256 = c873fcd678a649c42d16de9f42ef26ae5537d99da4ae299d5f1967e3cf9b5dec
EXACT_LOCATION = Section 3, equations (R8)--(R15)
PROJECT_OBJECT = The two radial modes for each projected coefficient a_nm in equation (R7)
HYPOTHESIS_BY_HYPOTHESIS_INSTANTIATION = The coefficient ratio in (R8b) cancels every power in the radial ODE for arbitrary n. Real-axis conjugation gives the incoming equation. The finite Laurent leading terms and the exact Wronskian differential identity give -2i/z^2. A factorial identity including all endpoint coefficients proves the retained recurrence. The nonzero initial-data determinant plus the written integral argument gives unique decomposition. Direct finite differentiation and z=kr give the phase, 1/k, and Sommerfeld residuals.
CONCLUSION_USED = Every a_nm has a unique outgoing/incoming decomposition; Sommerfeld removes its incoming coefficient; FF1 identifies its outgoing coefficient as b_nm=(-i)^(n+1)c_nm/k.
SCOPE_NOT_USED = No named special-function fact, external citation, symbolic check, finite-mode calculation, uniform-in-n assertion, or exterior boundary condition.
```

## Record AN-SELF-001

```text
RESULT_ID = AN-SELF-001
EXACT_STATEMENT = Every complex distributional solution of (Delta+k^2)u=0 on an open subset of R^3 is represented by a real-analytic function there.
EXACT_HYPOTHESES = Omega open; k>0 (the proof in fact permits any fixed complex constant k^2); u is a distributional solution.
EVIDENCE_MODE = COMPLETE_DERIVATION
EVIDENCE_PATH_OR_PACKET_MEMBER = G001_UCP_COMPONENT.md
SOURCE_SHA256 = 296b531cbe1530ff580ed243990fb114fa63ee9eccaf77ac4d6ffbe5c075c6aa
EXACT_LOCATION = "AN-SELF-001", equations (A1)--(A10)
PROJECT_OBJECT = w on G_infinity and w restricted to E_R
HYPOTHESIS_BY_HYPOTHESIS_INSTANTIATION = G_infinity and E_R are open. The difference field belongs to H^1_loc and hence to distributions. Complex linearity gives the distributional Helmholtz equation. A cutoff has commutator support separated from the observation ball; convolution with the explicitly verified fundamental distribution gives an analytic parameter pairing.
CONCLUSION_USED = w is smooth for the spherical expansion and real analytic for interior continuation.
SCOPE_NOT_USED = No analytic obstacle boundary, boundary regularity theorem, boundary UCP, or continuation through an obstacle.
```

## Record REL-SELF-001

```text
RESULT_ID = REL-SELF-001
EXACT_STATEMENT = A complex H^1_loc Helmholtz solution on E_R={|x|>R} satisfying the outgoing Sommerfeld condition and the FF1 far-field limit, with identically zero FF1 far field, vanishes on E_R.
EXACT_HYPOTHESES = R>0; k>0; distributional homogeneous Helmholtz equation on E_R; L^2 Sommerfeld radiation; FF1 far-field convergence; zero far-field coefficient.
EVIDENCE_MODE = COMPLETE_DERIVATION
EVIDENCE_PATH_OR_PACKET_MEMBER = G001_RELLICH_COMPONENT.md
SOURCE_SHA256 = c873fcd678a649c42d16de9f42ef26ae5537d99da4ae299d5f1967e3cf9b5dec
EXACT_LOCATION = REL-SELF-001 and Sections 1--6, equations (R1)--(R23)
PROJECT_OBJECT = v=w restricted to E_R
HYPOTHESIS_BY_HYPOTHESIS_INSTANTIATION = TOP-SELF-001 places E_R inside the common PDE component. LIN-SELF-001 supplies the PDE and radiation condition. Equality of complete complex FF1 data gives zero far field. SH-SELF-001 supplies the convergent coefficient expansion. RAD-SELF-001 supplies the exact general-n finite-sum radial basis, its unique decomposition, phase, differentiated residuals, and (-i)^(n+1)/k FF1 coefficient. Sommerfeld kills every incoming coefficient, and the zero far field kills every outgoing coefficient.
CONCLUSION_USED = w=0 on R^3\closure(B_R), the G001-D open zero set.
SCOPE_NOT_USED = No trace or boundary condition on partial B_R, partial D1, or partial D2; no FF2 factor; no conclusion inside the ball.
```

## Record UCP-SELF-001

```text
RESULT_ID = UCP-SELF-001
EXACT_STATEMENT = If a complex H^1_loc Helmholtz solution on a connected open set vanishes on a nonempty open subset, then it vanishes throughout that connected open set.
EXACT_HYPOTHESES = Omega open and connected; fixed k>0; distributional homogeneous Helmholtz equation; nonempty open zero set.
EVIDENCE_MODE = COMPLETE_DERIVATION
EVIDENCE_PATH_OR_PACKET_MEMBER = G001_UCP_COMPONENT.md
SOURCE_SHA256 = 296b531cbe1530ff580ed243990fb114fa63ee9eccaf77ac4d6ffbe5c075c6aa
EXACT_LOCATION = "UCP-SELF-001", equations (U1)--(U2), followed by "G001-E instantiation"
PROJECT_OBJECT = Omega=G_infinity; u=w; zero set E_R
HYPOTHESIS_BY_HYPOTHESIS_INSTANTIATION = TOP-SELF-001 makes G_infinity open and connected. LIN-SELF-001 supplies H^1_loc and the PDE. REL-SELF-001 supplies the nonempty open zero set E_R inside that same component. AN-SELF-001 proves analyticity rather than assuming it. The all-derivatives-zero set is nonempty, relatively closed, and relatively open.
CONCLUSION_USED = w=0 everywhere in G_infinity.
SCOPE_NOT_USED = No boundary UCP, strong UCP for variable coefficients, crossing of either obstacle, or statement about bounded common-exterior components.
```

## Record TOTAL-LIN-001

```text
RESULT_ID = TOTAL-LIN-001
EXACT_STATEMENT = If u_1^s=u_2^s on a set and both total fields use the identical incident field u^i, then u_1=u_2 on that set.
EXACT_HYPOTHESES = u_j=u^i+u_j^s with the same function u^i for j=1,2.
EVIDENCE_MODE = COMPLETE_DERIVATION
EVIDENCE_PATH_OR_PACKET_MEMBER = G001_EXACT_STATEMENT.md
SOURCE_SHA256 = b334b9f6dec67d3eb8b62708f710316d8c0a05ab831be0cae988338859f49f6b
EXACT_LOCATION = "G001-F", equation (13)
PROJECT_OBJECT = u^i(x)=exp(ik x dot d) with coefficient one; set=G_infinity
HYPOTHESIS_BY_HYPOTHESIS_INSTANTIATION = The charter fixes one k, one d, and the same coefficient-one incident plane wave before the two obstacles are compared. UCP-SELF-001 has already established equality of the scattered fields.
CONCLUSION_USED = u_D1=u_D2 in G_infinity.
SCOPE_NOT_USED = No cancellation between different incidences and no obstacle-equality conclusion.
```

## Dependency order

\[
\text{TOP-SELF-001}+\text{LIN-SELF-001}
\longrightarrow
\text{AN-SELF-001}+\text{SH-SELF-001}+\text{RAD-SELF-001}
\longrightarrow
\text{REL-SELF-001}
\longrightarrow
\text{UCP-SELF-001}
\longrightarrow
\text{TOTAL-LIN-001}.
\]

There is no circular dependence: AN-SELF-001 is a local regularity proof
independent of UCP-SELF-001, while UCP uses the already-completed Rellich
open zero set.
