'use strict';
// R1 independently derived coefficient checks in Z[m].
// These exact identities supplement, not replace, the trace-completeness proof.
const trim=p=>{while(p.length>1&&p.at(-1)===0n)p.pop();return p;};
const num=n=>[BigInt(n)];
const add=(...ps)=>trim(Array.from({length:Math.max(...ps.map(p=>p.length))},(_,j)=>ps.reduce((s,p)=>s+(p[j]||0n),0n)));
const scale=(p,n)=>trim(p.map(a=>a*BigInt(n)));
const mul=(...ps)=>ps.reduce((p,q)=>{const r=Array(p.length+q.length-1).fill(0n);p.forEach((a,i)=>q.forEach((b,j)=>r[i+j]+=a*b));return trim(r);},[1n]);
const m=[0n,1n], shift=n=>add(m,num(n));
const C=add(mul(m,m),scale(m,3),num(-1));
const checks = [
 ['A3 cubic coefficient, denominator 6',add(mul(m,shift(-1),shift(-2)),scale(mul(m,m,shift(1)),-3),scale(mul(m,C),2))],
 ['A3 K*a coefficient, denominator 4(m+1)(m+2)',add(shift(2),scale(shift(1),-1),num(-1))],
 ['R/m coefficient a^2*b is -3, denominator 2',add(scale(mul(shift(-1),shift(-2)),-1),scale(mul(m,shift(1)),2),mul(shift(2),shift(1)),scale(mul(shift(1),shift(3)),-2),num(6))],
 ['(R+Rswap)/m coefficient a^3*c is 2, denominator 6',add(scale(mul(m,shift(1),shift(-1)),-1),scale(mul(shift(2),shift(1),shift(1)),3),scale(mul(C,shift(3)),-2),num(-12))],
 ['(R+Rswap)/m coefficient e*c is -2',add(shift(1),scale(shift(3),-1),num(2))],
 ['K*b coefficient is -1/((m+1)(m+3)), cleared',add(scale(shift(3),-1),shift(1),num(2))],
 ['K*a*c coefficient is 2/((m+1)(m+3)), cleared',add(scale(mul(shift(1),shift(1),shift(3)),-1),mul(shift(1),shift(1),shift(2)),mul(shift(3),shift(3)),scale(shift(2),-4))],
 ['lambda*b cancels',add(shift(2),scale(shift(2),-1))],
 ['lambda*a*c cancels',add(mul(shift(2),shift(3)),scale(mul(shift(2),shift(3)),-1))]
];
console.log('R1: exact polynomial arithmetic over Z[m]; no sample-order interpolation.');
for(const [label,p] of checks){if(p.some(x=>x!==0n))throw Error(label+': '+p);console.log(label+': zero polynomial');}
// Coordinate-swap matrix: z -> i*conj(z), normalize by s=(-1)^(m/2+1).
for(const residue of [0,2]){
 const s=residue===0?-1:1;
 const rows=[];
 for(let r=0;r<=4;r++){
  const l=(residue+r)%4,cos=[1,0,-1,0][l],sin=[0,1,0,-1][l];
  rows.push([[s*cos,s*sin],[s*sin,-s*cos]]);
 }
 const expected=[[[-1,0],[0,1]],[[0,-1],[-1,0]],[[1,0],[0,-1]],[[0,1],[1,0]],[[-1,0],[0,1]]];
 if(JSON.stringify(rows)!==JSON.stringify(expected))throw Error('swap parity error');
 console.log('Normalized swap matrix for all m congruent to '+residue+' mod 4: '+JSON.stringify(rows));
}
console.log('Coverage: coefficient identities and both even parity classes only; no PDE certificate, no full-target verification.');

