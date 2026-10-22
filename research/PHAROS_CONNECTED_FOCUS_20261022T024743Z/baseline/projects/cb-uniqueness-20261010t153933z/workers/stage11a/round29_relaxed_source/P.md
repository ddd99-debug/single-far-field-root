# Proof of the common scalar relaxation probe

AUTHOR_UNVERIFIED throughout. The accepted inputs are only those named
in S.md. The source-screen card is motivation, not a predecessor.

## 1. The exact original equations

Full complex far-field equality and exterior uniqueness identify U_Bj
with U_Dj throughout the exterior of D_j. On the shell Omega_j,
w_j=U_Bj, and it vanishes on both full walls. Its zero extension lies
in H_0^1(Omega_j), and testing its Helmholtz equation by itself gives

    ||grad w_j||_2^2=k^2||w_j||_2^2.                         (P1)

It is nonzero: otherwise the actual field of B_j vanishes on the open
shell, hence by unique continuation on its connected exterior, contrary
to its coefficient-one incident field at infinity. The supports of
u_Dj and w_j, including their weak gradients, are disjoint up to null
sets. Hence

    ||u_Bj||_H1(Q)^2=||u_Dj||_H1(Q)^2+(1+k^2)t_j^2.          (P2)

For every psi in V_j, the actual field satisfies
a(u_Bj,psi)=ell_p(psi). Green's formula for the known zero extension is

    a(u_Dj,psi)=ell_p(psi)-<T_j,psi>.                        (P3)

Subtracting proves (S12). The normal convention matters: L_k w_j is
the inner material-outward source minus the outer material-outward
source. In particular it is T_Bj-T_j, not either source alone.
Strong H^1 convergence of u_Dj and a fixed compact cutoff give
T_j -> T_0 strongly in H^-1(R^3).

Bounded t_j gives weak H^1 and strong L^2 compactness of w_j. If t_j
diverges, the same applies to v_j=w_j/t_j, with unit L^2 norm and
gradient norm k. Since every compact subset outside closure(A)
eventually avoids D_j, the limits vanish there. The smooth-boundary
zero-extension characterization gives w,v in H_0^1(A).
These arguments keep all of Omega_j and require no uniform shell gap.

## 2. The precise primary compactness input

Primary source: G. Dal Maso and F. Murat, *Asymptotic behaviour and
correctors for linear Dirichlet problems with simultaneously varying
operators and domains*, Ann. I. H. Poincare AN 21 (2004), 445-486,
doi:10.1016/j.anihpc.2003.05.001, arXiv:math/0205225v1.
The version used for theorem numbering is the published 2004 PDF,
paper_id DM-Murat-2004, theorem_ids Theorems 5.1 and 5.2, Corollary 5.5.

Here is the complete specialization needed. For any open O_j contained
in a fixed bounded open Q, there is a subsequence and mu in M_0^+(Q)
such that whenever real f_j -> f strongly in H^-1(Q), the zero-extended
solutions y_j in H_0^1(O_j) of -Delta y_j=f_j converge weakly in
H_0^1(Q) to the unique y in H_0^1(Q) intersect L^2(mu) satisfying

    int grad y.grad psi + int y psi dmu=<f,psi>
                         for all psi in H_0^1(Q) intersect L^2(mu). (P4)

The same subsequence and measure work for EVERY right-hand side. By
compact embedding the convergence is also strong in L^2. Taking y_j
and y as tests, strong convergence of the loads implies

    lim int|grad y_j|^2=int|grad y|^2+int|y|^2 dmu.            (P5)

Denote these real coercive solution operators by R_j and R_mu.

The paper's equations (2.2), (4.1) and Remark 4.1 identify H_0^1(O_j)
with the energy domain of the infinite capacitary measure outside O_j.
Here A^epsilon=I, so the paper's H-convergence hypothesis is literal
identity; no matrix homogenization or anisotropic phase law is imported.
Its bar denotes matrix transpose, not complex conjugation. We apply
the real theorem to both components on one subsequence and only then
complexify. The Helmholtz sign and the outgoing boundary term are NOT
part of the coercive theorem; they are handled in Section 3 below.

The proof mechanism read in the primary paper is useful here. If tau_j
solves -Delta tau_j=1 on O_j with zero trace, it is nonnegative and bounded
in H_0^1(Q). Its weak limit tau determines a positive reaction
nu=1+Delta tau. The measure is reconstructed by

    mu(E)=int_E (1/tau) dnu   if cap(E intersect {tau=0})=0,
    mu(E)=infinity           otherwise.                     (P6)

The integral is on {tau>0}. Section 4, Propositions 4.5-4.8, treats the
zero set, energy domain, density and uniqueness. Theorem 5.1 uses the
SAME torsion function as a test against solutions with arbitrary data,
and Theorem 5.2 supplies its subsequence. Thus choosing a different
measure for Re and Im would discard precisely the theorem's content.

Apply this to O_j=Q\closure(B_j). To locate mu, take any closed ball
inside Q\closure(A). Eventually it is contained in O_j. The torsion
function tau_j dominates the zero-Dirichlet torsion function of this
ball, by testing the negative part of their difference. The limit tau
is strictly positive in its interior. Testing the torsion equation on
fixed compact smooth functions there gives -Delta tau=1. Thus nu=0
there. Formula (P6), on a countable such ball cover, proves that mu
vanishes throughout Q\closure(A). This also proves that no capacitary
boundary condition is introduced at the artificial sphere.

## 3. Passing the actual finite-frequency fields and the full DtN term

Choose a smooth real cutoff chi which is zero on a neighborhood of
B_R and equals one in a collar of partial Q. Let h_j=chi u_Dj and
h_0=chi u_0. The supports of derivatives of chi lie in a fixed free
region. The known fields solve the constant-coefficient Helmholtz
equation there; interior regularity and their H^1 convergence give
h_j -> h_0 strongly in H^1, and Delta h_j -> Delta h_0 strongly in L^2.
To justify convergence up to and beyond the outer sphere, choose a
fixed intermediate sphere of radius r with R<r<L. Interior regularity
gives smooth convergence of the field differences on that sphere.
Those differences are outgoing, so the fixed-sphere outgoing Poisson
operator propagates their convergence to every larger compact annulus,
including a neighborhood of partial Q. Its spherical multipliers use
the nonvanishing h_l^(1)(kr), not a bounded-domain resonant inverse.

Treat both branches together. Set c_j=1 in the bounded branch and
c_j=1/t_j in the unbounded branch, and put

    x_j=c_j u_Bj,  b_j=c_j h_j,  y_j=x_j-b_j.

Then y_j belongs to H_0^1(O_j). It has a bounded H^1 norm, converges
strongly in L^2 after selection, and satisfies the COERCIVE Laplace
problem

    -Delta y_j=f_j,
    f_j=k^2 y_j+(Delta+k^2)b_j.                              (P7)

The f_j converge strongly in L^2, hence in H^-1. This permits (P4)
at the original real k, without taking a Helmholtz inverse or removing
any eigenfunction. If c=lim c_j (one or zero), the resulting x belongs
to V_mu, and all H_0^1(Q) finite-mu-energy tests satisfy

    int grad x.grad conjugate(psi)-k^2 x conjugate(psi)
        +int x conjugate(psi) dmu=0.                         (P8)

The lift is zero on the support of mu. Equation (P5) and the strongly
convergent lift yield the full gradient-energy limit for x_j.

To recover the boundary form, take arbitrary psi in V_mu and subtract
a fixed collar extension of its trace; the remainder belongs to
V_mu,0. On the collar, x equals c U_A, and its exterior normal derivative
is c partial_r U_A. Since U_A-p is outgoing,

    partial_r x-T_k gamma x=c(partial_r-T_k)p.

Integration on this fixed collar and (P8) give
a_mu(x,psi)=c ell_p(psi) for every psi in V_mu. This reconstructs the
entire complex outgoing DtN term; it has not been replaced by separate
real boundary conditions. For example on spherical harmonics it is
the full multiplier k h_l^(1)'(kL)/h_l^(1)(kL), for every l,m.

In the bounded case x=u=u_0+w. The quasi-continuous representative of
u_0 vanishes on closure(A), including its smooth trace, hence it has
zero mu-energy. The identity (P3) for A gives (S4). In the unbounded
case x=v and gives (S6)'s full equation. Testing (S4) by w costs no
T_0 pairing, since w has zero trace on partial A. Testing (S6) by v
has no exterior term. These tests give (S5) and (S6)'s energy equality.

This is resolvent/form relaxation in L^2 with weak H^1 convergence.
It is not a claim that the original subspaces Mosco-converge in the
strong H^1 topology. A positive mu-energy is exactly the extra gradient
energy that would prevent that stronger recovery.

### 3A. The second real direction cannot simply be forgotten

At every finite j, Re w_j and Im w_j are real-linearly independent.
Otherwise some constant rotation of U_Bj would be real on the open
shell. Its imaginary part is a real analytic Helmholtz solution on
the connected exterior of B_j, so it would vanish there. Along points
x=r d at large r this contradicts
Im(exp(-i theta)U_Bj)=sin(kr-theta)+O(1/r). Orthonormalize the two shell
components in real L^2 to obtain e_j,1,e_j,2. They are still exact
Dirichlet eigenfunctions on Omega_j at k^2, have gradient norm k,
and are real orthonormal. Their subsequential limits e_1,e_2 are strong
L^2 limits and remain orthonormal in H_0^1(A).

We verify that the SAME mu identifies their interior equations, even
though the coefficients used in this orthonormalization may diverge.
First, any sequence b_j in H_0^1(O_j) with gradient norm bounded by C
and weak H^1 limit b belongs in the limit energy domain with
int|grad b|^2+int|b|^2 dmu<=C^2. Indeed for every real f in H^-1(Q),

    |<f,b_j>|=|int grad(R_j f).grad b_j|
                 <=C sqrt(<f,R_j f>).

Pass to the limit using Section 2. The range of R_mu is dense in its
energy domain: an energy-orthogonal vector annihilates every f in
H^-1(Q), hence is zero. The resulting bounded functional on that
range has a Riesz representative b_* in the energy domain. For every
f it satisfies <f,b>=<f,b_*>, so b=b_*. This proves the asserted bound.
Apply it to each e_j,a (and each fixed real linear combination).

For a fixed real eta compactly supported in A, eta e_j,a belongs to
H_0^1(O_j) and, for large j, satisfies there

    -Delta(eta e_j,a)=k^2 eta e_j,a
                    -2 div(e_j,a grad eta)+e_j,a Delta eta.

This right-hand side converges strongly in H^-1 by strong L^2
convergence. Section 2 therefore identifies eta e_a with the relaxed
solution for that limiting load. Expanding and taking eta=1 near
the support of an admissible test proves the relaxed eigen-equation
for tests compactly supported in A. Every psi in H_0^1(A) intersect
L^2(mu) is approximated in this energy norm by cutoff tests supported
inside A: the mu part follows by dominated convergence, and the H^1
part follows from the smooth-domain Hardy inequality
int_A |psi|^2/dist(x,partial A)^2 <= C_A int_A |grad psi|^2
and cutoffs in shrinking boundary layers. Thus both e_a belong to
E_mu^A. This proves (S6a) with no control of their full outer reactions.
For this use of Hardy, flatten a fixed boundary collar, apply the
one-dimensional zero-trace inequality int |g(t)|^2/t^2 <=4 int |g'(t)|^2
(integration by parts and Cauchy-Schwarz) after a collar cutoff, and
bound the remaining interior contribution by Poincare. The collar
Jacobians are bounded above and below. In a shrinking layer both the
Hardy integrand and |grad psi|^2 have integrals tending to zero, which
proves the asserted strong cutoff convergence rather than just a bound.

For any real linear combination e=a_1 e_1+a_2 e_2, its Dirichlet energy
is at most k^2||e||_2^2, since the extra mu-energy is nonnegative.
The two-dimensional Rayleigh principle yields lambda_2(A)<=k^2.
The basic two-real-directions obstruction is historical, not claimed
as new; the same-mu identification prevents losing it in this probe.

## 4. The complete local defect, phase and source formulas

At each j each real component of z_j solves Helmholtz on Omega_j with
zero full trace. For real eta in C_c^infinity(Q), testing the alpha
equation by eta z_j,beta gives

    int eta grad z_j,alpha.grad z_j,beta
      = k^2 int eta z_j,alpha z_j,beta
         -int z_j,beta grad z_j,alpha.grad eta.               (P9)

The products on the right converge: the fields converge strongly in
L^2 and their gradients weakly in L^2. In the limit, eta z_beta belongs
to V_mu,0. For w, its T_0 pairing vanishes because w has zero trace on
partial A; for v there is no load. Thus the limiting variational
equation gives

    k^2 int eta z_alpha z_beta-int z_beta grad z_alpha.grad eta
      =int eta grad z_alpha.grad z_beta+int eta z_alpha z_beta dmu. (P10)

Equations (P9)-(P10) prove distributional convergence in (S7). The
uniform L^1 bound on the gradient products promotes it to local weak
convergence of measures against continuous compact tests. The positive
diagonal measures and polarization give every mixed entry. Total
energies converge as well: all z_j are supported in a fixed interior
ball, so one cutoff equals one on their supports. These formulas imply
(S8) by the distributional definition of L_k z. Finite mu-energy makes
z_alpha z_beta dmu finite by Cauchy-Schwarz. This argument does not
assume that mu itself is finite or sigma-finite on its hard part.

Symmetry of the right side is the precise cross-phase identity

    <(S_z)_1,eta z_2>=<(S_z)_2,eta z_1>.

Equivalently div(z_1 grad z_2-z_2 grad z_1)=0. Directly, the current
converges against smooth vector tests by strong L^2 times weak L^2.
All these distribution products are defined by the displayed H^-1/H^1
pairings, not by multiplying two arbitrary distributions.

For S_v and psi in V_mu,0, the full weak equation gives
<S_v,psi>=int v conjugate(psi) dmu. Cauchy-Schwarz and (S6) give (S10).
The identical calculation for the actual bounded field gives (S11).
For the shell source alone the general test identity is instead

    <S_w,psi>=int w conjugate(psi) dmu-<T_0,psi>.             (P11)

The T_0 term is removed in (S8) only by the proved zero trace of its
particular test eta w_beta. It is not removed for arbitrary tests.

## 5. What the reaction formulation does and does not identify

Let i:V_mu,0->H_0^1(Q) be inclusion. For any homogeneous relaxed field
x define m_x in V_mu,0' by m_x(psi)=int x conjugate(psi) dmu. The complete
distribution S=L_k x is in H^-1(Q) and satisfies

    i* S=m_x.                                                (P12)

This specifies S as an extension of m_x to H_0^1(Q). The difference of
two such extensions lies in

    Ann(V_mu,0)={R in H^-1(Q): <R,psi>=0 for every psi in V_mu,0}. (P13)

The actual extension is always L_k x. Nothing permits setting its
annihilator component to zero. Nor need m_x have a canonical product
distribution on all compact smooth tests. In the special decomposition
mu=q dx+infinity_M, with q bounded and infinity_M enforcing zero
quasi-everywhere on a closed barrier/material set M, one may write

    S=q x+R_x,  R_x=L_k x-q x in Ann(V_mu,0).                 (P14)

This is an explicit boundary/material reaction, not a discarded term.
For arbitrary infinite mu we retain (P12)-(P13) rather than inventing
a finite-potential decomposition. If mu is locally finite, compact
smooth tests are admissible and x is locally mu-integrable by
Cauchy-Schwarz; then (P12) really implies S=mu x in distributions.

For the normalized branch, S_v is compactly supported in closure(A).
If it vanished, the compactly supported field v would be a global
Helmholtz solution, hence analytic and zero by continuation from its
exterior zero set. If S_v were supported on K, the same continuation
argument applies on the connected complement of K; its zero volume
then gives v=0 a.e. Both contradict ||v||_2=1. Thus some fixed smooth
test away from K detects S_v. Since T_Bj/t_j converges weakly in H^-1
to S_v, it detects an original inner source of order t_j along this
subsequence. On the other hand, for every entire Helmholtz solution q,

    <S_v,q>=<v,L_k q>=0,                                    (P15)

with compact cutoffs understood. The source equations do not change
this exact nonradiation. A test detecting a barrier reaction need not
belong to V_mu,0; (S10) then provides no finite bound for it.

## 6. The affine condition and the order lost by normalization

The bounded-branch affine equation (S4) follows from the ACTUAL outgoing
load, not an arbitrary chosen right-hand side. It includes whatever
tests in V_mu cross partial A. Testing only on H_0^1(A) would miss it.

For completeness, recovery tests used in (S13) exist as follows. The
coercive solution operators R_j and R_mu of Section 2 satisfy (P4)-(P5).
Their limiting ranges R_mu(H^-1(Q)) are dense in V_mu,0 in the norm
(int|grad psi|^2+int|psi|^2 dmu)^(1/2). To see density, an energy-orthogonal
vector b obeys <f,b>=0 for every f in H^-1(Q), so b=0. Approximate any
psi in V_mu,0 by R_mu f_m, take the corresponding R_j f_m, and choose
a diagonal sequence. Weak H^1 and strong L^2 convergence and the energy
bound follow from (P4)-(P5). Add a fixed outer-collar lift to treat any
psi in V_mu with its trace preserved. Real data and real lifts give
real recovery for each real component. A finite prescribed collection
can use a common diagonal index, so its fixed linear combinations also
recover jointly; no global choice of recovery operators is assumed.

For ANY bounded psi_j in V_j weakly converging in H^1 to psi, strong
H^-1 convergence of T_j and weak convergence of the cutoff tests give

    <T_j,psi_j> -> <T_0,psi>.

Equation (S12), with w_j=t_j v_j, now proves (S13) without an exchange
of an uncontrolled limit and an amplification factor. The leading
limit is zero, but its first retained scaled value is the original
entire-wall T_0. Variational compactness gives no o(1/t_j) error.
Such an error, if supplied independently for all recovery tests, would
force T_0 to annihilate V_mu; it cannot be postulated as a consequence
of convergence. We have not extracted a bounded remainder from an
unbounded actual sequence or asserted affine solvability from (S6).

## 7. A source candidate that the restriction genuinely rejects

Assume lambda_1(A)<k^2. By the Rayleigh definition and density, choose
a real z_0 in C_c^infinity(A) with
||grad z_0||_2^2<k^2||z_0||_2^2. Choose x_* outside K where z_0(x_*)>0,
changing its sign first if needed. Let b be a real smooth compact bump
in the unit ball with b(0)=1 and Delta b(0)<0. For a fixed C>0 put

    z_e(x)=z_0(x)+C e^2 b((x-x_*)/e).

For small e its support remains inside A and the added bump stays off
K. Its L^2 norm is O(e^(7/2)) and its gradient norm O(e^(5/2)); hence
the strict Rayleigh bound persists. At x_*,

    L_k z_e=L_k z_0+C Delta b(0)+k^2 C e^2.

Choose C so the e-independent part is negative. For small e, z_e>0
and L_k z_e<0 in a neighborhood of x_*. A nonnegative nonzero smooth
eta supported in that neighborhood gives
<L_k z_e,eta z_e><0. Normalize z_e in L^2. Its source remains compact,
nonzero, off-core and nonradiating by (P15), and it has gradient energy
strictly below k^2, but violates (S9). The former mass-mask relation
can be met algebraically by rho=1_A. This is a test of the old abstract
source class, not a construction of matched fields or of a domain
sequence realizing this rejected source.

## 8. Affine barrier models and the retained two-real-mode condition

First a transparent single-mode calculation. Let lambda=lambda_1(A)<=k^2.
Let e be the real positive first Dirichlet
eigenfunction of -Delta on A, normalized in L^2(A), extended by zero.
Its standard variational construction minimizes the Dirichlet energy
on the L^2 unit sphere: weak H_0^1 compactness and strong L^2 compactness
give a minimizer, the Euler equation gives -Delta e=lambda e, absolute
value permits a nonnegative minimizer, and the strong maximum principle
gives positivity. Smooth-boundary elliptic regularity and the Hopf
boundary lemma give partial_n e<0 on the complete boundary. These are
only the ordinary scalar Dirichlet Laplacian, not a Helmholtz maximum
principle or a positivity assertion about its resonant inverse.

Set q=k^2-lambda>=0 and define the capacitary measure

    mu_*=q 1_A dx+infinity_(partial A),
    infinity_(partial A)(E)=0 if cap(E intersect partial A)=0,
                           infinity otherwise.              (P16)

It is in M_0^+(Q). Its energy domain imposes zero trace on partial A
and splits into the interior H_0^1(A) and the exterior space with zero
trace there; outer traces on partial Q remain free. Put v=e. Then

    a_mu*(v,psi)=0  for all psi in V_mu*,
    ||v||_2=1,  ||grad v||_2^2=lambda,
    int |v|^2 dmu_*=q,
    S_v=L_k v=q e dx-(partial_n e)dS_(partial A).             (P17)

The boundary sign follows by two integrations by parts. Both terms
are nonnegative and the surface term is nonzero. The surface reaction
R_v=-(partial_n e)dS lies in Ann(V_mu*,0). The expression mu_*v, if
treated only by integration against energy tests, misses exactly that
term. Formula (P15) still makes every entire Helmholtz moment zero.
Since partial A is not contained in the planar focal disk, a smooth
off-K test detects S_v. For q=0 its mu-energy vanishes, yet the
source is entirely a nonzero barrier reaction.

Now retain the ORIGINAL load. The actual u_0 is zero on A and has zero
trace on partial A, so u_0 is in V_mu*. Its original source T_0 also
annihilates V_mu*,0 and Green's formula gives

    a_mu*(u_0,psi)=ell_p(psi).

Therefore every u_0+c e, c in C, solves this same complete outgoing
relaxed equation and equals U_A on the whole actual exterior. Both
Dirichlet and Neumann exterior data match exactly. The full source is
T_0+c S_v. This meets affine solvability and the weighted-source
restrictions, but its first-eigenfunction kernel alone does NOT meet
(S6a). We now repair that deficiency instead of using this model to
bypass the actual two-mode condition. Both models have trapped kernels,
so neither is the unique scattering solution of an original legal CB
obstacle.

If desired, the source has an elementary ball check: for A=B_a(c) with
a>=pi/k, e(x)=(2 pi a)^(-1/2) sin(pi|x-c|/a)/|x-c| inside A,
lambda=(pi/a)^2, and -partial_n e=(2 pi a)^(-1/2) pi/a^2. This merely
checks the sign and normalization of (P17); it is not a new sphere
uniqueness result or an equal-data construction.

Now assume lambda_2(A)<=k^2, precisely the spectral range not already
excluded by Section 3A. Choose a real Dirichlet eigenfunction f at
lambda=lambda_2(A) orthogonal to the positive first eigenfunction.
It changes sign. Let Z={x in A:f(x)=0}, let M=partial A union Z (closed
relative to Q), and put

    mu_**=(k^2-lambda)1_A dx+infinity_M,
    e_+=f_+/||f_+||_2,  e_-=(-f)_+/||(-f)_+||_2.             (P18)

The ordinary real Dirichlet eigenbasis and the variational second
eigenvalue are used with full multiplicity. The positive and negative
parts are nonzero, orthonormal, in H_0^1(A), and zero quasi-everywhere
on M. The energy space splits over {f>0}, {f<0}, and the exterior of A.
Restriction to either sign set is legitimate by the zero-extension
characterization of H_0^1 for open sets. On each sign set f solves
-Delta f=lambda f. It follows for EVERY test in V_mu** that

    a_mu**(e_+,psi)=a_mu**(e_-,psi)=0.                       (P19)

Thus its interior AND outgoing trapped spaces have dimension at least
two, with no assumed multiplicity of lambda_2 on the original A.
The added nodal barrier creates the separated modes; it is part of the
specified relaxed medium, not an inferred actual material wall.

For clarity the complete sources of both modes are nonnegative, without
requiring a smooth nodal set. If b is either nonnegative e_+ or e_-,
test its eigen-equation on its sign set by min(b/epsilon,eta), where
eta is any nonnegative compact smooth test on Q. This minimum has the
required zero trace. It gives

    int_{b>epsilon eta} grad b.grad eta
      +(1/epsilon)int_{b<=epsilon eta}|grad b|^2
          =lambda int b min(b/epsilon,eta)<=lambda int b eta.

The first term converges to int grad b.grad eta; the gradient of b
vanishes a.e. where b=0. Dropping the nonnegative second term yields
<Delta b+lambda b,eta>>=0. Hence

    R_b=Delta b+lambda b >=0,
    S_b=L_k b=(k^2-lambda)b dx+R_b >=0.                      (P20)

These are positive Radon measures in H^-1, compactly supported. R_b
annihilates V_mu**,0 by (P19), is supported on M, and is nonzero:
otherwise b would be a compact global Helmholtz solution at sqrt(lambda).
Each S_b has zero entire k-Helmholtz moments and is detected away from
K by the argument in Section 5. Their mu-energies are
int |b|^2 dmu_**=k^2-lambda.

Finally u_0 belongs to V_mu** and satisfies a_mu**(u_0,psi)=ell_p(psi),
since all tests have zero trace on partial A. Consequently

    u_0+c_+ e_++c_- e_-                                     (P21)

has the exact original load and full exterior Cauchy data for every
c_+,c_- in C. Taking v=(e_++i e_-)/sqrt(2) gives a unit-L^2 trapped
field with independent real and imaginary parts and the limiting
energy/source identities (S6), (S8)-(S11), as well as (S6a). No domain
sequence, gradient-defect convergence (S7), or rate identity (S13) is
asserted for this diagnostic medium. Its current is zero because the two
components have disjoint supports. No uniform positive lower bound
for the normalized actual current has been proved; strict current at
each finite j alone supplies no such bound. If such an additional
bound were obtained, it would be a genuinely additional original-pair
input and this particular relaxed test would need re-examination.

There is also a limited geometric check on the barrier issue. A smooth
annular material between two nested ball-like surfaces, with one thin
open channel joining its cavity to its outside, has connected material,
connected boundary and connected exterior after rounding the edges.
Let the channel width and the outer/inner rounding offsets tend to
zero, while the annulus thickness stays positive. These legal CB
materials can be chosen inside the limiting annulus and to fill every
compact subset of its interior away from one smooth arc. Any bounded
H^1 sequence zero on these materials has a limit zero a.e. on the whole
annulus, and hence zero trace on both limiting surfaces. Conversely
every function zero on that annulus is an admissible constant recovery
sequence. Thus the real spaces Mosco-converge to the separated cavity
and exterior space. This verifies that CB connectedness by itself does
not prevent a hard isolated-fluid component in relaxation. It does NOT
prove that mu_* in (P16), or any chosen potential, is realized by an
actual matched sequence; no far-field equality is claimed in this
geometric illustration.

## 9. Exact conclusion of the probe

The scalar relaxation theorem gives a strictly more specific candidate
class than arbitrary compact H^-1 sources: one domain, one real
nonnegative measure, an exact two-component energy defect, and the
weighted-source identities. It supplies no fixed unweighted off-core
source estimate, because reactions at zeros of the field are invisible
to those weighted tests. The explicit affine barrier model survives
the full load and Cauchy constraints at the relaxed level. At the
actual-sequence level the remaining first gap is to restrict these
barriers or control the order-1/t_j recovery residual using the exact
matched geometry and original load. No such estimate is proved here.
