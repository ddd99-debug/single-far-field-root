# Geometric and spectral stress tests

These are attacks on intermediate reductions. None is a pair of physical obstacles with equal far fields, and none refutes original alternative A.

## 1. Connected individual exteriors do not imply a connected common exterior

For x not equal to zero write r = |x| and t = x_3/r, and define

    D_+ = {x != 0: (r-3)^2 + t < 1/2},
    D_- = {x != 0: (r-3)^2 - t < 1/2}.

Both sets lie in the bounded annulus 3-sqrt(3/2) < r < 3+sqrt(3/2), so their definitions do not approach the singular coordinate r=0. Their boundaries are regular smooth level sets. Indeed, when r != 3 the radial derivative 2(r-3) is nonzero. When r = 3 on a boundary, t is respectively 1/2 or -1/2, where the spherical gradient of t is nonzero. Thus the boundaries are C-infinity and locally one-sided.

The exterior of D_+ is connected. From a nonzero point outside its closure, the strict inequality (r-3)^2+t > 1/2 is preserved while moving on a sphere of fixed r so that t increases monotonically to 1. From that north-pole point the entire outward ray, and indeed the entire positive axis, avoids closure(D_+), since (r-3)^2+1 > 1/2. The origin has a neighborhood outside the obstacle and connects to that ray. Hence every exterior point connects to infinity. For D_-, rotate instead toward t=-1 and escape on the negative axis.

The sphere r=3 is wholly contained in D_+ union D_-: at every t in [-1,1], either t<1/2 or t>-1/2. The origin and points sufficiently far away belong to the common exterior, but a path connecting them must cross r=3, which is impossible in that exterior. Therefore the common exterior has a bounded component. In particular it is invalid to infer field equality everywhere in the common exterior from Rellich equality on the unbounded component. A discrepancy defined only as D_other \\ closure(D_j) discards the trapped region and has boundary pieces where Rellich supplies no zero value. The construction in PROOF.md retains these regions inside Omega_j.

## 2. Smooth original boundaries can yield a non-Lipschitz discrepancy region

Let D_1 = B(0,2) and D_2 = B(e_1,1). These nested smooth balls are internally tangent at q = 2 e_1. Their individual exteriors are connected, E is the exterior of closure(B(0,2)), and

    Omega_2 = B(0,2) \\ closure(B(e_1,1)).

Put x = q + y. Near y=0 the two relevant inequalities are

    4 y_1 + |y|^2 < 0,
    2 y_1 + |y|^2 > 0.

Thus -|y|^2/2 < y_1 < -|y|^2/4. Every limiting direction y/|y| has first coordinate zero. No open three-dimensional cone with vertex q lies in Omega_2, whereas a Lipschitz domain has an interior cone at each boundary point. Therefore Omega_2 is not Lipschitz. This attacks only the unsupported automatic-domain-regularity step: the physical far fields of these balls are not asserted equal.

The proof's threshold approximants never use a cone condition and remain valid even for arbitrary orders of tangency. Boundary singularities are handled through the field's continuous zero boundary values, not by assuming a regular discrepancy boundary.

## 3. Two independent real eigenfunctions are compatible with Dirichlet spectral theory

As an explicitly auxiliary example, let alpha be any positive zero of the spherical Bessel function j_1, and let a = alpha/k. On the ball B(0,a), the functions

    v_1(x) = j_1(k|x|) x_1/|x|,
    v_2(x) = j_1(k|x|) x_2/|x|

extend smoothly through the origin, vanish on the boundary, solve (Delta+k^2)v=0, and are independent. Consequently spectral multiplicity at least two is not itself a contradiction. The complex field v_1+i v_2 here is an auxiliary interior field; no claim is made that it equals a coefficient-one physical exterior total field on a discrepancy region. This example isolates the unproved physical bridge without changing the original incidence.

## Outcome of the critical-implication attack

The full construction in STATEMENT.md survived these attacks because it uses the unbounded component, keeps trapped components, proves pointwise zero boundary values, and uses H^1 truncation. The first unproved original-target implication is that the specific physical discrepancy eigenfunction configuration supplied by this construction cannot occur for distinct admissible obstacles. No such impossibility is proved in this helper task.
