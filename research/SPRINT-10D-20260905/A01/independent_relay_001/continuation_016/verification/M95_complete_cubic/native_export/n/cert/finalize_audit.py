from pathlib import Path
import hashlib
import json

base = Path(__file__).resolve().parent
comparison = json.loads((base/'comparison_receipt.json').read_bytes())
supplement = json.loads((base/'supplemental_exact_checks.json').read_bytes())
historical = json.loads((base/'historical_linear_receipt.json').read_bytes())
items = [
    ('certify_blocks.py source bytes', '8671 bytes and required SHA256 verified before and after execution'),
    ('I constructor and real arithmetic', 'Exact rational inputs; all endpoint floor/ceiling operations inclusive'),
    ('Z division', 'Cartesian enclosure with strictly positive squared-modulus lower bound required'),
    ('sincos and bessel', 'All retained terms and factor-two complete tail bounds match their exact series'),
    ('root_interval and root designation', 'Opposite strict endpoint signs; intervals in first two relevant tangent branches; uniqueness and absence of prior roots checked'),
    ('q, delta, kappa, d, p, t definitions', 'All formulas and conjugation signs agree with submitted (Am)'),
    ('all d_j, 0<=j<=131', 'All 132 division denominators have strictly positive enclosed lower bounds'),
    ('parity LU', 'All degree indices and 506 pivots checked; exact norm majorization follows submultiplicativity'),
    ('finite inverse comparisons', 'Bounds strictly below 13, 523/125, 7/4, 1173/1000 verified with integers'),
    ('PROOF Lemma 1 positive Hankel formula', 'Coefficient ODE recurrence and all-degree descending term ratio checked analytically'),
    ('PROOF Lemmas 1-2 tail constants', 'Uniform q, delta, p, t bounds and both head/tail coupling directions fit 10^5 E128'),
    ('four certificate reproduction', 'Every parsed key, type, list and scalar value matches; fresh hashes also equal original full-file bindings'),
    ('historical supplied linear dependency', 'All shared arithmetic functions/classes and m=0 matrix agree; every shared certificate field except scope prose is identical'),
]
findings = {
    'run_id':'20260910T124101Z_41af890810ad', 'RH_MODE':'AUDIT_RH',
    'scope':'Independent finite block certificate and associated tail-constant audit; no global verdict',
    'configured_model':'gpt-6-astra', 'configured_reasoning_effort':'ultra',
    'effective_backend_identity':'UNVERIFIED',
    'verification_report': {'summary':'No critical error or gap detected within the bounded certificate audit; all four exact reproductions and historical comparison succeeded.',
                            'critical_errors':[], 'gaps':[]},
    'statement_checks':[{'location':loc,'status':'checked','finding':finding,'critical_errors':[],'gaps':[]} for loc,finding in items],
    'reference_checks':[{'location':'bounded certificate audit','status':'not_applicable',
                         'finding':'No external-paper theorem used as a black-box premise within this scope; local derivations audited.'}],
    'exact_leaf_values_compared':sum(x['leaf_values_compared'] for x in comparison['comparisons']),
    'all_four_parsed_certificates_identical':all(x['all_parsed_values_identical'] for x in comparison['comparisons']),
    'd_denominators_checked':len(supplement['d_nonzero_checks']),
    'pivots_checked':len(supplement['pivot_positivity_checks']),
    'historical_shared_field_differences':historical['shared_field_differences'],
    'first_unsupported_or_false_line_within_scope':None,
    'global_verification_verdict':None,
    'scope_limitations':['No adjudication of entire M95 proof','No decision of actual QTAIL or QTAIL4',
                         'No original obstacle inverse-problem alternative proved','No effective backend authentication or Lean claim'],
    'repair_hints':'',
    'events':[{'event':'wrapper_newline_recovery', 'detail':'Two initial extraction attempts rejected unmatched wrapper newline candidates before executable use; exact source and certificates accepted only by supplied hashes.'}],
    'artifacts':{'report':'REPORT.md','execution_and_comparison':'comparison_receipt.json',
                 'supplement':'supplemental_exact_checks.json','historical':'historical_linear_receipt.json'}
}
(base/'findings.json').write_text(json.dumps(findings,indent=2)+'\n',encoding='utf-8')
entries=[]
for path in sorted(base.rglob('*')):
    if path.is_file() and path.name!='CHECKSUMS.sha256':
        entries.append(hashlib.sha256(path.read_bytes()).hexdigest()+'  '+path.relative_to(base).as_posix())
(base/'CHECKSUMS.sha256').write_text('\n'.join(entries)+'\n',encoding='utf-8')
print(json.dumps({'artifact_count':len(entries), 'exact_leaves':findings['exact_leaf_values_compared'],
                  'critical_errors':0,'gaps':0,'global_verdict':None},indent=2))
