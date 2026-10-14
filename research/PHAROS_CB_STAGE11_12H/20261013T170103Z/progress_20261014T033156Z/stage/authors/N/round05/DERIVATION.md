# The actual phase loads, their full source map, and the retained scattered field

Stage11 N05. Execution backend PHAROS. AUTHOR_UNVERIFIED.
No fact_submit is authorized or performed. This is one coherent derivation
with internal lemmas, not a collection of accepted facts. General N, X, CB
and SC remain OPEN.

Recovery continuation, 2026-10-14: the complete interrupted version,
including its final outer-trace correction and Section 9.1, is preserved
as DERIVATION_INTERRUPTED_20261013.md. Sections 11--16 below continue the
SAME source question. They use the canonical separator's additional
phase-fiber cancellation, derive its full two-wall Poisson/coarea return,
and evaluate that return on the original p. The final open arrow is in
Section 16. No new compatible test load replaces the canonical source.

The historical N37 source14 and exposed Main15/N04 suggestions are not
predecessors. The portions needed here are reconstructed below. The N04
frozen source file, including its later compact-factor paragraph, is not
modified. This draft is not a new full-candidate review request.

## 1. Original fields, all domains, and the proposed integrated conclusion

Fix k>0 and d in S^2 before choosing the original strictly nested CB pair
closure(D_-) compactly contained in D_+. Both materials are path connected,
their complete compact one-sided embedded smooth boundaries Gamma_-,Gamma_+
are connected, and each full exterior G_j is connected. Put

    p(x)=exp(ik d.x), L=Delta+k^2, Omega=D_+\closure(D_-).

Let U_j=p+s_j be the actual sound-soft fields, s_j outgoing, and assume
their complete complex far fields agree. Normalize each outgoing field by

    v(R theta)=exp(ikR) A_v(theta)/(4pi R)+O(R^-2).

Set U=U_- and e=U|Omega. Fact ccec61f8b1a236b2 supplies e smooth up to the
complete walls, Le=0, and e=0 on BOTH walls. Put

    q=partial_nu- e, r=partial_nu+ e,
    E={v in H^1_0(Omega;C): Lv=0}, alpha_k=k/(8pi^2).

Each nu_j is material-outward. The shell-outward normal is -nu_- on the
inner wall and nu_+ on the outer wall. Every component, multiplicity, and
conormal critical point is retained. The shell is in fact connected:
join any shell point to infinity by a path in the open connected G_-.
Before its first exit from D_+ that path lies in Omega and reaches the
inner collar of Gamma_+. That whole collar is connected, since Gamma_+
is connected and has positive distance from D_-. Thus every shell point
joins the same collar. None of the arguments below discards a component.

All Hilbert and dual pairings in this round are LINEAR FIRST. Write

    (v,h)_Omega=integral_Omega v conjugate(h),
    <rho,h>_j=integral_Gamma_j rho conjugate(h),
    Q(v,h)=integral_Omega grad v.grad conjugate(h)-k^2 v conjugate(h).

The full load space F is the space of continuous conjugate-linear
functionals on H^1(Omega), with linear scalar operations on the functionals.
The notation F(h) displays this convention. Its fixed global extension is

    F_tilde(phi)=F(phi|Omega), phi in H^1(R^3).                 (1.1)

It is a compactly supported H^-1(R^3) functional. It includes volume
loads and boundary distributions; it is NOT the smaller information
obtained by restricting a load to H^1_0(Omega). On a smooth shell there
is a bounded extension Ext:H^1(Omega)->H^1(R^3). Restriction and Ext give

    ||F_tilde||_H^-1(R3) <= ||F||_F
              <= ||Ext|| ||F_tilde||_H^-1(R3).                (1.2)

An extension is constructed by flattening a finite wall cover, reflecting
across each flat boundary, inserting a partition of unity, and applying
a compact ambient cutoff. The change of variables and its inverse have
bounded first derivatives on this finite cover, so reflection preserves
the H^1 bound. This also makes clear that (1.1) fixes the extension before
any conormal equation is written.

The boundary spaces are X_j=H^(-1/2)(Gamma_j), Y_j=H^(1/2)(Gamma_j).
Let S_j^+ and S_j^- be the single layers with kernels
Phi^+(x)=exp(ik|x|)/(4pi|x|) and Phi^-(x)=exp(-ik|x|)/(4pi|x|).
Their boundary traces are Lambda_j^+ and Lambda_j^-; the latter is the
dual adjoint of the former. The layer sign is separate from the wall
label. Both fundamental solutions satisfy L Phi^sign=-delta.

Let K:Y_->H^1(Omega) be the complete OUTGOING inner-exterior Dirichlet
solution restricted to Omega, and P=trace_+ K. Let G_j:Y_j->L^2(S^2)
be the FF4 outgoing far-field map. Define

    J=Lambda_(+,i), with kernel exp(-|x-y|)/(4pi|x-y|),
    (z,t)_J=<z,Jt>_+, X=X_+,
    T=G_+ J, A=J^-1 Lambda_+^-,
    B=J^-1(Lambda_+^- -P Lambda_-^- P^dagger),
    M=I-i alpha_k T*T A.                                    (1.3)

J is the only inverted layer operator. Stars use the J and angular L^2
Hilbert norms; daggers use the displayed dual pairings. Fact
2abf707933a28273 supplies these complete maps, T*=G_+^dagger,
G_-=G_+P, B=I+compact, and unitary scattering operators
mathcal S_j=I+i alpha_k mathcal F_j, with

    mathcal F_+=-T A T*, Delta=mathcal F_--mathcal F_+=T B T*.

These accepted statements and their analytic addendum apply at every
real k, without an interior layer inverse.

For F in the FULL load space define

    <K^dagger F,h>_-=F(Kh),
    W_F=Phi^+*F_tilde,
    D F=J^-1[P Lambda_-^+ K^dagger F-trace_+ W_F].             (1.4)

The single connected conclusion being tested is as follows.

* D and K^dagger are bounded on F. For every zero-wall w satisfying
  Lw=-aF on interior tests, where a is a real number, the full conormals
  defined from that same F satisfy

      q_w=P^dagger r_w+aK^dagger F,
      w_tilde=aW_F+S_+^+r_w-S_-^+q_w,
      B*r_w=aD F.                                          (1.5)

* Its dual field is

      Z_z=K Lambda_-^-P^dagger z-S_+^-z|Omega,
      (DF,z)_J=F(Z_z), Z_(T*g)=-U_-[g]|Omega.               (1.6)

  The second identity holds for every angular distribution g using
  smooth angular kernels, including delta_d; delta_d is never an L^2
  vector. The complete finite kernels have the exact relation

      ker B*={r_v:v in E}, M ker B=ker B*,
      {Z_z:z in ker B}=E,
      DF in range(B*)  iff  F(v)=0 for every v in E.          (1.7)

  The last equivalence concerns the full actual load. It does not
  project or modify it.

* The canonical N37 phase separator can be reconstructed as a fixed
  F_sep in F with

      F_sep(p)=delta_A^2>0, F_sep(E)=0,
      (TDF_sep)(d)=0, F_sep(s_-[p])=-delta_A^2.              (1.8)

  Thus the source adjoint evaluates the distorted total field, not the
  free plane. All high odd phase-load correlations have this same
  scattered cancellation. For their actual sources F_m and a_m=m^2-1,

      |m| ||F_tilde_m||_H^-1(R3) -> sqrt(E2)>0,
      a_m K^dagger F_m=q_m-P^dagger r_m,
      a_m D F_m=B*r_m.                                    (1.9)

  In particular both boundary images are O(m^-2), even though their
  angular Gram is uniformly positive. The full-space rate in (1.9),
  not just its interior analogue, will be proved.

* The two smooth radial profiles in BOTH phase channels have complete
  correlated positive concentration at the nodal and wall measure.
  Their signed volume forcings nonetheless satisfy, at every epsilon,

      K^dagger F_bulk=K^dagger F_layer=0,
      D F_bulk=D F_layer=0,                               (1.10)

  while F_tilde_bulk -> mu_sigma and F_tilde_layer -> -mu_sigma
  in H^-1(R^3), where mu_+=q delta_- -r delta_+ and
  mu_-=conjugate(mu_+), both nonzero. They are not zero full sources.

* A distinct outgoing forced-field test of the same F_sep has far
  field A_F and gives the complete radiation identity

      F(U_-[p])=A_F(d)-i alpha_k (A_F,F_far).               (1.11)

  Its comparison with the free volume far field retains the inner-wall
  return and the entire angular cross term. Below this will be evaluated,
  rather than asserted to have an opposite sign.

The proof below pays these arrows but obtains no contradiction from
(1.8)--(1.11). In particular it does not claim a general N exclusion.

## 2. Bounded full-space potentials and the complete conormal equation

First justify (1.4) on the printed domain. K is bounded by accepted
2abf's complete exterior estimates, so K^dagger:F->X_- is bounded.
For any fixed bounded region containing closure(Omega), choose a compact
radial cutoff chi equal to one on every difference x-y with x in that
region and y in closure(Omega). The truncated kernel H=chi Phi^+ is
integrable and

    L H=-delta+b,

where b is smooth, compactly supported, and zero near the origin.
For large Fourier frequency xi,

    H_hat(xi)=(-1+b_hat(xi))/(k^2-|xi|^2)=O((1+|xi|^2)^-1).

On a bounded frequency ball H_hat is bounded because H is integrable;
there is no division at the characteristic sphere in this argument.
Thus convolution with H maps H^-1(R^3) boundedly into H^1(R^3).
It agrees locally with W_F, proving the required H^1 bounds and both
H^(1/2) traces. Outside the compact source it is outgoing and smooth;
its far-field kernel is the distributional pairing against
exp(-ik theta.y), with all angular derivatives continuous on F.
Together with (1.2) this proves boundedness of D:F->X.

Let w in H^1_0(Omega) satisfy

    Q(w,h)=a F(h), h in H^1_0(Omega).                     (2.1)

Define its COMPLETE shell-outward conormal N_w by

    N_w(trace h)=Q(w,h)-aF(h), h in H^1(Omega).            (2.2)

It is independent of the lift by (2.1), and the trace right inverse from
accepted 2abf, analytic addendum B, proves N_w in H^-1/2 of the full
boundary. Write its two restrictions as r_w on Gamma_+ and -q_w on
Gamma_-. The conormal depends on the specified full F, exactly as it
must: adding a wall functional to an interior representative would
change (2.2).

Because Kh is homogeneous and w has zero trace, Q(w,Kh)=0. This follows
first for compact smooth approximations to w and then by H^1 continuity.
Equation (2.2) gives

    <r_w,Ph>_+ -<q_w,h>_-=-aF(Kh),

which is the first equation in (1.5). Zero extension and (2.2) give,
against every ambient H^1 test,

    L w_tilde=-a F_tilde+q_w delta_- -r_w delta_+.        (2.3)

The layer combination aW_F+S_+^+r_w-S_-^+q_w has precisely that source.
Its difference from w_tilde is an entire outgoing homogeneous field.
Accepted entire outgoing uniqueness makes that difference zero on the
WHOLE space. No interior Dirichlet uniqueness has been invoked.

Exterior uniqueness for the inner layer gives
trace_+ S_-^+q_w=P Lambda_-^+q_w. Taking the outer trace of the
full representation gives

    Lambda_+^+r_w-P Lambda_-^+q_w=-a trace_+W_F.

Dual adjunction in the J norm gives
B*=J^-1(Lambda_+^+ -P Lambda_-^+P^dagger). Substitution proves the
third equation of (1.5), including a and both wall sources.

This argument is directly valid for the full load space. In particular
it does not rely on an L^2 normal-trace theorem for a singular phase
density, or on a density approximation that loses its boundary action.

## 3. Incoming conormals and the distorted adjoint, including resonance

Write N_j^+ and N_j^- for outgoing and incoming exterior DtN maps,
always with the material-outward nu_j. Complex conjugation supplies
the incoming solution and its bounds from the accepted outgoing ones.
Green's identity between an incoming solution and the conjugate of an
outgoing solution gives

    (N_j^+)^dagger=N_j^- .                              (3.1)

The large-sphere term is a bilinear Wronskian of two incoming radial
expansions: their leading derivatives cancel, and the remainder tends
to zero. This proves (3.1) for smooth traces; the accepted H^1 and DtN
bounds extend it to Y_j.

For a smooth angular density g set

    Hg(x)=integral_S2 exp(ik theta.x)g(theta)dS_theta.

The outgoing exterior representation in accepted 2abf gives

    G_j h(theta)=integral_Gamma_j [
      h partial_nu exp(-ik theta.y)
          -(N_j^+h)exp(-ik theta.y)]dS_y.

Taking its dual against g and using (3.1) identifies the DENSITY

    eta_j[g]=G_j^dagger g=(partial_nu_j-N_j^-)Hg.         (3.2)

This is stronger than the boundary equation Lambda_j^-eta=H_jg.
To prove the needed full identity, glue Hg inside D_j to the incoming
exterior solution with trace H_jg. The traces match; its exterior-minus-
interior normal derivative is -eta_j[g]. The glued field is locally H^1,
has distributional source -eta_j[g]delta_Gamma_j, and is incoming.
Subtract S_j^-eta_j[g]. The difference is entire incoming homogeneous;
its conjugate is entire outgoing and hence zero. Therefore

    S_j^-G_j^dagger g=Hg throughout D_j.                 (3.3)

This retains every resonant interior mode: the density was obtained
from its complete conormal, and (3.3) was proved in the whole space.
No trace equation at real frequency was inverted. Spatial and angular
kernel smoothness extends (3.2)--(3.3) to every angular distribution.

The separated-wall identity
P Lambda_-^+rho=trace_+ S_-^+rho has dual adjoint

    Lambda_-^-P^dagger z=trace_- S_+^-z.                 (3.4)

Now adjoint each factor in (1.4). The volume-potential term obeys
<trace_+ W_F,z>=F(S_+^-z) in trace-first notation. Consequently

    (DF,z)_J=F(K Lambda_-^-P^dagger z-S_+^-z)=F(Z_z).     (3.5)

All terms are in H^1(Omega), so this pairing is legitimate for every
F in F. For z=T*g, accepted P^dagger G_+^dagger=G_-^dagger and
(3.3) imply

    Z_(T*g)=K(Hg|Gamma_-)-Hg=-s_-[g]-Hg=-U_-[g]          (3.6)

on the entire shell. Notice that K is OUTGOING while the layers in
(3.5) are INCOMING. Interchanging either one would change the field.
Equations (3.5)--(3.6) give

    (TDF,g)_S2=-F(U_-[g]),                              (3.7)

and in particular (TDF)(d)=-F(e) under the original match.

For later comparison the outgoing source is different from eta.
Exterior Green energy and FF4 give

    Im<N_j^+h,h>=k||G_jh||_2^2/(16pi^2).

Polarizing this Hermitian identity and using (3.1) yields
N_j^+-N_j^-=i alpha_k G_j^dagger G_j. Since
G_j(Hg|Gamma_j)=-mathcal F_jg, the complete outgoing conormal is

    q_j[g]=G_j^dagger (g+i alpha_k mathcal F_jg).         (3.8)

For the matching original plane, writing z_d=T*delta_d and its actual
far field F_far, this says r=z_d+i alpha_k T*F_far=M z_d.
It also proves the original entire-material source identity
S_+^+r=p in D_+ by gluing the zero extension of U_+ and subtracting
the prescribed incident plane. This identity has not been replaced
by its trace on Gamma_+.

## 4. Exactly what the complete finite kernel adds to a load

First, for any v in E, smooth boundary regularity from accepted 2abf
and the complete spectral setup in a47 gives smooth full conormals.
The a=0 case of Section 2 proves

    q_v=P^dagger r_v,
    v_tilde=S_+^+r_v-S_-^+q_v,
    B*r_v=0.                                             (4.1)

If r_v=0 then q_v=0 and the whole-space representation gives v=0.
This proves injectivity without dropping any shell component.

We reproduce the needed correction argument instead of importing N04.
Let U0=i alpha_k T*, V0=T A. Then I-U0V0=M and
I-V0U0=mathcal S_+, which is unitary by fact 2abf.
Direct multiplication gives

    M^-1=I+U0(mathcal S_+)^-1 V0.

Put B_c=M*B and C=mathcal S_+*Delta=T B_c T*. The operator
mathcal S_+*mathcal S_- is unitary, so

    C-C*=i alpha_k C*C=i alpha_k C C*.

T is injective and range(T*) is dense. Thus the two zero sandwiches
imply, on X itself,

    B_c-B_c*=i alpha_k B_c*T*T B_c
             =i alpha_k B_c T*T B_c*.

The first equality sends ker B_c into ker B_c*, and the second gives
the reverse inclusion. M and M* are invertible, hence

    M ker B=ker B*.                                      (4.2)

For z in ker B, (3.4) gives trace_- Z_z=0 and the definition of B gives
trace_+ Z_z=-J Bz=0. Thus Z_z lies in E. Its complete outer conormal
can be computed without continuing a boundary trace through a resonance.
The exterior side of S_+^-z is the incoming solution with trace
Lambda_+^-z; its interior normal trace is N_+^-Lambda_+^-z+z by the
single-layer derivative jump. The outgoing K term has outer trace
P Lambda_-^-P^dagger z=Lambda_+^-z, so

    r_(Z_z)=(N_+^+-N_+^-)Lambda_+^-z-z
            =i alpha_k T*T A z-z=-M z.                 (4.3)

This uses the full layer, its jump, and exterior uniqueness only.
For a given v in E, (4.1)--(4.2) put
z=-M^-1 r_v in ker B. Equations (4.1),(4.3) and the injectivity already
proved show Z_z=v. Conversely (4.2),(4.3) put every member of ker B*
in the conormal image of E. This proves the kernel claims in (1.7),
and shows explicitly that Z:ker B->E is a bijection.

Since B*=I+compact, its range is closed. Here is the limited proof:
on (ker B*)^perp, failure of a lower bound would give unit vectors
x_n with B*x_n->0. Compactness of (B*-I)x_n supplies a convergent
subsequence of x_n, whose unit limit is in ker B* and its orthogonal
complement, a contradiction. The same compactness argument makes its
kernel finite dimensional. The elementary adjoint range identity now
gives range(B*)=(ker B)^perp. By (3.5) and the bijection Z this yields

    DF in range(B*)  iff  F(E)=0.                       (4.4)

Therefore the N04 finite-kernel condition imposes EXACTLY full E
annihilation on the transferred load. For the phase loads and separator
below that condition has already been paid. No conormal or actual
source was replaced by an orthogonal projection in this argument.

Every F annihilating E also has a zero-wall solution of Lw=-F:
in the full real Dirichlet eigenbasis {eta_j,lambda_j}, set

    w=sum_(lambda_j != k^2) F(eta_j)/(lambda_j-k^2) eta_j.

The energy-dual square sum is sum |F(eta_j)|^2/lambda_j<infinity,
and sup_(lambda_j != k^2)lambda_j^2/(lambda_j-k^2)^2 is finite.
Thus the series converges in H^1_0; every resonant coefficient was
already zero, and both spectral sides remain. Its conormal (2.2)
uses the unaltered full F. This is a solution on its exact compatible
domain, not an arbitrary-input physical matching inverse.

## 5. Reconstructing the actual nonlinear phase loads, including every source

Put rho=|U| on Omega, zero outside, and on {U!=0} put

    beta=Im(dU/U), J_U=Im(conjugate(U)grad U)=rho^2 beta,
    w_phase=rho|beta|^2, dA_x=w_phase dx,
    A0=integral w_phase, M0=integral rho, M2=integral rho^2,
    E2=integral rho^2|beta|^2, Rmax=max rho.

All phase expressions are periodic in theta=arg U and therefore require
no global real argument. Define them as zero at zero-weight points.
By the expressly independent component-period clause of accepted
e1a550f65eb9c368, E2>0. In particular w_phase is positive on a nonempty
interior ball. Let R_nod be the regular interior nodal-sheet locus and
a_R its complex normal derivative with either chosen local orientation.
Accepted a47c11bc04d476f2, statement 5, gives the COMPLETE positive measure

    nu=L rho
      =w_phase dx+2|a_R|H^2|R_nod
                   +|q|dS_Gamma_-+|r|dS_Gamma_+,
    nu(R^3)=k^2 M0, A0+B_amp=k^2 M0,                    (5.1)

where B_amp=2 integral_Rnod |a_R|+||q||_1+||r||_1.
It also supplies local H^2-nullity of exceptional interior zeros and
zero nu mass at all exceptional interior and wall-critical sets.
The local divisor hypotheses elsewhere in e1a are not imported.

Here are the additional angular transitions, proved inside this draft.
For smooth periodic h, the map z->|z|h(arg z), zero at z=0, is globally
Lipschitz with derivative bounded by C(||h||_infty+||h'||_infty).
Integrating along a straight segment, splitting it at zero if necessary,
proves the Lipschitz bound. Target mollification gives its Sobolev chain
rule. Therefore V_h=rho h(theta), zero-extended, is Lipschitz and in
H^1_0(Omega). At a physical wall U=n A(y,n), where n is inward distance
and A is smooth; thus its boundary value is indeed zero.

Off the zeros, LU=0 gives

    Delta rho+k^2 rho=rho|beta|^2,
    2 grad rho.beta+rho div beta=0.

Consequently L V_h=(h+h'')(theta)w_phase away from zeros. At a regular
nodal sheet U=t A(y,t), the two one-sided derivatives of V_h differ by
|a_R|[h(theta_R)+h(theta_R+pi)]. At the two physical walls the inward
derivatives are |q|h(arg q) and |r|h(arg r+pi). The complete formula is

    L V_tilde_h=(h+h'')(theta)w_phase dx
      +|a_R|[h(theta_R)+h(theta_R+pi)]H^2|R_nod
      +|q|h(arg q)dS_Gamma_-
      +|r|h(arg r+pi)dS_Gamma_+.                       (5.2)

To exclude an unaccounted critical distribution, subtract the displayed
finite measure from L V_tilde_h. The residual is supported on exceptional
interior zeros and wall-critical points. Cover a compact interior
exceptional portion by finitely many small balls with arbitrarily small
sum of squared radii, using its H^2-nullity. The resulting cutoff eta
has arbitrarily small integral |grad eta| and support volume. Since
|grad V_h|<=C_h|grad U| is bounded, its distributional pairing on eta phi
tends to zero; the proposed measure term tends to zero because it has
zero mass on the exceptional set. Compact exhaustion treats the entire
interior. At a wall-critical point grad U=0. On a sufficiently small
neighborhood of the compact critical wall set its supremum is at most
delta. A finite smooth wall cover by O(t^-2) balls of radius O(t) yields
cutoffs with bounded integral |grad eta| and support volume O(t).
The residual is then bounded by C_h delta after t tends to zero.
Let delta tend to zero. The measure mass on the critical set is zero
by (5.1). This proves (5.2), including all such points; it makes no
removability claim about the singular one-form beta itself.

The full-space load domain is important. Since rho is compact H^1,
nu is H^-1. For smooth compact phi let
phi_eta=(|phi|^2+eta^2)^(1/2)-eta. It is smooth, compactly supported,
has H^1 norm at most ||phi||_H1, and increases to |phi|. Positivity gives

    integral |phi| dnu<=||nu||_H^-1 ||phi||_H1.          (5.3)

Convergence in H^1 hence implies convergence in L^1(w_phase dx).
A subsequence converging Lebesgue almost everywhere identifies that
limit with the ordinary volume representative, since w_phase dx is
absolutely continuous. Apply the bounded shell extension to obtain

    integral_Omega |h|w_phase dx<=C||h||_H1(Omega).       (5.4)

This pays the full H^1 functional, not just its interior restriction.
For any bounded measurable psi, the load F_psi(h)=integral psi w_phase
conjugate(h) belongs to F and has its FIXED volume extension in (1.1).

For every odd integer m with |m|>=3 define

    g_m=exp(im theta), V_m=rho g_m, F_m(h)=integral w_phase g_m bar(h),
    a_m=m^2-1,
    q_m=|q|exp(im arg q), r_m=|r|exp(im arg r),
    mu_m=q_m delta_- -r_m delta_+.

The density formulas are assigned zero at q=0 or r=0; no division there
is used. Odd parity cancels the regular-sheet term of (5.2), and the
outer phase shift by pi gives exactly

    L V_tilde_m=-a_m F_tilde_m+mu_m.                    (5.5)

This proves that q_m,r_m are the conormals defined with the same full
F_m, even when the transformed densities are not smooth at a source zero.
Testing the interior equation against every v in E gives

    F_m(v)=0.                                          (5.6)

No spectral mode is selected: Q(V_m,v)=0 for the entire kernel. Testing
(5.5) against the prescribed p gives the complete original-source moment

    b_m:=F_m(p)
       =[<q_m,p|Gamma_->-<r_m,p|Gamma_+>]/a_m.          (5.7)

In particular |b_m|<=(||q||_1+||r||_1)/a_m. The original conormals are
still those of the actual plane response:

    U=p-S_-^+q in G_-,
    r=ik(d.nu_+)p-partial_nu+ S_-^+q on Gamma_+.        (5.8)

The incident term inside r is not suppressed.

## 6. Full angular correlations and the canonical separator

Let A be the phase pushforward of w_phase dx to S^1. Let M_phase be the
pushforward of rho dx, and W_phase the positive phase measure formed
from both interior-sheet terms and both wall terms in (5.2).
For j in Z put A_j=integral exp(ij theta)dA, and define M_j,W_j alike.
Testing (5.2) by one near the entire shell gives

    (1-j^2) A_j=k^2 M_j-W_j.                           (6.1)

The j=+1,-1 equations are compatibility conditions, not denominators
to invert. The j=0 equation is (5.1). For |j|>=2,
|A_j|<=(k^2 M0+B_amp)/(j^2-1), while |A_1|,|A_-1|<=A0.
The Fourier series

    a(theta)=(2pi)^-1 sum_j A_j exp(-ij theta)

converges absolutely and uniformly. Its moments equal those of A;
trigonometric approximation identifies A=a(theta)dtheta. Since
sum_(j>=2)1/(j^2-1)=3/4, this gives

    2pi a(theta)<=(3/2)A0+3k^2 M0.                     (6.2)

For the positive lower bound, use div J_U=0 with the complete zero-wall
test chi(rho^2/epsilon^2)h(theta), where chi is zero on [0,1] and one
on [4,infinity). The cutoff error is bounded by
C integral_{epsilon<=rho<=2epsilon}|grad U|^2 and tends to zero.
Indeed |J_U|<=rho|grad U| and |grad rho^2|<=2rho|grad U| pay that
bound, including all zeros. The other term is dominated by |grad U|^2.
It follows that every nonzero Fourier moment of
phase_*(rho^2|beta|^2 dx) vanishes. Therefore

    phase_*(rho^2|beta|^2 dx)=E2 dtheta/(2pi),
    E2=k^2 M2-||grad rho||_2^2,
    2pi a(theta)>=E2/Rmax>0.                           (6.3)

The last bound first holds almost everywhere and then everywhere by
continuity. Set Lambda_lo=E2/Rmax and
Lambda_hi=(3/2)A0+3k^2 M0.

Use the weighted Hilbert space L^2(A_x), with linear-first inner product
(v,h)_A=integral v bar(h) w_phase. Phase pullback is an isometry from
L^2(S^1,A); its range T_phase is closed. On I={odd m:|m|>=3}, the
synthesis S c=sum_m c_m g_m has Gram matrix

    H_mn=(g_n,g_m)_A=A_(n-m),
    Lambda_lo I<=H<=Lambda_hi I.                       (6.4)

All cross entries occur, including the zero moment and every even
nonzero difference in (6.1). The uniform lower bound makes its range
H_phase closed and gives a bounded inverse H^-1 on ell^2(I).
By (5.6), H_phase is orthogonal to the entire E.

The physical gap cannot be assumed; here is its required reconstruction.
No conormal of U is identically zero on an open physical-wall patch:
zero Cauchy data, local zero extension and constant-coefficient
continuation would make U vanish on the connected G_-, contradicting
its prescribed behavior at infinity. Nor can a nonzero conormal have
constant complex phase on an open patch. The same argument applied to
Im(exp(-i beta0)U) would contradict sin(kd.x-beta0)+O(1/|x|).
These statements also follow at their exact scopes from fact ccec.
Hence there is a nonzero patch and a tangential coordinate y1 with
partial_y1 arg a nonzero, where a is the inward conormal q or -r.
Write U=n A(y,n) with A(y,0)=a. On a smaller collar,
(theta,y2,n) are smooth coordinates and w_phase>0 for n>0.

If a smooth Helmholtz function V equals a measurable phase pullback
F(theta) in L^2(A_x), weighted equality gives volume almost-everywhere
equality in this coordinate box. Average V over a fixed compact
(y2,n) rectangle to obtain a smooth representative f(theta) of F on
a smaller phase interval. Fubini and continuity then give
V=f(theta) everywhere in the smaller interior box and at n=0.
This legitimizes the following differentiations of a merely measurable
phase pullback.

For v in E intersect T_phase its zero trace makes f=0 on that interval.
Thus v vanishes on an interior open set and, by analyticity, throughout
the shell. The weighted embedding of E is injective by the same
continuation argument using a positive-weight interior ball. E is finite
dimensional by the complete accepted Dirichlet spectral setup.
Therefore E intersect T_phase={0} and E+T_phase is closed: it is the
orthogonal sum of T_phase and the finite-dimensional space
(I-P_T)E.

Suppose p=v+F(theta) with v in E. Apply the local representative argument
to V=p-v. At the wall its trace is p, so |f|=1 throughout the phase
interval and |V|=1 on an interior open box. Analyticity of |V|^2-1
makes |V|=1 everywhere in Omega. Locally V=exp(i eta), and LV=0 gives
Delta eta=0 and |grad eta|^2=k^2. Differentiating the latter gives
0=Delta|grad eta|^2=2|Hess eta|^2, so

    V=c exp(i xi.x), |c|=1, xi real, |xi|=k.

Connectedness identifies the same c,xi globally. Its trace equals p on
the COMPLETE compact connected outer wall. If xi!=kd, that wall would
lie in a single plane, since (xi-kd).x+arg c takes values in 2pi Z.
A nonempty compact embedded closed two-surface cannot lie in a plane:
its inclusion there is locally open while its image is closed and
compact. Thus xi=kd,c=1, and v=0.

It remains to exclude p=F(theta). Differentiating its local smooth
representative gives d.x wedge dtheta=0, or J_U cross d=0, on an open
actual-fluid patch. This analytic identity in U alone continues to G_-.
Write x=t d+y with y perpendicular to d. For |y| sufficiently large,
W=U/p is uniformly within 1/2 of one for all t, by the original outgoing
asymptotic. Its principal phase has zero transverse gradient, and
converges to zero as |y| tends to infinity. Each transverse exterior
plane is connected, so W is real there. Analyticity gives Im W=0
throughout G_-. The gauged equation Delta W+2ik partial_d W=0 now gives
Delta W=0 and partial_d W=0. On a high half-space, forward d-rays remain
in G_- and W tends to one along them. Hence W=1 there, then everywhere
in G_-, contrary to the nonempty sound-soft wall. This proves

    p notin E+T_phase,
    delta_A^2=dist_A(p,E+T_phase)^2>0.                  (6.5)

Only expressions in the original U were continued outside Omega; no
auxiliary eigenfunction or material PDE was continued.

Choose the unique e_* in E that minimizes
||(I-P_T)(p-e_*)||_A and set

    psi=(I-P_T)(p-e_*), F_sep(h)=(psi,h)_A.              (6.6)

The finite minimization is nondegenerate because E intersect T_phase=0.
The normal equations give psi perpendicular to E and T_phase, and
F_sep(p)=||psi||_A^2=delta_A^2.
P_T is an L^infty contraction: for bounded v with |v|<=M and y=P_Tv,
test its orthogonality by 1_C y/|y| on the phase-measurable set
C={|y|>M+delta}. It gives integral_C|y|<=M A_x(C), forcing A_x(C)=0.
Consequently

    ||psi||_infty<=2(1+||e_*||_infty).

Equation (5.4) proves that F_sep belongs to the FULL F space, with fixed
L^1 volume density psi w_phase and fixed extension (1.1). No boundary
distribution is later added to it. Its reduced spectral solution z
with Lz=F_sep has full conormal

    N_z(trace h)=Q(z,h)+F_sep(h),
    <r_z,p|Gamma_+>-<q_z,p|Gamma_->=delta_A^2.           (6.7)

This is the exact canonical N37 separator and its full response.

For completeness all Gram consumers retain their original correlations.
With p0=p-P_E^A p, C_p^A=||p0||_A^2 and the row b=(b_m) from (5.7),
the projection coefficient column is H^-1 b*, and

    b H^-1 b*=||P_Hphase p||_A^2
       <=C_p^A-delta_A^2<C_p^A.                        (6.8)

This follows from the weighted orthogonal projection onto
E+H_phase, a subspace of E+T_phase. Finite exhaustions converge to the
same projection: approximate a range vector by finite syntheses and
use the minimizing property. Thus (6.8) includes all modes and all
cross terms, rather than a diagonal estimate or a finite truncation.

Now consume the SAME original scattered field s=s_-[p]|Omega=e-p.
Equations (5.6),(6.6), and (3.7) imply

    F_m(s)=-b_m for every m in I,
    P_Hphase s=-P_Hphase p,
    F_sep(s)=-delta_A^2,
    P_(E+T_phase)^perp s=-psi,
    (TDF_sep)(d)=-F_sep(e)=0.                           (6.9)

In particular ||s||_A^2>=delta_A^2 and
||P_Hphase s||_A^2=b H^-1 b*. These are exact requirements on the
retained scattered field. They have the same direction as the positive
phase gap and supply no opposing upper estimate. The finite-kernel
condition (4.4) adds precisely E annihilation, already present in (6.9).

## 7. Full-space high-mode norms and both actual wall traces

The polar gradient and the original Dirichlet energy give, for every
m in I,

    ||V_m||_2^2=M2,
    ||grad V_m||_2^2=||grad rho||_2^2+m^2 E2
                    =k^2 M2+a_m E2.                    (7.1)

The zero extension is in H^1(R^3), with exactly these integrals.
Moreover

    ||mu_m||_H^-1(R3)
      <=C(||q_m||_L2(Gamma_-)+||r_m||_L2(Gamma_+))
      =C(||q||_2+||r||_2),                              (7.2)

uniformly in m. This is the ordinary wall trace bound; it does not assume
smoothness or nonvanishing of the transformed source.

Use the standard H^1(R^3) norm, whose dual Fourier weight is
(1+|xi|^2)^-1. The exact scalar multiplier identity

    (k^2-t)^2/(1+t)=t-(1+2k^2)+(1+k^2)^2/(1+t)

gives

    ||L V_tilde_m||_H^-1(R3)^2
      =a_m E2-(1+k^2)M2
         +(1+k^2)^2(V_tilde_m,(1-Delta)^-1 V_tilde_m)
      =a_m E2+O(1).                                    (7.3)

The last pairing is real and between zero and M2. The Plancherel
normalization is the one for which ||v||_2^2 is the Fourier L^2 norm;
no FF4 constant enters this Bessel-potential identity.
Equation (5.5) retains the COMPLETE cross term:

    a_m^2 ||F_tilde_m||_H^-1(R3)^2
      =||L V_tilde_m||_H^-1^2+||mu_m||_H^-1^2
          -2 Re(mu_m,L V_tilde_m)_H^-1.                 (7.4)

The cross term is O(|m|), by (7.2)--(7.3); it has not been set to zero.
Equivalently the reverse triangle inequality gives
|a_m||F_tilde_m||-||L V_tilde_m|||<=||mu_m||.
Thus

    |m| ||F_tilde_m||_H^-1(R3)->sqrt(E2)>0.              (7.5)

This is a full-space norm statement, stronger than simply quoting the
historical interior loss. For comparison, if G_D=(-Delta_D,Omega)^-1,
the complete Dirichlet basis gives the interior exact identity

    a_m^2||F_m||_H^-1(Omega)^2
       =a_m E2-k^2 M2+k^4(V_m,G_D V_m),
    0<=(V_m,G_D V_m)<=M2/lambda_1.                      (7.6)

That norm is the gradient-dual norm on H^1_0(Omega). Both domains have
the same leading 1/|m| rate here, but their full functionals and wall
actions remain different.

Apply (1.5) to the ACTUAL V_m, keeping a_m:

    a_m K^dagger F_m=q_m-P^dagger r_m,
    a_m D F_m=B*r_m.                                   (7.7)

Because the wall L^2 magnitudes are unchanged, (7.7) gives

    ||K^dagger F_m||_X_-+||DF_m||_J<=C/a_m.             (7.8)

The full potential representation is

    a_m W_Fm=V_tilde_m-S_+^+r_m+S_-^+q_m.              (7.9)

Its traces on BOTH original walls are O(a_m^-1) in H^(1/2);
outside any fixed neighborhood of closure(Omega), every fixed derivative
is O(a_m^-1). Its volume H^1 norm can still have order 1/|m|,
through V_m/a_m. This explicitly identifies the term that a trace-only
comparison would lose.

All correlations survive (7.7). For example

    a_m a_n(DF_m,DF_n)_J=(B*r_m,B*r_n)_J,                (7.10)

and the analogous K^dagger correlation contains
q_m-P^dagger r_m and q_n-P^dagger r_n in their entirety.
There is no asserted positivity or orthogonality of the individual
wall cross terms.

The map c->sum_m c_m F_m is bounded and compact from ell^2(I) to the
FULL F space. Indeed (1.2),(7.5) imply summability of the squared
column norms, and the norm of any tail is at most the square root of
that sum. It is injective: the same series converges in L^1 to
w_phase S c, since
||w_phase(S c-S c')||_1<=sqrt(A0)||S c-S c'||_A.
If its functional is zero then its volume density is zero and angular
coercivity in (6.4) gives c=0. It is not bounded below, as (7.5) shows.
The maps c->D sum c_m F_m and c->K^dagger sum c_m F_m have the still
stronger tail bound C N^(-3/2) when |m|>N, from (7.8).

These facts explain precisely why the positive angular Gram does not
by itself give a lower bound in the physical-source norm. Multiplying
back by a_m restores the whole wall sources in (7.7), not a vanishing
physical conormal. They do not independently rule out a matching pair.

## 8. Both radial profiles, both phase channels, and their exact zero images

Let

    H_R(t)=t^2/(1+t^2), H_G(t)=1-exp(-t^2),
    h_i=H_i(rho/epsilon), i in {R,G},
    v_+=e, v_-=conjugate(e),
    b_(i,sigma)=h_i v_sigma, ell_(i,sigma)=(1-h_i)v_sigma.

Each h_i is a smooth function of |U|^2 on the closed shell. The bulk
b_(i,sigma) is O(|U|^3) as a smooth function of U and conjugate(U).
It has zero COMPLETE Dirichlet and Neumann traces. The layer has the
unchanged conormals q,r for sigma=+ and their conjugates for sigma=-,
including at critical points. The bulk and layer sum to v_sigma in E.

For reference their entire volume forcing off the zeros is

    L b_(i,sigma)=exp(i sigma theta)[
      (2H_i'(t)+tH_i''(t))|grad rho|^2/epsilon
      +rho tH_i'(t)(|beta|^2-k^2)
      +2i sigma tH_i'(t)grad rho.beta], t=rho/epsilon.    (8.1)

The full smooth composition gives its distributional value through
every zero; the displayed expression holds almost everywhere.
The mixed imaginary term is retained. The coefficients are

    2H_R'+tH_R''=2t(3-t^2)/(1+t^2)^3,
    tH_R'=2t^2/(1+t^2)^2,
    2H_G'+tH_G''=2t(3-2t^2)exp(-t^2),
    tH_G'=2t^2 exp(-t^2).

Write F_bulk and F_layer for the FULL functionals given by the smooth
volume densities Lb and Lell, respectively. They are opposite as volume
functionals, but their zero-extended fields have different wall sources:

    L b_tilde=F_tilde_bulk,
    L ell_tilde=F_tilde_layer+mu_sigma,
    mu_+=q delta_- -r delta_+, mu_-=conjugate(mu_+).      (8.2)

Section 2 applied with a=-1 and the zero bulk conormals immediately gives

    K^dagger F_bulk=0, D F_bulk=0,
    W_Fbulk=-b_tilde.                                  (8.3)

Thus both free far field and both wall traces of W_Fbulk are exactly
zero at EACH epsilon, not only asymptotically. Since F_layer=-F_bulk,
its K^dagger,D images also vanish and W_Flayer=b_tilde.
Equivalently use the actual layer conormal and B*r_(v_sigma)=0 in
(1.5). This independently checks that the unchanged wall source was
retained rather than forgotten.

We now compute all four-channel correlations before taking any limit.
For real smooth functions h,g of rho^2, expand Q(hv_sigma,gv_sigma)
and use Lv_sigma=0 with test hg v_sigma. The result, in our LINEAR-FIRST
convention, is

    Q(hv_sigma,gv_sigma)
       =integral rho^2 grad h.grad g
          +i integral(h grad g-g grad h).J_(v_sigma).

Here J_(v_sigma)=sigma J_U. The second vector field equals grad K(rho^2)
for a smooth primitive K, and div J_U=0 with J_U=0 on both complete
walls. Its integral is zero. Therefore, with
E_ij=integral rho^2 grad h_i.grad h_j,

    Q(b_(i,sigma),b_(j,sigma))
       =Q(ell_(i,sigma),ell_(j,sigma))=E_ij,
    Q(b_(i,sigma),ell_(j,sigma))=-E_ij.                (8.4)

For the opposite phase channel a bilinear kernel test gives

    Q(ell_(i,sigma),ell_(j,-sigma))
       =integral v_sigma^2 grad h_i.grad h_j.           (8.5)

The square in (8.5) is v_sigma^2, not its conjugate, because our
inner product is linear first. The bulk-bulk opposite-channel form
equals (8.5), and either mixed bulk-layer form is its negative:
v_sigma is in the full kernel and all four fields have zero trace.
Thus no opposite-channel or bulk-layer correlation is removed.

Set

    omega_ij(t)=t^2 H_i'(t)H_j'(t), c_ij=integral_0^infty omega_ij(t)dt,
    B_sing=2|a_R|H^2|R_nod+|q|dS_Gamma_-+|r|dS_Gamma_+.

The functions omega_ij are nonnegative, integrable, and have finite
first moment. Define beta_epsilon(0)=0 and
beta_epsilon'(u)=integral_0^(u/epsilon)omega_ij(t)dt.
Then beta_epsilon''(u)=epsilon^-1 omega_ij(u/epsilon),
0<=beta_epsilon'<=c_ij, and

    0<=c_ij u-beta_epsilon(u)
        <=epsilon integral_0^infty t omega_ij(t)dt.

Near zero beta_epsilon is an even smooth function starting in degree
six, so beta_epsilon(rho) is smooth through ALL zeros and its zero
extension has no normal-derivative jump. On the whole space,

    Delta beta_epsilon(rho)
      =beta_epsilon''(rho)|grad rho|^2
            +beta_epsilon'(rho)(w_phase-k^2 rho)dx.

Testing by one near the shell bounds the first positive measure by
c_ij k^2 M0. Uniform convergence beta_epsilon(rho)->c_ij rho and
dominated convergence of the second term against smooth tests give

    epsilon^-1 rho^2 grad h_i.grad h_j dx
                     ->c_ij B_sing.                   (8.6)

Positivity, the uniform mass bound and compact support upgrade this
to weak convergence against continuous compact tests. The accepted
complete nu in (5.1) pays all critical sets in this limit.
In particular

    E_ij/epsilon ->c_ij B_amp,
    c_RR=pi/8, c_GG=3sqrt(pi)/(8sqrt(2)),
    c_RG=4 integral_0^infty t^4 exp(-t^2)/(1+t^2)^2 dt.  (8.7)

C=(c_ij) is positive definite: it is the Gram of tH_R'(t),tH_G'(t),
whose ratio exp(t^2)/(1+t^2)^2 is nonconstant. The diagonal constants
follow respectively from t=tan u and differentiation of the Gaussian
integral; no numerical approximation is used.

The opposite-channel limit can also be paid explicitly, instead of
leaving its phase correlation unspecified. Define the actual full
wall-and-sheet second moment

    W2=2 integral_Rnod |a_R|exp(2i arg a_R)
       +integral_Gamma_- |q|exp(2i arg q)
       +integral_Gamma_+ |r|exp(2i arg r).              (8.8)

It is precisely the j=2 Fourier moment of W_phase in (6.1).
At each regular nodal sheet, exp(2i theta) has the same smooth limit
from its two sides, since the phase jump is pi. At a noncritical wall,
U=n A gives the same continuous limit, with the outer inward minus
sign disappearing in the square. Remove a neighborhood of the compact
exceptional/critical set with arbitrarily small B_sing mass. On its
complement the phase factor extends continuously, so (8.6) applies.
The omitted mass is controlled by positivity and weak convergence;
then shrink that neighborhood. Compact exhaustion covers the interior
sheet locus. This proves, with both signs,

    epsilon^-1 Q(ell_(i,+),ell_(j,-)) ->c_ij W2,
    epsilon^-1 Q(ell_(i,-),ell_(j,+)) ->c_ij conjugate(W2). (8.9)

Here the mass removal is justified because the possible discontinuity
set of the phase square on the support of B_sing has B_sing mass zero
by (5.1). At regular points its local extension is unambiguous, so
the continuous-test weak limit determines (8.9).

In fact |W2|<B_amp. Equality in the triangle inequality would force
exp(2i arg q), exp(2i arg r), and the regular-sheet phase squares to
be the same constant almost everywhere for their positive measures.
On a nonzero open wall patch continuity would then make its conormal
phase constant modulo pi, and hence constant on a smaller connected
patch. Section 6 already excluded that possibility. Thus the complete
four-channel limiting Gram consists of C times the phase matrix with
diagonal B_amp and off-diagonal W2,conjugate(W2); it is positive definite.
This strengthens the description of the correlations, but every one
of its volume forcings STILL has the exact zero image in (8.3).

Finally,

    ||ell_(R,sigma)||_infty<=epsilon/2,
    ||ell_(G,sigma)||_infty<=epsilon/sqrt(2e).

Together with (8.4),(8.7) these give
||ell_(i,sigma)||_H1^2=epsilon c_ii B_amp+o(epsilon).
Consequently, in the FULL load norm as well as the global norm,

    F_tilde_bulk -> mu_sigma,
    F_tilde_layer -> -mu_sigma,
    ||F_tilde_layer||_H^-1(R3)->||mu_sigma||_H^-1(R3)>0. (8.10)

Indeed (8.2) and boundedness L:H^1(R^3)->H^-1(R^3) give the convergence.
The two disjoint wall densities cannot both vanish, by the actual-source
entrance; hence mu_sigma is nonzero. In contrast, the same spectral
identity used in (7.6), with ||ell||_2=O(epsilon), yields

    epsilon^-1||F_layer||_H^-1(Omega)^2 ->c_ii B_amp.    (8.11)

Thus the normalized full source norm divided by sqrt(epsilon) diverges,
although the normalized interior norm stays finite. It is not lawful
to replace (8.10) by zero when transferring the radial correlations.
The limiting wall source itself satisfies K^dagger mu_sigma=D mu_sigma=0:
K^dagger follows from q_v=P^dagger r_v and W_mu=-v_tilde gives D=0.

For the fixed canonical separator,
|F_sep(ell_(i,sigma))|<=C_i epsilon ||psi w_phase||_1,
so even its division by sqrt(epsilon) tends to zero.
Positive concentration, including the full opposite-channel matrix,
therefore supplies no additional leading separator value. The exact
zero images (8.3) identify why.

## 9. A different exact test: the outgoing forced field against the actual s

The previous consumer used the distorted adjoint. We now construct an
outgoing forced field and compute its COMPLETE mixed Green pairing with
the retained physical scattered wave. This is a different nonlocal
pairing, not another multiplier with an unspecified boundary remainder.

Let F be any of the actual volume functionals above, especially F_sep.
Set

    h_F=trace_- W_F,
    v_F=W_F-w_-^+[h_F] on the complete G_-,
    A_F=FF4(v_F), A0_F(theta)=F(exp(ik theta.x)).          (9.1)

The complete exterior solution estimates and Section 2 make this a
bounded construction from F to local H^1, its full wall traces, and
smooth angular far fields. It satisfies Lv_F=-F in G_- and v_F=0 on
the complete Gamma_-. Define its inner conormal t_F by the full weak
Green formula with this same fixed volume functional. This is valid
even though F_sep need not have an L^2 density: the source is already
bounded on H^1, and the trace right inverse defines the conormal.

Its zero extension into D_- obeys

    L v_F_tilde=-F_tilde+t_F delta_Gamma_-,
    v_F_tilde=W_F-S_-^+t_F,
    A_F(theta)=A0_F(theta)-<t_F,exp(ik theta.x)|Gamma_->,
    G_-h_F(theta)=<t_F,exp(ik theta.x)|Gamma_->.         (9.2)

The first equation follows by integration by parts, with the inner
fluid normal -nu_-. The second follows by entire outgoing uniqueness.
The last follows either from their far fields or exterior uniqueness
for the returning field. In particular, the inner return is retained
as an actual conormal, even at an interior resonance.

Pair v_F with K h on G_- truncated by a large sphere. The boundary
term on Gamma_- is -<t_F,h>, and the large-sphere mixed term is
i alpha_k(A_F,G_-h). Green's identity therefore gives

    F(Kh)=<t_F,h>-i alpha_k(A_F,G_-h),
    K^dagger F=t_F-i alpha_k G_-^dagger A_F.            (9.3)

This is the complete outgoing-to-adjoint conormal correction for the
forced field. It is analogous in form to (3.8), but concerns this new
mathematical volume source, not a substituted physical density.

Now use the SAME original s=s_-[p], with s|Gamma_-=-p. Green's second
identity gives

    -F(s)=<t_F,p|Gamma_->+i alpha_k(A_F,F_far).          (9.4)

The FF4 constant is explicit: the product of two outgoing amplitudes
in the sesquilinear Wronskian contributes
2ik/(16pi^2) integral A_F conjugate(F_far)=i alpha_k(A_F,F_far).
The plane pairing is

    F(p)=A_F(d)+<t_F,p|Gamma_->.                        (9.5)

One can read (9.5) directly from (9.2); equivalently the large-sphere
plane Wronskian is -A_F(d). Combining the two equations gives

    F(U_-[p])=A_F(d)-i alpha_k(A_F,F_far).              (9.6)

The outer original wall has not disappeared in this full-exterior
calculation. Put h_+=v_F|Gamma_+ and t_+=N_+^+h_+. The shell Green
identity against e gives

    F(e)=integral_Gamma_+ h_+ conjugate(r).             (9.7)

The inner term is zero because v_F has its exact zero inner trace;
the inner conormal t_F is still present in (9.4)--(9.5).
On Gamma_+, the actual s has trace -p and conormal r-partial_nu+ p.
Its COMPLETE outer-wall mixed pairing is

    -<t_+,p|Gamma_+>
        +integral_Gamma_+ h_+
                      (partial_nu+ conjugate(p)-conjugate(r))
        =i alpha_k(A_F,F_far).                         (9.8)

This is obtained by Green in G_+ and FF4. Adding the shell equation
recovers (9.4). Thus all of the physical outer conormal, inner return,
and outgoing radiation are accounted for with their signs.

The same computation for a smooth Herglotz input g gives an entire
operator identity, not just the evaluation at d:

    F(U_-[g])=(A_F,mathcal S_-g),
    TDF=-mathcal S_-* A_F,
    A_F=-mathcal S_- TDF, ||A_F||_2=||TDF||_2.          (9.9)

In the first equation the plane part contributes (A_F,g), and the
scattered part contributes -i alpha_k(A_F,mathcal F_-g).
This is exactly (A_F,mathcal S_-g) under the linear-first convention.
Equation (3.7) and the accepted unitarity give the remaining equations.
Smooth angular kernels extend the scalar identity to delta_d; there
is still no claim that it is an L^2 input.

Thus the previously named D is identified with an ACTUAL outgoing
volume-source response, up to the exact unitary scattering correction.
There is no identification of two unrelated positive distances.

There is also a bounded, exact comparison with its ACTUAL outer trace,
before the compact far-field map is applied. Put

    A_-=A-B=J^-1 P Lambda_-^-P^dagger,
    Mhat_-=I-i alpha_k A_- T*T.

The accepted factorization gives
mathcal S_-=I-i alpha_k T A_- T*, hence
mathcal S_- T=T Mhat_-. Since A_F=G_+h_+=T J^-1h_+ and T is
injective, (9.9) gives

    h_+=-J Mhat_- D F.                                  (9.9a)

This middle correction is invertible: apply the directly verified
I-UV inverse formula with U=i alpha_k A_-T*, V=T, because
I-VU=mathcal S_- is unitary. Consequently the fixed-geometry norms
||h_+||_Y_+ and ||DF||_J are equivalent. This is an algebraic change of
representation of the same forced response, not an arbitrary-input
inverse for physical matching. In particular the high-mode ACTUAL
outer traces are O(a_m^-1), and both radial forcings have exactly zero
actual outer trace as well as zero D image.

For F=F_sep, let delta2 denote the positive number delta_A^2. Every
quantity in the following display is now fixed by the original pair:

    A0_F(d)=delta2,
    A_F(d)=i alpha_k(A_F,F_far),
    <K^dagger F,p|Gamma_->=delta2,
    delta2=<t_F,p|Gamma_->+i alpha_k(A_F,F_far)
           =(G_-h_F)(d)+i alpha_k(A_F,F_far).           (9.10)

In particular
||K^dagger F_sep||_X_- >= delta2/||p|Gamma_-||_Y_->0.
The retained scattered term is exactly

    F_sep(s)=-<K^dagger F_sep,p|Gamma_->=-delta2.

The imaginary part of the complete forced-field energy gives

    -Im F(v_F)=k||A_F||_2^2/(16pi^2).                  (9.11)

The volume energy on each finite truncation is real, the inner trace
is zero, and the outgoing sphere flux has that value. This justifies
(9.11) without treating the nonintegrable infinite-volume real energy
as finite. It controls a different, imaginary quadratic functional.
It does not give a sign for the REAL number in (9.10), nor does it
remove either of its two terms.

There are two exact possibilities left by this calculation.
If DF_sep=0, then A_F=0 by (9.9), and the entire positive delta2 is
carried by the nonzero inner return <t_F,p>=delta2. If DF_sep!=0, both
the outgoing return and the full radiation cross term remain as in
(9.10). The imaginary-flux norm does not force the latter real cross
term to be negative, or force their sum to be smaller than delta2.
Neither possibility is excluded here. This is a computed consumer
limitation, not an assertion that no other uniqueness argument exists.

### 9.1 Exact zero-image classification and a limited logical test

For an actual VOLUME load F in the domain of (9.1), with its printed
full extension and no added wall distribution, the zero image has a
precise interpretation:

    DF=0 iff its outgoing forced field v_F vanishes on G_+.

Indeed this is (9.9), injectivity of T, and Rellich uniqueness. In that
case w=v_F|Omega is in H^1_0(Omega), Lw=-F, and its FULL outer conormal
r_w is zero. To justify the conormal assertion for an H^-1 load, add the
weak Green formulas in Omega and G_+ against a test crossing Gamma_+.
The specified volume source has no wall distribution there, so the
two normal traces agree; the exterior one is zero. Conversely a
zero-wall w with Lw=-F and r_w=0 glues weakly to zero on G_+, yielding
the unique outgoing forced solution with zero inner trace. Section 2
then gives DF=0 and

    K^dagger F=q_w,
    W_F=w_tilde+S_-^+q_w,
    A0_F(theta)=<q_w,exp(ik theta.x)|Gamma_->.            (9.12)

In particular the joint kernel of D and K^dagger, within these volume
loads, is exactly the class admitting a zero-wall solution with zero
conormal on BOTH walls. This statement concerns the specified full
functionals; an interior H^-1 representative with arbitrary wall
charges would not have the same classification.

Here is a deliberately limited logical test of an overly strong
inference from this bridge. It is not a new obstacle, a physical
matching example, or a replacement for F_sep. On the fixed existing
inner collar let n be distance into Omega, choose a smooth cutoff
chi(n) equal to one near n=0 and zero before that collar reaches the
outer wall, and put

    w_test(y,n)=n chi(n) p(y), F_test=-Lw_test dx,

extending w_test by zero away from that collar. This is a smooth
complete zero-wall test function. Its inner conormal is p|Gamma_-
and its complete outer conormal is zero. The kernel equation and
Green identity, with no physical source substituted, give

    F_test(E)=0, D F_test=0,
    K^dagger F_test=p|Gamma_-,
    F_test(p)=integral_Gamma_- |p|^2 dS=area(Gamma_-)>0. (9.13)

Thus E annihilation, positive free-plane pairing, and the exact
finite-kernel/source equations alone do not imply a contradiction.
The phase-specific structure F_sep=psi w_phase and its annihilation
of the full phase-pullback space remain additional information; (9.13)
does not assert them for F_test. It pinpoints where a new argument
would have to use that information. No original q,r or physical field
has been changed in this test, and no claim about realizing a matching
pair follows from it.

## 10. Exact status, novelty boundary, and first unpaid arrow

The new work in this round is the complete F-domain bridge (1.5)--(1.6),
its exact finite-kernel range characterization (4.4), the full-space
high-mode rate and its boundary comparison (7.4)--(7.9), the exact zero
images of the radial forcings (8.3), their full opposite-phase limiting
correlation (8.8)--(8.9), and the physical outgoing response and actual
outer-trace identification (9.9)--(9.9a) with the complete mixed-source
evaluation (9.10) and the exact zero-image classification (9.12).
These are AUTHOR_UNVERIFIED derivations. No correctness promotion is
implied by this list.

The N37 angular law, positive Gram, rigidity gap, and bounded canonical
separator are reconstructed as supporting parts of the one proof;
they are historical mechanisms, not claimed as rediscovered advances.
The kernel correction M and its shell interpretation overlap N04 and
Main11--12; they were reproved here at their needed scope. The initial
distorted-adjoint formula and its basic cancellation overlap Main15.
The present continuation supplies the full functional domain, every
actual phase load, the exact kernel consumer, and the outgoing consumer.

The paid chain is

    original two-wall unit-plane field
      -> actual phase/radial loads with fixed FULL extensions
      -> complete D and K^dagger source maps
      -> distorted total-field identity and (9.10).

It does NOT continue to an opposite sign. In precise terms the first
unpaid arrow is an independent restriction on the SAME original source
that would contradict

    Re[<t_Fsep,p|Gamma_->
                  +i alpha_k(A_Fsep,F_far)]=delta_A^2>0. (10.1)

For example, a proved nonpositive upper bound for its entire left side
would close this separator implementation. No such upper bound follows
from the transferred families above: their kernel condition is exactly
E annihilation; their high-mode maps attenuate the source; their full
radial signed forcings lie in the joint kernel of K^dagger and D; and
their positive four-channel correlations have no nonzero image under
this transfer. The original scattered field supplies the full negative
free-plane pairing in (6.9) and the exact return in (9.10).

The nonlocal outgoing test was carried past the naming of a remainder:
its inner conormal, outer wall terms, whole-sphere cross pairing, and
unitary relation to D were computed explicitly. The result is an exact
source identity with no reverse estimate. This round has not altered
the obstacle, fixed frequency/direction, incidence coefficient, source,
or any resonance. It has added no measurement and constructed no
physical counterpair. General N, X, CB, and SC remain OPEN.
