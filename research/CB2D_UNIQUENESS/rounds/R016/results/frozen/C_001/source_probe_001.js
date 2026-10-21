'use strict';
// DISCOVERY arithmetic only. Exact definitions/formulas are in the derivation.
// No dependency packages, network, other files or physical incident fields.
const fs=require('fs'), path=require('path');
const out=__dirname;
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], sub=(a,b)=>[a[0]-b[0],a[1]-b[1]], sc=(a,s)=>[a[0]*s,a[1]*s];
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const div=(a,b)=>sc([a[0]*b[0]+a[1]*b[1],a[1]*b[0]-a[0]*b[1]],1/(b[0]*b[0]+b[1]*b[1]));
const abs2=a=>a[0]*a[0]+a[1]*a[1], conj=a=>[a[0],-a[1]], ipow=n=>[[1,0],[0,1],[-1,0],[0,-1]][((n%4)+4)%4];
const gamma=0.5772156649015328606;
function fact(n){let v=1;for(let j=2;j<=n;j++)v*=j;return v;}
function harm(n){let v=0;for(let j=1;j<=n;j++)v+=1/j;return v;}
function jy(n,x){
 let term=(x/2)**n/fact(n),j=term,sum=(harm(n)-2*gamma)*term;
 let hk=0,hn=harm(n);
 for(let l=1;l<=90;l++){term*=-(x*x/4)/(l*(n+l));hk+=1/l;hn+=1/(n+l);j+=term;sum+=(hk+hn-2*gamma)*term;}
 let neg=0; for(let l=0;l<n;l++)neg+=fact(n-l-1)/fact(l)*(x/2)**(2*l-n);
 return [j,(2*Math.log(x/2)*j-neg-sum)/Math.PI];
}
function jyd(n,x){return sub(sc(jy(n,x),n/x),jy(n+1,x));}
function root(lo,hi){for(let it=0;it<55;it++){let mid=(lo+hi)/2;if(jy(1,lo)[0]*jy(1,mid)[0]<=0)hi=mid;else lo=mid;}return (lo+hi)/2;}
const a=root(3.83,3.84), b=root(7.01,7.02), M=50;
function qcoef(n,R){return div(mul([0,-2/(Math.PI*R)],ipow(Math.abs(n))),jy(Math.abs(n),R));}
function lambdaO(n){return div(jyd(Math.abs(n),b),jy(Math.abs(n),b));}
function lambdaA(n){n=Math.abs(n);if(n===1)throw Error('resonant multiplier requested');let A=jy(n,a),B=jy(n,b),D=jyd(n,b);return (D[0]*A[1]-D[1]*A[0])/(B[0]*A[1]-B[1]*A[0]);}
const coeff=(F,n)=>F.get(n)||[0,0];
function conv(g,F,n){let z=[0,0];for(const [l,v] of g)z=add(z,mul(v,coeff(F,n-l)));return z;}
function harmonic(n,sine=false,scale=1){return new Map([[n,sine?[0,-scale/2]:[scale/2,0]],[-n,sine?[0,scale/2]:[scale/2,0]]]);}
function evaluate(F,t){let z=[0,0];for(const [n,v]of F)z=add(z,mul(v,[Math.cos(n*t),Math.sin(n*t)]));return z;}
const q=new Map(),z=new Map(),e=new Map();for(let n=-M;n<=M;n++){let v=qcoef(n,b);q.set(n,v);(Math.abs(n)===1?z:e).set(n,v);}
const norm=F=>Math.sqrt(2*Math.PI*b*[...F.values()].reduce((s,v)=>s+abs2(v),0));
function sourceDerivative(g){
 let dE=0,der=new Map();
 for(let n=-M;n<=M;n++){
   if(Math.abs(n)===1)continue;
   let v=add(sc(mul(lambdaO(n),conv(g,q,n)),-1),sub(sc(conv(g,z,n),lambdaA(n)),sc(conv(g,e,n),1/(2*b))));
   der.set(n,v);dE+=mul(conj(coeff(e,n)),v)[0];
 }
 return {d_half_squared:2*Math.PI*b*dE,d_norm:2*Math.PI*b*dE/norm(e),complement_derivative_norm:norm(der)};
}
function secondCompensator(g){
 const c=new Map([[1,[.5,0]],[-1,[.5,0]]]),s=new Map([[1,[0,-.5]],[-1,[0,.5]]]);
 const bases=[c,s],K=4096,R=[[0,0],[0,0]];
 let nb=[];for(const f of bases){let F=new Map();for(let n=-20;n<=20;n++){let v=conv(g,f,n);if(abs2(v)>1e-30){if(Math.abs(n)===1)throw Error('inadmissible tangent');F.set(n,sc(v,lambdaA(n)));}}nb.push(F);}
 for(let j=0;j<K;j++){let t=2*Math.PI*j/K,G=evaluate(g,t)[0],v=[Math.cos(t),Math.sin(t)];for(let i=0;i<2;i++)for(let h=0;h<2;h++)R[i][h]+= (G*v[h]*evaluate(nb[i],t)[0]+G*G*v[i]*v[h]/(2*b))*2/K;}
 // R_ij is integral RHS/pi; integral beta cos^2/pi=beta0+betac/2.
 return {beta0:(R[0][0]+R[1][1])/2,betac:R[0][0]-R[1][1],betas:R[0][1]+R[1][0],matrix_over_pi:R};
}
let minq=Infinity,minat=0,derbound=0,wind=0,prev=evaluate(q,0);
for(const [n,v]of q)derbound+=Math.abs(n)*Math.sqrt(abs2(v));
for(let j=1;j<=8192;j++){let t=2*Math.PI*j/8192,v=evaluate(q,t);if(abs2(v)<minq){minq=abs2(v);minat=t;}wind+=Math.atan2(mul(conj(prev),v)[1],mul(conj(prev),v)[0]);prev=v;}
const controls=[];for(let n=1;n<=12;n++){if(n===2)continue;controls.push({n,cos:sourceDerivative(harmonic(n)),sin:sourceDerivative(harmonic(n,true))});}
let mixed=harmonic(3);for(const [n,v]of harmonic(4,true,.5))mixed.set(n,v);
let ff2=0;for(let n=-M;n<=M;n++){const m=Math.abs(n),A=jy(m,a),B=jy(m,b);let diff=sub(div([A[0],0],A),div([B[0],0],B));ff2+=16*abs2(diff);}
const result={status:'DISCOVERY_ONLY_NOT_INTERVAL',a,b,J1_at_a:jy(1,a)[0],J1_at_b:jy(1,b)[0],source_norm:norm(q),source_residual_norm:norm(e),relative_source_residual:norm(e)/norm(q),q0:qcoef(0,b),q1:qcoef(1,b),min_q_sample:Math.sqrt(minq),min_q_at:minat,source_theta_derivative_bound_finite:derbound,sample_Lipschitz_lower_finite:Math.sqrt(minq)-derbound*Math.PI/8192,winding_finite:wind/(2*Math.PI),full_ff_difference_discovery:Math.sqrt(2*Math.PI*ff2),schur_gap_lower_formula:1/(2*b*b-1),radial_smallness_lower:a/b*Math.PI**2/(b-a)**2,controls,mixed:{description:'cos(3 theta)+0.5 sin(4 theta)',derivative:sourceDerivative(mixed),second_compensator:secondCompensator(mixed)},lambdaA:Array.from({length:13},(_,n)=>({n,value:n===1?null:lambdaA(n)})),source_coefficients:[...q].filter(([n])=>n>=0&&n<=26)};
if(require.main===module){fs.writeFileSync(path.join(out,'source_probe_output_001.json'),JSON.stringify(result,null,2));console.log(JSON.stringify(result,null,2));}
module.exports={jy,jyd,a,b,qcoef,add,sub,sc,mul,div,abs2,conj,ipow,fact,harm,lambdaA,harmonic,evaluate,sourceDerivative,secondCompensator};
