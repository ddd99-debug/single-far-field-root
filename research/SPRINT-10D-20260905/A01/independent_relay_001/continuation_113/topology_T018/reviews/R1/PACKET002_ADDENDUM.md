# R1 independent nonauthor addendum — exact packet002

Date: 2026-10-05. Same bounded R1 NONAUTHOR context; RH_MODE=`AUDIT_RH`. Requested model/effort remain `gpt-6-astra` / `ultra`, no fork and no descendants. Backend UNKNOWN; no configuration inspection or model-setting claim is made. This is a review of authored replacement bytes, not a reviewer-authored repair and not inherited acceptance from packet001.

## 1. Exact inputs and immutable first report

| Object | Actual SHA256 |
|---|---|
| packet002 BINDING.json | `e39e12d56cee114194210c4c3075fed36a42e64b9a622cf8046340f2d8b9db97` |
| packet002 PROOF.md | `36e541230cd16ff8ebabe52f09c188185770813cf622110c8416e0bb456b875a` |
| packet002 STATEMENT.md | `5baafc4348c9bd9bf4d42cca9587d0e08d54fb668e9a435ead71e03c868318b1` |
| packet002 DEFINITIONS.md | `482812a09e276b67a30f60ca37097533171bd6adc592822d623293172aa4d96f` |
| packet002 REPAIR_SCOPE.md | `4f00c6c13ab83868e6e8340d88d6db95fda18e1b8f08618c0407a31b06b144d4` |
| packet002 REPAIR_TEXT_DIFF.json | `2adf815e3807a430fe4b6a6b74d3396ce7dedd8b03ef8a68b3d76dae17bee711` |
| parent packet001 BINDING.json | `de90fa7e4e955493d8c5868d91a1f4aada6d4356fb3cf4dfeffcdb2aa414f1c5` |
| parent packet001 PROOF.md | `52e8a653ea3ed17a7914f43e058c403746de5cf06087f5e690b94bcf017213d6` |
| R1 FIRST_REPORT.md, preserved | `ef426ac74d29dc14ca0344c675cc5a3f7bb45107502cc46f2ccd076200609c62` |

All 14 packet002 binding entries match their exact lengths and hashes. All 11 shared entries other than PROOF.md are directly byte-identical to their packet001 counterparts, including all seven historical mathematical dependencies, statement, definitions, dependency list and extraction manifest. The manifest's parent binding matches the actual parent binding.

Applying the two literal edits in REPAIR_TEXT_DIFF.json to the actual parent proof, preserving its line endings and every other byte, reconstructs **the entire** packet002 proof exactly. Both edit anchors occur once. The reconstructed proof has the stated new hash and length 30,300 bytes. There are no additional proof changes hidden by the described diff.

FIRST_REPORT.md still has its original 27,108 bytes and the hash above. All 12 original R1 evidence files covered by CHECKSUMS.sha256 remain unchanged. No original report, exposure, request, source, state, or hash record was overwritten. The packet002 evidence is stored in separately named files.

## 2. Independent correction to my earlier assessment

Packet001's proof, immediately after (86), asserted:

> In particular V_P is not zero

and justified that assertion by saying `E(aP h)` need not be `bP` times a real function. I should have flagged this sentence. A statement that a relation need not hold does not prove that it fails for the **specified actual geometry and plane response**. It neither supplies a real velocity witnessing nonvanishing nor excludes cancellation for that actual operator.

My FIRST_REPORT section 10 checked the signed identity and warned against setting `V_P` to zero, but did not separately flag the opposite, unsupported nonvanishing assertion in the literal proof. Its “first unsupported line ... none found” assessment must therefore be qualified: the parent proof contained this unsupported ancillary assertion, although the declared conditional identities and sufficient tests did not depend on it. This addendum records that correction openly; the first report's bytes remain immutable. This is a correction to my proof audit, not merely a metadata change.

The diagnosis is **missing proof of that actual nonvanishing**, not a proof that `V_P=0` or that the nonvanishing assertion is false. No peer conclusion, generic example, numerical experiment, or new physical construction is used to decide it.

The second repair agrees with the distinction already made in FIRST_REPORT sections 9–10 between undoing `D_t` and estimating the whole physical inverse. The new text additionally displays the necessary right factor `R_t`; I check that factor explicitly below. The earlier report should not be read as providing any omitted `R_t` or outer-recovery bound.

No literal correction to the earlier report's hashes, date, packet001 file count, read-coverage metadata or backend disclosure is needed. Packet002 has 14 entries; the earlier count of 12 was and remains correct for packet001.

## 3. First authored repair: no conclusion about actual V_P nonvanishing

I rechecked (85)–(86) from the actual frozen projection, without a premise that either signed operator vanishes or does not vanish. With `T0=Re-n0 Im`, `B=Im b0`, `rP=Im bP/B`, `qP=T0 bP/B`, and a real admissible `h`, put `X=E(aP h)`. Direct cancellation gives

`V_P h = rP T0 X-qP Im X`

`         =[(Im bP) Re X-(Re bP) Im X]/B`.

All real and imaginary parts here are the packet's coefficient-reflected functions. This calculation identifies the actual cancellation whose failure would need proof for a nonvanishing claim. It does not assert such failure. On real points it is also `-Im(conjugate(bP)X)/B`; no division by `bP` is needed or licensed.

For the normal-only defect, use the exact identity

`T_lambda=T0-[lambda qP/(1+lambda rP)] Im`.

Subtracting the anchor normal term and clearing the denominator gives

`T_lambda E((a0+lambda aP)h)-T0 E(a0 h)`

` =lambda M_(1/(1+lambda rP))(W_P+lambda V_P)h`.

The source contribution is the difference of `-T_lambda C_*` and `-T0 C_*`, hence **plus** `nu_lambda Im(C_* z)`. These are exactly both terms of (86). The derivation does not divide by `V_P`, compare its norm with a positive lower bound, or use a witness for its nonzero value.

Equations (87)–(88) depend on the actual `a_lambda`, `B_lambda`, residual derivative and transport operators, not on a nonvanishing assertion about `V_P`. The sufficient condition (90) uses the norm of `M_(1/(1+lambda rP))(W_P+lambda V_P)`; that norm is defined whether `V_P` vanishes or not. If it vanishes, the same formula and sufficient test still apply with that term equal to zero. This is not an assertion that it actually vanishes or that the resulting test is favorable.

Therefore the authored withdrawal removes a logically unsupported ancillary assertion without changing any declared hypothesis, identity, estimate or sufficient-test conclusion. The replacement paragraph accurately states the unresolved status of actual nonvanishing. No reviewer patch or additional physical hypothesis is needed to obtain these conclusions from the revised text.

## 4. Second authored repair: the precise meaning of the factor two

The original nonlinear lower object is still `c/t`. At fixed `t`, the output identification is

`R_t=diag(I,t/t0)`

and changes `dc/t` to `dc/t0`. For variable `t`, (72) still retains `-c dt/(t0 t)` in `R_t D(c/t)`; that term is canceled only when differentiating `R_t G` as a different expression. The repair does not extend the fixed-t correction claim to a joint-t Newton solve.

On the prescribed interval, `beta=(1-t)/(1-t0)>=1/2` and `t/t0>=1/2`. Thus the real product-space identification

`D_t=diag(beta I_h,I_dc,beta I_du,(t/t0)I_dchi)`

has

`||D_t^-1||=max(beta^-1,1,t0/t)<=2`.

This is the inverse referred to by the unchanged statement's claim about the **real domain identification** in (83). It is not the inverse of `J_t` or of `Jhat_t`.

From `Jhat_t=R_t J_t D_t^-1`, elementary ordered inversion, when the complete inverse exists, gives

`J_t^-1=D_t^-1 Jhat_t^-1 R_t`.

Consequently, in the declared product norms,

`||J_t^-1|| <= 2 ||Jhat_t^-1|| max(1,t/t0)`.

The last factor is the actual norm of `R_t`. On the full interval it can be as large as `(1+t0)/(2t0)`; it cannot be silently absorbed into a universal two. If `epsilon` denotes the full left side of (90) and `epsilon<1`, the same Neumann argument gives `||Jhat_t^-1||<=M_*/(1-epsilon)`, with `M_*` the assumed complete anchor inverse norm. This makes the roles of the inverse estimate, `D_t` and `R_t` separate. It asserts no evaluated or favorable value of `epsilon`.

I also checked the actual outer recovery instead of treating it as a coordinate block in `D_t`. Equation (88) retains

`beta H_B=M_(B_lambda^-1)[Im E(a_lambda h)-Im(C_* z)]`

`          +M_(lambda Im fP_mu/B_lambda) O_lambda^-1 Z_lambda(h,z)`.

Its norm therefore depends on `beta^-1`, the actual reciprocal multiplier, the complete transfer/normal and finite-source operators, and the feedback inverse and multiplier. None of these extra norms is bounded by the number two merely from (83). For an inhomogeneous physical correction, the actual residual also enters the recovery load as stated following (62); it is not erased by this identification.

The authored inserted paragraph has the correct operator order and explicitly retains both `R_t` and outer-wall costs. The later phrase after (90), “physical input recovery cost at most two,” is now expressly qualified by this paragraph and the preceding formula (83) as the `D_t^-1` identification cost alone. It supplies no whole-field, whole-pair, nonlinear-step or original-unscaled-inverse bound of two.

## 5. Current check of every declared conclusion

I read the entire revised PROOF.md, not just the repair paragraphs, and reread the unchanged STATEMENT and DEFINITIONS. The following checks apply to the **new proof hash**. The identical dependencies supply the same already-read mathematical definitions and derivations; their earlier outcome labels are not used as premises.

### Conclusion 1: conormal difference, analytic orders and physical gauge

The real global pullback remains an explicit requirement. The cutoff is unchanged near the same enclosing sphere. The complex rotated coefficients are on a fixed reference annulus and a genuine interior strip, not a physical complex exterior. V1's Laurent estimate includes both signs and the removable poles. Its positive geometry margin is unchanged by either edit.

Writing `F=(I+K)Fstar`, `||K||<=q<1`, still yields determinant difference `Dstar[(1+q)^3-1]` and matrix difference `Dstar kappa^2[(1+q)^3/(1-q)^2-1]`. The mass term is multiplied by `k^2`. The full outgoing spherical DtN cancels in the coefficient difference. With `theta=Mstar d_form<1`, the zero-inner-trace inverse has norm at most `Mstar/(1-theta)` and the full Dirichlet solution norm at most `Cstar/(1-theta)`.

The bilinear form is symmetric because the coefficient matrix and complete spherical outgoing DtN are bilinearly symmetric. The material-outward sign is minus the inner annular sign. Replacing the trace lifting by the other outgoing solution and using the zero-trace equation gives exactly V5 with its minus sign and V6 with `Cstar^2 d_form/(1-theta)`. The area Jacobian is included, and the norm is on the truncated exterior, not ordinary full-exterior `H1`.

For V7, on the interval of length `1/sqrt(l+1)` the normalized Laplace integrand is at least `3/4`; the resulting lower constant is `3/(4pi)`. The Gaussian upper integral is `sqrt(pi)/(2sqrt(2 a_tau l))` for positive degree and yields the stated `C_tau` after the `sqrt(l+1)` conversion. Degree zero is treated separately. Covariance, finite output projection and completion therefore give `A_tau^(1/4) -> A_tau^(-3/4)` with the stated V8 constant.

At fourth order, all five Leibniz terms remain. The fixed rotation margin pays their `j! r_rot^-j` factors; the extreme generator mass supplies the `2^-9` lower moment bound for positive degree. The undifferentiated estimate pays degree zero. Thus V9 keeps input `17/4`, output `13/4` and the displayed `sqrt(C_tau)[1+sqrt(512)S4]` constant. No undifferentiated input is substituted. The physical variational problem retains all azimuthal degrees even though these coefficient estimates act on the axial subspace.

The meridian normal factor and area remain `(r sqrt J)^-1` and `r^2 M sqrt J`. Hence the gauge has `B_Phi=alpha_g+M^-1/2 Lambda M^-1/2`, and telescoping in order gives V10. Right and left multipliers act at orders `p` and `p-1`; the inverse-root bound uses the infimum of the complex magnitude through `sup |Mstar|^-1/2`. Neither repair alters or supplies an extra assumption for this conclusion.

### Conclusion 2: complete transport, its norms and frozen feedback

Subtracting the two Laurent coefficients gives (57); their means give `Qdot=Q(A0-B0)` and `f0=B0`. Using `partial_theta F=-sin(theta)F_mu` gives (58), including its sign and polar regularity. A Fourier constant being killed by `Hper` does not remove either physical mean or a low row.

The normalized Legendre-to-Chebyshev entries are bounded by `2/sqrt(pi)` and the reverse entries by `sqrt(4pi)`. Degree triangularity and the two weighted Schur sums supply the `1/(1-exp(-tau))` constants at the same positive width for `p>=0`. The lowering and raising sine shifts yield `[exp(-tau)+2^p exp(tau)]/2`. The exact factor `Q^n` cancels the inner-to-outer width change in `S_D`, giving `2/(1-Q^2)`, while the outer `C_D` bound is `(1+Q^2)/(1-Q^2)`. This reconstructs (59)–(61) on their declared spaces without an angular loss or unrecorded smoothing. Both orders are required if a one-order remainder is composed.

Differentiating the complete actual problem gives `DF=-E(aH_A)+bH_B+L-F_mu w`. The source load retains control and parameter terms; the outer tangential term is present off zero. Applying the current frozen `R`, solving for `H_B`, and substituting into `w=D_B H_B-D_A H_A` gives (63)–(64) with ordered feedback `I-D_B M_(r_mu/b_R)`. Its Neumann test is conditional. Applying frozen `J_b` after differentiation gives (66), not the derivative of `J_b F`.

The estimates `||R||<=1+|u|/v=r`, `||J_b||<=J0`, `||M_(r_mu)||<=rG` and `||M_(j_mu)||<=J0G` lead by block submultiplicativity to exactly (67). Its `N0` is the actual full high/low normalization norm. Both low rows, four source/control coordinates, all high-to-low returns and unchanged bottom control rows remain. Neither repair changes this proof, and neither yields a small value of `G` from a weaker residual norm.

### Conclusion 3: linked five responses, lawful rescaling and signed tests

Matching the `h` coefficient in the actual incident fixes `kappa`; the remaining plane and `m` coefficients are exactly `t-kappa t0` and `-(1-t)exp(i chi)(u-u*)/zeta*`. The same complete exterior solver is complex linear, so (73)–(75) hold for the fields, both normal traces, and the outer values with their linked real parameters. The anchor normal terms are retained even when the anchor value trace is zero. Changed geometry must use its recomputed anchor-incident response and cannot discard that trace.

Directly, `R(zeta w)=-(|zeta|^2/v)Im w` and `S(zeta w)=Re w+(u/v)Im w`, which reconstruct (76). Expanding the actual real/imaginary normal ratio gives (77); separating its first-order paired term gives the signed remainder (78) and the multiplier-Neumann bound (79). No additional claim of actual nonvanishing is needed here either.

Differentiating the physical phase-normalized residual before dividing by the frozen `zeta` gives all columns in (80), including control-source derivatives and the phase diagnostic. Differentiating `F/zeta` as a nonlinear map instead has the additional `-Fbar/zeta` in the `u` column. The proof continues to distinguish them.

On the specified entire t slice, `t-beta t0=beta lambda` gives (81). The source columns scale exactly by `beta`, `t/t0` and one, yielding (82) and the anchor load (84) after the real identification (83). No trial field is asserted to have an outer zero there. Sections 3–4 above verify the repaired scope and signed defect.

For completeness the imaginary recovery equation is

`-Im E(a_lambda h)+beta B_lambda H_B+Im(C_* z)-lambda Im(fP_mu) w_hat=0`,

where `w_hat=beta(D_B H_B-D_A H_A)` and `H_A=h/beta`. It yields (88), and substitution yields `O_lambda w_hat=Z_lambda` with the negative source sign. Applying the frozen projection gives the positive additional term (87), with the beta factors canceled once. Both Laurent means still use the recovered actual speeds. Formula (86) was independently recomputed above and retains its positive `nu_lambda Im(C_* z)` source term.

The norm of the combined complete signed defect is bounded by the bracket in (90) times `||calN|| |c0|`; the bottom-row defect is zero. Given the separately legitimate complete anchor inverse, (90) is an ordinary sufficient Neumann condition. Its use requires the actual complex reciprocal and feedback inverse, for instance from (89). Nothing in the argument requires `V_P!=0`, proves (89)–(90) favorable on the full interval, or replaces the full inverse by a finite core.

## 6. Scope, source and exposure changes

The mathematical hypotheses and declared conclusions are unchanged. No new source, actual state, inverse premise or protected domain is introduced. The withdrawal does not silently replace an actual response by a free one, and the norm qualification does not weaken the stated bound for `D_t^-1`. It prevents that bound from being misread as a different theorem.

New substantive source exposure consists only of the revised proof, REPAIR_SCOPE.md and REPAIR_TEXT_DIFF.json supplied by the lead as authored mathematical input. I treated the description “unsupported” as a claim to check, and checked the logical failure independently as in section 3. No peer report, peer directory, root/author outcome file, verification return or service verdict was supplied or read. The same inherited historical labels remain disclosed in the original EXPOSURE.md; no historical label is a mathematical premise.

The historical copies were checked byte-for-byte. Their previous FULL/PARTIAL reading coverage remains honestly recorded; this turn does not claim a fresh full read of the large historical corpus. The entire current proof, current statement and definitions, repair documents and binding metadata were read. New source and exposure records distinguish the fresh reads from prior reads of identical dependency bytes. The unchanged source-extraction manifest is the lineage for packet001, with packet002's exact diff and binding defining the revised proof; it is not an assertion that packet002 is an untouched contiguous source extraction.

No memory, verification, public retrieval, model helper, scattering calculation, scan, configuration, Goal, Git or other prohibited action was made. No existing denial was retried or bypassed. Owned descendants and services remain zero, with no pending requests. The user's assertion that both first reports are frozen was received only as operational context; no other report was inspected to confirm it.

## 7. Remaining gap, reproduction and new-byte conclusion

No carrying gap was found in packet002's limited conditional theorem after the repairs and current all-conclusions check. Actual nonvanishing of `V_P` is neither established nor needed. Actual favorable values of the sufficient tests, original residual/recovery costs, weighted-constant flux control and a nonlinear legal step remain unproved outside this claim. Missing a numerical certificate for a favorable value is not a flaw in a conditional upper estimate.

The first open arrow remains exactly:

**Actual complete response data -> a favorable complete signed feedback bound on a demonstrably new protected region.**

Reproduce the byte and diff checks with PACKET002_AUDIT.ps1 without `-Persist` for read-only stdout. Its actual initial run is retained in PACKET002_HASH_AUDIT_RAW.txt and PACKET002_BINDING_CHECKS.json. Repeat the algebra and norm checks above on the current stated spaces and hashes. All original R1 files remain separately byte-bound. No later version inherits this addendum.

Terminal verdict: **PROVED** — exclusively for packet002's declared conditional identities and estimates, under its frozen explicit hypotheses, by this independent informal review of the revised bytes. No proof-service acceptance, new protected region, original-plane return or global CB/SC result is asserted.
