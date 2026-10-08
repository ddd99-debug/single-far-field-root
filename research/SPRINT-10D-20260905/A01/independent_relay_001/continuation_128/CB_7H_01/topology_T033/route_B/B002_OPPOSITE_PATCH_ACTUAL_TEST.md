# B002 — actual-source counterattack to opposite-patch cancellation exclusion

AUTHOR_RESEARCH. This is an EXACT lawful test geometry and its true forward-source symmetry, NOT a same-data pair. It tests whether geometry and the original-p source condition alone forbid a silent opposite-side patch. They do not.

## Proposed arrow under test

A tempting strengthening of T030 is: since both whole walls and own exteriors are connected, cancellation q1=q2 on an opposite-oriented common open patch must either be impossible or propagate to an exposed forbidden tangency. The construction below invalidates those deductions from connectivity, local actual-source conditions and original incidence ALONE. It does not invalidate the conditional statement with equal full far fields, which remains open here.

## Finite smooth ball-like materials with a hidden common-fluid cell

Choose orthonormal coordinates so the ORIGINAL d=e1 and e3 is perpendicular to it; this is only a coordinate choice. Put r=sqrt(x1^2+x2^2), R=4, h=2sqrt(2), and l0(r)=h-sqrt(16-r^2) for r<4. The reference material is B_4(h e3).

Let E(t)=exp(-1/t) for t>0 and0 for t<=0. Choose a fixed smooth cutoff chi(t) between0 and1, identically1 for t<=4 and identically0 for t>=25/4. Define, for r<5/2,

 b*(r)=(1/10) E(r^2-1/4)(2-r^2),
 b(r)=chi(r^2)b*(r)+(1-chi(r^2))l0(r).

Set b=l0 for r>=5/2. The function a(r)=b(r)-l0(r), extended by0 for r>=5/2, is a globally smooth radial function of (x1,x2). Thus

 Psi(x1,x2,z)=(x1,x2,z+a(r))

is a global smooth diffeomorphism, with inverse obtained by subtracting a. Define D1=Psi(B_4(h e3)), and D2=R0(D1), R0(x1,x2,z)=(x1,x2,-z).

Both materials are nonempty bounded C-infinity balls under ambient diffeomorphisms; each material, ENTIRE boundary, and WHOLE own exterior is connected. All dimensions are finite positive fixed numbers, without a thin limit. D1 has lower graph z=b(r) and upper graph z=b(r)+2sqrt(16-r^2). These graphs retain a positive gap. Their unchanged spherical joining near r=4 is smooth, inherited from the ambient map.

The sign of the lower graph is explicit:
- b=0 for r<=1/2;
- b>0 for1/2<r<sqrt(2);
- b<0 for sqrt(2)<r<sqrt(8);
- b>0 for sqrt(8)<r<4.

The last two sign assertions follow because both b* and l0 are negative on the cutoff-transition interval [2,5/2], while beyond5/2 the graph is l0. The top graph is positive: on r<=5/2, b* >=-5/8 and the gap term exceeds sqrt(39)>6; the unmodified top is positive elsewhere. Reflection gives the lower material D2.

There is an opposite-oriented common wall disk

 P={z=0, r<1/2},

with D1 on the positive-z side and D2 on the negative-z side. There is also the bounded common-fluid component

 H={1/2<r<sqrt(2), -b(r)<z<b(r)}.                     (B4)

It is connected and bounded. Its closure can reach only the original walls; at its two radial endpoints the vertical gap closes. Surrounding annular overlap for sqrt(2)<r<sqrt(8) prevents escape to the unbounded common fluid E. Thus the perimeter of P is incident to H, NOT E. Infinite flatness at r=1/2 is permitted by J033; only the original walls, not the artificial hidden-cell boundary, are assumed smooth. Near r=sqrt(8), both materials equal their reference reflected spheres. The exposed intersection circle z=0,r=sqrt(8) has orthogonal material normals, so the rational-angle condition in C033 does not by itself reject this test geometry.

## Both actual sources, with fixed coefficient-one p

For each material take its ordinary unique sound-soft forward solution U_j=p+s_j. Because p(R0 x)=p(x), reflection and forward uniqueness give

 U2(x)=U1(R0 x) on G2,
 q2(R0 y)=q1(y) on Gamma1,
 F2(theta)=F1(R0 theta).                              (B5)

The normal relation uses nu2(R0 y)=R0 nu1(y), so no orientation minus sign is lost. In particular q2=q1 on P, where R0 fixes every point. The source difference q1 delta_Gamma1-q2 delta_Gamma2 is exactly zero on P, even though the material sides are opposite. These are ACTUAL normal derivatives, not chosen densities. They need not be real or have constant phase. Ordinary forward uniqueness is the only solution selection; no explicit near-root, numerical solver or inverse is assumed.

On the true hidden H, U2(x)=U1(R0 x), not necessarily U1(x). On its central annulus z=0 the value difference is zero by symmetry, but the same-oriented derivative difference can be nonzero. Replacing the two full hidden Cauchy datasets by that value equality would be invalid. The global mathematical difference V=W1-W2 is odd under R0, and is smooth homogeneous through P because the exact source cancels there; it is not asserted compact because equal farfields are NOT established.

## What has and has not been refuted

This exact original-p pair disproves a universal local prohibition of opposite-patch source cancellation, even with two SC materials and a hidden common-fluid cell. It also defeats a claim that every edge of a common opposite patch must meet the unbounded exterior. It does NOT disprove a prohibition conditional on actual equal farfields. For this family that remaining condition is exactly

 F1(theta)=F1(R0 theta) for EVERY theta.                (B6)

No value, derivative, parity or smallness of that complete residual has been assumed. The geometry has not been promoted to a matched candidate. Its exposed orthogonal circle imposes additional actual-source zero-jet restrictions IF(B6) holds; these are not checked or solved by the construction.

First nonautomatic arrow: determine whether complete original-p equal-data symmetry(B6), together with the actual two-source/hidden-cell system, can hold or is impossible for such shielded opposite-patch configurations. No general-position perturbation preserving data is proposed.
