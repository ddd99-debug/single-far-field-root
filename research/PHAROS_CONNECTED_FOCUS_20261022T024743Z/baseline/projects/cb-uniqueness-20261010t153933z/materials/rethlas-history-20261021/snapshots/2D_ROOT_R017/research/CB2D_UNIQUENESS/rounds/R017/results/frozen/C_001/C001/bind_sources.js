'use strict';
// Preserve reconstructable earlier code versions with explicit provenance.
// These are reconstructed from actual recorded edits, not historical snapshots.
const fs=require('fs'),path=require('path'),D=__dirname;
const current=fs.readFileSync(path.join(D,'physical_probe.js'),'utf8');
let v2=current.replace(',subtract,solve,matvec};',',subtract};');
if(v2===current)throw new Error('v2 export reconstruction failed');
fs.writeFileSync(path.join(D,'physical_probe_v2_reconstructed.js'),v2);
let v1=v2;
const changes=[
 ['function geometry(N,r,beta,alpha=PI/5,cx=0,cy=0,gamma=0){','function geometry(N,r,beta,alpha=PI/5,cx=0,cy=0){'],
 ['    const v=r*s,vp=r*c,vpp=-r*s,fp=2*beta*v+3*gamma*v*v,fpp=2*beta+6*gamma*v;\n    const u=r*c+beta*v*v+gamma*v*v*v,up=-r*s+fp*vp,upp=-r*c+fpp*vp*vp+fp*vpp;',
  '    const u=r*c+beta*r*r*s*s,v=r*s,up=-r*s+2*beta*r*r*s*c,vp=r*c,upp=-r*c+2*beta*r*r*(c*c-s*s),vpp=-r*s;'],
 ['return{N,r,beta,gamma,alpha,cx,cy,t,x,y,nx,ny,speed,kap};','return{N,r,beta,alpha,cx,cy,t,x,y,nx,ny,speed,kap};'],
 ['beta:sol.g.beta,gamma:sol.g.gamma,alpha:sol.g.alpha','beta:sol.g.beta,alpha:sol.g.alpha'],
 ["    const gamma=mode==='asymmetric'?1/25:0;\n    const inner=forward(geometry(N,3,1,PI/5,0,0,gamma));",'    const inner=forward(geometry(N,3,1));'],
 ['forward(geometry(N,5,beta,PI/5,0,0,gamma))','forward(geometry(N,5,beta))'],
 ['JSON.stringify({N,beta,gamma,R:','JSON.stringify({N,beta,R:']
];
for(const[a,b]of changes){if(!v1.includes(a))throw new Error('v1 reconstruction absent text: '+a);v1=v1.replace(a,b);}
fs.writeFileSync(path.join(D,'physical_probe_v1_reconstructed.js'),v1);
console.log(JSON.stringify({v1:'RECONSTRUCTED_FROM_VISIBLE_PATCHES_NOT_ORIGINAL_SNAPSHOT',v2:'RECONSTRUCTED_FROM_VISIBLE_PATCHES_NOT_ORIGINAL_SNAPSHOT',current:'ACTUAL_CURRENT_SOURCE',all_scattering_claims:'AUTHOR_DISCOVERY'}));
