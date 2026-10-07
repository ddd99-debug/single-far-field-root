'use strict';
const fs=require('fs'), path=require('path'), crypto=require('crypto'), vm=require('vm');
const expectedRoot=path.resolve(__dirname);
if(path.resolve(process.cwd())!==expectedRoot) throw new Error('Run inside reviewer reproduction001 only');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const read=n=>fs.readFileSync(path.join(expectedRoot,n));
const input=read('C095_CERT.json'), cert=JSON.parse(input.toString('utf8').replace(/^\uFEFF/,''));
const receipt={scope:'R1 exact rational reproduction; no high solve, scan, or new floating scattering',input_sha256:hash(input),runs:[]};
for(const [src,expected,out] of [
 ['seed_source_pairing_exact_003.js','EXPECTED_EXACT_003.json','RETURNED_EXACT_003.json'],
 ['seed_source_pairing_crosscheck_004.js','EXPECTED_CROSSCHECK_004.json','RETURNED_CROSSCHECK_004.json']]){
 const bytes=read(src), context=vm.createContext({});
 vm.runInContext(bytes.toString('utf8'),context,{filename:src,timeout:60000});
 context.cert=cert;
 const returned=vm.runInContext('runSeedPairing(cert)',context,{timeout:60000});
 const outBytes=Buffer.from(JSON.stringify(returned,null,2)+'\n','utf8');
 fs.writeFileSync(path.join(expectedRoot,out),outBytes,{flag:'wx'});
 const exp=read(expected), parsed=JSON.parse(exp.toString('utf8').replace(/^\uFEFF/,''));
 const semantic_equal=JSON.stringify(parsed)===JSON.stringify(returned);
 receipt.runs.push({source:src,source_sha256:hash(bytes),expected_sha256:hash(exp),output:out,output_sha256:hash(outBytes),byte_equal:exp.equals(outBytes),semantic_equal,det:returned.raw_det_on_I,det_derivative:returned.raw_det_derivative_on_I,endpoints:returned.endpoints.map(e=>({u:e.u,Z:e.source_normalized_complete_feedback,trace:e.source_normalized_trace}))});
 if(!semantic_equal) throw new Error('Literal JSON mismatch '+src);
}
const numerator=45102n*262337137n+139041n*729698008n;
const majorant=2n*13n*407n*407n*729n;
receipt.exact_checks={corrected_numerator:String(numerator),denominator:'1000000000000',lower_bound_above_113:numerator>113n*10n**12n,rank_threshold_cancels_113:4520000n===113n*40000n,majorant:String(majorant),excess_numerator:String(majorant*100n-45071962616n),excess_denominator:'100',inverse_norm_bound:249937n<13n*20132n};
receipt.completed_utc=new Date().toISOString();
fs.writeFileSync(path.join(expectedRoot,'REPRODUCTION_RECEIPT.json'),JSON.stringify(receipt,null,2)+'\n',{flag:'wx'});
process.stdout.write(JSON.stringify(receipt,null,2)+'\n');
