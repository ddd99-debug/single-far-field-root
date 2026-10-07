// R2 independent arithmetic cross-check. No packet code is imported/evaluated.
// Uses dyadic intervals, explicit j power series and explicit y Hankel polynomial,
// and the positive Hankel modulus polynomial for source denominators.
// Rechecks the submitted inequalities; introduces no replacement carrying lemma.
'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto'),assert=require('assert');
const Q=1n<<512n,D=10n**100n;
const out=path.join(__dirname,'raw','independent_dyadic.jsonl');
const fd=fs.openSync(out,'wx');
const log=x=>fs.writeSync(fd,JSON.stringify(x,(_,v)=>typeof v==='bigint'?v.toString():v)+'\n');
// Floor/ceiling via positive-magnitude Euclidean division (independent of packet down).
function fl(n,d){assert(d!==0n);if(d<0n){n=-n;d=-d;}return n>=0n?n/d:-((-n+d-1n)/d);}
function ce(n,d){assert(d!==0n);if(d<0n){n=-n;d=-d;}return n>=0n?(n+d-1n)/d:-((-n)/d);}
const lo=a=>a.reduce((x,y)=>x<y?x:y),hi=a=>a.reduce((x,y)=>x>y?x:y);
const nn=n=>[BigInt(n)*Q,BigInt(n)*Q],zero=nn(0),one=nn(1);
const rational=(n,d)=>[fl(BigInt(n)*Q,BigInt(d)),ce(BigInt(n)*Q,BigInt(d))];
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]],minus=a=>[-a[1],-a[0]],sub=(a,b)=>plus(a,minus(b));
function times(a,b){const z=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [fl(lo(z),Q),ce(hi(z),Q)];}
function over(a,b){assert(b[0]>0n||b[1]<0n);const z=[];for(const x of a)for(const y of b)z.push([fl(x*Q,y),ce(x*Q,y)]);return [lo(z.map(x=>x[0])),hi(z.map(x=>x[1]))];}
function absolute(a){if(a[0]>=0n)return a;if(a[1]<=0n)return minus(a);return [0n,hi([-a[0],a[1]])];}
function power(a,n){let p=one;for(let i=0;i<n;i++)p=times(p,a);return p;}
function parsed(s){assert(/^-?\d+\.\d{100}$/.test(s));let sign=1n;if(s[0]==='-'){s=s.slice(1);sign=-1n;}const [i,f]=s.split('.');return sign*(BigInt(i)*D+BigInt(f));}
const fmt=a=>a.map(String);
const fact=[1n];for(let i=1;i<=450;i++)fact[i]=fact[i-1]*BigInt(i);
const df=[1n];for(let i=1;i<=42;i++)df[i]=df[i-1]*BigInt(2*i-1);
const A=[],H=[];
for(let l=0;l<=41;l++){
 A[l]=[];H[l]=[];
 for(let m=0;m<=l;m++){
  let den=(1n<<BigInt(m))*fact[m]*fact[l-m],num=fact[l+m];assert(num%den===0n);A[l][m]=num/den;
  den=(1n<<BigInt(2*m))*fact[m]*fact[m]*fact[l-m];num=fact[2*m]*fact[l+m];assert(num%den===0n);H[l][m]=num/den;
 }
}
function trig(x){
 // Taylor polynomials of degrees 420 and 421; Lagrange remainders use |f^(n)|<=1.
 const xx=times(x,x);let ct=one,st=x,c=one,s=x;
 for(let m=1;m<=210;m++){
  ct=minus(over(times(ct,xx),nn(BigInt(2*m-1)*BigInt(2*m))));
  st=minus(over(times(st,xx),nn(BigInt(2*m)*BigInt(2*m+1))));
  c=plus(c,ct);s=plus(s,st);
 }
 const cr=over(power(absolute(x),421),nn(fact[421]))[1];
 const sr=over(power(absolute(x),422),nn(fact[422]))[1];
 return {c:plus(c,[-cr,cr]),s:plus(s,[-sr,sr])};
}
function besselExplicit(x){
 const {s,c}=trig(x),xx=times(x,x),inv=over(one,x),j=[],y=[];
 let xl=one;
 for(let l=0;l<=41;l++){
  let term=over(xl,nn(df[l+1])),sum=term;
  for(let m=1;m<=200;m++){
   term=minus(over(times(term,xx),nn(2n*BigInt(m)*BigInt(2*l+2*m+1))));sum=plus(sum,term);
  }
  // Remaining term ratios <=1600/(402*403)<1/2 for all orders and x<=40.
  const next=over(times(absolute(term),xx),nn(402n*BigInt(2*l+403)))[1];
  j.push(plus(sum,[-2n*next,2n*next]));
  // Q_l=sum A_lm(i/x)^m by Horner; rotate by (-i)^(l+1), then multiply e^ix/x.
  let re=zero,im=zero;
  for(let m=l;m>=0;m--){const nr=plus(minus(times(im,inv)),nn(A[l][m]));im=times(re,inv);re=nr;}
  const phase=(l+1)%4;
  if(phase===1){const old=re;re=im;im=minus(old);}
  if(phase===2){re=minus(re);im=minus(im);}
  if(phase===3){const old=re;re=minus(im);im=old;}
  y.push(times(plus(times(re,s),times(im,c)),inv));
  xl=times(xl,x);
 }
 return {j,y};
}
function modulus(l,x){let h=zero;const v=over(one,times(x,x));for(let m=l;m>=0;m--)h=plus(times(h,v),nn(H[l][m]));return times(h,v);}
const bytes=fs.readFileSync(path.join(__dirname,'raw','original_reassembled.jsonl'));
const rows=bytes.toString().trim().split('\n').map(JSON.parse),cells=rows.filter(r=>r.cell);
log({type:'independent_arithmetic_start',utc:new Date().toISOString(),scale:Q,precision_bits:512,
 source_sha256:crypto.createHash('sha256').update(bytes).digest('hex'),formulas:'j power series; y finite Hankel polynomial; positive modulus; alternate derivative recurrence'});
function contains(old,fresh,label){const l=parsed(old[0]),h=parsed(old[1]);assert(l*Q<=fresh[0]*D&&fresh[1]*D<=h*Q,label+' containment');}
const K=nn(40),B=besselExplicit(K),a=[];
for(let l=0;l<=40;l+=2){
 const bin=fact[l]/(fact[l/2]*fact[l/2]),cc=rational(bin,1n<<BigInt(l));
 a[l]=over(times(times(nn(2*l+1),cc),B.y[l]),modulus(l,K));
 const original=rows[1].coefficients.find(r=>r.l===l).interval;contains(original,a[l],'a_'+l);
 log({type:'source_coefficient',l,interval:fmt(a[l]),contained_in_original:true});
}
const find=n=>rows.find(r=>r.check===n);
for(const [name,value] of [['y40 negative',B.y[40]],['y41 less than y40',sub(B.y[41],B.y[40])],['j40 positive',B.j[40]]]){
 contains(find(name).interval,value,name);log({check:name,interval:fmt(value),contained_in_original:true});
}
// Coarse inequalities printed in (6), not merely sign flags.
assert(B.y[40][0]*1000n > -51n*Q && B.y[40][1]*1000n < -50n*Q);
const dif=sub(B.y[41],B.y[40]);assert(dif[0]*1000n > -14n*Q && dif[1]*1000n < -13n*Q);
assert(B.j[40][0]*1000n >22n*Q&&B.j[40][1]*1000n<23n*Q);
const eps=rational(1,10);let small=zero;
for(let l=0;l<=38;l+=2)small=plus(small,times(nn(2*(2*l+1)),plus(over(power(eps,l+41),nn(df[l+1])),times(nn(df[l]),power(eps,40-l)))));
small=plus(small,over(times(times(times(nn(2),absolute(a[40])),absolute(B.y[40])),power(eps,81)),nn(df[41])));
small=sub(small,times(times(times(rational(3,4),minus(a[40])),B.j[40]),nn(df[40])));
contains(find('small endpoint upper bound negative').scaled_upper,small,'small endpoint');
assert(small[1] < -(10n**59n)*Q);log({check:'small_endpoint',interval:fmt(small),less_than_minus_10_to_59:true});
let sum=zero,absum=zero;for(let l=0;l<=40;l+=2){sum=plus(sum,a[l]);absum=plus(absum,absolute(a[l]));}
const delta=rational(1,100),outerV=plus(one,over(nn(41),sub(K,delta))),vh=times(outerV,delta);
assert(vh[1]<Q);const d0=minus(over(sum,K));
const error=over(times(times(absum,times(delta,delta)),times(outerV,outerV)),times(K,sub(one,vh)));
const derivative=sub(d0,error),oldouter=find('outer endpoint derivative positive');
contains(oldouter.derivative_lower,derivative,'outer derivative');contains(oldouter.d0,d0,'d0');contains(oldouter.error,error,'outer error');
assert(derivative[0]*1000n>684n*Q);log({check:'outer_endpoint',derivative:fmt(derivative),d0:fmt(d0),error:fmt(error),greater_than_684_over_1000:true});
let end=D/10n,maxUpper=null,maxDepth=0,minWidth=null,odd=0;
for(let i=0;i<cells.length;i++){
 const r=cells[i],L=parsed(r.lo),R=parsed(r.hi),C=parsed(r.center),J=parsed(r.radius);
 assert.strictEqual(r.cell,i+1);assert.strictEqual(L,end);assert(R>L);
 assert.strictEqual(C,(L+R)/2n);assert.strictEqual(J,hi([C-L,R-C]));assert(C-J<=L&&C+J>=R);
 const width=R-L;if(width%2n)odd++;minWidth=minWidth===null?width:(width<minWidth?width:minWidth);
 // Also reconstruct the exact binary cell corresponding to the reported depth.
 assert(Number.isSafeInteger(r.depth)&&r.depth>=0&&r.depth<=32);
 let tL=D/10n,tR=3999n*D/100n;
 for(let q=0;q<r.depth;q++){const mid=(tL+tR)/2n;if(R<=mid)tR=mid;else if(L>=mid)tL=mid;else throw Error('not a dyadic-tree cell');}
 assert.strictEqual(tL,L);assert.strictEqual(tR,R);
 const c=rational(C,D),h=rational(J,D),v=plus(one,over(nn(41),rational(L,D))),vht=times(v,h);assert(vht[1]<Q);
 const T=besselExplicit(c),w=T.j.map((j,l)=>sub(times(j,B.y[l]),times(B.j[l],T.y[l])));
 let V=zero,Bnd=zero;
 for(let l=0;l<=40;l+=2){
  const g=times(c,w[l]);
  // (tw_l)'=(l+1)w_l-tw_(l+1), uses the adjacent-order identity independently.
  // w_(l+1) here must keep SOURCE coefficients of order l: it is not the standing w of order l+1.
  const nextSameSource=sub(times(T.j[l+1],B.y[l]),times(B.j[l],T.y[l+1]));
  const gp=sub(times(nn(l+1),w[l]),times(c,nextSameSource));
  V=plus(V,times(a[l],g));Bnd=plus(Bnd,times(absolute(a[l]),plus(absolute(gp),times(v,absolute(g)))));
 }
 const E=over(times(h,Bnd),sub(one,vht));
 const cu=parsed(r.center_upper),er=parsed(r.variation_bound),u=parsed(r.upper);
 assert(V[1]*D<=cu*Q,'center upper at cell '+r.cell);assert(E[1]*D<=er*Q,'variation at cell '+r.cell);
 assert.strictEqual(u,cu+er);assert(er>=0n&&u<0n);
 const upper=V[1]+E[1];assert(upper<0n);assert(upper*D<=u*Q);
 maxUpper=maxUpper===null||u>maxUpper?u:maxUpper;maxDepth=Math.max(maxDepth,r.depth);end=R;
 log({cell:r.cell,center_upper:V[1],variation_upper:E[1],upper,inside_original_bounds:true,depth:r.depth});
 if((i+1)%200===0)console.log(JSON.stringify({independent_progress:i+1,total:cells.length}));
}
assert.strictEqual(end,3999n*D/100n);assert(maxUpper*10000n < -D);
assert.strictEqual(cells.length,1221);assert.strictEqual(rows.at(-1).visited,2*cells.length-1);assert.strictEqual(maxDepth,18);
log({finished:true,utc:new Date().toISOString(),cells:cells.length,coverage:'[1/10,3999/100]',maxDepth,odd_width_cells:odd,
 minimum_width_scaled:minWidth,original_largest_upper_scaled:maxUpper,original_scale:D,less_than_minus_one_over_10000:true,
 every_coefficient_and_endpoint_contained:true,every_cell_bound_recomputed:true,
 limitations:'Independent arithmetic cross-check of submitted finite inequalities, not a replacement for analytical or physical proof.'});
fs.closeSync(fd);console.log(JSON.stringify({finished:true,cells:cells.length,maxDepth,odd_width_cells:odd,output:out}));
