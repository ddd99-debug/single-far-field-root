# C081 C2 result

Terminal verdict: **CHECKPOINT**.

The original full arbitrary-smooth-obstacle problem remains **UNRESOLVED**. C2 supplies a complete scoped proof and an exact current-geometry certificate; no independent verifier has been called.

## Strongest current result

For the exact second Bernstein pair at normalized \(k=1,d=e_3\),
\[
\sup_\omega(\rho_+^2-\rho_-^2)_+
\le B=\frac{7627861917771}{3435973836800}<\frac94.
\]
Consequently the COMPLETE Dirichlet spectrum of the actual positive exclusive region \(\Omega_+=D_+^2\setminus\overline{D_-^2}\) satisfies
\[
\lambda_1(\Omega_+)\ge\pi^2/B^2>16\pi^2/81>1.
\]
Every component and every angular mode is included. Thus \(\mathcal E=\ker(-\Delta_{\Omega_+,D}-1)=0\), \(N(\mathcal E)=0\), and the exact projection onto this trace space is zero. Neither of the two actual unit-plane exterior real-phase normal traces can match it on any nonempty opening patch. No arbitrary cavity field is used.

The actual orientation is checked: \(\rho_+(+e_3)=39/5\), \(\rho_-(+e_3)=29/5\), positive width2 there. The opposite directed difference is not symmetrized. \(\Omega_+\ne\varnothing\) because it contains the positive-axis interval \((29/5,39/5)e_3\).

## Consequence for actual correction paths

For any admissible common-origin radial same-data endpoint with nonempty positive exclusive region, its positive directed width must be **strictly greater than** \(\pi/k\). The critical equality case is excluded componentwise by first-eigenvalue simplicity and the independence of the actual plane-wave real phases.

Thus any such endpoint from beta2 must satisfy
\[
\|\widetilde\rho_+-\rho_+^2\|_\infty+
\|\widetilde\rho_--\rho_-^2\|_\infty
>(\pi-B)/k>(\pi-9/4)/k.
\]
The integrated sum of radial L-infinity speeds has the same necessary lower bound. This is not a normal-speed certificate. Keeping the assigned positive exclusive ball guarantees the needed nonempty defect.

This screens a definite neighborhood of the actual current correction state; it does not show that endpoints beyond the barrier exist.

## Evidence and proof boundary

- **PROOF.md**: complete ray geometry, unsampled width bound, all-mode radial energy proof, legal actual-field restriction, zero-trace/H01 argument at crossing seams, critical equality, exact physical rescaling, and departure cost.
- **certify_radial_width.py**, **radial_width_certificate.json**, **radial_width_certificate_raw.log**: exact integer outward computation, 2001 grid roots.
- **replay_radial_certificate.py**, **radial_width_replay.json**, **radial_width_replay_raw.log**: independent Fraction replay of all8004 endpoint signs.
- **audit_input_strings.py**, **geometry_input_audit.json**: exact beta2 string and axis-orientation audit.
- **ATTEMPTS_AND_FAILURES.md**: complete preserved projection/Fredholm attempts, their failures, and diagnostic repair history.
- **spectral_diagnostic_stdlib_output.json**: explicitly uncertified diagnostic only; not a premise.

The raywise Poincare method is standard, with historical thin-domain antecedents noted by the lead. The added carrying input is the exact beta2 positive width, its COMPLETE physical spectral/Cauchy consequence, and the finite radial departure bound.

## First open arrow

**A legal same-unit-plane endpoint beyond this necessary radial-width barrier with complete full Cauchy matching.**

C2 has neither constructed it nor excluded all such endpoints. General original obstacles without a common radial description are outside the scoped obstruction. Reaching or crossing the barrier is not realizability evidence.

## Exposure and execution

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Exact original input and common packet read first; initial judgment saved before selected phase074 material. No other current drafts, no phase059–067 proof, no descendants or model launches. The initial numpy import failed and was repaired with the permitted interpreter's standard library; no installation occurred. Raw logs, rejected implementation, saved theorem-search outputs, downloaded primary-source context, and all source files are retained inside C2. Native MCP memory records are preserved in the assigned problem memory inside the generation workspace. Reproduction commands and source applicability are in PROOF.md.

