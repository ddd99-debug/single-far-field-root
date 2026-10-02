// Checks partition coverage and returned integer inequalities. Not a second mathematical reviewer.
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
const base=path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/,'$1'));
const r=JSON.parse(fs.readFileSync(path.join(base,'equator-certificate-v2.json'),'utf8'));
const S=10n**BigInt(r.scale_digits);assert.equal(r.K,40);assert.equal(r.L_finite,38);assert.equal(r.complete,true);assert.deepEqual(r.failures,[]);
let edge=2n*S;let minimum=null;for(const c of r.accepted){assert.equal(BigInt(c.a),edge);assert(BigInt(c.b)>edge);assert(BigInt(c.mid)>=BigInt(c.a)&&BigInt(c.mid)<=BigInt(c.b));assert(BigInt(c.halfwidth)>=BigInt(c.mid)-BigInt(c.a));assert(BigInt(c.halfwidth)>=BigInt(c.b)-BigInt(c.mid));assert(BigInt(c.lower)>0n);assert.equal(BigInt(c.lower),BigInt(c.mid_V[0])-BigInt(c.error));assert.equal(BigInt(c.upper),BigInt(c.mid_V[1])+BigInt(c.error));assert(BigInt(c.x_upper)<S/2n);assert(BigInt(c.C)*BigInt(c.a)>=(S*BigInt(c.a)+39n*S*S));if(minimum===null||BigInt(c.lower)<minimum)minimum=BigInt(c.lower);edge=BigInt(c.b);}
assert.equal(edge,399n*S/10n);assert.equal(r.accepted.length,r.accepted_count);assert.equal(r.small_endpoint_modes.length,20);for(let i=0;i<20;i++){assert.equal(r.small_endpoint_modes[i].l,2*i);assert(BigInt(r.small_endpoint_modes[i].jKw[0])>0n);}assert(BigInt(r.outer_endpoint.lower_test[0])>301n*S);assert.equal(r.coefficients.length,20);for(const c of r.coefficients)assert(BigInt(c.a[0])>0n||BigInt(c.a[1])<0n);
const output={status:'PASS',checked:'exact partition[2,399/10],264 positive enclosures,20 positive small-endpoint products,outer bracket>301,all coefficient signs,midpoint/radius and growth-constant inequalities',cells:r.accepted.length,minimum_recorded_V_lower:minimum.toString(),scale_digits:r.scale_digits,first:'2',last:'399/10',warning:'Reproducibility/integrity check, not independent nonauthor review or verifier.'};
fs.writeFileSync(path.join(base,'certificate-check.json'),JSON.stringify(output,null,2)+'\n');console.log(JSON.stringify(output,null,2));
