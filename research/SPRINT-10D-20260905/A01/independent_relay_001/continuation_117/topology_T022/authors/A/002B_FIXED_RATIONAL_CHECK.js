const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
const F=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);const g=gcd(a,b);return [a/g,b/g];};
const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]);
const div=(a,b)=>F(a[0]*b[1],a[1]*b[0]);
const pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n));
const lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
const gt=(a,b)=>lt(b,a);
const data=a=>({numerator:String(a[0]),denominator:String(a[1]),integer_floor:String(a[0]/a[1])});
const ck={};
ck.bessel_lower=gt(sub(F(1),F(49,134)),F(3,5));
ck.two_degree_ratio=lt(F(49,65*67),F(1,88));
ck.three_terms=lt([1,2,3].reduce((s,k)=>add(s,pow(F(1,88),k)),F(0)),F(1,87));
ck.S_lower=gt(sub(F(3,5),F(16,5*87)),F(1,2));
ck.inner_source_error=lt(mul(F(12),pow(F(1,8),65)),F(1,10n**40n));
ck.phase_pair=gt(F(1,200),pow(F(7,100),2));
const alpha=div(mul(F(21,100),F(343,65*67*69)),mul(F(8),F(5,16)));
const K=mul(F(1,10n**40n),add(alpha,mul(F(1,5),add(F(1),F(16,5*87)))));
ck.row_error=lt(add(alpha,K),F(1,1000));
ck.retained_load=gt(sub(F(7,200),F(1,1000)),F(3,100));
const er=mul(F(21,800),pow(F(105,1000),3));
const den=add(add(F(1),er),mul(F(1,10n**18n),add(F(1),er)));
ck.denominator=lt(den,F(101,100));
ck.load_divisor=gt(div(F(3,100),mul(F(1,10),F(101,100))),F(1,4));
const rows={};
for(const n of [32,33]){let df=1n;for(let j=1;j<2*n;j+=2)df*=BigInt(j);
const b=div(mul(mul(F(125,6552),pow(F(69,10),n)),pow(F(1000,101),n+1)),F(df));
rows[n]=data(b);ck["row_"+n]=gt(b,F(10n**12n));}
const result={kind:"exact_fixed_rational_arithmetic_only",checks:ck,alpha_relative:data(alpha),inner_response_error:data(K),denominator_ratio_bound:data(den),lower_bounds:rows,all_checks:Object.values(ck).every(Boolean),service_acceptance:false};

// Reproduce in a standard JS runtime: console.log(JSON.stringify(result,null,2));

