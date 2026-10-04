// Cross-check004: uses direct j/y sine-cosine initial values and recurrence through degree5.
// The exact period b-a=2pi lets both radial recurrences use the same enclosed sine/cosine.
// Version 003 adds the actual source-normalized full-feedback matrix Z=R^-1 L T^-1 V.
// Version 002: outward BigInt rational rounding to 30 decimal places after every interval operation.
// V001 unrounded symbolic denominator growth was terminated without a result.
// Tiny exact rational test of the ACTUAL two low source rows and full feedback
// at frozen endpoints. No solve, scan, floating point, or new special-function
// evaluation. Frozen a,b,C enclosures are passed in from the old CERT JSON.
function runSeedPairing(cert) {
  function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;}
  class Q{
    constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d;}if(!d)throw Error('zero denominator');const g=gcd(n,d);this.n=n/g;this.d=d/g;}
    add(b){return new Q(this.n*b.d+b.n*this.d,this.d*b.d);}
    neg(){return new Q(-this.n,this.d);} sub(b){return this.add(b.neg());}
    mul(b){return new Q(this.n*b.n,this.d*b.d);} div(b){return new Q(this.n*b.d,this.d*b.n);}
    cmp(b){const d=this.n*b.d-b.n*this.d;return d<0n?-1:d>0n?1:0;}
  }
  const q=(n,d=1n)=>new Q(n,d),zero=q(0),one=q(1);
  function dec(s){s=String(s);let [base,ex='0']=s.toLowerCase().split('e');let neg=base[0]==='-';if(neg)base=base.slice(1);let [ip,fp='']=base.split('.');let p=BigInt(ex)-BigInt(fp.length);let n=BigInt((ip||'0')+fp)*(neg?-1n:1n);return p>=0n?q(n*10n**p):q(n,10n**(-p));}
  class I{
    constructor(a,b=a){if(a.cmp(b)>0)throw Error('bad interval'); const scale=10n**30n; const down=z=>{let n=z.n*scale,t=n/z.d;if(n<0n&&n%z.d)t--;return q(t,scale);}; this.a=down(a);this.b=down(b.neg()).neg();}
    add(o){return new I(this.a.add(o.a),this.b.add(o.b));}
    neg(){return new I(this.b.neg(),this.a.neg());} sub(o){return this.add(o.neg());}
    mul(o){const t=[this.a.mul(o.a),this.a.mul(o.b),this.b.mul(o.a),this.b.mul(o.b)].sort((a,b)=>a.cmp(b));return new I(t[0],t[3]);}
    inv(){if(this.a.cmp(zero)<=0&&this.b.cmp(zero)>=0)throw Error('zero interval');return new I(one.div(this.b),one.div(this.a));}
    div(o){return this.mul(o.inv());}
  }
  const ii=(n,d=1n)=>new I(q(n,d)),from=a=>new I(dec(a[0]),dec(a[1]));
  const a=from(cert.a),b=from(cert.b),alpha=from(cert.alpha),beta=from(cert.beta),gamma=from(cert.gamma);
  const add=(x,y)=>[x[0].add(y[0]),x[1].add(y[1])];
  const mul=(x,y)=>[x[0].mul(y[0]).sub(x[1].mul(y[1])),x[0].mul(y[1]).add(x[1].mul(y[0]))];
  const conj=x=>[x[0],x[1].neg()];
  const div=(x,y)=>{const den=y[0].mul(y[0]).add(y[1].mul(y[1]));const num=mul(x,conj(y));return [num[0].div(den),num[1].div(den)];};
  function fac(n){let r=1n;for(let k=2;k<=n;k++)r*=BigInt(k);return r;}
  function sp(l,r){let z=[ii(0),ii(0)],pow=[ii(1),ii(0)],base=[ii(0),ii(1).div(r.mul(ii(2)))];for(let m=0;m<=l;m++){const c=ii(fac(l+m),fac(m)*fac(l-m));z=add(z,[pow[0].mul(c),pow[1].mul(c)]);pow=mul(pow,base);}return z;}
  // |a|<1. Taylor terms k=0,...,11; the two remainders <1/24!.
  let cs=ii(0),sn=ii(0),ap=ii(1);for(let n=0;n<=23;n++){if(n%2===0)cs=cs.add(ap.mul(ii(n%4===0?1:-1,fac(n))));else sn=sn.add(ap.mul(ii(n%4===1?1:-1,fac(n))));ap=ap.mul(a);}
  const rem=new I(q(-1n,fac(24)),q(1n,fac(24)));cs=cs.add(rem);sn=sn.add(rem);
  const radial=r=>{const j=[sn.div(r),sn.div(r.mul(r)).sub(cs.div(r))],y=[cs.neg().div(r),cs.neg().div(r.mul(r)).sub(sn.div(r))];for(let l=1;l<5;l++){j.push(j[l].mul(ii(2*l+1)).div(r).sub(j[l-1]));y.push(y[l].mul(ii(2*l+1)).div(r).sub(y[l-1]));}return {j,y};};
  const aa=radial(a),bb=radial(b),f=[];for(let l=0;l<=5;l++){if(l===0||l===3){f.push([ii(0),ii(0)]);continue;}const e=div([bb.j[l],bb.y[l]],[aa.j[l],aa.y[l]]);const mismatch=[bb.j[l].sub(e[0].mul(aa.j[l])),e[1].mul(aa.j[l]).neg()];const phase=[[ii(1),ii(0)],[ii(0),ii(1)],[ii(-1),ii(0)],[ii(0),ii(-1)]][l%4];f.push(mul(phase,mismatch).map(z=>z.mul(ii(2*l+1))));}
  function M(r,l){if(r===l+3)return ii(5*(l+1)*(l+2)*(l+3),2*(2*l+1)*(2*l+3)*(2*l+5));if(r===l+1&&l>=1)return ii(3*l*(l+1)*(l+2),2*(2*l-1)*(2*l+1)*(2*l+5));if(r===l-1&&l>=2)return ii(3*(l-1)*l*(l+1),2*(2*l-3)*(2*l+1)*(2*l+3));if(r===l-3&&l>=3)return ii(5*l*(l-1)*(l-2),2*(2*l-3)*(2*l-1)*(2*l+1));return ii(0);}
  const R0=[],R1=[];
  for(let r=1;r<=2;r++){let mf=[ii(0),ii(0)];for(let l=0;l<=5;l++)mf=add(mf,f[l].map(z=>z.mul(M(r,l))));
    R0.push([alpha.mul(f[r][1]).sub(beta.mul(ii(1,10)).mul(mf[0])).div(gamma),alpha.mul(f[r][0]).neg().sub(beta.mul(ii(1,10)).mul(mf[1])).div(gamma)]);
    R1.push([beta.mul(mf[1]).div(gamma),beta.mul(mf[0]).neg().div(gamma)]);
  }
  const raw=u=>R0.map((row,r)=>row.map((z,j)=>z.add(R1[r][j].mul(u))));
  const det=mat=>mat[0][0].mul(mat[1][1]).sub(mat[0][1].mul(mat[1][0]));
  function floorQ(z,k){let n=z.n*k;let t=n/z.d;if(n<0n&&n%z.d)t--;return t;}
  function ceilQ(z,k){return -floorQ(z.neg(),k);}
  function report(z){const k=1000000n;return {lower_scaled_1e6:String(floorQ(z.a,k)),upper_scaled_1e6:String(ceilQ(z.b,k))};}
  const matrix=mat=>mat.map(row=>row.map(report));
  const uI=new I(q(2,25),q(9,100)),ri=raw(uI),d0=det(R0),d2=det(R1),d1=det(R0.map((r,i)=>r.map((z,j)=>z.add(R1[i][j])))).sub(d0).sub(d2);
  const detRange=d0.add(d1.mul(uI)).add(d2.mul(uI.mul(uI)));
  const detPrime=d1.add(d2.mul(ii(2)).mul(uI));
  const endpoints=[];
  for(const ep of cert.endpoint_certificates.filter(x=>x.u!=="0")){const u=new I(dec(ep.u)),r=raw(u),c=ep.compatibility_matrix.map(row=>row.map(from));const feedback=c.map((row,i)=>row.map((z,j)=>z.add(r[i][j])));const rinv=[[r[1][1],r[0][1].neg()],[r[1][0].neg(),r[0][0]]].map(row=>row.map(z=>z.div(det(r)))); const Z=rinv.map(row=>[0,1].map(j=>row[0].mul(feedback[0][j]).add(row[1].mul(feedback[1][j])))); endpoints.push({u:ep.u,raw:matrix(r),complete_feedback:matrix(feedback),source_normalized_complete_feedback:matrix(Z),source_normalized_trace:report(Z[0][0].add(Z[1][1])),raw_det:report(det(r)),feedback_det:report(det(feedback)),core_det:ep.determinant});}
  return {arithmetic:'BigInt rational intervals only; output integer / 10^6',source:'old CERT passed as input; a,b,alpha,beta,gamma and complete endpoint C',test:'actual low plane-source rows; complete feedback at frozen endpoints',raw_intercept:matrix(R0),raw_u_derivative:matrix(R1),raw_on_I:matrix(ri),raw_det_on_I:report(detRange),raw_det_derivative_on_I:report(detPrime),endpoints,no_new_inverse:true,no_parameter_scan:true,no_float_arithmetic_in_math:true};
}


