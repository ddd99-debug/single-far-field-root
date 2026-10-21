'use strict';
// Reviewer diagnostic, not a repaired author certificate or independent acceptance.
const fs=require('fs'),path=require('path'),vm=require('vm'),crypto=require('crypto');
const outdir=__dirname,srcpath=path.join(outdir,'replay_author','interval_screen_001.js');
const original=fs.readFileSync(srcpath,'utf8');
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let c=a%b;a=b;b=c;}return a;}
function Q(n,d=1n){if(!d)throw Error('division by zero');if(d<0n){n=-n;d=-d;}let g=gcd(n,d);return {n:n/g,d:d/g};}
const add=(x,y)=>Q(x.n*y.d+y.n*x.d,x.d*y.d),neg=x=>Q(-x.n,x.d),sub=(x,y)=>add(x,neg(y)),mul=(x,y)=>Q(x.n*y.n,x.d*y.d),div=(x,y)=>Q(x.n*y.d,x.d*y.n);
function cmp(x,y){let a=x.n*y.d-y.n*x.d;return a<0n?-1:a>0n?1:0;}
const max=(x,y)=>cmp(x,y)>=0?x:y,qs=x=>x.n.toString()+'/'+x.d.toString();
function fromFloat(x){if(!Number.isFinite(x))throw Error('nonfinite audit input');let buf=new ArrayBuffer(8),v=new DataView(buf);v.setFloat64(0,x);let u=v.getBigUint64(0),sign=(u>>63n)?-1n:1n,e=Number((u>>52n)&2047n),f=u&((1n<<52n)-1n),n=e?f+(1n<<52n):f,p=e?e-1023-52:-1074;return p>=0?Q(sign*(n<<BigInt(p))):Q(sign*n,1n<<BigInt(-p));}
function assert(b,s){if(!b)throw Error(s);}
let sqrtChecks=0;
function checkSqrt(a,r){let lo=fromFloat(r[0]),hi=fromFloat(r[1]),al=max(Q(0n),fromFloat(a[0])),ah=max(Q(0n),fromFloat(a[1]));assert(cmp(lo,Q(0n))<=0||cmp(mul(lo,lo),al)<=0,'sqrt lower endpoint not exact enclosure');assert(cmp(hi,Q(0n))>=0&&cmp(mul(hi,hi),ah)>=0,'sqrt upper endpoint not exact enclosure');sqrtChecks++;}
const needle='return [down(lo),up(hi)];}';
assert(original.split(needle).length===2,'unique sqrt instrumentation point');
let instrumented=original.replace(needle,'const audited=[down(lo),up(hi)];__checkSqrt(a,audited);return audited;}');
const stop=instrumented.indexOf('const result=');assert(stop>0,'result boundary missing');
instrumented=instrumented.slice(0,stop)+ '\nglobalThis.audit={min,tail,der:der[1],pi:pi[1],grid,globalmin,snorm:sqrt(norm2),enorm:sqrt(enorm2),d1:derivCos(1),d3:derivCos(3),d4:derivCos(4),far:farDerivative(3)};';
let ctx={require,__dirname:path.dirname(srcpath),__checkSqrt:checkSqrt};vm.createContext(ctx);vm.runInContext(instrumented,ctx,{timeout:60000});
const a=ctx.audit;
const exactCoverage=sub(sub(fromFloat(a.min),fromFloat(a.tail)),div(mul(fromFloat(a.der),fromFloat(a.pi)),Q(BigInt(a.grid))));
const reported=fromFloat(a.globalmin),coverageSlack=sub(exactCoverage,reported);
const author=JSON.parse(fs.readFileSync(path.join(outdir,'replay_author','interval_screen_output_final_001.json'),'utf8'));
assert(a.globalmin===author.full_circle_modulus_lower,'instrumentation changed output');
const declared=Q(8014n,10000000n); // 0.0008014 exactly
const z=Q(351n,100n),piUpper=Q(22n,7n);
function pow(x,n){let r=Q(1n);for(let j=0;j<n;j++)r=mul(r,x);return r;}
function fact(n){let r=1n;for(let j=2;j<=n;j++)r*=BigInt(j);return Q(r);}
function leadReciprocal(n){return div(pow(z,n),fact(n-1));}
function qb(n){return mul(Q(4n,7n),leadReciprocal(n));}
function regularRatio(n){return div(mul(Q(BigInt(2*(n+7))),pow(z,2*n)),mul(fact(n),fact(n-1)));}
assert(cmp(qb(23),Q(2n,1000000000n))<0,'q23 coarse tail');
assert(cmp(qb(27),Q(8n,10000000000000n))<0,'q27 coarse tail');
assert(cmp(regularRatio(23),Q(1n,2n))<0,'Y lower tail at 23');
assert(cmp(regularRatio(27),Q(1n,100n))<0,'Y regular part at 27');
const finiteFactor=div(Q(1n),sub(Q(1n),div(mul(z,z),Q(26n))));
assert(cmp(finiteFactor,Q(1901n,1000n))<0,'finite negative-power geometric factor');
const sourceRatio=mul(Q(28n,27n),div(mul(z,z),Q(27n*23n)));
assert(cmp(sourceRatio,Q(1n,40n))<0,'source omitted-row ratio');
const sourceRows=div(mul(Q(4n*27n),mul(qb(27),qb(23))),Q(39n,40n));
const R27=div(mul(mul(Q(32n),piUpper),pow(leadReciprocal(27),2)),Q(27n));
const DR27=mul(mul(mul(Q(8n),piUpper),leadReciprocal(27)),qb(23));
const farNormRows=div(mul(Q(2n),mul(R27,R27)),Q(39n,40n));
const farDerivativeRows=div(mul(Q(2n),mul(R27,DR27)),Q(39n,40n));
const allowance=fromFloat(1e-10);
for(const [name,x] of [['source',sourceRows],['far norm square',farNormRows],['far derivative',farDerivativeRows]])assert(cmp(x,allowance)<0,name+' tail allowance');
const result={status:'REVIEWER_DIAGNOSTIC_NOT_A_REPAIRED_CERTIFICATE',author_program_sha256:crypto.createHash('sha256').update(original).digest('hex'),instrumentation:'Only exact rational checks inserted after sqrt endpoints; final output writer omitted; original arithmetic unchanged',sqrt_intervals_checked:sqrtChecks,all_sqrt_bounds_exactly_enclose:true,reported_floor:a.globalmin,exact_final_coverage_minus_reported:qs(coverageSlack),reported_floor_is_lower_than_exact_final_coverage:cmp(coverageSlack,Q(0n))>=0,coarse_claim_0_0008014_is_supported:cmp(exactCoverage,declared)>0,source_omitted_row_bound:qs(sourceRows),far_norm_omitted_row_bound:qs(farNormRows),far_derivative_omitted_row_bound:qs(farDerivativeRows),all_three_tail_bounds_below_author_allowance:true,q23_bound:qs(qb(23)),q27_bound:qs(qb(27)),Y_regular_ratio_at_23:qs(regularRatio(23)),Y_finite_factor_at_27:qs(finiteFactor),limitations:'Analytic derivation of formulas/tails is in TARGETED_REVIEW_002.md. Predicate counts are not independent reviews. No numerical endpoint or general normal-pair nonvanishing is certified.'};
fs.writeFileSync(path.join(outdir,'rounding_tail_postcheck_output_002.json'),JSON.stringify(result,null,2));console.log(JSON.stringify(result,null,2));
