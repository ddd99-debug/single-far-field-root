"""Exact arithmetic for a real three-plane-wave imaginary-translation test.

Only standard-library rational/polynomial operations. No numerical scattering,
approximate root identification, model call, or native proof verification.
"""
from fractions import Fraction as F

gamma = F(191, 192)
c = {1: F(6), 2: F(-8), 3: F(3)}

def add(a, b):
    d = dict(a)
    for n, v in b.items():
        d[n] = d.get(n, F(0)) + v
    return {n: v for n, v in d.items() if v}

def mul(a, b):
    d = {}
    for n, v in a.items():
        for m, w in b.items():
            d[n+m] = d.get(n+m, F(0)) + v*w
    return {n: v for n, v in d.items() if v}

def generator(a):
    # d/d(beta t), where y=exp(-beta t)
    return {n: -n*v for n, v in a.items() if n*v}

def value(a, y):
    return sum(v*y**n for n, v in a.items())

h = {}
energy = {}
for i, ci in c.items():
    for j, cj in c.items():
        gram = F(1) if i == j else gamma
        h[i+j] = h.get(i+j, F(0)) + ci*cj*gram
        energy[i+j] = energy.get(i+j, F(0)) + i*j*ci*cj*gram

q = {3:F(216), 2:F(-739), 1:F(858), 0:F(-288)}
hp = generator(h)
hpp = generator(hp)
expected_hp = mul({2:F(1,4),3:F(-1,4)}, q)
boundary_difference = add(hpp, {n:-4*v for n,v in energy.items()})
expected_boundary = mul({3:-48*gamma}, mul({0:F(1),1:F(-1)}, {0:F(2),1:F(-1)}))

checks = {
    "ball C(1/5) lower > gamma": F(249,250)>gamma,
    "ball C(1/4) upper < gamma": 1-F(1,160)+F(1,71680)<gamma,
    "H polynomial": h=={2:F(36),3:F(-191,2),4:F(1597,16),5:F(-191,4),6:F(9)},
    "H(0)/V = 25/16": value(h,F(1))==F(25,16),
    "H'(0) = 0": value(hp,F(1))==0,
    "energy/(beta^2 V) = 47/16": value(energy,F(1))==F(47,16),
    "H''(0)/(beta^2 V) = 47/4": value(hpp,F(1))==F(47,4),
    "H''(0) = 4 energy": value(hpp,F(1))==4*value(energy,F(1)),
    "exact H' factorization": hp==expected_hp,
    "exact boundary-term polynomial": boundary_difference==expected_boundary,
    "Q(1/2) = -67/4": value(q,F(1,2))==F(-67,4),
    "Q(3/5) = 927/125": value(q,F(3,5))==F(927,125),
    "Q(1) = 47": value(q,F(1))==47,
    "Q' discriminant = -39452": 1478**2-4*648*858 == -39452,
    "moment sum c = 1": sum(c.values())==1,
    "moment sum j*c = -1": sum(j*cj for j,cj in c.items())==-1,
    "moment sum j^2*c = 1": sum(j*j*cj for j,cj in c.items())==1,
    "diagonal first moment = 191": sum(j*cj*cj for j,cj in c.items())==191,
    "diagonal second moment = 373": sum(j*j*cj*cj for j,cj in c.items())==373,
    "equilateral direction transverse norm": F(1,12)+F(1,4)==F(1,3),
    "equilateral direction pair distance": F(3,4)+F(1,4)==1,
    "cleared v norm numerator equals denominator": add({0:F(3),1:F(-1)},{1:F(3)})=={0:F(3),1:F(2)},
    "three scaled directional projections": [F(-1)+2,F(1,2)-F(1,2)+2,F(1,2)+F(1,2)+2]==[1,2,3],
}
for name, ok in checks.items():
    print(f"{name}: {ok}")
assert all(checks.values())
print(f"All {len(checks)} exact arithmetic/polynomial checks succeeded.")
print("The ball does not have whole zero boundary; no strict-case proof or counterexample claimed.")

