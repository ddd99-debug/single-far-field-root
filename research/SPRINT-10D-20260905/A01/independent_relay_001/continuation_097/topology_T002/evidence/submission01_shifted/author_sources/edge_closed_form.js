// Closed finite symbolic-in-N formula, independently checked against the derived operator.
// Exact rational polynomial arithmetic; no physical mode truncation.
'use strict';
const {Rat,C,V}=require('./edge_compatibility_general.js');
const D=p=>p.psi().psi().add(p.scale(new Rat(1,4)));
const E=p=>D(p).add(V('L').mul(p));
const rows=[];
for(let j=0;j<13;j++){
 const N=2+4*j,M=(N+1)*(N+3),b=V('b'),v=V('v'),s=V('s'),A=V('A0');
 const c=b.sub(C(1)),d=C(1).sub(b.scale(3));
 const e=C(-11,8).add(b.scale(new Rat(15,2))).sub(b.mul(b).scale(2));
 const f=C(15,8).sub(b.scale(new Rat(35,2))).add(b.mul(b).scale(15));
 const B1=c.mul(A).scale(new Rat(N,2)),q2=E(A).scale(new Rat(-1,4*(N+1)));
 const B2=d.add(c.mul(c).scale(new Rat(N-1,2))).mul(A).scale(new Rat(N,4));
 const alpha=D(A).sub(E(B1)).scale(new Rat(1,4*(N+2)));
 const beta=D(A).scale(new Rat(1,8*(N+1)));
 const B3=A.mul(e.scale(N).add(c.mul(d).scale(N*(N-1))).add(c.mul(c).mul(c).scale(new Rat(N*(N-1)*(N-2),12))))
  .add(B1.mul(c.mul(c)).scale(new Rat(N*(N+1),2))).sub(c.mul(B2).scale(2*(N+2)))
  .add(c.mul(q2).scale(2*N)).sub(alpha.scale(4)).add(beta.scale(4)).scale(new Rat(1,4));
 const traceQ=E(B2).neg().add(D(B1)).sub(D(A).scale(new Rat(3,4))).scale(new Rat(-2,N+3))
  .add(D(A).scale(new Rat(-1,2*(N+1))));
 const residual=traceQ
  .add(A.mul(f.scale(N).add(c.mul(e).add(d.mul(d).scale(new Rat(1,2))).scale(N*(N-1)))
    .add(c.mul(c).mul(d).scale(new Rat(N*(N-1)*(N-2),4)))))
  .add(B1.mul(c.mul(d).scale(N*(N+1)).add(c.mul(c).mul(c).scale(new Rat(N*(N+1)*(N-1),6)))))
  .sub(d.mul(B2).scale(2*(N+2))).add(q2.mul(d.scale(2*N).add(c.mul(c).scale(N*(N+1)))))
  .sub(c.mul(B3).scale(4*(N+3))).add(c.mul(alpha.scale(-4).add(beta.scale(4*(N+1)))));
 const pot=V('L').mul(C(1).sub(b).add(b.mul(b).scale(2))).sub(C(M,8)).add(b.scale(new Rat(1,4)))
  .add(b.mul(b).scale(new Rat((N+2)*(N+2),2))).sub(b.mul(b).mul(b).scale(5*M))
  .sub(b.mul(b).mul(b).mul(b).scale(2*M)).add(v.mul(v).scale(new Rat(N*N-1,2)))
  .sub(C(1).add(b.scale(4)).mul(s).scale(new Rat(N+1,2)));
 const op=b.mul(C(1).add(b.scale(2))).mul(V('A2'))
  .sub(C(1).add(b.scale(4)).mul(v).mul(V('A1')).scale(N+1)).add(pot.mul(A));
 const diff=residual.sub(op.scale(new Rat(N,M)));
 rows.push({N,identity_verified:diff.m.size===0,difference:diff.str()});
}
if(rows.some(r=>!r.identity_verified))process.exitCode=1;
console.log(JSON.stringify({method:'exact closed-form coefficient reconstruction from the full harmonic recurrence',checks:rows,
scope:'The arbitrary-N certificate requires the denominator and degree proof in JET_COMPATIBILITY.md; finite physical modes are not used.'},null,2));

