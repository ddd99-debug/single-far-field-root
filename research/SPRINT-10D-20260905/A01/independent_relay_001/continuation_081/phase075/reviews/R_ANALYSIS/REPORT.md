# A1 current-field, adjoint, and endpoint-remainder review

Terminal verdict: **CHECKPOINT**.

This is a fresh-context nonauthor analysis review of the fixed A1 finite-correction candidate, not the independent verifier service and not a resolution of the original problem. Requested role: gpt-6-astra / ultra; hidden backend identity: UNVERIFIED. RH_MODE=RETHLAS_ONLY. The review reconstructs the current physical-field arrows, audits the exact certificate programs and fixtures, and performs bounded exact replays. No author file was changed. No descendant, model session, verifier, Git, Goal, service, installation, or outside-workspace research was used.

## Result and first unsupported implications

No critical sign, radial/normal, normalization, adjoint, PDE-error, or finite-endpoint mathematical error was found. The declared six physical inequalities follow from the displayed PDE estimates and supplied whole-wall enclosures by correct exact propagation. All six exact all-angle enclosures reproduce identically. This is evidence for the stated finite correction only; it is not fresh service acceptance.

As received, the assembled proof asserted its common complex-tube inequalities without their derivation, and its Cauchy-bound code used the reciprocal Hankel majorant without carrying the cited positive-amplitude proof. These are proof-documentation gaps, not false inequalities. The independent `MAJORANT_DERIVATION.md`, `exact_majorants.py`, and full `exact_majorants_output.json` repair these ingredients for every mode actually used. A complete submission must carry the repair, or an independently checked equivalent author addendum, rather than silently relying on the absent historical section.

Before closing, I read the complete author `tasks/A1/focus_departure/ADDENDUM_FOUNDATION_REPAIR.md`. Its all-n positive-amplitude identity is correctly derived from S'''+4(1-L/z^2)S'+4LS/z^3=0 and the resulting coefficient recurrence. Its identification with the code's j_n+i y_n normalization is consistent; its tube estimates, focal-distance ellipse inclusion, Legendre integral identity, and Cauchy remainders are valid. This author addendum closes the same omissions analytically and agrees with my independent 73-mode exact certificate. The combined submission should include it explicitly while preserving the original packet. No new computation or missing physical implication is supplied by this textual repair.

Exactly one first open arrow for the original alternative remains: **from legal finite current-field corrections to a sequence with sufficient full-data contraction and controlled accumulated geometry that converges to a distinct admissible pair with exactly zero full far-field difference**. Neither a near-root nor this arrow follows from the present decrease. No original-class uniqueness theorem is proved instead.

## Actual exposure and files

The first read was COMMON_REVIEW_BRIEF.md, followed by A1/STATEMENT.md and A1/ASSEMBLED_REVIEW_PROOF.md. Native memory was initialized before the mathematical review. The complete mathematical and code portions of the assembled proof were read; every complete embedded numerical fixture was parsed as JSON and compared by exact rationals against the live A1 files. The current_response.py selector, REPRO.md, and LOCAL_DEPENDENCIES.json were subsequently read. The original input data/c018_original/C018_NATIVE_LEAD_001.md was read later to confirm the precise unresolved alternative; it was not the first read in this bounded reviewer assignment. Thus this is fresh nonauthor review of supplied historical excerpts, not pristine blind research. No old verifier response or old standalone narrative was independently opened. Read-byte hashes are in REVIEW_STATUS.json and review_checks_output.json.

The author foundation addendum was read last, after independent reconstruction and exact checks. An initial default `rg --files` search did not show it because the results tree is ignored; the explicit path then opened successfully. No missing-file or mathematical finding is based on that search result.

The fixed packet hash initially read was be4a476d9f14fe1daab6ed0ef49ea8ff6dea9192210e391865fc5fc4a75c7e08. The statement hash was 83822831544907a07748a563bc3d3f31c0fb1882457e2177f4083a079471e929.

## Reconstruction of the analytical arrows

1. **Actual fields and residual correction.** Each finite trial has its singular center inside its own radial solid. Its incident component is exactly the same coefficient-one plane after restoring the e^(+/-2i) center phase. Hence U=V+E_D(-V|Gamma) is an identity of complete fields on the actual own exterior. It neither evaluates an exterior solution inside the other solid nor assumes that the actual field has 73 modes. The supplied fixed-domain outgoing variational construction supplies the unique solution and its regularity. The multiplier is applied only to the outgoing correction.

2. **Outgoing multiplier and constants.** With outward obstacle normal nu, the truncated exterior has inner normal -nu. The nonnegative divergence therefore gives integral_Gamma Q dot nu<=0 when the outgoing outer flux tends to zero. The displayed outgoing expansion makes that flux O(1/R). The quadratic normal-trace estimate then gives 8||grad_Gamma g||+7||g|| using own-center star-shapedness a>29/10 and R<8. The coefficient-box estimates give these constants with slack. The area bound A<512pi and r_min=29/5 imply ||grad_Gamma g||<=sqrt(A)*(5/29)*sup|d_mu g|. Green representation and sqrt(pi)<2 yield exactly the stated constant 512[(40/29)b1+8b].

3. **Current derivative and radial source.** A smooth ambient extension of the actual motion can be chosen to vanish near the fixed outer sphere. Pullback produces analytic coefficients of the small parameter, and the fixed inverse and a local Neumann series give differentiability. Differentiating the zero trace gives w=-eta*partial_r U=-h*q, with h=eta*(omega dot nu). Tangential derivatives of the actual total field vanish on the wall, so partial_r U=(omega dot nu)q. These are current U and current walls. They are not sphere traces or derivatives of a fitted finite minimizer. The derivative is outgoing because the original plane wave is fixed.

4. **Reciprocity and signs.** For p_theta=e^(-ix dot theta) and test scattered field s_theta with trace -p_theta, bilinear outgoing Green reciprocity gives integral(b*partial_nu s_theta+p_theta*partial_nu w)=0. Substitution in the signed representation of F_D(b) gives F_D(b)(theta)=(4pi)^(-1) integral b*q_D,-theta. Thus the plus-side derivative carries a minus sign and the minus-side derivative a plus sign. With the specified real pairing, q_Z is integral conjugate(psi(theta))*q_D,-theta and the normal adjoint is respectively -Re(q*q_Z)/(4pi), +Re(q*q_Z)/(4pi). No extra complex conjugation of q is appropriate for this definition of Z. For radial controls h dS=eta*r^2*domega, so the stated r^2 factor is also correct. The Herglotz fields are mathematical adjoint tests, not additional measured incidences.

5. **L2 boundary-to-far-field estimate.** The test scattered trace has modulus 1 and tangential gradient bounded by 1. Its normal derivative has L2 norm at most 15sqrt(A); adding the incident derivative gives ||q_D,-theta||<=16sqrt(A). Cauchy-Schwarz in the reciprocity formula followed by the 4pi angular integration proves ||F_D(b)||<=16sqrt(A/(4pi))*||b||. Smooth b suffices for all uses here; density defines the bounded L2 extension. This is an estimate on the full operator, not a finite inverse norm.

6. **First-wall-residual feedback.** For e=U-V, grad_Gamma e=-grad_Gamma V. Decomposing the unit radial direction into normal and tangential components yields ||partial_r e||<=||partial_nu e||+||grad_Gamma V||<=9||grad_Gamma V||+7||V||. Therefore the derivative-trial defect is exactly -(W+eta*partial_r V)-eta*partial_r e. Combining the last estimate with the full F_D bound yields 8192[b_W+H((45/29)b1+7b)]. No derivative of an unknown normal-trace error is introduced. This correctly retains the response to the first wall's nonzero residual.

7. **Finite endpoint and remainder.** The endpoint is defined by exact rational beta+eta and independently re-solved only to select a finite trial. The whole-wall correction supplies its actual PDE error. The remainder is the specific vector Delta(1)-Delta(0)-Delta'(0), controlled by a triangle inequality using three certified trial errors. This is a valid endpoint assertion. It does not provide a uniform C*t^2 estimate for all t, a Lipschitz derivative norm, a right inverse, or an iteration theorem. The five binary64 remainder/t^2 values are correctly labeled diagnostics.

8. **Scaling and geometry.** For y=k R^T x, the transformed incident wave is still exp(ik x dot d) with coefficient one, and the outgoing expansion gives f_phys(hat x)=k^(-1)f(R^T hat x). Thus far-field norms and the displayed remainder divide by k, and J' divides by k^2. The control speed and geometric lengths also divide by k. Exact endpoint coefficient containment in [-1/5,9/5] was checked, and convexity of that box gives every intermediate coefficient. The supplied strict star-shapedness, clearance, reach, and support proofs preserve distinct physical solids throughout this finite path. Their special geometry does not establish the unrestricted alternative A.

## Angular tails and exact arithmetic

The spherical Hankel derivative recurrence in current_wall_certificate.py differentiates with respect to radius at fixed angle; it is not a derivative of the composed wall trace. Its plane contribution is i*mu*exp(i*r*mu). The phase factor e^(+/-2i) has modulus one and is common to each own defect. The wall programs cover the entire meridian and its two poles. At each of 512 cells, Taylor order 20 is combined with the complex radius 1/64 and real halfwidth 1/512. Thus the correct Cauchy ratio is 1/8 and both written tail formulae are correct.

The independent majorant derivation proves the tube estimates and the Legendre (5/4)^n bound via the q=5/4 Bernstein ellipse. The independent finite rational certificate proves |h_n(6)|^(-1)<=min(6,6^(n+1)/(2n-1)!!) for every n=0,...,72, using exact real and imaginary polynomial parts, not a floating residual. This suffices for all derivative, endpoint, and reused base trials. The positive-amplitude theorem for arbitrary n is not needed by this finite repair.

The dyadic arithmetic rounds products and division outward; denominators crossing zero are rejected. The Bessel sine/cosine and j_n series tails are enclosed. Taylor jets propagate the complete degree-72 finite expressions, while the PDE estimates account for the infinitely many modes potentially present in actual solutions. There is no unaccounted actual-field angular truncation.

For the finite far fields, the plus/minus factors are e^(2i)e^(-2i mu) and e^(-2i)e^(2i mu). Their cross term is e^(4i) times an exp(-4i mu) integral. The stored code uses this sign and both center phases correctly. Polynomial moments, oscillatory Taylor moments with their analytic tails, the Machin pi enclosure, and outward integer square roots produce all-angle norms. Polarization computes the real pairing with outward arithmetic.

## Actual bounded replay and coverage

The preserved standard-library source `review_checks.py` and its raw JSON stdout `review_checks_output.json` record:

- Exact agreement of the compact and actual current, derivative, and endpoint fixtures, and of the embedded base fixture with current base coefficients; exact beta+eta identity and coefficient-box checks.
- Exact text agreement between all five embedded new certificate/support programs and their A1 files; exact agreement of embedded output records with the live files.
- Complete independent rerun of all six all-angle enclosures, matching every stored integer numerator and denominator.
- Recalculation of all four new Cauchy majorants and both tails, matching every integer endpoint exactly.
- Taylor-jet checks of cells 0, 255, and 511 on each of four new surfaces: all 12 value and derivative bounds lie below the recorded whole-wall maxima.
- Independent error propagation using Python Fraction rather than the author's interval class: each claimed actual interval contains the reconstructed interval; the strict 989/1000 contraction and endpoint-below-linear comparison both hold.

The exact upper error bounds have display values Ebase=0.00008562231790344828, Eder=0.0010955363049731412, Eendpoint=0.00019160279837384953, and half-pairing error=0.016748011651676914. These decimals are descriptive; the replay uses exact integers/fractions. The first replay script version failed at fixture parsing because raw-byte CRLF line endings were not normalized. It failed before arithmetic, is preserved as review_checks.failed_crlf_v0.py with a log, and was repaired only in the reviewer directory. The corrected run completed successfully.

I did not independently rerun all 2048 new wall cells or the 1024 reused base cells. Their actual supplied source, fixtures, recorded outputs, analytic tail coverage, and selected cells were audited; a full execution replay is outside this bounded review's claimed coverage. No full wall rerun or service verdict is implied by the successful bounded checks.

## Reproduction and limits

Run `exact_majorants.py` and `review_checks.py` from this directory using the already installed interpreter at C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe. Both write only JSON to stdout. The latter reads the fixed A1 assembled packet and files; it never invokes the author's selector or output-writing main programs. The hashes in the raw output identify the exact source bytes.

The reviewed claim is a real finite nonlinear correction with protected distinctness and a current physical derivative. It remains an author candidate awaiting the separate required service/route gates. An endpoint remainder of about 0.158, a current negative slope, and one strict contraction do not establish an exact same-data pair or unrestricted uniqueness.
