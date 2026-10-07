// Operational byte/process readback only. No mathematical computation or replay.
// Run once from the generation workspace; all writes are exclusive and T010-local.
const fs=require('fs'), path=require('path'), crypto=require('crypto');
const root=process.cwd(), rel='results/c018_topology/T010', stage=path.resolve(root,rel);
const stamp=new Date().toISOString();
function inside(p){const x=path.resolve(root,p);if(x!==root&&!x.startsWith(root+path.sep))throw Error('Outside workspace: '+p);return x;}
const read=p=>fs.readFileSync(inside(p));
const json=p=>JSON.parse(read(p).toString('utf8').replace(/^\uFEFF/,''));
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const hash=p=>sha(read(p));
function write(p,v){const x=inside(p);if(!x.startsWith(stage+path.sep))throw Error('Write outside current stage');fs.writeFileSync(x,JSON.stringify(v,null,2)+'\n',{flag:'wx'});}
function walk(p){const x=inside(p);if(!fs.existsSync(x))return [];return fs.readdirSync(x,{withFileTypes:true}).flatMap(e=>{const q=path.join(p,e.name);if(e.isSymbolicLink())throw Error('Unexpected symbolic link: '+q);return e.isDirectory()?walk(q):[q.replace(/\\/g,'/')];});}
const mismatch=[];
function checkEntries(entries,key){for(const e of entries){const p=e[key];try{const b=read(p);if(b.length!==e.bytes||sha(b)!==e.sha256.toLowerCase())mismatch.push({path:p,reason:'byte binding mismatch',expected:e.sha256,actual:sha(b),bytes:b.length});}catch(err){mismatch.push({path:p,reason:String(err)});}}return entries.length;}
const protectedOld=json(rel+'/execution_evidence/PROTECTED_INITIAL.json');
const manifest=json('INPUT_MANIFEST_C105.json');
const supplement=json('INPUT_MANIFEST_C105_SUPPLEMENT_001.json');
const sources=json(rel+'/packet03/SOURCE_BINDING.json');
const counts={protected_old:checkEntries(protectedOld.entries,'path'),original_manifest:checkEntries(manifest.entries,'staged_path'),supplement:checkEntries(supplement.entries,'staged_path'),packet03_sources:checkEntries(sources.sources,'path')};
const checksumCounts={};
for(const dir of ['packet01','packet02','packet03','reviews/R1','reviews/R2']){
 const f=rel+'/'+dir+'/CHECKSUMS.sha256';let count=0;
 for(const line of read(f).toString('utf8').split(/\r?\n/)){if(!line.trim()||line.startsWith('#'))continue;const m=line.match(/^([a-fA-F0-9]{64})\s+\*?(.+)$/);if(!m)throw Error('Invalid checksum line: '+f);const p=rel+'/'+dir+'/'+m[2];if(hash(p)!==m[1].toLowerCase())mismatch.push({path:p,reason:'frozen checksum mismatch'});count++;}
 checksumCounts[dir]=count;
}
const state=json(rel+'/STATE_DELTA.json');
const accepted={statement:rel+'/packet03/STATEMENT.md',proof:rel+'/packet03/PROOF.md',dependencies:rel+'/packet03/DEPENDENCIES.md',service_proof:rel+'/verification01/PROOF_WITH_DEPENDENCIES.md',actual_arguments:rel+'/verification01/ACTUAL_ARGUMENTS.json',actual_return:rel+'/verification01/ACTUAL_RETURN.json',R1:rel+'/reviews/R1/REPORT.md',R2:rel+'/reviews/R2/REPORT.md'};
for(const [k,p]of Object.entries(accepted))if(hash(p)!==state.hashes[k])mismatch.push({path:p,reason:'final selected binding mismatch'});
if(hash(rel+'/PRECISE_BRANCH_STATEMENT.md')!==state.hashes.statement)mismatch.push({path:'PRECISE_BRANCH_STATEMENT.md',reason:'alias mismatch'});
if(hash(rel+'/COMPLETE_PROOF.md')!==state.hashes.proof)mismatch.push({path:'COMPLETE_PROOF.md',reason:'alias mismatch'});
const args=json(accepted.actual_arguments), ret=json(accepted.actual_return), sc=ret.structuredContent;
if(args.statement!==read(accepted.statement).toString('utf8')||args.proof!==read(accepted.service_proof).toString('utf8'))mismatch.push({reason:'actual arguments differ from selected text'});
if(sc.statement!==args.statement||sc.verdict!=='correct'||sc.verification_report.critical_errors.length||sc.verification_report.gaps.length||ret.isError)mismatch.push({reason:'actual returned evidence differs from recorded scope/verdict'});
if(!args.statement.includes('H1 space on a TRUNCATED exterior, with the exact outer outgoing DtN condition'))mismatch.push({reason:'truncated-domain qualifier missing'});
const closures=json(rel+'/execution_evidence/REVIEW_CLOSE_AND_SERVICE_RETURN_005.json');
const authorReturns=json(rel+'/execution_evidence/AUTHOR_CLOSE_AND_REVIEW_SPAWN_003.json');
for(const a of authorReturns.authors)if(!a.close_return.previous_status.completed)mismatch.push({reason:'author lacks completed close',id:a.id});
for(const r of ['R1','R2'])if(!closures[r+'_close'].previous_status.completed)mismatch.push({reason:'reviewer lacks completed close',role:r});
if(closures.owned_children_open!==0||closures.owned_service_pending!==0||closures.service_calls!==1||closures.service_returned!==1)mismatch.push({reason:'owned request state incomplete'});
const finalReq={observed_utc:stamp,problem_id:'c018_topology/T010',same_native_goal_reference:state.same_native_goal_reference,requested_model:'gpt-6-astra',reasoning_effort:'ultra',backend:'UNKNOWN',fork_context:false,authors:authorReturns.authors,reviewers:authorReturns.reviewers.map((r,i)=>({...r,role:'R'+(i+1),actual_final:closures.review_finals.status[r.agent_id],actual_close_return:closures['R'+(i+1)+'_close']})),owned_open_children:0,owned_pending_service_requests:0,service:{actual_calls:1,returned:1,completion:json(rel+'/verification01/COMPLETION.json'),verdict:sc.verdict,critical_errors:sc.verification_report.critical_errors,gaps:sc.verification_report.gaps,actual_argument_sha256:hash(accepted.actual_arguments),actual_return_sha256:hash(accepted.actual_return),transport:'UNCHANGED existing3600; actual contract statement/proof'},preserved_chronology:'REQUEST_RECORD_001, verification01/BINDING and REQUEST preserve their initial observed states; COMPLETION, ACTUAL_RETURN and this record give final state. submission01 was never called.',hidden_global_queue:'UNKNOWN',goal_actions:0,git_actions:0,automatic_next_stage:false};
write(rel+'/REQUEST_RECORD.json',finalReq);
const localPaths=[...walk('data/c018_topology/T010.refs/.public_local_only'),...walk(rel).filter(p=>/local_only|\.jsonl$/i.test(p)),...walk('memory/c018_topology/T010')];
const localInventory=[...new Set(localPaths)].sort().map(p=>({path:p,bytes:read(p).length,sha256:hash(p),packaging:'LOCAL_ONLY',reason:p.startsWith('memory/')?'Native append-only memory; do not alias raw event streams':/LEAD_SEARCH/i.test(p)?'Raw retrieval output':'Public full-source/render/retrieval corpus; identifiers and hashes only in archive'}));
write(rel+'/LOCAL_ONLY_INVENTORY.json',{created_utc:stamp,scope:'Current-stage known public corpora/raw retrieval/native memory. Prior config/transcripts are frozen and outside current archive scope.',entries:localInventory});
const evidenceFiles=walk(rel);
const retainedReviewLogs=evidenceFiles.filter(p=>/reviews\/.*(?:LOG\.txt|INTEGRITY.*\.json|BINDING\.json)$/.test(p)).map(p=>({path:p,bytes:read(p).length,sha256:hash(p),scope:'Operational byte/diff/input-integrity reproduction, not a numerical mathematical certificate'}));
const packagingExceptions=evidenceFiles.filter(p=>!localPaths.includes(p)&&(read(p).length>1000000||/\.(log|jsonl)$/i.test(p))).map(p=>({path:p,bytes:read(p).length,sha256:hash(p)}));
write(rel+'/execution_evidence/FINAL_INTEGRITY.json',{observed_utc:stamp,operation:'Read-only byte comparisons and process evidence inspection; no old certificate replay or mathematical computation',counts,checksum_counts:checksumCounts,selected_packet:'packet03',selected_hashes:state.hashes,review_logs_already_text:retainedReviewLogs,nonlocal_packaging_exceptions:packagingExceptions,mismatches:mismatch,passed:mismatch.length===0,owned_children_closed:5,owned_children_open:0,owned_service_returned:1,owned_service_pending:0,hidden_global_queue:'UNKNOWN',goal_status:'NOT_QUERIED_OR_CHANGED_BY_MATH_LEAD'});
console.log(JSON.stringify({counts,checksumCounts,mismatches:mismatch,packagingExceptions,local_only_entries:localInventory.length,retained_review_logs:retainedReviewLogs.length,passed:mismatch.length===0},null,2));
if(mismatch.length||packagingExceptions.length)process.exitCode=1;
