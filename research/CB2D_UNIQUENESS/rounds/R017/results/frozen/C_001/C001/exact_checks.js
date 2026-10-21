'use strict';
// Exact integer/rational checks of displayed geometry/moment/tail inequalities.
// Does NOT certify a continuum scattering solution or annular spectrum.
const fs=require('fs'),path=require('path');
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let r=a%b;a=b;b=r;}return a;}
function Q(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d;}let g=gcd(n,d);return[n/g,d/g];}
function add(a,b){return Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);}
function neg(a){return[-a[0],a[1]];}
function sub(a,b){return add(a,neg(b));}
function mul(a,b){return Q(a[0]*b[0],a[1]*b[1]);}
function div(a,b){return Q(a[0]*b[1],a[1]*b[0]);}
function pow(a,n){return Q(a[0]**BigInt(n),a[1]**BigInt(n));}
function lt(a,b){return a[0]*b[1]<b[0]*a[1];}
function eq(a,b){return a[0]===b[0]&&a[1]===b[1];}
function fac(n){let a=1n;for(let i=2n;i<=BigInt(n);i++)a*=i;return a;}
function str(a){return a[0]+'/'+a[1];}
const checks=[];function check(name,test,details={}){checks.push({name,passed:!!test,...details});if(!test)throw new Error(name);}
function padd(a,b){let c=new Map(a);for(const[k,v]of b)c.set(k,add(c.get(k)||Q(0),v));return c;}
function pscale(a,c){return new Map([...a].map(([k,v])=>[k,mul(v,c)]));}
function pmul(a,b){let c=new Map;for(const[ka,va]of a)for(const[kb,vb]of b){let ia=ka.split(',').map(Number),ib=kb.split(',').map(Number),k=(ia[0]+ib[0])+','+(ia[1]+ib[1]);c.set(k,add(c.get(k)||Q(0),mul(va,vb)));}return c;}
function expect(p,r){let out=Q(0);for(const[k,c]of p){let[i,j]=k.split(',').map(Number);if(i%2||j%2)continue;let a=i/2,b=j/2;out=add(out,mul(c,Q(BigInt(r)**BigInt(i+j)*fac(i)*fac(j),4n**BigInt(a+b)*fac(a)*fac(b)*fac(a+b+1))));}return out;}
for(const r of[3,5]){
  const beta=Q(1),gamma=Q(1,25),R=Q(r),X=new Map([['1,0',Q(1)],['0,2',beta],['0,3',gamma],['0,0',neg(div(mul(beta,pow(R,2)),Q(4)))]]),Y=new Map([['0,1',Q(1)]]),X2=pmul(X,X),Y2=pmul(Y,Y),rr=padd(X2,Y2);
  const Cxx=expect(X2,r),Cyy=expect(Y2,r),Cxy=expect(pmul(X,Y),r),zx=expect(pmul(X,rr),r),zy=expect(pmul(Y,rr),r);
  const dx=add(div(mul(pow(beta,2),pow(R,4)),Q(16)),div(mul(Q(5),mul(pow(gamma,2),pow(R,6))),Q(64)));
  const zxf=mul(div(mul(beta,pow(R,6)),Q(256)),add(mul(Q(4),pow(beta,2)),mul(Q(27),mul(pow(gamma,2),pow(R,2))))),zyf=div(mul(Q(3),mul(beta,mul(gamma,pow(R,6)))),Q(32));
  check('disk moment covariance r='+r,eq(sub(Cxx,Cyy),dx)&&eq(Cxy,div(mul(gamma,pow(R,4)),Q(8))));
  check('disk third moments r='+r,eq(zx,zxf)&&eq(zy,zyf),{zx:str(zx),zy:str(zy)});
  const det=add(mul(Cxy,sub(pow(zx,2),pow(zy,2))),mul(sub(Cyy,Cxx),mul(zx,zy)));
  check('no symmetry determinant r='+r,lt(det,Q(0)),{determinant:str(det)});
}
const db=Q(11985,1000000),dg=Q(7633,1000000),margin=sub(Q(2),add(mul(Q(9),db),mul(Q(27),dg)));
check('strict reference margin > 1.686',lt(Q(1686,1000),margin),{margin:str(margin)});
check('physical separation > .1204',lt(Q(1204,10000),div(Q(1686,1000),Q(14))));
check('cumulative C0 < 1.254',lt(add(mul(Q(25),db),mul(Q(125),dg)),Q(1254,1000)));
check('cumulative C1 C2 < 3.462',lt(add(mul(Q(50),db),mul(Q(375),dg)),Q(3462,1000)));
const atan5upper=add(sub(Q(1,5),Q(1,3*125)),Q(1,5*3125)),atan239lower=sub(Q(1,239),Q(1,3*239**3)),piupper=sub(mul(Q(16),atan5upper),mul(Q(4),atan239lower));
check('Machin alternating pi upper has square < 10',lt(pow(piupper,2),Q(10)),{upper:str(piupper)});
check('outer reach > 1/3000',lt(Q(1,3000),Q(100,196*10*150)));
check('inner reach > 1/1000',lt(Q(1,1000),div(Q(36),mul(Q(10),mul(pow(Q(808,100),2),Q(4872,100))))));
check('asymmetry inequality holds on full path',lt(mul(Q(3),mul(pow(Q(1,25),2),Q(25))),mul(Q(2),pow(Q(988,1000),2))));
// For any APPROXIMATE quadrature output with support radius <=40 and total
// coefficient variation <=10^7, its full L2 norm differs from the exact
// 512-angle trapezoid norm by <10^-100. No source approximation error is included.
const left=96n*10000000n*202n*20n**201n*10n**100n,right=182n*fac(201);
check('complete quadrature-output angular tail norm error < 1e-100',left<right,{left_digits:left.toString().length,right_digits:right.toString().length,scope:'approximate quadrature far field only; not the exact physical source'});
const result={status:'EXACT_RATIONAL_AUTHOR_CHECKS_ONLY',timestamp:new Date().toISOString(),checks,continuum_source_certificate:false};
fs.writeFileSync(path.join(__dirname,'exact_checks.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result));
