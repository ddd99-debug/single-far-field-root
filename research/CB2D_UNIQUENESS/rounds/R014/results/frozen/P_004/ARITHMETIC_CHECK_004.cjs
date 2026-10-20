"use strict";
// P004 independent checks of the explicit rational margins in MAIN003.
// All arithmetic that decides an inequality uses BigInt, not floats.
// Infinite-order monotonicity is proved in the accompanying reconstruction.
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const dir = __dirname;
const sha = b => crypto.createHash("sha256").update(b).digest("hex");
function gcd(a,b) { a=a<0n?-a:a; b=b<0n?-b:b; while(b) [a,b]=[b,a%b]; return a; }
function q(n,d=1n) { n=BigInt(n); d=BigInt(d); if(d===0n) throw Error("zero"); if(d<0n){n=-n;d=-d;} const g=gcd(n,d); return {n:n/g,d:d/g}; }
const add=(a,b)=>q(a.n*b.d+b.n*a.d,a.d*b.d);
const sub=(a,b)=>q(a.n*b.d-b.n*a.d,a.d*b.d);
const mul=(a,b)=>q(a.n*b.n,a.d*b.d);
const div=(a,b)=>q(a.n*b.d,a.d*b.n);
const pow=(a,n)=>q(a.n**BigInt(n),a.d**BigInt(n));
const lt=(a,b)=>a.n*b.d<b.n*a.d;
const sq=a=>mul(a,a);
const check={};
const bound={};
const piLo=q(314,100), piHi=q(315,100);
const m2lo=add(sq(q(22,100)),sq(q(50,100)));
const m2hi=add(sq(q(23,100)),sq(q(52,100)));
const m6lo=add(sq(q(14,100)),sq(q(28,100)));
const m6hi=add(sq(q(16,100)),sq(q(30,100)));
bound.minusImD2Lower=div(mul(q(16),mul(q(22,100),q(50,100))),mul(mul(q(4),piHi),sq(m2hi)));
bound.ImD6Lower=div(mul(q(16),mul(q(14,100),q(28,100))),mul(mul(q(36),piHi),sq(m6hi)));
bound.absD2Upper=div(q(8),mul(mul(q(4),piLo),m2lo));
bound.absD6Upper=div(q(8),mul(mul(q(36),piLo),m6lo));
check.phase2=lt(q(2,5),bound.minusImD2Lower);
check.phase6=lt(q(2,5),bound.ImD6Lower);
check.modulus2=lt(bound.absD2Upper,q(3));
check.modulus6=lt(bound.absD6Upper,q(3));
bound.initialMeanUpper=mul(q(4),sub(q(529,3029),q(196,1096)));
check.initialMean=lt(bound.initialMeanUpper,q(-1,100));
bound.deltaError=add(q(1,13),q(1,1000));
check.deltaError=lt(bound.deltaError,q(1,8));
bound.regularTailAt127=mul(q(180*137),pow(q(1,7),126));
check.regularTailAt127=lt(bound.regularTailAt127,q(1,1000));
// A_n = 180(n+10)[18/(n-1)]^(n-1), A_(n+1)/A_n < 2*18/n.
check.regularTailDecreases=lt(q(36,127),q(1));
bound.hankel2NLowerAt128=mul(div(q(7),mul(q(8),piHi)),pow(q(128,9),128));
check.hankel2NLower=lt(q(128*128),bound.hankel2NLowerAt128);
// For G_N=(7/(8*pi))(N/9)^N/N^2, G_(N+1)/G_N
// >= (N/9)*(N/(N+1)), so >= 128^2/(9*129)>1.
check.hankel2NRatio=lt(q(1),q(128*128,9*129));
const delta128=add(q(1,256),q(36,128*127));
bound.curvatureRelativeErrorAt128=mul(q(3),add(delta128,mul(add(q(1),delta128),q(1,128*128))));
check.curvatureError=lt(bound.curvatureRelativeErrorAt128,q(3,100));
check.curvatureMargin=lt(q(1,4),sub(q(2,5),q(3,100)));
bound.minusAmin=sub(mul(q(50,100),q(28,100)),mul(q(23,100),q(16,100)));
bound.Bmin=add(mul(q(50,100),q(14,100)),mul(q(22,100),q(28,100)));
bound.determinantLower=div(mul(q(128),mul(bound.minusAmin,bound.Bmin)),mul(mul(q(12),sq(piHi)),sq(mul(m2hi,m6hi))));
check.determinantPositive=lt(q(0),bound.determinantLower);
bound.accelerationCostUpper=div(q(24),bound.determinantLower);
check.accelerationCostLessThan3=lt(bound.accelerationCostUpper,q(3));
const source=path.resolve(dir,"../../input/inbox/MAIN_003/EXACT_SOURCE_CURVATURE_003.json");
const replay=path.join(dir,"EXACT_SOURCE_CURVATURE_REPLAY_004.json");
const sourceHash=sha(fs.readFileSync(source));
const replayHash=sha(fs.readFileSync(replay));
check.replayByteIdentical=sourceHash===replayHash;
const sourceCode=fs.readFileSync(path.resolve(dir,"../../input/inbox/MAIN_003/EXACT_SOURCE_CURVATURE_003.cjs"));
const replayCode=fs.readFileSync(path.join(dir,"EXACT_SOURCE_CURVATURE_REPLAY_004.cjs"));
check.pathOnlyAdaptation=replayCode.equals(Buffer.from(sourceCode.toString().replace("EXACT_SOURCE_CURVATURE_003.json","EXACT_SOURCE_CURVATURE_REPLAY_004.json")));
check.firstReportUnchanged=sha(fs.readFileSync(path.join(dir,"FIRST_REPORT_004.md")))==="9a25cafce21c764be0a0d48e975330a05070c21ff0656a2f4322756b3b6497fa";
if(Object.values(check).some(v=>v!==true)) throw Error(JSON.stringify(check));
const output={kind:"PARTICIPATING_NONAUTHOR_EXACT_ARITHMETIC_CHECK",created_utc:new Date().toISOString(),check,bound,sourceHash,replayHash,scope:"Finite rational margins plus bases of separately proved monotone all-order estimates. No full-system inverse, nonlinear root, independent acceptance of P additions, or terminal certification."};
const target=path.join(dir,"ARITHMETIC_CHECK_004.json");
fs.writeFileSync(target,JSON.stringify(output,(_k,v)=>typeof v==="bigint"?v.toString():v,2)+"\n",{flag:"wx"});
console.log(JSON.stringify({all_pass:true,count:Object.keys(check).length,sourceHash,replayHash,output:path.basename(target)}));
