'use strict';
const fs=require('fs'),path=require('path'),p=require('./nonlinear_probe_001.js');
const old=JSON.parse(fs.readFileSync(path.join(__dirname,'endpoint_exact_decimal_input_001.json'))).states.find(z=>z.name==='endpoint').x_decimal.map(Number);
const end=JSON.parse(fs.readFileSync(path.join(__dirname,'wall_constrained_output_002.json'))).final.x.map(v=>Math.round(v*1e8)/1e8);
const out={status:'DISCOVERY_ONLY',states:[]};
for(const [name,x] of [['old_endpoint',old],['new_endpoint',end]]){
 let prev=null;const rows=[];
 for(const M of [26,38,50]){const z=p.refEval(x,M,Math.max(512,12*M)),A=p.matrix([t=>p.graph(t,x,3.5,p.modesReflect,.35)],M,3.5,4096,.5);const r={M,L:z.L,E:p.norm(z.vector),offgrid_boundary:p.residual(A,z.c,4096).per,change_full_F:prev?p.compareFF(z.ff,prev):null,minQRdiag:z.c.minDiag,coefficients:z.c};rows.push(r);prev=z.ff;console.log(JSON.stringify({name,...r,coefficients:undefined}));}
 out.states.push({name,x,rows});
}
fs.writeFileSync(path.join(__dirname,'endpoint_refit_output_002.json'),JSON.stringify(out,null,2));
