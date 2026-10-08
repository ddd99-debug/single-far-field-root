// Specified tiny exact question: actual J037 low-output Newton forcing in the
// TWO-wall P0,P1 subspace, as a->infinity with gap delta=pi fixed.
// Integer complex bivariate formal series, no floating scattering or scans.
const fs = await import('node:fs/promises');
const output = 'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T037/authors/C/TWO_WALL_EXACT_RETURN.json';
const MAX=8;
const mon=(p,q,r=1n,i=0n)=>new Map([[`${p},${q}`,[r,i]]]);
const one=mon(0,0), t=mon(1,0), d=mon(0,1), I=mon(0,0,0n,1n);
const add=(...xs)=>{let o=new Map();for(const x of xs)for(const [k,v]of x){const w=o.get(k)||[0n,0n];o.set(k,[w[0]+v[0],w[1]+v[1]]);}return new Map([...o].filter(([k,v])=>v[0]||v[1]));};
const scale=(x,c)=>new Map([...x].map(([k,v])=>[k,[c*v[0],c*v[1]]]));
const mul=(x,y)=>{let o=new Map();for(const[k,v]of x)for(const[l,w]of y){const [p,q]=k.split(',').map(Number),[r,s]=l.split(',').map(Number);if(p+r>MAX)continue;const key=`${p+r},${q+s}`,old=o.get(key)||[0n,0n];o.set(key,[old[0]+v[0]*w[0]-v[1]*w[1],old[1]+v[0]*w[1]+v[1]*w[0]]);}return add(o);};
const pow=(x,n)=>{let o=one;for(let j=0;j<n;j++)o=mul(o,x);return o;};
const inv=(x)=>{const u=add(one,scale(x,-1n));if(u.has('0,0'))throw Error('nonunit series');let o=one,v=one;for(let j=1;j<=MAX;j++){v=mul(v,u);o=add(o,v);}return o;};
const tb=mul(t,inv(add(one,mul(d,t))));
const Af=y=>scale(pow(inv(add(one,mul(I,y))),2),3n);
const BFnum=scale(mul(add(one,pow(t,2)),add(one,mul(I,t),scale(pow(t,2),-1n))),-3n);
const BFden=mul(add(one,mul(I,t)),add(one,scale(mul(I,t),3n),scale(pow(t,2),-3n)));
const BFquot=mul(BFnum,inv(BFden));
// BFquot/t=-3/t+9i+reg(t); retain enough regular terms.
const reg=new Map([...BFquot].filter(([k])=>Number(k.split(',')[0])>=2).map(([k,v])=>{const[p,q]=k.split(',').map(Number);return[`${p-1},${q}`,v];}));
const compose=(f,y)=>{let o=new Map();for(const[k,v]of f){const[p,q]=k.split(',').map(Number);o=add(o,mul(mon(0,q,...v),pow(y,p)));}return o;};
const C=add(Af(t),scale(Af(tb),-1n));
const D=add(scale(d,3n),reg,scale(compose(reg,tb),-1n),scale(mul(d,Af(tb)),-1n));
const R=scale(mul(mul(d,mul(t,tb)),mul(inv(add(one,mul(I,t))),inv(add(one,mul(I,tb))))),-3n);
const part=(f,j)=>new Map([...f].map(([k,v])=>[k,[v[j],0n]]));
const cross=(f,g)=>add(mul(part(f,0),part(g,1)),scale(mul(part(f,1),part(g,0)),-1n));
const det=cross(C,D), numerator_u=cross(R,D), numerator_s=cross(C,R);
const serial=f=>[...f].filter(([k,v])=>v[0]||v[1]).map(([k,v])=>({t:Number(k.split(',')[0]),delta:Number(k.split(',')[1]),re:String(v[0]),im:String(v[1])})).sort((a,b)=>a.t-b.t||a.delta-b.delta);
const leading=f=>{const s=serial(f);return s.filter(v=>v.t===s[0].t);};
const result={question:'Actual low-output two-wall P0,P1 Newton forcing, normalized kF/(4pi), t=1/a, delta=pi',arithmetic:'Exact BigInt formal series; MAX=8; leading terms only are used',C:serial(C).filter(v=>v.t<=4),D:serial(D).filter(v=>v.t<=4),R:serial(R).filter(v=>v.t<=4),det_leading:leading(det),u_numerator_leading:leading(numerator_u),s_numerator_leading:leading(numerator_s),conclusion:'u_a=-a/3+O(1), s=-1/3+O(1/a); v_a=(a+1/a)s, v_b=(b+1/b)s, u_b=u_a+delta*s. Not a feasible nonlinear correction; no arbitrary-direction lower bound.'};
if(JSON.stringify(result.det_leading)!==JSON.stringify([{t:4,delta:2,re:'54',im:'0'}]))throw Error('unexpected determinant');
if(JSON.stringify(result.u_numerator_leading)!==JSON.stringify([{t:3,delta:2,re:'-18',im:'0'}]))throw Error('unexpected u numerator');
if(JSON.stringify(result.s_numerator_leading)!==JSON.stringify([{t:4,delta:2,re:'-18',im:'0'}]))throw Error('unexpected s numerator');
await fs.writeFile(output,JSON.stringify(result,null,2));
console.log(JSON.stringify(result));
