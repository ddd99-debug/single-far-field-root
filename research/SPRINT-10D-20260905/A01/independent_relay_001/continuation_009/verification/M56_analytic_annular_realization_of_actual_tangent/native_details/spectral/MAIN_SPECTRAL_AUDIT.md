# Independent reconstruction of the main spectral argument

Run: `20260909T002735Z_cc09b51f4648`.
Helper: `spectral_audit`; resumed review under `RH_MODE=AUDIT_RH`.
Model policy: inherited GPT-6 Astra / ultra.
Input: the original submitted statement and main proof, now preserved in `../prompt.md`.
Visibility: submitted packet only; no previous native or collaborator verdict is a premise.

The delegated review finds no mathematical error or gap in main Sections 2–8. This is a scoped finding, not the root's final verification output. The canonical first-order construction and the external-reference checks remain the root's separate carrying-evidence checks.

## Hypotheses and boundary

The mathematical hypotheses used here are that a and b are the consecutive first two positive zeros of spherical j_1; the velocities f_a,f_b are real analytic and real valued on the sphere; and W_1 is a smooth complex solution of (Delta+1)W_1=0 on a neighborhood of the closed base annulus, with both complete traces equal to -kappa_R Psi f_R. No outgoing or entire representation at nonzero epsilon is used.

The neighborhood hypothesis on W_1 is stronger than the smooth closed-annulus regularity required for Sections 3–7. This redundancy causes no missing argument. Spatial analyticity of the prescribed velocities supplies spatially analytic boundary graphs. Their smoothness suffices for the Sobolev perturbation mechanism.

## Section 2: exact base cluster

For w=r h_l, the scalar equation is w''+(1-l(l+1)/r^2)w=0. Thus Q=w conjugate(w) satisfies Q'''+4(1-l(l+1)/r^2)Q'+4l(l+1)Q/r^3=0. Substituting sum c_m r^(-2m) gives exactly

    c_(m+1)/c_m = (2m+1)(l(l+1)-m(m+1))/(2(m+1)).

The stated finite positive polynomial follows from the finite spherical Hankel expression and agrees with this recurrence. For every l>=2 its r^(-2) coefficient already exceeds that of Q_1, and its other nonconstant coefficients are nonnegative. Hence Q_l>Q_1 at every positive radius. The Wronskian gives phase derivative 1/Q_l. Between consecutive j_1 zeros the real part of h_1 has no intervening zero; strict phase increase therefore gives an increment exactly pi. The larger-l increments are in (0,pi), so no such Dirichlet determinant vanishes.

For l=0, tan a=a and tan b=b on the specified successive tangent branches give b-a=pi+atan(b)-atan(a), in (pi,3pi/2). Its sine does not vanish. At l=1 the nonzero Wronskian and one-dimensional radial initial-value problem leave exactly the j_1 radial solution. Spherical-harmonic completeness, followed by compact Dirichlet resolvent, gives precisely the three real normalized basis vectors stated in (2.3). No finite angular cutoff is involved.

## Section 3: domains, complexification, and strong analyticity

The radial map is a diffeomorphism when its radius and radial derivative are positive: it keeps the angle and gives a strictly increasing bijection along each ray. Compactness gives these inequalities simultaneously near zero. Its coefficient derivatives of every finite spatial order are analytic functions of the finite parameters.

The Jacobian-weighted map Q_t is unitary for real t. Changing variables in the physical Dirichlet form yields (3.3), with fixed form domain H_0^1. The strong operator domain is H^2 intersect H_0^1; smooth multiplication and the diffeomorphism preserve exactly that zero-trace domain. The shifted operator also induces an isomorphism

    A_t+1 : H^(s+2) intersect H_0^1 -> H^s

for each nonnegative integer s near zero.

For complex parameters one holomorphically extends the real coefficient functions of the form; conjugation acts on the test vector, not on the parameter coefficients. This is the standard complexification of its real power series. One does not impose the physical real-domain unitary interpretation at nonreal t. Small perturbations of the zero-parameter form preserve the H_0^1-to-H^(-1) inverse and strong ellipticity. Dirichlet elliptic regularity upgrades that same inverse to every displayed Sobolev scale. At any parameter in this common neighborhood the inverse theorem in bounded operators on each scale proves local holomorphy there. A Taylor radius or norm bound uniform in the spatial order is not required.

The compact analytic inverse C_t gives an analytic Riesz projection around 1/2, with zero excluded from the contour interior. The resolvent identity proves projection and commutation identities for complex t. Small projection norm difference proves rank three. For real t the projection is orthogonal and real. Consequently G_t=Phi^*P_t Phi is positive near I, and P_t Phi G_t^(-1/2) is an orthonormal frame for the projection range. This does not diagonalize a multi-parameter family into individual analytic eigenvectors.

The asserted smoothing factorization is valid:

    R_(m,t) = (2 pi i)^(-1) integral z^(-m)(z-C_t)^(-1) dz,
    C_t^m R_(m,t) = P_t.

It follows by holomorphic functional calculus, or by multiplying the resolvent by C_t^m and observing that the remaining analytic polynomial terms integrate to zero. Iterating C_t:H^s->H^(s+2) proves that P_t maps L^2 analytically into H^(2m). Sobolev embedding gives every fixed C^m norm.

For real parameters E_t is an isometry onto a C_t-invariant space. Thus its compressed inverse D=E_t^*C_tE_t is invertible and B=D^(-1)-2I is precisely E_t^*A_tE_t-I. Expressions using the parameter-dependent adjoint here are real analytic; their holomorphic extensions use the transpose of the real coefficients. They are not assertions that a complex adjoint depends holomorphically on nonreal t. Equation (3.7) follows exactly.

## Sections 4–5: complete shape derivative and rank

Differentiating the physical frame equation yields (4.1). On compact interior subsets this is the ordinary Eulerian derivative; the material chain rule extends its boundary trace smoothly and gives -V dot nu times partial_nu phi_i. Green's identity with zero boundary phi_k yields the plus boundary term integral w_i partial_nu phi_k, hence the minus Hadamard formula in (4.2).

On the inner shell nu=-theta, V dot nu=-h_a, and partial_nu phi_i=-kappa_a theta_i/sqrt(H). The squared derivative product therefore leaves the positive inner term in (4.3). At the outer shell the sign is negative. The full off-diagonal calculation agrees with (4.4): q_2 gives plus/minus 8pi/15 on the first two diagonals, and q_3,q_4,q_5 give 8pi/15 on their corresponding mixed entry. The constant column is (4pi/3,4pi/3,0,0,0). Its determinant is nonzero exactly.

Green's identity applied to the actual W_1 proves B'_epsilon c_0=0. Because B'_epsilon is real and c_0=sqrt(H)(e_1+i e_2), its first two columns vanish separately. Symmetry then eliminates the five entries selected for the nonlinear equations. No conclusion about its third diagonal is needed.

## Sections 6–7: preselected moving plane and exact derivative matching

At alpha=0 the frame field with coefficients c_0 has differentiated Helmholtz forcing Phi B'_epsilon c_0=0. Its boundary derivative equals that of W_1. Their difference is therefore a smooth zero-Dirichlet Helmholtz solution, hence belongs to the already established complexified three-dimensional kernel. This proves existence and uniqueness of c_1 before any IFT is solved.

Writing the physical frame field as [J_t^(-1/2)E_t c_0] composed with T_t^(-1) gives

    w_frame = E'_epsilon c_0 - (div V)U_0/2 - V dot grad U_0.

Thus the Jacobian term in (6.3) is necessary and has the correct sign. The formula for c_1 incorporates it rather than incorrectly matching only a material derivative.

The real and imaginary parts of c_0+epsilon c_1 stay independent. Gram–Schmidt has strictly positive normalization factors near zero, so produces an analytic O(epsilon) in SO(3), with O(0)=I. Its first plane contains exactly these two coefficient vectors.

O is preselected and independent of alpha. At the origin every O derivative in differentiating O^TBO multiplies B(0)=0. Therefore F_alpha is exactly the invertible moment matrix, and F_epsilon=0. The analytic IFT gives alpha(0)=0 and alpha'(0)=0.

Vanishing of the five specified entries of the symmetric transformed matrix makes it diag(0,0,beta). Both coefficient vectors in the transported first plane are annihilated exactly. Therefore Bc=0 for all sufficiently small real epsilon, even when beta=0. The constructed physical field is consequently an actual eigenfunction at 1 with both boundary components zero.

Since alpha'(0)=0, its first frame derivative is exactly the one used in defining c_1. The additional coefficient derivative contributes Phi c_1, so the Eulerian derivative is w_frame+Phi c_1=W_1. Arbitrary third-coordinate components are genuinely handled by the moving plane. Keeping the plane fixed and merely adding c_1 would not provide this conclusion.

## Section 8: regularity and geometric scope

The actual pullback is J_t^(-1/2)E_t c(epsilon), so it is analytic in each fixed Sobolev and C^m norm. On any compact subset of the base open annulus, inverse coordinate composition and the preceding strong regularity give the asserted Eulerian derivative in each C^m norm. The constant-coefficient elliptic equation supplies spatial analyticity in the physical open annulus; elliptic boundary regularity gives smooth closure. Compactness and the original positive radial gap ensure positive nested analytic graphs. Their enclosed star-shaped domains have connected individual exteriors.

No part of this reasoning extends the field to a full obstacle exterior, assigns an incident/radiating split at nonzero epsilon, proves a uniform exterior collar, preserves frozen second or higher coefficients, or reaches epsilon=1.

## Which appended sources carry the main theorem

The essential canonical carrying input is the complete first-order construction of X,Y,V_p and the real full-sphere traces, including its genuine finite certificate and its infinite inverse/tail argument. The A1 estimate and elementary full Hankel bounds then give the needed A2 outgoing coefficient estimate and actual inward collar. The relation W_1=W_p-U_0 is an explicit identity and the derivative convention of the interpolation path.

The main Section 2 independently reconstructs its all-degree spectral cluster. Main Sections 3–7 independently construct the spectral frame and nonlinear correction. The higher curved-incidence finite-order results, the nonlinear entire-angular countertests, the linear interpolation diagnostic, the reflected-sector symbol theorem, the outgoing paired-block sufficiency theorem, and physical two-jet equivalence are not needed to deduce this new annular theorem from the stated seed. Their independent correctness should not be silently promoted by this helper's scoped finding. Conversely an unreviewed unrelated historical assertion is not a missing implication in Sections 2–8.

The El Soufi–Ilias paper is cited by the author for one-parameter context and agreement with the matrix form; the derivation here does not use it to infer multi-parameter eigenvector analyticity. Primary reference verification is being handled by the root and is not claimed completed by this helper.

## Reproducibility

Reconstruct the equations in the order above from the first nine sections of the preserved prompt. Check the exact finite moment integrals directly, derive the scalar Q recurrence from the radial ODE, and use the stated functional-calculus and elliptic inverse identities on the explicitly fixed domains. No numerical experiment, model consensus, prior status, or extra existence hypothesis enters this helper review. Findings were appended to this run's `statement_checks` memory with helper tags.

No first unsupported implication was identified within the delegated main Sections 2–8. Root adjudication and independent checks of the actual canonical seed and cited primary sources determine the complete submission verdict.
