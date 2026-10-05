// Fixed target declared before this run in DERIVATION_001.md.
// Exact integer polynomial identities only. No radii, pi, roots or scattering
// amplitudes are numerically evaluated. Exponents are small integer indices.
const mono=(i,j,c=1n)=>new Map([[`${i},${j}`,c]]);
const add=(...ps)=>{const q=new Map(); for(const p of ps)for(const [k,v]of p)q.set(k,(q.get(k)||0n)+v);for(const [k,v]of q)if(v===0n)q.delete(k);return q;};
const scale=(p,c)=>new Map([...p].map(([k,v])=>[k,v*c]));
const mul=(p,q)=>{const r=new Map();for(const [k,v]of p)for(const [l,w]of q){const [i,j]=k.split(',').map(Number),[a,b]=l.split(',').map(Number);const z=`${i+a},${j+b}`;r.set(z,(r.get(z)||0n)+v*w);}return add(r);};
const pow=(p,n)=>{let r=mono(0,0);for(let j=0;j<n;j++)r=mul(r,p);return r;};
const same=(name,p,q)=>{const d=add(p,scale(q,-1n));if(d.size)throw Error(name+': nonzero polynomial '+JSON.stringify([...d].map(([k,v])=>[k,v.toString()])));console.log(name+': exact polynomial difference is zero');};
const a=mono(1,0), b=mono(0,1), one=mono(0,0), T=mul(a,b), Delta=add(b,scale(a,-1n));
const A=r=>add(pow(r,4),scale(pow(r,2),-45n),scale(one,105n));
const B=r=>add(scale(pow(r,3),10n),scale(r,-105n));
const N=add(mul(B(b),A(a)),scale(mul(A(b),B(a)),-1n));
const bracket=add(scale(pow(T,3),10n),scale(pow(T,2),135n),scale(T,1575n),scale(one,11025n),scale(mul(add(T,scale(one,10n)),pow(Delta,2)),-105n));
same('Hankel antisymmetric numerator = -Delta * pre-resonance bracket',N,scale(mul(Delta,bracket),-1n));
// Substitute Delta^2=(2T^2+15T+75)/5 in the scalar bracket.
const t=mono(1,0);
const resonant=add(scale(pow(t,3),10n),scale(pow(t,2),135n),scale(t,1575n),scale(one,11025n),scale(mul(add(t,scale(one,10n)),add(scale(pow(t,2),2n),scale(t,15n),scale(one,75n))),-21n));
const claimed=add(scale(pow(t,3),-32n),scale(pow(t,2),-600n),scale(t,-3150n),scale(one,-4725n));
same('Exact seed resonance reduction',resonant,claimed);
let df=1n;for(let j=1n;j<=9n;j+=2n)df*=j;
if(df!==945n || df/9n!==105n)throw Error('Degree-four source coefficient mismatch');
console.log('Plane psi_4 coefficient = 9/9!! = 1/105 exactly');
console.log('No floating scattering, scan, approximate root, finite physical truncation, or verifier invoked.');
