// Reproduce with Node.js; no dependencies. Kappa**m is factored out.
// This same function was executed in functions.exec's JavaScript isolate.
function coefficientCheck004() {
  const abs = a => a < 0n ? -a : a;
  function gcd(a,b){a=abs(a);b=abs(b);while(b){const c=a%b;a=b;b=c;}return a;}
  function rat(n,d=1n){if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return {n:n/g,d:d/g};}
  const add=(a,b)=>rat(a.n*b.d+b.n*a.d,a.d*b.d);
  const mul=(a,b)=>rat(a.n*b.n,a.d*b.d);
  const eq=(a,b)=>a.n===b.n&&a.d===b.d;
  const str=a=>a.d===1n?String(a.n):String(a.n)+"/"+String(a.d);
  const nmax=16, j=[rat(1n)],h=[rat(0n)],q=[rat(0n)];
  for(let m=1;m<=nmax+1;m++){
    const mB=BigInt(m);
    j.push(mul(j[m-1],rat(-1n,mB*mB)));
    h.push(add(h[m-1],rat(1n,mB)));
    q.push(mul(h[m],j[m]));
  }
  const rows=[];
  for(let n=0;n<=nmax;n++){
    const nB=BigInt(n+1);
    const lj=add(mul(rat(nB*nB),j[n+1]),j[n]);
    const lq=add(mul(rat(nB*nB),q[n+1]),q[n]);
    const jp=mul(rat(nB),j[n+1]);
    if(!eq(lj,rat(0n)) || !eq(lq,jp)) throw Error("exact identity failed at "+n);
    rows.push({n,LJ_normalized_coefficient:str(lj),LQ_normalized_coefficient:str(lq),Jprime_normalized_coefficient:str(jp),exact:true});
  }
  const r2=mul(rat(-1n),j[1]);
  const quad=mul(rat(-1n),mul(rat(1n,2n),rat(1n,2n)));
  if(!eq(r2,rat(1n))||!eq(quad,rat(-1n,4n)))throw Error("sign/coefficient failure");
  return {method:"exact BigInt rational coefficient spot-check",physical_k_selected:false,range:[0,nmax],rows,normalized_first_r2log_coefficient:str(r2),outer_quadratic_coefficient:str(quad),scope:"finite exact algebra check only; not a theorem certificate"};
}
console.log(JSON.stringify(coefficientCheck004(), null, 2));

