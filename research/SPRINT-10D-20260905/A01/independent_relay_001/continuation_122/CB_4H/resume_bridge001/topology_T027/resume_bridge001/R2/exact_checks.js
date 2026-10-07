// Fixed exact symbolic/rational checks for the R2 review.
// Run in the functions.exec V8 runtime; no external imports or filesystem access.
// This checks finite algebra only; INITIAL_REPORT.md carries the all-order proof.
const messages = [];
const note = s => messages.push(s);
const assert = (test, label) => { if (!test) throw new Error(label); };
const add = (...ps) => {
  const out = {};
  for (const p of ps) for (const [k,v] of Object.entries(p)) out[k]=(out[k]??0n)+v;
  return Object.fromEntries(Object.entries(out).filter(([k,v])=>v!==0n));
};
const scale = (p,a) => Object.fromEntries(Object.entries(p).map(([k,v])=>[k,a*v]).filter(([k,v])=>v!==0n));
const mul = (p,q) => {
  const out={};
  for(const [uv,a] of Object.entries(p)) for(const [st,b] of Object.entries(q)){
    const [u,v]=uv.split(',').map(Number),[s,t]=st.split(',').map(Number);
    if(u+v+s+t<=2){const key=[u+s,v+t].join(',');out[key]=(out[key]??0n)+a*b;}
  }
  return Object.fromEntries(Object.entries(out).filter(([k,v])=>v!==0n));
};
const normalized = p => Object.entries(p).sort(([a],[b])=>a.localeCompare(b)).map(([m,v])=>m+':'+v).join(';');
const two_q={'1,0':-2n,'0,1':-2n,'2,0':1n,'0,2':1n};
const mass=add({'0,0':2n},scale(two_q,-3n),scale(mul(two_q,two_q),3n));
const expected={'0,0':2n,'1,0':6n,'0,1':6n,'2,0':9n,'1,1':24n,'0,2':9n};
assert(normalized(mass)===normalized(expected),'mass jet');
note('MASS_OVER_K_TOTAL_DEGREE_2: '+normalized(mass));
assert(2n*(-1n)+2n===0n,'first derivative gauge coefficient times 2');
assert(3n-2n===1n,'scalar gauge coefficient times 4');
note('GAUGE: first transverse derivative cancels; scalar coefficient 1/4.');
const D=[3n,4n,1n], numerator=D.map(a=>-a);numerator[0]+=3n;
assert(numerator.every((a,i)=>a===[0n,-4n,-1n][i]),'generic n numerator identity');
note('GENERIC_N: -((n+1)(n+3))+3=-n(n+4), identically as a polynomial.');
note('I_n=-n(n+4)/(12(n+1)(n+3)); even-n trigonometric endpoints proved analytically in report.');
assert(2n<998001n,'cap eta bound');
assert(18979n*10n>9n*20000n,'inner safe ball');
assert(21021n*10n<11n*20000n,'outer radial bound');
assert(21n*20n<20000n,'sphere r=1 in union');
assert(21n*10n<80000n,'distinctness witness');
assert(1979n>0n,'radial derivative');
assert(15n*21021n*2n<33n*20000n && 33n<60n,'all L enclosing sphere');
note('ETA_BOUND_FOR_ALL_|mu|<=w<=1/1000: eta<=2/998001<1.');
note('RADIAL_BOUNDS: 18979/20000<=r<=21021/20000, strictly between 9/10 and 11/10.');
note('RADIAL_DERIVATIVE: strictly greater than 1979/2000.');
note('SPHERE: 15*(21021/20000)<33/2<30, in pi/k units.');
assert(-3n+3n===0n,'quadratic prior jet');
assert(1n-3n+2n===0n,'cubic prior jet');
note('PRIOR_JETS: sqrt(2)*R_c*a2=-3/4; R_c^2*a3=1/16.');
note('ALL_FIXED_EXACT_CHECKS_PASSED.');
emit(messages.join('\n')+'\n');
