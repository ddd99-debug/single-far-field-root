const v=require('./interval.cjs'),a=require('./axis_certificate.cjs');
const {S,I,ONE,rat,add,sub,mul,div,ni,di,pow,upper,abs,show,sci}=v;
const c=I(40),delta=rat(1,20),rho=rat(1,2),q=div(delta,rho);
const gs=a.jets(c),M=a.boundDisk(c,rho);
// G_N=(F_N(t)-F_N(40))/(t-40), so its Taylor coefficients are g_(n+1).
const rem=div(mul(div(M,rho),pow(q,a.J)),sub(ONE,q));
const aa=sub(c,delta),bb=c,L=a.N+1;
// Derivative majorant, increasing factor ratio controlled uniformly l>=L.
const q1=mul(div(I(1600),ni(aa,2*L+1)),add(ONE,div(ONE,add(aa,I(L+1)))));
let w=div(I(40),aa),r=div(I(1600),aa);for(let l=0;l<L;l++)w=di(mul(w,r),2*l+1);
const tail=div(mul(mul(w,v.exp(bb)),add(ONE,div(I(L+1),aa))),sub(ONE,q1));
const out=gs.map(g=>{let rad=add(rem,tail),dp=delta;for(let n=1;n<a.J;n++){rad=add(rad,mul(add(abs(g[n+1][0]),abs(g[n+1][1])),dp));dp=mul(dp,delta);}
const dist=x=>x[0]>0n?x[0]:x[1]<0n?-x[1]:0n;
const cen=dist(g[1][0])>dist(g[1][1])?dist(g[1][0]):dist(g[1][1]);
return {ok:cen>rad[1],Q:g[1].map(show),Q_integer_intervals:g[1].map(p=>p.map(String)),lower:sci(cen-rad[1]),lower_integer:String(cen-rad[1]),variation:sci(rad[1]),variation_upper_integer:String(rad[1]),tail:sci(tail[1]),tail_upper_integer:String(tail[1]),remainder:sci(rem[1]),remainder_upper_integer:String(rem[1])};});
console.log(JSON.stringify({type:'configuration',DIGITS:v.DIGITS,N:a.N,J:a.J,left:'799/20',right:'40',known_zero_removed:'G=F/(t-40), analytically extended',all_modes:true}));
console.log(JSON.stringify(out));
