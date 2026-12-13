from flint import arb, acb, ctx

# Input and all retained intervals use outward-rounded 256-bit ball arithmetic.
ctx.prec = 256
lo = arb("4.4934094579090641753078809272803")
hi = arb("4.4934094579090641753078809272804")
assert lo.sin()-lo*lo.cos() > 0 and hi.sin()-hi*hi.cos() < 0
x = arb("4.49340945790906417530788092728035 +/- 5.1e-32")
j = [x.sin()/x, arb(0)]
y = [-x.cos()/x, -x.cos()/x**2-x.sin()/x]
for l in range(1, 25):
    j.append((2*l+1)*j[-1]/x-j[-2])
    y.append((2*l+1)*y[-1]/x-y[-2])
assert y[25]/y[24] > 10 and 102/(x*abs(y[25])) < arb("3e-14")

def vector(s):
    polynomials = [arb(1), s]
    for l in range(1, 24):
        polynomials.append(((2*l+1)*s*polynomials[-1]-l*polynomials[-2])/(l+1))
    q = -acb(0,1)/x * sum((2*l+1)*acb(0,1)**l*polynomials[l]/acb(j[l],y[l]) for l in range(25))
    tail = arb("0 +/- 1e-12")
    return q.real+tail, q.imag+tail, s

def det(v,w,z):
    return sum(v[i]*(w[(i+1)%3]*z[(i+2)%3]-w[(i+2)%3]*z[(i+1)%3]) for i in range(3))

vertices = [vector(arb(i)/8) for i in (-6,-2,0,7)]
for i,(low,high) in enumerate(((11,12),(13,14),(15,16),(13,14))):
    value = (-1)**i*det(*[v for m,v in enumerate(vertices) if m!=i])
    assert low < value < high
    print(i,value)
