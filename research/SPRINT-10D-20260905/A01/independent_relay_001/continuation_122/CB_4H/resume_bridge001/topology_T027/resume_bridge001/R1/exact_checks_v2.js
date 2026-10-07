'use strict';
// Fixed exact algebra only. No scans, floating scattering, imports, or file I/O.
// The all-n trigonometric integration is proved in INITIAL_REPORT.md; this
// checks its symbolic rational simplification, not a finite sample of n.
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;}
class Q {
  constructor(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error('zero denominator');if(b<0n){a=-a;b=-b;}const g=gcd(a,b);this.a=a/g;this.b=b/g;}
  add(t){t=q(t);return new Q(this.a*t.b+t.a*this.b,this.b*t.b);}
  mul(t){t=q(t);return new Q(this.a*t.a,this.b*t.b);}
  neg(){return new Q(-this.a,this.b);}
  sub(t){return this.add(q(t).neg());}
  eq(t){t=q(t);return this.a===t.a&&this.b===t.b;}
  gt(t){t=q(t);return this.a*t.b>t.a*this.b;}
  toString(){return this.b===1n?`${this.a}`:`${this.a}/${this.b}`;}
}
const q=t=>t instanceof Q?t:new Q(t);
const maxDegree=2;
const poly=(entries)=>new Map(entries.map(([i,j,c])=>[`${i},${j}`,q(c)]).filter(([,c])=>c.a));
const one=poly([[0,0,1]]), X=poly([[1,0,1]]), Y=poly([[0,1,1]]);
function add(p,r){const s=new Map(p);for(const [m,c]of r){const z=(s.get(m)||q(0)).add(c);if(z.a)s.set(m,z);else s.delete(m);}return s;}
function scale(p,c){return new Map([...p].map(([m,a])=>[m,a.mul(c)]).filter(([,a])=>a.a));}
function mul(p,r){let s=new Map();for(const [m,a]of p)for(const [n,b]of r){const [i,j]=m.split(',').map(Number),[h,l]=n.split(',').map(Number);if(i+j+h+l<=maxDegree)s=add(s,poly([[i+h,j+l,a.mul(b)]]));}return s;}
function same(p,r){return add(p,scale(r,-1)).size===0;}
function fmt(p){return [...p].sort((a,b)=>a[0].localeCompare(b[0])).map(([m,c])=>`${m}:${c}`).join(' ; ');}
function check(name,ok,detail){if(!ok)throw Error(`FAIL ${name}: ${detail}`);console.log(`PASS ${name}: ${detail}`);}

console.log('R1 fixed exact symbolic checks; rational arithmetic via BigInt.');
const inva=add(add(one,X),mul(X,X));
const invb=add(add(one,Y),mul(Y,Y));
check('truncated inverse of 1-x',same(mul(inva,add(one,scale(X,-1))),one),'(1+x+x^2)(1-x)=1 mod degree 3');
check('truncated inverse of 1-y',same(mul(invb,add(one,scale(Y,-1))),one),'(1+y+y^2)(1-y)=1 mod degree 3');
const transverse=add(mul(inva,inva),mul(invb,invb));
check('a^-2+b^-2 degree<=2',same(transverse,poly([[0,0,2],[1,0,2],[0,1,2],[2,0,3],[0,2,3]])),fmt(transverse));
// (a^2+b^2)/2 = 1+z with a=1-x,b=1-y.
const z=add(scale(add(X,Y),-1),poly([[2,0,new Q(1,2)],[0,2,new Q(1,2)]]));
const mass=scale(add(add(one,scale(z,-3)),scale(mul(z,z),6)),2);
check('16K/(a^2+b^2)^3 divided by K',same(mass,poly([[0,0,2],[1,0,6],[0,1,6],[2,0,9],[1,1,24],[0,2,9]])),fmt(mass));
const beta=new Q(-1,2);
check('sqrt(ab) gauge removes normal first derivatives',beta.mul(2).add(1).eq(0),`2 beta+1=${beta.mul(2).add(1)}`);
check('sqrt(ab) gauge potential per coordinate',beta.mul(beta.sub(1)).add(beta).eq(new Q(1,4)),`beta(beta-1)+beta=${beta.mul(beta.sub(1)).add(beta)}`);

// Univariate polynomial identity for the general n formula:
// 1/4[-1/3+1/((n+1)(n+3))] = -n(n+4)/(12(n+1)(n+3)).
const denominator=[3n,4n,1n]; // (n+1)(n+3)
const numerator=denominator.map(c=>-c);numerator[0]+=3n;
check('all-n integral numerator after exact common denominator',numerator.every((c,i)=>c===[0n,-4n,-1n][i]),`3-(n+1)(n+3)=${numerator[0]}+(${numerator[1]})n+(${numerator[2]})n^2=-n(n+4)`);

const c=new Q(21,20), eps=new Q(1,20), wmax=new Q(1,1000), cw=c.mul(wmax);
check('radial derivative bound',q(1).sub(c.mul(new Q(1,100))).gt(0),`1-c/100=${q(1).sub(c.mul(new Q(1,100)))}`);
check('hidden sphere retained',eps.gt(cw),`c w <= ${cw} < epsilon=${eps}`);
check('central fluid ball',q(1).sub(eps).sub(cw).gt(new Q(9,10)),`1-epsilon-c w >= ${q(1).sub(eps).sub(cw)} > 9/10`);
check('uniform containing radius',new Q(11,10).gt(c.add(cw)),`c+c w <= ${c.add(cw)} < 11/10`);
check('differentness witness',eps.mul(2).gt(cw.mul(new Q(1,4))),`c w/4 <= ${cw.mul(new Q(1,4))} < 2 epsilon=${eps.mul(2)}`);
// For 0<=mu<=w/2<=1/2000: s-1<=2/1999 and eta(s)<= (s-1)^2/2.
const etaUpper=new Q(2,1999n*1999n);
check('opposing radial face exists throughout cutoff collar',q(1).gt(etaUpper),`eta((1+mu)/(1-mu)) <= ${etaUpper} < 1`);
check('physical sphere for all L<=15pi',q(30).gt(new Q(11,10).mul(15)),`(11/10)*15 pi = 33 pi/2 < 30 pi`);
console.log('All fixed checks completed. No mathematical verifier, Lean build, numerical PDE, or model call occurred.');
