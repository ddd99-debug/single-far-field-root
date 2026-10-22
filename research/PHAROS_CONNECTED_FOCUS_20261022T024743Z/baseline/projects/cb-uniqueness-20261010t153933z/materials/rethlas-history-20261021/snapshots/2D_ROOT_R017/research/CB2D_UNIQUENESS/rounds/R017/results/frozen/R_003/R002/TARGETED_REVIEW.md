# R017 R002 — independent challenge of the antipodal source-rank screen

2026-10-21 UTC. Same activation CB2D-R017-20261021T073820Z-74452e8e. T0 07:38:20, hard end 13:38:20, stage return due 08:35. RH_MODE=AUDIT_RH: narrow nonauthor analytical reconstruction, with no service verifier, formalization or extra model call. Requested gpt-6-astra/ultra; backend weights UNKNOWN.

Terminal verdict: **CHECKPOINT**. Review disposition: **SCOPED PASS, no mathematical repair required** for the stated common-symmetry rank screen. The review is neither full N2[2] acceptance nor original-problem verification.

## 1. Frozen target and review boundary

The complete target is `input/inbox/SCREEN_001/COORDINATOR_ANTIPODAL_SCREEN_001.md`, SHA256

    e2154d805f8a88eee7b431729291177a4fc08f65afc1c9c35e1fb706c7fd4754.

The complete duplicate-scope source is `input/inbox/SCREEN_001/R016_SYMMETRY_RANK.md`, SHA256

    89b06448e0931f407b7fdfdf39dcb256f94e39b4d710bd379508ada6ad9bec81.

Both were read completely in the initial untruncated response. The root proposal is independently authored relative to this reviewer. FIRST_REPORT.md records the disposition before feedback. No P/C draft was supplied or inspected. No change to either target or any R001 frozen file is authorized or made.

The new portion under review is this precise assertion: if a hypothetical original same-data strictly nested legal pair has a common Euclidean isometry whose orthogonal linear part sends d to -d, its COMPLETE real annular Dirichlet kernel at k^2 has dimension at least four. The ordinary real incoming space for these two antipodal planes has dimension only two. The proposal supplies an additional outgoing-remainder and full-wall argument to close that difference.

The non-antipodal extension is also checked, but its incoming-rank mechanism is already present in the supplied R016 note. No claim of novelty beyond the antipodal strengthening is endorsed. This review does not certify author arithmetic, any numerical geometry, the R016 source-zero event, R001's nonphysical operator example, or any general target.

## 2. Hypotheses and standard dependencies

Fix the original k>0, d in S1 and coefficient-one p_+(x)=exp(ik d.x). Let cl(D) be strictly contained in Omega, with D,Omega legal nonempty bounded smooth Jordan interiors and connected own exteriors. Assume equality of their complete original complex far fields. Put

    A=Omega\cl(D), Gamma=partial D, Sigma=partial Omega,
    G_D=R2\cl(D), K_R=ker_R(-Delta_A-k^2) in H0^1(A;R).

No spectral-index, symmetry beyond the particular stated common isometry, pointwise-source, pointwise-normal or finite-tail assumption is added. The complete kernel is used throughout.

Dependencies used in the reconstruction:

1. Original smooth Dirichlet regularity and the whole-wall zero trace.
2. Equal complete far fields imply U_D=U_Omega in G_Omega, by two-dimensional Rellich and continuation. In this strictly nested setting G_Omega is the connected common exterior; no hidden fluid is being identified.
3. A real Helmholtz solution vanishing on an open set vanishes on the same connected domain. The domain here is always G_D.
4. Every outgoing solution with the original far-field normalization has

       lim_(r->infinity) Im integral_(C_r) conjugate(s) partial_r s ds
         =1/(8pi) integral_(S1)|F_s|^2 dtheta.              (2.1)

   This follows directly by substituting the full outgoing asymptotic coefficient exp(i pi/4)/sqrt(8pi k), whose modulus squared is 1/(8pi k). The differentiated error contributes zero in the limit. Rellich and continuation then identify a zero-full-far-field outgoing field with zero in G_D.
5. Elementary independence of finitely many distinct plane exponentials, proved below for the cases actually needed, and connectedness/boundedness of a Jordan boundary and its interior.

These are the standard ingredients explicitly invoked by the proposal. No external theorem with uninspected extra assumptions is imported. The flux coefficient and its use are rederived here; no new positive boundary flux or missing body term is inserted.

## 3. Composition on the same exterior and the exact translation phase

Write the actual common isometry as

    g(x)=R x+t, R in O(2), g(D)=D, g(Omega)=Omega.

Then g(G_D)=G_D and g(A)=A. From equal original data, U=U_D satisfies U|Gamma=U|Sigma=0. The second trace is legitimate because Sigma lies in the actual fluid of D and U agrees with U_Omega on its outer side. Consequently U composed with g is a Helmholtz field on the SAME connected G_D and has zero traces on BOTH complete annular walls.

Its incoming term is exactly

    p_+(g(x))=exp(ik d.t) exp(ik (R^T d).x).

Define

    U_g(x)=exp(-ik d.t) U(g(x)),
    p_g(x)=exp(ik (R^T d).x),
    s_g(x)=exp(-ik d.t) s_D(g(x)).                          (3.1)

The multiplier has modulus one and restores incident coefficient exactly one. This construction uses the already known original field and its actual common geometric symmetry. It performs no auxiliary physical scattering solve.

The outgoing property is preserved. To check translations rather than merely assert them, for x=r theta set z=R r theta+t. Uniformly in theta,

    |z|=r+(R theta).t+O(r^-1),
    z/|z|=R theta+O(r^-1).

Thus the full outgoing far field of s_g is

    F_g(theta)=exp(ik[(R theta)-d].t) F_D(R theta).         (3.2)

The remaining term is O(r^-3/2), with the required differentiated radiation remainder. Equivalently, the difference between radial differentiation along R theta and along z/|z| is O(r^-1) times a gradient O(r^-1/2), which is negligible in the Sommerfeld condition. This is transformation of the complete field, not an angular truncation.

For a material boundary the outward normal transforms as nu(gx)=R nu(x), even when det R=-1. Hence its conormal, when needed, transforms as

    q_g(x)=exp(-ik d.t) q_D(gx).                            (3.3)

There is no determinant sign and no division by q. Equation (3.3) is explanatory: the rank proof only needs the complete zero traces. Source and normal zeros are permitted.

If the stated linear-part condition is R d=-d, orthogonality also gives R^T d=-d. In that case U_g=U_- has the pure reverse incident term p_-=exp(-ik d.x). Put U_+=U. Their four real phases restrict to the complete K_R. No assumption that they are already independent has been made.

**Dated notation clarification, 2026-10-21:** in the proposal's non-antipodal paragraph, the direction denoted informally by gd must mean the pullback direction R^T d; it cannot mean the affine point g(d). Replacing it by R^T d changes neither the antipodal assertion nor the classification of whether a symmetry fixes, reverses or otherwise moves d. This is an exposition clarification, not a missing carrying argument or a repair of the theorem.

## 4. REAL relation and its exact remaining coefficients

Suppose real numbers a,b,c,e give a zero relation among

    Re U_+, Im U_+, Re U_-, Im U_- on A.

Equivalently there are complex c_+,c_- such that

    Re(c_+ U_+ + c_- U_-)=0 on A.                          (4.1)

The correspondence is c_+=a-ib, c_-=c-ie. Thus proving both complex coefficients vanish proves independence of FOUR REAL functions; it is not just a complex-rank-two assertion.

The real part in (4.1) is a real Helmholtz solution in G_D. Since G_D is connected, continuation gives (4.1) throughout that same exterior. The two scattered components are O(|x|^-1/2). Along x=r d for all sufficiently large r, the incoming real relation is therefore O(r^-1/2).

Write c_+=alpha+i beta, c_-=gamma+i delta. The real incoming part is

    (alpha+gamma)cos(kr)+(delta-beta)sin(kr).                (4.2)

Its normalized squared integral over [T,2T] tends to

    [(alpha+gamma)^2+(delta-beta)^2]/2.

The O(r^-1/2) bound forces the same mean to tend to zero, so

    gamma=-alpha, delta=beta,
    c_-=-conjugate(c_+).                                   (4.3)

This is EXACTLY the two-real-dimensional incident degeneracy of antipodal planes. The incoming calculation alone does not give c_+=0. The proposal correctly retains this relation and needs the next step.

## 5. Purely imaginary outgoing remainder: full flux and Rellich

Put c=c_+ and use (4.3). Define

    W=c U_+-conjugate(c)U_-,
    P=c p_+-conjugate(c)p_-,
    S=c s_+-conjugate(c)s_-.

Equation (4.1) makes W purely imaginary throughout G_D. Since p_-=conjugate(p_+), P is also purely imaginary. Therefore S=W-P is purely imaginary. It is an outgoing Helmholtz field because s_+ and s_- are outgoing and the coefficients are constants. This does NOT infer that a conjugate outgoing field is outgoing; no conjugate of s_+ occurs in the definition of S.

Write S=i h with real h. On every sufficiently large physical circle,

    conjugate(S) partial_r S=h partial_r h is real.

Thus the imaginary flux is exactly zero. Applying (2.1) to the full outgoing S gives

    ||F_S||_(L2(S1))^2/(8pi)=0.

The complete far field vanishes, not only selected coefficients or point samples. Rellich gives S=0 outside a large circle; continuation on connected G_D gives S=0 everywhere there. Hence

    W=P in G_D.                                           (5.1)

No homogeneous boundary condition for S was assumed or needed. In fact S=-P on Gamma before this conclusion. The argument uses pointwise reality of its outer flux and the full radiation identity, not an energy argument that would illegally discard the inner boundary. This checks the proposal's potentially fragile step without adding a new hypothesis.

## 6. Whole-wall sinusoid and the bounded Jordan conclusion

Both U_+ and U_- have zero trace on the entire Gamma, so W=0 there. By (5.1), P=0 there. If c is nonzero,

    P(x)=2i |c| sin(k d.x+arg c),

and therefore sin(k d.x+arg c)=0 for every x in Gamma.

The image of the connected Gamma under the real continuous function x -> k d.x+arg c is a connected subset of the discrete set pi Z. It consists of one integer multiple of pi. Thus Gamma lies in a single line d.x=L.

For completeness, this contradicts the original bounded open material without requiring any smooth nodal theorem. The linear function x -> d.x has its maximum and minimum on compact cl(D). Neither extremum can occur at an interior point of D, since d is nonzero and D is open. Hence both extrema lie on Gamma and equal L. Then cl(D) is contained in the line, which cannot contain a nonempty open D. Contradiction.

It follows that c=0 and hence c_-=0. The real coefficients in (4.1) are all zero. Therefore

    dim_R K_R >= 4.                                       (6.1)

The conclusion uses no particular spectral index and no positivity of eigenfunctions, q, a normal pair, or a curvature. It retains the full annular kernel and all actual normal zeros. A same-data pair with a larger kernel is not excluded by (6.1).

This is the additional carrying argument already present in the coordinator proposal. Equations (3.1)–(3.3), the explicit real coefficient calculation and the maximum/minimum explanation expand its stated standard steps. They do not repair a missing theorem. The new explanatory formulas in this review remain reviewer-authored exposition; the scoped PASS concerns the target's existing claim and proof chain.

## 7. Non-antipodal case and precise historical overlap

If e=R^T d differs from both d and -d, a real relation among the phases of U and U_g has incoming part

    Re(a exp(ik d.x)+b exp(ik e.x)).

Its four complex Fourier atoms are kd,-kd,ke,-ke, all distinct. Writing it as a finite sum of distinct exponentials, its normalized squared L2 mean on B_R tends to the sum of squared moduli of its atom coefficients. Cross means vanish: after rotating a nonzero frequency difference to the first coordinate, integration by parts or direct chord integration makes its disk mean tend to zero. The exterior relation bounds the field by O(|x|^-1/2) outside a fixed disk, whose normalized disk squared mean tends to zero. The compact interior contributes O(R^-2). Therefore every coefficient vanishes. The four real phases are independent and again dim_R K_R>=4.

This is the same incoming-rank mechanism proved in the full R016_SYMMETRY_RANK note. Using only two elements of a common isometry group requires no new finite-group representation theorem. The old finite-group note additionally gives representation multiplicities by averaging a real inner product; nothing in the present extension supersedes or enlarges that argument.

For a cyclic rotation orbit, the old lower bounds remain 2N for odd N and N for even N. The new antipodal proof adds four independent real fields from an antipodal two-direction suborbit. Combining only these paid arguments gives max(N,4) in the even case, not a general 2N assertion. For N=2 this strengthens the old incident-only bound 2 to 4; for even N>=4 the old N bound is already at least four. A real relation involving more directions could leave a real standing finite-plane sum with a nodal wall; the present single-sinusoid argument has not excluded that situation.

Thus any common isometry whose linear part moves d excludes membership in N2[2] for a hypothetical matching pair, by either the old non-antipodal argument or the newly checked antipodal argument.

For the final symmetry classification, if R fixes d then, in two dimensions, R is the identity or reflection in a line parallel to d. A nonzero pure translation cannot preserve a bounded nonempty D, because the orbit x+n t would be unbounded. If R is a reflection and g=Rx+t preserves D, the component of t parallel to its fixed line must be zero: otherwise g^2 is a nonzero translation preserving D. Hence g is an actual reflection about some affine line parallel to d. These symmetries are not excluded. Their invariant real sector must contain the two actual phases, as in the R016 note.

No conclusion is made that removing these symmetries supplies a root or a useful near-root, or that all arbitrary geometries can be reduced to this subclass.

## 8. Why geometric symmetry is different from general time reversal

There are two different operations:

1. **Geometric pullback:** exp(-ik d.t)U(Rx+t), with g preserving the ACTUAL material and annulus. Its incident term is the pure exp(ik(R^T d).x); its scattered part remains outgoing. At an antipodal symmetry this is a pure reverse-plane field constructed from the same original field. No new illumination is independently solved.
2. **Complex conjugation:** conjugate(U). Conjugate(s) is incoming. In the R001 author derivation, writing it as an entire incidence plus an outgoing part requires

       conjugate(U)=[conjugate(p)+H_g]+[conjugate(s)-H_g],
       g=-i/(4pi) conjugate(F(- .)).

   The exact source identity is conjugate(s)-H_g=-S conjugate(q). The smooth correction is not optional. Without common geometric symmetry there is no reason that the pure reverse plane alone is a common incidence.

The present target uses operation 1; it does not obtain it by dropping H_g from operation 2. In particular the antipodal relation in section 5 involves a linear combination of the outgoing s_+ and the geometrically composed outgoing s_-, not a conjugate(s_+) falsely labeled outgoing.

The R001 formula is cited here only to explain the requested distinction. The R001 time-reversal result and operator countermodel remain AUTHOR-grade; R002 does not independently accept the reviewer's own work. They are not dependencies of the accepted screen. The proof in sections 2–7 uses the coordinator's actual geometric composition, ordinary radiation and the full wall directly.

## 9. Findings, unchanged limits and first open arrow

No false or unsupported mathematical implication was found in the precise scoped target. The notation R^T d and the explicit statement that S need not have zero wall trace are useful clarifications, not carrying repairs. They are recorded only in this new dated review; target and old frozen bytes remain unchanged.

The review grants one limited nonauthor analytical PASS to:

- the common-antipodal-symmetry lower bound dim_R K_R>=4;
- its consequent exclusion from the COMPLETE multiplicity-two nested class;
- the moved-direction symmetry screen, with its non-antipodal portion explicitly classified as R016 reuse.

It does not grant a complete N2[2] result, general N2/X2/X0/M, U, B, a certified near-root, a numerical certificate or whole-problem verification. Higher multiplicity remains. Source and normal zeros remain. General hidden fluid remains. It is not two fresh terminal audits.

| Target | Status after this narrow review |
|---|---|
| Common antipodal symmetry screen | SCOPED PASS of the stated analytical claim |
| Non-antipodal moved-direction screen | SCOPED PASS; duplicate incoming-rank mechanism |
| Full N2[2] | OPEN |
| U | OPEN |
| B | NOT_CONSTRUCTED |
| Certified near-root | NONE |
| General N2 | OPEN |
| X2 | OPEN |
| X0 | OPEN |
| M | OPEN; same-source/same-S/original-mu boundary unchanged |

The screen has no remaining unsupported line within its stated hypotheses. The ONE first open arrow toward the round target is an actual original-source/geometric incompatibility for arbitrary N2[2] pairs not excluded by a common moved-direction symmetry, or a complete original-plane construction. No implication from absence of the screened symmetry to existence has been established.

## 10. Reproduction, execution and provenance

Reproduce from the two exact target hashes in TARGET_HASHES.json. Check the affine composition (3.1), the four-real-coefficient relation (4.2)–(4.3), the outgoing flux coefficient 1/(8pi), and the whole-wall connected-image argument. These steps are analytic and require no numerical replay. The explicit pullback far-field formula (3.2) checks the complete translation and rotation/reflection behavior.

READ_LEDGER.json distinguishes newly full-read target bodies from R001 metadata/hash checks and prior-context source reading. FAILURE_RECORD.json preserves the absence of new computational execution and the old failed-checker/EPERM status. No Python replay, theorem/memory search, service verifier, model spawning, permission change, Git or Goal operation occurred. No external paper theorem is imported. The root and R001 bytes are read-only.

FIRST_REPORT.md is immutable after its initial hash receipt. Current post-dispatch author feedback was not received before that report or this reconstruction. New stage files and their SHA256 manifest are confined to the R002 directory. Hash verification is byte verification, not a substitute for mathematical review.
