'use strict';
// One all-interval first-jet trial of the SAME 12-head / 32-row adjoint.
// No parameter grid, physical Galerkin equation, or added cutoff.
const fs=require('fs'),path=require('path');
const {I,zero,one,sum,m,uI,Ac,rhs,D,V,df}=require('../reproduction001/trial_core_002.js');
const degree=8, step=I.q(1,200), sym=z=>new I(-z.mag(),z.mag());
class TM {
 constructor(c=[zero],r=zero){this.c=Array.from({length:degree+1},(_,i)=>c[i]||zero);this.r=sym(r);}
 static c(x){return new TM([x]);}
 add(b){return new TM(this.c.map((x,i)=>x.add(b.c[i])),this.r.add(b.r));}
 neg(){return new TM(this.c.map(x=>x.neg()),this.r.neg());}
 sub(b){return this.add(b.neg());}
 polyRange(){let z=this.c[0];for(let i=1;i<=degree;i++)z=z.add(i%2?sym(this.c[i]):new I(this.c[i].lo<0n?this.c[i].lo:0n,this.c[i].hi>0n?this.c[i].hi:0n));return z;}
 range(){return this.polyRange().add(this.r);}
 mul(b){let c=Array(2*degree+1).fill(zero);for(let i=0;i<=degree;i++)for(let j=0;j<=degree;j++)c[i+j]=c[i+j].add(this.c[i].mul(b.c[j]));let rem=zero;for(let i=degree+1;i<=2*degree;i++)rem=rem.add(sym(c[i]));rem=rem.add(this.r.mul(b.polyRange())).add(b.r.mul(this.polyRange())).add(this.r.mul(b.r));return new TM(c.slice(0,degree+1),rem);}
 div(b){let c=Array(degree+1).fill(zero);for(let k=0;k<=degree;k++){let z=this.c[k];for(let j=1;j<=k;j++)z=z.sub(b.c[j].mul(c[k-j]));c[k]=z.div(b.c[0]);}let q=new TM(c);return new TM(c,this.sub(b.mul(q)).range().div(b.range()));}
}
const tc=x=>TM.c(x), tz=tc(zero),to=tc(one);
// d is a separately enclosed ACTUAL derivative in u, never a differentiated
// unknown Taylor remainder. Chain and quotient rules propagate the full jet.
class Jet {
 constructor(v,d=tz){this.v=v;this.d=d;}
 static c(x){return new Jet(tc(x));}
 add(b){return new Jet(this.v.add(b.v),this.d.add(b.d));}
 neg(){return new Jet(this.v.neg(),this.d.neg());}
 sub(b){return this.add(b.neg());}
 mul(b){return new Jet(this.v.mul(b.v),this.d.mul(b.v).add(this.v.mul(b.d)));}
 div(b){let val=this.v.div(b.v);return new Jet(val,this.d.sub(val.mul(b.d)).div(b.v));}
}
const jz=Jet.c(zero),jo=Jet.c(one),jc=x=>Jet.c(x),U=new Jet(new TM([m,step]),to),jsum=a=>a.reduce((s,z)=>s.add(z),jz);
const cache=new Map();
function JA(r,c){let key=r+','+c;if(cache.has(key))return cache.get(key);const q=Ac(r,c),z=jc(q[0]).add(U.mul(jc(q[1]))).add(U.mul(U).mul(jc(q[2])));cache.set(key,z);return z;}
function JR(r,ph){const q0=rhs(r,zero,ph),q1=rhs(r,one,ph).sub(q0);return jc(q0).add(U.mul(jc(q1)));}
const JT=(n,c)=>JA(n+3,c).div(jc(D[n])),JV=(n,ph)=>JR(n+3,ph).div(jc(D[n]));
function solve(mat,b){const g=mat.map((r,i)=>r.concat([b[i]])),N=b.length,pivots=[];
 for(let j=0;j<N;j++){let pivot=j;for(let k=j+1;k<N;k++)if(g[k][j].v.c[0].mag()>g[pivot][j].v.c[0].mag())pivot=k;[g[j],g[pivot]]=[g[pivot],g[j]];const p=g[j][j];pivots.push(p.v.range().out());for(let c=j+1;c<=N;c++)g[j][c]=g[j][c].div(p);g[j][j]=jo;for(let i=j+1;i<N;i++){const q=g[i][j];for(let c=j+1;c<=N;c++)g[i][c]=g[i][c].sub(q.mul(g[j][c]));g[i][j]=jz;}}
 const x=Array(N).fill(jz);for(let i=N-1;i>=0;i--)x[i]=g[i][N].sub(jsum(x.slice(i+1).map((z,k)=>g[i][i+1+k].mul(z))));return {x,pivots};
}
const head=12,N=32,mat=Array.from({length:head},(_,c)=>Array.from({length:head},(_,n)=>JT(n,c)));
function solveQ(row){const s=solve(mat,row.slice(0,head)),psi=s.x;for(let c=head;c<N;c++)psi.push(row[c].sub(jsum(psi.map((p,n)=>p.mul(JT(n,c))))).div(JT(c,c)));return {psi,pivots:s.pivots};}
function backDefect(psi){const r=Array(N).fill(jz);for(let n=head;n<N;n++)for(let c=Math.max(0,n-3);c<n;c++)r[c]=r[c].sub(psi[n].mul(JT(n,c)));return r;}
function adjoint(row){const s=solveQ(Array.from({length:N},(_,c)=>JA(row,c)));let last=s.psi,total=last.slice();for(let pass=0;pass<2;pass++){last=solveQ(backDefect(last)).psi;total=total.map((p,n)=>p.add(last[n]));}const residual=backDefect(last);for(let c=N;c<N+9;c++)residual.push(JA(row,c).sub(jsum(total.map((p,n)=>p.mul(JT(n,c))))));const rnorm=new I(residual.reduce((s,z)=>s+z.v.range().mag(),0n)),drnorm=new I(residual.reduce((s,z)=>s+z.d.range().mag(),0n));return {total,residual,rnorm,drnorm,pivots:s.pivots};}
const maxI=a=>new I(a.reduce((s,z)=>z.mag()>s?z.mag():s,0n));
const G35=I.q(20000n*70n**35n,df(69)),scale=one.add(I.q(55n,10n**21n));
const sourceNorm=[];
for(let ph=0;ph<2;ph++){const vs=[G35],vps=[G35.mul(I.q(3))];for(let n=0;n<32;n++){vs.push(rhs(n+3,uI,ph).div(D[n]));vps.push(rhs(n+3,one,ph).sub(rhs(n+3,zero,ph)).div(D[n]));}const vn=maxI(vs).mul(scale),vpn=maxI(vps).mul(scale),hn=vn.mul(I.q(8)),hpn=vpn.mul(I.q(8)).add(hn.mul(I.q(407)));sourceNorm.push({vn,vpn,hn,hpn});}
const adj=[adjoint(1),adjoint(2)],C=[],errors=[],de=[],details=[];
for(let r=0;r<2;r++){C[r]=[];errors[r]=[];de[r]=[];for(let ph=0;ph<2;ph++){const z=jsum(adj[r].total.map((p,n)=>p.mul(JV(n,ph)))).sub(JR(r+1,ph));const er=adj[r].rnorm.mul(sourceNorm[ph].hn),der=adj[r].drnorm.mul(sourceNorm[ph].hn).add(adj[r].rnorm.mul(sourceNorm[ph].hpn));C[r][ph]=z;errors[r][ph]=er;de[r][ph]=der;details.push({row:r+1,phase:ph,approx:z.v.range().out(),approx_derivative:z.d.range().out(),error:er.out(),derivative_error:der.out(),actual_C:z.v.range().add(sym(er)).out(),actual_Cprime:z.d.range().add(sym(der)).out(),value_coefficients:z.v.c.map(x=>x.out()),value_remainder:z.v.r.out(),derivative_coefficients:z.d.c.map(x=>x.out()),derivative_remainder:z.d.r.out()});}}
const det=C[0][0].mul(C[1][1]).sub(C[0][1].mul(C[1][0]));
function productError(i,j,k,l,derivativeFirst){const ai=C[i][j],aj=C[k][l],ei=derivativeFirst?de[i][j]:errors[i][j],ej=derivativeFirst?errors[k][l]:de[k][l],vi=derivativeFirst?ai.d.range():ai.v.range(),vj=derivativeFirst?aj.v.range():aj.d.range();return ei.mul(new I(vj.mag())).add(ej.mul(new I(vi.mag()))).add(ei.mul(ej));}
const ferr=productError(0,0,1,1,true).add(productError(0,0,1,1,false)).add(productError(0,1,1,0,true)).add(productError(0,1,1,0,false));
const enclosure=det.d.range().add(sym(ferr));
const out={scope:'whole fixed I, same original complete seed; candidate derivative enclosure pending analytic/code audit',arithmetic:'BigInt outward intervals110 decimal places; Taylor degree8; separate actual-u first jets; no scan',head,recurrence_rows:'12..31',backward_corrections:2,sourceNorm:sourceNorm.map(o=>Object.fromEntries(Object.entries(o).map(([k,v])=>[k,v.out()]))),adjoints:adj.map(o=>({residual:o.residual.map(z=>({value:z.v.range().out(),derivative:z.d.range().out()})),norm:o.rnorm.out(),derivative_norm:o.drnorm.out(),pivots:o.pivots})),details,Fprime_approx:det.d.range().out(),Fprime_approx_short:det.d.range().short(),Fprime_error:ferr.out(),Fprime_error_short:ferr.short(),Fprime_enclosure:enclosure.out(),Fprime_short:enclosure.short()};
fs.writeFileSync(path.join(__dirname,'DETERMINANT_DERIVATIVE_001.json'),JSON.stringify(out,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({Fprime_approx:out.Fprime_approx_short,error:out.Fprime_error_short,actual:out.Fprime_short,entries:details.map(x=>({row:x.row,phase:x.phase,error:x.error,derivative_error:x.derivative_error}))},null,2));
