'use strict';
// BigInt rational arithmetic. Only the inherited pi and b brackets are premises.
const fs=require('fs'),path=require('path');
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let c=a%b;a=b;b=c;}return a;}
class Q{constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d;}let g=gcd(n,d);this.n=n/g;this.d=d/g;}add(b){b=q(b);return new Q(this.n*b.d+b.n*this.d,this.d*b.d);}sub(b){b=q(b);return new Q(this.n*b.d-b.n*this.d,this.d*b.d);}mul(b){b=q(b);return new Q(this.n*b.n,this.d*b.d);}div(b){b=q(b);return new Q(this.n*b.d,this.d*b.n);}pow(n){return new Q(this.n**BigInt(n),this.d**BigInt(n));}gt(b){b=q(b);return this.n*b.d>b.n*this.d;}lt(b){return q(b).gt(this);}str(){return this.n+'/'+this.d;}}
function q(x){if(x instanceof Q)return x;if(typeof x==='number'&&!Number.isInteger(x))throw Error('noninteger Number rejected');return new Q(x);}
const bL=new Q(701558,100000),bU=new Q(701559,100000),pL=new Q(314159,100000),pU=new Q(314160,100000),T=new Q(161,100),eps=new Q(1,200),Alo=new Q(3,2),Rlo=bL.sub(T),Rhi=bU.add(T),Ahi=Rlo.sub(eps),L=T.mul(2).add(eps);
let upper=pU.pow(2).div(Rlo.sub(Alo).pow(2)).add(new Q(1,3));
let lower=pL.pow(2).div(L.pow(2)).sub(q(1).div(Ahi.pow(2).mul(4))).add(q(48).div(pU.pow(2).mul(Rhi.pow(2))));
let lowT=pL.pow(2).div(new Q(601,200).pow(2)).sub(q(1).div(bL.sub(new Q(3,2)).sub(eps).pow(2).mul(4)));
let cond=q(96).div(L.pow(3)).mul(pL.div(4).pow(4)).mul(bL.add(new Q(3,2)).pow(2));
let M=Rhi.add(T.mul(24)),reach=Rlo.pow(2).mul(4).div(pU.pow(2).mul(M));
let rows=[['mixed upper at inner 3/2',upper,'<981/1000',upper.lt(new Q(981,1000))],['mixed lower near contact for 3/2<=t<=161/100',lower,'>1005/1000',lower.gt(new Q(1005,1000))],['mixed lower near contact for 0<=t<=3/2',lowT,'>108/100',lowT.gt(new Q(108,100))],['polynomial supersolution condition',cond,'>78>36',cond.gt(78)],['outer reach',reach,'>1/4',reach.gt(new Q(1,4))]].map(([name,value,claim,pass])=>({name,exact_rational:value.str(),claim,pass}));
if(rows.some(r=>!r.pass))throw Error('rational budget failure');let out={status:'EXACT_RATIONAL_ARITHMETIC_CONDITIONAL_ON_STATED_BESSEL_ROOT_AND_PI_BRACKETS',premises:{b:'701558/100000 < j_(1,2) < 701559/100000',pi:'314159/100000 < pi < 314160/100000'},rows};fs.writeFileSync(path.join(__dirname,'rational_budget_output_002.json'),JSON.stringify(out,null,2));console.log(JSON.stringify(out,null,2));
