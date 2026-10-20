# CB2D-R014 / C / stage 002

Terminal verdict: **CHECKPOINT**. Research grade: **D**.
MODE=TERMINAL_DUAL_TRACK; RH_MODE=RETHLAS_ONLY.
This completes the requested finite C stage, not the whole R014 round.
Checkpoint clock: 2026-10-20T16:23:06Z, before the unchanged
2026-10-20T21:03:52Z deadline.

## Results

1. **Full real moving-trace obstruction on the actual RHS.**
   For the exact separated disk radii
   \(a=e^{-10^6}/k,\ b=2e^{-10^6}/k\), with the original fixed
   coefficient-one \(p=e^{ikd\cdot x}\), the complete moving-trace Newton
   equation has no real \(L^2\) pair of whole-function controls.
   The proof retains all positive/negative modes, outgoing matching,
   every annular mode, and the exact plane-wave residual.
   An infinite Fourier compatibility functional detects the residual;
   uniform Bessel-series bounds transfer the result to the fixed positive
   radii. At this same trial the optical scalar compatibility is solvable.

2. **An executable full real two-field correction, with its failure paid.**
   Using the actual outer \(q_+=b-\Lambda T\), the distinct exact
   far-field Newton equation has a convergent all-mode real analytic inverse.
   The proof supplies the solution as a Neumann series, width loss \(\log2\),
   an unnormalized phase-inverse bound \(40N^2\), and complete control-tail
   estimates. The full step reverses nesting with a positive radial gap
   \(>3a/100\). Both endpoint materials are legal and distinct.
   Their nonlinear full far fields are **not equal**, by an exact bounded
   comparison-domain energy argument. No non-diagonal near-root is claimed.

3. **Erratum.** The missing plus between the source derivatives in frozen
   001 equation (6.12) is recomputed in 002 section 1. Every 001 file is
   preserved; the correction is only in the new file.

The full proofs, exact equations, estimates, scope, and reproduction steps
are in [PERSONAL_CONSTRUCTION_002.md](PERSONAL_CONSTRUCTION_002.md).
No finite angular solve, broad scan, alternate physical illumination, or
floating-point certificate is used.

## Classification and costs

| Item | Status |
|---|---|
| U — full original uniqueness | Not obtained |
| B — exact original counterpair | Not obtained |
| N — certified non-diagonal near-root | Not obtained |
| P — complete general branch exclusion | Not claimed |
| D — scoped derivations and tested mechanisms | Obtained at author level |
| Actual original unit plane wave | Yes, throughout both calculations |
| Second legal member of the same full far-field fiber | **No** |
| Legal distinct trial materials after the two-field step | Yes; their full far fields differ |
| Full real linear correction and all tails | Paid for the two-field equation |
| Nonlinear invariant ball away from the diagonal | Missing |
| Successful common zero field / common-core endpoint | Missing |
| General nonnested / hidden-fluid exclusion | Missing |
| Native verification / Lean / terminal independent review | NOT_SUBMITTED / NOT_RUN / NOT_CLAIMED |

The small-size energy exclusion was an explicit scope check. The new work
is the different full real operator behavior and the evaluated actual
correction, not a new small-obstacle uniqueness claim. Neither result is
an assertion about all scales or all noncircular geometries.

## First unpaid line and single next decision

The tested implication “full linear cancellation implies nonlinear equality”
is false, not merely unverified.

**First unpaid arrow:** produce an actual original-plane seed outside the
small-size exclusion and certify a root of the full nonlinear two-field
system in a complete real-geometry ball with a fixed positive material
difference. The present linear inverse does not supply that ball or its
nonlinear remainder estimate.

**Next decision:** discard the tested small-size pair as a B/N seed and
carry the exact \(q_+\)-based two-field formulation to one actual trial
outside that exclusion. Do not promote an iteration toward the diagonal.

## Preservation and authority

MAIN and R are participating author drafts, not accepted terminal theorems.
P's phase-cutoff result is used only for scope calibration; it is not a
general obstruction and is not a carrying dependency of the new proofs.
Coordinator 004's \(-\mathcal B(g\Lambda T)\) term is retained.
The connector note is not treated as a global no-go theorem.

001 failures, historical C023/R013 finiteness, C093/C095's untransferred
3D obligations, and N2/X2/X0/M remain unchanged. No canonical state, stores,
Git, Goal, services, configuration, or permissions were edited. No nested
model, memory/search retry, verifier, or Lean build was invoked.
The requested model/effort remains Astra/ultra; actual backend weights are
UNKNOWN. Fixed-file artifacts are not a claim of repaired MCP persistence.
Artifact checks passed: state JSON parses; all five frozen 001 content
hashes and the 001 checksum-manifest hash remain unchanged. The 002
checksum manifest binds the five new content files.
