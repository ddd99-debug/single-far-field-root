// Exploratory floating-point geometry only. No root-exclusion certificate.
const fs = require('fs');
const path = require('path');
const root = path.resolve(__dirname, '../../..');
const out = path.join(root, 'results/c154/logs');
fs.mkdirSync(out, {recursive:true});
function csqrt([x,y]) {
  const u=Math.sqrt((Math.hypot(x,y)+x)/2);
  return [u, y===0 ? 0 : Math.sign(y)*Math.sqrt((Math.hypot(x,y)-x)/2)];
}
function ray(t,theta) {
  const inner=csqrt([5-4*t**4*Math.cos(4*theta)-4*t*t*Math.cos(2*theta),
                    -4*t**4*Math.sin(4*theta)-4*t*t*Math.sin(2*theta)]);
  const z1=csqrt([(inner[0]-1)/2,inner[1]/2]);
  return {a:[z1[0],t*Math.cos(theta),0],b:[z1[1],t*Math.sin(theta),0]};
}
function norm(x){return Math.hypot(...x);}
function dot(x,y){return x.reduce((s,v,i)=>s+v*y[i],0);}
const rs=Math.sqrt((Math.sqrt(5)-1)/2);
const rm=Math.sqrt((Math.sqrt(21)-3)/2);
const rays=[];
for(let deg=5;deg<=65;deg++){
  let best={margin:Infinity,t:0};
  for(let n=0;n<=10000;n++){
    const t=5*n/10000;
    const {a,b}=ray(t,deg*Math.PI/180);
    const margin=a[0]-Math.abs(b[1]);
    if(margin<best.margin) best={margin,t};
  }
  rays.push({deg,...best,rho:best.margin/rs});
}
// C143's balanced three-coordinate curve. Its characteristic disk is in
// b-perpendicular plane; the closest disk point to zero has distance |a|-|b|.
let balanced={radius:Infinity,a:0};
for(let n=0;n<=100000;n++){
  const a=rs+4*n/100000;
  const t=((a**4+a*a-1)/2)**.25;
  const r=Math.sqrt(a*a+t*t)-t;
  if(r<balanced.radius) balanced={radius:r,a,t};
}
const report={status:"EXPLORATORY_ONLY",r_star:rs,R_max:rm,
 old_rho0:Math.SQRT2/(5*rs),rays,balanced,
 balanced_ball_ratio:balanced.radius/rm};
const faceA=Math.sqrt((Math.sqrt(3)-1)/2);
let face={margin:Infinity};
for(let n=0;n<=100000;n++){
  const b=4*n/100000;
  const a=Math.sqrt((6*b*b-1+Math.sqrt(32*b**4-8*b*b+3))/2);
  if(a-b<face.margin)face={margin:a-b,a,b,rho:(a-b)/faceA};
}
report.face={a0:faceA,...face};
const diagA=Math.sqrt((Math.sqrt(21)-3)/6);
let diag={margin:Infinity};
for(let n=0;n<=100000;n++){
  const b=4*n/100000;
  const aa=12*b*b-3;
  const a=Math.sqrt((aa+Math.sqrt(aa*aa-12*(2*b**4-2*b*b-1)))/6);
  const m=Math.sqrt(3)*a-Math.sqrt(2)*b;
  if(m<diag.margin)diag={margin:m,a,b,rho:m/(Math.sqrt(3)*diagA)};
}
report.body_diagonal={a0:diagA,...diag};
fs.writeFileSync(path.join(out,'geometry_probe.json'),JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify({...report,rays:rays.filter(x=>x.deg%5===0),
 best_ray:rays.reduce((a,b)=>a.margin>b.margin?a:b)},null,2));
