/* Exact integer polynomial check; evaluate this expression in JavaScript.
   Fermi jets through r^3 suffice for traces of T^2 U and its first normal derivative.
   Coefficients are integers because U is multiplied by 6. No numerical sampling. */
(() => {
  const names=['a','b','c','cp','cpp','k','q','qp','qpp','qppp','r','i'];
  const N=names.length, ri=names.indexOf('r');
  const unit=()=>Array(N).fill(0);
  const atom=(n)=>{const v=unit();v[names.indexOf(n)]=1;return new Map([[v.join(','),1]]);};
  const cons=(n)=>new Map(n?[[unit().join(','),n]]:[]);
  const add=(...ps)=>{const out=new Map();for(const p of ps)for(const [key,x] of p){const y=(out.get(key)||0)+x;if(!Number.isSafeInteger(y))throw Error('nonexact');if(y)out.set(key,y);else out.delete(key);}return out;};
  const mul=(p,q)=>{let out=cons(0);for(const [u,x] of p)for(const [v,y] of q){const a=u.split(',').map(Number),b=v.split(',').map(Number);const z=x*y;if(!Number.isSafeInteger(z))throw Error('nonexact');out=add(out,new Map([[a.map((e,j)=>e+b[j]).join(','),z]]));}return out;};
  const neg=p=>mul(cons(-1),p), sub=(p,q)=>add(p,neg(q));
  const prod=(...ps)=>ps.reduce(mul,cons(1)), pow=(p,n)=>Array(n).fill(p).reduce(mul,cons(1));
  const d=(p,n)=>{const j=names.indexOf(n),out=new Map();for(const [key,x] of p){const v=key.split(',').map(Number),m=v[j];if(m){v[j]--;out.set(v.join(','),x*m);}}return out;};
  const v=Object.fromEntries(names.map(n=>[n,atom(n)]));
  const dsRules={a:prod(v.c,v.b),b:neg(prod(v.c,v.a)),c:v.cp,cp:v.cpp,q:v.qp,qp:v.qpp,qpp:v.qppp};
  const ds=p=>add(...Object.entries(dsRules).map(([n,dn])=>prod(d(p,n),dn)));
  const trunc=(p,n)=>new Map([...p].filter(([key])=>Number(key.split(',')[ri])<=n));
  const coeff=(p,n)=>{const out=new Map();for(const [key,x] of p){const u=key.split(',').map(Number);if(u[ri]===n){u[ri]=0;out.set(u.join(','),x);}}return out;};
  const inv=add(cons(1),neg(prod(v.c,v.r)),prod(pow(v.c,2),pow(v.r,2)));
  const T=(p,n)=>trunc(add(prod(v.a,d(p,'r')),prod(v.b,inv,ds(p)),neg(prod(v.i,v.k,p))),n);
  const U6=add(prod(cons(6),v.r,v.q),neg(prod(cons(3),pow(v.r,2),v.c,v.q)),
    prod(pow(v.r,3),sub(prod(sub(prod(cons(2),pow(v.c,2)),pow(v.k,2)),v.q),v.qpp)));
  const V6=T(U6,2), W6=T(V6,1);
  const g1=prod(v.a,v.q),h1=add(prod(v.b,v.qp),neg(prod(v.c,v.a,v.q)),neg(prod(v.i,v.k,v.q)));
  const g2=add(prod(cons(2),v.a,v.b,v.qp),prod(add(prod(v.c,sub(pow(v.b,2),pow(v.a,2))),neg(prod(cons(2),v.i,v.k,v.a))),v.q));
  const h2=add(prod(sub(pow(v.b,2),pow(v.a,2)),v.qpp),
    prod(add(neg(prod(cons(6),v.a,v.b,v.c)),neg(prod(cons(2),v.i,v.k,v.b))),v.qp),
    prod(add(prod(cons(2),pow(v.c,2),sub(pow(v.a,2),pow(v.b,2))),
      neg(prod(pow(v.k,2),add(pow(v.a,2),cons(1)))),
      neg(prod(cons(2),v.a,v.b,v.cp)),prod(cons(2),v.i,v.k,v.c,v.a)),v.q));
  function reduce(p){
    let out=cons(0);const ai=names.indexOf('a'),ii=names.indexOf('i');
    for(const [key,x] of p){
      const u=key.split(',').map(Number), na=Math.floor(u[ai]/2), ni=Math.floor(u[ii]/2);
      u[ai]%=2;u[ii]%=2;
      const base=new Map([[u.join(','),x*(ni%2?-1:1)]]);
      out=add(out,prod(base,pow(sub(cons(1),pow(v.b,2)),na)));
    }return out;
  }
  const checks={};
  for(const [label,actual,expected] of [
    ['first_trace',coeff(V6,0),g1],['first_normal_trace',coeff(V6,1),h1],
    ['second_trace',coeff(W6,0),g2],['second_normal_trace',coeff(W6,1),h2]]){
    const residual=reduce(sub(actual,prod(cons(6),expected)));
    checks[label]={nonzero_coefficient_count:residual.size,residual:[...residual]};
  }
  if(Object.values(checks).some(x=>x.nonzero_coefficient_count))throw Error(JSON.stringify(checks));
  return {runtime:'functions.exec JavaScript V8',arithmetic:'exact safe integers; formal polynomial quotient i^2=-1,a^2+b^2=1',checks,result:'PASS',scope:'Boundary-jet algebra only; no N2/M/scattering or verification-service certificate'};
})()
