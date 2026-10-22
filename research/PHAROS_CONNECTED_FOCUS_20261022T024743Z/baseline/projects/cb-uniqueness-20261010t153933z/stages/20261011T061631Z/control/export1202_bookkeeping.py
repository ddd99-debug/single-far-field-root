from pathlib import Path
import shutil,json,hashlib
s=Path('stages/20261011T061631Z'); e=s/'control/publication_20261011T1202Z';e.mkdir(exist_ok=False)
files=[s/'math-main'/n for n in ['MAIN_19_ACTUAL_ANALYTIC_SEED_INPUT.md','MAIN_20_C054_WALL_LIMIT.md','MAIN_21_ACTUAL_GROUND_STATE_PROBE.md','MAIN_22_GLOBAL_GAUGE_RESIDUAL.md']]
files += [p for p in (s/'results/max/round11').iterdir() if p.is_file()]
files += [Path('worker_report/max/20261011T115121Z.md'),s/'control/N_ROUND12_TASK.md',s/'control/BEAT_20261011T115105Z.md',s/'control/X13_RELOCATION_MAIN_READBACK.json',s/'baseline/MAIN_READING_UPDATE_20261011T0819Z.md',s/'literature/analytic_boundary_1137/SHA256SUMS']
files += [s/'results/max2/round14'/n for n in ['SUPPLEMENT_AUDIT.md','FULL_CUTOFF_WORKING.md','COMPLETE_COSINE_ROW.md','READING_AND_SCOPE.md','COMPUTATION_RELOCATION.tsv']]
files += [p for p in (s/'delivery').iterdir() if p.is_file()]
manifest=[]
for src in files:
 dst=e/src;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst);dst.chmod(0o444)
 data=dst.read_bytes();manifest.append({'source':str(src),'export_relative':str(src),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'status':'ACTIVE_UNVERIFIED_SNAPSHOT' if '/max2/round14/' in str(src) else 'EXACT_LOCAL_COPY_STATUS_IN_BODY'})
(e/'MANIFEST.json').write_text(json.dumps({'frozen_utc':'2026-10-11T12:02Z','remote_status':'NOT_CLAIMED','files':manifest},indent=2)+'\n');(e/'MANIFEST.json').chmod(0o444)
(s/'control/PROGRESS_EXPORT_20261011T1202Z.md').write_text('Stable local export '+str(e)+'; '+str(len(manifest))+' individually byte/SHA-bound files. N11 natural final v2 and report are COMPLETE AUTHOR/UNVERIFIED; N12 currently owns one submission turn, no acceptance inferred. X14 copies are explicitly ACTIVE UNVERIFIED snapshots, not its natural final. MAIN19--22 are exposed UNVERIFIED main source audits/derivations. Published fact count still11. Primary standard-source PDFs remain locally in literature/analytic_boundary_1137 with original author URLs in MAIN19; acquisition is not full reading. Ops owns separate timestamped same-branch publication and every-path remote readback. No research pause or cutoff reset.\n')
print(len(manifest),'frozen files')
