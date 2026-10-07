'use strict';
// Bounded diagnostic, NOT a certified scattering solver or exact matched pair.
// No dependencies. All outputs go to this author's directory.
const fs=require('fs'), path=require('path');
const root=path.resolve(__dirname,'..');
const stamp=()=>new Date().toISOString();
const leg=(t)=>[1,t,(3*t*t-1)/2,(5*t*t*t-3*t)/2,(35*t**4-30*t*t+3)/8];
const dleg=t=>[0,1,3*t,(15*t*t-3)/2,(140*t*t*t-60*t)/8];
const start=[4,.45,.12,0,3.5,0,0,0,0];
const lower=[3,.25,-.25,-.15,3.3,-.25,-.25,-.25,-.25];
const upper=[6,.65,.25,.15,4.5,.25,.25,.25,.25];
const scales=[1,.2,.2,.15,1,.25,.25,.25,.25];
function shape(z,t,outer=false){let P=leg(t),D=dleg(t);
 let r=z[0]*(1+z[1]*P[2]+z[2]*P[3]+z[3]*P[4]);
 let dr=z[0]*(z[1]*D[2]+z[2]*D[3]+z[3]*D[4]);
 if(outer){for(let j=0;j<5;j++){r+=z[4+j]*P[j];dr+=z[4+j]*D[j];}}
 return {r,dr};
}
function coords(z,ts,outer=false,scale=1){return ts.map(t=>{const {r,dr}=shape(z,t,outer),s=Math.sqrt(Math.max(0,1-t*t));return {t,r:r*scale,dr:dr*scale,rho:r*s*scale,z:r*t*scale};});}
function cosnodes(n){return Array.from({length:n},(_,j)=>Math.cos(Math.PI*(j+.5)/n));}
function grid(n){return Array.from({length:n},(_,j)=>-1+2*j/(n-1));}
function kernel(points,sources,nphi,gradient=false){
 const cp=Array.from({length:nphi},(_,j)=>Math.cos(2*Math.PI*(j+.5)/nphi));
 const cols=[],gr=[],gz=[];
 for(const s of sources){let a=new Float64Array(2*points.length),ar=gradient?new Float64Array(a.length):null,az=gradient?new Float64Array(a.length):null;
 for(let i=0;i<points.length;i++){let x=points[i],re=0,im=0,rr=0,ri=0,zr=0,zi=0,dz=x.z-s.z;
 for(let l=0;l<nphi;l++){let D=Math.sqrt(x.rho*x.rho+s.rho*s.rho-2*x.rho*s.rho*cp[l]+dz*dz),c=Math.cos(D),v=Math.sin(D),fr=c/D,fi=v/D;re+=fr;im+=fi;
 if(gradient){let mr=(-fi-fr/D)/D,mi=(fr-fi/D)/D,dr=x.rho-s.rho*cp[l];rr+=mr*dr;ri+=mi*dr;zr+=mr*dz;zi+=mi*dz;}}
 a[2*i]=re/nphi;a[2*i+1]=im/nphi;if(gradient){ar[2*i]=rr/nphi;ar[2*i+1]=ri/nphi;az[2*i]=zr/nphi;az[2*i+1]=zi/nphi;}}
 cols.push(a);if(gradient){gr.push(ar);gz.push(az);}}
 return {cols,gr,gz};
}
function dot(a,b){let re=0,im=0;for(let i=0;i<a.length;i+=2){re+=a[i]*b[i]+a[i+1]*b[i+1];im+=a[i]*b[i+1]-a[i+1]*b[i];}return [re,im];}
function norm(a){let v=0;for(let x of a)v+=x*x;return Math.sqrt(v);}
function submul(v,q,re,im){for(let i=0;i<v.length;i+=2){v[i]-=q[i]*re-q[i+1]*im;v[i+1]-=q[i]*im+q[i+1]*re;}}
function leastComplex(cols,b){let n=cols.length,Q=[],R=Array.from({length:n},()=>new Float64Array(2*n)),diags=[];
 for(let j=0;j<n;j++){let v=new Float64Array(cols[j]);for(let pass=0;pass<2;pass++){for(let i=0;i<j;i++){let [re,im]=dot(Q[i],v);R[i][2*j]+=re;R[i][2*j+1]+=im;submul(v,Q[i],re,im);}}
 let nn=norm(v);diags.push(nn);if(nn<1e-14)throw Error('QR near-zero column '+j+': '+nn);R[j][2*j]=nn;for(let i=0;i<v.length;i++)v[i]/=nn;Q.push(v);}
 const x=new Float64Array(2*n);for(let j=n-1;j>=0;j--){let [re,im]=dot(Q[j],b);for(let l=j+1;l<n;l++){let ar=R[j][2*l],ai=R[j][2*l+1];re-=ar*x[2*l]-ai*x[2*l+1];im-=ar*x[2*l+1]+ai*x[2*l];}x[2*j]=re/R[j][2*j];x[2*j+1]=im/R[j][2*j];}
 return {x,diagRatio:Math.max(...diags)/Math.min(...diags),coefficientNorm:norm(x)};
}
function mul(cols,c){let v=new Float64Array(cols[0].length);for(let j=0;j<cols.length;j++){let a=cols[j],cr=c[2*j],ci=c[2*j+1];for(let i=0;i<v.length;i+=2){v[i]+=a[i]*cr-a[i+1]*ci;v[i+1]+=a[i]*ci+a[i+1]*cr;}}return v;}
function field(sol,points,gradient=false){let K=kernel(points,sol.sources,sol.nphi,gradient),v=mul(K.cols,sol.c),gr=gradient?mul(K.gr,sol.c):null,gz=gradient?mul(K.gz,sol.c):null;
 for(let i=0;i<points.length;i++){let c=Math.cos(points[i].z),s=Math.sin(points[i].z);v[2*i]+=c;v[2*i+1]+=s;if(gradient){gz[2*i]-=s;gz[2*i+1]+=c;}}
 return {v,gr,gz};
}
function solve(z,cfg){const sources=coords(z,cosnodes(cfg.ns),false,cfg.alpha),pts=coords(z,cosnodes(cfg.nc));let K=kernel(pts,sources,cfg.nphi),b=new Float64Array(2*pts.length);for(let i=0;i<pts.length;i++){b[2*i]=-Math.cos(pts[i].z);b[2*i+1]=-Math.sin(pts[i].z);}let ls=leastComplex(K.cols,b);return {sources,c:ls.x,nphi:cfg.nphi,diagRatio:ls.diagRatio,coefficientNorm:ls.coefficientNorm};}
function stats(v){let ss=0,mx=0;for(let i=0;i<v.length;i+=2){let a=v[i]*v[i]+v[i+1]*v[i+1];ss+=a;mx=Math.max(mx,a);}return {rms:Math.sqrt(ss/(v.length/2)),max:Math.sqrt(mx)};}
function evaluate(z,cfg,details=false){const sol=solve(z,cfg),ts=grid(cfg.nr),pts=coords(z,ts,true),out=field(sol,pts,details),result={z:z.slice(),...stats(out.v),res:Array.from(out.v)};
 if(details){const q=[],proj=[],projUnscaled=[],radial=[];let qmin=Infinity,zeros=0;for(let i=0;i<pts.length;i++){let x=pts[i],st=Math.sqrt(Math.max(0,1-x.t*x.t)),a=st*x.dr/x.r,nn=Math.sqrt(1+a*a),nr=(st+a*x.t)/nn,nz=(x.t-a*st)/nn,qr=nr*out.gr[2*i]+nz*out.gz[2*i],qi=nr*out.gr[2*i+1]+nz*out.gz[2*i+1],qa=Math.hypot(qr,qi),cross=qr*out.v[2*i+1]-qi*out.v[2*i];q.push(qr,qi);qmin=Math.min(qmin,qa);if(qa<1e-8)zeros++;proj.push(qa<1e-8?Math.hypot(out.v[2*i],out.v[2*i+1]):cross/qa);projUnscaled.push(cross);radial.push(st*out.gr[2*i]+x.t*out.gz[2*i],st*out.gr[2*i+1]+x.t*out.gz[2*i+1]);}
 let inner=field(sol,coords(z,grid(cfg.ncheck||301))).v;let gaps=ts.map(t=>shape(z,t,true).r-shape(z,t).r);
 Object.assign(result,{innerCheck:stats(inner),diagRatio:sol.diagRatio,coefficientNorm:sol.coefficientNorm,qmin,qzeros:zeros,q,radial,secondPhaseRms:Math.sqrt(proj.reduce((s,x)=>s+x*x,0)/proj.length),secondPhaseMax:Math.max(...proj.map(Math.abs)),secondPhase:proj,secondPhaseUnscaled:projUnscaled,radialGapMinSampled:Math.min(...gaps),radialGapMaxSampled:Math.max(...gaps)});}
 return result;
}
function realSolve(A,b){let n=b.length,M=A.map((r,i)=>[...r,b[i]]);for(let j=0;j<n;j++){let p=j;for(let i=j+1;i<n;i++)if(Math.abs(M[i][j])>Math.abs(M[p][j]))p=i;[M[p],M[j]]=[M[j],M[p]];if(Math.abs(M[j][j])<1e-18)throw Error('singular LM');let a=M[j][j];for(let l=j;l<=n;l++)M[j][l]/=a;for(let i=0;i<n;i++)if(i!==j){let f=M[i][j];for(let l=j;l<=n;l++)M[i][l]-=f*M[j][l];}}return M.map(r=>r[n]);}
function optim(initial,cfg,opt={}){let z=initial.slice(),cur=evaluate(z,cfg),lambda=.02,history=[];let active=opt.active||[0,1,2,3,4,5,6,7,8];const logfile=opt.logfile;
 const log=x=>{history.push(x);let str=JSON.stringify(x);console.log(str);if(logfile)fs.appendFileSync(logfile,str+'\n');};log({event:'initial',utc:stamp(),z,rms:cur.rms,max:cur.max});
 for(let iter=0;iter<(opt.iterations||20);iter++){let J=[];for(let j of active){let zz=z.slice(),hh=2e-4*scales[j];zz[j]+=hh;let e=evaluate(zz,cfg);J.push(e.res.map((v,i)=>(v-cur.res[i])/2e-4));}
 let n=J.length,A=Array.from({length:n},()=>Array(n).fill(0)),b=Array(n).fill(0),m=cur.res.length;for(let j=0;j<n;j++){for(let l=0;l<n;l++){let s=0;for(let i=0;i<m;i++)s+=J[j][i]*J[l][i];A[j][l]=s/m;}for(let i=0;i<m;i++)b[j]-=J[j][i]*cur.res[i]/m;}
 let accepted=false;for(let trial=0;trial<6;trial++){let B=A.map((r,j)=>r.map((x,l)=>x+(j===l?lambda:0))),h=realSolve(B,b),hh=Math.max(...h.map(Math.abs));if(hh>.6)h=h.map(v=>v*.6/hh);let zz=z.slice();for(let j=0;j<n;j++){let p=active[j];zz[p]=Math.max(lower[p],Math.min(upper[p],zz[p]+scales[p]*h[j]));}let next=evaluate(zz,cfg);if(next.rms<cur.rms-1e-9){let delta=Math.sqrt(zz.reduce((s,x,j)=>s+((x-z[j])/scales[j])**2,0));z=zz;cur=next;lambda=Math.max(lambda*.4,1e-6);log({event:'accepted',utc:stamp(),iter,trial,z,rms:cur.rms,max:cur.max,scaledStep:delta,lambda});accepted=true;break;}lambda*=5;}
 if(!accepted){log({event:'no_descent',utc:stamp(),iter,lambda});break;}}
 return {z,history,final:evaluate(z,{...cfg,ncheck:401},true)};
}
module.exports={leg,dleg,start,lower,upper,scales,shape,coords,cosnodes,grid,kernel,leastComplex,field,solve,stats,evaluate,optim,root,stamp};
if(require.main===module){let mode=process.argv[2]||'baseline',cfg={ns:48,nc:112,nphi:96,nr:81,alpha:.72};let filename=process.argv[3]||mode+'_'+Date.now()+'.json';let result;
 if(mode==='baseline'){result={utc:stamp(),cfg,initial:evaluate(start,cfg,true)};}
 else if(mode==='optimize'){result={utc:stamp(),cfg,result:optim(start,cfg,{iterations:24,logfile:path.join(root,'logs',filename+'.jsonl')})};}
 else throw Error('unknown mode');
 fs.writeFileSync(path.join(root,'logs',filename),JSON.stringify(result,null,2));if(mode==='baseline'){const {res,q,radial,secondPhase,secondPhaseUnscaled,...summary}=result.initial;console.log(JSON.stringify({cfg,...summary},null,2));}
}
