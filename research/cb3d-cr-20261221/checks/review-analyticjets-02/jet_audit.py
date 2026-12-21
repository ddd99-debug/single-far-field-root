"""Check direct high graph labels in the provisional trace and the scaled center coefficient."""
from trace_audit import recursion, F
for n in [10,14,18,22,26,30]:
    for B,a,r in [(0,0,1),(1,2,-3),(F(3,5),-2,6)]:
        m=n-4
        Y=F(1,4)-a*a
        Z=F(1,4)-(a+r)**2
        expected={
          n-4: -F(2*n-16,24)+4*(Y/3-Z/(n-1)),
          n-3: 4*((B+Z)/(2*(n-1))-(B+Y)/6),
          n-2: 0,
          n-1: 4,
        }
        for jet,want in expected.items():
            o,_=recursion(B,a,{2:1,6:7},n,r,jet)
            assert o[n,1]==want,(jet,n,a,r,B,o[n,1],want)
            assert all(o[k,1]==0 for k in range(2,n,4))
        o,_=recursion(B,a,{m:1},n)
        beta=F(m*(m-2)*(m+6),120*(m+1)*(m+3))*B
        assert o[n,0]==2**(n//2)*(-1)**((m-2)//4)*beta
    print('Order',n,'direct labels, lower resonance independence and beta agree.')
