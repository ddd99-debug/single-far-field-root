"use strict";
// Exact counterpart of the preserved Python script. Uses Node built-ins only.
const fs = require("node:fs");
const path = require("node:path");
function gcd(a,b) { a=a<0n?-a:a; b=b<0n?-b:b; while(b){[a,b]=[b,a%b];} return a; }
class Q {
  constructor(n,d=1n) { n=BigInt(n);d=BigInt(d); if(d===0n)throw Error("zero denominator");
    if(d<0n){n=-n;d=-d;}const g=gcd(n,d);this.n=n/g;this.d=d/g; }
  add(b){b=q(b);return new Q(this.n*b.d+b.n*this.d,this.d*b.d);}
  sub(b){b=q(b);return new Q(this.n*b.d-b.n*this.d,this.d*b.d);}
  mul(b){b=q(b);return new Q(this.n*b.n,this.d*b.d);}
  div(b){b=q(b);return new Q(this.n*b.d,this.d*b.n);}
  pow(m){return new Q(this.n**BigInt(m),this.d**BigInt(m));}
  cmp(b){b=q(b);const v=this.n*b.d-b.n*this.d;return v<0n?-1:v>0n?1:0;}
  toString(){return `${this.n}/${this.d}`;}
}
const q=(x,d)=>x instanceof Q?x:new Q(x,d);
const assert=(v,msg)=>{if(!v)throw Error(msg);};
const fac=[1n];for(let i=1;i<=32;i++)fac.push(fac[i-1]*BigInt(i));
function choose(n,k){return fac[n]/fac[k]/fac[n-k];}
function sum(xs){return xs.reduce((a,b)=>a.add(b),q(0));}
function bernstein(p,l,r) {
  const n=p.length-1, width=r.sub(l);
  const c=Array.from({length:n+1},(_,j)=>sum(
    Array.from({length:n-j+1},(_,k)=>{const m=j+k;
      return p[m].mul(choose(m,j)).mul(l.pow(m-j)).mul(width.pow(j));})));
  return Array.from({length:n+1},(_,i)=>sum(
    Array.from({length:i+1},(_,j)=>c[j].mul(q(choose(i,j),choose(n,j))))));
}
function certify(p,l,r,sign,depth=0){
  const b=bernstein(p,l,r);
  const lo=b.reduce((a,v)=>a.cmp(v)<0?a:v),hi=b.reduce((a,v)=>a.cmp(v)>0?a:v);
  if(sign===1?lo.cmp(0)>0:hi.cmp(0)<0)return [{
    left:l.toString(),right:r.toString(),min_bernstein:lo.toString(),
    max_bernstein:hi.toString(),bernstein:b.map(String),strict_sign:sign,depth}];
  assert(depth<30,"Unresolved interval: no conclusion is permitted");
  const m=l.add(r).div(2);
  return [...certify(p,l,m,sign,depth+1),...certify(p,m,r,sign,depth+1)];
}
const common=[q(0)];
for(let m=1;m<=30;m++)common.push(q((m%2===0?1n:-1n)*(2n-4n**BigInt(m)),fac[m]**2n));
const lower=[...common,q(-2n,fac[31]**2n)];
const upper=[...common,q(4n**31n,fac[31]**2n)];
const positive=certify(lower,q(9,16),q(49,64),1);
const negative=certify(upper,q(1),q(25,4),-1);
const N=10, log2lo=sum(Array.from({length:N},(_,j)=>q(1,3).pow(2*j+1).div(2*j+1))).mul(2);
const log2hi=log2lo.add(q(1,3).pow(2*N+1).mul(2).div(q(2*N+1).mul(q(1).sub(q(1,9)))));
const H32=sum(Array.from({length:32},(_,j)=>q(1,j+1)));
const glo=H32.sub(log2hi.mul(5)).sub(q(1,32)), ghi=H32.sub(log2lo.mul(5));
assert(glo.cmp(q(1,2))>0 && ghi.cmp(q(3,5))<0 && glo.cmp(ghi)<0,"gamma bounds");
const t=q(49,64);
const jlo=q(1).sub(t).add(t.pow(2).div(4)).sub(t.pow(3).div(36));
const slo=t.sub(t.pow(2).mul(q(3,8))).add(t.pow(3).mul(q(11,216))).sub(t.pow(4).mul(q(25,6912)));
const ylo=q(7,11).mul(jlo.div(3).add(slo));
assert(jlo.cmp(0)>0,"J lower positive");
assert(ylo.cmp(q(7,16))>0,"Y lower bound");
const derivativeFloor=q(1).sub(q(1,5)).sub(q(13,20)).sub(q(25,864));
assert(derivativeFloor.cmp(q(523,4320))===0 && derivativeFloor.cmp(0)>0,"derivative bound");
assert(q(4,21).cmp(q(49,256))<0,"square-root comparison");
const cert={
  arithmetic:"BigInt reduced rational arithmetic only; no floating-point special functions",
  J_lower_degree:31,J_upper_degree:30,
  lower_polynomial_coefficients:lower.map(String),
  upper_polynomial_coefficients:upper.map(String),
  positive_intervals:positive,negative_intervals:negative,
  gamma:{lower:glo.toString(),upper:ghi.toString(),
         log2_lower:log2lo.toString(),log2_upper:log2hi.toString()},
  Y0_at_7_over_4_lower:ylo.toString(),
  Y0_at_7_over_4_margin_above_7_over_16:ylo.sub(q(7,16)).toString(),
  scaled_Y0_derivative_lower:derivativeFloor.toString(),
  assertions_passed:true
};
fs.writeFileSync(path.join(__dirname,"certificate_002.json"),JSON.stringify(cert,null,2)+"\n");
console.log("Exact rational certificate: PASS");
console.log("Positive Delta range [3/2,7/4]:",positive.length,"Bernstein interval(s)");
console.log("Negative Delta range [2,5]:",negative.length,"Bernstein interval(s)");
console.log("Y0(7/4) lower minus 7/16 =",ylo.sub(q(7,16)).toString());
console.log("Scaled Y0 derivative lower =",derivativeFloor.toString());
console.log("Certificate: certificate_002.json");
