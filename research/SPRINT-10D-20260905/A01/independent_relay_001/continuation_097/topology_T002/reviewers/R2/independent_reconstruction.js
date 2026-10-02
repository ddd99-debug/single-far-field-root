'use strict';
// R2 standalone exact algebra. No author code is imported.
// The transverse order n is an INDETERMINATE throughout the recurrence.
const assert = require('node:assert/strict');
const names = ['n','b0','b1','b2','b3','b4','lambda','A0','A1','A2','A3','A4','x','y','z','tau'];
function gcd(a,b) { a=a<0n?-a:a; b=b<0n?-b:b; while(b) [a,b]=[b,a%b]; return a; }
class Q {
  constructor(a,b=1n) { a=BigInt(a); b=BigInt(b); assert(b!==0n); if(b<0n){a=-a;b=-b;} const d=gcd(a,b); this.a=a/d; this.b=b/d; }
  add(q){return new Q(this.a*q.b+q.a*this.b,this.b*q.b);}
  mul(q){return new Q(this.a*q.a,this.b*q.b);}
  neg(){return new Q(-this.a,this.b);}
  inv(){return new Q(this.b,this.a);}
  str(){return this.b===1n?String(this.a):`${this.a}/${this.b}`;}
}
const q=(a,b=1)=>new Q(a,b), zeros=()=>Array(names.length).fill(0);
class P {
  constructor(entries=[]) {this.m=new Map(entries);}
  static c(a,b=1){const v=q(a,b); return v.a===0n?new P():new P([[zeros().join(':'),v]]);}
  static v(s){const e=zeros(); assert(names.includes(s)); e[names.indexOf(s)]=1; return new P([[e.join(':'),q(1)]]);}
  add(p){const m=new Map(this.m); for(const [k,v] of p.m){const t=(m.get(k)||q(0)).add(v); if(t.a===0n)m.delete(k);else m.set(k,t);} return new P(m);}
  scale(a,b=1){const c=a instanceof Q?a:q(a,b); return new P([...this.m].map(([k,v])=>[k,v.mul(c)]).filter(([,v])=>v.a!==0n));}
  sub(p){return this.add(p.scale(-1));}
  mul(p){let out=new P(); for(const [k,v] of this.m)for(const [l,w] of p.m){const ee=k.split(':').map(Number),ff=l.split(':').map(Number);out=out.add(new P([[ee.map((t,i)=>t+ff[i]).join(':'),v.mul(w)]]));}return out;}
  pow(s){let r=P.c(1);for(let i=0;i<s;i++)r=r.mul(this);return r;}
  d(s){const i=names.indexOf(s),out=[];for(const[k,v]of this.m){const e=k.split(':').map(Number);if(e[i]){const c=v.mul(q(e[i]));e[i]--;out.push([e.join(':'),c]);}}return new P(out);}
  psi(){let r=P.c(0);for(let i=0;i<4;i++)r=r.add(this.d('b'+i).mul(P.v('b'+(i+1)))).add(this.d('A'+i).mul(P.v('A'+(i+1))));assert(this.d('b4').m.size===0&&this.d('A4').m.size===0,'derivative beyond retained jets');return r;}
  degree(s){const i=names.indexOf(s);return Math.max(-1,...[...this.m.keys()].map(k=>Number(k.split(':')[i])));}
  str(){return [...this.m].sort(([k],[l])=>k.localeCompare(l)).map(([k,v])=>{const es=k.split(':').map(Number),f=es.map((e,i)=>e?(e===1?names[i]:names[i]+'^'+e):'').filter(Boolean);return v.str()+(f.length?'*'+f.join('*'):'');}).join(' + ')||'0';}
}
const C=P.c,V=P.v,n=V('n'),b=V('b0'),A=V('A0'),L=V('lambda');
// Rational functions have only the explicitly tracked factors n+1,n+2,n+3.
class F {
  constructor(p=C(0),den=[0,0,0]){this.p=p;this.den=p.m.size?den:[0,0,0];}
  lift(den){let p=this.p;for(let i=0;i<3;i++){assert(den[i]>=this.den[i]);p=p.mul(n.add(C(i+1)).pow(den[i]-this.den[i]));}return p;}
  add(f){const den=this.den.map((t,i)=>Math.max(t,f.den[i]));return new F(this.lift(den).add(f.lift(den)),den);}
  sub(f){return this.add(f.scale(-1));}
  scale(a,b=1){return new F(this.p.scale(a,b),this.den);}
  mulPoly(p){return new F(this.p.mul(p),this.den);}
  divideLinear(k){assert(k>=1&&k<=3);const d=this.den.slice();d[k-1]++;return new F(this.p,d);}
  D(){return new F(this.p.psi().psi().add(this.p.scale(1,4)),this.den);}
  json(){return {numerator:this.p.str(),denominator_powers_n_plus_1_2_3:this.den,numerator_n_degree:this.p.degree('n')};}
}
function seriesAdd(a,b,M){return Array.from({length:M+1},(_,i)=>(a[i]||C(0)).add(b[i]||C(0)));}
function seriesMul(a,b,M){let r=Array.from({length:M+1},()=>C(0));for(let i=0;i<a.length;i++)for(let j=0;j<b.length&&i+j<=M;j++)r[i+j]=r[i+j].add(a[i].mul(b[j]));return r;}
function seriesPow(a,s,M){let r=[C(1)];for(let j=0;j<s;j++)r=seriesMul(r,a,M);return r;}
function compose(a,u,M){let r=[C(0)];for(let j=0;j<a.length;j++)r=seriesAdd(r,seriesPow(u,j,M).map(t=>t.mul(a[j])),M);return r;}
// Invert X(w) by formal fixed-point iteration, then compose the radial graph.
const r=[C(1),C(1),b.add(C(1,2)),C(0),b.scale(-1)];
const nonlinearX=[C(0),C(0),C(1),b.add(C(1,2)),C(0),b.scale(-1)];
let w=[C(0),C(1)];
for(let j=0;j<5;j++) w=seriesAdd([C(0),C(1)],compose(nonlinearX,w,5).map(t=>t.scale(-1)),5);
const sqrt=[C(1),C(0),C(-1,2),C(0),C(-1,8),C(0)];
let g=compose(seriesMul(r,sqrt,5),w,5);g[0]=g[0].sub(C(1));
const statedG=[C(0),C(1),b.sub(C(1)),C(1).sub(b.scale(3)),C(-11,8).add(b.scale(15,2)).sub(b.pow(2).scale(2)),C(15,8).sub(b.scale(35,2)).add(b.pow(2).scale(15))];
assert(g.every((p,i)=>p.sub(statedG[i]).m.size===0));
const delta=g.slice(1);delta[0]=delta[0].sub(C(1));
// At n=2 (mod 4), divide Re(1+i)^(n+offset) by Re(1+i)^(n-1).
// The common factor (-4)^((n-2)/4) cancels, so compute Re(1+i)^(2+offset).
function cmul([a,b],[c,d]){return[a.mul(c).add(b.mul(d).neg()),a.mul(d).add(b.mul(c))];}
function harmonicRatio(offset){let k=2+offset,z=[q(1),q(0)],u=k>=0?[q(1),q(1)]:[q(1,2),q(-1,2)];for(let j=0;j<Math.abs(k);j++)z=cmul(z,u);return z[0];}
function binomialSymbolic(offset,j){let z=C(1);for(let h=0;h<j;h++)z=z.mul(n.add(C(offset-h))).scale(1,h+1);return z;}
// Basis key (s,o) represents (T^2+X^2)^s H_(n+o).
function termAdd(out,s,o,c){const key=s+','+o;const t=(out.get(key)||new F()).add(c);if(t.p.m.size)out.set(key,t);else out.delete(key);return out;}
function sumBasis(a,b){const out=new Map(a);for(const[k,c]of b){const[s,o]=k.split(',').map(Number);termAdd(out,s,o,c);}return out;}
function mapBasis(a,fun){return new Map([...a].map(([k,c])=>[k,fun(c)]));}
function timesT(a){const out=new Map();for(const[k,c]of a){const[s,o]=k.split(',').map(Number);assert(o>=-1,'possible H0 branch must be handled separately');termAdd(out,s,o+1,c.scale(1,2));termAdd(out,s+1,o-1,c.scale(1,2));}return out;}
function inverseLaplace(a){const out=new Map();for(const[k,c]of a){const[s,o]=k.split(',').map(Number);termAdd(out,s+1,o,c.scale(1,4*(s+1)).divideLinear(o+s+1));}return out;}
function wall(a,total){let out=new F();for(const[k,c]of a){const[s,o]=k.split(',').map(Number),gap=total-2*s-o;assert(gap>=0&&gap<=4);const h=[];for(let j=0;j<=gap;j++)h.push(binomialSymbolic(o,j).scale(harmonicRatio(o-j)));const radial=seriesPow([C(2),C(2),C(1)],s,gap);const factor=compose(seriesMul(radial,h,gap),delta,gap)[gap];out=out.add(c.mulPoly(factor));}return out;}
const W=[new Map([['0,0',new F(A)]])], steps=[];
let residual;
for(let j=1;j<=4;j++){
  let force=new Map();
  for(let i=0;i<=j-2;i++){
    const t=j-2-i;let piece=mapBasis(W[i],c=>c.D());for(let h=0;h<t;h++)piece=timesT(piece);
    force=sumBasis(force,mapBasis(piece,c=>c.scale((t%2===0?-1:1)*(t+1))));
    if(t===0)force=sumBasis(force,mapBasis(W[i],c=>c.mulPoly(L).scale(-1)));
  }
  let now=inverseLaplace(force),trace=wall(now,j);
  for(let i=0;i<j;i++)trace=trace.add(wall(W[i],j));
  const hr=harmonicRatio(j);let free=null;
  if(hr.a!==0n){free=trace.scale(hr.inv().neg());termAdd(now,0,j,free);assert(wall(now,j).add(W.slice(0,j).reduce((v,t)=>v.add(wall(t,j)),new F())).p.m.size===0);}
  else{residual=trace; /* B4 is arbitrary: H_(n+4)(1,1)=0. */}
  steps.push({offset:j,harmonic_trace:hr.str(),solved_free_coefficient:free?.json()||'arbitrary and invisible to this trace',terms:[...now].map(([basis,c])=>({basis,...c.json()}))});W.push(now);
}
const M=n.add(C(1)).mul(n.add(C(3)));
const a0=b.add(b.pow(2).scale(2));
const potential=L.mul(C(1).sub(b).add(b.pow(2).scale(2))).sub(M.scale(1,8)).add(b.scale(1,4))
  .add(n.add(C(2)).pow(2).mul(b.pow(2)).scale(1,2)).sub(M.mul(b.pow(3)).scale(5)).sub(M.mul(b.pow(4)).scale(2))
  .add(n.pow(2).sub(C(1)).mul(V('b1').pow(2)).scale(1,2)).sub(n.add(C(1)).mul(C(1).add(b.scale(4))).mul(V('b2')).scale(1,2));
const operator=a0.mul(V('A2')).sub(n.add(C(1)).mul(C(1).add(b.scale(4))).mul(V('b1')).mul(V('A1'))).add(potential.mul(A));
const target=new F(n.mul(operator)).divideLinear(1).divideLinear(3);
const difference=residual.sub(target);assert.equal(difference.p.m.size,0,'universal symbolic operator mismatch');
assert(residual.den.every(e=>e<=1),'claimed universal denominator');
assert(residual.lift([1,1,1]).degree('n')<=7,'claimed degree bound');
// Exact independent moment integrals. Use full Cartesian monomials on S2.
function df(t){let r=1n;for(let j=t;j>0;j-=2)r*=BigInt(j);return r;}
function sphereMean(p){let out=C(0);const indices=['x','y','z'].map(s=>names.indexOf(s));for(const[k,c]of p.m){const e=k.split(':').map(Number),[i,j,l]=indices.map(t=>e[t]);if(i%2||j%2||l%2)continue;const w=q(df(i-1)*df(j-1)*df(l-1),df(i+j+l+1));indices.forEach(t=>e[t]=0);out=out.add(new P([[e.join(':'),c.mul(w)]]));}return out;}
const x=V('x'),y=V('y'),z=V('z'),tau=V('tau');
const rho=C(1).add(x).add(x.pow(2).scale(1,10)).add(x.pow(4).scale(2,5)).add(tau.mul(x.pow(2)).mul(y).mul(z));
const vol=sphereMean(rho.pow(3)).scale(1,3),mom=sphereMean(x.mul(rho.pow(4))).scale(1,4),fifth=rho.pow(5);
const xx=sphereMean(x.pow(2).mul(fifth)).scale(1,5),yy=sphereMean(y.pow(2).mul(fifth)).scale(1,5),yz=sphereMean(y.mul(z).mul(fifth)).scale(1,5);
function interval(p){let low=q(0),high=q(0);const ix=names.indexOf('tau');for(const[k,c]of p.m){const es=k.split(':').map(Number);assert(es.every((e,i)=>i===ix||e===0));let l=q(1),h=q(1);for(let j=0;j<es[ix];j++){l=l.mul(q(1,40));h=h.mul(q(1,20));}low=low.add(c.mul(c.a>=0n?l:h));high=high.add(c.mul(c.a>=0n?h:l));}return{lower:low.str(),upper:high.str(),positive:low.a>0n};}
const moments={volume:vol,first_x:mom,second_xx:xx,second_yy:yy,second_yz:yz,volume_times_centered_x_minus_plus:vol.mul(xx.sub(yy).sub(yz)).sub(mom.pow(2)),volume_times_centered_x_minus_minus:vol.mul(xx.sub(yy).add(yz)).sub(mom.pow(2))};
assert(interval(yz).positive&&interval(moments.volume_times_centered_x_minus_plus).positive&&interval(moments.volume_times_centered_x_minus_minus).positive);
assert.equal(interval(moments.volume_times_centered_x_minus_plus).lower,'443830293823774516073/11225890438963200000000');
assert.equal(interval(moments.volume_times_centered_x_minus_minus).lower,'5963506600023045965729/141125479804108800000000');
// Energy bounds, with n shifted to N-2 only for displaying positivity.
const energyLower=n.add(C(1)).mul(n.add(C(3))).scale(347,2048).sub(C(23,640)).sub(n.add(C(1)).scale(7,200));
let energyAt2=q(0);for(const[k,c]of energyLower.m){const es=k.split(':').map(Number);assert(es.slice(1).every(e=>!e));energyAt2=energyAt2.add(c.mul(q(2n**BigInt(es[0]))));}
assert.equal(energyAt2.str(),'122909/51200');
console.log(JSON.stringify({method:'R2 standalone BigInt rational reconstruction with n indeterminate; no author imports, interpolation, physical truncation or numerical tolerance',wall_jet:g.map(p=>p.str()),ratios:Object.fromEntries(Array.from({length:9},(_,j)=>[j-4,harmonicRatio(j-4).str()])),steps,universal_residual:residual.json(),universal_identity_difference:difference.p.str(),Q_cleared_n_degree:residual.lift([1,1,1]).degree('n'),operator:operator.str(),moments:Object.fromEntries(Object.entries(moments).map(([k,p])=>[k,{polynomial:p.str(),interval:interval(p)}])),energy_lower_at_N2:energyAt2.str(),all_assertions_pass:true},null,2));
