'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto'),assert=require('assert');
const ROOT=__dirname,PACKET=path.resolve(ROOT,'../../../submission01_equator');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const read=p=>fs.readFileSync(path.join(PACKET,p));
const put=(p,b)=>fs.writeFileSync(path.join(ROOT,p),b,{flag:'wx'});
const binding=JSON.parse(read('BINDING.json'));
const checks=binding.files.map(e=>{const b=read(e.path),a={path:e.path,bytes:b.length,sha256:sha(b)};assert.deepStrictEqual(a,e);return a;});
const copies=['equator_certificate.cjs','check_coverage.cjs'].map(name=>{
 const s=read('code/'+name),d=fs.readFileSync(path.join(ROOT,'code',name));assert(s.equals(d));
 return {source:'code/'+name,copy:'code/'+name,bytes:s.length,sha256:sha(s),byte_identical:true};
});
const original=Buffer.concat([read('certificates/equator_certificate_v3.part001.txt'),read('certificates/equator_certificate_v3.part002.txt')]);
assert.strictEqual(original.length,1101447);assert.strictEqual(sha(original),'d505e1dfe3af9695e56a9c7c46a3db392fbb979b4de67d0b0dfe8cd88bf72145');
assert(original.equals(fs.readFileSync(path.join(ROOT,'raw/original_reassembled.jsonl'))));
const statement=read('STATEMENT.md'),proof=read('PROOF.md');
assert.strictEqual(sha(statement),'ebf8dd7116e7ac5ecce9aa427ee119926694bab3d7f59caab5d7da31b43b985d');
assert.strictEqual(sha(proof),'c84a02e4e9976f8f6cf9af3ce1a2ff9bfec1e04df90178ac65e1142142a8d981');
const norm=s=>s.replace(/\r\n/g,'\n').trimEnd(),ptext=proof.toString().replace(/\r\n/g,'\n');
const embedded=ptext.split('### Statement\n\n')[1].split('\n### Proof')[0];
assert.strictEqual(norm(embedded),norm(statement.toString()));
const fences=ptext.split('```javascript\n').slice(1);
const code_agreement=['equator_certificate.cjs','check_coverage.cjs'].map((name,i)=>{
 assert.strictEqual(norm(fences[i].split('```')[0]),norm(read('code/'+name).toString()));return name;
});
const result={utc:new Date().toISOString(),role:'R2',packet_files_verified:checks,code_copies:copies,
 original_reassembled_sha256:sha(original),original_reassembled_bytes:original.length,
 statement_sha256:sha(statement),proof_sha256:sha(proof),
 embedded_statement_same_after_linebreak_normalization:true,embedded_code_same_after_linebreak_normalization:code_agreement,
 execution_identity:{requested_model:'gpt-6-astra',requested_reasoning:'ultra',backend:'UNKNOWN',fresh_nonauthor_context:true},
 new_output_path:path.join(ROOT,'raw','rerun_certificate.jsonl')};
put('INPUT_CHECK.json',JSON.stringify(result,null,2)+'\n');
const fresh=fs.readFileSync(path.join(ROOT,'raw/rerun_certificate.jsonl'));
const parse=b=>b.toString().trim().split(/\r?\n/).map(JSON.parse);
const oldrows=parse(original),newrows=parse(fresh);
const strip=r=>{const o={...r};delete o.utc;return o;};
assert.deepStrictEqual(oldrows.map(strip),newrows.map(strip));
const compare={utc:new Date().toISOString(),original_bytes:original.length,rerun_bytes:fresh.length,
 original_sha256:sha(original),rerun_sha256:sha(fresh),row_count:newrows.length,
 mathematical_rows_equal_after_removing_only_top_level_utc:true,
 changed_rows:oldrows.map((r,i)=>JSON.stringify(r)===JSON.stringify(newrows[i])?null:i+1).filter(x=>x!==null),
 finish:newrows.at(-1)};
put('MATHEMATICAL_COMPARISON.json',JSON.stringify(compare,null,2)+'\n');
console.log(JSON.stringify({input_binding:'verified',copies,comparison:compare}));
