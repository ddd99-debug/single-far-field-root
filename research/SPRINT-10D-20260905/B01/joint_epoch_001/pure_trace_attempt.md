# Direct pure-plane trace construction: substantive attempt and exact obstacles

This continues the unchanged terminal A/B problem after rejecting a fixed critical-width implementation. The incident wave is exactly p(x)=exp(ik x dot d), with coefficient one throughout this branch. Statements below are author derivations unless explicitly tied to an actual verifier file. No root of the full physical residual is claimed.

## Physical unknowns and the endpoint

Let D_- be a bounded smooth inner obstacle with connected exterior. Let Gamma_+ be a separately specified smooth closed boundary enclosing closure(D_-) strictly, and require that its enclosed bounded domain D_+ have connected exterior. Write U=U_(D_-,p) for the actual physical solution and

    R(D_-,Gamma_+)=U|Gamma_+.

If R=0, U restricted to the exterior of D_+ is its physical sound-soft solution for precisely the same plane wave: the PDE, radiation, boundary condition and exterior uniqueness apply. The far fields are then identical, and strict nesting makes the obstacles distinct. This is an E1 endpoint with purity already exact; it is a sufficient construction, not a reduction of all possible pairs to nesting.

The unknown is a zero of an actual complex trace on an entire smooth surface. A small trace, an isolated nodal curve or zeroing finitely many projections is insufficient.

## Derivative with the physical inner field retained

Take a differentiable smooth normal deformation of D_- with real normal speed h_-, and a differentiable normal motion of Gamma_+ with real speed h_+. Suppose the physical fields have the usual differentiability on fixed compact exterior subsets and the associated smooth material boundary traces. Under this explicit differentiability hypothesis, differentiating the Helmholtz equation and U_t(x+t h_-nu_-)=0 gives the outgoing Eulerian field V with

    (Delta+k^2)V=0 in G_(D_-),
    V|partial D_-=-h_- g_-,       g_-=partial_(nu_-)U.

Thus if E_- is the actual outgoing exterior Dirichlet solution operator and P_(-,+) its trace on Gamma_+, then

    DR[h_-,h_+]=-P_(-,+)(g_-h_-)+g_+h_+,
    g_+=partial_(nu_+)U|Gamma_+.                              (P1)

There is no incident variation, and g_+, g_- and P_(-,+) are evaluated at the actual current geometry. At nonzero R the second term is still present. It cannot be discarded as if the outer surface were already a zero boundary.

For completeness, standard forward differentiability is consistent with a concrete combined-potential representation. Put Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|) and choose a nonzero real coupling c. With outward normal on the inner obstacle, the physical scattered field has the representation

    u^s=(D_--i c S_-)phi,
    (1/2 I+K_--i c V_-)phi=-p|partial D_-.

The combined boundary operator is invertible for the smooth exterior Dirichlet problem. Pulling a smooth small deformation back to its reference surface gives the usual differentiable kernels and inverse-operator identity where their mapping hypotheses hold; differentiating the field away from that surface yields (P1). The current attempt does not use this observation as an analytic-scale inverse theorem. The cited forward shape-holomorphy paper, with its own explicitly recorded affine-family assumptions, is a method comparison. In this note the derivative formula is stated with its differentiability hypothesis so no unproved global chart theorem is hidden in it.

## Real-root elimination and the remaining operator

Choose a fixed unit phase used only for coordinates, and write the actual field as A+iB in those coordinates. If A=0 on Gamma_+ and c_+=partial_(nu_+)A is nowhere zero, the scalar implicit equation defines a nearby real-root surface. Differentiating that equation determines

    h_+=Re[P_(-,+)(g_-h_-)]/c_+.

The actual remaining derivative is

    L_ph h_-=-Im[P_(-,+)(g_-h_-)]
              +(partial_(nu_+)B/c_+) Re[P_(-,+)(g_-h_-)].      (P2)

The operator still transfers information between separated surfaces. Multiplication by the current derivative ratios and changes of the transfer operator are part of the actual derivative. The J14 theorem shows why substituting a seed operator at a frozen critical analytic gain is not justified, even for explicit spherical real-root states. J14 does not itself prove a failure of (P2) at an exact physical inner configuration, because its perturbed fields generally have nonzero inner imaginary residual. This distinction is retained.

For an actual correction operator T_n and current shape state x_n, the exact Taylor residual is

    R(x_n-T_n R(x_n))
      =(I-DR(x_n)T_n)R(x_n)
       +integral_0^1 [DR(x_n-s T_n R(x_n))-DR(x_n)]
                         (-T_n R(x_n)) ds.                    (P3)

This is just the fundamental theorem of calculus on a segment where the map is differentiable. The first term contains high-degree leakage and the actual geometry defect. It is not a spectral tail without a proved operator identity. No such identity or quantitative contraction estimate for the current pure trace has been obtained.

## Exact separation of pure fields from the old annular seed

Work in dimensionless variables, so k=1; physical radial derivatives below are obtained by multiplying by k after pullback. Let R>0 and let V be any genuine Helmholtz field on a neighborhood of the full closed exterior r>=R with V-p outgoing. Arbitrary infinite or distributed outgoing fields are allowed. Put psi_1=sqrt(3)mu and use normalized spherical measure. If f=<V(R,.),psi_1> and g=<partial_r V(R,.),psi_1>, define

    Lambda_R(V)=i R^2 [h_1(R)g-h_1'(R)f].                    (P4)

Angular projection of the actual PDE gives the degree-one radial ODE. Its radial solution is a_1 j_1(r)+b_1 h_1(r). The Wronskian j_1 h_1'-j_1' h_1=i/R^2 gives Lambda_R(V)=a_1. The plane-wave coefficient in the normalized basis is i sqrt(3) j_1(r): directly, (sqrt(3)/2) integral_(-1)^1 exp(ir mu)mu dmu=i sqrt(3) j_1(r). Outgoing additions have zero a_1. Consequently

    Lambda_R(V)=i sqrt(3).                                  (P5)

The saved auxiliary seed U_0=f_0+i v f_3P_3, with any fixed phase and amplitude, has zero degree-one coefficient. Thus Lambda_R(U_0)=0. Cauchy-Schwarz applied to (P4), with ||psi_1||=1, gives for E=V-U_0

    [||E(R,.)||_2^2+||partial_r E(R,.)||_2^2]^(1/2)
       >= sqrt(3)/(R^2 sqrt(|h_1(R)|^2+|h_1'(R)|^2)) >0.      (P6)

All norms here use the same normalized spherical area. No finite truncation is involved. This lower bound holds for every physical inner obstacle lying strictly inside this sphere, since its pure-plane field satisfies the stated full-exterior hypothesis. It does not require that the obstacle itself be a ball or that the outgoing field have finitely many sources.

This rules out one attempted E1/E2 connection: keep the geometry near the annular seed and approximate its actual collar field arbitrarily accurately by a pure-plane field through outgoing source control. Outgoing controls cannot change (P5). The obstruction is stronger than failure of one chosen finite-source ansatz, but it only excludes closeness to this fixed auxiliary field on a full enclosing Cauchy sphere.

## Hostile test of patching a nearly closed collar

Suppose C_n is a measurable cap on the sphere with normalized area alpha_n->0. Assume the error and its radial derivative tend to zero in L2 outside C_n, while their pointwise combined magnitude stays uniformly bounded by M on C_n. Then the full combined Cauchy L2 error tends to zero, because its square is bounded by the outside squared error plus M^2 alpha_n. This contradicts (P6).

More quantitatively, let c_R be the positive right side of (P6), let epsilon_n be the outside combined L2 norm, and let M_n be an upper bound for the inside combined pointwise magnitude. Necessarily

    M_n sqrt(alpha_n) >= sqrt(max(c_R^2-epsilon_n^2,0)).       (P7)

Thus a construction that approximates the auxiliary seed off a shrinking seam must retain a definite Cauchy error or lose uniform control at that seam. This is an exact hostile test of closing locally controlled patches, not proof against every possible pure-plane construction. A change of the target local field, an error that does not tend to zero, or geometries lacking the specified bounded Cauchy control falls outside it; those possibilities still require their own admissibility and convergence proof.

Ruland--Salo's linear Runge theorem does not contradict this test. Its proof varies outer Dirichlet data and uses connectedness of the complement of the target domain. A full annular neighborhood between inner and outer spheres disconnects that complement inside a larger ball. Moreover an arbitrary outer Dirichlet control is not an outgoing correction with a fixed incoming plane coefficient. In its improved estimate, extension to a larger domain moves a duality identity to an interior surface with stronger continuation control; it does not supply the missing physical control space here.

## Concrete pure starting pair and attempted correction

At the old radii a,b but with the actual pure-plane field of the inner ball, the exact expansion is

    U_a(r,mu)=sum_(l>=0) i^l sqrt(2l+1)
                [j_l(r)-j_l(a)h_l(r)/h_l(a)] psi_l(mu).

Its inner derivative coefficients are

    (g_a)_l=-i i^l sqrt(2l+1)/(a^2 h_l(a)),

by the Wronskian. The actual outer trace at b is nonzero already in degree one. Since b-a=2pi, direct substitution of

    j_1(r)=(sin r-r cos r)/r^2,
    y_1(r)=-(cos r+r sin r)/r^2

gives f_1(b)=(b-a)/(a^2 b^2), and hence

    |(U_a(b,.))_1|=sqrt(3)(b-a)/(b^2 sqrt(1+a^2)) >0.          (P8)

This is the actual pure-plane residual, not the old auxiliary residual. For radial graph velocities about this pair, the first correction equation is precisely

    -P_(a,b)(g_a h_a)+g_b h_b=-U_a(b,.),

with real h_a,h_b and g_b=partial_r U_a(b,.). An exploratory program was prepared to project this actual equation and inspect both retained and omitted residual modes. The initial NumPy implementation could not run because the available `python` lacks numpy; its exact error is preserved in pure_trace_probe.execution.json. No package was installed. A second standalone mathematical calculation, pure_trace_stdlib_probe.py, used built-in complex arithmetic, exact rational Legendre-product recurrences, and floating Gaussian elimination. Its actual results are saved in pure_trace_stdlib_probe.json. For retained shape degrees N=6,10,14,18,22, the selected mode residual was between roughly 3e-15 and 6e-14, but the omitted retained-mode norms were approximately 4.59,8.24,24.36,13.46,14.56 against initial total retained trace norm 0.9984. Recovered inner-velocity norms grew from about 1.6e4 to 1.1e21. These are floating diagnostics, with no interval arithmetic or certified infinite field tails. They do not prove a lower bound or nonexistence of an infinite correction. They show why the successful projected equations in this attempted pure Newton solve cannot be presented as an actual small physical correction.

The correction equation has not been solved in the infinite-dimensional physical shape class. Even an exact solution of this first equation would require a controlled finite displacement, recalculation of the current physical scattering field, treatment of its high-mode leakage and convergence of further corrections. It cannot be replaced by the already completed auxiliary first-order compatibility certificate.

## Boundary of this attempt and next executable step

The pure branch now has an actual residual, its complete conditional moving derivative, an exact positive residual at a concrete admissible starting pair, and a quantitative refutation of the proposed closed-collar/patching connection to the auxiliary seed. It has no exact nonlinear root, no convergent compact approximate-purity sequence, and no uniform correction range estimate.

The first unsupported implication is: the actual residual of a specified pure-plane inner obstacle on a specified enclosing real-root surface lies in a controllably invertible nonlinear phase range as both surfaces move. A real-root surface for the concrete starting ball pair has not been supplied either; (P1) is the operative full trace equation until such a surface is constructed. Any continuation must resolve this chart-existence issue before applying (P2).

The next mathematical action is to construct an actual pure-plane configuration with a specified enclosing real-zero surface and quantitative collar control, or solve the full complex equation (P1) directly on a new nonlocal configuration. The saved auxiliary seed cannot furnish that configuration by a small outgoing collar correction, by (P6). A proposed moving-range method must state its actual residual membership and sum its domain losses; the one-time diagonal isomorphism and forward shape holomorphy do not establish that implication.
