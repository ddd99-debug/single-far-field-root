// Tiny exact rational audit; every mathematical scalar is BigInt.
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
const q=(n,d=1n)=>{const g=gcd(n,d);return {n:n/g,d:d/g};};
const add=(a,b)=>q(a.n*b.d+b.n*a.d,a.d*b.d);
const mul=(a,b)=>q(a.n*b.n,a.d*b.d);
const lt=(a,b)=>a.n*b.d<b.n*a.d;
const str=a=>`${a.n}/${a.d}`;
const assert=(v,s)=>{if(!v)throw Error(s);};
const den=6912n, wmin=625n-14400n, wmax=6561n;
assert(wmin > -2n*den && wmax < 2n*den,'w bounds');
const Fmax=add(q(225n,4n),q(4n)); assert(lt(Fmax,q(64n)),'outer wall margin');
const moment=add(q(106n,576n),q(25n,3600n));
assert(str(moment)==='55/288','shear moment');
const C=add(add(q(1n,100n),q(1n,324n)),mul(q(4n,49n),add(add(q(1n),q(1n,49n)),mul(moment,q(1n,3n)))));
const c=mul(q(-8n,49n),moment);
const bound=add(mul(q(10n),C),c);
const margin=add(q(1n),q(-bound.n,bound.d));
assert(lt(bound,q(1n)),'strict spectral trial bound');
console.log(JSON.stringify({role:'A_C107_AUTHOR',method:'Exact BigInt fractions only; analytical input pi^2 < 10',rectangle:'|X|<5, |Y|<9, 4<|Z-psi|<15/2, separate signs',w_interval_bounds:[str(q(wmin,den)),str(q(wmax,den))],outer_F_upper_bound:str(Fmax),shear_moment_coefficient:str(moment),rayleigh_pi2_coefficient:str(C),rayleigh_constant_term:str(c),rayleigh_strict_upper_bound:str(bound),strict_margin_below_one:str(margin),consequence_given_analytical_trial_proof:'lambda_2(D2 minus closure D1) < displayed bound < 1',not_computed:'spectrum at 1, actual fields, residual, inverse, adjoint witness, nonlinear correction'},null,2));
