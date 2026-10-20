'use strict';
// Independent BigInt rational inequalities; does not import C's interval primitives.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const dir=__dirname,root=path.resolve(dir,'../../..');
const read=n=>JSON.parse(fs.readFileSync(path.join(dir,n)));
const A=(a,b)=>[a[0]*b[1]+b[0]*a[1],a[1]*b[1]],N=a=>[-a[0],a[1]],S=(a,b)=>A(a,N(b));
const M=(a,b)=>[a[0]*b[0],a[1]*b[1]],D=(a,b)=>{if(b[0]<=0n)throw Error('positive divisor required');return [a[0]*b[1],a[1]*b[0]];},Q=a=>M(a,a),C=(a,b)=>{const z=a[0]*b[1]-b[0]*a[1];return z<0n?-1:z>0n?1:0;};
const I=x=>[BigInt(x),1n];
function decimal(s){const neg=s.startsWith('-'),p=s.replace('-','').split('.');return [(neg?-1n:1n)*BigInt(p.join('')),10n**BigInt((p[1]||'').length)];}
function dyadic(x){const v=new DataView(new ArrayBuffer(8));v.setFloat64(0,x);const b=v.getBigUint64(0),s=(b>>63n)?-1n:1n,e=Number((b>>52n)&2047n),f=b&((1n<<52n)-1n);if(e===2047)throw Error('nonfinite');const n=s*(e===0?f:(1n<<52n)+f),k=e===0?-1074:e-1075;return k>=0?[n<<BigInt(k),1n]:[n,1n<<BigInt(-k)];}
const checks=[];function check(name,p){if(!p)throw Error(name);checks.push(name);}
const plain=read('replay_output_002.json'),inst=read('instrumented_output_002.json');
const frozen=JSON.parse(fs.readFileSync(path.join(root,'input/inbox/C_001/endpoint_certificate_output_001.json')));
for(const [name,o] of [['plain',plain],['instrumented',inst]]){
 check(name+' records exactly reproduce frozen numerical values',JSON.stringify(o.records)===JSON.stringify(frozen.records));
 check(name+' ratio equals frozen',o.ratio_upper===frozen.ratio_upper);
 check(name+' reports decrease',o.original_norm_strict_decrease===true);
}
const input=read('endpoint_exact_decimal_input_001.json'),freq=[1,2,3,4,5,1,2,4,5];
const exact_geometry=[];
for(let j=0;j<2;j++){
 const s=input.states[j],o=plain.records[j],g=o.geometry,pi=dyadic(o.constants.pi[1]),base=decimal(s.base),c=decimal(s.fixed_sin3);
 check(s.name+' exact input dimensions',s.M===26&&s.x_decimal.length===9&&s.cr_decimal.length===53&&s.ci_decimal.length===53);
 let budget=I(0),L=M(I(3),c),K=M(I(9),c);
 for(let i=0;i<9;i++){let a=decimal(s.x_decimal[i]);if(a[0]<0n)a=N(a);budget=A(budget,a);L=A(L,M(I(freq[i]),a));K=A(K,M(I(freq[i]*freq[i]),a));}
 check(s.name+' exact budget',C(budget,j===0?I(0):decimal('0.7'))===0);
 check(s.name+' derivative enclosures',C(dyadic(g.derivative_bound),L)>=0&&C(dyadic(g.second_derivative_bound),K)>=0);
 check(s.name+' radial enclosures',C(dyadic(g.rmin),S(S(base,c),budget))<=0&&C(dyadic(g.rmax),A(A(base,c),budget))>=0);
 const m=dyadic(g.rmin),R=dyadic(g.rmax),l=dyadic(g.derivative_bound),kk=dyadic(g.second_derivative_bound),a=dyadic(g.starshaped_a_lower),reach=dyadic(g.reach_lower),haus=dyadic(g.hausdorff_lower);
 check(s.name+' star coefficient lower bound',C(M(Q(a),A(Q(R),Q(l))),Q(Q(m)))<=0&&C(a,I(0))>0);
 check(s.name+' global reach lower bound',C(M(reach,M(Q(pi),A(A(R,M(I(2),l)),kk))),M(I(4),Q(m)))<=0);
 const hden=A(I(1),D(M(pi,l),m));
 check(s.name+' Hausdorff lower bound',C(M(I(2),haus),m)<=0&&C(M(Q(haus),Q(hden)),M(I(2),Q(c)))<=0);
 const f0=dyadic(o.boundary.L2_upper),f1=dyadic(o.boundary.tangential_L2_upper),q=dyadic(o.normal_derivative_L2_upper),b=A(M(R,f1),M(A(decimal('0.5'),R),f0));
 check(s.name+' positive quadratic root enclosure',C(M(a,q),b)>=0&&C(S(S(M(a,Q(q)),M(I(2),M(b,q))),M(R,Q(f1))),I(0))>=0);
 const error=dyadic(o.one_forward_farfield_error_upper);
 check(s.name+' flux square bound',C(Q(error),M(I(8),M(pi,M(f0,q))))>=0);
 const en=o.finite_reflection_residual_L2_interval.map(dyadic),actual=o.actual_reflection_residual_L2_interval.map(dyadic);
 check(s.name+' full discrepancy interval padding',C(actual[0],S(en[0],M(I(2),error)))<=0&&C(actual[1],A(en[1],M(I(2),error)))>=0);
 exact_geometry.push({state:s.name,budget_is_exact:j===0?'0':'0.7',all_above_checks:true});
}
const lo=dyadic(plain.records[0].actual_reflection_residual_L2_interval[0]),hi=dyadic(plain.records[1].actual_reflection_residual_L2_interval[1]);
check('strict original norm decrease',C(hi,lo)<0);
check('ratio outward division',C(M(dyadic(plain.ratio_upper),lo),hi)>=0);
check('ratio below 0.359 exact decimal',C(dyadic(plain.ratio_upper),decimal('0.359'))<0);
const claimed=[['9.5289','9.6659'],['0.3768','3.4120']];
for(let j=0;j<2;j++){const e=plain.records[j].actual_reflection_residual_L2_interval;check('strict outward displayed interval '+j,C(decimal(claimed[j][0]),dyadic(e[0]))<0&&C(dyadic(e[1]),decimal(claimed[j][1]))<0);}
for(const [n,value] of [['reach_lower','0.1263'],['hausdorff_lower','0.1059']])check('strict displayed '+n,C(decimal(value),dyadic(plain.records[1].geometry[n]))<0);
const hash=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
check('first report unchanged',hash(path.join(dir,'../FIRST_REPORT_002.md'))==='ecad871278fbaec7a5fa8e04ce71b3a93a9010e34d24678338e9567d7801202e');
const out={at_utc:new Date().toISOString(),status:'ALL_EXACT_RATIONAL_CHECKS_PASSED',arithmetic:'BigInt rational comparisons and direct binary64 bit decoding; no C interval primitives imported',checks,exact_geometry,limit:'Checks the stated finite input and final inequalities, not every internal interval operation, the PDE proof, or any general root theorem.'};
fs.writeFileSync(path.join(dir,'independent_postcheck_output_002.json'),JSON.stringify(out,null,2),{flag:'wx'});console.log(JSON.stringify(out,null,2));
