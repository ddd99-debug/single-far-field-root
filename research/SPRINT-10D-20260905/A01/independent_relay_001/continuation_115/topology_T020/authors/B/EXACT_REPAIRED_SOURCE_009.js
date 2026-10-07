// Exact sparse-polynomial/rational check of the repaired actual source factors.
// Executed in the functions JavaScript runtime; no external modules or numbers
// representing a physical state. Variables: t0,q,z,U,Z,C,D,e.
const names=["t0","q","z","U","Z","C","D","e"], n=names.length;
const key=e=>e.join(",");
const mono=(i,c=1n)=>{const e=Array(n).fill(0); if(i>=0)e[i]=1; return new Map([[key(e),c]]);};
const zero=()=>new Map();
const add=(a,b)=>{const o=new Map(a);for(const [k,v]of b){const x=(o.get(k)||0n)+v;if(x===0n)o.delete(k);else o.set(k,x);}return o;};
const neg=a=>new Map([...a].map(([k,v])=>[k,-v]));
const mul=(a,b)=>{let o=zero();for(const [ka,va]of a)for(const[kb,vb]of b){const aa=ka.split(",").map(Number),bb=kb.split(",").map(Number);o=add(o,new Map([[key(aa.map((x,i)=>x+bb[i])),va*vb]]));}return o;};
const one=mono(-1), r=a=>({a,b:one}), cn=i=>r(i===0?zero():mono(-1,BigInt(i))), v=i=>r(mono(i));
const ra=(x,y)=>({a:add(mul(x.a,y.b),mul(y.a,x.b)),b:mul(x.b,y.b)});
const rn=x=>({a:neg(x.a),b:x.b}), rs=(x,y)=>ra(x,rn(y));
const rm=(x,y)=>({a:mul(x.a,y.a),b:mul(x.b,y.b)});
const rd=(x,y)=>{if(y.a.size===0)throw Error("zero denominator");return{a:mul(x.a,y.b),b:mul(x.b,y.a)};};
const pow=(x,k)=>{let y=cn(1);while(k--)y=rm(y,x);return y;};
const eq=(x,y)=>add(mul(x.a,y.b),neg(mul(y.a,x.b))).size===0;
const sub=(x,vals)=>{const pp=p=>{let o=cn(0);for(const[k,c]of p){let a=r(mono(-1,c));const ex=k.split(",").map(Number);for(let i=0;i<n;i++)a=rm(a,pow(vals[i]||v(i),ex[i]));o=ra(o,a);}return o;};return rd(pp(x.a),pp(x.b));};
const [t0,q,z,U,Z,C,D,e]=names.map((_,i)=>v(i));
const d=rs(cn(1),t0), den=ra(d,q), t=rd(q,den);
const beta=rd(cn(1),den), old=rd(d,den);
const wr=ra(t0,rd(z,d)), wi=rn(rm(rm(t0,C),z));
const zz=ra(Z,rm(U,z));
const m=rs(cn(1),t), hc=rm(m,zz);
const pr=rm(t,rd(wr,q)), pi=rm(t,rd(wi,q));
const checks={
 raw_m:eq(m,rm(beta,d)),
 raw_h:eq(hc,rm(rm(beta,d),zz)),
 raw_plane_real:eq(pr,rm(beta,wr)),
 raw_plane_imag:eq(pi,rm(beta,wi)),
 correct_anchor_beta:eq(sub(beta,{1:t0,2:cn(0)}),cn(1)),
 wrong_anchor_beta_equals_one_minus_t0:eq(sub(old,{1:t0,2:cn(0)}),d),
 wrong_m_defect:eq(rs(m,rm(old,d)),rd(rm(t0,d),den)),
 wrong_plane_real_defect:eq(rs(pr,rm(old,wr)),rd(rm(t0,wr),den)),
 C_zero_beta:eq(rd(cn(1),ra(d,ra(t0,rd(z,d)))),rd(cn(1),ra(cn(1),rd(z,d)))),
 C_zero_radicand_perfect_square:eq(sub(ra(pow(wr,2),pow(wi,2)),{5:cn(0)}),pow(wr,2)),
 beta_z_endpoint:eq(sub(rd(cn(1),ra(rm(d,e),D)),{7:cn(0)}),rd(cn(1),D)),
 auxiliary_h_endpoint:eq(sub(rd(rm(d,ra(U,rm(Z,e))),ra(rm(d,e),D)),{7:cn(0)}),rd(rm(d,U),D))
};
const result={scope:"Exact rational identities of the repaired physical/raw source; no PDE or useful finite-return bound",formal_assumptions:"0<t0<1; q=|w| on real path; D>0 for endpoint; no numeric anchor",checks,all_pass:Object.values(checks).every(Boolean),rejected_old_factor:"old beta=(1-t0)/(1-t0+q); raw m defect=t0(1-t0)/(1-t0+q)",verified_factor:"beta=1/(1-t0+q)",endpoint:"beta*z -> 1/D; (1-t)*u -> (1-t0)*U/D"};
if(!result.all_pass)throw Error(JSON.stringify(result));
return result;
