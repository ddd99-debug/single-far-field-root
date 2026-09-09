"""Preserve pre-collar wording, add its explicit consequence, and bind a freeze.

No source, native, Git, subprocess, or network operations are performed.
"""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
import difflib

out = Path(__file__).resolve().parent
assert not (out / 'FREEZE_MANIFEST.json').exists()
proof = out / 'PROOF.md'
old = proof.read_bytes()
history = out / 'binding_history' / 'PROOF_before_fixed_neighborhood.md'
assert not history.exists()
history.write_bytes(old)
before = old.decode('utf-8')
anchor = 'The actual scattering step deserves an explicit distinction.'
assert before.count(anchor) == 1
addition = '''In fact there is a fixed neighborhood of the entire closed shell,
not only separate collars. Choose

    eta=min(a/8,(b-a)/8,1/8),
    O={x:a-2 eta<|x|<b+2 eta}.

Its closure is a compact subset of X. By the joint smoothness just
proved, U(t,x)=I(t,x)+S(t,x) is jointly smooth and solves the Helmholtz
equation on this one O, with U(0)=U0. Shrink the single parameter
interval once more so that both ||H_R(t)||_(C^0)<eta. Then every
closed moving shell {a+H_a(t,theta)<=r<=b+H_b(t,theta)} lies inside
O, while both complete boundary traces of U remain flat in all fixed
parameter and angular derivatives. This verifies the fixed-real-
neighborhood hypothesis of a shell-only spectral repair, if that
separate theorem is applied. It proves no extension property for any
subsequently repaired field.

'''
after = before.replace(anchor, addition + anchor)
proof.write_bytes(after.encode('utf-8'))
(out / 'FIXED_NEIGHBORHOOD_DIFF.txt').write_text(''.join(difflib.unified_diff(
    before.splitlines(True), after.splitlines(True),
    fromfile='binding_history/PROOF_before_fixed_neighborhood.md',
    tofile='PROOF.md')), encoding='utf-8')

(out / 'RESULT.md').write_text('''# Canonical Borel applicability packet

The complete explicit M48 induction defines one prefix-preserving
infinite formal sequence. Every outgoing coefficient is an actual field
on the same X={r>a/2}; the M47 first and second graph jets and exact v2
are retained. Applying the attached complete general Borel proof gives
one smooth auxiliary-incidence family, pointwise distribution-Herglotz,
whose actual full far-field contrast is flat in every fixed parameter
and observation-angle norm.

PROOF Section 4 gives the fixed full-shell neighborhood explicitly:
eta=min(a/8,(b-a)/8,1/8), O={a-2eta<r<b+2eta}, closure(O) compact in X.
The one U=I+S is jointly smooth Helmholtz there, U(0)=U0, and after
one common interval reduction it contains every closed moving shell.
This is the precise input needed by a separate local spectral repair;
no global continuation of a repaired field is asserted here.

This packet uses the frozen observation of the complete Borel theorem,
not a terminal-generation claim or a previous verifier verdict. It has
not been submitted by this author. Flatness is not exact equality at
nonzero parameters. The incidence is not the original fixed plane wave.
The original uniqueness Goal remains open.
''', encoding='utf-8')
(out / 'RESUME.md').write_text('''# Resume boundary

Completed: complete canonical applicability proof, explicit coherent
recursion, common actual outgoing domain, exact old seed preservation,
fixed full-shell neighborhood, primary direct-problem applicability,
and source-byte checks. No new numerical replay or native request.

Use STATEMENT.md and PROOF.md with every complete appendix listed in
MINIMUM_SUBMISSION.md. The native Borel observation remains immutable.
If a later native mathematical version differs, compare all bytes and
proof changes before replacing that dependency. Root owns any combined
fresh submission and its final outcome. Keep this local result separate
from exact same-far-field and the original coefficient-one problem.
''', encoding='utf-8')
(out / 'STATE_DELTA.json').write_text(json.dumps({
    'created_at_utc': datetime.now(timezone.utc).isoformat(),
    'scope':'Canonical application of observed complete Borel theorem',
    'coherence':'Explicit recursion in n, never separate arbitrary finite-N choices',
    'new_claim':'One smooth actual auxiliary family with all-order far-field flatness',
    'fixed_neighborhood':'eta=min(a/8,(b-a)/8,1/8), O={a-2eta<r<b+2eta}, closure(O) compact in X={r>a/2}',
    'preserved_proof_before_clarification_sha256':sha256(old).hexdigest(),
    'source_binding_checks':37,
    'source_binding_checks_pass':True,
    'historical_checker_failure':'One inclusion assertion sought the separate M47 statement inside proof.md; corrected to its complete accompanying statement, v1 checker and result preserved.',
    'new_numerical_replay':'NOT_RUN', 'new_native_request':'NOT_RUN',
    'mathematical_goal_completed':False,
    'effective_backend':'UNVERIFIED',
}, indent=2)+'\n', encoding='utf-8')

binding=json.loads((out/'SOURCE_BINDING.json').read_text(encoding='utf-8'))
assert binding['all_binding_checks_pass'] and len(binding['checks'])==37
for rel, entry in binding['sources'].items():
    # Historical current-native comparison is not an immutable source condition.
    if rel=='.runtime/generation/results/relay001/continuation_009_third_pass/BOREL_FLAT_FAMILY.md':
        continue
    source=out.parent.parent/rel
    assert sha256(source.read_bytes()).hexdigest()==entry['sha256'], rel
files={}
for p in sorted(out.rglob('*')):
    if p.is_file():
        assert p.name!='FREEZE_MANIFEST.json'
        data=p.read_bytes()
        data.decode('utf-8-sig')
        files[p.relative_to(out).as_posix()]={'bytes':len(data),'sha256':sha256(data).hexdigest()}
manifest={'created_at_utc':datetime.now(timezone.utc).isoformat(),
          'status':'Complete scoped candidate frozen; no author native submission',
          'manifest_excludes_itself':True,'file_count':len(files),'files':files}
(out/'FREEZE_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'file_count':len(files),'sha256':{
    p:sha256((out/p).read_bytes()).hexdigest()
    for p in ['STATEMENT.md','PROOF.md','SOURCE_BINDING.json','FREEZE_MANIFEST.json']
}},indent=2))
