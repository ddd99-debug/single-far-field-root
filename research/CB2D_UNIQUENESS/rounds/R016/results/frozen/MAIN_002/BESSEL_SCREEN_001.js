// Exact rational alternating-series brackets, not a numerical PDE certificate.
// J_1(x)=sum_{j>=0}(-1)^j (x/2)^(2j+1)/(j!(j+1)!).
function gcd(a,b){a=a<0n?-a:a;while(b){[a,b]=[b,a%b];}return a;}
function rat(n,d=1n){if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return {n:n/g,d:d/g};}
function add(a,b){return rat(a.n*b.d+b.n*a.d,a.d*b.d);}
function mul(a,b){return rat(a.n*b.n,a.d*b.d);}
function sum(x,N){let t=rat(BigInt(x),2n),s=t;
  for(let j=0;j<N;j++){t=mul(t,rat(-BigInt(x*x),4n*BigInt(j+1)*BigInt(j+2)));s=add(s,t);}return s;}
const data=[3,4,7,8].map(x=>{const lo=sum(x,21),hi=sum(x,20);
 return {x,lower:{n:String(lo.n),d:String(lo.d)},upper:{n:String(hi.n),d:String(hi.d)},
 sign:lo.n>0n?"POSITIVE":hi.n<0n?"NEGATIVE":"UNDETERMINED",
 omitted_terms_decrease:64<4*22*23};});
if(data.map(x=>x.sign).join(',')!=="POSITIVE,NEGATIVE,NEGATIVE,POSITIVE")throw Error('screen failed');
console.log(JSON.stringify({scope:'Exact J1 integer signs only; zero count and full spectrum proved in PERSONAL_DERIVATION_001.md',data},null,2));
