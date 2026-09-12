from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
put('NEXT_ACTION.md',"""# Exact actual-source diagonal test

RH_MODE=RETHLAS_ONLY; same problem_id c018_original/C018_NATIVE_LEAD_001; Device A; configured Astra/ultra, unexposed backend UNVERIFIED. Original goal UNRESOLVED. Phase001--011 remain frozen.

Proposed claim: the ACTUAL canonical affine shell and full selected field have an all-order positive-azimuth limit after lambda=w/t and field normalization lambda^-1, for every sufficiently small fixed complex w. Its limiting radii are a+w Psi A_a and b+w Psi A_b+D2 w^2 Psi^2. This retains the whole complemented eigenfield, not its first jet. The complete signed source moments have exactly one w monomial in each azimuthal sector. An analytic entire-incidence continuation of the original family would force this limiting regular field to be globally entire.

Downstream test: use the actual limiting outer normal density, all Hankel terms and all polar orders to test whether its regular moments are superexponentially small. An actual non-entire conclusion would exclude analytic entire-incidence continuations of this physical family; an entire conclusion would be a necessary new bridge, still short of physical nonzero-parameter continuation and the exact plane endpoint. Neither conclusion follows from a finite coefficient or from the old characteristic inverse failure. Smooth coefficient choices require separate justification.

Why new: phase011 controls actual sources only for small tau at fixed radial bounds and refutes a whole-sphere arbitrary-load inverse. Its author first-jet test proves that higher Taylor orders survive this scaling. It did not construct or classify their exact resummation. The present test targets that actual infinite source, with no arbitrary replacement load.

Proof plan: obtain the full carrying canonical construction; prove convergence and covariance by the actual complemented operator; establish the analytic-parameter implication with its precise hypotheses; derive complete source-coefficient integrals; execute a signed-tail/continuation attack and retain its first unsupported implication if it fails. No claim of original success is contemplated without every original condition.
""")
put('RESUME.md',"""# Live phase012 research

Status: active. Exact original input and phase011 terminal records read; native memory initialized and branch phase012_diag active. No new verifier yet. NEXT_ACTION.md records the selected actual-source all-order scaling test. Full derivation and signed-tail test in progress. New outputs only here and append-only native memory. No support agent, service/configuration/Goal/Git/B action.

First open original physical arrow: a nonzero-parameter globally entire incident continuation for an actual distinct physical pair retaining the full canonical first field, with the fixed coefficient-one plane endpoint still downstream.
""")
