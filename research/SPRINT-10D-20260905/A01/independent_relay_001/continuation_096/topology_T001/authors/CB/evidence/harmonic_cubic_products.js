// Exact symbolic certificate. No external dependencies or floating point algebra.
// Run with: node harmonic_cubic_products.js
const polys = [
 {'3,0,0':1,'1,2,0':-3},
 {'2,1,0':3,'0,3,0':-1},
 {'2,0,1':1,'0,2,1':-1},
 {'1,1,1':2},
 {'1,0,2':4,'3,0,0':-1,'1,2,0':-1},
 {'0,1,2':4,'2,1,0':-1,'0,3,0':-1},
 {'0,0,3':2,'2,0,1':-3,'0,2,1':-3}
];
const mons=[];
for(let i=0;i<=6;i++) for(let j=0;j<=6-i;j++) mons.push(`${i},${j},${6-i-j}`);
const cols=[];
for(let i=0;i<7;i++) for(let j=i;j<7;j++) {
 const p={};
 for(const [a,c] of Object.entries(polys[i])) for(const [b,d] of Object.entries(polys[j])) {
  const bv=b.split(',').map(Number);
  const e=a.split(',').map((v,k)=>Number(v)+bv[k]).join(',');
  p[e]=(p[e]||0)+c*d;
 }
 cols.push(p);
}
const matrix=mons.map(m=>cols.map(c=>BigInt(c[m]||0)));
const a=matrix.map(r=>r.slice());
let sign=1n,previous=1n;
for(let k=0;k<27;k++) {
 let p=k;
 while(p<28 && a[p][k]===0n) p++;
 if(p===28) throw Error('singular');
 if(p!==k) { [a[p],a[k]]=[a[k],a[p]]; sign=-sign; }
 const pivot=a[k][k];
 for(let i=k+1;i<28;i++) for(let j=k+1;j<28;j++) {
  const numerator=a[i][j]*pivot-a[i][k]*a[k][j];
  if(numerator%previous!==0n) throw Error('nonexact Bareiss division');
  a[i][j]=numerator/previous;
 }
 for(let i=k+1;i<28;i++) a[i][k]=0n;
 previous=pivot;
}
const determinant=sign*a[27][27];
if(determinant===0n) throw Error('zero determinant');
console.log(JSON.stringify({arithmetic:'exact BigInt',rows:28,columns:28,
 determinant:String(determinant),rank:28},null,2));
