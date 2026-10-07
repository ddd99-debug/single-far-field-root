// Exact rational checks for B005. No floating arithmetic.
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t;}return a;};
const rat=(a,b=1n)=>{if(b<0n){a=-a;b=-b;}let g=gcd(a,b);return [a/g,b/g];};
const add=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]);
const sub=(a,b)=>add(a,[-b[0],b[1]]);
const poly=x=>x.map(v=>rat(BigInt(v)));
const padd=(a,b,sgn=1n)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>add(a[i]||rat(0n),mul([sgn,1n],b[i]||rat(0n))));
const pmul=(a,b)=>{let r=Array.from({length:a.length+b.length-1},()=>rat(0n));a.forEach((v,i)=>b.forEach((w,j)=>r[i+j]=add(r[i+j],mul(v,w))));return r;};
const pd=a=>a.slice(1).map((v,i)=>mul(v,rat(BigInt(i+1))));
const pint=a=>a.reduce((v,c,i)=>i%2?v:add(v,mul(c,rat(2n,BigInt(i+1)))),rat(0n));
const x=poly([0,1]), weight=poly([0,1,0,-1]);
const P2=poly([-1,0,3]).map(v=>mul(v,rat(1n,2n)));
const P3=poly([0,-3,0,5]).map(v=>mul(v,rat(1n,2n)));
const P4=poly([3,0,-30,0,35]).map(v=>mul(v,rat(1n,8n)));
const entries=[
 ["current_13",pint(pmul(weight,padd(pmul(x,pd(P3)),P3,-1n)))],
 ["current_02",pint(pmul(weight,pd(P2)))],
 ["current_04",pint(pmul(weight,pd(P4)))],
 ["pressure_00",pint(pmul(x,x))],
 ["pressure_32",pint(pmul(x,pmul(P3,P2)))],
 ["pressure_34",pint(pmul(x,pmul(P3,P4)))]
];
return entries.map(([name,r])=>({name,numerator:r[0].toString(),denominator:r[1].toString()}));
