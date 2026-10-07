# Exact beta repair and affected-equation table

The current complete mathematical object is DERIVATION_REPAIRED_009.md (R009 below). Original drafts001–004, DERIVATION.md, RESULT.md, STATE_DELTA.json and FAILED_PATHS.md are preserved byte-for-byte. Their existence does not indicate current adoption. CURRENT_OUTPUT.json selects the repaired records.

The lead's mathematical diagnosis and root acknowledgement are author material, not independent review. Root steering002 itself used the wrong endpoint coefficient. No acceptance transfers from any of these records.

Put d=1-t0. The error was beta_old=d/(d+q)=1-t in place of beta=(1-t)/d=1/(d+q). Thus beta_old=d beta and beta_old(0)=d. Since the anchor residual is zero, checking the anchor alone did not expose the scaling defect. This was a mathematical normalization error in B's draft, not a tool or notation issue.

| Original location | Status and exact effect | Current replacement |
|---|---|---|
| DRAFT_001_SIGNED_CALIBRATION.md: fixed-denominator residual, real inverse signs and beta=(1-t)/(1-t0) | Unaffected. No incorrect explicit secant factor occurs there. Old-domain hypotheses still essential. | R009 §§2–4 |
| DRAFT_002: displayed beta definition and beta(0)=1 assertion | Incorrect: that displayed function equals 1-t and equals d at zero. | beta=1/(d+q), beta(0)=1, R009 (5.1) |
| DRAFT_002 (S1), its coefficient proof and physical-source assertion | Wrong as printed: right side is d times the raw residual. The claimed equalities 1-t=d beta_old and t exp(-i phi)=beta_old w are false. | Coefficient-by-coefficient raw and physical identities (5.2) |
| DRAFT_002 (S2) and tangent-source comparison | Conclusion survives; proof must use the corrected source identity and beta'(0)=-1/d. | R009 §5 derives M_*J1=-D_xi R v_xi directly |
| DRAFT_002 (S3) | The full-trace formula needs corrected beta; K R_frozen=0 survives nonzero scalar multiplication. A zero K pairing does not validate its normalization. | R009 (5.3) |
| DRAFT_002 (S4) and “true second coefficient” paragraph | Raw finite integral needs corrected beta. Fsec=Z+zL and its double zero are unchanged. The raw second coefficient equals Fsec''/2 because corrected beta(0)=1. | R009 (6.1)–(6.3) |
| DRAFT_003 (B3.1) | Actual t,u,phi path and their derivatives are unchanged. | R009 (7.1) |
| DRAFT_003 (B3.2)–(B3.4) | Displayed Qsec return agrees with the ACTUAL path after independent rederivation. It did not follow consistently from draft002's erroneous raw identity, whose second coefficient would have an extra d. | R009 (7.2), derived by full graph-jet comparison with corrected beta(0) |
| DRAFT_003 isolated phase lower comparison | Only a conditional triangle inequality; no actual sign/nonzero value or 1/t0 obstruction was established. | Full physical step in R009 (7.3)–(7.4) and signed enclosure (9.6) |
| DRAFT_004 (B4.1)–(B4.3) | Every finite prefactor inherited wrong beta. Correct finite residual/correction and its bound are 1/d times the old printed expressions, holding J0,J1,V2,E fixed. | R009 (7.3)–(7.4), (9.6)–(9.7) |
| DRAFT_004 target z_T and bounds for J0,J1 | Path and fixed templates unchanged. Fixed-source estimates were not physical beta-weighted source estimates. | R009 (8.1)–(8.2), (10.3) |
| DRAFT_004 first unpaid B_ret arrow | Now refined by the completed physical Green-tail route: the actual tube/domain comparison precedes applying the bound at the target. | R009 (10.4), followed conditionally by (9.6)–(9.7) |
| Original DERIVATION §§1–5, including (4.1)–(4.4) | General beta=(1-t)/d and old inverse/source signs unaffected; no current-domain promotion. | Fully restated R009 §§1–4 |
| Original DERIVATION §6 beta definition, (6.1)–(6.2) | Incorrect explicit factor; all finite raw source/field coefficients must be restored. | R009 §5 |
| Original DERIVATION (7.1) and (8.3)–(8.5) | Same finite prefactor error. Complete PDE terms, integral structure, and independently re-derived V2 survive; prefactors do not. | R009 §§6–7 |
| Original DERIVATION §9 C=0 formula | beta=d/(1+z/d) was wrong. Radicand is a perfect square and its zero is removable for q's continuation; this exception survives. | beta=1/(1+z/d), R009 §8 |
| Original DERIVATION §9 endpoint and root steering002 endpoint | beta z ->d/D and (1-t)u ->d^2 U/D were wrong. | beta z ->1/D and (1-t)u ->d U/D, R009 (8.3) |
| Original DERIVATION endpoint qualifications | U!=0 leaves an auxiliary physical load, but U was not shown nonzero. U=0 remains essential. Unbounded uncentered affine coordinates alone do not prove physical degeneration. | R009 §8 states both exceptions and limits of inference |
| Original DERIVATION §10 physical/flux restoration | Must use the actual corrected beta in the normal and in its squared Green identity; a current flux reserve is still unpaid. Means, gauge and once-only true center survive. | R009 §11, including R_x r_chart |
| Original RESULT/STATE_DELTA/DEPENDENCY_GRAPH/FAILED_PATHS | Historical records tied to the erroneous adoption. Zero new-state/interval claims remain accurate; their mathematical formula pointers are obsolete. | RESULT_REPAIRED_011.md, STATE_DELTA_REPAIRED_011.json, DEPENDENCY_GRAPH_REPAIRED_011.mmd, FAILED_PATHS_REPAIR_011.md |
| EXACT_SECANT_ALGEBRA_005.py and empty raw capture | Python invocation failed with code 9009; no PASS was returned. Its intended path-derivative checks did not validate the raw residual coefficient identity. | Failure retained; no validation claimed |
| EXACT_REPAIRED_SOURCE_009.js and actual JSON return | Twelve exact rational checks returned true. They check repaired source coefficients and listed algebraic exceptions/limits, not a PDE bound, legal tube, graph theorem, or nonlinear correction. | Scope unchanged and explicitly limited in REQUEST_RECORD.json |

New bounded integration, separate from repair: R009 §8 proves the actual real-source bound beta(M0+zM1)<=max(M0,d M1). R009 §9 follows the complete rotated physical Green tail to B0,B1, then bounds the entire Z''/L' integral and supplies a signed enclosure centered at beta z^2 ell V2. R009 §10 substitutes the actual delta^25 old geometry budget and the directional complex clearance into this SAME secant. These results still do not pay (10.4) at a target outside old coverage.

No wrong original was overwritten. The lead's frozen copies and current B originals are hash-compared in SOURCE_BINDINGS_REPAIR_012.json. Its frozen peer C copies are recorded as exposure metadata only; their mathematical contents were not adopted. No independent or service verification occurred.

Repair is not an actual-state increment, a new protected interval, or a terminal contribution to CB/SC.
