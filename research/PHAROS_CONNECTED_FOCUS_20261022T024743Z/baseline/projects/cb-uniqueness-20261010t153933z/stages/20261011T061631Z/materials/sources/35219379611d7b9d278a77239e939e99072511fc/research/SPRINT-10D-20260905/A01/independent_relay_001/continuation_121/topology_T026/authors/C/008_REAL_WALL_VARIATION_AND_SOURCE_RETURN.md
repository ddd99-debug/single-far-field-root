# C008 — actual real wall motion: some source returns exist, many do not

AUTHOR_RESEARCH. Bounded follow-through on A003, as requested by lead. This is not a new role, a new controller, a P1 claim, or a revival of an old near-round continuation. The purpose is to distinguish fixed-wall cancellation from genuine physical geometric freedom, and then locate the exact missing complete correction.

## 1. Full actual derivative after first-wall physical return

Take ANY fixed smooth radial A compactly in B, with the original fixed p, and let U_A[p] be the actual complete soft-wall total field. Put

    F=U_A[p]|partialB,
    q_A=partial_nuA U_A[p],
    qtilde_B=partial_nuB U_A[p]|partialB.

qtilde_B is generally NOT q_B[p] before F=0. Normals are material outward; B lies wholly in A-fluid. Let H_A,H_B be real smooth NORMAL wall velocities. Under their smooth ambient deformations, the complete pulled-back derivative is

    dotF = -Tr_B P_A[H_A q_A] + H_B qtilde_B.            (8.1)

Only the actual source has been differentiated; the incident p has zero Eulerian derivative. There is no free physical density in (8.1). This formula is not claimed new and does not assert that it is surjective.

For clarity its analytic existence is paid as follows. Truncate the true exterior by a fixed sphere and impose its COMPLETE outgoing DtN. The fixed operator is a Fredholm isomorphism: compare with the coercive form with positive mass and principal DtN (l+1)/R, use compact volume embedding and the order-minus-one DtN remainder, and remove its kernel by outgoing uniqueness. This is the full fixed-domain derivation read in C120 C003 §2. A smooth ambient diffeomorphism equal identity near that sphere pulls a fixed H_A deformation back to this domain. Its metric/mass coefficients are differentiable in the parameter in operator norm, so the inverse is differentiable by the resolvent identity. Differentiating the zero complete trace and subtracting material transport gives the outgoing Eulerian field W_A with boundary -H_A q_A. Direct uniqueness gives W_A=-P_A[H_A q_A]. Pulling its trace to the moving B wall adds H_B qtilde_B, proving (8.1). Local elliptic estimates give the needed smooth collar derivatives. No bounded-interior resonance is removed.

If a proposed source change tau inside the SAME fixed K realizes that first-wall tangent, its outgoing field must equal W_A on G_A. Thus its actual farfield dotf_A must meet C007's full volume budget

    sum_lm |(dotf_A)_lm|²/I_l(rho)<infinity,             (8.2)

and also the stronger smooth-K support requirements. A source inverse has not been obtained by merely writing (8.1).

Even if (8.2) is paid, deleting the complete second-wall derivative requires the FUNCTION identity

    H_B qtilde_B=Tr_B P_A[H_A q_A].                      (8.3)

Both H variables must remain real. At points qtilde_B!=0, its necessary phase condition is

    Im(conjugate(qtilde_B) Tr_B P_A[H_A q_A])=0.

At every zero of qtilde_B the whole right side of (8.3) must vanish; those points cannot be divided out. At a matched pair only, qtilde_B=q_B[p]. At an unmatched pair, solving dotF=-F would instead involve Tr_B P_A[H_Aq_A]-F with the same pointwise phase/zero obligations, and still need a nonlinear remainder bound and actual small-step regime. No nearroot or solved inverse is asserted.

## 2. Exact attained source return under a real translation

Suppose ONE wall A has already been physically attained by an A003 source sigma=p(i h1-h2), with both h_i real smooth and support in a compact set K_0 strictly inside the allowed source ball and with positive material clearance. Let z be any sufficiently small REAL translation vector so K_0+z remains in the allowed core. Then

    A_z=A+z,
    U_z(x)=exp(ik d.z)U_A[p](x-z),
    sigma_z(y)=exp(ik d.z)sigma(y-z)
              =p(y)[i h1(y-z)-h2(y-z)].                (8.4)

These are exact formulas. They retain coefficient-one p because exp(ik d.z)p(x-z)=p(x), and the scattered part remains outgoing. The source variables h1_z,h2_z are just REAL translated functions, with identical norms and controlled full support. The complete A_z wall is zero, and uniqueness identifies U_z with its actual p-response. The infinitesimal wall speed is z.nu_A and dot h_i=-z.grad h_i. This is an actually attainable, nonzero real geometric correction in the SAME two-real source encoding, with every source moment and tail controlled by the exact formula.

It gives no second-wall correction. If B is also translated, the complete pulled-back residual is

    F_z(x+z)=exp(ik d.z)F(x).                            (8.5)

Its norm is unchanged on the translated actual wall. Thus this lawful source return disproves a blanket 'all real wall motion is killed by fixed-wall cancellation' inference, but it cannot reduce an existing two-wall mismatch. It is ordinary physical covariance, not a new matching mechanism.

The one-wall premise is nonvacuous without an assumed source inverse: for a centered sound-soft ball, its exact full scattered expansion is analytic on punctured space by C006's complete bounds. Choose 0<r0<r1<rho inside that ball, and a smooth radial cutoff chi equal zero for r<=r0 and one for r>=r1. Set s_tilde=chi s_A and sigma=-(Delta+k²)s_tilde. This is a smooth compact annular source strictly inside rho; its outgoing potential equals s_tilde because their difference is an entire outgoing homogeneous field. Thus it exactly realizes the actual one-wall response outside A. Returning h1,h2 by (7.2) preserves reality. This is a complete-source construction for ONE known wall, not a pair.

## 3. Exact nonautomatic obstruction for real wall correction

At that attained centered ball A=B_a(0), choose a nonzero real smooth bump H supported in a proper boundary patch where q_A is nonzero. Such a patch exists: otherwise q_A would vanish on the whole wall, and Cauchy uniqueness would contradict the incident plane. Shrink the patch so |q_A| is bounded below there. The genuine outgoing first shape field is

    W_H|partialA=-H q_A.

This boundary function is nonzero somewhere and zero on a nonempty open portion of the analytic sphere. It cannot be a real-analytic function on the connected whole sphere. But ANY source supported inside B_rho with rho<a gives an analytic potential in a neighborhood of that sphere, so its trace is real analytic. Therefore NO such interior source can represent this actual first shape field, even though H is a perfectly legal real smooth wall velocity and the complete direct shape response exists.

This is an actual source restriction on a true p-response, not an arbitrary coefficient sequence. By the exact volume range theorem C007 it forces

    sum_lm |(dotf_A[H])_lm|²/I_l(rho)=infinity             (8.6)

for EVERY fixed rho<a. It is an all-mode obstruction, despite exact solvability of any finite moment subproblem in the enlarged L² source class. No finite truncation, float or hidden m restriction is used.

The same issue can be seen explicitly in the actual sphere coefficients. For g=H q_A,

    (dotf_A)_lm= -(-i)^(l+1)g_lm/[k h_l^(1)(ka)],

so the precise source cost is

    sum_lm |g_lm|²/[k²|h_l^(1)(ka)|² I_l(rho)].          (8.7)

The complete radial estimates give an equivalent high-degree weight

    (a²/rho³)(2l+3)(2l+1)²(a/rho)^(2l).

All finite exceptional degrees remain exact. Hence arbitrary C^infinity wall controls are not automatically bounded controls in A003's compact inward-source class. This conclusion does NOT say every real velocity fails: (8.4) supplies an exact family that succeeds. Finite harmonic H also has a rapidly decaying product with the complete actual sphere normal, and its one-wall tangent pays (8.7); no nonlinear two-wall extension is inferred from that linear fact.

## 4. Why this is a genuine nonlinear source-class limitation, not only a tangent issue

A potential with a compact source separated from a zero wall is real analytic on a FULL neighborhood of that wall. At a wall point where its actual normal q is nonzero, choose a constant phase alpha with Re(exp(-i alpha)q)!=0. The real-analytic function Re(exp(-i alpha)U) then has nonzero normal derivative. The real-analytic implicit function theorem makes its local zero surface analytic. The actual smooth wall, contained in that surface with the same dimension and tangent chart, equals it locally. Thus every REGULAR wall patch of an A003-realizable field is analytic. No global nonvanishing-normal hypothesis is added.

Start on a nonzero-q analytic patch of the attained ball and deform it by a real smooth bump that is flat but nonzero arbitrarily near an interior seam. This gives a nonanalytic smooth graph there. Smooth dependence of the actual direct response under a sufficiently small fixed smooth deformation, proved by the pulled-back inverse above, preserves nonzero q at that seam. The new actual p-field therefore cannot have ANY separated compact inward-source representation: such a representation would make that nonanalytic regular wall analytic. The geometric deformation remains a finite smooth ball-like material with connected exterior.

This excludes those new actual responses from the chosen SOURCE class, not those geometries from CB/SC or from possible same-data pairs by another route. It is not an expansion of C120's near-round exclusion and does not import C096 shared-wall rigidity. It simply exposes the analyticity cost of prescribing a source strictly inside material. A003 explicitly calls itself restricted, so this result qualifies potential correction claims rather than refuting A003.

## 5. Researched mechanism boundary

Joint real wall motion does leave physical freedom. Some of it has a complete attained source return, while other perfectly lawful real motions cannot be represented in the fixed compact source class. Neither fact solves the simultaneous complex equation (8.3) or the nonlinear F=0 condition. The exact first unproved arrow is a phase-changing REAL joint-wall correction of an attained or quantitatively near matching state, with its actual full source return, complete Cauchy residual, nonlinear remainder and finite geometry gaps controlled. No such state or correction has been produced here.

This is the stopping boundary of this bounded generator follow-through unless the lead supplies a concrete further state/mechanism. No denied service is retried, no new role is requested, and no theorem acceptance is implied. Reproduction is analytic from the complete actual exterior inverse, the stated source kernel, and exact spherical projections; no code execution or numerical evidence is needed.
