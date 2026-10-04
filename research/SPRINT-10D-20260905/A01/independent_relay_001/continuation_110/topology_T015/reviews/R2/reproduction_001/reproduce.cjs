'use strict';
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),crypto=require('node:crypto');
const root=__dirname;
const read=n=>fs.readFileSync(path.join(root,n));
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const write=(n,x)=>fs.writeFileSync(path.join(root,n),JSON.stringify(x,null,2)+'\n');
const cert=JSON.parse(read('C095_CERT.json'));
const receipts=[];
for(const [code,expected,out] of [['seed_source_pairing_exact_003.js','expected_003.json','actual_003.json'],['seed_source_pairing_crosscheck_004.js','expected_004.json','actual_004.json']]){
  const source=read(code),context=vm.createContext({});
  vm.runInContext(source.toString('utf8'),context,{filename:code,timeout:10000});
  context.cert=cert;
  const result=vm.runInContext('runSeedPairing(cert)',context,{timeout:60000});
  write(out,result);
  const exp=JSON.parse(read(expected));
  const payload=exp.result||exp.output||exp;
  receipts.push({code,source_sha256:sha(source),input:'C095_CERT.json',input_sha256:sha(read('C095_CERT.json')),expected,expected_sha256:sha(read(expected)),out,output_sha256:sha(read(out)),literal_json_equal:JSON.stringify(result)===JSON.stringify(payload),expected_top_keys:Object.keys(exp),actual_top_keys:Object.keys(result)});
}
const numerator=45102n*262337137n+139041n*729698008n;
const majorant=2n*13n*407n*407n*729n;
write('independent_arithmetic.json',{numerator:String(numerator),denominator:'1000000000000',greater_than_113:numerator>113n*10n**12n,threshold_deduction:'4520000/40000 = 113',majorant:String(majorant),excess_numerator:String(majorant*100n-45071962616n),excess_denominator:'100',inverse_check:'249937 < 13*20132',inverse_bound_valid:249937n<13n*20132n});
write('receipts.json',receipts);
process.stdout.write(JSON.stringify(receipts,null,2)+'\n');
