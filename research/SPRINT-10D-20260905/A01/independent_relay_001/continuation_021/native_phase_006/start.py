from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
put('NEXT_ACTION.md',r'''# Chosen next action, phase006

RH_MODE=RETHLAS_ONLY; same problem_id; Device A; Astra/ultra; effective backend identity UNVERIFIED. No original completion is claimed.

Proposed claim: for the ACTUAL analytic six-control shell family, every fixed R has a nonzero parameter interval on which each of the three actual outer-source incidences extends as a Helmholtz field to B_R. Prove an all-degree bound by an analytic angular norm for the exact pulled-back eigenspace and its normal densities, retaining the complete canonical W. Then test whether a smooth two-frame in A_t can satisfy the corresponding estimates for every R at ONE nonzero t, or whether a justified coupled repair is needed.

Physical obstacle addressed: the previous actual density bound only gave the radius of the source wall. A growing-radius bound for this exact family is positive information about its actual source tail, independent of finite cutoffs. It is not entire incidence unless one parameter works for all radii. M62 and phase005 P3 do not estimate this family. Phase003's finite jets and flat families do not estimate its nonzero-parameter sources either.

Method: use rotation-derivative analytic norms, a complemented strong Dirichlet inverse commuting with rotations, and the exact single-layer source moments. All signed eigenbasis-column terms remain inside their actual integrals. No freely prescribed residual is substituted. A failure of a sufficient norm estimate will be recorded as missing evidence, not failure of the physical family.
''')
put('RESEARCH_MAP.md',r'''# Bounded comparison, phase006

The corrected phase004 map and phase005 map remain immutable historical records. The four unconditional groups are unchanged by reference: ROUND013/C017 nested time reversal/multiplicity, ROUND027 full source reproduction, C008 M46/C016 affine obstruction, and C012 M70 singular kernel without a plane atom. No unrelated history is reopened.

ROUND005/C010 applies because phase005 P3 revisited analytic two-zero-wall constructions. The exact supplied manifest pins M62 and ROUND005 to commit e08bc68db9459223029c051b941d75ec139c69c1; these paths are provenance only. Matching assertions are distinguished from proof acceptance below.

| Exact propositions and assumptions | Relation, carrying proof and status | Actual use |
|---|---|---|
| C010 M62: U_epsilon=(x+iy)j1(r)/r+sum epsilon^n (x+iy)I1(n rho)cos(sqrt(1+n^2)z)/rho has two complete analytic radial zero walls, entire nonstationary Eulerian jets, zero outgoing extraction, and no global continuation of the selected local field for every small positive epsilon. Its exact compact coefficient radius is exp(-R). | The whole M62 statement and carrying sections 1--8 were read, including the integral/axis definitions, pole endpoints, positive blowup bound, zero outgoing Cauchy extraction and exclusion of an alternative split for this selected field. Its proof supports the stated countertest; the historical correct response is separately retained, not a premise. No full-shell eigenspace classification is asserted there. | It already refutes the broad inference from analytic local walls plus entire jets to global incidence. That broad conclusion must not be counted again for phase005 P3. |
| Phase005 S3/P3: actual analytic walls from [j1+epsilon y1]Psi+epsilon E with an exterior transverse pole; full real shell kernel exactly two; no nonzero eigenfield admits an entire incidence. | Same broad counter-inference, different proof and strengthened full-eigenspace exclusion; actual outgoing part is nonzero. The direct positive third-mode splitting and pole noncancellation for every A Re U+B Im U were read. Fresh phase005 resp3 is separate evidence. P3's stationary flat reparameterization is weaker than M62's nonstationary entire-jet feature. Neither carries the canonical nonzero plane-minus-dipole first field. | P3 has useful stronger scope against changing eigenfield on its particular pair, but does not classify the six-control family's A_t. No new closure of that family's global arrow is counted. |
| ROUND005 sections 3--6: the heat-Herglotz standing field has an exact globally defined entire/outgoing splitting and two complete analytic zero walls; section 11 distinguishes shell eigenspaces from the range of the ACTUAL outgoing shape derivative. | Standing-sheet formulas and convergence/IFT/far-field proofs were read; phase convention e^{-2i vartheta} is retained. The derivative lifting map's injection is distinct from its unproved surjectivity. Numerical resonance roots and spectral certificates were not needed and are not imported. This is constant-phase auxiliary incidence, unlike the complex-dipole canonical tangent. | The spectral-to-radiation gap was already explicit. Phase005's source moments specify the gap on a different actual family; they do not discover or close it. The standing sheet does not give the fixed plane endpoint. |
| Phase005 S/P canonical six-control family: exact nonlinear real shell and prescribed full W, conditional on that full W; actual q_j supplied by outer normal sources. | Strongest unexcluded current construction. F.md's complete reduction, conjugation, gauge H0=H2/H1=H3, factorial tail inverse and both pole-divisible real velocities were read, along with the complete core code. A fresh replay is made only in phase006; older files stay unchanged. | The next work estimates this actual family's all-degree source tail, not another analytic-wall counterexample. Complete global entire incidence at one nonzero t remains open. |

No general novelty claim or whole-history acceptance is made. Original coefficient-one plane, fixed k,d, and complete admissible obstacle class remain unchanged and UNRESOLVED.
''')
put('RESUME.md','Phase006 active. Exact comparison saved in RESEARCH_MAP.md. Next chosen claim and physical scope in NEXT_ACTION.md. Canonical F/core carrying derivation read; no old PASS used as a premise. Pursuing an all-mode growing-radius estimate for the actual analytic six-control source densities, then the one-nonzero-parameter entire/two-frame test. No new verifier submission yet. Original UNRESOLVED.\n')
# Exact copy, with only output writer repaired, runs inside the new phase.
old=p.parent/'phase_004'/'core.py'
src=old.read_bytes().decode('utf-8')
src=src.replace("(BASE/'core.json').write_text(json.dumps(report,indent=2),encoding='utf-8')","(BASE/'core.json').write_bytes(json.dumps(report,indent=2).encode('utf-8'))")
put('core.py',src)
put('copy.json',json.dumps({'source':'phase_004/core.py','source_sha256':hashlib.sha256(old.read_bytes()).hexdigest(),'change':'only writer to write_bytes; no arithmetic change','scope':'carrying canonical instance, not a new first-order theorem'},indent=2))
print('phase006 new files materialized')
