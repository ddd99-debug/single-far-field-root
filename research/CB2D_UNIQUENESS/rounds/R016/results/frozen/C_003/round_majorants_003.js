'use strict';
// Rational majorants for the special-function portion of the DD evaluator.
// This is not an automatic proof of the DD operation lemma or of the whole
// geometry/kernel/FFT program. Those obligations are stated separately.
const fs=require('fs'),path=require('path'),E=require('./exact_constants_003.js');
const {S,I,A,M,D,U,scale,render}=E;
const eps=I(256n,1n<<106n),zero=I(0),one=I(1),rat=(n,d=1)=>I(n,d);
function env(m,e=zero){return {m,e};}
const ad=(a,b)=>{let m=A(a.m,b.m);return env(m,A(A(a.e,b.e),M(eps,m)));};
const ml=(a,b)=>{let m=M(a.m,b.m),e=A(A(M(a.m,b.e),M(b.m,a.e)),M(a.e,b.e));return env(m,A(e,M(eps,m)));};
const dn=(a,n)=>{let m=scale(a.m,1,n);return env(m,A(scale(a.e,1,n),M(eps,m)));};
let r=env(rat(173,10)),z=dn(ml(r,r),4),term=env(one),J0=term,H=env(zero),Ss=env(zero),term1=dn(r,2),J1=term1,Hp=env(one),G=env(one,rat(1n,10n**33n)),SS1=ml(term1,ad(Hp,dn(ml(G,env(rat(2))),1)));
for(let k=1;k<=80;k++){term=dn(ml(term,z),k*k);H=ad(H,dn(env(one),k));J0=ad(J0,term);Ss=ad(Ss,ml(H,term));term1=dn(ml(term1,z),k*(k+1));Hp=ad(Hp,dn(env(one),k+1));J1=ad(J1,term1);SS1=ad(SS1,ml(ad(ad(H,Hp),ml(env(rat(2)),G)),term1));}
const LOG=env(rat(6),rat(1n,10n**26n)),INVPI=env(rat(1,3),rat(2n,10n**30n)),INVR=env(rat(40),rat(1n,10n**26n));
let Y0=ml(ml(env(rat(2)),INVPI),ad(ml(ad(LOG,G),J0),Ss)),Y1=ml(INVPI,ad(ad(ml(ml(env(rat(2)),LOG),J1),ml(env(rat(2)),INVR)),SS1));
let out={status:'EXACT_RATIONAL_SPECIAL_FUNCTION_ROUNDOFF_MAJORANTS_WITH_EXPLICIT_LOCAL_OPERATION_PREMISE',operation_premise:'each normalized twofold add/multiply/divide has absolute local error <=256*2^-106 times the positive operation magnitude used in this recurrence; sqrt and geometry are separate',input_midpoint_r_range:'0.025 < r < 17.3',input_log_error:'1e-26',input_reciprocal_pi_error:'1e-30',rows:Object.fromEntries(Object.entries({J0,J1,Y0,Y1}).map(([k,v])=>[k,{magnitude_majorant:render(v.m),arithmetic_error_majorant:render(v.e)}])),checks:{all_below_1e_18:[J0,J1,Y0,Y1].every(v=>v.e[1]*10n**18n<S)}};
fs.writeFileSync(path.join(__dirname,'round_majorants_output_003.json'),JSON.stringify(out,null,2));console.log(JSON.stringify(out,null,2));
