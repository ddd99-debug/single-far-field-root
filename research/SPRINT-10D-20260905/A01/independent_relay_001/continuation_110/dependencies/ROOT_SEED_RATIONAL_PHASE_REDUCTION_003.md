# Exact seed diagnostic, preparation only

This reuses the old outgoing Hankel polynomial and exact period b-a=2pi.
It is not a new physical loading, certificate, simple-root result or G1.

Put S_l(r)=sum_(m=0)^l (l+m)!/[m!(l-m)!] (i/(2r))^m. Then

 H_l(r)=(-i)^(l+1) exp(ir) S_l(r)/r,
 E_l=(a/b) S_l(b)/S_l(a).

Using the old exact radial polynomials
 r^(l+1) j_l(r)=A_l(r)sin r+B_l(r)cos r,
 r^(l+1) y_l(r)=-A_l(r)cos r+B_l(r)sin r,
one gets

 phi_l(b)=[A_l(b)B_l(a)-B_l(b)A_l(a)]/(ab)^(l+1).

Thus the complete plane mismatch f_l=(2l+1)i^(l+1)phi_l(b)/H_l(a)
has a rationally representable common-phase removal:

 exp(ia) f_l=(2l+1)(-1)^(l+1) a phi_l(b)/S_l(a).

Each fixed-degree matrix/load coefficient after this operation is a rational
expression in the already frozen a,b and u,v. The complete infinite inverse
still must be retained; the identities do not prove any derivative bound.

If C_star uses the two diagnostic columns exp(ia)f and -i exp(ia)f, real
linearity of the actual COMPLETE high solve gives

 C_star=C_seed [[cos a,sin a],[-sin a,cos a]].

The right factor is independent of u and has determinant one. Therefore
det C_star=det C_seed and their u derivatives agree. No phase of the
original coefficient-one incident is changed in the physical construction.
This is only a rotation of the two stored forcing-column basis vectors.

Potential use: sharpen an entrywise/core feedback comparison from fixed old
data without new transcendental scans. A new bound still needs its exact full
tail and authorization boundary; do not replace it by a finite determinant,
unexecuted certificate, numerical root or uniform max-entry norm. The old
global inverse norm loses the relevant near-core information.
