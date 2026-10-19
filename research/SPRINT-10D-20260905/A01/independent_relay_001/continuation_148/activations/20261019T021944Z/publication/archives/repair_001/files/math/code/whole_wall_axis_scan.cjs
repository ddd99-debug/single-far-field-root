'use strict';
// Ordinary double precision, RK4 and finite samples. NO certification of infima or flow existence.
const fs=require('fs');
const C=(r,i=0)=>[r,i], add=(a,b)=>[a[0]+b[0],a[1]+b[1]], neg=a=>[-a[0],-a[1]], sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], sc=(a,k)=>[a[0]*k,a[1]*k], abs=a=>Math.hypot(...a), sq=a=>mul(a,a);
const dot=(a,b)=>a.reduce((s,x,j)=>add(s,mul(x,b[j])),C(0));
const cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))];
const fp=x=>add(sc(mul(sq(x),x),4),sc(x,2)),fpp=x=>add(sc(sq(x),12),C(2)), f=x=>add(sq(sq(x)),sq(x));
const a2=(Math.sqrt(5)-1)/2;
function field(s,which){const [x,v,w]=s,p=fp(x),pv=fp(v),pw=fp(w),zero=C(0),one=C(1);let V,J;
 if(which==='W') {const psi=sub(one,sc(sq(w),1/a2)),dp=sc(w,-2/a2);V=[neg(mul(psi,pv)),mul(psi,p),zero];J=[[zero,neg(mul(psi,fpp(v))),neg(mul(dp,pv))],[mul(psi,fpp(x)),zero,mul(dp,p)],[zero,zero,zero]];}
 else {const h=add(one,x);V=[neg(mul(h,pw)),zero,mul(h,p)];J=[[neg(pw),zero,neg(mul(h,fpp(w)))],[zero,zero,zero],[add(p,mul(h,fpp(x))),zero,zero]];}
 const out=V.slice();for(let j=0;j<3;j++)for(let k=0;k<3;k++){let z=zero;for(let l=0;l<3;l++)z=add(z,mul(J[j][l],s[3+3*l+k]));out.push(z);}return out;
}
function advance(state,z,which,step=.00075){const n=Math.max(1,Math.ceil(abs(z)/step)),h=sc(z,1/n);let s=state.map(x=>x.slice());
 for(let k=0;k<n;k++){const k1=field(s,which).map(v=>mul(h,v)),p2=s.map((x,j)=>add(x,sc(k1[j],.5))),k2=field(p2,which).map(v=>mul(h,v)),p3=s.map((x,j)=>add(x,sc(k2[j],.5))),k3=field(p3,which).map(v=>mul(h,v)),p4=s.map((x,j)=>add(x,k3[j])),k4=field(p4,which).map(v=>mul(h,v));s=s.map((x,j)=>add(x,sc(add(add(k1[j],sc(k2[j],2)),add(sc(k3[j],2),k4[j])),1/6)));if(s.some(x=>!Number.isFinite(x[0])||!Number.isFinite(x[1])||abs(x)>1e8))return null;}return s;}
const norm=x=>Math.hypot(...x),rDot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0),rCross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const sources=[];function source(n,label){const nn=norm(n);n=n.map(x=>x/nn);const c4=n.reduce((s,x)=>s+x**4,0),r=Math.sqrt(2/(1+Math.sqrt(1+4*c4))),X=n.map(x=>r*x);if(sources.some(s=>norm(s.X.map((x,j)=>x-X[j]))<1e-9))return;const g=X.map(x=>4*x**3+2*x),gn=norm(g),unit=g.map(x=>x/gn),axis=Math.abs(unit[0])<.8?[1,0,0]:[0,1,0],e1=rCross(unit,axis),en=norm(e1),E=e1.map(x=>x/en),E2=rCross(unit,E);sources.push({X,label,E,E2});}
for(let j=0;j<96;j++){let z=1-2*(j+.5)/96,angle=j*Math.PI*(3-Math.sqrt(5));source([Math.sqrt(1-z*z)*Math.cos(angle),Math.sqrt(1-z*z)*Math.sin(angle),z],'sphere'+j);}
for(let j=0;j<64;j++)source([Math.cos(j*Math.PI/32),Math.sin(j*Math.PI/32),0],'central'+j);
source([0,0,1],'ellmax');source([0,0,-1],'ellmin');
const initial=sources.map(({X})=>[...X.map(x=>C(x)),...Array.from({length:9},(_,j)=>C(j%4===0?1:0))]);
const apply=(s,v)=>Array.from({length:3},(_,j)=>v.reduce((o,x,k)=>add(o,sc(s[3+3*j+k],x)),C(0)));
function analyze(states){let bad=[],minPair={value:Infinity},minDiag={value:Infinity},minArea={value:Infinity},minReal=Infinity,maxP=0,maxVolume=0;
for(let j=0;j<states.length;j++){const s=states[j];if(!s){bad.push(sources[j].label);continue;}maxP=Math.max(maxP,abs(sub(add(add(f(s[0]),f(s[1])),f(s[2])),C(1))));const e=apply(s,sources[j].E),g=apply(s,sources[j].E2),n=cross(e,g),area=dot(n,n);if(abs(area)<minArea.value)minArea={value:abs(area),complex:area,source:sources[j].label};const det=dot(s.slice(3,6),cross(s.slice(6,9),s.slice(9,12)));maxVolume=Math.max(maxVolume,abs(det));for(let k=0;k<96;k++){let angle=k*Math.PI/96,t=e.map((x,l)=>add(sc(x,Math.cos(angle)),sc(g[l],Math.sin(angle)))),q=dot(t,t);if(abs(q)<minDiag.value)minDiag={value:abs(q),complex:q,source:sources[j].label,angle};}
for(let k=0;k<j;k++){if(!states[k])continue;const dx=sources[j].X.map((x,l)=>x-sources[k].X[l]),den=rDot(dx,dx),q=sc(dot(s.slice(0,3).map((x,l)=>sub(x,states[k][l])),s.slice(0,3).map((x,l)=>sub(x,states[k][l]))),1/den);minReal=Math.min(minReal,q[0]);if(abs(q)<minPair.value)minPair={value:abs(q),complex:q,pair:[sources[k].label,sources[j].label]};}}
return{failed_samples:bad,min_normalized_pair:minPair,min_sampled_real_tangent:minDiag,min_area_square:minArea,min_pair_realpart:minReal,max_P_error:maxP,max_abs_volume_det:maxVolume};}
const levels=[0,.10,.125,.1321751104497369,.14,.18,.22],zetas=[[0,0],[.05,0],[.2,0],[.5,0],[0,.2],[.2/Math.sqrt(2),.2/Math.sqrt(2)]];
let states=initial,old=0,rows=[];
for(const s of levels){if(s!==old)states=states.map(x=>x&&advance(x,C(0,s-old),'W'));old=s;for(const z of zetas){const transformed=(z[0]===0&&z[1]===0)?states:states.map(x=>x&&advance(x,z,'Z'));const row={normalized_imag_W_time:s,Z_time:z,...analyze(transformed)};rows.push(row);console.log(JSON.stringify(row));}}
const out={evidence:'UNVALIDATED_FLOAT_DIAGNOSTIC_ONLY',scope:'original coordinate-direction, ell0=0 calibration; entire sphere sampling plus central leaf; complete DW and DZ variational matrices',warning:'Finite samples and RK4 do not certify a full-wall infimum, exact first collision, path connectivity, root branch, original target novelty, or physical identity.',source_count:sources.length,sources,step:.00075,rows};fs.writeFileSync('results/c148/logs/whole_wall_axis_scan_001.json',JSON.stringify(out,null,2)+'\n');
