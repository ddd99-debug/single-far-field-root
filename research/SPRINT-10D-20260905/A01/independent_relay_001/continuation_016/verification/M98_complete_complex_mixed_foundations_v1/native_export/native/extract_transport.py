from pathlib import Path
import hashlib, json, subprocess, sys

root=Path(__file__).resolve().parent
prompt=(root/'prompt.md').read_text(encoding='utf-8-sig')
proof=prompt.split('. Proof:\n',1)[1]
transport=root/'transport'
transport.mkdir(exist_ok=False)
(transport/'PROOF.md').write_text(proof,encoding='utf-8',newline='\n')
for name,lang in [('decode_sources.py','python'),('SOURCE_BYTES.json','text'),('REPORT_VALUES.json','text')]:
    tail=proof.split('# Complete accompanying file: '+name+'\n',1)[1]
    value=tail.split('```'+lang+'\n',1)[1].split('\n```',1)[0]+'\n'
    (transport/name).write_text(value,encoding='utf-8',newline='\n')
command=[sys.executable,'-X','utf8','-B',str(transport/'decode_sources.py'),str(transport/'SOURCE_BYTES.json'),str(transport/'PROOF.md'),str(transport/'REPORT_VALUES.json'),str(root/'decoded')]
result=subprocess.run(command,capture_output=True,text=True,encoding='utf-8')
(transport/'decode.stdout.log').write_text(result.stdout,encoding='utf-8')
(transport/'decode.stderr.log').write_text(result.stderr,encoding='utf-8')
receipt={'prompt_sha256':hashlib.sha256((root/'prompt.md').read_bytes()).hexdigest(),'proof_start':'exact split after . Proof:\\n','command':command,'exit_code':result.returncode}
(transport/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
print(result.stdout)
print(result.stderr)
raise SystemExit(result.returncode)
