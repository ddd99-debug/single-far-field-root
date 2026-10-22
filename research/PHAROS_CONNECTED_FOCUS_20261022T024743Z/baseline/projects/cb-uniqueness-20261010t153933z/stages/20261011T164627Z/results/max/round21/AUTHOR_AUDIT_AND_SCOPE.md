# Round21 author audit and frozen scope

Worker max; execution_backend: PHAROS. AUTHOR checks only, not a verifier
verdict. No fact_submit was authorized or called; no accepted fact changed.

## Frozen whole body and readback

Final v2: ACTUAL_SOURCE_CAP_CANCELLATION.md, 583 lines / 27,609 bytes.
SHA256 `9edb683c0b7781d29bf5a080a69146e61ff9c69ca4481d98977d128a120ad91c`.
Its full statement/proof is global-memory proof_attempt
**9bff0fd3f4e98603**, status UNVERIFIED. A native gm_get readback was parsed;
the stored proof string equals the whole frozen local body exactly.

The preserved first body is ACTUAL_SOURCE_CAP_CANCELLATION_v1.md,
SHA256 `1712a9d7a7820a5ddc3ecb61f8569fefd8c0626f7f17d4d035141052f8395257`,
with original finding13fda9be95e03efd. V2 makes the original open domains,
exteriors, physical fields, FF4 convention and distribution measures explicit
in the statement. It changes no conclusion or argument. V1 is superseded
as the submission-ready author text, not relabeled as rejected or accepted.

## Author checks made

| Transition | Check and retained limitation |
| --- | --- |
| Full source representation | Inner fluid-domain normal is minus material normal; outgoing Wronskian cancels, giving U=p-S_-q; no layer inverse |
| Cap distribution | Bottom normal is -d; LW=-r delta_Sigma+chi_E g delta_0+u delta'_0; both bottom terms retained |
| Evanescent signs | delta'_0 paired with exp(±alpha z) gives ∓alpha; A_±=ghat∓alpha uhat and S=-uhat |
| MAIN_07 cancellation | Plane and each separated kernel satisfy the same Green identity; their upper trace difference is exactly U=0 |
| New rim sign | Delta of chi_E f, with f=0 on rim, has -partial_n f delta_C; alpha^2 uhat=F_Utt+B_rim |
| Original density | partial_n f=r|nu_y|=-integral partial_n Phi q; Utt=-k^2 c-integral partial_tt Phi q |
| Quantitative bounds | Q1 and delta remain actual; first/second radial kernel derivative bounds give a uniform O(tau^-2) sine-moment upper bound |
| All-order recursion | Boundary term i(xi.n)w_j is kept for j>=1; no high-order boundary trace is dropped |
| Uncut spectrum versus restriction | Plane delta plus L1 spectrum gives an ordinary convolution; exp(-delta alpha_eta) cannot be replaced by exp(-delta alpha_xi) |
| Exponential-weight obstruction | A finite weight gives a holomorphic tube representative of nonzero compact u, a contradiction; only angular mean is asserted |
| Finite rim order | Infinite normal flatness on the full smooth rim would make every ambient jet of analytic f zero; hence m is finite |
| H^(m+1/2) endpoint | Order-m derivative has a nonzero jump; the cross-rim fractional seminorm diverges logarithmically, while all lower orders are finite |
| Full complex phase | Its Hermitian tangential-gradient norm is at least alpha/tau; real height maxima are not stationary for the full phase |

These checks were internal author work. They do not substitute for native
verification. The fractional endpoint proof uses an arc only to detect a
jump of the COMPLETE zero extension; it never replaces the whole cap
integral by a selected wall-source patch. No conormal sign, graph,
convexity, nondegenerate top or simple zero is assumed.

## What is ready, and what is not

The whole method-limit candidate is ready for main's scope assessment.
A later explicitly allocated review could assess the entire statement and
proof; no review is requested or launched automatically. It is not a KEY
uniqueness bridge. Its sole established predecessor is ccec61f8b1a236b2.
No external theorem is a premise; the separate Ikehata source read is an
applicability check only. No new result is used downstream as a fact.

The first quantity without the required physical lower/sign control is
R0=hat(chi_E Utt)+hat(b delta_C), with b and Utt expressed through the
original q, and its full rim-jet successors. The estimates here bound it
above; they do not provide the incompatible lower bound sought in TASK.
The whole-component TW and cap SP inequalities remain open, as do general
N/X/CB/SC. No original matching pair is constructed or excluded.

Additional findings: method boundary4c30ecae1712c516;
calculus-only height-inference checkaedcb5f58ddafcf1;
screening plans8d3456940be371b9 and dbfdbd47bd47993d.

## Execution record

The native Pharos MCP calls gm_search/fact_search/fact_get/gm_add/gm_get
were actually made and their returned IDs/readbacks are recorded above.
The installed CLI did not expose a version through the attempted
`pharos --version`: it returned usage and exit2, requiring a subcommand.
No package version is inferred, no global installation/configuration file
was read, and no binary was modified. This failed metadata request is not
a mathematical verification result.

No helper, native fact submission, mathematical computation, physical
counterpair search, Git/publication action, external message, model/account
change or new Goal occurred. No max verifier call is held or in flight.
Current TASK was reread at18:33 UTC and was unchanged. The original stage
stop20:50:15.982444 UTC and reserve20:47:15.982444 UTC remain unchanged.
