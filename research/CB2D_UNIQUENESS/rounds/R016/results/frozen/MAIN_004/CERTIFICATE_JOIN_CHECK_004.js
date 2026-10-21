'use strict';
// MAIN author cross-check. No seed solve, kernel-grid replay, or independent
// full-program certification is claimed. Imports have no top-level file writes.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const base=path.resolve(__dirname,'../../../input/inbox/MAIN_FOURTH_INPUT/C_003');
if(!base.startsWith(process.cwd()+path.sep))throw Error('workspace boundary');
const E=require(path.join(base,'analytic_budget_003.js'));
const {S,I,A,N,U,M,D,scale,abs,pad,ddInterval,render,pi,ln2,gamma,j}=E;
const read=n=>JSON.parse(fs.readFileSync(path.join(base,n),'utf8'));
const F=read('source_residual_N1280_T24_003.json'),seed=read('source_seed_N256_T7_003.json');
const checks={},data={};
function check(name,ok){checks[name]=!!ok;if(!ok)throw Error(name);}
check('full_grid_dimensions',F.rows.length===24&&F.rows.every(r=>r.n===1280&&r.rv.length===1280&&r.ra.length===1280));
check('seed_dimensions',seed.n===256&&seed.nt===7&&seed.coef.length===7&&seed.coef.every(r=>r.length===257));
let words=0,maxRatio=0;
function checkTable(T){for(const row of T)for(const c of row)for(const w of c){checkWord(w);}}
function checkWord(w){if(!Array.isArray(w)||w.length!==2||!w.every(Number.isFinite))throw Error('invalid twofold');
  words++;if(w[0]===0){if(w[1]!==0)throw Error('unnormalized zero high word');}
  else{let ratio=Math.abs(w[1])/(2**-53*Math.abs(w[0]));maxRatio=Math.max(maxRatio,ratio);if(ratio>1)throw Error('unnormalized twofold');}}
checkTable(seed.coef);checkTable(F.bounds.V.coef);checkTable(F.bounds.A.coef);
for(const row of F.rows){checkTable([row.rv]);checkTable([row.ra]);}
data.numeric_data={twofold_words_checked:words,max_low_to_u_high:maxRatio,scope:'All coefficient words parsed/normalized; no fresh continuum residual execution.'};
function sumTable(T,derivative=false){let z=I(0);for(const row of T)for(let m=0;m<row.length;m++){const c=row[m].map(ddInterval);z=A(z,scale([0n,abs(c[0])+abs(c[1])],derivative?Math.min(m,row.length-m):1));}return z;}
const av=sumTable(F.bounds.V.coef),aa=sumTable(F.bounds.A.coef),ad=sumTable(F.bounds.V.coef,true);
let maxRow=I(0);for(const row of F.rows)for(const key of ['rv','ra']){const z=sumTable([row[key]]);if(z[1]>maxRow[1])maxRow=z;}
const eps=A(I(1n,10n**14n),E.quad),err=A(A(scale(eps,180),E.thetaTail),scale(E.tTail,18));
const errD=A(A(scale(eps,115200),E.thetaDerivativeTail),scale(E.tTail,11520));
const dV=A(A(av,err),I(1n,10n**15n)),dA=A(A(aa,err),I(1n,10n**15n)),dD=A(A(ad,errD),I(1n,10n**12n));
const forward=A(A(scale(dA,1901),scale(dV,2009)),scale(dD,110));
const poly=read('finite_enclosures_output_003.json').approximant.q_minus_exact_decimal_linear_map_component_bounds.map(x=>x.scaled_interval.map(BigInt));
const re=A(poly[0],forward),im=A(poly[1],forward);
const saved=read('final_enclosure_output_003.json').values;
for(const [name,z] of Object.entries({finite_residual_V_coefficient_sum:av,finite_residual_A_coefficient_sum:aa,finite_residual_V_theta_coefficient_sum:ad,uniform_deltaV:dV,uniform_deltaA:dA,uniform_deltaD:dD,full_continuum_source_error:forward,Re_rectangle_error:re,Im_rectangle_error:im})){
  check('exact_saved_'+name,z.every((x,i)=>x===BigInt(saved[name].scaled_interval[i])));
}
check('both_components_below_target',[re,im].every(z=>z[1]*10000000n<2n*S));
check('posttransform_bootstrap',maxRow[1]*100000000000n<5n*S);
const J=[[I(-43806,10000000),I(148852,10000000)],[I(52681,10000000),I(-896631,10000000)]];
const det=U(M(J[0][0],J[1][1]),M(J[0][1],J[1][0]));
const emax=re[1]>im[1]?re:im,row1=D(A(N(J[1][1]),J[0][1]),det),row2=D(A(J[1][0],N(J[0][0])),det);
const e1=M(row1,emax),e2=M(row2,emax);
check('degree_face_t',e1[1]*1000n<S);check('degree_face_theta',e2[1]*10000n<S);
data.join={deltaV:render(dV),deltaA:render(dA),deltaD:render(dD),continuum:render(forward),real:render(re),imag:render(im),preconditioned_t:render(e1),preconditioned_theta:render(e2)};
// A direct real-axis ODE energy bound for H0, independent of Watson monotonicity.
let term=I(1,2),h=I(0),hp=I(1),ss=M(U(hp,scale(gamma,2)),term);
for(let n=1;n<=100;n++){term=N(D(term,I(4*n*(n+1))));h=A(h,I(1,n));hp=A(hp,I(1,n+1));ss=A(ss,M(U(A(h,hp),scale(gamma,2)),term));}
ss=pad(ss,10000n);
let tt=I(1),hh=I(0),s0=I(0);for(let n=1;n<=100;n++){tt=N(D(tt,I(4*n*n)));hh=A(hh,I(1,n));s0=A(s0,M(hh,tt));}s0=pad(s0,10000n);
const j0=j(0,I(1)),j1=j(1,I(1)),y0=scale(D(U(M(U(gamma,ln2),j0),s0),pi),2),y1=D(U(U(scale(M(N(ln2),j1),2),I(2)),ss),pi);
const sq=x=>M(x,x),H0sq=A(sq(j0),sq(y0)),wr=U(scale(j0,1,2),j1),wi=U(scale(y0,1,2),y1);
const energy=A(A(sq(wr),sq(wi)),scale(H0sq,5,4));
check('H0_energy_at_one_below_1_5',energy[1]*2n<3n*S);
data.H0_direct_energy={energy_at_one:render(energy),scope:'For w=sqrt(r)H0, E prime=-|w|^2/(2r^3). Hence |H0(r)|<sqrt(1.5/r)<1.3 on r>=1. New MAIN author derivation, not R004-reviewed.'};
// Exact scalar connections of coordinator012, without running its writer.
const bl=I(701558,100000),bu=I(701559,100000),pl=I(314159,100000),pu=I(314160,100000);
const sl=I(141421,100000),su=I(141422,100000),cl=I(92387,100000),cu=I(92389,100000),yl=I(38268,100000),yu=I(38269,100000);
check('sqrt2_bracket',sq(sl)[1]<2n*S&&sq(su)[0]>2n*S);
check('halfangle_cos_bracket',sq(cl)[1]<scale(A(I(2),sl),1,4)[0]&&sq(cu)[0]>scale(A(I(2),su),1,4)[1]);
check('halfangle_sin_bracket',sq(yl)[1]<scale(U(I(2),su),1,4)[0]&&sq(yu)[0]>scale(U(I(2),sl),1,4)[1]);
check('center_x',U(M(bl,cl),scale(pu,2))[0]>0n&&U(M(bu,cu),scale(pl,2))[1]<I(1,5)[0]);
check('center_y',U(pl,M(bu,yu))[0]>0n&&U(pu,M(bl,yl))[1]<I(47,100)[0]);
const speed=I(1077,100),rmin=U(bl,I(161,100)),rmax=A(bu,I(161,100));
check('full_speed',A(sq(rmax),sq(I(644,100)))[1]<sq(speed)[0]);
check('full_chord',D(scale(rmin,2),pu)[0]>I(344,100)[1]);
check('full_length',scale(M(pu,speed),2)[1]<sq(I(823,100))[0]);
check('full_log_row',D(scale(speed,4),I(344,100))[1]<sq(I(354,100))[0]);
const center=scale(A(U(I(1),scale(sq(I(1,5)),1,2)),U(I(1),scale(sq(I(47,100)),1,2))),1,2);
check('fixed_arc',U(center,scale(speed,1,100))[0]>I(4,5)[1]);
const mass=M(M(sq(I(4,5)),I(1,50)),I(27,5));check('plane_arc_mass',mass[0]>sq(I(13,50))[1]);
const row=A(M(I(13,40),I(823,100)),M(I(13,80),I(177,50)));
check('row_coefficient_equals_13_over_4',row[0]<=I(13,4)[1]&&row[1]>=I(13,4)[0]);
check('operator_below_27',M(I(13,4),I(823,100))[1]<27n*S);check('source_floor',I(13,1350)[0]>I(9,1000)[1]);
data.floor={fixed_arc_mass_lower:render(mass),row_coefficient:render(row),operator_coefficient:render(M(I(13,4),I(823,100))),source_lower:render(I(13,1350)),scope:'Scalar audit plus new direct H0 energy derivation; no physical far-field floor or asymmetric radius.'};
const ranges=read('arithmetic_range_audit_output_003.json'),angle=read('arithmetic_angle_audit_output_003.json');
check('range_receipt_complete',ranges.status==='ALL_FINITE_ARITHMETIC_RANGES_CHECKED'&&ranges.rows.length===24&&ranges.rows.at(-1).chord_pairs_checked===39290880);
check('angle_receipt_complete',angle.pairs===1637120&&angle.maxExponentDifference===0);
for(const n of ['finite_enclosures_output_003.json','analytic_budget_output_003.json','full_round_budget_output_003.json','round_majorants_output_003.json','exact_constants_output_003.json'])check('saved_checks_'+n,Object.values(read(n).checks).every(Boolean));
const hashes={};for(const n of ['source_seed_N256_T7_003.json','source_residual_N1280_T24_003.json','final_enclosure_output_003.json'])hashes[n]=crypto.createHash('sha256').update(fs.readFileSync(path.join(base,n))).digest('hex');
const out={recorded_utc:new Date().toISOString(),status:'MAIN_AUTHOR_FINAL_JOIN_AND_SCALAR_CHECK_ONLY',all_checks_pass:Object.values(checks).every(Boolean),checks,data,hashes,not_replayed:['39-million-pair range computation','1280-by-24 forward residual kernel computation','independent R005 review'],scope:'No whole verifier, no new physical solve, no R005 acceptance or derivative/event-uniqueness certification.'};
const target=path.join(__dirname,'CERTIFICATE_JOIN_OUTPUT_004.json');fs.writeFileSync(target,JSON.stringify(out,null,2),{flag:'wx'});console.log(JSON.stringify(out,null,2));
