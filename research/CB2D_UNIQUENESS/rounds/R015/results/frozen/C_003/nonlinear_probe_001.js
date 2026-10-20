'use strict';
// DISCOVERY ONLY. No external packages, physical-root assertion, or interval arithmetic.
// All paths are supplied in this stage directory. Run from the C workspace root.
const fs=require('fs');
const path=require('path');
const OUT=path.join(__dirname);
const PI=Math.PI, TAU=2*PI, GAMMA=0.57721566490153286061;
const hypot=Math.hypot;
function jy(N,x){
  if(!(x>0)) throw Error('nonpositive radius');
  const J=new Float64Array(N+2),Y=new Float64Array(N+2);
  let lead=1;
  for(let n=0;n<=N+1;n++){
    if(n) lead*=x/(2*n);
    let t=lead,s=t;
    for(let k=1;k<160;k++){
      t*=-(x*x/4)/(k*(n+k)); s+=t;
      if(k>x+10 && Math.abs(t)<1e-17*Math.max(1,Math.abs(s))) break;
    }
    J[n]=s;
  }
  let t=1,h=0,sum=0;
  for(let k=1;k<160;k++){
    t*=-(x*x/4)/(k*k); h+=1/k; const u=h*t; sum+=u;
    if(k>x+10 && Math.abs(u)<1e-17*Math.max(1,Math.abs(sum))) break;
  }
  Y[0]=2/PI*((Math.log(x/2)+GAMMA)*J[0]-sum);
  t=1; h=0; sum=1-2*GAMMA;
  for(let k=1;k<160;k++){
    t*=-(x*x/4)/(k*(k+1)); h+=1/k;
    const u=(2*h+1/(k+1)-2*GAMMA)*t; sum+=u;
    if(k>x+10 && Math.abs(u)<1e-17*Math.max(1,Math.abs(sum))) break;
  }
  Y[1]=-2/(PI*x)+2/PI*Math.log(x/2)*J[1]-x/(2*PI)*sum;
  for(let n=1;n<=N;n++) Y[n+1]=2*n/x*Y[n]-Y[n-1];
  return {J,Y};
}
function solveReal(A,b){
  const n=b.length, a=A.map(r=>Float64Array.from(r)),x=Float64Array.from(b);
  for(let k=0;k<n;k++){
    let p=k; for(let j=k+1;j<n;j++) if(Math.abs(a[j][k])>Math.abs(a[p][k]))p=j;
    if(Math.abs(a[p][k])<1e-25) throw Error('singular regularized solve');
    [a[p],a[k]]=[a[k],a[p]]; [x[p],x[k]]=[x[k],x[p]];
    for(let i=k+1;i<n;i++){
      const z=a[i][k]/a[k][k];
      for(let j=k+1;j<n;j++)a[i][j]-=z*a[k][j];
      x[i]-=z*x[k];
    }
  }
  for(let i=n-1;i>=0;i--){for(let j=i+1;j<n;j++)x[i]-=a[i][j]*x[j];x[i]/=a[i][i];}
  return Array.from(x);
}
function cls(colsR,colsI,bR,bI){
  // Twice-reorthogonalized complex modified Gram-Schmidt, scaled columns.
  const q=colsR.length,L=bR.length,QR=[],QI=[],RR=[],RI=[],scale=[],dr=[],di=[];
  let minDiag=Infinity,maxDiag=0;
  for(let j=0;j<q;j++){
    let r=Float64Array.from(colsR[j]),im=Float64Array.from(colsI[j]);
    const sj=Math.sqrt(r.reduce((s,z,l)=>s+z*z+im[l]*im[l],0)); scale[j]=sj;
    for(let l=0;l<L;l++){r[l]/=sj;im[l]/=sj;}
    RR[j]=new Float64Array(q);RI[j]=new Float64Array(q);
    for(let pass=0;pass<2;pass++)for(let k=0;k<j;k++){
      let u=0,v=0;
      for(let l=0;l<L;l++){u+=QR[k][l]*r[l]+QI[k][l]*im[l];v+=QR[k][l]*im[l]-QI[k][l]*r[l];}
      RR[k][j]+=u;RI[k][j]+=v;
      for(let l=0;l<L;l++){r[l]-=QR[k][l]*u-QI[k][l]*v;im[l]-=QR[k][l]*v+QI[k][l]*u;}
    }
    const d=Math.sqrt(r.reduce((s,z,l)=>s+z*z+im[l]*im[l],0));
    minDiag=Math.min(minDiag,d);maxDiag=Math.max(maxDiag,d);RR[j][j]=d;
    if(d<1e-13)throw Error('rank loss in complex fit: '+d);
    let u=0,v=0;
    for(let l=0;l<L;l++){r[l]/=d;im[l]/=d;u+=r[l]*bR[l]+im[l]*bI[l];v+=r[l]*bI[l]-im[l]*bR[l];}
    QR.push(r);QI.push(im);dr[j]=u;di[j]=v;
  }
  const cr=new Float64Array(q),ci=new Float64Array(q);
  for(let j=q-1;j>=0;j--){
    let u=dr[j],v=di[j];
    for(let k=j+1;k<q;k++){u-=RR[j][k]*cr[k]-RI[j][k]*ci[k];v-=RR[j][k]*ci[k]+RI[j][k]*cr[k];}
    cr[j]=u/RR[j][j];ci[j]=v/RR[j][j];
  }
  for(let j=0;j<q;j++){cr[j]/=scale[j];ci[j]/=scale[j];}
  return {cr:Array.from(cr),ci:Array.from(ci),minDiag,maxDiag,columnScaleMin:Math.min(...scale),columnScaleMax:Math.max(...scale)};
}
const norm=v=>Math.sqrt(v.reduce((s,z)=>s+z*z,0));
const modesReflect=[[1,0],[2,0],[3,0],[4,0],[5,0],[1,1],[2,1],[4,1],[5,1]];
const modesShell=[[1,0],[2,0],[3,0],[4,0],[1,1],[2,1],[3,1],[4,1]];
function graph(t,x,base,modes,fixed=0){
  let r=base+fixed*Math.sin(3*t),rp=3*fixed*Math.cos(3*t),rpp=-9*fixed*Math.sin(3*t);
  for(let j=0;j<x.length;j++){
    const [n,s]=modes[j],v=s?Math.sin(n*t):Math.cos(n*t),w=s?Math.cos(n*t):-Math.sin(n*t);
    r+=x[j]*v;rp+=n*x[j]*w;rpp-=n*n*x[j]*v;
  }
  return {r,rp,rpp};
}
function matrix(graphs,M,base,L,offset=0){
  const q=2*M+1,total=L*graphs.length;
  const ar=Array.from({length:q},()=>new Float64Array(total)),ai=Array.from({length:q},()=>new Float64Array(total));
  const br=new Float64Array(total),bi=new Float64Array(total),hb=jy(M,base),rs=[];
  for(let g=0;g<graphs.length;g++)for(let l=0;l<L;l++){
    const t=TAU*(l+offset)/L,r=graphs[g](t).r,z=jy(M,r),row=g*L+l;
    rs.push(r);br[row]=-Math.cos(r*Math.cos(t));bi[row]=-Math.sin(r*Math.cos(t));
    for(let n=-M;n<=M;n++){
      const m=Math.abs(n),den=hb.J[m]**2+hb.Y[m]**2;
      const u=(z.J[m]*hb.J[m]+z.Y[m]*hb.Y[m])/den,v=(z.Y[m]*hb.J[m]-z.J[m]*hb.Y[m])/den;
      const c=Math.cos(n*t),s=Math.sin(n*t);ar[n+M][row]=u*c-v*s;ai[n+M][row]=u*s+v*c;
    }
  }
  return {ar,ai,br,bi,rs,hb};
}
function residual(A,c,L){
  const er=Float64Array.from(A.br,z=>-z),ei=Float64Array.from(A.bi,z=>-z);
  for(let j=0;j<c.cr.length;j++)for(let l=0;l<er.length;l++){
    er[l]+=A.ar[j][l]*c.cr[j]-A.ai[j][l]*c.ci[j];
    ei[l]+=A.ar[j][l]*c.ci[j]+A.ai[j][l]*c.cr[j];
  }
  const v=[],per=[];
  for(let l=0;l<er.length;l++){v.push(er[l]/Math.sqrt(L),ei[l]/Math.sqrt(L));}
  for(let g=0;g<er.length/L;g++){
    let ss=0,mx=0;
    for(let l=g*L;l<(g+1)*L;l++){const a=hypot(er[l],ei[l]);ss+=a*a;mx=Math.max(mx,a);}
    per.push({rms:Math.sqrt(ss/L),max:mx});
  }
  return {vector:v,per};
}
function ff(c,M,base){
  const h=jy(M,base),r=[],im=[];
  for(let n=-M;n<=M;n++){
    const m=Math.abs(n),den=h.J[m]**2+h.Y[m]**2;
    const u=(c.cr[n+M]*h.J[m]+c.ci[n+M]*h.Y[m])/den;
    const v=(c.ci[n+M]*h.J[m]-c.cr[n+M]*h.Y[m])/den;
    const co=Math.cos(-m*PI/2),si=Math.sin(-m*PI/2),a=u*co-v*si,b=u*si+v*co;
    r.push(4*b);im.push(-4*a);
  }
  return {r,im};
}
function refEval(x,M=18,L=192){
  const graphs=[t=>graph(t,x,3.5,modesReflect,.35)],A=matrix(graphs,M,3.5,L),c=cls(A.ar,A.ai,A.br,A.bi);
  const f=ff(c,M,3.5),v=[],sf=Math.sqrt(TAU);
  for(let j=0;j<f.r.length;j++)v.push(sf*(f.r[j]-f.r[2*M-j]),sf*(f.im[j]-f.im[2*M-j]));
  return {vector:v,c,ff:f,boundary:residual(A,c,L).per,M,L};
}
function rootJ1(lo,hi){
  for(let k=0;k<60;k++){const mid=(lo+hi)/2;if(jy(1,lo).J[1]*jy(1,mid).J[1]<=0)hi=mid;else lo=mid;}
  return (lo+hi)/2;
}
const shellA=rootJ1(3,4),shellB=rootJ1(7,8);
function shellGraphs(x){return [t=>graph(t,x.slice(0,8),shellA,modesShell),t=>graph(t,x.slice(8),shellB,modesShell)];}
function shellEval(x,M=16,L=128){
  const A=matrix(shellGraphs(x),M,shellA,L),c=cls(A.ar,A.ai,A.br,A.bi),res=residual(A,c,L);
  return {vector:res.vector,c,boundary:res.per,M,L};
}
function l1project(x,budget){
  if(x.reduce((s,z)=>s+Math.abs(z),0)<=budget)return x;
  const a=x.map(Math.abs).sort((a,b)=>b-a);let s=0,t=0;
  for(let j=0;j<a.length;j++){s+=a[j];const v=(s-budget)/(j+1);if(j===a.length-1||v>=a[j+1]){t=v;break;}}
  return x.map(z=>Math.sign(z)*Math.max(0,Math.abs(z)-t));
}
function projectRef(x){return l1project(x,.7);}
function projectShell(x){return [...l1project(x.slice(0,8),.65),...l1project(x.slice(8),.65)];}
function geometry(x,kind){
  const groups=kind==='reflection'?[x]:[x.slice(0,8),x.slice(8)];
  const bases=kind==='reflection'?[3.5]:[shellA,shellB],modes=kind==='reflection'?modesReflect:modesShell;
  const values=groups.map((v,j)=>{
    const fixed=kind==='reflection'?.35:0;
    const B=Math.abs(fixed)+v.reduce((s,z)=>s+Math.abs(z),0),L=3*Math.abs(fixed)+v.reduce((s,z,i)=>s+modes[i][0]*Math.abs(z),0),K=9*Math.abs(fixed)+v.reduce((s,z,i)=>s+modes[i][0]**2*Math.abs(z),0);
    const rmin=bases[j]-B,rmax=bases[j]+B;
    return {l1:B,rmin_bound:rmin,rmax_bound:rmax,first_derivative_bound:L,second_derivative_bound:K,curvature_upper_bound:(rmax*rmax+2*L*L+rmax*K)/(rmin**3)};
  });
  const out={walls:values,embedding:'positive radial trigonometric graphs',regularity:'real analytic',reach:'positive by compact embedded smooth geometry; explicit uniform bound derived in report'};
  if(kind==='reflection'){
    const w=values[0];out.hausdorff_lower_bound=Math.min(w.rmin_bound/2,Math.sqrt(2)*.35/(1+PI*w.first_derivative_bound/w.rmin_bound));
  }else out.radial_gap_lower_bound=values[1].rmin_bound-values[0].rmax_bound;
  return out;
}
function optimize(kind,x,evalfn,project,maxiter){
  let cur=evalfn(x),lambda=1e-3,log=[];const initial={x:x.slice(),norm:norm(cur.vector),boundary:cur.boundary,c:cur.c};
  for(let it=0;it<maxiter;it++){
    const d=x.length,n=cur.vector.length,J=[],eps=2e-5;
    for(let j=0;j<d;j++){
      const xp=x.slice(),xm=x.slice();xp[j]+=eps;xm[j]-=eps;
      const vp=evalfn(xp).vector,vm=evalfn(xm).vector;
      J.push(vp.map((v,l)=>(v-vm[l])/(2*eps)));
    }
    let accepted=false,record;
    const oldnorm=norm(cur.vector),G=Array.from({length:d},()=>new Array(d).fill(0)),g=new Array(d).fill(0);
    for(let i=0;i<d;i++){
      for(let l=0;l<n;l++)g[i]-=J[i][l]*cur.vector[l];
      for(let j=0;j<=i;j++){let z=0;for(let l=0;l<n;l++)z+=J[i][l]*J[j][l];G[i][j]=G[j][i]=z;}
    }
    for(let trial=0;trial<8;trial++){
      const A=G.map((r,i)=>r.map((z,j)=>z+(i===j?lambda:0)));let dx=solveReal(A,g);
      const size=dx.reduce((s,z)=>s+Math.abs(z),0);if(size>.3)dx=dx.map(z=>z*.3/size);
      const xn=project(x.map((z,j)=>z+dx[j]));dx=xn.map((z,j)=>z-x[j]);
      if(norm(dx)<1e-12)break;
      const nxt=evalfn(xn),pred=cur.vector.map((z,l)=>z+dx.reduce((s,v,j)=>s+v*J[j][l],0));
      const rem=nxt.vector.map((z,l)=>z-pred[l]),newnorm=norm(nxt.vector);
      record={iteration:it,trial,oldnorm,newnorm,eta:norm(pred)/oldnorm,beta:norm(rem)/oldnorm,eta_plus_beta:(norm(pred)+norm(rem))/oldnorm,step_l1:dx.reduce((s,z)=>s+Math.abs(z),0),lambda,x_before:x.slice(),delta:dx,x_after:xn,boundary:nxt.boundary,geometry:geometry(xn,kind)};
      if(newnorm<oldnorm*(1-1e-8)){
        accepted=true;x=xn;cur=nxt;lambda=Math.max(1e-7,lambda/3);break;
      }lambda*=10;
    }
    log.push({...record,accepted});
    process.stdout.write(JSON.stringify({kind,it,accepted,norm:norm(cur.vector),eta:record?.eta,beta:record?.beta,step:record?.step_l1})+'\n');
    if(!accepted)break;
  }
  return {kind,status:'DISCOVERY',initial,final:{x,norm:norm(cur.vector),boundary:cur.boundary,c:cur.c,geometry:geometry(x,kind)},log,M:cur.M,L:cur.L};
}
function checks(){
  const out=[];
  for(const x of [.3,1,3.5,7,9]){
    const h=jy(30,x);let max=0;
    for(let n=0;n<30;n++)max=Math.max(max,Math.abs((h.J[n+1]*h.Y[n]-h.J[n]*h.Y[n+1])*PI*x/2-1));
    out.push({x,J0:h.J[0],Y0:h.Y[0],J1:h.J[1],Y1:h.Y[1],max_relative_wronskian_defect:max});
  }
  const disk=refEval(new Array(9).fill(0).map(()=>0),20,256);
  // Separate exact circular forward comparison; the reflection trial includes fixed asymmetry.
  const A=matrix([()=>({r:3.5})],20,3.5,256),c=cls(A.ar,A.ai,A.br,A.bi),h=jy(20,3.5);
  let err=0;for(let n=-20;n<=20;n++){
    const m=Math.abs(n),j=(n<0&&m%2?-1:1)*h.J[m],u=-j*Math.cos(n*PI/2),v=-j*Math.sin(n*PI/2);
    err=Math.max(err,hypot(c.cr[n+20]-u,c.ci[n+20]-v));
  }
  return {bessel:out,disk_coefficient_max_error:err,disk_boundary:residual(A,c,256).per,reflection_seed_norm:norm(disk.vector),shellA,shellB};
}
function compareFF(a,b){
  const M=Math.max((a.r.length-1)/2,(b.r.length-1)/2),Ma=(a.r.length-1)/2,Mb=(b.r.length-1)/2;let v=0;
  for(let n=-M;n<=M;n++){
    const ar=Math.abs(n)<=Ma?a.r[n+Ma]:0,ai=Math.abs(n)<=Ma?a.im[n+Ma]:0;
    const br=Math.abs(n)<=Mb?b.r[n+Mb]:0,bi=Math.abs(n)<=Mb?b.im[n+Mb]:0;v+=(ar-br)**2+(ai-bi)**2;
  }return Math.sqrt(TAU*v);
}
function refinements(ref,shell){
  const x=ref.final.x,rows=[];let prev=null;
  for(const M of [18,26,34]){
    const z=refEval(x,M,Math.max(256,10*M)),g=t=>graph(t,x,3.5,modesReflect,.35),A=matrix([g],M,3.5,2048,.5);
    rows.push({M,fit_points:z.L,ff_difference_norm:norm(z.vector),dense_boundary:residual(A,z.c,2048).per,change_from_previous_full_F:prev?compareFF(z.ff,prev):null,minQRdiag:z.c.minDiag});prev=z.ff;
  }
  const z=shell.final,sg=shellGraphs(z.x),A=matrix(sg,shell.M,shellA,2048,.5),dense=residual(A,z.c,2048);
  const shellRows=[{M:shell.M,kind:'same exact finite field, off-grid dense evaluation',norm:norm(dense.vector),boundary:dense.per}];
  for(const M of [24,32]){const zz=shellEval(z.x,M,256);const AA=matrix(sg,M,shellA,2048,.5);shellRows.push({M,kind:'refit larger exact source class at unchanged geometry',norm:norm(residual(AA,zz.c,2048).vector),boundary:residual(AA,zz.c,2048).per,minQRdiag:zz.c.minDiag});}
  return {reflection:rows,shell:shellRows};
}
function main(){
  const cfg={classification:'DISCOVERY_ONLY',started_utc:new Date().toISOString(),node:process.version,physics:{k:1,d:[1,0],incident_coefficient:1},reflection:{M:18,L:192,mean:3.5,fixed_sin3:.35,variable_l1_budget:.7,modes:modesReflect},shell:{M:16,L:128,a:shellA,b:shellB,radii_definition:'first two positive zeros of J1',per_wall_l1_budget:.65,modes:modesShell},errors:{roundoff:'UNVALIDATED',actual_response_tail:'UNVALIDATED for reflection',continuous_wall_quadrature:'UNVALIDATED',source_tail_shell:'zero by definition of each finite class',positive_root_claim:false}};
  fs.writeFileSync(path.join(OUT,'probe_input_001.json'),JSON.stringify(cfg,null,2));
  const validation=checks();fs.writeFileSync(path.join(OUT,'probe_checks_001.json'),JSON.stringify(validation,null,2));
  console.log(JSON.stringify({checks:validation}));
  const reflection=optimize('reflection',new Array(9).fill(0),refEval,projectRef,22);
  fs.writeFileSync(path.join(OUT,'reflection_output_001.json'),JSON.stringify(reflection,null,2));
  const shell=optimize('shell',new Array(16).fill(0),shellEval,projectShell,22);
  fs.writeFileSync(path.join(OUT,'shell_output_001.json'),JSON.stringify(shell,null,2));
  const refinement=refinements(reflection,shell);
  fs.writeFileSync(path.join(OUT,'refinement_output_001.json'),JSON.stringify(refinement,null,2));
  console.log(JSON.stringify({refinement,finished_utc:new Date().toISOString()}));
}
if(require.main===module) main();
module.exports={jy,graph,matrix,cls,residual,ff,refEval,shellEval,shellGraphs,geometry,modesReflect,modesShell,shellA,shellB,norm,compareFF};
