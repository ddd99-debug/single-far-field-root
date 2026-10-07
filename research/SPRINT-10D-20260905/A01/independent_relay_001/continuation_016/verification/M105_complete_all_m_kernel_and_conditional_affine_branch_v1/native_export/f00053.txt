# Fresh verification result

Terminal verdict: AUDIT_FAILED

Run: `20260910T213953Z_72acfb11afe8`.
RH_MODE = AUDIT_RH.
Allowed history: the current supplied statement, proof, explicit fresh scope, public primary mathematical references, and fresh work generated in this verification. No earlier acceptance label or private project history is evidence.

The submitted text has one false endpoint in PROOF Section 2, equation (11). At j=m=0 its universal strict comparison reads 0<=0<0. Under the required zero-error rule, the JSON verdict is "wrong". This is a local endpoint correction and does not refute the scoped all-m theorem. No additional error or gap was found.

## Statement and hypotheses checked

The scope is the all-m bounded inverse, paired homogeneous injectivity, full smooth outgoing first-variation kernel, selected forced 0,2 construction, and scalar high-degree/QTAIL invariance. The final no-branch corollary alone assumes failure of the actual selected QTAIL.

The checked objects use the first two positive j1 roots a<b, standard h_l=j_l+i y_l, no-Condon angular functions, rapid inner traces, and real smooth heights. The branch uses the specified affine incidence, initial U0 and both initial spheres, with parameter C2 dependence after a spatially smooth radial pullback equal to identity outside a fixed sphere. The original fixed k,d and coefficient-one plane wave are retained as the context and endpoint. The auxiliary seed is explicitly a different entire field.

## Exact finite evidence

All 15 declared source/report files were restored, including every byte length and SHA256. The arithmetic source has 8674 bytes and the required mixed LF/CRLF endings. The supplied current driver was copied byte-for-byte into a fresh isolated directory and executed with the already installed interpreter. Its imported source's old main was not invoked.

The interval arithmetic audit checked floor/ceiling inclusivity, sign-safe division, positive squared-modulus lower bounds for complex division, rigorous Taylor remainders, actual root isolation, exact j1=0 substitution, and norm-majorant semantics. It then checked the complete interval LU and its forward/backward estimates for arbitrary coefficient-norm-bounded right-hand sides.

All 630 head row bounds are strictly below 13. Every one of the 123 m=5 rows obeys the exact 151/250 comparison. The current driver certifies every d0 through d131. Root coarse bounds, a/b<3/5, and the rational E128 comparison are checked.

All six head/row reports are byte-identical to the supplied originals. Across all seven reports, 7158 non-timestamp scalar leaves agree exactly in type and value. Only CERTIFICATE.started_utc and CERTIFICATE.finished_utc differ. No version, path, number, hash, or other metadata normalization was used. F0--F2 are discharged within this verification.

Evidence: [EXHAUSTIVE_REPLAY_COMPARISON.json](EXHAUSTIVE_REPLAY_COMPARISON.json), [replay_provenance.json](replay_provenance.json), [replay.stdout.txt](replay.stdout.txt), [replay.stderr.txt](replay.stderr.txt), and both complete report directories.

## Independently reconstructed analytic chain

The positive Hankel polynomial yields the all-degree radial majorants and an unsampled tail bound below 10^-100. Exact kappa subtraction yields monotonicity on its stated index range. Individual coefficient domination gives the common m>=5 Neumann inverse. For m<=4, the complete finite heads join to the infinite tail with both coupling directions retained.

The exact differentiated Legendre identity and genuine convergent parity sums reduce every paired two-wall equation to that inverse. Both low equations survive. Smooth harmonic traces yield rapid fixed-order coefficients; the shifted Fourier pairs exhaust every order except one. The scalar ground-state quadratic form makes every degree>=2 determinant nonzero, and the remaining degree-one field is precisely i eta h1 chi with real eta and smooth constant heights.

The used m=0 reconstruction proves existence of the actual selected forced field, recovers both low equations by zero-limit parity summation, and proves factorial traces and polar smoothness. The scalar shell-flux identity proves degree-one compatibility.

The second-wall chain rule with the epsilon^2/2 convention gives exactly Delta g_r=-2 eta^2 y1(r) rho at both walls. Thus every degree>=2 coefficient and literal QTAIL are unchanged; degree-one compatibility survives and Delta r1=-2 eta^2. For the specified branch, fixed-sphere incoming coefficients and a uniform summable radial majorant prove radiation of the entire derivative fields. Smooth outgoing second traces force literal QTAIL.

These analytic deductions use equation (11) only at j>=128, where its strict comparison is valid. The printed j=0 assertion is the sole failed local statement, not an unclosed infinite argument.

Detailed paper-order records: [SEQUENTIAL_AUDIT.json](SEQUENTIAL_AUDIT.json).
Independent reconstructions and attacks: [analytic_kernel_review.md](analytic_kernel_review.md), [forced_branch_review.md](forced_branch_review.md).
Sources and exact applicability: [PUBLIC_SOURCES.md](PUBLIC_SOURCES.md).

## First false line and repair

PROOF Section 2, equation (11), at j=m=0.

Replace the final strict sign by <= for all j>=m>=0, or state strictness only for j>=1 and equality at j=m=0. Update its following zero-case sentence consistently. This repairs the local assertion without altering any target hypothesis or downstream tail estimate. The frozen candidate was not edited.

## Scope limitations

Actual selected QTAIL failure is an explicit corollary hypothesis and remains undecided. No unconditional affine-branch exclusion follows without it. No other incidence path, seed, pointwise-only differentiability class, nonlinear pair reaching the plane-wave endpoint, original uniqueness theorem, or original same-data counterpair is established. The excluded cubic, QTAIL4, other forced-pair surjectivities, GEOMETRY dependencies, and historical execution narratives were not promoted into premises.

The requested and locally configured mathematical model pair is gpt-6-astra / ultra, including both helper requests. Effective backend identity is not independently attested. This is a fresh proof audit and exact integer computation, with no completed Lean formalization claimed.

## Reproduction

The original prompt and supplied files remain unchanged. For a new replay, make a new audit subdirectory inside the current verification workspace, and copy only prompt.md, extract_packet.py, and replay_and_compare.py into it. From that new directory execute, in order:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -X utf8 -B extract_packet.py
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -X utf8 -B packet/display_decoder.py packet/request.json packet/SOURCE_BYTES.json restored
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -X utf8 -B replay_and_compare.py
```

The scripts require fresh output directories and preserve this replay. The full analytic derivations are recorded in the sequential audit and two reviews. CHECKSUMS.sha256 freezes the listed input and audit artifacts; mutable native log.md and memory.json are excluded.
