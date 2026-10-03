// Exact finite polynomial calculation, degrees 0..6. No floating arithmetic.
// A_l(r),B_l(r): r^(l+1)j_l=A_l sin r+B_l cos r.
// Reduce polynomials modulo r^2-s*r+p, s=a+b,p=a*b.
// Q_l=(A_l(b)B_l(a)-B_l(b)A_l(a))/(b-a).
// Substitute s^2=(2p^2+35p+75)/5, the exact l=3 resonance relation.
import fs from 'node:fs';
import crypto from 'node:crypto';
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){const c=a%b;a=b;b=c;}return a;};
const rat=(a,b=1n)=>{if(b===0n)throw Error('zero denominator');if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return [a/g,b/g];};
const ra=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const rm=(a,b)=>rat(a[0]*b[0],a[1]*b[1]);
const P=(terms=[])=>new Map(terms.map(([i,j,c])=>[`${i},${j}`,rat(BigInt(c))]));
const add=(a,b)=>{const c=new Map(a);for(const[k,v]of b){const q=ra(c.get(k)||[0n,1n],v);if(q[0])c.set(k,q);else c.delete(k);}return c;};
const scale=(a,k)=>new Map([...a].map(([m,v])=>[m,rm(v,rat(BigInt(k)))]).filter(([,v])=>v[0]));
const mul=(a,b)=>{let c=P();for(const[ka,va]of a)for(const[kb,vb]of b){const [i,j]=ka.split(',').map(Number),[l,m]=kb.split(',').map(Number);c=add(c,new Map([[`${i+l},${j+m}`,rm(va,vb)]]));}return c;};
const one=P([[0,0,1]]), zero=P(), s=P([[1,0,1]]), p=P([[0,1,1]]);
// Pair [constant coefficient, coefficient of r].
const pairAdd=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])];
const pairScale=(a,k)=>[scale(a[0],k),scale(a[1],k)];
const timesR=a=>[scale(mul(p,a[1]),-1),add(a[0],mul(s,a[1]))];
const timesR2=a=>timesR(timesR(a));
const A=[[one,zero],[one,zero]],B=[[zero,zero],[zero,scale(one,-1)]];
for(let l=1;l<6;l++){
 A.push(pairAdd(pairScale(A[l],2*l+1),pairScale(timesR2(A[l-1]),-1)));
 B.push(pairAdd(pairScale(B[l],2*l+1),pairScale(timesR2(B[l-1]),-1)));
}
const subS2=new Map([['0,2',rat(2n,5n)],['0,1',rat(7n)],['0,0',rat(15n)]]);
const pow=(a,n)=>{let v=one;for(let j=0;j<n;j++)v=mul(v,a);return v;};
const display=a=>[...a].sort((x,y)=>x[0].localeCompare(y[0])).map(([m,[n,d]])=>({powers_s_p:m,coefficient:n.toString()+'/'+d.toString()}));
const results=[];
for(let l=0;l<=6;l++){
 const q=add(mul(A[l][1],B[l][0]),scale(mul(B[l][1],A[l][0]),-1));
 let reduced=zero;
 for(const[k,v]of q){const [i,j]=k.split(',').map(Number);if(i%2)throw Error('unexpected odd s power');const term=mul(pow(subS2,i/2),new Map([[`0,${j}`,v]]));reduced=add(reduced,term);}
 results.push({ell:l,Q_l_before:display(q),Q_l_on_resonance:display(reduced)});
}
const source=fs.readFileSync(new URL(import.meta.url));
const output={scope:'Exact finite symbolic recurrence identity only; not a scattering solve, new state, determinant certificate or proof verdict',source_sha256:crypto.createHash('sha256').update(source).digest('hex'),relation:'s^2=(2p^2+35p+75)/5',identity:'phi_l(b)=(b-a)*Q_l/(a*b)^(l+1) when b-a is an even integer multiple of pi',results};
const dest=new URL('./radial_exact_polynomials.output.txt',import.meta.url);
fs.writeFileSync(dest,JSON.stringify(output,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify(output,null,2));
