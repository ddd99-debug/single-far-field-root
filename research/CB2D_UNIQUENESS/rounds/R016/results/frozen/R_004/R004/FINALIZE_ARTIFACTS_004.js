'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const d=path.resolve('results/cb2d/CB2D-R001-20261016/R004'),sha=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
function must(ok,m){if(!ok)throw Error(m);}
function json(p){return JSON.parse(fs.readFileSync(p,'utf8').replace(/^\uFEFF/,''));}
let files=fs.readdirSync(d);for(let f of files.filter(f=>f.endsWith('.json')))json(path.join(d,f));
let first=sha(path.join(d,'FIRST_REPORT_004.md'));must(first==='f7c6a35c5b7f797e90de7d20639b106f0f3d3ea3174c867b451a4963243b64cf','first report changed');
let ex=json(path.join(d,'RATIONAL_EXEC_RETURN_004.json')),raw=JSON.parse(fs.readFileSync(path.join(d,'RATIONAL_CROSSCHECK_004.log'),'utf8'));
must(ex.exit_code===0,'replay exit');must(JSON.stringify(JSON.parse(ex.output))===JSON.stringify(raw),'raw output differs');must(raw.checks_passed===2031,'assertion count');
let input=json(path.join(d,'INPUT_HASH_CHECK_004.json'));for(let r of input.sources)must(sha(path.resolve(r.path))===r.sha256,'input changed '+r.path);
let old=json(path.join(d,'PRIOR_STAGE_PRESERVATION_004.json'));let n=0;for(let stage of old.prior_stages){must(sha(path.resolve(stage.manifest))===stage.manifest_sha256,'old manifest changed');for(let r of stage.entries){must(sha(path.resolve(r.path))===r.expected,'old file changed '+r.path);n++;}}
let state=json(path.join(d,'STATE_DELTA.json'));must(state.verdict==='CHECKPOINT'&&state.terminal_rebuild_count===0&&!state.round_closed,'scope');
must(!files.some(f=>/\.pdf$/i.test(f)||f==='CWMonkSIMA2008.txt'),'full paper publication');
let delivery={at_utc:new Date().toISOString(),verdict:'CHECKPOINT',checks:{all_json_parse:true,first_report_unchanged:true,actual_Node_exit:ex.exit_code,stdout_matches_saved_return:true,assertions_passed:raw.checks_passed,input_files_rechecked:input.sources.length,old_manifest_entries_rechecked:n,all_old_hashes_match:true,full_CW_paper_not_copied:true,round_not_closed:true,terminal_acceptance:false},mathematical_scope:'MAIN003 scoped family exclusion accepted; 009 proof-factor qualification retained; new special-case repair reviewer-authored; event residual absent'};
fs.writeFileSync(path.join(d,'DELIVERY_CHECK_004.json'),JSON.stringify(delivery,null,2)+'\n',{flag:'wx'});
files=fs.readdirSync(d).filter(f=>f!=='CHECKSUMS.sha256').sort();
fs.writeFileSync(path.join(d,'CHECKSUMS.sha256'),files.map(f=>sha(path.join(d,f))+'  '+f).join('\n')+'\n',{flag:'wx'});
let lines=fs.readFileSync(path.join(d,'CHECKSUMS.sha256'),'utf8').trim().split('\n');for(let l of lines){let m=l.match(/^([a-f0-9]{64})  (.+)$/);must(!!m&&sha(path.join(d,m[2]))===m[1],'new manifest mismatch');}
console.log(JSON.stringify({delivery,manifest_entries:lines.length,manifest_sha256:sha(path.join(d,'CHECKSUMS.sha256')),targeted_review_sha256:sha(path.join(d,'TARGETED_REVIEW_004.md')),result_sha256:sha(path.join(d,'RESULT.md'))},null,2));
