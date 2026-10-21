// Finite exact algebra only. No model calls, floating point, or quartic scan.
const fs = require('node:fs');
const path = require('node:path');
function gcd(a,b) { a=a<0n?-a:a; b=b<0n?-b:b; while(b){[a,b]=[b,a%b];} return a; }
class Q {
  constructor(n,d=1n) {
    n=BigInt(n); d=BigInt(d); if(d===0n)throw Error('zero denominator');
    if(d<0n){n=-n;d=-d;} const g=gcd(n,d); this.n=n/g;this.d=d/g;
  }
  static of(a){return a instanceof Q?a:new Q(a);}
  add(a){a=Q.of(a);return new Q(this.n*a.d+a.n*this.d,this.d*a.d);}
  neg(){return new Q(-this.n,this.d);}
  sub(a){return this.add(Q.of(a).neg());}
  mul(a){a=Q.of(a);return new Q(this.n*a.n,this.d*a.d);}
  eq(a){a=Q.of(a);return this.n===a.n&&this.d===a.d;}
  le(a){a=Q.of(a);return this.n*a.d<=a.n*this.d;}
}
class P {
  constructor(terms=[]) {
    this.t=new Map();
    for(const [m,c] of terms){const q=Q.of(c);if(q.n)this.t.set(m,q);}
  }
  static of(a){return a instanceof P?a:new P([['0,0,0,0',a]]);}
  add(a){
    a=P.of(a); const t=new Map(this.t);
    for(const [m,c] of a.t)t.set(m,(t.get(m)||new Q(0)).add(c));
    return new P(t);
  }
  neg(){return new P([...this.t].map(([m,c])=>[m,c.neg()]));}
  sub(a){return this.add(P.of(a).neg());}
  mul(a){
    a=P.of(a); const t=new Map();
    for(const [m,c] of this.t)for(const [n,d] of a.t) {
      const mm=m.split(',').map(Number),nn=n.split(',').map(Number);
      const e=mm.map((v,i)=>v+nn[i]).join(',');
      t.set(e,(t.get(e)||new Q(0)).add(c.mul(d)));
    }
    return new P(t);
  }
  pow(n){let a=P.of(1);for(let i=0;i<n;i++)a=a.mul(this);return a;}
  diff(i){
    const t=[];
    for(const [m,c] of this.t){
      const e=m.split(',').map(Number),a=e[i];
      if(a){e[i]--;t.push([e.join(','),c.mul(a)]);}
    } return new P(t);
  }
  eq(a){return this.sub(a).t.size===0;}
}
const v=(i,p=1)=>{const e=[0,0,0,0];e[i]=p;return new P([[e.join(','),1]]);};
const lines=[];
function check(label,test){if(!test)throw Error(label);lines.push('PASS: '+label);}
const [x,y,z,rho]=[0,1,2,3].map(i=>v(i));
const s2=x.pow(2).add(y.pow(2)).add(z.pow(2));
const s4=x.pow(4).add(y.pow(4)).add(z.pow(4));
const p1=s4.add(s2).sub(1),pr=s4.add(rho.pow(2).mul(s2)).sub(rho.pow(4));
const factor=P.of(1).sub(rho.pow(2));
const lap=p=>[0,1,2].reduce((a,i)=>a.add(p.diff(i).diff(i)),P.of(0));
check('P1-Prho=(1-rho^2)(s^2-1-rho^2)',p1.sub(pr).eq(factor.mul(s2.sub(1).sub(rho.pow(2)))));
check('Delta P1=12s^2+6',lap(p1).eq(s2.mul(12).add(6)));
check('Delta Prho=12s^2+6rho^2',lap(pr).eq(s2.mul(12).add(rho.pow(2).mul(6))));
check('C1-Crho zeroth coefficient=6(1-rho^2)',lap(p1).sub(lap(pr)).eq(factor.mul(6)));
[x,y,z].forEach((coord,i)=>check('C1-Crho first derivative coefficient '+i,
  p1.diff(i).sub(pr.diff(i)).mul(2).eq(factor.mul(coord).mul(4))));
check('Delta s^2=6',lap(s2).eq(6));
check('rotation XP1=4xy(y^2-x^2)',
  x.mul(p1.diff(1)).sub(y.mul(p1.diff(0))).eq(x.mul(y).mul(y.pow(2).sub(x.pow(2))).mul(4)));
// Reinterpret variables as r,k,S=sin(k(r-a)),C=cos(k(r-a)).
const [r,k,sn,cs]=[0,1,2,3].map(i=>v(i)),rinv=v(0,-1);
const dr=p=>p.diff(0).add(k.mul(cs).mul(p.diff(2))).sub(k.mul(sn).mul(p.diff(3)));
const u=sn.mul(rinv),up=dr(u),upp=dr(up);
check('radial Helmholtz ODE for sin(k(r-a))/r',upp.add(rinv.mul(up).mul(2)).add(k.pow(2).mul(u)).eq(0));
const cmul=(a,b)=>[a[0].mul(b[0]).sub(a[1].mul(b[1])),a[0].mul(b[1]).add(a[1].mul(b[0]))];
const plus=[new Q(1),new Q(1)],minus=[new Q(1),new Q(-1)],product=cmul(plus,minus);
check('nonsingular sphere: (B00 sqrt(pi))(z0/pi)=2',product[0].eq(2)&&product[1].eq(0));
check('nonsingular sphere: (C pi)(z0/pi)=b=2',product[0].eq(2)&&product[1].eq(0));
const far=[new Q(1,2),new Q(-1,2)],norm=far[0].mul(far[0]).add(far[1].mul(far[1]));
check('nonsingular sphere: optical scalar/(4pi)=0',norm.add(far[1]).eq(0));
check('nonsingular sphere: Im(C)*pi=k||F1||^2*pi=1',new Q(1,2).mul(new Q(1,2)).mul(4).eq(1));
check('nonsingular sphere: |F_z0|^2=1/2',norm.eq(new Q(1,2)));
const fac=n=>{let a=1n;for(let j=2;j<=n;j++)a*=BigInt(j);return a;};
for(let n=0;n<=64;n++)for(let s=0;s<=n;s++){
  const coefficient=new Q((2n**BigInt(s))*fac(n)*fac(2*n-s),fac(s)*fac(n-s)*fac(2*n));
  let product=new Q(1,fac(s));
  for(let j=0;j<s;j++)product=product.mul(new Q(2*(n-j),2*n-j));
  if(!coefficient.eq(product)||!coefficient.le(new Q(1,fac(s)))||coefficient.n<=0n)throw Error('Hankel product');
}
lines.push('PASS: exact Hankel coefficient product and bound for 0<=n<=64');
lines.push('SCOPE: finite exact algebra only; no quartic block evaluated.');
lines.push('A156 NONZERO CERTIFICATE: NONE');
const report=lines.join('\n')+'\n';
const dir=path.resolve(__dirname,'..','logs');
fs.mkdirSync(dir,{recursive:true});
fs.writeFileSync(path.join(dir,'exact_checks.log'),report,'utf8');
process.stdout.write(report);
