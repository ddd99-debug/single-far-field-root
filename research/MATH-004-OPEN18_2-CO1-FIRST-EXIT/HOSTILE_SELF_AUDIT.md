# Hostile self-audit

## Independent verdicts

Three independent read-only audits were used:

1. the merged G-001--G-004 and ROUND009/012/013 chain;
2. all of ROUND024--ROUND027, including trace types and normal conventions;
3. all MATH-001--MATH-003 artifacts plus a 2024--2026 primary-source delta.

All three identified the same provenance defect independently:

\[
q_{\mathrm{ROUND027}}
=\partial_{\nu_+}U_{D_+}|_{\Gamma_+},
\qquad
q_{\mathrm{Issue\ #78}}
=\partial_{\nu_+}U_{D_-}|_{\Gamma_+}.
\]

The formal verifier dispositions are:

~~~text
ACCEPT = the trace-transfer identity and mixed-DN remainder
REPAIR = replace U_Dminus by U_Dplus in the q definition
REJECT = the issue's unsupported unconditional literal membership-to-collision arrow
FINAL_VERDICT = INPUT_INVALID
~~~

This rejects an input implication, not OPEN-18.2.

## Required attack matrix

| attack | finding | disposition |
|---|---|---|
| fixed \(k,d\) changed or re-chosen | all derivations use the authority-fixed \(k,d\); the spherical mixed mode works for every fixed \(k>0\) | pass |
| Herglotz substitution | no Herglotz incident field is used; historical Herglotz objects appear only in the no-go/prior map | pass |
| collision assumed before membership | \(q^+=\widetilde q\) is explicitly forbidden before \(f=0\); collision gives only the easy direction for the literal trace | pass |
| real/complex mismatch | \(E\), \(K\), and boundary spaces are complex; the hostile radial function only refutes a scalar mixed-boundary implication | pass |
| normal-orientation mismatch | \(\nu_\pm\) are obstacle normals, \(n_\Omega=-\nu_-\) and \(n_\Omega=\nu_+\); the DtN and both outer traces use \(\nu_+\) | pass |
| positive Gramian used as a linear separator | no Gramian supplies any conclusion | pass |
| forward optical sample substituted for \(-d\) | no optical-theorem sample is used; MATH-003's anti-incident sample remains open | pass |
| unknown residual constructs its own separator | no separator is constructed from \(f\), \(S_\Omega q\), or an orthogonal projection | pass |
| generic codimension count used as nonexistence | the shape-deformation lane is explicitly unproved and conditional | pass |
| finite-mode/numerical residual promoted to an exact wall | the hostile shell mode is analytic and exact; no numerical result is present | pass |
| regular-wall conclusion promoted to capacitary/touching geometry | every statement stays in the separated smooth-wall class | pass |
| strict-nested/\(m=2\) result promoted to terminal uniqueness | neither strict-nested nonexistence nor any terminal result is claimed | pass |
| countermodel missing coefficient-one/outgoing/connected-exterior gates | the mixed shell model has connected exteriors but lacks physical coefficient-one provenance and PRE-N2; it is prominently labeled route-only | pass |
| repackaged historical identity labeled new | \(S_\Omega q^+=f\) is attributed to ROUND027; only the \(q^+-\widetilde q\) DtN transfer is labeled new route-local content | pass |

## Adversarial reconstruction of the first failure

Assume the issue's literal membership:

\[
\widetilde q=T_+\phi,\qquad\phi\in E_k(\Omega).
\]

The strongest conclusion available without importing collision is

\[
h=U_{D_-}|_\Omega-\phi,\qquad
(\Delta+k^2)h=0,\qquad
h|_{\Gamma_-}=0,\qquad
\partial_{\nu_+}h|_{\Gamma_+}=0.
\]

There is no common open boundary patch carrying both zero Dirichlet and zero
Neumann data. Boundary Cauchy uniqueness is therefore unavailable. The exact
spherical-shell mode in CONSTRUCTION_OR_COUNTERMODEL.md shows that this
mixed problem can have a nonzero solution with nonzero outer Dirichlet trace.

The first unsupported implication is consequently

\[
h|_{\Gamma_-}=0,\quad
\partial_{\nu_+}h|_{\Gamma_+}=0
\Longrightarrow h=0.
\]

One sufficient way to establish it is to exclude \(k^2\) from the mixed DN
spectrum. A weaker possible route is a new fiberwise theorem excluding only
the particular physically induced remainder. Neither appears in Issue #78,
and the route-only model does not disprove the latter possibility.

## Attempts to rescue the issue

### Treat “for \(D_-\)” as a harmless prose label

Rejected. The issue has just defined \(U\) as the field for \(D_-\), while the
mandatory historical source explicitly writes \(U_{D_+}\). The two
derivatives differ by \(\Lambda_+^+f\) before collision. Replacing one by the
other changes the mathematical object.

### Use equality of traces at collision

Rejected as circular. Their equality follows from \(f=0\), which is the
conclusion the membership fork is meant to establish.

### Infer mixed nonresonance from PRE-N2

Rejected as an available inference. PRE-N2 concerns a two-dimensional
Dirichlet--Dirichlet eigenspace and states no mixed-spectrum conclusion.
Mixed Dirichlet--Neumann spectrum is a separate self-adjoint boundary-value
problem. The analytic spherical shell supplies exact nonzero mixed modes at
any prescribed \(k>0\), although that model is not PRE-N2 and therefore does
not prove logical independence between the two conditions.

### Replace the trace by an arbitrary density solving one wall equation

Rejected. At interior resonance, density cosets need not identify the unique
physical trace, and ROUND027 proves that inner kernel corrections cannot tune
the cross-wall residual.

### Continue on the repaired problem without changing authority

Rejected. The user makes Issue #78 complete authority. The issue itself lists
INPUT_INVALID as an allowed outcome. A silent \(D_-\to D_+\) correction would
violate both instructions.

## Historical-overlap gate

- G-001--G-004 are used as merged bridge facts, not re-proved.
- The ROUND009 phase/current and no-go results are not claimed new.
- ROUND024's W3 transfer, ROUND025's Herglotz feature, ROUND026's real
  radiation Gramian, and ROUND027's Schur kernel theorem are attributed.
- MATH-001's regular-wall phase result, MATH-002's Radon equivalence, and
  MATH-003's Hahn--Banach/anti-incident formulation are attributed.
- The new identity compares a trace that does not occur as the membership
  datum in ROUND027 with the historical trace. It is a response to the new
  issue wording, not a renamed historical detector.

## Byte and execution audit

- The base commit and exact author branch were checked before edits.
- Only the ten authorized research artifacts are created.
- No control, rounds, evidence, inbox, prior research, automation, tests, or
  scripts file is modified.
- No certificate directory is created because every new claim is analytic.
- No automation, timer, or Rethlas is used.
- No merge is performed.

## Final scope audit

~~~text
OPEN18_2_NONEXISTENCE = NOT PROVED
OPEN18_2_CONSTRUCTION = NOT PRODUCED
SYMMETRY_NEUTRAL_CLASS = UNCHANGED
UA_GLOBAL_001 = OPEN
TERMINAL_UNIQUENESS = FALSE
TERMINAL_COUNTEREXAMPLE = FALSE
INPUT_PACKET = INVALID BUT MINIMALLY REPAIRABLE
~~~
