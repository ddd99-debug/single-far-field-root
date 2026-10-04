// Byte and ancestor checks only. Does not execute mathematical certificates.
const fs=require('fs'),crypto=require('crypto'),path=require('path');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const root=process.cwd();const out=path.join(root,'results/c018_topology/T012/lead');
const manifest=JSON.parse(fs.readFileSync('INPUT_MANIFEST_C107.json','utf8'));
const entries=manifest.entries.map(e=>{const b=fs.readFileSync(e.staged_path);return {path:e.staged_path,expected_sha256:e.sha256,actual_sha256:sha(b),expected_bytes:e.bytes,actual_bytes:b.length,match:sha(b)===e.sha256&&b.length===e.bytes};});
const parents=JSON.parse(fs.readFileSync('inputs/c107/COMMIT_PARENTS.json','utf8'));
function ancestral(a,b){const seen=new Set(),stack=[b];while(stack.length){const c=stack.pop();if(c===a)return true;if(seen.has(c))continue;seen.add(c);for(const p of parents[c]||[])stack.push(p);}return false;}
const ancestor_results=['d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5','e9a39390b2ae859ecd8c63a39ee5e94dc10c8d3b','ee84ec46652a10a3aac414ba9bd8c18498471fd0','f19b8bcfbe60cea1dc1ea1a8615aa03109c9155d'].map(a=>({ancestor:a,descendant:manifest.baseline,is_ancestor:ancestral(a,manifest.baseline)}));
const proof=fs.readFileSync('inputs/c107/continuation_106/PROOF.md','utf8').replace(/\r\n/g,'\n');
const source=fs.readFileSync('inputs/c107/corpus_text/a156dd1c2d5feed60974a9cd510d6848a174db1f.txt');
const normalized_source=source.toString('utf8').replace(/\r\n/g,'\n');
const codeblock=proof.match(/```tex\n([\s\S]*?)\n```/)[1];
const embedded_source_equal_after_only_LF_and_terminal_newline=codeblock.replace(/\n+$/,'')===normalized_source.replace(/\n+$/,'');
const report={utc:new Date().toISOString(),kind:'READ_ONLY_BYTE_AND_ANCESTOR_CHECK',manifest_sha256:sha(fs.readFileSync('INPUT_MANIFEST_C107.json')),entries,all_matches:entries.every(e=>e.match),ancestor_results,embedded_torus_source:{sha256:sha(source),embedded_source_equal_after_only_LF_and_terminal_newline},no_certificate_execution:true};
const target=path.join(out,'INPUT_IDENTITY_001.json');fs.writeFileSync(target,JSON.stringify(report,null,2)+'\n',{flag:'wx'});console.log(JSON.stringify(report,null,2));
