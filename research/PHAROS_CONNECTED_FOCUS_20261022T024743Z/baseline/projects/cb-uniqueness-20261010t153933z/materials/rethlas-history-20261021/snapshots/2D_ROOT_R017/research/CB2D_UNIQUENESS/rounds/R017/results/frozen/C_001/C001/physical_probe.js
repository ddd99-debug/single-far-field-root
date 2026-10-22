'use strict';
// AUTHOR DISCOVERY ONLY: no interval certification or full-source inverse bound.
// Recomputes each geometry's original coefficient-one plane-wave response.
const fs=require('fs'), path=require('path');
const OUT=__dirname, PI=Math.PI, EULER=0.5772156649015328606065120900824;
function add(a,b){let s=a[0]+b[0],v=s-a[0],e=(a[0]-(s-v))+(b[0]-v)+a[1]+b[1],h=s+e;return[h,e-(h-s)];}
function neg(a){return[-a[0],-a[1]];}
function mul(a,b){let p=a[0]*b[0],ca=134217729*a[0],cb=134217729*b[0],ah=ca-(ca-a[0]),al=a[0]-ah,bh=cb-(cb-b[0]),bl=b[0]-bh;let e=((ah*bh-p)+ah*bl+al*bh)+al*bl+a[0]*b[1]+a[1]*b[0]+a[1]*b[1],h=p+e;return[h,e-(h-p)];}
function divd(a,b){let q=a[0]/b,r=add(a,neg(mul([q,0],[b,0])));return add([q,0],[(r[0]+r[1])/b,0]);}
function val(a){return a[0]+a[1];}
function besselDirect(x){
  const z=x*x/4; let t0=[1,0],t1=[x/2,0],s0=t0,s1=t1,h=[0,0],sy0=[0,0],sy1=t1;
  for(let m=1;m<180;m++){
    t0=divd(mul(t0,[-z,0]),m*m);t1=divd(mul(t1,[-z,0]),m*(m+1));h=add(h,divd([1,0],m));
    s0=add(s0,t0);s1=add(s1,t1);sy0=add(sy0,mul(h,t0));sy1=add(sy1,mul(add(add(h,h),divd([1,0],m+1)),t1));
    if(m>x+12 && Math.abs(val(t0))+Math.abs(val(t1))<1e-33)break;
  }
  const j0=val(s0),j1=val(s1),ell=Math.log(x/2)+EULER;
  return[j0,(2/PI)*(ell*j0-val(sy0)),j1,(2/PI)*ell*j1-2/(PI*x)-val(sy1)/PI];
}
const DEG=24, nodes=Array.from({length:DEG+1},(_,j)=>Math.cos(PI*j/DEG)), tables=[];
function bessel(x){
  if(x<1)return besselDirect(x);
  let l=Math.floor(x);if(!tables[l])tables[l]=nodes.map(t=>besselDirect(l+(1+t)/2));
  const t=2*(x-l)-1;let den=0,out=[0,0,0,0];
  for(let j=0;j<=DEG;j++){const dif=t-nodes[j];if(Math.abs(dif)<1e-15)return tables[l][j];const w=((j===0||j===DEG)?0.5:1)*(j%2?-1:1)/dif;den+=w;for(let k=0;k<4;k++)out[k]+=w*tables[l][j][k];}
  return out.map(a=>a/den);
}
function geometry(N,r,beta,alpha=PI/5,cx=0,cy=0,gamma=0){
  let t=new Float64Array(N),x=new Float64Array(N),y=new Float64Array(N),nx=new Float64Array(N),ny=new Float64Array(N),speed=new Float64Array(N),kap=new Float64Array(N);
  const ca=Math.cos(alpha),sa=Math.sin(alpha);
  for(let j=0;j<N;j++){
    const tt=2*PI*j/N,c=Math.cos(tt),s=Math.sin(tt);t[j]=tt;
    const v=r*s,vp=r*c,vpp=-r*s,fp=2*beta*v+3*gamma*v*v,fpp=2*beta+6*gamma*v;
    const u=r*c+beta*v*v+gamma*v*v*v,up=-r*s+fp*vp,upp=-r*c+fpp*vp*vp+fp*vpp;
    x[j]=ca*u-sa*v+cx;y[j]=sa*u+ca*v+cy;const dx=ca*up-sa*vp,dy=sa*up+ca*vp;speed[j]=Math.hypot(dx,dy);nx[j]=dy/speed[j];ny[j]=-dx/speed[j];kap[j]=(up*vpp-vp*upp)/speed[j]**3;
  }
  return{N,r,beta,gamma,alpha,cx,cy,t,x,y,nx,ny,speed,kap};
}
function sourceOperators(g){
  const N=g.N,h=2*PI/N,V=new Float64Array(2*N*N),K=new Float64Array(2*N*N),rw=new Float64Array(N),lg=new Float64Array(N);
  for(let j=0;j<N;j++){let sum=0;for(let m=1;m<N/2;m++)sum+=Math.cos(2*PI*m*j/N)/m;rw[j]=-4*PI*sum/N-4*PI*Math.cos(PI*j)/(N*N);lg[j]=j?Math.log(4*Math.sin(PI*j/N)**2):0;}
  for(let i=0;i<N;i++)for(let j=0;j<N;j++){
    const ix=2*(i*N+j),jj=(i-j+N)%N,v=g.speed[j];
    if(i===j){V[ix]=rw[0]*(-v/(4*PI))+h*(-(EULER+Math.log(v/2))/(2*PI))*v;V[ix+1]=h*v/4;K[ix]=-h*g.kap[i]*v/(4*PI);continue;}
    const dx=g.x[i]-g.x[j],dy=g.y[i]-g.y[j],rr=Math.hypot(dx,dy),[j0,y0,j1,y1]=bessel(rr),ax=(dx*g.nx[i]+dy*g.ny[i])/rr;
    const L1=-j0*v/(4*PI),M1=j1*ax*v/(4*PI);
    V[ix]=rw[jj]*L1+h*(-y0*v/4-L1*lg[jj]);V[ix+1]=h*j0*v/4;
    K[ix]=rw[jj]*M1+h*(y1*ax*v/4-M1*lg[jj]);K[ix+1]=-h*j1*ax*v/4;
  }
  return{V,K};
}
function matvec(A,z,N){const out=new Float64Array(2*N);for(let i=0;i<N;i++){let re=0,im=0;for(let j=0;j<N;j++){const a=2*(i*N+j),b=2*j;re+=A[a]*z[b]-A[a+1]*z[b+1];im+=A[a]*z[b+1]+A[a+1]*z[b];}out[2*i]=re;out[2*i+1]=im;}return out;}
function solve(A0,b0,N){
  const A=A0.slice(),b=b0.slice();let minp=Infinity,maxp=0;
  for(let k=0;k<N;k++){
    let piv=k,mag=-1;for(let i=k;i<N;i++){const a=2*(i*N+k),m=A[a]**2+A[a+1]**2;if(m>mag){mag=m;piv=i;}}
    if(!(mag>1e-28))throw new Error('small pivot '+k+' '+mag);
    minp=Math.min(minp,Math.sqrt(mag));maxp=Math.max(maxp,Math.sqrt(mag));
    if(piv!==k){for(let j=k;j<N;j++)for(let c=0;c<2;c++){let a=2*(k*N+j)+c,d=2*(piv*N+j)+c,tmp=A[a];A[a]=A[d];A[d]=tmp;}for(let c=0;c<2;c++){let tmp=b[2*k+c];b[2*k+c]=b[2*piv+c];b[2*piv+c]=tmp;}}
    let p=2*(k*N+k),pr=A[p],pi=A[p+1],den=pr*pr+pi*pi;
    for(let i=k+1;i<N;i++){
      let a=2*(i*N+k),ar=A[a],ai=A[a+1],fr=(ar*pr+ai*pi)/den,fi=(ai*pr-ar*pi)/den;A[a]=0;A[a+1]=0;
      for(let j=k+1;j<N;j++){const ix=2*(i*N+j),kx=2*(k*N+j),kr=A[kx],ki=A[kx+1];A[ix]-=fr*kr-fi*ki;A[ix+1]-=fr*ki+fi*kr;}
      b[2*i]-=fr*b[2*k]-fi*b[2*k+1];b[2*i+1]-=fr*b[2*k+1]+fi*b[2*k];
    }
  }
  const x=new Float64Array(2*N);for(let i=N-1;i>=0;i--){let br=b[2*i],bi=b[2*i+1];for(let j=i+1;j<N;j++){const a=2*(i*N+j);br-=A[a]*x[2*j]-A[a+1]*x[2*j+1];bi-=A[a]*x[2*j+1]+A[a+1]*x[2*j];}const p=2*(i*N+i),pr=A[p],pi=A[p+1],den=pr*pr+pi*pi;x[2*i]=(br*pr+bi*pi)/den;x[2*i+1]=(bi*pr-br*pi)/den;}
  return{x,pivot_min:minp,pivot_max:maxp};
}
function norm2(z,weights){let s=0;for(let i=0;i<z.length/2;i++)s+=(z[2*i]**2+z[2*i+1]**2)*(weights?weights[i]:1);return Math.sqrt(s);}
function maxabs(z){let m=0;for(let i=0;i<z.length/2;i++)m=Math.max(m,Math.hypot(z[2*i],z[2*i+1]));return m;}
function farfield(g,q,M=512){const F=new Float64Array(2*M),h=2*PI/g.N;for(let a=0;a<M;a++){const c=Math.cos(2*PI*a/M),s=Math.sin(2*PI*a/M);let re=0,im=0;for(let j=0;j<g.N;j++){const t=-(c*g.x[j]+s*g.y[j]),cr=Math.cos(t),ci=Math.sin(t),w=h*g.speed[j];re-=w*(q[2*j]*cr-q[2*j+1]*ci);im-=w*(q[2*j]*ci+q[2*j+1]*cr);}F[2*a]=re;F[2*a+1]=im;}return F;}
function subtract(a,b){return a.map((v,i)=>v-b[i]);}
function forward(g){
  const {V,K}=sourceOperators(g),N=g.N,A=new Float64Array(2*N*N),b=new Float64Array(2*N),p=new Float64Array(2*N),pn=new Float64Array(2*N),weights=g.speed.map(v=>v*2*PI/N);
  for(let l=0;l<A.length;l+=2){A[l]=K[l]+V[l+1];A[l+1]=K[l+1]-V[l];}
  for(let j=0;j<N;j++){A[2*(j*N+j)]+=.5;const c=Math.cos(g.x[j]),s=Math.sin(g.x[j]);p[2*j]=c;p[2*j+1]=s;pn[2*j]=-g.nx[j]*s;pn[2*j+1]=g.nx[j]*c;b[2*j]=pn[2*j]+s;b[2*j+1]=pn[2*j+1]-c;}
  const sol=solve(A,b,N),q=sol.x,Vq=matvec(V,q,N),Kq=matvec(K,q,N),rq=matvec(A,q,N);let edir=subtract(Vq,p),eneu=Kq.map((v,i)=>v+.5*q[i]-pn[i]);
  let winding=0,minq=Infinity;for(let i=0;i<N;i++){const j=(i+1)%N;winding+=Math.atan2(q[2*i]*q[2*j+1]-q[2*i+1]*q[2*j],q[2*i]*q[2*j]+q[2*i+1]*q[2*j+1]);minq=Math.min(minq,Math.hypot(q[2*i],q[2*i+1]));}
  const F=farfield(g,q);return{g,q,F,diagnostics:{source_L2:norm2(q,weights),source_min_sample:minq,source_winding_sample:winding/(2*PI),Vq_minus_p_L2:norm2(edir,weights),Vq_minus_p_max_sample:maxabs(edir),Kq_plus_halfq_minus_pn_L2:norm2(eneu,weights),linear_residual_max:maxabs(subtract(rq,b)),farfield_norm_512:norm2(F)*Math.sqrt(2*PI/512),pivot_min:sol.pivot_min,pivot_max:sol.pivot_max}};
}
function fieldAt(sol,target){
  const g=sol.g,q=sol.q,N=g.N,M=target.N,h=2*PI/N,U=new Float64Array(2*M),dn=new Float64Array(2*M);
  for(let i=0;i<M;i++){
    let ur=Math.cos(target.x[i]),ui=Math.sin(target.x[i]),vr=-target.nx[i]*ui,vi=target.nx[i]*ur;
    for(let j=0;j<N;j++){
      const dx=target.x[i]-g.x[j],dy=target.y[i]-g.y[j],r=Math.hypot(dx,dy),[j0,y0,j1,y1]=bessel(r),w=h*g.speed[j],ax=(dx*target.nx[i]+dy*target.ny[i])/r;
      const sr=-y0/4,si=j0/4,dr=y1*ax/4,di=-j1*ax/4;
      ur-=w*(sr*q[2*j]-si*q[2*j+1]);ui-=w*(sr*q[2*j+1]+si*q[2*j]);vr-=w*(dr*q[2*j]-di*q[2*j+1]);vi-=w*(dr*q[2*j+1]+di*q[2*j]);
    }U[2*i]=ur;U[2*i+1]=ui;dn[2*i]=vr;dn[2*i+1]=vi;
  }return{U,dn};
}
function jn(n,x){let term=(x/2)**n;for(let j=2;j<=n;j++)term/=j;let sum=term;for(let j=1;j<120;j++){term*=-(x*x/4)/(j*(n+j));sum+=term;if(Math.abs(term)<1e-30)break;}return sum;}
function diskExact(r,cx,cy,M=512,N=512,maxn=100){
  const H=[],v=besselDirect(r);H[0]=[v[0],v[1]];H[1]=[v[2],v[3]];for(let n=1;n<maxn;n++)H[n+1]=[2*n/r*H[n][0]-H[n-1][0],2*n/r*H[n][1]-H[n-1][1]];
  const F=new Float64Array(2*M),q=new Float64Array(2*N);for(let m=0;m<=maxn;m++){
    const hr=H[m][0],hi=H[m][1],den=hr*hr+hi*hi,j=jn(m,r),fr=4*j*hi/den,fi=4*j*hr/den;
    const pow=m%4,ar=[0,1,0,-1][pow]*2/(PI*r),ai=[-1,0,1,0][pow]*2/(PI*r),qr=(ar*hr+ai*hi)/den,qi=(ai*hr-ar*hi)/den;
    for(let a=0;a<M;a++){const w=m?2*Math.cos(2*PI*m*a/M):1;F[2*a]+=w*fr;F[2*a+1]+=w*fi;}
    for(let a=0;a<N;a++){const w=m?2*Math.cos(2*PI*m*a/N):1;q[2*a]+=w*qr;q[2*a+1]+=w*qi;}
  }
  for(let a=0;a<M;a++){const t=cx*(1-Math.cos(2*PI*a/M))-cy*Math.sin(2*PI*a/M),c=Math.cos(t),s=Math.sin(t),re=F[2*a],im=F[2*a+1];F[2*a]=re*c-im*s;F[2*a+1]=re*s+im*c;}
  const c=Math.cos(cx),s=Math.sin(cx);for(let a=0;a<N;a++){const re=q[2*a],im=q[2*a+1];q[2*a]=re*c-im*s;q[2*a+1]=re*s+im*c;}
  return{F,q};
}
function pack(sol){return{geometry:{N:sol.g.N,r:sol.g.r,beta:sol.g.beta,gamma:sol.g.gamma,alpha:sol.g.alpha,cx:sol.g.cx,cy:sol.g.cy},diagnostics:sol.diagnostics,x:Array.from(sol.g.x),y:Array.from(sol.g.y),speed:Array.from(sol.g.speed),normal_x:Array.from(sol.g.nx),normal_y:Array.from(sol.g.ny),q_interleaved:Array.from(sol.q),F_512_interleaved:Array.from(sol.F)};}
function save(name,o){fs.writeFileSync(path.join(OUT,name),JSON.stringify(o,null,2)+'\n');}
function tableCheck(){let mx=[0,0,0,0];for(let i=0;i<250;i++){let x=.01+36.8*(i+.314159)/250,a=bessel(x),b=besselDirect(x);for(let j=0;j<4;j++)mx[j]=Math.max(mx[j],Math.abs(a[j]-b[j]));}return mx;}
function main(){
  const N=Number(process.argv[2]||256),mode=process.argv[3]||'shear';let record={status:'AUTHOR_DISCOVERY_NOT_CERTIFIED',timestamp:new Date().toISOString(),N,mode,table_comparison_max_abs:tableCheck(),full_source_error_bound:'UNKNOWN',complete_annular_kernel:'UNKNOWN',exact_GL2_source_residual:'UNKNOWN'};
  if(mode==='disk'){
    const sol=forward(geometry(N,2,0,0)),ex=diskExact(2,0,0,512,N);record.disk=pack(sol);record.source_max_error_against_series=maxabs(subtract(sol.q,ex.q));record.farfield_max_error_against_series=maxabs(subtract(sol.F,ex.F));
  } else if(mode==='conformal'){
    const a=3.8317059702075125,b=7.015586669815619,eps=.03,rows=[];
    for(const r of[a,b]){const rho=r/(1-eps*eps*r*r),cx=eps*r*r/(1-eps*eps*r*r),sol=forward(geometry(N,rho,0,0,cx,0)),ex=diskExact(rho,cx,0,512,N);rows.push({reference_radius:r,physical_radius:rho,center_x:cx,source_series_disagreement:maxabs(subtract(sol.q,ex.q)),farfield_series_disagreement:maxabs(subtract(sol.F,ex.F)),...pack(sol)});}
    record.rows=rows;record.physical_residual_norm=norm2(subtract(Float64Array.from(rows[0].F_512_interleaved),Float64Array.from(rows[1].F_512_interleaved)))*Math.sqrt(2*PI/512);
  } else {
    const gamma=mode==='asymmetric'?1/25:0;
    const inner=forward(geometry(N,3,1,PI/5,0,0,gamma));record.inner=pack(inner);record.rows=[];
    const betas=process.argv.slice(4).map(Number);if(!betas.length)betas.push(1,.98,1.02,.94,1.06);
    for(const beta of betas){if(!(3+9*Math.abs(beta-1)<5))throw new Error('unpaid strict nesting');const outer=forward(geometry(N,5,beta,PI/5,0,0,gamma)),tr=fieldAt(inner,outer.g),J=subtract(tr.dn,outer.q),weights=outer.g.speed.map(v=>v*2*PI/N),R=subtract(inner.F,outer.F);const row={beta,...pack(outer),physical_residual_norm:norm2(R)*Math.sqrt(2*PI/512),outer_trace_residual_L2:norm2(tr.U,weights),outer_normal_residual_L2:norm2(J,weights),outer_trace_max_sample:maxabs(tr.U),trace_interleaved:Array.from(tr.U),normal_residual_interleaved:Array.from(J),R_512_interleaved:Array.from(R)};record.rows.push(row);console.log(JSON.stringify({N,beta,gamma,R:row.physical_residual_norm,T:row.outer_trace_residual_L2,J:row.outer_normal_residual_L2,...outer.diagnostics}));}
  }
  save('raw_'+mode+'_'+N+'_'+(process.argv.slice(4).join('_')||'default')+'.json',record);
  console.log(JSON.stringify({mode,N,table:record.table_comparison_max_abs,source_max_error:record.source_max_error_against_series,farfield_max_error:record.farfield_max_error_against_series,physical_residual_norm:record.physical_residual_norm}));
}
if(require.main===module)main();
module.exports={bessel,besselDirect,geometry,sourceOperators,forward,fieldAt,farfield,diskExact,pack,save,norm2,maxabs,subtract,solve,matvec};
