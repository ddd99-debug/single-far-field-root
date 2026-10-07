// Tiny exact algebra only. No scattering, floating solver, scan or source evaluation.
import fs from 'node:fs';
import path from 'node:path';
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;};
class Q {
 constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error('zero denominator');if(d<0n){n=-n;d=-d;}const g=gcd(n,d);this.n=n/g;this.d=d/g;}
 static of(x){return x instanceof Q?x:new Q(x);}
 add(y){y=Q.of(y);return new Q(this.n*y.d+y.n*this.d,this.d*y.d);}
 neg(){return new Q(-this.n,this.d);}
 mul(y){y=Q.of(y);return new Q(this.n*y.n,this.d*y.d);}
 div(y){y=Q.of(y);return new Q(this.n*y.d,this.d*y.n);}
}
class P {
 constructor(terms=[]){this.d=new Map();for(const [key,c0]of terms){const c=Q.of(c0);if(c.n)this.d.set(key,c);}}
 static of(p){return p instanceof P?p:new P([['0,0',p]]);}
 add(other){other=P.of(other);const d=new Map(this.d);for(const[e,c]of other.d)d.set(e,(d.get(e)||new Q(0)).add(c));return new P(d);}
 neg(){return new P([...this.d].map(([e,c])=>[e,c.neg()]));}
 sub(other){return this.add(P.of(other).neg());}
 mul(other){other=P.of(other);const d=new Map();for(const[e,c]of this.d)for(const[f,b]of other.d){const a=e.split(',').map(Number),z=f.split(',').map(Number);const key=[a[0]+z[0],a[1]+z[1]].join(',');d.set(key,(d.get(key)||new Q(0)).add(c.mul(b)));}return new P(d);}
 div(other){return this.mul(new Q(1).div(other));}
 pow(n){let out=P.of(1);for(let i=0;i<n;i++)out=out.mul(this);return out;}
 der(j){const d=[];for(const[e,c]of this.d){const z=e.split(',').map(Number);if(z[j]){const m=z[j];z[j]--;d.push([z.join(','),c.mul(m)]);}}return new P(d);}
 char(px,py){return new P([...this.d].filter(([e])=>{const z=e.split(',').map(Number);return z[0]%2===px&&z[1]%2===py;}));}
}
const a=12n, X=new P([['1,0',1]]),Y=new P([['0,1',1]]),s=X.pow(2).add(Y.pow(2));
const w=s.pow(2).sub(X.pow(2).mul(4n*a*a)).div(4n*a**3n);
const psi=X.mul(Y).div(2n*a).add(X.pow(2).div(10n*a)).add(Y.div(7));
const wx=w.der(0),wy=w.der(1),px=psi.der(0),py=psi.der(1);
const A=wx.pow(2).add(wy.pow(2)),B=wx.der(0).add(wy.der(1));
const C=wx.mul(px).add(wy.mul(py)),D=px.pow(2).add(py.pow(2));
const checks={
 gradient_w_X:wx.sub(X.mul(s.sub(2n*a*a)).div(a**3n)),
 gradient_w_Y:wy.sub(Y.mul(s).div(a**3n)),
 A_full:A.sub(s.pow(2).div(a**4n).add(w.mul(s).mul(4).div(a**3n)).sub(w.mul(4).div(a))),
 B_full:B.sub(s.mul(4).div(a**3n).sub(new Q(2,a))),
 C_full:C.sub(X.mul(Y).mul(s.sub(a*a)).div(a**4n).add(X.pow(2).mul(s.sub(2n*a*a)).div(5n*a**4n)).add(Y.mul(s).div(7n*a**3n))),
 D_full:D.sub(s.div(4n*a*a).add(X.pow(2).div(25n*a*a)).add(X.mul(Y).div(5n*a*a)).add(X.div(7n*a)).add(new Q(1,49))),
 Laplacian_psi:px.der(0).add(py.der(1)).sub(new Q(1,5n*a)),
 Xodd_Yeven_D:D.char(1,0).sub(X.div(7n*a)),
 Xodd_Yeven_C:C.char(1,0),
 Xeven_Yodd_D:D.char(0,1),
 Xeven_Yodd_C:C.char(0,1).sub(Y.mul(s).div(7n*a**3n)),
 Jacobian_w_s:wx.mul(Y).mul(2).sub(wy.mul(X).mul(2)).add(X.mul(Y).mul(4).div(a))
};
for(const[name,p]of Object.entries(checks))if(p.d.size)throw Error('Nonzero exact polynomial: '+name);
console.log(JSON.stringify({role:'P_C107_AUTHOR',arithmetic:'BigInt rational polynomial; a=12',checks:Object.fromEntries(Object.keys(checks).map(k=>[k,'IDENTICALLY_ZERO'])),scattering_solves:0,floating_scattering:0,parameter_scans:0,meaning:'Local algebra only; no field, inverse, residual size or P1 certification.'},null,2));

