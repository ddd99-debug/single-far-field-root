// R1 exact rational reconstruction; executed as Function(source)() in functions.exec V8.
const out = [];
const abs = a => a < 0n ? -a : a;
function gcd(a,b){ a=abs(a); b=abs(b); while(b){const c=a%b; a=b; b=c;} return a; }
function rat(a,b=1n){a=BigInt(a);b=BigInt(b); if(!b)throw Error("zero denominator"); const g=gcd(a,b); if(b<0n){a=-a;b=-b;} return [a/g,b/g];}
const plus=(x,y)=>rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const times=(x,y)=>rat(x[0]*y[0],x[1]*y[1]);
const qstr=x=>x[1]===1n?String(x[0]):String(x[0])+"/"+x[1];
function check(p,msg){if(!p)throw Error(msg);}
function add(a,b){const c=new Map(a);for(const[k,v]of b){const z=plus(c.get(k)||rat(0),v);if(z[0])c.set(k,z);else c.delete(k);}return c;}
function scale(a,q){return new Map([...a].map(([k,v])=>[k,times(v,q)]).filter(([,v])=>v[0]));}
function mul(a,b){let c=new Map();for(const[k,x]of a)for(const[h,y]of b){const [s,p]=k.split(",").map(Number),[t,q]=h.split(",").map(Number);c=add(c,new Map([[(s+t)+","+(p+q),times(x,y)]]));}return c;}
const mono=(s,p,n=1,d=1)=>new Map([[s+","+p,rat(n,d)]]);
const one=mono(0,0),zero=new Map(),s=mono(1,0),p=mono(0,1);
function power(a,n){let c=one;for(let i=0;i<n;i++)c=mul(c,a);return c;}
const pairadd=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])];
const pairscale=(a,q)=>[scale(a[0],q),scale(a[1],q)];
const timesR=a=>[scale(mul(p,a[1]),rat(-1)),add(a[0],mul(s,a[1]))];
const AA=[[one,zero],[one,zero]],BB=[[zero,zero],[zero,scale(one,rat(-1))]];
for(let l=1;l<6;l++){
  AA.push(pairadd(pairscale(AA[l],rat(2*l+1)),pairscale(timesR(timesR(AA[l-1])),rat(-1))));
  BB.push(pairadd(pairscale(BB[l],rat(2*l+1)),pairscale(timesR(timesR(BB[l-1])),rat(-1))));
}
const ss=add(add(mono(0,2,2,5),mono(0,1,7)),mono(0,0,15));
const expected=[{},{"0":"1"},{"0":"9","1":"3"},{},
 {"0":"-4725","1":"-3150","2":"-600","3":"-32"},
 {"0":"-382725","1":"-255150","2":"-48195","3":"-2457","4":"-9/5"},
 {"0":"-39293100","1":"-23856525","2":"-3206385","3":"163863","4":"189126/5","5":"5901/5"}];
for(let l=0;l<=6;l++){
  const raw=add(mul(AA[l][1],BB[l][0]),scale(mul(BB[l][1],AA[l][0]),rat(-1)));
  let reduced=zero;
  for(const[k,v]of raw){const[ns,np]=k.split(",").map(Number);check(ns%2===0,"odd s power");reduced=add(reduced,scale(mul(power(ss,ns/2),mono(0,np)),v));}
  const got={};
  for(const[k,v]of reduced){const[ns,np]=k.split(",").map(Number);check(ns===0,"unreduced s");got[np]=qstr(v);}
  check(JSON.stringify(got)===JSON.stringify(expected[l]),"Q mismatch "+l+" "+JSON.stringify(got));
  out.push("Q_"+l+" coefficients by p-power: "+JSON.stringify(got));
}
let pl=rat(0);
for(let j=0;j<8;j++)pl=plus(pl,rat(j%2?-1:1,2*j+1));
pl=times(pl,rat(4));check(pl[0]>3n*pl[1],"pi lower");out.push("pi > "+qstr(pl)+" > 3");
const upper=times(rat(22,7),rat(22,7));check(upper[0]<10n*upper[1],"pi upper square");
check(qstr(plus(upper,rat(5)))===qstr(times(rat(27,7),rat(27,7))),"b endpoint");
out.push("b<7 follows exactly from pi<22/7, T<5, and (22/7)^2+5=(27/7)^2.");
const pos=plus(plus(times(rat(163863),rat(5)),times(rat(189126,5),rat(25))),times(rat(5901,5),rat(125)));
check(qstr(pos)==="1912470"&&pos[0]<3206385n*pos[1],"Q6 positive bound");out.push("Q6 positive part / p^2 <= "+qstr(pos)+" < 3206385.");
const eb=times(times(times(rat(5,36),rat(5,36)),rat(5,36)),rat(279*6,65));check(qstr(eb)==="775/11232","E3 bound");out.push("|E3|/(a/b) < "+qstr(eb)+" < 1.");
const poly=[0,0,0,0,1,-4,6,-4,1].map(x=>rat(x)),quot=Array.from({length:7},()=>rat(0));
for(let deg=8;deg>=2;deg--){const c=poly[deg];quot[deg-2]=c;poly[deg]=rat(0);poly[deg-2]=plus(poly[deg-2],times(rat(-1),c));}
check(qstr(poly[0])==="-4"&&qstr(poly[1])==="0"&&poly.slice(2).every(x=>!x[0]),"division remainder");
let qi=rat(0);for(let i=0;i<quot.length;i++)qi=plus(qi,times(quot[i],rat(1,i+1)));
check(qstr(qi)==="22/7","integral");
out.push("Integral x^4(1-x)^4/(1+x^2) = 22/7 - pi: polynomial integral 22/7, remainder -4/(1+x^2).");
out.push("ALL EXACT CHECKS PASSED. BigInt rational arithmetic only; no floating-point scattering, scans, or model/service calls.");
return out.join("\n")+"\n";
