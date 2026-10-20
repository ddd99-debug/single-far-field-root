// Exact polynomial replay of equation (5.4), without dependencies or floats.
// Run: node results/R015_R/ALGEBRA_REPLAY_001.mjs
// It checks algebra only, not the PDE argument or any physical endpoint.
const zeroKey = '0,0,0,0';
const scalar = n => n === 0n ? new Map() : new Map([[zeroKey, n]]);
const variable = j => {
  const e = [0, 0, 0, 0]; e[j] = 1;
  return new Map([[e.join(','), 1n]]);
};
function add(...ps) {
  const r = new Map();
  for (const p of ps) for (const [e, c] of p) r.set(e, (r.get(e) || 0n) + c);
  for (const [e, c] of r) if (c === 0n) r.delete(e);
  return r;
}
function scale(n, p) {
  return new Map([...p].map(([e, c]) => [e, n*c]).filter(([,c])=>c!==0n));
}
function mul(p, q) {
  const r = new Map();
  for (const [ep, cp] of p) for (const [eq, cq] of q) {
    const a = ep.split(',').map(Number), b = eq.split(',').map(Number);
    const e = a.map((x,j)=>x+b[j]).join(',');
    r.set(e, (r.get(e)||0n)+cp*cq);
  }
  for (const [e,c] of r) if(c===0n) r.delete(e);
  return r;
}
const eq = (p,q) => p.size===q.size && [...p].every(([e,c])=>q.get(e)===c);
const ma = (...ms) => [0,1].map(i=>[0,1].map(j=>add(...ms.map(m=>m[i][j]))));
const ms = (p,m) => m.map(row=>row.map(v=>mul(p,v)));
const mt = m => [0,1].map(i=>[0,1].map(j=>m[j][i]));
const mm = (a,b) => [0,1].map(i=>[0,1].map(j=>add(...[0,1].map(l=>mul(a[i][l],b[l][j])))));
const meq = (a,b) => [0,1].every(i=>[0,1].every(j=>eq(a[i][j],b[i][j])));
const det = m => add(mul(m[0][0],m[1][1]),scale(-1n,mul(m[0][1],m[1][0])));
const adj = m => [[m[1][1],scale(-1n,m[0][1])],[scale(-1n,m[1][0]),m[0][0]]];
function specialize(p, images) {
  let out=scalar(0n);
  for(const [ep,c] of p) {
    let term=scalar(c); const powers=ep.split(',').map(Number);
    for(let j=0;j<4;j++) for(let l=0;l<powers[j];l++) term=mul(term,images[j]);
    out=add(out,term);
  }
  return out;
}
const [a,b,c,d]=[0,1,2,3].map(variable);
const one=scalar(1n), nil=scalar(0n), neg=scalar(-1n);
const I=[[one,nil],[nil,one]], B=[[a,b],[c,d]], tr=add(a,d), determinant=det(B);
const J=add(one,tr,determinant), C=ma(ms(tr,I),ms(neg,B));
const A1=ma(ms(tr,I),ms(neg,B),ms(neg,mt(B)));
const numerator=ma(mm(C,mt(C)),ms(scale(-1n,determinant),I),ms(scale(-1n,add(tr,determinant)),A1));
const adjIB=adj(ma(I,B));
const lhs=mm(adjIB,mt(adjIB)), rhs=ma(ms(J,ma(I,A1)),numerator);
const dilation=[a,nil,nil,a];
const predicates={
  det_I_plus_B_equals_1_trace_det: eq(det(ma(I,B)),J),
  C_is_adj_B: meq(C,adj(B)),
  adj_I_plus_B_equals_I_plus_C: meq(adjIB,ma(I,C)),
  quadratic_metric_numerator_identity_all_four_entries: meq(lhs,rhs),
  linear_metric_is_symmetric: meq(A1,mt(A1)),
  linear_metric_is_traceless_in_dimension_two: eq(add(A1[0][0],A1[1][1]),nil),
  dilation_metric_correction_is_exactly_zero:
    [...numerator.flat(),...A1.flat()].every(p=>eq(specialize(p,dilation),nil)),
  dilation_J_equals_one_plus_t_squared: eq(specialize(J,dilation),mul(add(one,a),add(one,a)))
};
console.log(JSON.stringify({arithmetic:'exact BigInt coefficients in Z[a,b,c,d]',
  scope:'coefficient identity only; no PDE or physical-root certification',
  predicates,all_pass:Object.values(predicates).every(Boolean)},null,2));
if (!Object.values(predicates).every(Boolean)) process.exitCode=1;
