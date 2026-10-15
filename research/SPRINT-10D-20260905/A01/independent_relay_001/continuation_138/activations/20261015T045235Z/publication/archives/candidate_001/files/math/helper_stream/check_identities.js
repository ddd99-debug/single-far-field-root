/* Exact integer/rational algebra only; no scattering samples or parameter search.
   Load this file and call runStreamIdentityChecks(). Finite checks do not
   replace the all-degree derivations in RESULT.md. */
function runStreamIdentityChecks(n = 16) {
  function fact(k) { let v=1n; for(let j=2;j<=k;j++) v*=BigInt(j); return v; }
  function add(a,b) {
    const c=Array(Math.max(a.length,b.length)).fill(0n);
    a.forEach((v,j)=>c[j]+=v); b.forEach((v,j)=>c[j]+=v); return c;
  }
  function neg(a) { return a.map(x=>-x); }
  function mul(a,b) {
    const c=Array(a.length+b.length-1).fill(0n);
    a.forEach((v,j)=>b.forEach((w,k)=>c[j+k]+=v*w)); return c;
  }
  function der(a) { return a.slice(1).map((v,j)=>BigInt(j+1)*v); }
  function gcd(a,b) {
    if(a<0n) a=-a; if(b<0n) b=-b;
    while(b) { const r=a%b; a=b; b=r; } return a;
  }
  function plusRat(a,b) {
    const num=a[0]*b[1]+b[0]*a[1], den=a[1]*b[1], g=gcd(num,den);
    return [num/g,den/g];
  }
  function integ(a) {
    let v=[0n,1n];
    for(let j=0;j<a.length;j+=2) v=plusRat(v,[2n*a[j],BigInt(j+1)]);
    return v;
  }
  function equalPoly(a,b) {
    for(let j=0;j<Math.max(a.length,b.length);j++)
      if((a[j]||0n)!==(b[j]||0n)) return false;
    return true;
  }
  function assert(ok,what) { if(!ok) throw new Error(what); }
  function leg(l) {
    // 2^l P_l(x), with exact integer coefficients.
    const p=Array(l+1).fill(0n);
    for(let m=0;m<=Math.floor(l/2);m++) {
      const num=fact(2*l-2*m), den=fact(m)*fact(l-m)*fact(l-2*m);
      assert(num%den===0n,"Legendre divisibility");
      p[l-2*m]=(m%2?-1n:1n)*num/den;
    }
    return p;
  }
  function hp(l) {
    const re=Array(l+1).fill(0n), im=Array(l+1).fill(0n);
    for(let m=0;m<=l;m++) {
      const num=fact(l+m), den=fact(m)*fact(l-m)*(2n**BigInt(m));
      assert(num%den===0n,"Hankel divisibility");
      const c=num/den;
      if(m%2) im[m]=((m-1)/2%2?-1n:1n)*c;
      else re[m]=(m/2%2?-1n:1n)*c;
    }
    return [re,im];
  }
  function am(l,m) {
    const num=fact(2*m)*fact(l+m);
    const den=(4n**BigInt(m))*fact(m)**2n*fact(l-m);
    assert(num%den===0n,"Modulus divisibility");
    return num/den;
  }
  const p=Array.from({length:n+1},(_,l)=>leg(l));
  let angular=0, moduli=0, cross=0;
  for(let l=0;l<n;l++) for(let m=l+1;m<=n;m++) {
    const w=add(mul(p[l],der(p[m])),neg(mul(der(p[l]),p[m])));
    const v=integ(mul([1n,0n,-1n],w));
    const target=m===l+1
      ? [4n*BigInt(l+1)**2n*(2n**BigInt(l+m)),BigInt((2*l+1)*(2*l+3))]
      : [0n,1n];
    assert(v[0]*target[1]===target[0]*v[1],"Angular pair "+l+","+m);
    angular++;
  }
  for(let l=0;l<=n;l++) {
    const [re,im]=hp(l), d=add(mul(re,re),mul(im,im));
    const wanted=Array(2*l+1).fill(0n);
    for(let m=0;m<=l;m++) {
      wanted[2*m]=am(l,m);
      assert(wanted[2*m]>0n,"Positive modulus coefficient");
      if(m) assert(2n*BigInt(m)*am(l,m)===
        BigInt((2*m-1)*(l*(l+1)-m*(m-1)))*am(l,m-1),"ODE recurrence");
    }
    assert(equalPoly(d,wanted),"Modulus "+l); moduli++;
    const [rn,inn]=hp(l+1);
    const k=add(mul(re,inn),neg(mul(im,rn)));
    const wantK=Array(2*l+2).fill(0n);
    for(let m=0;m<=l;m++) wantK[2*m+1]=BigInt(l+m+1)*am(l,m);
    assert(equalPoly(k,wantK),"Adjacent product "+l); cross++;
  }
  return {
    status:"all_exact_algebra_checks_passed",
    max_legendre_degree:n,
    angular_pair_checks:angular,
    hankel_modulus_checks:moduli,
    adjacent_hankel_real_product_checks:cross,
    arithmetic:"JavaScript BigInt integers and reduced rational pairs",
    scope:"finite algebra checks only; all-degree derivations are in RESULT.md",
    parameter_search:false,
    scattering_values_computed:false
  };
}

