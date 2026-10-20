'use strict';
// Controlled removal of a coefficient surrogate, not removal of physical geometry.
const fs=require('fs'),path=require('path'),p=require('./nonlinear_probe_001.js'),q=require('./constrained_continuation_002.js');
const start=JSON.parse(fs.readFileSync(path.join(__dirname,'constrained_output_002.json'))).final.x;
const caps={rmin:2.45,rmax:4.55,L:2.86186594,K:8.98249954,coefficient_l1:2};
function solve(A,b){A=A.map(r=>r.slice());b=b.slice();for(let k=0;k<b.length;k++){let t=k;for(let i=k+1;i<b.length;i++)if(Math.abs(A[i][k])>Math.abs(A[t][k]))t=i;[A[t],A[k]]=[A[k],A[t]];[b[t],b[k]]=[b[k],b[t]];for(let i=k+1;i<b.length;i++){const z=A[i][k]/A[k][k];for(let j=k+1;j<b.length;j++)A[i][j]-=z*A[k][j];b[i]-=z*b[k];}}for(let i=b.length-1;i>=0;i--){for(let j=i+1;j<b.length;j++)b[i]-=A[i][j]*b[j];b[i]/=A[i][i];}return b;}
function geometry(x,N=4096){
 const weighted=[1,2,3,4].map(k=>.35*3**k+x.reduce((s,v,j)=>s+Math.abs(v)*p.modesReflect[j][0]**k,0));
 let mn=Infinity,mx=-Infinity,L=0,K=0;const h=Math.PI/N;
 for(let j=0;j<N;j++){
  const t=2*Math.PI*(j+.5)/N,g=p.graph(t,x,3.5,p.modesReflect,.35);
  const r3=-9.45*Math.cos(3*t)+x.reduce((s,v,l)=>{const [n,si]=p.modesReflect[l];return s+v*n**3*(si?-Math.cos(n*t):Math.sin(n*t));},0);
  const pad=h*Math.abs(g.rp)+.5*h*h*weighted[1];mn=Math.min(mn,g.r-pad);mx=Math.max(mx,g.r+pad);
  L=Math.max(L,Math.abs(g.rp)+h*Math.abs(g.rpp)+.5*h*h*weighted[2]);K=Math.max(K,Math.abs(g.rpp)+h*Math.abs(r3)+.5*h*h*weighted[3]);
 }
 const B=.35+q.l1(x),out={rmin:Math.max(3.5-B,mn),rmax:Math.min(3.5+B,mx),L:Math.min(weighted[0],L),K:Math.min(weighted[1],K),weighted,coefficient_l1:q.l1(x),grid:N,classification:'floating second-order continuous interpolation bound; final exact endpoint needs outward interval check'};
 out.feasible=out.rmin>caps.rmin+1e-6&&out.rmax<caps.rmax-1e-6&&out.L<caps.L-1e-6&&out.K<caps.K-1e-6&&out.coefficient_l1<=caps.coefficient_l1;
 out.reach_lower_formula=4*caps.rmin**2/(Math.PI**2*(caps.rmax+2*caps.L+caps.K));
 out.hausdorff_lower_formula=Math.min(caps.rmin/2,Math.sqrt(2)*.35/(1+Math.PI*caps.L/caps.rmin));return out;
}
function run(){let x=start.slice(),M=26,L=384,z=p.refEval(x,M,L),lambda=.01;const log=[];
 const initial={x:x.slice(),norm:p.norm(z.vector),geometry:geometry(x)};
 for(let it=0;it<20;it++){
  const J=q.jac(x,z,M,L),G=J.map(a=>J.map(b=>q.dot(a,b))),g=J.map(a=>-q.dot(a,z.vector));let accepted=false;
  for(let trial=0;trial<7;trial++){
   let d=solve(G.map((r,i)=>r.map((v,j)=>v+(i===j?lambda:0))),g);const size=q.l1(d);if(size>.15)d=d.map(v=>v*.15/size);
   for(let k=0;k<10;k++){
    const delta=d.map(v=>v*2**-k),xn=x.map((v,j)=>v+delta[j]),geo=geometry(xn),pred=z.vector.map((v,k)=>v+delta.reduce((s,w,j)=>s+w*J[j][k],0));
    const row={it,trial,k,lambda,x_before:x,x_after:xn,delta,step_l1:q.l1(delta),geometry:geo,old:p.norm(z.vector),eta:p.norm(pred)/p.norm(z.vector)};
    if(!geo.feasible){row.accepted=false;row.reason='protected geometry guard';log.push(row);continue;}
    const zn=p.refEval(xn,M,L),rem=zn.vector.map((v,j)=>v-pred[j]);row.new=p.norm(zn.vector);row.beta=p.norm(rem)/p.norm(z.vector);row.remainder_norm=p.norm(rem);row.boundary=zn.boundary;row.accepted=row.new<row.old-1e-7;log.push(row);
    if(row.accepted){console.log(JSON.stringify({it,trial,k,old:row.old,new:row.new,eta:row.eta,beta:row.beta,step:row.step_l1,geo}));x=xn;z=zn;accepted=true;lambda=Math.max(1e-5,lambda/3);break;}
   }
   if(accepted)break;lambda*=10;
  }
  if(!accepted){console.log(JSON.stringify({stalled:it,E:p.norm(z.vector),geometry:geometry(x)}));break;}
 }
 const A=p.matrix([t=>p.graph(t,x,3.5,p.modesReflect,.35)],M,3.5,4096,.5);
 fs.writeFileSync(path.join(__dirname,'geometric_output_002.json'),JSON.stringify({status:'DISCOVERY_ONLY',initial,caps,M,L,log,final:{x,E:p.norm(z.vector),boundary:z.boundary,offgrid_boundary:p.residual(A,z.c,4096).per,geometry:geometry(x),coefficients:z.c},at_utc:new Date().toISOString()},null,2));
}
if(require.main===module)run();module.exports={geometry,caps,solve};
