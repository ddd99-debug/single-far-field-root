# R1 frozen initial nonauthor reconstruction

Terminal verdict: PROVED

Object: T032/candidate001, the eight-file validation object bound in INPUT_BINDING.json. This verdict concerns the scoped response theorem under its declared dependency boundary. It is a native mathematical review, not service acceptance, a matching theorem, or an original CB/SC terminal result.

FIRST unsupported implication: NONE within that complete dependency boundary.

A necessary scope qualification is explicit: G is the connected own exterior required by DEPENDENCIES.md line 7 and used in PROOF.md lines 24, 126, 128 and 163. STATEMENT.md line 5 explicitly says connected material but should repeat connected own exterior if circulated independently. Merely connected material does not imply a connected full fluid complement. This review does not silently extend the theorem to trapped fluid components, nor select an unbounded component while discarding other walls. The connected-exterior assumption is already in the supplied validation object; it is not a new reviewer repair.

## 1. Exact clauses and exposure boundary

The complete original STATEMENT.md is reproduced verbatim in the appendix. Its clauses were checked as follows:

- Lines 5–9: the coefficient-one plane p, obstacle-outward normal, complete outgoing operators, 4 pi far-field normalization, and compact complex-angle norm.
- Lines 11–20: a nonzero-q patch, real a and phi, nonzero supported divergence r, real h_N and g_N, and outgoing W_N.
- Lines 22–31: strictly positive superalgebraically small m_N; t_N = sqrt(N m_N), epsilon_N = m_N; a single actual real graph; preservation of existing topology/connectivity; convergence in every fixed geometry seminorm; the nonzero complete response with coefficient i/4.
- Lines 33–37: exclusion from the EXACT smooth real single-wall derivative image, without a claim about its closure.
- Lines 39–43: strictly nested, positively separated A and fixed B; a separate X-based amplitude; complete value and same-oriented normal convergence; nonzero limiting Cauchy data.
- Line 45: the actual fixed-B mismatch expansion and its explicit exclusion of joint moving-wall matching, a cone theorem, or an equal-data endpoint.

I read every line of STATEMENT.md, PROOF.md, DEPENDENCIES.md, both bindings and all three supplied mathematical extracts. READ_SCOPE.json records actual inclusive intervals and hashes. All seven hashes and lengths listed by FROZEN_BINDING.json matched independently. The original historical files were NOT opened: their original hashes and extraction intervals remain supplied provenance, whereas the derived extract bytes were independently hashed and read in full.

No other reviewer report, current RESULT, original report verdict header, root opinion, or service verdict was read. No public source body was read or needed. There is no external-content upload. Backend identity is UNKNOWN; gpt-6-astra/max is the requested pair, not a tested identity.

## 2. Fixed physical problem, source and shape chart

For real rho the specified collar map Psi_rho is Id plus a compactly supported extension bounded from C1(Gamma) to W1,infinity. A sufficiently small derivative norm makes it an ambient diffeomorphism, equal to the identity outside that collar. Smooth rho gives a smooth map. Hence the construction moves the entire material and its complement by one map; it cannot add an untracked wall or change connectivity.

On O = B_R minus closure(D), with zero inner trace, the pulled total field is determined by

    A(rho)[u,v] = integral C_rho grad u . grad conjugate(v)
                 - k^2 integral J_rho u conjugate(v)
                 - <Lambda_R Tr u, Tr v>,
    A(rho)u = l_p,
    l_p(v) = <(partial_r - Lambda_R)p, Tr v>.

Both determinant/mass and inverse-metric terms occur. The full outgoing sphere map is used, and the RHS is the original nonzero plane-wave RHS, fixed because Psi is identity near the sphere. This is the correct condition for a total field: it is not the homogeneous outgoing condition on U.

The comparison with the exterior Laplace sphere map gives a coercive reference form. Compactness of the volume perturbation and of the lower-order sphere-map difference makes A(0) Fredholm of index zero. A homogeneous kernel element extends to an outgoing field with zero entire obstacle trace. Its imaginary flux vanishes; Rellich and continuation in connected G kill the kernel. This establishes the fixed inverse without assuming an interior Dirichlet spectral gap.

Complexifying the C1 parameter uses det and inverse matrices with transpose, not conjugate transpose. The coefficients are analytic into L-infinity, so A(rho) is analytic as a bounded operator X0 to X0*. The Neumann-series inverse is bounded on a fixed small ball. This proves the needed third-order forward Taylor estimate in the C1 norm. It is not a matching inverse, and its constants need not be uniform across different base geometries.

All Eulerian variations are outgoing; the underlying total field is not. The incident coefficient remains one at every step.

## 3. Observation norms and complete kernels

For a scattered trace f on the fixed outer sphere, the representation is

    F(zeta) = integral [ f partial_n exp(-ik zeta.x)
                        - exp(-ik zeta.x) Lambda_R f ].

This sign agrees with the exterior representation Df - S Lambda f for an obstacle-outward normal. It also agrees with the normalization E[z] = exp(ikr) T[z]/(4 pi r) + O(r^-2).

Writing zeta = a + i b, the characteristic equations give a.b = 0 and |a|^2 = 1 + |b|^2. Thus K_sigma is compact. Exponentials and all their fixed boundary derivatives are uniformly bounded there. Sobolev duality therefore gives a bounded map from H1/2 sphere traces into the supremum observation norm. Composition with the weak inverse gives the claimed bounds on DF, D2F and the cubic remainder. Because sigma > 0 provides a complex neighborhood of the real sphere in the characteristic manifold, Cauchy estimates give every fixed real angular C^m bound. This uses complete far fields, with no modal cutoff.

For fixed B, choose the A-offset surface and graph support strictly inside B and away from the observation collar K. If the real clearance is delta and eta < delta/2, then for a source point y0 on the offset surface,

    Re[(x+i y-y0).(x+i y-y0)] = |x-y0|^2 - |y|^2 > 0.

Consequently the selected square-root branch of the outgoing fundamental solution is holomorphic on a neighborhood of K_eta^C. The complete outgoing representation on the fixed offset surface is bounded there by its H1/2 trace. The deformation is identity near that surface, making this trace a bounded observation of the pulled H1 solution.

It follows that the same cubic estimate holds for the product norm X consisting of Y_sigma and the complex-collar supremum. On a smaller real collar, complex Cauchy estimates bound every spatial derivative. Composing with fixed smooth B charts and its fixed normal gives both value and normal C^m norms for each fixed m. B need not be analytic.

The outgoing boundary-to-far-field kernel is smooth in the wall variable and holomorphic in complex angle. One can obtain it from the normal response to exp(-ik zeta.x): compact-parameter smooth boundary data, the fixed inverse, and fixed-boundary elliptic regularity give uniform wall seminorms. Such incidences are mathematical kernel tests, not changes to the physical p. The separated near-field Poisson kernel has the same smooth wall dependence; the offset-surface representation supplies its holomorphic observation extension. Uniformity on the compact observation sets justifies testing a weak wall limit uniformly in Y_sigma and X.

Differences of fields for two shapes are evaluated only on the common observation fluid and at infinity. No claimed X convergence evaluates U_A_N in its own solid or asserts convergence on points lost from the common fluid.

## 4. Exact compensated second jet

For the path rho(t) = t h + t^2 g/2, differentiate the complete moved zero-wall trace. With base normal held fixed in this chart,

    W|Gamma = -h q,
    Z|Gamma = -2h partial_nu W - h^2 partial_nunu U - g q.

The whole trace U|Gamma is zero. The boundary form of the Helmholtz equation therefore gives partial_nunu U = -H q. Since W = -E_D(qh),

    Z|Gamma = 2h Lambda_D(qh) + H h^2 q - gq.

Substituting the actual real acceleration gives exactly

    Z|Gamma = 2i h Im(conjugate(q) Lambda_D(qh)) / conjugate(q).

The factor, conjugation and curvature sign are correct. The real acceleration removes the source-parallel second-jet component; it does not prescribe a free complex boundary load. In particular it uses the complete Lambda_D, including its imaginary part. Compact support strictly inside the nonzero-q patch makes the divided expressions smooth and extendible by zero. Other normal zeros are neither divided by nor removed.

The pulled-domain derivation justifies these identities without sampling an actual physical solution in a solid segment. There is no missing independent normal-rotation or surface-area forcing in this Dirichlet trace identity.

## 5. Complete exterior decomposition and commutator sign

Let Lambda+ and Lambda- be the outgoing and incoming exterior maps. The boundary-integral identity is

    S+ Lambda+ = -I/2 + K0+.

The single layer has principal symbol 1/(2|xi|), while the smooth-surface double-layer trace has order -1. An elliptic parametrix therefore gives Lambda+ of classical order one with principal symbol -|xi|. This argument requires no invertible single layer at an interior resonance.

Subtracting the corresponding incoming identity gives

    S+(Lambda+ - Lambda-)
      = (K0+ - K0-) - (S+ - S-)Lambda-.

The difference fundamental solution is i sin(k|x-y|)/(2 pi |x-y|), smooth through the diagonal, including the needed normal derivatives. The RHS is smoothing, and applying a parametrix makes Lambda+ - Lambda- smoothing. Real coefficients imply Lambda- = conjugate(Lambda+) entrywise. Reciprocity makes the real and imaginary parts real symmetric operators. Thus

    Lambda = L + iK,   L^T = L,   K^T = K,
    L in Psi^1 with principal -|xi|,   K smoothing.

The radiation part is retained, not declared zero. As a normalization check, its quadratic flux for the packet's T convention is k ||Tz||_L2(S2)^2/(16 pi^2). This check is consistent with the incoming/outgoing argument and is not needed as a new premise.

For q = u + i v, direct multiplication yields

    A_q = Im(conjugate(q) Lambda(q .)) = C + R,
    C = M_u L M_v - M_v L M_u,
    R = M_u K M_u + M_v K M_v.

C is exactly skew-transpose and R is smoothing. With D = -i partial,

    sigma_0(C) = i hat(xi).(u grad v - v grad u) = i hat(xi).J.

For any real smooth test b,

    integral b h C h = (1/2) integral h [M_b,C] h.

The commutator symbol is

    sigma_-1([M_b,C])
      = -i^(-1) partial_xi(i hat(xi).J).grad b
      = -|xi|^-1 grad b . (I-hat(xi) tensor hat(xi))J.

The minus sign is correct. Lower symbols and coordinate-density terms contribute only at order -2 after the commutator; they cannot alter this coefficient.

## 6. The two weak-limit halves and the Taylor half

Apply the order-minus-one oscillatory expansion to both signs of a exp(iN phi). The leading symbol is even in xi. In the real cosine quadratic form, the two nonoscillatory products contribute the average 1/2; products with phase plus or minus 2N phi are nonstationary. Exact transposition supplies a separate factor 1/2.

Consequently

    N integral b h_N A_q h_N
       = -(1/4) integral grad b .
           [a^2 |grad phi|^-1 (I-e tensor e)J] + O_b(N^-1)
       =  (1/4) integral b r + O_b(N^-1).

The smoothing R contribution is superalgebraically small by integration by parts against its smooth kernel. It was not omitted from g_N or the exact jet. The error is uniform for bounded families of test seminorms, and complex tests follow by linearity.

Testing with the complete observation kernel divided by conjugate(q), with a cutoff equal to one on the control support, gives

    N Z_N^infinity -> (i/2) T_D[r/conjugate(q)].

The same statement holds for the full outgoing observation in X. Repeated nonstationary integration by parts also gives ||W_N|| = O(N^-L) for every fixed L in the chosen observation norm. These are uniform whole-kernel estimates; wall sidebands still exist and have not been discarded.

Finally the physical Taylor expansion contains t^2 Z_N/2. This additional Taylor factor 1/2 converts i/2 into the claimed i/4. The two weak-limit factors and the Taylor factor are distinct and all are present.

## 7. Source-specific nonvanishing

If q vanishes on an open wall patch, U has zero Cauchy data there. Extending by zero locally across that patch produces a distributional Helmholtz solution because both value and normal jumps vanish. Elliptic regularity and analytic continuation kill U locally and then in connected G, contradicting its unit-plane behavior at infinity.

If q has constant phase on a nonzero patch, the appropriately phase-rotated imaginary component of U has the same zero Cauchy data. The same argument makes that component vanish throughout G. Along points x = r_n d with sin(k r_n - theta) = 1 and r_n tending to infinity, its incident part is one while the outgoing scattered part is O(1/r_n), a contradiction.

Thus there is a nonzero-q patch with J nonzero at a point. On the two-dimensional wall choose a noncritical phase with gradient not parallel to J there. Then

    V0 = |grad phi|^-1 (I-e tensor e)J

is nonzero. The bump a can have a = 1 at that point and a directional derivative for which 2 V0.grad a + div V0 is nonzero. This constructs nonzero r, with no normal lower bound assumed outside the supported patch.

The datum r/conjugate(q) is smooth and nonzero. Rellich plus continuation proves its complete far field is nonzero. Likewise qh_N is nonzero for every positive integer N: on an open set where a is nonzero, a noncritical phi cannot make cos(N phi) identically zero. The complete outgoing far-field map is injective, so m_N is strictly positive.

## 8. Actual nonlinear estimate and adaptive amplitude

For every fixed nonnegative integer m,

    ||h_N||_Cm <= C_m N^m.

The stated fixed-boundary Sobolev mapping Lambda:H^(j+3) -> H^(j+2), followed by the two-dimensional surface embedding H^(j+2) -> C^j, gives ||Lambda(qh_N)||_Cj <= C_j N^(j+3). In each Leibniz term for the product defining g_N, if j derivatives fall on h_N, the other m-j derivatives cost at most N^(m-j+3). Thus

    ||g_N||_Cm <= C_m N^(m+3),

rather than a product bound with an unnecessary exponent 2m+3. All divisions and smooth coefficients are fixed on the supported patch. In particular the C1 costs are N and N^4.

For rho = t h_N + t^2 g_N/2, the terms through t^2 are tW_N + t^2 Z_N/2. The mixed Hessian term has coefficient t^3/2, and the g,g term coefficient t^4/8. The cubic forward remainder then gives exactly the printed polynomial bound

    C[|t|^3 N^5 + |t|^4 N^8
      + (|t|N + |t|^2 N^4)^3].

Within the fixed Taylor ball, |t|N^3 <= 1 reduces this to C' |t|^3 N^5. No uniform high-regularity shape neighborhood or freely controlled source derivative is assumed.

Use the norm appropriate to the actual assertion:

    m_N = ||W_N^infinity||_Ysigma       for the far-field theorem;
    m_N = ||W_N||_X                    for the fixed-B theorem.

Both are positive and superalgebraically small. Therefore t_N = sqrt(N m_N) is superalgebraically small too, enters the fixed Taylor ball, and obeys t_N N^3 <= 1 eventually. With epsilon_N = t_N^2/N = m_N,

    ||t_N W_N||/epsilon_N = t_N -> 0,
    ||Rem(N,t_N)||/epsilon_N <= C t_N N^6 -> 0.

The surviving quadratic term is (N/2) Z_N, giving the exact limit in the statement. Also

    ||rho_N||_Cm
       <= C_m [t_N N^m + t_N^2 N^(m+3)] -> 0

for EVERY fixed m, with one and the same sequence. This is not just a separate choice of N or t for each seminorm.

The abstract exact norms m_N specify a sequence; the proof does not supply an effective finite computation of them or a lower bound. None is required for this existence/response assertion. There is no numerical near-root.

## 9. Geometry, derivative image and fixed-B mismatch

The real smooth rho_N tends to zero in C1 and C2, so eventually lies in a lawful tubular chart. The ambient maps preserve the material, boundary and complement topology, and every connectivity condition actually present at the base. In the nested version their support lies inside B and is separated from its entire wall; B is fixed, A_N remains strictly inside it, and the shell is an ambient image of the old connected shell. Simple connectedness or ball-like topology, when present, is preserved. No shared exposed wall is introduced.

If G_D = -T_D(qh) for smooth real h, injectivity gives

    -q h = i r/(4 conjugate(q)).

On the nonzero-q patch this implies -|q|^2 h = i r/4, equating a real function to a nonzero purely imaginary one. The contradiction proves the EXACT image assertion. It says nothing about limits of real first-derivative images, the two-wall derivative image, or a bounded inverse.

For fixed B, all observations lie in both actual A fluids for sufficiently large N. On G_B the actual difference U_A - U_B is outgoing and has boundary trace f = U_A|Gamma_B. Hence

    partial_nuB U_A = q_B + Lambda_B f.

This uses B's own complete outgoing problem only in G_B. It does not extend U_B through B material. Since B and q_B are fixed, the X limit gives

    (U_A_N|Gamma_B, partial_nuB U_A_N - q_B)
      = (f, Lambda_B f)
        + epsilon_N (V|Gamma_B, partial_nuB V)
        + o(epsilon_N)

in every fixed C^m seminorm. If V had zero value on the entire B wall, exterior uniqueness for B and continuation in connected G_A would force V to vanish, contradicting its nonzero A datum. Thus even its limiting value trace is nonzero.

The fixed-B sequence uses its OWN X-based m_N; it is not the Y-only sequence reused without a near-field bound.

For moving B the chain rule adds h_B partial_nuB U_A = h_B(q_B + Lambda_B f). This agrees with the packet's excluded joint moving-wall formula. The supported divergence r is generated with a^2, so reversing the oscillation does not reverse the quadratic response. No target-aligned cone, residual decrease or matching iteration follows.

The normalized geometry cost is not bounded: ||h_N||_C0 has a positive lower bound eventually, whereas t_N ||g_N||_C0 tends to zero. Thus ||rho_N||_C0 is at least c t_N for large N, and ||rho_N||_C0/epsilon_N >= c N/t_N tends to infinity. This verifies the packet's cost limitation rather than a cheap finite-amplitude control claim.

## 10. Precisely read predecessor comparison

### C067_SECOND_JET_MATHEMATICS.md, derived lines 1–189

This extract treats disjoint B,C, with the observation B fixed and the actual plane incident on B union C. Its Lambda is the C,C block with zero B trace. It already supplies the exact jets, the exterior principal sign, the smoothing incoming/outgoing difference and the nonconstant-phase argument.

Its density chain is stronger than a mere formula but different from the current response claim. A first-and-second real annihilator has an adjoint normal q_adj with Re(g q_adj)=0, hence q_adj = i b conjugate(g) on a nonzero patch. Polarization and the singular real DtN kernel force db(e) dtheta(e)=0 in every tangent direction. Nonconstant phase is dense, so b is constant; the Cauchy argument makes the outgoing adjoint equal to i b conjugate(U), whose plane term at infinity forces b=0. Cross-boundary smoothing handles L2, not merely smooth, annihilators. This yields a dense REAL LINEAR SPAN of jets, and its bounded projected version.

This reconstruction needs no historical acceptance or omitted companion verdict. It also confirms the extract's explicit limit: negative coefficients in a real span do not make negative physical quadratic controls, and no quantitative nonlinear correction follows.

### C067_SIGN_MATHEMATICS.md, derived lines 1–268

This extract assumes stationarity of a fixed-Q squared residual. Its full Hessian retains the nonnegative squared first-jet term and the adjoint-paired second jet. The exact double commutator has symbol

    |xi|^-1 [db.dtheta - (db.hatxi)(dtheta.hatxi)] |g|^2.

Real cosine controls give its 1/(2N) average, and smoothing makes the first-jet contribution negligible. A negative symbol gives actual descent after choosing one sufficiently large fixed N and then a sufficiently small t. The phase-lock condition db = lambda dtheta, lambda >= 0, remains possible. The extract expressly gives no uniform-in-N shape step, improvement rate or convergent iteration.

Algebraically the new commutator is the negative of that old symmetric operator when paired with b. Thus the sign calculation and oscillatory mechanism are REUSE. They are not newly discovered by this packet.

### C099_CORRUGATION_MODEL.md, derived lines 1–37

The exact flat calibration gives a low quadratic mode equal to a real multiple of q; its high sidebands remain. Fixed smooth geometry costs prevent a free fixed-size response. It is a plane-plus-reflected-plane half-space model, not a bounded obstacle with Sommerfeld scattering. Its final missing migration concerns the curved whole response and nonlinear/strong costs.

The present proof supplies a bounded-obstacle, source-dependent, compensated response at a vanishing scale, with the printed nonlinear bound and a stronger fixed-B observation. It does not pay cumulative matching costs, and does not contradict the flat calibration. In particular its normalized geometry cost diverges.

### Increment judgment

The additional theorem is a substantive SCOPED complete-response estimate relative to these precise old assertions. It is not an automatic consequence of dense jet span or the conditional scalar Hessian descent theorem: those assertions alone do not ensure a shape step simultaneously large enough relative to the linear observation and small enough for an N-dependent nonlinear remainder.

The current packet supplies that missing uniform polynomial remainder and an explicit source-norm amplitude, as well as the complete X-observation variant. Its microlocal ingredients and phase nonvanishing are old/standard; the response estimate assembles and quantifies them. This is a judgment about these supplied texts, not a world-first, whole-corpus-first or new matching-mechanism claim.

## 11. Four separate axes

| Axis | Finding |
|---|---|
| Correctness | The complete scoped response theorem follows under the connected-own-exterior dependency boundary. No carrying sign, factor, tail, regularity, source, nonlinear-remainder or domain error was found. |
| Increment relative to read old proofs | A substantive uniform complete-response/nonlinear-amplitude estimate, including a distinct X-based fixed-B version. The second jets, symbol, phase argument and cosine mechanism are reused. |
| Actual matching/state/range delta | A real sequence of lawful actual walls and a nonzero normalized response is proved. No matched state, residual reduction, new matching range, closure-surjectivity or controlled cone is proved. The exact single-wall derivative-image distinction is only that stated distinction. |
| Original CB terminal contribution | No original CB/SC terminal theorem or equal-data pair. This is a local forward-response ingredient, without target alignment, cumulative control or an endpoint construction. |

## 12. Errors, wording, repairs and pending work

Carrying mathematical errors found: none for the complete dependency-scoped object.

Noncarrying wording/provenance qualifications:

1. Repeat connected own exterior explicitly in standalone STATEMENT.md line 5. It is already required by the supplied dependencies. Reusing that line for merely connected materials with hidden disconnected fluid would be an unsupported broader claim.
2. “All three connectedness conditions” and “all CB conditions” are justified here by preservation under the ambient diffeomorphism of conditions present at the base. These phrases must not be used to assert missing base hypotheses or a terminal CB conclusion.
3. Superalgebraic decay does not assert monotonicity of m_N; line 22's explicit O(N^-L) meaning is the one verified.
4. Original historical hashes/intervals are declared source provenance; this audit independently binds the extracts, not uninspected originals.

The detailed calculations above reconstruct arguments already present in the frozen packet and their stated standard analytic dependencies. They are verification reconstruction, not a replacement theorem or a carrying reviewer-authored repair. No new lemma is required to make the frozen chain close. Any later adoption of new reviewer-authored proof content or change to candidate assumptions must be separately bound and checked; this report cannot transfer acceptance to edited bytes.

One actual local tool error occurred: a metadata-only PowerShell foreach pipeline produced a parser error. The corrected metadata request succeeded. The exact error and its resolution are in TOOL_ERRORS.json; it has no mathematical implication. Necessary mathematical reads were not truncated.

No numerical experiments, descendant agents, memory/search retries, proof-service calls, Lean, Git/Goal actions, configuration changes or contact with another reviewer occurred. Native review is not service acceptance.

Pending request to M: NONE. No mathematically necessary missing original was identified. The reader can reproduce this audit by checking INPUT_BINDING.json, the exact intervals in READ_SCOPE.json, the returned read chunks in READ_TOOL_LOG.json, and the initial-output hashes in INITIAL_REPORT_BINDING.json. No other report is needed as a premise.

## Appendix: STATEMENT.md, verbatim

# Complete compensated response of one actual sound-soft wall

This is a proposed scoped nonlinear response statement. It does not assert an equal-data pair, a matching inverse, a near-root, new uniqueness coverage, or CB/SC completion.

Fix k>0, d in S2, and the coefficient-one incident p(x)=exp(ik d.x). Let D be a nonempty bounded one-sided C-infinity material in R3 with connected material, entire boundary Gamma and own exterior G. Let U_D=p+s_D be its actual sound-soft total field, with only s_D outgoing. Write q=partial_nu U_D, where nu points from material into fluid, H=div_Gamma nu, and Lambda_D for the COMPLETE outgoing exterior Dirichlet-to-normal operator. Let E_D be the complete outgoing Dirichlet solution operator. Far fields use

    E_D[z](r theta)=exp(ikr) T_D[z](theta)/(4pi r)+O(r^-2).

For sigma>0 put K_sigma={zeta in C3:zeta.zeta=1, |Im zeta|<=sigma}, and use the supremum norm Y_sigma on this compact set for the holomorphic extension of a far field. No boundary analyticity is assumed.

There are a relatively compact nonzero-q wall patch, real a in C_c-infinity of that patch, and a real smooth phi with |grad_Gamma phi|>0 on its support, such that

    J=Im(bar(q) grad_Gamma q), e=grad phi/|grad phi|,
    r=div_Gamma[a^2 |grad phi|^-1 (I-e tensor e)J]

is not identically zero. Division by q below occurs only on this supported patch; all other normal zeros remain. Define real profiles

    h_N=a cos(N phi),
    g_N=H h_N^2+2h_N Re(Lambda_D(q h_N)/q),
    W_N=-E_D[q h_N].

For each positive integer N, m_N=||W_N^infinity||_Ysigma is positive and decreases faster than every fixed negative power in the sense m_N=O(N^-L) for every L. Set

    t_N=sqrt(N m_N), epsilon_N=t_N^2/N=m_N,
    rho_N=t_N h_N+(t_N^2/2)g_N.

For all sufficiently large N the SINGLE real normal graph x -> x+rho_N(x)nu(x) bounds a lawful material D_N, related to D by a smooth ambient diffeomorphism equal to the identity outside a fixed collar. Its topology and all three connectedness conditions are preserved. Moreover rho_N tends to zero in every fixed C^m seminorm. Its ACTUAL same-p scattered far field satisfies

    (F_D_N-F_D)/epsilon_N -> G_D=(i/4)T_D[r/bar(q)] !=0

in Y_sigma. In particular every angular mode is included. Epsilon normalizes the response increment; it never changes the incident coefficient.

The limiting G_D is not in the EXACT single-wall real first-derivative image

    { -T_D[q h]: h in C-infinity(Gamma;R) }.

No assertion about the closure of this image or a bounded inverse is made.

There is also a complete fixed-observation version. Let closure(A) be strictly inside another lawful material B, with positive gap and connected shell, and apply the construction to D=A while keeping the entire B fixed. Use the observation norm X defined in the proof, containing Y_sigma and a small complex neighborhood of a fixed real collar of the ENTIRE B wall. Define m_N, t_N and epsilon_N with THIS X norm of W_N. Then the same actual graph construction satisfies

    (U_A_N-U_A)/epsilon_N -> V=(i/4)E_A[r/bar(q_A)]

in X, hence its complete B value and same-oriented normal traces converge in every fixed C^m norm. The limiting Cauchy pair is nonzero. The original positive separation, the two materials' topology and all CB conditions remain. SC is preserved if present at the base.

Thus the actual fixed-B mismatch has an expansion by that specific generated Cauchy pair. The target mismatch is not shown to be its negative or in a controllable cone. This fixed-B assertion does not extend to the same-scale joint moving-wall residual: that residual contains h_B(q_B+Lambda_B f), with f=U_A|B, already at first order. No cumulative matching iteration, protected matched range, or distinct equal-data endpoint is asserted.
