from pathlib import Path
import hashlib, json
A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_154/activations/20261020T180002Z")
P=A/"publication/archive_nonmodel_002.py"
s=P.read_text(encoding="utf8")
needle="    # C154 exact new artifacts; no private transcript or reasoning export.\n"
addition="""    if name in ('RESEARCH_FREEZE.json','EXECUTION_RECORD.json','MEMORY_SNAPSHOT.json',
                'AUTHOR_INPUT_NORMALIZATION.json','AUTHOR_FREEZE.json',
                'FINAL_ARTIFACT_BINDINGS.json','MATHEMATICAL_CHECKPOINT.json',
                'PROMPT_RESULT_MAP.json','FINAL_SCOPE.json'):
        return True
"""
assert needle in s
s=s.replace(needle,needle+addition,1)
needle="    # Preserve the preceding exact readback only in a later snapshot/commit.\n"
addition="""    for name in ('NATIVE_REVIEW_LAUNCH_002.json','VERIFIER_IMPORT_FAILURE_001.json',
                 'FINAL_NATIVE_STATE.json','NATIVE_CALL_FINAL_BINDING.json',
                 'AUTHOR_FINAL_READBACK.json','PRODUCER_SOURCES_BINDING.json'):
        p=RUN/'runtime'/name
        if p.exists():add('runtime/'+name,p)
    for name in ('native_review_stderr.txt','native_review_stderr_002.txt'):
        p=RUN/'runtime'/name
        if p.exists():add('execution_errors/'+name,p)
    for name in ('proof_steps.jsonl','failed_paths.jsonl','counterexamples.jsonl',
                 'branch_states.jsonl','big_decisions.jsonl','events.jsonl'):
        p=RUN/'native/generation/memory/c154'/name
        if p.exists():add('author_math_memory/'+name,p)

"""
assert needle in s
s=s.replace(needle,addition+needle,1)
P.write_text(s,encoding="utf8",newline="\n")
print(json.dumps({"helper_sha256":hashlib.sha256(P.read_bytes()).hexdigest(),"remote_mutations":0}))
