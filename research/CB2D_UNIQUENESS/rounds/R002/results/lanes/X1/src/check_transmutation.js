// Exact rational Taylor calculation at a=k=1. Run body as a JavaScript function.
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g];};
const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]);
const neg=a=>[-a[0],a[1]];
const div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]);
const pow=(a,n)=>{let r=Q(1);for(let j=0;j<n;j++)r=mul(r,a);return r;};
const fac=n=>{let r=1n;for(let j=2;j<=n;j++)r*=BigInt(j);return r;};
const binom=(n,j)=>Q(fac(n),fac(j)*fac(n-j));
const show=a=>a[1]===1n?String(a[0]):String(a[0])+"/"+String(a[1]);
const N=10;
const padd=(p,key,q)=>{p.set(key,add(p.get(key)||Q(0),q));};
function transform(terms){
 const p=new Map();
 for(const [m,coef] of terms)for(let n=0;m+2*n<=N;n++){
  const c=mul(Q(coef),mul(pow(Q(-1,4),n),Q(fac(m),fac(n)*fac(m+n))));
  for(let j=0;j<=n;j++)for(let l=0;l<=m+n;l++){
   const ip=(l-j)%4, imaginary=ip===1||ip===-3?1:ip===3||ip===-1?-1:0;
   if(imaginary)padd(p,(m+2*n-j-l)+","+(j+l),mul(c,mul(Q(imaginary),mul(binom(n,j),binom(m+n,l)))));
  }
 }return p;
}
function multiply(a,b){const out=Array.from({length:N+1},()=>Q(0));for(let i=0;i<=N;i++)for(let j=0;i+j<=N;j++)out[i+j]=add(out[i+j],mul(a[i]||Q(0),b[j]||Q(0)));return out;}
function substitute(p,curve){
 const powers=[Array.from({length:N+1},(_,i)=>Q(i===0?1:0))];for(let i=1;i<=N;i++)powers[i]=multiply(powers[i-1],curve);
 const out=Array.from({length:N+1},()=>Q(0));
 for(const [key,c] of p){const [x,y]=key.split(",").map(Number);for(let j=0;j+y<=N;j++)out[j+y]=add(out[j+y],mul(c,powers[x][j]));}
 return out;
}
const u=transform([[2,1],[3,1]]),v=transform([[4,1],[5,2],[6,1]]);
const curve=Array.from({length:N+1},()=>Q(0));
for(let n=2;n<=7;n++)curve[n]=neg(div(substitute(u,curve)[n+1],Q(2)));
const vv=substitute(v,curve),uu=substitute(u,curve);
return {parameters:"a=k=1, exact rational arithmetic",curve:curve.slice(2,8).map((q,j)=>({power:j+2,coefficient:show(q)})),u_on_curve:uu.slice(0,9).map(show),v_on_curve:vv.slice(0,9).map(show),coefficient_y7:show(vv[7])};
