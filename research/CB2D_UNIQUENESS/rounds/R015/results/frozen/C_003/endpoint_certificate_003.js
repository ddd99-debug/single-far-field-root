'use strict';
// Outward binary64 intervals for an AUTHOR-side boundary-defect certificate.
// Not a whole-target verifier. No packages, models, network or external files.
const fs=require('fs'),path=require('path');
const dir=__dirname,buf=new ArrayBuffer(8),dv=new DataView(buf);
function up(x){if(x===Infinity)return x;if(x===0)return Number.MIN_VALUE;dv.setFloat64(0,x);let b=dv.getBigUint64(0);dv.setBigUint64(0,x>0?b+1n:b-1n);return dv.getFloat64(0);}
function down(x){return -up(-x);}
const I=x=>[x,x],add=(a,b)=>[down(a[0]+b[0]),up(a[1]+b[1])],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
const ua=(a,b)=>up(a+b),um=(a,b)=>up(a*b),ud=(a,b)=>up(a/b);
function mul(a,b){const v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [down(Math.min(...v)),up(Math.max(...v))];}
function div(a,b){if(b[0]<=0&&b[1]>=0)throw Error('zero interval divisor');return mul(a,[down(1/b[1]),up(1/b[0])]);}
const scale=(a,x)=>mul(a,I(x)),abs=a=>Math.max(Math.abs(a[0]),Math.abs(a[1]));
function sq(a){if(a[0]<=0&&a[1]>=0)return [0,up(abs(a)**2)];return [down(Math.min(a[0]**2,a[1]**2)),up(abs(a)**2)];}
function sqrt(a){let l=Math.sqrt(Math.max(0,a[0])),h=Math.sqrt(Math.max(0,a[1]));while(up(l*l)>a[0]&&l>0)l=down(l);while(down(h*h)<a[1])h=up(h);return [Math.max(0,l),h];}
const pow=(a,n)=>{let r=I(1);for(let j=0;j<n;j++)r=mul(r,a);return r;};
function dec(s){let [a,b='']=s.split('.');const sign=a.startsWith('-')?-1:1;a=a.replace('-','');const n=Number(a+b),d=10**b.length;if(!Number.isSafeInteger(n)||!Number.isSafeInteger(d))throw Error('decimal not safe rational');return div(I(sign*n),I(d));}
const widen=(a,e)=>[down(a[0]-e),up(a[1]+e)];
function atanSmall(q){let x=div(I(1),I(q)),t=x,s=x;for(let k=1;k<=32;k++){t=neg(mul(t,sq(x)));s=add(s,div(t,I(2*k+1)));}return widen(s,ud(abs(mul(t,sq(x))),67));}
const PI=sub(scale(atanSmall(5),16),scale(atanSmall(239),4));
function logUnit(a){const z=div(sub(a,I(1)),add(a,I(1))),zz=sq(z);let t=z,s=z;for(let k=1;k<=48;k++){t=mul(t,zz);s=add(s,div(t,I(2*k+1)));}const tail=ud(um(2,abs(mul(t,zz))),down(99*down(1-abs(zz))));return widen(scale(s,2),tail);}
const LOG2=logUnit(I(2));
function log(a){let m=Math.floor(Math.log2((a[0]+a[1])/2));let b=scale(a,2**(-m));if(b[0]<.9||b[1]>2.1)throw Error('log range');return add(logUnit(b),scale(LOG2,m));}
const H=[I(0)];for(let j=1;j<180;j++)H[j]=add(H[j-1],div(I(1),I(j)));
// Elementary integral bounds: H_N-log N-1/N < gamma < H_N-log N.
let hn=I(0);const gammaN=1000000;for(let j=1;j<=gammaN;j++)hn=add(hn,div(I(1),I(j)));
const ga=sub(hn,log(I(gammaN))),GAMMA=[sub(ga,div(I(1),I(gammaN)))[0],ga[1]];
function sincos(a){
  const m=Math.round((a[0]+a[1])/(4*Math.PI)),x=sub(a,scale(PI,2*m)),x2=sq(x);
  if(abs(x)>3.15)throw Error('trig reduction');
  let st=x,ct=I(1),s=st,c=ct;
  for(let j=1;j<=32;j++){st=neg(div(mul(st,x2),I((2*j)*(2*j+1))));ct=neg(div(mul(ct,x2),I((2*j-1)*(2*j))));s=add(s,st);c=add(c,ct);}
  return {s:widen(s,ud(um(um(2,abs(st)),abs(x2)),66*67)),c:widen(c,ud(um(um(2,abs(ct)),abs(x2)),65*66))};
}
function hankel(N,x){
  const z=scale(x,.5),z2=sq(z),lx=log(z),J=[],Y=[];let lead=I(1);
  for(let n=0;n<=N;n++){
    if(n)lead=div(mul(lead,z),I(n));
    let term=lead,js=term,ys=mul(sub(H[n],scale(GAMMA,2)),term);
    for(let k=1;k<=48;k++){
      term=neg(div(mul(term,z2),I(k*(n+k))));js=add(js,term);
      ys=add(ys,mul(sub(add(H[k],H[n+k]),scale(GAMMA,2)),term));
    }
    const jt=ud(um(um(2,abs(term)),abs(z2)),49*(n+49));
    js=widen(js,jt);ys=widen(ys,um(400,jt));
    let finite=I(0);
    if(n){let f=I(1);for(let j=1;j<n;j++)f=scale(f,j);f=div(f,pow(z,n));let sum=I(1),t=I(1);
      for(let k=1;k<n;k++){t=div(mul(t,z2),I(k*(n-k)));sum=add(sum,t);}finite=neg(div(mul(f,sum),PI));}
    J.push(js);Y.push(sub(add(finite,div(scale(mul(lx,js),2),PI)),div(ys,PI)));
  }return {J,Y};
}
const cmul=(a,b)=>[sub(mul(a[0],b[0]),mul(a[1],b[1])),add(mul(a[0],b[1]),mul(a[1],b[0]))];
const cadd=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])],cscale=(a,s)=>[mul(a[0],s),mul(a[1],s)];
function cdiv(a,b){const z=add(sq(b[0]),sq(b[1]));return [div(add(mul(a[0],b[0]),mul(a[1],b[1])),z),div(sub(mul(a[1],b[0]),mul(a[0],b[1])),z)];}
const cabs=a=>sqrt(add(sq(a[0]),sq(a[1])))[1];
function usqrt(x){return sqrt(I(x))[1];}
const modes=[[1,0],[2,0],[3,0],[4,0],[1,1],[2,1],[3,1],[4,1]];
function prepare(s){
 const x=s.x_decimal.map(dec),fixed=dec(s.fixed_sin3),base=dec(s.base),M=s.M,hb=hankel(M,base),coeff=[];
 let B=fixed,L=scale(fixed,3),K=scale(fixed,9),S3=scale(fixed,27);
 for(let j=0;j<x.length;j++){const a=I(abs(x[j]));B=add(B,a);L=add(L,scale(a,modes[j][0]));K=add(K,scale(a,modes[j][0]**2));S3=add(S3,scale(a,modes[j][0]**3));}
 for(let n=-M;n<=M;n++)coeff.push(cdiv([dec(s.cr_decimal[n+M]),dec(s.ci_decimal[n+M])],[hb.J[Math.abs(n)],hb.Y[Math.abs(n)]]));
 const rmin=sub(base,B)[0],rmax=add(base,B)[1],V=usqrt(ua(um(rmax,rmax),um(L[1],L[1]))),amin=div(sq(I(rmin)),I(V))[0];
 const reach=div(scale(sq(I(rmin)),4),mul(sq(PI),add(add(I(rmax),K),scale(L,2))))[0];
 const haus=Math.min(div(I(rmin),I(2))[0],div(mul(sqrt(I(2)),fixed),add(I(1),div(mul(PI,L),I(rmin))))[0]);
 return {x,fixed,base,M,coeff,L:L[1],K:K[1],S3:S3[1],rmin,rmax,V,amin,reach,haus};
}
function curve(t,p){
 const q=sincos(scale(t,3));let r=add(p.base,mul(p.fixed,q.s)),rp=mul(scale(p.fixed,3),q.c),rpp=neg(mul(scale(p.fixed,9),q.s));
 for(let j=0;j<p.x.length;j++){if(abs(p.x[j])===0)continue;const [n,s]=modes[j],z=sincos(scale(t,n));r=add(r,mul(p.x[j],s?z.s:z.c));rp=add(rp,mul(scale(p.x[j],n),s?z.c:neg(z.s)));rpp=sub(rpp,mul(scale(p.x[j],n*n),s?z.s:z.c));}
 return {r,rp,rpp};
}
function evalCenter(t,p){
 const g=curve(t,p),tr=sincos(t),plane=sincos(mul(g.r,tr.c)),v=[plane.c,plane.s],xp=sub(mul(g.rp,tr.c),mul(g.r,tr.s));
 const xpp=sub(sub(mul(g.rpp,tr.c),scale(mul(g.rp,tr.s),2)),mul(g.r,tr.c));
 let f=v,fp=[neg(mul(xp,plane.s)),mul(xp,plane.c)],fpp=cmul([neg(sq(xp)),xpp],v);
 const h=hankel(p.M+1,g.r);
 for(let n=-p.M;n<=p.M;n++){
   const m=Math.abs(n),h0=[h.J[m],h.Y[m]],h1=[h.J[m+1],h.Y[m+1]],hp=[sub(mul(div(I(m),g.r),h0[0]),h1[0]),sub(mul(div(I(m),g.r),h0[1]),h1[1])];
   const trn=sincos(scale(t,n)),ce=cmul(p.coeff[n+p.M],[trn.c,trn.s]);f=cadd(f,cmul(ce,h0));
   const z=cadd(cscale(hp,g.rp),[neg(scale(h0[1],n)),scale(h0[0],n)]);fp=cadd(fp,cmul(ce,z));
   const hpp=cadd(cscale(hp,neg(div(I(1),g.r))),cscale(h0,sub(div(I(m*m),sq(g.r)),I(1))));
   const dz=cadd(cadd(cscale(hpp,sq(g.rp)),cscale(hp,g.rpp)),cadd([neg(scale(mul(hp[1],g.rp),2*n)),scale(mul(hp[0],g.rp),2*n)],cscale(h0,I(-n*n))));
   fpp=cadd(fpp,cmul(ce,dz));
 }return {g,fabs:cabs(f),dabs:cabs(fp),ddabs:cabs(fpp)};
}
function thirdBound(g,hwidth,p){
 const rr=widen(g.r,um(hwidth,p.L)),rm=rr[0],rM=rr[1],lp=ua(abs(g.rp),um(hwidth,p.K)),kp=ua(abs(g.rpp),um(hwidth,p.S3));
 const h=hankel(p.M+1,rr),mag=h.J.map((v,j)=>cabs([v,h.Y[j]]));
 const xp=ua(lp,rM),xpp=ua(kp,ua(um(2,lp),rM)),xppp=ua(p.S3,ua(um(3,kp),ua(um(3,lp),rM)));
 let bound=ua(xppp,ua(um(3,um(xp,xpp)),um(xp,um(xp,xp))));
 for(let n=-p.M;n<=p.M;n++){
  const m=Math.abs(n),hh=mag[m],hp=ua(ud(um(m,hh),rm),mag[m+1]);
  const rm2=down(rm*rm),rm3=down(rm2*rm),hpp=ua(ud(hp,rm),um(ua(1,ud(m*m,rm2)),hh));
  const hppp=ua(ud(hpp,rm),ua(um(ua(1,ud(1+m*m,rm2)),hp),ud(um(2*m*m,hh),rm3)));
  const v=ua(um(hppp,um(lp,um(lp,lp))),ua(um(3,um(hpp,um(lp,kp))),ua(um(hp,p.S3),ua(um(3*m,ua(um(hpp,um(lp,lp)),um(hp,kp))),ua(um(3*m*m,um(hp,lp)),um(m*m*m,hh))))));
  bound=ua(bound,um(cabs(p.coeff[n+p.M]),v));
 }return {bound,rm,rM,lp};
}
function secondBound(g,hwidth,p){
 const rr=widen(g.r,um(hwidth,p.L)),rm=rr[0],rM=rr[1],lp=ua(abs(g.rp),um(hwidth,p.K));
 const h=hankel(p.M+1,rr),mag=h.J.map((v,j)=>cabs([v,h.Y[j]]));
 let bound=ua(ua(p.K,um(2,lp)),ua(rM,um(ua(lp,rM),ua(lp,rM))));
 for(let n=-p.M;n<=p.M;n++){
   const m=Math.abs(n),a=cabs(p.coeff[n+p.M]),hh=mag[m];
   const hp=ua(ud(um(m,hh),rm),mag[m+1]);
   const hpp=ua(ud(hp,rm),um(ua(1,ud(m*m,down(rm*rm))),hh));
   const v=ua(um(hpp,um(lp,lp)),ua(um(hp,ua(p.K,um(2*m,lp))),um(m*m,hh)));
   bound=ua(bound,um(a,v));
 }return {bound,rM,rm,lp};
}
function certificate(s,N){
 const p=prepare(s),h=div(PI,I(N))[1],dt=scale(div(PI,I(N)),2)[1];let f2=0,d2=0,maxf=0,maxd=0,maxSecond=0;
 for(let j=0;j<N;j++){
   const t=scale(div(PI,I(N)),2*j+1),e=evalCenter(t,p),z=thirdBound(e.g,h,p),h2=um(h,h),h3=um(h2,h);
   const fb=ua(e.fabs,ua(um(h,e.dabs),ua(um(um(.5,h2),e.ddabs),ud(um(h3,z.bound),6)))),db=ua(e.dabs,ua(um(h,e.ddabs),um(um(.5,h2),z.bound)));
   const speed=usqrt(ua(um(z.rM,z.rM),um(z.lp,z.lp)));
   f2=ua(f2,um(dt,um(speed,um(fb,fb))));d2=ua(d2,um(dt,ud(um(db,db),z.rm)));
   maxf=Math.max(maxf,fb);maxd=Math.max(maxd,db);maxSecond=Math.max(maxSecond,z.bound);
   if((j+1)%512===0)console.log(JSON.stringify({state:s.name,cells:j+1,total:N,maxf,maxd}));
 }
 const fn=usqrt(f2),tn=usqrt(d2),C=ud(ua(um(p.rmax,tn),um(ua(.5,p.rmax),fn)),sqrt(I(p.amin))[0]),B=um(usqrt(p.rmax),tn);
 const qn=ud(ua(C,usqrt(ua(um(C,C),um(B,B)))),sqrt(I(p.amin))[0]);
 const error=usqrt(um(8*PI[1],um(fn,qn)));
 return {state:s.name,status:'AUTHOR_INTERVAL_BOUND_REQUIRES_NONAUTHOR_REBUILD',N,M:p.M,constants:{pi:PI,gamma:GAMMA,gamma_N:gammaN},geometry:{rmin:p.rmin,rmax:p.rmax,derivative_bound:p.L,second_derivative_bound:p.K,starshaped_a_lower:p.amin,reach_lower:p.reach},boundary:{L2_upper:fn,tangential_L2_upper:tn,sup_upper:maxf,param_derivative_sup_upper:maxd,local_third_derivative_bound_max:maxSecond},normal_derivative_L2_upper:qn,one_forward_farfield_error_upper:error};
}
function pairNorm(sa,sb){const a=prepare(sa),b=prepare(sb);if(a.M!==b.M)throw Error('orders differ');let ss=I(0);for(let j=0;j<a.coeff.length;j++){const z=[sub(a.coeff[j][0],b.coeff[j][0]),sub(a.coeff[j][1],b.coeff[j][1])];ss=add(ss,add(sq(z[0]),sq(z[1])));}return sqrt(mul(scale(PI,32),ss));}
const data=JSON.parse(fs.readFileSync(path.join(dir,'endpoint_exact_decimal_input_003.json'))),N=Number(process.argv[2]||4096);
const output={started_utc:new Date().toISOString(),method:'outward binary64 interval boundary cells + explicit exterior Morawetz/flux bound',N,records:[]};
console.log(JSON.stringify({PI,GAMMA,N}));
for(const s of data.states){const r=certificate(s,N);output.records.push(r);console.log(JSON.stringify({completed:r}));}
output.pairs=[];for(let j=0;j<4;j+=2){const finite=pairNorm(data.states[j],data.states[j+1]),error=ua(output.records[j].one_forward_farfield_error_upper,output.records[j+1].one_forward_farfield_error_upper);output.pairs.push({label:j===0?'start':'finish',finite_norm_interval:finite,both_forward_errors_sum:error,actual_norm_interval:[Math.max(0,down(finite[0]-error)),up(finite[1]+error)]});}
output.original_norm_strict_decrease=output.pairs[1].actual_norm_interval[1]<output.pairs[0].actual_norm_interval[0];
output.ratio_upper=up(output.pairs[1].actual_norm_interval[1]/output.pairs[0].actual_norm_interval[0]);
output.finished_utc=new Date().toISOString();
fs.writeFileSync(path.join(dir,'endpoint_certificate_output_003.json'),JSON.stringify(output,null,2));
console.log(JSON.stringify({finished:output.finished_utc,strict_decrease:output.original_norm_strict_decrease,ratio_upper:output.ratio_upper}));

