# New exploration input: strict angular support and imaginary translation

Status: UNPROVED RESEARCH TEST, not an accepted theorem or an original-target reduction. This input was sent as a bounded follow-up to the hemisphere author after freezing M74. M74's author files and actual fresh request remain unchanged.

Let nonzero g in D'(S²) have support in omega dot v >= a > 0, let W(x)=<g,exp(ik x dot omega)>, and suppose, hypothetically, that W vanishes on the whole boundary of a bounded smooth domain Omega. No simplicity or geometric restriction is assumed. For real t define H(t)=integral_Omega |W(x+i t v)|² dx.

Candidate identities to check in full are:

1. Finite distribution order and strict support imply H(t) <= C(1+t)^(2m) exp(-2ka t) as t tends to positive infinity, with suitable C,m. Compact x and angular test-function derivative bounds are necessary here.
2. H'(0)=-2 Im integral_Omega conjugate(W) partial_v W. The compressed momentum identity for two equal Dirichlet eigenfunctions should make this zero. It can be derived from the commutator of -Delta with multiplication by x dot v; the multiplied function still has zero boundary trace.
3. H''(0)=2 integral |partial_v W|² -2 Re integral conjugate(W) partial_v² W =4 integral |partial_v W|²>0, by integration by parts and the full zero trace. Strict support excludes a nonzero translation-invariant W.

These statements by themselves are compatible: a positive function can have a local minimum at zero, rise, attain a later maximum, and decay. They do not prove strict-hemisphere exclusion. The proposed next test is whether the Helmholtz/whole-boundary conditions impose a further identity or sign condition preventing the later maximum. A proof must not silently treat restriction to Omega as orthogonalizing distinct plane waves, or import global Fourier positivity into a bounded spatial window. Local counterexamples without a whole zero boundary disprove only such an overstrong bridge.

Even strict-hemisphere exclusion for entire W would not automatically settle the original fixed-plane obstacle-pair kernel: the physical total field in a discrepancy region is generally not an entire incident Herglotz field. The original Goal remains ACTIVE / UNRESOLVED.

