// Tiny exact rational diagnostics for C111 author B. No inverse solve or scan.
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){const t=a%b;a=b;b=t;}return a;}
function q(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];}
const add=(x,y)=>q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const neg=x=>[-x[0],x[1]];
const sub=(x,y)=>add(x,neg(y));
const mul=(x,y)=>q(x[0]*y[0],x[1]*y[1]);
const div=(x,y)=>q(x[0]*y[1],x[1]*y[0]);
const pow=(x,n)=>q(x[0]**BigInt(n),x[1]**BigInt(n));
const lt=(x,y)=>x[0]*y[1]<y[0]*x[1];
const str=x=>x[0]+"/"+x[1];
const aL=q(7,10), aU=q(71,100), v=q(1,10), uL=q(2,25),uU=q(9,100);
const den=a=>add(add(pow(a,6),mul(q(6),pow(a,4))),add(mul(q(45),pow(a,2)),q(225)));
const dL=den(aL),dU=den(aU);
const rRL=div(mul(mul(q(7),pow(aL,4)),sub(q(15),pow(aU,2))),dU);
const rRU=div(mul(mul(q(7),pow(aU,4)),sub(q(15),pow(aL,2))),dL);
const negRIL=div(mul(mul(q(21),pow(aL,3)),sub(q(5),mul(q(2),pow(aU,2)))),dU);
const negRIU=div(mul(mul(q(21),pow(aU,3)),sub(q(5),mul(q(2),pow(aL,2)))),dL);
const pL=sub(uL,rRU),pU=sub(uU,rRL),qL=add(v,negRIL),qU=add(v,negRIU);
const mplus=l=>q(5n*BigInt(l+1)*BigInt(l+2)*BigInt(l+3),2n*BigInt(2*l+1)*BigInt(2*l+3)*BigInt(2*l+5));
const adj1=mul(mplus(1),mplus(4)),adj2=mul(mplus(2),mplus(5));
const parityUpper=mul(q(1,100),sub(div(pow(q(21,100),2),q(8)),q(8)));
return {
method:"BigInt rational; coarse strict C095 a bounds only; no parameter subdivisions",
bounds:{Re_kappa_ratio:[str(rRL),str(rRU)],minus_Im_kappa_ratio:[str(negRIL),str(negRIU)],P:[str(pL),str(pU)],Q:[str(qL),str(qU)]},
exact_checks:{Re_ratio_gt_u_max:lt(uU,rRL),P_negative:lt(pU,q(0)),Q_gt_v:lt(v,qL),P_gt_minus_3_over_100:lt(q(-3,100),pL),Q_gt_1_over_5:lt(q(1,5),qL)},
adjoint_top_coefficients:{P1:str(adj1),P2:str(adj2)},
A30_strict_upper_bound:str(parityUpper),
limitations:["No compatible phase or seed root located.","No h, k, full adjoint, beta*, C_v e or determinant derivative evaluated.","These are structural diagnostics, not M1 or physical trial solutions."]
};
