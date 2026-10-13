# B1 — curved closed intersection: first saved formula

Status: exploratory derivation, not submitted and not a verified fact. Saved at the first natural tool point. This file is the single principal mathematical body.

Let gamma(s) be a unit-speed intersection curve, T=gamma', and let (e1,e2) be an oriented orthonormal normal frame satisfying

    T' = kappa1 e1 + kappa2 e2,
    e1' = -kappa1 T + omega e2,
    e2' = -kappa2 T - omega e1.

For X(s,u,v)=gamma(s)+u e1(s)+v e2(s), put h=1-kappa1 u-kappa2 v and D=partial_s+omega(v partial_u-u partial_v). Direct differentiation gives the actual Fermi metric and scalar Laplacian:

    g = h^2 ds^2 + (du-omega v ds)^2 + (dv+omega u ds)^2,
    Delta f = h^(-1) D(h^(-1) D f)
              + h^(-1) partial_u(h partial_u f)
              + h^(-1) partial_v(h partial_v f).

Equivalently Delta f=Delta_perp f-(kappa1 partial_u+kappa2 partial_v)f/h+h^(-1)D(h^(-1)Df).
Here omega is normal-frame twist; it equals Frenet torsion only for the Frenet frame where that frame exists. Frame holonomy must not be identified with a physical obstruction.

The next task is to insert two wall graphs and both real components of the same physical Helmholtz field, retaining arbitrary rational angle and all intervening normal degrees. No global uniqueness consequence has yet been established.
