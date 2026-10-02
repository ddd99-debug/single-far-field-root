// Exact sphere moments prove distinct centered second moments for the finite family.
'use strict';
const {Rat,Poly,C,V,zero}=require('./edge_compatibility.js');
// Reuse formal variable slots: b=x, v=y, L=z, A0=tau. No psi operator is used.
const x=V('b'),y=V('v'),z=V('L'),tau=V('A0');
function pow(p,n){let r=C(1);while(n--)r=r.mul(p);return r;}
function df(n){let p=1n;for(let j=n;j>0;j-=2)p*=BigInt(j);return p;}
function average(p){let out=zero();for(let[k,c]of p.m){let e=k.split(',').map(Number);if(e[0]%2||e[1]%2||e[2]%2)continue;let factor=new Rat(df(e[0]-1)*df(e[1]-1)*df(e[2]-1),df(e[0]+e[1]+e[2]+1));e[0]=e[1]=e[2]=0;let term=new Poly(new Map([[e.join(','),c.mul(factor)]]));out=out.add(term);}return out;}
function interval(p,lo,hi){let lower=new Rat(0),upper=new Rat(0);for(let[k,c]of p.m){let e=k.split(',').map(Number);if(e.some((n,i)=>i!==3&&n))throw Error('non-tau variable');let l=new Rat(1),u=new Rat(1);for(let j=0;j<e[3];j++){l=l.mul(lo);u=u.mul(hi);}if(c.n>=0n){lower=lower.add(c.mul(l));upper=upper.add(c.mul(u));}else{lower=lower.add(c.mul(u));upper=upper.add(c.mul(l));}}return {lower:lower.str(),upper:upper.str(),strict_positive:lower.n>0n,strict_negative:upper.n<0n};}
const rho=C(1).add(x).add(pow(x,2).scale(new Rat(1,10))).add(pow(x,4).scale(new Rat(2,5))).add(tau.mul(pow(x,2)).mul(y).mul(z));
const volume=average(pow(rho,3)).scale(new Rat(1,3));
const first=average(x.mul(pow(rho,4))).scale(new Rat(1,4));
const xx=average(pow(x,2).mul(pow(rho,5))).scale(new Rat(1,5));
const yy=average(pow(y,2).mul(pow(rho,5))).scale(new Rat(1,5));
const yz=average(y.mul(z).mul(pow(rho,5))).scale(new Rat(1,5));
const diffPlus=volume.mul(xx.sub(yy).sub(yz)).sub(first.mul(first));
const diffMinus=volume.mul(xx.sub(yy).add(yz)).sub(first.mul(first));
const lo=new Rat(1,40),hi=new Rat(1,20);
const items={volume,first_x:first,second_xx:xx,second_yy:yy,second_yz:yz,
  volume_times_centered_x_minus_plus:diffPlus,volume_times_centered_x_minus_minus:diffMinus};
console.log(JSON.stringify({method:'exact polynomial sphere moments with rational interval bounds',normalization:'integrals divided by4pi; a=1, without loss for sign tests; A0=tau',tau_interval:['1/40','1/20'],
  moments:Object.fromEntries(Object.entries(items).map(([n,p])=>[n,{polynomial:p.str(),interval:interval(p,lo,hi)}])),
  interpretation:'The centroid lies on e1. Covariance is diagonal in(e1,(e2+e3)/sqrt2,(e2-e3)/sqrt2). Positive second_yz separates the latter two; nonzero signed differences separate the first. Three distinct centered second moments rule out any continuous rotation axis.'},null,2));

