'use strict';
const fs=require('fs'),path=require('path'),P=require('./physical_probe.js'),PI=Math.PI;
const records=[512,1024,2048].map(N=>JSON.parse(fs.readFileSync(path.join(__dirname,'raw_physical_step_'+N+'.json'),'utf8')));
const comparisons=[];
for(let j=1;j<records.length;j++)for(const key of['inner','outer_before','outer_after']){
 const a=records[j-1][key],b=records[j][key],ratio=b.geometry.N/a.geometry.N;let mx=0,l2=0;
 for(let i=0;i<a.geometry.N;i++){const re=a.q_interleaved[2*i]-b.q_interleaved[2*ratio*i],im=a.q_interleaved[2*i+1]-b.q_interleaved[2*ratio*i+1];mx=Math.max(mx,Math.hypot(re,im));l2+=(re*re+im*im)*a.speed[i]*2*PI/a.geometry.N;}
 const df=P.subtract(Float64Array.from(a.F_512_interleaved),Float64Array.from(b.F_512_interleaved));comparisons.push({key,from:a.geometry.N,to:b.geometry.N,source_common_node_max:mx,source_common_node_L2:Math.sqrt(l2),farfield_approx_difference_L2:P.norm2(df)*Math.sqrt(2*PI/512)});
}
const last=records[2],N=last.N;
function sol(p){const a=p.geometry;return{g:P.geometry(a.N,a.r,a.beta,a.alpha,a.cx,a.cy,a.gamma),q:Float64Array.from(p.q_interleaved)};}
const inner=sol(last.inner),before=sol(last.outer_before),after=sol(last.outer_after),cauchy=[];
for(const[name,s]of[['before',before],['after',after]]){const tr=P.fieldAt(inner,s.g),J=P.subtract(tr.dn,s.q),w=s.g.speed.map(v=>v*2*PI/N);cauchy.push({name,trace_L2:P.norm2(tr.U,w),normal_L2:P.norm2(J,w),trace_max_sample:P.maxabs(tr.U)});}
const tail_inputs=[];
for(const r of records)for(const key of['inner','outer_before','outer_after']){
 const p=r[key];let radius=0,C=0,maxDensityL1=0,maxSpeed=0;
 for(let j=0;j<p.geometry.N;j++){radius=Math.max(radius,Math.hypot(p.x[j],p.y[j]));let a=Math.abs(p.q_interleaved[2*j])+Math.abs(p.q_interleaved[2*j+1]);maxDensityL1=Math.max(maxDensityL1,a);maxSpeed=Math.max(maxSpeed,p.speed[j]);C+=a*p.speed[j]*2*PI/p.geometry.N;}
 if(!(radius<40&&maxDensityL1<1000&&maxSpeed<80&&C<1e7))throw new Error('tail assumptions failed');tail_inputs.push({N:r.N,key,radius_sample:radius,density_component_l1_max:maxDensityL1,max_speed_sample:maxSpeed,quadrature_coefficient_variation_l1:C});
}
const result={status:'AUTHOR_DISCOVERY_COMPARISONS',comparisons,cauchy_at_2048:cauchy,quadrature_tail_input_checks:tail_inputs,actual_continuum_source_error:'UNKNOWN',actual_farfield_error:'UNKNOWN',complete_kernel:'UNKNOWN',GL2_source_residual:'UNKNOWN'};
P.save('NUMERICAL_SUMMARY.json',result);console.log(JSON.stringify(result));
