# Bounded helper result

Terminal verdict: CHECKPOINT

The exact physical momentum identity, with outward obstacle normal and s=e^{ikr}F/r+O(r^{-2}), is

\[
\int_{\partial D}\nu|\partial_\nu U|^2
=2k^2\int_{S^2}(\theta-d)|F(\theta)|^2.
\]

Its projection onto d is strictly negative for each nonempty obstacle. Equal full complex far fields yield equal stress vectors. This does not make a mismatch contribution positive or force it to vanish.

The attempted repair was substantive: dilation gives a positive mass term; exponential weighting gives

\[
\int_{\partial\Omega}e^{\tau\omega\cdot x}(\omega\cdot\nu)|\partial_\nu v|^2
=2\tau\int_\Omega|\partial_\omega(e^{\tau\omega\cdot x/2}v)|^2>0.
\]

For the exact nonzero ball eigenfunction of radius a=π/k the boundary value is 4π[s cosh s−sinh s]/s², s=τa, for every τ>0. Large τ therefore does not contradict a bounded Dirichlet field. For a hypothetical physical equal-data pair, weighted stress subtraction leaves the signed bulk differences in PROOF.md, equations (18)–(19). No mismatch boundary regularity was assumed.

Additional adversarial tests: a complex ball eigenfunction with nonconstant phase has zero vector stress; translated physical obstacles preserve the entire stress vector and far-field intensity. These are explicitly scoped tests of proposed implications. Neither supplies an original equal-complex-data pair.

First open arrow: equality of full physical far fields plus both exact sound-soft boundary conditions ⇒ no nonempty bounded mismatch.

No full original-target proof, verifier invocation, formalization, or terminal obstacle counterexample is claimed. Full calculation: PROOF.md. Exact statement: STATEMENT.md. Primary literature and applicability checks: SOURCES.md. Reproduction uses only the installed interpreter and the supplied check_exact.py; its output is an exact arithmetic sanity check, not a certificate of the original problem.
