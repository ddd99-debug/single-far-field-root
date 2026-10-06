// Exact functions.exec source used before B004. Uses its text output helper.
function add(p,q,c=1n){let r=new Map(p);for(let [k,v] of q){r.set(k,(r.get(k)||0n)+c*v);if(r.get(k)===0n)r.delete(k);}return r}
function mul(p,q){let r=new Map;for(let [i,u] of p)for(let[j,v]of q){let a=i.split(",").map(Number),b=j.split(",").map(Number),k=[a[0]+b[0],a[1]+b[1]].join(",");r.set(k,(r.get(k)||0n)+u*v)}return r}
function scale(p,c){return new Map([...p].map(([k,v])=>[k,v*c]))}
let one=new Map([["0,0",1n]]),xa=new Map([["1,0",1n]]),xb=new Map([["0,1",1n]]);
let A=[one,one],B=[new Map,scale(xa,-1n)];
for(let l=1;l<6;l++){A.push(add(scale(A[l],BigInt(2*l+1)),mul(mul(xa,xa),A[l-1]),-1n));B.push(add(scale(B[l],BigInt(2*l+1)),mul(mul(xa,xa),B[l-1]),-1n))}
const swap=p=>new Map([...p].map(([k,v])=>[k.split(",").reverse().join(","),v]));
let P=A.map((p,i)=>add(mul(p,swap(p)),mul(B[i],swap(B[i]))));
let Q=A.map((p,i)=>add(mul(p,swap(B[i])),mul(B[i],swap(p)),-1n));
for(let l=0;l<5;l++){let R=add(mul(P[l],Q[l+2]),mul(Q[l],P[l+2]),-1n);text({l,R:[...R].sort((x,y)=>x[0].localeCompare(y[0])).map(([k,v])=>[k,v.toString()])});}
