from pathlib import Path
import json, hashlib, subprocess
from datetime import datetime, timezone

A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_154/activations/20261020T180002Z")
P=A/"publication/archive_nonmodel_002.py"
s=P.read_text(encoding="utf8")
key="    s=relative.as_posix();name=relative.name\n"
extra="""    # C154 exact new artifacts; no private transcript or reasoning export.
    if name in ('FREEZE.json','exact_checks.json','exact_checks.stdout.txt','geometry_probe.json',
                'FROZEN_MANIFEST.json','FROZEN_PACKET_BINDING.json','ACTUAL_PROMPT_BINDING.json',
                'NATIVE_RETURN_BINDING.json','NATIVE_VERIFICATION.json','WIRE_BODY_BINDING.json',
                'OWNED_PROCESS_FINISHED.json','NATIVE_PROCESS_STATE.json','REPRODUCTION.json'):
        return True
"""
assert key in s
s=s.replace(key,key+extra,1)
key="    # Preserve the preceding exact readback only in a later snapshot/commit.\n"
extra="""    for name in ('FINAL_BUILDER_CAPABILITY_GATE.json','FINAL_BUILDER_CAPABILITY_GATE_PROBE_EXIT.json',
                 'EXACT_BUILDER_BINDING.json','REVIEW_CAPABILITY_BINDING.json',
                 'ACTUAL_FINAL_NATIVE_CAPABILITY.json','ACTUAL_FINAL_NATIVE_CAPABILITY_PROBE_EXIT.json',
                 'ACTUAL_NATIVE_ARGV.json','native_cli_bridge.py'):
        p=RUN/'runtime/verifier_gate'/name
        if p.exists():add('native_capability/'+name,p)
    for name in ('BOOTSTRAP_FAILURES.json','INPUT_RESTORE_FAILURES.json','STACK_SAFE_SUMMARY.json',
                 'AUTHOR_FINAL_READBACK.json','NATIVE_REVIEW_LAUNCH_001.json',
                 'NONMODEL_CONTROL_FINAL_READBACK.json','FINAL_INPUT_AND_BINDING_AUDIT.json'):
        p=RUN/'runtime'/name
        if p.exists():add('runtime/'+name,p)
    for name in ('PUBLIC_MESSAGES.jsonl','ELICITATION_RESPONSES.jsonl'):
        p=RUN/'runtime/controller'/name
        if p.exists():add('controller/'+name,p)

"""
assert key in s
s=s.replace(key,extra+key,1)
P.write_text(s,encoding="utf8",newline="\n")

# This is a later read-only identity snapshot, not a replayed or invented doctor return.
def git(cwd,*args):
    return subprocess.run(["git",*args],cwd=cwd,capture_output=True,text=True,check=True).stdout.strip()
stack={}
for name,path in (("Rethlas","C:/Users/dell/src/Rethlas"),("Horizon","C:/Users/dell/src/Archon-Horizon")):
    changes=git(path,"status","--porcelain=v1")
    stack[name]={"path":path,"head":git(path,"rev-parse","HEAD"),
                 "branch":git(path,"branch","--show-current"),
                 "origin":git(path,"remote","get-url","origin"),
                 "dirty_line_count":len(changes.splitlines()) if changes else 0,
                 "dirty_listing_exported":False}
stack.update({
 "at":datetime.now(timezone.utc).isoformat(),
 "prior_same_activation_upstream_observation":{
  "Rethlas":"e7e48a6d30e7f0ddf0ed1909a594a1f0cfe2c2b7",
  "Horizon":"50989563c6577356cd6fd5c916270d8a031fc2fb",
  "source":"Earlier actual read-only tool observations; this summary is not a fabricated raw command log."
 },
 "horizon_doctor":{
  "actual_attempt_in_this_activation":True,
  "outcome":"PowerShell execution policy refused the installed launcher before its body ran.",
  "raw_output_saved_by_that_call":False,
  "retry_or_bypass":False,
  "Horizon_Lean_formalization":"NONE","Lean_version":"UNKNOWN","mathlib_revision":"UNKNOWN"
 },
 "native_verifier_endpoint":{
  "channel":"Unmodified installed native implementation in activation-owned process",
  "local_workspace":str(A/"native/verification"),
  "HTTP_service_reconfigured":False
 },
 "requested_model":"gpt-6-astra","requested_effort":"ultra","requested_service_tier":"priority",
 "provider_attestation":"UNKNOWN","shared_configuration_changed":False
})
# The upstream strings above are preserved observational metadata, not a claim of latest.
stack["latest_version_claim"]=False
(A/"runtime/STACK_SAFE_SUMMARY.json").write_text(json.dumps(stack,indent=2)+"\n",encoding="utf8")
out={"archive_helper_sha256":hashlib.sha256(P.read_bytes()).hexdigest(),"remote_writes":0,
     "stack_summary":stack}
print(json.dumps(out,indent=2))
