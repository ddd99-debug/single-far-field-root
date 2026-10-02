const v=require('./interval.cjs'),a=require('./axis_certificate.cjs');
const {S,I,ONE,rat,add,sub,mul,div,ni,di,pow,abs,show,sci,widen}=v;
function cert(c){const gs=a.jets(c),L=a.N+1,ratio=div(I(1600),c);let w=div(I(40),c);for(let l=0;l<L;l++)w=di(mul(w,ratio),2*l+1);
const M=mul(w,v.exp(c));
const tails=[0,1,2].map(n=>{const q=mul(di(ratio,2*L+1),pow(add(ONE,div(ONE,add(c,I(L+n)))),n));if(q[1]>=S)throw Error('derivative tail ratio');return div(mul(M,pow(add(ONE,div(I(L+n),c)),n)),sub(ONE,q));});
return gs.map(g=>{const f=[0,1,2].map(n=>g[n].map(x=>widen(ni(x,n===2?2:1),tails[n][1])));
const phase=sub(mul(f[2][1],f[1][0]),mul(f[2][0],f[1][1]));
return {F:f[0].map(show),D:f[1].map(show),DD:f[2].map(show),phase:show(phase),phase_negative:phase[1]<0n,nonzero:f[0].some(x=>x[0]>0n||x[1]<0n),widths:f.map(c=>c.map(x=>sci(x[1]-x[0]))),tails:tails.map(show)};});}
console.log(JSON.stringify({type:'configuration',DIGITS:v.DIGITS,N:a.N,J:a.J,method:'exact rounded point with all derivative tails; no continuum claim'}));
for(const [n,d] of [[1,1],[1,2]])console.log(JSON.stringify({t:`${n}/${d}`,axes:cert(rat(n,d))}));
