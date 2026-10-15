// Run with a JavaScript runtime supporting BigInt, e.g. node exact_recurrence_check.js
function runExactCheck(){
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){const t=a%b;a=b;b=t;}return a;};
  const rat=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g];};
  const ra=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
  const rm=(a,b)=>rat(a[0]*b[0],a[1]*b[1]);
  const rn=a=>[-a[0],a[1]];
  const zero=[rat(0),rat(0)],one=[rat(1),rat(0)],ii=[rat(0),rat(1)];
  const ga=(a,b)=>[ra(a[0],b[0]),ra(a[1],b[1])];
  const gm=(a,b)=>[ra(rm(a[0],b[0]),rn(rm(a[1],b[1]))),ra(rm(a[0],b[1]),rm(a[1],b[0]))];
  const iszero=a=>a[0][0]===0n&&a[1][0]===0n;
  const scale=(p,a)=>new Map([...p].map(([e,v])=>[e,gm(v,a)]).filter(([,v])=>!iszero(v)));
  const plus=(...ps)=>{const o=new Map();for(const p of ps)for(const[e,v]of p)o.set(e,ga(o.get(e)||zero,v));return new Map([...o].filter(([,v])=>!iszero(v)));};
  const diff=p=>new Map([...p].filter(([e])=>e!==0).map(([e,v])=>[e-1,gm(v,[rat(e),rat(0)])]));
  const fac=n=>{let r=1n;for(let j=2;j<=n;j++)r*=BigInt(j);return r;};
  const poly=l=>{const o=new Map();let ip=one;for(let m=0;m<=l;m++){const a=rat(fac(l+m),(2n**BigInt(m))*fac(m)*fac(l-m));o.set(-m-1,gm([a,rat(0)],ip));ip=gm(ip,ii);}return o;};
  const coeffs=l=>{const c=new Map([[l,ra(rat(l*l,(2*l+1)*(2*l-1)),rat((l+1)**2,(2*l+1)*(2*l+3)))],[l+2,rat((l+1)*(l+2),(2*l+1)*(2*l+3))]]);if(l>=2)c.set(l-2,rat(l*(l-1),(2*l+1)*(2*l-1)));return c;};
  const checks=[];
  for(let l=0;l<=12;l++){
    const p=poly(l);
    const lhs=plus(diff(diff(p)),scale(diff(p),[rat(0),rat(2)]),scale(p,[rat(-1),rat(0)]));
    const residual=plus(lhs,...[...coeffs(l)].map(([m,a])=>scale(poly(m),[a,rat(0)])));
    if(residual.size)throw Error("nonzero exact residual at degree "+l);
    checks.push({degree:l,all_gaussian_rational_coefficients_zero:true});
  }
  return {arithmetic:"exact BigInt rational pairs; no floating point",identity:"J_l'' + sum_m V_ml J_m = 0 at q=1 before orthonormal rescaling",scope:"finite sign/index check only; all-degree proof is PROOF.md Lemma 2.1",checks};
}
console.log(JSON.stringify(runExactCheck(),null,2));

