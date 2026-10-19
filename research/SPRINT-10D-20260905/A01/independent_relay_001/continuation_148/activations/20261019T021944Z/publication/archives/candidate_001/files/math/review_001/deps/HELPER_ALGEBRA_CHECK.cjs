// C148 helper 001 v001. AUTHOR_RESEARCH. Exact BigInt polynomial checks only.
// No floating-point sampling, network calls, dependencies, or model calls.
'use strict';
const names = ['x','v','w','c','d','e','i','r','s','R'];
const n = names.length;
const zeroKey = Array(n).fill(0).join(',');
const C = value => new Map(BigInt(value) === 0n ? [] : [[zeroKey,BigInt(value)]]);
const V = name => { const p=Array(n).fill(0); p[names.indexOf(name)]=1; return new Map([[p.join(','),1n]]); };
const add = (...args) => { const out=new Map(); for(const p of args) for(const [k,a] of p) {const b=(out.get(k)||0n)+a; if(b)out.set(k,b);else out.delete(k);} return out; };
const scale = (p,a) => new Map([...p].map(([k,b])=>[k,b*BigInt(a)]).filter(([,b])=>b!==0n));
const neg = p=>scale(p,-1);
const mul = (...args) => args.reduce((a,b)=>{const out=new Map();for(const [ka,va]of a)for(const[kb,vb]of b){const ea=ka.split(',').map(Number),eb=kb.split(',').map(Number),k=ea.map((v,j)=>v+eb[j]).join(',');const u=(out.get(k)||0n)+va*vb;if(u)out.set(k,u);else out.delete(k);}return out;},C(1));
const pow = (p,k) => {let q=C(1);for(let j=0;j<k;j++)q=mul(q,p);return q;};
const sub = (a,b) => add(a,neg(b));
const diff = (p,name) => {const j=names.indexOf(name),out=new Map();for(const[k,a]of p){const v=k.split(',').map(Number);if(v[j]){const b=a*BigInt(v[j]);v[j]--;out.set(v.join(','),b);}}return out;};
const subst = (p,values) => {let out=C(0);for(const[k,a]of p){const ex=k.split(',').map(Number);let q=C(a);for(let j=0;j<n;j++)if(ex[j])q=mul(q,pow(values[names[j]]||V(names[j]),ex[j]));out=add(out,q);}return out;};
const reduceI = p => {const j=names.indexOf('i'),out=new Map();for(const[k,a]of p){const ex=k.split(',').map(Number);const b=(Math.floor(ex[j]/2)%2===0)?a:-a;ex[j]%=2;const key=ex.join(','),u=(out.get(key)||0n)+b;if(u)out.set(key,u);else out.delete(key);}return out;};
const dot=(a,b)=>add(...a.map((p,j)=>mul(p,b[j])));
const coords=['x','v','w'];
const jacApply=(field,vec)=>field.map(p=>add(...coords.map((name,j)=>mul(diff(p,name),vec[j]))));
const [x,v,w,c,d,e,i,r,s,R]=names.map(V);
const one=C(1),two=C(2);
const P=add(pow(x,4),pow(x,2),mul(c,add(pow(v,4),pow(w,4))),scale(mul(d,pow(v,3),w),4),scale(mul(e,pow(v,2),pow(w,2)),6),scale(mul(d,v,pow(w,3)),-4),pow(v,2),pow(w,2),C(-1));
const Px=diff(P,'x'),Pv=diff(P,'v'),Pw=diff(P,'w');
const Y=[x,v,w];
const B=[neg(Pw),C(0),Px];
const Z=B.map(p=>mul(add(one,x),p));
const opposite=p=>subst(p,{x:neg(x),v:neg(v),w:neg(w)});
const delta0=Y.map(p=>scale(p,2));
const delta1=Z.map(p=>sub(p,opposite(p)));
const acc=jacApply(Z,Z);
const delta2=acc.map(p=>sub(p,opposite(p)));
const qz=scale(dot(delta0,delta1),2);
const qzz=add(scale(dot(delta1,delta1),2),scale(dot(delta0,delta2),2));
// s denotes the exact original psi0 on w=0. W never differentiates in w.
const W=[neg(mul(s,Pv)),mul(s,Px),C(0)];
const lie=p=>add(...coords.map((name,j)=>mul(diff(p,name),W[j])));
const q0=scale(dot(Y,Y),4),qt=lie(q0),qtt=lie(qt),qtz=lie(qz);
const central=p=>reduceI(subst(p,{v:mul(i,r),w:C(0)}));
const event=p=>subst(central(p),{x:r});
const A=add(scale(pow(x,3),4),scale(x,2));
const pr=scale(mul(i,d,pow(r,3)),-4);
const Hr=sub(two,scale(mul(e,pow(r,2)),12));
const K=scale(mul(pow(r,4),sub(mul(add(scale(pow(r,2),2),one),add(one,scale(mul(e,add(one,pow(r,2))),6))),scale(mul(pow(d,2),pow(r,2),add(one,pow(r,2))),4))),16);
const outputs=[];
function check(label,actual,expected){const remainder=reduceI(sub(actual,expected));outputs.push({label,passed:remainder.size===0,remainder_terms:remainder.size});if(remainder.size)throw new Error(label+' failed: '+JSON.stringify([...remainder].map(([k,a])=>[k,a.toString()])));}
// Coordinate checks avoid using a bilinear square as a zero-vector test.
delta1.forEach((p,j)=>check('delta_prime_coordinate_'+j,p,scale(B[j],2)));
check('q_zeta central',central(qz),scale(mul(i,d,x,pow(r,3)),32));
check('q_zetazeta central',central(qzz),scale(add(pow(A,2),mul(add(one,pow(x,2)),pow(pr,2)),neg(mul(add(one,pow(x,2)),x,Hr,A))),8));
check('q_tau central',central(qt),scale(mul(i,s,x,r,add(pow(x,2),mul(c,pow(r,2)))),32));
check('q_tau event before (1+c)rho^4=1',event(qt),scale(mul(i,s,add(one,c),pow(r,4)),32));
check('q_tautau event with e=1-c',subst(event(qtt),{e:sub(one,c)}),scale(mul(pow(s,2),add(one,c),pow(r,4),add(two,mul(sub(one,c),pow(r,2)))),128));
check('q_tauzeta event',event(qtz),scale(mul(d,s,pow(r,4),add(two,mul(sub(C(3),c),pow(r,2)))),128));
check('q_zetazeta event = 2K2',event(qzz),scale(K,2));
const K_R=scale(mul(pow(R,2),sub(mul(add(scale(R,2),one),add(one,scale(mul(e,add(one,R)),6))),scale(mul(pow(d,2),R,add(one,R)),4))),16);
const LambdaRaw=sub(K_R,scale(mul(pow(d,2),pow(R,4),add(two,mul(sub(C(5),c),R))),64));
const LambdaFactored=scale(mul(pow(R,2),add(scale(R,2),one),add(one,scale(mul(e,add(one,R)),6),scale(mul(pow(d,2),pow(R,2)),-12))),16);
check('Lambda factorization modulo (1+c)R^2=1',sub(LambdaRaw,LambdaFactored),scale(mul(pow(d,2),pow(R,3),sub(mul(add(one,c),pow(R,2)),one)),64));
// Axis second pair Y=(-i rho,rho,0), c=1,e=d=0.
const axisSecond=p=>reduceI(subst(p,{x:neg(mul(i,r)),v:r,w:C(0),c:one,d:C(0),e:C(0)}));
check('axis second pair q_zeta',axisSecond(qz),C(0));
check('axis second pair q_zetazeta',axisSecond(qzz),scale(mul(pow(r,4),sub(one,scale(pow(r,2),2))),32));
console.log(JSON.stringify({evidence_class:'AUTHOR_RESEARCH',arithmetic:'BigInt exact polynomial arithmetic; no sampling',version:'v001',checks:outputs,all_passed:outputs.every(p=>p.passed)},null,2));
