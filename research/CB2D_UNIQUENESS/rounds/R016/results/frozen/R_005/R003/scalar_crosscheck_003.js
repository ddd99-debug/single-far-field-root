'use strict';
// Reviewer-authored exact arithmetic diagnostic. No PDE/source solver.
// Independent implementation; not a repair of either author program.
const fs = require('fs'), path = require('path'), assert = require('assert');
function gcd(a,b) { a=a<0n?-a:a; b=b<0n?-b:b; while(b) [a,b]=[b,a%b]; return a; }
function Q(n,d=1n) { n=BigInt(n); d=BigInt(d); assert(d!==0n); if(d<0n){n=-n;d=-d;} const g=gcd(n,d); return {n:n/g,d:d/g}; }
const add=(a,b)=>Q(a.n*b.d+b.n*a.d,a.d*b.d), neg=a=>Q(-a.n,a.d), sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>Q(a.n*b.n,a.d*b.d), div=(a,b)=>Q(a.n*b.d,a.d*b.n), sq=a=>mul(a,a);
const pow=(a,n)=>Q(a.n**BigInt(n),a.d**BigInt(n)), cmp=(a,b)=>a.n*b.d-b.n*a.d;
const str=a=>`${a.n}/${a.d}`, from=s=>{const [n,d]=s.split('/');return Q(n,d);};
const N=n=>Q(n), abs=a=>a.n<0n?neg(a):a;
const output={status:'REVIEWER_AUTHORED_SCALAR_DIAGNOSTIC_ONLY',utc:new Date().toISOString(),checks:[]};
function check(name,pass,details={}) { assert(pass,name); output.checks.push({name,pass,...details}); }
const bl=Q(701558,100000),bu=Q(701559,100000),pl=Q(314159,100000),pu=Q(314160,100000),T=Q(161,100),eps=Q(1,200);
const rlo=sub(bl,T),rhi=add(bu,T),ahi=sub(rlo,eps),width=add(mul(N(2),T),eps);
const upper=add(div(sq(pu),sq(sub(rlo,Q(3,2)))),Q(1,3));
const lower=add(sub(div(sq(pl),sq(width)),div(N(1),mul(N(4),sq(ahi)))),div(N(48),mul(sq(pu),sq(rhi))));
const lowT=sub(div(sq(pl),sq(Q(601,200))),div(N(1),mul(N(4),sq(sub(sub(bl,Q(3,2)),eps)))));
const condition=mul(mul(div(N(96),pow(width,3)),pow(div(pl,N(4)),4)),sq(add(bl,Q(3,2))));
const M=add(rhi,mul(N(24),T)),reach=div(mul(N(4),sq(rlo)),mul(sq(pu),M));
const vals=[upper,lower,lowT,condition,reach],claims=[Q(981,1000),Q(1005,1000),Q(108,100),N(78),Q(1,4)];
const author=JSON.parse(fs.readFileSync(path.join(__dirname,'replay_C002/rational_budget_output_002.json'),'utf8'));
vals.forEach((v,i)=>{check(`C002 exact row ${i+1}`,cmp(v,from(author.rows[i].exact_rational))===0n,{value:str(v)});check(`C002 strict inequality ${i+1}`,i===0?cmp(v,claims[i])<0n:cmp(v,claims[i])>0n);});
// (3-9z)-(3-36z)(1-3z/2+3z^2/4)
// = z[126(1-z)^2+27z(1-z)+9z^2]/4, manifestly >=0 on [0,1].
const lhs=[N(0),Q(63,2),Q(-225,4),N(27)];
const rhs=[N(0),Q(126,4),Q(-252+27,4),Q(126-27+9,4)];
check('angular Barta polynomial identity',lhs.every((v,i)=>cmp(v,rhs[i])===0n),{nonnegative_basis_coefficients:['126/4','27/4','9/4']});
function partial(n,x,last) { let t=pow(div(x,N(2)),n); for(let j=2;j<=n;j++)t=div(t,N(j)); let sum=t; for(let j=1;j<=last;j++){t=mul(t,neg(div(sq(x),N(4*j*(n+j))))); sum=add(sum,t);} return sum; }
const j0=partial(0,Q(12,5),5),j1=partial(1,Q(351,50),21),area=sub(div(mul(Q(351,50),Q(41,25)),N(2)),div(sq(Q(41,25)),N(8)));
const supplied=JSON.parse(fs.readFileSync(path.join(__dirname,'../../../../input/inbox/R_THIRD_INPUT/COORDINATOR_NONLOCAL_LOCK_SCREEN_008.json'),'utf8').replace(/^\uFEFF/,''));
check('008 J0 exact lower partial sum',cmp(j0,from(supplied.J0_12_over_5_lower_sum_5))===0n&&j0.n>0n,{value:str(j0)});
check('008 J1 exact lower partial sum',cmp(j1,from(supplied.J1_351_over_50_lower_sum_21))===0n&&j1.n>0n,{value:str(j1)});
check('008 next-tail ratios <1',cmp(div(sq(Q(12,5)),N(4*6*6)),N(1))<0n&&cmp(div(sq(Q(351,50)),N(4*22*23)),N(1))<0n);
check('008 area and strict eigenvalue scalar bound',cmp(area,from(supplied.area_over_pi_upper))===0n&&cmp(Q(144,25),area)>0n,{area_over_pi:str(area),eigenvalue_lower:str(div(Q(144,25),area))});
check('008 lower-radius endpoint comparison',cmp(sub(N(7),Q(41,25)),N(4))>0n);
const j00=Q(-43806,10000000),j01=Q(148852,10000000),j10=Q(52681,10000000),j11=Q(-896631,10000000);
const det=sub(mul(j00,j11),mul(j01,j10)),row1=div(add(abs(j11),abs(j01)),abs(det)),row2=div(add(abs(j10),abs(j00)),abs(det));
check('C002 degree-target rational inverse',det.n>0n&&cmp(row1,N(334))<0n&&cmp(row2,N(32))<0n,{determinant:str(det),inverse_absolute_row1:str(row1),inverse_absolute_row2:str(row2)});
check('C002 event rectangle fits exact family',cmp(add(Q(1603939303,1000000000),Q(1,1000)),T)<0n);
output.limitations='Arithmetic conditional on stated exact root/pi premises. No source error, continuum inverse, PDE eigenvalue, numerical event or terminal acceptance is generated. 008 computation is a separate Node translation, not an executed Python replay.';
fs.writeFileSync(path.join(__dirname,'scalar_crosscheck_output_003.json'),JSON.stringify(output,null,2)+'\n');
console.log(JSON.stringify(output,null,2));
