'use strict';
// A single 12-dimensional symbolic adjoint trial, all band outputs retained.
// All mathematical arithmetic is exact integer/rational outward interval arithmetic.
// No old solver, floating-point physics, parameter scan, or increasing cutoff.
const fs=require('fs'), path=require('path');
const ROOT=process.cwd(), OUT=__dirname;
const CERTPATH=path.join(ROOT,'inputs/c111/C110/topology_T015/review_packet002/dependencies/C095_CERT.json');
const cert=JSON.parse(fs.readFileSync(CERTPATH,'utf8'));
const SCALE=10n**110n;
const floor=(a,b)=>{if(b<0n){a=-a;b=-b;}let t=a/b;if(a<0n&&a%b)t--;return t;};
const ceil=(a,b)=>-floor(-a,b);
const abs=a=>a<0n?-a:a;
function decimal(s){s=String(s);let [base,ee='0']=s.toLowerCase().split('e');let neg=base[0]==='-';if(neg)base=base.slice(1);let [p,f='']=base.split('.');let n=BigInt((p||'0')+f)*(neg?-1n:1n), e=BigInt(ee)-BigInt(f.length);return e>=0n?[n*10n**e,1n]:[n,10n**(-e)];}
class I{
 constructor(lo,hi=lo){this.lo=lo;this.hi=hi;if(lo>hi)throw Error('reversed');}
 static q(n,d=1n){n=BigInt(n);d=BigInt(d);return new I(floor(n*SCALE,d),ceil(n*SCALE,d));}
 static dec(s){return I.q(...decimal(s));}
 static from(a){return new I(I.dec(a[0]).lo,I.dec(a[1]).hi);}
 add(b){return new I(this.lo+b.lo,this.hi+b.hi);}
 neg(){return new I(-this.hi,-this.lo);}
 sub(b){return this.add(b.neg());}
 mul(b){let p=[this.lo*b.lo,this.lo*b.hi,this.hi*b.lo,this.hi*b.hi];return new I(floor(p.reduce((x,y)=>x<y?x:y),SCALE),ceil(p.reduce((x,y)=>x>y?x:y),SCALE));}
 div(b){if(b.lo<=0n&&b.hi>=0n)throw Error('zero denominator interval');return this.mul(new I(floor(SCALE*SCALE,b.hi),ceil(SCALE*SCALE,b.lo)));}
 pow(n){let a=this,r=one;while(n){if(n%2)r=r.mul(a);n=Math.floor(n/2);if(n)a=a.mul(a);}return r;}
 mag(){return abs(this.lo)>abs(this.hi)?abs(this.lo):abs(this.hi);}
 out(){const fmt=z=>{let s=abs(z).toString().padStart(111,'0');return (z<0n?'-':'')+s.slice(0,-110)+'.'+s.slice(-110);};return [fmt(this.lo),fmt(this.hi)];}
 short(){const d=10n**104n;return {lower_scaled_1e6:String(floor(this.lo,d)),upper_scaled_1e6:String(ceil(this.hi,d))};}
}
const zero=I.q(0),one=I.q(1),sum=a=>a.reduce((s,z)=>s.add(z),zero);
const a=I.from(cert.a),b=I.from(cert.b),alpha=I.from(cert.alpha),beta=I.from(cert.beta),gamma=I.from(cert.gamma),v=I.q(1,10),m=I.q(17,200),uI=new I(I.q(2,25).lo,I.q(9,100).hi);
const fac=n=>{let r=1n;for(let i=2;i<=n;i++)r*=BigInt(i);return r;};
const df=n=>{let r=1n;for(let i=n;i>0;i-=2)r*=BigInt(i);return r;};
const cadd=(x,y)=>[x[0].add(y[0]),x[1].add(y[1])];
const cmul=(x,y)=>[x[0].mul(y[0]).sub(x[1].mul(y[1])),x[0].mul(y[1]).add(x[1].mul(y[0]))];
const conj=x=>[x[0],x[1].neg()];
const cdiv=(x,y)=>{let den=y[0].mul(y[0]).add(y[1].mul(y[1]));return cmul(x,conj(y)).map(z=>z.div(den));};
function sp(l,r){let z=[zero,zero],pow=[one,zero],base=[zero,one.div(r.mul(I.q(2)))];for(let j=0;j<=l;j++){let c=I.q(fac(l+j),fac(j)*fac(l-j));z=cadd(z,pow.map(x=>x.mul(c)));pow=cmul(pow,base);}return z;}
let cs=zero,sn=zero,pow=one;
for(let k=0;k<80;k++){let t=pow.mul(I.q(k%4<2?1:-1,fac(k)));if(k%2)sn=sn.add(t);else cs=cs.add(t);pow=pow.mul(a);}
const rem=I.q(1,fac(80));cs=cs.add(new I(-rem.hi,rem.hi));sn=sn.add(new I(-rem.hi,rem.hi));
const er=[],ei=[],f=[];
// Needed to row31 +3 and its +/-3 plane and product bands, hence degree37.
for(let l=0;l<=40;l++){
 let sa=sp(l,a),sb=sp(l,b),e=cdiv(sb,sa).map(x=>x.mul(a.div(b)));
 if(l===0)e=[a.div(b),zero];
 if(l===3)e=[a.div(b).pow(4).mul(I.q(15).sub(b.mul(b).mul(I.q(6)))).div(I.q(15).sub(a.mul(a).mul(I.q(6)))),zero];
 er.push(e[0]);ei.push(e[1]);
 if(l===0||l===3)f.push([zero,zero]);
 else{let fs=conj(sa).map(z=>z.mul(e[1]).mul(I.q((2*l+1)*(l%2?-1:1))).div(a));f.push(cmul([cs,sn.neg()],fs));}
}
const cacheM=new Map();
function M(r,l){let key=r+','+l;if(cacheM.has(key))return cacheM.get(key);let z=zero;
 if(r===l+3)z=I.q(5*(l+1)*(l+2)*(l+3),2*(2*l+1)*(2*l+3)*(2*l+5));
 if(r===l+1&&l>=1)z=I.q(3*l*(l+1)*(l+2),2*(2*l-1)*(2*l+1)*(2*l+5));
 if(r===l-1&&l>=2)z=I.q(3*(l-1)*l*(l+1),2*(2*l-3)*(2*l+1)*(2*l+3));
 if(r===l-3&&l>=3)z=I.q(5*l*(l-1)*(l-2),2*(2*l-3)*(2*l-1)*(2*l+1));cacheM.set(key,z);return z;}
const Acache=new Map();
function Ac(r,c){let key=r+','+c;if(Acache.has(key))return Acache.get(key);if(r===0)return [zero,zero,zero];
 let mm=M(r,c);let c0=(r===c?alpha.mul(ei[r]):zero).add(v.mul(alpha.mul(er[r]).sub(beta.mul(er[c]))).mul(mm));
 let c1=alpha.mul(ei[r]).add(beta.mul(ei[c])).mul(mm),c2=zero;
 for(let j=Math.max(0,c-3);j<=c+3;j++)if(j<ei.length)c2=c2.add(M(r,j).mul(ei[j]).mul(M(j,c)).mul(beta));
 let out=[c0.add(v.mul(v).mul(c2)),c1,c2];Acache.set(key,out);return out;}
const A=(r,c,u)=>{let k=Ac(r,c);return k[0].add(u.mul(k[1])).add(u.mul(u).mul(k[2]));};
function rhs(r,u,ph=1){let g=l=>ph===0?f[l]:[f[l][1],f[l][0].neg()];let mf=[zero,zero];for(let l=Math.max(0,r-3);l<=r+3;l++)mf=cadd(mf,g(l).map(z=>z.mul(M(r,l))));return alpha.mul(g(r)[1]).add(u.mul(beta).mul(mf[1])).sub(v.mul(beta).mul(mf[0])).div(gamma);}
const D=Array.from({length:32},(_,n)=>A(n+3,n,zero));
const T=(n,c,u)=>A(n+3,c,u).div(D[n]);
const V=(n,u)=>rhs(n+3,u).div(D[n]);
function ell(c,u){return rhs(2,u).mul(A(1,c,u)).sub(rhs(1,u).mul(A(2,c,u)));}
function solve(mat,rhs){let N=rhs.length,g=mat.map((r,i)=>r.concat([rhs[i]]));let pivots=[];
 for(let j=0;j<N;j++){
  let pivot=j;for(let k=j+1;k<N;k++)if(g[k][j].mag()>g[pivot][j].mag())pivot=k;
  [g[j],g[pivot]]=[g[pivot],g[j]];pivots.push(g[j][j].out());let p=g[j][j];
  for(let c=j;c<=N;c++)g[j][c]=g[j][c].div(p);
  for(let i=j+1;i<N;i++){let t=g[i][j];for(let c=j+1;c<=N;c++)g[i][c]=g[i][c].sub(t.mul(g[j][c]));g[i][j]=zero;}
 }
 let x=Array(N).fill(zero);for(let i=N-1;i>=0;i--)x[i]=g[i][N].sub(sum(x.slice(i+1).map((z,k)=>g[i][i+1+k].mul(z))));
 return {x,pivots};}
function run(u,label){const N=12;let mat=Array.from({length:N},(_,c)=>Array.from({length:N},(_,n)=>T(n,c,u))),target=Array.from({length:N},(_,c)=>ell(c,u));let s=solve(mat,target),psi=s.x;
 // This symbolic trial solves the exact N head-column identities. Interval solve
 // encloses its exact coefficients. Head residual is exactly zero by definition.
 const center=sum(psi.map((p,n)=>p.mul(V(n,u))));
 let defect=[];for(let c=N;c<N+9;c++)defect.push(ell(c,u).sub(sum(psi.map((p,n)=>p.mul(T(n,c,u))))));
 const l1=new I(defect.reduce((v,x)=>v+x.mag(),0n));
 const Vhead=Array.from({length:32},(_,n)=>V(n,u));let vmax=Vhead.reduce((mx,x)=>x.mag()>mx?x.mag():mx,0n);
 const G35=I.q(20000n*70n**35n,df(69));if(G35.hi>vmax)vmax=G35.hi;
 // Fixed Dstar tail versus original diagonal normalization differs <.055*1e-18.
 const vmaxFixed=new I(vmax).mul(one.add(I.q(55n,10n**21n)));
 const err=l1.mul(I.q(8)).mul(vmaxFixed);
 return {label,N,trial:'symbolic exact head adjoint; x0=0; psi supported0..11',center:center.out(),center_short:center.short(),psi:psi.map(x=>x.out()),pivots:s.pivots,dual_residual_support:[12,20],dual_residual:defect.map(x=>x.out()),dual_l1_upper:l1.out(),V_head:Vhead.map(x=>x.out()),G35:G35.out(),Vnorm_bound:vmaxFixed.out(),error_bound:err.out(),error_short:err.short(),N_enclosure:center.add(new I(-err.hi,err.hi)).out()};
}
const result={arithmetic:'BigInt directed rational fixed denominator10^110, no binary-float mathematics',source:CERTPATH,scope:'one chosen support12 symbolic trial; center and whole interval I evaluated, not a parameter scan',runs:[]};
for(let [u,label] of [[m,'center u=17/200'],[uI,'whole I=[2/25,9/100]']]){try{result.runs.push(run(u,label));}catch(e){result.runs.push({label,failed:true,error:String(e)});}}
fs.writeFileSync(path.join(OUT,'DIRECT_TRIAL_001.json'),JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify({arithmetic:result.arithmetic,runs:result.runs.map(x=>x.failed?x:{label:x.label,center:x.center_short,error:x.error_short,dual_l1:x.dual_l1_upper})},null,2));
