// Exact rational checks for the analytic tail bounds in MAIN002, Appendix A.
// No finite-mode floating-point values or new physical geometry are certified.
'use strict';
const fac=n=>{let a=1n;for(let j=2n;j<=BigInt(n);j++)a*=j;return a};
const pow=(a,n)=>BigInt(a)**BigInt(n);
const m=33;
// pi <= 22/7; A_m =32*pi*4^(2m)/(m!(m-1)!).
const An=32n*22n*pow(4,2*m), Ad=7n*fac(m)*fac(m-1);
// B_m =16*pi/3 *4^m/(m-1)! *[4^(m-3)/(m-4)!+4^(m+3)/(m+2)!].
const sumN=pow(4,m-3)*fac(m+2)+pow(4,m+3)*fac(m-4);
const sumD=fac(m-4)*fac(m+2);
const Bn=16n*22n*pow(4,m)*sumN, Bd=21n*fac(m-1)*sumD;
const tailN=16n*22n*An*Bn,tailD=7n*Ad*Bd;
if(!(tailN*pow(10,50)<tailD))throw Error('Tail < 1e-50 failed');
// Uniform Y regular-part/negative-leading-part bound at n=27.
// Its n-step ratio is [(n+11)/(n+10)]*16/[n(n+1)] < 1 thereafter.
const n=27;
if(!(2n*BigInt(8*(n+10))*pow(4,2*n)<fac(n)*fac(n-1)))throw Error('Y bound failed');
// A_(m+1)/A_m=16/[m(m+1)]. Each summand of B has ratio
// 16/[m(m-3)] or 16/[m(m+3)], so product ratio < 1/2 for m>=33.
if(!(2*256 < m*m*(m+1)*(m-3)))throw Error('Geometric bound failed');
console.log(JSON.stringify({status:'EXACT_RATIONAL_CHECK_PASSED',scope:'Tail of squared physical far-field norm derivative beyond |n|=32 for ell=3, radii in [3,8]',absolute_tail_less_than:'1e-50',finite_mode_rounding_certified:false,sign_of_complete_derivative_certified:false,new_geometry_evaluated:false,tail_upper_rational:{numerator:tailN.toString(),denominator:tailD.toString()}},null,2));
