'use strict';
// Tiny exact rational check of displayed coarse inequalities only.
// No Bessel evaluation, inverse solve, scan or floating-point arithmetic.
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;};
const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];};
const add=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const mul=(x,y)=>Q(x[0]*y[0],x[1]*y[1]);
const lt=(x,y)=>x[0]*y[1]<y[0]*x[1];
const str=x=>x[0].toString()+'/'+x[1].toString();
const coeff=[1n,15n,315n,6300n,99225n,893025n];
let s=Q(0),den=1n;for(const c of coeff){s=add(s,Q(c,den));den*=36n;}
const e5=Q(202n,945000n);
const neg=mul(mul(Q(-3,100),Q(81,1225)),Q(2,3));
const pos=mul(mul(Q(1,4000),Q(100,441)),Q(2,11));
const quadratic=add(neg,pos);
const out={scope:'rational inequalities only; not a core derivative certificate',S5_squared_at_6:str(s),S5_squared_less_than_4:lt(s,Q(4)),E5_upper:str(e5),E5_less_than_1_over_4000:lt(e5,Q(1,4000)),P2_quadratic_upper:str(quadratic),P2_upper_negative:lt(quadratic,Q(0))};
if(!out.S5_squared_less_than_4||!out.E5_less_than_1_over_4000||!out.P2_upper_negative)throw Error('inequality failed');
process.stdout.write(JSON.stringify(out,null,2)+'\n');
