'use strict';
// Exact rational arithmetic only. No rounded Bessel zeros are spectral inputs.
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t;}return a;}
function Q(n,d=1n){if(d===0n)throw Error('zero denominator');if(d<0n){n=-n;d=-d;}let g=gcd(n,d);return {n:n/g,d:d/g};}
function add(x,y){return Q(x.n*y.d+y.n*x.d,x.d*y.d);}
function mul(x,y){return Q(x.n*y.n,x.d*y.d);}
function neg(x){return Q(-x.n,x.d);}
function cmp(x,y){let z=x.n*y.d-y.n*x.d;return z<0n?-1:z>0n?1:0;}
function str(x){return x.n.toString()+'/'+x.d.toString();}
function assert(b,m){if(!b)throw Error(m);}
function enclosure(x,N=40){
  // J1(x) = (x/2) sum_j (-1)^j (x^2/4)^j/[j!(j+1)!].
  let z=Q(BigInt(x*x),4n),term=Q(BigInt(x),2n),sum=Q(0n);
  for(let j=0;j<=N;j++){
    sum=add(sum,j%2?neg(term):term);
    term=mul(term,Q(z.n,z.d*BigInt((j+1)*(j+2))));
  }
  // Terms decrease from the first omitted one onward; N is even.
  assert(cmp(z,Q(BigInt((N+2)*(N+3))))<0,'alternating tail monotonicity');
  return {lo:add(sum,neg(term)),hi:sum,next:term};
}
const checks=[{x:4,lo:Q(-67n,1000n),hi:Q(-65n,1000n)},
              {x:7,lo:Q(-5n,1000n),hi:Q(-4n,1000n)},
              {x:8,lo:Q(234n,1000n),hi:Q(236n,1000n)}];
const rows=checks.map(c=>{let e=enclosure(c.x);assert(cmp(e.lo,c.lo)>0&&cmp(e.hi,c.hi)<0,'coarse sign enclosure '+c.x);return {x:c.x,coarse_lower:str(c.lo),coarse_upper:str(c.hi),exact_lower:str(e.lo),exact_upper:str(e.hi),first_omitted_abs:str(e.next)};});
// For 0<x<=3, the odd partial sum at j=3 bounds J1(x)/(x/2) below.
let t=Q(9n,4n),poly=add(add(Q(1n),neg(mul(t,Q(1n,2n)))),add(mul(mul(t,t),Q(1n,12n)),neg(mul(mul(mul(t,t),t),Q(1n,144n)))));
assert(cmp(poly,Q(0n))>0,'positive lower polynomial at x=3');
let spectral=add(Q(36n,25n),Q(-1n,36n));
assert(cmp(spectral,Q(1n))>0,'all second radial modes above one');
console.log(JSON.stringify({arithmetic:'BigInt exact fractions',terms:'j=0,...,40 plus alternating remainder',rows,positive_polynomial_lower:str(poly),second_radial_lower_using_pi_gt_3:str(spectral),inference:'With the analytic zero-spacing proof in TARGETED_CHALLENGE_001.md, 3<a<4 and 7<b<8; the complete spectral gap exceeds 1/64.',status:'EXACT_ARITHMETIC_CHECK_ONLY'},null,2));
