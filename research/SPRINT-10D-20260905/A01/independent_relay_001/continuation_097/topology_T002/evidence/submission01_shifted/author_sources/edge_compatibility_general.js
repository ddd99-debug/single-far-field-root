// Exact formal jet calculation. No floating-point scattering or external modules.
// b(psi) is arbitrary; v=b', s=b'', t=b''', u=b''''; L=(ka)^2.
// General psi differentiation retains independent b derivatives through order four. Ai denotes ith derivative of A.
'use strict';
class Rat {
  constructor(n,d=1n) { n=BigInt(n); d=BigInt(d); if(d===0n)throw Error('zero denominator'); if(d<0n){n=-n;d=-d;} let a=n<0n?-n:n,bb=d; while(bb){let c=a%bb;a=bb;bb=c;} this.n=n/a;this.d=d/a; }
  add(x){return new Rat(this.n*x.d+x.n*this.d,this.d*x.d);}
  mul(x){return new Rat(this.n*x.n,this.d*x.d);}
  neg(){return new Rat(-this.n,this.d);}
  div(x){return new Rat(this.n*x.d,this.d*x.n);}
  str(){return this.d===1n?`${this.n}`:`${this.n}/${this.d}`;}
}
const vars=['b','v','L','s','t','u',...Array.from({length:10},(_,j)=>`A${j}`)];
const zkey=()=>Array(vars.length).fill(0);
class Poly {
  constructor(map=new Map()){this.m=map;}
  static c(n,d=1){let q=new Rat(n,d);return q.n===0n?new Poly():new Poly(new Map([[zkey().join(','),q]]));}
  static variable(name){let e=zkey();e[vars.indexOf(name)]=1;return new Poly(new Map([[e.join(','),new Rat(1)]]));}
  add(x){let r=new Map(this.m);for(let[k,a]of x.m){let v=(r.get(k)||new Rat(0)).add(a);if(v.n===0n)r.delete(k);else r.set(k,v);}return new Poly(r);}
  neg(){return new Poly(new Map([...this.m].map(([k,a])=>[k,a.neg()])));}
  sub(x){return this.add(x.neg());}
  mul(x){let r=new Poly();for(let[k,a]of this.m)for(let[l,b]of x.m){let ee=k.split(',').map(Number),ff=l.split(',').map(Number);let kk=ee.map((v,j)=>v+ff[j]).join(',');let val=(r.m.get(kk)||new Rat(0)).add(a.mul(b));if(val.n===0n)r.m.delete(kk);else r.m.set(kk,val);}return r;}
  scale(q){q=q instanceof Rat?q:new Rat(q);return new Poly(new Map([...this.m].map(([k,a])=>[k,a.mul(q)]).filter(([k,a])=>a.n!==0n)));}
  derivative(index){let r=new Map();for(let[k,a]of this.m){let e=k.split(',').map(Number),v=e[index];if(v){e[index]--;r.set(e.join(','),a.mul(new Rat(v)));}}return new Poly(r);}
  psi(){let r=this.derivative(0).mul(Poly.variable('v')).add(this.derivative(1).mul(Poly.variable('s'))).add(this.derivative(3).mul(Poly.variable('t'))).add(this.derivative(4).mul(Poly.variable('u')));for(let j=0;j<9;j++)r=r.add(this.derivative(j+6).mul(Poly.variable(`A${j+1}`)));return r;}
  str(){if(!this.m.size)return '0';return [...this.m].sort(([a],[b])=>a.localeCompare(b)).map(([k,c])=>{let e=k.split(',').map(Number);let term=e.map((v,j)=>v===0?'':v===1?vars[j]:`${vars[j]}^${v}`).filter(Boolean).join('*');return `${c.str()}${term?'*'+term:''}`;}).join(' + ');}
}
const C=(n,d=1)=>Poly.c(n,d), V=n=>Poly.variable(n), zero=()=>new Poly();
function sadd(a,b,M){return Array.from({length:M+1},(_,i)=>(a[i]||zero()).add(b[i]||zero()));}
function smul(a,b,M){let r=Array.from({length:M+1},zero);for(let i=0;i<=M;i++)if(a[i])for(let j=0;j+i<=M;j++)if(b[j])r[i+j]=r[i+j].add(a[i].mul(b[j]));return r;}
function spow(a,n,M){let r=[C(1)];for(let i=0;i<n;i++)r=smul(r,a,M);return r;}
function scomp(a,b,M){let r=Array.from({length:M+1},zero);for(let n=0;n<a.length;n++){if(!a[n])continue;let t=spow(b,n,M).map(x=>x.mul(a[n]));r=sadd(r,t,M);}return r;}
function geometry(M){
  // X(w)=w+w^2+(1/2+b)w^3-bw^5; invert by coefficient recursion.
  let Xofw=[C(0),C(1),C(1),C(1,2).add(V('b')),C(0),V('b').neg()];
  let w=[C(0),C(1)];
  for(let n=2;n<=M;n++){w[n]=C(0);w[n]=scomp(Xofw,w,n)[n].neg();}
  let rOfw=[C(1),C(1),C(1,2).add(V('b')),C(0),V('b').neg()];
  let sqrt=[C(1)];let coeff=new Rat(1);
  for(let j=1;2*j<=M;j++){coeff=coeff.mul(new Rat(1-2*(j-1),2*j)).neg();sqrt[2*j]=C(1).scale(coeff);}
  let y=scomp(smul(rOfw,sqrt,M),w,M);y[0]=y[0].sub(C(1));return y;
}
function choose(n,j){let r=1n;for(let i=1;i<=j;i++)r=r*BigInt(n-i+1)/BigInt(i);return r;}
function solve(matrix,rhs){
  let a=matrix.map(row=>row.map(v=>new Rat(v))),b=rhs.slice(),pivots=[],r=0;
  const n=matrix[0].length;
  for(let col=0;col<n;col++){
    let pivot=r;while(pivot<a.length&&a[pivot][col].n===0n)pivot++;if(pivot===a.length)continue;
    [a[r],a[pivot]]=[a[pivot],a[r]];[b[r],b[pivot]]=[b[pivot],b[r]];
    let div=a[r][col];a[r]=a[r].map(q=>q.div(div));b[r]=b[r].scale(new Rat(div.d,div.n));
    for(let i=0;i<a.length;i++)if(i!==r&&a[i][col].n!==0n){let f=a[i][col];a[i]=a[i].map((q,j)=>q.add(a[r][j].mul(f).neg()));b[i]=b[i].sub(b[r].scale(f));}
    pivots.push(col);r++;
  }
  let residuals=[];for(let i=r;i<a.length;i++)if(b[i].m.size)residuals.push(b[i]);
  let solution=Array.from({length:n},zero);for(let i=0;i<r;i++)solution[pivots[i]]=b[i];
  return {solution,residuals,rank:r};
}
function run(N){
  const M=N+4,g=geometry(M);let homogeneous={};
  homogeneous[N]=Array.from({length:Math.floor(N/2)+1},(_,i)=>V('A0').scale(new Rat((i%2?-1n:1n)*choose(N,2*i))));
  const rec=[];
  for(let degree=N+1;degree<=M;degree++){
    let source=Array.from({length:Math.floor((degree-2)/2)+1},zero);
    for(let h=N;h<degree;h++)for(let i=0;i<homogeneous[h].length;i++){
      let p=2*i,q=h-p,u=homogeneous[h][i];
      let shift=degree-2-(h-1);
      if(q>0&&shift>=0)source[i]=source[i].add(u.scale(q*(shift%2?-1:1)));
      shift=degree-2-h;
      if(shift>=0){source[i]=source[i].add(u.psi().psi().scale((shift+1)*(shift%2?-1:1)));if(shift===0)source[i]=source[i].add(u.mul(V('L')));}
    }
    let bc=zero();
    for(let h=N;h<degree;h++)for(let i=0;i<homogeneous[h].length;i++){
      let p=2*i,q=h-p;
      bc=bc.add((spow(g,q,degree)[degree-p]||zero()).mul(homogeneous[h][i]));
    }
    const count=Math.floor(degree/2)+1;
    let matrix=source.map((_,i)=>Array.from({length:count},(_,j)=>j===i?(degree-2*i)*(degree-2*i-1):j===i+1?(2*i+2)*(2*i+1):0));
    matrix.push(Array(count).fill(1));let rhs=source.map(x=>x.neg());rhs.push(bc.neg());
    let sol=solve(matrix,rhs);
    rec.push({degree,rank:sol.rank,unknown_count:count,compatibility:sol.residuals.map(x=>x.str())});
    homogeneous[degree]=sol.solution;
    if(sol.residuals.length)break;
  }
  return {leading_degree:N,boundary_graph_coefficients:g.slice(1,6).map(p=>p.str()),recurrence:rec,
    first_corrections:Object.fromEntries(Object.entries(homogeneous).filter(([n])=>Number(n)<=N+2).map(([n,cs])=>[n,cs.map(c=>c.str())]))};
}
module.exports={Rat,Poly,C,V,zero,sadd,smul,spow,scomp,choose,geometry};
if(require.main===module){const Ns=process.argv.slice(2).map(Number);console.log(JSON.stringify({exact:true,variables:vars,results:(Ns.length?Ns:[2,6,10]).map(run)},null,2));}


