from publication_support import *
tag=sys.argv[1]
paths=json.loads((R/f'{tag}_SELECTION.json').read_text(encoding='utf-8'))
ref,staged=publish(tag,paths)
print(json.dumps({'tag':tag,'commit':ref,'staged_files':len(staged)}),flush=True)
report=readback(tag,ref,staged)
print(json.dumps({'tag':tag,'remote_all_equal':report['all_equal'],'files':len(report['files'])}),flush=True)
