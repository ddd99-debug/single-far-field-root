# Independent audit of the carrying plane-insertion theorem

RH_MODE = AUDIT_RH

History visibility: only the user packet `../prompt.md` and the required verification skill. This audit read the initial carrying proof, sections 1–7 and Appendices A/B, in their written order. It did not use earlier verdicts, repository history, or the later angular-weight propagation proof as mathematical premises.

Theorem under audit: the auxiliary two-ball base has no real plane-insertion velocity at `u=0`, has an entire axisymmetric real velocity at some `u` strictly between `0.08` and `0.09` and a compatible incident phase, and its shifted all-mode range equation has the stated unique bounded-coefficient candidates. This is a first-order auxiliary-incidence theorem.

Hypotheses: the explicitly prescribed positive radii; Helmholtz wavenumber one before rotation/scaling; `v=0.1`; the exact coefficient-one plane; the full Legendre series; outgoing continuation in the full exterior; real smooth velocities; and the exact displayed `A(u)` and forcing definitions.

No critical error or gap was found in this assigned scope. Detailed ordered checks are in `statement_checks.json`. The radial recurrence estimates, normalized infinite-tail norm, bounded inverse, true infinite residual estimate, compatibility signs, entire velocities and radiation reconstruction all check out.

The extracted Appendix A script ran with exit code zero under the required installed interpreter. Its parsed `CERT.json` is exactly equal to the supplied Appendix B output. In particular the determinant enclosures have signs positive, positive and negative at `u=0`, `0.08` and `0.09`. The largest certified global coefficient error is less than `2.820e-63`. This agreement supplements the independent audit of the interval operations and analytic tail; it is not being treated as proof of omitted infinite rows by itself.

Dependencies: elementary spherical Bessel recurrence and Wronskian; polynomial Legendre multiplication; exact arithmetic and outward Decimal enclosures in the supplied certificate; the Banach Neumann series; continuity and the real intermediate value theorem; analytic identity theorem; elementary normally convergent outgoing Hankel series. External DLMF/Potthast references are handled by the root reference checker. The proof derives the used identities and first-order trace equations itself, so this lane does not import an uninspected shape theorem.

First unsupported or false line within the assigned scoped carrying proof: none identified. Exactly one first open physical arrow beyond its stated scope is extension of the compatible first-order direction to a nonzero-parameter pair with globally entire common incidence and two real whole zero walls. This audit makes no claim concerning that arrow, the later new operator theorem, the plane endpoint, or original full-class uniqueness.

Reproduction, from this directory in PowerShell:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' ./cert.py
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' ./compare_certificates.py
```

All outputs are confined to this isolated verification workspace. No runtime or package was changed; no branch, control file, or Goal state was changed.

Terminal verdict for the assigned carrying theorem only: PROVED
