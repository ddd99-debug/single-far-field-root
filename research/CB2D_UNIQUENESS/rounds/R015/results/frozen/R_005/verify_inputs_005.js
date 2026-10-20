'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=process.cwd(),out=path.join(root,'results','R015_R');
function safe(p,base=root){const a=path.resolve(base,p),r=path.relative(base,a);if(r.startsWith('..')||path.isAbsolute(r))throw Error('Outside workspace');return a;}
function sha(p,base=root){const b=fs.readFileSync(safe(p,base));return {path:p.replaceAll('\\','/'),bytes:b.length,sha256:crypto.createHash('sha256').update(b).digest('hex')};}
function read(p,base=root){return JSON.parse(fs.readFileSync(safe(p,base),'utf8').replace(/^\uFEFF/,''));}
function save(n,x){fs.writeFileSync(safe(n,out),JSON.stringify(x,null,2)+'\n',{encoding:'utf8',flag:'wx'});}
const manifestExpected={
 'CHECKSUMS_001.json':'598ab1ab8bc99a3895b33ccc3cd242694ca682481b085ab474a4da478488cae8',
 'CHECKSUMS_002.json':'4614dcde80274bcee0e51e5f71d7ff162e0a5e58c2a080add9a18d4632bd87d6',
 'CHECKSUMS_003.json':'9a596391f968193be440592c096a451a7a6d2af00448e2cf89764b817739c0d0',
 'CHECKSUMS_004.json':'7bbe12e5ae067717bf07f161e25323659b4f0979f94ff9c852888a80c8e5da9b'
};
const verifiedPrior=[];
for(const [name,expected] of Object.entries(manifestExpected)){
 const h=sha(name,out);if(h.sha256!==expected)throw Error('Prior manifest changed: '+name);
 for(const e of read(name,out).files){const h=sha(e.path,out);if(h.bytes!==e.bytes||h.sha256!==e.sha256)throw Error('Prior artifact changed: '+e.path);}
 verifiedPrior.push({...h,listed_artifacts_match:true});
}
function walk(dir,rel=''){return fs.readdirSync(dir,{withFileTypes:true}).flatMap(e=>{const p=path.join(rel,e.name);return e.isDirectory()?walk(path.join(dir,e.name),p):[p];});}
const previous=walk(out).filter(p=>!/_005\.[^.]+$/.test(path.basename(p))).map(p=>sha(p,out)).sort((a,b)=>a.path.localeCompare(b.path));
const add='input/inbox/REVIEW_ADDENDUM_005/';
const supplied=read(add+'R_004_REFERENCE_SUPPLY.json'),fixed=read(add+'FIXED_HISTORY_MANIFEST.json');
const sourceChecks=supplied.files.map(e=>{
 const f=fixed.sources.find(s=>s.id===e.source.id);if(!f)throw Error('Missing fixed source');
 for(const key of ['ref','path','bytes','sha256','blob'])if(f[key]!==e.source[key])throw Error('Fixed source mismatch '+e.source.id+' '+key);
 const destination=safe(e.destination),relative=path.relative(root,destination),h=sha(relative);
 if(h.bytes!==f.bytes||h.sha256!==f.sha256)throw Error('Delivered bytes mismatch');
 return {id:f.id,...h,ref:f.ref,blob:f.blob,fixed_index_matches_receipt:true,current_bytes_match:true,already_present_at_delivery:e.already_present,delivery_time_is_receipt_record:true};
});
const mp='input/inbox/MAIN_003/',mm=read(mp+'FROZEN_MANIFEST.json');
const mainNames=['PERSONAL_CONFLUENCE_003.md','DEPENDENCY_GRAPH_003.json','RESULT_003.md','STATE_DELTA_003.md','READ_FAILURE_003.json','READ_LEDGER_003.json'];
const mainChecks=mainNames.map(n=>{const e=mm.files.find(f=>f.path===n),h=sha(mp+n);if(!e||h.sha256!==e.sha256||h.bytes!==e.bytes)throw Error('Main frozen mismatch '+n);return {...h,matches_frozen_manifest:true};});
const record={stage:'R_005',at_utc:new Date().toISOString(),activation:'CB2D-R015-20261020T191423Z-96ce6c64',hard_end_utc:'2026-10-21T01:14:23Z',receipt:sha(add+'R_004_REFERENCE_SUPPLY.json'),fixed_index:sha(add+'FIXED_HISTORY_MANIFEST.json'),delivery_utc:supplied.at_utc,receipt_read_claim:supplied.read_claim,source_checks:sourceChecks,main_checks:mainChecks,prior_manifests:verifiedPrior,all_prior_results_snapshot:previous,all_prior_results_count:previous.length,scope:'Local byte verification and preservation snapshot, not mathematical acceptance or remote provenance verification.',no_replay:true,no_control_mutation:true};
save('INPUT_VERIFICATION_005.json',record);
console.log(JSON.stringify({stage:'R_005',source_checks:sourceChecks.length,main_checks:mainChecks.length,prior_files:previous.length,delivery_utc:supplied.at_utc,all_matches:true},null,2));
