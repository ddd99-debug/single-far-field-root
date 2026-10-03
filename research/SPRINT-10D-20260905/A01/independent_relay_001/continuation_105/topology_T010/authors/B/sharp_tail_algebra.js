// Pure exact BigInt body for new Function(source)(); no matrix solve or sweep.
function gcd(a,b){while(b){[a,b]=[b,a%b];}return a<0n?-a:a;}
function q(a,b=1n){a=BigInt(a);b=BigInt(b);let g=gcd(a,b);return [a/g,b/g];}
function mul(a,b){return q(a[0]*b[0],a[1]*b[1]);}
function add(a,b){return q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);}
function div(a,b){return q(a[0]*b[1],a[1]*b[0]);}
function less(a,b){return a[0]*b[1]<b[0]*a[1];}
function fmt(a){return a[0]+'/'+a[1];}
function fact(n){let v=1n;for(let k=2n;k<=BigInt(n);k++)v*=k;return v;}
function df(n){let v=1n;for(let k=BigInt(n);k>0n;k-=2n)v*=k;return v;}
function rho(n){return q(16n*7n**BigInt(2*n+1),df(2*n+1)*df(2*n-1));}
function G(n){return q(20000n*70n**BigInt(n),df(2*n-1));}
let eta0=div(mul(q(12950),mul(rho(35),G(35))),q(96,100));
let etaH=div(mul(q(259000),mul(rho(35),rho(32))),q(96,100));
let etaprime0=div(mul(q(30000),mul(rho(35),G(35))),q(96,100));
let etaprimeH=div(mul(q(600000),mul(rho(35),rho(32))),q(96,100));
let polys=[];
for(let l=0;l<=5;l++){
 let a=[];for(let m=0;m<=l;m++)a.push(fact(l+m)/(fact(m)*fact(l-m)*2n**BigInt(m)));
 let c=[];for(let k=0;k<=2*l;k++){
   let z=0n;for(let m=0;m<=l;m++){let n=k-m;if(n>=0&&n<=l)z+=a[m]*a[n]*(n%2?-1n:1n);}
   if(k%2===0)z*=((k/2)%2?-1n:1n);
   c.push(z);
 }
 polys.push({l,coefficients_in_inverse_radius:c.map(String),odd_coefficients_zero:c.every((v,k)=>k%2===0||v===0n),even_coefficients_positive:c.every((v,k)=>k%2===1||v>0n)});
}
let er=q(101,1000),alpha=q(21,100),beta=q(9),u=q(9,100),v=q(1,10);
let L0=add(add(mul(alpha,er),mul(mul(add(v,u),add(alpha,beta)),mul(q(4),er))),mul(mul(add(mul(u,u),mul(v,v)),beta),mul(q(16),er)));
let L1=add(mul(add(alpha,beta),mul(q(4),er)),mul(mul(mul(q(2),u),beta),mul(q(16),er)));
let L2=mul(mul(q(2),beta),mul(q(16),er));
return {
 scope:'Exact factorial/rational identities and actual source-tail suppression only; no root sign certified.',
 hankel_modulus_polynomials_through_5:polys,
 eta_constant:fmt(eta0),eta_constant_below_1e_minus_15:less(eta0,q(1,10n**15n)),
 eta_H_coefficient:fmt(etaH),eta_H_coefficient_below_1e_minus_67:less(etaH,q(1,10n**67n)),
 eta_prime_constant:fmt(etaprime0),eta_prime_constant_below_1e_minus_15:less(etaprime0,q(1,10n**15n)),
 eta_prime_H_coefficient:fmt(etaprimeH),eta_prime_H_coefficient_below_1e_minus_67:less(etaprimeH,q(1,10n**67n)),
 low_row_norm_upper:fmt(L0),below_1:less(L0,q(1)),
 low_row_first_derivative_upper:fmt(L1),below_7:less(L1,q(7)),
 low_row_second_derivative_upper:fmt(L2),below_30:less(L2,q(30)),
 inverse_relative_derivative_upper:fmt(q(289000,711)),below_407:less(q(289000,711),q(407)),
 new_scattering_solves:0,new_finite_linear_solves:0,parameter_sweeps:0
};
