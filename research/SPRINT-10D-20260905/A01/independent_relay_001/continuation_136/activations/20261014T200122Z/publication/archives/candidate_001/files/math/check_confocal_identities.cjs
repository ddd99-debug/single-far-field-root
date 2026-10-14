// Exact integer-polynomial check. No scattering or floating-point computation.
// Variables: y1,y2,y3,a1,a2,a3,s. Denominators in rho are cleared by D.
'use strict';
const fs=require('fs');
const n=7, zero=()=>new Map(), key=e=>e.join(','), ex=k=>k.split(',').map(Number);
const constant=c=>c===0n?zero():new Map([[key(Array(n).fill(0)),c]]);
const variable=i=>{let e=Array(n).fill(0);e[i]=1;return new Map([[key(e),1n]]);};
function add(...ps){let r=zero();for(const p of ps)for(const [k,c]of p){r.set(k,(r.get(k)||0n)+c);if(r.get(k)===0n)r.delete(k);}return r;}
const scale=(p,c)=>new Map([...p].map(([k,v])=>[k,v*c]).filter(([,v])=>v!==0n));
function mul(p,q){let r=zero();for(const [a,c]of p)for(const [b,d]of q){const u=ex(a),v=ex(b),k=key(u.map((x,i)=>x+v[i]));r.set(k,(r.get(k)||0n)+c*d);if(r.get(k)===0n)r.delete(k);}return r;}
function diff(p,i){let r=zero();for(const [k,c]of p){let e=ex(k);if(e[i]){let v=c*BigInt(e[i]);e[i]--;r.set(key(e),v);}}return r;}
const y=[0,1,2].map(variable),a=[3,4,5].map(variable),s=variable(6);
const y2=y.map(t=>mul(t,t)),r2=add(...y2),b=a.map(t=>add(t,s));
const denom=mul(mul(b[0],b[1]),b[2]);
const rho=add(...y2.map((t,i)=>mul(t,mul(b[(i+1)%3],b[(i+2)%3]))),scale(denom,-1n));
const lambda=add(r2,scale(s,-1n));
const C=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>add(i===j?add(r2,a[i]):zero(),scale(mul(y[i],y[j]),-1n))));
const B=C.map((row,i)=>row.map((c,j)=>add(c,i===j?scale(lambda,-1n):zero())));
const lap=p=>add(...y.map((_,i)=>diff(diff(p,i),i)));
const K=p=>add(...C.flatMap((row,i)=>row.map((c,j)=>mul(c,diff(diff(p,i),j)))),...y.map((t,i)=>scale(mul(t,diff(p,i)),-2n)));
const results=[];
function check(name,p){results.push({name,residual_terms:p.size,exact_zero:p.size===0});if(p.size)throw Error(name);}
for(let i=0;i<3;i++)check(`B grad(rho_num) + 2 rho_num y component ${i+1}`,add(...B[i].map((c,j)=>mul(c,diff(rho,j))),scale(mul(rho,y[i]),2n)));
check('(K-lambda Delta)rho_num + 6 rho_num',add(K(rho),scale(mul(lambda,lap(rho)),-1n),scale(rho,6n)));
for(let j=0;j<3;j++)check(`div C + 2y component ${j+1}`,add(...C.map((row,i)=>diff(row[j],i)),scale(y[j],2n)));
// Exact commutator coefficient checks: rotations commute with Delta on a generic
// polynomial through degree four. This is a redundant algebra diagnostic only;
// the all-order operator proof is in PROOF.md.
let tested=0;
for(let i=0;i<=4;i++)for(let j=0;j<=4-i;j++)for(let k=0;k<=4-i-j;k++){
 const p=new Map([[key([i,j,k,0,0,0,0]),1n]]);
 check(`commutator monomial ${i},${j},${k}`,add(lap(K(p)),scale(K(lap(p)),-1n)));tested++;
}
const out={arithmetic:'BigInt integer polynomial; no numerical parameters',variables:['y1','y2','y3','a1','a2','a3','s'],rho_num_terms:rho.size,universal_identity_checks:7,commutator_diagnostic_monomials:tested,results};
const text=JSON.stringify(out,null,2)+'\n';
fs.writeFileSync(__dirname+'/EXACT_SYMBOLIC_CHECK.json',text);
process.stdout.write(`PASS: 7 universal coefficient identities; ${tested} redundant exact commutator diagnostics.\n`);
