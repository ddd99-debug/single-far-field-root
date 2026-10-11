# Full-shell positive-part and amplitude measures with the actual source remainder

Fix k>0 and d in the unit sphere S^2 before choosing two nonempty bounded
open subsets D_-,D_+ of R^3 with closure(D_-) compactly contained in D_+.
Each complete boundary Gamma_± is smooth, embedded and one-sided; each
material is path connected, and each complete boundary and own exterior
G_±=R^3 minus closure(D_±) is connected. Use the single incident field
p(x)=exp(ik d.x) with coefficient one. Let U_±=p+s_± solve
(Delta+k^2)U_±=0 in G_±, vanish on Gamma_±, and have outgoing s_±.
Suppose their full complex far fields agree, in the convention
s_±(R theta)=exp(ikR)F_far(theta)/(4pi R)+O(R^-2).

Set Omega=D_+ minus closure(D_-), U=U_-, and
q=partial_nu- U, r=partial_nu+ U on the respective complete walls.
The normals nu_± point out of their materials; the shell-outward normal
is n=-nu_- at Gamma_- and n=nu_+ at Gamma_+. Fact ccec61f8b1a236b2
supplies the actual common smooth field on closure(Omega), with U=0
on both walls. Set Phi_k(z)=exp(ik|z|)/(4pi|z|) and
L_-(x)=integral_Gamma- Phi_k(x-y)q(y)dS_y,
L_+(x)=integral_Gamma+ Phi_k(x-y)r(y)dS_y.
All surface integrals use Euclidean area. No source is freely prescribed.
Put
  W=U/p, Psi=L_-/p=a+i b, f=a-1=-Re W, b=-Im W,
  D=d.grad, E={x in Omega:f(x)>0}, T=f_+ on Omega and zero elsewhere,
  h=1_E Db,
where t_+=max(t,0), and h here is a scalar load, not a shape control.
Distributions and measures below are on R^3 unless explicitly restricted.

For each real phi define tests of this same field,
  f_phi=-Re(exp(-i phi)W), b_phi=-Im(exp(-i phi)W),
  E_phi={f_phi>0} in Omega, T_phi=(f_phi)_+ extended by zero.
Let H be any smooth nondecreasing function on R, zero on (-infinity,0],
one on [1,infinity), and beta_epsilon(t)=integral_0^t H(s/epsilon)ds
for epsilon>0. Define the positive volume measures
  mu_(epsilon,phi)=1_Omega epsilon^-1 H'(f_phi/epsilon)
                                      |grad f_phi|^2 dx.
The notation H^2 denotes two-dimensional Hausdorff measure; a bar on
a scalar or function denotes complex conjugation.

The following is one necessary-condition and source-audit theorem.

1. Full positive-part measures. U=p-L_- in G_- and L_+=p in D_+.
One has Delta f_phi=2k Db_phi and Delta b_phi=-2k Df_phi.
The measures mu_(epsilon,phi) converge, for the full epsilon limit,
weakly against every continuous compactly supported test, to a finite
positive measure mu_phi. With
Z_(phi,reg)={x in Omega:f_phi(x)=0, grad f_phi(x)!=0}, its COMPLETE formula is
  mu_phi=|grad f_phi| H^2 restricted to Z_(phi,reg)
       +(-Re(exp(-i phi)q/p))_+ dS restricted to Gamma_-
       +( Re(exp(-i phi)r/p))_+ dS restricted to Gamma_+.
It has no mass at any critical point of the zero level, including
critical points on either physical wall. No finite-perimeter assumption
on E_phi is made. Globally,
  Delta T_phi=2k 1_Ephi Db_phi dx+mu_phi,
  mu_phi(R^3)=-2k integral_Ephi Db_phi.
The independent period conclusion of fact e1a550f65eb9c368 implies
T_phi!=0 for every phi. This alone is not asserted to imply
mu_phi(R^3)>0. Write mu=mu_0. The distinct, strict energy identity is
  integral_E T Db=-(1/(2k)) integral_Omega |grad T|^2<0.

2. Complete distributional source, current and Fourier kernel.
  (Delta+k^2)(pT)=p[mu+2k h dx+2ik DT dx],
  div[1_E(grad f-2k b d)]=mu-2k b D1_E.
The last term is a distribution, defined by
  <b D1_E,v>=-integral_E(v Db+b Dv)
for a smooth compactly supported test v. No degenerate-level remainder
of this signed distribution is deleted or asserted to be a finite measure.
For real v its exact source pairing is
  <b D1_E,v>=-Im integral_Gamma- q(y) integral_E p(x)^-1
       [v(x)(D_x Phi_k(x-y)-ik Phi_k(x-y))+Dv(x)Phi_k(x-y)]dx dS_y.
DT=1_E Df is the bounded weak derivative of the zero extension.

Use hat v(eta)=integral exp(-i eta.x)v(x)dx, extended to compact
measures and distributions. For eta=xi-kd and every real xi,
  hat mu(eta)+2k hat h(eta)=-|eta|^2 hat T(eta),
  hat mu(eta)+2k hat h(eta)-2k(d.eta)hat T(eta)
                  =(k^2-|xi|^2)hat T(eta).
The same identity holds for complex xi with bilinear squares. On the
characteristic sphere xi=k theta it is an exact factorization, retaining
the load. In particular
  integral x_i dmu+2k integral_E x_i Db=0,
  integral x_i x_j dmu+2k integral_E x_i x_j Db
                                =2 delta_ij integral T
for 1<=i,j<=3.

For a smooth real weight v near closure(Omega), define
  K_(E,v)(y)=integral_E v(x)p(x)^-1
                          [D_x Phi_k(x-y)-ik Phi_k(x-y)]dx.
Then
  integral v dmu=integral T Delta v
                         -2k Im integral_Gamma- q K_(E,v).
For real eta let K_eta be the same kernel with v(x)=exp(-i eta.x)
and Z_eta=integral_Gamma- q K_eta. The correct complex-weight formulas are
  hat h(eta)=[Z_eta-conjugate(Z_-eta)]/(2i),
  i(d.eta)hat T(eta)=[Z_eta+conjugate(Z_-eta)]/2,
  hat mu(k(theta-d))+2ik conjugate(Z_-k(theta-d))=0.
Thus the conjugate-q contribution is retained.

Let Q1=integral_Gamma- |q| and
ell_0=max{|x-y|:x in closure(Omega),y in Gamma_-}.
For Z_q=D Psi the complete absolute bounds include
  integral_Omega |Z_q|<=Q1(k ell_0^2+ell_0),
  0<=mu(R^3)<=2k Q1(k ell_0^2+ell_0).
They follow from the locally volume-integrable kernel bound
|D_x Phi_k-ik Phi_k|<=(2k/|x-y|+|x-y|^-2)/(4pi).
The full positive Newtonian kernel Gamma_0(z)=1/(4pi|z|) gives, at EVERY x,
  T(x)=-(Gamma_0*mu)(x)-2k integral_E Gamma_0(x-z)Db(z)dz.
These potentials are finite and continuous. Hence the same actual-q
weighted load equals
  integral_E Gamma_0(x-z)Db(z)dz
                  =-[T(x)+(Gamma_0*mu)(x)]/(2k),
and is strictly negative wherever T(x)>0. No independent opposite
physical bound is claimed.

3. Complete positive Dirichlet inverse and its mixed source pairing.
Let A=-Delta with zero Dirichlet conditions on the full Omega and
G_D=A^-1:H^-1(Omega;R)->H_0^1(Omega;R) be its variational inverse:
integral grad(G_D ell).grad v=<ell,v>. Here H_0^1 is the Sobolev
closure of real smooth compactly supported functions, and H^-1 its dual.
For v in real L^2(Omega), define Dv by <Dv,chi>=-integral v Dchi,
and Bv=-D G_D Dv. With the real L^2 pairing <.,.>,
  <Bv,w>=integral grad(G_D Dv).grad(G_D Dw),
  0<=B<=I, B1=0,
  b=2k G_D Df, Af=4k^2 Bf, h=-2k 1_E Bf,
  mu(R^3)=4k^2<Bf,1_E>,
  ||grad T||_2^2=4k^2<Bf,T>.
If S=(-f)_+, then <Bf,T>=<BT,T>-<BS,T>.
For every real constant c,
  0<=mu(R^3)<=4k^2 |E|^(1/2)||f-c||_2,
  ||grad T||_2^2<=4k^2||f-c||_2||T||_2,
  ||grad f||_2^2=4k^2<Bf,f><=4k^2||f||_2^2.
The existing nonzero U implies the first Dirichlet eigenvalue lambda_1<=k^2;
a condition lambda_1>4k^2 cannot apply to such a pair.

For a COMPLETE real L^2 orthonormal Dirichlet Laplace eigenbasis e_j
with eigenvalues lambda_j>0, all multiplicities retained,
  <Bf,1_E>=sum_j lambda_j^-1
                     (integral_Omega f D e_j)(integral_E D e_j),
  integral f D e_j=Re integral_Gamma- q(y)
                 integral_Omega p(x)^-1 Phi_k(x-y)D e_j(x)dx dS_y.
The series converges by the energy Cauchy--Schwarz inequality. Equivalently,
  mu(R^3)=4k^2 Re integral_Gamma- q(y)J_E^src(y)dS_y,
  J_E^src(y)=integral_Omega (B1_E)(x)p(x)^-1 Phi_k(x-y)dx.
No mode with lambda_j=k^2 is removed.

B is not positivity preserving. Moreover, in any fixed interior ball
of this same shell, its off-diagonal kernel is
  D_xD_y G_D(x,y)
   =[|x-y|^2-3(d.(x-y))^2]/[4pi|x-y|^5]-D_xD_y H_D(x,y),
where H_D is smooth on a smaller ball times itself. Nonnegative smooth
test bumps in disjoint sufficiently small balls give cross pairings
of either strict sign. This tests only an operator inference in the
original shell; these bumps are not asserted to be physical f or q.

4. The full outgoing residual and the angular-method boundary.
Set
  Q(theta)=integral_Gamma- exp(-ik theta.y)q(y)dS_y=-F_far(theta),
  A_E(theta)=-ik(1+d.theta) integral_E exp(-ik(theta+d).x)dx,
  C_k(z)=cos(k|z|)/(4pi|z|), H_k(z)=sin(k|z|)/(4pi|z|),
  K_E^C(y)=integral_E p(x)^-1[D_x C_k(x-y)-ik C_k(x-y)]dx,
  K_E^H(y)=integral_E p(x)^-1[D_x H_k(x-y)-ik H_k(x-y)]dx.
K_(E,1)=K_E^C+i K_E^H has the mathematical compact distributional
source -p^-1 D1_E and outgoing far field A_E. One has A_E(-d)=0
but A_E is not identically zero and ||A_E||_2<=4k sqrt(pi/3)|E|.
The exact actual-source residual is
  integral_E Db=Im integral_Gamma- q K_E^C
        +k/(16pi^2) Re integral_S2 Q(theta)A_E(-theta)dS_theta,
  mu(R^3)=-2k integral_E Db.
The radiation term is bounded in absolute value by
k||Q||_2||A_E||_2/(16pi^2); it is a bilinear cross pairing, not a norm.
Both original wall fluxes obey
  integral_Gamma- partial_nu- b
   =integral_Gamma+ partial_nu+ b
   =k||Q||_2^2/(16pi^2),
while integral_Omega Db=0. No wall is discarded.

For every finite superposition v(x)=sum_l c_l exp(ik theta_l.x),
theta_l in S^2 and c_l complex, regarded only as a mathematical test,
  integral |v|^2 dmu
   =2 integral T(|grad v|^2-k^2|v|^2)
                      -2k Im integral_Gamma- q K_(E,|v|^2).
Spatial positivity of mu does not supply the separate hypothesis of
fact 4438cebb4584682f: a complex-linear Hermitian functional L on
sphere polynomials with L(1)=0 and L(conjugate(P)P)>=0 when P(d)=0.
That fact is used only for this hypothesis comparison and its permitted
bounded example L(P)=integral[P(theta)-P(d)]d sigma(theta), where
sigma is a finite positive angular measure; the signed representative
sigma-sigma(S^2)delta_d need not vanish. Fact 2abf707933a28273 retains
its actual-source projection limitation: strict coercivity removes
the prescribed plane, whereas its nonnegative angular projection
retains a nonzero null source. Neither fact is used as a source
realization theorem. In particular the nonzero test pT is NOT a
homogeneous Helmholtz field in Omega; its real envelope would otherwise
be harmonic with zero trace, forcing T=0.

5. Direct full amplitude measure, phase average, and strict necessity.
Put rho=|U|, J=Im(conjugate(U)grad U), Z={U=0} in Omega.
Let R be the set of points of Z near which Z is an embedded real
analytic hypersurface and grad U!=0. On an oriented local sheet let
a_R=partial_nR U, with nR either unit normal. R can be EMPTY.
Use only the INTERIOR geometry conclusion of fact184062570f94c998:
Z minus R is locally H^2-null, and Z has locally finite H^2 measure.
No source-ball estimate at a wall is imported from it.

Extend rho and rho_epsilon=sqrt(|U|^2+epsilon^2)-epsilon by zero.
The positive volume measures
  lambda_epsilon
   =1_Omega [|J|^2+epsilon^2|grad U|^2]
                          /( |U|^2+epsilon^2 )^(3/2) dx
converge for the full limit to the finite positive measure
  nu=Delta rho+k^2 rho dx.
Its COMPLETE classification and mass are
  nu=1_(Omega minus Z) |J|^2/rho^3 dx
       +2|a_R| H^2 restricted to R
       +|q|dS restricted to Gamma_-+|r|dS restricted to Gamma_+,
  nu(R^3)=k^2 integral_Omega rho.
There is no additional measure on Z minus R or either wall-critical
set. In particular the interior-sheet coefficient is TWO. No global
argument of U, parameter differentiation or rough-component extension
is asserted.

The original full far fields give
  integral_Gamma- q/p=integral_Gamma+ r/p.
Thus for every phi,
  mu_phi(Gamma_- union Gamma_+)
   =( ||Re(exp(-i phi)q/p)||_1
                         +||Re(exp(-i phi)r/p)||_1 )/2.
The finite measure average bar_mu=(2pi)^-1 integral_0^(2pi)mu_phi dphi
is well defined by continuous test pairings. With
j_0=Im(conjugate(W)grad W), and quotients assigned zero on Z,
  Delta rho=2k 1_Omega Im(conjugate(W)DW)/rho dx+pi bar_mu,
  pi bar_mu=1_(Omega minus Z) |j_0|^2/rho^3 dx
       +2|a_R|H^2 restricted to R
       +|q|dS restricted to Gamma_-+|r|dS restricted to Gamma_+.
All displayed nonnegative integrals are finite. In local arguments
theta=arg U, the complete balance is
  k^2 integral_Omega |U|
   =integral_(Omega minus Z) |U||grad theta|^2
       +2 integral_R |partial_nR U|dH^2
       +||q||_L1(Gamma-)+||r||_L1(Gamma+).
The nonzero phase-period clause of fact e1a550f65eb9c368 makes its first
integral strictly positive. Hence the SAME actual pair necessarily obeys
  ||q||_1+||r||_1+2 integral_R |partial_nR U|dH^2
                                      < k^2 integral_Omega |U|.

This is a full-source necessary-condition and method-limit theorem.
It supplies no outgoing reverse inequality, original-pair contradiction,
equal-data deformation, general CB or SC uniqueness, or novelty claim.
All formulas retain the fixed unit plane, both original walls, every
resonant mode, and every nodal contribution. A hypothetical general pair
has not been constructed or excluded.

