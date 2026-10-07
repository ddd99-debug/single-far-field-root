// Exact integer interval arithmetic. No floating arithmetic in proof decisions.
import fs from 'node:fs';
import path from 'node:path';
const base=path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/,'$1'));
const DIG=100,S=10n**BigInt(DIG),L=38;
function floor(a,b){if(b<0n){a=-a;b=-b;}let q=a/b;return a<0n&&a%b!==0n?q-1n:q;}
function ceil(a,b){return -floor(-a,b);}
const I=(a,b=a)=>[a,b],integer=n=>I(BigInt(n)*S);
const neg=a=>[-a[1],-a[0]],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>add(a,neg(b));
function mul(a,b){const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return[floor(p.reduce((x,y)=>x<y?x:y),S),ceil(p.reduce((x,y)=>x>y?x:y),S)];}
function div(a,b){if(b[0]<=0n&&b[1]>=0n)throw Error('interval division contains zero');const f=[floor(a[0]*S,b[0]),floor(a[0]*S,b[1]),floor(a[1]*S,b[0]),floor(a[1]*S,b[1])];const c=[ceil(a[0]*S,b[0]),ceil(a[0]*S,b[1]),ceil(a[1]*S,b[0]),ceil(a[1]*S,b[1])];return[f.reduce((x,y)=>x<y?x:y),c.reduce((x,y)=>x>y?x:y)];}
function square(a){if(a[0]>=0n)return[floor(a[0]*a[0],S),ceil(a[1]*a[1],S)];if(a[1]<=0n)return square(neg(a));return[0n,ceil((a[0]*a[0]>a[1]*a[1]?a[0]*a[0]:a[1]*a[1]),S)];}
function sincos(x){
 // Evaluate at exact fixed-point midpoint, then widen by radius using |sin'|,|cos'|<=1.
 const m=(x[0]+x[1])/2n,h=(x[1]-x[0]+1n)/2n;const X=I(m),XX=square(X);
 let st=X,ct=integer(1),ss=st,cc=ct;
 for(let n=1;n<=180;n++){st=neg(div(mul(st,XX),integer((2*n)*(2*n+1))));ct=neg(div(mul(ct,XX),integer((2*n-1)*(2*n))));ss=add(ss,st);cc=add(cc,ct);}
 // For |m|<=40, omitted Taylor remainder after degree361/360 is <=40^362/362!.
 // This bound is computed exactly, independently of term rounding.
 let factorial=1n;for(let n=2n;n<=362n;n++)factorial*=n;
 const tail=ceil(40n**362n*S,factorial);
 return{sin:[ss[0]-tail-h,ss[1]+tail+h],cos:[cc[0]-tail-h,cc[1]+tail+h]};
}
function bessel(t){const {sin,cos}=sincos(t);const j=[div(sin,t)],y=[neg(div(cos,t))];j.push(sub(div(j[0],t),div(cos,t)));y.push(sub(div(y[0],t),div(sin,t)));for(let l=1;l<L;l++){const p=div(integer(2*l+1),t);j.push(sub(mul(p,j[l]),j[l-1]));y.push(sub(mul(p,y[l]),y[l-1]));}return{j,y};}
const B=bessel(integer(40)),coef=[],records=[];let c=integer(1),apos=integer(0),aneg=integer(0);
for(let l=0;l<=L;l+=2){if(l)c=div(mul(c,integer(l-1)),integer(l));const a=div(mul(mul(integer(2*l+1),c),B.j[l]),add(square(B.j[l]),square(B.y[l])));coef.push({l,a});if(a[0]>0n)apos=add(apos,a);else if(a[1]<0n)aneg=add(aneg,a);else throw Error('undecided coefficient sign');}
function evalsum(t,endpoint=false){const T=bessel(t);let sum=integer(0);const modes=[];for(const {l,a}of coef){const w=sub(mul(T.j[l],B.y[l]),mul(B.j[l],T.y[l]));sum=add(sum,mul(a,w));if(endpoint)modes.push({l,jKw:mul(B.j[l],w)});}return{sum,modes};}
const small=evalsum(integer(2),true);if(small.modes.some(m=>m.jKw[0]<=0n))throw Error('small endpoint positivity failed');
// delta<=1/10: sinc(delta)>=1-delta^2/6 >=599/600.
const nearOuter=sub(add(apos,aneg),div(apos,integer(600)));if(nearOuter[0]<=0n)throw Error('outer endpoint positivity failed');
// Exact dyadic adaptive subdivision of [2,399/10].
const start=2n*S,end=399n*S/10n,stack=[{a:start,b:end,depth:0}],accepted=[];let cells=0,maxDepth=0,minRatio=null;
const failures=[];const began=new Date().toISOString();
while(stack.length){const c=stack.pop();cells++;if(cells>250000){failures.push({reason:'cell budget',remaining:stack.length+1});break;}const v=evalsum(I(c.a,c.b)).sum;if(v[0]>0n){accepted.push({a:c.a,b:c.b,lower:v[0],upper:v[1],depth:c.depth});maxDepth=Math.max(maxDepth,c.depth);const ratio=floor(v[0]*S,40n*S-c.a);if(minRatio===null||ratio<minRatio)minRatio=ratio;}
 else if(c.depth>=25){failures.push({...c,reason:'max depth',sum:v});break;}else{const m=(c.a+c.b)/2n;stack.push({a:m,b:c.b,depth:c.depth+1},{a:c.a,b:m,depth:c.depth+1});}
 if(cells%10000===0)console.log(JSON.stringify({cells,accepted:accepted.length,stack:stack.length,maxDepth}));}
const result={method:'outward-rounded BigInt intervals at decimal scale 10^100',K:40,L:38,began,ended:new Date().toISOString(),cells,accepted_count:accepted.length,maxDepth,small_endpoint_modes:small.modes,outer_endpoint:{apos,aneg,lower_test:nearOuter},min_normalized_lower:minRatio,failures,complete:failures.length===0&&stack.length===0,accepted};
fs.writeFileSync(path.join(base,'equator-certificate.json'),JSON.stringify(result,(_k,v)=>typeof v==='bigint'?v.toString():v,2)+'\n');
const summary={...result,accepted:undefined,small_endpoint_modes:undefined};console.log(JSON.stringify(summary,(_k,v)=>typeof v==='bigint'?v.toString():v,2));
if(!result.complete)process.exitCode=2;
