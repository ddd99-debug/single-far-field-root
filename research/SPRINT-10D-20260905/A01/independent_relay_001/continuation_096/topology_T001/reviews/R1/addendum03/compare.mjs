import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

const base = 'results/c018_topology/T001';
const target = path.join(base, 'evidence/submission03_TP_repaired');
const own = path.join(base, 'reviews/R1');
const out = path.join(own, 'addendum03');
const sha = b => crypto.createHash('sha256').update(b).digest('hex');
fs.mkdirSync(path.join(out, 'frozen'), {recursive:true});
const binding = JSON.parse(fs.readFileSync(path.join(target,'BINDING.json'),'utf8'));
const evidence = {new_files:[], old_files:[], changes:{}, report_unchanged:null, component1_unchanged:null};
for (const name of ['STATEMENT.md','PROOF.md','BINDING.json']) {
  const bytes = fs.readFileSync(path.join(target,name));
  fs.writeFileSync(path.join(out,'frozen',name),bytes);
  const hash = sha(bytes);
  evidence.new_files.push({name,sha256:hash,bytes:bytes.length,binding_matches:binding.files[name] ? hash===binding.files[name].sha256 && bytes.length===binding.files[name].bytes : null});
  const old = fs.readFileSync(path.join(own,'frozen',name));
  evidence.old_files.push({name,sha256:sha(old),bytes:old.length});
}
evidence.report_unchanged = {sha256:sha(fs.readFileSync(path.join(own,'REPORT.md'))),expected:'bee7a05f81c58359e1c3bb86a4404941453e19127055c4d7b8919ba5bbed6f89'};
evidence.report_unchanged.matches = evidence.report_unchanged.sha256===evidence.report_unchanged.expected;
for (const name of ['STATEMENT.md','PROOF.md']) {
  const a = fs.readFileSync(path.join(own,'frozen',name),'utf8');
  const b = fs.readFileSync(path.join(out,'frozen',name),'utf8');
  const aa = a.match(/[^\n]*\n|[^\n]+$/g)||[];
  const bb = b.match(/[^\n]*\n|[^\n]+$/g)||[];
  const dp = Array.from({length:aa.length+1},()=>new Uint32Array(bb.length+1));
  for(let i=aa.length-1;i>=0;i--) for(let j=bb.length-1;j>=0;j--) dp[i][j]=aa[i]===bb[j] ? dp[i+1][j+1]+1 : Math.max(dp[i+1][j],dp[i][j+1]);
  let i=0,j=0,hunk=null,unchanged=[];
  const hunks=[],runs=[];
  const endRun=()=>{if(unchanged.length){const s=unchanged.join('');runs.push({bytes:Buffer.byteLength(s),sha256:sha(s),lines:unchanged.length});unchanged=[];}};
  const endHunk=()=>{if(hunk){hunks.push(hunk);hunk=null;}};
  while(i<aa.length||j<bb.length){
    if(i<aa.length&&j<bb.length&&aa[i]===bb[j]){endHunk();unchanged.push(aa[i]);i++;j++;continue;}
    endRun();
    hunk ||= {old_line:i+1,new_line:j+1,old_text:'',new_text:''};
    if(i<aa.length&&(j===bb.length||dp[i+1][j]>=dp[i][j+1]))hunk.old_text+=aa[i++];
    else hunk.new_text+=bb[j++];
  }
  endRun();endHunk();
  let oldRebuilt='',newRebuilt='',ai=0,bi=0;
  for(const h of hunks){
    const oldStart=aa.slice(0,h.old_line-1).join('').length;
    const newStart=bb.slice(0,h.new_line-1).join('').length;
    if(a.slice(ai,oldStart)!==b.slice(bi,newStart))throw new Error('Unchanged run differs');
    oldRebuilt+=b.slice(bi,newStart)+h.old_text;
    newRebuilt+=a.slice(ai,oldStart)+h.new_text;
    ai=oldStart+h.old_text.length;bi=newStart+h.new_text.length;
  }
  oldRebuilt+=b.slice(bi);newRebuilt+=a.slice(ai);
  evidence.changes[name]={hunks,unchanged_runs:runs,exact_reconstruction_old:oldRebuilt===a,exact_reconstruction_new:newRebuilt===b};
}
const oldProof=fs.readFileSync(path.join(own,'frozen/PROOF.md'),'utf8');
const newProof=fs.readFileSync(path.join(out,'frozen/PROOF.md'),'utf8');
const core = text => text.slice(text.indexOf('# Component 1:'),text.indexOf('# Component 2:'));
evidence.component1_unchanged={old_sha256:sha(core(oldProof)),new_sha256:sha(core(newProof)),bytes:Buffer.byteLength(core(oldProof)),exact_equal:core(oldProof)===core(newProof)};
const newStatement=fs.readFileSync(path.join(out,'frozen/STATEMENT.md'),'utf8').trimEnd();
const finalStart=newProof.indexOf('# Final scoped theorem\n\n## statement\n')+'# Final scoped theorem\n\n## statement\n'.length;
const finalEnd=newProof.indexOf('\n## proof\n',finalStart);
evidence.final_statement_matches=newProof.slice(finalStart,finalEnd).trimEnd()===newStatement;
fs.writeFileSync(path.join(out,'COMPARISON.json'),JSON.stringify(evidence,null,2)+'\n');
console.log(JSON.stringify(evidence,null,2));
