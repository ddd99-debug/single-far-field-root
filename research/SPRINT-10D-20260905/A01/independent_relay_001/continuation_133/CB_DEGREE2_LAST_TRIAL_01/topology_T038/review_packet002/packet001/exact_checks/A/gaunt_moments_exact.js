// Exact rational polynomial algebra for Gaunt spectral moments, no PDE truncation.
// c=L/2, q=j(j+1)/2, x=mu-1.  c*x^r=r^2*x^(r-1)+r(r+1)/2*x^r.
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a||1n}
function rat(n,d=1n){n=BigInt(n);d=BigInt(d);let g=gcd(n,d);if(d<0n)g=-g;return [n/g,d/g]}
const zero=()=>rat(0), one=()=>rat(1);
const add=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const neg=a=>[-a[0],a[1]], sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]);
function ps(a,b){let r=Array.from({length:Math.max(a.length,b.length)},zero);return r.map((_,i)=>add(a[i]||zero(),b[i]||zero()))}
function pm(a,b){let r=Array.from({length:a.length+b.length-1},zero);a.forEach((x,i)=>b.forEach((y,j)=>r[i+j]=add(r[i+j],mul(x,y))));return r}
const scale=(a,s)=>a.map(v=>mul(v,s));
const show=p=>p.map((v,i)=>v[0]?String(v[0])+(v[1]===1n?"":"/"+v[1])+(i?"*q^"+i:""):null).filter(Boolean).join(" + ")||"0";
let J=[[one()]];for(let r=1;r<=8;r++)J.push(scale(pm(J[r-1],[rat(-r*(r-1)/2),one()]),rat(1,r*r)));
// Taylor coefficient = product(q-m(m+1)/2)/(r!)^2, not derivative /r! omitted.
for(const [ell,L] of [[1,[rat(1),rat(1)]],[2,[rat(1),rat(3),rat(3,2)]]]){
 let P=Array.from({length:9},()=>[zero()]);
 for(let r=0;r<9;r++)for(let s=0;s<L.length&&s<=r;s++)P[r]=ps(P[r],scale(J[r-s],L[s]));
 let V=P;let row=[];
 for(let n=1;n<=6;n++){
   V=V.map((v,r)=>ps(ps(scale(v,rat(r*(r+1)/2)),scale(pm(v,[zero(),one()]),rat(-1))),r+1<V.length?scale(V[r+1],rat((r+1)**2)):[zero()]));
   row.push("M_"+n+" = "+show(V[0]));
 }
 output.push("ell="+ell+"\n"+row.join("\n"));
}
