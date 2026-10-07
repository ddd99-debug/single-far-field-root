// Exact rational interval certificate, v2. Preserves v1 and uses ODE variation bounds.
import fs from 'node:fs';
import path from 'node:path';
const base=path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/,'$1'));
const DIG=100,S=10n**BigInt(DIG),L=39;
function floor(a,b){if(b<0n){a=-a;b=-b;}let q=a/b;return a<0n&&a%b!==0n?q-1n:q;}
function ceil(a,b){return -floor(-a,b);}
const I=(a,b=a)=>[a,b],integer=n=>I(BigInt(n)*S);
const neg=a=>[-a[1],-a[0]],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>add(a,neg(b));
function mul(a,b){const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return[floor(p.reduce((x,y)=>x<y?x:y),S),ceil(p.reduce((x,y)=>x>y?x:y),S)];}
function div(a,b){if(b[0]<=0n&&b[1]>=0n)throw Error('interval division contains zero');const f=[floor(a[0]*S,b[0]),floor(a[0]*S,b[1]),floor(a[1]*S,b[0]),floor(a[1]*S,b[1])];const c=[ceil(a[0]*S,b[0]),ceil(a[0]*S,b[1]),ceil(a[1]*S,b[0]),ceil(a[1]*S,b[1])];return[f.reduce((x,y)=>x<y?x:y),c.reduce((x,y)=>x>y?x:y)];}
function square(a){if(a[0]>=0n)return[floor(a[0]*a[0],S),ceil(a[1]*a[1],S)];if(a[1]<=0n)return square(neg(a));return[0n,ceil((a[0]*a[0]>a[1]*a[1]?a[0]*a[0]:a[1]*a[1]),S)];}
function absup(a){return (-a[0]>a[1]?-a[0]:a[1]);}
let factorial=1n;for(let n=2n;n<=362n;n++)factorial*=n;
const tail=ceil(40n**362n*S,factorial);
function sincos(x){
 if(x[0]<0n||x[1]>40n*S)throw Error('trig domain');
 const m=(x[0]+x[1])/2n,h=(x[1]-x[0]+1n)/2n;const X=I(m),XX=square(X);
 let st=X,ct=integer(1),ss=st,cc=ct;
 for(let n=1;n<=180;n++){st=neg(div(mul(st,XX),integer((2*n)*(2*n+1))));ct=neg(div(mul(ct,XX),integer((2*n-1)*(2*n))));ss=add(ss,st);cc=add(cc,ct);}
 return{sin:[ss[0]-tail-h,ss[1]+tail+h],cos:[cc[0]-tail-h,cc[1]+tail+h]};
}
function bessel(t){const {sin,cos}=sincos(t);const j=[div(sin,t)],y=[neg(div(cos,t))];j.push(sub(div(j[0],t),div(cos,t)));y.push(sub(div(y[0],t),div(sin,t)));for(let l=1;l<L;l++){const p=div(integer(2*l+1),t);j.push(sub(mul(p,j[l]),j[l-1]));y.push(sub(mul(p,y[l]),y[l-1]));}return{j,y};}
const B=bessel(integer(40)),coef=[];let c=integer(1),apos=integer(0),aneg=integer(0);
for(let l=0;l<=38;l+=2){if(l)c=div(mul(c,integer(l-1)),integer(l));const a=div(mul(mul(integer(2*l+1),c),B.j[l]),add(square(B.j[l]),square(B.y[l])));coef.push({l,a});if(a[0]>0n)apos=add(apos,a);else if(a[1]<0n)aneg=add(aneg,a);else throw Error('undecided coefficient sign');}
function atpoint(t){const T=bessel(t),modes=[];let V=integer(0);
 for(const {l,a}of coef){const w=sub(mul(T.j[l],B.y[l]),mul(B.j[l],T.y[l]));
 const cross=sub(mul(T.j[l+1],B.y[l]),mul(B.j[l],T.y[l+1]));
 const v=mul(t,w),vp=sub(mul(integer(l+1),w),mul(t,cross));
 V=add(V,mul(a,v));modes.push({l,a,w,v,vp,jKw:mul(B.j[l],w)});}
 return{V,modes};}
const small=atpoint(integer(2));if(small.modes.some(m=>m.jKw[0]<=0n))throw Error('small endpoint positivity failed');
const nearOuter=sub(add(apos,aneg),div(apos,integer(600)));if(nearOuter[0]<=0n)throw Error('outer endpoint positivity failed');
function enclose(a,b){const mid=(a+b)/2n,h=(b-a+1n)/2n;
 const C=I(add(integer(1),div(integer(39),I(a)))[1]); // exact rational upper C>=1+39/a
 const x=mul(C,I(h));if(x[1]>=S/2n)return null;
 const growth=div(x,sub(integer(1),x));const P=atpoint(I(mid));let err=0n;
 for(const m of P.modes){const scaleDerivative=div(m.vp,C),M=I(absup(m.v)>absup(scaleDerivative)?absup(m.v):absup(scaleDerivative));
 err+=mul(mul(I(absup(m.a)),M),growth)[1];}
 return {mid,halfwidth:h,C:C[0],x_upper:x[1],mid_V:P.V,error:err,lower:P.V[0]-err,upper:P.V[1]+err};}
const start=2n*S,end=399n*S/10n,stack=[{a:start,b:end,depth:0}],accepted=[];let cells=0,maxDepth=0,minRatio=null;
const failures=[];const began=new Date().toISOString();
while(stack.length){const cell=stack.pop();cells++;if(cells>25000){failures.push({reason:'cell budget',remaining:stack.length+1});break;}const v=enclose(cell.a,cell.b);
 if(v&&v.lower>0n){accepted.push({...cell,...v});maxDepth=Math.max(maxDepth,cell.depth);const denom=ceil(cell.b*(40n*S-cell.a),S);const ratio=floor(v.lower*S,denom);if(minRatio===null||ratio<minRatio)minRatio=ratio;}
 else if(cell.depth>=20){failures.push({...cell,reason:'max depth',enclosure:v});break;}else{const m=(cell.a+cell.b)/2n;stack.push({a:m,b:cell.b,depth:cell.depth+1},{a:cell.a,b:m,depth:cell.depth+1});}
 if(cells%1000===0)console.log(JSON.stringify({cells,accepted:accepted.length,stack:stack.length,maxDepth}));}
const result={method:'outward-rounded BigInt intervals with radial ODE variation bounds',scale_digits:DIG,K:40,L_finite:38,began,ended:new Date().toISOString(),cells,accepted_count:accepted.length,maxDepth,small_endpoint_modes:small.modes.map(m=>({l:m.l,jKw:m.jKw})),outer_endpoint:{apos,aneg,lower_test:nearOuter},min_normalized_lower:minRatio,failures,complete:failures.length===0&&stack.length===0,coefficients:coef,accepted};
fs.writeFileSync(path.join(base,'equator-certificate-v2.json'),JSON.stringify(result,(_k,v)=>typeof v==='bigint'?v.toString():v,2)+'\n');
console.log(JSON.stringify({...result,accepted:undefined,coefficients:undefined,small_endpoint_modes:undefined},(_k,v)=>typeof v==='bigint'?v.toString():v,2));
if(!result.complete)process.exitCode=2;
