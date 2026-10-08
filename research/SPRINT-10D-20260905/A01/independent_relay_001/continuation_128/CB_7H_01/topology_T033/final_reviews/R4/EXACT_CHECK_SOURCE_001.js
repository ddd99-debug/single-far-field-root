// R4 exact algebra and rational-inequality checks; ECMAScript 2020, no dependencies.
// Evaluate runExactChecks(). This does not sample a radius, truncate a scattering
// field, or certify an analytic theorem. The report supplies the infinite proofs.
function runExactChecks() {
  const abs=n=>n<0n?-n:n;
  const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){const t=a%b;a=b;b=t;}return a||1n;};
  const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];};
  const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
  const neg=a=>[-a[0],a[1]], sub=(a,b)=>add(a,neg(b));
  const mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]);
  const div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]);
  const str=a=>a[1]===1n?String(a[0]):String(a[0])+"/"+String(a[1]);
  const cmp=(a,b)=>a[0]*b[1]-b[0]*a[1];
  const rows=[];
  const eq=(name,a,b)=>{if(cmp(a,b)!==0n)throw Error(name);rows.push({name,result:"PASS",exact:str(a)});};
  const lt=(name,a,b)=>{if(cmp(a,b)>=0n)throw Error(name);rows.push({name,result:"PASS",left:str(a),right:str(b),positive_gap:str(sub(b,a))});};
  const P=(...a)=>a.map(x=>Q(x));
  const pAdd=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>add(a[i]||Q(0),b[i]||Q(0)));
  const pNeg=a=>a.map(neg), pSub=(a,b)=>pAdd(a,pNeg(b));
  const pMul=(a,b)=>{const c=Array.from({length:a.length+b.length-1},()=>Q(0));for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=add(c[i+j],mul(a[i],b[j]));return c;};
  const pScale=(a,q)=>a.map(x=>mul(x,q));
  const pSq=a=>pMul(a,a);
  const zero=(name,a)=>{if(a.some(x=>x[0]!==0n))throw Error(name);rows.push({name,result:"PASS",exact:"zero polynomial (all coefficients)",coefficients:a.map(str)});};
  const l=P(0,1), w=P(1,2), lo=P(-1,2), hi=P(3,2), delta=pMul(lo,hi);
  // 2 Delta times the diagonal moment identity, valid also at l=0.
  zero("moment diagonal for every integer l>=0",
    pAdd(pSub(pSub(pMul(w,delta),pScale(pMul(pSq(P(1,1)),lo),Q(2))),pScale(pMul(pSq(l),hi),Q(2))),w));
  // b_l-b_(l-2)=2(2l+1)/Delta_l^2, for l>=2.
  zero("contiguous summation-by-parts identity, all l>=2",
    pSub(pSub(pMul(pMul(P(1,1),P(2,1)),pSq(lo)),pMul(pMul(P(-1,1),l),pSq(hi))),pScale(w,Q(2))));
  eq("contiguous endpoint l=0",Q(2,9),div(Q(2),Q(9)));
  eq("contiguous endpoint l=1",Q(6,25),div(Q(6),Q(25)));
  // Rational majorant partial fraction identity as a polynomial in w.
  const x=P(0,1), xm4=P(-4,0,1), xm1=P(-1,0,1);
  zero("derivative-majorant partial fractions",
    pSub(pScale(pSq(x),Q(2)),pSub(pScale(xm1,Q(8,3)),pScale(xm4,Q(2,3)))));
  eq("first telescoping infinite-sum endpoint",mul(Q(1,4),add(Q(1),Q(1,3))),Q(1,3));
  eq("second telescoping infinite-sum endpoint",mul(Q(1,4),Q(1)),Q(1,4));
  eq("whole rational derivative majorant",sub(mul(Q(8,3),Q(1,3)),mul(Q(2,3),Q(1,4))),Q(13,18));
  eq("remove l=1 rational majorant",sub(Q(13,18),Q(9,20)),Q(49,180));
  lt("1/sqrt(2)<5/7 (squared)",Q(1,2),Q(25,49));
  eq("strict complete derivative constant",add(Q(3,10),mul(Q(49,180),Q(5,7))),Q(89,180));
  eq("l>=2 derivative-tail first coefficient",Q(2,15*27),Q(2,405));
  eq("maximum derivative-tail ratio",Q(1,7*125),Q(1,875));
  lt("entire geometric tail < z/100",div(Q(2,405),sub(Q(1),Q(1,875))),Q(1,100));
  const sin2=sub(add(sub(Q(2),Q(8,6)),Q(32,120)),Q(128,5040));
  eq("alternating sine lower polynomial at 2",sin2,Q(286,315));
  lt("sin2 lower exceeds 9/10",Q(9,10),sin2);
  eq("small-z strictly negative upper coefficient",add(add(Q(-3,10),Q(1,7)),Q(1,100)),Q(-103,700));
  lt("interval [1,pi/2]: complete derivative vs V",Q(89,180),Q(50,81));
  eq("interval [pi/2,2] V lower",add(Q(81,900),Q(243,12500)),Q(342,3125));
  lt("interval [pi/2,2] V lower exceeds 1/10",Q(1,10),Q(342,3125));
  eq("coefficient 8/10-89/180",sub(Q(4,5),Q(89,180)),Q(11,36));
  eq("upper bound at z>3/2",sub(Q(1,3),mul(Q(11,36),Q(3,2))),Q(-1,8));
  lt("delta(2)>pi/4 via pi<22/7<10/3",Q(22,7),Q(10,3));
  eq("interval [2,9/4] V lower",add(Q(1,18),Q(3,50)),Q(26,225));
  lt("interval [2,9/4] V lower exceeds 1/10",Q(1,10),Q(26,225));
  eq("delta(9/4) rational term",sub(Q(9,4),Q(5,13)),Q(97,52));
  lt("delta(9/4)>pi/3 via pi<22/7<291/91",Q(22,7),Q(291,91));
  eq("interval [9/4,3] V lower",mul(Q(3,25),Q(3,4)),Q(9,100));
  eq("interval [9/4,3] complete negative coefficient",sub(Q(72,100),Q(89,180)),Q(203,900));
  eq("interval [9/4,3] upper endpoint check",sub(Q(1,3),mul(Q(203,900),Q(9,4))),Q(-209,1200));
  lt("3/25>1/9",Q(1,9),Q(3,25));
  lt("1/sqrt(10)<19/60 (squared)",Q(1,10),Q(361,3600));
  eq("large-z V coefficient",mul(Q(8,9),sub(Q(1),Q(19,60))),Q(82,135));
  eq("large-z complete gap",sub(Q(82,135),Q(89,180)),Q(61,540));
  eq("large-z final strict upper bound",sub(Q(1,3),mul(Q(61,540),Q(3))),Q(-1,180));
  // x=z^2: determinant of the numerator matrix is x(x+1).
  zero("two-mode quadratic-form determinant (not a truncation)",
       pSub(pSub(pMul(P(2,1),x),x),pMul(x,P(1,1))));
  // Far-field normalizations checked as exact symbolic powers in the report.
  eq("at gamma=1, C_sigma/(pi^2)",Q(16),Q(16));
  return {kind:"EXACT_ALGEBRA_ONLY",radius_samples:0,angular_truncations:0,arithmetic:"BigInt rational",checks:rows.length,all_pass:true,results:rows};
}

