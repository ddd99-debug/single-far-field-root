# c009 publication validator: minimal adaptation

Prepared by /root/final_scope_audit, Device A, requested GPT-6 Astra / ultra.
This is preparation only. The validator has NOT been run against the current
index or HEAD, and no publication-integrity PASS is claimed.

The complete c008 validator was read before adaptation. The only changes are
the baseline commit, baseline count, current continuation name, and associated
c008/c009 diagnostic/help text. The exact diff is below. Reversing precisely
these substitutions reconstructs every byte of the old source. Python syntax
compilation succeeded in memory; it executed no validator code or Git command.
No __pycache__ was produced, and the frozen c008 source was not modified.

The supplied c009 baseline record was read and declares the specified commit,
actual_git_inventory=true, and 3336 rows. Its rolling exception list is exactly
the six existing root controller files. This is a schema/parameter consistency
check of existing records, not a new claim that the current Git index passes.

Unchanged safeguards include:

- Actual Git index or HEAD entries and cat-file blob contents; object hashes
  are recomputed. Untracked files, ignored files and intent-to-add placeholders
  cannot count as published; an alternate inherited index is stripped.
- Every old scientific file and mode remains fixed against the pinned baseline.
  Only the exact six root rolling files may change. Their six backup blobs must
  equal the original Git baseline bytes, and no baseline path may disappear.
- All additions must be under continuation_009; changes outside the relay and
  all .runtime paths in the selected Git tree are rejected.
- Root and current checksum manifests must have exactly the selected blob
  sets (each excluding only itself), and the root manifest includes the current
  continuation manifest. Their intended local bytes must equal selected blobs.
- Every current continuation blob must decode as UTF-8. Historical and current
  export inventories/bindings check actual published hashes/lengths; lossless
  cp936 derivatives have separately validated inverse transformations. Current
  EXPORT_INVENTORY is mandatory. Private provenance is not read by the validator.
- The executed validator must itself equal the selected Git blob. HEAD/index
  and local intended manifests must remain stable throughout a real run.

The immutable baseline count is 3330 (3336 minus six rolling files). The new
continuation/final relay file counts are intentionally not guessed here: root
will pass actual expected counts after export, report generation, freeze and
stage. No checksum, export inventory, final report, Git state or other file was
created or altered by this preparation.

Source SHA-256: `046f10d01368e3ed6e8f75a52d97ccd01f89a77239fd3f925f0ea62a5a1b4acd`; 27166 bytes.

Prepared SHA-256: `78100b2a7a04dcb73afa80315b78dcbc9e4b84d76ffe143e55df2e126dee39a0`; 27166 bytes.

Replacement counts: [["e480ce88094aca85bee883dffeac67926a3c9f4a", "39614c1f6d7876bd64e124bc6d82921fb5be4c7b", 1], ["2373", "3336", 2], ["continuation_008", "continuation_009", 2], ["c008", "c009", 5]].

```diff
--- continuation_008/runtime/validate_continuation.py
+++ continuation_009/runtime/validate_continuation.py
@@ -1,4 +1,4 @@
-"""Read-only c008 publication integrity check of actual Git blobs, not mathematics.
+"""Read-only c009 publication integrity check of actual Git blobs, not mathematics.
 
 Run after all intended files, including BOTH checksum manifests, are staged:
   python -B validate_continuation.py --tree index --expected-head <old HEAD>
@@ -6,8 +6,8 @@
   python -B validate_continuation.py --tree HEAD --expected-head <new HEAD>
 
 Only stdout is written. Untracked/ignored files never count as published.
-The root manifest excludes only itself; the c008 manifest excludes only
-itself. The root manifest DOES include c008/CHECKSUMS.sha256. This avoids
+The root manifest excludes only itself; the c009 manifest excludes only
+itself. The root manifest DOES include c009/CHECKSUMS.sha256. This avoids
 self-checksum cycles without exempting the validator or any output file.
 """
 
@@ -24,10 +24,10 @@
 import sys
 
 
-BASE_COMMIT = 'e480ce88094aca85bee883dffeac67926a3c9f4a'
-BASE_COUNT = 2373
+BASE_COMMIT = '39614c1f6d7876bd64e124bc6d82921fb5be4c7b'
+BASE_COUNT = 3336
 RELAY_PATH = 'research/SPRINT-10D-20260905/A01/independent_relay_001'
-CONTINUATION = 'continuation_008'
+CONTINUATION = 'continuation_009'
 ROLLING = frozenset({'.gitattributes', 'CHECKSUMS.sha256', 'PR_BODY.md',
                      'RESULT.md', 'RESUME.md', 'VERIFICATION_INDEX.md'})
 SHA256 = re.compile(r'[0-9a-f]{64}\Z')
@@ -363,7 +363,7 @@
     prefix = RELAY_PATH + '/'
     selected = {p[len(prefix):]: e for p, e in entries.items() if p.startswith(prefix)}
     baseline = {p[len(prefix):]: e for p, e in base_entries.items() if p.startswith(prefix)}
-    require(len(baseline) == BASE_COUNT, 'actual pinned Git baseline is not 2373 relay files')
+    require(len(baseline) == BASE_COUNT, 'actual pinned Git baseline is not 3336 relay files')
     require(not any('.runtime' in [s.casefold() for s in p.split('/')] for p in entries),
             'private .runtime content exists in the selected Git tree')
     for name, entry in {**baseline, **selected}.items():
@@ -374,7 +374,7 @@
     require(not (set(base_entries) - set(entries)), 'a previously published Git path was deleted')
     additions = set(entries) - set(base_entries)
     require(all(p.startswith(prefix + CONTINUATION + '/') for p in additions),
-            'every new Git path must be under continuation_008; no recovered-log exceptions')
+            'every new Git path must be under continuation_009; no recovered-log exceptions')
     for name, old in baseline.items():
         new = selected.get(name)
         require(new is not None, f'baseline file missing: {name}')
@@ -447,7 +447,7 @@
         require(len(published) == args.expected_public_files, 'public count differs from explicit expected count')
     if args.expected_continuation_files is not None:
         require(len(current) == args.expected_continuation_files,
-                'c008 count differs from explicit expected count')
+                'c009 count differs from explicit expected count')
 
     export_report = check_exports(published)
 
@@ -495,7 +495,7 @@
     parser.add_argument('--tree', required=True, choices=('index', 'HEAD'))
     parser.add_argument('--expected-head', help='optional full commit OID; pins the observed HEAD')
     parser.add_argument('--expected-public-files', type=int, help='optional exact total relay file count')
-    parser.add_argument('--expected-continuation-files', type=int, help='optional exact c008 file count')
+    parser.add_argument('--expected-continuation-files', type=int, help='optional exact c009 file count')
     args = parser.parse_args()
     try:
         for value in (args.expected_public_files, args.expected_continuation_files):
```
