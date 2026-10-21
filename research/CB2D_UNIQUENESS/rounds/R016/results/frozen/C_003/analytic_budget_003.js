'use strict';
const fs=require('fs'),path=require('path'),E=require('./exact_constants_003.js');
const {S,I,A,U,M,D,pad,abs,scale,pi,render}=E;
function exp(x){let t=I(1),v=t;for(let k=1;k<=200;k++){t=D(M(t,x),I(k));v=A(v,t);}return pad(v,2n*abs(D(M(t,x),I(201))));}
function power(a,n){let z=I(1);while(n){if(n%2)z=M(z,a);a=M(a,a);n=Math.floor(n/2);}return z;}
const e56=exp(I(56,100)),cosh56=scale(A(e56,D(I(1),e56)),1,2),t0=I(1603939303,1000000000),b0=I(701558,100000),b1=I(701559,100000),dt=I(3201,100000),tc=I(1636,1000);
let lower=U(U(U(b0,t0),scale(M(t0,U(e56,I(1))),4)),scale(M(dt,e56),4)),upper=A(b1,scale(M(tc,e56),4)),radius=M(I(102,100),A(b1,M(tc,cosh56))),secondDivided=A(M(b1,exp(I(42,100))),scale(M(tc,A(scale(exp(I(98,100)),25),scale(exp(I(7,10)),9))),1,2));
const sigma=I(14,100),ee=D(I(1),exp(sigma)),em=power(ee,640),eN=power(ee,1280),den=U(I(1),ee),MB=I(10n**18n),thetaTail=D(scale(M(MB,em),4),den),thetaDerivativeTail=scale(M(MB,M(em,A(D(I(640),den),D(ee,M(den,den))))),4),quad=A(scale(thetaTail,16),D(scale(M(M(pi,MB),eN),4),U(I(1),eN))),tTail=D(scale(M(MB,I(1n,64n**24n)),4),I(63,64));
let h640=I(0),h24=I(0);for(let k=1;k<=640;k++)h640=A(h640,I(1,k));for(let k=1;k<=24;k++)h24=A(h24,I(1,k));
let rows={D_lower:lower,D_upper:upper,complex_position_norm_upper:radius,second_divided_difference_upper:secondDivided,exp19:exp(I(19)),quadrature_error:quad,theta_interpolation_tail:thetaTail,theta_derivative_tail:thetaDerivativeTail,parameter_interpolation_tail:tTail,theta_Lebesgue_bound:A(I(2),scale(h640,2)),parameter_Lebesgue_bound:A(I(2),scale(h24,2))};
let checks={D_lower_above_035:lower[0]*100n>35n*S,D_upper_below_19:upper[1]<19n*S,position_below_91:radius[1]*10n<91n*S,second_difference_below_100:secondDivided[1]<100n*S,exp19_below_2e8:rows.exp19[1]<200000000n*S,quadrature_below_1e_18:quad[1]*10n**18n<S,Lebesgue_theta_below_18:rows.theta_Lebesgue_bound[1]<18n*S,Lebesgue_parameter_below_10:rows.parameter_Lebesgue_bound[1]<10n*S};
let out={status:'EXACT_RATIONAL_ANALYTIC_TAIL_AND_GEOMETRY_BUDGET',rows:Object.fromEntries(Object.entries(rows).map(([k,v])=>[k,render(v)])),checks};
if(require.main===module){fs.writeFileSync(path.join(__dirname,'analytic_budget_output_003.json'),JSON.stringify(out,null,2));console.log(JSON.stringify(out,null,2));}
module.exports={...E,exp,power,thetaTail,thetaDerivativeTail,quad,tTail,rows,checks};
