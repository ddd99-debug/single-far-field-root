# C091 A1: actual-residual phase rigidity attack

Terminal verdict: **CHECKPOINT**

Original target: **UNRESOLVED**. Mechanism classification: **NO_NEW_REACHABILITY_MECHANISM**. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE_WITH_SCOPED_DEPENDENCIES. Requested gpt-6-astra/ultra; effective backend UNKNOWN. Author research only; no independent review, verifier request, or formalization was performed by A1.

The complete attempted chain and directly proved diagnostics are in [ATTEMPT_FULL.md](ATTEMPT_FULL.md). They retain both actual unit-plane responses, both actual residual-generated adjoints, every own wall and every angular mode. No field is evaluated through the opposite solid.

The strongest derivation is the exact coupled far-region description. With α=8π²i/k, the two adjoints have the same incoming coefficient α conjugate(R). Their outgoing coefficients are Cj=Aj-α conjugate(R(-·)), with exact own-domain flux balance ||Cj||²=|α|²||R||². For nonzero R, each actual Re(UjZj) takes both signs arbitrarily far away along a suitable oblique ray. At the backward ray, the actual residual identity instead fixes

    Re(U1 Z1-U2 Z2)=||R||²/(4πr)+O(r^-2)>0.

These facts test the proposed positivity route using actual physical fields. The sign-change calculation by itself works for any nonzero smooth Herglotz density; the positive backward difference specifically uses R=f1-f2. None imposes a new nonautomatic restriction on the stationary wall multipliers sufficient to prove (P).

The attempted repair of C067's quotient proof correctly removes its old retained-B pole: here both Uj and Zj vanish on all OWN walls, and near qj≠0 the ratio Zj/(i conjugate(Uj)) has real boundary value and zero normal derivative. The remaining weighted equation still fails the proposed positivity test. For every constant complex phase, the actual coefficient conjugate(Uj)² has both signs in its rotated real part, even in the zero-free far exterior. The coupled real/imaginary equations have an unsigned coupling term. Thus deleting the old pole does not establish an energy or maximum-principle contradiction.

Exactly one first open arrow remains: **simultaneous whole-wall stationarity plus the actual residual-generated incidence and full exterior problems implies an additional global restriction incompatible with the nonzero incoming coefficient α conjugate(R).** No such restriction or actual stationary counterpair was obtained.

The next concrete analytic test is a paired identity for the two quotient systems with their actual incoming/outgoing coefficients. It must survive the exact oblique sign changes, positive backward difference, and actual nonaccretivity test. No future execution is initiated by this suggestion.

Exact symbolic checking used the installed interpreter and standard-library rational polynomial arithmetic; [exact_checks_stdlib.log](exact_checks_stdlib.log) records four passing algebra checks. The first optional SymPy script failed because SymPy is absent; its source and actual failure log remain preserved. Two attempts to retrieve an unused Colton background PDF failed with transport errors. No package was installed, no replacement interpreter was selected, and no mathematical conclusion depends on that missing source or tooling.

This packet establishes neither (P), its negation, a descent efficiency lower bound, an attained zero, nor either original terminal alternative. C067/C068 overlap and the exact no-B-pole distinction are documented in ATTEMPT_FULL §8. C090 remains a forward foundation only.
