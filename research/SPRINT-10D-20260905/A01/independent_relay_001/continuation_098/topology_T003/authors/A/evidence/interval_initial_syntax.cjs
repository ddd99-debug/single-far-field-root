// Exact outward-rounded fixed-point interval arithmetic. Units=10^(-DIGITS).
// Node BigInt operations are exact; every division below encloses its rational value.
const DIGITS=Number(process.env.AXIS_DIGITS||180), S=10n**BigInt(DIGITS);
const floor=(a,b)=>{if(b<0n){a=-a;b=-b;}let q=a/b;if(a<0n&&a%b)q--;return q;};
const ceil=(a,b)=>-floor(-a,b);
const I=n=>[BigInt(n)*S,BigInt(n)*S], Z=I(0),ONE=I(1);
const rat=(n,d=1)=>[floor(BigInt(n)*S,BigInt(d)),ceil(BigInt(n)*S,BigInt(d))];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>{const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [floor(p.reduce((a,b)=>a<b?a:b),S),ceil(p.reduce((a,b)=>a>b?a:b),S)];};
const inv=a=>{if(a[0]<=0n&&a[1]>=0n)throw Error('division interval contains0');return [floor(S*S,a[1]),ceil(S*S,a[0])];};
const div=(a,b)=>mul(a,inv(b));
const ni=(a,n)=>n>=0?[a[0]*BigInt(n),a[1]*BigInt(n)]:neg(ni(a,-n));
const di=(a,n)=>n>=0?[floor(a[0],BigInt(n)),ceil(a[1],BigInt(n))]:neg(di(a,-n));
const abs=a=>a[0]>=0n?a:a[1]<=0n?neg(a):[0n,-a[0]>a[1]?-a[0]:a[1]];
const upper=a=>abs(a)[1], widen=(a,r)=>[a[0]-r,a[1]+r];
const sq=a=>{const b=abs(a);return [floor(b[0]*b[0],S),ceil(b[1]*b[1],S)];};
const pow=(a,n)=>{let r=ONE;while(n){if(n%2)r=mul(r,a);a=mul(a,a);n=Math.floor(n/2);}return r;};
const cadd=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])],csub=(a,b)=>[sub(a[0],b[0]),sub(a[1],b[1])];
const cmul=(a,b)=>[sub(mul(a[0],b[0]),mul(a[1],b[1])),add(mul(a[0],b[1]),mul(a[1],b[0]))];
const cs=(a,b)=>[mul(a[0],b),mul(a[1],b)];
const cdiv=(a,b)=>{const d=add(sq(b[0]),sq(b[1]));return [div(add(mul(a[0],b[0]),mul(a[1],b[1])),d),div(sub(mul(a[1],b[0]),mul(a[0],b[1])),d)];};
const ci=(a,l)=>{switch((l%4+4)%4){case0:return a;case1:return [neg(a[1]),a[0]];case2:return [neg(a[0]),neg(a[1])];case3:return [a[1],neg(a[0])];}};
// Correct keyword spacing is deliberate in generated source below.
function expi(x){const x2=sq(x);let tc=ONE,ts=x,c=tc,s=ts;for(let m=1;m<10000;m++){
 tc=neg(di(mul(tc,x2),(2*m-1)*(2*m)));ts=neg(di(mul(ts,x2),(2*m)*(2*m+1)));c=add(c,tc);s=add(s,ts);
 // Once ratios <=1/2, the remainder is bounded by twice next absolute term.
 if(m>Number(upper(x)/S)+2&&upper(tc)+upper(ts)<100n){
  const nc=di(mul(abs(tc),x2),(2*m+1)*(2*m+2)),ns=di(mul(abs(ts),x2),(2*m+2)*(2*m+3));
  return [widen(c,2n*nc[1]),widen(s,2n*ns[1])];
 }
}throw Error('trig did not finish');}
function exp(x){if(x[0]<0n)throw Error('exp requires nonnegative');let v=ONE,sum=v;for(let n=1;n<10000;n++){v=di(mul(v,x),n);sum=add(sum,v);if(n>2*Number(upper(x)/S)+2&&upper(v)<100n){return widen(sum,2n*upper(di(mul(v,x),n+1)));}}throw Error('exp did not finish');}
function normJ(l,x){const x2=sq(x);let v=ONE,sum=v;for(let m=1;m<10000;m++){
 v=neg(di(mul(v,x2),2*m*(2*l+2*m+1)));sum=add(sum,v);
 if(upper(x2)<BigInt((m+1)*(2*l+2*m+3))*S&&upper(v)<100n){const next=di(mul(abs(v),x2),2*(m+1)*(2*l+2*m+3));return widen(sum,2n*next[1]);}
}throw Error('J did not finish');}
function normH(x,N){const e=expi(x),x2=sq(x);const h=[[e[1],neg(e[0])],cmul([neg(x),neg(ONE)],e)];for(let l=1;l<N;l++)h.push(csub(h[l],cs(h[l-1],di(x2,(2*l-1)*(2*l+1)))));return h;}
const sci=(n,d=22)=>{if(n===0n)return '0';const sg=n<0n?'-':'';let s=(n<0n?-n:n).toString();return sg+s[0]+'.'+s.slice(1,d)+'e'+(s.length-DIGITS-1);};
const show=a=>a.map(x=>sci(x));
module.exports={DIGITS,S,floor,ceil,I,Z,ONE,rat,add,neg,sub,mul,inv,div,ni,di,abs,upper,widen,sq,pow,cadd,csub,cmul,cs,cdiv,ci,expi,exp,normJ,normH,sci,show};
