# R2 independent nonauthor addendum — exact review_packet002

Terminal verdict for packet002's declared limited result: **PROVED**.

I independently checked the authored repairs, reread the entire revised proof and checked its connection to every declared conclusion. The unsupported actual nonvanishing assertion identified in my first report has been withdrawn without asserting its opposite. The new inverse-norm qualification is algebraically correct. No remaining unsupported implication was found in the declared conditional conormal estimates, complete transport identities/norms, or constrained five-response and signed fixed-t conclusions. This is an independent mathematical review of this exact limited object; it is not a verification-service return, formalization, new protected-region theorem, or original-plane CB/SC conclusion.

## Exact bytes and preservation

| Object | Actual SHA256 |
| --- | --- |
| packet002 BINDING.json | `e39e12d56cee114194210c4c3075fed36a42e64b9a622cf8046340f2d8b9db97` |
| packet002 STATEMENT.md | `5baafc4348c9bd9bf4d42cca9587d0e08d54fb668e9a435ead71e03c868318b1` |
| packet002 PROOF.md | `36e541230cd16ff8ebabe52f09c188185770813cf622110c8416e0bb456b875a` |
| packet002 REPAIR_SCOPE.md | `4f00c6c13ab83868e6e8340d88d6db95fda18e1b8f08618c0407a31b06b144d4` |
| packet002 REPAIR_TEXT_DIFF.json | `2adf815e3807a430fe4b6a6b74d3396ce7dedd8b03ef8a68b3d76dae17bee711` |
| immutable FIRST_REPORT.md | `584887cf6f1f41434b80c595e9e68e0f0cf19d3478ad1f7ec62db3219d67a34c` |
| original review CHECKSUMS.sha256 | `a822a5b647cdc0581e8855b2c2adf2ceb538bc430467a17fd6daeaf3a542d6e2` |

All 14 packet002 payloads match the new binding's lengths and hashes. A direct byte comparison shows that all 11 parent payloads other than PROOF.md are unchanged, including the statement, definitions, dependency manifest, seven historical mathematical copies and extraction-lineage manifest. Both repair operations have a unique literal target in the parent proof. Applying precisely those two operations to the original proof produces the new proof text and its exact UTF-8 SHA256 above. There are no additional proof changes hidden behind the repair description.

FIRST_REPORT.md retains its returned hash and read-only flag. All 12 original artifacts listed in the original checksum manifest also retain their original hashes. No original request, source, hash, exposure, result or delta record has been overwritten. This addendum and its separately named packet002 evidence records are additive.

The current proof is the original mathematical extraction followed by the two bound authored repairs. SOURCE_EXTRACTION_BINDINGS.json remains historical extraction provenance; it is not an assertion that the edited proof is still an untouched contiguous extract. The raw current-author extraction originals remain unread and their standalone hashes remain independently unchecked, as disclosed in the first report. The current review object itself is fully present, read and byte-bound.

## Independent review of repair 1: V_P nonvanishing

The new proof at lines 517–521 no longer asserts that V_P is nonzero at the actual fixed anchor. It also does not assert V_P=0, assume either alternative, or change definition (85).

From that unchanged definition, for real h,

    V_P h = (Im(bP) Re E(aP h) - Re(bP) Im E(aP h))/B
          = -Im(bP^sharp E(aP h))/B.

This is an exact identity on the actual reciprocal chart, with reflected coefficient conjugation. It does not by itself decide nonvanishing. The withdrawn assertion was not needed for any carrying step:

1. Clearing the denominator in the projected normal difference gives (86) for any V_P, including the zero operator. No division by V_P, its norm or a nonzero response is used.
2. The feedback inverse and outer-wall recovery in (87)–(88) use B_lambda and O_lambda. Their hypotheses are unrelated to nonvanishing of V_P.
3. The sufficient test (90) uses the actual norm of `M_(1/(1+lambda rP))(W_P+lambda V_P)`. This norm and the inequality remain meaningful whether V_P vanishes or not. No positive lower bound for it is claimed or required.
4. All source constraints and all modes remain. Withdrawing nonvanishing does not permit deletion of V_P from an actual evaluation unless its vanishing is independently proved; the submitted formula continues to retain it.

Thus the authored withdrawal resolves exactly the unsupported assertion in my first report, without weakening or changing any of the three declared conclusions. It is not a proof of the original nonvanishing assertion, and I have not supplied or accepted a reviewer-authored repair.

## Independent review of repair 2: the factor-two scope

Equation (83) is an identification of a fixed-t family:

    Jhat_t = R_t J_t D_t^-1,
    D_t = diag(beta I_h, I_dc, beta I_du, (t/t0) I_dchi),
    R_t = diag(I, t/t0),   beta=(1-t)/(1-t0).

Whenever the full inverse exists on the specified spaces, solving this identity for the inverse gives

    J_t^-1 = D_t^-1 Jhat_t^-1 R_t.

This is the order printed in the new paragraph at lines 492–496. On the complete prescribed interval, beta>=1/2 and t/t0>=1/2, so `||D_t^-1||<=2` in the product Hilbert norm. On the original output norm, however, `||R_t||=max(1,t/t0)`. Thus the appropriate consequence is

    ||J_t^-1|| <= 2 ||Jhat_t^-1|| ||R_t||,

not a bound two for J_t^-1. If the defect test has value delta<1 and the legitimate full anchor inverse has bound M_*, the corresponding estimate is `2 M_* ||R_t||/(1-delta)`. This is a consequence of the conditional inverse argument, not an assertion of numerical values or of delta<1 on the whole interval.

The independently recovered outer speed still satisfies (88):

    beta H_B = B_lambda^-1[Im E(a_lambda h)-Im(C_* z)]
             +(lambda Im fP_mu/B_lambda) O_lambda^-1 Z_lambda(h,z).

Consequently bounding H_B requires beta^-1, the actual B_lambda reciprocal, the actual propagation/source norms, and the feedback factors. The factor-two input identification alone does not bound these terms. Nor does it bound centering, source motion, geometry realization or a nonlinear step. The authored paragraph now states this explicitly. The later phrase about input recovery in the proof of (90) is read with this explicit definition of the input-identification factor, not as a competing assertion of a norm-two full physical inverse.

The original object c/t is unchanged. At dt=0 the lower row is identified as dc/t0. If t moves, `R_t D(c/t)=dc/t0-c dt/(t0 t)`, whereas differentiating the nonlinear composition R_t G also adds `(DR_t)G`. The repair makes neither of these terms disappear and introduces no joint-t Newton claim.

## Recheck of every declared conclusion on the revised proof

### Conclusion 1: actual outgoing conormal and critical angular bounds

The full Part I is unchanged but was reread and rechecked, rather than accepted from an old verdict. The real pullback must be a global diffeomorphism onto the actual truncated exterior and use the same cutoff, reference norm and enclosing sphere. Complex rotations are a holomorphic coefficient family with its stated old-anchor bounds, not physical complex obstacles. The whole three-dimensional outgoing DtN and every l,m remain in the solve.

For `F=(I+H)Fstar`, `||H||<=q<1`, the determinant and inverse bounds give the displayed d_d and d_A in their actual matrix order. The cutoff makes the entire outer DtN term cancel in the form difference. The old-anchor inverse and the explicit condition Mstar*d_form<1 give the new inverse and both Dirichlet-solution-map bounds.

Green's identity has the material-outward sign `Lambda=-a(Sf,Eh)` and actual reference area. Bilinear symmetry, including the full outgoing DtN on real spherical harmonics, gives

    <(Lambda-Lambda_star)f,h> = -delta a(Sf,Sstar h),

and therefore V6. No conjugation of an outgoing physical solution into an incoming solution occurs. The field norm is the fixed truncated H1 norm, not ordinary unweighted H1 on the unbounded exterior.

The Laurent/Chebyshev embedding representation includes both signs of n and both removable pole values. The geometric strip and d_mu reserve pay V1 and the finite Cauchy rotation derivatives. For V7 the Laplace integral gives the lower constant 3/(4pi) by its interval of length (l+1)^(-1/2), and the stated Gaussian upper constant. Combined with the spherical Sobolev weights this gives V8 from A_tau^(1/4) to A_tau^(-3/4).

For V9 all five fourth-order Leibniz terms remain. The generator extreme mass q_l and its lower bound give the squared fourth moment of order `(l+1)^(15/2) exp(2tau l)`; after the H^(-1/2) weight this is output order 13/4. The input moments require 17/4. Degree zero uses the undifferentiated bound. Thus the corrected r=0,4 signatures, constants and fixed rotation margin remain paid.

The physical metric gives area `r^2 M_r sqrt(J_r)` and normal derivative `(r sqrt(J_r))^-1 partial_s`. These give the ordered gauge expression and V10. The reciprocal-root bound uses the supremum of the inverse root, and multipliers act at input order p and output order p-1. The qualification concerning actual X_1, extra inner radial width, and Q resampling is unchanged. None of this relies on either repaired sentence. Conclusion 1 follows under precisely its declared forward/domain hypotheses; no new numerical certificate is required for the conditional estimate.

### Conclusion 2: complete transport, norms, and frozen rows

The complete Laurent solution for f_n and f_-n has the two means `Qdot=Q(A0-B0)` and `f0=B0`. Their difference yields the sine coefficients in (57) with the exact 4Q^n inner term. Multiplying by `partial_theta F=-sin(theta)F_mu` gives the sign in (58), includes both poles and retains the derivative of the actual residual. The inner tangential contribution is zero because the entire inner value trace is zero.

The triangular Legendre/Chebyshev conversions have the displayed coefficient bounds and weighted Schur sums. Their polynomial weight ratios are at most one for p>=0; neither conversion spends angular width. The sine multiplication is the sum of its two weighted shifts, including the return to degree zero. Since H-sigma=log(1/Q), the exact Q^n propagation cancels the inner exponential width difference and proves (61), separately at p and p+1. Leading Hilbert transport remains order zero rather than an invented smoothing gain.

The full physical derivative is (62). It retains the actual inner normal source, the source/control derivatives c_j DQ_j, the diagnostic term -i dchi F, and outer transport. Applying the frozen R equation yields (63), and substituting into w yields `O=I-D_B M_(r_mu/b_R)` in the displayed order. Applying minus the frozen J gives the plus sign of j_mu w in (66). This is not differentiation of J_b F.

The multiplier bounds `||R||<=1+|u|/v`, `||M_(R F_mu)||<=rG` and `||M_(J F_mu)||<=J0G`, followed by the actual O inverse, give (67). The full right-side bound is `dB B0 r(E0 A0+C_L)+dA`, so all four source/parameter columns and both physical low rows are included. The actual normalization N0, its input/output weights and finite exceptions remain indispensable. The bottom dc/t rows are unchanged; the weighted scalar flux obligation is not deleted. Neither authored repair changes any of these equations or hypotheses. Conclusion 2 follows on exactly the submitted spaces, subject to the stated inverse tests or a separately established O inverse.

### Conclusion 3: constrained responses, real identification, signed feedback

At the fixed actual anchor walls and source center, matching the h, m and p coefficients gives (73). Whole-field linearity gives (74), and both normal traces and the outer value give (75). The anchor normals are retained. The four residual coefficients are linked to the same real t,u,chi,c and are not independently adjustable complex loads. On changed geometry W_current[I*] has its actual outer trace; the fixed-wall zero simplification cannot be carried over.

Direct substitution gives `R(zeta w)=-(|zeta|^2/v) Im w` and the real projection in (76). Subtracting the actual ratios Re bbar/Im bbar proves (77), its signed remainder (78), and the multiplier bound (79), without an assumption that a paired-normal operator vanishes or is nonzero.

At fixed geometry, differentiating the complete physical diagnostic F and then applying the frozen division by zeta gives all four columns in (80). Differentiating F/zeta itself would add `-Fbar/zeta` to the u column. This distinction is unchanged. On the full specified t slice, the actual source columns scale by beta, t/t0 and one, which gives (81)–(84) and the real D_t identification. The repaired norm qualification has been independently checked above.

For the signed defect, subtracting the projected anchor row gives

    [T_lambda E(a_lambda h)-T0 E(a0 h)]
       +nu_lambda Im(C_* z).

Clearing 1+lambda rP yields (86) with its positive finite-source sign. With `w_hat=beta(D_B H_B-D_A H_A)` and `H_A=h/beta`, the actual outer R equation gives (88); substituting back yields `O_lambda w_hat=Z_lambda`. The beta factors in the residual derivative and actual tangential speed cancel, giving exactly the positive transport term (87). Both means, the physical low rows, all finite columns, and all angular returns survive.

The reciprocal and O_lambda hypotheses in (89) are sufficient tests only. The full identified-operator defect is bounded by

    ||calN|| |c0| [|lambda| S_lambda+Q_lambda+Tcost_lambda].

With a legitimate full anchor inverse, (90) is the complete-operator Neumann criterion. A finite 2x2 core is not substituted for that inverse. No favorable value is claimed for these tests. This calculation works equally if V_P vanishes and if it does not. Conclusion 3, with the explicit D_t^-1 norm scope and unchanged original-t object, follows as stated.

## Physical source, domain, center and remaining boundary

All responses remain actual whole-exterior responses to the fixed source templates. Strict nesting makes every B evaluation a fluid evaluation for A. Only the scattered remainder is outgoing; the total outer-sphere condition retains the full incident forcing. The complete plane is not replaced by finite harmonics.

The actual flux is `Im integral_B conjugate(F)b dS=0` with true area. Nonlinear scalar-constant recovery still needs the actual nonzero flux coefficient after re-solve; this is not furnished by a small norm bound or by either repair. The uncentered solve and once-only barycenter transformation are unchanged. The barycenter differential on centered A is `Vol(A)^-1 integral x3 H_A dS`; source motion adds the recovered `s(partial3-i)I` exactly once. At off-zero walls the tangential and phase transport terms remain. The new D_t qualification does not bound these additional physical costs.

At t<1 the auxiliary entire incident remains. At the upper endpoint of this t slice lambda=1 and Fbar=fP/2. No new protected state range, nonlinear legal step, original-plane return, or general CB/SC result is asserted or follows. The first open arrow toward that larger target remains **actual full response data -> a useful favorable complete signed feedback bound on a demonstrably new protected region**, followed by the required scale, flux, source and geometry budgets. This open research implication is outside the limited theorem assessed here.

First unsupported line within the revised declared proof: **none identified**. Remaining mathematical limitations are the explicit conditional inputs and larger-target boundary just described. The nonvanishing of V_P remains undecided here and is no longer a submitted assertion.

## Change from my initial assessment

My first report rejected the literal packet001 proof solely for its unsupported ancillary actual nonvanishing assertion, while independently deriving the declared limited conclusions. That historical report remains valid for its bound bytes and remains immutable. Packet002 removes precisely that assertion and makes the existing norm-scope restriction explicit. I checked the revised whole proof and both repairs independently; the present verdict attaches only to the new hashes above. It is not inherited acceptance, an interpretation of a peer verdict, or acceptance by the author of a reviewer patch.

## Metadata clarification without alteration of originals

The authorized stage is **RH_MODE=RETHLAS_ONLY**. My original records used `AUDIT_RH` as my label for the independent-audit role. That label did not record execution of another RH workflow, a service stage or formalization. It was inaccurate if read as the authorized stage mode; this addendum corrects that interpretation while leaving the original literal fields unchanged. Review role remains R2 independent NONAUTHOR. Requested model remains gpt-6-astra with reasoning effort ultra; no fork or new role was created. Backend remains UNKNOWN. Runtime model attestation is unavailable in the permitted interface. Actual service, descendant and model-change action counts are all zero. No configuration was read or changed for this clarification.

For the dependency-table metadata, the exact literal row currently present in FIRST_REPORT.md at its preserved returned hash is:

    | DEPENDENCIES.md | `241fbdb8558567c417174176a785ae3b23f721c03bcad21e3082754b16879328` |

The original SOURCE_HASH_RECORDS.json and a new independent hash of both packet copies give the same actual value:

    241fbdb8558567c417174176a785ae3b23f721c03bcad21e3082754b16879328

The earlier pre-freeze drafting typo was `241fbdb8558567c417174176a7853b23f721c03bcad21e3082754b16879328`; its correction before the first report's freeze was already recorded in the original REVIEW_LOG.md. Accordingly there is no dependency-table mismatch in the actually returned, immutable report at hash 584887cf... . This note preserves and distinguishes the drafting typo, the literal frozen entry and the authoritative actual hash. No post-return correction to FIRST_REPORT.md has been made, and no typo has been reintroduced into it.

## Source/exposure and evidence changes

New mathematical text read: the entire 592-line packet002 PROOF.md, the unchanged current STATEMENT.md, and both repair documents. The new binding was fully read and checked. The unchanged definitions/dependencies retain the exact byte identities and the same FULL/PARTIAL/UNREAD reading scope documented for the first review; I do not relabel previously unread C105 sections as read merely because they were hashed again. The original raw extraction files remain unread. No additional mathematical source or hypothesis was imported.

REPAIR_SCOPE.md and the repair diff are lead-authored input. Their descriptions of intent are not independent acceptance. No peer report, peer directory, root/author outcome file, B006/C006 check, or old/current service return was read. The only additional operational information is the user's instruction that the initial reports are frozen and the metadata clarification above; no other review outcome was supplied. Previously disclosed historical labels remain subject to the same exclusion from proof premises.

Reproduction: VERIFY_PACKET002.ps1 recomputes both packet bindings, all 14 payload hashes/lengths, unchanged input bytes, the exact two-edit reconstruction and preservation of the original report/evidence. Its literal output is saved separately in SOURCE_HASH_RECORDS_PACKET002.json and PACKET002_BINDING_CHECK.log. SOURCE_READ_REGISTRY_PACKET002.json and EXPOSURE_PACKET002.md record the cumulative exposure accurately. REQUEST_STATUS_PACKET002.json is a new status record, not an overwrite of the original. CHECKSUMS_PACKET002.sha256 binds the additive artifacts and preserved originals.

No descendants, services, memory calls, public retrieval, numerical scattering, Goal/Git/config/account actions, stage FINAL_READY, or messages to other roles occurred. No request remains pending. The addendum is complete for this bounded review and does not launch further research.
