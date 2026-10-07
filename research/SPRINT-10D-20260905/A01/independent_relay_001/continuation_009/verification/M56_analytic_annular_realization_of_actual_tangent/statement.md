# Exact local spectral realization: statement

Let a<b be the first two positive zeros of j_1, let
Omega_0={a<|x|<b}, and put
U_0(r,theta)=j_1(r)(theta_x+i theta_y),
kappa_R=j_1'(R). All fields in this statement have wavenumber one.

Take the actual canonical first-order data from the complete retained
first-order/curved-incident proofs:

    p(x)=exp(ix_z), W_p=p+V_p,
    W_1=W_p-U_0,
    W_1(Rtheta)=-kappa_R(theta_x+i theta_y)f_R(theta), R=a,b.

The functions f_a,f_b are real-valued real analytic on the whole sphere;
W_1 is a smooth Helmholtz solution on a neighborhood of the closed
base annulus. More generally, the following theorem holds for any
f_a,f_b,W_1 satisfying these explicit seed hypotheses.

Define

    q_1=1, q_2=theta_x^2-theta_y^2, q_3=2theta_x theta_y,
    q_4=2theta_x theta_z, q_5=2theta_y theta_z.

There are epsilon_0>0 and real analytic real functions
alpha_j(epsilon), j=1,...,5, with alpha_j(0)=alpha_j'(0)=0,
such that the positive, strictly nested, real analytic graphs

    r_a=a+epsilon f_a+sum_j alpha_j(epsilon)q_j,
    r_b=b+epsilon f_b

bound a moving annulus Omega_epsilon having a complex Dirichlet
eigenfunction U_epsilon at the exact eigenvalue one. Specifically,

    (Delta+1)U_epsilon=0 in Omega_epsilon,
    U_epsilon=0 on BOTH ENTIRE boundary components,
    U_epsilon at epsilon=0 equals U_0,
    its Eulerian first derivative at zero equals W_1.

The real and imaginary parts of U_epsilon are linearly independent,
so the eigenvalue one has multiplicity at least two. The field is
smooth on the closed annulus and spatially analytic in its interior.
For the explicit radial diffeomorphism in PROOF.md, its pulled-back
field depends real analytically on epsilon in every fixed C^m norm.
The Eulerian derivative assertion holds in every C^m norm on each
compact subset of the base open annulus.

The five-parameter analytic implicit function theorem is justified
by the exact full Hadamard matrix, including the inward orientation
of the inner shell boundary. The complete spectral reduction uses
a real analytic rank-three Riesz frame, without assuming analytic
individual eigenvectors for a multi-parameter perturbation. Matching
the prescribed first field uses a preselected moving two-dimensional
real kernel plane; arbitrary changes of frame coefficients in a
fixed kernel plane would not suffice in general.

The enclosed radial balls are geometrically admissible smooth
one-sided obstacles with connected individual exteriors. This is
NOT an assertion that U_epsilon is a common physical exterior
field for those balls. It is defined here on the annulus and its
smooth closure only. No extension as a globally entire incident
field plus an outgoing field, exact far-field equality, incident
coefficient-one plane at nonzero epsilon, uniform external collar,
or continuation to epsilon=1 is asserted.

Only the first canonical tangent is preserved. Higher graph/field
coefficients may differ from the particular frozen M47/M48 choices.
The original fixed-plane uniqueness/counterexample Goal is unchanged.

Complete proof: PROOF.md.
Exact local dependencies and source scopes: SOURCE_MANIFEST.json.
No native verification has been requested by this author.

