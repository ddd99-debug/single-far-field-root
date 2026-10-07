'use strict';
// Accounting only: read existing outputs; never rerun the mathematical programs.
const fs=require('node:fs'),p=require('node:path'),crypto=require('node:crypto'),util=require('node:util');
const read=n=>fs.readFileSync(p.join(__dirname,n));
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const parse=b=>JSON.parse(b.toString('utf8').replace(/^\uFEFF/,''));
const meta=n=>({path:n,bytes:read(n).length,sha256:sha(read(n))});
const rows=[['expected_003.json','actual_003.json',false],['expected_004.json','actual_004.json',true],['expected_pencil.txt','pencil_actual.stdout.txt',false]].map(([e,a,wrapped])=>{
 const eb=read(e),ab=read(a),ej=parse(eb),aj=parse(ab);
 return {expected:meta(e),actual:meta(a),bytes_equal:eb.equals(ab),whole_parsed_objects_equal:util.isDeepStrictEqual(ej,aj),comparison_scope:wrapped?'expected.output versus actual whole parsed payload':'expected whole parsed object versus actual whole parsed object',scoped_parsed_values_equal:util.isDeepStrictEqual(wrapped?ej.output:ej,aj)};
});
const receipt={purpose:'Append-only clarification of existing receipts.json; no inputs, outputs, or previous receipts changed; no mathematics rerun.',prior_receipt:meta('receipts.json'),prior_literal_json_equal_definition:'JSON.stringify(result) === JSON.stringify(exp.result || exp.output || exp); not byte equality and, for 004, not whole top-level object equality.',comparisons:rows};
fs.writeFileSync(p.join(__dirname,'COMPARISON_SCOPE_001.json'),JSON.stringify(receipt,null,2)+'\n',{flag:'wx'});
process.stdout.write(JSON.stringify(receipt,null,2)+'\n');
