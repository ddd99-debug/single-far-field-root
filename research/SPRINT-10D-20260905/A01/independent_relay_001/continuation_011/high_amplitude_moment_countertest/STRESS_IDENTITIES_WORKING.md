# Actual derived identities and the first sign failure

This working record saves the complete currently derived mechanism before final packaging. All normals nu point from the obstacle into the exterior. Put P=|partial_nu U|^2/2. The actual original incident is p=exp(ikd·x), with k>0 and real unit d fixed.

## Local tensor and boundary source

For a complex Helmholtz field set

    T_ij=Re(partial_i U partial_j conjugate(U))
          -(1/2)(|grad U|^2-k^2|U|^2) delta_ij.

Differentiating shows partial_j T_ij=0: the differentiated gradient-energy term cancels the Hessian term, while Delta conjugate(U)=-k^2 conjugate(U) cancels the differentiated mass term. At a smooth whole Dirichlet boundary, grad U=q nu, hence

    T=|q|^2(nu tensor nu-I/2),  T nu=P nu.

The zero extension of T therefore has distributional divergence P nu dS. The sign is positive because grad(1_G)=nu dS. Equivalently, integration by parts in G uses the normal -nu and gives that same sign.

For two physical equal-data fields, their tensors agree outside a containing ball by Rellich. Consequently S=1_G1 T_1-1_G2 T_2 is compactly supported and

    div S=P_1 nu_1 dS_1-P_2 nu_2 dS_2.

Testing against constants and linear vector fields is legitimate after a cutoff equal to one on this compact support. It gives

    integral P_1 nu_1 = integral P_2 nu_2,
    integral P_1 x_j nu_1i - integral P_2 x_j nu_2i = -integral S_ij.

S is symmetric, so the pressure torques agree as well. The first moment is NOT forced to vanish by compact support. That would require div S=0, which is not the actual distribution equation.

## Exact energy reduction of every first-moment entry

Let W_i be the zero extension of U_i and choose a ball containing both obstacles and the tensor-difference support. Integrating the actual Helmholtz energy separately over B_R\closure(D_i), the complete inner Dirichlet data leave only the outer term Re integral U_i bar(partial_r U_i), which is identical for the two fields. Therefore

    integral (|grad W_1|^2-|grad W_2|^2)
       =k^2 integral (|W_1|^2-|W_2|^2)=k^2 M.

All differences are compactly supported; divergent individual whole-space integrals are not subtracted. Define the finite real symmetric matrix

    K_ij=integral Re(partial_i W_1 partial_j bar(W_1)
                    -partial_i W_2 partial_j bar(W_2)).

Then integral S=K exactly. In particular, for every origin c,

    integral P_1 (x-c) tensor nu_1 - integral P_2 (x-c) tensor nu_2=-K,
    integral P_1 (x-c)·nu_1 - integral P_2 (x-c)·nu_2=-k^2 M.

The orientation of the displayed tensor can be transposed without changing the result because K is symmetric. These identities include all constant affine multipliers.

## Nested pair: positive mass and a positive definite pressure-moment increment

If closure(D_1) is contained in D_2, then the connected exterior G_2 is contained in G_1 and the two physical fields agree there. Let Omega=D_2\closure(D_1). Its whole inner and outer Dirichlet traces vanish for U_1. Thus

    M=integral_Omega |U_1|^2>0,
    K=integral_Omega Re(grad U_1 tensor grad bar(U_1)).

K is positive definite. If e^T K e=0 for a nonzero real e, then the compact H^1 zero extension of U_1|Omega has distributional derivative in the e direction zero. It is constant along almost every e-parallel line and compactly supported, hence zero; unique continuation contradicts the fixed-plane field. Consequently

    pressure first moment on outer boundary minus inner boundary = K >0,
    trace K=k^2 M>0.

This is exactly the Pohozaev sign for a Dirichlet annular eigenfunction. It is not a contradiction. The same argument extends to nested closures with contacts if the compact difference W_1-W_2 is used directly instead of assigning a smooth boundary to Omega; this extension must be stated and proved explicitly in the final text if retained.

## A genuine fixed-plane failure of constant positive-matrix stress positivity

For any nonzero positive semidefinite real symmetric matrix A,

    T:A=|q|^2(nu^T A nu-tr(A)/2) at the boundary.

Choose a unit eigenvector e for the smallest eigenvalue. Since lambda_min<=tr(A)/3<tr(A)/2, the bracket is strictly negative near a boundary support point with outward normal e. Such a point exists by maximizing x·e over the compact closure of a nonempty obstacle. The normal derivative q cannot vanish on an entire boundary patch: zero value and zero normal derivative permit zero extension as a Helmholtz solution locally, followed by unique continuation. Therefore there is a boundary point in this normal neighborhood with q nonzero, and T:A<0 there. Smoothness up to the boundary gives a nonempty adjacent open exterior set with the same strict sign.

At infinity T=k^2 d tensor d+O(1/r), hence T:A tends to k^2 d^T A d. If this number is positive, T:A also has a positive open exterior region. In particular A=d tensor d proves that T_dd changes sign for every nonempty admissible physical sound-soft obstacle, with the exact original plane incidence. This is a stress assertion, not the old current-backflow assertion.

## Exact force normalization, derived without an oscillatory truncation

Let the outgoing far field convention be s(r theta)=e^(ikr)F(theta)/r+O(r^-2). For a containing sphere define

    J=int [s partial_nu bar(p)-bar(p) partial_nu s] dS=4pi F(d).

The equality is the far-field limit of exterior Green representation with the sphere normal pointing outward from its ball. For cross stress T(p+s)-T(p)-T(s), a closed-surface integration-by-parts identity gives

    int T_cross nu_i
       =Re int [partial_i p partial_nu bar(s)-bar(s) partial_nu partial_i p]
       =-4pi k Im F(d) d_i.

One elementary derivation of the first equality uses A_j=bar(s) partial_j p and

    int [nu_j partial_i A_j-nu_i partial_j A_j]=0,

which follows by extending A smoothly inside the sphere and commuting mixed derivatives in the divergence theorem. Thus it does not neglect order-1 terms in a stationary-phase integral. The incident self-stress has zero net flux; the outgoing self-stress has flux k^2 int theta |F|^2. Therefore

    int P nu=k^2 int theta |F|^2-4pi k Im F(d) d.

The actual whole Dirichlet condition also gives the current identity

    0=k int |F|^2-4pi Im F(d).

Combining them yields

    int P nu=k^2 int (theta-d)|F(theta)|^2 dS.

Its dot product with d is strictly negative for a nonempty physical obstacle: if F vanished identically, Rellich would give U=p throughout its connected exterior, contradicting p nonzero on the complete obstacle boundary. A nonzero continuous F is nonzero on an open angular set not confined to theta=d. The vector sign convention is for T nu as specified, not a borrowed mechanical-force convention.

Equal full far fields make these complete forces equal. They do not make their first moments equal, and they do not change the exact nested positive-definite moment increment above.

## Exact annular compatibility countertest in progress

For a=alpha/k, b=beta/k, alpha and beta the first two positive roots of j_1, use the common entire field U=j_1(kr)(theta_x+i theta_y) and the two concentric balls. Each full sphere is Dirichlet, both exteriors are connected, and both scattered fields are identically zero relative to this common entire incident. This is not the original plane incidence. At radius R let kappa_R=k j_1'(kR)=k cos(kR). The complete pressure first-moment matrix is

    B_R=(4pi/15) R^3 kappa_R^2 diag(2,2,1).

Because R^3 kappa_R^2=k^2 R^3/(1+k^2 R^2) strictly increases with R, B_b-B_a is positive definite. The mass is

    M=(4pi/(3k^2))[b^3 kappa_b^2-a^3 kappa_a^2],

so trace(B_b-B_a)=k^2 M exactly. Both force and torque vanish. Thus every nested compact-difference stress, energy and first-moment identity above is satisfied with strictly positive mass and complete zero boundaries. This refutes only an attempted contradiction derived from those identities alone; it cannot be promoted to an original physical pair because its incident is not the prescribed plane.

No further order, sign, or original pair conclusion is currently proved by these computations.
