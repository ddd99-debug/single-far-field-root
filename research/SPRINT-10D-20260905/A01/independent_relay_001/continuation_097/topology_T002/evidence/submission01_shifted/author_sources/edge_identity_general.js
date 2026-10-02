// Independent harmonic-basis recurrence for W=sqrt(1+T)U.
// Exact algebra, with a polynomial-degree bound stated in JET_COMPATIBILITY.md.
'use strict';
const {Rat,Poly,C,V,zero,sadd,smul,spow,scomp,choose,geometry}=require('./edge_compatibility_general.js');
const ratio={ '-4':0,'-3':new Rat(1,2),'-2':1,'-1':1,'0':0,'1':-2,'2':-4,'3':-4,'4':0};
function basis(){return new Map();}
function addTerm(b,s,m,c){let key=`${s},${m}`;let q=(b.get(key)||zero()).add(c);if(q.m.size)b.set(key,q);else b.delete(key);return b;}
function plus(a,b){let r=new Map(a);for(let[k,v]of b){let[s,m]=k.split(',').map(Number);addTerm(r,s,m,v);}return r;}
function scale(a,q){return new Map([...a].map(([k,c])=>[k,c.scale(q)]));}
function multT(a){let r=basis();for(let[k,c]of a){let[s,m]=k.split(',').map(Number);if(m===0)addTerm(r,s,1,c);else{addTerm(r,s,m+1,c.scale(new Rat(1,2)));addTerm(r,s+1,m-1,c.scale(new Rat(1,2)));}}return r;}
function invDelta(a){let r=basis();for(let[k,c]of a){let[s,m]=k.split(',').map(Number);addTerm(r,s+1,m,c.scale(new Rat(1,4*(s+1)*(m+s+1))));}return r;}
function opD(a){return new Map([...a].map(([k,c])=>[k,c.psi().psi().add(c.scale(new Rat(1,4)))]));}
function opL(a){return new Map([...a].map(([k,c])=>[k,c.mul(V('L'))]));}
function wallCoeff(a,N,total){
  let delta=geometry(5).slice(1);delta[0]=delta[0].sub(C(1));let r=zero();
  for(let[k,c]of a){let[s,m]=k.split(',').map(Number),gap=total-m-2*s;if(gap<0)continue;
    let hm=[];for(let j=0;j<=gap;j++){let bin=j<=m?choose(m,j):0n;let h=ratio[String(m-j-N)];if(h===undefined&&bin!==0n)throw Error('ratio range');hm[j]=C(bin).scale(h===undefined?new Rat(0):h);}
    let radial=spow([C(2),C(2),C(1)],s,gap);
    let composed=scomp(smul(radial,hm,gap),delta,gap);
    r=r.add((composed[gap]||zero()).mul(c));
  }return r;
}
function recurrence(N){let ws={};ws[N]=addTerm(basis(),0,N,V('A0'));let checkpoints=[];
  for(let degree=N+1;degree<=N+4;degree++){
    let forcing=basis();
    for(let h=N;h<=degree-2;h++){
      let r=degree-2-h,q=opD(ws[h]);for(let j=0;j<r;j++)q=multT(q);
      forcing=plus(forcing,scale(q,(r%2?-1:1)*(-r-1)));
      if(r===0)forcing=plus(forcing,scale(opL(ws[h]),-1));
    }
    let current=invDelta(forcing),bc=wallCoeff(current,N,degree);
    for(let h=N;h<degree;h++)bc=bc.add(wallCoeff(ws[h],N,degree));
    const trace=ratio[String(degree-N)];
    if(trace!==0){let rr=trace instanceof Rat?trace:new Rat(trace);addTerm(current,0,degree,bc.scale(new Rat(-rr.d,rr.n)));}
    else return {N,compatibility_over_h:bc};
    ws[degree]=current;
  }
}
function expected(N){
  let b=V('b'),v=V('v'),L=V('L'),A=V('A0'),A1=V('A1'),A2=V('A2');
  let M=(N+1)*(N+3);
  let p=b.mul(C(1).add(b.scale(2))).mul(A2)
    .sub(C(N+1).mul(C(1).add(b.scale(4))).mul(v).mul(A1));
  let pot=L.mul(C(1).sub(b).add(b.mul(b).scale(2)))
    .sub(C(M,8)).add(b.scale(new Rat(1,4)))
    .add(b.mul(b).scale(new Rat((N+2)*(N+2),2)))
    .sub(b.mul(b).mul(b).scale(5*M)).sub(b.mul(b).mul(b).mul(b).scale(2*M))
    .add(v.mul(v).scale(new Rat(N*N-1,2))).sub(C(1).add(b.scale(4)).mul(V('s')).scale(new Rat(N+1,2)));
  return p.add(pot.mul(A));
}
const rows=[];
for(let j=0;j<13;j++){
  const N=2+4*j,r=recurrence(N),e=expected(N);
  // The earlier Cartesian elimination residual is minus the boundary residual.
  const predicted=e.scale(new Rat(N,(N+1)*(N+3)));
  const difference=r.compatibility_over_h.sub(predicted);
  rows.push({N,identity_verified:difference.m.size===0,difference:difference.str(),...(j===0?{compatibility_over_h:r.compatibility_over_h.str(),normalized_operator:e.str()}:{})});
}
if(rows.some(r=>!r.identity_verified))process.exitCode=1;
console.log(JSON.stringify({method:'independent harmonic-basis exact rational polynomial algebra',checks:rows,
  interpolation_bound:'After dividing h_(N-1)(1), denominators divide (N+1)(N+2)(N+3); clearing them gives degree at most 12 in N (conservative bound). Thirteen distinct samples certify the universal coefficient identity on N=2 mod4.',
  scope:'Necessary first resonant wall compatibility for every leading degree, not sufficient for an actual scattering field'},null,2));

