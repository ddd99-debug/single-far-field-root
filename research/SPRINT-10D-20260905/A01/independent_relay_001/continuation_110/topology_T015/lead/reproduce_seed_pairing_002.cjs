'use strict';
// Lead technical readback of the tiny exact source-row calculation.
// No high inverse solve; old input and author source are never modified.
const fs=require('node:fs'), path=require('node:path'), crypto=require('node:crypto'),vm=require('node:vm');
const stage=path.resolve(__dirname,'..');
const root=path.resolve(stage,'../../..');
const dest=path.join(__dirname,'reproduction002');
if(root!==process.cwd())throw Error('workspace root mismatch before reads');
fs.mkdirSync(dest,{recursive:false});
const source=path.join(stage,'authors/B/seed_source_pairing_exact_003.js');
const prior=path.join(root,'inputs/c105/C095_v003/reproducibility/reproduction_001/CERT.json');
const alias=path.join(root,'inputs/c107/corpus_text/edeab0b345048d2121f72d57f61c235d389b51f7.txt');
const expectedPath=path.join(stage,'authors/B/SEED_SOURCE_PAIRING_EXACT_003.json');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const bytes=fs.readFileSync(source),input=fs.readFileSync(prior),aliasBytes=fs.readFileSync(alias),expected=fs.readFileSync(expectedPath);
const parse=b=>JSON.parse(b.toString('utf8').replace(/^\uFEFF/,''));
if(JSON.stringify(parse(input))!==JSON.stringify(parse(aliasBytes)))throw Error('old input aliases differ as JSON');
fs.writeFileSync(path.join(dest,'seed_source_pairing_exact_003.js'),bytes,{flag:'wx'});
const result=vm.runInNewContext(bytes.toString('utf8')+'\nrunSeedPairing(cert)',{cert:parse(input)},{timeout:30000});
const equality=JSON.stringify(result)===JSON.stringify(parse(expected));
const output=JSON.stringify(result,null,2)+'\n';
fs.writeFileSync(path.join(dest,'ACTUAL_OUTPUT.txt'),output,{flag:'wx'});
const receipt={scope:'AUTHOR lead reproduction; exact finite source rows only, no independent review or core rank proof',script_sha256:hash(bytes),old_input_sha256:hash(input),old_alias_sha256:hash(aliasBytes),old_alias_json_equal:true,expected_output_sha256:hash(expected),actual_output_sha256:hash(Buffer.from(output)),returned_json_equal:equality,math_arithmetic:'BigInt rational intervals; unchanged source, outward rounding at each operation',high_inverse_recomputed:false,parameter_scan:false};
fs.writeFileSync(path.join(dest,'RECEIPT.json'),JSON.stringify(receipt,null,2)+'\n',{flag:'wx'});
process.stdout.write(JSON.stringify(receipt,null,2)+'\n');
if(!equality)process.exitCode=1;
