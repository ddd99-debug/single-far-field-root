// Diagnostic evaluation of the exact radiation difference I=(F_+-conj F_-)/(2i).
// Uses cubic-factorial singular weights, not subtraction of the two huge sums.
const d=require('./axis_diagnostic.cjs');
const {S,N,number,scientific,normH,normJ,mul,div,add,sub,scale,ipow}=d;
const K=40n*S,HK=normH(K,N),JK=Array.from({length:N+1},(_,l)=>normJ(l,K));
function calc(t){const ht=normH(t,N);let tw=K,vw=div(mul(K,K),t),reg=[0n,0n],sing=[0n,0n],peak=0n;
for(let l=0;l<=N;l++){
 const den=mul(HK[l][0],HK[l][0])+mul(HK[l][1],HK[l][1]);
 const regular=div(mul(mul(mul(tw,JK[l]),normJ(l,t)),HK[l][1]),den);
 const singular=div(mul(mul(vw,mul(JK[l],JK[l])),ht[l][1]),den);
 reg=add(reg,ipow([regular,0n],l));sing=add(sing,ipow([singular,0n],l));
 const aa=singular<0n?-singular:singular;if(aa>peak)peak=aa;
 tw=mul(tw,mul(mul(K,K),t))/BigInt((2*l+3)*(2*l+1));
 vw=div(mul(vw,mul(mul(K,K),mul(K,K))),t)/BigInt((2*l+3)*(2*l+1)*(2*l+1));
}
return {I:sub(reg,sing).map(x=>scientific(x,40)),regular:reg.map(x=>scientific(x,40)),singular:sing.map(x=>scientific(x,40)),peak:scientific(peak)};}
console.log(JSON.stringify({DIGITS:d.DIGITS,N,type:'diagnostic',method:'separate exact real and imaginary radial factors; no endpoint asymptotic assertion'}));
for(const t of process.argv.slice(2))console.log(JSON.stringify({t,result:calc(number(t))}));
