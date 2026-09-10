from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, runpy

relay = Path(__file__).resolve().parent.parent
publisher = relay/'.runtime/c015_publisher_status_repair/github_continuation015.py'
assert hashlib.sha256(publisher.read_bytes()).hexdigest() == '88a33265ea60028a2a4b585fe2ec346add5ad44ff68e69e18f0f2fb3bb8a2b6e'
api_context = runpy.run_path(str(publisher))
issue = api_context['api']('issues/89')
comments = api_context['all_comments']()
pr = api_context['api']('pulls/91')
prior = json.loads((relay/'continuation_015/inputs/CURRENT_INPUT.json').read_bytes())
prior_comments = {x['id']:x for x in prior['comments']}
target = relay/'continuation_016/inputs'
target.mkdir(parents=True,exist_ok=True)
records = {'observed_utc':datetime.now(timezone.utc).isoformat(),'issue':issue,'comments':comments,'pr':pr}
for name,raw in [
    ('CURRENT_INPUT.json',(json.dumps(records,ensure_ascii=False,indent=2)+'\n').encode('utf-8')),
    ('ISSUE_BODY.md',issue['body'].encode('utf-8')),
    ('ORIGINAL_PROBLEM.md',(relay/'inputs/ORIGINAL_INPUT.md').read_bytes())
]:
    with (target/name).open('xb') as f:
        f.write(raw)
summary = {'observed_utc':records['observed_utc'],'body_unchanged_from_c015':issue['body']==prior['issue']['body'],
    'pr_head':pr['head']['sha'],'branch':pr['head']['ref'],'draft':pr['draft'],'merged':pr['merged'],
    'comments':[{'id':x['id'],'updated_at':x['updated_at'],'body_chars':len(x['body']),
        'unchanged_from_c015_entry':x['id'] in prior_comments and x['body']==prior_comments[x['id']]['body']} for x in comments]}
with (target/'CURRENT_INPUT_SCOPE.json').open('x',encoding='utf-8',newline='\n') as f:
    json.dump(summary,f,ensure_ascii=False,indent=2)
    f.write('\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))
print('\nLATEST COMPLETE ISSUE BODY\n'+issue['body'])
print('\nCOMPLETE ORIGINAL PROBLEM\n'+(target/'ORIGINAL_PROBLEM.md').read_text(encoding='utf-8-sig'))
for x in comments:
    if x['id'] != 5585525216 and (x['id'] not in prior_comments or x['body'] != prior_comments[x['id']]['body']):
        print('\nNEW OR CHANGED CONTROL SUPPLEMENT '+str(x['id'])+'\n'+x['body'])
