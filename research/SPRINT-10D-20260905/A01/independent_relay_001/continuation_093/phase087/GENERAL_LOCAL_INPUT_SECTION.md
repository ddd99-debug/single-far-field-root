# General local analytic input section: complete C093 extension argument

AUTHOR_PROOF, pending full independent reconstruction. This file extends the actual phase021 C,N,R,J,K proof reproduced in references/native_phase021_scope/P.md. It does not inherit that verdict. The original problem remains UNRESOLVED until the entire physical torus return and this extension are independently verified. The exact native copy is hash-bound locally; root-pinned publication binding has been requested.

## 1. Statement and parameter space

Use the exact normalized phase021 base spheres a,b, compact parameter cylinder lambda=(u,chi), u in [0.08,0.09], chi modulo2pi, fixed v=0.1, base incidence q0(lambda), and controls Q1(lambda),Q2(lambda). All are precisely defined in the full carrying proof C and K. Set k=1,d=e_z only by the original permitted scaling/rotation; final reconstruction returns to the fixed original k,d and coefficient-one plane.

There is a real Banach space X of complex-valued axisymmetric LOCAL analytic Helmholtz solutions on a fixed complex neighborhood of the whole central configuration, and a uniform rho0>0, such that every g with ||g-q0(lambda)||_X<rho0 has a continuous selected quadruple (A(g,lambda),B(g,lambda),c(g,lambda),w(g,lambda)). A and B are distinct strictly nested analytic deformations of the two spheres, on one common positive meridian annulus. c is real two-dimensional. w is the ACTUAL outgoing solution outside A with trace -(g+c.Q) on its whole boundary. On the whole boundary of B, g+c.Q+w=0. The local field g+c.Q solves Helmholtz on a neighborhood of the closed shell and A; no globally entire extension of g is asserted or needed. The output w is globally outgoing on the true exterior of A, because it is defined by the usual exterior Dirichlet problem from the local boundary datum.

Outputs depend continuously on g and lambda in X and in fixed smaller analytic geometry norms and all fixed-sphere Cauchy norms. Bounds are uniform on the compact cylinder and on a sufficiently small X-ball. When g=(1-t)q0(lambda)+t p, the first actual projected correction gives c^(0)=t C(u)(cos chi,sin chi)+O(t^2), and all later control corrections sum to O(t^2); hence the limiting c has the same expansion and boundary winding signs. No continuous selection of zeros of c is claimed.

## 2. A concrete Banach input space

Let H_l(x)=r^l P_l(z/r), the zonal homogeneous harmonic polynomial, defined polynomially also at complex r=0. Set psi_l(x)=(2l+1)!! k^(-l) j_l(kr)P_l(z/r), interpreted by its entire power series. Every regular axisymmetric Helmholtz germ has a unique expansion sum a_l psi_l. Uniqueness follows by taking the lowest nonzero homogeneous harmonic Taylor component; the Helmholtz equation recursively fixes all radial descendants of that component.

Choose L sufficiently large compared with every complex spatial argument in the fixed initial meridian annulus and every complex-rotated embedding used in C,N,R,J,K. Define X_L by sum |a_l| L^l<infinity, viewed as a REAL Banach space. On any fixed complex ball |x|<=M with 3M<L, the polynomial coefficient bound |H_l(x)|<=(3M)^l and the Bessel radial series bound <=exp(k M) imply uniform absolute convergence, together with any fixed number of derivatives on smaller balls. Thus the X_L norm controls all derivatives needed in J, with constants independent of angular frequency and of g in the ball.

Conversely, if a regular axisymmetric Helmholtz function is holomorphic and bounded by M0 on a sufficiently larger complex ball, its coefficients satisfy a geometric bound. One direct proof evaluates at x=i r theta, theta real unit: psi_l(i r theta)=i^l r^l b_l(kr)P_l(theta_z), where b_l is the positive modified-spherical-Bessel series with b_l>=1. Legendre orthogonality gives |a_l| r^l b_l <=(2l+1)M0 (the weaker polynomial bound suffices). Choosing r>2L therefore bounds its X_(2L) norm by C M0. No division by a real Bessel zero is used. The expansion on the imaginary sphere follows first for small r from the Taylor series and then by analytic continuation within the complex ball. Exact projections onto l<=N have norm<=1 in X_L and tail <=2^(-N-1)||g||_(X_(2L)). Consequently bounded sets in X_(2L) are relatively compact in X_L.

## 3. What the old proof actually uses from the incidence

The finite-span phrase in old R and J is an input restriction of their stated theorem. It is not replaced by an inherited verdict. Inspecting the complete equations, the incidence appears only through:
(a) values and finitely many derivatives of g on the inner and outer complex-rotated embeddings;
(b) the actual outgoing solution with whole inner trace -g;
(c) local Helmholtz validity in the shell for the exact Green flux identity;
(d) additive real increments d1 Q1+d2 Q2.
No equation in the iteration evaluates g at infinity, uses its incoming angular spectrum, or uses a finite-dimensional inverse on g. The only inverted finite-dimensional matrix is the fixed two-control obstruction matrix supplied by the real-wall equation, not an inverse on the incidence space.

These four uses remain valid for X_L. Item(a) follows from Section2, with a fixed positive complex spatial margin. Item(b) is the actual outgoing Dirichlet solution map, already proved uniformly in N on the small geometry neighborhood, from its boundary trace; its norm is linear in the trace and hence bounded by ||g||_X. Item(c) is local and uses real k and both complete true shell boundaries; it does not require the total field to be outgoing. Item(d) is unchanged and Q_j belong to X_L.

## 4. Uniform normal bounds and the actual projected inverse

N's exact angular-weight operator proof concerns outgoing propagation E_(Phi,Q), independent of the incidence. Its uniform outgoing inverse, same-weight DtN bounds, complex rotation covariance, complete radial Green estimate and the normalized transfer operator therefore remain exactly as proved there. They are reproduced in the complete dependency, not assumed from a verdict.

J1--J2 give the finite-derivative estimates for the actual DtN and normal multipliers. The one place where J says that the finite incident span has uniformly bounded complex-composition norms is now replaced by Section2: g and all its required derivatives are uniformly bounded on one fixed spatial compact with a positive margin. The same estimate is linear and continuous in ||g-q0||_X. Thus the actual c_a,c_b are close to the same base normals in the exact A_sigma^(p+3), A_H^(p+3) spaces. The real combination R c_b remains bounded away from zero; no division by the complex q itself occurs. The corrected fixed-disk pole argument in K Section2 is retained, as is the corrected Xi derivative domain H-3delta.

The full projected real operator R8 is consequently the SAME small operator-norm perturbation of C's all-mode inverse. Its inverse is uniformly bounded and norm-continuous in g,Phi,Q,lambda by the resolvent identity. It yields real whole-wall corrections and the two real incidence increments for every complete residual in the stated output space. No angular truncation, arbitrary complex wall loading or pointwise normal division is introduced.

## 5. Uniform nonlinear iteration for a local analytic input

Fix the same initial positive annulus and margins as K, uniformly in lambda. Begin with the two base spheres and the chosen g. The actual residual F0=g|_b-E g|_a equals (g-q0)|_b-E(g-q0)|_a, so its complete A_H^p norm e0<=C||g-q0||_X. This estimate uses Section2 and N, not a formal jet.

At each step solve the actual inner outgoing Dirichlet problem, apply the actual projected inverse R, construct the complete real conformal correction J3, and add the returned real controls to g. The incident correction remains in span{Q1,Q2}; the initial local analytic part g stays fixed. Every iterate therefore still solves Helmholtz on the whole central shell. The complete transport/tangential residual and shell-flux constant elimination are unchanged.

The holomorphic geometry Taylor argument J uses only g evaluated on the fixed complex compact and the actual outgoing inverse. Section2 supplies a uniform bound in that compact, so the same estimates hold:
 e_(n+1)<=C delta_n^(-40)e_n^2,
 ||Phi_(n+1)-Phi_n||_(12,H_(n+1))<=C delta_n^(-15)e_n,
 |Q_(n+1)-Q_n|+|d_n|<=C e_n,
 delta_n=delta0 2^(-n-1), H_(n+1)=H_n-8delta_n.
All constants are uniform in lambda and in a sufficiently small X-ball. Choose rho0 so A e0<1/2 with the same A=C delta0^(-40)2^80. The exact scalar induction in J/K gives e_n<=A^(-1)2^(-40n)(A e0)^(2^n). The geometry/control sums converge and stay in the safe analytic neighborhood. Their limit has both complete zero walls, a positive limiting annulus, positive separation and connected own exteriors. The globally outgoing w is the limit of actual exterior solutions, by the same uniform inverse and fixed-sphere estimates. The local total field, not g alone, has zero traces.

Each finite step depends continuously on g in X and lambda, and the uniform superquadratic bounds make the limit continuous in every smaller stated output norm. This supplies an actual selected section without an assumed implicit-function theorem in an unspecified space. Uniform boundedness of w's Cauchy data on a fixed enclosing sphere follows from the actual exterior inverse, geometry safety and bounded boundary trace. For the special affine family, the initial complete mismatch is t e^(-i chi)(p|_b-E p|_a). The actual initial normals differ from their base values by O(t), and the inverse differs by O(t) in norm. The first projected control is therefore t C(u)(cos chi,sin chi)+O(t^2), with precisely the sign convention of K8. The first whole residual is O(t^2); the superquadratic estimate makes every subsequent control increment sum to O(t^2). This proves the stated limiting expansion directly, without identifying an unspecified choice of sections. The nonzero boundary determinant margins and winding argument from K then apply. The controls Q_j(lambda) vary continuously and periodically with lambda in one fixed finite regular-mode space; they are held fixed during each individual iteration.

## 6. Physical return boundary

This section theorem alone is AUXILIARY LOCAL-INCIDENCE structure. It is not a plane-wave counterpair. To return physically, one must solve g=U_C[p]+S_C[w(g)+c(g).Q] on the central neighborhood for the SAME actual finite common C and simultaneously c=0. At such a fixedpoint, the global field p+w+S_C[p+w] has coefficient-one plane incidence and zero on C and both central whole walls. The finite torus estimates and the coupled compact-degree argument are NEW separate carrying obligations; they must be completely supplied and independently checked before any original terminal conclusion.

## 7. Hostile checks and remaining review obligation

R=0 is not assumed at the start. The map is constructed near an auxiliary q0, not near a claimed physical plane root. The local g may have remote singularities outside the central complex compact; the outgoing w remains defined on its own true exterior from its boundary trace. No field is read in a solid. Real graph controls and both actual phases are retained. The infinite analytic norm is necessary: a merely smooth or H1/2 input does not meet this theorem. This extension does not authorize arbitrary rough shapes or uniform constants under degenerating geometry.

The first possible failure to audit is whether any unrecorded use of globally entire/finite-dimensional incidence occurs in the full N/R/J/K chain, especially exact-width normal bounds and nonlinear flux elimination. The complete old proof, including its correction, is therefore a mandatory dependency for both independent reviewers and fresh service. No acceptance is asserted here.
