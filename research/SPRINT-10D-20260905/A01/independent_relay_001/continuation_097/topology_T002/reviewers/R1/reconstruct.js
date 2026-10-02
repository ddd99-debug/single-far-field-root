/* NONAUTHOR R1. Independent exact arithmetic and symbolic-in-N reconstruction.
 * No imports of author programs. Built-in Node only. Complex coordinates
 * z=T+iX, w=T-iX: Delta=4*d_z*d_w. All jets are multiplied by Q in advance.
 * This proves the identity as a polynomial in N, without interpolation.
 */
'use strict';
const assert=require('node:assert/strict');
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;}
class R {
 constructor(a=0n,b=1n){a=BigInt(a);b=BigInt(b);assert(b!==0n);if(b<0n){a=-a;b=-b;}const g=gcd(a,b);this.a=a/g;this.b=b/g;}
 add(v){return new R(this.a*v.b+v.a*this.b,this.b*v.b);}
 mul(v){return new R(this.a*v.a,this.b*v.b);}
 neg(){return new R(-this.a,this.b);}
 inv(){assert(this.a!==0n);return new R(this.b,this.a);}
 text(){return this.b===1n?String(this.a):`${this.a}/${this.b}`;}
}
const names=['N','b','b1','b2','b3','b4','L','A0','A1','A2','A3','A4','x','y','z','tau'];
const index=Object.fromEntries(names.map((x,i)=>[x,i]));
const empty=()=>names.map(()=>0);
class P {
 constructor(){this.terms=new Map();}
 put(e,c){if(c.a===0n)return this;const key=e.join(':');const old=this.terms.get(key);const sum=old?old.c.add(c):c;if(sum.a)this.terms.set(key,{e,c:sum});else this.terms.delete(key);return this;}
 add(p){const a=new P();for(const {e,c} of this.terms.values())a.put(e,c);for(const {e,c} of p.terms.values())a.put(e,c);return a;}
 scale(n,d=1){const c=n instanceof R?n:new R(n,d),a=new P();for(const t of this.terms.values())a.put(t.e,t.c.mul(c));return a;}
 sub(p){return this.add(p.scale(-1));}
 mul(p){const a=new P();for(const t of this.terms.values())for(const u of p.terms.values())a.put(t.e.map((v,i)=>v+u.e[i]),t.c.mul(u.c));return a;}
 pow(n){let a=C(1),b=this;while(n){if(n%2)a=a.mul(b);n=Math.floor(n/2);if(n)b=b.mul(b);}return a;}
 deriv(name){const j=index[name],a=new P();for(const {e,c} of this.terms.values())if(e[j]){const f=e.slice();f[j]--;a.put(f,c.mul(new R(e[j])));}return a;}
 psi(){let a=C(0);for(const [v,w] of [['b','b1'],['b1','b2'],['b2','b3'],['b3','b4'],['A0','A1'],['A1','A2'],['A2','A3'],['A3','A4']])a=a.add(this.deriv(v).mul(V(w)));return a;}
 // Exact synthetic division by N+c, grouped by every other monomial.
 divideN(c){const groups=new Map(),out=new P();for(const t of this.terms.values()){const e=t.e.slice(),j=e[0];e[0]=0;const key=e.join(':');if(!groups.has(key))groups.set(key,{e,co:[]});groups.get(key).co[j]=t.c;}
  for(const {e,co} of groups.values()){let carry=new R();for(let j=co.length-1;j>=1;j--){carry=(co[j]||new R()).add(carry.mul(new R(-c)));const f=e.slice();f[0]=j-1;out.put(f,carry);}const rem=(co[0]||new R()).add(carry.mul(new R(-c)));assert.equal(rem.a,0n,`nonexact division by N+${c}`);}return out;}
 degreeN(){return Math.max(-1,...[...this.terms.values()].map(t=>t.e[0]));}
 text(){if(!this.terms.size)return '0';return [...this.terms].sort(([a],[b])=>a.localeCompare(b)).map(([,t])=>t.c.text()+t.e.map((n,i)=>n?`*${names[i]}${n===1?'':'^'+n}`:'').join('')).join(' + ');}
}
function C(n,d=1){return new P().put(empty(),new R(n,d));}
function V(s){assert(s in index);let e=empty();e[index[s]]=1;return new P().put(e,new R(1));}
const N=V('N'),b=V('b'),A=V('A0'),L=V('L');
const Q=N.add(C(1)).mul(N.add(C(2))).mul(N.add(C(3)));
const D=p=>p.psi().psi().add(p.scale(1,4));
function mulSeries(a,b,M){let c=Array.from({length:M+1},()=>C(0));for(let i=0;i<a.length&&i<=M;i++)for(let j=0;j<b.length&&i+j<=M;j++)c[i+j]=c[i+j].add(a[i].mul(b[j]));return c;}
function powSeries(a,n,M){let c=[C(1)];while(n--)c=mulSeries(c,a,M);return c;}
function composeSeries(a,b,M){let c=Array.from({length:M+1},()=>C(0));for(let j=0;j<a.length&&j<=M;j++){const p=powSeries(b,j,M);for(let i=0;i<=M;i++)c[i]=c[i].add((p[i]||C(0)).mul(a[j]));}return c;}
// Recover the boundary by formal inverse composition, independently of packet output.
const Xofw=[C(0),C(1),C(1),C(1,2).add(b),C(0),b.scale(-1)];
let inverse=[C(0),C(1)];
for(let j=2;j<=5;j++){inverse[j]=C(0);inverse[j]=composeSeries(Xofw,inverse,j)[j].scale(-1);}
const Rofw=[C(1),C(1),C(1,2).add(b),C(0),b.scale(-1)];
let g=composeSeries(mulSeries(Rofw,[C(1),C(0),C(-1,2),C(0),C(-1,8)],5),inverse,5);g[0]=g[0].sub(C(1));
const geometryExpected=[C(0),C(1),b.sub(C(1)),C(1).sub(b.scale(3)),C(-11,8).add(b.scale(15,2)).sub(b.pow(2).scale(2)),C(15,8).sub(b.scale(35,2)).add(b.pow(2).scale(15))];
g.forEach((p,j)=>assert.equal(p.sub(geometryExpected[j]).terms.size,0));
const delta=g.slice(1);delta[0]=delta[0].sub(C(1));
// Gaussian rational arithmetic used only in exact wall evaluation.
function cmul([a,b],[c,d]){return [a.mul(c).add(b.mul(d).neg()),a.mul(d).add(b.mul(c))];}
function cpow(z,n){if(n<0){const norm=z[0].mul(z[0]).add(z[1].mul(z[1]));z=[z[0].mul(norm.inv()),z[1].neg().mul(norm.inv())];n=-n;}let a=[new R(1),new R()];while(n--)a=cmul(a,z);return a;}
function chooseN(q,j){let p=C(1);for(let t=0;t<j;t++)p=p.mul(N.add(C(q-t))).scale(1,t+1);return p;}
function chooseInt(n,j){let r=1n;for(let t=0;t<j;t++)r=r*BigInt(n-t)/BigInt(t+1);return r;}
// S(q,r)=(z^(N+q)w^r+z^r w^(N+q))/2. q,r remain small nonnegative integers.
function addTerm(map,q,r,p){const key=`${q},${r}`;const v=(map.get(key)||C(0)).add(p);if(v.terms.size)map.set(key,v);else map.delete(key);}
function plus(a,b){let out=new Map(a);for(const [key,p]of b){const[q,r]=key.split(',').map(Number);addTerm(out,q,r,p);}return out;}
function mapCoef(a,f){return new Map([...a].map(([key,p])=>[key,f(p)]).filter(([,p])=>p.terms.size));}
function timesT(a){let out=new Map();for(const [key,p]of a){const[q,r]=key.split(',').map(Number);addTerm(out,q+1,r,p.scale(1,2));addTerm(out,q,r+1,p.scale(1,2));}return out;}
function primitive(a){let out=new Map();for(const [key,p]of a){const[q,r]=key.split(',').map(Number);addTerm(out,q+1,r+1,p.divideN(q+1).scale(1,4*(r+1)));}return out;}
function wall(a,j){let out=C(0);for(const[key,p]of a){const[q,r]=key.split(',').map(Number),gap=j-q-r;if(gap<0)continue;let coefficients=Array.from({length:gap+1},()=>C(0));for(let u=0;u<=gap;u++)for(let v=0;v<=Math.min(r,gap-u);v++){
 const phase=cmul([new R(),new R(2)],cmul(cpow([new R(1),new R(1)],q-u),cpow([new R(1),new R(-1)],r-v)))[0];
 coefficients[u+v]=coefficients[u+v].add(chooseN(q,u).scale(chooseInt(r,v)).scale(phase));
 }out=out.add(p.mul(composeSeries(coefficients,delta,gap)[gap]));}return out;}
const Ws=[new Map([['0,0',Q.mul(A)]])];const stages=[];let finalResidual;
for(let j=1;j<=4;j++){
 let forcing=new Map();for(let h=0;h<=j-2;h++){let term=mapCoef(Ws[h],D),power=j-2-h;for(let t=0;t<power;t++)term=timesT(term);forcing=plus(forcing,mapCoef(term,p=>p.scale((power%2?1:-1)*(power+1))));if(power===0)forcing=plus(forcing,mapCoef(Ws[h],p=>p.mul(L).scale(-1)));}
 const current=primitive(forcing);let bc=wall(current,j);for(let h=0;h<j;h++)bc=bc.add(wall(Ws[h],j));
 const trace=[0,-2,-4,-4,0][j];let harmonic=null;if(trace){harmonic=bc.scale(-1,trace);addTerm(current,j,0,harmonic);assert.equal(wall(current,j).add(Ws.slice(0,j).reduce((s,w)=>s.add(wall(w,j)),C(0))).terms.size,0);}
 else finalResidual=bc;
 Ws[j]=current;stages.push({offset:j,basis:[...current.keys()],max_numerator_N_degree:Math.max(-1,...[...current.values()].map(p=>p.degreeN())),free_harmonic:trace?harmonic.text():'B4 arbitrary; exact tangent trace zero',boundary_residual:trace?'0':bc.text()});
}
const M=N.add(C(1)).mul(N.add(C(3)));
const potential=L.mul(C(1).sub(b).add(b.pow(2).scale(2))).sub(M.scale(1,8)).add(b.scale(1,4))
 .add(N.add(C(2)).pow(2).mul(b.pow(2)).scale(1,2)).sub(M.mul(b.pow(3)).scale(5)).sub(M.mul(b.pow(4)).scale(2))
 .add(N.pow(2).sub(C(1)).mul(V('b1').pow(2)).scale(1,2)).sub(N.add(C(1)).mul(C(1).add(b.scale(4))).mul(V('b2')).scale(1,2));
const operator=b.mul(C(1).add(b.scale(2))).mul(V('A2')).sub(N.add(C(1)).mul(C(1).add(b.scale(4))).mul(V('b1')).mul(V('A1'))).add(potential.mul(A));
const identityDifference=finalResidual.sub(N.mul(N.add(C(2))).mul(operator));
assert.equal(identityDifference.terms.size,0,'all-N symbolic identity failed');
assert(finalResidual.degreeN()<=7);
// Separate independent exact eta=0 volume moments; no author arithmetic imported.
function oddFactorial(n){let p=1n;for(;n>0;n-=2)p*=BigInt(n);return p;}
function average(p){let out=new P();for(const {e,c} of p.terms.values()){const i=e[index.x],j=e[index.y],k=e[index.z];if(i%2||j%2||k%2)continue;const f=e.slice();f[index.x]=f[index.y]=f[index.z]=0;out.put(f,c.mul(new R(oddFactorial(i-1)*oddFactorial(j-1)*oddFactorial(k-1),oddFactorial(i+j+k+1))));}return out;}
function interval(p){let lower=new R(),upper=new R();const lo=new R(1,40),hi=new R(1,20);for(const{e,c}of p.terms.values()){assert(e.every((v,j)=>j===index.tau||v===0));let l=new R(1),u=new R(1);for(let j=0;j<e[index.tau];j++){l=l.mul(lo);u=u.mul(hi);}lower=lower.add(c.mul(c.a>=0n?l:u));upper=upper.add(c.mul(c.a>=0n?u:l));}return {lower:lower.text(),upper:upper.text(),strict_positive:lower.a>0n};}
const x=V('x'),y=V('y'),z=V('z'),tau=V('tau');const rho=C(1).add(x).add(x.pow(2).scale(1,10)).add(x.pow(4).scale(2,5)).add(tau.mul(x.pow(2)).mul(y).mul(z));
const volume=average(rho.pow(3)).scale(1,3),first=average(x.mul(rho.pow(4))).scale(1,4),xx=average(x.pow(2).mul(rho.pow(5))).scale(1,5),yy=average(y.pow(2).mul(rho.pow(5))).scale(1,5),yz=average(y.mul(z).mul(rho.pow(5))).scale(1,5);
const moments={volume,first_x:first,second_xx:xx,second_yy:yy,second_yz:yz,centered_gap_plus:volume.mul(xx.sub(yy).sub(yz)).sub(first.pow(2)),centered_gap_minus:volume.mul(xx.sub(yy).add(yz)).sub(first.pow(2))};
for(const name of ['second_yz','centered_gap_plus','centered_gap_minus'])assert(interval(moments[name]).strict_positive);
console.log(JSON.stringify({role:'NONAUTHOR_R1',method:'Independent exact Gaussian-coordinate primitive; symbolic indeterminate N; Q-scaled polynomial ring; no author imports or interpolation',geometry:g.map(p=>p.text()),Q:Q.text(),stages,all_N_identity_difference:identityDifference.text(),cleared_residual_degree:finalResidual.degreeN(),derived_operator:operator.text(),moments:Object.fromEntries(Object.entries(moments).map(([name,p])=>[name,{polynomial:p.text(),interval:interval(p)}]))},null,2));
