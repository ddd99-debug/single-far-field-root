---
fact_id: a47c11bc04d476f2
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [ccec61f8b1a236b2, e1a550f65eb9c368, 184062570f94c998, 4438cebb4584682f, 2abf707933a28273]
glossary_introduces: {}
external_refs: [{"key": "HunterPDE2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Revision 18 June 2014; Corollary 4.10 and Theorem 4.11, p.99 (gradient Hilbert norm and variational inverse); Theorem 4.23, p.106, and Theorem 4.25, pp.108–109 (complete Dirichlet Laplace eigenbasis). Precise specialization and hypotheses in proof Section 0.3. Original browser text read with proofs; local PDF download failed. Related native arXiv search 0801.4893 Theorem 3.1 is not used.", "url": "https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf"}, {"key": "TaoRiesz2009", "authors": ["Terence Tao"], "title": "245B, Notes 12: Continuous functions on locally compact Hausdorff spaces", "year": 2009, "cited_for": "Theorem 24, compact specialization, Definition 8 and full Section 2 proof: a positive linear functional on continuous functions on a compact metric space is a unique finite positive Radon measure. Applied with the explicit uniform-mass and smooth-to-continuous extension check in proof Section 0.2. Native arXiv theorem search performed; returned model-theoretic proofs not imported.", "url": "https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/"}, {"key": "CPQ1505Comparison", "authors": ["Luis A. Caffarelli", "Stefania Patrizi", "Veronica Quitalo"], "title": "On a long range segregation model", "arxiv": "1505.05433v3", "year": 2017, "cited_for": "Lemma 8.5, printed pp.35–36, COMPARED BUT NOT APPLIED: its finite-perimeter hypothesis for the positivity set is not established here. Exact statement, surrounding definitions and complete proof reread; the present positive-part classification is proved directly.", "role": "consulted_not_applied"}]
---

## statement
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

## proof
# Proof and dependency packet

This is ONE whole proof of the preceding theorem. Sections 1–8 below reproduce
the complete author's N23 source body byte for byte, rather than selecting
fragments from it. Its historical author-status and no-submission lines describe
round23. The present round24 review concerns that ENTIRE body together with
the independently checked amplitude and phase-average derivation in Section 9.
The standard-dependency details in Section 0 are part of this proof. No
unverified main/operator note is a predecessor.

## 0. Established premises and standard analytic inputs

### 0.1 Exactly the accepted premises used

Fact ccec61f8b1a236b2 supplies the original common smooth closed-shell field,
its complete physical traces, and the stated outgoing exterior problem.
Fact e1a550f65eb9c368 is used ONLY for its expressly independent clause:
each connected component of {U!=0} in Omega contains a closed piecewise
smooth loop on which Im(dU/U) has integral 2pi m with integer m!=0.
Its extra local divisor hypotheses are not assumed.

Fact 184062570f94c998 is used ONLY in Section 9 for the interior zero geometry:
Z minus its regular real-hypersurface locus R is locally H^2-null, Z has
locally finite H^2 measure, and Z has zero volume. That fact gives no
physical-wall limit here. This proof obtains all amplitude wall limits
directly for the fixed smooth U.

Facts 4438cebb4584682f and 2abf707933a28273 are used solely for the exact
angular-hypothesis and source-preserving projection comparisons in Section 7.
They are not source-realization or physical-sign theorems. The occurrence
of d3f5f9ce49d040a2 in the preserved text is only a comparison of conventions;
the Green representation is derived directly there and no cap estimate or
conclusion of that fact is used. The same applies to historical N17 labels:
the short energy calculation is explicitly reproduced.

### 0.2 Positive distributions and continuous-test limits

The standard measure theorem used is: on a compact metric space K, each
positive real linear functional on C(K) is integration against a unique finite
positive Radon measure. Source: Terence Tao, *245B, Notes 12: Continuous
functions on locally compact Hausdorff spaces*, 2 March 2009, Theorem 24
(compact specialization), with Definition 8 and the full proof in Section 2:
https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/
This theorem was located after native arXiv theorem search; the proof actually
read is this author's original source, not the unrelated model-theoretic
proofs returned by the index. No arXiv identifier is attributed to these notes.

Here is the precise application, avoiding any assumed subsequential
compactness. All approximating measures in Sections 2 and 9 lie in the
same compact closed ball K and have a common mass bound M. Their integrals
against smooth tests converge by the displayed distributional equations.
Therefore the limiting functional has |I(v)|<=M||v||_infinity and is
positive on nonnegative smooth v. A continuous function on K can be extended
continuously by radial retraction to K, multiplied by a cutoff, and uniformly
approximated near K by convolution. Nonnegative approximations can be used
for a nonnegative function. This gives a well-defined bounded positive
extension I to C(K). The cited theorem supplies the measure. Uniform
approximation with the same M then proves convergence against EVERY
continuous test along the full limit. Its support and mass follow by
tests vanishing on K and by a smooth test equal to one near K.
This argument also constructs the finite phase-average measure in Section 9.

### 0.3 Variational inverse and complete eigenbasis: exact hypotheses

The external spectral statement used is the following specialization:
on a bounded smooth open subset of R^3 the Dirichlet Laplacian has positive
eigenvalues tending to infinity, repeated with multiplicity, and a complete
real L^2 orthonormal eigenbasis in H_0^1. Source: John K. Hunter, *Notes on
Partial Differential Equations*, revision 18 June 2014, Section 4.10,
Theorem 4.25, printed pages 108–109, and its proof; the compactness and
self-adjointness argument is Theorem 4.23 on printed page 106.
The same source's Theorem 4.11 and Corollary 4.10, printed page 99, state
existence and uniqueness for -Delta u=ell in H_0^1 for ell in H^-1 on an
open set bounded in one direction, with the gradient Hilbert norm.
Original source: https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf .
The full surrounding statements and proofs just identified were inspected
in the browser. Direct PDF download failed with TLS SSL_ERROR_SYSCALL;
a local full-PDF archive is not claimed. Native arXiv search returned a
related theorem in 0801.4893; it is not imported or cited as the proof read.

Here Omega is bounded with smooth complete boundary (two separated compact
walls), the coefficients are the identity matrix, and the zeroth-order
coefficient is zero. Thus symmetry, real coefficients and uniform ellipticity
hold. No spectral parameter k^2 is inverted, and no connectedness assumption
for simplicity of the first eigenvalue is needed. Positivity follows from
the zero Dirichlet energy; no first-eigenvalue simplicity is used.

For further precision the variational step can be checked directly.
Embed Omega in a slab of width L. Extend a compactly supported smooth u by
zero and integrate its derivative along the slab coordinate. Cauchy--Schwarz
and then Fubini give ||u||_2<=L||grad u||_2. Passing to the H_0^1 completion
proves norm equivalence and completeness of the gradient inner product.
The Hilbert representation principle says that every continuous real
functional ell has a unique vector z with (z,v)=ell(v). Its elementary
proof is as follows. For ell!=0 minimize the norm on the closed affine
set ell(v)=1. A minimizing sequence is Cauchy by the parallelogram identity;
its limit z_0 minimizes the norm. Differentiation of ||z_0+t w||^2 for
w in ker ell gives z_0 perpendicular to ker ell. Decomposing any v as
ell(v)z_0 plus a kernel vector gives z=z_0/||z_0||^2. The zero functional
has z=0. This proves both existence and uniqueness of G_D as used below,
and the same testing argument gives its boundedness.

The imported L^2 eigenbasis is also complete for the energy norm after
normalization e_j/sqrt(lambda_j): if u is energy-orthogonal to all e_j,
the weak eigen-equation gives lambda_j integral u e_j=0 for every j,
so L^2 completeness gives u=0. Thus this normalized family is an
orthonormal basis in H_0^1. The energy expansion of G_D Dv has coefficient
- integral v D e_j/sqrt(lambda_j). This proves exactly the full series
(5.6), its convergence and the retention of all eigenspaces.
The bottom Rayleigh inequality used in (5.5) follows from this same
basis: integral|grad u|^2>=lambda_1 integral|u|^2. Apply it separately
to Re U and Im U and use their Helmholtz energy equalities.

### 0.4 The local Green correction is constructed, not assumed

Here are details supporting (5.9) without importing a separate Green-kernel
theorem. Choose a closed ball B_0 strictly inside Omega and a larger ball
still strictly inside. Choose a smooth function chi on closure(Omega)
equal to one near both physical walls and zero on a neighborhood of the
larger ball. For y in a neighborhood of B_0 put
  F_y(x)=chi(x)Gamma_0(x-y),
  H_y=F_y-G_D(-Delta F_y).
F_y is smooth jointly in (x,y) there, since its singular center is cut off.
The second term has zero Dirichlet trace. Hence H_y has trace
Gamma_0(.-y) on the physical boundary and is distributionally harmonic
in Omega. Its dependence on y is smooth into H^1: differentiate F_y
and its smooth forcing in the bounded linear inverse.

Distributionally harmonic H^1 functions are smooth in an interior ball
by this direct argument. Mollify the function on a slightly larger ball;
the mollifications are smooth and harmonic. Their spherical averages
are constant in radius, by differentiation and the divergence theorem.
They therefore equal their convolution with every fixed smooth radial
unit-mass kernel of sufficiently small support. Passing to the distributional
limit yields the same equality for the original function. Convolution
makes it smooth, and differentiation of that fixed kernel bounds every
interior derivative by a constant times the local L^2 norm. Apply this
also to all y-derivatives of H_y. It proves joint smoothness and uniform
bounds on every mixed derivative on a smaller ball times itself.

Define G(x,y)=Gamma_0(x-y)-H_y(x). For a smooth source supported in B_0,
integration of G against the source gives a zero-trace H^1 solution of
the variational Poisson equation: the Newtonian term solves the source
equation, the H term is harmonic, and their traces cancel. Uniqueness
identifies this with G_D. Integration by parts against a test source
v supported in B_0 gives the off-diagonal kernel of -D G_D D as
D_xD_y G(x,y). Differentiating 1/(4pi|x-y|) gives exactly (5.9).
The Newtonian identity -Delta Gamma_0=delta follows by ordinary
integration by parts outside a radius-epsilon ball, whose normal flux
tends to one. Thus no global boundary regularity of a point-pole Green
function is assumed. The kernel is needed only between two disjoint
interior test supports.

The same mollification argument shows that the entire distributionally
harmonic difference used in (4.6) is a smooth harmonic function. The
mean-value identity and its decay make that difference zero.
All growth and continuity estimates for the actual measure potential
are explicitly in Section 4.

### 0.5 Literature boundary and reading limits

Caffarelli, Patrizi and Quitalo, *On a long range segregation model*,
arXiv:1505.05433v3, Lemma 8.5, printed pages 35–36, assumes that the
positivity set of its Lipschitz function has finite perimeter. Its
surrounding definitions and complete proof were reread in the exact
saved source. No such hypothesis is proved for E here, so that lemma
is NOT applied. The positive-part and amplitude classifications are
proved in this manuscript, using the measure representation in 0.2.

The source audit for the inherited abstract angular fact4438 is
stages/20261011T164627Z/delivery/dependencies/inherited_standard_sources/
4438cebb4584682f_EXTERNAL_SOURCE_AUDIT.md, with its index and review.
It is provenance for an already accepted predecessor, not new acceptance,
a fresh reconstruction, or a realization result. This manuscript does
not claim to be free of standard analytic inputs. Elementary
dominated convergence, Fubini, integration by parts, smooth implicit
coordinates and finite smooth boundary charts are used with their
bounds stated at the points of application.

--- BEGIN COMPLETE N23 SOURCE BODY ---


# The whole-shell positive part and its actual-source remainder

Worker max, round23, stage20261011T164627Z. Execution backend: PHAROS.
AUTHOR DERIVATION — UNVERIFIED. No fact_submit is authorized in this round.
This is one integrated proof probe and method audit. It is not a fact and
does not establish N, X, CB or SC uniqueness.

## 1. Original pair, notation, and the precise scope

Fix k>0 and d in S^2 before choosing an original strictly nested CB pair
D_- compactly contained in D_+. Each D is nonempty and bounded, with its
complete smooth embedded one-sided boundary; each material is path
connected, and each complete boundary and own exterior is connected.
The only incident field is p(x)=exp(ik d.x), with coefficient one.
Let U_±=p+s_± be the outgoing sound-soft total fields and suppose their
complete complex FF4 far fields agree:

    s_±(R theta)=exp(ikR) F_far(theta)/(4pi R)+O(R^-2).

Accepted fact ccec61f8b1a236b2 supplies the actual common field U=U_-,
smooth on the closed shell Omega=D_+ minus closure(D_-), with

    (Delta+k^2)U=0,  U=0 on Gamma_- and Gamma_+,
    q=partial_nu- U,  r=partial_nu+ U.

The normals nu_± point out of the respective materials. The shell
outward normal n is -nu_- on Gamma_- and nu_+ on Gamma_+.
All walls, all components and the entire complex field remain.

Put Phi_k(z)=exp(ik|z|)/(4pi|z|) and retain the actual full layers

    L_-(x)=integral_Gamma- Phi_k(x-y) q(y) dS_y,
    L_+(x)=integral_Gamma+ Phi_k(x-y) r(y) dS_y.

Green's identity with (Delta+k^2)Phi_k=-delta gives U=p-L_- in G_-.
The outgoing scattered-field term on a remote sphere cancels its
outgoing kernel counterpart, and the plane term equals p. With the
observation point inside D_+, the same identity for the outer obstacle
has no delta point and gives L_+=p there. Thus U=L_+-L_- on Omega.
These are also the source signs in accepted d3f5f9ce49d040a2; its cap
estimates are not used in this proof.

Define, only from those fixed physical fields,

    Psi=L_-/p=a+i b,  f=a-1=-Re(U/p),  b=-Im(U/p),
    E={x in Omega:f(x)>0},  T=f_+ on Omega,  T=0 off Omega,
    h=1_E partial_d b,  D=partial_d=d.grad.

Here a,b,f are real; f=b=0 on BOTH walls. The full actual field is not
replaced by f. Both f and b are retained throughout. The function T is
a mathematical test and is not a physical scattering field or source.
Direct demodulation gives

    Delta f=2k D b,       Delta b=-2k D f.                 (1.1)

Accepted e1a550f65eb9c368 gives a nonzero phase period on every nonzero
component of U. Multiplication by p^-1 changes the phase one-form by
the exact form -k d.dx. Hence a loop of nonzero U/p has nonzero winding
and must cross the negative real ray. At such a point f>0. Therefore
T is nonzero. This uses the independent component-period clause of
e1a, not any of its additional local divisor assumptions. This old
ray-crossing consumer is not claimed as new.

The principal author conclusions below are the complete positive
measure formula (2.7), the full source and Fourier factorization
(3.1)–(3.5), and the exact original-q remainders and sign audit in
Sections 4–7. They leave an actual physical sign unproved.

## 2. A global positive measure, with every wall and critical stratum

No regular-value, finite-perimeter, analytic-wall, or nodal-stratum
hypothesis is imposed on E. The following proof only uses the actual
smoothness of f up to the two physical walls and its zero traces.

Choose H in C-infinity(R), nondecreasing, H=0 on (-infinity,0], H=1
on [1,infinity), and 0<=H<=1. Let

    beta_epsilon(t)=integral_0^t H(s/epsilon) ds.

This is smooth, convex and identically zero for t<=0. It has
beta_epsilon(0)=beta_epsilon'(0)=0. On the closed shell set
T_epsilon=beta_epsilon(f), and extend it by zero. Its value and first
normal derivative agree with zero across BOTH physical walls.
Consequently, as a distribution on R^3,

    Delta T_epsilon
      =1_Omega H(f/epsilon) Delta f + mu_epsilon,
    dmu_epsilon=1_Omega epsilon^-1 H'(f/epsilon)|grad f|^2 dx.
                                                               (2.1)

There is no boundary term at positive epsilon; the boundary terms
will appear in the limit of the nonnegative volume measure mu_epsilon.
Taking a test equal to one on a fixed neighborhood of closure(Omega)
shows

    0<=mu_epsilon(R^3)
      =-integral_Omega H(f/epsilon)Delta f
      <=integral_Omega |Delta f|.                          (2.2)

The zero extension of f is Lipschitz: in a boundary chart its zero
trace and bounded derivative give a linear bound by wall distance,
and its weak first derivative has no jump. The same is true of T.
Since H(f/epsilon)grad f converges a.e. and boundedly to 1_E grad f,
T_epsilon tends to T in H^1(R^3) and uniformly. Also
H(f/epsilon)Delta f tends in L^1 to 1_E Delta f. Thus (2.1) converges
distributionally to a uniquely determined nonnegative finite measure
mu, along the FULL epsilon limit, and

    Delta T=2k h dx+mu,
    mu(R^3)=-2k integral_E D b.                            (2.3)

All mu_epsilon are supported in the same compact set; (2.2) therefore
also gives weak convergence against continuous functions on that set.
The measure is supported in {f=0} in closure(Omega), including both
walls. At an interior point with f<0 or f>0 the asserted support follows
by using a test in a small neighborhood in (2.1).

Here is a proof that no part of mu is concealed on a critical level
stratum. Smoothly extend f to a neighborhood of the closed shell and
put g=grad f there. Let chi be smooth, 0<=chi<=1, equal to one for
arguments <=1 and zero for arguments >=4, and set

    chi_delta=chi(|g|^2/delta^2).

For a fixed nonnegative smooth compactly supported phi, (2.3) gives

    integral phi chi_delta dmu
     =-integral_E g.grad(phi chi_delta)
      -integral_E phi chi_delta Delta f.                   (2.4)

The term containing grad phi tends to zero because |g|<=2delta
on its support. The term containing grad chi_delta is bounded by

    C_phi integral_{E intersect {delta<=|g|<=2delta}} |D^2 f|,

which tends to zero by bounded convergence: the indicated sets converge
pointwise to the empty set. Finally D^2 f=0 almost everywhere on
{grad f=0}. To see this without a level-set regularity theorem, apply
the following one-dimensional fact to each component of grad f on
coordinate lines, then use Fubini: the derivative of a C^1 function
vanishes at every accumulation point of its zero set; the remaining
isolated zeros form a countable set on each line. Thus every derivative
of every gradient component vanishes almost everywhere on its zero
set. This proves the asserted Hessian statement and makes the last
term in (2.4) tend to zero. Dominated convergence with the finite
measure mu now proves

    mu({x in closure(Omega):f(x)=0, grad f(x)=0})=0.         (2.5)

This proof includes critical points on both physical walls. It does
not require their critical sets to be small in surface measure.

On the interior regular level

    Z_reg={x in Omega:f(x)=0, grad f(x)!=0},

the implicit-function theorem and ordinary integration by parts on
its two local sides give dmu=|grad f|dH^2. On a physical wall f=0
and grad f is normal. If its inward derivative c=-partial_n f is
positive, f>0 immediately inside and the zero extension contributes
c dS; if c<0 it contributes zero. The c=0 part has zero mu mass by
(2.5). Since partial_n f=-Re(partial_n U/p), the inward derivatives
are

    -partial_n f=-Re(q/p) on Gamma_-,
    -partial_n f= Re(r/p) on Gamma_+.                      (2.6)

The full formula is therefore

    dmu=|grad f| dH^2|Z_reg
        +(-Re(q/p))_+ dS|Gamma_-
        +( Re(r/p))_+ dS|Gamma_+.                         (2.7)

The weighted interior surface integral is globally finite by (2.2);
no unweighted perimeter bound was smuggled into its derivation. There
is no extra mass on a critical, multiple, singular, or wall-critical
part of {f=0}. The support of the regular contribution can have critical
points in its closure; that is compatible with its zero mass there.

For completeness even the outer density in (2.7) has the same complete
inner-q representation. Differentiating U=p-L_- at the separated outer
wall gives

    Re(r(x)/p(x))
      =-Re[p(x)^-1 integral_Gamma- q(y)partial_nu+(x)Phi_k(x-y)dS_y].

The demodulated derivative of the incident plane is ik d.nu_+ and has
zero real part; it has not been omitted from the complex r. Similarly
the interior vector grad f is

    Re[p(x)^-1 integral_Gamma- q(y)
                         (grad_x Phi_k(x-y)-ik d Phi_k(x-y))dS_y].

These formulas, together with the full actual condition Re(Psi)=1
on the level and Psi=1 on both walls, specify the entire measure from
the same q. No outer source is varied independently.

No assertion mu(R^3)>0 follows merely from T!=0 in this argument.
In particular one must not turn the zero-mass balance (2.3) into a
contradiction without supplying an additional implication. The strict
old identity is instead

    integral_E T D b=-(1/(2k)) integral |grad T|^2<0,        (2.8)

obtained by testing (1.1) with T. Equation (2.8) is exactly the old N17
identity and is included only to distinguish its T-weighted load from
the unweighted mass load in (2.3).

## 3. The compact Helmholtz source and characteristic factorization

Products of the smooth plane with distributions give

    (Delta+k^2)(pT)=p[mu+2k h dx+2ik D T dx].               (3.1)

The derivative DT is the ordinary bounded weak derivative
1_E Df. It has no physical-wall delta because T has zero trace.
This formula retains the full positive measure, the real volume load,
and the imaginary current. Equivalently, its complex volume part is

    2k 1_E(Db+iDf)=2ik 1_E D conjugate(Psi).               (3.2)

The test field pT is compact and has zero far field. In fact, more
than a sphere identity is available. With Fourier convention
hat v(xi)=integral exp(-i xi.x)v(x)dx, extended to measures and
compact distributions, let eta=xi-kd. Taking the Fourier transform
in (2.3) and (3.1) gives, for every real xi,

    hat mu(eta)+2k hat h(eta)=-|eta|^2 hat T(eta),
    hat mu(eta)+2k hat h(eta)-2k(d.eta)hat T(eta)
       =(k^2-|xi|^2)hat T(eta).                           (3.3)

Thus for every theta in S^2, eta=k(theta-d),

    hat mu(eta)+2k hat h(eta)+|eta|^2 hat T(eta)=0.          (3.4)

The characteristic vanishing is an EXACT FACTORIZATION of the same
positive-part distribution; it is not a second independent equation
that cancels the actual drift. The same computation holds for complex
frequencies, replacing squares by the bilinear sum of squares, because
all sources are compact. All angular derivatives of (3.4) differentiate
the existing identity (3.3).

At theta=d it reduces to (2.3). The first unweighted moments and the
second moments of the scalar identity are, with i,j in {1,2,3},

    integral x_i dmu+2k integral_E x_i D b=0,
    integral x_i x_j dmu+2k integral_E x_i x_j D b
          =2 delta_ij integral T.                        (3.5)

They contain explicit actual-source moments, not just moments of a
positive measure. Higher tests retain the same load. A nonconstant
positive real exponential cannot remove this issue on the shifted
characteristic variety: eta=i v, v real, would require
-|v|^2+2ik d.v=0, which forces v=0. This observation does not exclude
other complex-frequency methods; it identifies the sole unsigned
exponential test here.

There is also an exact compact current retaining the signed level
term if one wants to rewrite the drift as a divergence. Extend b
smoothly near the closed shell and define

    J_E=1_E(grad f-2k b d),
    div J_E=mu-2k b D1_E.                                (3.6)

The product b D1_E in (3.6) is a DISTRIBUTION, defined for every smooth
test phi by

    <b D1_E,phi>=-integral_E [phi Db+b Dphi].               (3.7)

Its full original-source kernel is therefore

    <b D1_E,phi>
      =-Im integral_Gamma- q(y) integral_E p(x)^-1
           [phi(x)(D_x Phi_k-ik Phi_k)+(Dphi)(x)Phi_k]dx dS_y

for REAL phi. The singularities again are integrable. This avoids
assuming finite perimeter or replacing the current by regular level
pieces. On an interior regular level its density, when localized to
that patch, is b Df/|grad f|. At degenerate levels no such quotient
is used. The positive measure mu charges no critical point by (2.5),
but that fact alone does NOT discard a contribution of b D1_E there.

To verify (3.6) with all physical extensions, replace 1_E by
1_Omega H(f/epsilon). Its boundary value is zero, so the extended
current has no boundary jump at positive epsilon. Its divergence is

    dmu_epsilon/dx-2k b epsilon^-1 H'(f/epsilon) Df.

The currents converge in L^1 to J_E, and their second term converges
distributionally to 2k b D1_E, by differentiating the convergent
bounded functions 1_Omega H(f/epsilon). The full limiting wall
measure in (2.7) is retained in mu. Thus (3.6) is a complete current
identity, not a regular-level flux formula with degenerate pieces
discarded. No assertion that b D1_E is a finite measure is needed.

## 4. Complete original-q kernels and a positive Green test

For x strictly in Omega put

    Z_q(x)=p(x)^-1 integral_Gamma- q(y)
                     [D_x Phi_k(x-y)-ik Phi_k(x-y)] dS_y.

This is exactly D Psi(x), so Db=Im Z_q and Df=Re Z_q.
For any smooth REAL weight w on closure(Omega) define

    K_{E,w}(y)=integral_E w(x)p(x)^-1
                     [D_x Phi_k(x-y)-ik Phi_k(x-y)] dx.

Then the full actual-source identity is

    integral w dmu
       =integral T Delta w
        -2k Im integral_Gamma- q(y)K_{E,w}(y)dS_y.          (4.1)

All boundary source points are retained and E itself depends on the
same actual q. In particular this is a nonlinear restriction on the
physical source, not a positive quadratic form on freely chosen q.

The needed Fubini statement holds even when E approaches Gamma_-.
Writing rho=|x-y|, the differentiated kernel obeys

    |D_x Phi_k-ik Phi_k|<= (2k/rho+1/rho^2)/(4pi).          (4.2)

Both singularities are locally integrable in THREE volume dimensions.
Let ell_0=max{|x-y|:x in closure(Omega),y in Gamma_-},
and Q1=integral_Gamma- |q|. Integration of (4.2) in a ball centered
at each y gives the explicit physical bound

    integral_Omega |Z_q(x)|dx <= Q1(k ell_0^2+ell_0),
    mu(R^3)<=2k Q1(k ell_0^2+ell_0),
    |integral_E w Db|<=||w||_infinity Q1(k ell_0^2+ell_0).  (4.3)

These are absolute upper bounds. They furnish no opposite sign.
No uniform separated-kernel bound at the actual inner wall is used.

For a real Fourier frequency eta define the complex kernel

    K_eta(y)=integral_E exp(-i eta.x)p(x)^-1
                     [D_x Phi_k(x-y)-ik Phi_k(x-y)]dx,
    Z_eta=integral_Gamma- q(y)K_eta(y)dS_y.

Taking an imaginary part AFTER a complex Fourier weight would be
incorrect. The correct two-source formulas are

    hat h(eta)=[Z_eta-conjugate(Z_{-eta})]/(2i),
    i(d.eta)hat T(eta)=[Z_eta+conjugate(Z_{-eta})]/2.        (4.4)

Consequently the complete original-source sphere equation is

    hat mu(k(theta-d))
       +2ik conjugate(Z_{-k(theta-d)})=0.                 (4.5)

It contains both q and its conjugate through (4.4), exactly as dictated
by the real positive part. At eta=0, Re Z_0=integral DT=0 and
mu(R^3)=-2k Im Z_0. Nothing has proved Im Z_0 nonnegative.

A stronger weighted test uses the positive Newtonian kernel
Gamma_0(z)=1/(4pi|z|). From (2.3), on the WHOLE space,

    T(x)=-integral Gamma_0(x-z)dmu(z)
         -2k integral_E Gamma_0(x-z) Db(z)dz.              (4.6)

Here is a pointwise justification, including x on the measure support.
For a cutoff of a ball of radius r, the distributional formula bounds
mu(B_r) by C Lip(T) r^2+C||h||_infinity r^3. Dyadic shells then show
that the Newtonian potential of mu is finite and continuous, with its
contribution from a radius-r ball bounded by C r. The volume potential
has the same property. The right side of (4.6) and T have the same
Laplacian and decay at infinity; their difference is an entire harmonic
function tending to zero, hence is zero by its mean-value identity.

Thus the ACTUAL q-dependent Newtonian-weighted load satisfies

    integral_E Gamma_0(x-z)Db(z)dz
      =-[T(x)+integral Gamma_0(x-z)dmu(z)]/(2k).            (4.7)

It is strictly negative wherever T(x)>0. For x outside the shell it
still balances the complete positive measure potential. Its original
source kernel is (4.1) with w(z)=Gamma_0(x-z), interpreted by the
integrable kernel integral. If x is strictly in the fluid, its distance
from Gamma_- separates the two possible singular centers, so absolute
Fubini follows from (4.2). For other x the identity (4.6) itself is
valid; no extra singular-source Fubini statement is needed.

This serious positive-Green test produces an exact negative source
load, not a contradiction. To consume it one would need an independent
physical lower bound on the SAME q-dependent integral in (4.7).

## 5. Direct estimate through the positive Dirichlet Laplace inverse

This attempt uses both equations (1.1), rather than only repeating
the T-weighted identity (2.8). Let A=-Delta with Dirichlet boundary
conditions on the FULL Omega. Its inverse G_D:H^-1(Omega)->H_0^1(Omega)
is defined by

    integral grad(G_D ell).grad v=<ell,v>  (v in H_0^1).

The gradient norm is a Hilbert norm on H_0^1 of the bounded shell;
the Riesz representation theorem gives the inverse and uniqueness.
This is an inverse at zero of the Laplacian, not an inverse of
Delta+k^2. In particular no Helmholtz resonance is removed.

For real v in L^2(Omega), Dv denotes the functional
<Dv,phi>=-integral v Dphi. Set

    Bv=-D G_D Dv.

The variational definition gives, for real v,w in L^2,

    <Bv,w>_L2=integral grad(G_D Dv).grad(G_D Dw),
    0<=<Bv,v><=||v||_L2^2,   B1=0.                       (5.1)

Indeed testing the equation for G_D Dv with itself bounds its gradient
norm by ||v||_L2. Polarization proves self-adjointness and the positive
contraction bound. D1 is zero as a functional on H_0^1, giving B1=0.

The ACTUAL b and f satisfy exactly

    b=2k G_D Df,      Af=4k^2 Bf,
    h=-2k 1_E Bf.                                        (5.2)

Consequently the two different quantities in (2.3) and (2.8) are

    mu(R^3)=4k^2 <Bf,1_E>,
    ||grad T||_L2^2=4k^2 <Bf,T>.                          (5.3)

If S=(-f)_+, then f=T-S and the second pairing in (5.3) is

    <BT,T>-<BS,T>.                                       (5.4)

Positivity in (5.1) controls the first term but not the second. The
mass pairing in (5.3) is another mixed pairing; it is not <Bf,f>.
For any real constant c, the direct quantitative estimates are

    0<=mu(R^3)<=4k^2 |E|^(1/2)||f-c||_L2,
    ||grad T||_L2^2<=4k^2||f-c||_L2 ||T||_L2,
    ||grad f||_L2^2=4k^2<Bf,f><=4k^2||f||_L2^2.           (5.5)

The lower bound on the mass comes from (2.7), not from a sign theorem
for arbitrary mixed B pairings. Poincare's inequality applied to the
last line can only force f=0 under lambda_1(-Delta_Omega)>4k^2.
The existing nonzero U already has Rayleigh quotient k^2 and implies
lambda_1<=k^2. Thus this small-size coercivity condition cannot hold
for a hypothetical pair and adds no general exclusion.

The full spectral and original-source representations make the
remaining mixed term explicit. Let e_j be a complete real L^2
orthonormal Dirichlet Laplace eigenbasis on Omega, with eigenvalues
lambda_j>0, all multiplicities retained. Then

    <Bf,1_E>=sum_j lambda_j^-1
                 (integral_Omega f D e_j)(integral_E D e_j).       (5.6)

The series converges by Cauchy--Schwarz in the variational energy.
Each first factor is the exact physical moment

    integral f D e_j
      =Re integral_Gamma- q(y)
            [integral_Omega p(x)^-1 Phi_k(x-y)D e_j(x)dx]dS_y.     (5.7)

The constant -1 in f disappears because e_j has zero trace and
integral_Omega D e_j=0. All eigenfunctions, including any lambda_j=k^2,
remain in (5.6). No coefficient is prescribed independently of q.
Equivalently,

    mu(R^3)=4k^2 Re integral_Gamma- q(y)J_E(y)dS_y,
    J_E(y)=integral_Omega (B1_E)(x)p(x)^-1 Phi_k(x-y)dx.    (5.8)

For fixed y on Gamma_-, Phi_k(.-y) belongs to L^2(Omega), uniformly
in y, by its 1/|x-y| singularity in three dimensions. B is bounded on
L^2, so the source interchanges in (5.7)–(5.8) follow by the L^2
bound and q in L^1 of its smooth compact wall. This representation
retains the full original source and the full shell inverse.

There is a precise operator-level obstruction to a missing sign
inference. A positive self-adjoint B is not a positivity-preserving
operator. In this case it cannot be: if 0<=v<=C then positivity
preservation and B1=0 would imply 0<=Bv<=C B1=0. Truncation and the
L^2 bound would force B=0, whereas (5.1) is strictly positive for a
smooth compactly supported mathematical test v with Dv not identically
zero. Such tests are not physical densities or scattering fields.

Even a Markov-type disjoint-support sign is unavailable. In a fixed
interior ball of the ORIGINAL shell the Dirichlet Green kernel has
the local form G_D(x,y)=Gamma_0(x-y)-H(x,y), with H smooth on a
smaller ball times itself. Here H is the harmonic correction to the
Newtonian singularity, with smooth boundary data because this ball
is separated from the original walls. Away from x=y, B has kernel

    D_x D_y G_D(x,y)
      = [|x-y|^2-3(d.(x-y))^2]/[4pi|x-y|^5]
        -D_x D_y H(x,y).                                 (5.9)

The first term is positive for small transverse separation and
negative for small axial separation; the smooth correction is bounded.
Choose two nonnegative smooth test bumps in sufficiently small disjoint
balls centered at such separated points inside the same fixed interior
ball. Their cross pairing has the corresponding strict sign. The
positive transverse case violates the disjoint-support nonpositivity
that would be needed for a Dirichlet-form positive-part argument.

This is a minimal check of a proposed OPERATOR inference on the existing
shell. It neither varies an obstacle nor replaces f,q by those tests.
It therefore refutes only automatic sign transfer from (5.1), not any
additional statement restricted to the actual physical q. Equations
(5.3), (5.6) and (5.8) locate exactly that surviving restriction.

## 6. Full outgoing kernel decomposition and its cross-radiation term

The original outgoing condition can be inserted without discarding
either physical wall. Define the complete physical far-source column

    Q(theta)=integral_Gamma- exp(-ik theta.y)q(y)dS_y
            =-F_far(theta).

Let K_E=K_{E,1}. Viewed as a function of its observation variable y
outside the bounded set closure(E), it is an outgoing mathematical
probe with FF4 far field

    A_E(theta)=-ik(1+d.theta)
                  integral_E exp(-ik(theta+d).x)dx.        (6.1)

This follows by differentiating the outgoing kernel expansion in
(4.2)'s source variable. The coefficient p^-1 and its -ik derivative
both remain. In distribution notation, its source is

    rho_E=-p^-1 D1_E,
    K_E(y)=<rho_E(x),Phi_k(y-x)>.                         (6.2)

The derivative D1_E is interpreted as a compact distribution; no
finite-perimeter assumption is inserted into (6.2). To verify the
formula, differentiate the product p^-1 times the test kernel:
-<D1_E,p^-1 Phi>=integral_E D(p^-1 Phi). This is just the definition
of K_E. This probe is NOT the original physical source q and is NOT
another observed incident wave.

Its radiation does not vanish merely because A_E(-d)=0. Indeed E has
positive volume since T!=0. For theta close to -d, the integral in
(6.1) tends to |E|>0; the prefactor is nonzero for theta!=-d.
Thus A_E is not identically zero, and

    ||A_E||_L2(S^2)<=4k sqrt(pi/3)|E|.                    (6.3)

The exact decomposition of the mass load distinguishes radiation
positivity from a mixed term. Write

    C_k(z)=cos(k|z|)/(4pi|z|),
    H_k(z)=sin(k|z|)/(4pi|z|)
          =k/(16pi^2) integral_S2 exp(ik theta.z)dS_theta,
    K_E^C(y)=integral_E p(x)^-1[D_x C_k(x-y)-ik C_k(x-y)]dx,
    K_E^H(y)=integral_E p(x)^-1[D_x H_k(x-y)-ik H_k(x-y)]dx.

Then K_E=K_E^C+i K_E^H, and both K_E^C and K_E^H are generally
complex because p^-1 and -ik are retained. Absolute Fubini in the
smooth H_k kernel gives

    integral_Gamma- q K_E^H
       =k/(16pi^2) integral_S2 Q(theta)A_E(-theta)dS_theta.

Hence the full q-dependent residual is exactly

    I_E:=integral_E Db
       =Im integral_Gamma- q K_E^C
        +k/(16pi^2) Re integral_S2 Q(theta)A_E(-theta)dS_theta,
    mu(R^3)=-2k I_E.                                    (6.4)

There is no square on the right side of (6.4). The first term is the
complete cosine-kernel source term; its imaginary part cannot be
discarded because q and the demodulation are complex. The second is
a mixed radiation pairing. Its legitimate estimate is only

    |radiation term|<=k/(16pi^2)||Q||_L2 ||A_E||_L2,        (6.5)

with (6.3) available. The cosine term has the absolute upper bound
of (4.3). These estimates retain all phases and do not supply a sign.

For comparison, the genuine nonnegative outgoing flux is

    M=k/(16pi^2) integral_S2 |Q(theta)|^2 dS_theta.

For the actual scattered field s=-p Psi its conserved current is
J_s=k d|Psi|^2+Im(conjugate(Psi)grad Psi). On either complete wall,
Psi=1, so J_s.nu_±=k d.nu_±+partial_nu± b. The integral of d.nu_±
on each closed wall is zero. Applying the outgoing flux identity
separately in the two actual exteriors gives

    integral_Gamma- partial_nu- b=M,
    integral_Gamma+ partial_nu+ b=M.                       (6.6)

In the shell their signs subtract, since its inner normal is -nu_-.
Also b=0 on both walls gives

    integral_Omega Db=0.                                 (6.7)

Thus the unrestricted source kernel has zero actual moment, whereas
the E-restricted kernel in (6.4) retains its full volume and phase
dependence. Neither (6.6) nor (6.7) is a sign for that kernel. The
fixed unit plane and original outgoing condition have been used in
Q, in both layers, in the kernel p^-1, and in (6.6); they have not
been replaced by an arbitrary source or an added incident column.

## 7. Why spatial positivity does not yet give angular conditional positivity

Accepted fact 4438cebb4584682f concerns a complex-linear Hermitian
functional on the sphere-polynomial algebra, with L(1)=0 and
L(conjugate(R)R)>=0 whenever R(d)=0. Its representation follows
from THOSE hypotheses. It does not construct such a functional from
an arbitrary positive measure in physical space.

The positivity actually proved here is

    integral |v(x)|^2 dmu(x)>=0.

For finite collections of real frequencies eta_j it also implies
positive definiteness of the matrix hat mu(eta_i-eta_j), because
its quadratic form is an integral of a squared exponential sum.
The single shifted-sphere values in (3.4) instead involve
eta=k(theta-d). Pairwise differences k(theta_i-theta_j) do not in
general lie on that shifted sphere. The automatic Fourier identity
conjugate(hat mu(eta))=hat mu(-eta) does not close on this shifted
sphere: theta would have to be replaced by 2d-theta, which belongs
to S^2 only when theta=d. Thus it does not provide the Hermitian
sphere-functional hypothesis. The forward value is mu(R^3), not zero.

There is an exact way to test the strongest plausible positivity
transfer. Let v(x) be any finite superposition of mathematical plane
tests exp(ik theta.x), with arbitrary complex coefficients. It solves
(Delta+k^2)v=0 but is not an additional measured incident. In (4.1)
take the REAL nonnegative weight w=|v|^2. Then

    integral |v|^2 dmu
      =2 integral T(|grad v|^2-k^2|v|^2)
       -2k Im integral_Gamma- q K_{E,|v|^2}.               (7.1)

The first term is not pointwise nonnegative, and the second is the
actual q-dependent weighted load, with E still fixed by q. Imposing
a coefficient cancellation on v at one angular point does not delete
this latter term. Equation (7.1), rather than positivity of mu alone,
is what any proposed shell-realization or conditional-positive
transfer must control.

This is also why accepted 2abf707933a28273 cannot pay the missing
estimate by projection. Under original column matching its actual
nonzero source q_d survives in the kernel of the relative form.
Its strict coercive finite-codimension projection removes the
prescribed plane; its nonnegative angular projection retains that
zero mode. This accepted limitation is not overridden by introducing
the distinct positive test measure (2.7).

No use of 4438 or 2ab as a source-realization theorem is made here.
The complete identities (4.1), (4.5) and (7.1) explicitly retain
the missing source contribution instead.

Even if an angular realization were supplied by additional work,
conditional positivity would not itself force a measure to vanish.
Fact 4438cebb4584682f explicitly allows the bounded functional
L(P)=integral[P(theta)-P(d)]dnu(theta) for any finite positive angular
measure nu. Its signed representative has the negative forward atom
-nu(S^2)delta_d. Creating a zero-constant normalization by subtracting
forward mass is therefore not a contradiction or a missing source
cancellation. The physical realization and its remaining q term would
still have to be proved.

There is a further concrete failure of the direct shell-realization
substitution: pT is not a nonzero shell Helmholtz eigenfield. If
(Delta+k^2)(pT)=0 in Omega, division by p would give
Delta T+2ik DT=0 there. T is real, so Delta T=0 and DT=0 separately.
Testing the first equation with T in H_0^1(Omega) gives T=0, contrary
to the original-pair period. Hence the positive-part construction
necessarily has an interior load; its compact nonradiation cannot
be identified with membership in the homogeneous shell eigenspace.
This does not rule out a different realization argument, but it
specifies what the most direct one would have to repair.

## 8. Scope, direct-attempt outcome, and the first unpaid condition

The full-shell positive-part distribution proposed in TASK is correct
as an author derivation, with the wall signs and critical-level
classification in (2.7). The compact source has the exact factorization
(3.3), and its characteristic identity retains the actual q term in
(4.5). No regular level or subset of either physical wall has been
substituted for the full shell. The regular nodal set R of fact
184062570f94c998
may be empty; it is not used anywhere here.

Two substantial direct sign attempts were carried through. The
positive Green test gives the strictly negative actual-source load
(4.7) wherever T>0. Elimination through the positive Dirichlet inverse
gives the full mixed B pairings (5.3), their explicit q kernels,
and bounds (5.5); its kernel has both disjoint-support signs. The
complete outgoing insertion gives (6.4), retaining an unsignable
cosine term and a cross-radiation term rather than a radiation norm.

The first remaining actual-source scalar in the measure-mass test is

    Im integral_Gamma- q K_E
      =integral_E Db=-mu(R^3)/(2k).                       (8.1)

For a directly consumable T-sensitive version, the first remaining
quantity is the Newtonian-weighted original-source integral in (4.7).
An independent nonnegative lower bound for that SAME integral at a
point with T>0 would contradict (4.7). No such bound is proved.
Alternatively, an actual-source sign making h>=0 a.e. on E would,
together with (2.3), make compact T subharmonic and hence zero. No
such sign is proved either. Merely finding mu(R^3)=0 would require
an additional argument: it does not by itself erase the signed
volume load in (2.3).

No sign-improving whole-component reformulation was obtained. The
operator test takes place in a fixed interior ball; selecting a
component does not itself supply an additional physical sign. A
favorable component estimate remains unproved. No formulas above
are asserted for a rough component, and no clipped cap is substituted
for one. A |U| component exhaustion is therefore not used or presumed
in any asserted formula: the derivation is global on the actual
full shell throughout.

The source terms have not been proved zero or of an incompatible
sign. Outcome (b), the full identity and direct-estimate audit, is the
result of this bounded probe. It does not refute a physical inequality
that uses additional original-source structure. It does rule out
silently dropping these terms, treating a mixed Green or radiation
pairing as a square, or applying an angular representation theorem
without its hypotheses. General N, X, CB and SC remain OPEN.

--- END COMPLETE N23 SOURCE BODY ---

## 9. Checked full amplitude consumer and its phase-average realization

This section rederives the exposed operator1921 and MAIN13 advice.
Those notes are not premises. The result concerns the fixed smooth U
and physical q,r only. It contains no variation in a shape, source or
field parameter.

### 9.1 Direct positive regularization on the complete closed shell

Write S_U=|U|^2, rho=|U|, J=Im(conjugate(U)grad U).
For epsilon>0 put rho_epsilon=sqrt(S_U+epsilon^2)-epsilon on Omega
and zero elsewhere. Both its value and its first derivatives are zero
on each wall: U=0 there and grad S_U=2Re(conjugate(U)grad U)=0.
The smooth interior formula therefore extends distributionally without
a wall delta at positive epsilon.

Since Delta S_U=2|grad U|^2-2k^2 S_U, differentiation gives
  Delta rho_epsilon
   =1_Omega (|grad U|^2/sqrt(S_U+epsilon^2)
       -|Re(conjugate(U)grad U)|^2/(S_U+epsilon^2)^(3/2)
       -k^2 S_U/sqrt(S_U+epsilon^2)).
For each coordinate derivative z of U, the identity
|U|^2|z|^2-|Re(conjugate(U)z)|^2=|Im(conjugate(U)z)|^2
holds by multiplying the two complex numbers in real coordinates.
Summing coordinates gives
  Delta rho_epsilon=lambda_epsilon
                         -k^2 1_Omega S_U/sqrt(S_U+epsilon^2) dx,
  lambda_epsilon=1_Omega
    (|J|^2+epsilon^2|grad U|^2)/(S_U+epsilon^2)^(3/2) dx>=0. (9.1)
A smooth compact test equal to one near closure(Omega) yields
  lambda_epsilon(R^3)
       =k^2 integral_Omega S_U/sqrt(S_U+epsilon^2)
       <=k^2 integral_Omega rho.                           (9.2)

The zero extension rho is Lipschitz. In each smooth physical-wall
chart, |U| is bounded by a constant times the inward distance, and its
weak gradient in the shell is bounded by |grad U|; the zero trace
causes no first-derivative surface distribution. A finite chart cover,
together with interior smoothness, proves the assertion globally.
Also |rho_epsilon-rho|<=epsilon in the shell. Its gradient is
Re(conjugate(U)grad U)/sqrt(S_U+epsilon^2), bounded by |grad U|.
Off Z it tends to the gradient of rho. The accepted INTERIOR geometry
in fact184062570f94c998 gives zero volume of Z. Dominated convergence
therefore proves convergence of the zero extensions in H^1 and uniformly.
The negative term in (9.1) converges in L^1 to -k^2 rho.
Section 0.2 now applies, using (9.2), and proves the FULL-limit measure
  nu=Delta rho+k^2 rho dx>=0,
  nu(R^3)=k^2 integral_Omega rho.                          (9.3)
Boundary mass may appear in this limit although none occurred at
positive epsilon. The argument never cuts away a wall.

### 9.2 Exceptional interior sets and all regular interior sheets

On Omega minus Z, differentiation of rho gives
  Delta rho+k^2 rho=|J|^2/rho^3.                           (9.4)
This density is nonnegative and integrable on the entire open nonzero
set, since it is the restriction of the finite measure nu. Local
arguments theta of U give |J|^2/rho^3=rho|grad theta|^2.
No choice of theta on an entire component is required.

To control the leftover sets choose a nonnegative smooth cutoff eta_r
equal to one on B_r(x), supported in B_(2r)(x), with
|grad eta_r|<=C/r. The distribution formula (9.3) and positivity give
  nu(B_r(x))
    <=C ||grad rho||_(L-infinity(B_2r(x))) r^2
          +C k^2 ||rho||_(L-infinity(B_2r(x))) r^3.         (9.5)
The derivatives here belong to the zero extension. A uniform bound
C_0 r^2 holds for 0<r<=1. If a set has H^2 measure zero, covers by balls
with arbitrarily small sum of squared radii show that nu gives it zero
mass, by countable subadditivity and (9.5).

Set Z_bad=Z minus R. Fact184062570f94c998 gives H^2(Z_bad)=0 on every
compact interior exhaustion. Thus nu(Z_bad)=0. This is the only geometric
input imported from that fact. In particular its compact source-ball
bounds are not passed to the walls.

On an oriented sufficiently small R patch use smooth signed normal
distance t and surface coordinates s. U(s,0)=0 and
a_R(s)=partial_t U(s,0)!=0. The integral identity
  U(s,t)=t A(s,t), A(s,t)=integral_0^1 partial_t U(s,u t)du
gives a smooth nonvanishing A after shrinking the patch. Hence
rho=|t||A(s,t)|. Its derivatives on the two sides have normal limits
+|a_R| and -|a_R|. In a test integration by parts on t>delta and
t<-delta, the function-value terms cancel in the limit because rho=0
at t=0, and the normal-derivative terms add to 2|a_R| times the surface
test integral. The smooth collar Jacobian tends to the surface
Jacobian at t=0; no additional delta comes from its derivatives.
The remaining volume terms are exactly (9.4). This proves
  nu restricted to R=2|a_R| H^2 restricted to R.          (9.6)
The sign of the chosen normal changes a_R to -a_R and not its modulus.
A countable patch cover makes (9.6) global. Its weighted total area
is finite by (9.3). No bound on total unweighted area near a wall is
used, and R is allowed to be empty.

### 9.3 Both physical walls and a direct proof at wall-critical points

On a physical-wall patch with nonzero conormal, take inward shell
distance t>=0. The same integral identity gives U=t A(s,t) with
A(s,0) the inward derivative. Now rho=t|A| for t>=0 and zero for t<0.
The normal derivative has a ONE-sided jump |A(s,0)|. Integration
by parts as in 9.2 gives density |q| on Gamma_- and |r| on Gamma_+.
This uses absolute values, so the opposite shell normal at Gamma_-
has been respected rather than dropped.

It remains to exclude measure on the wall-critical set
  K_crit={x in Gamma_- union Gamma_+:grad U(x)=0}.
The tangential derivatives vanish on either wall, so this is precisely
the zero-conormal part of the two walls. K_crit is compact. Fix delta>0.
Uniform continuity of grad U on closure(Omega) gives a neighborhood
of K_crit in the closed shell with |grad U|<=delta. In sufficiently
small balls meeting K_crit the zero extension of rho consequently has
weak gradient bounded by delta. Such a ball is convex, and the
Lipschitz representative obeys rho(x)<=delta|x-x_0| if x_0 is a
critical wall point in the ball and the ball is slightly enlarged
within that neighborhood.

The two compact smooth walls have finitely many Lipschitz graph charts.
Partition their bounded coordinate regions into squares of side h;
there are at most C h^-2 squares. Keep only squares that meet K_crit
and center a ball of radius C_1 h at a critical point in each retained
square. These balls cover K_crit; their twice-enlarged balls remain in
the preceding small-gradient neighborhood when h is small enough.
For each ball, (9.5) and rho(x_0)=0 give
  nu(B_(C_1 h)(x_0))<=C_2 delta h^2+C_3 k^2 delta h^4.
Summing at most C h^-2 terms gives nu(K_crit)<=C_4 delta.
The constants depend only on the fixed wall charts, not delta.
Let delta tend to zero. This proves nu(K_crit)=0 directly.

There is no source-response parameter in this proof and no appeal to
a physical-wall exhaustion of fact1840. Together with 9.2 and the zero
measure outside closure(Omega), it yields the complete decomposition
  nu=1_(Omega minus Z)|J|^2/rho^3 dx
       +2|a_R|H^2 restricted to R
       +|q|dS restricted to Gamma_-+|r|dS restricted to Gamma_+. (9.7)

### 9.4 Phase projections use the fixed physical field only

Let phi be any real number. The real and imaginary parts of
exp(-i phi)W satisfy the same demodulated system as f,b and vanish
on BOTH walls. Section 2's convex regularization and critical-gradient
cutoff therefore apply verbatim to f_phi,b_phi, with mu_phi exactly
as stated in assertion 1. For its regularization the mass is bounded
uniformly in phi:
  mu_(epsilon,phi)(R^3)<=2k integral_Omega |DW|,
  mu_phi(R^3)<=2k integral_Omega |DW|.                     (9.8)
The wall-normal calculation is
-partial_n f_phi=Re(exp(-i phi)partial_n U/p).
On Gamma_- one has partial_n U=-q; on Gamma_+ it is r. These give
the two signed densities in the theorem, including their critical sets.

For completeness, the loop from the independent clause of e1a has
unchanged phase period after multiplication by p^-1, since the phase
form changes by -k d.dx, an exact form. Multiplication by the constant
exp(-i phi) also leaves its period unchanged. A continuous loop in
C minus {0} with nonzero winding cannot omit the negative real ray:
on that ray's complement a continuous principal argument exists,
which would make the loop's total argument change zero.
Thus f_phi>0 at some point, and continuity gives T_phi!=0 and
|E_phi|>0. No positivity of a PARTICULAR mu_phi's total mass is
inferred from this alone.

The outgoing full layers in Section 1 have far-source columns
integral_Gamma± exp(-ik theta.y)(q or r)(y)dS_y.
The physical scattered fields are their negatives, and the complete
physical far fields agree. Evaluate at the SAME given theta=d:
  integral_Gamma- q/p=integral_Gamma+ r/p.                 (9.9)
For a real scalar t, (-t)_+=(|t|-t)/2 and t_+=(|t|+t)/2.
Apply these to the two wall densities after multiplying (9.9) by
exp(-i phi) and taking real parts. The signed wall integrals cancel,
giving
  mu_phi(walls)
   =(||Re(exp(-i phi)q/p)||_1
                      +||Re(exp(-i phi)r/p)||_1)/2.       (9.10)
This equality would be lost if r were arbitrary or a wall were deleted.

### 9.5 The phase-average measure, with its singular part identified

For a smooth test v, the identity
  integral v dmu_phi=integral T_phi Delta v
                   -2k integral_Ephi v Db_phi
shows that the pairing is measurable in phi: the functions of (x,phi)
on the right are measurable and bounded on the compact shell.
The uniform mass bound (9.8) and uniform approximation extend this
to continuous test pairings. Averaging these positive functionals
and applying Section 0.2 constructs the finite positive measure
bar_mu, defined by
  integral v dbar_mu=(2pi)^-1 integral_0^(2pi) integral v dmu_phi dphi.

Elementary scalar circle integration gives
  average_phi T_phi=rho/pi.
At a nonzero point write LOCALLY W=rho exp(i psi), and put
theta_phi=psi-phi. Then E_phi is cos theta_phi<0 and
  Db_phi=-D rho sin theta_phi-rho D psi cos theta_phi.
The average of its first term over that half circle is zero,
and the integral of cos theta over the negative-cosine half circle
is -2. Therefore
  average_phi(1_Ephi Db_phi)
     =rho Dpsi/pi=Im(conjugate(W)DW)/(pi rho).             (9.11)
At W=0 every E_phi indicator is zero; define the quotient on the right
as zero there. Its modulus is bounded by |DW|. Fubini is justified by
this bound and by (9.8), without choosing a global phase. Averaging
the full-space distribution equation and multiplying by pi yields
  Delta rho=2k 1_Omega Im(conjugate(W)DW)/rho dx+pi bar_mu. (9.12)
Compare (9.12) with (9.3). Their difference is a globally integrable
volume density, because |Im(conjugate(W)DW)|/rho<=|DW|.
Consequently the singular restrictions of pi bar_mu and nu coincide
on Z and both physical walls, with (9.7) already proved independently.

Away from Z, direct demodulation or J=j_0+k d rho^2 gives
  |J|^2/rho^3
     =|j_0|^2/rho^3
        +2k Im(conjugate(W)DW)/rho+k^2 rho.
Inserting this into the difference of (9.3) and (9.12) identifies
  pi bar_mu=1_(Omega minus Z)|j_0|^2/rho^3 dx
       +2|a_R|H^2 restricted to R+|q|dS_Gamma-+|r|dS_Gamma+.
In particular the demodulated phase energy is integrable as well.
The wall restrictions also follow directly from (9.10):
the circle average of |Re(exp(-i phi)z)| is 2|z|/pi.
One can justify restriction to each closed wall using continuous
distance cutoffs and bounded convergence, with (9.8) as domination.
Both constructions therefore agree even on wall-critical points.

### 9.6 Full balance, period-induced strictness, and source scope

Take total masses in (9.7) and use (9.3). This gives
  k^2 integral_Omega |U|
    =integral_(Omega minus Z) |J|^2/rho^3
       +2 integral_R |a_R|dH^2+||q||_1+||r||_1.           (9.13)
Every term is finite and nonnegative. To see strict positivity of the
first term, choose any nonzero component and the nonzero-period loop
provided by e1a. If J vanished at every point of that loop, the phase
one-form J/rho^2 would have zero integral, a contradiction. Hence J
is nonzero at a point in Omega minus Z. Continuity gives a small ball
where |J|^2/rho^3>0, so its integral is strictly positive. This proves
the claimed strict inequality without a global argument of U.
The wall contribution is itself positive: ccec states that {r!=0}
is dense on Gamma_+, so continuity and its nonempty smooth wall give
||r||_1>0. This establishes positivity for the phase average (and some
phases), not automatically for the original phase-zero mu.

Every term still involves the original complete source. Explicitly
  U=p-L_-,
  grad U=ik d p-integral_Gamma- q(y)grad_x Phi_k(x-y)dS_y,
  r(x)=ik(d.nu_+(x))p(x)
         -integral_Gamma- q(y)partial_nu+(x)Phi_k(x-y)dS_y.
The full incident term MUST be retained inside |r|. Its zero real
part after division by p only simplified the phase-zero real
projection in Section 2; it cannot be deleted from the amplitude.
The current and rho in (9.13) use these exact complex formulas.
The sheet coefficient uses the corresponding actual normal derivative.

Equation (9.13) is a necessary identity for this fixed field, and the
period supplies strictness. It is not a reverse outgoing estimate.
A contradiction would require independent information forcing the
opposite inequality, or an independently incompatible bound on the
same source load in Sections 4–6. No such information has been proved.
Nothing here permits varying q, r, U, a wall, k or d; differentiating
an unregularized measure in a field parameter; deleting a resonance;
or replacing a whole component by a cap. The general uniqueness
problem remains open.

## intuition
The full one-sided and radial convex regularizations retain both physical walls and every interior singular contribution. Their actual-source balances expose mixed Green and radiation terms; phase averaging gives a strict necessary amplitude balance, not a reverse source inequality.
