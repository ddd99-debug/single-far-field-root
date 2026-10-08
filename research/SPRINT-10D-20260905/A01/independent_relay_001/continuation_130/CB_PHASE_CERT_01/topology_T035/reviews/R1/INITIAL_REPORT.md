# R1 independent cold review — CB-PHASE-CERT-01

Terminal verdict: **CERTIFIED_NUMERIC**.

First unsupported carrying arrow: **NONE** found in the frozen, scoped statement. This is an independent mathematical/code audit of an exact interval certificate, not proof-service acceptance, formal verification, root adjudication, or a global CB/SC result. Service: **NOT_SUBMITTED**. Formalization: **NOT_FORMALIZED**.

## Frozen object and independence

Reviewed object: `results/c018_topology/T035/review_packet002`, with `FROZEN_BINDING.json` SHA256 `ff1e627b0bffc2373875b7d44247460207560fe418774d2c28cfe4a211ad4321`. Every file length and digest in that manifest, and every packet entry of SOURCE_BINDING, was checked. Source paths in the provenance table were not followed outside the packet. No frozen input was changed.

Role: fresh NONAUTHOR R1, RH_MODE=AUDIT_RH, packet-only history visibility, no descendants. Requested model/effort: gpt-6-astra/ultra; backend UNKNOWN. I did not test or independently attest runtime model identity. Before saving this report I read no peer review, root opinion, author audit, or service verdict outside the packet. Historical author labels, proposed conclusions and generic later-verifier wording within the supplied proof dependencies were seen and are recorded in EXPOSURE.json; none was used as a premise. The supplied historical task was treated as evidence, not as instructions to dispatch or change state.

All statement/proof/geometry text, carrying mathematical and code dependencies, and the three supplied T034 comparison texts were read completely. An initially truncated combined manifest display was repaired by a complete compact manifest display and independent machine parsing/hash checking. Large exact Fraction data were fully parsed, hash-bound and reproduced; I do not claim to have visually inspected each digit. READ_SCOPE_AND_BINDINGS.json states the semantic versus machine reading scope.

## Statement actually supported

For the unchanged original coefficient-one plane, c=2, a1=5/4, a2=3, both sound-soft responses on their own connected exteriors and their full project farfields are retained. The certificate establishes `352 < Theta < 353` and `K4 < 4940`. For the actual rigid translation of D1 by tau e1 with D2 fixed, it gives

`E_x(tau)-E_x(0) >= 88 tau^2/k^2 > 0` whenever `0 < tau^2 <= 2/5`.

The prescribed finite path, wall reaches, separation, distinctness witness and specified atlas cost are supported. This gives growth along this particular path. It supplies no favorable correction, matched or near-matched pair, global exclusion of shape corrections, new matching range, CB/SC counterexample, or whole-class uniqueness. Worldwide novelty remains UNKNOWN. No theorem here is promoted merely by the numerical replay.

## Reconstruction of the analytic and numerical chain

### 1. Actual fields, spectrum and normalization

T025 PROOF_A Sections 1–3 provide the smooth fixed-exterior outgoing Dirichlet construction, with the entire outer outgoing DtN and the original plane forcing. The scattered field alone is outgoing. Rotation invariance of each actual body and the original axial plane justifies axisymmetry at this anchor; it is not a deletion of physical modes. The later translated field is kept by its exact all-angle phase.

On the regular axial spherical domain, A=L+4mu^2 is selfadjoint with compact resolvent and bounded nonnegative potential. Min-max gives the stated eigenvalue brackets. The endpoint zero-flux argument excludes an endpoint zero of a nonzero regular solution; the endpoint Wronskian gives simplicity. Reflection parity continues from the Legendre problem under L+t mu^2. These facts justify indexing the actual same-parity eigenvalues. They say nothing about shell eigenvalue simplicity.

Projection of the existing physical scattered solution gives the outgoing radial multiple `-I_n(a) H_n(xi)/H_n(a)`. The flux is 2 in the stated H normalization; hence real-axis H cannot vanish. For r=2xi+O(xi^-1), conversion to `exp(ir)F/(4pi r)` gives exactly `f_n=-8pi I_n/H_n`. I reconstructed this factor directly; no old convention or label supplies it. The old source-realization and confocal-exclusion arguments were read as supplied, but their unquantified DtN constants do not enter the current interval estimates.

### 2. Infinite radial identity, convergence and actual coefficients

Twice applying the elementary spherical Bessel derivative recurrence to `f_l=i^l z_l` gives `f_l''=-C_l f_(l-2)-D_l f_l-A_l f_(l+2)`. Substitution in the radial operator gives precisely the angular three-term coefficient equation. Thus M001's algebra has the correct index orientation and signs.

M002 pays the earlier conditional convergence steps. The complete upper-tail resolvent yields

`|u_(l+2)| <= 4 A_l |u_l|/((l+2)(l+3)-lambda)`.

This is a bound on the actual infinite eigenfunction. With the finite Hankel polynomial, its product majorant has limiting ratio `4/x0^2 < 1` on every compact radial interval x>=x0>2. Fixed derivatives add only polynomial factors in l. This justifies the ODE and differentiated series. The separate bound on `x exp(-ix)h_l(x)` for all x>=x0 is summable against |u_l|, so dominated convergence at infinity is valid. The endpoint sum s is nonzero. The resulting outgoing solution is exactly `H=(2i/s)sum u_l i^l h_l`, not a finite radial surrogate.

The plane projection gives `I_u=2C`. For an arbitrarily scaled real u of squared norm N, the coefficient multiplying u is therefore `g=8pi i s C/(N B)`. Scaling u by a nonzero real factor leaves g u unchanged. These identities verify both source and normalization of the code's quotient.

### 3. Actual angular eigenvalue certification and Schur enclosures

I read both angular scripts and their full proof. Finite Sturm bisection constructs candidates; the infinite-operator claim comes instead from the full weighted residual and spectral separation. Both the anchor residual and the escaped degree M+2 coefficient are essential.

In `independent_checks.py` I separately applied multiplication by mu twice to every stored polynomial, added the Legendre diagonal and subtracted its midpoint. This checker imports no author function. For all eighteen modes, every residual entry other than n and M+2 was exactly zero; the complete norm and squared residual agreed exactly with the stored Fractions. The outward residual bound, adjacent same-parity gap, `4rho<g`, midpoint-plus/minus-rho enclosure and min-max containment all passed. Thus I checked the full-operator eigenvalue certificate, not just the stored lambdas. The author's endpoint graph-norm estimate is also sound, although integration only needs the actual eigenvalue intervals and its independently rebuilt coefficients.

For the coefficient rebuild, the lower block lies strictly below lambda and the upper block strictly above it. Therefore u_n cannot vanish. The complete-tail Schur pivot at degree L lies between `L(L+1)-lambda` and `a_L-lambda`: this follows from the positive resolvent diagonal and subtraction of a nonnegative Schur correction. Backward propagation encloses the actual tail return. The code's upper ratios use row-(l+2),column-l entries and its lower ratios use the opposite entries; their product is the squared orthonormal off-diagonal. All required pivots have their proved signs and the replay assertions pass. No zero tail at L is assumed.

### 4. Finite radial errors and all n>=18

The omitted angular l1 and weighted l2 bounds follow by a geometric majorant with the next-degree weight. The C error is `sqrt(tail_l2_squared/2)` from the actual plane's norm sqrt(2). The endpoint and squared norm enclosures include the omitted tails.

For B, the coefficient recurrence cancels the large double-factorial growth to give the stated ratio `(4/x^2)(l+1)(l+2)/((l+2)(l+3)-Lambda)`. While the latter fraction exceeds 1 it decreases; afterwards it is bounded by 1. This proves the maximum used in the radial-tail bound for every later degree. Degree 64/65, x=5/2 and 6, and all eighteen actual lambda intervals are used. The factor 729 safely bounds exp(x). Rectangular widening of both complex components is conservative.

For the entire high-n response, the lower and upper l1 Neumann bounds apply to the infinite blocks; regular eigenfunction smoothness supplies absolute summability. The lower coefficients are nonnegative when u_n>0, and the upper ones alternate. The bound `1/(4n-6)+4/(4n-2)<1/8` gives the endpoint normalization bound. The spherical-Neumann Frobenius series has positive terms through l and a decreasing alternating remainder starting there; for l>=18 and x<=6 it gives `-y_l>=L_l`. After rotation by i^(-n), all upper imaginary contributions have the same sign; the real j part cannot cancel them. The lower-block contamination is at most `1024/4235 < 1/4` at n=18,x=6, decreasing thereafter. The factorial endpoint comparisons used to dominate all lower degrees are correct.

Consequently the quantitative denominator bound `|H| >= (4/3)L_n`, and hence the complete geometric response tail beginning at n=18, follow as written. I independently checked the rational constants, including a complete elementary exp(6)<512 bound. I did not import B's optional n12 or N24 variants. They were seen in its supplied arithmetic source and marked unused.

### 5. Outward arithmetic, output projection and endpoints

I inspected the entire interval implementation. Fraction floor/ceiling rounding is outward, including negative arguments. Product extrema, zero-excluding reciprocals, interval squaring and integer-isqrt endpoints are correct. Complex division encloses the quotient via squared modulus. The sine/cosine sums have the stated order-160 real Taylor remainder, the j_l series uses the first omitted term and a decreasing ratio bound, and the Machin pi interval is outward. The integration helper constructs sqrt enclosures by isqrt; it does not explicitly square-check each one. Packet002 correctly distinguishes that from the angular helper's extra squared assertions.

The 768-bit absolute-grid change leaves the exact object, orders and all denominator assertions unchanged. The frozen failed run is a loss of enclosure usefulness, not evidence of a physical zero. The successful replay has all 36 B squared-modulus lower endpoints strictly positive; I independently checked them from the raw records.

Output coefficients multiply by `sqrt(2/(2l+1))`, and each is enlarged by the complete high-n norm. The ordinary tail beyond 20 is the triangle sum of all eighteen enclosed finite-n angular tails plus that high-n norm. Orthogonality of the actual spheroidal eigenfunctions justifies the separate total axial norm bound. No finite-section orthogonality is substituted.

The band loop includes diagonal rows 0..20 and every cross term with lower index 0..20. Thus **both 19->21 and 20->22** are included, with coefficients through 22. What remains is precisely the tail-tail block of multiplication by 1-mu^2, whose operator norm is at most one. Its error is pi eps1 eps2. Azimuthal integration gives the distinct K4 factor 3pi/4 multiplying the axial norm product; there is no missing 2pi conversion.

The copied angular scripts and integration002 all returned exit 0. All 18 MODE files and all 18 RADIAL_MODE files are byte-identical to the frozen inputs. Every RESULT field except runtime timestamps matches exactly. Outward decimal conclusions reproduce as

`Theta in [352.45227393028919, 352.87763860232515]`,

`K4 < 4938.75838113944177`.

The independent checker compares the original rational endpoints, rather than those display decimals, with 352, 353 and 4940. No numerical scan, floating scattering, unstated external constant or tuning of geometry was used.

### 6. Physical finite path and complete geometry cost

Exterior uniqueness under transverse translation gives the exact phase `F1_tau=exp(-i tau theta1)F1` with the original incident plane unchanged. The odd sine term cancels under azimuthal integration at the axial anchor, not pointwise. The full energy difference and absolute quartic remainder therefore follow. At tau^2=2/5, even the weaker displayed bounds give the quadratic coefficient `176-4940(2/5)/24=281/3 > 88`. Thus the claimed growth interval and constant have slack.

Under y=k O^T x, project farfields scale by 1/k, energy by 1/k^2 and displacement by 1/k. The two fields remain on their own exteriors; the shell is inner fluid and outer solid, and is never treated as outer fluid.

The translated inner body is within radius 7/2, whereas D2 contains the radius-4sqrt(2) ball. The gap and B_(1/2)(5e3) witness follow directly; affine-ball topology and own-exterior connectedness persist. The stated reaches are **boundary/normal-collar reaches**, 9/10 and 16/3 before physical scaling; they are not reaches of the convex solid sets. The nearest-point and pole-curvature arguments justify both values.

I differentiated the exact quadratic graph equation and recovered `rho'=eta` and `rho''=-II(e1_T,e1_T)` with its displayed explicit expression. No straight-graph substitution or stationarity is used. The local graph range |tau|<=1/8 follows from the signs and strictly positive rho derivative of Phi, within the paid collar. The longer |tau|<=1 path is the exact rigid motion. The cutoff vector field realizes it while fixing the outer wall.

The complex polydisc estimates for the six specified charts avoid both square-root branch loci. Cauchy derivative bounds through order 7 and the convex-disc Holder estimate yield exactly the two displayed integer costs; I independently recomputed both integers. Transport of the atlas keeps the normal-speed bound constant, giving its stated integrated physical cost. These are estimates in the explicitly defined norm, with no assertion about an unspecified alternative atlas norm.

## Errors, wording and state distinction

No carrying mathematical error or omitted error contribution was found. No author repair was introduced or accepted by this reviewer. Independent reconstruction of the displayed arguments and arithmetic checks is audit evidence, not a replacement proof supplied to close a gap.

Noncarrying issues: M001 and GEOMETRY retain historical 'unpaid' language for steps now supplied by the frozen M002 and integration chain. B retains generic later-verifier wording, which cannot override the current NOT_SUBMITTED status. GEOMETRY references an auxiliary `exact_geometry_check.ps1` that is not included in this packet; the full formulas are present and their integer checks were independently reproduced here, so this missing convenience script is not a missing carrying estimate. The term 'reach' should retain its boundary interpretation. These observations do not change the scoped result.

Relative to the supplied T034 text, the contribution is the certified sign of the actual cross-response, the full-error constants and the resulting paid finite growth. The band algebra, rigid translation identity, separated system and old confocal exclusion are not newly established general mechanisms. The prior state was an unpaid sign; the present certificate pays that sign positively. It does not advance to an original-plane equal-data pair or favorable control.

## Reproducibility and completion

`replay.py` first validates the frozen manifest and SOURCE_BINDING, copies only the corpus into R1/replay_corpus, then runs the two copied angular scripts and copied integration002 using the user-specified existing Python executable. It records exact commands, exit codes and raw stdout/stderr. `independent_checks.py` independently reconstructs the full residuals and checks denominator/output/geometric rational data. See COMMANDS_AND_RETURNS.json, INDEPENDENT_COMMAND_RETURN.json, REPLAY_COMPARISON.json and INDEPENDENT_CHECKS.json.

Both computations are complete, with no pending own process or descendant. No forbidden memory/search/service retry, Goal, Git, account, installation, configuration or model-test action was performed. All writes are within R1. This immutable initial report is bound before any possible later outside-review exposure; no such exposure was needed for this completion.
