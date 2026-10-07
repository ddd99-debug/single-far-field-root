// Exact finite Taylor compatibility, BigInt rational arithmetic only.
// No floating point scattering, spectral scan, mode truncation, or optimizer.
// K=(c*L)^2 is an unevaluated polynomial variable. Output is diagnostic.
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a;};
const R=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw Error('zero denominator');if(d<0n){n=-n;d=-d}let g=gcd(n,d);return [n/g,d/g]};
const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]);
const neg=a=>[-a[0],a[1]];
const inv=a=>R(a[1],a[0]);
const z=()=>R(0),one=()=>R(1),fmt=a=>a[1]===1n?String(a[0]):`${a[0]}/${a[1]}`;
const trim=p=>{while(p.length>1&&!p.at(-1)[0])p.pop();return p};
const padd=(a,b)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>add(a[i]||z(),b[i]||z())));
const pscale=(p,s)=>trim(p.map(a=>mul(a,s)));
const pk=p=>[z(),...p];
const pzero=p=>p.every(a=>!a[0]);
const pformat=p=>p.map((a,i)=>a[0]?`${fmt(a)}${i?'*K'+(i>1?'^'+i:''):''}`:'').filter(Boolean).join(' + ')||'0';
const binom=(n,b)=>{let v=1n;for(let j=1;j<=b;j++)v=v*BigInt(n+1-j)/BigInt(j);return v};
function reduce(matrix,rhs){
  matrix=matrix.map(row=>row.map(r=>[...r]));rhs=rhs.map(p=>p.map(r=>[...r]));
  let row=0,pivots=[];
  for(let col=0;col<matrix[0].length;col++){
    let at=matrix.findIndex((v,j)=>j>=row&&v[col][0]);if(at<0)continue;
    [matrix[row],matrix[at]]=[matrix[at],matrix[row]];[rhs[row],rhs[at]]=[rhs[at],rhs[row]];
    let factor=inv(matrix[row][col]);matrix[row]=matrix[row].map(a=>mul(a,factor));rhs[row]=pscale(rhs[row],factor);
    for(let j=0;j<matrix.length;j++)if(j!==row&&matrix[j][col][0]){
      let f=neg(matrix[j][col]);matrix[j]=matrix[j].map((a,k)=>add(a,mul(f,matrix[row][k])));rhs[j]=padd(rhs[j],pscale(rhs[row],f));
    }
    pivots.push([row,col]);row++;
  }
  let obstructions=[];for(let j=row;j<matrix.length;j++)if(!pzero(rhs[j]))obstructions.push(rhs[j]);
  let sol=Array.from({length:matrix[0].length},()=>[z()]);for(let [j,col]of pivots)sol[col]=rhs[j];
  return {sol,obstructions,free:matrix[0].length-pivots.length};
}
function run(m,odd=true,steps=4){
  let parity=odd?1:0,P=new Map(),lead=new Map();
  for(let b=parity;b<=m;b+=2)lead.set(b,[R(binom(m,b)*(Math.floor(b/2)%2?-1n:1n))]);
  P.set(m,lead);console.log(`LEADING m=${m} parity=${odd?'odd':'even'} K symbolic`);
  console.log('P_m',JSON.stringify([...lead].map(([b,p])=>[b,pformat(p)])));
  for(let n=m+1;n<=m+steps;n++){
    let exps=[];for(let b=parity;b<=n;b+=2)exps.push(b);
    let target=[];for(let b=parity;b<=n-2;b+=2)target.push(b);
    let right=new Map(target.map(b=>[b,[z()]]));
    const accum=(b,p)=>{if(!pzero(p))right.set(b,padd(right.get(b)||[z()],p));};
    for(let [b,p]of P.get(n-1)||[]){let a=n-1-b;accum(b,pscale(p,R(-2*a*a)))}
    for(let [b,p]of P.get(n-2)||[]){let a=n-2-b;accum(b,padd(pscale(p,R(-(a-b)*(n-1))),pscale(pk(p),R(-1))))}
    for(let [b,p]of P.get(n-3)||[])accum(b,pscale(pk(p),R(-2)));
    for(let [b,p]of P.get(n-4)||[])accum(b,pscale(pk(p),R(-1)));
    let mat=target.map(j=>exps.map(b=>{let a=n-b;return R((b===j?a*(a-1):0)+(b-2===j?b*(b-1):0))}));
    let rhs=target.map(b=>right.get(b));mat.push(exps.map(one));rhs.push([z()]);
    let result=reduce(mat,rhs);
    console.log(`degree ${n}, necessary obstructions: ${result.obstructions.map(pformat).join('; ')||'none'}`);
    if(result.obstructions.length){console.log('STOP: finite-order diagnostic, no extrapolation to all m.');return;}
    P.set(n,new Map(exps.map((b,j)=>[b,result.sol[j]])));
    console.log(`P_${n}:`,JSON.stringify(exps.map((b,j)=>[b,pformat(result.sol[j])])),`new free coefficients ${result.free}; chosen zero after recording compatibility only`);
  }
  console.log(`No obstruction through degree ${m+steps}; not an existence assertion.`);
}
run(4,true,4);
run(8,true,4);
run(2,false,4);
