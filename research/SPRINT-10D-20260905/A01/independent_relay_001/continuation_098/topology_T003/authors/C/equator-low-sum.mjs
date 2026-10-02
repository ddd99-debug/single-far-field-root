// NONRIGOROUS scout for a finite LOWER sum; analytical remaining tail is positive.
import fs from 'node:fs';
import path from 'node:path';
const base=path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/,'$1'));
function vals(t,L){const j=[Math.sin(t)/t,Math.sin(t)/t**2-Math.cos(t)/t], y=[-Math.cos(t)/t,-Math.cos(t)/t**2-Math.sin(t)/t];for(let l=1;l<L;l++){j[l+1]=(2*l+1)/t*j[l]-j[l-1];y[l+1]=(2*l+1)/t*y[l]-y[l-1];}return{j,y};}
const K=40,B=vals(K,80),rows=[];
for(const cap of [38,40,42,44,46,48,50,60]){let min=Infinity,at=0,negative=[];for(let m=1;m<4000;m++){const t=m/100,T=vals(t,cap);let sum=0,c=1;for(let l=0;l<=cap;l+=2){if(l)c*=(l-1)/l;sum+=(2*l+1)*c*B.j[l]*(T.j[l]*B.y[l]-B.j[l]*T.y[l])/(B.j[l]**2+B.y[l]**2);}const normalized=sum/(40-t);if(normalized<min){min=normalized;at=t;}if(sum<=0)negative.push(t);}rows.push({cap,min,at,negative_range:negative.length?[negative[0],negative.at(-1)]:null});}
fs.writeFileSync(path.join(base,'equator-low-sum.json'),JSON.stringify({warning:'double and finite sample only; no certificate',rows},null,2)+'\n');console.log(rows);
