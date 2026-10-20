'use strict';
const fs=require('fs'),path=require('path'),p=require('./nonlinear_probe_001.js');
const dir=__dirname;
const old=JSON.parse(fs.readFileSync(path.join(dir,'reflection_output_001.json')));
const states=[{name:'initial',x:new Array(9).fill(0)},{name:'endpoint',x:old.final.x.map(z=>Math.round(z*1e8)/1e8)}];
for(const s of states){
 const z=p.refEval(s.x,26,384);s.M=26;s.base='3.5';s.fixed_sin3='0.35';s.x_decimal=s.x.map(z=>z.toFixed(8));
 s.cr_decimal=z.c.cr.map(z=>z.toFixed(15));s.ci_decimal=z.c.ci.map(z=>z.toFixed(15));
 const c={cr:s.cr_decimal.map(Number),ci:s.ci_decimal.map(Number)},A=p.matrix([t=>p.graph(t,s.x,3.5,p.modesReflect,.35)],26,3.5,8192,.5),res=p.residual(A,c,8192);
 s.discovery_boundary=res.per;s.discovery_E_norm=p.norm(z.vector);s.geometry=p.geometry(s.x,'reflection');
}
fs.writeFileSync(path.join(dir,'endpoint_exact_decimal_input_001.json'),JSON.stringify({classification:'exact rational geometry and representation coefficients; Hankel functions retain their exact definitions',states},null,2));
console.log(JSON.stringify(states.map(s=>({name:s.name,E:s.discovery_E_norm,boundary:s.discovery_boundary,geometry:s.geometry}))));
