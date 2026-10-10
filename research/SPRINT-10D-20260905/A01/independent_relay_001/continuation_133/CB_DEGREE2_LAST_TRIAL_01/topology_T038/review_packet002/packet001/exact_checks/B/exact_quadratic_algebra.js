function exactComputation(){
  const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d;}const gcd=(a,b)=>b?gcd(b,a%b):a;const g=gcd(n<0n?-n:n,d);return [n/g,d/g];};
  const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]);
  const trim=a=>{while(a.length>1&&a.at(-1)[0]===0n)a.pop();return a;};
  const pa=(a,b)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>add(a[i]||Q(0),b[i]||Q(0))));
  const ps=(a,k)=>trim(a.map(t=>mul(t,Q(k))));
  const pm=(a,b)=>{let r=Array.from({length:a.length+b.length-1},()=>Q(0));a.forEach((v,i)=>b.forEach((w,j)=>r[i+j]=add(r[i+j],mul(v,w))));return trim(r);};
  const pp=(a,n)=>{let r=[Q(1)];for(let i=0;i<n;i++)r=pm(r,a);return r;};
  const pd=(a,b)=>{a=a.slice();const r=Array.from({length:Math.max(1,a.length-b.length+1)},()=>Q(0));while(a.length>=b.length&&a.some(t=>t[0]!==0n)){const shift=a.length-b.length,k=div(a.at(-1),b.at(-1));r[shift]=add(r[shift],k);const sub=Array.from({length:shift},()=>Q(0)).concat(b.map(t=>neg(mul(t,k))));a=pa(a,sub);}if(a.some(t=>t[0]!==0n))throw Error("nonzero remainder");return trim(r);};
  const p=arr=>arr.map(x=>Q(x)),fmt=q=>q[1]===1n?String(q[0]):`${q[0]}/${q[1]}`;
  const den=ps(pm(pm(p([1,2]),p([3,2])),p([-1,2])),2);
  const moments={};
  for(let m=1;m<=6;m++){
    const np=pm(pm(pm(p([1,1]),p([2,1])),p([-1,2])),pp(p([3,2]),m));
    const nm=pm(pm(pm(p([0,1]),p([-1,1])),p([3,2])),pp(p([1,-2]),m));
    let poly=pd(ps(pa(np,nm),3),den), cs=Array.from({length:m+1},()=>Q(0));
    while(poly.some(t=>t[0]!==0n)){
      if((poly.length-1)%2)throw Error("not polynomial in j(j+1)");
      const r=(poly.length-1)/2,k=poly.at(-1);cs[r]=mul(k,Q(2n**BigInt(r)));
      poly=pa(poly,pp(p([0,1,1]),r).map(t=>neg(mul(k,t))));
    }
    moments[m]=trim(cs).map(fmt);
  }
  const x=2n**36n;
  const comparison=3888n*x>20000000000000n;
  if(!comparison)throw Error("comparison failed");
  return {
    E2_moments_coefficients_ascending_c_equals_jj1_over2:moments,
    C36_factor:"157985/4",
    CQ_coefficients_ascending_exp36:["4816210","2222279895/2","374388903375/4"],
    CB_coefficients_ascending_exp36:["9","219","216","3888"],
    upper_CQ:"CQ < 200000000000*x^2 for x=exp(36)>1",
    lower_CB:"CB>3888*x^3",
    exact_integer_comparison:{lhs:String(3888n*x),rhs:"20000000000000",strict:comparison},
    conclusion:"CQ < CB/100 at x=exp(36)>2^36",
    numerical_scattering:false
  };
}
console.log(JSON.stringify(exactComputation(),null,2));

