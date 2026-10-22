started_at_utc: 2026-10-11T19:58:15.367466+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a12c8b-693f-7e03-abdc-cac2535b9448
--------
user
Run_id: 20261011T195815Z_cd4800cc5ca0. Statement: # Full-shell positive-part and amplitude measures with the actual source remainder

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

. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T195815Z_cd4800cc5ca0/verification.json.
codex
I’ll use the three required verification skills in order, check the proof and its cited dependencies, and write the verdict JSON to the requested path.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Current human-authorized STAGE04 — 20261011T164627Z

The human explicitly authorized this NEW four-hour stage on the SAME original
main/thread/Goal/project. LIVE_STAGE.json and stage control/STAGE04_MAIN_INSTRUCTIONS.md
are authoritative. T0=2026-10-11T16:50:15.982444+00:00;
reserve20:47:15.982444UTC; absolute stop20:50:15.982444UTC;
no new long round after20:35:15.982444UTC. Stage03 is CLOSED; its deadline and
stop instructions below are historical, not current controls. No clock/budget reset.
Task commit5f44b92d484bd55c9767bfe890c8a58299c46727 is fully locally available.
Main read TASK, REVIEW, NEXT_STAGE_PLAN, HISTORY_AND_COVERAGE, all SOURCE_INDEX,
both complete specialist reviews, mandatory prior-final status/interface/handoff,
and historical FOUNDATIONS/COVERAGE. Proof reading is individually ledgered.
X is prioritized: genuine joint angle/transverse analytic normalization, both signs,
full source/PDE/J/nonresonant and later kernels, full signed column bound.
N first60–90minutes must target fixed ORIGINAL PAIR=>P and a new physical estimate=>notP;
H0/derivative rigidity is not global uniqueness. R may be empty. Reuse C006 periods/Haar.
One newly authorized whole N16 retry only after old interrupted run/free queue check.
Fifteen existing accepted facts were freshly fetched with proof by main and exact
S/P/predecessors match stage baseline. No resubmission of those facts.
Current18:50UTC: total18 accepted facts. N16 accepted184062570f94c998;
X18 accepted11da2d95328e9c19; WHOLE X19 acceptedd4f96bc7e23da36d.
All three have independent main native S/P/predecessor/full-log binding.
Xd4 establishes the full right reduction/source covariance, cubic RIGHT-row
method obstruction in its exact subfamily and complete scalar log identity;
no full signed-column estimate or general geometry follows. Existing max2_20
continues the full angular-dependent branch/log question with NO second call.
N21 naturally returned183952; main read full v2/audit/source ledger/report.
The complete cap/rim method result is AUTHOR-UNVERIFIED and quantifies loss of
source-gap decay after the actual compact restriction. Existing max22 now has
ONE whole native review, cap22, no fragment/retry or added MAIN10 consequence.
X20 terminal/released and completed native helper sub15 leave one verifier
slot; no helper overlaps it. Sub15 advice GM35f1f8616d4473c9 is not a fresh review.
MAIN06 sufficient axis-log estimate, MAIN09 general-a TWO branch equations,
MAIN10 generic-rim consequence and MAIN08 conormal-rank consumer remain advice.
Ops1821 relay read and ACKed, including later N21 recommendation. Its angular
PDE/rank check did not expand the frozen X20 review or duplicate N21.
No author receipt of a late file is inferred without evidence.
Ops1851 relay fully read19:01UTC, with X20 new section9 supplied-cone-axis
majorant. Its signed Hessian and conditional a=0 fixed-loss parameter derivative
bound are exposed UNVERIFIED advice for existing X20 only; no duplicate task
or review. Actual canonical-axis containment and inverse stay unpaid. N22
single frozen call began18:55:01UTC and remains pending at this reading.
Ops1851 triangular supplement fully read19:04 with X20 section9e. Main must
check delayed row indexing, including s=3, within current continuation.
Fixed-degree t=1/q compactification is not uniform control in degree; no
new task/review or enlargement of N22. The paired general-a supplied-data
map bound in9e is likewise not canonical-axis containment or an inverse.
Four model actors/one call maximum; preserve models/current desktop account.
Main synthesizes actual original-pair/geometry consumers. Ops owns existing independent
watchdog and stage04rootbranch publication/readback; no duplicate controls. Every formal
mathematical report links fixed published bodies/receipt first. No next stage.

## Current19:18UTC control update (supersedes earlier live statuses above)
N22 is accepted d3f5f9ce49d040a2 at complete cap/rim METHOD scope; main independently bound native S/P/pred/graph/full203452-byte log. Total19 accepted facts. The19:07 graph-copy false was a filename-selection error, transparently corrected in a separate record while the published original remains. No resubmission. Existing max23 now tests the whole-shell positive-part/actual-source sign with ZERO calls. Existing max2_21 has ONE whole new angular/supplied-axis/paired-boundary result review, after main read full190527 report and complete841-line manuscript. Actual PRE_X21 snapshot shows no pending verifier/helper. No d4 repeat or fragment. Canonical-axis containment/all-degree signed column estimate remain unproved. After terminal review, the same controlled round may test its precise lower-degree load; no second call. Main11 coefficientwise compactification and Main12 full-source cancellation remain advice. All original stage04 deadlines and cap persist.

Operator1921 phase-average relay read at19:32UTC: conditional full-two-wall forward/L1 projection and amplitude identity, with nonnegative interior nodal measure retained. Advice within N23 only, no new assignment/helper/call; X21 sole whole review unchanged. No source/sign contradiction is asserted. Main must check exact phase/wall signs and retain physical U,p,q,r.

Current19:37UTC: X21 ACCEPTED3a277d1db76a1842, independent main binding ALL PASS at complete supplied-axis/paired-boundary scope; total20facts. Sole review terminal and author released turn; existing X21 continues the already allocated actual canonical all-degree load, no second call. N23 and root/main phase-average/amplitude advice remain unverified. MAIN13 is a direct fixed-field amplitude regularization plus accepted1840 INTERIOR geometry only, not its wall-limit extension or a source-sign contradiction.

---
# Historical stage03 guidance (preserved verbatim below)

# Current authorized foundations continuation — 20261011T061631Z

The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.

Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.

General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.

Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.

Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.

Read latest completed native worker reports before any reassignment. Current latest before launch: max/20261010T200309Z.md and max2/20261010T200430Z.md. Use official pharos assign, finite per-round timeouts bounded by remaining time, .run_deadline, and pharos compute for mathematical computation. Every worker/helper/reviewer assignment includes identical absolute T_stop, this one-stage scope and explicit no-auto-continuation instruction. Workers may take meaningful follow-ups WITHIN this same remaining stage; no premature early-stage ending merely because a report finished. Main control beats at least every30min; global audit at4h; use actual clock.

Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.

Write all new outputs under stages/20261011T061631Z/. Live ROUTES.md and guidance may update; frozen old snapshots/stages stay untouched. Save BASELINE_USE, both actual frontier derivations, exact scope/first unpaid arrow, candidates/reviews/readbacks if any, RESULT, STATE_DELTA, DEPENDENCY_GRAPH, immutable official checkpoint. Root existing FINAL_READY/delivery belong to earlier stages; create stage-local readiness only. Use official .agents/skills/operation/checkpoint/scripts/publish_checkpoint.py and copy new published snapshot into this stage. Save timely partial reasoning and actual native reports before cutoff.

Ops handles separate new branch/archive and remote publication/readback; main does not modify Git remotes/worktrees. At absolute cutoff pause the existing Goal (never mark general goal complete/blocked just for checkpoint) and stop this stage's work. Shutdown does NOT wait for readiness, theorem, expert audit or upload. No next stage is authorized.

## Actual interruption state
The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.

## Account choice resolved — same-stage recovery
User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.

## Source correction received in resumed main, 2026-10-11
C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.

## Response-commutator caution, 2026-10-11T06:53Z
Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.

## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.

## Operator status steering07:32UTC
Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.

## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
Main finished full TASK/MATH_REVIEW/N_AUDIT/X_AUDIT and operator two-block note reading. Latest natural reports max102718 and max2_102814 were fully read before reassignment; both released/no active call. Native assign/start launched existing max round10 and max2 round13 at10:43UTC with absolute round caps10/13 and hard timeout5400. Current native status confirms both working. No helper or fact_submit turn; fourth actor slot reserved. N9777 and Xc3b already accepted, no duplicate calls. Main get_goal confirms original thread Goal active after auth reload. The previous turn made progress by completing packet reading and issuing both actual assignments.
N10: actual complete-source primitive-factor remainders, both transpose conditions, separate global consumer. X13: directly check off-compatibility recurrence, two residual blocks with ALLlowerstate, expand first noncanceling old-state term and actual reconstruction. Existing analytic/cyclic candidates stay frozen whole/unverified. Operator note is exposed advice, not independent reconstruction.
Substantive macro completed10:21--10:24 and immutable checkpoint1023 retained. Next beat10:51:05.888300UTC; then each original half-hour boundary. Every substantive progress delivery first needs fixed GitHub bodies/dependencies/receipts/readback; unchanged archived bodies may be linked, new work gets an incremental snapshot by ops. Do not create a duplicate automation. T0 unchanged06:21:05.888300UTC, reserve14:18:05.888300UTC, STOP14:21:05.888300UTC, no next stage.

## Stage04 live19:43 allocation
Main FULLY read N23 natural193444/body/audit/ledger and MAIN13, checked native onlymain+X21 actors/no pendingcall. Existingmax24 started19:43:27 cap24/timeout3798 with ONE whole positive-part/source plus independently checked amplitude consumer review; no fragment/duplicate accepted fact. X21 remains same postterminal all-degree continuation, no secondcall/helper. Sources and precise standard theorem locations must be audited. All stage04 deadlines unchanged.

Stage04 ops1951 advice read19:55:31: formal arcsinh left-row cancellation keeps Psi(R)y source, conditional on unverified symbol count. Main16 compares accepted d4 right-normal-form invariance; no analytic or canonical improvement inferred. Existing X22 signed source task only, no duplicate assignment/call/helper. N24 sole review unchanged.

exec
/bin/bash -lc 'cat ../fact_graph/facts/184062570f94c998.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
in Z by its definition,
so E is relatively closed. This proves the required exceptional-set
size from actual analyticity and the PDE; it was not assumed.

Local finiteness of sheet area needs a further argument; dimension
alone is not being used as an area bound. Write u=Re U, w=Im U. For
g=u or w and i=1,2,3 let

 T_(g,i)={X in Q': U=0, partial_i g!=0,
                         3(partial_i g)^2>=|grad g|^2}.   (3.2)

These are relatively compact semianalytic sets in the analytic ambient
neighborhood. Each fiber of the projection pi_i deleting coordinate i
is discrete: g has nonzero derivative along that coordinate at every
point of the fiber. Each connected component of such a fiber is one
point. (BM-F), on the compact closure of pi_i(Q'), therefore bounds
its number of points by a finite N_(g,i).

Every point of R is in at least one T_(g,i), because at least one of
grad u,grad w is nonzero and one coordinate component has modulus at
least its length divided by sqrt(3). On R cap T_(g,i), grad g is normal
to the sheet; hence the tangential area Jacobian of pi_i is
|n_i|=|partial_i g|/|grad g|>=1/sqrt(3).

Cover this measurable sheet subset by countably many local projection
graph charts, and make them disjoint by assigning overlaps to the
first chart. Ordinary graph change of variables on the pieces gives

 integral_(R cap T_(g,i)) |n_i|dH^2
    =integral_(pi_i(Q')) #((R cap T_(g,i)) cap pi_i^-1(z)) dz
    <=N_(g,i) area(pi_i(Q')).                             (3.3)

Thus each sheet subset has finite area, and the six choices cover R.
Together with H^2(E)=0 this proves H^2(Z cap closure(Q))<infinity.
It also proves the local area statements on arbitrary compact sets by
a finite cube cover. The component count of the entire shell is never
used in this proof.

## 4. Integrability of the normalized phase through every stratum

Still work in a fixed interior cube Q' and write S=u^2+w^2. On S>0,
direct differentiation gives

 partial_i omega_1=-w(u partial_i w-w partial_i u)/S^(3/2),
 partial_i omega_2= u(u partial_i w-w partial_i u)/S^(3/2). (4.1)

Let N_(i,j)(X) be the respective analytic numerator in (4.1).
The two sets

 X_(i,j,+)={X in Q': S>0, N_(i,j)>0},
 X_(i,j,-)={X in Q': S>0, N_(i,j)<0}                     (4.2)

are relatively compact semianalytic sets. Applying (BM-F) to pi_i
gives bounds b_(i,j,+), b_(i,j,-) on the numbers of connected
components of every coordinate-line fiber, uniformly over the compact
closure of pi_i(Q'). Each fiber component in (4.2) is an open interval.
On it omega_j is smooth, bounded between -1 and1, and monotone with
the stated sign. Its integral of |partial_i omega_j| is at most2:
first integrate on compact subintervals and then take the increasing
limit. Points where the numerator is zero make no contribution.
Lines on which U vanishes on an interval are harmless because the
derivative density in this argument is set to zero on Z. Fubini gives

 integral_(Q' minus Z) |partial_i omega_j| dX
    <=2(b_(i,j,+)+b_(i,j,-)) area(pi_i(Q'))<infinity.       (4.3)

Let g_U=1+sum_(i,j)|partial_i omega_j| off Z, extended by1 on Z.
This expression is defined throughout Omega and is integrable on Q'.
Finite cube covers show that it is locally integrable on Omega.
It can serve as the G_K in(1.7) on a fixed compact set. This is an
integrability assertion for the
classical derivative on the complement, not an assertion that omega
is W^(1,1) across a real sheet. Its possible jump is retained below.

There is also a useful uniform bound for the amplitude cutoffs. Let

 Y_(i,+)={X in Q':partial_i S>0},
 Y_(i,-)={X in Q':partial_i S<0}.

(BM-F) uniformly bounds their coordinate-line components. S is
monotone on each such interval. The total variation of
chi(S/epsilon^2) on one interval is at most

 Var(chi)=integral_1^4 |chi'(t)|dt,

independently of epsilon. Where partial_i S=0 its derivative vanishes.
Integrating along the line and then transversely proves

 sup_(epsilon>0) integral_Q' |grad chi_epsilon|dX<=C_(Q',U,chi).
                                                               (4.4)

In (4.3) and (4.4) no sublevel-volume exponent, transverse-zero
assumption, smooth zero boundary or assertion about a generic source
has been inserted. The constants concern the one fixed analytic U.

## 5. Full source vector and the integrable divergence

Expansion using LU=Lv_h=0 gives div J=div W_h=0. Off Z one has

 W_h=S grad B_h+2A_h J,  grad theta=J/S.                  (5.1)

Product differentiation gives exactly div V_(h,f)=ell_(h,f) there.
Indeed div(fW)=f'J.W/S and div(f'B J)=f''B e+f'J.grad B;
inserting(5.1) yields(1.3). This repeats the carrying identity inside
the present proof; the unverified round14 text is not a premise.

The expression that controls all rank-deficient strata is

 B_h J=Im(v_h bar omega) Im(bar omega grad U),
 V_(h,f)=f(omega)W_h
       +f'(omega)Im(v_h bar omega)Im(bar omega grad U).   (5.2)

It follows that, even arbitrarily near Z,

 |V_(h,f)|<=C_f(|U||grad v_h|+|v_h||grad U|).             (5.3)

At a critical zero U=grad U=0 this vector tends to zero, but that
pointwise observation will not be used in place of an integrated
flux estimate.

Smooth functions f,f' on the unit circle have smooth extensions to
an annulus about it with first derivative bounds depending on the
C^2 norm of f. Differentiating(5.2) off Z and using the complete
C^2 bounds(1.2), as well as bounded derivatives of the fixed U,
therefore gives

 |grad V_(h,f)|<=C_(Q',f)||h||g_U,
 |ell_(h,f)|<=C_(Q',f)||h||g_U.                          (5.4)

This proves precisely the L^1 domination needed later, uniformly for
all actual real L^2 sources. In particular a raw estimate involving
|grad U|^2/|U| is not being integrated across real sheets.
Equations(5.3) and(4.4) also give

 sup_epsilon ||V_(h,f).grad chi_epsilon||_L1(Q')
       <=C_(Q',f,chi)||h||.                              (5.5)

The conditional rank-two chart in MAIN30 checks correctly: in its
coordinates U=u+iw, the annulus has volume O(epsilon^2), V is bounded,
and grad chi has size O(epsilon^-1), giving O(epsilon)||h|| flux.
The present proof does not infer coverage from that chart. Instead
(4.3)--(5.5) are valid at every actual interior zero, including
rank-one thin zeros and critical zeros.

## 6. The two-sided regular-sheet identity

On a compact patch of R choose signed Fermi distance n and surface
coordinates s, with n increasing along its chosen unit normal. The
Euclidean metric is dn^2+g_ab(s,n)ds^a ds^b. Put
H=partial_n log sqrt(det g_ab). Equation(3.1) at n=0 gives

 U(s,n)=n a(s)-(H(s,0)/2)n^2a(s)+O(n^3),
 v_h(s,n)=w_h(s)+n z_h(s)+O(||h|| n^2),  a!=0.           (6.1)

These are the actual fields on a separated patch. The remainders and
the derivatives used below are bounded uniformly on the source ball;
this patch has a fixed lower bound on |a|. Its n^2 coefficient divided
by a is real. Thus the two phase traces are theta_a and theta_a+pi,
with O(n^2) corrections, and direct multiplication gives

 J_tan=O(n^2), J_n=O(n^3), e=O(n^2),
 A_h,B_h=O(||h||/|n|),
 partial_n B_h=O(||h||/n^2),
 grad_s B_h=O(||h||/|n|), ell_(h,f)=O(||h|| |n|).          (6.2)

Here the tangential estimates are in equivalent smooth chart norms;
there are no normal-tangential metric terms in Fermi coordinates.
Moreover

 W_h|_(n=0)=c_h n_vector,
 (B_h J)_tan=O(||h|| |n|), (B_h J)_n=O(||h|| n^2),
 V_n|_(0+)=f(theta_a)c_h,
 V_n|_(0-)=f(theta_a+pi)c_h.                              (6.3)

Integrate div V=ell separately on n>delta and n<-delta against a
smooth test supported in the tube. The outward interface normals are
-n_vector and +n_vector respectively. Bounds(6.2)--(6.3) and ordinary
dominated convergence as delta decreases to zero give

 -integral V.grad psi
     =integral psi ell
       +integral_(n=0) psi [f(theta_a)-f(theta_a+pi)]c_h dH^2.
                                                               (6.4)

This proves the claimed sign as well as both traces. Reversing the
normal replaces a by -a, theta_a by theta_a+pi and c_h by -c_h;
the product in(6.4) is unchanged.

For a fixed component C, each sufficiently small half-tube is connected
and lies in one component of Omega minus Z. Repeat the two integrations
only on the included sides. The resulting jump is exactly(1.10).
It is also unchanged under reversal of the normal, which swaps the
two indicators. This proves the local componentwise formula without
requiring the two sides to be globally different components.

## 7. Integrated removal of all remaining actual strata

We give the cutoff argument explicitly. For a smooth test psi compactly
supported in Q, choose a compact neighborhood K_1 of its support inside
Q'. The set E cap K_1 is compact and H^2-null by Section3. For each
delta>0 small, its Hausdorff-null property and compactness provide a
finite cover by balls B(x_j,r_j), centered on E cap K_1, such that

 0<r_j<delta, sum_j r_j^2<delta,

and all doubled balls lie inside Q'. Choose smooth phi_j equal to1 on
the ball, supported in its double, between0 and1, with
|grad phi_j|<=C/r_j. Put

 eta_delta=1-product_j(1-phi_j).

Then eta_delta=1 in a neighborhood of E cap K_1, its support shrinks
to that set, and

 integral |grad eta_delta| <=C sum_j r_j^2<C delta,
 volume(supp eta_delta)<=C sum_j r_j^3<C delta^2.          (7.1)

The first estimate follows by differentiating the finite product and
using that the remaining factors have modulus at most1. This is the
actual W^(1,1) capacity estimate used here. No tubular-volume estimate
for an unproved stratification is hidden in it.

The test psi(1-eta_delta) is supported away from E. Its support has a
finite cover by zero-free patches and the regular-sheet tubes of
Section6. A smooth partition of unity and(6.4) give

 -integral V.grad[psi(1-eta_delta)]
  =integral psi(1-eta_delta)ell
   +integral_R psi(1-eta_delta)[f(theta_a)-f(theta_a+pi)]c_h dH^2.
                                                               (7.2)

On the left, the only new cutoff term is bounded in absolute value by

 ||psi||_infinity ||V||_infinity integral|grad eta_delta|
       <=C_(psi,f)||h|| delta ->0.                       (7.3)

The remaining volume terms converge by(5.4). The sheet term converges
by the finite area from(3.3), the bound |c_h|<=C||h|| and pointwise
eta_delta->0 off E. This proves(1.5)--(1.7).

The same argument with 1_C V and 1_C ell proves(1.10)--(1.11): the
vector is still bounded by(5.3), its off-sheet density is bounded by
(5.4), and its sheet density by2||f||_infinity |c_h|. All error bounds
are independent of C. Thus every actual rank-deficient interior
stratum is included. No distribution or measure concentrated on E
survives the integrated estimate(7.3).

## 8. Full epsilon limit and exact complete-source kernels

At a fixed positive epsilon, chi_epsilon vanishes in a neighborhood
of every point of Z. Direct integration of the classical divergence
off Z, or testing the now proved distribution identity, gives

 integral psi V.grad chi_epsilon
     =-integral chi_epsilon psi ell
      -integral chi_epsilon V.grad psi.                  (8.1)

For a component, 1_C chi_epsilon is smooth near the support of psi:
near Z it vanishes, and away from Z each point has a neighborhood in
one component. The identical formula holds with integrals over C.
This does not require a finite number of global components.

From(1.5) and(8.1), for a fixed smooth test psi and a slightly larger
compact K_2 strictly inside Omega,

 |integral psi V.grad chi_epsilon-integral psi dmu|
  <=C_(psi,f)||h|| integral_(K_2 cap {|U|<=2epsilon}) g_U dX. (8.2)

The right side tends to zero: g_U is integrable, Z has volume zero,
and the sublevel indicators converge almost everywhere to zero.
This proves uniform convergence on the actual source ball along the
full limit. The same bound holds for every component, uniformly in C.
It does not assert an algebraic convergence rate independent of the
given analytic field.

By(5.5) the measures on the left have uniformly bounded local total
variation. Approximate any continuous compactly supported test
uniformly by smooth tests supported in a fixed larger compact set.
The approximation errors are bounded by that variation bound and the
bound for mu, uniformly in h and C. Apply(8.2) to the smooth tests and
then send their uniform approximation error to zero. This proves the
claimed locally weak measure convergence, including its source-ball
uniformity for each fixed continuous test.

For a fixed compactly supported smooth or continuous psi, the surviving
source functional is entirely explicit. Set

 K_(psi,f)(y)=integral_R psi(X)[f(theta_a(X))-f(theta_a(X)+pi)]
                         Im[q(y)P(X,y)bar a(X)]dH^2_X.    (8.3)

Only R in the support of psi contributes. It has finite area; the
integrand is bounded and orientation independent. Consequently Fubini
and Cauchy--Schwarz justify

 integral psi dmu_(h,f)=integral_Gamma- h(y)K_(psi,f)(y)dS_y,
 |integral psi dmu_(h,f)|<=C_(psi,f)||h||.                 (8.4)

The kernel is real and C^infinity in y on the complete Gamma_-: each
y derivative of qP is uniformly bounded on the separated compact
set times Gamma_-, and differentiation under the finite-area integral
is valid. No factor q is moved outside an imaginary part. For a
component replace the phase bracket in(8.3) by the bracket in(1.10).
It remains bounded and orientation independent; the same smooth-kernel
and source-ball statements follow. This also defines the functional
for every real L^2 source, not just smooth controls.

## 9. Parity, retained rigid controls, and exact non-conclusions

For the two-sided full-interior formula, a pi-periodic f makes(1.6)
zero for every actual source, before imposing any wall phase equation.
An antiperiodic f, f(theta+pi)=-f(theta), gives density2f(theta_a)c_h.
An arbitrary periodic f gives exactly its displayed difference; no
test class has been replaced. For a single component the pi-periodic
cancellation is available only when both adjacent sides belong to
that component. Its general formula remains(1.10).

The accepted actual rigid controls from ccec61f8b1a236b2 are

 v_b=ik(d.b)U-b.grad U, h_b=b.nu_-,
 v_K=-(KX).grad U, h_K=(KX).nu_-, K^T=-K, Kd=0.

At every regular interior sheet they have respectively
v_b=-(b.n)a and v_K=-((KX).n)a. Thus c_h=0 there; by the complete
classification above their entire interior singular measure vanishes.
This uses real physical displacements, not freely chosen traces.
It does not assert that these controls span a phase-compatible domain.

For comparison with the existing control problem, let
r=partial_nu+ U, A h=Im(bar r v_h|Gamma_+),
Hcal=ker A in real L^2, and
Hcal_0=closure_L2(Hcal cap C^infinity(Gamma_-;R)).
The present theorem is valid on all actual real L^2 sources and hence
on either of these spaces, but it proves neither that(8.3) annihilates
Hcal_0 nor that its value is nonzero for some admissible source.
It does not identify Hcal_0 with Hcal. The original outer primitive
divisor conditions of accepted9777c4cd61c4e2fd remain separate.

There is a precise simplification of the remaining INTERIOR condition.
For any one actual source h, the following are equivalent:

 (i) mu_(h,f)=0 on Omega for every smooth periodic f;
 (ii) mu_(h,cos)=mu_(h,sin)=0 on Omega;
 (iii) c_h(X)=-Im[v_h(X)bar(partial_n U(X))]=0 for every X in R.

The implication(i)->(ii) is immediate. For(ii)->(iii), the two
densities in(1.6) are2cos(theta_a)c_h and2sin(theta_a)c_h.
Their vanishing as measures forces c_h=0 almost everywhere on
each sheet patch, since cos^2(theta_a)+sin^2(theta_a)=1.
Continuity of the actual traces on that patch makes it zero at
every point: any nonzero value would persist on a patch of positive
surface area. Formula(1.6) proves(iii)->(i). No sign or positivity
argument is used. If R is empty, all three conditions are vacuous.

Accordingly, simultaneous vanishing of all these interior defects
for all h in Hcal_0 is equivalent to the still-unproved exact
source condition

 Im[q(.)P(X,.)bar(partial_n U(X))] belongs to Hcal_0^perp
                         for every X in R.               (9.1)

The normal orientation changes the kernel's sign and not the
condition. Each point kernel is a smooth real L^2 source function
by compact interior separation. By the definition of Hcal_0 and
continuity of these point functionals, testing every smooth h in
ke
exec
/bin/bash -lc 'cat ../fact_graph/facts/ccec61f8b1a236b2.md ../fact_graph/facts/e1a550f65eb9c368.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
ner obstacle is bounded. Equation (1.1) gives

 Im(exp(-i theta_*)U(t_j d))=1+O(1/t_j),

contradicting its identical vanishing. Hence a nonzero period
exists on each C.

Every closed-loop period of alpha is in 2pi Z. Subdivide the
loop into finitely many local-argument neighborhoods and add
the argument increments. Initial and final U/|U| agree, so
the total change is an integer multiple of 2pi. This proves
the full integer assertion in (1.2).

## 5. Comparison with MAIN24's two-wall test

The weaker MAIN24 premise was one smooth real theta on the entire
open shell such that J=S grad theta. It too is prohibited, and
its sharper wall error checks as stated.

At either complete wall use the inward coordinate n. Smooth
Dirichlet/Helmholtz data give
U=n a-(H_in/2)n²a+O(n³), uniformly even where a=0.
The n² coefficient is a REAL multiple of a, hence
J.normal_in=O(n³). Choose a distance cutoff chi_sigma which
vanishes within sigma of both walls and equals one beyond
2sigma. The test chi_sigma arctan(theta) has error bounded by

 C sigma³ * sigma^(-1) * sigma=C sigma³

after integrating each collar. The bounded arctangent controls
a phase that diverges near a wall. Fatou again forces J=0,
followed by the connected-G_- contradiction in Section4.
There is no suppressed second-wall flux.

The |U| cutoff in Sections2--3 is stronger: it works with a
phase on only one component and simultaneously controls all
physical walls and all intervening interior zeros. This stronger
argument is the exposed ROOT contribution, read and checked
within the existing N13 assignment. Both arguments are included in the present submission; no prior acceptance of either is assumed.

## 6. The exact topology/source premise still missing

If U were nowhere zero in the shell, zero periods of Im(dU/U)
would supply the prohibited global phase by path integration.
If U=f V with a GLOBAL smooth real f and GLOBAL nonvanishing
complex V, then

 J=f² Im(bar V grad V)=S Im(dV/V).

Zero periods of Im(dV/V) would again supply a prohibited phase,
including through zeros of f. The same applies if that phase
one-form extends smoothly and exactly over the complete shell.

These are additional premises. Accepted9777 supplies LOCAL
primitive factors of the outer normal derivative and local
actual-source divisibility criteria. It gives neither a global
real factorization of U nor zero periods, a simply connected
shell, or control of the phase map on every nodal component.
A nonzero period may arise from an original shell handle,
from zeros, or from another global loop arrangement not
classified here. No small-meridian or rank-two-stratum
conclusion is inferred.

In the critical patch of the round13 source calculation,
gamma!=0 pushes the transverse root off the real n>0 slice.
The field is consequently nonzero in that LOCAL collar and
has a local smooth argument on a small contractible chart.
This does not contradict (1.2): the chart is not an entire
component of the nodal complement, and testing only its
divergence would leave its artificial side-boundary flux.

Finally (1.2) concerns U alone. It sets no additional actual
control moment c_h(s,0) equal to zero. The source calculation
has the positive quantity

 Q_psi(h)=K_* integral psi_0² j_0 g_0^{tt}
           |e r_0|^(7/3)|gamma|^(-2/3)[c_h(s,0)/e]² ds

on BOTH sides of its leading signed identity.
Its first unpaid step is M_0(s,.) perpendicular to Hcal_0,
plus all other factor and stratum conditions from accepted9777.
There is no identified correlation between the forced global
period and that real moment which makes it vanish.

There is a direct test of the suggested phase/source connection.
On any fixed closed loop with U!=0, the field-direction differential
of the one-form in the ACTUAL v_h direction is

 delta[Im(dU/U)]=Im[(U dv_h-v_h dU)/U²]=d Im(v_h/U).

Its period is zero for every actual h, without using Ah=0.
No equal-data path is assumed; this is a pointwise differential
formula for the field and its actual derivative. It shows why
preservation of the integer winding on existing loops adds no
linear divisor-moment equation. It makes no assertion about
creation, motion or topology changes of zeros.

Route assessment: no for obtaining source annihilation from
the leading imaginary energy identity alone; uncertain for a
new estimate that uses the actual complete source and the
global phase periods together. The consumer remains a necessary
condition compatible with unexcluded original pairs.
General N/X/CB/SC remain unresolved.


## Part III. Explicit assembly checks

For the cutoff kernel in the statement, insert B_tau=-integral h k_B and grad B_tau=-integral h grad k_B into L_tau=-2integral psi D_tau B_tau grad B_tau.grad psi. Both negative signs cancel inside the product, yielding the displayed negative double-source formula. Compact separation justifies Fubini exactly as for (3.6).

For the final fixed-loop source formula, compactness of the loop and its separation from Gamma_- give uniform differentiated qP kernels, and min_ell|U|>0. Differentiate the quotient under the source integral. For each y the real function Im[q(y)P(X,y)/U(X)] is single valued on the loop; the integral of its differential is zero by endpoint cancellation on its finitely many smooth segments. This proves the stated kernelwise identity for every real L2 h, before the phase constraint.

In Section5 of Part I, the precise quotient decomposition behind the first estimate is
B_tau-B^0=(H_h-C_2 eta/n)T/Q-C_1 eta/Q+C_0(eta/n)(Q-Q_0)/(Q Q_0),
where C_h=C_0+n C_1+T C_2 and Q-Q_0=epsilon_0^2(n l_1+T l_2). Its coefficients and their derivatives have the uniform bounds given there. This clarifies that every denominator remains in the argument; no numerator-only approximation is taken.

## intuition
The actual simple critical divisor displaces quadratically off the real transverse slice. Its complete imaginary quotient energy and signed current have the same positive tau^(-1/3) source coefficient. The separate original-field component-period necessity cannot supply the missing moment by fixed-loop linearization.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc "rg -n -i -C 5 'do not cite|must not cite|forbid|reference|source' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
5-are authoritative. T0=2026-10-11T16:50:15.982444+00:00;
6-reserve20:47:15.982444UTC; absolute stop20:50:15.982444UTC;
7-no new long round after20:35:15.982444UTC. Stage03 is CLOSED; its deadline and
8-stop instructions below are historical, not current controls. No clock/budget reset.
9-Task commit5f44b92d484bd55c9767bfe890c8a58299c46727 is fully locally available.
10:Main read TASK, REVIEW, NEXT_STAGE_PLAN, HISTORY_AND_COVERAGE, all SOURCE_INDEX,
11-both complete specialist reviews, mandatory prior-final status/interface/handoff,
12-and historical FOUNDATIONS/COVERAGE. Proof reading is individually ledgered.
13-X is prioritized: genuine joint angle/transverse analytic normalization, both signs,
14:full source/PDE/J/nonresonant and later kernels, full signed column bound.
15-N first60–90minutes must target fixed ORIGINAL PAIR=>P and a new physical estimate=>notP;
16-H0/derivative rigidity is not global uniqueness. R may be empty. Reuse C006 periods/Haar.
17-One newly authorized whole N16 retry only after old interrupted run/free queue check.
18-Fifteen existing accepted facts were freshly fetched with proof by main and exact
19-S/P/predecessors match stage baseline. No resubmission of those facts.
20-Current18:50UTC: total18 accepted facts. N16 accepted184062570f94c998;
21-X18 accepted11da2d95328e9c19; WHOLE X19 acceptedd4f96bc7e23da36d.
22-All three have independent main native S/P/predecessor/full-log binding.
23:Xd4 establishes the full right reduction/source covariance, cubic RIGHT-row
24-method obstruction in its exact subfamily and complete scalar log identity;
25-no full signed-column estimate or general geometry follows. Existing max2_20
26-continues the full angular-dependent branch/log question with NO second call.
27:N21 naturally returned183952; main read full v2/audit/source ledger/report.
28-The complete cap/rim method result is AUTHOR-UNVERIFIED and quantifies loss of
29:source-gap decay after the actual compact restriction. Existing max22 now has
30-ONE whole native review, cap22, no fragment/retry or added MAIN10 consequence.
31-X20 terminal/released and completed native helper sub15 leave one verifier
32-slot; no helper overlaps it. Sub15 advice GM35f1f8616d4473c9 is not a fresh review.
33-MAIN06 sufficient axis-log estimate, MAIN09 general-a TWO branch equations,
34-MAIN10 generic-rim consequence and MAIN08 conormal-rank consumer remain advice.
--
49-Main synthesizes actual original-pair/geometry consumers. Ops owns existing independent
50-watchdog and stage04rootbranch publication/readback; no duplicate controls. Every formal
51-mathematical report links fixed published bodies/receipt first. No next stage.
52-
53-## Current19:18UTC control update (supersedes earlier live statuses above)
54:N22 is accepted d3f5f9ce49d040a2 at complete cap/rim METHOD scope; main independently bound native S/P/pred/graph/full203452-byte log. Total19 accepted facts. The19:07 graph-copy false was a filename-selection error, transparently corrected in a separate record while the published original remains. No resubmission. Existing max23 now tests the whole-shell positive-part/actual-source sign with ZERO calls. Existing max2_21 has ONE whole new angular/supplied-axis/paired-boundary result review, after main read full190527 report and complete841-line manuscript. Actual PRE_X21 snapshot shows no pending verifier/helper. No d4 repeat or fragment. Canonical-axis containment/all-degree signed column estimate remain unproved. After terminal review, the same controlled round may test its precise lower-degree load; no second call. Main11 coefficientwise compactification and Main12 full-source cancellation remain advice. All original stage04 deadlines and cap persist.
55-
56:Operator1921 phase-average relay read at19:32UTC: conditional full-two-wall forward/L1 projection and amplitude identity, with nonnegative interior nodal measure retained. Advice within N23 only, no new assignment/helper/call; X21 sole whole review unchanged. No source/sign contradiction is asserted. Main must check exact phase/wall signs and retain physical U,p,q,r.
57-
58:Current19:37UTC: X21 ACCEPTED3a277d1db76a1842, independent main binding ALL PASS at complete supplied-axis/paired-boundary scope; total20facts. Sole review terminal and author released turn; existing X21 continues the already allocated actual canonical all-degree load, no second call. N23 and root/main phase-average/amplitude advice remain unverified. MAIN13 is a direct fixed-field amplitude regularization plus accepted1840 INTERIOR geometry only, not its wall-limit extension or a source-sign contradiction.
59-
60----
61-# Historical stage03 guidance (preserved verbatim below)
62-
63-# Current authorized foundations continuation — 20261011T061631Z
64-
65:The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.
66-
67-Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.
68-
69:General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.
70-
71-Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.
72-
73-Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.
74-
--
82-
83-## Actual interruption state
84-The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.
85-
86-## Account choice resolved — same-stage recovery
87:User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.
88-
89:## Source correction received in resumed main, 2026-10-11
90-C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.
91-
92-## Response-commutator caution, 2026-10-11T06:53Z
93-Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.
94-
--
99-## Operator status steering07:32UTC
100-Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.
101-
102-## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
103-Main finished full TASK/MATH_REVIEW/N_AUDIT/X_AUDIT and operator two-block note reading. Latest natural reports max102718 and max2_102814 were fully read before reassignment; both released/no active call. Native assign/start launched existing max round10 and max2 round13 at10:43UTC with absolute round caps10/13 and hard timeout5400. Current native status confirms both working. No helper or fact_submit turn; fourth actor slot reserved. N9777 and Xc3b already accepted, no duplicate calls. Main get_goal confirms original thread Goal active after auth reload. The previous turn made progress by completing packet reading and issuing both actual assignments.
104:N10: actual complete-source primitive-factor remainders, both transpose conditions, separate global consumer. X13: directly check off-compatibility recurrence, two residual blocks with ALLlowerstate, expand first noncanceling old-state term and actual reconstruction. Existing analytic/cyclic candidates stay frozen whole/unverified. Operator note is exposed advice, not independent reconstruction.
105-Substantive macro completed10:21--10:24 and immutable checkpoint1023 retained. Next beat10:51:05.888300UTC; then each original half-hour boundary. Every substantive progress delivery first needs fixed GitHub bodies/dependencies/receipts/readback; unchanged archived bodies may be linked, new work gets an incremental snapshot by ops. Do not create a duplicate automation. T0 unchanged06:21:05.888300UTC, reserve14:18:05.888300UTC, STOP14:21:05.888300UTC, no next stage.
106-
107-## Stage04 live19:43 allocation
108:Main FULLY read N23 natural193444/body/audit/ledger and MAIN13, checked native onlymain+X21 actors/no pendingcall. Existingmax24 started19:43:27 cap24/timeout3798 with ONE whole positive-part/source plus independently checked amplitude consumer review; no fragment/duplicate accepted fact. X21 remains same postterminal all-degree continuation, no secondcall/helper. Sources and precise standard theorem locations must be audited. All stage04 deadlines unchanged.
109-
110:Stage04 ops1951 advice read19:55:31: formal arcsinh left-row cancellation keeps Psi(R)y source, conditional on unverified symbol count. Main16 compares accepted d4 right-normal-form invariance; no analytic or canonical improvement inferred. Existing X22 signed source task only, no duplicate assignment/call/helper. N24 sole review unchanged.

codex
I’m checking the dependency scopes first, particularly the independent phase-period conclusion and the interior nodal-geometry result. Those determine whether the later strictness and measure-classification arguments apply.
exec
/bin/bash -lc "rg -n '"'^## (statement|proof)|phase period|independent|locally.*null|nonzero.*period|nonzero period'"' ../fact_graph/facts/ccec61f8b1a236b2.md ../fact_graph/facts/e1a550f65eb9c368.md ../fact_graph/facts/184062570f94c998.md ../fact_graph/facts/4438cebb4584682f.md ../fact_graph/facts/2abf707933a28273.md ../fact_graph/facts/d3f5f9ce49d040a2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../fact_graph/facts/184062570f94c998.md:10:## statement
../fact_graph/facts/184062570f94c998.md:94:The displayed density is independent of the local orientation. The
../fact_graph/facts/184062570f94c998.md:145:The bounds and convergence estimates below are independent of C. No
../fact_graph/facts/184062570f94c998.md:160:integrand is bounded and orientation independent. Consequently Fubini
../fact_graph/facts/184062570f94c998.md:171:It remains bounded and orientation independent; the same smooth-kernel
../fact_graph/facts/184062570f94c998.md:254:## proof
../fact_graph/facts/184062570f94c998.md:345:The displayed density is independent of the local orientation. The
../fact_graph/facts/184062570f94c998.md:396:The bounds and convergence estimates below are independent of C. No
../fact_graph/facts/184062570f94c998.md:450:Matlas search independently located the exact fiber statement in
../fact_graph/facts/184062570f94c998.md:590:independently of epsilon. Where partial_i S=0 its derivative vanishes.
../fact_graph/facts/184062570f94c998.md:748:are independent of C. Thus every actual rank-deficient interior
../fact_graph/facts/184062570f94c998.md:777:It does not assert an algebraic convergence rate independent of the
../fact_graph/facts/184062570f94c998.md:796:integrand is bounded and orientation independent. Consequently Fubini
../fact_graph/facts/184062570f94c998.md:807:It remains bounded and orientation independent; the same smooth-kernel
../fact_graph/facts/ccec61f8b1a236b2.md:10:## statement
../fact_graph/facts/ccec61f8b1a236b2.md:154:   to exhaust ker B, nor to give independent nonzero normal velocities
../fact_graph/facts/ccec61f8b1a236b2.md:303:## proof
../fact_graph/facts/ccec61f8b1a236b2.md:317:This proof uses standard analysis. It is not claimed to be independent of
../fact_graph/facts/ccec61f8b1a236b2.md:727:this forcing is independent of t because V_0 vanishes near S_R. The inverse exists for small t by a
../fact_graph/facts/ccec61f8b1a236b2.md:969:or that its velocities are independent at a symmetric geometry, is made.
../fact_graph/facts/ccec61f8b1a236b2.md:993:Thus two points have real-linearly-independent q^2 values. Smooth real
../fact_graph/facts/ccec61f8b1a236b2.md:996:real-linearly independent. Fix such h_1,h_2, supported inside Sigma.
../fact_graph/facts/ccec61f8b1a236b2.md:1012:The two chosen controls have independent far-field coefficients at -d.
../fact_graph/facts/d3f5f9ce49d040a2.md:10:## statement
../fact_graph/facts/d3f5f9ce49d040a2.md:255:## proof
../fact_graph/facts/d3f5f9ce49d040a2.md:588:constants independently of the order. Deleting B_j to retain only a
../fact_graph/facts/2abf707933a28273.md:7:external_refs: [{"key": "AG2020-published", "authors": ["Annalena Albicker", "Roland Griesmaier"], "title": "Monotonicity in inverse obstacle scattering on unbounded domains", "year": 2020, "doi": "10.1088/1361-6420/ab98a3", "cited_for": "Lemma 2.1; (2.4)-(2.5) and scattering unitarity; Theorem 3.2(a,b,d,e); (3.5); separated-boundary transfer mechanism in Theorem 5.3(a). No Theorem 3.2(c) or Theorem 5.5 nonresonance substitution.", "grounding": "Task-specified exact published primary text; compared with task-specified March 2020 preprint. DOI web access failed; local original available.", "inspected_locations": "Published pp.3-7, 8, 12-15; source audit file records exact meanings and applicability.", "journal": "Inverse Problems 36, 085014", "local_pdf": "literature/papers/Albicker_Griesmaier_2020_published.pdf", "version": "Published version, 20 August 2020"}, {"key": "XXZ2017v1", "authors": ["Xiaoxu Xu", "Bo Zhang", "Haiwen Zhang"], "title": "Uniqueness in inverse scattering problems with phaseless far-field data at a fixed frequency", "arxiv": "1709.07878v1", "year": 2017, "cited_for": "Normalization and retained-kernel comparison: Lemmas 3.1,3.3(a),3.4(1,2),3.5, Theorem 3.7, Lemma 3.8(a), Theorem 3.9; reciprocity formula immediately before (4.8) for the supplementary opposite-row identity.", "grounding": "search_arxiv_theorems complete-statement query returned this paper; exact numbering checked in original. Current arXiv abstract page lists only v1.", "inspected_locations": "Section 3 printed pp.6-13 and reciprocity on p.14.", "local_pdf": "literature/papers/1709.07878v1.pdf"}, {"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorems 2.10, 2.15(s=0), 2.21 and 2.31 for exterior existence, bounded DtN and local H1 continuity; Lemmas 2.5–2.8 and proof of 2.4 for outgoing uniqueness and interior continuation; Appendix A.4 pp.279–281 trace/right inverse/duality/normal trace; compact embedding in proof of 2.27 p.126.", "grounding": "Complete-statement search_arxiv_theorems query for exterior DtN returned unrelated statements; exact published author source found through shared source audit and read directly. No arXiv identifier asserted.", "inspected_locations": "Printed pp.104–106,109–110,116–117,126–129,279–281 of the archived original, and displayed proofs/referrals; no claim to have read cited McLean/Costabel/Colton–Kress proofs.", "journal": "Acta Numerica 21, 89–305", "local_pdf": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf", "url": "https://people.bath.ac.uk/eas25/acta_numerica_final.pdf"}, {"key": "Hunter-PDE-Ch4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4: Elliptic PDEs", "cited_for": "Theorems 4.30–4.31, printed pp.114–116: zero-Dirichlet boundary H^(m+2) regularity with H^m forcing and retained L2 term; only the ancillary higher-boundary-norm assertion in proof §9. Interior and point estimates are derived in the addendum.", "grounding": "Primary mathematical theorem search for trace/regularity returned nonmatching papers; followed existing primary-source audit and read exact author original. No arXiv identifier or publication year is invented.", "inspected_locations": "Original author-hosted Chapter 4, Theorems 4.27–4.28 and proof pp.112–114, lower-order boundary proof and Theorem4.31 p.116, read through PDF reader. No local full-PDF archive or independently read deeper textbook proof is claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf"}]
../fact_graph/facts/2abf707933a28273.md:10:## statement
../fact_graph/facts/2abf707933a28273.md:88:Write q_d=T*δ_d for the extension constructed in the proof, independently
../fact_graph/facts/2abf707933a28273.md:184:## proof
../fact_graph/facts/2abf707933a28273.md:587:   reported as a book independently read the 17:08Z author round. The real-frequency
../fact_graph/facts/2abf707933a28273.md:715:limitation is independently derived from the actual physical maps.
../fact_graph/facts/2abf707933a28273.md:822:The value is independent of L because two lifts differ by an H¹_0
../fact_graph/facts/2abf707933a28273.md:865:textbook proof reference was not independently read. No local full-PDF
../fact_graph/facts/4438cebb4584682f.md:10:## statement
../fact_graph/facts/4438cebb4584682f.md:34:## proof
../fact_graph/facts/e1a550f65eb9c368.md:10:## statement
../fact_graph/facts/e1a550f65eb9c368.md:56:The expression is independent of a local choice of argument. Work on
../fact_graph/facts/e1a550f65eb9c368.md:64:independently of h and of the regulator. Put psi_0(s)=psi(s,0,0).
../fact_graph/facts/e1a550f65eb9c368.md:291:Finally, independently of the extra LOCAL divisor assumptions, there
../fact_graph/facts/e1a550f65eb9c368.md:294:alpha_ph=Im(dU/U) has a nonzero period: some closed piecewise smooth
../fact_graph/facts/e1a550f65eb9c368.md:322:## proof
../fact_graph/facts/e1a550f65eb9c368.md:372:The expression is independent of a local choice of argument. Work on
../fact_graph/facts/e1a550f65eb9c368.md:380:independently of h and of the regulator. Put psi_0(s)=psi(s,0,0).
../fact_graph/facts/e1a550f65eb9c368.md:558:INWARD normal trace, not an independently prescribed datum:
../fact_graph/facts/e1a550f65eb9c368.md:908:We estimate the actual current independently of the energy identity.
../fact_graph/facts/e1a550f65eb9c368.md:1023:second equation of (1.10), independently of R_tau.
../fact_graph/facts/e1a550f65eb9c368.md:1046:We have already derived energy and current asymptotics independently.
../fact_graph/facts/e1a550f65eb9c368.md:1195:a nonzero period on EVERY connected component of {U!=0} in Omega.
../fact_graph/facts/e1a550f65eb9c368.md:1196:That complete proof is included in Part II below, with its |U|-cutoff error and original-source scope. It is credited to that exposed advice and is not an independent reconstruction or a new source-annihilation estimate.
../fact_graph/facts/e1a550f65eb9c368.md:1204:do not make the phase periods zero, and do not make the shell simply
../fact_graph/facts/e1a550f65eb9c368.md:1264:periods make the integral independent of path. Local primitives
../fact_graph/facts/e1a550f65eb9c368.md:1346:contradicting its identical vanishing. Hence a nonzero period
../fact_graph/facts/e1a550f65eb9c368.md:1400:A nonzero period may arise from an original shell handle,
../fact_graph/facts/e1a550f65eb9c368.md:1442:global phase periods together. The consumer remains a necessary

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
exec
/bin/bash -lc "sed -n '10,302p' ../fact_graph/facts/ccec61f8b1a236b2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
# Real boundary controls at an original nested matching pair

This is an intermediate real boundary-control proposition. It does not
assert exclusion of a fixed matching pair or general CB uniqueness.

Fix k>0 and d in S^2 before choosing the obstacles, and set
p(x)=exp(ik d dot x), with coefficient one. Let D_- and D_+ be nonempty
bounded open subsets of R^3 with complete one-sided embedded C-infinity
boundaries Gamma_- and Gamma_+. Each material, its entire boundary, and
its own exterior G_±=R^3 minus closure(D_±) are connected. Assume
closure(D_-) is compactly contained in D_+; these are the original CB
obstacles. Let U_±=p+s_± solve (Delta+k^2)U_±=0 in G_± and U_±=0 on
Gamma_±, with s_± outgoing. Suppose their complete complex far fields
agree at every theta in S^2 in the convention
s(R theta)=exp(ikR) F(theta)/(4 pi R)+O(R^-2).
Let U=U_-[p]. Thus U=0 on both complete walls and U=U_+[p] outside D_+.
Put Omega=D_+ minus closure(D_-), L=Delta+k^2, and

    q=partial_(nu_-)U on Gamma_-,    r=partial_(nu_+)U on Gamma_+,

where both normals point from the respective material into its own fluid.
Let G(z,x) be the outgoing Dirichlet Green function for G_-, normalized
by L_z G(z,x)=-delta_x, and set

    P(x,y)=partial_(nu_y)G(x,y),  x in Gamma_+, y in Gamma_-.

For every h in C-infinity(Gamma_-;R), let v_h be the unique outgoing
solution with Lv_h=0 in G_- and complete trace v_h=-h q on Gamma_-.
Define the real linear maps

    A h=Im(conjugate(r) v_h|Gamma_+),
    B(h,g)=v_h|Gamma_+ + g r,  g in C-infinity(Gamma_+;R).

All integrals below use the induced surface area measure. C-infinity
spaces have their usual Frechet topology. A complex L2 space used as a
target of a real operator has the real inner product
Re integral a conjugate(b); a product of real L2 spaces has the sum
inner product. A real distribution on a compact wall is a continuous
real linear functional on its real smooth functions. Complex
distributions and their conjugates are defined by complexification.

## Proposition

1. **Exact adjoints and ranges.** The trace is

       v_h(x)=-integral_(Gamma_-) h(y) q(y) P(x,y) dS_y.       (1)

   Consequently A has a smooth real kernel and extends compactly from
   real L2(Gamma_-) to real L2(Gamma_+). The integral in (1), evaluated
   away from Gamma_-, extends the cross-wall trace to real L2 h.
   Multiplication g->g r is bounded on L2, so B extends boundedly as

       B:L2(Gamma_-;R) x L2(Gamma_+;R) -> L2(Gamma_+;C),

   with its target regarded as real. Compactness of B is not asserted.
   For real f in L2(Gamma_+), put

       W_f(z)=integral_(Gamma_+) G(z,x) f(x) conjugate(r(x)) dS_x.

   Its real L2 adjoint is

       A* f=-Im(q partial_(nu_-)W_f).                         (2)

   For complex lambda in L2(Gamma_+), put
   Z_lambda(z)=integral G(z,x) conjugate(lambda(x)) dS_x.
   Then the real Hilbert adjoint on the just specified product domain is

       B*lambda=(-Re(q partial_(nu_-)Z_lambda),
                         Re(r conjugate(lambda))).          (3)

   The L2 closures of the ranges are exactly the orthogonal complements
   of these kernels; the smooth ranges have the same L2 closures as
   the extended L2 ranges. For C-infinity range closure the same
   formulas hold with distributional transposes and all real/complex
   distributions on Gamma_+ as the dual variables. In this assertion
   W_f and Z_lambda near Gamma_- are distributional pairings with the
   smooth, separated Green kernel; Re and Im of distributions and
   multiplication by smooth q,r are taken distributionally. No trace
   on Gamma_+ or finite-energy potential is claimed for an arbitrary
   distributional multiplier. On the open set r!=0, the second
   equation in (3) locally means lambda=i r f with f real. If lambda=i r f
   holds globally with real f in the stated scalar domain, then
   B*(i r f)=(A*f,0). A local quotient need not extend in that domain;
   in particular a quotient of an L2 lambda need not be in L2 near a
   zero of r. No critical-zero distribution is deleted, and no local
   parametrization is substituted for the full adjoint (3). These
   closure statements do not assert exact solvability.

2. **The full smooth matching domain.** B(h,g)=0 is equivalent to equality
   of the complete first shape derivatives of the two far fields, with
   the original k,d and coefficient-one p fixed. It does not assert an
   equal-data path. Precisely, for real compactly supported smooth
   ambient vector fields V_- and V_+ whose normal components on the
   respective walls are h and g, let D_j(t)=(Id+t V_j)(D_j) for small
   real t. Each full complex FF4 far field is differentiable at t=0
   uniformly in observation direction, its derivative depends only on
   that normal component, and the stated equality concerns these two
   derivatives at zero. The set r!=0 is dense in Gamma_+.
   A given real smooth h admits a real smooth g with B(h,g)=0 if and only
   if A h=0 and the real function

       g=-Re(conjugate(r)v_h)/|r|^2 on {r!=0}                (4)

   has a smooth extension to the whole Gamma_+. That extension is unique
   and the equality B(h,g)=0 holds also at every zero of r. In particular
   v_h=0 is necessary at these zeros; it alone does not certify (4).
   The graph ker B in the product C-infinity spaces is closed. No
   closedness of its projection to h, or of the smooth module
   r C-infinity(Gamma_+;R), is asserted.

   Under the additional explicit hypothesis that every zero of r is
   transverse as a map Gamma_+->C=R^2, A h=0 is sufficient for smooth
   matching. In that case the matching domain is exactly ker A. No
   transversality of the actual r is assumed in the general assertion.

3. **A forced physical annihilator and the retained translations.** One has

       W_1=conjugate(U) in Omega,       W_1=0 outside closure(D_+),
       A*1=0,                          B*(i r)=0,
       integral_(Gamma_+) conjugate(r) v_h
                      =-integral_(Gamma_-) h |q|^2 in R.      (5)

   Thus range(A) is contained in the mean-zero real functions. Every
   pair in ker B obeys

       integral_(Gamma_+) g |r|^2=integral_(Gamma_-) h |q|^2.  (6)

   For each constant real b in R^3, the pair
   (h,g)=(b dot nu_-,b dot nu_+) belongs to ker B, including at zeros of r.
   Its field is v_h=ik(d dot b)U-b dot grad U. This is the derivative of
   common translations, whose common far field changes by the factor
   exp(ik t(d-theta) dot b). Equality, rather than the common datum, is
   preserved. In particular

       integral_(Gamma_+) nu_+ |r|^2
                      =integral_(Gamma_-) nu_- |q|^2.         (7)

   Axial rotations are retained as well. For every real skew-symmetric
   3 by 3 matrix K with Kd=0, put R_t=exp(tK). The normal velocities
   h=(Kx) dot nu_- and g=(Kx) dot nu_+ belong to ker B and have
   field v_h=-(Kx) dot grad U. The common far field of the rotated
   pair R_t D_-,R_t D_+ is F(R_t^{-1}theta). This preserves equality
   of the two data. These rotations and translations are not asserted
   to exhaust ker B, nor to give independent nonzero normal velocities
   when a geometry has a stabilizer.

4. **An actual source-sensitive rank statement.** For any nonempty open
   patch Sigma of the complete Gamma_-, the real map

       h in C_c-infinity(Sigma;R) -> F_(v_h)(-d)
                          =-integral_Sigma h q^2             (8)

   is onto C. Here F_(v_h) is the FF4 far field of the mathematical
   shape derivative v_h, not an added measurement. There are two fixed
   real smooth controls h_1,h_2 supported in Sigma such that

       J(x)=Im(v_(h_1)(x) conjugate(v_(h_2)(x)))

   is a nonzero real analytic function on G_-. Therefore point evaluation
   h->v_h(x) has real rank two on an open dense subset of G_-, and its
   exceptional set is contained in the proper real analytic zero set of J.
   At every point of G_- this evaluation has rank at least one.
   This does NOT show that Gamma_+ meets the rank-two subset. For the FULL
   control space C-infinity(Gamma_-;R), at a regular outer point r(x)!=0,
   rank one means precisely range={real multiples
   of r(x)}, since common translations supply a nonzero such value.
   At r(x)=0, A h(x)=0 for all h, although some real h has v_h(x)!=0.

   More precisely, the patch/backscatter, generic-fluid and
   rank-at-least-one statements also hold with D_- replaced by any
   nonempty bounded open D in R^3 with complete one-sided embedded
   C-infinity boundary Gamma and connected exterior
   G=R^3 minus closure(D). Fix the same arbitrary k>0,d in S^2 and
   coefficient-one p; let U=p+s be its complete sound-soft outgoing
   response, q=partial_nu U, and v_h the outgoing field with trace
   -h q, where nu points out of D. For every nonempty open
   Sigma subset Gamma, real controls in C_c-infinity(Sigma) satisfy
   (8) and the two ensuing fluid-rank conclusions on G. This assertion
   requires no nested pair, no matching far fields, and no connectedness
   of the material or of its boundary beyond the stated connected
   exterior. It asserts none of the cross-wall conclusions without
   their pair hypotheses.

5. **The exact radiation pairing left by the adjoint.** Put
   w_f=W_f|Gamma_+ and let mathcal F_f be the FF4 far field of W_f. For
   all real f in L2(Gamma_+),

       (k/(16 pi^2)) ||mathcal F_f||_(L2(S^2))^2
                    =Im integral_(Gamma_+) f r w_f,          (9)
       mathcal F_f(-d)=0.                                   (10)

   Also integral r w_f=integral conjugate(r) w_f=0, both over Gamma_+.
   Thus the weighted pairing in (9), unlike these unweighted pairings,
   is the first unresolved physical quantity for an adjoint annihilator.
   Adding a real constant to f changes neither A*f nor mathcal F_f,
   w_f, or the pairing in (9).

   W_f has zero inner trace and satisfies
   L W_f=-f conjugate(r) delta_(Gamma_+) in G_-; its outer normal jump
   (exterior derivative minus shell derivative) is -f conjugate(r).
   Formula (10) uses only the specified incident plane and its outgoing
   Green reciprocity. It is a single angular zero, not zero far field.

   Here is the full finite-dimensional part of this obstruction. Let
   E_R={e in H_0^1(Omega;R): Le=0}, m=dim_R E_R, and E_C its complexification.
   For e in E_C put q_e=partial_(nu_-)e and r_e=partial_(nu_+)e. Define

       K_0={f in ker A*: mathcal F_f=0},
       Z_r={f in L2(Gamma_+;R): f conjugate(r)=0 a.e.},
       E_U={e in E_C: r_e=f conjugate(r) for some real L2 f,
                                   Im(q q_e)=0 on Gamma_-}.

   Then f -> W_f|Omega induces a real linear isomorphism

       K_0/Z_r  -> E_U,               dim_R E_U <= m-1.       (11)

   The entire eigenspace E_C is retained. With smooth f, division at
   zeros of r must be smooth in the condition r_e=f conjugate(r), and
   Z_r contains no nonzero smooth function. The mode f=1 corresponds
   to e=conjugate(U)|Omega. Thus the nonradiating annihilators are
   explicitly classified, whereas possible radiating annihilators are
   measured by the nonnegative expression in (9).

   The corresponding FULL operator statement requires no division by r.
   For complex lambda in L2, write z_lambda=Z_lambda|Gamma_+ and
   mathcal Z_lambda for its FF4 far field. Then

       k||mathcal Z_lambda||^2/(16pi^2)
                    =Im integral_(Gamma_+) lambda z_lambda,
       mathcal Z_lambda(-d)=0.                               (18)

   Put

       E_B={e in E_C: Re(q q_e)=0 on Gamma_-,
                            Re(r r_e)=0 on Gamma_+}.

   The nonradiating part of ker B* is real-linearly isomorphic to E_B
   by lambda->Z_lambda|Omega, with inverse lambda=conjugate(r_e).
   In particular its real dimension is at most m-1, with no zero-density
   quotient and no restriction at the zeros of r. Its mode lambda=i r
   corresponds to e=-i conjugate(U). This is an L2 statement; the
   distributional range criterion in part 1 remains in full force.

   The strict deficit in both bounds uses the actual plane: r cannot
   have constant complex phase on an open nonzero outer-wall patch.
   In the explicitly conditional case m=2, the nonradiating kernel of
   B* is exactly R(i r), and K_0/Z_r is exactly the constant mode. No
   multiplicity-two hypothesis is imposed in the general proposition.

6. **The first possible collar defect.** Let Z be any smooth Helmholtz
   field in an exterior collar of Gamma_-, zero on that wall, and put
   s=partial_(nu_-)Z. In Fermi coordinates z=y+t nu_-(y), suppose
   Im(c q s)=0 on a wall patch for a fixed nonzero c in C. Then

       Im(c U(y+t nu_-) Z(y+t nu_-))
           =(t^4/3) Im(c grad_Gamma q dot grad_Gamma s)+O(t^5). (12)

   The coefficient is the first possible nonzero defect, not a claim
   that it never vanishes. In particular for Z=W_f and A*f=0, on each
   open patch q!=0 one can write s=mu conjugate(q) with mu real smooth,
   and the coefficient is

       (1/3) j_q dot grad_Gamma mu,
       j_q=Im(conjugate(q) grad_Gamma q).                     (13)

   If such a real smooth mu exists over the whole closed inner wall,
   its integrated coefficient is

       -(1/3) integral_(Gamma_-) mu div_Gamma j_q.            (14)

   No such global division by q is assumed in (2) or (11).

## Exact scope and the next question

The proposition retains the actual fixed plane, outgoing inverse, both
original complete walls, every shell mode, all critical zeros, and the
full real control domain. It gives a forced cokernel mode and genuine
rank two at backscatter and at generic fluid points. It does not prove
rank two on the complete outer wall or density of range(A) in mean-zero
functions. A hypothetical isolated matching pair remains compatible
with every asserted conclusion.

The precise next source-sensitive question for the FULL L2 adjoint is
whether B*lambda=0 forces the radiation pairing in (18) to vanish.
Its scalar restriction lambda=i r f is whether A*f=0 forces (9) to
vanish. A positive answer to the full question would give codimension
at most m-1 for the closure of range(B); the scalar answer gives the
finite-dimensional statement modulo Z_r in (11). Neither would be a
fixed-pair exclusion. The present proof establishes neither implication
nor an alternative fixed-pair consumer. No same-data path is inferred
from finite fibers or derivatives.


exec
/bin/bash -lc "sed -n '10,321p' ../fact_graph/facts/e1a550f65eb9c368.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
# Actual critical imaginary source energy, signed current, and component phase necessity

Fix k>0 and d in S² before choosing the original strictly nested CB pair
D_- compactly contained in D_+. Each material, complete smooth embedded
one-sided boundary Gamma_±, and own exterior G_± is connected. Suppose
the outgoing sound-soft total fields for p(x)=exp(ik d.x), coefficient one,
have equal complete complex FF4 far fields. Let U=U_- and
Omega=D_+ minus closure(D_-). The accepted facts give LU=0,
L=Delta+k², on G_-, and U=0 on BOTH complete original walls.

The normals nu_± point out of their respective materials. Put
q=partial_nu- U, r=partial_nu+ U. Let G_out be the actual outgoing
inner-exterior Dirichlet Green function, L_x G_out(x,y)=-delta_y,
and P(x,y)=partial_nu_y G_out(x,y) for y in the complete Gamma_-.
For real h in L²(Gamma_-) set, away from that wall,

 v_h(x)=-integral_Gamma- h(y)q(y)P(x,y)dS_y,
 w_h=v_h|Gamma+, A h=Im(bar r w_h),
 Hcal=ker A, Hcal_0=closure_L²(Hcal intersect C-infinity_R).       (1.1)

For smooth h, v_h is the actual outgoing shape derivative with complete
inner trace -hq. We never identify Hcal_0 with Hcal. A general L² h
is used only in separated collars, where (1.1) is smooth and analytic.

Use an analytic chart x=x(s,t) of the ACTUAL outer wall. The inward
Fermi coordinates are

 X(s,t,n)=x(s,t)-n nu_+(x(s,t)), 0<=n<n_0.

Write the Euclidean metric as dn²+g_ab(s,t,n)dy^a dy^b, y=(s,t);
g^{ab} is its inverse and j=sqrt(det g_ab). Put
H_geom=partial_n log j. Subscript 0 on a geometric coefficient below
means its value at (s,0,0). The actual inward wall derivative is
a=partial_n U|n=0=-r. Assume on a neighborhood of a compact rectangle

 a(s,t)=e(s,t)t r_0(s,t),                                  (1.2)

where e is real analytic and nowhere zero and r_0 is complex valued,
real analytic and nowhere zero. This is a SIMPLE REGULAR DIVISOR
hypothesis on the actual field, not a description of every zero.
Let b_0=e r_0 and define, using the actual wall metric,

 gamma(s)=-(1/3) Im[(grad_Gamma b_0/b_0).grad_Gamma t]_(t=0)
         =-(1/3)(grad_Gamma arg r_0.grad_Gamma t)_(t=0).   (1.3)

The expression is independent of a local choice of argument. Work on
a fixed compact s interval I where |gamma|>=gamma_*>0. This is an
additional LOCAL assumption, not supplied by CB or by simple division.

Let psi(s,t,n) be a fixed real smooth cutoff with compact tangential
support in this rectangle, zero near n=n_0, and possibly nonzero at
the original wall. Extend it by zero off this outer collar. All patches
may be decreased once depending on the fixed field and geometry,
independently of h and of the regulator. Put psi_0(s)=psi(s,0,0).

For every h in Hcal, phase compatibility makes
w_h=r_0 c_h with c_h real analytic. Define the ACTUAL real moment

 c_0(s)=c_h(s,0)=-integral_Gamma- h(y)M_0(s,y)dS_y,
 M_0(s,y)=Re[q(y)P(x(s,0),y)/r_0(s,0)].                    (1.4)

The same full phase equation annihilates the imaginary kernel
N_0(s,y)=Im[qP/r_0](s,0,y); it does not annihilate M_0.

On the complete shell put S=|U|², J=Im(bar U grad U), and for tau>0,

 D_tau=S+tau²,
 F_tau=v_h bar U/D_tau=A_tau+iB_tau,
 R_tau=2tau²[grad bar U.grad(v_h/D_tau)-k²F_tau].          (1.5)

The localized imaginary energy, signed current, forcing pairing and
cutoff term are

 E_tau=integral psi² D_tau |grad B_tau|²,
 C_tau=2integral psi² B_tau J.grad A_tau,
 P_tau=integral psi² B_tau Im R_tau,
 L_tau=-2integral psi D_tau B_tau grad B_tau.grad psi.    (1.6)

Integrals in (1.6) use the actual volume and metric. Define

 G_0(s)=|e(s,0)r_0(s,0)|²,  C_0(s)=c_0(s)/e(s,0),
 K_*=(pi/2) integral_0^infinity u^7/(1+u^6)^(3/2)du
    =(pi/12) Beta(4/3,1/6),

 Q_psi(h)=K_* integral_I psi_0² j_0 g_0^{tt}
               G_0^(7/6) |gamma|^(-2/3) C_0² ds.        (1.7)

Here Beta(a,b) is defined by
integral_0^infinity z^(a-1)/(1+z)^(a+b)dz; no special-function theorem
is needed. The integral in K_* is finite and strictly positive.

The following proposition holds, with constants
depending on the fixed patch, cutoffs, field and geometry only.

* There is an exact analytic transverse factorization
  U=n b(s,t,n)(t-zeta(s,n)), with b nonzero,
  Re zeta=mu(s)n²+O(n³), Im zeta=-gamma(s)n²+O(n³), and

  mu=(Delta_Gamma t)/6+
                (grad_Gamma log|e r_0|.grad_Gamma t)/3 at t=0.       (1.8)

  All derivatives of the remainders used below are uniform on I.
  In particular U has no real zero for 0<n<n_0 in this patch.

* For B=Im(v_h/U), which is defined for n>0 in this patch, let

  E(n)=integral_I integral psi² j S
       [(partial_n B)²+g^{ss}(partial_s B)²
         +2g^{st}(partial_s B)(partial_t B)
         +g^{tt}(partial_t B)²]dt ds.

  Then, uniformly on the L² unit ball of Hcal,

  n² E(n) =
    integral_I [pi psi_0² j_0 g_0^{tt}|r_0(s,0)|²/(2|gamma|)]
                                                  c_0(s)²ds + O(n). (1.9)

* Uniformly on that same source ball, as tau decreases to zero,

  E_tau=tau^(-1/3) Q_psi(h)+O(tau^(-1/6))||h||²,
  C_tau=tau^(-1/3) Q_psi(h)+O(1+|log tau|)||h||²,
  L_tau=O(tau^(-1/6))||h||²,
  P_tau=O(tau^(-1/6))||h||².                              (1.10)

  These are SIGNED estimates for C_tau, L_tau and P_tau. In particular
  tau^(1/3)P_tau tends uniformly to zero; no assertion about the
  corresponding absolute forcing integral is inserted.

* If c_0 vanishes throughout a fixed neighborhood of the tangential
  support, E_tau<=C||h||² uniformly, and the local unregularized energy
  integral_0^{n_0}E(n)dn is finite. If Q_psi(h)>0, E_tau instead diverges
  with the positive coefficient in (1.10), and (1.9) gives infinite
  unregularized local energy. Every matched translation and axial
  rotation has c_0=0 on this SAME geometry and passes the boundedness
  test, with its actual normal trace retained.

* For smooth h in Hcal the exact full-shell identity is
  E_tau=L_tau+C_tau-P_tau, and E_tau=C_tau-P_tau for psi=1.
  The localized collar identity extends to all L² h in Hcal. The leading real
  source quadratic in (1.7) therefore occurs on BOTH sides. The
  calculation does not prove c_0=0 on Hcal_0, does not produce an
  actual nonzero c_0 there, and does not establish automatic lifting.

The first two bullets do not import a zero-free hypothesis into the
whole shell. The finite-tau identity covers all other wall regions,
interior zeros, multiple divisors, gamma=0 and singular strata.



## Complete source, boundary and global clauses

The FF4 convention used here is
s_±(R theta)=exp(ikR)F(theta)/(4pi R)+O(R^-2), with the same complete
complex F on S². All source norms are real L²(Gamma_-) norms with surface
area; volume integrals use Euclidean volume in the indicated coordinates.
Every occurrence of O(||h||² times a regulator rate) is uniform on Hcal.
The slice O(n) in (1.9) is O(n)||h||². Regulators satisfy 0<tau<=1/2.
The full-shell formulas below require smooth h; the separated outer-collar
formulas and estimates apply to all h in Hcal in L².

The analytic factor in (1.8) also satisfies
b(s,t,0)=e(s,t)r_0(s,t) and b_n(s,t,0)=-(H_geom(s,t,0)/2)b(s,t,0).
Define x_c=Re zeta, eta=-Im zeta, T=t-x_c, and G_b=|b|². Thus
eta=gamma n²+O(n³), x_c=mu n²+O(n³), and |eta| is comparable to n².
For each h in Hcal there are real analytic C_h,H_h with

 v_h/b=C_h+i n H_h, C_h(s,t,0)=c_h(s,t)/e(s,t),
 z_h(s,t)=partial_n v_h(X(s,t,0))
          =-integral_Gamma- h(y)q(y)partial_n P(X(s,t,0),y)dS_y,
 H_h(s,t,0)=Im[z_h/(e r_0)],
 (C_h)_n(s,t,0)=Re[z_h/(e r_0)]+(H_geom/2)c_h/e.

For each nonnegative integer m their C^m norms on a fixed smaller collar
are at most C_m||h||. In particular the actual inward normal source z_h
is retained. With Q=T²+eta²+tau²/(G_b n²), for n>0 the exact quotients are

 D_tau=G_b n²Q,
 B_tau=(H_h T-C_h eta/n)/Q,
 A_tau=(C_h T/n+H_h eta)/Q.

Here are the full finite-tau kernels, on a separated fluid compact or the
outer collar. For spatial point X and source y in the complete Gamma_- put

 k_B(X,y)=Im[q(y)P(X,y)bar U(X)]/D_tau(X),
 k_A(X,y)=Re[q(y)P(X,y)bar U(X)]/D_tau(X),
 k_R(X,y)=2tau²q(y)[grad bar U(X).grad_X(P(X,y)/D_tau(X))
                         -k²P(X,y)bar U(X)/D_tau(X)].

Then B_tau=-integral h k_B, A_tau=-integral h k_A and R_tau=-integral h k_R.
In each following double-source integral y,z range over all Gamma_-:

 E_tau=integral h(y)h(z) integral psi²D_tau
                  grad k_B(X,y).grad k_B(X,z)dV_X dS_y dS_z,
 C_tau=2integral h(y)h(z) integral psi²k_B(X,y)
                  J.grad k_A(X,z)dV_X dS_y dS_z,
 P_tau=integral h(y)h(z) integral psi²k_B(X,y)
                  Im k_R(X,z)dV_X dS_y dS_z,
 L_tau=-2integral h(y)h(z) integral psi D_tau k_B(X,y)
                  grad k_B(X,z).grad psi dV_X dS_y dS_z.

All reciprocal-unit, metric and normal derivatives in these expressions
are included; Re and Im act on real variables before complexification.
These separated Fubini formulas do not claim differentiated diagonal
Green traces at the inner wall. The limiting quadratic (1.7) equals
integral h(y)h(z)K_crit(y,z)dS_y dS_z, where

 K_crit(y,z)=K_* integral_I psi_0² j_0 g_0^{tt}
  G_0^(7/6)|gamma|^(-2/3)e(s,0)^(-2)M_0(s,y)M_0(s,z)ds.

For smooth h in Hcal, with grad and div the Euclidean operators, the exact
equations on the complete closed shell at each positive tau are

 div J=0,
 div(D_tau grad F_tau)+2iJ.grad F_tau=R_tau,
 div(D_tau grad B_tau)+2J.grad A_tau=Im R_tau.

F_tau vanishes on both complete original walls. If nu_Omega is the shell
outward normal, its complete boundary fluxes are

 D_tau partial_nuOmega F_tau=h|q|² on Gamma_-,
 D_tau partial_nuOmega F_tau=w_h bar r on Gamma_+.

Their imaginary parts vanish, while their real integrals sum to zero by
the accepted Green identity. Multiplication by psi²B_tau gives exactly
E_tau=L_tau+C_tau-P_tau. The same definitions with psi=1 give the global
formula E_tau=C_tau-P_tau. All interior zeros and all unanalysed wall
strata occur in these positive-tau equations. No classification of them
is claimed by the additional simple-divisor, |gamma|>0 local hypotheses.

On any compact noncritical patch of either original wall, let n denote
inward distance and a its nonzero inward derivative of U. Write
U=n a-(H_geom/2)n²a+O(n³), v_h=w+n z+O(n²). Then
S=n²alpha and Im(v_h bar U)=n²beta with alpha>=c>0 and smooth real
alpha,beta. The unregularized B=Im(v_h/U)=beta/alpha extends smoothly,
and B_tau=(1-tau²/(n²alpha+tau²))B satisfies, on a fixed such collar,

 ||B_tau-B||²_L²<=C tau,
 integral D_tau|grad(B_tau-B)|²<=C tau,
 ||Im R_tau||_L¹<=C tau, |J.grad A_tau|<=C n.

These constants may depend on the fixed smooth h and patch. They are
not uniform as a tends to zero and do not remove any other stratum.

For each constant real vector b and each real skew-symmetric matrix K
with Kd=0, the actual matched controls from fact ccec61f8b1a236b2 are

 (h_b,g_b)=(b.nu_-,b.nu_+), v_b=ik(d.b)U-b.grad U,
 (h_K,g_K)=((KX).nu_-,(KX).nu_+), v_K=-(KX).grad U.

They have c_h=e t g and hence c_0=0 on this whole divisor chart. Their
bounded local imaginary energy assertion in (1.10) retains the actual
normal trace: at t=n=0, z_h/(e r_0)=-X_T.grad_Gamma t for X=b or KX,
where X_T is its tangential component at the wall. This is real and may
be nonzero for a suitable translation.

For smooth h in Hcal, the globally smooth vector field

 W_h=Im(bar U grad v_h-v_h grad bar U)

satisfies div W_h=0 and W_h=0 on both walls. Off {U=0} it equals
S grad Im(v_h/U)+2Re(v_h/U)J. Its curl is
2Im(grad bar U cross grad v_h); no zero-curl assumption is made.
For translations W_(h_b)=-(b.grad)J. These identities do not remove the
signed current from (1.10).

The inherited full transpose remains, for any complex outer distribution
lambda with Z_lambda(z)=<bar lambda(X),G_out(z,X)>,

 B_match^*lambda=(-Re(q partial_nu- Z_lambda), Re(r bar lambda)),
 B_match(h,g)=w_h+rg.

The point test <bar lambda_s,f>=f(x(s,0))/r_0(s,0) has outer component
zero and inner component -M_0(s,.). The phase equation instead
annihilates N_0. Both transpose conditions and the distinction between
Hcal_0 and Hcal are retained. The additional real source condition
M_0(s,.) perpendicular to Hcal_0 for the entire s interval is not proved.
Every other factor, multiplicity and singular stratum keeps the full
primitive-divisor endpoint of fact 9777c4cd61c4e2fd. The leading exact
identity here is Q_psi(h)=Q_psi(h), not a vanishing assertion.

Finally, independently of the extra LOCAL divisor assumptions, there
is the following necessary original-pair conclusion. For EVERY connected
component C of {X in Omega:U(X)!=0}, the closed phase one-form
alpha_ph=Im(dU/U) has a nonzero period: some closed piecewise smooth
curve ell in C satisfies integral_ell alpha_ph=2pi m for an integer
m!=0. In particular no such component admits one continuous real
argument of U. The proof uses a |U| cutoff with error bounded by
C integral_{epsilon<=|U|<=2epsilon}|grad U|² ->0; no smooth nodal
boundary, capacity, simple-connectedness or rank-two stratum is assumed.
A putative smooth global theta with J=S grad theta is also excluded by
the complete two-wall arctangent test with O(sigma³) wall error.
Constant phase on a nonempty component would propagate in the connected
actual exterior G_- and contradict U=exp(ikd.X)+O(|X|^-1) at infinity.

For ANY real h in L²(Gamma_-), without Ah=0, on every fixed closed
piecewise smooth loop ell contained in {U!=0}, the pointwise field
differential is

 beta_h=Im[(U dv_h-v_h dU)/U²]=d Im(v_h/U)
       =-integral_Gamma- h(y)d_X Im[q(y)P(X,y)/U(X)]dS_y,
 integral_ell beta_h=0.

Every kernel period in the last display is separately zero. Hence this
fixed-loop linearization imposes no additional real divisor moment.
No assertion that U+epsilon v_h stays double-Dirichlet, that nodal
components stay fixed, or that a matching derivative integrates to an
equal-data path is made. The result is a local source/current theorem
with a separate global necessary-condition and limitation audit; it
does not exclude an isolated original matching pair or prove general
N/X/CB/SC uniqueness.


exec
/bin/bash -lc "sed -n '10,253p' ../fact_graph/facts/184062570f94c998.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
# Actual interior nodal-flux classification

Fix k>0 and d in S^2 before choosing two nonempty bounded open sets
D_-,D_+ in R^3 with closure(D_-) compactly contained in D_+.
Their complete boundaries Gamma_± are smooth, embedded and one-sided;
each material, each complete boundary, and each own exterior
G_±=R^3 minus closure(D_±) is connected, with the materials path connected.
These are the original CB obstacles. Use only the incident plane
p(X)=exp(ik d.X), with coefficient one. Let U_±=p+s_± solve
(Delta+k^2)U_±=0 in G_±, vanish on the respective complete wall, and
have outgoing scattered fields. Assume equality of the full complex
far fields in the convention
s_±(R theta)=exp(ikR)F(theta)/(4pi R)+O(R^-2).
Let Omega=D_+ minus closure(D_-), U=U_-[p], L=Delta+k^2, and
q=partial_nu- U on the complete inner wall Gamma_-.
The normals nu_± point out of the respective materials.
Accepted facts ccec61f8b1a236b2 and 9777c4cd61c4e2fd give the actual
outgoing Green kernel G_out, L_X G_out(X,y)=-delta_y, and
P(X,y)=partial_nu_y G_out(X,y) for y in Gamma_-.
For every real h in L^2(Gamma_-) put, strictly away from that wall,

 v_h(X)=-integral_Gamma- h(y)q(y)P(X,y)dS_y.                 (1.1)

This is the accepted extension of the actual shape response; for smooth
h its complete inner trace is -hq. On each fixed compact interior set
and a neighborhood of it, Lv_h=0 and

 ||v_h||_C^j <= C_j ||h||_L2,  j=0,1,2,... .              (1.2)

Indeed the separated complete kernel and all its indicated derivatives
are smooth on that compact set times Gamma_-; differentiation of (1.1)
and Cauchy--Schwarz give (1.2). Neither these bounds nor the arguments
below are asserted uniformly when the compact set approaches Gamma_-.
The actual field U is real analytic on Omega (in fact on G_-), solves
LU=0, and is not identically zero on any nonempty open subset. The latter
follows from analytic continuation in connected G_- and
U(X)=exp(ik d.X)+O(|X|^-1) at infinity.

Let Z={X in Omega:U(X)=0}. Off Z write

 S=|U|^2, omega=U/|U|, J=Im(bar U grad U),
 W_h=Im(bar U grad v_h-v_h grad bar U),
 A_h=Re(v_h/U), B_h=Im(v_h/U), e=|J|^2/S.

Take an arbitrary real smooth 2pi-periodic function f. Expressions
f(theta), f'(theta), f''(theta) mean the well-defined functions of omega
obtained from any local argument theta. Define off Z

 V_(h,f)=f(theta)W_h+f'(theta)B_h J,
 ell_(h,f)=f''(theta)B_h e
              +f'(theta)(2A_h e+2J.grad B_h).             (1.3)

Values on Z may be set to zero. That convention does not affect volume
integrals or distributions, because Z has Lebesgue measure zero as
proved below.

Define R intrinsically as the set of points X of Z having a neighborhood
in which Z is an embedded real analytic hypersurface and grad U(X)!=0.
It is a relatively open subset of Z. No existence, connectedness, or
global orientability of R is asserted. On any of its oriented local
patches choose a unit normal n, let a=partial_n U, choose a local
argument theta_a of the nonzero complex function a, and put

 c_h=-Im(v_h bar a)
     =integral_Gamma- h(y)Im[q(y)P(X,y)bar a(X)]dS_y.       (1.4)

All surface integrals below use Euclidean area H^2.

The proposed actual-interior conclusion is the following.

**Interior distribution and cutoff limit.** The set E=Z minus R is
relatively closed in Omega, H^2(E)=0 locally, and H^2(Z cap K)<infinity
for every compact K contained in Omega. Moreover

 V_(h,f) belongs to L^infinity_loc(Omega),
 ell_(h,f) belongs to L^1_loc(Omega),
 div V_(h,f)=ell_(h,f) dX + mu_(h,f)                     (1.5)

as distributions on Omega, where the locally finite signed measure is

 dmu_(h,f)|R=[f(theta_a)-f(theta_a+pi)]c_h dH^2,
 mu_(h,f)(E)=0.                                          (1.6)

The displayed density is independent of the local orientation. The
measure is carried by R; its topological support can include points of
E that are limit points of R. In particular (1.6) asserts no mass on
any rank-deficient exceptional stratum, not that its closed support
must avoid every such point.

For each fixed compact K strictly inside Omega, there is an integrable
function G_K depending only on U, K and the chosen larger interior
neighborhood, such that, off Z in K,

 |V_(h,f)|<=C_(K,f)||h||,
 |ell_(h,f)|<=C_(K,f)||h|| G_K,
 ||mu_(h,f)||_(TV,K)<=C_(K,f)||h||.                       (1.7)

Here and throughout, ||h|| denotes its real L^2(Gamma_-) norm. No
phase-compatibility equation Ah=0 is used in (1.5)--(1.7).

Let chi be smooth on [0,infinity), zero on [0,1], one on [4,infinity),
with 0<=chi<=1; monotonicity is unnecessary. Set
chi_epsilon=chi(S/epsilon^2). Then the signed measures

 nu_(epsilon,h,f)=V_(h,f).grad chi_epsilon dX             (1.8)

have uniformly bounded total variation on every compact interior set
for ||h||<=1, and converge locally weakly as measures to mu_(h,f).
For each fixed smooth compactly supported psi, the convergence

 integral psi V_(h,f).grad chi_epsilon
       -> integral_R psi[f(theta_a)-f(theta_a+pi)]c_h dH^2 (1.9)

is uniform on the entire actual L^2 source unit ball. It holds along
the full epsilon limit, not merely a selected sequence of regular
levels. The same uniform weak convergence holds for each fixed
continuous compactly supported test.

**Individual components.** For any connected component C of Omega minus
Z, the same assertions hold with V and ell replaced by 1_C V and
1_C ell. At a local oriented sheet, let iota_C^+ and iota_C^- indicate
whether its respective positive and negative local sides belong to C.
Each indicator is locally constant along a sufficiently small connected
sheet patch. The corresponding measure is

 dmu_(C,h,f)|R=
    [iota_C^+ f(theta_a)-iota_C^- f(theta_a+pi)]c_h dH^2.   (1.10)

It charges no point of E. Thus

 div(1_C V)=1_C ell dX+mu_(C,h,f),
 integral_C psi V.grad chi_epsilon -> integral psi dmu_(C,h,f).
                                                               (1.11)

The bounds and convergence estimates below are independent of C. No
global finiteness of components, smooth component boundary or global
phase is assumed. If both local sides belong to the same C, both terms
in (1.10) remain; if only one belongs to C, its one-sided flux remains.


**Complete source kernels, retained rigid controls, and strict scope.**

For a fixed compactly supported smooth or continuous psi, the surviving
source functional is entirely explicit. Set

 K_(psi,f)(y)=integral_R psi(X)[f(theta_a(X))-f(theta_a(X)+pi)]
                         Im[q(y)P(X,y)bar a(X)]dH^2_X.    (8.3)

Only R in the support of psi contributes. It has finite area; the
integrand is bounded and orientation independent. Consequently Fubini
and Cauchy--Schwarz justify

 integral psi dmu_(h,f)=integral_Gamma- h(y)K_(psi,f)(y)dS_y,
 |integral psi dmu_(h,f)|<=C_(psi,f)||h||.                 (8.4)

The kernel is real and C^infinity in y on the complete Gamma_-: each
y derivative of qP is uniformly bounded on the separated compact
set times Gamma_-, and differentiation under the finite-area integral
is valid. No factor q is moved outside an imaginary part. For a
component replace the phase bracket in(8.3) by the bracket in(1.10).
It remains bounded and orientation independent; the same smooth-kernel
and source-ball statements follow. This also defines the functional
for every real L^2 source, not just smooth controls.

## 9. Parity, retained rigid controls, and exact non-conclusions

For the two-sided full-interior formula, a pi-periodic f makes(1.6)
zero for every actual source, before imposing any wall phase equation.
An antiperiodic f, f(theta+pi)=-f(theta), gives density2f(theta_a)c_h.
An arbitrary periodic f gives exactly its displayed difference; no
test class has been replaced. For a single component the pi-periodic
cancellation is available only when both adjacent sides belong to
that component. Its general formula remains(1.10).

The accepted actual rigid controls from ccec61f8b1a236b2 are

 v_b=ik(d.b)U-b.grad U, h_b=b.nu_-,
 v_K=-(KX).grad U, h_K=(KX).nu_-, K^T=-K, Kd=0.

At every regular interior sheet they have respectively
v_b=-(b.n)a and v_K=-((KX).n)a. Thus c_h=0 there; by the complete
classification above their entire interior singular measure vanishes.
This uses real physical displacements, not freely chosen traces.
It does not assert that these controls span a phase-compatible domain.

For comparison with the existing control problem, let
r=partial_nu+ U, A h=Im(bar r v_h|Gamma_+),
Hcal=ker A in real L^2, and
Hcal_0=closure_L2(Hcal cap C^infinity(Gamma_-;R)).
The present theorem is valid on all actual real L^2 sources and hence
on either of these spaces, but it proves neither that(8.3) annihilates
Hcal_0 nor that its value is nonzero for some admissible source.
It does not identify Hcal_0 with Hcal. The original outer primitive
divisor conditions of accepted9777c4cd61c4e2fd remain separate.

There is a precise simplification of the remaining INTERIOR condition.
For any one actual source h, the following are equivalent:

 (i) mu_(h,f)=0 on Omega for every smooth periodic f;
 (ii) mu_(h,cos)=mu_(h,sin)=0 on Omega;
 (iii) c_h(X)=-Im[v_h(X)bar(partial_n U(X))]=0 for every X in R.

The implication(i)->(ii) is immediate. For(ii)->(iii), the two
densities in(1.6) are2cos(theta_a)c_h and2sin(theta_a)c_h.
Their vanishing as measures forces c_h=0 almost everywhere on
each sheet patch, since cos^2(theta_a)+sin^2(theta_a)=1.
Continuity of the actual traces on that patch makes it zero at
every point: any nonzero value would persist on a patch of positive
surface area. Formula(1.6) proves(iii)->(i). No sign or positivity
argument is used. If R is empty, all three conditions are vacuous.

Accordingly, simultaneous vanishing of all these interior defects
for all h in Hcal_0 is equivalent to the still-unproved exact
source condition

 Im[q(.)P(X,.)bar(partial_n U(X))] belongs to Hcal_0^perp
                         for every X in R.               (9.1)

The normal orientation changes the kernel's sign and not the
condition. Each point kernel is a smooth real L^2 source function
by compact interior separation. By the definition of Hcal_0 and
continuity of these point functionals, testing every smooth h in
ker A is equivalent to testing Hcal_0. This does not replace Hcal_0
by the full L^2 kernel Hcal. Equation(9.1) is an INTERIOR phase
condition; it is not the original outer real-divisor M_j condition.
The distribution identity proves neither(9.1) nor its failure.

All statements are local on arbitrary compact subsets of the ACTUAL
shell interior. They are not uniform at the physical walls and do not
justify taking psi=1 on the whole shell or reversing the wall-distance
and zero-cutoff limits. Critical inner-wall strata, higher outer
multiplicities and other wall degeneracies retain their existing
unpaid estimates. The regular and conditional simple-outer-wall
calculations of round14 are not enlarged by this interior theorem.

MAIN29's parameter-dependent measure cusp is not a premise, and no
exchange between differentiation in a field parameter and an
unregularized phase measure is asserted. The result is the complete
interior distribution identity and its source-functional defect. It
does not preserve an equal-data deformation, force any real outer
divisor moment, or exclude an isolated original equal-data pair.
General N, X, CB and SC uniqueness remain OPEN.


exec
/bin/bash -lc "sed -n '10,183p' ../fact_graph/facts/2abf707933a28273.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
Fix k>0 and d in the unit sphere S², before choosing the obstacles, and put
p(x)=exp(ik d·x). Let D₋ and D₊ be an original legal strictly nested CB pair:
each is a nonempty bounded open subset of R³ with smooth complete embedded
one-sided boundary Γ₋ or Γ₊; material, complete boundary, and own exterior
are connected; and closure(D₋) is compactly contained in D₊. No assumption is
made on a real-frequency interior eigenvalue or its multiplicity. Choose a
ball B_R centered at the origin with closure(D₊) compactly contained in B_R.
Translation of the center is unnecessary.

All angular integrals use ordinary surface area. All Hilbert inner products
are linear in their first slot. For each sign j, put
X_j=H^{-1/2}(Γ_j), Y_j=H^{1/2}(Γ_j), with sesquilinear dual pairing
⟨q,f⟩_j, linear in q, extending ∫Γ_j q conjugate(f).

Let Λ_j:X_j→Y_j be the real-frequency boundary single-layer operator with
kernel Φ_k(x-y)=exp(ik|x-y|)/(4π|x-y|). Its dual adjoint Λ_j^†:X_j→Y_j is
characterized by

    ⟨q,Λ_j r⟩_j = conjugate(⟨r,Λ_j^† q⟩_j).

Let Λ_{j,i} be the analogous operator with kernel exp(-|x-y|)/(4π|x-y|).
Let G_j:Y_j→L²(S²) send an exterior Dirichlet datum f to the FF4 far field
of its unique radiating solution w, namely

    w(rθ)=exp(ikr) (G_j f)(θ)/(4πr)+O(r^{-2}).

Define G_j^†:L²(S²)→X_j by

    ⟨G_j^† g,f⟩_j=(g,G_j f)_{L²(S²)}.

For θ∈S² let s_j(·;θ) be the radiating exterior Helmholtz solution
with boundary value −exp(ik x·θ) on Γ_j, and let F_j(·;θ,k) be its
FF4 far field. The far-field operator is
F_j g(ξ)=∫S² F_j(ξ;θ,k)g(θ)dθ. Define
H_j g=(∫S² exp(ik x·θ)g(θ)dθ)|Γ_j.

For f in Y₋, let w_f be its radiating exterior Dirichlet solution outside D₋,
and set P f=w_f|Γ₊. Thus P:Y₋→Y₊. Its dual adjoint P^†:X₊→X₋ is defined by
⟨P^†q,f⟩₋=⟨q,Pf⟩₊. The positive gap between the two original walls is used
in this definition and in its compactness; neither wall is replaced.

Set J=Λ_{+,i}, and give X=X₊ the Hilbert inner product

    (q,r)_J=⟨q,Jr⟩₊.

The positivity and coercivity of J make this an equivalent Hilbert norm;
J:X→Y₊ is an isomorphism. This imaginary-frequency map is the only layer
operator inverted below. Write * for ordinary Hilbert adjoints in this
normalized space and angular L², and define

    T=G₊J : X→L²(S²),                A₊=J^{-1}Λ₊^† : X→X,
    B=J^{-1}(Λ₊^†-PΛ₋^†P^†) : X→X,
    Δ=F₋-F₊,                         α=k/(8π²),
    S_j=I+iα F_j,                     C=S₊*Δ,
    B_c=B+iα A₊*T*T B,
    Q_b=(B+B*)/2,                     Q_c=(B_c+B_c*)/2.

Here S_j is the scattering operator, not a single-layer operator. Every
occurrence of T*, A₊*, B*, and B_c* uses the specified J inner product.

Fix any c with 0<c<1. For a=b,c, let E_a be the sum of all eigenspaces of
the bounded self-adjoint operator Q_a with eigenvalue strictly below c,
and let V_a=T E_a⊂L²(S²). The proof shows these spaces are finite dimensional.
Choose a J-orthonormal eigenbasis e_{a,1},...,e_{a,m_a} for E_a, with
eigenvalues λ_{a,l}<c, and put v_{a,l}=T e_{a,l}. The v_{a,l} need not be
orthonormal in angular L². In particular E_a includes the entire kernel
of Q_a, as well as its negative and sufficiently small positive eigenspaces.

Put A=Re C. Let V_ang be the angular span of all negative-eigenvalue
eigenvectors of the compact self-adjoint operator A. This is a different
construction from V_b and V_c.

Finally, define H_R:L²(S²)→H¹(B_R) and H_{R,0}:L²(S²)→L²(B_R) by
H_R g(x)=H_{R,0}g(x)=∫S² exp(ikx·θ)g(θ)dθ, with the indicated different
target norms. Here (h,z)_{H¹(B_R)}=∫_{B_R}(h conjugate(z)+∇h·∇conjugate(z))dx,
so the H¹ norm dominates the L² norm with constant one. The symbol δ_d means evaluation at d in the distributional
extension of smooth-kernel operators; it is never treated as an L² vector.
Write q_d=T*δ_d for the extension constructed in the proof, independently
of whether the two columns agree. Assertion 2 identifies it as W*p.

## Proposition

For every pair and every c specified above, the following assertions hold.

1. The actual operator differences factor as

       Δ=T B T*,              C=T B_c T*,

   and Q_b=I+K_b, Q_c=I+K_c with compact self-adjoint K_b,K_c on X.
   T is compact and injective. For A_b=Re Δ and A_c=Re C,

       (A_a g,g) ≥ c||T*g||_J²
          - Σ_{l=1}^{m_a}(c-λ_{a,l}) |(g,v_{a,l})|².                 (1)

   Thus the estimate is coercive on V_a^⊥. No real-frequency layer
   inverse or removal of a real-frequency kernel is used.

2. There is an explicitly constructed bounded operator W:X→L²(B_R),
   supported in an annulus outside closure(D₊), such that

       T=H_{R,0}* W,            T*=W* H_{R,0}.                       (2)

   Consequently V_b,V_c, and V_ang are contained in range(H_R*) and
   consist of smooth angular functions. For any finite-dimensional
   V⊂L²(S²), the exact closure criterion is

       p ∈ closure_{H¹(B_R)} H_R(V^⊥)
       ⇔ v(d)=0 for every v∈V∩range(H_R*).                           (3)

   Point evaluation in (3) refers to the smooth representative supplied
   by range(H_R*). For any of the three actual spaces above, the
   intersection in (3) is the whole space. If this condition holds,
   approximating densities can be chosen with integral exactly one.
   No bound or unit normalization of their L² norms is asserted.

3. Suppose the prescribed columns agree: Δδ_d=0. Put

       q_d=T*δ_d=W*p ∈ X.

   Then

       Λ₊^†q_d=p|Γ₊,       q_d≠0,
       Bq_d=0,             B_cq_d=B_c*q_d=Q_cq_d=0.                 (4)

   In particular q_d belongs to E_c. The angular function v_d=Tq_d
   belongs to V_c and satisfies

       v_d(d)=||q_d||_J²>0.                                        (5)

   It is a concrete obstruction to source-preserving approximation:

       inf_{g∈V_c^⊥} ||p-H_Rg||_{H¹(B_R)}
           ≥ ||q_d||_J² / ||Wq_d||_{L²(B_R)} > 0.                   (6)

   For the bare comparison, e_b=projection_{E_b}q_d is nonzero and
   v_b=T e_b has v_b(d)=||e_b||_J²>0; the analogous lower bound holds
   with e_b in place of q_d and numerator ||e_b||_J². Thus switching
   back to the bare strict-coercivity estimate does not restore the
   prescribed source.

   This failure is not an artifact of an overlarge choice T E_a: for
   any finite-dimensional V supporting a lower bound
   (A_a g,g)≥c₀||T*g||_J² on V^⊥ with c₀>0, the matching hypothesis
   implies p∉closure_{H¹}H_R(V^⊥).

4. Under the same matching hypothesis, every member of V_ang vanishes
   at d. There are therefore mass-one densities g_n∈V_ang^⊥ with
   H_Rg_n→p in H¹(B_R). They satisfy

       T*g_n→q_d≠0,          (A g_n,g_n)→0.                         (7)

   On V_ang^⊥ the form of A is nonnegative. It cannot satisfy a positive
   lower bound c₀||T*g||_J² there for any c₀>0 in the matching case.
   In particular V_c is not contained in V_ang under that hypothesis:
   (5) separates the two spaces. All kernels are still present.

5. Source restrictions supplied by (1) can be stated without a closure
   shorthand. In particular, if v_{b,l}(d)=0 for all l, then

       Re(F₋(d;d,k)-F₊(d;d,k)) ≥ c||q_d||_J²>0.                    (8)

   Hence such a pair is distinguished by the prescribed wave. The
   corresponding condition for V_c also excludes equal columns.
   These are explicitly scoped spectral-evaluation conditions on the
   actual pair. No assertion is made that general CB geometry forces
   either condition.

The proposition limits this specific finite-codimension transfer: strict
coercivity blocks the hypothetical matching source, while the weaker
nonnegative angular estimate admits it with a surviving zero mode. It
neither realizes a matching pair nor rules out a different source-sensitive
estimate. The general uniqueness target remains unresolved.


exec
/bin/bash -lc "sed -n '10,120p' ../fact_graph/facts/4438cebb4584682f.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
Fix d in S^2={omega in R^3:|omega|=1}. Let A be the complex algebra of restrictions to S^2 of polynomials in three real variables, with involution f*=conjugate(f). Let I_d={R in A:R(d)=0}. Let L:A->C be complex linear, Hermitian (L(conjugate(f))=conjugate(L(f))), and satisfy L(1)=0 and L(conjugate(R)R)>=0 for every R in I_d. No continuity of L is assumed.

Write Pi=I_3-dd^T, the orthogonal projection onto the tangent plane T_d S^2. For a smooth function f on S^2, grad_S f(d) and Hess_S f(d) denote its Riemannian gradient and covariant Hessian at d for the round unit sphere; the Hessian is regarded as a 3 by 3 bilinear form which is zero in the radial direction. Matrix contraction is Q:H=sum_ij Q_ij H_ij.

Then there is a unique triple (b,Q,nu), where b is a real vector with b.d=0, Q is a real symmetric positive semidefinite 3 by 3 matrix satisfying Qd=0, and nu is a positive Borel measure on S^2\{d} satisfying integral |omega-d|^2 dnu(omega)<infinity, such that, for every f in A,
L(f)=b.grad_S f(d)+(1/2)Q:Hess_S f(d)
 + integral_{S^2\{d}} [f(omega)-f(d)-grad_S f(d).(omega-d)] dnu(omega).
The integral is absolutely convergent. Conversely, every such triple defines a functional with the stated properties. In particular these algebraic hypotheses imply an extension given by this formula to C^2(S^2), bounded for its C^2 norm; they do not imply a finite signed measure representation.

For the polynomials P_N(omega)=((1+d.omega)/2)^N, N=0,1,2,..., one has exactly
L(P_N)=-(N/4)tr Q - integral_{S^2\{d}} [1-((1+d.omega)/2)^N] dnu(omega).
Thus -L(P_N) is nonnegative and nondecreasing. The detector sequence is bounded if and only if Q=0 and nu(S^2\{d})<infinity, and in this case its limit is -nu(S^2\{d}); it imposes no restriction on b.

The stronger bound |L(f)|<=C ||f||_{C(S^2)} for all f in A and some finite C holds if and only if Q=0, nu is finite, and b=integral Pi(omega-d) dnu(omega). In that case the unique representing signed measure is
mu=nu-nu(S^2\{d}) delta_d,
where nu is extended by zero at d. In particular every nonzero L with this stronger bound has a strictly negative atom at d.

More specifically, let sigma be ordinary surface area on S^2, and let beta be any nonzero real tangent vector at d. The functional
L_beta(f)=integral_{S^2}[f(omega)-f(d)] dsigma(omega)+beta.grad_S f(d)
satisfies all the above algebraic hypotheses and L_beta(|R|^2)>0 for every nonzero R in I_d. For every N it satisfies L_beta(P_N)=-4*pi*N/(N+1), exactly the same detector values as the signed measure sigma-4*pi*delta_d, but L_beta has no finite signed measure representation.

This theorem concerns polynomial functionals. It asserts neither that each such functional is realized by a Helmholtz shell eigenfield nor the existence of a pair of scattering obstacles.

## proof
We use the following standard form of the joint spectral theorem for bounded commuting selfadjoint operators: if T_1,T_2,T_3 are commuting bounded selfadjoint operators on a complex Hilbert space, there is a projection-valued Borel measure E on their joint spectrum in R^3 with T_j=integral omega_j dE, and h(T)=integral h(omega)dE for polynomials h. A polynomial relation among the T_j holds on the support of E. We also use the Radon--Nikodym theorem for finite measures and the uniform density of sphere polynomials in C(S^2). These foundational functional-analysis results are the only representation results used below. No a priori distribution or measure representation for L is used.

1. A bounded multiplication representation on the vanishing ideal.

On I_d define <R,S>=L(conjugate(R)S), with the first slot conjugate linear. Hermitian symmetry follows from the assumption on L. Nonnegativity on the diagonal implies the Cauchy--Schwarz inequality, by applying nonnegativity to R+zS for z in C. Quotient by the null space and complete to a Hilbert space H. For each coordinate omega_j and R in I_d,
  0 <= L(omega_j^2 |R|^2) <= L(|R|^2).
Indeed omega_j R belongs to I_d, and
  |R|^2-omega_j^2|R|^2=sum_{l!=j}|omega_l R|^2
as functions on S^2. Thus multiplication by omega_j preserves the null space and defines a contraction T_j on H. On the dense quotient of I_d,
  <R,T_j S>=<T_j R,S>.
Its bounded extension is selfadjoint. The three operators commute and satisfy sum_j T_j^2=I_H. Their joint spectral measure E is therefore supported on S^2.

Set u_j(omega)=omega_j-d_j and xi_j=[u_j] in H. Define finite matrix-valued measures
  tau_ij(B)=<xi_i,E(B)xi_j>
for Borel B in S^2. For every polynomial h,
  integral h d tau_ij=L(u_i u_j h).                         (1)
The right side is symmetric in i,j and is real when h is real. Polynomial density and uniqueness for finite measures imply that each tau_ij is real and tau_ij=tau_ji. For every complex vector z, the measure sum_ij conjugate(z_i)z_j tau_ij is positive, since its value on B is the squared norm of E(B)sum_j z_j xi_j. Let eta=sum_j tau_jj, a finite positive measure.

2. The matrix measure has rank one away from d.

The polynomial identities u_l u_i=u_i u_l give
  (T_l-d_l)xi_i=(T_i-d_i)xi_l.
After pairing against E(B)xi_j and using the spectral theorem, this says
  u_l tau_ij=u_i tau_lj                                   (2)
as measures. Every tau_ij is absolutely continuous with respect to eta: for an eta-null B, all E(B)xi_j are zero, so every tau_ij(B) is zero. Write tau_ij=M_ij eta. The matrix M is real symmetric positive semidefinite with trace 1 at eta-almost every point. The finitely many identities (2) hold pointwise outside a common eta-null set.

For omega!=d, write u=omega-d and g=|u|^2>0. Choose an index s with u_s!=0. Equation (2) gives M_ij=(u_i/u_s)M_sj. Symmetry then gives M_sj=(u_j/u_s)M_ss. Consequently M=alpha u u^T, and trace M=1 gives alpha=1/g. It follows that, off d,
  tau_ij=u_i u_j nu,   where dnu=(1/g)deta.                (3)
This defines a positive Borel measure, finite on each set a positive distance from d, and
  integral g dnu=eta(S^2\{d})<infinity.                   (4)

Let Q_ij=tau_ij({d}). This is a real symmetric positive semidefinite matrix. The identity
  sum_j (omega_j+d_j)u_j=|omega|^2-|d|^2=0
gives sum_j(T_j+d_j)xi_j=0 in H. Apply E({d}); this gives sum_j d_j E({d})xi_j=0. Pairing with E({d})xi_i proves Qd=0. Combining (3) and this definition,
  tau_ij=u_i u_j nu+Q_ij delta_d.                         (5)

3. Reconstruction of the functional.

Let F be an ambient polynomial representing f in A. Taylor's formula with integral remainder is an exact polynomial identity
 F(d+u)=F(d)+sum_j partial_j F(d)u_j+sum_ij u_i u_j H_ij(u),
where
 H_ij(u)=integral_0^1(1-s)partial_i partial_j F(d+su)ds
is a polynomial and H_ij(0)=(1/2)partial_i partial_j F(d).
Put a_j=L(u_j), a real vector. Apply L and then (1),(5):
 L(f)=a.grad F(d)+(1/2)Q:D^2 F(d)
  +integral [F(omega)-F(d)-grad F(d).u] dnu.              (6)
The last integral is absolutely convergent: its integrand is bounded by a constant depending on F times g on the compact sphere, and (4) applies.

Apply (6) to F(x)=|x|^2-1, whose restriction to S^2 is zero. This yields
  2d.a+tr Q+integral g dnu=0.                            (7)
Let b=Pi a and r=d.grad F(d). The intrinsic gradient equals Pi grad F(d). On tangent vectors the intrinsic Hessian is the restriction of D^2F(d)-r I_3. Since Qd=0,
  Q:D^2F(d)=Q:Hess_S f(d)+r tr Q.
Also d.u=-g/2 on S^2. Substitution in (6) shows that all terms proportional to r have coefficient
  d.a+(1/2)tr Q+(1/2)integral g dnu,
which is zero by (7). The remaining terms are exactly the representation in the statement, written solely using f on the sphere.

For f in C^2(S^2), the compensated difference
 f(omega)-f(d)-grad_S f(d).(omega-d)
is bounded in absolute value by C_0 ||f||_{C^2} g, with a universal C_0. Near d this follows by a geodesic Taylor expansion; the tangent part of omega-d differs from the geodesic initial tangent displacement by O(dist(omega,d)^3). Away from d, g is bounded below and the estimate follows from the C^1 bound. Thus the same formula defines a C^2-bounded extension.

4. Uniqueness and converse.

For a triple in the representation, apply the formula to u_i u_j h, for a polynomial h. This function has value and gradient zero at d. Its tangent Hessian there equals the symmetrized tensor of Pi e_i and Pi e_j times h(d), so the result is
  L(u_i u_j h)=Q_ij h(d)+integral u_i u_j h dnu.           (8)
Each measure on the right is finite, by |u_i u_j|<=g and the weighted integrability of nu. Polynomial density determines these measures uniquely from L. Summing i=j recovers g nu off d and tr Q at d, and the individual atoms recover every Q_ij. Division by g>0 off d recovers nu. Finally b=Pi(L(u_1),L(u_2),L(u_3)), as follows either from (6)--(7) or by testing the intrinsic formula on the coordinate functions. This proves uniqueness.

Conversely let b,Q,nu satisfy the stated hypotheses. The formula is linear, Hermitian, vanishes on 1, and is well defined on sphere functions by absolute convergence. If R(d)=0, then |R|^2 has zero value and gradient at d, and
  (1/2)Q:Hess_S |R|^2(d)
     =sum_ij Q_ij conjugate((grad_S R)_i)(grad_S R)_j>=0.
Its jump integral is integral |R|^2 dnu>=0. This proves conditional positivity. No continuity in the uniform norm is needed.

5. The exact detector and its boundedness criterion.

Write t=(1+d.omega)/2. At d, t=1, grad_S t=0 and Hess_S t=-(1/2)Pi. Hence for N>=0,
 grad_S P_N(d)=0,  Hess_S P_N(d)=-(N/2)Pi.
The formula for L(P_N) follows. The integral is finite for fixed N because
  0<=1-t^N<=N(1-t)=Ng/4.
Both terms of -L(P_N) are nonnegative and nondecreasing in N. If tr Q>0, the first grows linearly. A positive semidefinite Q with trace zero is zero. On S^2\{d}, 0<=t<1, so monotone convergence gives
  limit_N integral(1-t^N)dnu=nu(S^2\{d}),
allowing infinity. This proves the stated boundedness criterion and finite limit, and also shows that b is not detected.

For completeness, the increments b_n=-L(P_{n+1})+L(P_n) have the Hausdorff moment representation
 b_n=(tr Q/4)+integral t^n(1-t)dnu.
Thus their representing finite positive measure on [0,1] is
 (tr Q/4)delta_1+t_*((1-t)nu).
In particular (-1)^r Delta^r b_n>=0 for all integers n,r>=0. This is the classical completely-alternating-sequence structure, here obtained directly from the full representation rather than assumed.

exec
/bin/bash -lc "sed -n '10,254p' ../fact_graph/facts/d3f5f9ce49d040a2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
# Actual-source cap cancellation and the complete bottom/rim obstruction

Fix arbitrary k>0 and d in the unit sphere S^2 before choosing obstacles.
Let D_- and D_+ be nonempty bounded open subsets of R^3 with complete,
one-sided embedded C-infinity boundaries Gamma_- and Gamma_+. Each
material is path connected, its entire boundary is connected, and its
own exterior G_±=R^3 minus closure(D_±) is connected. Assume
closure(D_-) is compactly contained in D_+. For the sole unit incident
plane p(X)=exp(ik d.X), let U_±=p+s_± solve
(Delta+k^2)U_±=0 in G_± and U_±=0 on Gamma_±, with s_± outgoing.
Assume their complete complex far fields agree for every theta in S^2,
in the normalization

    s_±(R theta)=exp(ikR)F_far,±(theta)/(4pi R)+O(R^-2).

Use the common actual field U=U_- furnished by fact ccec61f8b1a236b2:
U=U_+ in G_+, U=0 on both complete walls, and U=p+s with s outgoing.
Write L=Delta+k^2, q=partial_nu- U on Gamma_-, and
r=partial_nu+ U on Gamma_+, where each nu_± points out of its material.
All statements below concern these unchanged complete physical q,r.

Write X=y+t d with y in d-perp, identified isometrically with R^2, and
let h_±=max{d.X:X in closure(D_±)}. One has h_-<h_+, and regular values
of the restriction of t to Gamma_+ exist in (h_-,h_+). Fix ANY such
regular value t0. Define

    z=t-t0, delta=t0-h_->0, c=exp(ik t0),
    K=D_+ intersect {z>0}, Sigma=Gamma_+ intersect {z>0},
    E={y:y+t0 d is in D_+}, C=partial E,
    f(y)=U(y+t0 d), g(y)=partial_t U(y+t0 d), u=1_E f.

The set E is nonempty with compact smooth boundary C, and K is the
complete cap with its piecewise smooth boundary. All components of
K, Sigma, E and C are retained. On C put
nu_y=nu_+-(nu_+.d)d and n=nu_y/|nu_y|, the planar outward normal.
The regular-value condition ensures nu_y!=0 there. Surface measure is
dS, planar Lebesgue measure is dy, and rim arclength is ds. For a planar
integrable function or finite measure a use
hat a(xi)=integral exp(-i xi.y)a(dy), with inverse factor (2pi)^-2.
Let S^1 be the unit circle in d-perp with its usual arclength measure de.
For tau>k, e in S^1, put alpha=sqrt(tau^2-k^2) and

    A_±(tau,e)=integral_Sigma exp(-i tau e.y ± alpha z) r dS,
    S(tau,e)=(A_+(tau,e)-A_-(tau,e))/(2alpha).

Let Phi_k(X)=exp(ik|X|)/(4pi|X|), normalized by L Phi_k=-delta_0.
For a surface Sigma or curve C, delta_Sigma or delta_C denotes its
induced measure as a distribution. In expressions involving z,
delta_0(z) is the one-dimensional Dirac mass and delta'_0(z) its
distributional derivative. Let W=1_K U, extended by zero to R^3.

Then the following four linked conclusions hold.

1. Complete cap distribution and cancellation of the actual sources.

The complete source formula, with no inverse of a boundary layer
operator, is

    U(X)=p(X)-integral_Gamma- Phi_k(X-Y)q(Y)dS_Y,   X in G_-,
    r(X)=partial_nu+ p(X)
              -integral_Gamma- partial_nu+(X)Phi_k(X-Y)q(Y)dS_Y,
                                                        X in Gamma_+.

The planar trace f is analytic on the whole real plane, has
f(y)=c+O(|y|^-1) at infinity, and vanishes on C. The compact zero
extension u is nonzero and belongs to H^1(R^2). In distributions,

    L W=-r delta_Sigma+(1_E g)delta_0(z)+u delta'_0(z),
    A_±(tau,e)=hat(1_E g)(tau e) ∓ alpha hat u(tau e),
    S(tau,e)=-hat u(tau e).

There is no additional codimension-two rim mass in L W; both bottom
terms displayed here are present. These formulas also hold on each
complete cap component with all of its own bottom pieces.

More explicitly, for
v(X)=exp(-i tau e.y)sinh(alpha z)/alpha and any smooth homogeneous
Helmholtz field w near the entire closed cap,

    integral_Sigma v partial_nu+ w
       =integral_Sigma w partial_nu+ v
                          -integral_E w(y+t0 d)exp(-i tau e.y)dy.

Applying this to p and to each separated kernel Phi_k(X-Y), for every
Y in Gamma_-, makes the difference of their outer value terms exactly

    integral_Sigma [p(X)-integral_Gamma- Phi_k(X-Y)q(Y)dS_Y]
                    partial_nu+ v(X)dS_X
       =integral_Sigma U partial_nu+ v=0.

This is cancellation of the entire outer trace, before asymptotics.
It retains every phase of q and r and the coefficient-one plane.
The three-dimensional Fourier transform of L W at a complex frequency
zeta is (k^2-zeta.zeta)hat W(zeta), where the dot product is bilinear.
At zeta=(tau e,i alpha), the growing test lies on zeta.zeta=k^2,
so that transform vanishes exactly.

2. The actual bottom/rim source hierarchy and its quantitative bound.

Define b=partial_n f on C and the full remainder

    R0(xi)=hat(1_E partial_t^2 U|t=t0)(xi)
                       +integral_C b(y)exp(-i xi.y)ds.

Their exact physical source contents and their distributional identity are

    b=r|nu_y|
       =-integral_Gamma- partial_n(y)Phi_k(y+t0 d-Y)q(Y)dS_Y,
    partial_t^2 U(y+t0 d)
       =-k^2 c-integral_Gamma- partial_t^2 Phi_k(y+t0 d-Y)q(Y)dS_Y,
    (Delta_y+k^2)u=-1_E partial_t^2 U|t=t0-b delta_C,
    S(tau,e)=-R0(tau e)/(tau^2-k^2).

Put Q1=integral_Gamma- |q|dS, A_E=area(E), L_C=length(C), and

    C1=(k/delta+1/delta^2)/(4pi),
    C2=(k^2/delta+2k/delta^2+2/delta^3)/(4pi).

Uniformly for every tau>k and e in S^1,

    |S(tau,e)|
       <=[A_E(k^2+C2 Q1)+L_C C1 Q1]/(tau^2-k^2).

In addition A_±(tau,e)=O(tau^-1) as tau tends to infinity, uniformly
in e, with constants depending on this fixed physical pair and slice.

For every integer j>=0 and xi in R^2 define

    w_j(y)=partial_t^(2j)U(y+t0 d)
           =(ik)^(2j)c
                -integral_Gamma- partial_t^(2j)Phi_k(y+t0 d-Y)q(Y)dS_Y,
    F_j(xi)=integral_E w_j(y)exp(-i xi.y)dy,
    B_j(xi)=integral_C [partial_n w_j+i(xi.n)w_j]exp(-i xi.y)ds.

For every integer N>=1 there is the finite exact identity

    hat u(tau e)
       =sum_(j=0)^(N-1)alpha^(-2j-2)B_j(tau e)
                                      +alpha^(-2N)F_N(tau e).

Here B_0 is the full b-rim transform. All higher rim values, including
the i(xi.n)w_j terms and the plane in them, remain. No convergence of
an infinite series in N or derivative bound uniform in N is asserted.

3. Source-gap damping before restriction, non-exponential angular-mean
spectrum after restriction, and the exact Sobolev rim threshold.

For eta in R^2 off |eta|=k let beta(eta)=sqrt(k^2-|eta|^2), positive real
inside the disk and positive imaginary outside it, and set

    a_sc(eta)=-i/(2beta(eta))
         integral_Gamma- q(Y)
           exp[-i eta.Y_y+i beta(eta)(t0-Y_t)]dS_Y,

where Y_y=Y-(d.Y)d and Y_t=d.Y. This is an L1 spectral density, with
its grazing-circle values immaterial to the integral. In tempered
distributions and by ordinary absolutely convergent convolution,

    hat f=(2pi)^2 c delta_0+a_sc,
    hat u(xi)=c hat(1_E)(xi)
                 +(2pi)^-2 integral_R2 hat(1_E)(xi-eta)a_sc(eta)deta.

For |eta|>k put a_eta=sqrt(|eta|^2-k^2). The genuine source-gap estimate is

    |a_sc(eta)|<=Q1 exp(-delta a_eta)/(2a_eta).

The propagating disk, locally integrable grazing singularity, evanescent
spectrum and plane mass are all retained. This estimate is on the uncut
scattered spectrum; it does not pass through the actual multiplication
by 1_E as the same exponential bound.

Precisely, put M(tau)=(integral_S1 |S(tau,e)|^2 de)^(1/2). For every
epsilon>0,

    integral_k^infinity exp(2epsilon tau)M(tau)^2 tau dtau=infinity,
    limsup_(tau->infinity) tau^-1 log M(tau)=0,

with log 0=-infinity. This is an angular-mean statement; it supplies
no pointwise lower bound for each e and no polynomial asymptotic
equivalence.

In planar normal coordinates y=s+v n(s), s in C, let m be the least
integer j>=1 such that partial_v^j f(s+v n(s))|v=0 is not identically
zero on the whole C. Such an integer exists and is finite. For each
real a>=0 define H^a(R^2) by the Fourier condition
integral_R2 (1+|xi|^2)^a |hat u(xi)|^2 dxi<infinity. Then

    u belongs to H^a(R^2) if and only if a<m+1/2.

Equivalently integral_k^infinity (1+tau^2)^a M(tau)^2 tau dtau is
finite exactly when a<m+1/2. The endpoint a=m+1/2 fails. No m=1
assumption or nonzero-r assumption on the whole rim is imposed; all
higher rim multiplicities and critical conormal zeros remain.

4. Exact scope of the method obstruction.

For rho=alpha/tau, phi=rho z-i e.y and
P_T=I-nu_+ tensor nu_+ on Sigma, the surface gradient satisfies

    |grad_Sigma phi|^2
       =rho^2[1-(nu_+.d)^2]+[1-(nu_+.e)^2]>=rho^2>0,

where the norm is Hermitian. With
V=conjugate(grad_Sigma phi)/|grad_Sigma phi|^2 and mu the outward
conormal of closure(Sigma) on its complete rim, each smooth amplitude
a on closure(Sigma) satisfies

    integral_Sigma a exp(tau phi)dS
       =tau^-1 integral_C a(V.mu)exp(-i tau e.y)ds
          -tau^-1 integral_Sigma div_Sigma(aV)exp(tau phi)dS.

For tau>=sqrt(2)k, any fixed finite number N of iterations leaves
the full finite rim sum and a surface remainder bounded by
C_N tau^-N exp(alpha H), where H=h_+-t0 and C_N may depend on
the fixed amplitude, wall and N, but is uniform in e and tau.
This is an upper estimate and does not provide a nonzero leading
complex coefficient or a lower bound from a positive support height.

The elementary identity

    integral_R exp(-tau x^2/2-i tau x)dx
                       =sqrt(2pi/tau)exp(-tau/2),  tau>0,

is only a calculus check that a real nondegenerate height maximum need
not control a complex oscillatory lower bound. It is not a scattering
field or an obstacle construction.

The first surviving original-source pairing is exactly R0, with the
complete physical representations in part 2, followed by its finite
rim-jet successors B_j,F_N. The O(tau^-2) sine-moment estimate is an
UPPER bound. The zero angular-mean exponential rate and the threshold
m+1/2 provide no contradictory physical sign. This proposition supplies
no incompatible lower bound, constructs no matching pair, excludes no
fixed original pair, and proves no general N, X, CB or SC uniqueness
theorem. It screens out the inference that uncut source-gap decay
survives sharp restriction, and the height-alone lower-bound inference.
It does not rule out a different physical estimate exploiting additional
properties of the same actual sources.

The sole established predecessor is ccec61f8b1a236b2. All cap/source,
Fourier, critical-value and regularity calculations are contained in the
proof. Historical references to other author notes or facts in the
preserved proof are comparisons of scope and are not dependencies.


web search: 
web search: Hunter Theorem 4.25 Dirichlet Laplacian complete orthonormal eigenfunctions H_0^1 L^2 Notes partial differential equations ...
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: https://arxiv.org/pdf/1505.05433v3
web search: 
web search: 
codex
The positive-part argument accounts for both walls, and the gradient cutoff excludes mass on critical zero sets without assuming finite perimeter. I’m now checking the Fourier signs, source kernels, and mixed operator pairings.
web search: 
web search: 
web search: 
exec
/bin/bash -lc "sed -n '100,150p' ../fact_graph/facts/e1a550f65eb9c368.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
is needed. The integral in K_* is finite and strictly positive.

The following proposition holds, with constants
depending on the fixed patch, cutoffs, field and geometry only.

* There is an exact analytic transverse factorization
  U=n b(s,t,n)(t-zeta(s,n)), with b nonzero,
  Re zeta=mu(s)n²+O(n³), Im zeta=-gamma(s)n²+O(n³), and

  mu=(Delta_Gamma t)/6+
                (grad_Gamma log|e r_0|.grad_Gamma t)/3 at t=0.       (1.8)

  All derivatives of the remainders used below are uniform on I.
  In particular U has no real zero for 0<n<n_0 in this patch.

* For B=Im(v_h/U), which is defined for n>0 in this patch, let

  E(n)=integral_I integral psi² j S
       [(partial_n B)²+g^{ss}(partial_s B)²
         +2g^{st}(partial_s B)(partial_t B)
         +g^{tt}(partial_t B)²]dt ds.

  Then, uniformly on the L² unit ball of Hcal,

  n² E(n) =
    integral_I [pi psi_0² j_0 g_0^{tt}|r_0(s,0)|²/(2|gamma|)]
                                                  c_0(s)²ds + O(n). (1.9)

* Uniformly on that same source ball, as tau decreases to zero,

  E_tau=tau^(-1/3) Q_psi(h)+O(tau^(-1/6))||h||²,
  C_tau=tau^(-1/3) Q_psi(h)+O(1+|log tau|)||h||²,
  L_tau=O(tau^(-1/6))||h||²,
  P_tau=O(tau^(-1/6))||h||².                              (1.10)

  These are SIGNED estimates for C_tau, L_tau and P_tau. In particular
  tau^(1/3)P_tau tends uniformly to zero; no assertion about the
  corresponding absolute forcing integral is inserted.

* If c_0 vanishes throughout a fixed neighborhood of the tangential
  support, E_tau<=C||h||² uniformly, and the local unregularized energy
  integral_0^{n_0}E(n)dn is finite. If Q_psi(h)>0, E_tau instead diverges
  with the positive coefficient in (1.10), and (1.9) gives infinite
  unregularized local energy. Every matched translation and axial
  rotation has c_0=0 on this SAME geometry and passes the boundedness
  test, with its actual normal trace retained.

* For smooth h in Hcal the exact full-shell identity is
  E_tau=L_tau+C_tau-P_tau, and E_tau=C_tau-P_tau for psi=1.
  The localized collar identity extends to all L² h in Hcal. The leading real
  source quadratic in (1.7) therefore occurs on BOTH sides. The

exec
/bin/bash -lc "rg -n '\"CB\"|\"SC\"|\"FF4\"' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

web search: "1505.05433v3" "Lemma 8.5" ...
codex
The source and operator calculations check out, including the conjugate contribution in the Fourier formula and the radiation cross pairing. I’m finishing the amplitude and phase-average arguments, with particular attention to critical wall points and the strict inequality.
web search: 
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

web search: https://arxiv.org/abs/1505.05433
web search: 
web search: 'Lemma 8.5.'
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: site:math.ucdavis.edu/~hunter/pdes "bounded in some direction" "unique weak solution" "4.11" ...
codex
The amplitude and phase-average arguments check out, including the factor of two on interior sheets and the exclusion of critical-wall mass. I found no errors or gaps and am writing the verification report.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T195815Z_cd4800cc5ca0/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T195815Z_cd4800cc5ca0/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T195815Z_cd4800cc5ca0/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f526c3b63b8e66969554c321b98a384b4a2a7264
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T195815Z_cd4800cc5ca0/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the complete proof, Sections 0–9, sequentially. All five assertions follow under the stated hypotheses. No critical errors, reasoning gaps, or applicable hard-prohibition violations were found.\n\nDependency checks: the cited fact statements match the uses made here. Fact ccec61f8b1a236b2 supplies the original common field and physical traces; e1a550f65eb9c368 expressly supplies the component-period conclusion independently of its additional local divisor assumptions; 184062570f94c998 supplies the required interior zero-set geometry without a wall estimate. Facts 4438cebb4584682f and 2abf707933a28273 are used within their stated comparison scopes, and d3f5f9ce49d040a2 is only a convention comparison. No unproved residual narrowing is inherited.\n\nExternal statements were checked using arXiv theorem search and primary-source retrieval. The compact measure representation is the applicable specialization of [Tao, Theorem 24](https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/). The variational inverse and complete spectral basis agree with Corollary 4.10 and Theorems 4.11, 4.23 and 4.25 of [Hunter's notes, revision 18 June 2014](https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf). The finite-perimeter hypothesis in [Caffarelli–Patrizi–Quitalo, Lemma 8.5, arXiv v3](https://arxiv.org/pdf/1505.05433) is present; that lemma is correctly excluded from the argument.\n\nSections 1–4 correctly establish the layer signs, demodulated equations, full-limit positive measures, both wall densities, and the exclusion of mass on the entire critical zero set. The distributional current retains its signed remainder. The Fourier shifts, conjugate-source contribution, moment identities, kernel bounds, and everywhere-continuous Newtonian potentials are consistent with the distributional equations.\n\nSections 5–8 correctly construct the positive contraction B, its mixed pairings and complete eigenfunction expansion, retaining resonant modes. The local Green-kernel construction justifies cross pairings of both signs. The outgoing residual, far-field normalization and two wall fluxes have the stated signs and constants. The angular comparisons and failure of homogeneous Helmholtz realization for pT do not introduce a source-realization assumption.\n\nSection 9 correctly proves full-limit amplitude convergence and exhausts its possible measure contributions: the interior density, the coefficient 2 on regular interior sheets, and the two physical-wall densities. The growth estimate removes the exceptional interior set; the separate small-gradient wall covering removes wall-critical mass. Phase averaging is justified by uniform mass bounds and measurable test pairings. The nonzero phase period makes the physical phase-energy integral strictly positive, proving the stated strict necessary inequality. The result remains a necessary-condition and method-limit theorem and makes no uniqueness or original-pair exclusion claim.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T195815Z_cd4800cc5ca0/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T195815Z_cd4800cc5ca0/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f526c3b63b8e66969554c321b98a384b4a2a7264
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T195815Z_cd4800cc5ca0/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the complete proof, Sections 0–9, sequentially. All five assertions follow under the stated hypotheses. No critical errors, reasoning gaps, or applicable hard-prohibition violations were found.\n\nDependency checks: the cited fact statements match the uses made here. Fact ccec61f8b1a236b2 supplies the original common field and physical traces; e1a550f65eb9c368 expressly supplies the component-period conclusion independently of its additional local divisor assumptions; 184062570f94c998 supplies the required interior zero-set geometry without a wall estimate. Facts 4438cebb4584682f and 2abf707933a28273 are used within their stated comparison scopes, and d3f5f9ce49d040a2 is only a convention comparison. No unproved residual narrowing is inherited.\n\nExternal statements were checked using arXiv theorem search and primary-source retrieval. The compact measure representation is the applicable specialization of [Tao, Theorem 24](https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/). The variational inverse and complete spectral basis agree with Corollary 4.10 and Theorems 4.11, 4.23 and 4.25 of [Hunter's notes, revision 18 June 2014](https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf). The finite-perimeter hypothesis in [Caffarelli–Patrizi–Quitalo, Lemma 8.5, arXiv v3](https://arxiv.org/pdf/1505.05433) is present; that lemma is correctly excluded from the argument.\n\nSections 1–4 correctly establish the layer signs, demodulated equations, full-limit positive measures, both wall densities, and the exclusion of mass on the entire critical zero set. The distributional current retains its signed remainder. The Fourier shifts, conjugate-source contribution, moment identities, kernel bounds, and everywhere-continuous Newtonian potentials are consistent with the distributional equations.\n\nSections 5–8 correctly construct the positive contraction B, its mixed pairings and complete eigenfunction expansion, retaining resonant modes. The local Green-kernel construction justifies cross pairings of both signs. The outgoing residual, far-field normalization and two wall fluxes have the stated signs and constants. The angular comparisons and failure of homogeneous Helmholtz realization for pT do not introduce a source-realization assumption.\n\nSection 9 correctly proves full-limit amplitude convergence and exhausts its possible measure contributions: the interior density, the coefficient 2 on regular interior sheets, and the two physical-wall densities. The growth estimate removes the exceptional interior set; the separate small-gradient wall covering removes wall-critical mass. Phase averaging is justified by uniform mass bounds and measurable test pairings. The nonzero phase period makes the physical phase-energy integral strictly positive, proving the stated strict necessary inequality. The result remains a necessary-condition and method-limit theorem and makes no uniqueness or original-pair exclusion claim.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T195815Z_cd4800cc5ca0/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the complete proof, Sections 0–9, sequentially. All five assertions follow under the stated hypotheses. No critical errors, reasoning gaps, or applicable hard-prohibition violations were found.\n\nDependency checks: the cited fact statements match the uses made here. Fact ccec61f8b1a236b2 supplies the original common field and physical traces; e1a550f65eb9c368 expressly supplies the component-period conclusion independently of its additional local divisor assumptions; 184062570f94c998 supplies the required interior zero-set geometry without a wall estimate. Facts 4438cebb4584682f and 2abf707933a28273 are used within their stated comparison scopes, and d3f5f9ce49d040a2 is only a convention comparison. No unproved residual narrowing is inherited.\n\nExternal statements were checked using arXiv theorem search and primary-source retrieval. The compact measure representation is the applicable specialization of [Tao, Theorem 24](https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/). The variational inverse and complete spectral basis agree with Corollary 4.10 and Theorems 4.11, 4.23 and 4.25 of [Hunter's notes, revision 18 June 2014](https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf). The finite-perimeter hypothesis in [Caffarelli–Patrizi–Quitalo, Lemma 8.5, arXiv v3](https://arxiv.org/pdf/1505.05433) is present; that lemma is correctly excluded from the argument.\n\nSections 1–4 correctly establish the layer signs, demodulated equations, full-limit positive measures, both wall densities, and the exclusion of mass on the entire critical zero set. The distributional current retains its signed remainder. The Fourier shifts, conjugate-source contribution, moment identities, kernel bounds, and everywhere-continuous Newtonian potentials are consistent with the distributional equations.\n\nSections 5–8 correctly construct the positive contraction B, its mixed pairings and complete eigenfunction expansion, retaining resonant modes. The local Green-kernel construction justifies cross pairings of both signs. The outgoing residual, far-field normalization and two wall fluxes have the stated signs and constants. The angular comparisons and failure of homogeneous Helmholtz realization for pT do not introduce a source-realization assumption.\n\nSection 9 correctly proves full-limit amplitude convergence and exhausts its possible measure contributions: the interior density, the coefficient 2 on regular interior sheets, and the two physical-wall densities. The growth estimate removes the exceptional interior set; the separate small-gradient wall covering removes wall-critical mass. Phase averaging is justified by uniform mass bounds and measurable test pairings. The nonzero phase period makes the physical phase-energy integral strictly positive, proving the stated strict necessary inequality. The result remains a necessary-condition and method-limit theorem and makes no uniqueness or original-pair exclusion claim.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T195815Z_cd4800cc5ca0/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T195815Z_cd4800cc5ca0/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f526c3b63b8e66969554c321b98a384b4a2a7264
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T195815Z_cd4800cc5ca0/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the complete proof, Sections 0–9, sequentially. All five assertions follow under the stated hypotheses. No critical errors, reasoning gaps, or applicable hard-prohibition violations were found.\n\nDependency checks: the cited fact statements match the uses made here. Fact ccec61f8b1a236b2 supplies the original common field and physical traces; e1a550f65eb9c368 expressly supplies the component-period conclusion independently of its additional local divisor assumptions; 184062570f94c998 supplies the required interior zero-set geometry without a wall estimate. Facts 4438cebb4584682f and 2abf707933a28273 are used within their stated comparison scopes, and d3f5f9ce49d040a2 is only a convention comparison. No unproved residual narrowing is inherited.\n\nExternal statements were checked using arXiv theorem search and primary-source retrieval. The compact measure representation is the applicable specialization of [Tao, Theorem 24](https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/). The variational inverse and complete spectral basis agree with Corollary 4.10 and Theorems 4.11, 4.23 and 4.25 of [Hunter's notes, revision 18 June 2014](https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf). The finite-perimeter hypothesis in [Caffarelli–Patrizi–Quitalo, Lemma 8.5, arXiv v3](https://arxiv.org/pdf/1505.05433) is present; that lemma is correctly excluded from the argument.\n\nSections 1–4 correctly establish the layer signs, demodulated equations, full-limit positive measures, both wall densities, and the exclusion of mass on the entire critical zero set. The distributional current retains its signed remainder. The Fourier shifts, conjugate-source contribution, moment identities, kernel bounds, and everywhere-continuous Newtonian potentials are consistent with the distributional equations.\n\nSections 5–8 correctly construct the positive contraction B, its mixed pairings and complete eigenfunction expansion, retaining resonant modes. The local Green-kernel construction justifies cross pairings of both signs. The outgoing residual, far-field normalization and two wall fluxes have the stated signs and constants. The angular comparisons and failure of homogeneous Helmholtz realization for pT do not introduce a source-realization assumption.\n\nSection 9 correctly proves full-limit amplitude convergence and exhausts its possible measure contributions: the interior density, the coefficient 2 on regular interior sheets, and the two physical-wall densities. The growth estimate removes the exceptional interior set; the separate small-gradient wall covering removes wall-critical mass. Phase averaging is justified by uniform mass bounds and measurable test pairings. The nonzero phase period makes the physical phase-energy integral strictly positive, proving the stated strict necessary inequality. The result remains a necessary-condition and method-limit theorem and makes no uniqueness or original-pair exclusion claim.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the complete proof, Sections 0–9, sequentially. All five assertions follow under the stated hypotheses. No critical errors, reasoning gaps, or applicable hard-prohibition violations were found.\n\nDependency checks: the cited fact statements match the uses made here. Fact ccec61f8b1a236b2 supplies the original common field and physical traces; e1a550f65eb9c368 expressly supplies the component-period conclusion independently of its additional local divisor assumptions; 184062570f94c998 supplies the required interior zero-set geometry without a wall estimate. Facts 4438cebb4584682f and 2abf707933a28273 are used within their stated comparison scopes, and d3f5f9ce49d040a2 is only a convention comparison. No unproved residual narrowing is inherited.\n\nExternal statements were checked using arXiv theorem search and primary-source retrieval. The compact measure representation is the applicable specialization of [Tao, Theorem 24](https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/). The variational inverse and complete spectral basis agree with Corollary 4.10 and Theorems 4.11, 4.23 and 4.25 of [Hunter's notes, revision 18 June 2014](https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf). The finite-perimeter hypothesis in [Caffarelli–Patrizi–Quitalo, Lemma 8.5, arXiv v3](https://arxiv.org/pdf/1505.05433) is present; that lemma is correctly excluded from the argument.\n\nSections 1–4 correctly establish the layer signs, demodulated equations, full-limit positive measures, both wall densities, and the exclusion of mass on the entire critical zero set. The distributional current retains its signed remainder. The Fourier shifts, conjugate-source contribution, moment identities, kernel bounds, and everywhere-continuous Newtonian potentials are consistent with the distributional equations.\n\nSections 5–8 correctly construct the positive contraction B, its mixed pairings and complete eigenfunction expansion, retaining resonant modes. The local Green-kernel construction justifies cross pairings of both signs. The outgoing residual, far-field normalization and two wall fluxes have the stated signs and constants. The angular comparisons and failure of homogeneous Helmholtz realization for pT do not introduce a source-realization assumption.\n\nSection 9 correctly proves full-limit amplitude convergence and exhausts its possible measure contributions: the interior density, the coefficient 2 on regular interior sheets, and the two physical-wall densities. The growth estimate removes the exceptional interior set; the separate small-gradient wall covering removes wall-critical mass. Phase averaging is justified by uniform mass bounds and measurable test pairings. The nonzero phase period makes the physical phase-energy integral strictly positive, proving the stated strict necessary inequality. The result remains a necessary-condition and method-limit theorem and makes no uniqueness or original-pair exclusion claim.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T195815Z_cd4800cc5ca0/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T195815Z_cd4800cc5ca0/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f526c3b63b8e66969554c321b98a384b4a2a7264
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T195815Z_cd4800cc5ca0/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the complete proof, Sections 0–9, sequentially. All five assertions follow under the stated hypotheses. No critical errors, reasoning gaps, or applicable hard-prohibition violations were found.\n\nDependency checks: the cited fact statements match the uses made here. Fact ccec61f8b1a236b2 supplies the original common field and physical traces; e1a550f65eb9c368 expressly supplies the component-period conclusion independently of its additional local divisor assumptions; 184062570f94c998 supplies the required interior zero-set geometry without a wall estimate. Facts 4438cebb4584682f and 2abf707933a28273 are used within their stated comparison scopes, and d3f5f9ce49d040a2 is only a convention comparison. No unproved residual narrowing is inherited.\n\nExternal statements were checked using arXiv theorem search and primary-source retrieval. The compact measure representation is the applicable specialization of [Tao, Theorem 24](https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/). The variational inverse and complete spectral basis agree with Corollary 4.10 and Theorems 4.11, 4.23 and 4.25 of [Hunter's notes, revision 18 June 2014](https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf). The finite-perimeter hypothesis in [Caffarelli–Patrizi–Quitalo, Lemma 8.5, arXiv v3](https://arxiv.org/pdf/1505.05433) is present; that lemma is correctly excluded from the argument.\n\nSections 1–4 correctly establish the layer signs, demodulated equations, full-limit positive measures, both wall densities, and the exclusion of mass on the entire critical zero set. The distributional current retains its signed remainder. The Fourier shifts, conjugate-source contribution, moment identities, kernel bounds, and everywhere-continuous Newtonian potentials are consistent with the distributional equations.\n\nSections 5–8 correctly construct the positive contraction B, its mixed pairings and complete eigenfunction expansion, retaining resonant modes. The local Green-kernel construction justifies cross pairings of both signs. The outgoing residual, far-field normalization and two wall fluxes have the stated signs and constants. The angular comparisons and failure of homogeneous Helmholtz realization for pT do not introduce a source-realization assumption.\n\nSection 9 correctly proves full-limit amplitude convergence and exhausts its possible measure contributions: the interior density, the coefficient 2 on regular interior sheets, and the two physical-wall densities. The growth estimate removes the exceptional interior set; the separate small-gradient wall covering removes wall-critical mass. Phase averaging is justified by uniform mass bounds and measurable test pairings. The nonzero phase period makes the physical phase-energy integral strictly positive, proving the stated strict necessary inequality. The result remains a necessary-condition and method-limit theorem and makes no uniqueness or original-pair exclusion claim.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
172,464
{
  "verification_report": {
    "summary": "Verified the complete proof, Sections 0–9, sequentially. All five assertions follow under the stated hypotheses. No critical errors, reasoning gaps, or applicable hard-prohibition violations were found.\n\nDependency checks: the cited fact statements match the uses made here. Fact ccec61f8b1a236b2 supplies the original common field and physical traces; e1a550f65eb9c368 expressly supplies the component-period conclusion independently of its additional local divisor assumptions; 184062570f94c998 supplies the required interior zero-set geometry without a wall estimate. Facts 4438cebb4584682f and 2abf707933a28273 are used within their stated comparison scopes, and d3f5f9ce49d040a2 is only a convention comparison. No unproved residual narrowing is inherited.\n\nExternal statements were checked using arXiv theorem search and primary-source retrieval. The compact measure representation is the applicable specialization of [Tao, Theorem 24](https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/). The variational inverse and complete spectral basis agree with Corollary 4.10 and Theorems 4.11, 4.23 and 4.25 of [Hunter's notes, revision 18 June 2014](https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf). The finite-perimeter hypothesis in [Caffarelli–Patrizi–Quitalo, Lemma 8.5, arXiv v3](https://arxiv.org/pdf/1505.05433) is present; that lemma is correctly excluded from the argument.\n\nSections 1–4 correctly establish the layer signs, demodulated equations, full-limit positive measures, both wall densities, and the exclusion of mass on the entire critical zero set. The distributional current retains its signed remainder. The Fourier shifts, conjugate-source contribution, moment identities, kernel bounds, and everywhere-continuous Newtonian potentials are consistent with the distributional equations.\n\nSections 5–8 correctly construct the positive contraction B, its mixed pairings and complete eigenfunction expansion, retaining resonant modes. The local Green-kernel construction justifies cross pairings of both signs. The outgoing residual, far-field normalization and two wall fluxes have the stated signs and constants. The angular comparisons and failure of homogeneous Helmholtz realization for pT do not introduce a source-realization assumption.\n\nSection 9 correctly proves full-limit amplitude convergence and exhausts its possible measure contributions: the interior density, the coefficient 2 on regular interior sheets, and the two physical-wall densities. The growth estimate removes the exceptional interior set; the separate small-gradient wall covering removes wall-critical mass. Phase averaging is justified by uniform mass bounds and measurable test pairings. The nonzero phase period makes the physical phase-energy integral strictly positive, proving the stated strict necessary inequality. The result remains a necessary-condition and method-limit theorem and makes no uniqueness or original-pair exclusion claim.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
