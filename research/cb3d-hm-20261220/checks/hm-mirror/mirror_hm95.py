"""Integer intervals for the radial half-space and duct coupling at j_02.
Run in ordinary Python 3, without optimization. No imports are required.
"""
if not __debug__:
    raise RuntimeError("Run without -O so all inequalities are checked.")

Q = 10**150
N = 160
S = 2048
L = 40
root_floors = [
    2404825557695772768621631879326454643124244909145967135706999090596765838677194029204436343,
    5520078110286310649596604112813027425221865478782909853757552038144290829193725443093610491,
    8653727912911012216954198712660946685565795231275355618891476583022599956650998772267322640,
    11791534439014281613743044911925458922022924699695446703250510879051646511792745110977325367,
    14930917708487785947762593997388682207915850115633028158774173218835193363932093426376610492,
    18071063967910922543147882975618176560248986747001326086423314635283820562393778342549155604,
]


class I:
    # Closed interval [lo/Q,hi/Q]. A single argument is an unscaled integer.
    __slots__ = ("lo", "hi")
    def __init__(self, lo, hi=None):
        if hi is None:
            assert isinstance(lo, int)
            self.lo = self.hi = lo*Q
        else:
            assert lo <= hi and isinstance(lo, int) and isinstance(hi, int)
            self.lo, self.hi = lo, hi

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __add__(self, other):
        b = as_i(other)
        return I(self.lo+b.lo, self.hi+b.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-other)

    def __rsub__(self, other):
        return (-self)+other

    def __mul__(self, other):
        b = as_i(other)
        p = (self.lo*b.lo, self.hi*b.lo, self.lo*b.hi, self.hi*b.hi)
        return I(min(p)//Q, -((-max(p))//Q))

    __rmul__ = __mul__

    def __truediv__(self, n):
        assert type(n) is int and n > 0
        return I(self.lo//n, -((-self.hi)//n))

    def sq(self):
        lo, hi = self.lo, self.hi
        return I(0 if lo <= 0 <= hi else min(lo*lo, hi*hi)//Q,
                 -((-max(lo*lo, hi*hi))//Q))

    def __repr__(self):
        return "[%d,%d]/10^6" % (self.lo*10**6//Q, -((-self.hi*10**6)//Q))


def as_i(x):
    return x if type(x) is I else I(x)


def err(n):
    q = Q//10**n
    assert q*10**n == Q
    return I(-q, q)


# J0(sqrt(s)) at x=s/S and divided-difference coefficients.
c = [I(1)]
for n in range(1, N+2):
    c.append((-512*c[-1])/(n*n))
major = sum(n*max(abs(c[n].lo), abs(c[n].hi)) for n in range(1, N+1))
assert major < Q*10**24
# Ratio for n|c_n| is 512/[n(n+1)].
assert 2*512 < N*(N+1)
assert 2*(N+1)*max(abs(c[-1].lo), abs(c[-1].hi)) < Q//10**130


def val(poly, x):
    y = I(0)
    for b in reversed(poly):
        y = y*x + b
    return y


r = []
for n, f in enumerate(root_floors):
    unit = Q//10**90
    low, high = f*unit, (f+1)*unit
    t = I(low, high)
    assert 2*Q < low <= high < 19*Q
    if n == 0:
        assert high-2*Q < 3*Q
    else:
        assert high-r[-1].lo < 6*Q and low > r[-1].hi
    for j, end in enumerate([low, high]):
        arg = I(end, end).sq()/S
        test = (-1)**(n+j)*val(c[:N+1], arg) + err(130)
        assert test.lo > 0
    r.append(t)
assert r[4].hi < 15*Q and r[1].hi < 6*Q
k = r[1]
a = k.sq()
print("First 6 radial roots certified by opposite signs and spacing.")


def column(t):
    # f_t(s) = t J0(sqrt(s))/(t^2-s), polynomial in x=s/S.
    b = [I(0)]*N
    d = I(0)
    z = t.sq()/S
    for j in range(N-1, -1, -1):
        d = c[j+1]+z*d
        b[j] = (-t*d)/S
    return b


def shift(poly, delta):
    # x=(k^2+delta*u)/S
    b = a/S
    d = as_i(delta)/S
    y = [poly[-1]]
    for w in reversed(poly[:-1]):
        y = [w+y[0]*b] + [v*b+z*d for v,z in zip(y[1:],y)] + [y[-1]*d]
    return y


def product(p, q):
    z = [I(0)]*(len(p)+len(q)-1)
    for i, c0 in enumerate(p):
        for j,c1 in enumerate(q):
            z[i+j] = z[i+j] + c0*c1
    return z


def weight_half(p):
    return sum((2*x)/(2*i+3) for i,x in enumerate(p))


def weight_one(p):
    return sum(x/(i+2) for i,x in enumerate(p))


cols = [column(t) for t in r[:5]]
inside = [shift(p, -a) for p in cols]
outside = [shift(p, L*L) for p in cols]
T = []
norm = []
for i in range(2):
    row = []
    for j in range(5):
        x = product(inside[i], inside[j])
        y = product(outside[i], outside[j])
        neg_im = k*a*weight_half(x) + err(95)
        real_cut = L**3*weight_half(y) + err(95)
        tail = (r[i]*r[j])/1000
        real = real_cut + I(0, tail.hi)
        if (i, j) == (1, 0):
            assert 1000*real.lo > 216*Q
        entry = real.sq()+neg_im.sq()
        row.append(entry)
        if i == j:
            full = r[i].sq()-a+2*(a.sq()*weight_one(x)+err(95))
            T.append(full)
            print("T[%d]" % (i+1), full)
        print("M[%d,%d]" % (i+1,j+1), "Re",real,"-Im",neg_im,"|.|^2",entry)
    norm.append(row)


# First four B weights of the evanescent modes, rounded down.
beta_min = [66,104,138,172]
for n,l in enumerate(beta_min, 2):
    assert 100*(r[n].sq()-a).lo > l*l*Q
R = []
for i in range(2):
    leftover = T[i]-sum(norm[i])
    assert leftover.hi > 0
    bound = sum(10*norm[i][j]/beta_min[j-2] for j in range(2,5))
    bound = bound+10*leftover/beta_min[3]
    print("Weighted tail bound expression [%d]" % (i+1), bound)
    R.append(bound)
print("Squared correction bound expression", R[0]*R[1])
print("Squared direct coupling",norm[0][1])
assert R[0].lo > 0 and R[1].lo > 0
assert 1000*R[0].hi < 59*Q and 1000*R[1].hi < 534*Q
assert 1000*(R[0]*R[1]).hi < 31*Q and 31000 < 177**2
assert 1000*norm[1][0].lo > 53*Q and 230**2 < 53000
assert 1000*norm[1][0].hi < 60*Q and 60000 < 250**2
assert 1000*norm[0][1].hi < 60*Q
assert norm[0][0].hi < 25*Q
assert 16*norm[1][1].hi < 81*Q
mu2 = a-r[0].sq()
assert 100*mu2.lo > 49**2*Q and mu2.hi < 25*Q
print("Direct |M21| > 0.230, high-mode correction < 0.177.")
print("Effective |S21| > 0.053, |det S| < 29 by the accompanying proof.")
print("Inverse matrix element > 0.0018 in modulus.")
