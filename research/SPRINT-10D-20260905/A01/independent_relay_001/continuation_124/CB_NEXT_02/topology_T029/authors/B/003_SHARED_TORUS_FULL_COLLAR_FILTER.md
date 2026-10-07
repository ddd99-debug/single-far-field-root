# 003. The entire proposed toroidal collar is subresonant

AUTHOR_RESEARCH; exact analytic construction filter, not a new terminal theorem. This is on A's SAME actual object, not a separate torus model. A001 was read in full at approximately11:06Z after B's initial object request. M001 was also read in full; its OLD ground-state/nodal lemma is not expanded here.

## 1. Exact input and assertion

Use A001's orthonormal directions d,b,a, with a perpendicular to d, b=a cross d, and its fixed coefficient-one plane p=exp(ik d.x). Let R=3/k, r0=1/k and

X(r,alpha,phi)=(R+r cos alpha)(cos phi d+sin phi b)+r sin alpha a.

The first material is A={toroidal tube coordinate r<r0}; U_A=p+P_A[-p|boundary A] is the complete actual exterior field. The proposed complete second materials in A001 have outer boundary r=r0+h(alpha,phi), where h is C-infinity on the whole two-torus and

0<inf h<=sup h<1/(2k).

The entire shell Omega_h=B_h minus closure(A) is parametrized by r0<r<r0+h. The map is one-to-one here because r<3/(2k)<R. Both full boundary components and every angular variable are retained. These are CB tori, not SC materials.

Claim: for every such h, the WHOLE Dirichlet operator on Omega_h obeys

(3.1) integral_Omega_h |grad w|^2 dx >= (32 pi^2/27) k^2 integral_Omega_h |w|^2 dx

for every complex w in H^1_0(Omega_h). In particular the entire shell kernel at k^2 is zero. There is no assumption of rotational symmetry, eigenvalue simplicity or nonvanishing of an actual normal derivative.

## 2. Proof with all geometric factors

The Euclidean metric and volume factor in these coordinates are

ds^2=dr^2+r^2 d alpha^2+(R+r cos alpha)^2 d phi^2,

J(r,alpha)=r(R+r cos alpha).

Throughout 1/k<=r<=3/(2k),

(3.2) 2/k^2 <= J(r,alpha) <= 27/(4k^2).

For the lower bound, r(R-r) is increasing for r<=R/2 and equals2/k^2 at r=1/k. For the upper bound, r(R+r) is increasing and equals27/(4k^2) at r=3/(2k). For fixed (alpha,phi), the radial restriction of w vanishes at BOTH interval endpoints. The exact one-dimensional Dirichlet inequality gives

integral_r0^(r0+h) |partial_r w|^2 dr >= (pi^2/h^2) integral_r0^(r0+h) |w|^2 dr >= 4 pi^2 k^2 integral_r0^(r0+h) |w|^2 dr.

Multiply by the minimum J and then compare the maximum J on the right. Integrate over all alpha,phi, retaining that the two angular terms in |grad w|^2 are nonnegative. This gives (3.1). It first holds for smooth Dirichlet functions, then for H^1_0 by density. Derivatives of h do not enter because radial lines and their actual endpoint traces are used; there is no assertion that h is small in a strong derivative norm.

The constant exceeds1 without a floating calculation: pi>3 implies32 pi^2/27>32/3>1. A Dirichlet Helmholtz solution would satisfy integral |grad w|^2=k^2 integral |w|^2 and therefore must be zero. This eliminates the ENTIRE eigenspace, not selected high or low modes.

## 3. Application to A's actual field and to its remaining phase

If U_A vanished on the complete proposed second boundary, its restriction to Omega_h would be such a Dirichlet Helmholtz solution and hence zero. Unique continuation in the connected complete exterior of A would imply U_A=0 there. Along x=t a, however, the original incident wave is exactly1 and the outgoing scattered part tends to0, so U_A(t a)=1+O(1/|t|), a contradiction. This uses a genuine fluid path in the central hole/exterior and the actual coefficient-one p, not a freely selected eigenfunction.

Stronger prerequisite failure: for ANY constant nonzero complex eta, a complete wall Re(eta U_A)=0 in this same family is also impossible. Its real component solves real Helmholtz and is zero on both shell boundaries, hence vanishes throughout G_A. This is inconsistent with Re(eta exp(ik d.x))+O(1/|x|) at infinity: choose x=t d with kt fixed modulo2pi at a phase where Re(eta exp(ikt)) is nonzero. This excludes a complete constant-phase real wall even if its directional normal has critical zeros. It does not use a Hopf sign or simple eigenvalue.

For spatially variable eta the homogeneous real-component argument is invalid; derivative commutators must be retained. The exclusion of a COMPLETE COMPLEX zero wall remains valid independently of eta. No multiplier changes the physical source.

For this exact family, E=0 in B002. Thus the actual whole nonlocal relation reduces to

(3.3) (D_h-Lambda_Bh)g_h=q_Bh[p].

Here q_Bh[p] is not identically zero, since simultaneous zero value and normal data for the actual U_Bh would contradict exterior unique continuation and p. Equation(3.3) is an exact source equation, not a scalar projection. Normal zeros at individual points remain permitted. No inverse estimate or lower bound on g_h is inferred.

## 4. Dependencies, scope, cost and reproducibility

Dependencies: A001's explicitly stated geometry and actual source; the printed toroidal metric; the one-dimensional Dirichlet Poincare inequality (its constant follows by the full sine series on an interval); the Helmholtz energy identity and unique continuation; full outgoing asymptotics. No literature result or old verdict is imported as a mathematical premise. No external or numerical computation was made.

The scope gain relative to A001 is that the selected collar fails for EVERY smooth nonsymmetric h as well as axisymmetric h. It is still the ordinary subresonant-shell obstruction on this concrete trial. It is not advertised as a new CB mechanism, world novelty, protected matching range, or general uniqueness. It does not reopen the old finite torus transport program. No positive mechanism has been obtained.

Reproduce (3.1) by checking(3.2), applying the full interval Dirichlet inequality separately along each radial fiber, then integrating. All actual field, source, angular tails and complete domains remain. The algebraic constant is exact; there is no residual or floating certificate.

FIRST OPEN ARROW for the proposed discovery: A must supply a response-supported complete-wall geometry outside this now-excluded collar, or another substantively justified mechanism. B is not independently changing A's shared object. For this collar the failure is proved analytically at author grade; for wider/nonnested geometries missing information is not a nonexistence result.
