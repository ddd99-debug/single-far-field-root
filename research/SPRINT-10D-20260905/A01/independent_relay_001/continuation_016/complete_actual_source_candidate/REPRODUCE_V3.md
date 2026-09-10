# M97 complete combined tail, repaired source, exact signed transform and multiplier candidate

AUTHOR_CANDIDATE_PENDING_COMPLETE_FRESH_VERIFICATION. This is one new complete
mathematical input. No prior PASS, wrong report's partial agreement, author
crosscheck or absence of a previous gap is an acceptance premise. Every
statement and every needed full proof in the prior002 packet is retained,
with the complete terminal signed-transform statements/proofs/METHOD and
root multiplier Sections1--7 now explicitly ADDED AS NEW AUTHOR CLAIMS.
The whole original target remains unresolved. No actual QTAIL, positive
signed-sum lower bound, nonzero Borel singularity or physical endpoint is
claimed. Fixed-I3 QTAIL4 is distinct and is not declared equivalent.

Normative source-byte recovery is the FIRST accompanying file
FULL_REPRODUCTION_BYTES_V3.json and its strict decode_reproduction_v3.py.
It contains all13 COMPLETE executable sources and3 documentary byte inputs.
Use a NEW isolated binary reproduction tree, retaining every LF/CRLF byte.
Current actual-source and signed-transform code/certificates are distinct,
fully supplied and explicitly mapped. No code fence or guessed newline
normalization may replace these physical bytes. The complete low-degree
radial head certificate, both original M02 outputs, transform/reduction
and root exact/decay raw outputs are included without JSON compaction.



# New exact cross-lane grounding and complete reproduction map

This new packet includes every complete old M97/002 mathematical dependency
and adds the actual terminal signed-transform proofs and root multiplier
Sections1--7 as NEW AUTHOR statements, not as old-PASS premises. Original
sources and failed M96/M96R submissions remain unchanged. The signed lane
actually terminated outer20750, root677892, exit0, from
2026-09-10T13:46:41.3539516Z to2026-09-10T14:20:42.2180827Z.

There are two separate live-source histories in this combined packet:
the actual-source 8670-byte certificate code and its 125460-byte original
raw output, and the signed-transform 8673-byte certificate code and its
own 125460-byte original raw output. The old actual-source code hashes and
outputs are not silently reassigned to the signed lane. All four copied
signed source modules differ byte-exactly from their archived actual-source
inputs by EXACTLY ONE occurrence of the lane-name string. Their complete
text diffs follow. ASTs match after only that name is restored. Every parsed
M02 value except source_sha256 agrees across these two current lanes, and
both complete actual raw certificates are supplied separately. The new
radial head report retains ALL128 exact interval rows, both radii and all
quotients, the root signs and source/module hashes; the analytical tail
nonvanishing is separately proved. It is not replaced by the new elementary
S3 argument, although both are available to this complete audit.

Important staged-name mapping: signed-transform's reference named
M02_COMPLETE_PROOF.md is the 23238-byte complete generic coupled proof,
SHA4ec547ece586acdea47deccafe3b60599b8668f4eb35208b5780f0ac1f9b2232,
supplied here as dependencies/GENERIC_COUPLED_COMPLETE_PROOF.md. It is NOT
the different 19886-byte older m0-only proof, which is ALSO supplied in full
as dependencies/M02_COMPLETE_PROOF.md with SHA03b9a01eaf1ee0f3d65c785cb70e3f734e37a461715c706847ff32fceeb262fd.
Signed ACTUAL_SOURCE_PROOF is the unchanged24593-byte current proof;
TAIL_PROOF is the unchanged23765-byte tail proof. Their full statement,
proof and used finite premises are all present. Unrelated higher paired
blocks in the generic historical source remain context, not new premises.

FULL_REPRODUCTION_BYTES_V3.json contains complete canonical base64 for all
13 executable sources and the three exact documentary input files needed
by root exact_check.py. Its strict decoder creates a NEW isolated root.
The actual-source and signed-transform modules inhabit different sibling
results/relay001 directories, with separate matching logs destinations.
Root checks inhabit root_multiplier/continuation_016/root_multiplier_crosscheck
with their three byte-exact adjacent documentary inputs. Never run a script
in its frozen original directory or reuse a destination with old outputs.
The old four-source bundle and decoder remain unchanged as complete legacy
appendices; V3 is the normative combined reproduction procedure. Do not run
both decoders onto the same root or assume plain code fences preserve EOL.

Run unchanged actual-source certify_blocks.py02, exact_checks() by import,
and algebra_checks.py as already specified by the full old packet. In the
separate signed directory run unchanged certify_blocks.py02,
radial_head_check.py, transform_checks.py and reduction_checks.py. These
scripts require only the complete bundled standard-library modules and the
existing interpreter. Compare the whole actual raw signed M02/head/transform/
reduction outputs and every parsed field; do not edit embedded source hashes.
Their root reproduction is already an actual separate computation, preserved
as signed/ROOT_EXACT_REPRODUCTION.json, not a fresh mathematics premise.

Run unchanged root exact_check.py and decay_check.py, capturing stdout.
Compare every mathematical value, script SHA and documentary source lengths/
hashes to their whole original raw outputs. The absolute source_bindings
path strings in exact_output necessarily name the new isolated location;
report those expected metadata differences explicitly instead of claiming
whole raw equality or editing the original output. Decay output has no such
path metadata. Its complete output belongs to the subsequent Section7 test;
the older exact_output no-sharp-type label remains its actual historical scope.

All large Decimal full-source diagnostics stay complete in the separate
native export and are NOT inlined into this fresh proof as a computational
premise. Their millions of bytes of rounded coefficients cannot justify the
infinite inequalities. This packet retains both full METHOD texts, including
the actual N180 sign failure, inherited stopping thresholds, and finite
N300/N500 comparisons. The complete all-degree transform/reindexing/overflow/
matched-amplitude proofs and exact finite certificates ARE fully supplied.
Do not use root-specialized numerical j1=0 routines at interior radii.

## Exact source adaptation diffs

```diff
--- actual_source/quadratic_base.py
+++ signed_transform/quadratic_base.py
@@ -212,7 +212,7 @@
     for n in ns:
         r=run(n); reports.append(r)
         print(json.dumps({k:r[k] for k in ['status','N_first','N_coupled','linear_e2','first_wall_mismatch','coupled_eliminated_residual_normalized','M13_selected']},indent=2),flush=True)
-    out=Path(__file__).resolve().parents[3]/'logs/relay001/continuation_016_actual_source/quadratic_diagnostics.json'
+    out=Path(__file__).resolve().parents[3]/'logs/relay001/continuation_016_signed_transform/quadratic_diagnostics.json'
     out.write_text(json.dumps(reports,indent=2)+'\n',encoding='utf-8')
     print(str(out),flush=True)
 

```

```diff
--- actual_source/matched_source.py
+++ signed_transform/matched_source.py
@@ -145,7 +145,7 @@
     prec=int(sys.argv[2]) if len(sys.argv)>2 else 400
     full='full' in sys.argv
     ans={'angular':exact_checks(),'actual':run(N,prec,full)}
-    dest=Path(__file__).resolve().parents[3]/f'logs/relay001/continuation_016_actual_source/matched_N{N}_P{prec}_{"full" if full else "top"}.json'
+    dest=Path(__file__).resolve().parents[3]/f'logs/relay001/continuation_016_signed_transform/matched_N{N}_P{prec}_{"full" if full else "top"}.json'
     if dest.exists(): raise FileExistsError(dest)
     dest.write_text(json.dumps(ans,indent=2)+'\n',encoding='utf-8')
     print(json.dumps(ans,indent=2),flush=True)

```

```diff
--- actual_source/certify_blocks.py
+++ signed_transform/certify_blocks.py
@@ -178,7 +178,7 @@
             'tail_exact_rational':[str(tail_bound.numerator),str(tail_bound.denominator)],
             'blocks':certificates,
             'scope':'Exact finite inequalities for M02, M13, M24 or M35; uniform infinite-tail argument is separate proof text. No nonlinear pair, original alternative, or verifier acceptance.'}
-    dest=Path(__file__).resolve().parents[3]/('logs/relay001/continuation_016_actual_source/block_'+mode+'_certificate.json')
+    dest=Path(__file__).resolve().parents[3]/('logs/relay001/continuation_016_signed_transform/block_'+mode+'_certificate.json')
     dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
     print(json.dumps({k:v for k,v in report.items() if k not in ('blocks','tail_exact_rational')},indent=2))
 

```

```diff
--- actual_source/algebra_checks.py
+++ signed_transform/algebra_checks.py
@@ -48,7 +48,7 @@
 out={'kind':'EXACT_RATIONAL_ALGEBRA_TEST','N':N,'checks':checks,
      'scope':'Independent polynomial complex product vs signed shifted kernel; arbitrary vectors, not an infinite-tail certificate.',
      'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
-dest=Path(__file__).resolve().parents[3]/'logs/relay001/continuation_016_actual_source/algebra_checks.json'
+dest=Path(__file__).resolve().parents[3]/'logs/relay001/continuation_016_signed_transform/algebra_checks.json'
 if dest.exists(): raise FileExistsError(dest)
 dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(out,indent=2))

```



The full mathematical fresh scope is saved alongside the private spec. The canonical HTTP body is a read-only assembled preview, not a submitted request or guessed Windows request-file hash. No verifier was invoked by preparation.
