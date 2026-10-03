// Single nonmathematical object-name correction; accepted objects stay untouched.
const fs=require('fs'),crypto=require('crypto'),path=require('path');
const dir=path.join(process.cwd(),'results/c018_topology/T010');
const file=path.join(dir,'DEPENDENCY_SCOPE.md');
const before=fs.readFileSync(file), text=before.toString('utf8');
const old='Submission01 is the exact proof-plus-corpus concatenation';
const replacement='verification01 is the exact proof-plus-corpus concatenation';
if(text.split(old).length!==2)throw Error('Expected exactly one metadata typo');
const saved=path.join(dir,'execution_evidence/DEPENDENCY_SCOPE_BEFORE_METADATA_CORRECTION_001.md');
fs.writeFileSync(saved,before,{flag:'wx'});
const after=Buffer.from(text.replace(old,replacement),'utf8');
fs.writeFileSync(file,after);
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const record={corrected_utc:new Date().toISOString(),file:'DEPENDENCY_SCOPE.md',preserved_original:'execution_evidence/DEPENDENCY_SCOPE_BEFORE_METADATA_CORRECTION_001.md',old_sha256:sha(before),new_sha256:sha(after),exact_replacement:{old,replacement},scope:'One metadata object-name correction only. Accepted packet03 statement/proof/dependencies, both independent reports and actual service argument/return bytes are unchanged.',uncalled_preparation:{directory:'submission01',packet:'packet02',proof_with_dependencies_sha256:'11caaff25f5d2596dcc8f4efc568531e658ab1a7119516885b1b9bb6e75c22eb',actual_calls:0},called_object:{directory:'verification01',packet:'packet03',proof_with_dependencies_sha256:'f0fe52b6557902521c4fd0421d6ea13396ea38d63eda5383ad46387e1f1869c8',actual_calls:1,verdict:'correct'},new_service_requests:0};
fs.writeFileSync(path.join(dir,'execution_evidence/DEPENDENCY_SCOPE_METADATA_CORRECTION_001.json'),JSON.stringify(record,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify(record,null,2));
