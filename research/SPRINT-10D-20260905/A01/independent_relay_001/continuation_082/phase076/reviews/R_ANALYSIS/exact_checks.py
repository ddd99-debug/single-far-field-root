"""Exact symbolic checks for the reviewer-authored auxiliary tests.

Existing SymPy only; no download, installation, numerical fitting or model calls.
This checks algebra, not the physical realization of either auxiliary model.
"""
import sympy as s

r, k, x, y, z = s.symbols("r k x y z", real=True)
j0 = s.sin(k*r)/(k*r)
j1 = s.sin(k*r)/(k*r)**2 - s.cos(k*r)/(k*r)
radial_ode = s.trigsimp(s.diff(j1,r,2) + 2*s.diff(j1,r)/r + (k*k-2/r**2)*j1)
assert radial_ode == 0
print("degree-one radial Helmholtz ODE residual:", radial_ode)

monopole = s.simplify(s.diff(j0,r) - (s.I*k-1/r)*j0)
monopole_difference = s.simplify(s.expand_complex(monopole - s.exp(-s.I*k*r)/r))
assert monopole_difference == 0
print("fixed-plane degree-zero incoming residual minus exp(-ikr)/r:", monopole_difference)

f = s.sin(2*x)*s.sin(y)*s.sin(z)
cube_pde = s.simplify(sum(s.diff(f,a,2) for a in (x,y,z)) + 6*f)
assert cube_pde == 0
print("half-slit cube eigenfunction PDE residual:", cube_pde)

sheet_pairing = 2*s.integrate(s.sin(y)*s.sin(2*y),(y,0,s.pi/2))*s.integrate(s.sin(z)**2,(z,0,s.pi))
assert s.simplify(sheet_pairing - 2*s.pi/3) == 0
print("separate right-sheet conormal pairing:", sheet_pairing)

X = s.symbols("X", real=True)
t1 = -s.Rational(1,2) - (X-s.I)*s.exp(-2*s.I*X)/(2*(X+s.I))
diff_t1 = s.simplify(t1.subs(X,X+s.pi)-t1)
expected_t1 = -s.I*s.pi*s.exp(-2*s.I*X)/((X+s.I)*(X+s.pi+s.I))
assert s.simplify(diff_t1-expected_t1) == 0
print("A3 degree-one sphere coefficient-difference residual:", s.simplify(diff_t1-expected_t1))
print("All exact symbolic identities passed; no physical counterpair asserted.")
