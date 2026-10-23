# Terminal rejection: missing macroscopic longitudinal transport

The verifier is the correctness authority. The entire consumer
b56b4b347aebae6f was rejected with verdict `wrong`, zero critical errors
and one gap. No fact was written. This terminal outcome supersedes the
favorable preflight opinion preserved in PREFLIGHT.md. No portion of
the rejected new C2/C1 argument is promoted to a verified intermediate fact.

The gap is in P4 immediately before (4.4). Let F_a be the macroscopic
angular route flow from P2. Let gamma_0(s), 0<=s<=ell_0, be an initial
unit-speed route and define

    lambda_a(s)=integral_0^s |partial_t(F_a gamma_0)(t)| dt,
    ell_a=lambda_a(ell_0).

At fractional arclength q, F_a sends the reference centerline point to
F_a gamma_0(q ell_0). The chart (4.1) instead requires the centerline
point F_a gamma_0(lambda_a^(-1)(q ell_a)). These agree only under the
additional proportional-stretching identity

    lambda_a(q ell_0)=q ell_a.

That identity is not established and is not generally supplied by a
spatially localized angular flow. Consequently the discrepancy left
after the P2 flow can have a size independent of h. Cutting it off
across a neighborhood of width O(R_p)=O(h) can produce a first spatial
derivative of order 1/h. The asserted uniform first-spatial and first
two parameter jets in (4.4) therefore do not follow. Fixed-size parameter
charts do not remove this longitudinal mismatch. Native428 only gives
finite costs at each positive h, not the missing h-independent estimate.

Required repair, not proved here: first construct an h-independent
ambient extension of the fractional-arclength centerline isotopy, for
example incorporating lambda_a^(-1)(q ell_a) on fixed-width tubular
neighborhoods. Prove uniform low spatial/parameter jets and inverse
bounds, preservation of K0 and C_b, identity on the control and observer
supports, and compatibility with both endpoint maps and the cut charts.
Only after that step may the remaining circular-radius and rounding
corrections be claimed O(R_p). Propagate the corrected estimates through
P5's moving moment/saddle/six-root equations and P6–P8's full receiver,
cap, background and source estimates before claiming full C2/C1 transfer.
An alternative is a proved restricted-region transport sufficient for
all weak forms and traces, with every resulting term accounted for.

The initialization, passive algebra and interpolation were examined by
the verifier but do not fill this gap. Their inclusion in the rejected
whole object creates no new accepted subtheorem. The task prohibits a
narrowed submission and any retry or automatic successor. The release
is consumed terminally; the full S/P and original author remain unchanged.

Route worth continuing: yes, through the targeted macroscopic transport
repair and a subsequent complete review controlled by main. No repair
or fresh gate is attempted in this bounded round.
