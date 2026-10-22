

---

# Source-access appendix for the complete repaired N37 submission

The entire preceding revised P.md is unchanged, SHA256 1a2358b76649b3ec03dec79220d1bd8a85db3b6830ae1e405523b1b469f46054. The entire submitted statement is unchanged, SHA256 210ac2666700d1304573f2e87b34b368a1ed3d5a5d4d5ca503257df0a6350fee. This appendix adds source access and version metadata only; it is not a proof revision or a substitute for sections 6a-6e and 7. The old rejection remains wrong/one critical/zero listed gaps for its previous proof object. Frozen author-status headers document the source versions; the actual native terminal alone will determine this submission's status.

The unpublished original C127 source is not accessible at a public URL and is explicitly cited in the integrated proof. Its exact complete statement, proof and dependency text are therefore reproduced below. The integrated proof already identifies the historical analytic appeals newly supplied for this N37 use. Their unchanged reproduction is not a reliance on those old unsourced appeals, a new assertion of C127's generic-phase theorem, or an acceptance of a fragment. No original review is a correctness premise for the new theorem.

## Exact structured source metadata

[
   {
      "arxiv" : null,
      "authors" : [
         "Gerd Grubb"
      ],
      "cited_for" : "Theorem 7.5; Theorem 7.13(1),(3); Theorem 7.18(1); Corollary 7.19(1): compactly localized Sobolev mapping, classical (1,0) composition with order remainder, and elliptic parametrices. Proofs read. Actual global surface and finite-family derivative bounds supplied in P sections 6a-6d.",
      "key" : "Grubb-dist7n",
      "paper_id" : "Grubb-dist7n",
      "title" : "Distributions and Operators, Chapter 7: Pseudodifferential operators on open sets",
      "url" : "https://web.math.ku.dk/~grubb/dist7n.pdf",
      "version_sha256" : "f67d41781d8c824a94178e59a538c5fe40a7f00a8d8cedafb4dacea2e1214bc8",
      "year" : 2009
   },
   {
      "arxiv" : null,
      "authors" : [
         "Michael Taylor"
      ],
      "cited_for" : "Section 2.2, equations (2.2.1)-(2.2.9), printed pp.12-13: smooth Laplace layers and local DtN construction. The distinct exterior normal, fundamental-solution sign, Helmholtz correction, resonant single layer, and smoothing global exterior term are derived in P section 6b.",
      "key" : "Taylor-dton",
      "paper_id" : "Taylor-dton",
      "title" : "The Dirichlet-to-Neumann Map and Fractal Variants",
      "url" : "https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf",
      "version" : "112-page current author PDF retrieved 2026-10-22; URL path is not a revision date",
      "version_sha256" : "925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144"
   },
   {
      "arxiv" : null,
      "authors" : [
         "Michael Taylor"
      ],
      "cited_for" : "Chapter I section 8 equations (8.1)-(8.2), smooth coordinate and cotangent principal-symbol invariance; section 1 equations (1.21)-(1.24), off-diagonal smoothness. Supplementary composition/parametrix discussion read, with numbered carrying inputs from Grubb.",
      "key" : "Taylor-psidolect",
      "paper_id" : "Taylor-psidolect",
      "title" : "Short Course on Pseudodifferential Operators",
      "url" : "https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf",
      "version" : "Current author download exactly matches shared project copy named 20220620",
      "version_sha256" : "2155a6db9f56ec76f84285005902c4071d132950829dd9ebfda82a8653937475"
   },
   {
      "authors" : [
         "Rethlas project, continuation_127 / CB_NEXT_05 / topology_T032"
      ],
      "cited_for" : "Original candidate002 PROOF sections 1-3 and 7-9: fixed actual original-plane forward inverse, complete X observation and Taylor ball, exact compensation, nonlinear costs, exact-image and moving-observer scope. The response strategy is historical. For this N37 use the new integrated P sections 6a-6e and 7 supply all former section 4/dependency item 4 calculus and uniform remainder appeals and section 5 full-observer transfer. The original generic-phase theorem is not separately asserted or promoted.",
      "commit" : "821773b2f62ab669a6ceef19759acc3b1618e1f9",
      "key" : "local-C127-candidate002",
      "proof_git_blob" : "18f326cfaa658d1f9a440cbe4699fc4ec1fae317",
      "proof_path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/candidate002/PROOF.md",
      "proof_sha256" : "d83c48b59073584e6be2c9e33d98b8c094cc1ee35d691bf37261389420e24074",
      "repository" : "materials/rethlas-history-20261021/repository.git",
      "review_scope" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/REVIEW_COVERAGE.md at the same commit; candidate002 separately bound R1/R2 addenda, service NOT_SUBMITTED, NOT_FORMALIZED. No original review accepts N37's new claims.",
      "source_type" : "Unpublished historical mathematical manuscript, exact original source appended",
      "statement_git_blob" : "ae1c02d21f836ab620811dbd27de411315c11718",
      "statement_path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/candidate002/STATEMENT.md",
      "statement_sha256" : "a9e8fb919c65911d21be19534339df63f7eae01ab5add7f18d77f8d10be2cbc7",
      "title" : "Complete compensated response of one actual sound-soft wall",
      "year" : 2026
   }
]

## Original C127 candidate002/STATEMENT.md

SHA256 a9e8fb919c65911d21be19534339df63f7eae01ab5add7f18d77f8d10be2cbc7. Exact commit, source path and review scope are recorded in the structured metadata.

<!-- BEGIN EXACT C127 STATEMENT -->
# Complete compensated response of one actual sound-soft wall

This is a proposed scoped nonlinear response statement. It does not assert an equal-data pair, a matching inverse, a near-root, new uniqueness coverage, or CB/SC completion.

Fix k>0, d in S2, and the coefficient-one incident p(x)=exp(ik d.x). Let D be a nonempty bounded one-sided C-infinity material in R3 such that D, its ENTIRE boundary Gamma=partial D, and its WHOLE own exterior G=R3\closure(D) are EACH connected. Let U_D=p+s_D be its actual sound-soft total field, with only s_D outgoing. Write q=partial_nu U_D, where nu points from material into fluid, H=div_Gamma nu, and Lambda_D for the COMPLETE outgoing exterior Dirichlet-to-normal operator. Let E_D be the complete outgoing Dirichlet solution operator. Far fields use

    E_D[z](r theta)=exp(ikr) T_D[z](theta)/(4pi r)+O(r^-2).

For sigma>0 put K_sigma={zeta in C3:zeta.zeta=1, |Im zeta|<=sigma}, and use the supremum norm Y_sigma on this compact set for the holomorphic extension of a far field. No boundary analyticity is assumed.

There are a relatively compact nonzero-q wall patch, real a in C_c-infinity of that patch, and a real smooth phi with |grad_Gamma phi|>0 on its support, such that

    J=Im(bar(q) grad_Gamma q), e=grad phi/|grad phi|,
    r=div_Gamma[a^2 |grad phi|^-1 (I-e tensor e)J]

is not identically zero. Division by q below occurs only on this supported patch; all other normal zeros remain. Define real profiles

    h_N=a cos(N phi),
    g_N=H h_N^2+2h_N Re(Lambda_D(q h_N)/q),
    W_N=-E_D[q h_N].

For each positive integer N, m_N=||W_N^infinity||_Ysigma is positive and satisfies m_N=O(N^-L) for every fixed L, with no monotonicity assertion. Set

    t_N=sqrt(N m_N), epsilon_N=t_N^2/N=m_N,
    rho_N=t_N h_N+(t_N^2/2)g_N.

For all sufficiently large N the SINGLE real normal graph x -> x+rho_N(x)nu(x) bounds a lawful material D_N, related to D by a smooth ambient diffeomorphism equal to the identity outside a fixed collar. Its topology and all three connectedness conditions are preserved. Moreover rho_N tends to zero in every fixed C^m seminorm. Its ACTUAL same-p scattered far field satisfies

    (F_D_N-F_D)/epsilon_N -> G_D=(i/4)T_D[r/bar(q)] !=0

in Y_sigma. In particular every angular mode is included. Epsilon normalizes the response increment; it never changes the incident coefficient.

The limiting G_D is not in the EXACT single-wall real first-derivative image

    { -T_D[q h]: h in C-infinity(Gamma;R) }.

No assertion about the closure of this image or a bounded inverse is made.

There is also a complete fixed-observation version. Let A and B each satisfy these material, whole-boundary and whole-exterior hypotheses, and let closure(A) be strictly inside B, with positive gap and connected shell. Apply the construction to D=A while keeping the entire B fixed. Use the observation norm X defined in the proof, containing Y_sigma and a small complex neighborhood of a fixed real collar of the ENTIRE B wall. Define m_N, t_N and epsilon_N with THIS X norm of W_N. Then the same actual graph construction satisfies

    (U_A_N-U_A)/epsilon_N -> V=(i/4)E_A[r/bar(q_A)]

in X, hence its complete B value and same-oriented normal traces converge in every fixed C^m norm. The limiting Cauchy pair is nonzero. The original positive separation, the two materials' topology and all CB conditions remain. SC is preserved if present at the base.

Thus the actual fixed-B mismatch has an expansion by that specific generated Cauchy pair. The target mismatch is not shown to be its negative or in a controllable cone. This fixed-B assertion does not extend to the same-scale joint moving-wall residual: that residual contains h_B(q_B+Lambda_B f), with f=U_A|B, already at first order. No cumulative matching iteration, protected matched range, or distinct equal-data endpoint is asserted.

<!-- END EXACT C127 STATEMENT -->

## Original C127 candidate002/PROOF.md

SHA256 d83c48b59073584e6be2c9e33d98b8c094cc1ee35d691bf37261389420e24074. Exact commit, source path and review scope are recorded in the structured metadata.

<!-- BEGIN EXACT C127 PROOF -->
# Proof of the scoped response statement

All physical fields are used only in their own fluids. Complex observation points below refer to holomorphic extensions of explicit outgoing representations, not to another obstacle's physical field in solid. All operators are complete; there is no spherical or wall-mode truncation.

## 1. Fixed actual forward problem and a lawful common chart

Choose a smooth tubular collar of the whole compact Gamma and an enclosing sphere Sigma_R. With x=y+s nu(y), extend a scalar normal graph rho by

    Psi_rho(y+s nu(y))=y+[s+eta(s)rho(y)]nu(y),

where eta=1 near zero, is zero near the collar ends, and is fixed. Outside the collar use the identity. The extension is linear and bounded from C1(Gamma) to W1,infinity. If its derivative differs from the identity by less than a fixed number below one, it is a global orientation-preserving diffeomorphism; for smooth rho it is smooth. It is identity near Sigma_R. A small C2 ball also retains a positive tubular/reach margin at this fixed compact embedded surface. Supported graphs retain every other wall point. For a nested pair choose disjoint collars narrower than a fixed fraction of its positive gap.

Let O=B_R minus closure(D), and X0={u in H1(O):Tr_Gamma u=0}. The exact pulled total field solves A(rho)u=l_p, where

    A(rho)[u,v]=int_O C_rho grad u . grad bar(v)
       -k^2 int_O J_rho u bar(v)
       -<Lambda_R Tr_Sigma u,Tr_Sigma v>,
    J_rho=det DPsi_rho,
    C_rho=J_rho DPsi_rho^-1 DPsi_rho^-T,
    l_p(v)=<(partial_r-Lambda_R)p,Tr_Sigma v>.

Here Lambda_R is the FULL outgoing sphere DtN. The nonzero original-plane right side is fixed because the deformation is identity on a neighborhood of Sigma_R. Metric AND mass are retained. The inner homogeneous Dirichlet trace is exactly zero, so no missing inner surface forcing is replaced by a source model.

For completeness the fixed inverse acts on X0 to X0*. Compare A(0) with the coercive form int(|grad u|^2+|u|^2)-<Lambda_R,0 u,u>, where Lambda_R,0 is the exterior Laplace sphere map with multipliers -(ell+1)/R. The volume difference is compact by H1 to L2 compactness; Lambda_R-Lambda_R,0 is lower order than one and therefore compact H1/2 to H-1/2. These full sphere maps have the standard complete separated outgoing spherical-Hankel construction; no finite rows are removed. A(0) is Fredholm of index zero. A kernel element extends to an outgoing homogeneous exterior field with zero whole Gamma trace. The imaginary Green identity forces its complete far field to vanish. Rellich and continuation in connected G force the field to vanish. Thus A(0) is an isomorphism, with finite norm M.

The coefficient maps J_rho,C_rho are analytic in D(Psi_rho) in Linfinity on a small complexified C1 ball; transpose, not complex conjugate transpose, is used in this analytic extension. On REAL rho this is precisely the physical change of variables. There is a fixed constant C_A such that ||A(rho)-A(0)||<=C_A||rho||C1. In a ball of radius less than 1/(2M C_A), Neumann inversion is analytic and bounded by 2M. This is a fixed physical FORWARD inverse, not a real shape-control inverse or an inverse uniform over unrelated geometries. It supplies a third-order Taylor bound in the C1 graph norm for the pulled weak solution. All source changes are included in A(rho)^-1 l_p.

## 2. Complete observation norms

On the fixed sphere let f be the scattered Dirichlet trace. For zeta.zeta=1 its outgoing far field is

    F(zeta)=int_Sigma [ f partial_n exp(-ik zeta.x)
                           -exp(-ik zeta.x) Lambda_R f ].

The bilinear DtN pairing is interpreted in H1/2,H-1/2. The exponential and its derivatives form a bounded smooth family on compact K_sigma. The displayed map is therefore bounded from H1/2(Sigma) into Y_sigma. Together with the H1 trace theorem, section 1 gives an analytic shape-to-far-field map on the fixed C1 ball. In particular for fixed constants B_j,

    ||D F(0)rho|| <= B_1||rho||C1,
    ||D2 F(0)[rho1,rho2]|| <= B_2||rho1||C1||rho2||C1,
    ||F(rho)-F(0)-DF(0)rho-D2F(0)[rho,rho]/2||
          <= B_3||rho||C1^3.                         (2.1)

Norms here may be Y_sigma. They are all-mode bounds. The compact complex characteristic manifold contains neighborhoods of the real sphere; Cauchy inequalities also give each fixed real angular C^m bound, with constants depending on m and sigma.

For the fixed-B assertion choose a compact real collar K of Gamma_B strictly in G_A, with positive distance from closure(A). Choose a smaller smooth outward offset Gamma_A' of A inside B, and support the normal extension strictly inside Gamma_A'. Choose eta>0 so the real clearance of K from Gamma_A' exceeds 2eta, and put K_eta^C={x+i y:x in K, |y|<=eta}. The squared complex distance to every source point on Gamma_A' has positive real part. The principal square-root branch in exp(ik sqrt((z-y0).(z-y0)))/(4pi sqrt((z-y0).(z-y0))) is therefore holomorphic on a neighborhood of this compact set.

The fixed complete outgoing representation on Gamma_A', using its true DtN, bounds the holomorphic field on K_eta^C by its H1/2 trace on Gamma_A'. The graph extension is identity there, so that trace is bounded by the same pulled H1 solution. Define for an outgoing variation

    ||v||_X=||v^infinity||_Ysigma+sup_(K_eta^C)|v|.

Thus (2.1) holds in X too. Reducing the real collar slightly, Cauchy estimates control every real spatial derivative on Gamma_B. Its fixed smooth charts and normal then give both complete value and normal C^m seminorms. No inverse continuation estimate from a small far field is used. No analyticity of Gamma_B is required.

## 3. Exact real compensated boundary jets

On a fixed compact nonzero-q patch choose real a,phi as in the statement. Their existence with nonzero limiting r is proved in section 6. Put h=h_N and g=g_N. For the graph x -> x+(t h+t^2 g/2)nu(x), denote Eulerian first and second total-field derivatives by W,Z. Only these derivatives are outgoing. Differentiating the entire zero-wall trace gives

    W|Gamma=-h q,
    Z|Gamma=-2h partial_nu W-h^2 partial_nu^2 U-gq.

These identities follow from the exact fixed-domain change of variables, so no actual unknown field is evaluated on an inadmissible solid segment. The boundary PDE and zero whole trace give partial_nu^2 U=-Hq, while W=E_D[-hq] gives partial_nu W=-Lambda_D(hq). Hence

    Z|Gamma=2h Lambda_D(qh)+H h^2q-gq
           =2i h Im(bar(q)Lambda_D(qh))/bar(q).        (3.1)

The real g in the statement cancels ONLY the source-parallel part. It includes the complete outgoing imaginary DtN, not just its principal symbol. Since h has compact support inside the nonzero-q patch, g and (3.1) extend smoothly by zero; division elsewhere is unnecessary. Normal rotation and area factors are accounted for by the exact moved-wall trace and the pulled metric/mass; none is an independent incident load.

## 4. Complete fixed-geometry operator calculation

We use the standard smooth-surface classical pseudodifferential calculus, including elliptic parametrices, the principal commutator rule, and the localized noncritical oscillatory expansion stated below. Its applicability to the present complete exterior is as follows. Write Lambda=L+iK entrywise. Bilinear outgoing reciprocity makes L,K real symmetric operators. With Phi+=exp(ik|x-y|)/(4pi|x-y|), (Delta+k^2) Phi+=-delta, the complete exterior representation gives

    S+ Lambda+=-I/2+K0+.

The single-layer trace S+ has principal symbol 1/(2|xi|_Gamma); the smooth-surface double-layer trace K0+ is order -1. An elliptic PARAMETRIX, not an assumed genuine single-layer inverse, proves Lambda+ is classical order one with principal symbol -|xi|_Gamma. Internal Dirichlet resonances do not obstruct this parametrix. Repeating the identity for incoming Phi- and subtracting, both S+-S- and K0+-K0- are smoothing because sin(k|x-y|)/|x-y| and all the needed derivatives are smooth across the diagonal. Another parametrix yields Lambda+-Lambda- smoothing. Real coefficients give Lambda-=bar(Lambda+), so K is smoothing. Every lower-order term of the true exterior operator remains in these conclusions.

Write q=u+i v, with u,v real, and define on real functions

    C=M_u L M_v-M_v L M_u,
    R=M_u K M_u+M_v K M_v,
    A_q h=Im(bar(q)Lambda(qh))=(C+R)h.

Here C is skew-adjoint for real L2(dS), R smoothing. With Fourier convention D=-i partial, cancellation of the order-one terms gives the order-zero principal symbol

    c_0(x,xi)=i hat(xi).J,  J=u grad v-v grad u.

For every real smooth test b, exact transposition gives

    int b h C h=(1/2)int h [M_b,C]h.                   (4.1)

The commutator is order minus one with principal symbol

    -|xi|^-1 grad b . (I-hat(xi) tensor hat(xi))J.      (4.2)

All gradients, norms and area are for the actual induced metric. Lower symbols of C contribute only order minus two after this commutator, including surface-density corrections. One may equivalently use half-density coordinates.

Precisely the standard oscillatory rule used is: if P is classical of order minus one with principal p_-1, a is supported in a smooth coordinate patch and dphi never vanishes there, then

    P(a exp(plus/minus iNphi))
      =N^-1 exp(plus/minus iNphi)p_-1(x,plus/minus dphi)a
                  +O_L2(N^-2).

The remainder uses finitely many fixed symbol/amplitude/phase seminorms and is uniform for bounded test families. This follows by the usual local oscillatory kernel expansion around plus/minus N dphi; integration by parts treats the part off the diagonal. It is the classical smooth calculus, not an analytic-boundary or high-energy scattering approximation.

Apply this rule to (4.1). The symbol (4.2) is even in xi. Both signs of the REAL cosine are kept; the cross terms with phase 2Nphi are nonstationary and rapidly decreasing. The cosine average and transposition each contribute one-half. The smoothing R term also decreases faster than every power after testing. Thus

    N int b h_N A_q h_N
       =-(1/4)int grad b . [a^2|grad phi|^-1 P_perp J]+O_b(N^-1)
       =(1/4)int b r+O_b(N^-1).                        (4.3)

The same holds for complex b by linearity. This is a weak statement on the wall; high-frequency wall sidebands have not been declared absent.

## 5. Uniform all-output limit

The complete outgoing map T_D has a kernel P_infinity(zeta,y), smooth in y and holomorphic in zeta, uniformly bounded in every fixed y seminorm on K_sigma. For example use the mixed-reciprocity kernel given by the actual normal response to exp(-ik zeta.x); its compact-boundary data are holomorphic in zeta, the fixed forward inverse is bounded, and smooth boundary regularity gives the stated seminorms. These are mathematical test incidences, not extra physical loading of D_N.

Apply (4.3) to the uniformly smooth tests P_infinity(zeta,y)/bar(q(y)), cut off to a slightly larger nonzero-q patch. From (3.1) one obtains

    ||N Z_N^infinity-(i/2)T_D[r/bar(q)]||_Ysigma<=C/N. (5.1)

Direct repeated integration by parts against the same smooth kernel gives

    ||W_N^infinity||_Ysigma<=C_L N^-L for every fixed L. (5.2)

In the fixed-B version, the outgoing Poisson kernel at K_eta^C is also holomorphic in the observation and smooth in the wall variable, uniformly on that compact set. The same argument proves (5.1)–(5.2) in X with the corresponding complete outgoing fields. It directly pays all fixed-B Cauchy derivatives, not by continuation from the far field. These are estimates of complete kernels and include all angular and spatial tails.

## 6. Actual original-plane nonvanishing

The actual q cannot vanish on an open wall patch. Nor can it have a constant phase on a nonzero-q open patch. For either assertion, the relevant complex field or a constant-phase-rotated real component of U has zero value and normal Cauchy data on that patch. Its local zero extension across that smooth wall solves the constant-coefficient Helmholtz equation distributionally: both jumps vanish. Elliptic regularity/analytic continuation makes it zero in a neighborhood, then in the connected own exterior. In the constant-phase case this would make U real up to one constant phase. Both conclusions contradict U=exp(ik d.x)+O(1/|x|) along an unbounded sequence on the d ray. This argument uses an auxiliary Cauchy-zero extension, not a physical field through material.

It follows that there is a patch with q nonzero and J nonzero at some point. Choose dphi there not parallel to J and shrink the patch so dphi stays nonzero. The vector V0=|grad phi|^-1 P_perp J is nonzero at that point. Choose a real compact bump with a=1 there and directional derivative V0.grad a different from -div(V0)/2. Then r=div(a^2 V0) is not identically zero. The datum r/bar(q) is smooth, supported and nonzero. Its complete outgoing far field is nonzero by Rellich and own-exterior continuation. This proves the nonvanishing in the statement without a quantitative normal lower bound outside the chosen patch.

## 7. Polynomial remainder and source-based amplitude

For every fixed m, ||h_N||Cm<=C_m N^m. Fixed-domain boundary elliptic regularity gives Lambda:H^(m+3)->H^(m+2). Surface dimension two and Sobolev embedding H^(m+2)->Cm, together with Leibniz on each derivative and the supported division, give

    ||g_N||Cm<=C_m N^(m+3).

In particular ||h_N||C1<=CN and ||g_N||C1<=CN^4. Insert rho=t h_N+t^2 g_N/2 in (2.1). The exact terms through order two are t W_N+t^2 Z_N/2. The remaining terms, including both mixed Hessian terms, obey

    ||Rem(N,t)||<=C[|t|^3 N^5+|t|^4 N^8
                                  +( |t|N+|t|^2N^4 )^3]. (7.1)

If |t|N^3<=1 this is at most C' |t|^3N^5. Constants come from the SAME fixed physical inverse, chart and observation norm and do not depend on N,t. No actual source derivative or high-frequency normal factor is silently frozen.

For the far-field statement m_N=||W_N^infinity||Ysigma>0. For the fixed-B statement use m_N=||W_N||X>0 instead; a far-field-only amplitude does not control near-field observations. Positivity follows because qh_N is nonzero and the full outgoing map is injective. Equations (5.2) imply t_N=sqrt(Nm_N) tends to zero faster than every fixed inverse power. With epsilon_N=t_N^2/N=m_N,

    ||t_N W_N||/epsilon_N<=t_N ->0,
    ||Rem(N,t_N)||/epsilon_N<=C t_N N^6 ->0.

Using (5.1) and the Taylor factor one-half now proves the claimed limit with factor i/4. Further,

    ||rho_N||Cm<=C_m[t_N N^m+t_N^2 N^(m+3)] ->0

for EVERY fixed m. Thus all sufficiently large finite graphs are lawful smooth ambient images and preserve topology, entire boundaries and own exteriors. For the nested version their displacement is eventually less than half the old gap. No diagonal collapse is used. This is a sequence of small physical responses at the fixed base, not an iteration towards matching.

## 8. Exact single-wall range distinction and fixed-B identification

If the nonzero limit G_D equaled -T_D[q h] for a smooth REAL h, complete far-field uniqueness would give -qh=i r/(4bar(q)) on the whole wall. On the supported patch multiplication by bar(q) equates a real quantity to a nonzero purely imaginary quantity, impossible. This says nothing about the closure of the derivative image or the combined two-wall derivative.

For fixed B all real observation points are in G_A for large N. With f=U_A|B, the actual own-exterior relation is partial_nuB U_A=q_B+Lambda_B f. The X convergence therefore gives the complete actual expansion

    (U_A_N|B, partial_nuB U_A_N-q_B)
      =(f,Lambda_B f)+epsilon_N(V|B,partial_nuB V)+o(epsilon_N)

in every fixed C^m norm. B and its actual q_B are fixed because its material does not change. The limiting value trace cannot be zero: outgoing uniqueness on B would then annihilate V outside B and continuation in connected G_A would contradict its nonzero A trace. Both fields keep exactly the original p; only their difference and V are outgoing.

## 9. Limit of the conclusion

The generated r is a supported divergence from a nonnegative squared real amplitude. Its sign cannot be freely chosen by negating the oscillation. Pairing the two-wall directions with the actual residual reproduces a positive-cone condition; no span-surjectivity or target-alignment assertion appears in this theorem. For a moving B the actual pulled value U_A,N(X_B,N) has first derivative -Tr_B E_A(q_A h_A)+h_B(q_B+Lambda_B f). Thus the fixed-B assertion is not a same-scale moving-wall assertion. The present proof supplies no equality of the two complete far fields, protected matching neighborhood, cumulative continuation, or CB/SC terminal result.

<!-- END EXACT C127 PROOF -->

## Original C127 candidate002/DEPENDENCIES.md

SHA256 c50c559ccbc872ec23e02c9d9bb80cdfffdd851989e4938af553a7cdc8a6cc7e. Exact commit, source path and review scope are recorded in the structured metadata.

<!-- BEGIN EXACT C127 DEPENDENCIES -->
# Exact dependency and comparison boundary

The declared validation object is STATEMENT.md and its complete PROOF.md, together with the present dependency boundary and the mathematical prior extracts listed below. It is a fixed-geometry nonlinear response result, not a solution of the original equal-data problem. No author, service, peer, ROOT or historical verdict is a premise.

## Analytic facts and their precise uses

1. For a bounded smooth obstacle with connected own exterior, the outgoing exterior Helmholtz Dirichlet problem at a real k>0 has a unique solution for every H^(1/2) boundary trace; its normal trace is in H^(-1/2). On smooth data all local boundary derivatives are smooth. No interior nonresonance is assumed. PROOF sections 1 and 4 reconstruct the fixed weak inverse, its exact outgoing sphere condition, and the layer parametrix used here. The norm of this fixed inverse is finite but is not uniform over a new class of domains.
2. Rellich uniqueness, distributional Cauchy-zero extension, and unique continuation are used in a connected actual exterior. A zero value and normal jump permit a local auxiliary extension of zero across a smooth wall. No unknown physical field is continued through an opponent's solid. Section 6 explains the source-specific plane-at-infinity contradiction.
3. Fixed smooth-domain trace/elliptic regularity, Rellich compact embedding and Sobolev embedding are used in the spaces and derivative orders printed in sections 1, 2 and 7. The exterior DtN is order one. The proof does not assume it is a real shape-control inverse.
4. The ordinary classical smooth pseudodifferential calculus supplies an elliptic parametrix, the leading commutator symbol, and the localized noncritical oscillatory expansion stated explicitly in section 4. The complete exterior sign and smoothing imaginary part are derived there using outgoing and incoming layer kernels. A parametrix is sufficient; no invertible single-layer trace at resonance is assumed. The full second jet and exact skew-adjoint identity precede the symbol estimate. No one-sided angular truncation occurs.
5. Bounded holomorphic observation follows from the fixed outgoing representation and compact complex observation sets. The shape-to-observation map is analytic on a fixed small complex C1 parameter ball by the weak-operator Neumann series. This is ordinary forward differentiability, not an analytic matching section. The separate fixed-B amplitude is defined using X, not Y_sigma alone.

These are standard analytic tools. The packet is not a claim to reprove general elliptic theory. Their complete specialized hypotheses, signs, domains and application are given in the proof; the historical mathematical extracts supply the closest full local derivations used for comparison.

## Exact local predecessor extracts

The extracts retain complete mathematical sections and omit prior report headers and verdict sections to protect the reviewers' initial reconstruction. Extraction intervals and original SHA256 are bound in PRIOR_SOURCE_BINDING.json. No original file is changed.

- C067 HOSTILE_SECOND_JET_CHECK, original blob 05a74726c324b48bd6c4acbcc0a181e692e2d246: complete mathematical sections 1–6, lines 7–195. This already derives full second jets, exterior DtN singular structure and smoothing incoming/outgoing difference, nonconstant-phase use, and real linear-span density. It expressly does not supply physical cone attainability or a quantitative nonlinear correction.
- C067 SIGN_CHECK, original blob fa80badd3b2dffd5b9884e19b3e90e5e833b0c58: complete mathematical sections 1–6, lines 7–274. This already derives the stationary residual Hessian, exact symmetrization, order-minus-one phase-gradient symbol, real oscillatory controls, and conditional descent when a sign is available. The variable monotone phase condition remains outside that conclusion. These formulas and the conditional sign test are REUSE, not a current novelty claim.
- C099 CORRUGATION_MODEL_TEST, original blob e0a62c300a1834590b994ee9830fef1fd667a4d5: entire 37-line note. This is an exact flat auxiliary calibration, not an actual bounded obstacle theorem. Its final unpaid arrow is curved whole-response phase transfer with nonlinear/strong costs. It is a comparison, not a premise about a physical candidate.

## Difference being put to independent scrutiny

The proposed additional statement is the complete output limit for a specifically compensated actual-wall corrugation, followed by a source-based amplitude choice that pays the nonlinear remainder in every fixed smooth geometry seminorm. It includes a separate full fixed-B Cauchy version in a stronger observation norm. It uses the SAME actual original-plane normal q and complete outgoing operator throughout.

The elementary phase nonvanishing, second-shape formulas, commutator calculus, fixed forward analytic inverse, optical law and the surviving cone condition are old/standard. None is separately submitted as a new result. Whether the assembled scoped statement is beyond these precisely read prior assertions is for separate assessment; worldwide and whole-corpus novelty are UNKNOWN.

## Excluded applications

No stationary pair, matched pair, decreasing residual, target-aligned cone, bounded inverse, cumulative matching path, new uniqueness region or original CB/SC terminal theorem is established. The fixed-B expansion is not a joint moving-wall expansion at the same scale. A far-field-only amplitude does not pay fixed-B near-field data. A real linear span is not a physical cone, and an exact-image distinction is not a closure or controllability theorem. Strong geometry cost divided by response scale diverges for this sequence. No C095/C105 inverse, auxiliary illumination or hidden acceptance is imported.

<!-- END EXACT C127 DEPENDENCIES -->

## Original author source-version and reading record

The following frozen record is supplied to resolve the integrated proof's SOURCE_READINGS reference. Its statements about authorization refer to the earlier author-repair round, not the current one-gate TASK.

<!-- BEGIN EXACT SOURCE_READINGS -->
# Primary-source and reading record for the whole N37 repair

Reader: stage11a, round 39, 2026-10-22 UTC. Execution backend: PHAROS.
This is a source record, not a correctness verdict. No gate was invoked.

## Frozen object and actual rejection

The actual terminal JSON in the preceding N37_WHOLE_PHYSICAL_RESPONSE_GATE
packet was read completely, including its repair hints. The actual verdict is
wrong / 1 critical / 0 listed gaps, run20261022T051406Z_210ac2666700. Its
P5 defect is the unsourced calculus and unproved uniform oscillatory remainder
in N37 section 6/(6.4), repeated in the C127 appendix. The terminal report
explicitly distinguishes a rejected proof from a refuted conclusion.

The complete original N37 proof was read in bounded sections, including the
annular construction, supported divergence lift, finite tensor decomposition,
full fixed-load problem, compensation, both signs, nonlinear error and cost.
The complete C127 candidate002 proof and dependency list were read directly
from their preserved source copies. No original artifact or verdict was
edited. S.md is byte-identical to original N37 S. SOURCE_BINDING.json records
the exact original and revised hashes; PROOF.diff is the complete textual diff.

The current TASK was read first. The current operational direction and the
Do not cite / superseded section of expert_guidance/GUIDANCE.md were read.
Indexed gm_search recalled the original author object, the actual rejection,
and the main synthesis. fact_search preceded the new derivation. Native
710f3a7e2925744b and c9b870abbc056ca4 statements were retrieved; their uses
remain exactly the actual finite-body/transverse-zero input and the endpoint
countertest. Native 9c6765dbbdd8695f's proof was inspected for its precise
Taylor source and layer construction. It is NOT a new predecessor. The
revised proof supplies its own specialized construction and cites the primary
source. No A36/A37 or uniform moving-base candidate is a premise.

## Primary sources actually read

1. Gerd Grubb, *Distributions and Operators*, chapter 7 author PDF
   [dist7n.pdf](https://web.math.ku.dk/~grubb/dist7n.pdf), printed pp.163–194.
   Current author download was compared with the existing project copy
   Grubb_Distributions_Operators_ch7_author_2008.pdf and is byte-identical.
   The book's publication year is 2009; the old local filename is not used
   to infer a revision date. Exact version is identified by the hash below.
   Definitions 7.1–7.2 were read, Theorem 7.5 and its full Fourier/Sobolev
   proof were read, Theorem 7.13 and its complete proof were read, and
   Theorem 7.18 plus Corollary 7.19 and their proofs were read. Printed p.178
   was additionally rendered and inspected: the overlined D denotes +i∂,
   while unbarred D in the composition formula is -i∂. This avoids the
   ambiguous plain-text extraction. Only scalar (1,0), classical, properly
   localized versions are used. The partition/parametrix globalization is
   written in P §6a, and the actual finite seminorm bound is derived in
   §§6c–6d rather than inferred from a qualitative source statement.

2. Michael Taylor, *The Dirichlet-to-Neumann Map and Fractal Variants*,
   [current author PDF](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf),
   112 PDF pages, downloaded 2026-10-22. The URL's 2018 path is not a
   claim about the revision date; this PDF includes later bibliography.
   §2.2, equations (2.2.1)–(2.2.14), printed pp.12–13, was read in full,
   together with its definitions of the fundamental solution, regions,
   normals and layer traces. Only (2.2.1)–(2.2.9) is used for the local
   construction. Taylor uses a kernel for Δ rather than our -δ fundamental
   solution, and a bounded interior DtN. P §6b computes our positive
   single-layer symbol, exterior +1/2 double-layer trace, negative DtN
   principal symbol, Helmholtz corrections, complete exterior correction,
   and smoothing incoming/outgoing difference. No Markov, positivity,
   fractal, or interior invertibility conclusion is imported.

3. Michael Taylor, *Short Course on Pseudodifferential Operators*,
   [current author PDF](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf).
   Current download is byte-identical to the project's file named
   Taylor_Short_Course_Pseudodifferential_Operators_20220620.pdf. Read
   Chapter I §1 definitions and kernel estimates, §2 composition and
   commutators, §3 the L2/Sobolev statements used here, §4 the parametrix
   construction, and §8 the complete coordinate-invariance discussion.
   The carrying uses are the smooth-chart/cotangent rule (8.1)–(8.2)
   and off-diagonal smoothness (1.21)–(1.24). Grubb supplies the numbered
   composition/parametrix results and the longer proofs. No rough-symbol,
   rough-boundary or noncompact bounded-geometry result is used.

4. Lawrence C. Evans and Maciej Zworski, *Lectures on Semiclassical
   Analysis*, version 0.2, [MIT-hosted author notes](https://math.mit.edu/~vwg/semiclassicalEvansZworski.pdf),
   231 PDF pages. Read Theorem 3.15 and proof (printed p.41), Theorem 4.8
   and proof (pp.53–54), and the §4.2 definition that its symbols are in
   Schwartz space. Also read the adjacent special bilinear-phase formula
   3.16. These are checked leads from the repair hints, not adopted inputs.
   3.15 concerns a compact amplitude and an isolated nondegenerate critical
   point; 4.8 starts with Schwartz symbols. They do not by themselves
   construct the exterior DtN or give our required finite-family bound.
   The actual N37 phases are all linear in one q chart; P §6d proves the
   Fourier-shift remainder directly, avoiding any unverified passage to a
   different symbol class or h-dependent amplitude family.

The sources above are all official author-hosted primary texts. The theorem
search tool was queried for the smooth-boundary Helmholtz DtN statement.
It returned Laplace/interior statements (including arXiv:1406.0934,
Theorem 3.2), not the complete outgoing construction needed here. None of
those search hits is a carrying citation and no unexamined arXiv theorem
was adopted. Targeted primary retrieval was used thereafter. No broad
library reproving, public upload, private-draft external query, or new actor
was used. The search-math-results and direct-proving procedures were applied
to this bounded repair; all intermediate calculations stay inside one proof.

## Exact source versions

Files are in this worker's downloads/n37-calculus/. Grubb and Taylor short
course text files were reused from the shared project copies after exact
PDF matching; the other two PDFs were extracted once in this round.

| File | SHA256 |
|---|---|
| Grubb_ch7_current.pdf | f67d41781d8c824a94178e59a538c5fe40a7f00a8d8cedafb4dacea2e1214bc8 |
| Grubb_ch7_current.txt | a3c86b4ac07003d91faabd1328362f67e971c18a82c6c8108df4bcca338a1649 |
| Taylor_DtN_20261022.pdf | 925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144 |
| Taylor_DtN_20261022.txt | 59174a5bd1bbff7c9f8d2c49caa4a9faa0b066a167003f358714c41949b43d72 |
| Taylor_ShortCourse_current.pdf | 2155a6db9f56ec76f84285005902c4071d132950829dd9ebfda82a8653937475 |
| Taylor_ShortCourse_current.txt | 88622d0335cd45a1d6b96ec80a9fd58fab9ab3c156c90f08839e50b45c0defab |
| Evans_Zworski_v02.pdf | 7267b3f19915ee537a63b3fba59bbb8b7e95a9aab5d6f4f6b191b5d7c18af6fb |
| Evans_Zworski_v02.txt | 37c6d1435a27d8f0040c9cc4a32914b325c112373e07841f64cac26aee299e13 |

The old frozen source S/P and rejected terminal JSON are copied into sources/
for access and hash comparison. They remain historical artifacts. No review
body from another worker was counted as a new personal read, and no previous
no-gap opinion is treated as acceptance of this repair.

<!-- END EXACT SOURCE_READINGS -->
