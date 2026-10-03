// Pure JavaScript body: invoke new Function('old', source)(parsedOldCert).
// No float arithmetic is used in the mathematical calculations.
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;}
function q(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}let g=gcd(a,b);return [a/g,b/g];}
function add(a,b){return q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);}
function neg(a){return [-a[0],a[1]];}
function sub(a,b){return add(a,neg(b));}
function mul(a,b){return q(a[0]*b[0],a[1]*b[1]);}
function div(a,b){return q(a[0]*b[1],a[1]*b[0]);}
function cmp(a,b){const n=a[0]*b[1]-b[0]*a[1];return n<0n?-1:n>0n?1:0;}
function pow(a,n){let r=q(1);for(let j=0;j<n;j++)r=mul(r,a);return r;}
function dec(s){let [a,b='']=s.split('.');return q(BigInt(a+b),10n**BigInt(b.length));}
function fmt(a){return String(a[0])+'/'+String(a[1]);}
function ia(a,b){return [add(a[0],b[0]),add(a[1],b[1])];}
function ineg(a){return [neg(a[1]),neg(a[0])];}
function isub(a,b){return ia(a,ineg(b));}
function imul(a,b){let z=[mul(a[0],b[0]),mul(a[0],b[1]),mul(a[1],b[0]),mul(a[1],b[1])];z.sort(cmp);return [z[0],z[3]];}
function iscale(a,b){return imul(a,[b,b]);}
function det(a,b){return isub(imul(a[0],b[1]),imul(a[1],b[0]));}
let mats=old.endpoint_certificates.slice(1).map(e=>e.compatibility_matrix.map(r=>r.map(a=>a.map(dec))));
let cols=mats.map(m=>[0,1].map(j=>[0,1].map(r=>m[r][j])));
let delta=[0,1].map(j=>[0,1].map(r=>isub(cols[1][j][r],cols[0][j][r])));
let cd=[0,1].map(e=>iscale(ia(det(delta[0],cols[e][1]),det(cols[e][0],delta[1])),q(100)));
let sec21=iscale(delta[0][1],q(100));
let rho=q(1,10n**18n),qp=q(21,200),ar=q(21,800);
let s=q(0);for(let k=0;k<4;k++)s=add(s,pow(qp,2*k));
let den=sub(q(1),mul(q(1001,1000),rho));
let first=div(mul(q(32),add(add(s,mul(mul(q(4),ar),pow(qp,3))),mul(q(72,100),s))),den);
let second=div(mul(q(256),s),den);
let dlog=div(mul(q(10),add(q(1),mul(ar,pow(qp,3)))),den);
let threshold=q(1890920000),naive=mul(q(4),pow(q(46400),2));
return {
 scope:'Small exact algebra on old complete endpoint enclosures; NO derivative or root certificate.',
 C21_secant_above_46400:cmp(sec21[0],q(46400))>0,
 chord_derivative_endpoint_intervals:cd.map(v=>v.map(fmt)),
 chord_derivatives_below_minus_7000000:cd.every(v=>cmp(v[1],q(-7000000))<0),
 det_delta_interval:det(delta[0],delta[1]).map(fmt),
 first_tail_coefficient:fmt(first),first_tail_coefficient_below_64:cmp(first,q(64))<0,
 second_tail_coefficient:fmt(second),second_tail_coefficient_below_300:cmp(second,q(300))<0,
 den_log_coefficient:fmt(dlog),den_log_coefficient_below_11:cmp(dlog,q(11))<0,
 old_global_inverse_upper_below_8:cmp(div(q(5623,1000),sub(q(1),q(288140,1000000))),q(8))<0,
 sufficient_det_curvature_threshold:fmt(threshold),naive_max_entry_majorant_forced_above:fmt(naive),
 naive_majorant_cannot_meet_threshold:cmp(naive,threshold)>0,
 seed_complex_defect_upper:fmt(mul(q(289,1000),q(208,100))),
 seed_complex_inverse_upper_below_15:cmp(div(q(5623,1000),sub(q(1),mul(q(289,1000),q(208,100)))),q(15))<0,
 new_scattering_solves:0,old_certificate_replays:0,parameter_scans:0
};
