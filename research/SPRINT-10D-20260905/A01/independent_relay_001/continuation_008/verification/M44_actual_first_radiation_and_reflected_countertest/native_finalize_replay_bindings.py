from pathlib import Path
import hashlib, json

base=Path(__file__).resolve().parent
prompt=(base/'prompt.md').read_text(encoding='utf-8')
v3=base/'v3_replay'
raw=(v3/'actual_N_interval_evaluation_v3.py').read_bytes()
canonical=raw.decode('utf-8').rstrip('\r\n').replace('\n','\r\n')+'\r\n'
record={'replayed_sha256':hashlib.sha256(raw).hexdigest(),
        'supplied_CRLF_source_sha256':hashlib.sha256(canonical.encode('utf-8')).hexdigest(),
        'expected_source_sha256':'39d849b6bc9dbf63d9b90aba8cd09101b30dd82c15fd8d6c3ccad1093ba6e74b',
        'normalization':'Replay used LF and two terminal newlines; supplied binding uses CRLF and one terminal newline. Executable code is identical.'}
assert record['supplied_CRLF_source_sha256']==record['expected_source_sha256']
(v3/'actual_N_interval_evaluation_v3_submitted_bytes.py').write_bytes(canonical.encode('utf-8'))
(v3/'NEWLINE_BINDING.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')

# Extract only the supplied JSON computation artifact, not proof statements.
heading='# Complete accompanying file: actual_N_interval_evaluation_v3.json'
start=prompt.index('```text\n',prompt.index(heading))+len('```text\n')
end=prompt.index('\n```',start)
given=json.loads(prompt[start:end])
fresh=json.loads((v3/'actual_N_interval_evaluation_v3.json').read_text(encoding='utf-8'))
ignored=['timestamp_utc','script_sha256']
differences=[key for key in given if key not in ignored and given[key]!=fresh.get(key)]
comparison={'compared_keys':[k for k in given if k not in ignored],
            'excluded_metadata_keys':ignored,'differing_keys':differences,
            'all_mathematical_values_match':not differences,'row_count':len(fresh['rows'])}
(v3/'ARTIFACT_COMPARISON.json').write_text(json.dumps(comparison,indent=2)+'\n',encoding='utf-8')
assert not differences
print(json.dumps({'source_binding':record,'artifact_comparison':comparison},indent=2))
