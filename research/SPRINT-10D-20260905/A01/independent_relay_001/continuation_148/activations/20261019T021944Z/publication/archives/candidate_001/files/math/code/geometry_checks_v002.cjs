// Exact jets in Q[c,i]/(c^4=1/2,i^2=-1), followed by explicitly non-certified quadrature.
const fs=require('fs');
function rat(n,d=1n){n=BigInt(n);d=BigInt(d);let a=n<0n?-n:n,b=d<0n?-d:d;while(b){let t=a%b;a=b;b=t;}if(!a)a=1n;if(d<0n)a=-a;return [n/a,d/a];}
const ra=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const rm=(a,b)=>rat(a[0]*b[0],a[1]*b[1]);
const rn=a=>[-a[0],a[1]];
function sc(n){let a=Array.from({length:8},()=>rat(0));a[0]=rat(n);return a;}
function sym(k,j=0){let a=sc(0);a[k+4*j]=rat(1);return a;}
const add=(a,b)=>a.map((x,i)=>ra(x,b[i])),neg=a=>a.map(rn),sub=(a,b)=>add(a,neg(b));
function mul(a,b){let c=sc(0);for(let j=0;j<8;j++)for(let k=0;k<8;k++){let deg=j%4+k%4,im=(j>=4?1:0)+(k>=4?1:0);let f=rm(a[j],b[k]);if(deg>=4){deg-=4;f=rm(f,rat(1,2));}if(im>=2){im-=2;f=rn(f);}c[deg+4*im]=ra(c[deg+4*im],f);}return c;}
const scale=(a,n)=>mul(a,sc(n)),pow=(a,n)=>{let r=sc(1);for(let k=0;k<n;k++)r=mul(r,a);return r;};
const eq=(a,b)=>a.every((v,k)=>v[0]*b[k][1]===b[k][0]*v[1]);
const fmt=a=>a.map((v,k)=>v[0]===0n?'':`${v[0]}/${v[1]}*c^${k%4}${k>=4?'*i':''}`).filter(Boolean).join(' + ')||'0';
const sum=a=>a.reduce(add,sc(0)),dot=(a,b)=>sum(a.map((v,k)=>mul(v,b[k])));
const vadd=(a,b)=>a.map((x,k)=>add(x,b[k])),vsub=(a,b)=>a.map((x,k)=>sub(x,b[k]));
const vmul=(a,n)=>a.map(x=>scale(x,n));
const pp=x=>add(scale(pow(x,3),4),scale(x,2));
const hp=x=>add(scale(pow(x,2),12),sc(2));
// coordinate order (x,v,w), axis t=e3, ell=w.
function Z(y){let [x,v,w]=y;return [neg(mul(add(sc(1),x),pp(w))),sc(0),mul(add(sc(1),x),pp(x))];}
function DZ(y,e){let [x,v,w]=y;return [neg(add(mul(pp(w),e[0]),mul(mul(add(sc(1),x),hp(w)),e[2]))),sc(0),mul(add(pp(x),mul(add(sc(1),x),hp(x))),e[0])];}
function V(y){return [neg(pp(y[1])),pp(y[0]),sc(0)];}
const c=sym(1),ii=sym(0,1),zero=sc(0),one=sc(1);
const jets=[];
for(const [name,y] of [['x_pair',[c,mul(ii,c),zero]],['t_pair',[neg(mul(ii,c)),c,zero]]]){
 const yn=vmul(y,-1),D=vmul(y,2),zp=Z(y),zn=Z(yn),D1=vsub(zp,zn),D2=vsub(DZ(y,zp),DZ(yn,zn));
 const q0=dot(D,D),q1=scale(dot(D,D1),2),q2=add(dot(D1,D1),dot(D,D2));
 const qTau=scale(dot(D,V(y)),4);
 const expected=name==='x_pair'?add(scale(pow(c,2),16),sc(8)):sub(sc(8),scale(pow(c,2),16));
 if(!eq(q0,zero)||!eq(q1,zero)||!eq(q2,expected)||!eq(qTau,scale(ii,32)))throw Error('jet failed '+name);
 // common source w derivative at the W image is e_w; D_m=0, but Z difference changes.
 const ew=[zero,zero,one],D1m=vsub(DZ(y,ew),DZ(yn,ew));
 const qmZ=scale(dot(D,D1m),2);
 const expm=name==='x_pair'?scale(pow(c,2),-16):scale(pow(c,2),16);
 if(!eq(qmZ,expm))throw Error('mixed jet failed');
 jets.push({name,q0:fmt(q0),q_zeta:fmt(q1),coefficient_zeta2:fmt(q2),q_tau:fmt(qTau),q_m_zeta:fmt(qmZ)});
}
function simpson(f,a,b,n=20000){if(n%2)n++;let s=f(a)+f(b),h=(b-a)/n;for(let j=1;j<n;j++)s+=(j%2?4:2)*f(a+j*h);return s*h/3;}
const aa=(Math.sqrt(5)-1)/2,cc=2**(-.25);
const sa=E=>.5*simpson(z=>1/Math.sqrt((1-z*z)**2+4*E*(1+z**4)),0,1);
const saPrime=-simpson(z=>(1+z**4)/((1-z*z)**2+4*(1+z**4))**1.5,0,1);
const h=sa(1),k0=8*(h/aa-saPrime),K1=8*(Math.sqrt(2)+1),K2=8*(Math.sqrt(2)-1),c0=K1/(4*Math.sqrt(2)*k0+1);
const xc=B=>Math.sqrt((Math.sqrt(5+4*B*B-4*B**4)-1)/2);
const b=.8,r=xc(b)-b,Bz=Math.sqrt((1+Math.sqrt(5))/2);
const time=B=>simpson(u=>1/(4*xc(u)**3+2*xc(u)),0,B);
const geom={evidence:'UNVALIDATED_FLOAT_DIAGNOSTIC_ONLY',axis:{a2:aa,rho:cc,h_a:h,sa_prime:saPrime,k0,c0,b,r,Bz,theta_b_im:time(b),old_G_radius_threshold:Math.hypot(cc-xc(b),cc-b)},targets:[.81,.84,cc,.85,.9,1].map(B=>({B,x:xc(B),theta_im:time(B),central_wall_crossed:B>=cc,distance_from_Ystar:Math.hypot(xc(B)-xc(b),B-b)}))};
fs.mkdirSync('results/c148/logs',{recursive:true});
const antipodalY=[c,mul(ii,c),zero], oppositeY=vmul(antipodalY,-1), ew=[zero,zero,one];
const antiDelta=vmul(antipodalY,2),antiDm=vmul(ew,2),antiDz=vsub(Z(antipodalY),Z(oppositeY));
const antiDzm=vadd(DZ(antipodalY,ew),DZ(oppositeY,ew));
const antiMixed=scale(add(dot(antiDm,antiDz),dot(antiDelta,antiDzm)),2);
if(!eq(antiMixed,scale(pow(c,3),32)))throw Error('opposite-leaf mixed derivative');
jets.push({name:'x_pair_opposite_leaf_antipodal',q_m_zeta:fmt(antiMixed),Hessian:'8*(k0+1)',source:'+/-(a(E(m)),0,m)'});
const M=64*cc**6/(k0+1);geom.axis.cstar=K2*M/(2*(K1+K2)-M);geom.axis.M=M;
const report={exact_ring:'Q[c,i]/(c^4-1/2,i^2+1)',exact_jets:jets,diagnostic:geom};
fs.writeFileSync('results/c148/logs/geometry_checks_002.json',JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify(report,null,2));
