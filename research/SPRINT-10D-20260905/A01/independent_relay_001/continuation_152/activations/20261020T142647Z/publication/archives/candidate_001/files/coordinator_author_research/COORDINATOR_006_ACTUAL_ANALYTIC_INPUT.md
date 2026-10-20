# Actual analytic input for note005; not a frozen theorem

The complete physical residual along a spectral branch can be written
without assuming an analytic inverse for arbitrary moving geometries:

    R(rho) = rho A_K(.; rho sqrt(lambda(rho)), delta)
             - A_K(.; sqrt(lambda(rho)), delta).

This uses the exact physical scaling already in the program. Only the
frequency-analytic complete scattering map for the ONE fixed K is needed.
A combined-field representation on fixed Gamma_K can pay this locally
at each positive real frequency; all angles/tails remain in the Banach
space output. Do not turn the equality at one frequency into an iterated
functional equation.

On a normalized analytic eigenbranch, the inner-boundary Hadamard
formula should give

    lambda'(rho)
      = integral_(Gamma_(rho K)) (x.nu_D/rho) |partial_nu_D w|^2 dS > 0.

The sign is positive because the domain's inner outward normal is
-nu_D. The positive support function and boundary UCP pay strictness.
At a multiple eigenvalue this holds for each normalized analytic
eigenbranch; its derivative is a value of the full positive Hadamard
matrix, not a chosen simple eigenvalue. This bounds the branch while
continuing toward a fixed smaller positive rho. Local Rellich reductions
and a compact parameter interval need to pay the branch extension.

Targeted primary literature read:
Hongyu Liu, arXiv:2408.10132v1, Theorem2.1, fixes the two obstacles before
the almost-sure frequency/direction assertion. Its proof uses the bounded
comparison-domain spectrum. It does not by itself give a simultaneous
finite exceptional set for every rho in a continuum. The analytic
principle is classical; no worldwide novelty claim should follow.
Source checked directly:
https://arxiv.org/html/2408.10132v1 (Theorem2.1 and proof, lines77–85;
Theorem2.3 hypotheses and proof inspected for quantifier comparison).

New immutable provenance files are available in data/c152.refs:
C143_PROOF_002.md (17,593 bytes; fef49650571b0e462a53905991f0f433543d6f8089882503c7ce9dfdf0fff6f8)
C143_PROOF_007.md (25,883 bytes; 84db92f027570870f939f8cf84d41728f94c140b066cbc2edc575c767b87fbec)
C143_DEPENDENCIES_002.md (4,573 bytes; afd6dc38f21c3d5f09282835c0d3172d17f43701ffc2a416e8d1b292617ed7cc).
The coordinator has now read all three complete texts. They were fetched
as immutable GitHub raw bytes and saved without alteration. They are
provenance, not automatically new packet premises.
