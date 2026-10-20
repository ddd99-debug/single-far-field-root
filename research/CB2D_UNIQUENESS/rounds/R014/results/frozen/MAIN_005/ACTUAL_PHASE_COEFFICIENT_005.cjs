'use strict';
// One fixed source coefficient; not a shape or parameter search.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const c=require('../../input/inbox/C_004/interval_core_004.cjs');
const {I,Z,ONE,int,rat,plus,minus,times,over,cc,cm,dec,reportI,B}=c;
const cut=80,q=n=>B.q[Math.abs(n)];
let finite=Z;
// A(theta)=Im(conj(q6) q6'), A_1=i beta:
// beta=sum_j (1-j) Im(conj(q_j) q_(1-j)).
for(let j=-cut;j<=cut;j++)finite=plus(finite,times(int(1-j),cm(cc(q(j)),q(1-j))[1]));
function fact(n){let s=1n;for(let j=2;j<=n;j++)s*=BigInt(j);return s;}
// For |j|>=81, |q_(1-j)| <= W_1(q6) < W_3(q6) <15833.
// Both signs paid using (|j|+1)*|q_j| and the complete factorial tail.
const n=81n,ratio=rat(3n*(n+2n),n*(n+1n));
const tail=times(int(15833),over(rat(8n*(n+1n)*3n**n,6n*fact(80)),minus(ONE,ratio)));
const total=I(finite[0]-tail[1],finite[1]+tail[1]);
const pass=total[1]<0n||total[0]>0n;
const source=fs.readFileSync(path.resolve(__dirname,'../../input/inbox/C_004/interval_core_004.cjs'));
const result={utc:new Date().toISOString(),source:'Actual original-unit-plane normal q6, fixed k scaled to 1',
  formula:'A_1 = i beta, A=Im(conj(q6)*d_theta q6)',
  arithmetic_dependency_sha256:crypto.createHash('sha256').update(source).digest('hex'),
  finite:reportI(finite),omitted_tail_upper:dec(tail[1]),beta:reportI(total),
  beta_nonzero:pass,scope:'Single actual-source coefficient, with all tails. New MAIN005 author computation; no independent review.'};
fs.writeFileSync(path.join(__dirname,'ACTUAL_PHASE_COEFFICIENT_005.json'),JSON.stringify(result,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify(result,null,2));
if(!pass)process.exitCode=1;
