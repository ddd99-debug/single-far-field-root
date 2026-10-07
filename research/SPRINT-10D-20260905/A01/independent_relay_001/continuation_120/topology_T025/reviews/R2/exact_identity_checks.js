// Run in a JavaScript environment supporting BigInt, e.g. node exact_identity_checks.js.
const run = () => {
// Exact rational checks for frozen T025 review_packet002. No floating-point mathematics.
const out=[];
function emit(x){out.push(x)}
const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b){let t=a%b;a=b;b=t}return a}
class Q {
 constructor(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}if(!b)throw Error("zero denominator");let g=gcd(a,b);this.a=a/g;this.b=b/g}
 add(y){return new Q(this.a*y.b+y.a*this.b,this.b*y.b)}
 mul(y){return new Q(this.a*y.a,this.b*y.b)}
 neg(){return new Q(-this.a,this.b)}
 eq(y){return this.a===y.a&&this.b===y.b}
 toString(){return this.a.toString()+(this.b===1n?"":"/"+this.b)}
}
const q=(a,b=1)=>new Q(a,b), zero=q(0), one=q(1);
const constant=x=>x.a?{"0,0":x}:{};
function add(a,b){let c={...a};for(const [k,v] of Object.entries(b)){c[k]=(c[k]??zero).add(v);if(!c[k].a)delete c[k]}return c}
function scale(a,s){let c={};for(const [k,v]of Object.entries(a)){let w=v.mul(s);if(w.a)c[k]=w}return c}
function mul(a,b){let c={};for(const [k,v]of Object.entries(a)){const [i,j]=k.split(",").map(Number);for(const [h,w]of Object.entries(b)){const [l,m]=h.split(",").map(Number);const key=(i+l)+","+(j+m);c[key]=(c[key]??zero).add(v.mul(w));if(!c[key].a)delete c[key]}}return c}
const ONE=constant(one),S={"1,0":one},P={"0,1":one};
function rp([a,b]){return [scale(mul(P,b),q(-1)),add(a,mul(S,b))]}
function next(prev,cur,l){let rr=rp(rp(prev));return [0,1].map(i=>add(scale(cur[i],q(2*l+1)),scale(rr[i],q(-1))))}
const s2={"0,2":q(2,5),"0,1":q(7),"0,0":q(15)};
function pow(a,n){let c=ONE;for(let i=0;i<n;i++)c=mul(c,a);return c}
function substitute(a){let c={};for(const [key,v]of Object.entries(a)){let [i,j]=key.split(",").map(Number);if(i%2)throw Error("odd s power");c=add(c,scale(mul({["0,"+j]:one},pow(s2,i/2)),v))}return c}
function fromCoeffs(a){let c={};a.forEach((v,i)=>{let x=Array.isArray(v)?q(...v):q(v);if(x.a)c["0,"+i]=x});return c}
function equal(a,b){return new Set([...Object.keys(a),...Object.keys(b)]).size===0||[...new Set([...Object.keys(a),...Object.keys(b)])].every(k=>(a[k]??zero).eq(b[k]??zero))}
function show(a){return JSON.stringify(Object.fromEntries(Object.entries(a).sort().map(([k,v])=>[k,v.toString()])))}
const A=[[ONE,{}],[ONE,{}]],B=[[{},{}],[{},constant(q(-1))]];
for(let l=1;l<6;l++){A.push(next(A[l-1],A[l],l));B.push(next(B[l-1],B[l],l))}
const expected=[[],[1],[9,3],[],[-4725,-3150,-600,-32],[-382725,-255150,-48195,-2457,[-9,5]],[-39293100,-23856525,-3206385,163863,[189126,5],[5901,5]]].map(fromCoeffs);
for(let l=0;l<=6;l++){let val=substitute(add(mul(A[l][1],B[l][0]),scale(mul(B[l][1],A[l][0]),q(-1))));if(!equal(val,expected[l]))throw Error("Q"+l+" mismatch "+show(val));emit("Q"+l+" coefficients (s power,p power): "+show(val)+"; MATCH")}
let bound=q(163863).mul(q(5)).add(q(189126,5).mul(q(25))).add(q(5901,5).mul(q(125)));
if(!bound.eq(q(1912470))||!(bound.a<3206385n*bound.b))throw Error("Q6 bound");
emit("Q6 positive-part bound = "+bound+" p^2 < 3206385 p^2; MATCH");
const uadd=(a,b)=>add(a,b),mu=P;
function deriv(a){let c={};for(const [key,v]of Object.entries(a)){let [s,p]=key.split(",").map(Number);if(s)throw Error("not univariate");if(p)c["0,"+(p-1)]=v.mul(q(p))}return c}
function integ(a){let x=zero;for(const [key,v]of Object.entries(a)){let [s,p]=key.split(",").map(Number);if(s)throw Error("not univariate");if(!(p%2))x=x.add(v.mul(q(2,p+1)))}return x}
const L=[ONE,mu];
for(let l=1;l<4;l++)L.push(scale(add(scale(mul(mu,L[l]),q(2*l+1)),scale(L[l-1],q(-l))),q(1,l+1)));
if(!equal(mul(mu,L[3]),add(scale(L[2],q(3,7)),scale(L[4],q(4,7)))))throw Error("mu P3");
emit("mu P3 = (3/7)P2+(4/7)P4; MATCH");
const w=mul(mu,fromCoeffs([1,0,-1]));
const checks=[
["c_A1_beta",integ(mul(w,add(mul(mu,deriv(L[3])),scale(L[3],q(-1))))),q(4,7)],
["c_alpha_B2",integ(mul(w,deriv(L[2]))),q(4,5)],
["c_alpha_B4",integ(mul(w,deriv(L[4]))),q(0)],
["pressure_P3_P2",integ(mul(mu,mul(L[3],L[2]))),q(6,35)],
["pressure_P3_P4",integ(mul(mu,mul(L[3],L[4]))),q(8,63)],
["eps_H00",integ(mu),q(0)],
["eps_H33",integ(mul(mu,mul(L[3],L[3]))),q(0)],
["eps_H03",integ(mul(mu,L[3])),q(0)],
["eta_H00",integ(L[3]),q(0)],
["eta_H33",integ(mul(L[3],mul(L[3],L[3]))),q(0)],
["eta_H03",integ(mul(L[3],L[3])),q(2,7)],
["pressure_mu_P1",integ(mul(mu,L[1])),q(2,3)]
];
for(const [name,a,b]of checks){if(!a.eq(b))throw Error(name);emit(name+" = "+a+"; MATCH")}
emit("All exact rational checks passed. No scattering solve, floating-point estimate, scan, continuation, or parameter sweep.");
return out.join("\n")+"\n";

};
console.log(run());

