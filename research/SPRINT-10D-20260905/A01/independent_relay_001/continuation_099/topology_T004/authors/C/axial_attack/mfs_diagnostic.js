// Author C axial physical forward diagnostic. Pure JavaScript; no dependencies.
// Numerical exploration ONLY, not an exact physical solve or certified theorem.
// Sources are rings strictly inside the actual material. Complex coefficients
// are determined by least squares against coefficient-one -exp(+/- i z) on
// the whole meridian; they are NOT independent physical controls.
// Coordinates X=k*x. Both actual positive-incidence physical obstacles are
// solved: the minus bowl uses reflected nodes with RHS -exp(-i z).
function cpoint(th,R,a,c,shrink=1){
  const v=shrink*Math.sqrt(1+c)*Math.sin(th);
  const w=shrink*Math.sqrt(1+c)*Math.cos(th);
  const y=v/Math.sqrt(1-c), yy=y*y;
  const t=(yy-1)/(yy+1), h=w/Math.sqrt(1+yy), r=R+a*h;
  return [r*2*y/(1+yy),r*t];
}
function ringKernel(x,y,cosines){
  let re=0,im=0;
  const b=2*x[0]*y[0], aa=x[0]*x[0]+y[0]*y[0]+(x[1]-y[1])**2;
  for(const co of cosines){
    const rr=Math.sqrt(Math.max(aa-b*co,1e-30));
    re+=Math.cos(rr)/rr; im+=Math.sin(rr)/rr;
  }
  const fac=1/(4*Math.PI*cosines.length);
  return [re*fac,im*fac];
}
function cdot(a,b){
  let re=0,im=0;
  for(let i=0;i<a.length;i+=2){
    re+=a[i]*b[i]+a[i+1]*b[i+1];
    im+=a[i]*b[i+1]-a[i+1]*b[i];
  }
  return [re,im];
}
function cnorm(a){let v=0; for(const x of a)v+=x*x; return Math.sqrt(v);}
function caxpy(v,q,re,im){
  for(let i=0;i<v.length;i+=2){
    v[i]-=q[i]*re-q[i+1]*im;
    v[i+1]-=q[i]*im+q[i+1]*re;
  }
}
function complexQRsolve(columns,rhss,tol){
  const n=columns.length, p=rhss.length;
  const perm=Array.from({length:n},(_,j)=>j);
  const scales=columns.map(cnorm);
  const cols=columns.map((c,j)=>Float64Array.from(c,x=>x/scales[j]));
  const norms=cols.map(cnorm);
  const R=Array.from({length:n},()=>new Float64Array(2*n));
  const Y=Array.from({length:p},()=>new Float64Array(2*n));
  let rank=0;
  for(let k=0;k<n;k++){
    let pivot=k;
    for(let j=k+1;j<n;j++) if(norms[j]>norms[pivot])pivot=j;
    [cols[k],cols[pivot]]=[cols[pivot],cols[k]];
    [norms[k],norms[pivot]]=[norms[pivot],norms[k]];
    [perm[k],perm[pivot]]=[perm[pivot],perm[k]];
    for(let i=0;i<k;i++){
      for(let off=0;off<2;off++){
        const z=R[i][2*k+off];R[i][2*k+off]=R[i][2*pivot+off];R[i][2*pivot+off]=z;
      }
    }
    const nk=cnorm(cols[k]);
    if(nk<tol)break;
    R[k][2*k]=nk;
    const q=cols[k];
    for(let i=0;i<q.length;i++)q[i]/=nk;
    for(let b=0;b<p;b++){
      const z=cdot(q,rhss[b]);Y[b][2*k]=z[0];Y[b][2*k+1]=z[1];
    }
    for(let j=k+1;j<n;j++){
      let z=cdot(q,cols[j]);caxpy(cols[j],q,z[0],z[1]);
      const zz=cdot(q,cols[j]);caxpy(cols[j],q,zz[0],zz[1]);
      R[k][2*j]=z[0]+zz[0];R[k][2*j+1]=z[1]+zz[1];
      norms[j]=cnorm(cols[j]);
    }
    rank=k+1;
  }
  const solutions=[];
  for(let b=0;b<p;b++){
    const x=new Float64Array(2*n);
    for(let i=rank-1;i>=0;i--){
      let re=Y[b][2*i],im=Y[b][2*i+1];
      for(let j=i+1;j<rank;j++){
        re-=R[i][2*j]*x[2*j]-R[i][2*j+1]*x[2*j+1];
        im-=R[i][2*j]*x[2*j+1]+R[i][2*j+1]*x[2*j];
      }
      x[2*i]=re/R[i][2*i];x[2*i+1]=im/R[i][2*i];
    }
    const result=new Float64Array(2*n);
    for(let j=0;j<n;j++){
      result[2*perm[j]]=x[2*j]/scales[perm[j]];
      result[2*perm[j]+1]=x[2*j+1]/scales[perm[j]];
    }
    solutions.push(result);
  }
  return {solutions,rank,qr_diagonal_ratio:rank?R[0][0]/R[rank-1][2*(rank-1)]:null,
    scaled_qr_diagonals:Array.from({length:rank},(_,i)=>R[i][2*i]),column_scales:scales};
}
function jzero(t){
  let term=1,sum=1;
  for(let j=1;j<100;j++){
    term*=-(t*t)/(4*j*j);sum+=term;
    if(Math.abs(term)<1e-17)break;
  }
  return sum;
}
function evaluateField(x,sources,coeff,cosines,incidentSign=1){
  let re=Math.cos(x[1]),im=incidentSign*Math.sin(x[1]);
  for(let j=0;j<sources.length;j++){
    const g=ringKernel(x,sources[j],cosines);
    re+=coeff[2*j]*g[0]-coeff[2*j+1]*g[1];
    im+=coeff[2*j]*g[1]+coeff[2*j+1]*g[0];
  }
  return [re,im];
}
function mfsAxial(opts={}){
  const R=opts.R??4,a=opts.a??1,c=opts.c??0.5;
  const n=opts.n??40, nq=opts.nq??256, shrink=opts.shrink??0.8, tol=opts.tol??1e-11;
  if(!(R>a*Math.sqrt(1+c)&&a>0&&c>0&&c<1&&shrink>0&&shrink<1))throw Error("Invalid geometry");
  const cosines=Array.from({length:nq},(_,j)=>Math.cos(2*Math.PI*j/nq));
  const fitCount=2*n+2;
  const sources=Array.from({length:n},(_,j)=>cpoint(Math.PI*(j+0.5)/n,R,a,c,shrink));
  const boundary=Array.from({length:fitCount},(_,j)=>cpoint(Math.PI*j/(fitCount-1),R,a,c));
  const rhsPlus=new Float64Array(2*fitCount),rhsMinus=new Float64Array(2*fitCount);
  boundary.forEach((x,i)=>{
    rhsPlus[2*i]=rhsMinus[2*i]=-Math.cos(x[1]);
    rhsPlus[2*i+1]=-Math.sin(x[1]);rhsMinus[2*i+1]=Math.sin(x[1]);
  });
  const columns=sources.map(y=>{
    const col=new Float64Array(2*fitCount);
    boundary.forEach((x,i)=>{const z=ringKernel(x,y,cosines);col[2*i]=z[0];col[2*i+1]=z[1];});
    return col;
  });
  const solved=complexQRsolve(columns,[rhsPlus,rhsMinus],tol);
  const coeff=solved.solutions;
  const errors=[0,0], fitErrors=[0,0], rms=[0,0];
  const holdCount=6*n+3;
  for(let side=0;side<2;side++){
    for(const x of boundary){
      const v=evaluateField(x,sources,coeff[side],cosines,side? -1:1);
      fitErrors[side]=Math.max(fitErrors[side],Math.hypot(...v));
    }
    for(let i=0;i<holdCount;i++){
      const x=cpoint(Math.PI*(i+0.371)/holdCount,R,a,c);
      const v=evaluateField(x,sources,coeff[side],cosines,side? -1:1),mag=Math.hypot(...v);
      errors[side]=Math.max(errors[side],mag);rms[side]+=mag*mag/holdCount;
    }
  }
  const far=[],farCount=121;
  let energy=0,maxDiff=0;
  for(let i=0;i<farCount;i++){
    const mu=-1+2*i/(farCount-1);
    let pr=0,pi=0,mr=0,mi=0;
    for(let j=0;j<n;j++){
      const J=jzero(sources[j][0]*Math.sqrt(Math.max(0,1-mu*mu)));
      const co=J*Math.cos(mu*sources[j][1]),si=J*Math.sin(mu*sources[j][1]);
      pr+=coeff[0][2*j]*co+coeff[0][2*j+1]*si;
      pi+=coeff[0][2*j+1]*co-coeff[0][2*j]*si;
      mr+=coeff[1][2*j]*co-coeff[1][2*j+1]*si;
      mi+=coeff[1][2*j+1]*co+coeff[1][2*j]*si;
    }
    const dr=pr-mr,di=pi-mi,mag=Math.hypot(dr,di);
    const weight=(i===0||i===farCount-1)?0.5:1;
    energy+=weight*mag*mag/(farCount-1);maxDiff=Math.max(maxDiff,mag);
    far.push({mu,plus:[pr,pi],minus:[mr,mi],difference:[dr,di]});
  }
  const exposed=[];
  for(let i=0;i<=40;i++){
    const t=0.025+0.975*i/40,rr=R+a*Math.sqrt(c+t);
    const x=[rr*Math.sqrt(Math.max(0,1-t*t)),rr*t];
    const value=evaluateField(x,sources,coeff[0],cosines,1);
    exposed.push({t,r:rr,value,abs:Math.hypot(...value)});
  }
  const hidden=[];
  for(const x of [[0,0],[0,1],[0,-1],[1,0]]){
    const up=evaluateField(x,sources,coeff[0],cosines,1);
    const reflected=evaluateField([x[0],-x[1]],sources,coeff[1],cosines,-1);
    hidden.push({point:x,U_plus:up,U_minus:reflected});
  }
  return {status:"UNCERTIFIED_DIAGNOSTIC",parameters:{R,a,c,n,nq,shrink,tol},
    normalization:"dimensionless X=k*x, p=exp(iZ); reported far fields are k*f_physical",
    rank:solved.rank,qr_diagonal_ratio:solved.qr_diagonal_ratio,
    scaled_qr_diagonals:solved.scaled_qr_diagonals,
    fit_boundary_max:fitErrors,holdout_boundary_max:errors,holdout_boundary_rms:rms.map(Math.sqrt),
    sampled_farfield_difference_rms:Math.sqrt(energy),sampled_farfield_difference_max:maxDiff,
    exposed_wall_max:Math.max(...exposed.map(v=>v.abs)),
    exposed_pole:exposed[exposed.length-1],hidden,sources,
    coefficients:coeff.map(v=>Array.from(v)),farfield_samples:far,exposed_wall_samples:exposed,
    warnings:["No interval error bound","No certified meridional or angular quadrature tail","QR diagonal ratio is not condition number","A small boundary sample residual does not certify the physical response","No exact or approximate collision is asserted"]};
}
if(typeof module!=="undefined"&&module.exports)module.exports={mfsAxial};

