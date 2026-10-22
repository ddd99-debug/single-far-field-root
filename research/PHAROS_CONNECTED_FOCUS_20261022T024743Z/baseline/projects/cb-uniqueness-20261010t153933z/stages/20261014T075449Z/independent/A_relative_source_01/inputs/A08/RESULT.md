# A08 complete author return

Execution backend: PHAROS. Status: AUTHOR_UNVERIFIED.
Classification: NECESSARY_CONSTRAINT / SCOPED_METHOD_EVALUATION.
Native submissions: 0. Helpers: 0. Mathematical computations: 0.
No physical data, wall, material or source was changed. No automatic
next round or native call is authorized by this return.

The framed A08 comparison has been carried through. The complete relative
modulus is

    L|W|=1_{W!=0}Re(bar W S/|W|)+Lambda,

where Lambda>=0 includes every zero-trace wall kink. Its full phase-average
formula covers all interior zero strata; shrinking normal strips handle
positive-area trace zeros and common tangential contacts. Transverse edges
have no mass by the explicit O(r^2) bound. Hidden common fluid remains
U_1-U_2. The nonzero-trace signed wall term prevents importing the nested
positive amplitude equation without its hypotheses.

The scalar phase average loses the mixed origin sign. The full family was
therefore retained. Its first harmonic recovers the original source S,
and its next nonzero harmonic gives

    L(W^2/|W|)=B_2+K_2-3(W/|W|)^2 |Im(bar W grad W)|^2/|W|^3.

B_2 and K_2 have complete actual-q formulas, including both slopes at a
zero trace. The leading imaginary source at the original orthogonal loop
was evaluated for every actual positive even n<m. Internal leading nodal
rays contribute the explicit delta/delta-prime distribution (3.4) in
SOURCE_COMPARISON; the unit-plane cutoff test has the exactly matching
radial Green defect (4.4)--(4.5). In particular n=2,m=4 has opposite
leading wall terms and no internal rays; n=2,m=6 has a nonzero wall mean
paid by the cutoff defect. These evaluations do not remove either origin.

Finally the complete polarized mixed pairing retains the same p_nm log:

    ell=-2alpha beta nm M_n M_m sigma_n sign(tau) p_nm/pi.

Both cross-wall blocks, same-wall cancellation, full forced conormal
tails, actual SUM column when required, original plane and all actual
fluid pieces are paid. The exact signed bulk expression mathcal V_e in
SOURCE_COMPARISON (5.3) carries that entire logarithm. The accepted
19b5305b7bbd1e8b relation is still R_nm+p_nm=0, with its complete
eighth/ninth source relation also retained.

Neither the all-zero coefficient alternative nor the discrete nonzero
two-root alternative is excluded. There is no new source-specific opposite
sign, nullity or bound. The precise signed quantities that remain are
statement (10), B_2+K_2-3omega^2 a, and mathcal V_e. Their complete formulas
use the original q_i and fixed p; no free density stands in for them.

Novelty/overlap is limited explicitly: the nested cosine remainder and
A05 logarithm are older calculations. A08 reconstructs the nonnested
complete measure and evaluates the additional polarized nonlinear source;
it does not claim another discovery of those older identities. The native
accepted finite certificate was neither regenerated nor resubmitted.

Route worth continuing: **uncertain**, with **no** recommendation to repeat
the same positivity, entire-test or cutoff manipulation. A useful next
step needs an independently derived original-source restriction on the
displayed signed quantities. This calculation does not refute existence
of such a restriction. General N/X/CB/SC remain OPEN.

Complete bodies: STATEMENT.md, PROOF.md, SOURCE_COMPARISON.md;
definitions: ACCEPTED_SOURCE_INTERFACE.md; limitations: FAILED_TESTS.md;
dependency/exposure ledger: SOURCE_READINGS.md. WHOLE.md is their full
concatenation with this result, and CONTENTS.sha256 binds the saved bytes.
The whole GM receipt/readback is in GM_RECORD.json. The required native
worker report is written separately under worker_report/stage11r2a/.

No native verification, independent review or formalization is claimed.
This local return is not whole-stage closure and does not change the Goal.
