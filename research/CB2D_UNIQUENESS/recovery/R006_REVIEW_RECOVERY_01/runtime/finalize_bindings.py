from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
def put(name,obj):(R/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
outer=json.loads((R/'OUTER_CURRENT_TURN_ACTUAL_RETURN.json').read_text(encoding='utf-8'))
page=json.loads(outer['content'][0]['text']);turn=page['turns'][0]
u=next(i for i in turn['items'] if i['type']=='userMessage')
text=''.join(c.get('text','') for c in u['content']);b=(ROOT/'input/USER_REQUEST.md').read_bytes()
assert text.encode('utf-8')==b,'Saved request differs from actual visible interface text'
put('INPUT_INTERFACE_BYTE_CHECK.json',{'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'actual_outer_turn_id':turn['id'],'user_message_id':u['id'],'actual_user_text_sha256':hashlib.sha256(text.encode()).hexdigest(),'saved_request_sha256':hashlib.sha256(b).hexdigest(),'exact_equal':True,'terminal_newline_present_in_actual_return':text.endswith('\n')})
obs=json.loads((R/'main/PUBLIC_OBSERVATION.json').read_text(encoding='utf-8'))
c=obs['actual_model_contexts'][-1]
assert obs['thread_ids']==['01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'] and c['model']=='gpt-6-astra' and c['effort']=='ultra'
put('NATIVE_MAIN_ACTUAL_BINDING.json',{'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'RUN_ID':obs['thread_ids'][0],'native_execution_turn_id':c['turn_id'],'actual_turn_context':c,'recovery_ACTIVATION_ID':turn['id'],'historical_R006_clock_resumed':False,'new_main_created':False})
old=json.loads((ROOT/'control/OUTER_PUBLIC_GOAL_CALLS.json').read_text(encoding='utf-8'))
calls=[{'line':x['line'],'at_utc':x['timestamp'],'name':x['name'],'call_id':x['call_id'],'body':x['body']} for x in old['calls'] if x.get('contains_pause_request')]
put('OLD_PAUSE_REQUEST_CLASSIFICATION.json',{'pause_requests_observed':calls,'failed_pause_return_observed':False,'deadline_pause_request_observed':False,'cause_of_gap':'UNKNOWN','basis':'Covered public trace and fixed wrapper code; no claim about unrecorded requests.'})
print(json.dumps({'input_exact_equal':True,'native_turn':c['turn_id'],'actual_model':c['model'],'effort':c['effort'],'old_pause_request_times':[x['at_utc'] for x in calls]},ensure_ascii=True))
