# Independent radial and topology audit

RH_MODE = AUDIT_RH. History visibility: submitted proof packet and independently retrieved primary sources only. Model policy: inherited gpt-6-astra / ultra. No author verdict, exploratory numerical evidence, other workspace, control state or branch was used.

## Scope and finding

The supplied RADIAL_FIRST_ORDER_OBSTRUCTION_V2.md was checked sequentially through R, R', S and scaling, followed by FAR_FIELD_TOPOLOGY_ADDENDUM.md. The 24 ordered records in `ordered_checks.json` contain the reconstructed inferences. No critical error or mathematical gap was found in this bounded subtask.

Theorem R and its arbitrary-unit-phase real-angular extension R' have the displayed signs and normalization. Annular resonances are allowed and finite because the radial Dirichlet energy identity forces l(l+1)<b². Outside those degrees the outgoing coefficients force 2πi(δ_d-γ²δ_-d), up to a finite harmonic sum, contradicting a smooth far field. No division by a real harmonic's nodal set is used. The nonzero base radial derivatives ensure the advertised base is nondegenerate, but the necessary real-phase condition suffices for the contradiction.

Theorem S follows from the parameter-dependent real analytic implicit-function theorem at the two simple zeros π and 2π, patched uniformly by compactness and local uniqueness. The resulting positive nested radial graphs bound smooth star-shaped balls with connected exteriors. The entire real standing wave itself supplies the zero-trace physical total field, with identically zero outgoing scattered part.

The topology addendum validly converts fixed-collar H¹ convergence into H½ traces, H−½ exterior Neumann traces and every fixed C^m far-field norm through the smooth fixed-sphere Green kernel. For Theorem C this deduction is conditional on the common outgoing derivative constructed in its main proof, which is audited separately by the parent. The fixed-domain operator argument also justifies the smoothly varying incident field. No exact equality at nonzero epsilon or continuation to epsilon=1 follows.

## Dependencies and primary evidence

Kirsch, Theorem 2.1 and its proof, were retrieved directly from https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf after the required arXiv-first search yielded no matching theorem. The returned phaseless and Neumann theorems were not used. The direct PDF has 596291 bytes and SHA256 `626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34`. Printed pp. 82–88 were read; pp. 83, 84, 86 and 87 were rendered and inspected visually. Exact theorem assumptions, source scope and the explicit downstream deductions are recorded in `reference_checks.json` and the ordered checks. The parent's independent DLMF audit covers the shared spherical-function conventions and asymptotic formulas.

The permitted Python lacked pypdfium2; that failed source-rendering script is preserved. Existing Poppler completed extraction and rendering through the same permitted interpreter. This is an operational fallback, not missing mathematical evidence. No installation, runtime replacement, paid API, branch edit or control-state modification occurred.

## Reproduction and limitations

Run `C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe -X utf8 check_kirsch_primary_poppler.py` from this directory. This retrieves the primary PDF, records its actual hash, extracts the relevant pages and renders the formulas with installed Poppler. Replaying overwrites only this audit subdirectory's source-access artifacts; preserve an immutable copy first if needed.

First unsupported implication within the audited scope: none. The full C inverse/certificate/convergence construction is outside this subtask and remains for parent adjudication. No original single-plane uniqueness or nonlinear equal-data result is claimed.

Terminal verdict for this bounded audit: PROVED
