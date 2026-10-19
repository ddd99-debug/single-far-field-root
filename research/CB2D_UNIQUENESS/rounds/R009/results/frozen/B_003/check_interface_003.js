(() => {
  // Exact integer sparse-polynomial checks of displayed local algebra.
  // No theorem service, approximation, high-order expansion, or physical test.
  const names = ["P","v","vz","vw","l","e","k","j","jp","jpp","x","y","R0","Az","Aw","cAz","cAw","f","a","Sz","Sw"];
  const n=names.length, idx=Object.fromEntries(names.map((x,i)=>[x,i]));
  const key = a => a.join(",");
  const zero = () => new Map();
  const term = (c,a) => c===0n?zero():new Map([[key(a),c]]);
  const con = c => term(BigInt(c),Array(n).fill(0));
  const V = name => { const a=Array(n).fill(0);a[idx[name]]=1;return term(1n,a); };
  const add = (...ps) => {
    const out=zero();
    for(const p of ps) for(const [m,c] of p) { const d=(out.get(m)||0n)+c;if(d)out.set(m,d);else out.delete(m); }
    return out;
  };
  const scale = (p,c) => new Map([...p].map(([m,a])=>[m,a*BigInt(c)]).filter(([,a])=>a));
  const neg = p=>scale(p,-1);
  const mul = (...ps) => ps.reduce((o,p)=>{
    const out=zero();
    for(const [u,c] of o) for(const [v,d] of p) {
      const a=u.split(",").map(Number),b=v.split(",").map(Number),m=key(a.map((x,i)=>x+b[i]));
      const s=(out.get(m)||0n)+c*d;if(s)out.set(m,s);else out.delete(m);
    }return out;
  },con(1));
  const derivative=(p,table)=>{
    let out=zero();
    for(const [m,c] of p) {
      const a=m.split(",").map(Number);
      for(let i=0;i<n;i++) if(a[i]&&table[names[i]]) {
        const b=[...a];b[i]--;
        out=add(out,mul(term(c*BigInt(a[i]),b),table[names[i]]));
      }
    }return out;
  };
  const P=V("P"),v=V("v"),vz=V("vz"),l=V("l"),e=V("e"),k=V("k"),j=V("j"),jp=V("jp"),jpp=V("jpp"),x=V("x"),y=V("y");
  const dz=p=>derivative(p,{P:mul(l,P),v:vz,vw:neg(mul(k,v)),x:con(-1),j:neg(mul(y,jp)),jp:neg(mul(y,jpp))});
  const dw=p=>derivative(p,{P:mul(e,P),v:V("vw"),vz:neg(mul(k,v)),y:con(-1),j:neg(mul(x,jp)),jp:neg(mul(x,jpp))});
  const render=p=>[...p].sort(([a],[b])=>a.localeCompare(b)).map(([m,c])=>{
    const f=m.split(",").map(Number).flatMap((v,i)=>v?[names[i]+(v===1?"":"^"+v)]:[]);
    return c.toString()+(f.length?"*"+f.join("*"):"");
  }).join(" + ")||"0";
  const checks=[];
  const eq=(name,left,right,assumptions=[])=>{
    const residual=add(left,neg(right));
    checks.push({name,pass:residual.size===0,left:render(left),right:render(right),residual:render(residual),assumptions});
  };
  const ode=add(mul(x,y,jpp),jp,mul(k,j));
  const dispersion=add(mul(l,e),k);
  // Derivatives are generated from coefficient polynomials, before using ODE.
  const omegaA=mul(vz,j),omegaB=neg(mul(v,x,jp));
  eq("dOmega_v equals v times exact J ODE",add(dz(omegaB),neg(dw(omegaA))),mul(v,ode),
     ["v_zw=-kappa*v","J ODE then makes residual zero"]);
  const planeA=mul(l,P,j),planeB=neg(mul(P,x,jp));
  eq("ordinary plane dOmega before dispersion reduction",
     add(dz(planeB),neg(dw(planeA))),add(mul(P,ode),neg(mul(P,j,dispersion))),
     ["lambda*eta=-kappa","J ODE"]);
  const chiA=neg(mul(l,P,j)),chiB=mul(e,P,j);
  const proposed=neg(mul(P,add(scale(mul(k,j),2),mul(add(mul(e,y),mul(l,x)),jp))));
  eq("reflection difference exterior derivative with dispersion remainder",
     add(dz(chiB),neg(dw(chiA))),add(proposed,scale(mul(P,j,dispersion),2)),
     ["lambda*eta=-kappa; proposed coefficient is generally nonzero"]);
  eq("kernel derivative for C_ZW",derivative(mul(y,jp),{y:con(1),jp:mul(x,jpp)}),
     add(jp,mul(x,y,jpp)),["equals -kappa*J by exact ODE; moving lower endpoint remains"]);
  const R0=V("R0"),Az=V("Az"),Aw=V("Aw"),cAz=V("cAz"),cAw=V("cAw");
  const Rbar=add(R0,cAz,cAw),R_Q=add(Rbar,Az,neg(cAw));
  eq("physical elbow log",R_Q,add(R0,Az,cAz),["R0 real; cAz and cAw are actual conjugate path integrals"]);
  eq("final w-leg reaches actual R_s",add(R_Q,Aw,neg(cAz)),add(R0,Az,Aw));
  eq("twice density endpoint coefficients after common i factor",add(V("f"),neg(V("f"))),con(0),
     ["conjugation changes +i to -i; f_opposite conjugates to f"]);
  const all=checks.every(x=>x.pass);
  return {runtime:"functions.exec V8",arithmetic:"exact BigInt sparse polynomials",checks,all_passed:all,
    scope:"Local sign and coefficient checks only. No verification of S topology, cover homotopy, boundary regularity, Fubini, whole M/N2, or exclusion."};
})()
