"""Independent Cartesian check of low-order mode equations. No w, bar w inversion."""
import sympy as sy
V=sy.symbols('V0:4')
V0,V1,V2,V3=V
a,c,F=sy.symbols('a c F')
for j in [2,6,10,14]:
    for delta in [0,1]:
        y={}
        p={}
        get=lambda i,b:y.get((i,b),0)
        for k in range(6):
            r=j+k
            tr=0
            if k==3: tr=-delta*j*a
            if k==5: tr=-delta*j*(c+a*p[2])
            y[r,0]=tr
            free=sy.Symbol('unknown')
            top=1 if k==0 else (F if k==4 else free)
            y[r-1,1]=j*top
            for b in range(r-1):
                i=r-b-2
                val=(i+2)*(i+1)*get(i+2,b)
                for l in range(4):
                    val+=V[l]*(get(i-l,b)+get(i,b-l))
                y[i,b+2]=sy.expand(-val/sy.Integer((b+2)*(b+1)))
            if top==free:
                identity=get(0,r)-tr if r%2 else get(1,r-1)-j*free
                top=sy.solve(identity,free)[0]
            p[k]=top
            for b in range(r+1):
                y[r-b,b]=sy.sympify(y[r-b,b]).subs(free,top)
            for b in range(r+1):
                assert sy.expand(get(r-b,b)-get(b,r-b))==0
        expected={1:0,2:-V0/(2*(j+1)),3:-V1/(4*(j+1))-delta*a*(j+3),
            5:(V0*V1-(j+2)*V3)/(8*(j+1)*(j+3))+delta*(V0*a*(j-3)/(2*(j+1))+c*(j+5))}
        for k,tgt in expected.items(): assert sy.expand(p[k]-tgt)==0
        print("Cartesian CP7 and all swap identities passed",j,delta)
