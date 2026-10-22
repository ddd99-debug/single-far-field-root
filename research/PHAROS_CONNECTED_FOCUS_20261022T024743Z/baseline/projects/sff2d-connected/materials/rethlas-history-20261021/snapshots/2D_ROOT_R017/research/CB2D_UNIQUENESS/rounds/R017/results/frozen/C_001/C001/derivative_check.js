'use strict';
// Targeted finite-difference check of the two mathematical shape derivatives.
const P=require('./physical_probe.js'),PI=Math.PI,N=1024;
const inner=P.forward(P.geometry(N,3,1,PI/5,0,0,.04));const rows=[];
for(const[beta,gamma]of[[.998,.04],[1.002,.04],[1,.0398],[1,.0402]]){
 const s=P.forward(P.geometry(N,5,beta,PI/5,0,0,gamma));rows.push({beta,gamma,R:P.norm2(P.subtract(inner.F,s.F))*Math.sqrt(2*PI/512),...P.pack(s)});
}
const out={status:'AUTHOR_DISCOVERY_NOT_CERTIFIED',N,rows,central_beta:(rows[1].R-rows[0].R)/.004,central_gamma:(rows[3].R-rows[2].R)/.0004,step_errors_and_continuum_source_bound:'NOT_ENCLOSED'};
P.save('raw_derivative_check_1024.json',out);console.log(JSON.stringify({N,beta:out.central_beta,gamma:out.central_gamma,rows:rows.map(s=>({beta:s.beta,gamma:s.gamma,R:s.R,source_identity_L2:s.diagnostics.Vq_minus_p_L2}))}));
