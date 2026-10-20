'use strict';
// R_002 evidence preparation: no frozen input is modified.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=path.resolve(__dirname,'../..'),src=path.join(root,'input/inbox/C_001');
const out=path.join(__dirname,'replay_C001');
fs.mkdirSync(out,{recursive:true});
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const original=fs.readFileSync(path.join(src,'endpoint_certificate_001.js'),'utf8');
const exact=fs.readFileSync(path.join(src,'endpoint_exact_decimal_input_001.json'));
const first=fs.readFileSync(path.join(__dirname,'FIRST_REPORT_002.md'));
if(sha(first)!=='ecad871278fbaec7a5fa8e04ce71b3a93a9010e34d24678338e9567d7801202e')throw Error('first report changed');
const manifest=JSON.parse(fs.readFileSync(path.join(src,'FROZEN_MANIFEST.json')));
const carrying=['PERSONAL_CONSTRUCTION_001.md','endpoint_certificate_001.js','endpoint_exact_decimal_input_001.json','endpoint_certificate_output_001.json'];
const sourceChecks=carrying.map(name=>{const b=fs.readFileSync(path.join(src,name)),m=manifest.files.find(x=>x.path===name);if(!m||sha(b)!==m.sha256||b.length!==m.bytes)throw Error('frozen source mismatch '+name);return {path:'input/inbox/C_001/'+name,sha256:sha(b),bytes:b.length,manifest_match:true};});
function newFile(name,b){const p=path.join(out,name);if(fs.existsSync(p))throw Error('refusing overwrite '+name);fs.writeFileSync(p,b);}
const plain=original.replace("'endpoint_certificate_output_001.json'","'replay_output_002.json'");
if(plain===original||plain.replace("'replay_output_002.json'","'endpoint_certificate_output_001.json'")!==original)throw Error('path-only transformation');
newFile('endpoint_exact_decimal_input_001.json',exact);
newFile('replay_certificate_002.js',plain);
const hooks=String.raw`
// Reviewer instrumentation: assertions only; original computed values are returned.
const audit={square_calls:0,decimal_calls:0,hankel_calls:0,min_hankel_argument:Infinity,max_hankel_argument:0,max_hankel_order:0};
function exactFloat(x){
 if(!Number.isFinite(x))throw Error('nonfinite exactFloat');
 const b=new ArrayBuffer(8),v=new DataView(b);v.setFloat64(0,x);const bits=v.getBigUint64(0),sgn=(bits>>63n)?-1n:1n,e=Number((bits>>52n)&2047n),f=bits&((1n<<52n)-1n);
 const n=sgn*(e===0?f:(1n<<52n)+f),shift=e===0?-1074:e-1075;
 return shift>=0?[n<<BigInt(shift),1n]:[n,1n<<BigInt(-shift)];
}
function cmp(a,b){const z=a[0]*b[1]-b[0]*a[1];return z<0n?-1:z>0n?1:0;}
function exactDecimal(s){const neg=s.startsWith('-'),p=s.replace('-','').split('.');return [(neg?-1n:1n)*BigInt(p.join('')),10n**BigInt((p[1]||'').length)];}
function dec(s){
 const r=decOriginal(s),v=exactDecimal(s),p=s.replace('-','').split('.'),n=BigInt(p.join('')),d=v[1];
 if(cmp(exactFloat(Number(n)),[n,1n])!==0||cmp(exactFloat(10**((p[1]||'').length)),[d,1n])!==0)throw Error('decimal conversion not exact');
 if(cmp(exactFloat(r[0]),v)>0||cmp(exactFloat(r[1]),v)<0)throw Error('rational escaped interval');
 audit.decimal_calls++;return r;
}
function sq(a){
 for(const x of [a[0],a[1],abs(a)])if(!Number.isFinite(x)||!Object.is(x**2,x*x))throw Error('runtime power differs from square multiplication');
 audit.square_calls++;return sqOriginal(a);
}
`;
let checked=original.replace("'use strict';","'use strict';\n"+hooks)
 .replace('function dec(s){','function decOriginal(s){');
// The first replacement above would rename the hook; rename the original via its unique body instead.
checked=original.replace('function dec(s){let [a,b=','function decOriginal(s){let [a,b=')
 .replace('function sq(a){if(a[0]<=0','function sqOriginal(a){if(a[0]<=0')
 .replace("'use strict';","'use strict';\n"+hooks)
 .replace('function hankel(N,x){',`function hankel(N,x){
 if(!Number.isInteger(N)||N<0||N>27||!(x[0]>0)||!(x[1]<4.56))throw Error('series-tail domain failed');
 audit.hankel_calls++;audit.min_hankel_argument=Math.min(audit.min_hankel_argument,x[0]);audit.max_hankel_argument=Math.max(audit.max_hankel_argument,x[1]);audit.max_hankel_order=Math.max(audit.max_hankel_order,N);`)
 .replace("'endpoint_certificate_output_001.json'","'instrumented_output_002.json'");
checked+=String.raw`
fs.writeFileSync(path.join(dir,'arithmetic_assertions_002.json'),JSON.stringify({at_utc:new Date().toISOString(),status:'ALL_ASSERTIONS_PASSED',node:process.version,v8:process.versions.v8,...audit,scope:'Every sq invocation checked against multiplication; every parsed decimal checked by independent BigInt rational comparison; every Hankel argument/order checked against proved tail domain. Assertions do not change returned intervals.'},null,2));
`;
if(!checked.includes('function decOriginal(s){let [a,b=')||!checked.includes('function sqOriginal(a){if'))throw Error('hook insertion failed');
newFile('instrumented_certificate_002.js',checked);
const prep={at_utc:new Date().toISOString(),first_report_sha256:sha(first),first_report_frozen_before_coordinator:true,coordinator_notes_read_after_first_report:true,frozen_source_checks:sourceChecks,plain_replay:{path:'replay_certificate_002.js',sha256:sha(plain),change:'output basename only',numeric_source_unchanged:true},instrumented_replay:{path:'instrumented_certificate_002.js',sha256:sha(checked),change:'assertions and counters plus distinct output basename; no numerical repair'},exact_input_sha256:sha(exact),node:process.version,v8:process.versions.v8,root:path.relative(root,out),N:16384};
newFile('PREPARATION_RECEIPT_002.json',JSON.stringify(prep,null,2));
console.log(JSON.stringify(prep,null,2));
