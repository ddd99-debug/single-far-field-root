# Verification result

Terminal verdict: PROVED

Run: 20260908T153158Z_9e6058ae7eca.
Native verification verdict: correct.
RH_MODE: AUDIT_RH.
Model policy: gpt-6-astra with ultra reasoning for the root's configured mathematical role and both explicitly launched helpers.
Allowed history: this run's user statement/proof and artifacts, AGENTS.md, required verification skills, the prescribed installed runtime, and primary mathematical/software sources. Other runs' proof and verdict contents were not used.

The complete auxiliary-model proof passes. This verdict concerns the four scoped conclusions below and is not a global result for the original research problem. The checks are an independent audit of the submitted proof, with the source certificate reproduced in this verification workspace. No canonical control state, Git branch, Device B workspace or Goal status was modified.

## Theorem and hypotheses

The model has k>0, a radius R>0 with j_l(kR) nonzero for every integer l>=0, distinct finitely many boundary points q_j=R omega_j, and complex coefficients not all zero. Fields are the exact infinite Poisson series in section 1, not a finite truncation.

1. The four specified points with a,b>0 and a^2+b^2=R^2 and coefficients (1,-1,i,-i) give a nonzero field vanishing on the entire interior disk z=0.
2. Every nonzero finite atomic combination excludes a whole-zero sphere whose closed ball lies in B_R, regardless of the sphere's center or coefficient phases.
3. If a nonempty bounded rotation-invariant open domain is compactly contained in B_R, has its axis through the outer center, and F vanishes on its entire topological boundary, all active atoms lie at the two axis poles. Boundary smoothness is not required.
4. In scaled k=1 coordinates, for every fixed 0<s<R_* there exists epsilon_s>0 such that all 0<|R-R_*|<epsilon_s have R>s, are nonresonant, and admit no embedded C2 zero-surface patch through |z|<=s on the axis for the specified triangle. Consequently there is no smooth zero-boundary domain compactly contained in B_s intersecting the axis. This also excludes the stated nearby radial graphs of S_a.

## Proof and computation evidence

The root checked the markdown in its original order and independently reconstructed each deduction. The detailed records are in SEQUENTIAL_AUDIT.md, statement_checks.json, reference_checks.json and helper_math.json.

The sphere argument uses the radial energy bound to retain finitely many degrees, entire extension and atomic-trace contradiction. The rotational argument justifies H1_0 membership by interior distance cutoffs even for rough domains; rotation modes of excessive angular frequency vanish by the energy identity. Tangential trace of the resulting polynomial in the rotation generator detects every off-axis delta derivative.

For the triangle, the transverse expansion and constants agree with the exact character sums. Uniform C1 convergence after removing the degree-one pole makes every possible axis zero of A simple; B remains nonzero there. The two leading quadratics share no real plane factor, so they cannot vanish on a zero-surface tangent plane.

The unchanged supplied certificate ran at 768 bits with Python 3.12.14, python-flint 0.7.1 and FLINT 3.2.0. All submitted JSON fields were reproduced exactly. The source, both JSON versions, execution log, installed docstrings, and independent supplement are under certificate/.

The alternating spherical-Bessel estimate and positive tail were independently derived. A Fraction-only computation also agrees with a separately derived generating function and proves the absolute tail less than 1.039e-17. Both initial and both final constructed root balls were verified to contain their exact rational endpoints.

The enclosed values are:

    S2 = [-204.1374041079744528 +/- 1.61e-17]
    B_(R_*)(a) = [-0.005055530203761867638 +/- 4.43e-22]

The coefficient conclusion uses the installed Arb/FLINT enclosure implementation as its declared computational boundary. It does not use a floating-point residual or consensus as a theorem. The main program evaluates the exact rational-expression tail identity with outward-rounded Arb arithmetic; the supplemental exact-Fraction check separately verifies its value and bound.

## External dependencies

ArXiv theorem search was performed first for the mathematical source claims, followed by web search and inspection of the named primary sources. Retrieval responses are preserved in references/.

- The spherical normalization and radial differential equation agree with [DLMF 10.47](https://dlmf.nist.gov/10.47). Recurrences and the fixed-argument regime agree with [10.51](https://dlmf.nist.gov/10.51) and [10.19](https://dlmf.nist.gov/10.19); the exact [10.53 power series](https://dlmf.nist.gov/10.53) confirms the uniform bounded-argument estimates.
- [Hunter's notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), Theorem 2.10 and Corollary 2.11, apply after the explicit harmonic lift U(x,t)=exp(kt)H(x). The actual corollary assumes equality of all derivatives at one point; equality on an open set supplies this.
- The [python-flint real-ball documentation](https://python-flint.readthedocs.io/en/latest/arb.html) and [FLINT real Bessel interface](https://flintlib.org/doc/arb_hypgeom.html), together with installed docstrings, match the source's argument/order and outward-bound conventions. The newer online documentation versions were not confused with the installed runtime.

## Scope and first unsupported line

No unsupported mathematical line remains in the submitted scoped proof. Critical errors: 0. Gaps: 0.

The triangle quantifiers are forall fixed s, exists epsilon_s. A single epsilon working for every compact domain in varying B_R is not asserted or proved. The code's original native_verifier_run=false flag is historical source data and remains unchanged; this run's actual audit and reproduction are recorded separately.

Physical realization of the free coefficients, offset-axis rotational domains, off-axis nonsymmetric closed domains, and the original equal-far-field pair problem remain outside the proved conclusions. No Lean formalization was requested or produced.

## Reproduction

From certificate/, execute the already installed interpreter:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' './triangle_axis_certificate.py'
    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' './independent_certificate_checks.py'

These programs write their own JSON outputs inside certificate/. The submitted source and claimed certificate are preserved. No installation or runtime replacement is needed. Reconstruct the symbolic steps from the sequential audit, and compare each source claim using reference_checks.json.

CHECKSUMS.sha256 covers the immutable run artifacts and memory snapshot; it excludes itself and the actively appended native log.md.
