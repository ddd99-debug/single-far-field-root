'use strict';
// Exact integer calibration promised by FIRST_RETURN_001; no radial solve.
const fs=require('fs');
function gcd(a,b){while(b){const r=a%b;a=b;b=r;}return a;}
function rat(a,b){const g=gcd(a,b);return [a/g,b/g];}
function lower3(l){return rat(5n*l*(l-1n)*(l-2n),2n*(2n*l+1n)*(2n*l-1n)*(2n*l-3n));}
const x=lower3(6n),y=lower3(9n),z=rat(x[0]*y[0],x[1]*y[1]);
if(z[0]!==2800n||z[1]!==46189n)throw Error('Exact calibration mismatch');
const asText=q=>q[0].toString()+'/'+q[1].toString();
const out={kind:'M0 exact rational calibration only',M_3_6:asText(x),M_6_9:asText(y),product:asText(z)};
const raw=JSON.stringify(out,null,2)+'\n';
fs.writeFileSync('CALIBRATION_BAND_PRODUCT_009.json',raw,{flag:'wx'});
process.stdout.write(raw);
