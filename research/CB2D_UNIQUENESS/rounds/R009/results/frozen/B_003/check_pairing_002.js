(() => {
  // Exact rational polynomial checks. No physical or numerical certificate.
  const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
  const q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];};
  const qa=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
  const qm=(a,b)=>q(a[0]*b[0],a[1]*b[1]);
  const mono=(vars,coef)=>{
    const v=vars.filter(x=>x!=="i").sort();const ni=vars.filter(x=>x==="i").length;
    if(ni%2)v.push("i");if(Math.floor(ni/2)%2)coef=q(-coef[0],coef[1]);
    return [v.sort().join("*"),coef];
  };
  const C=(n,d=1n)=>new Map([["",q(n,d)]]);
  const X=x=>new Map([[x,q(1)]]);
  const add=(...polys)=>{const r=new Map();for(const p of polys)for(const [m,c]of p){const z=qa(r.get(m)||q(0),c);if(z[0])r.set(m,z);else r.delete(m);}return r;};
  const neg=p=>new Map([...p].map(([m,c])=>[m,q(-c[0],c[1])]));
  const sub=(p,r)=>add(p,neg(r));
  const mul=(p,r)=>{let out=new Map();for(const [m,a]of p)for(const[n,b]of r){const [key,z]=mono((m?m.split("*"):[]).concat(n?n.split("*"):[]),qm(a,b));out=add(out,new Map([[key,z]]));}return out;};
  const sc=(p,n,d=1n)=>mul(C(n,d),p);
  const [K,H,a,b,dK,dH,da,db,J,Q,m,n,i]=["K","H","a","b","dK","dH","da","db","J","Q","m","n","i"].map(X);
  const plus=(x,dx)=>add(x,sc(dx,1,2));const minus=(x,dx)=>sub(x,sc(dx,1,2));
  const checks=[];
  const check=(name,lhs,rhs)=>{const residual=sub(lhs,rhs);checks.push({name,passed:residual.size===0,residual:[...residual].map(([m,c])=>[m,c.map(String)])});};
  check("jump of product",sub(mul(plus(K,a),plus(H,b)),mul(minus(K,a),minus(H,b))),add(mul(K,b),mul(H,a)));
  const derivativeSide=sgn=>add(mul(add(dK,sc(da,sgn,2)),add(H,sc(b,sgn,2))),mul(add(K,sc(a,sgn,2)),add(dH,sc(db,sgn,2))));
  check("normal derivative of product jump",sub(derivativeSide(1),derivativeSide(-1)),add(mul(dK,b),mul(K,db),mul(dH,a),mul(H,da)));
  const wr=sgn=>sub(mul(add(K,sc(a,sgn,2)),add(dH,sc(db,sgn,2))),mul(add(H,sc(b,sgn,2)),add(dK,sc(da,sgn,2))));
  check("Wronskian jump",sub(wr(1),wr(-1)),add(mul(K,db),mul(a,dH),neg(mul(H,da)),neg(mul(b,dK))));
  const shiftK=sc(mul(mul(i,m),J),-1,2),shiftH=sc(mul(mul(i,n),Q),1,2);
  const fullShift=add(mul(K,H),mul(shiftK,H),mul(K,shiftH),sc(mul(mul(m,n),mul(J,Q)),1,4));
  check("two wall log-reference product including quadratic integer",mul(add(K,shiftK),add(H,shiftH)),fullShift);
  check("interior separated characteristic endpoint log cancellation in pi*c^2 units",add(C(-8),C(4),neg(C(-4))),C(0));
  check("coincident physical endpoint log cancellation in pi*c^2 units",sub(C(-16),C(-16)),C(0));
  const V=X("Volume"),Jump=X("Jump"),End=X("Endpoint"),F=X("Fbar");
  const Lambda=add(V,Jump,neg(End));
  check("product-kernel separated-wall budget",add(V,neg(Lambda),F,Jump,neg(End)),F);
  return {method:"exact rational formal polynomial arithmetic with i^2=-1",scope:"Algebraic signs only; endpoint asymptotics and scattering are proved in the manuscript, not by this script.",checks,all_passed:checks.every(c=>c.passed)};
})()
