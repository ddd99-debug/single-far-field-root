"""Read/hash carrying bytes and create this new packet's bindings only."""
from pathlib import Path
from hashlib import sha256
import json
import difflib

here=Path(__file__).resolve().parent
relay=here.parents[3]
assert relay.name == 'independent_relay_001', relay

def record(path):
    data=path.read_bytes()
    return {'path':path.relative_to(relay).as_posix(),
            'bytes':len(data),'sha256':sha256(data).hexdigest()}

sources=[
 ('continuation_006/shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md','7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11'),
 ('continuation_006/shape_incidence_continuation/HIGHER_ORDER_ASYMPTOTIC_NOTE.md','ed4ba69fbf8310c9e72f148ab9d30196550d3129d6bf2283bbc4a6b2a863a2b3'),
 ('continuation_006/shape_incidence_continuation/certify_complex_dipole.py',None),
 ('continuation_006/shape_incidence_continuation/complex_dipole_certificate.json',None),
 ('continuation_006/shape_incidence_continuation/CERTIFICATE_REPLAY.certificate.json',None),
 ('continuation_006/second_order_independent_attack/SECOND_ORDER_RANGE_AUDIT.md','a91253e626e5fb8b5ba34dfc1d0ab2ccd9bf376bbb3e4fa9349f8c8c6053fd65'),
 ('continuation_006/actual_noncancellation_followup/TRIPLE_FACTORIAL_DECOMPOSITION.md','c31e8ec896c57355bd94135cb20a3cc98fff9a04a1123ab69ec6e7b1fb48a03f'),
 ('continuation_007/output_transfer_analysis/EXACT_OUTPUT_TRANSFER.md','9d2022e5e3688962eb9e3dcf0e21425f9fc813487ac9f51e31a09a086f1276b3'),
 ('continuation_007/completed_defect_asymptotic/COMPLETED_CHANNEL_REDUCTION.md','8402d28a8d1bb9892581d666d10016d5b555d1540eacbcb6763c5b974998ff6a'),
 ('continuation_008/actual_endpoint_attack/LOCALIZED_ACTUAL_OUTPUT_REPRESENTATION.md','4bf4780478a50e4849d2d49226e967e97bb612b8d06fd00b1af239dd28c4627f'),
 ('continuation_008/actual_endpoint_attack/final_contrast/FIRST_BORN_ACTUAL_REDUCTION.md','e4a4996bea7b595e845a96c51c01cba68f75a4adfc72a257c09ec5eb595d076c'),
 ('continuation_008/actual_bessel_symbol_attack/ACTUAL_BESSEL_SYMBOLS_v3.md','9a448911dc743c859db28158b2dd1c2f57b93148ec1c3ec35baa762aa7e40968'),
 ('continuation_008/actual_bessel_symbol_attack/FIRST_ENDPOINT_COEFFICIENTS.md','ce4f31d48f2f6ca4b404b54fb204a2ad8067e1b2fca11778c588275fe2178040'),
 ('continuation_008/ideal_cubic_sector/IDEAL_CUBIC_SECTOR_WATSON.md','be1fa516952e292cdf9c26a8a1a49e0bf3a07265301cdf46ccc74eb7dfed9999'),
 ('continuation_008/completed_transfer_interface/COMPLETED_SECTOR_TRANSFER.md','03f64624fdb010d978ff7b790f5295f232799cf065d7adac90ebe295fe33cafd'),
 ('continuation_008/completed_transfer_interface/DERIVATIVE_COROLLARY.md','47e891a71ae0a734e2d705e3a296d205a7a9bdf76046b38c5c8472be551144fb'),
]
bindings=[]
for name,expected in sources:
    item=record(relay/name)
    if expected: assert item['sha256']==expected,(name,item['sha256'],expected)
    bindings.append(item)

def new_text(path, text):
    assert not path.exists(),path
    path.write_bytes(text.encode('utf-8'))

history=here/'history'
history.mkdir(exist_ok=True)
angular=(here/'ANGULAR_SYMBOL_CLOSURE.md').read_text(encoding='utf-8')
start=angular.index('Here the double sum needs a little more detail')
end=angular.index('the ordinary standing symbol',start)
old=angular[:start]+('The 1/s! and the denominator count, or the real-line geometric estimate\n'
                   'with n sufficiently large, justify the same full sum. The result is\n')+angular[end:]
new_text(history/'ANGULAR_BEFORE_DOUBLE_SUM_DETAIL.md',old)
new_text(history/'ANGULAR_DOUBLE_SUM_DETAIL.diff',''.join(difflib.unified_diff(
    old.splitlines(True),angular.splitlines(True),fromfile='reconstructed pre-freeze angular draft',tofile='final angular lemma')))
actual=(here/'ACTUAL_COMPLETED_CONTRAST.md').read_text(encoding='utf-8')
start=actual.index('standing small-type remainder is handled without assigning it a')
end=actual.index('    S_s[K_R^0 H]',start)
old=actual[:start]+('standing small-type remainder times H is still exponential type with\n'
                  'that arbitrarily small linear constant; the exact pure kernel bound\n'
                  'or the coefficient projection estimate makes its S_s output negligible\n'
                  'after choosing delta small. It follows that\n\n')+actual[end:]
new_text(history/'ACTUAL_BEFORE_SMALL_TYPE_BOREL_DETAIL.md',old)
new_text(history/'ACTUAL_SMALL_TYPE_BOREL_DETAIL.diff',''.join(difflib.unified_diff(
    old.splitlines(True),actual.splitlines(True),fromfile='reconstructed pre-freeze actual draft',tofile='final actual proof')))
new_text(history/'PROVENANCE.md',
    '# Reconstructed pre-freeze refinements\n\n'
    'These two draft texts are reconstructed from the exact applied paragraph edits,\n'
    'not retrospectively labeled as previously hashed snapshots. The diffs preserve\n'
    'the initially shorter double-sum and small-type-remainder arguments. Only the\n'
    'final files in the parent directory are carrying proofs. No formula or target\n'
    'constant changed in these two refinements.\n')

new_text(here/'SOURCE_BINDING.json',json.dumps({
    'root':str(relay),'binding_kind':'original carrying file bytes; no verifier verdict premise',
    'sources':bindings},indent=2)+'\n')

names=['ACTUAL_COMPLETED_CONTRAST.md','ANGULAR_SYMBOL_CLOSURE.md','STATEMENT.md',
       'SOURCE_AND_SCOPE_RECORD.md','SOURCE_BINDING.json','exact_angular_checks.py',
       'exact_angular_checks.json','WORKING_ACTUAL_CONTRAST.md','freeze_packet.py']
entries=[record(here/name) for name in names]
entries += [record(path) for path in sorted(history.iterdir()) if path.is_file()]
new_text(here/'FREEZE_MANIFEST.json',json.dumps({
    'date':'2026-09-09','status':'author-frozen complete scoped candidate; native not run by this worker',
    'statement':'STATEMENT.md','main_proof':'ACTUAL_COMPLETED_CONTRAST.md',
    'complete_new_lemma':'ANGULAR_SYMBOL_CLOSURE.md','files':entries,
    'carrying_sources':bindings,'self_hash_excluded':True,
    'actual_test':{'command':'existing Python -B exact_angular_checks.py','exit_code':0,
                   'exact_checks':3981,'native_or_asymptotic_test':False}},indent=2)+'\n')
print(json.dumps({'main':record(here/'ACTUAL_COMPLETED_CONTRAST.md'),
                  'angular':record(here/'ANGULAR_SYMBOL_CLOSURE.md'),
                  'statement':record(here/'STATEMENT.md'),
                  'manifest':record(here/'FREEZE_MANIFEST.json')},indent=2))
