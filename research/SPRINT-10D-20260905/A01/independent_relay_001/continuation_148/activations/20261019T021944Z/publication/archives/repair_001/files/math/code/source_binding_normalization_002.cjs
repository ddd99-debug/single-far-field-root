'use strict';
const fs=require('fs'),read=p=>fs.readFileSync(p,'utf8').replace(/^\uFEFF/,''),norm=s=>s.replaceAll('\r\n','\n');
const base='data/c148.refs/',req=JSON.parse(read(base+'R29_REQUEST.json')),s=read(base+'R14_STATEMENT_PACKET_002.md'),p=read(base+'R03_PROOF_PACKET_002.md');
function first(a,b){let i=0;while(i<Math.min(a.length,b.length)&&a[i]===b[i])i++;return i;}
const out={evidence:'TEXT_ENCODING_DIAGNOSTIC_NOT_MATH_REVIEW',original_log_preserved:'logs/source_binding_check.json',review002:{raw_statement_equal:req.statement===s,raw_proof_prefix:req.proof.startsWith(p),normalized_statement_equal:norm(req.statement)===norm(s),normalized_proof_prefix:norm(req.proof).startsWith(norm(p)),statement_first_difference:first(req.statement,s),proof_first_difference:first(req.proof,p),normalization:'CRLF to LF only'}};fs.writeFileSync('results/c148/logs/source_binding_normalization_002.json',JSON.stringify(out,null,2)+'\n');console.log(JSON.stringify(out,null,2));
