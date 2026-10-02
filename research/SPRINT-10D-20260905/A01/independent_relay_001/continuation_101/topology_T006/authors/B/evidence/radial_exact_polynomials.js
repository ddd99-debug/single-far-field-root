// Exact BigInt rational polynomial arithmetic only. No scattering evaluations.
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a}
function q(n,d=1n){if(d<0n){n=-n;d=-d}let g=gcd(n,d);return [n/g,d/g]}
const plus=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const times=(a,b)=>q(a[0]*b[0],a[1]*b[1]);
const trim=a=>{while(a.length>1&&a.at(-1)[0]===0n)a.pop();return a};
function add(a,b){return trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>plus(a[i]||q(0n),b[i]||q(0n))))}
const scale=(a,s)=>trim(a.map(x=>times(x,s)));
function mul(a,b){let c=Array.from({length:a.length+b.length-1},()=>q(0n));for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=plus(c[i+j],times(a[i],b[j]));return trim(c)}
function pow(a,n){let c=[q(1n)];for(let i=0;i<n;i++)c=mul(c,a);return c}
function shift(a,n){return [...Array.from({length:n},()=>q(0n)),...a]}
function choose(n,k){let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n-i+1)/BigInt(i);return x}
const squareSum=[q(15n),q(7n),q(2n,5n)]; // (a+b)^2 after exact seed relation
function hEven(n){if(n%2)throw Error("odd index");let out=[q(0n)];for(let j=0;j<=n/2;j++){out=add(out,scale(shift(pow(squareSum,n/2-j),j),q((j%2?-1n:1n)*choose(n-j,j))))}return out}
const J=[[q(1n)],[q(1n)]],K=[[q(0n)],[q(0n),q(-1n)]];
for(let l=1;l<6;l++){J.push(add(scale(J[l],q(BigInt(2*l+1))),scale(shift(J[l-1],2),q(-1n))));K.push(add(scale(K[l],q(BigInt(2*l+1))),scale(shift(K[l-1],2),q(-1n))))}
let results=[];
for(let l=1;l<=6;l++){
 let out=[q(0n)];
 // coefficient of a^r b^s for r>s in J(b)K(a)-K(b)J(a).
 for(let r=1;r<=l;r++)for(let s=0;s<r;s++){
  let c=plus(times(K[l][r]||q(0n),J[l][s]||q(0n)),scale([times(J[l][r]||q(0n),K[l][s]||q(0n))],q(-1n))[0]);
  if(c[0]!==0n){if((r-s)%2!==1)throw Error("parity");out=add(out,scale(shift(hEven(r-s-1),s),q(-c[0],c[1])))}
 }
 results.push({l,coefficients_ascending_T:out.map(x=>x[1]===1n?String(x[0]):String(x[0])+"/"+String(x[1]))});
}
return results;
