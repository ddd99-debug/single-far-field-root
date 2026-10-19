// Exact finite sextic classification. No scan and no re-execution of coordinator certificates.
// Uses only two specified real-root brackets, known certified complex-root enclosure,
// and Vieta's identities to enclose the remaining conjugate pair.
const fs=require('fs'),crypto=require('crypto');
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){const t=a%b;a=b;b=t;}return a;};
class F{
 constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error('zero denominator');if(d<0n){n=-n;d=-d;}const g=gcd(n,d);this.n=n/g;this.d=d/g;}
 static of(x){if(x instanceof F)return x;const p=String(x).split('/');return new F(p[0],p[1]||1);}
 add(y){y=F.of(y);return new F(this.n*y.d+y.n*this.d,this.d*y.d);}
 neg(){return new F(-this.n,this.d);}
 sub(y){return this.add(F.of(y).neg());}
 mul(y){y=F.of(y);return new F(this.n*y.n,this.d*y.d);}
 div(y){y=F.of(y);return new F(this.n*y.d,this.d*y.n);}
 pow(k){return new F(this.n**BigInt(k),this.d**BigInt(k));}
 cmp(y){y=F.of(y);const z=this.n*y.d-y.n*this.d;return z<0n?-1:z>0n?1:0;}
 toJSON(){return this.n+'/'+this.d;}
}
const f=x=>F.of(x),poly=x=>f(3).mul(x.pow(6)).sub(f(3).mul(x.pow(4))).add(f(14).mul(x.pow(3))).sub(f(6).mul(x.pow(2))).add(10);
const checks=[],assert=(name,condition,data)=>{checks.push({name,pass:condition,...data});if(!condition)throw Error(name);};
const root1=[f('-76/100'),f('-75/100')],root2=[f('-193/100'),f('-192/100')];
const values=[...root1,...root2].map(x=>({x,p:poly(x)}));
assert('first_real_bracket',values[0].p.cmp(0)<0&&values[1].p.cmp(0)>0,{values:values.slice(0,2)});
assert('second_real_bracket',values[2].p.cmp(0)>0&&values[3].p.cmp(0)<0,{values:values.slice(2)});
const positiveLower=f(10).sub('4/9').sub('8/49');
assert('positive_axis_lower',positiveLower.cmp(0)>0,{lower:positiveLower});
const certPath='results/c150/coordinator/SYMMETRIC_ENDPOINT_CERTIFICATE_001.json';
const cert=JSON.parse(fs.readFileSync(certPath,'utf8'));
const pr=f(cert.v_center[0]),qi=f(cert.v_center[1]),rad=f(cert.v_radius);
const prL=pr.sub(rad),prH=pr.add(rad),qiL=qi.sub(rad),qiH=qi.add(rad);
assert('known_pair_positive_rectangle',prL.cmp(0)>0&&qiL.cmp(0)>0,{prL,prH,qiL,qiH});
const knownModL=prL.pow(2).add(qiL.pow(2)),knownModH=prH.pow(2).add(qiH.pow(2));
// Sum of all sextic roots is zero; product is 10/3.
const pL=root1[1].add(root2[1]).neg().div(2).sub(prH);
const pH=root1[0].add(root2[0]).neg().div(2).sub(prL);
const realProductL=root1[1].mul(root2[1]),realProductH=root1[0].mul(root2[0]);
const modL=f('10/3').div(realProductH.mul(knownModH)),modH=f('10/3').div(realProductL.mul(knownModL));
const q2L=modL.sub(pH.pow(2)),q2H=modH.sub(pL.pow(2));
assert('other_pair_real_part_positive',pL.cmp(0)>0,{pL,pH});
assert('other_pair_imaginary_part_exceeds_one',q2L.cmp(1)>0,{q2L,q2H});
// For z=p+i q, g(z)=(z-1)/(z^3+2).
// Re numerator = p^4-p^3+2p-2+3p q^2-q^4.
// Im numerator/q = -2p^3+3p^2+2-(2p+1)q^2.
const reUpper=pH.pow(4).sub(pL.pow(3)).add(pH.mul(2)).sub(2).add(pH.mul(q2H).mul(3)).sub(q2L.pow(2));
const imUpper=pL.pow(3).mul(-2).add(pH.pow(2).mul(3)).add(2).sub(pL.mul(2).add(1).mul(q2L));
const denImFactorUpper=pH.pow(2).mul(3).sub(q2L);
assert('other_g_real_negative',reUpper.cmp(0)<0,{re_numerator_upper:reUpper});
assert('other_g_imaginary_negative',imUpper.cmp(0)<0,{im_numerator_div_q_upper:imUpper});
assert('other_g_denominator_nonzero',denImFactorUpper.cmp(0)<0,{imag_denominator_div_q_upper:denImFactorUpper});
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const out={status:'EXACT_RATIONAL_FINITE_CHECK',scope:'Balanced-direction residual sextic classification only; coordinator root and curvature calculations not duplicated',specified_brackets:[root1,root2],known_root_dependency:{path:certPath,sha256:sha(fs.readFileSync(certPath)),used:'Certified one complex root in the displayed disk only'},other_pair:{real_interval:[pL,pH],imaginary_square_interval:[q2L,q2H]},checks,all_checks_pass:checks.every(c=>c.pass),analytic_steps_required:['Two sign-changing brackets and strict monotonicity of (3w^4-2w^2-7w-2)/w^2 give exactly two negative real roots','The positive-axis lower bound is proved by minimizing 3v^6-3v^4 and 14v^3-6v^2 separately','The known complex pair and the remaining pair exhaust degree six','Vieta bounds and quadrant of g imply Re[(1-v)x]<0 for the square root with Re x>0; the other root has Re(vx)<0','No same-data or ambient-field assertion follows from this calculation alone']};
fs.writeFileSync('results/c150/BALANCED_RESIDUAL_VIETA_CHECK.json',JSON.stringify(out,null,2)+'\n');
console.log(JSON.stringify(out,null,2));
