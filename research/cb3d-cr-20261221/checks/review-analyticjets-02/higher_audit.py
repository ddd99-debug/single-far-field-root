from face_audit import prod,Q
from trace_audit import recursion
for m in range(8,50,2):
    def q(j,l):return prod(m,j,l,5)
    for j in range(3):
        for l in range(3):
            assert prod(m,j,l,3)+2*prod(m,j,l,2)==prod(m,0,0,3)+2*prod(m,0,0,2)
    a=(q(0,2)-q(0,0)-4*(q(0,1)-q(0,0)))/12
    b=q(1,1)-q(1,0)-q(0,1)+q(0,0)
    assert a==-Q(m,(m-3)*(m-1)) and b==Q(2*m,3*(m-1))
    assert Q(4*(m-4),6)+6+b/a==Q(16,3)
print('Exact samples L.3-L.5 agree for all even orders 8..48.')
H={3:Q(1,2),4:-Q(1,48),7:Q(119,2880),9:Q(127,69120)}
for k in range(5):
    X=-k*k
    c,_=recursion(0,k,{2:1},10,override=H)
    e,_=recursion(0,k,{6:1},14,override=H)
    assert c[10,0]==(X+X**2)*Q(1,405)
    assert e[10,0]==0
    assert e[14,0]==Q(64,9009)+Q(244,45045)*X-Q(4,1287)*X**2
print('Static trace polynomials J.3 and M.1 agree at five distinct X for degree at most four.')
h=Q(8,3)
A=-2*(h+1+Q(2,3))/(h+1-Q(2,3))+1
B=-(4*h+2)*A-2*(h+3)+Q(2,3)
print('Factors in M.6:',A,B)
assert A==-Q(17,9) and B==Q(358,27)
