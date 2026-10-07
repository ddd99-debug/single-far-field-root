// Independent ledger-level validation of the interval cover and asserted signs.
// Does not replace the arithmetic/theorem audit of equator_certificate.cjs.
'use strict';const fs=require('fs'),crypto=require('crypto');
const file=process.argv[2]||'results/c018_topology/T003/authors/B/raw/equator_certificate_v3.jsonl';
const bytes=fs.readFileSync(file),rows=bytes.toString('utf8').trim().split(/\r?\n/).map(JSON.parse),digits=rows[0].digits,S=10n**BigInt(digits);
function parse(s){let neg=s[0]==='-';if(neg)s=s.slice(1);let [whole,frac='']=s.split('.');if(frac.length!==digits)throw Error('noncanonical decimal');let n=BigInt(whole)*S+BigInt(frac);return neg?-n:n;}
let end=S/10n,n=0,maxUpper=null,maxDepth=0;
const names=['y40 negative','y41 less than y40','j40 positive','small endpoint upper bound negative','outer majorant denominator positive','outer endpoint derivative positive'];
for(const name of names){let r=rows.find(r=>r.check===name);if(!r||r.pass!==true)throw Error('missing/failed '+name);}
for(const r of rows){if(!r.cell)continue;n++;if(r.cell!==n)throw Error('cell ordering');const lo=parse(r.lo),hi=parse(r.hi),u=parse(r.upper),cu=parse(r.center_upper),e=parse(r.variation_bound);
 if(lo!==end||hi<=lo)throw Error('gap, overlap or inverted cell');if(u>=0n||e<0n||u!==cu+e)throw Error('bad sign or upper-bound addition');const c=parse(r.center),h=parse(r.radius);if(c<lo||c>hi||h<0n||c-h>lo||c+h<hi)throw Error('whole-cell coverage failure');const expected=(c-lo>hi-c)?c-lo:hi-c;if(h!==expected||c!==(lo+hi)/2n)throw Error('wrong midpoint/radius construction');end=hi;if(maxUpper===null||u>maxUpper)maxUpper=u;maxDepth=Math.max(maxDepth,r.depth);}
if(end!==3999n*S/100n)throw Error('wrong right endpoint');const last=rows.at(-1);if(last.finished!==true||last.accepted!==n||last.maxDepth!==maxDepth)throw Error('inconsistent completion');
console.log(JSON.stringify({check:'interval_cover_and_sign_ledger',pass:true,cells:n,coverage:'[1/10,3999/100]',maxDepth,largest_upper_scaled_integer:maxUpper.toString(),scale:S.toString(),certificate_sha256:crypto.createHash('sha256').update(bytes).digest('hex'),limits:'Checks exact ledger coverage/sign/addition only; mathematical enclosures require the accompanying proof and certificate code.'}));
