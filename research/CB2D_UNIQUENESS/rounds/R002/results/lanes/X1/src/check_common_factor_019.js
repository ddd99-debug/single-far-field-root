// Exact formal divisibility test. JavaScript function body; no floating point.
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g];};
const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), neg=a=>[-a[0],a[1]], sub=(a,b)=>add(a,neg(b)), mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]), div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]);
const fac=n=>{let r=1n;for(let j=2;j<=n;j++)r*=BigInt(j);return r;};
const choose=(n,j)=>Q(fac(n),fac(j)*fac(n-j)), show=a=>a[1]===1n?String(a[0]):a[0]+"/"+a[1];
const zero=n=>Array.from({length:n+1},()=>Q(0));
const padd=(p,q,s=Q(1))=>p.map((v,j)=>add(v,mul(q[j]||Q(0),s)));
const pmul=(p,q)=>{let r=zero(p.length+q.length-2);for(let i=0;i<p.length;i++)for(let j=0;j<q.length;j++)r[i+j]=add(r[i+j],mul(p[i],q[j]));return r;};
function harmonic(n,part){return Array.from({length:n+1},(_,j)=>{let s=part==="re"?(j%4===0?1:j%4===2?-1:0):(j%4===1?1:j%4===3?-1:0);return mul(Q(s),choose(n,j));});}
function radial(n){let r=zero(2*n);for(let j=0;j<=n;j++)r[2*j]=choose(n,j);return r;}
function degree(terms,N){let r=zero(N);for(const t of terms){const [l,part,coef]=t; if(N<l||(N-l)%2)continue;const j=(N-l)/2;const factor=Q((j%2?-1n:1n)*fac(l),4n**BigInt(j)*fac(j)*fac(l+j));r=padd(r,pmul(harmonic(l,part),radial(j)),mul(coef,factor));}return r;}
function test(a,b,C=0,D=0,free={}){let ut=[[2,"im",Q(1)],[3,"re",Q(a)],[3,"im",Q(b)],[4,"re",Q(C)],[4,"im",Q(D)]],vt=[[4,"im",Q(1)]],R={2:[Q(2),Q(0),Q(-2)]},log=[];
for(let N=5;N<=14;N++){let rem=degree(vt,N);for(let j=3;j<=N-2;j++)if(R[N-j])rem=padd(rem,pmul(degree(ut,j),R[N-j]),Q(-1));const re=neg(rem[0]);vt.push([N,"re",re]);rem=padd(rem,harmonic(N,"re"),re);if(N%2){const im=neg(div(rem[N],Q(N%4===1?1:-1)));vt.push([N,"im",im]);rem=padd(rem,harmonic(N,"im"),im);}else{const im=Q(free[N]||0);vt.push([N,"im",im]);rem=padd(rem,harmonic(N,"im"),im);log.push({degree:N,compatibility:show(rem[N])});if(rem[N][0]!==0n)return {a,b,C,D,free,first_obstruction:log[log.length-1],log};}
R[N-2]=rem.slice(1,-1).map(x=>div(x,Q(2)));
}
return {a,b,C,D,free,log,v_harmonics:vt.map(([n,p,c])=>[n,p,show(c)])};}
return [test(1,1,1),test(1,1,-1),test(0,0,1),test(1,1,0,1),test(1,1,2),test(1,1,3),test(1,1,0,0,{6:2})];

