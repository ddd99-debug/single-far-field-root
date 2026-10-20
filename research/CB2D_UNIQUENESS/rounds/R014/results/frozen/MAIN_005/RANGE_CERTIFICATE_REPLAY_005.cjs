'use strict';
// Author certificate. Floating-point files specify exact rational trial
// coefficients only. Every bound below uses integer interval arithmetic.
const fs=require('node:fs'),path=require('node:path');
const INPUT=path.resolve(__dirname,'../../input/inbox/C_004');
const c=require(path.join(INPUT,'interval_core_004.cjs'));
const {S,I,Z,ONE,int,rat,plus,minus,times,over,absUpper,sq,sqrtI,sqrt2,
 CI,ca,cm,cr,cc,cnorm2,powI,dec,reportI,A,B,m}=c;
const finite=JSON.parse(fs.readFileSync(path.join(INPUT,'finite_block_004.json'),'utf8'));
const trial=JSON.parse(fs.readFileSync(path.join(INPUT,'parametrix_discovery_004.json'),'utf8'));
const {N,M,O,J,Fcut,Qcut}=finite,K=trial.K;
const b=Object.fromEntries(Object.entries(trial.b).map(([k,v])=>[k,rat(BigInt(v),BigInt(trial.bDenominator))]));
const F={},Q={},CF={},AQ={};
const modulus=z=>sqrtI(cnorm2(z));
for(let k=-Fcut;k<=Fcut;k++)F[k]=cr(cc(B.q[Math.abs(k)]),powI(3,k));
for(let k=-Qcut;k<=Qcut;k++)Q[k]=A.q[Math.abs(k)];
let bnorm=Z,cnorm=Z,qnorm=Z,qmoment=Z;
for(const v of Object.values(b))bnorm=plus(bnorm,I(absUpper(v)));
for(let n=-K-Fcut;n<=K+Fcut;n++){
 let z=CI();
 for(let j=-K;j<=K;j++)if(F[n-j])z=ca(z,cr(F[n-j],b[j]));
 CF[n]=z;cnorm=plus(cnorm,modulus(z));
}
for(let n=-Fcut-Qcut;n<=Fcut+Qcut;n++){
 let z=CI();
 for(let j=-Fcut;j<=Fcut;j++)if(Q[n-j])z=ca(z,cm(F[j],Q[n-j]));
 AQ[n]=z[1];
}
let defect=Z;
for(let n=-K-Fcut-Qcut;n<=K+Fcut+Qcut;n++){
 let v=Z;
 for(let j=-K;j<=K;j++)if(AQ[n-j])v=plus(v,times(b[j],AQ[n-j]));
 if(n===0)v=minus(v,ONE);
 defect=plus(defect,I(absUpper(v)));
}
for(let k=-Qcut;k<=Qcut;k++){
 qnorm=plus(qnorm,modulus(Q[k]));
 qmoment=plus(qmoment,times(int(Math.abs(k)),modulus(Q[k])));
}
console.log('symbol-product interval computation complete');
// Cache m_l q_s; signs of s give identical q_s.
const MQ=Array.from({length:O+Fcut+1},(_,l)=>
 Array.from({length:Qcut+1},(_,s)=>cm(m[l],A.q[s])));
function entry(n,j){
 let v=Z;
 for(let l=Math.max(n-Fcut,j-Qcut);l<=Math.min(n+Fcut,j+Qcut);l++){
  const f=F[n-l],z=MQ[Math.abs(l)][Math.abs(l-j)];
  let t=plus(times(f[0],z[1]),times(f[1],z[0]));
  if(l<0)t=times(t,powI(3,2*l));
  v=plus(v,t);
 }
 return v;
}
function cosine(n,j){
 if(j===0)return n===0?entry(n,0):times(sqrt2,entry(n,0));
 const v=plus(entry(n,j),entry(n,-j));
 return n===0?over(v,sqrt2):v;
}
const LD=10n**10n,RD=BigInt(finite.denominator),RC=finite.inverse.map(r=>r.map(BigInt));
const LC=Array.from({length:O+1},()=>Array(J+1).fill(0n));
let maxEntryRadius=0n,entryCount=0;
for(let n=0;n<=O;n++){
 for(let j=Math.max(0,n-Fcut-Qcut);j<=Math.min(J,n+Fcut+Qcut);j++){
  const v=cosine(n,j),mid=(v[0]+v[1])*LD/(2n*S);
  const err=absUpper(minus(v,rat(mid,LD)));
  if(err>maxEntryRadius)maxEntryRadius=err;
  LC[n][j]=mid;entryCount++;
 }
 if(n%100===0)console.log('validated matrix row '+n);
}
let r2=0n,e2=0n,low2=0n,cross2=0n,maxProductError=0n;
const PROD=RD*LD;
for(let i=0;i<N;i++){
 for(const x of RC[i])r2+=x*x;
 for(let j=0;j<=J;j++){
  let v=i===j?-PROD:0n;
  for(let n=Math.max(0,j-100);n<=Math.min(O,j+100);n++)v+=RC[i][n]*LC[n][j];
  e2+=v*v;if(j<=M)low2+=v*v;else cross2+=v*v;
  const av=v<0n?-v:v;if(av>maxProductError)maxProductError=av;
 }
}
const rnorm=sqrtI(rat(r2,RD*RD)),midError=sqrtI(rat(e2,PROD*PROD));
const matrixUncertainty=times(I(maxEntryRadius),sqrtI(int(entryCount)));
const lowError=plus(midError,times(rnorm,matrixUncertainty));
console.log('exact rational finite block product complete');
// Analytic factorial source tails, proved in the accompanying manuscript.
function factorial(n){let x=1n;for(let k=2;k<=n;k++)x*=BigInt(k);return x;}
// sum_{|n|>cut} w^|n| |q_R,n| <= (8/R)(wR/2)^(cut+1)/cut! /(1-wR/(2(cut+1))).
function qtail(R,w,cut){
 const x=BigInt(w*R/2);
 return over(rat(8n*x**BigInt(cut+1),BigInt(R)*factorial(cut)),
   minus(ONE,rat(x,cut+1)));
}
const tauF=qtail(6,3,Fcut),tauQ=qtail(2,1,Qcut);
const sourceError=times(int(12),plus(times(tauF,rat(4174,1000)),times(int(15833),tauQ)));
function weightedQ(R,seq,w){
 let v=modulus(seq[0]);
 for(let n=1;n<=80;n++)v=plus(v,times(times(int(2),powI(w,n)),modulus(seq[n])));
 return plus(v,qtail(R,w,80));
}
const fullQ2W1=weightedQ(2,A.q,1),fullQ6W3=weightedQ(6,B.q,3);
// All-index m bound, >=20 regular bound, and exact base constants.
let finiteM2=0n;
for(let n=0;n<20;n++)finiteM2=finiteM2>cnorm2(m[n])[1]?finiteM2:cnorm2(m[n])[1];
// D20=9^20/(20!19!), regular error 2(20+8)D20.
const regular=rat(56n*9n**20n,factorial(20)*factorial(19));
const rmin=rat(99,100),imagMax=rat(1,1000000000000n);
const ratioRegularError=over(times(int(6),regular),minus(ONE,regular));
const recurrenceDifferenceNumerator=over(int(22),minus(ONE,regular));
const comm=times(times(cnorm,qmoment),rat(24,128*127));
const highInside=plus(plus(times(int(12),defect),comm),times(times(cnorm,qnorm),imagMax));
const highError=over(times(sqrt2,highInside),rmin);
const highNorm=over(bnorm,rmin);
const snorm=sqrtI(plus(sq(rnorm),sq(highNorm)));
const eta=plus(sqrtI(plus(sq(lowError),sq(highError))),times(snorm,sourceError));
const inverseBound=over(snorm,minus(ONE,eta));
const checks={
 finiteMbelow12:finiteM2<int(144)[0],
 regularBelowOneTrillionth:regular[1]<imagMax[0],
 ratioRegularBelowOneTrillionth:ratioRegularError[1]<imagMax[0],
 realMAbove099:minus(ONE,ratioRegularError)[0]>rmin[1],
 recurrenceDifferenceNumeratorBelow24:recurrenceDifferenceNumerator[1]<int(24)[0],
 fullQ2W1below4174:fullQ2W1[1]<rat(4174,1000)[0],
 fullQ6W3below15833:fullQ6W3[1]<int(15833)[0],
 qnormBelow4174: qnorm[1]<rat(4174,1000)[0],
 bnormBelow033:bnorm[1]<rat(33,100)[0],
 cnormBelow2234:cnorm[1]<rat(2234,100)[0],
 qmomentBelow591:qmoment[1]<rat(591,100)[0],
 symbolDefectBelow4e9:defect[1]<rat(4,1000000000n)[0],
 finiteRnormBelow131:rnorm[1]<rat(131,100)[0],
 lowErrorBelow0002:lowError[1]<rat(2,1000)[0],
 highErrorBelow028:highError[1]<rat(28,100)[0],
 sourceErrorBelow1e20:sourceError[1]<rat(1,10n**20n)[0],
 snormBelow136:snorm[1]<rat(136,100)[0],
 etaBelow028:eta[1]<rat(28,100)[0],
 fullInverseBoundBelow186:inverseBound[1]<rat(186,100)[0],
 fullInverseBoundBelow2:inverseBound[1]<int(2)[0]
};
const pass=Object.values(checks).every(Boolean);
const out={status:pass?'AUTHOR_EXACT_INTEGER_FULL_OPERATOR_BOUND_PASS':'AUTHOR_BOUND_FAILED',
 seed:[2,6],scope:'Real even L2 coercivity of the complete actual C003 operator only; conditional on the explicit analytic tail and commutator lemmas proved in PERSONAL_RANGE_ATTACK_004.md. No nonlinear or global uniqueness conclusion.',
 arithmetic:'Only BigInt rational and outward fixed-point interval operations enter bounds.',
 dimensions:{N,M,O,J,Fcut,Qcut,K,entryCount},checks,
 bounds:Object.fromEntries(Object.entries({bnorm,cnorm,qnorm,qmoment,defect,rnorm,midError,
 matrixUncertainty,lowError,regular,ratioRegularError,recurrenceDifferenceNumerator,fullQ2W1,fullQ6W3,tauF,tauQ,sourceError,comm,highError,highNorm,snorm,eta,inverseBound}).map(([k,v])=>[k,reportI(v)])),
 inputHashes:Object.fromEntries(['finite_block_004.json','parametrix_discovery_004.json','interval_core_004.cjs'].map(name=>[name,require('node:crypto').createHash('sha256').update(fs.readFileSync(path.join(INPUT,name))).digest('hex')])),
 exactFinite:{Rdenominator:RD.toString(),Ldenominator:LD.toString(),
 RnormSquaredNumerator:r2.toString(),errorSquaredNumerator:e2.toString(),
 lowSquaredNumerator:low2.toString(),crossSquaredNumerator:cross2.toString(),
 productDenominator:PROD.toString(),maxEntryRadiusAtScale80:maxEntryRadius.toString(),
 maxProductErrorNumerator:maxProductError.toString()},
 fullOperatorConclusion:pass?'||h||_2 < 2 ||Lh||_2 for every nonzero real even h; injective and closed range.':'None.'
};
fs.writeFileSync(path.join(__dirname,'RANGE_CERTIFICATE_REPLAY_005.json'),JSON.stringify(out,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify(out,null,2));
if(!pass)process.exitCode=1;
