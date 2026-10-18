from publication import *
verification=json.loads((R/'INPUT_VERIFICATION.json').read_text(encoding='utf-8'))
inputs=[]
for row in verification['files']:
 p=ROOT/row['path'];raw=p.read_bytes()
 assert len(raw)==row['bytes'] and hashlib.sha256(raw).hexdigest()==row['sha256']
 inputs.append(row['path'])
inventory=json.loads((ROOT/'PROOF_INVENTORY.json').read_text(encoding='utf-8'))
checked=[]
def check(row):
 p=ROOT/row['path'];raw=p.read_bytes()
 assert len(raw)==row['bytes'] and hashlib.sha256(raw).hexdigest()==row['sha256'],row
 checked.append({'path':row['path'],'sha256':row['sha256']})
for row in inventory['objects']:
 check(row)
 if row.get('review'):check(row['review'])
for row in inventory['reports_and_confluences']:check(row)
assert inventory['whole_M_N2_reviews']==inventory['whole_problem_verifier_submissions']==0
assert json.loads((R/'FINAL_GOAL_TOOL_RETURN.json').read_text(encoding='utf-8'))['goal']['status']=='paused'
assert json.loads((R/'DISPATCH_GATE.json').read_text(encoding='utf-8'))['status']=='CLOSED'
assert json.loads((R/'POST_CLOSE_PROCESS_OBSERVATION_002.json').read_text(encoding='utf-8'))['no_remaining_R007_command_matches']
report=(ROOT/'REPORT.md').read_text(encoding='utf-8')
assert all('{'+token+'}' not in report for token in ['main','goal','activation','t0','end','paused','last'])
assert '180.38' in report and '20' in report
state=json.loads((D/'TERMINAL_STATUS.json').read_text(encoding='utf-8'))
assert all(state[x]=='UNPROVED' for x in ['M','N2','X2','CB2D'])
put(D/'FINAL_ARTIFACT_VALIDATION.json',{'at_utc':now(),'fixed_inputs_unchanged':inputs,
 'exact_proof_and_review_objects_checked':checked,'proof_inventory_primary_count':len(inventory['objects']),
 'no_whole_branch_or_whole_problem_acceptance':True,'actual_goal_paused':True,'gate_closed':True,
 'post_close_observation_resolved_with_first_record_retained':True,'terminal_status_consistent':True})
print(json.dumps({'fixed_inputs':len(inputs),'proof_review_links':len(checked),'primary_objects':len(inventory['objects']),'all_passed':True}))
