"use strict";
// Read-only author check. Reconstructs the Bernstein polynomial in the reverse
// direction and checks the stored certificate against exact formula coefficients.
// This is not an independent mathematical review or a formal proof assistant.
const fs=require("node:fs"), path=require("node:path"), crypto=require("node:crypto");
const must=(v,msg)=>{if(!v)throw Error(msg);};
const abs=x=>x<0n?-x:x;
function reduce(n,d=1n){
  must(d!==0n,"zero denominator");
  if(d<0n){n=-n;d=-d;}
  let a=abs(n),b=d;while(b!==0n){const r=a%b;a=b;b=r;}
  return [n/a,d/a];
}
const read=s=>{const [n,d]=s.split("/").map(BigInt);return reduce(n,d);};
const eq=(a,b)=>a[0]*b[1]===b[0]*a[1];
const add=(a,b)=>reduce(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>reduce(a[0]*b[0],a[1]*b[1]);
const sub=(a,b)=>add(a,[-b[0],b[1]]);
const pow=(a,n)=>reduce(a[0]**BigInt(n),a[1]**BigInt(n));
const z=()=>[0n,1n];
function choose(n,k){let b=1n;for(let j=1;j<=k;j++)b=b*BigInt(n-j+1)/BigInt(j);return b;}
function factorial(n){let f=1n;for(let j=2;j<=n;j++)f*=BigInt(j);return f;}
const data=JSON.parse(fs.readFileSync(path.join(__dirname,"certificate_002.json"),"utf8"));
const n=31;
function formula(last){
  return Array.from({length:n+1},(_,m)=>{
    if(m===0)return z();
    if(m===31)return reduce(last,factorial(31)**2n);
    return reduce((m%2?-1n:1n)*(2n-4n**BigInt(m)),factorial(m)**2n);
  });
}
const low=formula(-2n),high=formula(4n**31n);
for(const [got,want] of [[data.lower_polynomial_coefficients,low],[data.upper_polynomial_coefficients,high]]){
  must(got.length===32,"polynomial length");
  got.forEach((s,j)=>must(eq(read(s),want[j]),"wrong polynomial coefficient"));
}
function hornerCompose(p,l,w){
  let r=[p.at(-1)];
  for(let i=p.length-2;i>=0;i--){
    const v=Array.from({length:r.length+1},z);
    r.forEach((a,j)=>{v[j]=add(v[j],mul(a,l));v[j+1]=add(v[j+1],mul(a,w));});
    v[0]=add(v[0],p[i]);r=v;
  }
  return r;
}
function checkIntervals(arr,p,sign,left,right){
  let cursor=read(left);
  for(const row of arr){
    const l=read(row.left),r=read(row.right),w=sub(r,l);
    must(eq(cursor,l) && w[0]>0n,"partition/width");
    const b=row.bernstein.map(read);
    must(b.length===32 && row.strict_sign===sign,"Bernstein data");
    b.forEach(a=>must(sign===1?a[0]>0n:a[0]<0n,"strict sign"));
    const expanded=Array.from({length:32},z);
    // Expand b_i C(n,i) x^i (1-x)^(n-i) directly.
    for(let i=0;i<=n;i++)for(let j=0;j<=n-i;j++)
      expanded[i+j]=add(expanded[i+j],mul(b[i],
        [choose(n,i)*choose(n-i,j)*(j%2?-1n:1n),1n]));
    const expected=hornerCompose(p,l,w);
    expanded.forEach((v,j)=>must(eq(v,expected[j]),"polynomial identity"));
    cursor=r;
  }
  must(eq(cursor,read(right)),"partition endpoint");
}
checkIntervals(data.positive_intervals,low,1,"9/16","49/64");
checkIntervals(data.negative_intervals,high,-1,"1/1","25/4");
const t=read("49/64");
const jlo=add(sub([1n,1n],t),sub(mul(pow(t,2),read("1/4")),mul(pow(t,3),read("1/36"))));
const slo=add(sub(t,mul(pow(t,2),read("3/8"))),
              sub(mul(pow(t,3),read("11/216")),mul(pow(t,4),read("25/6912"))));
const ylo=mul(read("7/11"),add(mul(jlo,read("1/3")),slo));
must(eq(ylo,read(data.Y0_at_7_over_4_lower)),"Y rational value");
must(eq(sub(ylo,read("7/16")),read("2222049809/1275605286912")),"Y positive margin");
must(eq(read(data.scaled_Y0_derivative_lower),read("523/4320")),"derivative floor");
must(sub(read(data.gamma.lower),read("1/2"))[0]>0n &&
     sub(read("3/5"),read(data.gamma.upper))[0]>0n,"gamma interval");
console.log("Reverse polynomial reconstruction: PASS (all 64 Bernstein coefficients)");
console.log("Exact rational Y0 lower bound and derivative floor: PASS");
console.log("No floating-point arithmetic or Bessel evaluation was used.");
const old=fs.readFileSync(path.join(__dirname,"CHECKSUMS_001.sha256"),"utf8").trim().split(/\r?\n/);
for(const line of old){
  const m=line.match(/^([0-9a-f]{64})\s+(.+)$/);
  must(!!m && !m[2].includes("/") && !m[2].includes("\\"),"old manifest format");
  const actual=crypto.createHash("sha256").update(fs.readFileSync(path.join(__dirname,m[2]))).digest("hex");
  must(actual===m[1],"P001 bytes changed: "+m[2]);
}
console.log("P001 preservation: PASS ("+old.length+" frozen manifest entries)");
