'use strict';
// Rational full-program forward-error budget. The matching derivation states
// the binary64/twofold local-operation lemma and the sqrt arithmetic premise.
const fs=require('fs'),path=require('path'),E=require('./exact_constants_003.js');
const {S,I,A,M,D,U,scale,render}=E,L=I(256n,1n<<106n),Z=I(0),q=(n,d=1)=>I(n,d),tiny=n=>I(1n,10n**BigInt(n));
const plus=(...a)=>a.reduce(A,Z),times=(...a)=>a.reduce(M,I(1)),round=m=>M(L,m);
// Trigonometric series, reduced |x|<=3.142. Exact argument input error <=1e-27.
let x=q(3142,1000),xe=tiny(27),xx=M(x,x),xxe=plus(scale(M(x,xe),2),M(xe,xe),round(xx));
let tc=I(1),tce=Z,ts=x,tse=xe,cc=tc,ce=Z,ss=ts,se=tse;
function rec(v,e,n){let m=D(M(v,xx),q(n)),er=D(plus(M(v,xxe),M(xx,e),M(e,xxe),round(M(v,xx))),q(n));return [m,plus(er,round(m))];}
for(let k=1;k<=32;k++){[tc,tce]=rec(tc,tce,(2*k-1)*2*k);[ts,tse]=rec(ts,tse,2*k*(2*k+1));ce=plus(ce,tce,round(plus(cc,tc)));se=plus(se,tse,round(plus(ss,ts)));cc=A(cc,tc);ss=A(ss,ts);}
let trigError=plus(ce,se,tiny(57));
// The deliberately larger bound below includes argument construction for grid,
// parameter nodes, and multiplication by 4 in the wall definition.
const ET=tiny(25),Et=tiny(26),Eb=tiny(30),R=q(863,100),RP=q(642,100),SPEED=q(108,10),rlo=q(541,100),T=q(161,100);
let Er=plus(Eb,M(T,ET),Et,round(q(10))),Erp=plus(scale(plus(M(T,ET),Et),4),round(q(8))),Erpp=plus(scale(plus(M(T,ET),Et),16),round(q(30)));
let Es=D(plus(scale(plus(M(R,Er),M(RP,Erp)),2),M(Er,Er),M(Erp,Erp),round(q(300))),scale(rlo,2));Es=plus(Es,scale(M(L,SPEED),16));
let Ex=plus(M(R,ET),Er,round(R)),Enum=plus(M(plus(R,RP),ET),Er,Erp,round(q(20))),Enu=plus(D(Enum,rlo),D(M(q(16),Es),M(rlo,rlo)),round(q(4)));
// Euclidean-norm Lipschitz estimate avoids a false r_min^-1 loss in r.
let Edx=plus(scale(Ex,2),round(scale(R,2))),Edist=plus(scale(Edx,3),scale(M(L,q(18)),32));
let Edot=plus(scale(Edx,2),scale(M(q(18),Enu),2),round(q(80))),Eratio=plus(scale(plus(Edot,Edist),40),round(q(2)));
let Ej=plus(tiny(20),Edist),Ey=plus(tiny(19),scale(Edist,3300)),Elog=plus(scale(ET,1000),tiny(26));
let EA=plus(D(plus(M(SPEED,Ej),Es),q(12)),round(q(2))),EAK=plus(D(plus(M(SPEED,plus(Ej,Eratio)),Es),q(12)),round(q(3)));
let EPhi=plus(scale(plus(M(SPEED,Ey),scale(Es,6)),1,4),round(q(20))),EK=plus(scale(plus(M(SPEED,plus(Ey,scale(Eratio,80))),scale(Es,80)),1,4),round(q(300)));
let EBV=plus(EPhi,Elog,scale(EA,12),round(q(100))),EBK=plus(EK,Elog,scale(EAK,12),round(q(400)));
// Use component bounds and a factor 2 for complex modulus. Weights obey
// sum |W_N|<100, sum h=2pi<6.284. Density complex norm <6.
let kernelRound=scale(plus(scale(plus(EA,EAK),100),scale(plus(EBV,EBK),6284,1000)),12);
const qEvalError=tiny(21),qPropagation=scale(qEvalError,2000),summation=scale(M(L,q(20000)),1280),rhs=tiny(22),underflow=tiny(60);
let total=plus(kernelRound,qPropagation,summation,rhs,underflow);
let rows={trig_series_error:trigError,trig_allowance:ET,radial_error:Er,radial_derivative_error:Erp,speed_error:Es,position_component_error:Ex,normal_component_error:Enu,chord_error:Edist,normal_chord_ratio_error:Eratio,J_error:Ej,Y_error:Ey,log_diagonal_error:Elog,log_V_amplitude_error:EA,log_K_amplitude_error:EAK,regular_V_error:EBV,regular_K_error:EBK,weighted_kernel_density_error:kernelRound,q_evaluation_allowance:qEvalError,total_complex_residual_sample_error:total};
let out={status:'EXACT_RATIONAL_FORWARD_ERROR_BUDGET_CONDITIONAL_ON_THE_DOCUMENTED_BINARY64_OPERATION_LEMMA_AND_RANGE_CHECKS',rows:Object.fromEntries(Object.entries(rows).map(([k,v])=>[k,render(v)])),checks:{trig_series_below_allowance:trigError[1]<ET[0],whole_sample_below_1e_14:total[1]*10n**14n<S}};
fs.writeFileSync(path.join(__dirname,'full_round_budget_output_003.json'),JSON.stringify(out,null,2));console.log(JSON.stringify(out,null,2));
