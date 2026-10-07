'use strict';
// Exact decimal-rational bookkeeping ONLY. Not a field/error certificate.
const fs=require('fs'),path=require('path');
const root=path.resolve(__dirname,'..'),data=JSON.parse(fs.readFileSync(path.join(root,'logs/optimization_v1.json'),'utf8'));
const D=10n**24n;
function dec(x){const s=String(x);if(/[eE]/.test(s))throw Error('unexpected exponential notation');let neg=s.startsWith('-'),a=(neg?s.slice(1):s).split('.'),tail=a[1]||'';if(tail.length>24)throw Error('scale');return (neg?-1n:1n)*(BigInt(a[0])*D+BigInt(tail.padEnd(24,'0')));}
const rows=data.result.history.filter(x=>x.z).map(x=>x.z.map(dec)),tv=Array(9).fill(0n);
for(let i=1;i<rows.length;i++)for(let j=0;j<9;j++){let delta=rows[i][j]-rows[i-1][j];tv[j]+=delta<0n?-delta:delta;}
const lo=[3,.25,-.25,-.15,3.3,-.25,-.25,-.25,-.25].map(dec),hi=[6,.65,.25,.15,4.5,.25,.25,.25,.25].map(dec);
const boxOK=rows.every(r=>r.every((x,j)=>lo[j]<=x&&x<=hi[j]));
const innerN=205n*tv[0]+600n*(tv[1]+tv[2]+tv[3]),outerN=innerN+100n*tv.slice(4).reduce((a,b)=>a+b,0n),den=100n*D;
// delta^2 = (23/10)^2 *(33/40)*(25/8) / ((33/40)*(25/8)+(297/10)^2).
// Compare to (3/25)^2, exactly, by positive cross multiplication.
const gapN=23n*23n*33n*25n*100n, gapD=100n*(33n*25n*100n+297n*297n*40n*8n);
let out={status:'EXACT_RATIONAL_GEOMETRY_AND_PATH_BOOKKEEPING_ONLY',semantics:'canonical decimal entries of each saved z row define exact real geometry nodes; interpolate linearly',nodes:rows.length,allNodesInBox:boxOK,totalVariationsNumerators:tv.map(String),totalVariationsDenominator:String(D),innerPathCostNumerator:String(innerN),outerPathCostNumerator:String(outerN),pathCostDenominator:String(den),innerBoundLessThan6_989:innerN*1000n<6989n*den,outerBoundLessThan8_233:outerN*1000n<8233n*den,gapSquaredNumerator:String(gapN),gapSquaredDenominator:String(gapD),gapGreaterThan0_12:gapN*625n>9n*gapD,notCertified:['MFS field','boundary trace residual','phase attainability','same-data endpoint']};
if(!boxOK||!out.innerBoundLessThan6_989||!out.outerBoundLessThan8_233||!out.gapGreaterThan0_12)throw Error('geometry/cost check failed');
let f=path.join(root,'logs/exact_geometry_cost_v1.json');if(fs.existsSync(f))throw Error('existing artifact, no overwrite');fs.writeFileSync(f,JSON.stringify(out,null,2));console.log(JSON.stringify(out,null,2));
