# Two complete physical return obstructions at the original fixed plane

Fix k>0 and d in S² first, and p(x)=exp(ik x·d) with coefficient ONE. All physical obstacles mentioned below are bounded open one-sided C∞ subsets of R³ with connected exterior; no connectedness of material or boundary is imposed unless explicitly stated.

## A. Two nonreal monopoles cannot be any actual sound-soft response
Let c1,c2 lie in the same plane P={x:x·d=s0}, let beta1,beta2>0, and assume the complete closed disks Kj={x in P:|x-cj|<=betaj} are disjoint. Let C1,C2 be nonzero complex constants and, on R³ outside K=K1 union K2, put
 Rj(x)=sqrt((x-cj-i betaj d)·(x-cj-i betaj d)), Re Rj>0,
 q(x)=C1 exp(ikR1(x))/R1(x)+C2 exp(ikR2(x))/R2(x).
The dot product inside each root is complex bilinear. Both full disks, including their rims, are excluded from the branch domain.

The planar zero set Z={x in P outside K:p(x)+q(x)=0} is closed and locally discrete relative to P outside K. Moreover the complete outgoing far field
 Fq(theta)=sum_(j=1,2) Cj exp(-ik theta·cj) exp(k betaj theta·d),
normalized by q(r theta)=exp(ikr)Fq(theta)/r+O(r^-2), cannot equal the actual scattered far field of ANY nonempty physical obstacle for the prescribed p. No containment of either disk in that obstacle is assumed. All actual equality/continuation is restricted to the true common exterior connected to infinity.

This is a two-MONOPOLE family exclusion. It does not assert local zero-set discreteness for one zero coefficient, nor cover more centers, higher multipoles, overlapping disks, nonparallel imaginary directions or arbitrary actual far fields.

## B. An actual nonnested pair has infinitely many positive and negative relative channels
Choose a unit e perpendicular to d and the two actual obstacles
 D1=B_(2/k)(-4e/k), D2=B_(2/k)(4e/k).
They are disjoint, and their individual and common exteriors are connected. For smooth Herglotz density g, let Uj^g=Hg+sj^g be their complete sound-soft fields, Hg(x)=integral_S² exp(ikx·omega)g(omega)domega. In this part use the explicitly different operator normalization
 sj^g(r theta)=exp(ikr)(Fj g)(theta)/(4pi r)+O(r^-2).
Put c=k/(8pi²), Sj=I+icFj, Krel=S1*(F2-F1), and Crel=(Krel+Krel*)/2 on angular L². Then Crel has infinitely many strictly positive and infinitely many strictly negative eigenvalues. Neither Crel nor -Crel can be made nonnegative by adding any finite-rank self-adjoint operator.

For the ORIGINAL coefficient-one plane, put fj=Fj delta_d. Smooth-kernel pairing, not an L² norm of delta_d, gives
 <Crel delta_d,delta_d>=0,
 f2(theta)=exp(-8i theta·e) f1(theta), f2-f1 not identically zero,
 Im<Krel delta_d,delta_d>=(c/2)||f2-f1||²_L²(S²)>0.
Thus zero of this real scalar relative energy does not imply full same data. The statement uses the actual whole scattering operators only as mathematical response objects, not as additional measured input. This is an unmatched physical diagnostic, not a counterpair.

## Combined scope
A closes the complete physical return for an explicit source-superposition family, beyond an optical-theorem or selected enclosing-wall test. B disproves extension of nested finite-exception positivity to arbitrary nonnested comparison geometry even for exact actual responses. Neither establishes the original unrestricted obstacle uniqueness theorem or an exact admissible same-plane counterpair. Original status remains UNRESOLVED.
