"""Exploratory finite truncation, not a root/existence certificate.

Linearized common-field problem at j1(r)*(theta_x+i theta_y),
with both radii consecutive positive j1 zeros and incident derivative exp(i z).
Retains the exact angular multiplication structure, truncates its infinite tail.
"""
from pathlib import Path
import json, math
import numpy as np

out = Path(__file__).resolve().parent

def jl(l, z):
    lead = 1.0
    for n in range(1, l + 1):
        lead *= z / (2*n + 1)
    term = 1.0
    total = 1.0
    for m in range(1, 300):
        term *= -z*z / (2*m*(2*l+2*m+1))
        total += term
        if abs(term) < 2e-17 * max(1.0, abs(total)):
            break
    return lead * total

def bisect_j1(left, right):
    for _ in range(65):
        mid = (left+right)/2
        if jl(1,left)*jl(1,mid) <= 0:
            right = mid
        else:
            left = mid
    return (left+right)/2

a = bisect_j1(math.pi, 1.5*math.pi)
b = bisect_j1(2*math.pi, 2.5*math.pi)

def hankels(z, n):
    y = [-math.cos(z)/z, -math.cos(z)/z**2-math.sin(z)/z]
    for l in range(1,n):
        y.append((2*l+1)/z*y[-1]-y[-2])
    return np.array([complex(jl(l,z),y[l]) for l in range(n+1)])

def solve(n):
    ha,hb = hankels(a,n),hankels(b,n)
    tau = hb/ha
    delta = tau-np.conj(tau)
    da = np.array([(2*l+1)*(-1j)**l*jl(l,a) for l in range(n+1)])
    db = np.array([(2*l+1)*(-1j)**l*jl(l,b) for l in range(n+1)])
    rhs = db-np.conj(tau)*da
    R = rhs/(2*(2*np.arange(n+1)+1))
    d = np.array([l*(l-1)/(2*(2*l+1)) for l in range(n+1)])
    S = np.zeros(n+3,dtype=complex)
    conds=[]
    singular_values=[]
    for start in (2,3):
        indices=list(range(start,n+1,2))
        H=np.zeros((len(indices),len(indices)),dtype=complex)
        q=np.zeros(len(indices),dtype=complex)
        for row,j in enumerate(indices):
            diag=tau[j]-np.conj(tau[j-2])+d[j]*delta[j]+d[j-2]*delta[j-2]
            scale=tau[j]-np.conj(tau[j-2])
            H[row,row]=diag/scale
            if row:
                H[row,row-1]=-d[j-2]*delta[j-2]/scale
            if row+1<len(indices):
                H[row,row+1]=-(1+d[j])*delta[j]/scale
            q[row]=(R[j-2]-R[j])/scale
        sv=np.linalg.svd(H,compute_uv=False)
        conds.append(float(sv[0]/sv[-1]))
        singular_values.append(float(sv[-1]))
        sol=np.linalg.solve(H,q)
        S[indices]=sol
    Y=np.zeros(n+1,dtype=complex)
    for j in range(2,n+1):
        Y[j]=S[j]-S[j+2]
    B=np.zeros((n+1,n+1))
    for l in range(2,n+1):
        B[l,l]=-l*(l-1)
        for j in range(l-2,-1,-2):
            B[j,l]=2*(2*j+1)
    residual=B@(tau*Y)-np.conj(tau)*(B@Y)-rhs
    X=np.conj(B@Y-da)
    # W0(a)=conj(BY), W2(a)=BY. Real normal shape uses their factor sin^2.
    p_second=np.polynomial.legendre.legder(Y,m=2)
    sample=np.linspace(-1,1,401)
    angular=np.polynomial.legendre.legval(sample,p_second)
    derivative_a=jl(0,a)-2*jl(1,a)/a
    derivative_b=jl(0,b)-2*jl(1,b)/b
    return {
        "cutoff":n,"condition_numbers_by_parity":conds,
        "min_singular_values_by_parity":singular_values,
        "max_full_boundary_equation_residual":float(np.max(np.abs(residual))),
        "residual_l0":complex(residual[0]),"residual_l1":complex(residual[1]),
        "max_Y":float(np.max(np.abs(Y))),
        "sample_max_inner_shape_amplitude":float(2*np.max(np.abs(angular))/abs(derivative_a)),
        "Y_first_8":Y[:8].tolist(),"tail_Y":Y[-4:].tolist(),
        "outgoing_coeffs_first_8_m0":(X/ha)[:8].tolist(),
        "base_radial_derivatives":[derivative_a,derivative_b],
    }

def default(value):
    if isinstance(value,complex):
        return [value.real,value.imag]
    raise TypeError(type(value).__name__)

results={
    "status":"EXPLORATORY_TRUNCATIONS_ONLY",
    "python_numpy_version":np.__version__,
    "k":1.0,"a":a,"b":b,"j1_at_radii":[jl(1,a),jl(1,b)],
    "base":"j1(r)*(theta_x+i theta_y)",
    "incident_derivative":"exp(i z); subtracting the base does not change its zero boundary traces",
    "rows":[solve(n) for n in (12,20,32,48,64,96)],
    "not_certified":"No interval tail, infinite-operator inverse, exact first-order solvability or nonlinear family is claimed.",
}
(out/"complex_dipole_probe.json").write_text(json.dumps(results,default=default,indent=2)+"\n",encoding="utf-8")
print(json.dumps(results,default=default,indent=2))
