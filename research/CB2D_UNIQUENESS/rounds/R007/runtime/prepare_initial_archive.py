from publication import *
files=['.gitattributes','TASK.md','MATH_START.md','SOURCES.json','MANIFEST.json','input/USER_REQUEST.md','input/USER_REQUEST_BINDING.json']
files += [p.relative_to(ROOT).as_posix() for p in (ROOT/'input/prompts').glob('*.md')]
files += [p.relative_to(ROOT).as_posix() for p in R.glob('*.py')]
files += ['runtime/'+s for s in ['INPUT_VERIFICATION.json','BRANCH_REQUEST.json','BRANCH_RETURN.json','RUN_CLOCK.json','CONTROL_REUSE.json','WATCHDOG_ARMED.json','GOAL_ACTIVATION_READBACK.json','ACTIVATION_BINDING.json','NATIVE_MEMORY_CONTINUITY.json','NATIVE_PREPARATION.json','PREPARATION_FIRST_FAILURE.json','ThreadGoalSetParams.json','ThreadGoalGetParams.json']]
for d in (R/'dispatches').iterdir():
 for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json']:
  if (d/name).exists():files.append((d/name).relative_to(ROOT).as_posix())
for sub in ['activation_goal_rpc','production_goal_rpc']:
 for name in ['RPC.jsonl','PROCESS.json','STOP.json']:
  if (R/sub/name).exists():files.append((R/sub/name).relative_to(ROOT).as_posix())
put(ROOT/'delivery/INITIAL_SCOPE.json',{'at_utc':now(),'status':'RESEARCH_ACTIVE_NOT_COMPLETE','original_main':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','original_goal':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','actual_goal_status':'active','model_contexts':'all four observed gpt-6-astra/ultra; not provider-weight attestation','health':'8092 refused connection; safe Horizon doctor stopped at verifier health; no services started','Rethlas_local':'887cc46427636bbdd235160a112f9a30ae81d040','Rethlas_upstream':'e7e48a6d30e7f0ddf0ed1909a594a1f0cfe2c2b7','Horizon_local':'c8885e05f1d0dff40f727ec45d5238b3c80b6336','Horizon_upstream':'50989563c6577356cd6fd5c916270d8a031fc2fb','installed_drift_preserved':True,'preexisting_recovery_deletion_preserved':'native/checker/results/review_read.py','R005_C':'original scoped AUDIT_FINDING_ONLY','M':'UNPROVED','N2':'UNPROVED','X2':'NOT_COVERED','CB2D':'UNPROVED'})
files.append('delivery/INITIAL_SCOPE.json');put(R/'INITIAL_SEAL_SELECTION.json',{'paths':[PREFIX+x for x in files if (ROOT/x).is_file()]})
print(json.dumps({'files':len(files)}))
