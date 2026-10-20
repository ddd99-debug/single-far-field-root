'use strict';
const fs=require('fs'),path=require('path'),p=require('./nonlinear_probe_001.js'),t=require('./two_field_probe_003.js');
const out=JSON.parse(fs.readFileSync(path.join(__dirname,'two_field_output_003.json'))),old=out.baselines.find(s=>s.name===out.selected).x;
const rat=x=>x.map(v=>Math.sign(v)*Math.floor(Math.abs(v)*1e8)/1e8),states=[];
for(const [label,xx] of [['start',old],['finish',out.final.x]]){
 const x=rat(xx);let fields=[];
 for(let j=0;j<2;j++){
  const base=[t.A,t.B][j],v=x.slice(8*j,8*j+8),f=t.forward(v,base,34,512);
  const s={name:label+'_'+j,M:34,base:base.toFixed(8),fixed_sin3:'0',x_decimal:v.map(v=>v.toFixed(8)),cr_decimal:f.c.cr.map(v=>v.toFixed(15)),ci_decimal:f.c.ci.map(v=>v.toFixed(15))};
  const c={cr:s.cr_decimal.map(Number),ci:s.ci_decimal.map(Number)},mat=p.matrix([theta=>p.graph(theta,v,base,t.modes)],34,base,4096,.5);s.offgrid_boundary=p.residual(mat,c,4096).per[0];fields.push(p.ff(c,34,base));states.push(s);
 }
 console.log(JSON.stringify({label,x,E:p.compareFF(fields[0],fields[1]),geometry:t.geometry(x),boundary:states.slice(-2).map(s=>s.offgrid_boundary)}));
}
fs.writeFileSync(path.join(__dirname,'endpoint_exact_decimal_input_003.json'),JSON.stringify({classification:'exact rational geometry and separate finite source representations',states},null,2));
