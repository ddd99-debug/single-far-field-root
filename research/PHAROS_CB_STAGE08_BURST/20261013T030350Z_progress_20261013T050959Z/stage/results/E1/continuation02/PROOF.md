# E1 continuation02 — source projection and constrained Schur adjoints

AUTHOR-UNVERIFIED working derivation. Same original sub31 home and Stage08.
No descendants, submission, replacement deadline, or mathematical computation.
Physical walls remain Dirichlet throughout.

## First formula: project the original source, with every shell mode

Use the separated, strictly nested setting of continuation01 §8:
closure(D1) compactly contained in D2, Omega=D2\\closure(D1).
Let e_a, 1<=a<=m, be a real basis of the ENTIRE Dirichlet eigenspace
at k^2 on Omega; r_a=partial_nu2 e_a. Define

    A=1/2+K'_22+i sigma V_22,  sigma>0,
    b=i(k d.nu2+sigma)p,  v_a=A r_a,
    G_ab=<v_a,v_b>,  c_a=<v_a,b>.

Inner products are conjugate-linear in their first argument. If m>0,
the conormal map and A are injective, so G is positive definite and

    P_(A ker(Schur-I)) b = sum_a v_a (G^-1 c)_a,
    b_perp=b-sum_a v_a (G^-1 c)_a,
    ||b_perp||^2=||b||^2-c* G^-1 c.                 (E1D.1)

For m=0 the projected source is zero. This is the starting finite formula,
not a claimed new estimate. The continuation must evaluate its coefficients
and construct source-sensitive adjoints before drawing a conclusion.

Full carrying proof, bound, scope and source ledger are being developed.
