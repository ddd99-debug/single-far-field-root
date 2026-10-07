"""Root-reviewed minimal M83 whole-source export. No solver or network calls."""
from pathlib import Path
import argparse, hashlib, importlib.util, json, sys
sys.dont_write_bytecode = True
R = Path(__file__).resolve().parent.parent
sha = lambda b: hashlib.sha256(b).hexdigest()
core_path = R/'.runtime/c013_m82_prepare/lossless_export_core.py'
assert sha(core_path.read_bytes()) == 'c31159b9dbb319d10f6acf20f8d48d75f869fb6b81e91bc9056c498a9f6b8377'
spec0 = importlib.util.spec_from_file_location('m83_lossless_core', core_path)
C = importlib.util.module_from_spec(spec0); spec0.loader.exec_module(C)
AUTHOR = R/'.runtime/c013_quadratic_vertical_exploration'
DEST_REL = 'continuation_013/quadratic_direction_wall'
DEST = R/DEST_REL
CANDIDATE = 'M83_quadratic_vertical_waves_have_no_bounded_zero_wall'
SCOPE = '''Perform one complete fresh verification of the exact entire frozen M83 STATEMENT.md and all eight sections of PROOF.md, including T1, T2 and the explicit distinction from mere equatorial support. Read all complete accompanying files. No root, author, independent precheck, M81 or M82 verdict is a premise. The local independent attack is supplied as a complete reference argument, not an accepted verifier.

T1 concerns a globally real-analytic complex field on all R3, not only a holomorphic field on all C3, with (Delta+k^2)W=0, k>0 and a physical unit vector e. The directional identity is partial_e^3 W=0. Verify the real-phase reduction, the real-analytic identity principle, existence of a nonzero point inside any nonempty open Omega, and trapping a GLOBAL positive nodal component N inside Omega using its entire topological boundary. Omega need not be connected, smooth, regular, or have a simple spectrum. Verify u=0 on every point of boundary(N), boundedness of all needed derivatives, and the complete vertical positive-component argument. It is the maximal interval of positivity, not an arbitrary interval between boundary points, that forces A(s)<0 and v=-u_YY>0 on N. Check that v solves Helmholtz and is independent of Y.

Give special scrutiny to the rough-boundary steps: K_delta compactly contained in N; the positive-part chain rule; interior mollification and H1 convergence proving u in H_0^1(N) without a trace theorem. For fixed epsilon prove u_delta^2/(v+epsilon) has compact interior support and converges in H1 to the actual quotient test. All multiplier bounds may depend on epsilon, and no bound for u/v at the boundary is available or needed. Justify extending BOTH weak equations to those tests. Check every sign in the exact identity integral |grad u-u grad v/(v+epsilon)|^2 = k^2 integral epsilon u^2/(v+epsilon). Dominated convergence is on the right; Fatou on the nonnegative left must not require unjustified uniform integrability. Verify that the interior ratio is constant on N and that differentiating twice locally gives a contradiction with v=-u_YY>0. No smooth nodal-boundary Green formula, Hopf lemma, first-eigenvalue simplicity or boundary normal derivative is to be silently inserted.

For T2 verify entireness for arbitrary finite-order intrinsic distributions, the positive Fourier convention, factor (ik)^3, compact-sphere pushforward and its injectivity. Read the entire Gaussian Fourier-injectivity proof, justify distribution/interior integrals and the approximate-identity convergence in all needed seminorms, and verify smooth compact extensions from the sphere. Check BOTH directions of the multiplication equivalence and the local third derivative example with t^3 h=-6a delta(t). No hidden finite measure, point-atom or bounded tangential-order assumption beyond the actual finite order of an arbitrary compact-manifold distribution is permitted. Mere support on the equator is not enough.

The author packet has five manifest rows, relative to the directory containing the actual freeze_packet.py; it was frozen with actual tool a5033f exit 0. Read the actual freeze writer and preserve all original bytes. This program checks file integrity only; there is no numerical proof program to replay and no finite numerical calculation was performed for M83. Do not invent a numerical certificate, a failed run, a literature reading, or a formal Lean scope. Root proposed the nodal-component and regularized Picone argument; hemisphere_nodal_test independently elaborated it; c013_scope_reader independently attacked it before reading the author's packet. None is the native fresh verdict requested here.

The conclusion is exactly whole-boundary exclusion for degree at most two in one fixed direction, plus its exact annihilator corollary. It does not classify all saddle traces, treat higher polynomial degrees, exclude all equatorial distributions, or solve strict-cap LG. No entire or polynomial-directional extension of a physical exterior total field is supplied. The original fixed k,d coefficient-one incident-plane full-class obstacle problem remains unresolved. Return one full native verdict for every supplied assertion; identify any genuine error or gap explicitly without replacing the proof silently.'''

def build():
    manifest = C.verify_manifest(R, AUTHOR/'CHECKSUMS.sha256', AUTHOR)
    assert manifest['count'] == 5
    assert manifest['native_manifest_sha256'] == '84997bac5553df3b4d68560ab91fa2897b9e7088c737dd839d84220226ab96e2'
    originals = sorted(p for p in AUTHOR.rglob('*') if p.is_file())
    assert {p.relative_to(AUTHOR).as_posix() for p in originals} == {r['path'] for r in manifest['rows']} | {'CHECKSUMS.sha256'}
    assert sha((AUTHOR/'STATEMENT.md').read_bytes()) == '46f5a9be1db2a11bc3003a325cea2208a2ec5d4be046e84978a0475194203c85'
    assert sha((AUTHOR/'PROOF.md').read_bytes()) == 'afc2f83683c87ed8d62b5f82669bccd6ae455e2f0e186fbd159b020fe0486a07'
    writer = (AUTHOR/'freeze_packet.py').read_text(encoding='utf-8')
    assert 'BASE = Path(__file__).resolve().parent' in writer and 'path.relative_to(BASE).as_posix()' in writer
    attack = R/'.runtime/c013_scope_reader/m83_attack.md'
    assert sha(attack.read_bytes()) == '763260fe5f451a053e4fa6805c9fc0f7f81010072317cfbbbef62362e060462c'
    files = []
    for p in originals:
        name = 'AUTHOR_CHECKSUMS.sha256' if p.name == 'CHECKSUMS.sha256' else p.name
        row, _ = C.whole_record(R, p, DEST, name)
        files.append(row)
    row, _ = C.whole_record(R, attack, DEST, 'INDEPENDENT_PRECHECK.md'); files.append(row)
    payload = C.materialize(R, files, [])
    binding = {'destination_relative_to_relay': DEST_REL, 'candidate': CANDIDATE,
        'files': files, 'excerpts': [], 'author_manifest': manifest,
        'actual_writer_sha256': sha((AUTHOR/'freeze_packet.py').read_bytes()),
        'actual_author_freeze_tool': 'a5033f', 'actual_author_freeze_exit_code': 0,
        'root_complete_author_read_tool': '8593a1', 'root_complete_independent_precheck_read_tool': '7087b5',
        'mathematical_acceptance_claimed': False, 'original_goal_completed': False}
    payload['EXPORT_BINDING.json'] = C.encoded(binding)
    validator = R/'continuation_013/runtime/validate_continuation.py'
    assert sha(validator.read_bytes()) == 'e1d2e0e8cb36ed636bd62d85ff47e4296ac798405786aee4a68d8b6d633de5f1'
    vs = importlib.util.spec_from_file_location('m83_pure_validator', validator)
    V = importlib.util.module_from_spec(vs); sys.modules[vs.name] = V; vs.loader.exec_module(V)
    checked = V.check_exports({DEST_REL+'/'+n:b for n,b in payload.items()}, require_current=False)
    assert checked['complete_selected_binding_rows_checked'] == 7 and checked['selected_excerpt_rows_checked'] == 0
    payload['EXPORT_CHECKSUMS.sha256'] = C.checksum_bytes(payload)
    appendices = [p for p in originals if p.name not in ('STATEMENT.md','PROOF.md')] + [attack]
    request_spec = {'candidate': CANDIDATE,
        'author_source': C.relative(R, AUTHOR/'PROOF.md'), 'author_source_sha256': sha((AUTHOR/'PROOF.md').read_bytes()),
        'statement_source': C.relative(R, AUTHOR/'STATEMENT.md'), 'statement_source_sha256': sha((AUTHOR/'STATEMENT.md').read_bytes()),
        'append_complete_files': [{'path': C.relative(R,p), 'sha256': sha(p.read_bytes())} for p in appendices],
        'fresh_scope': SCOPE}
    assert len(appendices) == 5 and len(payload) == 9
    return payload, request_spec, checked

def main():
    pa = argparse.ArgumentParser(); g = pa.add_mutually_exclusive_group(required=True)
    g.add_argument('--check',action='store_true'); g.add_argument('--export',action='store_true'); args=pa.parse_args()
    payload, spec, checked = build()
    observation = {'public_files':len(payload), 'whole_files':7, 'full_appendices':5,
        'export_checksum_sha256':sha(payload['EXPORT_CHECKSUMS.sha256']),
        'spec_sha256':sha(C.encoded(spec)), 'pure_binding_check':checked,
        'native_or_solver_calls':0}
    if args.check:
        print(json.dumps({**observation, 'public_writes':0})); return
    specpath = R/'.runtime/c013_m83_spec.json'
    assert not DEST.exists() and not specpath.exists(), 'Preserve any existing or partial export/request'
    DEST.mkdir()
    for n,b in payload.items():
        target = C.safe(DEST,n)
        with target.open('xb') as f: f.write(b)
        assert target.read_bytes() == b
    with specpath.open('xb') as f: f.write(C.encoded(spec))
    assert build()[:2] == (payload,spec), 'Source drift: preserve all written files'
    C.verify_manifest(R, DEST/'EXPORT_CHECKSUMS.sha256', DEST)
    print(json.dumps({**observation, 'exported':True, 'destination':DEST_REL, 'spec_relative':C.relative(R,specpath)}))

if __name__ == '__main__': main()
