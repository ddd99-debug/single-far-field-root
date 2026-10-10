// Tiny exact integer noncommutative identity check: compare SIX TIMES u3.
// g,S,L are ordered operators, x=1/a, I^2=-1; Q is implicit at the right.
(function(){
  function term(word="",x=0,i=0,c=1){
    i=((i%4)+4)%4;if(i>=2){c=-c;i-=2}
    return new Map([[word+"|"+x+"|"+i,c]]);
  }
  function add(...ps){const o=new Map();for(const p of ps)for(const[k,v]of p)o.set(k,(o.get(k)||0)+v);for(const[k,v]of o)if(!v)o.delete(k);return o}
  function scale(p,c){return new Map([...p].map(([k,v])=>[k,v*c]).filter(([,v])=>v))}
  function mul(...ps){let o=term();for(const p of ps){let n=new Map();for(const[k,v]of o)for(const[h,u]of p){let[w,x,i]=k.split("|"),[z,y,j]=h.split("|");let ij=+i+(+j),ky=w+z+"|"+(+x+(+y))+"|"+(ij%2);n.set(ky,(n.get(ky)||0)+(ij>=2?-1:1)*v*u)}o=n}return add(o)}
  const g=term("g"),S=term("S"),L=term("L"),x=term("",1),I=term("",0,1),one=term();
  const T=add(I,scale(x,-1),S),D2=add(scale(mul(x,T),-2),scale(one,-1),mul(x,x,L));
  const U3=add(scale(one,-1),scale(mul(x,x),6),mul(x,x,L));
  const f1=scale(g,-1),f2=add(mul(g,T,g),mul(x,g,g));
  const sixf3=add(scale(mul(g,T,f2),-6),scale(mul(g,g,D2,f1),-3),scale(mul(g,g,g,U3),-1));
  const expected=add(scale(mul(g,g,g),4),scale(mul(I,g,g,S,g),-6),scale(mul(I,g,S,g,g),-6),scale(mul(g,S,g,S,g),-6),scale(mul(x,x,g,g,L,g),3),scale(mul(x,x,g,g,g,L),-1));
  const diff=add(sixf3,scale(expected,-1));
  const r={question:"Exact complete-source cubic trace; SIX TIMES both sides, noncommuting operators retained",difference:[...diff],identity_holds:diff.size===0,six_times_cubic_trace:[...sixf3].sort(),R4:8*48**4,tail_scaled_bound_factor_over_pi:"3/8",quartic_scaled_bound_factor_over_pi:"15/28",sum_tail_quartic_factor_over_pi:"51/56",cubic_rational_bound_numerator:64*40000,cubic_rational_bound_denominator:497664*3*2**28,cubic_rational_bound_lt_1e_minus_8:BigInt(64*40000)*100000000n<BigInt(497664)*3n*(2n**28n),scope:"Exact algebra only; analytical bounds in C002"};
  if(!r.identity_holds||!r.cubic_rational_bound_lt_1e_minus_8)throw Error("Exact check failed");
  return r;
})()

