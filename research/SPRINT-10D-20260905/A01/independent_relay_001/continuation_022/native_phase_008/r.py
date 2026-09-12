from pathlib import Path
import json, hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
if not (p/'RESUME0.md').exists(): (p/'RESUME0.md').write_bytes((p/'RESUME.md').read_bytes())
put('RESUME.md',r'''# Active phase008 resume, after first verdict

Same original native session and problem_id c018_original/C018_NATIVE_LEAD_001. RH_MODE=RETHLAS_ONLY; Device A; configured Astra/ultra lead and independent verifier, backend identity UNVERIFIED. Original goal UNRESOLVED. All phase001--007 and all earlier phase008 drafts/requests stay unchanged.

Accepted exact new scope: native req1/resp1 returned correct, no critical errors or gaps, for S1.md/P.md. For any actual coefficient-one-plane anchor, the complete same-data fiber has finitely many unbounded common-exterior regions, bounded by 2^M through its actual bounded complex nonzero cells. Every actual upper fiber is finite, including nonnested supersets. Uniformity over anchors forces any hypothetical infinite fiber to contain an infinite subfamily with one fixed pairwise filled hull. This does NOT identify all obstacles sharing one code.

Active fresh check: req2b.json bound to S2b.md/P2b.md was submitted to the actual native verifier, with the exact carrying S1 statement and full P proof reproduced. It proves, as a candidate pending this verdict, that an infinite same-plane fiber has a homogeneous subfamily whose normalized actual restrictions are compact in L2, every pair has total bounded common-exterior cavity volume >3pi^2/(32k^3), and its same fixed hull has disjoint positive-area openings of areas tending to zero, matching the actual exterior Cauchy data. Earlier S2/P2/req2 were unsubmitted drafts and are preserved. No response2 exists yet at this active checkpoint.

Executed downstream attacks: ATTACK.md retains the filled-difference identity, failed finite-anchor descent, source-bearing compact-limit test, and curved reflection defect. The compact limit has not been shown to solve Helmholtz without boundary sources. EDGE.md is a later author-only proof that any relative edge of one of the actual openings is a common zero-gradient boundary point for all members, with coincident exterior Taylor jets. EDGE is outside both submitted requests and is NOT a verified carrying premise. It does not assume all openings have edges or infer convergent boundary Taylor series.

Exactly one first open physical arrow for the chosen route: exclude or exactly realize the homogeneous actual same-plane class with one fixed pairwise filled hull, matching exterior Cauchy data, shrinking disjoint openings and macroscopic bounded common-exterior cavities. The present estimates do not decide that class. Even full-fiber finiteness would leave exclusion of a distinct pair.

The actual affine and exponential-gap canonical families from phase007 remain unexcluded. Their full specified first fields and proved source domains are preserved by reference. Phase008 has made no accepted use of their carrying F/core result and has not supplied or disproved their fixed-nonzero-parameter entire incidence. No whole-history comparison, initial judgment or B review was repeated.

The actual primary LZ author PDF, extraction and full relevant proof were read; its flat-reflection uniqueness theorem is not applied to curved walls. LY original PDF retrieval failed and its theorem was not used as an abstract premise; the needed phase-space inequality is proved directly. Native theorem search records, proofs, exact requests, first verdict and all failures are in phase008 and append-only native memory. No Goal, control, Git, B, service, settings, runtime, install, quota or publication operation occurred.

Next operational step: obtain and preserve the live req2b verdict, independently examine any errors/gaps, repair if needed, and then save the researched checkpoint with actual acceptance scope, dependency graph, net increment and checksums. A local correct verdict is not original completion.
''')
req=json.loads((p/'req1.json').read_text(encoding='utf-8'))
resp=json.loads((p/'resp1.json').read_text(encoding='utf-8'))
parts=[resp['structuredContent']]+[json.loads(c['text']) for c in resp.get('content',[]) if c.get('type')=='text']
assert all(q['statement']==req['statement'] for q in parts)
assert all(q['verdict']=='correct' and not q['verification_report']['critical_errors'] and not q['verification_report']['gaps'] for q in parts)
assert req['statement'].encode()==(p/'S1.md').read_bytes()
assert req['proof'].encode()==(p/'P.md').read_bytes()
put('ACCEPT1.md',r'''# Actual author acceptance after independent check

req1.json was submitted through the actual native verify_proof_service. resp1.json preserves its complete exact tool result, including text and structured representations. Both statements match S1.md and the request byte-for-byte after UTF-8 encoding, both verdicts are correct, and both reports have zero critical errors and gaps. The request proof matches P.md exactly. sv1.py is the deterministic exact-response materializer.

The lead accepts only S1 parts (1)--(4): actual finite outer-region coding, finite upper fibers, and the uniform-menu homogeneous-family reduction. The proof includes all carrying mathematics; no old PASS was a premise. The verifier explicitly notes that the common field on the selected E is one of that subfamily's physical fields, not an unproved extension of the initial anchor field outside its domain.

This does not prove full-fiber finiteness, original uniqueness, or an exact counterpair. The second physical cavity/opening claim is being freshly checked with full proof. ATTACK and EDGE remain outside this verdict. Original Goal UNRESOLVED.
''')
put('bind1.json',json.dumps({'req1_sha256':hashlib.sha256((p/'req1.json').read_bytes()).hexdigest(),'resp1_sha256':hashlib.sha256((p/'resp1.json').read_bytes()).hexdigest(),'representations':len(parts),'exact_statement_and_proof_bindings':True,'verdict':'correct','critical_errors':0,'gaps':0},indent=2)+'\n')
print('Updated active RESUME; previous version retained; exact first verdict bound.')
