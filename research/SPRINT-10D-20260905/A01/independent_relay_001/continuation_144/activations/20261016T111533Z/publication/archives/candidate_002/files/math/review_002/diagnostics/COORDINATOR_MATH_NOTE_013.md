# Detailed first-front support argument for the same-Q regularization

AUTHOR_RESEARCH, not independently reviewed. Continue011/012 only if all steps survive checking.

Assume at least one old contact v0 is critical for the original height; otherwise the old compact closest-source set may already be entirely transverse. Choose the sign of a so the positive parameter moves into the material at v0. Replacing a by -a leaves the estimates in |a| unchanged.

For z<z_* sufficiently near z_*, define A(z) to be the smallest positive a in a fixed small parameter box for which the CLOSED actual disk of Y(z,a) intersects closure(D). At a=0 the disk is strictly empty by the original first-contact definition. A local C2 graph at v0 constructs hits with A(z)<=C(z_*-z)^2: compensate the O(z_*-z) change of the radial kernel by a tangent radial-inward displacement O(z_*-z), then take an inward material-normal displacement O((z_*-z)^2). The source-plane equation gives the corresponding a=O((z_*-z)^2). The sign of this a must be checked, not assumed; at a first positive contact the material side must have that sign, since the opposite sign would already put material in earlier disks. A weaker positive bound A(z)->0 would suffice.

Compactness localizes every first-front contact to the old closest-source set as z approaches z_* and A(z)->0. Hence F_a stays bounded away from zero. On F=0,
u=a+(beta/t)(z-x)=O(a), and F_z=beta_z(z-x)+beta+t_z(a-u)=O(a).
Thus the source-plane implicit parameter H_z(v) obeys |partial_z H_z(v)|<=C|H_z(v)| uniformly there.

Contradiction assumption: EVERY such first front has at least one critical contact v (normal parallel to Im Y). It is enough to use one such v at each z; no selection regularity is assumed. All front contacts are on Gamma_D: an interior material point would yield interior disk material for an earlier a.

At a critical v for z0,a0=A(z0), let n be the radial direction toward the disk center, tangent to Gamma_D. For z=z0+h take an actual material point
v_h=v+L|h|n-C_mat L^2 h^2 nu_D
with a harmless extra inward quadratic amount. C2 graph bounds put v_h in D. Choosing uniform L large overcomes the O(|h|) radial motion of the disk, so Re q(z,H_z(v_h);v_h)<0. At h=0, grad_v H is parallel to nu_D, so its derivative in n vanishes. Smoothness therefore gives
H_z(v_h)=H_z(v)+O(h^2).
The resulting genuine feasible test implies
A(z0+h)<=H_(z0+h)(v)+C h^2
          <=a0+C a0|h|+C h^2.                       (*)
If v is strictly inside the disk the same test is easier. This repairs the fact that the fixed source v alone can leave the disk when h changes.

Lower semicontinuity of A follows from compactness of actual feasible disks/material. Under the contradiction assumption (*) supplies upper semicontinuity as well, so A is continuous. The support estimate is two-sided in h and has uniform local constants on every compact z interval. Applying it at both endpoints gives the Dini/Gronwall estimate |A'|<=C A (or its viscosity/comparison formulation) and
A(z)>=A(z0) exp(-C|z-z0|)>0.
This contradicts A(z)->0 at the finite z_*. Thus some front has NO critical contact. Every contact there must lie on the rim and have positive radial normal projection, giving the whole compact contact set needed by019 without leaving Q.

Please check especially: (i) constructing the sign-correct material hit for all nearby z, (ii) no other contact leaves the localized set, (iii) disk radius/center changes when H_z(v_h) changes, (iv) the derivative/comparison lemma does not assume differentiability, and (v) no implicit modification of the original field or incident direction. This would be a geometric/continuation input, not the endpoint budget or T_QN.

