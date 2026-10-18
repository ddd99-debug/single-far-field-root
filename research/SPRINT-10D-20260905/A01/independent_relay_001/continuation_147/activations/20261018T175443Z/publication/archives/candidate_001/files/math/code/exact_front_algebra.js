// Exact polynomial/rational checks; no floats, scans, or scattering computations.
const output = typeof text === "function" ? text : console.log;
const N=5, zero=()=>new Map(), key=a=>a.join(",");
const constant=v=>v===0n?zero():new Map([["0,0,0,0,0",v]]);
const variable=i=>{const a=Array(N).fill(0);a[i]=1;return new Map([[key(a),1n]]);};
function add(...pp){const q=zero();for(const p of pp)for(const[k,v]of p)q.set(k,(q.get(k)||0n)+v);for(const[k,v]of q)if(v===0n)q.delete(k);return q;}
function scale(p,c){return new Map([...p].filter(([,v])=>v*c!==0n).map(([k,v])=>[k,v*c]));}
const neg=p=>scale(p,-1n);
function mul(p,q){const out=zero();for(const[ka,va]of p)for(const[kb,vb]of q){const a=ka.split(",").map(Number),b=kb.split(",").map(Number);const k=key(a.map((v,i)=>v+b[i]));out.set(k,(out.get(k)||0n)+va*vb);}for(const[k,v]of out)if(v===0n)out.delete(k);return out;}
function pow(p,n){let q=constant(1n);for(let j=0;j<n;j++)q=mul(q,p);return q;}
function diff(p,i){const q=zero();for(const[k,v]of p){const a=k.split(",").map(Number);if(a[i]){const c=BigInt(a[i]);a[i]--;q.set(key(a),v*c);}}return q;}
function equal(label,a,b){if(add(a,neg(b)).size)throw Error(label);output(label+": exact identity PASS");}
const[x,b,m,c,t]=Array.from({length:N},(_,i)=>variable(i));
const f=z=>add(pow(z,4),pow(z,2));
const g=z=>add(mul(c,pow(z,4)),neg(mul(add(scale(m,6n),constant(1n)),pow(z,2))));
const Px=add(scale(pow(x,3),4n),scale(x,2n));
const NN=add(mul(add(scale(m,12n),constant(2n)),b),neg(scale(mul(c,pow(b,3)),4n)));
const J=add(neg(add(Px,NN)),scale(mul(add(pow(x,2),neg(m),mul(c,pow(b,2))),t),6n),scale(mul(add(mul(c,b),neg(x)),pow(t,2)),4n),mul(add(constant(1n),c),pow(t,3)));
equal("Negative radial-null factorization",add(f(add(x,neg(t))),g(add(b,t)),neg(f(x)),neg(g(b))),mul(t,J));
const r=add(x,neg(b));
const lower=add(scale(add(pow(r,2),neg(m)),6n),scale(mul(r,b),4n),mul(add(constant(-2n),scale(c,14n)),pow(b,2)));
const remainder=add(scale(mul(add(r,mul(add(constant(1n),neg(c)),b)),add(b,neg(t))),8n),scale(mul(add(constant(1n),c),pow(t,2)),3n));
equal("J derivative minus the lower bound",add(diff(J,4),neg(lower)),remainder);
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
function Q(n,d=1n){if(d<0n){n=-n;d=-d;}const v=gcd(n,d);return[n/v,d/v];}
const qa=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const qm=(a,b)=>Q(a[0]*b[0],a[1]*b[1]);
const qs=(a,b)=>qa(a,[-b[0],b[1]]);
const qp=(a,n)=>{let q=Q(1n);for(let j=0;j<n;j++)q=qm(q,a);return q;};
const lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
const assert=(b,s)=>{if(!b)throw Error(s);};
const bb=Q(4n,5n),xx=Q(7n,8n),ss=Q(769n,625n);
assert(lt(qa(qp(bb,4),qp(bb,2)),ss)&&lt(ss,qa(qp(xx,4),qp(xx,2))),"root bracket");
const nv=qs(qm(Q(2n),bb),qm(Q(4n),qp(bb,3)));
const jlb=qa(qa(qm(Q(-4n),qp(xx,3)),qm(Q(3n),qp(xx,2))),qa(qm(Q(-3n),xx),Q(1709n,500n)));
assert(nv[0]===-56n&&nv[1]===125n,"N");
assert(jlb[0]===6563n&&jlb[1]===16000n,"J lower bound");
assert(lt(Q(1n,2n),qp(bb,2)),"null radius below b");
output("Finite hostile geometry: 4/5 < x_* < 7/8 PASS");
output("N = -56/125; J(1/2) > 6563/16000 > 0 PASS");
output("sqrt(2) tau_n < B_* follows from 1/2 < 16/25 PASS");
equal("Complete-slice scaled margin",add(scale(pow(x,2),32n),constant(-1n),scale(pow(x,2),-12n)),add(scale(pow(x,2),20n),constant(-1n)));
output("Scope: author exact algebra only; no independent acceptance or new middle arrival.");

