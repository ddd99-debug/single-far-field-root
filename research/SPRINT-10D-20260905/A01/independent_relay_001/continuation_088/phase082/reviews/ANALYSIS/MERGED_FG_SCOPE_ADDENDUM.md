# C088 ANALYSIS merged F/G statement scope addendum

Terminal verdict: CHECKPOINT.

RH_MODE=RETHLAS_ONLY. History-aware independent nonauthor statement comparison, completed 2026-09-27. This bounded follow-through checks F/G only; it does not audit H, I or J, dispatch a verifier, or reopen the earlier complete proof audits.

## Exact input and dependencies

The entire merged statement was read at `phase_082/prepared_drafts/S_REQ2_PRE_REVIEW_V2.md`, SHA256 `134e2a5a8827629439ec68acec0f712d740fb09e22bcccbdb5d329503863f57b`.

The carrying proofs previously read and independently reconstructed are R1 `ACTUAL_ERROR_COST_PROOF.md`, SHA256 `d69b49edd62117ab60c9c2db7980f55b094f0b27e672606e63749ca3201b9b02`; R3 `ACTUAL_FINITE7_CORRECTION_PROOF.md`, SHA256 `5362ec0b2e9d9d960d74388c6c4ccf8d1194b05433d52e86fe0262dd105b3991`; R1 `ACTUAL_ONE_STEP_CONTRACTION_PROOF_V3.md`, SHA256 `5a2f93fb9db582d1436a48bbc685299489da6a462c7f681dc4a43919aa9d32b3`; and R3 `RESONANT_SCHUR_ADDENDUM.md`, SHA256 `409a03b181f0b798b91ea292cf9c0bc90dd051f0232b46cbb507c431c68b982a`. Their reasoning, not their verdicts, carries this comparison. The seven-coordinate proof and the Schur definitions were reread for this follow-through.

## Quantifiers, norms and the added exact exponent

F preserves the open range 2/3<gamma<1, every positive literal budget C0, arbitrary smooth real graph pairs in the fixed chart, the uniform lower bound, witnesses in that same literal budget, and positivity of the infimum without an attained minimizer. The product space with sum norm now states exactly the total cost used in the error-cost proof. Both F and G correctly allow either sign of nonzero real epsilon. Their full residual is the actual response to the complete mixture I_epsilon, not the truncated incident response. A fixed far-field normalization factor or sign changes constants, not these exponents or zero equations.

G preserves uniqueness only inside a fixed ball |kappa|<=M0|epsilon|. It solves seven real reference coordinates and retains the complete complex residual elsewhere. No full complex degree-three cancellation or full far-field equality follows. The moving-cutoff proof supplies a uniform inverse and contraction on that ball; the merged statement does not replace it by fixed-cutoff asymptotics.

The exact residual exponent 3/2 added to G follows directly from F and the previously proved G bounds. Write R(eta)=||Delta||>0. The upper estimate R<=C_tau eta^(3/2-tau) implies liminf(log R/log eta)>=3/2. For each fixed gamma' in (2/3,3/4), the graph estimate delta<=eta^(3/4-o(1)) implies delta<=C eta^gamma' eventually. Applying F gives R>=c_tau eta^(3-2gamma'+tau), hence limsup(log R/log eta)<=3-2gamma'+tau. First let tau decrease to zero and then gamma' increase to 3/4. The limit is 3/2. This argument uses a fixed smaller exponent before passing to a limit; it does not assume a literal cost budget at gamma=3/4.

## Two definition clarifications before a standalone freeze

1. F's final sentence should specify that N is the **largest integer** with D_N=(2N-1)!!<=eta^(-1/4), or explicitly refer to G's maximal cutoff. The inequality alone also permits fixed N. At a fixed cutoff the uncancelled linear tail is nonzero and has order eta, so its residual need not have exponent 3/2. G already states the necessary maximality. Thus this is an antecedent/quantifier clarification, not a defect of the carrying proof.

2. G should give the phase normalization explicitly: if v is the common outgoing physical derivative, set W=e^(ix)v and use (T kappa)_j=-r_j Re W(r_j)/M. Its imaginary part Im W is the specified real Dirichlet eigenfield. The current phrase 'its real boundary values' is ambiguous about whether it means v or W; the reviewed Schur normalization uses W. Also, with s=e^(ikr)F/(4pi r)+O(r^-2), the degree-three outgoing coefficient corresponding to a far-field harmonic is delta t_m=k(F_b-F_a)_(3m)/(4pi), since H_3(kr)~e^(ikr)/(kr). This makes C3 an explicitly defined map on the chosen far-field space rather than speaking of a Hankel coefficient of the far field itself.

No additional F/G proof or norm mismatch was found. The first unsupported reading of the unclarified V2 standalone wording is allowing a nonmaximal cutoff in F's exponent assertion. The precise maximal-cutoff theorem is supported by the independently reconstructed proofs. The normalization clarification preserves the previously reviewed controls and constants.

## Bound repair in V3

The root then supplied `phase_082/prepared_drafts/S_REQ2_PRE_REVIEW_V3.md`, SHA256 `42401f33c334048371473e6bf0bf8d1f32072e6b5bd40169bf2a5dd66bd19100`. Its full text and a direct line comparison with V2 were read. The only changed lines are F and G: F now specifies the largest integer cutoff, and G explicitly gives W=e^(ix)v, the real W boundary formula for T, and delta t_m=k(F_b-F_a)_(3m)/(4pi). These exactly resolve the two clarification items above. V2 remains preserved. No unsupported implication or quantifier/norm mismatch is identified in F/G at this V3 hash. This binding remains restricted to F/G; it is not a review of H-J.

## Scope and reproduction

Reproduce this check by hashing the five named files, comparing F's budget with the error-cost theorem, G's cutoff and ball with the seven-coordinate theorem, and T/C3 with Schur equations (5) and the preceding W=e^(ix)v definition. The displayed logarithm argument supplies the only extra consequence used here. No new external theorem, computational experiment, model call or verification service was used.

This addendum does not claim acceptance of the unreviewed H-J components or the complete merged proof. The original fixed coefficient-one plane problem remains UNRESOLVED. Its first open arrow remains a complete admissible physical result at the original plane incidence; the present auxiliary small-activation statements do not reach that endpoint.
