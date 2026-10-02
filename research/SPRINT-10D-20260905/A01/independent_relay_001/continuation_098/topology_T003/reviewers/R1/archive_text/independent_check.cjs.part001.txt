'use strict';
// R1 reproduction evidence, not an addition to or repair of the frozen proof.
// Independent 130-decimal arithmetic; trig at x/64 followed by six doublings;
// j_l from its entire power series rather than forward j recurrence.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const dir=path.join(__dirname,'reproduction01'),P=130,Q=10n**BigInt(P);
const fd=fs.openSync(path.join(dir,'independent_cells.jsonl'),'wx');
const emit=x=>fs.writeSync(fd,JSON.stringify(x)+'\n');
const fl=(n,d)=>{if(d<0n){n=-n;d=-d;}const r=n%d;return n/d-(n<0n&&r!==0n?1n:0n);};
const ce=(n,d)=>-fl(-n,d);
const sort=xs=>xs.sort((a,b)=>a<b?-1:a>b?1:0);
class J{
 constructor(l,h=l){this.l=l;this.h=h;if(l>h)throw Error('invalid interval');}
 static n(n){return new J(BigInt(n)*Q);}
 static dec(s){let sign=1n;if(s[0]==='-'){sign=-1n;s=s.slice(1);}const [a,b='']=s.split('.');if(b.length>P)throw Error('decimal too long');return new J(sign*(BigInt(a)*Q+BigInt((b+'0'.repeat(P)).slice(0,P))));}
 plus(b){return new J(this.l+b.l,this.h+b.h);}
 minus(b){return this.plus(b.neg());}
 neg(){return new J(-this.h,-this.l);}
 times(b){const xs=sort([this.l*b.l,this.l*b.h,this.h*b.l,this.h*b.h]);return new J(fl(xs[0],Q),ce(xs[3],Q));}
 over(b){if(b.l<=0n&&b.h>=0n)throw Error('zero denominator');let ls=[],hs=[];for(const n of [this.l,this.h])for(const d of [b.l,b.h]){ls.push(fl(n*Q,d));hs.push(ce(n*Q,d));}return new J(sort(ls)[0],sort(hs)[3]);}
 abs(){const a=this.l<0n?-this.l:this.l,b=this.h<0n?-this.h:this.h;return new J(0n,a>b?a:b);}
 pow(n){let r=J.n(1);for(let i=0;i<n;i++)r=r.times(this);return r;}
 out(){return [fmt(this.l),fmt(this.h)];}
}
const fmt=n=>{const s=n<0n?'-':'';let t=(n<0n?-n:n).toString().padStart(P+1,'0');return s+t.slice(0,-P)+'.'+t.slice(-P);};
const Z=J.n(0),O=J.n(1),n=J.n,rat=(a,b)=>n(a).over(n(b));
const scaledTrig=x=>{
 const u=x.over(n(64)),q=u.times(u);let st=u,ct=O,s=u,c=O;
 for(let m=1;m<=100;m++){st=st.times(q).over(n(2*m*(2*m+1))).neg();ct=ct.times(q).over(n((2*m-1)*2*m)).neg();s=s.plus(st);c=c.plus(ct);}
 const es=st.times(q).over(n(202*203)).abs().h,ec=ct.times(q).over(n(201*202)).abs().h;
 s=s.plus(new J(-es,es));c=c.plus(new J(-ec,ec));
 for(let i=0;i<6;i++){const old=s;s=n(2).times(s).times(c);c=c.times(c).minus(old.times(old));}
 return {s,c};
};
function bes(x){
 const {s,c}=scaledTrig(x),x2=x.times(x),y=[c.over(x).neg(),c.over(x2).plus(s.over(x)).neg()],j=[];
 for(let l=2;l<=41;l++)y[l]=n(2*l-1).times(y[l-1]).over(x).minus(y[l-2]);
 let leading=O;
 for(let l=0;l<=41;l++){
  if(l)leading=leading.times(x).over(n(2*l+1));
  let term=leading,total=term;
  for(let m=1;m<=160;m++){term=term.times(x2).over(n(2*m*(2*l+2*m+1))).neg();total=total.plus(term);}
  const tail=term.times(x2).over(n(2*161*(2*l+323))).abs().h*2n;
  j[l]=total.plus(new J(-tail,tail));
 }
 return {j,y};
}
const rows=fs.readFileSync(path.join(dir,'original_reassembled.jsonl'),'utf8').trimEnd().split('\n').map(JSON.parse);
const K=n(40),b=bes(K),coeff=[];let cc=O;
for(let l=0;l<=40;l+=2){if(l)cc=cc.times(n(l-1)).over(n(l));coeff[l]=n(2*l+1).times(cc).times(b.y[l]).over(b.j[l].times(b.j[l]).plus(b.y[l].times(b.y[l])));}
function check(v,label){if(!v)throw Error(label);}
const expectRange=(v,l,h)=>check(v.l>J.dec(l).h&&v.h<J.dec(h).l,'coefficient coarse range');
expectRange(b.y[40],'-0.051','-0.050');expectRange(b.y[41].minus(b.y[40]),'-0.014','-0.013');expectRange(b.j[40],'0.022','0.023');
const proof=fs.readFileSync(path.join(process.cwd(),'results/c018_topology/T003/submission01_equator/PROOF.md'),'utf8');
const inline=[...proof.matchAll(/```javascript\r?\n([\s\S]*?)```/g)].map((m,i)=>{const name=['equator_certificate.cjs','check_coverage.cjs'][i],b=fs.readFileSync(path.join(dir,'code',name),'utf8');return {name,inline_length:Buffer.byteLength(m[1]),file_length:Buffer.byteLength(b),equal_after_trailing_whitespace_trim:m[1].trimEnd()===b.trimEnd(),inline_trailing_bytes:JSON.stringify(m[1].slice(-8)),file_trailing_bytes:JSON.stringify(b.slice(-8))};});
const dfs=[1n];for(let l=1;l<=41;l++)dfs[l]=dfs[l-1]*BigInt(2*l-1);
const eps=rat(1,10);let small=Z;
for(let l=0;l<=38;l+=2)small=small.plus(n(2*(2*l+1)).times(eps.pow(l+41).over(n(dfs[l+1])).plus(n(dfs[l]).times(eps.pow(40-l)))));
small=small.plus(n(2).times(coeff[40].abs()).times(b.y[40].abs()).times(eps.pow(81)).over(n(dfs[41]))).minus(rat(3,4).times(coeff[40].neg()).times(b.j[40]).times(n(dfs[40])));
check(small.h<-(10n**59n)*Q,'small endpoint bound');
const sum=coeff.filter(Boolean).reduce((a,b)=>a.plus(b),Z),sumabs=coeff.filter(Boolean).reduce((a,b)=>a.plus(b.abs()),Z);
const delta=rat(1,100),v=O.plus(n(41).over(K.minus(delta))),d0=sum.neg().over(K),err=sumabs.times(delta.pow(2)).times(v.pow(2)).over(K.times(O.minus(v.times(delta)))),outer=d0.minus(err);
check(v.times(delta).h<Q,'outer denominator');check(outer.l>J.dec('0.684').h,'outer derivative');
emit({kind:'independent_header',utc:new Date().toISOString(),digits:P,trig:'x/64 alternating series through 100 and six double angles',j:'entire power series through m=160; twice first omitted absolute term',y:'normalization and order recurrence',y40:b.y[40].out(),y41_minus_y40:b.y[41].minus(b.y[40]).out(),j40:b.j[40].out(),small:small.out(),outer:outer.out(),d0:d0.out(),outer_error:err.out(),coefficients:coeff.map((a,l)=>a?{l,interval:a.out()}:null).filter(Boolean)});
let right=eps.l,count=0,maxDepth=0,largest=null,largestCell=null;
for(const row of rows.filter(r=>r.cell)){
 const lo=J.dec(row.lo),hi=J.dec(row.hi),c=J.dec(row.center),h=J.dec(row.radius);count++;
 check(row.cell===count&&lo.l===right&&hi.l>lo.l,'cell continuity');right=hi.l;
 check(c.l>=lo.l&&c.l<=hi.l&&c.l-h.l<=lo.l&&c.l+h.l>=hi.l,'cell radius');
 const oldScale=10n**100n,lo100=lo.l/(10n**30n),hi100=hi.l/(10n**30n);check(c.l===((lo100+hi100)/2n)*(10n**30n),'midpoint');
 check(J.dec(row.upper).l===J.dec(row.center_upper).l+J.dec(row.variation_bound).l,'logged addition');check(J.dec(row.upper).h<0n&&J.dec(row.variation_bound).l>=0n,'logged signs');
 const t=bes(c),vv=O.plus(n(41).over(lo));check(vv.times(h).h<Q,'independent denominator');let V=Z,M=Z;
 for(let l=0;l<=40;l+=2){
  const w=t.j[l].times(b.y[l]).minus(b.j[l].times(t.y[l]));
  const jp=l?t.j[l-1].minus(n(l+1).times(t.j[l]).over(c)):t.j[1].neg();
  const yp=l?t.y[l-1].minus(n(l+1).times(t.y[l]).over(c)):t.y[1].neg();
  const wp=jp.times(b.y[l]).minus(b.j[l].times(yp)),g=c.times(w),gp=w.plus(c.times(wp));
  V=V.plus(coeff[l].times(g));M=M.plus(coeff[l].abs().times(gp.abs().plus(vv.times(g.abs()))));
 }
 const variation=h.times(M).over(O.minus(vv.times(h))),upper=V.h+variation.h;
 check(upper<0n,'independent cell not negative '+row.cell);
 if(largest===null||upper>largest){largest=upper;largestCell=row.cell;}
 maxDepth=Math.max(maxDepth,row.depth);
 emit({cell:row.cell,lo:row.lo,hi:row.hi,center:row.center,radius:row.radius,V:V.out(),variation:variation.out(),upper:fmt(upper),original_upper:row.upper,depth:row.depth});
}
check(right===rat(3999,100).l&&count===1221&&maxDepth===18,'complete cover');
check(rows.at(-1).visited===2*count-1,'full binary tree count');
const report={kind:'independent_completed',utc:new Date().toISOString(),cells:count,maxDepth,largest_upper:fmt(largest),largest_cell:largestCell,all_coarse_ranges_and_endpoints:true,all_cells_negative:true,coverage:'[0.1,39.99]',inline_code: inline,pending_processes:[],limitations:'Independent validation evidence only; no rescue lemma or modified theorem is supplied.'};
emit(report);fs.closeSync(fd);fs.writeFileSync(path.join(dir,'INDEPENDENT_RESULT.json'),JSON.stringify(report,null,2)+'\n',{flag:'wx'});console.log(JSON.stringify(report));
