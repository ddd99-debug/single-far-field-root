// Bounded IEEE-double diagnostic ONLY. No zero or interval certificate.
import fs from 'node:fs';
import path from 'node:path';
const base=path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/,'$1'));
const K=40,L=240;
function bessel(t){
 const j=Array(L+1),y=Array(L+1); y[0]=-Math.cos(t)/t; y[1]=-Math.cos(t)/(t*t)-Math.sin(t)/t;
 j[0]=Math.sin(t)/t; j[1]=Math.sin(t)/(t*t)-Math.cos(t)/t;
 for(let l=1;l<L;l++){y[l+1]=(2*l+1)/t*y[l]-y[l-1]; if(l+1<Math.max(t-10,2))j[l+1]=(2*l+1)/t*j[l]-j[l-1];}
 // Miller downward recurrence, with normalization by exact j0,j1.
 let a=0,b=1; const tmp=Array(L+1);const top=L+80;
 for(let l=top;l>=1;l--){let c=(2*l+1)/t*b-a;a=b;b=c;if(l-1<=L)tmp[l-1]=b; if(Math.abs(b)>1e150){a*=1e-150;b*=1e-150;for(let z=l-1;z<=L;z++)if(tmp[z]!==undefined)tmp[z]*=1e-150;}}
 const scale=Math.abs(j[0])>Math.abs(j[1])?j[0]/tmp[0]:j[1]/tmp[1];for(let l=0;l<=L;l++)j[l]=tmp[l]*scale;
 return{j,y};
}
const B=bessel(K),out=[];
for(const t of [1,2,2.3,3,4,5,8,10,15,20,25,30,35,38,39,39.9]){
 const T=bessel(t);let re=0,im=0,c=1,abs=0;
 for(let l=0;l<=L;l+=2){if(l>0)c*=(l-1)/l;const ratio=B.j[l]/B.y[l];
 const real=(T.j[l]-ratio*T.y[l])/(1+ratio*ratio);const imag=ratio*real;const factor=(2*l+1)*c;
 if(!Number.isFinite(real)||!Number.isFinite(imag))break;
 re+=factor*real;im+=factor*imag;abs+=factor*Math.hypot(real,imag);}
 out.push({t,re,im,sum_abs:abs,condition_estimate:abs/Math.hypot(re,im),level:'NONRIGOROUS_DOUBLE_DIAGNOSTIC'});
}
const signs=[];const T=bessel(2);for(let l=0;l<40;l+=2){const w=T.j[l]*B.y[l]-B.j[l]*T.y[l];signs.push({l,jK:B.j[l],yK:B.y[l],jKw2:B.j[l]*w,ratio_yK_jK:B.y[l]/B.j[l]});}
const output={K,L,warning:'Infinite tail not enclosed; double recurrence roundoff not bounded. Diagnostic only.',points:out,low_mode_test_at_t2:signs};
fs.writeFileSync(path.join(base,'equator-diagnostic.json'),JSON.stringify(output,null,2)+'\n');console.log(JSON.stringify(output,null,2));
