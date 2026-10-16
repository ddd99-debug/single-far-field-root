// Replace N0_PLACEHOLDER by an even integer n>=4 before execution.
// Exact multivariate rational formal-jet computation; execute as JS function body.
const vars=["A","B","C","D","E","F","G","H","tau","kap"],nv=vars.length;
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g];};
const qa=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), qm=(a,b)=>Q(a[0]*b[0],a[1]*b[1]), qn=a=>[-a[0],a[1]], qs=a=>a[1]===1n?String(a[0]):a[0]+"/"+a[1];
const key0=Array(nv).fill(0).join(",");
const constant=(a,b=1)=>{let q=Q(a,b);return new Map(q[0]===0n?[]:[[key0,q]]);};
const symbol=name=>{let es=Array(nv).fill(0);es[vars.indexOf(name)]=1;return new Map([[es.join(","),Q(1)]]);};
function add(a,b){let r=new Map(a);for(let [k,v] of b){let q=qa(r.get(k)||Q(0),v);if(q[0]===0n)r.delete(k);else r.set(k,q);}return r;}
function neg(a){return new Map([...a].map(([k,v])=>[k,qn(v)]));}
function mul(a,b){let r=new Map();for(let [ka,va] of a)for(let [kb,vb] of b){let ea=ka.split(",").map(Number),eb=kb.split(",").map(Number),key=ea.map((v,j)=>v+eb[j]).join(","),q=qa(r.get(key)||Q(0),qm(va,vb));if(q[0]===0n)r.delete(key);else r.set(key,q);}return r;}
function pow(a,n){let r=constant(1);for(let j=0;j<n;j++)r=mul(r,a);return r;}
function show(a){return [...a].sort((p,q)=>p[0].localeCompare(q[0])).map(([key,q])=>({coefficient:qs(q),monomial:key.split(",").map(Number).map((n,j)=>n?vars[j]+(n===1?"":"^"+n):"").filter(Boolean).join("*")||"1"}));}
const fac=n=>{let r=1n;for(let j=2;j<=n;j++)r*=BigInt(j);return r;},choose=(n,j)=>constant(fac(n),fac(j)*fac(n-j));
const zero=n=>Array.from({length:n+1},()=>constant(0)), padd=(p,q,s=constant(1))=>p.map((v,j)=>add(v,mul(q[j]||constant(0),s)));
function pmul(p,q){let r=zero(p.length+q.length-2);for(let i=0;i<p.length;i++)for(let j=0;j<q.length;j++)r[i+j]=add(r[i+j],mul(p[i],q[j]));return r;}
function harmonic(n,part){return Array.from({length:n+1},(_,j)=>{let s=part==="re"?(j%4===0?1:j%4===2?-1:0):(j%4===1?1:j%4===3?-1:0);return mul(constant(s),choose(n,j));});}
function radial(n){let r=zero(2*n);for(let j=0;j<=n;j++)r[2*j]=choose(n,j);return r;}
function degree(terms,N){let r=zero(N);for(const [l,part,coef] of terms){if(N<l||(N-l)%2)continue;let j=(N-l)/2,factor=mul(constant((j%2?-1n:1n)*fac(l),4n**BigInt(j)*fac(j)*fac(l+j)),pow(symbol("kap"),j));r=padd(r,pmul(harmonic(l,part),radial(j)),mul(coef,factor));}return r;}
const n0=N0_PLACEHOLDER;
const ut=[[2,"im",constant(1)],[3,"re",symbol("A")],[3,"im",symbol("B")],[4,"re",symbol("C")],[4,"im",symbol("D")],[5,"re",symbol("E")],[5,"im",symbol("F")],[6,"re",symbol("G")],[6,"im",symbol("H")]], vt=[[n0,"im",constant(1)]],R={},log=[];
R[n0-2]=harmonic(n0,"im").slice(1,-1).map(x=>mul(x,constant(1,2)));
for(let N=n0+1;N<=n0+4;N++){let rem=degree(vt,N);for(let j=3;j<=N-2;j++)if(R[N-j])rem=padd(rem,pmul(degree(ut,j),R[N-j]),constant(-1));const re=neg(rem[0]);vt.push([N,"re",re]);rem=padd(rem,harmonic(N,"re"),re);if(N%2){const im=mul(neg(rem[N]),constant(N%4===1?1:-1));vt.push([N,"im",im]);rem=padd(rem,harmonic(N,"im"),im);}else{const im=N===n0+2?symbol("tau"):constant(0);vt.push([N,"im",im]);rem=padd(rem,harmonic(N,"im"),im);log.push({degree:N,compatibility:show(rem[N])});}R[N-2]=rem.slice(1,-1).map(x=>mul(x,constant(1,2)));}
return {variables:vars,normalization:"u begins Im z^2; v begins Im z^4; kap=k^2; all free harmonic u coefficients through degree six and free Im v6 coefficient retained",compatibilities:log,v_harmonics:vt.map(([n,p,c])=>({degree:n,part:p,coefficient:show(c)})),quotient_degrees:Object.fromEntries(Object.entries(R).map(([n,p])=>[n,p.map(show)]))};

