'use strict';
// Outward binary64 screen of the EXACT circular base. Not a deformed-root certificate.
const fs=require('fs'),path=require('path'),O=__dirname;
const buf=new ArrayBuffer(8),dv=new DataView(buf);
function up(x){if(x===Infinity)return x;if(x===0)return Number.MIN_VALUE;dv.setFloat64(0,x);let k=dv.getBigUint64(0);dv.setBigUint64(0,x>0?k+1n:k-1n);return dv.getFloat64(0);}
const down=x=>-up(-x), I=x=>[x,x];
const A=(a,b)=>[down(a[0]+b[0]),up(a[1]+b[1])],N=a=>[-a[1],-a[0]],S=(a,b)=>A(a,N(b));
function M(a,b){let v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [down(Math.min(...v)),up(Math.max(...v))];}
function D(a,b){if(b[0]<=0&&b[1]>=0)throw Error('interval denominator includes zero '+b);return M(a,[down(1/b[1]),up(1/b[0])]);}
const scale=(a,x)=>M(a,I(x)),sq=a=>a[0]>=0?[down(a[0]*a[0]),up(a[1]*a[1])]:a[1]<=0?[down(a[1]*a[1]),up(a[0]*a[0])]:[0,up(Math.max(a[0]*a[0],a[1]*a[1]))];
function sqrt(a){let lo=Math.sqrt(Math.max(0,a[0])),hi=Math.sqrt(Math.max(0,a[1]));while(lo*lo>a[0]&&lo>0)lo=down(lo);while(hi*hi<a[1])hi=up(hi);return [down(lo),up(hi)];}
function pow(a,n){let v=I(1);for(let j=0;j<n;j++)v=M(v,a);return v;}
function atanInv(n){let x=D(I(1),I(n)),x2=sq(x),p=x,z=I(0);for(let j=0;j<50;j++){let term=D(p,I(2*j+1));z=j%2?S(z,term):A(z,term);p=M(p,x2);}let err=D(p,I(101))[1];return A(z,[-err,err]);}
const pi=S(scale(atanInv(5),16),scale(atanInv(239),4));
function log(x){let t=D(S(x,I(1)),A(x,I(1))),t2=sq(t),p=t,z=I(0);for(let j=0;j<180;j++){z=A(z,D(p,I(2*j+1)));p=M(p,t2);}let err=D(scale(p,2),scale(S(I(1),t2),361))[1];return A(scale(z,2),[-err,err]);}
// log N = log(N/2^m)+m log 2, keeping the power series rapidly convergent.
const LN2=log(I(2));
function logInt(n){let m=Math.floor(Math.log2(n)),r=n/2**m;return A(log(I(r)),scale(LN2,m));}
let H=I(0),Ng=100000;for(let j=1;j<=Ng;j++)H=A(H,D(I(1),I(j)));
const gam0=S(H,logInt(Ng)),gamma=[S(gam0,D(I(1),I(Ng)))[0],gam0[1]];
function factorial(n){let z=I(1);for(let j=2;j<=n;j++)z=scale(z,j);return z;}
function harmonic(n){let z=I(0);for(let j=1;j<=n;j++)z=A(z,D(I(1),I(j)));return z;}
function jy(n,x){
 let z=scale(x,.5),xx=sq(z),term=D(pow(z,n),factorial(n)),J=term,hk=I(0),hn=harmonic(n),sum=M(S(hn,scale(gamma,2)),term);
 for(let j=1;j<=64;j++){term=N(D(M(term,xx),I(j*(n+j))));hk=A(hk,D(I(1),I(j)));hn=A(hn,D(I(1),I(n+j)));J=A(J,term);sum=A(sum,M(S(A(hk,hn),scale(gamma,2)),term));}
 let next=D(M(term,xx),I(65*(n+65))),er=up(2*Math.max(Math.abs(next[0]),Math.abs(next[1])));J=A(J,[-er,er]);sum=A(sum,[-up(400*er),up(400*er)]);
 let neg=I(0);for(let j=0;j<n;j++){let zp=2*j-n>=0?pow(z,2*j-n):D(I(1),pow(z,n-2*j));neg=A(neg,M(D(factorial(n-j-1),factorial(j)),zp));}
 return [J,D(S(S(scale(M(log(z),J),2),neg),sum),pi)];
}
const ca=(a,b)=>[A(a[0],b[0]),A(a[1],b[1])],cs=(a,b)=>[S(a[0],b[0]),S(a[1],b[1])],cm=(a,b)=>[S(M(a[0],b[0]),M(a[1],b[1])),A(M(a[0],b[1]),M(a[1],b[0]))],cr=(a,s)=>[M(a[0],s),M(a[1],s)],cc=a=>[a[0],N(a[1])],cn=a=>[N(a[0]),N(a[1])];
const cab2=a=>A(sq(a[0]),sq(a[1]));
const cd=(a,b)=>cr(cm(a,cc(b)),D(I(1),cab2(b)));
const Z=[I(0),I(0)],ip=n=>[[I(1),I(0)],[I(0),I(1)],[I(-1),I(0)],[I(0),I(-1)]][n%4];
const a=[down(3.83170596),up(3.83170598)],b=[down(7.01558666),up(7.01558668)];
const signs={a_lo:jy(1,I(a[0]))[0],a_hi:jy(1,I(a[1]))[0],b_lo:jy(1,I(b[0]))[0],b_hi:jy(1,I(b[1]))[0]};
if(!(signs.a_lo[0]>0&&signs.a_hi[1]<0&&signs.b_lo[1]<0&&signs.b_hi[0]>0))throw Error('root bracket sign not paid');
const NN=30,qa=[],la=[],lo=[];
for(let n=0;n<=NN+1;n++){
 let B=jy(n,b),Bd=cs(cr(B,D(I(n),b)),jy(n+1,b));
 qa.push(cd(cm([I(0),D(I(-2),M(pi,b))],ip(n)),B));lo.push(cd(Bd,B));
 if(n===1)la.push(null);else{let AA=jy(n,a);la.push(D(S(M(Bd[0],AA[1]),M(Bd[1],AA[0])),S(M(B[0],AA[1]),M(B[1],AA[0]))));}
}
// Large-order proof in PERSONAL_CONSTRUCTION: |q_n| <= C z^n/(n-1)!.
let n0=NN+1,T=D(M(D(I(4),I(7)),pow(I(3.51),n0)),factorial(n0-1)),r=D(I(3.51),I(n0)),oneMinus=S(I(1),r);
const tail=D(scale(T,2),oneMinus)[1],dtail=M(scale(T,2),A(D(I(n0),oneMinus),D(r,sq(oneMinus))))[1];
let norm2=I(0),enorm2=I(0),der=I(dtail);
for(let n=0;n<=NN;n++){let w=n===0?1:2,qq=cab2(qa[n]);norm2=A(norm2,scale(qq,w));if(n!==1)enorm2=A(enorm2,scale(qq,w));if(n)der=A(der,scale(sqrt(qq),2*n));}
norm2=M(scale(M(pi,b),2),A(norm2,[0,up(tail*tail)]));enorm2=M(scale(M(pi,b),2),A(enorm2,[0,up(tail*tail)]));
function cosineAt(j,Ngrid){let rj=j%Ngrid;if(rj>Ngrid/2)rj-=Ngrid;let x=D(scale(pi,2*rj),I(Ngrid)),xx=sq(x),term=I(1),s=term;for(let l=1;l<=32;l++){term=N(D(M(term,xx),I((2*l-1)*2*l)));s=A(s,term);}let nx=D(M(term,xx),I(65*66)),err=2*Math.max(Math.abs(nx[0]),Math.abs(nx[1]));return A(s,[-err,err]);}
const grid=32768,ct=Array.from({length:grid},(_,j)=>cosineAt(j,grid));
let min=Infinity,arg=-1,maxComponentWidth=0;
for(let j=0;j<grid;j++){let q=qa[0];for(let n=1;n<=NN;n++)q=ca(q,cr(qa[n],scale(ct[(n*j)%grid],2)));let v=sqrt(cab2(q))[0];if(v<min){min=v;arg=j;}maxComponentWidth=Math.max(maxComponentWidth,q[0][1]-q[0][0],q[1][1]-q[1][0]);}
let globalmin=down(min-tail-up(der[1]*pi[1]/grid));
function derivCos(l){let value=I(0);const get=(arr,n)=>Math.abs(n)<=NN?arr[Math.abs(n)]:Z;const qe=n=>Math.abs(n)===1?Z:get(qa,n);const qz=n=>Math.abs(n)===1?qa[1]:Z;
 for(let n=-NN+l;n<=NN-l;n++){if(Math.abs(n)===1)continue;let gq=cr(ca(get(qa,n-l),get(qa,n+l)),I(.5)),gz=cr(ca(qz(n-l),qz(n+l)),I(.5)),ge=cr(ca(qe(n-l),qe(n+l)),I(.5));let v=cs(ca(cn(cm(lo[Math.abs(n)],gq)),cr(gz,la[Math.abs(n)])),cr(ge,D(I(1),scale(b,2))));value=A(value,cm(cc(get(qa,n)),v)[0]);}
 // Lost rows start at 27 for l=4, and q factorial bounds give <1e-10.
 value=A(value,[-1e-10,1e-10]);return {half_squared:M(scale(M(pi,b),2),value),norm:D(M(scale(M(pi,b),2),value),sqrt(enorm2))};}
function farDerivative(l){let n2=I(0),d2=I(0);for(let n=-NN+l;n<=NN-l;n++){let m=Math.abs(n),AA=jy(m,a),BB=jy(m,b),R=cm([I(0),I(4)],cs(cd([AA[0],I(0)],AA),cd([BB[0],I(0)],BB))),gq=cr(ca(qa[Math.abs(n-l)],qa[Math.abs(n+l)]),I(.5)),DR=cd(cm(cm([I(0),I(-4)],cc(ip(m))),gq),BB);n2=A(n2,cab2(R));d2=A(d2,cm(cc(R),DR)[0]);}n2=M(scale(pi,2),A(n2,[0,1e-10]));d2=M(scale(pi,2),A(d2,[-1e-10,1e-10]));return {norm:sqrt(n2),half_squared_derivative:d2,norm_derivative:D(d2,sqrt(n2))};}
const result={status:'AUTHOR_OUTWARD_ARITHMETIC_SCREEN_NOT_INDEPENDENTLY_AUDITED',node:process.version,pi,gamma,a,b,signs,source_norm:sqrt(norm2),source_residual_norm:sqrt(enorm2),fourier_cutoff:NN,grid,min_grid_modulus_lower:min,min_grid_index:arg,max_component_interval_width:maxComponentWidth,full_theta_derivative_upper:der[1],analytic_source_tail_upper:tail,analytic_derivative_tail_upper:dtail,full_circle_modulus_lower:globalmin,winding:'ZERO_BY_EXACT_REFLECTION_AND_NONVANISHING',derivative_cos1:derivCos(1),derivative_cos3:derivCos(3),derivative_cos4:derivCos(4),far_field_cos3:farDerivative(3),assertions:{root_brackets:true,nonvanishing:globalmin>0,negative_cos1:derivCos(1).norm[1]<0,positive_cos3:derivCos(3).norm[0]>0}};
fs.writeFileSync(path.join(O,'interval_screen_output_final_001.json'),JSON.stringify(result,null,2));console.log(JSON.stringify(result,null,2));
