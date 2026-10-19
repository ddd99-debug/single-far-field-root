'use strict';
// Diagnostic quadrature ONLY. Exact defining cubic and inequalities are in the proof note.
const fs=require('fs');
const cubic=q=>2*q**3-15*q*q+24*q+1;
let lo=5,hi=49/9;for(let i=0;i<80;i++){const m=(lo+hi)/2;if(cubic(m)>0)hi=m;else lo=m;}
const q=(lo+hi)/2,t=Math.sqrt(q),r=(t-1)/(t+1),D=r=>3-14*r*r+3*r**4;
const a2=1/(1-r*r+Math.sqrt(D(r))),a=Math.sqrt(a2),b=r*a;
function simpson(f,a,b,n=20000){let h=(b-a)/n,s=f(a)+f(b);for(let j=1;j<n;j++)s+=(j%2?4:2)*f(a+j*h);return s*h/3;}
const sd=simpson(r=>.5/Math.sqrt(D(r)),0,r),sa=simpson(z=>.5/Math.sqrt(5-2*z*z+5*z**4),0,1);
const reP=4*(a**3-3*a*b*b)+2*a,minusImP=4*(3*a*a*b-b**3)+2*b;
const out={evidence:'UNVALIDATED_FLOAT_DIAGNOSTIC_ONLY',q_root:q,ratio_t:t,ratio_r:r,event:{a,b,x:[a,-b],v:[a,b],w:0,P:2*(a**4-6*a*a*b*b+b**4+a*a-b*b)-1,normal_square:2*(reP**2-minusImP**2)},sd,sa,exact_upper_bound_sd:'31/200',exact_lower_bound_sa:'1/(4*sqrt(2))',first_for_specific_diagonal_tangent:true,first_for_entire_wall:'NOT_ESTABLISHED'};
fs.writeFileSync('results/c148/logs/axis_diagonal_event_001.json',JSON.stringify(out,null,2)+'\n');console.log(JSON.stringify(out,null,2));
