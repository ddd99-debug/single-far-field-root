"use strict";
// Exact rational consequence of the recorded full-response interval calculation.
const fs=require('fs'),path=require('path');
const file=path.join(__dirname,'TRANSLATION_CERTIFICATE_001.json'),x=JSON.parse(fs.readFileSync(file));
const S=10n**60n;
function dec(s){let sign=s[0]==='-'?-1n:1n;if(sign<0n)s=s.slice(1);let[a,b='']=s.split('.');return sign*(BigInt(a)*S+BigInt(b.padEnd(60,'0')));}
const rat=(n,d=1n)=>[BigInt(n),BigInt(d)];
const add=(a,b)=>[a[0]*b[1]+b[0]*a[1],a[1]*b[1]];
const mul=(a,b)=>[a[0]*b[0],a[1]*b[1]];
const lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
const get=(name,end)=>rat(dec(x.bounds[name][end]),S);
const jlo=rat(372049n,10000n),jhi=rat(372068n,10000n),dup=rat(-376218n,10000n),n2=rat(4181292n,100000n),rem=rat(197336n,1000000000n),t=rat(1n,256n);
const e2=add(add(jhi,mul(dup,t)),mul(rat(4n),mul(n2,mul(t,t))));
const eta=rat(999n,1000n),beta=rat(1n,30000n);
const checks={same_positive_step:x.step.numerator===1&&x.step.denominator===256,
 J0_lower:lt(jlo,get('initial_squared_residual','lower')),
 J0_upper:lt(get('initial_squared_residual','upper'),jhi),
 derivative_upper:lt(get('initial_derivative','upper'),dup),
 norm2_upper:lt(get('norm2_squared','upper'),n2),
 remainder_upper:lt(get('full_far_field_Taylor_remainder_norm','upper'),rem),
 full_linear_residual_eta:lt(e2,mul(mul(eta,eta),jlo)),
 full_nonlinear_remainder_beta:lt(mul(rem,rem),mul(mul(beta,beta),jlo)),
 eta_plus_beta_below_one:lt(add(eta,beta),rat(1n))};
if(Object.values(checks).some(v=>!v))throw Error('inexact-step inequality failed');
const out={utc:new Date().toISOString(),checks,eta:'999/1000',beta:'1/30000',sum:'29971/30000',
 conclusion:'In the same complete normalized L2 far-field norm, ||e||<=eta||R0|| and ||N||<=beta||R0||. This is one geometry-safe actual nonlinear decrease, not a continuable near-root.',
 source:'TRANSLATION_CERTIFICATE_001.json',arithmetic:'Exact rational BigInt comparisons only'};
fs.writeFileSync(path.join(__dirname,'INEXACT_JOIN_001.json'),JSON.stringify(out,null,2)+'\n',{flag:'wx'});console.log(JSON.stringify(out,null,2));
