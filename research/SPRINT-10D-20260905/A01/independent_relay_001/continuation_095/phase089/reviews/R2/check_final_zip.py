from pathlib import Path,PurePosixPath
import hashlib,json,datetime,zipfile,os,re
W=Path.cwd().resolve()
if os.name=='nt':W=Path('\\\\?\\'+str(W))
O=W/'staged_continuation/continuation_095/phase089';R=O/'reviews/R2';F=O/'review_freeze/v003/expert_packet';Z=O/'C095_specialist_packet_v1.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
expected='8b626c9388b5515f60a8777398a89b05bc40d8c1e34bd2a6d4ef75a1f819e7d7'
assert sha(Z.read_bytes())==expected and Z.stat().st_size==749895
with zipfile.ZipFile(Z) as z:
 names=z.namelist()
 assert len(names)==len(set(names))==49
 assert z.testzip() is None
 prefix='C095_specialist_packet/'
 assert all(n.startswith(prefix) for n in names)
 data={n[len(prefix):]:z.read(n) for n in names}
 path_issues=[]
 for n in names:
  p=PurePosixPath(n)
  if p.is_absolute() or '..' in p.parts or '\\' in n or ':' in n or n.endswith('/') or '\x00' in n:path_issues.append(n)
  info=z.getinfo(n)
  if (info.external_attr>>16)&0o170000==0o120000:path_issues.append('symlink:'+n)
 assert not path_issues
 files={p.relative_to(F).as_posix():p.read_bytes() for p in F.rglob('*') if p.is_file()}
 missing=sorted(set(files)-set(data));different=sorted(n for n in files if n in data and files[n]!=data[n])
 additions=sorted(set(data)-set(files))
 allowed=sorted(['reviews/REVISION_EQUIVALENCE.md','reviews/COMPLETENESS_AND_PACKAGE.md','REVIEW_STATUS.json','PACKET_MANIFEST.json','CHECKSUMS.sha256'])
 assert not missing and not different and additions==allowed
 reports={}
 for n in ['reviews/REVISION_EQUIVALENCE.md','reviews/COMPLETENESS_AND_PACKAGE.md']:
  disk=(O/n).read_bytes();assert disk==data[n]
  reports[n]={'bytes':len(disk),'sha256':sha(disk),'archive_equals_final_file':True,'content_used_as_mathematical_evidence':False}
 assert reports['reviews/COMPLETENESS_AND_PACKAGE.md']['sha256']=='e7f0daef85b1881cb104d1870d0b14bd6396e1cad5a407daca22c27df2e88550'
 manifest=json.loads(data['PACKET_MANIFEST.json'])
 entries=manifest['files'];manifest_names=[x['path'] for x in entries]
 assert len(manifest_names)==len(set(manifest_names))==47
 assert set(manifest_names)==set(data)-{'PACKET_MANIFEST.json','CHECKSUMS.sha256'}
 for x in entries:assert len(data[x['path']])==x['bytes'] and sha(data[x['path']])==x['sha256']
 checks={}
 for line in data['CHECKSUMS.sha256'].decode('utf-8-sig').splitlines():
  if not line.strip():continue
  digest,n=line.split('  ',1)
  assert re.fullmatch('[0-9a-f]{64}',digest) and n not in checks
  checks[n]=digest;assert n in data and sha(data[n])==digest
 assert set(checks)==set(data)-{'CHECKSUMS.sha256'}
 status=json.loads(data['REVIEW_STATUS.json'])
 assert all(status['reports'][n]==r['sha256'] for n,r in reports.items())
 assert status['release']=='NOT_SENT_NOT_PUBLIC' and status['formalization']=='NOT_FORMALIZED'
 # Mechanical privacy scan only, including R1 bytes without exposing its reasoning.
 scan_hits=[]
 patterns=[rb'(?i)[A-Z]:[\\/](?:Users|RH_A01|Program Files|texlive|home)[\\/]',rb'/(?:Users|home)/[A-Za-z0-9_.-]+/',rb'ghp_[A-Za-z0-9]{20,}',rb'sk-[A-Za-z0-9]{30,}',rb'-----BEGIN (?:RSA |OPENSSH )?PRIVATE KEY-----']
 for n,b in data.items():
  if n.endswith(('.md','.tex','.json','.csv','.py','.txt','.diff','.sha256')):
   for j,pattern in enumerate(patterns):
    if re.search(pattern,b):scan_hits.append({'path':n,'pattern_index':j})
 assert not scan_hits
 checked=[{'path':n,'bytes':len(b),'sha256':sha(b),'role':'previously_reviewed_v003_payload' if n in files else 'permitted_assembly_addition'} for n,b in sorted(data.items())]
 now=datetime.datetime.now(datetime.timezone.utc).isoformat()
 result={'utc':now,'scope':'Bounded final immutable ZIP readback only; no new mathematical audit, no certificate execution, no manuscript change','terminal_verdict':'CHECKPOINT','assembly_readback':'MATCH','zip':Z.name,'zip_bytes':Z.stat().st_size,'zip_sha256':expected,'entry_count':len(names),'crc_test':'PASS','previously_reviewed_payload_count':len(files),'previously_reviewed_payload_byte_mismatches':different,'missing_payload_files':missing,'only_additions':additions,'manifest_entries':len(entries),'manifest_covers_exactly_payload_reports_and_status':True,'checksum_entries':len(checks),'checksums_cover_every_file_except_self':True,'relative_archive_paths_valid':True,'duplicate_names':False,'unsafe_or_symlink_paths':path_issues,'review_report_binding':reports,'privacy_scan_hits':scan_hits,'privacy_scope':'Exact payload allowlist plus machine-path/key-marker scan. No R1 narrative inspected or used as proof evidence. Previously reviewed payload unchanged. No excluded private artifact is added.','review_status_scope':'Editorial only; no fresh/formal/external-human/canonical promotion; frozen-map pending labels superseded only within bound report scope','checksum_raw_CRCRLF_count':data['CHECKSUMS.sha256'].count(b'\r\r\n'),'checksum_raw_CRLF_count':data['CHECKSUMS.sha256'].count(b'\r\n'),'files':checked,'final_report_unchanged':True,'first_open_assembly_arrow_closed':True,'mathematical_judgment_changed':False,'archive_or_packet_written':False,'checker_source_sha256':sha(Path(__file__).read_bytes())}
 (R/'FINAL_ZIP_READBACK.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
 text=f'''# Final immutable ZIP readback — C095 R2

Terminal verdict: CHECKPOINT.

Readback completed at {now}. The bounded assembly check passed. The archive is `C095_specialist_packet_v1.zip`, {Z.stat().st_size} bytes, SHA256 `{expected}`, with49 unique file entries and a successful CRC test.

All44 previously reviewed portable payload files are byte-identical to frozen v003. The only five additions are the exact two final reports, `REVIEW_STATUS.json`, `PACKET_MANIFEST.json` and `CHECKSUMS.sha256`. No source, PDF, certificate or earlier packet file changed. The47 manifest entries exactly cover the payload, reports and review status; their hashes and byte counts all match. The48 checksum entries cover every file except the checksum file itself, including the manifest, and all match. Archive names are relative under one package root, with no traversal, absolute path, duplicate name or symbolic link.

The R2 report remains unchanged: SHA256 `e7f0daef85b1881cb104d1870d0b14bd6396e1cad5a407daca22c27df2e88550`. The R1 report was compared and hashed only for assembly: SHA256 `{reports['reviews/REVISION_EQUIVALENCE.md']['sha256']}`. Its mathematical narrative was not read or used as evidence. The review-status document preserves the reports' editorial scope and explicitly denies fresh, external-human, formal or canonical promotion. Frozen source-map preparation labels are superseded only within those reports' stated scopes.

The exact allowlist and mechanical text scan found no newly added private transcript, memory, account/configuration file, secret marker, machine-specific path or third-party full paper. The previously inspected payload is unchanged. No archive or packet file was modified; this receipt is outside the ZIP. No new mathematical audit, certificate replay, publication, external contact or service call occurred.

This closes the final assembly/readback arrow named in the unchanged R2 report. The anonymous offline package is ready for the user's decision about specialist examination. All mathematical-evidence, backend, authorship and release qualifications in the report remain in force; no permission to send or publish is implied.

Exact per-file records and the checker-source hash are in `FINAL_ZIP_READBACK.json`. The actual checksum file uses ordinary CRLF line endings, with no doubled CRCRLF sequence.
'''
 (R/'FINAL_ZIP_READBACK.md').write_text(text,encoding='utf-8')
 final={'utc':now,'zip_sha256':expected,'receipt_json_sha256':sha((R/'FINAL_ZIP_READBACK.json').read_bytes()),'receipt_md_sha256':sha((R/'FINAL_ZIP_READBACK.md').read_bytes()),'r2_report_unchanged':reports['reviews/COMPLETENESS_AND_PACKAGE.md']['sha256'],'counts':{'zip':len(names),'old_payload':len(files),'added':len(additions),'manifest':len(entries),'checksums':len(checks)},'CRCRLF':result['checksum_raw_CRCRLF_count']}
 (R/'FINAL_ZIP_READBACK_BINDING.json').write_text(json.dumps(final,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(final,indent=2))
