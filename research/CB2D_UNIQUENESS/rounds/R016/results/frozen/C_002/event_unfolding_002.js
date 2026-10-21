'use strict';
const fs=require('fs'),path=require('path');
const {add,sub,sc,abs2}=require('./source_probe_001.js');
const {forward,audit}=require('./event_nystrom_002.js');
const N=Number(process.argv[2]||192),eta=Number(process.argv[3]||.05),rows=[];
const put=x=>{rows.push(x);console.log(JSON.stringify(x));fs.writeFileSync(path.join(__dirname,`event_unfolding_N${N}_eta${eta}_output_002.json`),JSON.stringify({status:'DISCOVERY_ONLY_NONINTERVAL',N,eta,rows},null,2));};
let roots=[];for(let sign of [1,-1]){let t=1.604,theta=sign*.3067;for(let it=0;it<8;it++){let F=forward(t,N,4,eta),X=F.evalq(theta),d=1e-4,dt=sc(sub(forward(t+d,N,4,eta).evalq(theta).q,forward(t-d,N,4,eta).evalq(theta).q),1/(2*d)),dq=X.dq,det=dt[0]*dq[1]-dt[1]*dq[0],st=(-X.q[0]*dq[1]+X.q[1]*dq[0])/det,sth=(-dt[0]*X.q[1]+dt[1]*X.q[0])/det;put({kind:'newton',sign,it,t,theta,q:X.q,det,dt,dtheta:dq,step:[st,sth]});if(Math.sqrt(abs2(X.q))<1e-9){roots.push({t,theta});break;}t+=st;theta+=sth;}}
if(roots.length===2){let lo=Math.min(...roots.map(x=>x.t)),hi=Math.max(...roots.map(x=>x.t));for(let t of [lo-.01,(lo+hi)/2,hi+.01]){let F=forward(t,N,4,eta);put({kind:'between_events',t,roots,...audit(F)});}}
