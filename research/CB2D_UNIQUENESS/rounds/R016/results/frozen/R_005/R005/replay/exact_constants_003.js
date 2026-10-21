'use strict';
// Directed fixed-point BigInt intervals, 224 fractional bits. No transcendental
// host calls occur in the interval arithmetic or sign calculations.
const fs=require('fs'),path=require('path'),P=224n,S=1n<<P;
const fl=(a,b)=>{if(b<0n){a=-a;b=-b;}let q=a/b,r=a%b;return r<0n?q-1n:q;},ce=(a,b)=>-fl(-a,b);
const I=(a,b=1n)=>[fl(BigInt(a)*S,BigInt(b)),ce(BigInt(a)*S,BigInt(b))],A=(a,b)=>[a[0]+b[0],a[1]+b[1]],N=a=>[-a[1],-a[0]],U=(a,b)=>A(a,N(b));
function M(a,b){let v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]],l=v.reduce((a,b)=>a<b?a:b),h=v.reduce((a,b)=>a>b?a:b);return [fl(l,S),ce(h,S)];}
function D(a,b){if(b[0]<=0n&&b[1]>=0n)throw Error('zero divisor');return M(a,[fl(S*S,b[1]),ce(S*S,b[0])]);}
const abs=a=>a[0]<0n?(-a[0]>a[1]?-a[0]:a[1]):a[1],pad=(a,e)=>[a[0]-e,a[1]+e],scale=(a,n,d=1)=>M(a,I(n,d));
function atanInv(n){let x=I(1,n),x2=M(x,x),p=x,z=I(0);for(let k=0;k<180;k++){z=A(z,scale(p,k%2?-1:1,2*k+1));p=M(p,x2);}return pad(z,ce(abs(p),361n));}
const pi=U(scale(atanInv(5),16),scale(atanInv(239),4));
function log(a){let z=D(U(a,I(1)),A(a,I(1))),zz=M(z,z),p=z,v=I(0);for(let k=0;k<180;k++){v=A(v,scale(p,1,2*k+1));p=M(p,zz);}return pad(scale(v,2),abs(D(scale(p,2),scale(U(I(1),zz),361))));}
const ln2=log(I(2));
let H=I(0);for(let j=1;j<=1024;j++)H=A(H,I(1,j));
// B_(2k)/(2k), k=1,...,12. Euler--Maclaurin remainder has the sign
// of the first omitted term and absolute value at most that term.
const bern=[[1,12],[-1,120],[1,252],[-1,240],[1,132],[-691,32760],[1,12],[-3617,8160],[43867,14364],[-174611,6600],[77683,276],[-236364091,65520]];
let gamma=U(U(H,scale(ln2,10)),I(1,2048)),pow=I(1),inv=I(1,1024*1024);for(let k=0;k<11;k++){pow=M(pow,inv);gamma=A(gamma,M(pow,I(...bern[k])));}gamma=pad(gamma,abs(M(pow,I(...bern[10]))));
function j(n,x){let term=n===0?I(1):scale(x,1,2),v=term,z=scale(M(x,x),1,4);for(let k=1;k<=100;k++){term=N(D(M(term,z),I(k*(k+n))));v=A(v,term);}let next=D(M(term,z),I(101*(101+n)));return pad(v,2n*abs(next));}
let lo=I(701558,100000)[0],hi=I(701559,100000)[1];
for(let step=0;step<180;step++){let mid=(lo+hi)/2n,z=j(1,[mid,mid]);if(z[1]<0n)lo=mid;else if(z[0]>0n)hi=mid;else throw Error('bisection sign unresolved');}
const bL=[lo,lo],bU=[hi,hi];
const signs={lo:j(1,bL),hi:j(1,bU)};
function dyadic(x){if(!Number.isFinite(x))throw Error('bad double');let b=new ArrayBuffer(8),v=new DataView(b);v.setFloat64(0,x);let u=v.getBigUint64(0),sg=u>>63n?-1n:1n,e=Number((u>>52n)&2047n),m=u&((1n<<52n)-1n);if(e)m+=1n<<52n;let shift=(e?e-1023:-1022)-52;return shift>=0?I(sg*(m<<BigInt(shift))):I(sg*m,1n<<BigInt(-shift));}
function ddInterval(x){return A(dyadic(x[0]),dyadic(x[1]));}
const DD=require('./dd_source_003.js'),diff=(a,b)=>U(a,ddInterval(b)),render=a=>({scaled_interval:a.map(String),denominator:S.toString(),display:a.map(v=>Number(v)/Number(S))});
const out={status:'EXACT_FIXED_POINT_INTERVAL_ARITHMETIC',bits:Number(P),pi:render(pi),ln2:render(ln2),gamma:render(gamma),b:{lo:render(bL),hi:render(bU),J1lo:render(signs.lo),J1hi:render(signs.hi)},dd_constant_errors:{pi:render(diff(pi,DD.PI)),ln2:render(diff(ln2,DD.LN2)),gamma:render(diff(gamma,DD.GAM)),b:render(diff([bL[0],bU[1]],DD.B))},checks:{J1_lo_negative:signs.lo[1]<0n,J1_hi_positive:signs.hi[0]>0n}};
if(Object.values(out.checks).some(x=>!x))throw Error('root sign failure');
if(require.main===module){fs.writeFileSync(path.join(__dirname,'exact_constants_output_003.json'),JSON.stringify(out,null,2));console.log(JSON.stringify(out,null,2));}
module.exports={P,S,fl,ce,I,A,N,U,M,D,abs,pad,scale,pi,ln2,gamma,j,bL,bU,dyadic,ddInterval,render};
