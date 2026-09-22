var finalChecks73={utc:new Date().toISOString(),requests:[],predecessor_entries:[],geometry_dependency:null};
for(var ri=1;ri<=3;ri++){
 var su=ri===1?'':'_REQ'+ri;
 var rq=JSON.parse(await fs73.readFile(path73.join(out73,'req'+ri+'.json'),'utf8'));
 var rs=JSON.parse(await fs73.readFile(path73.join(out73,'resp'+ri+'_structured.json'),'utf8'));
 var wb=JSON.parse(await fs73.readFile(path73.join(out73,'resp'+ri+'_exposed_wrapper.json'),'utf8'));
 var tt=await fs73.readFile(path73.join(out73,'resp'+ri+'_text_0_exact.txt'),'utf8');
 var bi=JSON.parse(await fs73.readFile(path73.join(out73,'RETURN_BINDING_REQ'+ri+'.json'),'utf8'));
 var boundList=Array.isArray(bi.files)?bi.files:Object.entries(bi.files).map(([file,record])=>({file,...record}));
 var entries=[];
 for(var rr of boundList){var bb=await fs73.readFile(path73.join(out73,rr.file));entries.push({file:rr.file,equal:bb.length===rr.bytes&&h73(bb)===rr.sha256})}
 finalChecks73.requests.push({request:ri,statement_file_equal:rq.statement===await fs73.readFile(path73.join(out73,'SUBMITTED_STATEMENT'+su+'.md'),'utf8'),proof_file_equal:rq.proof===await fs73.readFile(path73.join(out73,'SUBMITTED_PROOF'+su+'.md'),'utf8'),returned_statement_equal:rs.statement===rq.statement,wrapper_structured_equal:JSON.stringify(wb.structuredContent)===JSON.stringify(rs),wrapper_text_exact:wb.content.find(x=>x.type==='text').text===tt,text_structured_equal:JSON.stringify(JSON.parse(tt))===JSON.stringify(rs),verdict:rs.verdict,critical_errors:rs.verification_report.critical_errors.length,gaps:rs.verification_report.gaps.length,bound_bytes:entries});
}
var pred=JSON.parse(await fs73.readFile(path73.join(out73,'PREDECESSOR_READBACK.json'),'utf8'));
var predDir=path73.join(root73,'results/c018_original/C018_NATIVE_LEAD_001/phase_072');
for(var e of pred.entries){var pth=path73.resolve(predDir,e.file);if(!pth.toLowerCase().startsWith(root73.toLowerCase()+path73.sep))throw Error('Path escaped workspace');var bb=await fs73.readFile(pth);finalChecks73.predecessor_entries.push({file:e.file,equal:h73(bb)===e.sha256&&bb.length===e.bytes})}
var gg=JSON.parse(await fs73.readFile(path73.join(out73,'DEPENDENCY_SOURCE_BINDINGS.json'),'utf8'));
finalChecks73.geometry_dependency=gg.section_is_exact_substring&&gg.contained_in_req3_proof;
finalChecks73.all_equal=finalChecks73.requests.every(q=>q.statement_file_equal&&q.proof_file_equal&&q.returned_statement_equal&&q.wrapper_structured_equal&&q.wrapper_text_exact&&q.text_structured_equal&&q.bound_bytes.every(b=>b.equal))&&finalChecks73.predecessor_entries.every(x=>x.equal)&&finalChecks73.geometry_dependency;
await put73('FINAL_INPUT_RETURN_READBACK.json',finalChecks73);
nodeRepl.write({utc:finalChecks73.utc,all_equal:finalChecks73.all_equal,requests:finalChecks73.requests.map(({bound_bytes,...x})=>({...x,bound_file_count:bound_bytes.length})),predecessor_count:finalChecks73.predecessor_entries.length});