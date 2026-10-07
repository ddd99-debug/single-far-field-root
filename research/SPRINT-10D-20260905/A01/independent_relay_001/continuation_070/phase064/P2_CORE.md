# Complete proof of I-III, with a conditional original-plane interpretation

## 0. Dependencies and conventions

The appended EXACT complete request1 statement/proof contains the old annular spectral proof, full shape-form/Riesz construction and real Hadamard formula, actual scattering and Green foundations, and matching/constant-phase arguments. No accepted verdict is a premise. Only those carrying statements are used here; the three-room design and its control-cost conclusion are not reused. The following supplies every NEW argument, including the spectral correction and source singularity explicitly.

Normals on B point out of its solid. Eigenfunctions in E are normalized in the physical shell L2 space and real. The exact small-epsilon base has complete dimension2 and positive spectral separation for each fixed epsilon. Smooth pullbacks of its e_x,e_y, and of their outer normal derivatives with every fixed finite derivative, converge after scaling to the radial l=1 x,y basis on the round annulus. Both eigenfunctions and normal derivatives are horizontally even. Their x parities are e_x,g_x odd and e_y,g_y even. These follow from the exact D4 and horizontal symmetries and the real vector representation, not merely first eigenvalue jets. The small-epsilon convergence is established by the full Riesz frame, not an approximate mode.

Coordinates align d with e3 by a real rotation. L=sqrt(lambda_ref)/k fixes the actual original eigenvalue k^2. The physical incident p remains coefficient one; an auxiliary Green function does not replace p. Dirichlet kernels use (Delta+k^2)G=-delta and free singularity exp(ik|x-y|)/(4pi|x-y|).

## 1. Full smooth divisibility and the auxiliary fields

Parametrize the analytic outer radial surface by n in S2. The pullback of g_x is odd under n1 to -n1. On a coordinate chart intersecting n1=0 use coordinates (u,sigma) with u=n1. Then

             g_x(u,sigma)/u = integral_0^1 partial_u g_x(tu,sigma) dt.

This gives a smooth quotient including u=0. Full C1 convergence to b n1, with nonzero real b equal to the physical radial endpoint derivative, shows that this quotient is uniformly close to b. Away from n1=0 ordinary division and a finite chart cover apply. Thus g_x=n1 b_epsilon with b_epsilon smooth nowhere zero. At the limiting radial Dirichlet root b is nonzero by the radial ODE uniqueness. The physical scaling has finite positive limit and does not change nonvanishing. The same conclusion is valid for the real analytic trace; no division by arbitrary critical zeros is attempted.

For y outside A, construct G_A as the free outgoing fundamental solution plus the unique outgoing homogeneous field whose whole A trace is its negative. In a neighborhood of y the second term is analytic. For each orthogonal reflection R preserving the ball, uniqueness of this exterior problem gives G_A(Rx,Ry)=G_A(x,y). Consequently W is odd under both R_x and R_z, zero on all of boundary A, homogeneous on a neighborhood of the closed shell and outgoing at infinity away from its four distinct poles. Its leading singularity at p_j has the stated nonzero real coefficient +/-1/(4pi|x-p_j|); all other pole terms and the A-response are smooth there. The imaginary fundamental part sin(kr)/(4pi r) is analytic at r=0, so h_I has no pole delta. The real part h_R retains a genuine singularity; neither is silently discarded.

h_R restricted to the outer surface is x-odd, hence is n1 times a smooth real function by the same division formula. Therefore rho=-h_R/g_x is globally smooth, x-even, and z-odd. It is not identically zero: if h_R vanished on B, then h_R|Omega would belong to E. That space is z-even, whereas h_R is z-odd, so it would vanish on Omega. Unique continuation in R3 minus (closure A and the finite pole set), which is connected, would give zero near a pole, a contradiction. The same observation will also apply to W. No pole lies on an old wall.

## 2. Full exact spectral correction at fixed positive epsilon

Use smooth normal graphs over boundary B, fixing A, with graph height

        s rho + alpha_0 q_0 + alpha_1 q_1 + alpha_2 q_2,
        q_0=1, q_1=n1^2-n2^2, q_2=2n1 n2,

where q_j are pulled back to the old radial surface and are all z-even. This is a genuine finite-parameter analytic deformation; for small parameters its compact wall remains embedded and separated from A. Ambient collar diffeomorphisms, identity near A and outside a fixed compact set, preserve connected shell/exterior topology and all admissibility.

Pull back the actual Dirichlet quadratic forms and mass forms to the fixed shell. The mass square-root conjugation gives an analytic operator family with fixed form domain. Fix a spectral circle containing exactly the old double eigenvalue and no other spectrum; it is possible at this fixed positive epsilon. The resolvent construction and its analytic perturbation on that circle give a rank2 Riesz projection. Apply it to the old real basis and normalize by the analytic inverse square-root of its bilinear Gram matrix, using transpose rather than complex conjugation in the holomorphic extension. For real parameters this is an orthonormal real frame. Compressing the actual operator gives a symmetric2x2 matrix H(s,alpha), with H(0,0)=k^2 I. All quantities use the complete spectral subspace; no discarded mode can create a hidden eigenvalue at k^2 because the original circle has rank2 and remains so.

At the multiple eigenvalue the derivative in a normal velocity f is the full Hadamard matrix

                    (D_f H)_ij = - integral_boundaryB f g_i g_j dS.

The derivation, including mass transport, is in the complete appended proof. At the spherical limit the three q_j matrices, up to the same nonzero factor, are

 (4pi/3) I,
 (8pi/15) diag(1,-1),
 (8pi/15) [[0,1],[1,0]].

Indeed integral n1^2=4pi/3, integral n1^4=4pi/5 and integral n1^2 n2^2=4pi/15. The endpoint derivative and radius-area factors are nonzero. Full convergence of g_i, area and the transported q_j shows that their matrices remain a real basis of Sym2 for sufficiently small fixed epsilon. Thus the real Jacobian of the three entries of H-k^2 I with respect to alpha is invertible. The real analytic implicit function theorem gives unique alpha(s) with H(s,alpha(s))=k^2 I. This is exact multiplicity and fixed value, not a parameter count.

Each g_i g_j is z-even and rho is z-odd, and the surface measure is invariant. Therefore D_rho H=0 and alpha'(0)=0. Choose the collar pullback equivariantly under R_z: the geometry at (-s,alpha) is the reflection of that at(s,alpha). Projection from the original z-even basis and bilinear Gram normalization give H(-s,alpha)=H(s,alpha). Uniqueness in the IFT implies alpha(-s)=alpha(s). The same construction of the frame yields, in physical coordinates on common subdomains,

                    e_x(-s,R_z x)=e_x(s,x).

The Eulerian derivative h=partial_s e_x(s)|_0 exists smoothly on the shell and up to its fixed walls. It is z-odd, satisfies (Delta+k^2)h=0 since the eigenvalue is EXACTLY fixed, has zero trace on A, and has trace -rho g_x=h_R on B. The difference h-h_R is in the COMPLETE E. It is z-odd whereas E is z-even, hence zero. This proves the exact first derivative assertion on the full shell. It also removes any unnoticed multiple-eigenvalue gauge term.

## 3. The precise pole-continuation obstruction

Suppose V as in II existed, with a holomorphic H^2_loc(V)-valued family f_s satisfying (Delta+k^2)f_s=0 there, agreeing with e_x(s) on a fixed inner collar. Its derivative f'_0 is an H^2_loc homogeneous solution on V and agrees with h_R on that collar by section2. Remove the finite pole set from V. A connected open subset of R3 remains path connected after deleting finitely many points: a compact polygonal path can be perturbed in small balls around those points. Unique continuation therefore implies f'_0=h_R throughout V minus its contained poles. At a contained pole h_R has a nonzero1/r singularity, while elliptic regularity makes f'_0 smooth across it. Contradiction. This argument concerns differentiation of a genuinely holomorphic full extension. It does not infer any pole of f_s at positive s from its derivative, and does not infer a uniform continuation domain from real-parameter analyticity alone.

## 4. Whole real-wall obstruction for the outgoing quadrature

Let c_x,c_y be real-linearly independent complex numbers, equivalently Im(conj(c_x)c_y) is nonzero. Suppose (1) held for a real smooth r. Write r_ref(x)=r(R_x x). Evaluating(1) at R_x x, and using the exact parities W_ref=-W, g_x,ref=-g_x, g_y,ref=g_y, gives

          c_x g_x(r-r_ref)+c_y g_y(r+r_ref)=0

on the whole B boundary. Both real factors multiplying c_x,c_y must vanish. The sets g_x!=0 and g_y!=0 are open and dense. To justify density, if one normal trace vanished on an open boundary patch, that eigenfunction has both zero Dirichlet and normal Cauchy data there. Extend it by zero across a small patch; the two zero traces make the distributional Helmholtz equation homogeneous, without a single or double layer. Interior regularity and unique continuation force it to vanish in the connected shell, contradiction. Thus neither zero set has interior, and the intersection of the two open dense nonzero sets is dense. On it r-r_ref=r+r_ref=0, so r=0; continuity gives r=0 on all of B. Then W has zero B trace. It already has zero A trace, so its shell restriction belongs to the complexification of E and is z-even. It is z-odd, hence zero there, contradicting its poles by unique continuation. This proves(1) impossible. A nonzero complex scalar multiple of W retains the same parities and nonzero pole, so the same proof applies.

Nothing here prescribes a normal velocity separately at different phases or cancels only a projection. The obstruction is precisely at the complete complex Dirichlet trace. Adding another outgoing field may change its parity or trace and is not covered by this test.

## 5. Conditional actual-unit-plane interpretation and all sources

For any original sound-soft obstacle D with connected exterior, U_D=p+u_D^s with u_D^s outgoing cannot have constant complex phase on an open fluid subset. If exp(-i theta)U_D were real there, its imaginary part is a real Helmholtz solution; unique continuation in the ACTUAL connected exterior would make it zero everywhere. But at infinity U_D=exp(ik x3)+O(1/|x|), so at sequences tending to infinity with kx3-theta congruent to pi/2 it has imaginary part tending1. This is a contradiction. Hence at any hypothetical match in this two-dimensional real E, c_x,c_y must be real-linearly independent; neither an auxiliary incident wave nor a changed plane coefficient is allowed.

For an actual smooth fixed-plane shape family of B union C, differentiating U_s(x+s r nu_B+o(s))=0 on the moving B wall yields w=-r partial_nuB U on ALL of B. The derivative of the fixed incident wave as a function on fixed fluid coordinates is zero, so w is an outgoing homogeneous shape correction there. Each C wall has its own separately forced trace -r_C partial_nuC U. These walls and responses are retained. At an exact match, the smooth gluing of the shell eigenfield to U_(B union C) includes both Cauchy traces, giving partial_nuB U=c_x g_x+c_y g_y. Thus W, if all its poles are inside C, would have to satisfy(1) to be that shape derivative. Section4 excludes it before any claim about solvability of the additional C conditions. No field in inaccessible C is identified with a physical field, and no source is erased by a moment. At positive spectral s a physical counterpart has not been constructed.

Finally, a real homogeneous h_R on a connected actual exterior cannot equal a nonzero outgoing correction on an open subset and hence everywhere. A real outgoing solution is zero: its flux Im integral over a large sphere of conjugate(h_R) partial_r h_R is exactly zero, whereas the outgoing far expansion gives k||h_R^infinity||^2; Rellich then gives zero. A nonzero constant complex multiple is handled by dividing the outgoing correction by that constant. If the domain contains the shell and the poles lie in solids, h_R is nonzero on the shell as proved above. This rules out that simpler repair, not arbitrary phase-independent physical fields.

## 6. Downstream scope and literature

The construction establishes that the particular all-order angular grading in A-B cannot simply be assumed for every real local exact-doublet branch: one real spectral tangent already has the stated singular-continuation obstruction. It does not prove that all corrected positive-parameter fields fail continuation, or that they realize a match. The direct attempt to supply its outgoing quadrature fails under any real target-wall velocity for independent physical phases. The remaining arrow is a different complete pair of shell derivatives and additional outgoing response obeying the same real wall velocity plus every common-wall trace. No bounded inverse, nonlinear exactification or physical base point is supplied.

The targeted native search returned four off-topic thermoelastic/Cauchy-regularization/graph/Maxwell records; none is a dependency. The primary spectral reference already fully read in this stage, Haddad--Montenegro arXiv1505.02453v1, treats a simple first-variation root and is contextual only; it does not replace the exact rank2 correction just supplied. All carrying annular, outgoing, matching and spectral-form proofs are appended in full. Classical unique continuation, elliptic regularity and the outgoing uniqueness arguments are used at the same exact physical scope and supplemented above where a pole, boundary extension or real phase could otherwise introduce a gap. No global originality claim is made.
