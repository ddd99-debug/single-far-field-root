'use strict';
const fs=require('fs'),path=require('path'),p=require('./nonlinear_probe_001.js');
const input=JSON.parse(fs.readFileSync(path.join(__dirname,'endpoint_refit_output_002.json')));
const states=input.states.map(s=>{const z=s.rows.find(z=>z.M===50);return {name:s.name,M:50,base:'3.5',fixed_sin3:'0.35',x_decimal:s.x.map(v=>v.toFixed(8)),cr_decimal:z.coefficients.cr.map(v=>v.toFixed(15)),ci_decimal:z.coefficients.ci.map(v=>v.toFixed(15)),discovery_E:z.E,geometry_caps:{rmin:'2.45',rmax:'4.55',L:'2.86186594',K:'8.98249954'}};});
fs.writeFileSync(path.join(__dirname,'endpoint_exact_decimal_input_002.json'),JSON.stringify({classification:'exact rational shapes and finite outgoing representation coefficients; geometry caps require the included interval verification',states},null,2));
console.log(JSON.stringify(states.map(s=>({name:s.name,M:s.M,x:s.x_decimal,E:s.discovery_E}))));
