// Exact rational arithmetic. Built-in Node only. No numerical root inference.
const fs=require('fs'), path=require('path'), crypto=require('crypto');
const root=path.resolve(__dirname,'../../..');
const dst=path.join(root,'results/c154/logs');
fs.mkdirSync(dst,{recursive:true});
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;}
class Q{
  constructor(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error('zero denominator');
    if(b<0n){a=-a;b=-b;}const g=gcd(a,b);this.a=a/g;this.b=b/g;}
  add(x){x=asQ(x);return new Q(this.a*x.b+x.a*this.b,this.b*x.b);}
  neg(){return new Q(-this.a,this.b);}
  sub(x){return this.add(asQ(x).neg());}
  mul(x){x=asQ(x);return new Q(this.a*x.a,this.b*x.b);}
  div(x){x=asQ(x);return new Q(this.a*x.b,this.b*x.a);}
  pow(n){let r=new Q(1n);while(n--)r=r.mul(this);return r;}
  toString(){return this.b===1n?`${this.a}`:`${this.a}/${this.b}`;}
}
function asQ(x){return x instanceof Q?x:new Q(x);}
// Polynomials in two variables, sparse exponent map.
function poly(terms){return new Map(terms.map(([i,j,c])=>[`${i},${j}`,asQ(c)]));}
function add(A,B){const C=new Map(A);for(const [k,v]of B)C.set(k,(C.get(k)||asQ(0)).add(v));
  return new Map([...C].filter(([k,v])=>v.a!==0n));}
function scale(A,q){return new Map([...A].map(([k,v])=>[k,v.mul(q)]).filter(([k,v])=>v.a));}
function mul(A,B){let C=new Map();for(const [ka,a]of A)for(const[kb,b]of B){
  const ia=ka.split(',').map(Number),ib=kb.split(',').map(Number),key=`${ia[0]+ib[0]},${ia[1]+ib[1]}`;
  C.set(key,(C.get(key)||asQ(0)).add(a.mul(b)));}return new Map([...C].filter(([k,v])=>v.a));}
function pow(A,n){let B=poly([[0,0,1]]);while(n--)B=mul(B,A);return B;}
function sum(...args){return args.reduce(add,new Map());}
const log=[];
function assert(name,b,details){if(!b)throw Error(name);log.push({name,pass:true,details});}
function same(name,A,B){assert(name,add(A,scale(B,-1)).size===0);}
const U=poly([[1,0,1]]),V=poly([[0,1,1]]),one=poly([[0,0,1]]);
const X=scale(add(U,V),new Q(1n,2n)),Y=scale(add(U,scale(V,-1)),new Q(1n,2n));
const original=sum(scale(pow(X,4),2),scale(mul(pow(X,2),pow(Y,2)),-12),
  scale(pow(Y,4),2),scale(pow(X,2),2),scale(pow(Y,2),-2),scale(one,-1));
const uv=sum(scale(pow(U,4),new Q(-1n,2n)),scale(mul(pow(U,2),pow(V,2)),3),
  scale(pow(V,4),new Q(-1n,2n)),scale(mul(U,V),2),scale(one,-1));
same('conjugate-coordinate quartic in u=x+y,v=x-y',original,uv);
// Substitute c=9/20, x=b+c into the original quartic.
const c=new Q(9n,20n),b=U,x=add(b,scale(one,c));
const wall=sum(scale(pow(x,4),2),scale(mul(pow(x,2),pow(b,2)),-12),
  scale(pow(b,4),2),scale(pow(x,2),2),scale(pow(b,2),-2),scale(one,-1));
const f=poly([[4,0,8],[3,0,new Q(36n,5n)],[1,0,new Q(-2529n,1000n)],
  [0,0,new Q(41039n,80000n)]]);
same('negative quartic test at x=b+9/20',scale(wall,-1),f);
const r=new Q(23n,80n);
const alpha=new Q(36n,5n).add(r.mul(16));
const beta=r.mul(new Q(72n,5n)).add(r.pow(2).mul(24));
const eps=r.pow(2).mul(new Q(108n,5n)).add(r.pow(3).mul(32)).sub(new Q(2529n,1000n));
const delta=new Q(41039n,80000n).sub(beta.mul(r.pow(2)));
const sos=sum(mul(pow(add(b,scale(one,r.neg())),2),
  poly([[2,0,8],[1,0,alpha],[0,0,beta]])),scale(b,eps),scale(one,delta));
same('exact positive decomposition on b>=0',f,sos);
assert('all positive decomposition coefficients',alpha.a>0n&&beta.a>0n&&eps.a>0n&&delta.a>0n,
  {r:r.toString(),alpha:alpha.toString(),beta:beta.toString(),epsilon:eps.toString(),delta:delta.toString()});
function G(s){return s.pow(3).mul(2).sub(s.pow(2).mul(15)).add(s.mul(24)).add(1);}
for(const s of [new Q(3n),new Q(4n),new Q(5n),new Q(129n,25n)]){
  const val=G(s);assert(`G(${s}) sign`,s.a*25n===129n*s.b?val.a>0n:val.a<0n,val.toString());
}
// Stationary elimination: (3w²-1)+3w D-2D² = -G(w²), D=w³-3w.
const W=U,D=sum(pow(W,3),scale(W,-3));
same('stationary elimination sextic',
  sum(scale(pow(W,2),3),scale(one,-1),scale(mul(W,D),3),scale(pow(D,2),-2)),
  poly([[6,0,-2],[4,0,15],[2,0,-24],[0,0,-1]]));
// Hash every restored source against its immutable map; no proof claim follows.
const sourceMap=JSON.parse(fs.readFileSync(path.join(root,'data/c154.refs/FIXED_SOURCE_MAP.json'),'utf8'));
const checks=sourceMap.map(item=>{
  const file=path.resolve(root,item.local);
  if(!file.startsWith(root+path.sep))throw Error('outside workspace');
  const data=fs.readFileSync(file);
  const sha256=crypto.createHash('sha256').update(data).digest('hex');
  const git_blob_sha1=crypto.createHash('sha1').update(Buffer.from(`blob ${data.length}\0`)).update(data).digest('hex');
  const ok=data.length===item.bytes&&sha256===item.sha256&&git_blob_sha1===item.git_blob_sha1;
  if(!ok)throw Error(`source mismatch ${item.id}`);
  return {id:item.id,local:item.local,bytes:data.length,sha256,git_blob_sha1,match:true};
});
const core=['data/c154.md',...['TASK','ASSESSMENT_AND_DECISION','MATHEMATICAL_PROGRAM',
  'HOSTILE_REVIEW','EXECUTION_CONTRACT','SOURCES','READ_SCOPE'].map(x=>`data/c154.refs/fixed_input/${x}.md`),
  'data/c154.refs/ACTUAL_QUARTIC_PATH_001.md'];
const consumed=core.map(local=>{const data=fs.readFileSync(path.join(root,local));
  return{local,bytes:data.length,sha256:crypto.createHash('sha256').update(data).digest('hex')};});
const result={status:'EXACT_IDENTITY_CHECKS_PASSED',proof_status:'AUTHOR_RESEARCH; not independent verification',
  checks:log,source_identities:checks,core_read_bindings:consumed};
fs.writeFileSync(path.join(dst,'exact_checks.json'),JSON.stringify(result,null,2)+'\n');
const raw=JSON.stringify({checks:log,restored_source_matches:checks.length,core_read_bindings:consumed},null,2)+'\n';
fs.writeFileSync(path.join(dst,'exact_checks.stdout.txt'),raw);
console.log(raw);
