(async()=>{
  const fs=await import('node:fs/promises');
  const crypto=await import('node:crypto');
  const b='G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/.runtime/c018_native_lead_001/generation/results/c018_original/C018_NATIVE_LEAD_001/phase_068';
  const read=async n=>await fs.readFile(b+'/'+n);
  const raw=JSON.parse(await read('resp2_exposed_wrapper.json'));
  const req=JSON.parse(await read('req2.json'));
  const s=raw.structuredContent;
  if(s.statement!==req.statement) throw Error('Returned statement mismatch');
  if(!Buffer.from(req.statement).equals(await read('SUBMITTED_STATEMENT_REQ2.md'))) throw Error('Statement bytes mismatch');
  if(!Buffer.from(req.proof).equals(await read('SUBMITTED_PROOF_REQ2.md'))) throw Error('Proof bytes mismatch');
  await fs.writeFile(b+'/resp2_structured.json',JSON.stringify(s,null,2));
  const texts=[];
  for(let i=0;i<raw.content.length;i++) if(raw.content[i].type==='text'){
    const c=raw.content[i]; const name='resp2_text_'+i+'.txt';
    if(JSON.stringify(JSON.parse(c.text))!==JSON.stringify(s)) throw Error('Exposed text/structured mismatch');
    await fs.writeFile(b+'/'+name,c.text); texts.push(name);
  }
  await fs.writeFile(b+'/RETURNED_REPORT_REQ2.json',JSON.stringify(s.verification_report,null,2));
  const names=['req2.json','SUBMITTED_STATEMENT_REQ2.md','SUBMITTED_PROOF_REQ2.md','resp2_exposed_wrapper.json','resp2_structured.json','RETURNED_REPORT_REQ2.json',...texts];
  const bindings=[];
  for(const file of names){const bytes=await read(file);bindings.push({file,bytes:bytes.length,sha256:crypto.createHash('sha256').update(bytes).digest('hex')});}
  const out={utc:new Date().toISOString(),status:'actual_complete_return_read_scoped_author_acceptance',verdict:s.verdict,critical_errors:s.verification_report.critical_errors.length,gaps:s.verification_report.gaps.length,exact_returned_statement_matches_request:true,request_strings_match_submitted_files:true,exposed_text_and_structured_equal:true,scope:'exact req2 A-C only',visibility:'All exposed wrapper/text/structured report read. No private transcript. Serialized tool result is not raw HTTP wire provenance.',bindings};
  await fs.writeFile(b+'/RETURN_BINDING_REQ2.json',JSON.stringify(out,null,2));
  const p=JSON.parse(await read('PROGRESS.json'));p.utc=out.utc;p.requests={dispatched:2,completed:2,pending:0};p.in_flight=[];p.req2='correct0/0; exact A-C accepted; later author notes separate';
  await fs.writeFile(b+'/PROGRESS.json',JSON.stringify(p,null,2));
  return out;
})()
