function finalExactChecks(){
  const add=(...es)=>{const r={};for(const e of es)for(const [k,v] of Object.entries(e)){const w=r[k]||[0,0];const a=[w[0]+v[0],w[1]+v[1]];if(a[0]||a[1])r[k]=a;else delete r[k];}return r;};
  const scale=(e,re,im=0,h=0,pre="")=>Object.fromEntries(Object.entries(e).map(([k,v])=>{const [n,w]=k.split("|");return [`${Number(n)+h}|${pre}${w}`,[re*v[0]-im*v[1],re*v[1]+im*v[0]]];}));
  const f=(e,n=1)=>scale(e,1,0,0,"f".repeat(n));
  const S=e=>scale(e,1,0,0,"S"),L=e=>scale(e,1,0,0,"L");
  const T=e=>add(scale(e,0,1),scale(e,-1,0,1),S(e));
  const R2=e=>add(scale(e,-1),scale(T(e),-2,0,1),scale(L(e),2,0,2));
  const Q={"0|Q":[1,0]},W1=scale(f(Q),-1),W2=add(scale(f(Q,2),0,1),f(S(f(Q))));
  const U3=add(scale(Q,-1),scale(L(Q),2,0,2),scale(Q,6,0,2));
  const lhs=add(scale(f(T(W2)),-6),scale(f(R2(W1),2),-3),scale(f(U3,3),-1));
  const rhs=add(scale(f(Q,3),4),scale(f(S(f(Q)),2),0,-6),scale(f(S(f(Q,2))),0,-6),scale(f(S(f(S(f(Q))))),-6),scale(f(L(f(Q)),2),6,0,2),scale(f(L(Q),3),-2,0,2));
  const diff=add(lhs,scale(rhs,-1));if(Object.keys(diff).length)throw Error("cubic identity failed");
  const ten=n=>10n**BigInt(n),eleven=n=>11n**BigInt(n),four=n=>4n**BigInt(n);
  const comparisons={
    CQ_less_1e43:200000000000n*eleven(72)<ten(43)*four(72),
    C3_less_1e40:66400n*eleven(80)+35550n*four(80)<3n*ten(40)*four(80),
    S80_less_1e41:541040n*eleven(80)<3n*ten(41)*four(80),
    frozen_a_greater_1e50:1492992n*(8n**108n)>ten(50)*(3n**108n),
    reciprocal_threshold_less_1e50:1880n*four(36)+315970n*eleven(36)<4n*ten(50)*four(36),
    CQ_less_old_CB_over_100:3888n*(2n**36n)>20000000000000n,
    cubic_coarse_payment_less_1e8:2560000n*ten(8)<497664n*3n*(2n**28n),
    R4_correct:8n*(48n**4n)===42467328n
  };
  if(Object.values(comparisons).some(v=>!v))throw Error("failed comparison");
  return {
    arithmetic:"Exact integer arithmetic, ordered noncommuting words; no PDE approximation",
    cubic_identity_six_times_LHS:lhs,cubic_identity_six_times_RHS:rhs,
    cubic_identity_difference:diff,
    convention:"L=-Delta_S2/2; h=1/a; f,S,L are NONCOMMUTING; Q terminal source",
    comparisons,
    execution_scope:"functions.exec V8 isolate, no subprocess, network or filesystem read"
  };
}
console.log(JSON.stringify(finalExactChecks(),null,2));

