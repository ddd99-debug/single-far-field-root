"""Exact hostile checks; no numerical residuals or physical counterpair claim."""
import sympy as s

r, k, x, y, z, t = s.symbols('r k x y z t', positive=True, real=True)
f = s.sin(k*r)/(k**2*r**3) - s.cos(k*r)/(k*r**2)
radial = s.trigsimp(s.diff(f,r,2) + 4*s.diff(f,r)/r + k**2*f)
print('l=1 Helmholtz radial residual =', radial)
assert radial == 0

X,Y,Z = s.symbols('X Y Z', real=True)
rr = s.sqrt(X*X+Y*Y+Z*Z)
ff = s.Function('f')(rr)
u,v = X*ff,Y*ff
current = [s.simplify(u*s.diff(v,a)-v*s.diff(u,a)) for a in (X,Y,Z)]
print('J(phi+i psi) =', current)
assert current == [-Y*ff**2,X*ff**2,0]
div = s.simplify(sum(s.diff(current[j],a) for j,a in enumerate((X,Y,Z))))
print('div J =',div)
assert div == 0
rho = s.symbols('rho', positive=True)
phase_grad = s.Matrix([-Y/(X*X+Y*Y),X/(X*X+Y*Y),0])
loop = s.Matrix([rho*s.cos(t),rho*s.sin(t),0])
integrand=s.simplify(phase_grad.subs({X:loop[0],Y:loop[1]}).dot(s.diff(loop,t)))
period=s.integrate(integrand,(t,0,2*s.pi))
print('phase period about vortex axis =',period)
assert period == 2*s.pi

# Optical theorem for an abstract analytic reciprocal unitary scattering kernel.
# The kernel A(theta,d)=i/k is not asserted to arise from a smooth obstacle.
sigma = 4*s.pi/k**2
optical = (4*s.pi/k)*s.im(s.I/k)
print('abstract common-column optical theorem residual =',s.simplify(sigma-optical))
assert s.simplify(sigma-optical)==0
print('All symbolic identities passed. No original-target verdict is inferred.')
