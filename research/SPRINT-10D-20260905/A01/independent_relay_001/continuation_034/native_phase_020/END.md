# Downstream test on the proposed actual local pair

This is author research performed after submission of req2, OUTSIDE that request. It is conditional on the complete candidate J being accepted. It does not strengthen the original conjecture, and no separate theorem count is assigned to the time-reversal or spectral method. The completed compact map already records those antecedents.

## 1. The endpoint cannot be obtained by renaming the incidence

For the candidate's actual field the entire incidence is
q_t=(1-t)q0+t p+c1(t)Q1+c2(t)Q2.
The q0 modes are exactly0,3, with a nonzero degree0 coefficient; Q1,Q2 have exactly degrees1,2 and nonzero coefficients. The regular degree4 coefficient is therefore exactly9t, since i^4=1. It equals the coefficient9 of the coefficient-one plane only if t=1. At t=1 the remaining incidence condition is exactly c1=c2=0, by independence of the degree1,2 modes. This is an all-mode identity: every degree>=4 is the unchanged plane coefficient multiplied by t, and the displayed four low modes account for the rest. It is not a truncation argument. Nothing in the local Newton neighborhood supplies admissible walls at t=1.

## 2. Testing another field on these SAME local walls

The carrying phase019 proof gives the exact base radial resonance set {0,3}: the complete directed certificate excludes1,2,4,5,6; l>=7 is excluded by integrating
-(r^2 phi_l')'+l(l+1)phi_l=r^2 phi_l
with whole Dirichlet traces, using b^2<49<56. The radial solutions at each fixed l with zero value at a are one-dimensional by the nonzero initial derivative and ODE uniqueness. Thus the AXISYMMETRIC real shell kernel at eigenvalue1 has dimension exactly2, spanned by phi0 and phi3 P3. This carrying argument and its full certificate are included in C/P2; a historical verdict is not the evidence.

Under a sufficiently small real C1 axisymmetric diffeomorphism of the closed shell, this restricted eigenspace has dimension at most2 at eigenvalue1. Here is the needed spectral justification. Pull back the Dirichlet energy and L2 mass to the fixed shell, restricted to functions invariant under rotations about the axis. The map preserves that closed real subspace. The pulled-back positive quadratic forms differ multiplicatively from the base forms by at most C epsilon, uniformly on H1_0. The variational minimum-maximum formula consequently bounds each ordered eigenvalue by the same relative perturbation. Compactness of H1_0 into L2 follows from a smooth finite chart cover and the Fourier cutoff compactness argument (or the explicit spherical-shell proof in N at the base). The compact inverse has discrete eigenvalues with finite multiplicity: approximate that compact positive selfadjoint inverse in norm by finite-rank operators and apply the elementary spectral variational principle. In particular the double eigenvalue1 at the base has a positive gap from the remaining restricted spectrum. Its two neighboring gaps stay positive under small perturbation, so at most two restricted eigenvalues can equal1.

The real and imaginary parts of the candidate U_t remain linearly independent in the shell: at t=0 they are an invertible real combination of phi0 and phi3 P3 because v!=0, and their 2-by-2 Gram determinant is positive. L2 continuity keeps it positive. Since both parts have exact whole zero traces by the candidate, they supply two kernel vectors. Hence the entire axisymmetric complex shell kernel is exactly span_C{U_t,conjugate(U_t)}.

Suppose, as a repair attempt, that these same two obstacles also had equal far fields for the prescribed plane p. The inner plane total field U_p is axisymmetric by rotation invariance and exterior uniqueness. Equal far fields identify the totals outside the outer obstacle; its whole zero trace therefore makes U_p zero on the outer wall too. The inner field is smooth across that wall because it lies strictly inside the connected inner exterior. Thus its shell restriction is A U_t+B conjugate(U_t). Unique continuation extends that identity throughout the inner exterior. There is no equality assumed in a disconnected buried cavity.

Now use actual outgoing multipoles. On a fixed sphere enclosing the inner obstacle write s_t=sum c_l H_l(r)Y_l0. Smooth trace and N's full radial bounds give |c_l|<=C R^(l+1)/(2l-1)!! times its bounded trace coefficient. Therefore the density with harmonic coefficients proportional to conjugate(c_l)/i^l is C-infinity, in fact analytic, on S2. The identity conjugate(H_l)=2j_l-H_l on real r shows that conjugate(U_t) has an entire/outgoing split whose entire incidence is conjugate(q_t)+2sum conjugate(c_l)j_l Y_l0. The regular correction is a Herglotz field with a smooth angular density, by the exact identity
integral_(S2) exp(i x dot omega)Y_l0(omega)dOmega=4pi i^l j_l(r)Y_l0(x/r).
Its full series and all derivatives converge by the factorial bound just given. This is an actual outgoing-source identity, not an arbitrary density assumption on q_t.

The incoming finite measures for U_t and its time reversal thus have respectively an atom t at d and an atom t at -d, plus smooth densities. The density of U_t is the finite polynomial contributed by (1-t)q0+c1 Q1+c2 Q2. Such measure representations are unique: the full regular coefficients give every spherical harmonic moment; restrictions of polynomials are finite sums of spherical harmonics and are dense in C(S2), so a finite measure with all those moments zero is zero. The density statement uses the exact plane-wave identity, not a finite number of measured moments.

For 0<|t|<t0<1, the incidence of A U_t+B conjugate(U_t) can equal the coefficient-one plane only if A t=1 and B t=0, since d and -d are distinct and a smooth density has no atoms. Thus A=1/t and B=0. Its remaining smooth density is then that of [(1-t)q0+c1 Q1+c2 Q2]/t. Its degree0 coefficient is nonzero for t!=1. Contradiction. Thus even changing the field inside this actual two-dimensional restricted shell space cannot turn this small local pair into an original counterpair.

## 3. Meaning of the test

This is a concrete attempted repair on the newly proposed physical objects, not a general obstruction to the original class. It uses the local spectral gap and exact incidence formula; it says nothing about a continued pair after leaving that neighborhood, other families, nonnested pairs or arbitrary geometries. The already recorded local endpoint exclusion is not counted again. The spectral/time-reversal method is an antecedent, and this is its explicit application test.

The first original physical arrow, IF req2 is accepted, is continuation of a physical same-data pair beyond this local neighborhood to t=1 with the two entire controls zero, or another construction producing the prescribed plane. Neither the smallness condition in J nor its failure at larger t proves such continuation impossible. The present phase has not supplied a global a-priori geometric bound, a global deformed inverse, or an exact plane pair.
