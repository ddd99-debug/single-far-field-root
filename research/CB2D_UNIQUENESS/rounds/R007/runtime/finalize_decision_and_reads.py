from publication import *
import re
expected_proof,expected_confluence=sys.argv[1:3]
assert re.fullmatch('[0-9a-f]{64}',expected_proof) and re.fullmatch('[0-9a-f]{64}',expected_confluence)
base=ROOT/'results/frozen/MAIN_005'
assert (R/'dispatches/MAIN_005/COMPLETION.json').is_file()
proof=base/'PERSONAL_DERIVATION_005.md';confluence=base/'CONFLUENCE_004.md'
assert hashlib.sha256(proof.read_bytes()).hexdigest()==expected_proof
assert hashlib.sha256(confluence.read_bytes()).hexdigest()==expected_confluence
assert not (D/'FINAL_MATHEMATICAL_DECISION.json').exists()
read=[]
for p in [proof,confluence,base/'RESULT_005.md']:
 read.append({'path':p.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,'scope':'Full exact final body read by outer coordinator; no new independent mathematical acceptance.'})
put(D/'COORDINATOR_READ_LEDGER_008.json',{'at_utc':now(),'reader':'outer coordinator','files':read,
 'earlier_MAIN005_read':'Working 27765-byte e2e0b3ae37e872db4c924f01670be4bddd9933bc19043c426d04c2efb42c880f was read in full with matching before/after hash; changed final version was fully reread.',
 'review_boundary':'MAIN005 source-jet hierarchy is author research, not reviewed by the earlier C005 first report.'})
put(D/'FINAL_MATHEMATICAL_DECISION.json',{'at_utc':now(),'decision':'BOUNDED_FREEZE_R007',
 'original_main_final_read':True,'original_main_final_path':proof.relative_to(ROOT).as_posix(),'original_main_final_sha256':expected_proof,
 'confluence_sha256':expected_confluence,'nonleading_challenge_read':True,
 'nonleading_challenge_sha256':'0ad4abe903fd236cb6172201598433efe2522f6a578894f1faa4606271582345',
 'actual_new_input':'Full original-source trace gives N=delta L1/K_src,1 for qualified q!=0 charts, including delta=0.',
 'tests_actually_performed':['complete source and opposite-sheet reflected columns','fold/cubic source evolution comparison','reflection side-of-domain test','finite and formal infinite source-jet closure diagnostic','local Poisson mass-preservation versus original global measure'],
 'mathematical_reasons':['One-sided source derivative is not a controlled holomorphic nearby-state evaluation.','Reflection elimination reproduces the existing root equation; global reflection is already invariant.','Adding source jets retains the next actual jet and no analytic-radius/uniqueness estimate.','Legal local continuation gives no global same-S original-mu source incompatibility.'],
 'not_a_universal_no_go':True,'new_author_jet_hierarchy_independently_reviewed':False,
 'M':'UNPROVED','N2':'UNPROVED','X2':'UNPROVED','CB2D':'UNPROVED','mixed_classes_excluded':0,
 'R005_C':'unchanged inherited scoped same-source/S/original-mu conditional positive mixed witness',
 'new_round_authorized':False,'control_actions_not_yet_claimed':True})
warnings=[]
for out in sorted((R/'dispatches').iterdir()):
 p=out/'stderr.log'
 if not p.is_file():continue
 raw=p.read_bytes();lines=[s for s in raw.decode('utf-8',errors='replace').splitlines() if 'failed to project durable rollout' in s]
 if lines:warnings.append({'stage':out.name,'stderr_sha256':hashlib.sha256(raw).hexdigest(),'matching_lines':len(lines),'first':lines[0],'last':lines[-1]})
put(D/'RUNTIME_WARNING_RECORD.json',{'at_utc':now(),'warning_class':'native thread-history projection warning','records':warnings,
 'root_cause':'UNKNOWN','no_database_or_shared_service_repair':True,
 'scope':'Preserve actual stderr; successful native completion and Goal status are determined by their separate actual receipts, not inferred from these warnings.'})
print(json.dumps({'decision':'BOUNDED_FREEZE_R007','read_objects':len(read),'warning_stages':len(warnings)}))
