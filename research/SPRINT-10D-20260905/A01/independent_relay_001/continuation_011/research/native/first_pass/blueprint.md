# Exact physical time reversal, a replay countertest, and its physical range obstruction

Author candidate; RH_MODE=RETHLAS_ONLY; DEVICE=A.
Input: data/relay001/continuation_011.md.
History: complete current input, own recorded preliminary judgment, then the selected complete visible-contact packet, public primary literature, and fresh work. The visible-contact packet is not a dependency below.
Required model setting: gpt-6-astra / ultra; effective backend mapping remains unverified.
No native verifier has been invoked by this lane: the current contract assigns candidate submission to the controller. None of these scoped statements resolves original alternative A or B.

## Frozen notation and basic dependencies

Keep the original real k>0, original d in S^2, and coefficient-one incident p_d(x)=exp(ik x·d). All obstacles in the physical statements are bounded open sets with C-infinity boundary and connected exterior. No connectivity of the obstacle or boundary is assumed.

For calculations define f by the actual expansion
u^s(r theta)=e^(ikr) f(theta)/r+O(r^-2).
This is an explicitly specified auxiliary normalization of the measured far field, the same for both obstacles. If the measured convention includes another fixed nonzero prefactor, f is that prefactor times the measured function. Thus equal measured complex far fields are exactly equal f's. No incident amplitude, direction or frequency changes.

The following standard facts are used with these exact hypotheses.

1. **Exterior Dirichlet scattering:** for a bounded smooth obstacle with connected exterior and an entire smooth Helmholtz incident field, there is a unique outgoing scattered Helmholtz field with boundary trace minus that incident field. The resulting field is smooth up to the original boundary locally. We use this for finite sums of plane waves and smooth Herglotz waves. This is the same direct boundary-value problem as in the input, extended by linearity and its standard boundary-data solvability.
2. **Outgoing asymptotics and Rellich:** a smooth outgoing Helmholtz solution outside a ball in R^3 has the displayed expansion, with smooth angular amplitude and differentiated radial remainder O(r^-2); if its amplitude is zero it is zero outside that ball. Applied to a difference, this identifies fields outside a ball.
3. **Interior unique continuation:** solutions of (Delta+k^2)v=0 are real analytic on their open domain; two such solutions equal on a nonempty open subset of a connected domain agree throughout. No continuation through an arbitrary original boundary is asserted.
4. **Green's identity:** for a C^2 complex Helmholtz solution V on a smooth bounded domain, J_V=Im(conj(V) grad V) satisfies div J_V=0. Flux identities below follow by applying the divergence theorem to its real components.

Standard scattering source with the same local definitions and normalization: Hazard--Ramdani, *Selective Acoustic Focusing Using Time-Harmonic Reversal Mirrors*, SIAM J. Appl. Math. 64 (2004), 1057--1076, DOI 10.1137/S0036139903428732; paper_id=Hazard-Ramdani-2004; arXiv id=not identified; theorem_id=Propositions 2.1--2.3 and Remark 2. Primary author PDF: https://karim-ramdani-site.apps.math.cnrs.fr/wp-content/uploads/2021/01/04_SIAP.pdf. Downloaded PDF/text: data/relay001/continuation_011.refs/physical_sources/hazard_ramdani_2004.{pdf,txt}. Definitions and proofs on pp.1058--1062 were read.

For clarity, the operator statement discussed there is: for a collection of sound-soft obstacles in a homogeneous nondissipative three-dimensional medium, the operator F taking Herglotz density g in L^2(S^2) to the outgoing far field is compact and normal, its kernel obeys A(alpha,beta)=A(-beta,-alpha), and S=I+(ik/(2pi))F is unitary. Its scattered-field replay operator is F*F. The source's small-and-distant-obstacle focusing approximation is not used. The required identities, including total-field reversal as distinguished from scattered-field replay, are proved below, rather than importing the source's cited normality proof as a hidden step.

# Lemma 1. Smooth Herglotz incoming and outgoing amplitudes

## statement

Let g be C-infinity on S^2 and set H_g(x)=integral_(S^2) exp(ik x·omega)g(omega) ds(omega). Put a=ik/(2pi). Then, uniformly in theta,
H_g(r theta)=[e^(ikr)g(theta)-e^(-ikr)g(-theta)]/(a r)+O(r^-2).
The radial derivative of the remainder is O(r^-2).

## proof

In polar coordinates about theta, put
A_theta(t)=integral_0^(2pi) g(t theta+sqrt(1-t^2)e_phi) dphi,
where e_phi runs over the unit circle perpendicular to theta. Azimuthal averaging removes the odd powers of sqrt(1-t^2), so this average is smooth on [-1,1], with derivative bounds uniform in theta. This can also be checked by the smooth Taylor expansion in local Cartesian coordinates at each pole. Its endpoint values are A_theta(1)=2pi g(theta) and A_theta(-1)=2pi g(-theta).

Now H_g(r theta)=integral_-1^1 exp(ikr t)A_theta(t)dt. Integrating twice by parts gives the asserted leading endpoints and O(r^-2) remainder. To check the radial derivative, differentiate the original integral, replace A_theta(t) by ikt A_theta(t), and integrate by parts twice again. The leading differentiated endpoints agree with the derivative of the displayed leading term up to O(r^-2). This proves the claimed differentiated remainder. Smoothness also justifies differentiating H_g under the integral to obtain its entire Helmholtz equation.

# Lemma 2. The exact reversed physical incident field

## statement

Let U=p_d+u^s be the physical sound-soft field for an admissible obstacle, with amplitude f. Define
(Cg)(theta)=conj(g(-theta)).
Then conj(U) is exactly the physical total field for the auxiliary entire incident
h=p_-d-a H_(Cf).
Its scattered field is conj(u^s)+a H_(Cf), is outgoing, and has far field Cf.

## proof

All terms solve Helmholtz, and conj(U) has zero trace on the same boundary because the equation and boundary condition are real. Moreover,
conj(U)-h=conj(u^s)+a H_(Cf).

The incoming term of conj(u^s) is e^(-ikr)conj(f(theta))/r. By Lemma 1, the incoming term of a H_(Cf) is -e^(-ikr)(Cf)(-theta)/r, exactly its negative. The remaining outgoing amplitude is (Cf)(theta). The differentiated remainders show directly that the radial Sommerfeld expression is O(r^-2). Thus this remainder is an actual outgoing scattered field, not just an amplitude-matching approximation. Uniqueness of the exterior Dirichlet problem proves the assertion.

The h in this lemma is auxiliary. It contains a coefficient-one plane wave in direction -d and an explicitly prescribed smooth superposition. It is never substituted for the original measured incidence.

# Lemma 3. Total-field reversal is an involution on incident measures

## statement

Let M be the complex vector space of finite linear combinations of Dirac masses on S^2 plus C-infinity densities. For rho in M define the entire incident H_rho(x)=integral exp(ik x·omega)d rho(omega); a unit Dirac mass delta_d gives exactly p_d. For one fixed obstacle let F rho be its outgoing far field. Extend C to measures by conjugation followed by the antipodal pushforward. The antilinear map
T rho=C rho-a C(F rho)
satisfies
F(T rho)=C(F rho),   T^2 rho=rho.
Here an ordinary smooth function is identified with its density measure.

## proof

The proof of Lemma 2 applies to every rho in M: conjugating H_rho gives H_(C rho), while Lemma 1 cancels the incoming part of the conjugated scattered field with a H_(C F rho). Therefore the resulting scattered amplitude is C F rho. This proves the first identity.

Since conj(a)=-a and C^2=I,
T^2 rho=C(C rho-a C F rho)-a C(F(T rho))
=rho+a F rho-a C(C F rho)=rho.
No bounded-overlap propagation or scattering-operator inversion is involved.

# Lemma 4. Unitarity and reciprocity do hold, but do not enlarge this involution

## statement

For smooth densities, S=I+aF is unitary on L^2(S^2), F is compact and normal, and
F-F*=a F*F,  F*=CFC.
Equivalently its kernel K(theta,omega) obeys K(theta,omega)=K(-omega,-theta).
These identities provide necessary operator constraints for physical realizability.

## proof

Linearity and smooth dependence of the direct solution on plane-wave boundary data give the smooth far-field integral kernel; alternatively apply the exterior Green representation to the smooth solution operator. Analytic dependence on the direction variables follows from the entire plane-wave boundary data and its far-field representation. In particular F is compact on L^2 and maps the incident measures used above to smooth amplitudes.

For a smooth density g, Lemma 1 gives the total field's outgoing and incoming spherical coefficients as (Sg)/a and -g(-theta)/a. Integrate div J=0 over the exterior between the original obstacle and a large sphere. The obstacle flux is zero because the total trace is zero. In the large-sphere limit the incoming-outgoing cross terms have zero imaginary radial flux, and the O(r^-2) remainders contribute o(1). Thus
0=k/|a|^2 (norm(Sg)^2-norm(g)^2).
Density extends this norm equality to L^2, so S is an isometry.

Lemma 3 says (CS)^2=I, initially for smooth g and then by continuity on L^2. Hence S has inverse CSC. It is onto and unitary. Therefore CSC=S*. Writing S=I+aF and using conj(a)=-a gives CFC=F*. Expanding S*S=I gives F-F*=aF*F; expanding SS*=I yields the same formula with FF*, so F is normal.

To expand the last identity at the kernel level, the kernel of CFC is conj(K(-theta,-omega)), while the adjoint kernel is conj(K(omega,theta)). Equality gives precisely the stated reciprocity. This proof supplies the operator identities within the present argument.

# Theorem 5. The guaranteed common time-reversal family has dimension exactly two

## statement

Suppose two original admissible obstacles have equal physical far field f for the original k,d. Let Delta F=F_1-F_2. Then
Delta F(delta_d)=0,
Delta F(delta_-d-a Cf)=0.

The smallest complex linear subspace of incident measures containing delta_d and closed under the common total-field reversal has dimension exactly two and equals
E=span_C{delta_d, delta_-d-a Cf}.
It contains no nonzero smooth density. This is the family guaranteed by these operations, not an assertion that the full common-data kernel has dimension two.

## proof

The first equality is the input data. Lemma 2 gives the second. More generally, if F_1 rho=F_2 rho, Lemma 3 gives T_1 rho=T_2 rho and equal far fields for that common reversed incident. On this common-data space, T^2=I.

Thus starting with delta_d, every operation of complex linear combination and T remains in the displayed span, and both generators are obtained. The second generator has a unit atom at -d and no atom at d; the first has a unit atom at d. Since d is a unit vector, d and -d are distinct. The smooth correction has no atoms. The two generators are therefore linearly independent, and cancellation of both atoms requires both coefficients to be zero. This also proves E has no nonzero smooth density.

In particular, the identity
Delta F(delta_-d)=a Delta F(Cf)
does not imply that either side vanishes. Re-emission of the smooth density Cf is the source's scattered-field replay operation; it is not the same operation as conjugating the complete physical total field.

# Proposition 6. An exact operator countertest to the proposed splitting

## statement

For every original k>0 and d in S^2 there are two distinct analytic-kernel compact normal operators F_1,F_2 on L^2(S^2), satisfying unitarity and reciprocity as in Lemma 4, such that
F_1 delta_d=F_2 delta_d=f=3i(theta·d)/k is nonzero,
but
(F_2-F_1)delta_-d !=0 and (F_2-F_1)(Cf)!=0.

This is an auxiliary operator statement. It asserts no realization by obstacles.

## proof

Write mu=theta·d, A=sqrt(3/(4pi)), t=(5-sqrt(5))/4, and
phi_1(theta)=A(1-t+t mu^2),   phi_2(theta)=i A mu.
The two functions are orthogonal by parity, and C phi_j=phi_j. Also
norm(phi_2)^2=1,
norm(phi_1)^2=3[1-4t/3+8t^2/15]=1,
using 4t^2-10t+5=0. They are thus an orthonormal C-real pair of analytic functions.

Let S_1,S_2 act as identity on the orthogonal complement of their span, and in this ordered pair use matrices
B_1=[[1,0],[0,-1]],
B_2=[[0,i],[i,0]].
These matrices are symmetric and unitary. Since C is ordinary coefficient conjugation in this basis and preserves the complement, CS_jC=S_j*. Put F_j=(S_j-I)/a. Both have finite-rank analytic kernels and are compact and normal. Direct expansion gives F_j-F_j*=a F_j*F_j, while CS_jC=S_j* gives C F_j C=F_j*, hence reciprocity.

The coefficient vector of delta_d against this pair is A(1,-i). Both B_j map it to A(1,i). Consequently
F_j delta_d=(2i A/a)phi_2=(4pi A/k)phi_2=3i mu/k.
On the other hand the coefficient vector of delta_-d is A(1,i), and
(B_2-B_1)A(1,i)=A(-2,2i).
This gives the first strict inequality. Since Cf=f and f=(4pi A/k)phi_2,
(F_2-F_1)(Cf)=(4pi A/(ka))(i phi_1+phi_2)!=0,
giving the second one.

These are exact continuum kernels and exact equalities. Their finite rank is not a computational truncation or an approximation to the original problem. It is also a major reason to check physical realization separately, as follows.

# Theorem 7. The countertest's pure dipole far field is physically impossible

## statement

For the original fixed k,d and coefficient-one incident p_d, no admissible sound-soft obstacle has far field
f(theta)=c(theta·d)
with any c in C other than zero, in the normalization fixed above. In particular neither operator of Proposition 6 can be the full physical far-field operator of such an obstacle.

## proof

The function
w(x)=(c/(ik)) d·grad[e^(ik|x|)/|x|]
is outgoing, solves Helmholtz on R^3 minus {0}, and has far field c(theta·d). Explicitly, for x=r theta,
w(r theta)=(c/(ik))e^(ikr)(ik/r-1/r^2)(theta·d).
It has a nonremovable singularity at 0: along any ray theta·d!=0,
r^2 w(r theta) tends to -c(theta·d)/(ik).
It vanishes identically on the punctured plane P={x:x·d=0}.

Suppose an admissible D had that far field. By Rellich, its scattered field u_D^s equals w outside a sufficiently large ball. The open set G_D minus {0} is connected: when 0 is an exterior point, polygonal paths in the connected open set G_D can be detoured around a small ball contained in G_D; otherwise no point has been removed. Unique continuation therefore gives u_D^s=w everywhere on G_D minus {0}.

If 0 belongs to G_D, smoothness at 0 contradicts the displayed singularity. If 0 belongs to boundary(D), its smooth exterior side contains a straight short ray with theta·d!=0: choose theta in the open exterior normal hemisphere excluding the great circle theta·d=0. The graph description of a smooth boundary puts this ray in G_D for sufficiently small positive r. Its r^-2 divergence contradicts smoothness up to the original boundary. Thus necessarily 0 belongs to D.

Choose any unit vector e perpendicular to d. Since D is open and contains 0, a positive initial ray segment {s e:0<=s<b} lies in D; since D is bounded, its maximal such initial segment has finite positive endpoint y=b e in boundary(D). At y the explicit w is smooth and equals zero. Approaching y from the exterior gives u_D^s(y)=w(y)=0. But p_d(y)=1. Hence U_D(y)=1, contradicting the sound-soft boundary value zero.

This proof never assumed D or boundary(D) connected. It treats the exterior and boundary locations of the singularity explicitly; it does not use analytic continuation through D. It uses the same physical incident with its coefficient one and the original k,d throughout.

# Proposition 8. The complex plane-wave gauge does not remove spectral kernels

## statement

Let Omega be a bounded smooth domain, and suppose U is a smooth solution of (Delta+k^2)U=0 with zero boundary trace. Put v=exp(-ik x·d)U. Then
Delta v+2ik d·grad v=0,
integral_Omega J_U=0,
integral_Omega Im(conj(v)grad v)=-k d integral_Omega |v|^2,
integral_Omega |grad v|^2=2k^2 integral_Omega |v|^2.

Consequently the globally nonzero complex incident is not a positive supersolution furnishing a maximum principle for the transformed equation.

## proof

The transformed equation follows by differentiating U=p_d v. Multiplication by p_d is unitary on L^2 and preserves H_0^1. Thus its zero-boundary kernel is exactly the original k^2 Dirichlet eigenspace.

The current J_U is divergence-free and is zero on boundary(Omega). For each coordinate j, integrate div(x_j J_U)= (J_U)_j to get integral J_U=0. Since
J_U=Im(conj(v)grad v)+k d |v|^2,
the current identity follows.

Alternatively, integrating the transformed PDE against conj(v) gives
integral |grad v|^2=-2k integral Im(conj(v)d·grad v).
Inserting the preceding current identity proves the last formula.

For an explicit counterexample to zero-boundary uniqueness for this drift operator, take Omega=B_(pi/k), U(x)=sin(k|x|)/(k|x|), smoothly defined as 1 at 0, and v=p_d^(-1)U. This is a nonzero exact zero-boundary solution. It is an auxiliary eigenfunction, not a physical scattering total field.

The source motivating the attempted adaptation was Ikehata, paper_id=Ikehata-2012, arXiv id=1912.05139v1, theorem_id=Theorem 1.2 and Lemma 2.1. Its required statement is: if an open connected containing set admits a real C^2 function q>0 with Delta q+k_0^2 q<=0, then sound-soft obstacles whose closures lie there are uniquely determined at 0<k<=k_0 by one fixed-direction plane-wave far field. The proof divides by q and applies the maximum principle with a controlled sign. Here q=p_d is complex, while q=|p_d|=1 has Delta q+k^2 q=k^2>0, the wrong sign. On a nonzero region of any complex Helmholtz field, writing U=R exp(i phi) similarly gives (Delta+k^2)R=R|grad phi|^2>=0. No positivity theorem has been imported without its ordering hypothesis.

## What these complete scoped arguments establish

The full derivation establishes a necessary two-dimensional time-reversal family for actual original equal-data pairs, an exact failure of operator-only splitting, an exact physical obstruction rejecting that counterexample candidate, and the precise cancellation defeating the complex-gauge adaptation. It does not establish equality of two obstacles, construct a physical equal-data pair, or propagate equality through bounded overlap components.

For the selected bootstrap route, exactly one first open implication is frozen:

**For actual admissible sound-soft obstacles at the original k,d, does
(F_1-F_2)delta_d=0 imply (F_1-F_2)C(F_1 delta_d)=0?**

The operator-only version is false by Proposition 6. The physical version has neither been proved nor refuted here. Proving it would be a first additional step, not by itself a proof of the full original endpoint. The auxiliary operator counterexample in Proposition 6 was explicitly tested for physical realization and ruled out by Theorem 7, so it cannot answer alternative B.

## Reproducibility and limits

All arguments above are analytic. Reproduce them by the two integrations by parts in Lemma 1, the incoming cancellation in Lemma 2, the antilinear calculation in Lemma 3, the two 2-by-2 matrix products in Proposition 6, the singularity and zero-ray test in Theorem 7, and Green's identity in Proposition 8. There is no numerical certificate, formal proof, or verifier report supporting these claims yet. The controller can submit the normalized STATEMENT.md and this PROOF.md as a scoped author candidate. The full target is not submitted as proved.



# Original target theorem — unresolved

## statement

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## proof

Neither alternative A nor alternative B has been established. The preceding scoped results and the separate complete physical-backflow packet do not close the original target. The single first open implication of the selected continuation is: for actual admissible sound-soft obstacles, does equality at delta_d force equality for the smooth replay density C(F_1 delta_d)? Its operator-only version is false; its physical version remains unproved here. Even proving that additional implication would not alone certify the full endpoint.

Terminal verdict: CHECKPOINT.

