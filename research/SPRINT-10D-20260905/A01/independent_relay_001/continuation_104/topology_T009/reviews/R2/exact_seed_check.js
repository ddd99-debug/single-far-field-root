// Exact rational recurrence check, no packages and no floating point.
// Run in any modern JavaScript runtime; result is assigned to exactResult.
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){const c=a%b;a=b;b=c;}return a};
const rat=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return[n/g,d/g]};
const ra=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const rm=(a,b)=>rat(a[0]*b[0],a[1]*b[1]);
const fmt=a=>a[1]===1n?String(a[0]):a[0]+"/"+a[1];
const one=new Map([["0,0",rat(1)]]);
const pv=new Map([["1,0",rat(1)]]), sv=new Map([["0,1",rat(1)]]);
function add(a,b){const c=new Map(a);for(const[k,v]of b)c.set(k,ra(c.get(k)||rat(0),v));for(const[k,v]of c)if(v[0]===0n)c.delete(k);return c;}
function scale(a,b){return new Map([...a].map(([k,v])=>[k,rm(v,b)]).filter(([k,v])=>v[0]));}
function mul(a,b){let c=new Map;for(const[ka,v]of a)for(const[kb,w]of b){const x=ka.split(",").map(Number),y=kb.split(",").map(Number);const k=(x[0]+y[0])+","+(x[1]+y[1]);c=add(c,new Map([[k,rm(v,w)]]));}return c;}
function power(a,n){let c=one;for(let j=0;j<n;j++)c=mul(c,a);return c;}
function rreduce(coeff){let out0=new Map,out1=new Map,c0=one,c1=new Map;for(const v of coeff){out0=add(out0,scale(c0,v));out1=add(out1,scale(c1,v));[c0,c1]=[scale(mul(pv,c1),rat(-1)),add(c0,mul(sv,c1))];}return[out0,out1];}
function rec(c,d,l){const out=Array.from({length:Math.max(c.length,d.length+2)},()=>rat(0));c.forEach((v,j)=>out[j]=ra(out[j],rm(rat(2*l+1),v)));d.forEach((v,j)=>out[j+2]=ra(out[j+2],rm(rat(-1),v)));return out;}
const s2=new Map([["2,0",rat(2,5)],["1,0",rat(7)],["0,0",rat(15)]]);
function reduce(q){let out=new Map;for(const[k,v]of q){const[p,s]=k.split(",").map(Number);out=add(out,mul(new Map([[p+","+(s%2),v]]),power(s2,Math.floor(s/2))));}return out;}
const aa=[[rat(1)],[rat(1)]],bb=[[rat(0)],[rat(0),rat(-1)]];
for(let l=1;l<6;l++){aa.push(rec(aa[l],aa[l-1],l));bb.push(rec(bb[l],bb[l-1],l));}
const expected=[[],["1"],["9","3"],[],["-4725","-3150","-600","-32"],["-382725","-255150","-48195","-2457","-9/5"],["-39293100","-23856525","-3206385","163863","189126/5","5901/5"]];
const checked=[];
for(let l=0;l<=6;l++){const[a0,a1]=rreduce(aa[l]),[b0,b1]=rreduce(bb[l]);const q=reduce(add(mul(a1,b0),scale(mul(b1,a0),rat(-1))));const actual=[...q].sort((a,b)=>Number(a[0].split(",")[0])-Number(b[0].split(",")[0])).map(([k,v])=>[k,fmt(v)]);const want=expected[l].map((v,j)=>[j+",0",v]);if(JSON.stringify(actual)!==JSON.stringify(want))throw Error(JSON.stringify({l,actual,want}));checked.push({l,coefficients:actual,matches:true});}
const q6bound=ra(ra(rat(163863*5),rm(rat(189126,5),rat(25))),rm(rat(5901,5),rat(125)));
if(fmt(q6bound)!=="1912470")throw Error("Q6 bound");
const e3bound=rm(rm(rm(rat(5,36),rat(5,36)),rat(5,36)),rat(279*6,65));
if(fmt(e3bound)!=="775/11232")throw Error("E3 bound");
let piLower=rat(0);for(let j=0;j<8;j++)piLower=ra(piLower,rat(4*(j%2?-1:1),2*j+1));
if(piLower[0]<=3n*piLower[1])throw Error("pi lower bound");
const exactResult={arithmetic:"BigInt fractions; no floating point",Q_checks:checked,Q6_positive_coefficient_bound:fmt(q6bound),E3_ratio_upper:fmt(e3bound),pi_integral_lower_partial_sum:fmt(piLower),all_assertions_passed:true};

