(() => {
"use strict";
// R1 exact rational identity audit: no floating point, no PDE or spectral solve.
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(d===0n)throw Error("zero denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]};
const qa=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const qm=(a,b)=>Q(a[0]*b[0],a[1]*b[1]);
const qs=a=>a[1]===1n?String(a[0]):String(a[0])+"/"+String(a[1]);
const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
function add(a,b){const c={...a};for(const k in b)c[k]=qa(c[k]||Q(0),b[k]);for(const k in c)if(c[k][0]===0n)delete c[k];return c}
function scale(a,c){const b={};for(const k in a){const v=qm(a[k],c);if(v[0])b[k]=v}return b}
function mul(a,b){let c={};for(const k in a)for(const l in b){const x=k.split(",").map(Number),y=l.split(",").map(Number);const key=x.map((v,i)=>v+y[i]).join(",");c[key]=qa(c[key]||Q(0),qm(a[k],b[l]));}return add(c,{})}
function pow(a,n,dim){let c={[[...Array(dim)].map(()=>0).join(",")]:Q(1)};for(let i=0;i<n;i++)c=mul(c,a);return c}
function same(a,b){return JSON.stringify(Object.keys(a).sort().map(k=>[k,qs(a[k])]))===JSON.stringify(Object.keys(b).sort().map(k=>[k,qs(b[k])]))}
function assert(b,message){if(!b)throw Error(message)}
const one={"0,0":Q(1)},s={"1,0":Q(1)},p={"0,1":Q(1)},zero={};
function rTimes(c){return [scale(mul(p,c[1]),Q(-1)),add(c[0],mul(s,c[1]))]}
function next(cur,prev,l){const r2=rTimes(rTimes(prev));return [0,1].map(i=>add(scale(cur[i],Q(2*l+1)),scale(r2[i],Q(-1))))}
const A=[[one,zero],[one,zero]],B=[[zero,zero],[zero,scale(one,Q(-1))]];
for(let l=1;l<6;l++){A.push(next(A[l],A[l-1],l));B.push(next(B[l],B[l-1],l))}
const s2={"0":Q(15),"1":Q(7),"2":Q(2,5)};
function subst(poly){let c={};for(const key in poly){const [u,v]=key.split(",").map(Number);assert(u%2===0,"unexpected odd s degree");c=add(c,mul(pow(s2,u/2,1),{[v]:poly[key]}))}return c}
const expected=[[],[Q(1)],[Q(9),Q(3)],[],[-4725,-3150,-600,-32].map(v=>Q(v)),[-382725,-255150,-48195,-2457].map(v=>Q(v)).concat([Q(-9,5)]),[-39293100,-23856525,-3206385,163863].map(v=>Q(v)).concat([Q(189126,5),Q(5901,5)])];
const qOutput=[];
for(let l=0;l<=6;l++){
const q=subst(add(mul(A[l][1],B[l][0]),scale(mul(B[l][1],A[l][0]),Q(-1))));
const want=Object.fromEntries(expected[l].map((v,i)=>[String(i),v]));
assert(same(q,want),"Q"+l+" mismatch");
qOutput.push({l,Q_coefficients_ascending_p:expected[l].map(qs),matches:true});
}
const bound=qa(qa(qm(Q(163863),Q(5)),qm(Q(189126,5),Q(25))),qm(Q(5901,5),Q(125)));
assert(eq(bound,Q(1912470))&&bound[0]<3206385n,"Q6 bound mismatch");
const x={"1":Q(1)},P=[{"0":Q(1)},x];
for(let l=1;l<4;l++)P.push(scale(add(scale(mul(x,P[l]),Q(2*l+1)),scale(P[l-1],Q(-l))),Q(1,l+1)));
function diff(a){const b={};for(const k in a)if(Number(k)>0)b[Number(k)-1]=qm(a[k],Q(k));return b}
function integ(a){let q=Q(0);for(const k in a)if(Number(k)%2===0)q=qa(q,qm(a[k],Q(2,Number(k)+1)));return q}
const w={"1":Q(1),"3":Q(-1)};
const integrals={
"mu(1-mu^2)(mu P3'-P3)":integ(mul(w,add(mul(x,diff(P[3])),scale(P[3],Q(-1))))),
"mu(1-mu^2)P2'":integ(mul(w,diff(P[2]))),
"mu(1-mu^2)P4'":integ(mul(w,diff(P[4]))),
"mu P3 P2":integ(mul(x,mul(P[3],P[2]))),
"mu P3 P4":integ(mul(x,mul(P[3],P[4]))),
"mu P1":integ(mul(x,P[1])),
"P1 P3":integ(mul(P[1],P[3])),
"P1 P3^2":integ(mul(P[1],mul(P[3],P[3]))),
"P3^3":integ(mul(P[3],mul(P[3],P[3]))),
"mu(1-mu^2)P3'":integ(mul(w,diff(P[3])))
};
const wants=[Q(4,7),Q(4,5),Q(0),Q(6,35),Q(8,63),Q(2,3),Q(0),Q(0),Q(0),Q(0)];
Object.values(integrals).forEach((v,i)=>assert(eq(v,wants[i]),"angular integral "+i+" mismatch"));
assert(same(mul(x,P[3]),add(scale(P[2],Q(3,7)),scale(P[4],Q(4,7)))),"mu P3 product mismatch");
return {arithmetic:"BigInt reduced rational arithmetic; finite polynomial recurrences only",Q0_to_Q6:qOutput,Q6_positive_part_over_p_squared_bound:qs(bound),angular_integrals:Object.fromEntries(Object.entries(integrals).map(([k,v])=>[k,qs(v)])),mu_P3_product_identity:true,all_assertions_passed:true,limits:"No floating-point arithmetic in coefficients/integrals, no scattering solve, no eigenvalue computation, no service call. Integer indices use JavaScript Number."};
})()
