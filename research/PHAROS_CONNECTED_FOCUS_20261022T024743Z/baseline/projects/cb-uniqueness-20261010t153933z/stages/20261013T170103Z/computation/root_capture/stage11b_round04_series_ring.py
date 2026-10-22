"""Bounded finite-field Laurent arithmetic for an exact Q3 coefficient audit.

Only imported by a script executed with pharos compute DEFAULT. Finite-field
nonzero coefficients disprove rational identities at nonsingular rational
data; zero coefficients do not prove universal cancellation.
"""
MOD = 1000003
ELOW = -16
EHIGH = 16

class Series:
    __slots__ = ('v',)
    def __init__(self, value=0, denominator=1):
        if isinstance(value, Series): self.v = value.v.copy()
        elif isinstance(value, dict):
            self.v = {e:c % MOD for e,c in value.items()
                      if ELOW <= e <= EHIGH and c % MOD}
        else:
            c = int(value) % MOD
            self.v = {0:c} if c else {}
        if denominator != 1:
            self.v = (self * Series(denominator).inverse()).v
    def __bool__(self): return bool(self.v)
    def __eq__(self, other): return self.v == Series(other).v
    def __neg__(self): return Series({e:-c for e,c in self.v.items()})
    def __add__(self, other):
        other = Series(other)
        out = self.v.copy()
        for e,c in other.v.items(): out[e] = (out.get(e,0)+c) % MOD
        return Series(out)
    __radd__ = __add__
    def __sub__(self, other): return self + (-Series(other))
    def __rsub__(self, other): return Series(other) + (-self)
    def __mul__(self, other):
        other = Series(other)
        if not self.v or not other.v: return Series()
        out = {}
        for e,c in self.v.items():
            for f,d in other.v.items():
                if ELOW <= e+f <= EHIGH:
                    out[e+f] = (out.get(e+f,0)+c*d) % MOD
        return Series(out)
    __rmul__ = __mul__
    def inverse(self):
        if not self: raise ZeroDivisionError('zero Laurent series')
        lo = min(self.v)
        lead = pow(self.v[lo],-1,MOD)
        out = {0:lead}
        steps = EHIGH + lo
        for r in range(1, steps+1):
            out[r] = -lead * sum(c*out.get(r-(e-lo),0)
                                for e,c in self.v.items()
                                if 0 < e-lo <= r) % MOD
        return Series({r-lo:c for r,c in out.items()})
    def __truediv__(self, other): return self * Series(other).inverse()
    def __rtruediv__(self, other): return Series(other) * self.inverse()
    def __pow__(self, exponent):
        if exponent < 0: return self.inverse() ** (-exponent)
        ans = Series(1)
        for _ in range(exponent): ans = ans*self
        return ans
    def __str__(self): return str(dict(sorted(self.v.items())))
    def coefficient(self, exponent): return self.v.get(exponent,0)
    def visible(self, maximum=0):
        return {e:c for e,c in sorted(self.v.items()) if e <= maximum}

F = Series
