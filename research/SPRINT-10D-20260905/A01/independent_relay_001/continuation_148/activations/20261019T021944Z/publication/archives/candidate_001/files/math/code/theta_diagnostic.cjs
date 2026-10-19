const fs=require('fs');
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],scale=(a,s)=>[a[0]*s,a[1]*s];
const csqrt=a=>{let m=Math.hypot(...a);return [Math.sqrt(Math.max(0,(m+a[0])/2)),Math.sign(a[1]||1)*Math.sqrt(Math.max(0,(m-a[0])/2))];};
const f=x=>x**4+x*x,g=x=>4*x**3+2*x;
const bisect=(f,l,h,n=70)=>{let fl=f(l);for(let j=0;j<n;j++){let m=(l+h)/2,fm=f(m);if(fl*fm<=0)h=m;else{l=m;fl=fm;}}return(l+h)/2;};
const quad=(f,a,b,n=5000)=>{let s=f(a)+f(b),h=(b-a)/n;for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+i*h);return s*h/3;};
function original(r,alpha,beta){
 if(!(r>=alpha&&alpha>=beta&&beta>=0&&f(r)+f(alpha)+f(beta)<1))throw Error('bad support');
 let t,b;
 if(beta===0||alpha===beta){t=beta===0?[0,1]:[Math.SQRT1_2,-Math.SQRT1_2];let H=B=>f(r+B)+alpha**4+alpha*alpha+beta**4+beta*beta-(1+6*(alpha*alpha*t[0]**2+beta*beta*t[1]**2))*B*B+(t[0]**4+t[1]**4)*B**4-1;b=bisect(H,0,2);}
 else{
  const th0=-Math.atan(alpha*(1+2*alpha*alpha)/(beta*(1+2*beta*beta))),thInf=-Math.atan((alpha/beta)**(1/3))-Math.PI;
  function at(u){let th=th0+(thInf-th0)*u,tt=[Math.cos(th),Math.sin(th)],L=alpha*(1+2*alpha*alpha)*tt[0]+beta*(1+2*beta*beta)*tt[1],C=alpha*tt[0]**3+beta*tt[1]**3,B=Math.sqrt(Math.max(0,L/(2*C))),m2=alpha*alpha*tt[0]**2+beta*beta*tt[1]**2,c4=tt[0]**4+tt[1]**4;return {tt,B,H:f(r)+f(alpha)+f(beta)-1+(4*r**3+2*r)*B+6*(r*r-m2)*B*B+4*r*B**3+(1+c4)*B**4};}
  let prev=0,found=false;
  for(let j=1;j<=20000;j++){let u=j/20001;if(at(u).H>=0){let root=bisect(u=>at(u).H,prev,u);let z=at(root);t=z.tt;b=z.B;found=true;break;}prev=u;}if(!found)throw Error('root not found');
 }
 const C=alpha*t[0]**3+beta*t[1]**3,c4=t[0]**4+t[1]**4,m2=alpha*alpha*t[0]**2+beta*beta*t[1]**2,S0=1-f(alpha)-f(beta),A2=1+6*m2;
 const l=[-t[1],t[0]],invG=v=>bisect(x=>g(x)-v,0,Math.max(1,v));
 const lam=bisect(lam=>f(invG(lam*Math.abs(l[0])))+f(invG(lam*Math.abs(l[1])))-1,0,20);
 const ys=l.map(k=>Math.sign(k)*invG(lam*Math.abs(k))),Lell=ys[0]*l[0]+ys[1]*l[1],ell0=l[0]*alpha+l[1]*beta,psi0=Lell*Lell/(Lell*Lell-ell0*ell0);
 const ha=.5/psi0*quad(z=>1/Math.sqrt((1-z*z)**2+4*(1+c4*z**4)),0,1),rho=(1+c4)**(-.25);
 function root(B){let S=[S0+A2*B*B-c4*B**4,4*B*C*(B*B-b*b)],inner=csqrt(add([1,0],scale(S,4)));return csqrt(scale(add(inner,[-1,0]),.5));}
 function thetaPrime(B){let x=root(B),P=add(scale(mul(mul(x,x),x),4),scale(x,2)),d=P[0]**2+P[1]**2;return [P[1]/d,P[0]/d];}
 const n=16000,maxB=Math.abs(C)>1e-12?4:Math.sqrt((A2+Math.sqrt(A2*A2+4*c4*S0))/(2*c4))*.999;
 let theta=[0,0],first=null,maxIm=0,maxAt=0,trace=[],before=[0,0],step=maxB/n;
 for(let j=0;j<n;j++){let B=j*step,p0=thetaPrime(B),pm=thetaPrime(B+step/2),p1=thetaPrime(B+step);before=theta;theta=add(theta,scale(add(add(p0,scale(pm,4)),p1),step/6));if(theta[1]>maxIm){maxIm=theta[1];maxAt=B+step;}if(first===null&&Math.abs(theta[1])>=ha)first={B_interval:[B,B+step],theta_before:before,theta_after:theta};if(j%(n/80)===0)trace.push({B:B+step,theta});}
 const thetaB=[quad(B=>thetaPrime(B)[0],0,b),quad(B=>thetaPrime(B)[1],0,b)];
 return {support:{r,alpha,beta},t,b,C,c4,Lell,ell0,psi0,ha,rho,theta_b:thetaB,first_horizontal_wall:first,max_im_theta:{value:maxIm,B:maxAt},diagnostic_Rg_threshold:first?(first.B_interval[0]-b)/2:null,theta_end:theta,maxB,trace};
}
const cases=[[.04659133821484995,0,0],[.3,.1,0],[.3,.1,.1],[.4,.07,.06],[.1,.07,.06],[.5,.2,.1],[.2,.19,.05],[.25,.24,.23],[.5,.3,.25],[.02,.015,.01]].map(a=>original(...a));
const report={evidence:'UNVALIDATED_FLOAT_DIAGNOSTIC_ONLY; endpoint search is not a certificate; no old Rg is chosen',cases};
fs.writeFileSync('results/c148/logs/theta_diagnostic_001.json',JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify(cases.map(({trace,...c})=>c),null,2));
module.exports={original};
