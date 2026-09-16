"""Exact integer convolution for Chebyshev midpoint polynomials.
Only the midpoint product is accelerated. All outward radius propagation remains
that of the supplied dyadic Chebyshev ball algebra. No floating point is used.
"""
def conv_nonnegative(a,b,width):
    if not any(a) or not any(b):return [0]*(len(a)+len(b)-1)
    x=int.from_bytes(b''.join(v.to_bytes(width,'little') for v in a),'little')
    y=int.from_bytes(b''.join(v.to_bytes(width,'little') for v in b),'little')
    n=len(a)+len(b)-1
    raw=(x*y).to_bytes(n*width,'little')
    return [int.from_bytes(raw[i*width:(i+1)*width],'little') for i in range(n)]
def conv(a,b):
    if not a or not b:return []
    bits=max(map(abs,a)).bit_length()+max(map(abs,b)).bit_length()+min(len(a),len(b)).bit_length()+2
    width=max(1,(bits+7)//8)
    ap=[max(x,0) for x in a];an=[max(-x,0) for x in a]
    bp=[max(x,0) for x in b];bn=[max(-x,0) for x in b]
    aa=conv_nonnegative(ap,bp,width);bb=conv_nonnegative(an,bn,width)
    cc=conv_nonnegative(ap,bn,width);dd=conv_nonnegative(an,bp,width)
    return [w+x-y-z for w,x,y,z in zip(aa,bb,cc,dd)]
def cheb_twice_product(a,b):
    out=conv(a,b);r=conv(a[::-1],b);mid=len(a)-1
    for n in range(len(out)):
        if mid+n<len(r):out[n]+=r[mid+n]
        if n and mid-n>=0:out[n]+=r[mid-n]
    return out

def install(P,I,S,ceildiv):
    def mul(self,b):
        if not isinstance(b,P):return self.scale(b)
        cs=cheb_twice_product(self.a,b.a)
        out=[x//(2*S) for x in cs]
        er=ceildiv(sum(map(abs,self.a))*b.e+sum(map(abs,b.a))*self.e+self.e*b.e,S)+len(out)
        return P(out,er)
    P.__mul__=mul;P.__rmul__=mul

def self_test():
    import random
    r=random.Random(71023);count=0
    for na in (1,2,5,16,31):
      for nb in (1,3,7,24):
       for bits in (3,31,513):
        a=[r.randrange(-2**bits,2**bits) for _ in range(na)]
        b=[r.randrange(-2**bits,2**bits) for _ in range(nb)]
        want=[0]*(na+nb-1)
        for i,x in enumerate(a):
         for j,y in enumerate(b):want[i+j]+=x*y;want[abs(i-j)]+=x*y
        assert cheb_twice_product(a,b)==want
        count+=1
    return count
if __name__=='__main__':print('EXACT_CONVOLUTION_TESTS',self_test())

def install_weighted(w):
    """Same dyadic midpoint and outward radius as weighted_trace.P.__mul__."""
    P,I,S,ar=w.P,w.I,w.S,w.ar
    def mul(self,b):
        if not isinstance(b,P):return self.scale(b)
        a=self.a;c=b.a;na,nb=len(a),len(c);outlen=na+nb-1
        w.inv2(max(na,nb));ws=[(x.lo+x.hi)//2 for x in w.INV]
        es=[max(m-x.lo,x.hi-m) for x,m in zip(w.INV,ws)]
        aw=[x*ws[j] for j,x in enumerate(a)];cw=[x*ws[j] for j,x in enumerate(c)]
        hi=conv(a,c);ge=conv(a[::-1],cw);lt=conv(aw[::-1],c);mid=na-1;den=2*S*S
        out=[]
        for d,x in enumerate(hi):
            lo=(ge[mid-d] if mid-d>=0 else 0)
            if d and mid+d<len(lt):lo+=lt[mid+d]
            out.append((x*S+lo)//den)
        sa=[0]*(na+1);sb=[0]*(nb+1)
        for j in range(na-1,-1,-1):sa[j]=sa[j+1]+abs(a[j])
        for j in range(nb-1,-1,-1):sb[j]=sb[j+1]+abs(c[j])
        ee=0
        for k in range(min(na,nb)):
            ee+=abs(c[k])*es[k]*sa[k]
            ee+=abs(a[k])*es[k]*sb[k+1]
        er=ar.ceildiv(ee,den)+len(out)+ar.ceildiv(sa[0]*b.e+sb[0]*self.e+self.e*b.e,S)
        return P(out,er)
    P.__mul__=mul;P.__rmul__=mul
