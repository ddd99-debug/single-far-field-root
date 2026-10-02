// Full-source compact-interval zero exclusion via exact rounded Taylor disks.
// All mathematical majorants are in DERIVATIONS.md. Requires only Node BigInt.
const v=require('./interval.cjs');
const {S,DIGITS,I,Z,ONE,rat,add,sub,neg,mul,div,ni,di,upper,widen,sq,pow,cadd,csub,cs,cdiv,ci,expi,exp,normJ,normH,sci,show}=v;
const N=Number(process.env.AXIS_N||700),J=Number(process.env.AXIS_J||64),K=I(40);
const HK=normH(K,N+1),JK=Array.from({length:N+1},(_,l)=>normJ(l,K));
const coefficients=JK.map((x,l)=>cdiv([ni(x,1),Z],HK[l]));
function jets(c){const hc=normH(c,N+1),ratio=div(I(1600),c),c2=sq(c);let w=div(K,c);
 const sums=[Array.from({length:J+1},()=>[Z,Z]),Array.from({length:J+1},()=>[Z,Z])];
 for(let l=0;l<=N;l++){
  const base=cs(coefficients[l],w);
  const g=[v.cmul(base,hc[l]),v.cmul(base,csub(cs(hc[l],div(I(l),c)),cs(hc[l+1],div(I(2*l+1),c))))];
  for(let n=0;n<J-1;n++){
   let num=cadd(cs(g[n+1],ni(c,2*(n+1)*(n+1))),cs(g[n],add(I(n*(n+1)-l*(l+1)),c2)));
   if(n>=1)num=cadd(num,cs(g[n-1],ni(c,2)));
   if(n>=2)num=cadd(num,g[n-2]);
   g.push(cs(num,neg(div(ONE,ni(c2,(n+2)*(n+1))))));
  }
  for(let n=0;n<=J;n++)for(let q=0;q<2;q++)sums[q][n]=cadd(sums[q][n],ci(g[n],q===0?l:-l));
  w=di(mul(w,ratio),2*l+1);
 }
 const ep=expi(c),em=[ep[0],neg(ep[1])];
 return sums.map((gs,q)=>{let e=q===0?ep:em;return gs.map((g,n)=>{if(n)e=cs(ci(e,q===0?1:-1),rat(1,n));return csub(e,g);});});
}
function boundDisk(c,rho){
 const a=sub(c,rho),x=div(I(1600),a);
 // |F| or its partial sum on complex disk <= exp(rho)+40/a exp(c+2rho)(1+x exp(x/2)).
 return add(exp(rho),mul(mul(div(K,a),exp(add(c,ni(rho,2)))),add(ONE,mul(x,exp(di(x,2))))));
}
function tail(a,b){let w=div(K,a),ratio=div(I(1600),a);for(let l=0;l<=N;l++)w=di(mul(w,ratio),2*l+1);
 const q=di(ratio,2*(N+1)+1);if(q[1]>=S)throw Error('tail ratio >=1');
 return div(mul(w,exp(b)),sub(ONE,q));
}
function analyze(c,delta,rho){
 const gs=jets(c),M=boundDisk(c,rho),q=div(delta,rho);
 const rem=div(mul(M,pow(q,J+1)),sub(ONE,q));
 const tl=tail(sub(c,delta),add(c,delta));
 return gs.map(g=>{
  let rad=add(rem,tl),dp=delta;
  for(let n=1;n<=J;n++){rad=add(rad,mul(add(v.abs(g[n][0]),v.abs(g[n][1])),dp));dp=mul(dp,delta);}
  // An L-infinity component lower bound minus a common |variation| upper bound.
  const minabs=a=>a[0]>0n?a[0]:a[1]<0n?-a[1]:0n;
  const center= minabs(g[0][0])>minabs(g[0][1])?minabs(g[0][0]):minabs(g[0][1]);
  return {ok:center>rad[1],lower:sci(center-rad[1]),center:g[0].map(show),variation:sci(rad[1]),rounding_width:g[0].map(a=>sci(a[1]-a[0])),tail:sci(tl[1]),taylor_remainder:sci(rem[1])};
 });
}
if(require.main===module){
 const c=rat(process.argv[2]||'20',process.argv[3]||'1'),d=rat(process.argv[4]||'1',process.argv[5]||'40'),rho=rat(process.argv[6]||'1',process.argv[7]||'2');
 console.log(JSON.stringify({type:'configuration',DIGITS,N,J,center:show(c),delta:show(d),rho:show(rho),method:'exact BigInt rounded intervals; complete angular tail and complex Taylor remainder'}));
 console.log(JSON.stringify(analyze(c,d,rho)));
}
module.exports={jets,boundDisk,tail,analyze,N,J};
