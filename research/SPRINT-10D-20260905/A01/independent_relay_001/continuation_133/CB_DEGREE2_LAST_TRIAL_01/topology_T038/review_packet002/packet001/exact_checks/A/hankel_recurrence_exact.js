// Tiny exact multivariate rational algebra; no samples, scans, or PDE cutoff.
// Variables x,y,z; i^2=-1.  All coefficients are BigInt rationals.
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a||1n};
function R(n,d=1n){n=BigInt(n);d=BigInt(d);let g=gcd(n,d);if(d<0n)g=-g;return[n/g,d/g]}
const ra=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),rm=(a,b)=>R(a[0]*b[0],a[1]*b[1]);
function term(n,x=0,y=0,z=0,i=0,d=1){return new Map([[ [x,y,z,i].join(","),R(n,d)]])}
function add(...ps){let o=new Map;for(let p of ps)for(let[k,v]of p)o.set(k,ra(o.get(k)||R(0),v));return new Map([...o].filter(([k,v])=>v[0]))}
function mul(...ps){let o=term(1);for(let p of ps){let n=new Map;for(let[k,a]of o)for(let[l,b]of p){let e=k.split(",").map(Number),f=l.split(",").map(Number),g=e.map((v,i)=>v+f[i]);let c=rm(a,b);if(g[3]>=2){c[0]=-c[0];g[3]-=2}let q=g.join(",");n.set(q,ra(n.get(q)||R(0),c))}o=new Map([...n].filter(([k,v])=>v[0]))}return o}
const neg=p=>mul(term(-1),p),sub=(a,b)=>add(a,neg(b)),pow=(p,n)=>n?mul(...Array(n).fill(p)):term(1),c=n=>term(n);
const x=term(1,1),u=term(1,0,1),v=term(1,0,0,1),I=term(1,0,0,0,1),one=c(1);
const J=mul(x,add(x,one)),A=add(mul(c(2),x),c(3)),B=sub(mul(c(2),x),one);
const Qp=add(one,neg(mul(A,add(x,one),pow(u,2))),mul(I,A,v,u));
const Qm=add(one,neg(mul(x,B,pow(u,2))),neg(mul(I,B,v,u)));
const fourJ3=sub(mul(c(4),J),c(3));
const D=add(one,mul(c(4),I,v,u),mul(sub(mul(fourJ3,pow(v,2)),add(mul(c(4),J),c(3))),pow(u,2)),mul(I,fourJ3,v,pow(u,3)),mul(J,fourJ3,pow(u,4)));
const N=add(one,mul(I,v,u),mul(J,sub(pow(v,2),term(5,0,0,0,0,2)),pow(u,2)),mul(I,J,v,pow(u,3)),mul(pow(J,2),pow(u,4)));
const common=mul(c(2),add(mul(c(2),x),one),fourJ3);
const numerator=add(mul(c(2),J,add(mul(c(2),x),one),D),mul(c(3),add(x,one),add(x,c(2)),B,Qm),mul(c(3),x,sub(x,one),A,Qp));
output.push("D2-Qplus*Qminus identically zero: "+(sub(D,mul(Qp,Qm)).size===0));
output.push("E2 numerator identity identically zero: "+(sub(mul(N,common),numerator).size===0));
// Reuse x=lambda, z=eta; v0=1-lambda*u+eta*u^2.
const eta=v,v0=add(one,neg(mul(x,u)),mul(eta,pow(u,2)));
const D1=add(pow(v0,2),mul(I,v0,u),mul(c(2),x,u));
const D2=add(one,mul(c(4),I,v0,u),mul(c(8),x,sub(pow(v0,2),one),u),neg(mul(c(3),add(pow(v0,2),one),pow(u,2))),mul(c(8),I,x,v0,pow(u,2)),neg(mul(c(3),I,v0,pow(u,3))),mul(c(16),pow(x,2),pow(u,2)),neg(mul(c(6),x,pow(u,3))));
const N2=add(one,mul(I,v0,u),mul(c(2),x,sub(pow(v0,2),term(5,0,0,0,0,2)),u),mul(c(2),I,x,v0,pow(u,2)),mul(c(4),pow(x,2),pow(u,2)));
const p1=add(one,mul(I,u)),p2=add(one,mul(c(3),I,u),neg(mul(c(3),pow(u,2))));
const den=mul(p2,D2,p1,D1);
const num=add(mul(N2,p1,D1),neg(mul(c(3),v0,p2,D2)),mul(c(2),den));
const k=add(c(-12),mul(c(9),I,x),mul(c(3),pow(x,2)),mul(c(3),eta));
const diff=sub(num,mul(k,pow(u,2),den));
output.push("F numerator minus (-12+9i*lambda+3lambda^2+3eta)*u^2*den has no powers u^0,u^1,u^2: "+([...diff.keys()].every(k=>Number(k.split(",")[1])>=3)));
output.push("Substitute eta=i*lambda-lambda^2/2: k=-12+12i*lambda+3lambda^2/2.");

