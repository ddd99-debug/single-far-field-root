// Bounded IEEE-754 diagnostic only. Infinite-tail bound is analytical;
// floating roundoff is not certified and these outputs are not a theorem.
import fs from 'node:fs';
const K=40,L=180;
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sc=(a,c)=>[c*a[0],c*a[1]];
const inv=a=>sc([a[0],-a[1]],1/(a[0]*a[0]+a[1]*a[1]));
let hs=[[Math.sin(K)/K,-Math.cos(K)/K],[Math.sin(K)/(K*K)-Math.cos(K)/K,-Math.cos(K)/(K*K)-Math.sin(K)/K]];
for(let l=1;l<L;l++)hs.push(add(sc(hs[l],(2*l+1)/K),sc(hs[l-1],-1)));
const results=[];
for(const eps of [1,-1]){let q=[0,0],lap=[0,0],phase=[1,0],absTerms=0;for(let l=0;l<=L;l++){const term=sc(mul([0,-1],mul(phase,inv(hs[l]))),(2*l+1)/(K*K));q=add(q,term);lap=add(lap,sc(term,-l*(l+1)));absTerms+=Math.hypot(...term);phase=mul(phase,[0,eps]);}
const cross=lap[1]*q[0]-lap[0]*q[1];
let logdf=0;for(let l=1;l<=L+1;l++)logdf+=Math.log(2*l-1);
const logFirst=Math.log(2*(L+1)+1)+L*Math.log(K)-logdf;
const ratio=K*(2*(L+1)+3)/((2*(L+1)+1)**2);
results.push({eps,q,laplace_sphere_q:lap,abs_q:Math.hypot(...q),sum_abs_terms:absTerms,Im_lapQ_conjQ:cross,Im_Gsecond_conjG_at_K:-cross/(3*K*K),analytic_q_tail_bound_floating_display:Math.exp(logFirst)/(1-ratio),analytic_lapQ_tail_bound_floating_display:Math.exp(logFirst)*(L+1)*(L+2)/(1-ratio*((L+3)/(L+1))),tail_formula:'b_n=(2n+1)K^(n-1)/(2n-1)!!; b_(n+1)/b_n=K(2n+3)/(2n+1)^2; n=L+1',rounding:'NOT_CERTIFIED'});}
const out={K,L,kind:'bounded double diagnostic; not validated numerical evidence',results};
fs.writeFileSync('results/c018_topology/T003/lead/outer_axis_diagnostic.json',JSON.stringify(out,null,2)+'\n');console.log(JSON.stringify(out,null,2));
