// Exact integer polynomial checks of P002's finite incoming Gram formula.
// This checks algebra only, not a PDE theorem, geometry, or terminal claim.
import { writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const add = (a,b) => {
  const c = new Map(a);
  for (const [m,v] of b) { const w=(c.get(m)||0n)+v; if(w)c.set(m,w);else c.delete(m); }
  return c;
};
const scale = (a,s) => new Map([...a].map(([m,v])=>[m,v*s]).filter(([,v])=>v));
const mul = (a,b) => {
  let c=new Map();
  for(const [m,u] of a)for(const [n,v] of b){
    const key=[...m.split('*'),...n.split('*')].filter(Boolean).sort().join('*');
    c=add(c,new Map([[key,u*v]]));
  }
  return c;
};
const p = v => new Map(v? [['',BigInt(v)]]:[]);
const variable = s => new Map([[s,1n]]);
const zero = () => [p(0),p(0)];
const ca = (a,b) => [add(a[0],b[0]),add(a[1],b[1])];
const cs = (a,s) => [scale(a[0],BigInt(s)),scale(a[1],BigInt(s))];
const cc = a => [a[0],scale(a[1],-1n)];
const cm = (a,b) => [add(mul(a[0],b[0]),scale(mul(a[1],b[1]),-1n)),add(mul(a[0],b[1]),mul(a[1],b[0]))];
const ci = n => { const v=[[1,0],[0,1],[-1,0],[0,-1]][((n%4)+4)%4]; return [p(v[0]),p(v[1])]; };
const equal = (a,b) => add(a,scale(b,-1n)).size===0;
const cequal = (a,b) => equal(a[0],b[0])&&equal(a[1],b[1]);
const predicates=[];

for(let N=0;N<=4;N++){
  const F=new Map();for(let n=-N;n<=N;n++)F.set(n,[variable(`x${n}`),variable(`y${n}`)]);
  let forward=zero(),back=zero(),energy=p(0),ne=0,no=0;
  const gram=[[zero(),zero()],[zero(),zero()]];
  for(let n=-N;n<=N;n++){
    const c=ci(Math.abs(n)), even=(n%2===0), fn=F.get(n);
    if(even)ne++;else no++;
    forward=ca(forward,fn);back=ca(back,cs(fn,even?1:-1));
    energy=add(energy,cm(cc(fn),fn)[0]);
    // These are 8 times the incoming coefficients of Re U and Im U.
    const reflected=cm(cc(c),cc(F.get(-n)));
    const zu=ca(cs(c,even?4:0),cm(ci(-1),reflected));
    const zv=ca(cm(ci(-1),cs(c,even?0:4)),reflected);
    const z=[zu,zv];
    for(let i=0;i<2;i++)for(let j=0;j<2;j++)gram[i][j]=ca(gram[i][j],cm(cc(z[i]),z[j]));
  }
  const h64=add(energy,scale(forward[1],-4n));
  const rhs=[
    [[add(add(p(16*ne),h64),scale(back[1],-4n)),p(0)], [scale(back[0],4n),h64]],
    [[scale(back[0],4n),scale(h64,-1n)], [add(add(p(16*no),h64),scale(back[1],4n)),p(0)]]
  ];
  for(let i=0;i<2;i++)for(let j=0;j<2;j++)predicates.push({name:`N=${N}, entry=${i}${j}`,passed:cequal(gram[i][j],rhs[i][j])});
}

// Translation/phase covariance with the exact rational rotation (3/5,4/5).
const x=variable('x'),y=variable('y'),Q=[[scale(y,-1n),x],[x,y]],R=[[3n,-4n],[4n,3n]];
const rotated=[ [p(0),p(0)], [p(0),p(0)] ];
for(let i=0;i<2;i++)for(let j=0;j<2;j++)for(let a=0;a<2;a++)for(let b=0;b<2;b++)rotated[i][j]=add(rotated[i][j],scale(Q[a][b],R[i][a]*R[j][b]));
const xp=add(scale(x,-7n),scale(y,-24n)),yp=add(scale(x,24n),scale(y,-7n));
const expected=[[scale(yp,-1n),xp],[xp,yp]];
for(let i=0;i<2;i++)for(let j=0;j<2;j++)predicates.push({name:`phase covariance entry=${i}${j}`,passed:equal(rotated[i][j],expected[i][j])});

const report={kind:'EXACT_INTEGER_POLYNOMIAL_REPLAY_ONLY',created_utc:new Date().toISOString(),normalization:'64 times incoming Gram; Fourier energy/(8 pi)=sum |F_n|^2/4',all_passed:predicates.every(x=>x.passed),predicate_count:predicates.length,predicates,limits:'No PDE validation, no independent reviewer, no root, and no numerical uniqueness certificate.'};
writeFileSync(fileURLToPath(new URL('./P002_ALGEBRA_OUTPUT_004.json',import.meta.url)),JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify(report,null,2));
if(!report.all_passed)process.exitCode=1;
