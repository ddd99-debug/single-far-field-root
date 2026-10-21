'use strict';
// Independent reviewer-written Node BigInt check. NOT a Python replay.
// No libraries, floating-point inputs, external calls, or implicit output writes.
const fs=require('fs'),path=require('path');
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;}
class Q{
 constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(d===0n)throw Error('zero denominator');if(d<0n){n=-n;d=-d;}let g=gcd(n,d);this.n=n/g;this.d=d/g;}
 add(b){b=q(b);return new Q(this.n*b.d+b.n*this.d,this.d*b.d);}
 sub(b){return this.add(q(b).neg());} neg(){return new Q(-this.n,this.d);}
 mul(b){b=q(b);return new Q(this.n*b.n,this.d*b.d);} div(b){b=q(b);return new Q(this.n*b.d,this.d*b.n);}
 pow(k){return new Q(this.n**BigInt(k),this.d**BigInt(k));} abs(){return this.n<0n?this.neg():this;}
 cmp(b){b=q(b);let n=this.n*b.d-b.n*this.d;return n<0n?-1:n>0n?1:0;}
 str(){return this.d===1n?String(this.n):`${this.n}/${this.d}`;}
}
function q(x){if(x instanceof Q)return x;if(typeof x==='number'){if(!Number.isInteger(x))throw Error('noninteger Number');return new Q(x);}if(typeof x==='bigint')return new Q(x);if(x.includes('/')){let [n,d]=x.split('/');return new Q(n,d);}let sign=x[0]==='-'?-1n:1n;x=x.replace(/^[+-]/,'');let [a,b='']=x.split('.');return new Q(sign*BigInt((a||'0')+b),10n**BigInt(b.length));}
const min=(a)=>a.reduce((x,y)=>x.cmp(y)<0?x:y),max=(a)=>a.reduce((x,y)=>x.cmp(y)>0?x:y);
let checks=[];function check(name,v){if(!v)throw Error(name);checks.push(name);}
function lt(name,a,b){check(name,q(a).cmp(b)<0);}
const pt=x=>[q(x),q(x)],add=(a,b)=>[a[0].add(b[0]),a[1].add(b[1])],neg=a=>[a[1].neg(),a[0].neg()],sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>{let p=a.flatMap(x=>b.map(y=>x.mul(y)));return[min(p),max(p)];};
const div=(a,b)=>{check('interval divisor excludes zero',b[0].cmp(0)>0||b[1].cmp(0)<0);return mul(a,[q(1).div(b[1]),q(1).div(b[0])]);};
const fac=n=>{let p=1n;for(let i=2n;i<=BigInt(n);i++)p*=i;return p;};
const harm=n=>{let s=q(0);for(let j=1;j<=n;j++)s=s.add(q(1).div(j));return s;};
let blo=q('7.01558'),bhi=q('7.01559'),tlo=q('1.602939303'),thi=q('1.604939303');
let dm=q('4.6'),ds=q('4.85'),R=q('8.621'),rows=[];
for(let j=0;j<2000;j++){
 let c0=new Q(j-1000,1000),c1=new Q(j-999,1000),p=[tlo,thi].flatMap(t=>[c0,c1].map(c=>t.mul(c)));
 let rl=blo.sub(max(p)),rh=bhi.sub(min(p)),cm=(c0.cmp(0)<=0&&c1.cmp(0)>=0)?q(0):min([c0.pow(2),c1.pow(2)]);
 let v=q(16).mul(thi.pow(2)).mul(q(1).sub(cm)),dl=rl.pow(4).div(rl.pow(2).add(v)),du=rh.pow(2).mul(v).div(rh.pow(2).add(v));
 check('geometry cell '+j,dl.cmp(dm.pow(2))>0&&du.cmp(ds.pow(2))<0&&rh.cmp(R)<0);rows.push([dl,du]);
}
let alpha=R.div(dm),beta2=ds.pow(2).div(dm.pow(2)),ext=q(1).add(R.mul(2)).pow(2).div(dm.pow(2).mul(2));
let S=alpha.add(beta2.mul(4)).mul(alpha.mul(2).add(beta2)).add(ext);
lt('cited theorem S < 6.5^2',S,q('6.5').pow(2));
let J=[['-.0043806','.0148852'],['.0052681','-.0896631']].map(r=>r.map(q));
let det=J[0][0].mul(J[1][1]).sub(J[0][1].mul(J[1][0]));
let invrows=[J[1][1].abs().add(J[0][1].abs()).div(det.abs()),J[1][0].abs().add(J[0][0].abs()).div(det.abs())];
lt('degree row1 strict with 3e-6',invrows[0].mul('.000003'),'.001');lt('degree row2 strict with 3e-6',invrows[1].mul('.000003'),'.0001');
let pi=[q('3.14159'),q('3.14160')],gam=[q('.5772'),q('.5773')],ln2=[q('.6931'),q('.6932')],atOne=[];
for(let n of [0,1]){
 let terms=Array.from({length:19},(_,j)=>new Q((-1n)**BigInt(j),2n**BigInt(2*j+n)*fac(j)*fac(n+j)));
 let mid=terms.slice(0,18).reduce((s,t)=>s.add(t),q(0)),err=terms[18].abs(),Jv=[mid.sub(err),mid.add(err)],psi=pt(0);
 for(let j=0;j<18;j++)psi=add(psi,mul(sub(pt(harm(j).add(harm(n+j))),mul(pt(2),gam)),pt(terms[j])));
 let tail=err.mul(2).mul(harm(18).add(harm(n+18)).add(2));psi=add(psi,[tail.neg(),tail]);
 let Y=div(sub(sub(mul(mul(pt(-2),ln2),Jv),pt(n===0?0:2)),psi),pi);
 let modulus2=max(Jv.map(x=>x.pow(2))).add(max(Y.map(x=>x.pow(2))));lt('H'+n+'(1) modulus squared < 1',modulus2,1);
 atOne.push({order:n,J:Jv.map(x=>x.str()),Y:Y.map(x=>x.str()),H_modulus_squared_lt_one:true});
}
let rmin=blo.sub(thi),speed=q('10.75'),chord=q('3.44'),sqrtlen=q('8.22');
lt('speed',R.pow(2).add(thi.mul(4).pow(2)),speed.pow(2));lt('chord',chord,rmin.mul(2).div(pi[1]));
lt('second derivative',R.add(thi.mul(24)),'47.15');lt('normal chord ratio',q('47.15').div(chord.pow(2).mul(2)),2);
lt('distance upper',R.mul(2),q('4.16').pow(2));lt('length',pi[1].mul(2).mul(speed),sqrtlen.pow(2));
lt('log row norm',speed.mul(4).div(chord),q('3.536').pow(2));
let vnorm=q('.325').mul(sqrtlen).add(q('.1625').mul('3.536'));
lt('single layer row',vnorm,'3.25');lt('full row with rounded V bound',q('2.08').mul(sqrtlen).add('3.25'),21);
let C=q(2).add(q(28).mul(21).mul(sqrtlen));lt('C0 residual factor',C,5000);
// Independently check elementary small-z constants not checked by the supplied script.
lt('log2 minus gamma upper',ln2[1].sub(gam[0]),'.117');
let expSum=q(0);for(let j=0;j<=10;j++)expSum=expSum.add(q('1/4').pow(j).div(new Q(fac(j))));
let expTail=q('1/4').pow(11).div(new Q(fac(11))).div(q(1).sub(q('1/48')));lt('exp(1/4) upper',expSum.add(expTail),'1.285');
let eLower=q(0);for(let j=0;j<=6;j++)eLower=eLower.add(q(1).div(new Q(fac(j))));lt('1/(2e) upper',q(1).div(eLower.mul(2)),'.185');
lt('Y0 constant',q(2).div(pi[0]).mul(q('.117').add(q('1/4').mul('1.285'))),'.28');lt('Y0 log coefficient',q(2).div(pi[0]),'.65');
let y1=q(2).add('.185').add('.117').add(q('.5').mul('1.5').mul('1.285')).div(pi[0]);lt('zY1',y1,'1.04');lt('zH1',q('.5').pow(2).add(q('1.04').pow(2)),q('1.2').pow(2));
// Paper-proof diagnostic and NEW reviewer-authored specialization; not author acceptance.
let S_literal=alpha.add(beta2.mul(4)).mul(alpha.mul(2).add(beta2.mul(2))).add(ext);
let S_special=alpha.add(beta2.mul(4)).mul(alpha.add(beta2.mul(2))).add(ext);
lt('specialized interior flux repair S < cited S',S_special,S);lt('specialized repair S < 6.5^2',S_special,q('6.5').pow(2));
let original009=JSON.parse(fs.readFileSync(path.resolve('input/inbox/R_FOURTH_INPUT/COORDINATOR_CONTINUUM_INVERSE_009.json'),'utf8').replace(/^\uFEFF/,''));
let original010=JSON.parse(fs.readFileSync(path.resolve('input/inbox/R_FOURTH_INPUT/COORDINATOR_KERNEL_BUDGET_010.json'),'utf8').replace(/^\uFEFF/,''));
let low=min(rows.map(r=>r[0])),high=max(rows.map(r=>r[1]));
check('009 min exact match',low.str()===original009.min_delta_minus_squared_lower);check('009 max exact match',high.str()===original009.max_delta_star_squared_upper);check('009 S exact match',S.str()===original009.paper_B_square_part_upper);
check('009 inverse rows exact match',JSON.stringify(invrows.map(x=>x.str()))===JSON.stringify(original009.J_inverse_row_sums));check('010 all at-one intervals exact match',JSON.stringify(atOne)===JSON.stringify(original010.at_r_one));
let out={at_utc:new Date().toISOString(),status:'INDEPENDENT_NODE_EXACT_RATIONAL_CROSSCHECK_NOT_PYTHON_REPLAY_NOT_SOURCE_CERTIFICATE',geometry_cells:2000,checks_passed:checks.length,min_delta_minus_squared_lower:low.str(),max_delta_star_squared_upper:high.str(),cited_S:S.str(),J_inverse_row_sums:invrows.map(x=>x.str()),degree_face_margins:[q('.001').sub(invrows[0].mul('.000003')).str(),q('.0001').sub(invrows[1].mul('.000003')).str()],at_r_one:atOne,full_row_bound:21,C0_coefficient:C.str(),reviewer_authored_only:{literal_pre_4_28_S:S_literal.str(),literal_S_below_42_25:S_literal.cmp(q('6.5').pow(2))<0,specialized_flux_S:S_special.str(),not_independently_accepted:true},premises:['inherited exact b, pi and Euler brackets','standard integer Bessel series','Watson amplitude facts as cited in CW Section 2','009 inverse bound cited theorem / separate proof-factor qualification','no residual or parameter enclosure supplied']};
console.log(JSON.stringify(out,null,2));
