# B07 internal author checks

These are internal checks, not native verification or independent review.

- Own-exterior normal is -nu_i; the bilinear sign is
  P_i,b=cB_i,b(-d), and the conjugated Green sign is
  conjugate(P_i,b)=conjugate(c)B_i,b(d)-2i gamma_k<F,B_i,b>.
- The common K_i p column stays -F; phase rotation changes only the
  real two-column basis and never the unit incident plane.
- In a complex cross pairing, real-part extraction is invalid.
  Formulas (P4a)--(P4b) retain the full incoming Herglotz correction.
- Cross-wall source traces are evaluated through the actual source
  representation, which is p in the whole own material. No layer
  inverse or resonance deletion occurs.
- The compact relative field is zero on both local wall sheets
  exactly by exposed-fluid geometry. It need not be zero on remote
  hidden-interface portions.
- The entire complementary work has T_hid+A_R, not merely A_R; T_hid is the
  explicitly retained hidden-interface source matrix.
- The annular self-work has E_R+A_R with E_R positive, from testing
  Lw against chi_R^2 w. Its mixed blocks have the minus signs -A_R.
- Real source/potential work is complex symmetric; only its real
  part and its radiation Gram are separately treated as positive.
- The leading tangent signed densities are mu_tan0 and t mu_tan0.
  Tangential reflection kills their Newton mixed coefficient.
- The finite-cosine correction includes D_j F_n/(2j), all lower
  derivatives and the full n+2 successor; only its endpoint Taylor
  coefficients vanish by actual flatness.
- All source moments and response expansions use the actual radial
  cutoff and both complete smooth graph parametrizations. Signed-R
  parity removes odd powers; no physical field is replaced by a jet.
- Both leading b=1 response coefficients were also derived in
  Cartesian Monge coordinates; the conversion supplies x kappa_1,t
  and (-e'+x'/2)kappa_2. The finite prescription (P8) independently
  specifies every coefficient through R^(n+4).
- The mixed response work uses Y_i=1_Gi(Z_i-g), which is H1. The
  current on two epsilon wall tubes is O(epsilon), so removing their
  intersection creates no unrecorded edge distribution, even for
  tangential or accumulating remote intersections.
- The complete hidden Lambda terms in (P15) cancel the corresponding
  full terms in (P13). They are not bounded or discarded. The remaining
  sector Green moments have the same nonzero phase determinant.
- The required opposite estimate concerns the COMPLETE e_A/e_Q
  compensating matrix. No R-independent or polynomial inverse bound
  from the flat lower source state has been claimed.

Patch application errors during drafting were administrative: one
Add-File patch had a missing '+' in a line, and two update contexts
did not match. Failed patches did not create mathematical versions.
The successful files were subsequently read and checked. No failed
native verification, computation, or alleged acceptance is involved.

The first global-memory readback inspection looked for evidence at the
outer result field. gm_get returns result.entry.evidence; inspecting
that actual field gave exact equality with the whole local text.
GM_READBACK.json records PASS on the correct field. No content
mismatch or second whole publication occurred.
