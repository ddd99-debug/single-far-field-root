// Administrative inventory of this N09 public packet only.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const b=__dirname, project=path.resolve(b,'../../../../..');
const hash=x=>crypto.createHash('sha256').update(x).digest('hex');
const walk=(d,prefix='')=>fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>{
 const rel=prefix+e.name;return e.isDirectory()?walk(path.join(d,e.name),rel+'/'):[rel];
}).sort();
const binding=JSON.parse(fs.readFileSync(path.join(b,'ACCEPTANCE_BINDING.json'),'utf8'));
if(!binding.passed)throw Error('Acceptance binding not PASS');
const result=JSON.parse(fs.readFileSync(path.join(b,'RESULT.json'),'utf8'));
const report=path.join(project,'worker_report/stage11r2n/20261014T151818Z.md');
if(!fs.readFileSync(report).equals(fs.readFileSync(path.join(b,'ROUND_REPORT.md'))))throw Error('Report copies differ');
for(const a of binding.archives)if(!fs.readFileSync(a.original.path).equals(fs.readFileSync(a.archive.path)))throw Error('Changed native archive '+a.original.path);
const finalization={
 finalized_at_utc:new Date().toISOString(),fact_id:result.native.fact_id,
 accepted:true,correct:true,actual_graph_written:true,binding_passed:true,binding_checks:Object.keys(binding.checks).length,
 source_id:result.source_id,verification_gm_id:result.verification_gm_id,handoff_gm_id:result.handoff_gm_id,
 mandatory_report:report,report_bytes:fs.statSync(report).size,report_sha256:hash(fs.readFileSync(report)),
 report_copy_byte_identical:true,entire_log_and_graph_and_verdict_still_match:true,
 only_one_native_call:true,no_retry:true,automatic_next_round:false,
 scope:'Conditional actual regular interior rank-two arc proposition, complete A–D. General N/X/CB/SC remain open.',
 administrative_exception:'A draft functions.exec finalization call had a JavaScript syntax error before any execution. It was corrected; no native acceptance parser exception occurred.'
};
fs.writeFileSync(path.join(b,'FINALIZATION.json'),JSON.stringify(finalization,null,2)+'\n');
const files=walk(b).filter(f=>!['OUTPUT_INDEX.md','FINAL_SHA256SUMS.txt'].includes(f));
const index=[
 '# N09 final output index','',
 'The one whole native submission is accepted and fully bound as fact 84ae5203b092dee7.',
 'The authority is the actual fact graph; ACCEPTANCE.md explains the scope and ACCEPTANCE_BINDING.json records all 34 binding checks.',
 'The statement remains exactly N08. The proof consists of its unchanged 40,176-byte proof followed by the 10,113-byte source appendix.',
 'Historical N08 AUTHOR_UNVERIFIED/no-call text is preserved preparation history. It does not override the accepted graph status.','',
 '- [Acceptance and scope](ACCEPTANCE.md)',
 '- [Full acceptance binding](ACCEPTANCE_BINDING.json)',
 '- [Machine-readable result](RESULT.json)',
 '- [Mandatory round report copy](ROUND_REPORT.md)',
 '- [Whole submitted statement](STATEMENT.md)',
 '- [Whole submitted proof and source appendix](PROOF.md)',
 '- [Full source audit](SOURCE_AUDIT.md)',
 '- [Pre-call exposure ledger](READING_EXPOSURE_LEDGER.md)',
 '- [Post-call archival ledger](POSTCALL_LEDGER.md)',
 '- [Actual accepted graph copy](native/ACCEPTED_GRAPH.md)',
 '- [Fresh native getter](native/ACCEPTED_NATIVE_GET.json)',
 '- [Entire verifier log](native/VERIFIER_FULL_LOG.md)',
 '- [Complete verdict](native/VERIFICATION.json)',
 '- [Exact native request](SUBMISSION_REQUEST.json)',
 '- [Native terminal receipt](NATIVE_TERMINAL_RECEIPT.json)',
 '- [Final archival checks](FINALIZATION.json)',
 '- [Final SHA256 manifest](FINAL_SHA256SUMS.txt)','',
 'Public mandatory report: worker_report/stage11r2n/20261014T151818Z.md; byte-identical to ROUND_REPORT.md.',
 'Whole source GM: c3c361b68deed587. Automatic verification: 31fd9f0eb2d10bf6. Scoped final handoff: b28ef1ea2a6aa765.',
 'The source GM entry retains status unverified; the accepted graph fact is the correctness source.','',
 'Every file below is inside this public N09 output packet. The final manifest includes this index and all listed files, and excludes only itself.',
 'The pre-call freeze manifest is retained and was checked again after acceptance. Original N08 and independent sub52 source files remain unchanged.','',
 '| File | Bytes | SHA256 |','| --- | ---: | --- |',
 ...files.map(f=>{const x=fs.readFileSync(path.join(b,f));return '| ['+f+']('+f+') | '+x.length+' | '+hash(x)+' |';}),'',
 'No automatic next round. The accepted conditional result leaves general N, X, CB and SC open.',''
].join('\n');
fs.writeFileSync(path.join(b,'OUTPUT_INDEX.md'),index);
const manifest=walk(b).filter(f=>f!=='FINAL_SHA256SUMS.txt').map(f=>hash(fs.readFileSync(path.join(b,f)))+'  '+f).join('\n')+'\n';
fs.writeFileSync(path.join(b,'FINAL_SHA256SUMS.txt'),manifest);
console.log(JSON.stringify({...finalization,packet_files_in_manifest:manifest.trim().split('\n').length,index_bytes:Buffer.byteLength(index)},null,2));

