# R015 R_001 — nonlinear shell compatibility and actual interface challenge

Verdict: CHECKPOINT. RH_MODE = AUDIT_RH. Requested gpt-6-astra/ultra;
backend weights UNKNOWN. Role: fresh nonleading challenger R, using the
supplied fixed history and this round's task packet. No current P/C/main
author draft was supplied before FIRST_REPORT_001.md, whose SHA256 is
8aaab8badb548cc3cf0856d932a90bd88e0687599e7f4d5a414f6fc38d8d4751.
The new arguments here are R author work and do not certify themselves.
This stage neither stops R015 nor requests whole-problem verification.

## 1. Exact object, notation, and evidence separation

The fixed physical data are k>0, d in S1, and p(x)=exp(ik d.x) with
coefficient exactly one. A material is the bounded interior of one embedded
C-infinity Jordan curve. Its own exterior is connected. All far fields use

    s(r theta) = exp(i pi/4) exp(ikr) F(theta)/sqrt(8 pi k r)
                 + O(r^(-3/2)).

In sections 2–10, D and Omega are legal materials with closure(D) strictly
inside Omega; Gamma=boundary(D), Sigma=boundary(Omega), and
A=Omega\closure(D). This is an explicitly scoped nested branch. It is not
an assumption imposed on the original U target. For a nonnested pair only
the common unbounded fluid component is identified by equal far fields;
none of the arguments below silently identifies hidden fluid components.

The exact root interface in section 2 is a reconstruction of the standard
interfaces in supplied R014 C001/C002 and R013 MAIN002 section 9. Sections
4–9 contain a personally executed alternative: a full shell spectral
reduction, an explicit nonlinear remainder in its own operator norm, the
additional physical Cauchy equation, and tests of that equation. Section
10 supplies an actual far-field remainder in L2(S1,dtheta). These are
author derivations from the displayed equations, not imported acceptances.

The classical ingredients are stated where used. No numerical certificate
from R014 C003/C004 is carrying. MAIN005 was fully read after the first
freeze for its scope boundary; its numeric beta, adjoint vector, and
nonlinear projected estimate are not premises here. No C2 bound in an
inverse-phase space is asserted. The R014 scalar circle example is not
claimed as a new result.

## 2. Root equivalence and the exact off-root derivative

For a fixed Sigma let P_Sigma f be the outgoing solution of
(Delta+k^2)v=0 outside Omega with complete Dirichlet datum f. For smooth
Sigma this defines the bounded maps

    Lambda_Sigma: H^(1/2)(Sigma) -> H^(-1/2)(Sigma),
    B_Sigma: H^(1/2)(Sigma) -> L2(S1;C),

where the normal points from Omega into its exterior. Smooth data give
smooth solutions up to the boundary. Exterior outgoing Dirichlet uniqueness
holds at every k>0, including interior eigenfrequencies. One proof is to
take imaginary Green flux on a large circle, use the positive outgoing
Fourier-Hankel flux below, and then unique continuation. Existence follows
by the exact outgoing-circle Fredholm formulation described in section 10;
there is no inverse of an interior Dirichlet problem in this definition.

Put T=U_D|Sigma and b=partial_nuSigma U_D. Since the incident parts cancel,
U_D-U_Omega is outgoing in G_Omega with datum T. Consequently

    U_D-U_Omega = P_Sigma T,
    R(D,Omega) := F_D-F_Omega = B_Sigma T,
    q_Omega = b-Lambda_Sigma T.                            (2.1)

The injectivity of B_Sigma is Rellich plus exterior uniqueness. Thus, for
these strictly nested legal materials,

    R=0  <=>  T=0.                                        (2.2)

It is important to specify enclosure, not merely Sigma subset G_D. A
disjoint trial wall that does not enclose D does not make U_D a field on
the whole exterior of its bounded interior.

For real smooth normal velocities h on Gamma and g on Sigma, let W_h and
Z_g be the respective actual Eulerian derivatives. Differentiating the
complete zero Dirichlet conditions gives

    (Delta+k^2)W_h=0,   W_h|Gamma=-h q_D,    W_h outgoing,
    (Delta+k^2)Z_g=0,   Z_g|Sigma=-g q_Omega, Z_g outgoing.

Their physical differentiability follows by the real diffeomorphism and
resolvent calculation in section 10; it is not asserted for L2 shape
charts. For pure normal parametrizations, therefore,

    DT[h,g] = W_h|Sigma + g b,
    DR[h,g] = B_Sigma(W_h|Sigma + g q_Omega)
             = B_Sigma(DT[h,g]-g Lambda_Sigma T).           (2.3)

Equivalently, differentiating R=B_Sigma T at fixed pulled-back datum T
gives (D B_Sigma[g])T=-B_Sigma(g Lambda_Sigma T). This follows directly
by differentiating the outgoing solution with fixed boundary values:
its Eulerian boundary datum is -g partial_nu(P_Sigma T).

For a parametrization velocity g nu+t tau the moving trace additionally
contains t partial_s T. The derivative of B with fixed pulled-back data
then also contains -B(t partial_s T); the tangential terms cancel in DR.
No tangential term may be discarded in only one side of this calculation.

Thus a solution of T+DT=0 would leave the actual far-field Newton residual

    R+DR = -B_Sigma(g Lambda_Sigma T).                     (2.4)

At a root this difference vanishes. Away from a root it is an actual term.
For smooth data it is bounded, for example, by

    ||B_Sigma||_(H1/2->L2) C_mult ||g||_C1
       ||Lambda_Sigma||_(H3/2->H1/2) ||T||_H3/2.           (2.5)

This does not imply an estimate in terms of ||R||_L2 alone. The circle
multiplier in section 3 exhibits the unbounded inverse immediately.

At points b=0 the equation T+W_h+g b=0 still requires T+W_h=0 as a
complex equation. The necessary projection Im(conj(b)(T+W_h))=0 imposes
nothing there. Even away from the zeros its reconstruction of g requires
real smooth divisibility. The same caution applies to q_Omega in the
two-field equation. Both controls remain real functions throughout.

## 3. Radiation normalization and the body remainder

The precise special-function facts used are, for real x>0 and integer n,

    H_n^(1)=J_n+iY_n,
    J_n Y_n'-J_n'Y_n = 2/(pi x),
    H_n^(1)(x) = sqrt(2/(pi x))
                 exp(i(x-n pi/2-pi/4))(1+O_n(x^(-1))).    (3.1)

Source identifiers: paper_id=NIST-DLMF; formula_ids=10.5.2, 10.17.2,
10.17.5; arXiv_id=not applicable. These formulas and their stated domains
were read on [DLMF 10.5](https://dlmf.nist.gov/10.5) and
[DLMF 10.17](https://dlmf.nist.gov/10.17). The Wronskian also follows by
differentiating the Bessel ODE and fixing its constant at small x.

On C_R the outgoing solution with datum sum f_n exp(in theta) is

    sum_n f_n H_n^(1)(kr)/H_n^(1)(kR) exp(in theta).

Comparing (3.1) with the ORIGINAL asymptotic gives, for every integer n,

    (B_R f)_n = -4i (-i)^n f_n/H_n^(1)(kR),
    lambda_n = k H_n'(kR)/H_n(kR),
    Im(lambda_n)=2/[pi R |H_n(kR)|^2]>0.                  (3.2)

There are no positive-real zeros of H_n, because J_n and Y_n cannot vanish
simultaneously by their Wronskian. The full Parseval flux is

    Im integral_Sigma conj(f) Lambda_Sigma f ds
       = (1/(8 pi)) ||B_Sigma f||^2_L2(S1,dtheta).        (3.3)

For a general smooth Sigma this follows by Green's identity between Sigma
and a surrounding circle. The large-order factorial growth of H_n(kR)
shows that B_R has no bounded inverse from L2 far field to an ordinary
trace Sobolev norm. Thus (2.5) cannot be migrated to a far-field-only bound.
Fourier formulas here retain the complete sequence; no asymptotic is used
as an exact truncation of a physical field.

At T=0 set U=U_D. The mathematical zero extensions satisfy

    W_D-W_Omega=1_A U,
    (Delta+k^2)(1_A U)=q_D delta_Gamma-q_Omega delta_Sigma,
    S_Sigma q_Omega-S_Gamma q_D=1_A U.                    (3.4)

For the sign, the shell outward normal is -nu_D on Gamma and nu_Omega
on Sigma; zero extension of a zero-Dirichlet shell solution contributes
-partial_n U delta_boundary. Also (Delta+k^2)Phi=-delta for Phi=iH_0/4.
These two checks give exactly (3.4). The shell field is nonzero, since
otherwise unique continuation in G_D would make U_D zero everywhere,
contradicting p+s with |p|=1 at infinity.

For any smooth test phi near closure(A), integration by parts gives

    integral_Gamma q_D phi - integral_Sigma q_Omega phi
       = integral_A U (Delta+k^2)phi.                     (3.5)

The right side is retained for nonhomogeneous tests. Equal exterior
potentials do not continue as equal through their actual source walls.
These are standard reconstructed source identities, not a new exclusion.

## 4. A necessary two-dimensional real eigenspace

**Statement.** If these nested materials have equal original far fields,
the real Dirichlet eigenspace of -Delta on A at k^2 has dimension at least
two. No simple-spectrum or nonvanishing-normal hypothesis is used.

**Proof.** Write U|A=u+iv. They are real H0^1(A) eigenfunctions, smooth
up to both walls. If a u+b v=0 in A for real (a,b) not both zero, the same
real combination of the actual field U_D vanishes throughout its connected
exterior by unique continuation. On the ray x=t d, for all sufficiently
large t this combination is

    a cos(kt)+b sin(kt)+O(t^(-1/2)).

Choose a sequence of t tending to infinity at which the trigonometric
term equals sqrt(a^2+b^2). This contradicts its identically zero value.
Thus u,v are independent. In particular neither phase has been thrown
away, and the entire possibly larger eigenspace remains present. QED.

Only constant-coefficient real Helmholtz unique continuation is needed:
solutions are real analytic in the actual connected open fluid. A lift
exp(kt)u(x) is harmonic in (x,t), giving the local analyticity and the
usual propagation through overlapping balls. No continuation through an
arbitrary original wall is assumed.

This condition alone is not enough for a second original material. The
actual outer Cauchy condition, derived in section 7, is additional.

## 5. Exact nonlinear volume operator and quantitative remainder

This calculation applies to any fixed smooth shell A, whether or not it
comes from a same-data pair. Let V be a REAL smooth vector field on the
plane, compactly supported in a fixed ball, and put Theta=id+V. Assume

    delta=||DV||_(L-infinity,op) <= 1/2.

Then Theta is globally one-to-one, is onto (it is identity outside a
compact set), and has positive Jacobian. Its exact coefficients on A are

    B=DV, J=det(I+B), C=(tr B)I-B,
    A_V=J(I+B)^(-1)(I+B)^(-T)
       =(I+C)(I+C)^T/J.                                  (5.1)

Here A_V denotes a matrix coefficient, not the shell domain. The exact
pulled-back zero-Dirichlet shell equation is

    integral_A [A_V grad w.grad z-k^2 J w z]=0
          for all z in H0^1(A;R).                        (5.2)

Complex solutions are obtained by complexification. Use the REAL Hilbert
space H=H0^1(A;R) with

    (w,z)_H=integral_A [grad w.grad z+k^2 w z].

Let T0 and E=E_V be the bounded self-adjoint operators represented by

    (T0 w,z)_H=integral_A [grad w.grad z-k^2 w z],
    (E w,z)_H=integral_A [(A_V-I)grad w.grad z
                         -k^2(J-1)w z].                 (5.3)

Thus (5.2) is exactly (T0+E)w=0. The original operator was constant
coefficient, but the new terms in (5.3) are nonzero body terms caused by
the physical geometry change. They cannot be omitted.

Define the linear coefficient and operator

    A1=(tr B)I-B-B^T, J1=tr B,
    (E1 w,z)_H=integral_A [A1 grad w.grad z-k^2 J1 w z].

There is a useful exact two-dimensional algebra identity:

    A_V-I-A1 = [C C^T-(det B)I-(tr B+det B)A1]/J.         (5.4)

Indeed adj(I+B)=I+C, J=1+tr B+det B; multiplication verifies (5.4).
Since ||C||=||B||, |det B|<=delta^2, |tr B|<=2delta, and
||A1||<=2delta, while J>=(1-delta)^2, it follows that

    r(delta) := 7 delta^2/(1-delta)^2,
    ||E-E1||_(H->H) <= r(delta),
    ||E1||_(H->H) <= 2delta,
    ||E||_(H->H) <= epsilon(delta):=2delta+r(delta).       (5.5)

The bound ||A1||<=2delta follows by diagonalizing the symmetric part of
B: A1 has eigenvalues plus/minus the difference of its two eigenvalues.
The numerator in (5.4) is bounded by
delta^2+delta^2+(2delta+delta^2)2delta<=7delta^2.
Also J-1-J1=det B. The form norm in (5.5) follows by Cauchy-Schwarz on
the combined vector (grad w,kw); taking the maximum of the gradient and
mass coefficient bounds suffices. This is an actual paid quadratic
remainder in a specified operator norm, not a claim about an inverse
far-field phase norm. It applies to full functions, with no modal tail.

## 6. Full spectral Schur complement, including nearby resonances

The Dirichlet eigenvalues of the smooth bounded A are lambda_j>0, with
finite multiplicities, an L2-orthonormal eigenbasis, and lambda_j tending
to infinity. To see the relevant structure without assuming a resolvent
at k^2, solve the coercive problem (-Delta+k^2)w=f and use compactness
of H0^1(A) in L2(A). Its compact positive self-adjoint inverse has a
complete orthonormal eigenbasis; a zero eigenspace is impossible by
injectivity and density. Compactness follows, for example, by zero
extension of H0^1 functions into a fixed box and a Fourier cutoff whose
L2 tail is controlled by the gradient norm. This yields precisely the
discrete spectrum just stated.

In an H-orthonormal eigenbasis, T0 has eigenvalues

    tau_j=(lambda_j-k^2)/(lambda_j+k^2), tending to 1.

Choose any finite spectral projection P of T0 containing its ENTIRE
kernel and enough nearby eigenmodes that, with Q=I-P,

    mu := inf_{j in Q} |tau_j| > 0.                       (6.1)

This is an exact spectral subspace, not a finite angular collocation
space. Additional nearby eigenmodes may be retained in P. Put m=rank P.
Assume epsilon(delta)<mu. The inverse

    C_V=(Q T0 Q+Q E Q)^(-1) on QH

then exists by a norm Neumann series, and ||C_V||<=1/(mu-epsilon).
Define on PH the REAL symmetric matrix/operator

    M(V)=P T0 P+P E P-P E Q C_V Q E P.                   (6.2)

**Exact reconstruction.** The map

    a -> w_a=a-C_V Q E a                                 (6.3)

is a linear isomorphism from ker M(V) to ker(T0+E). In fact the Q
equation first gives the second term in (6.3); the remaining P equation
is exactly M(V)a=0. Conversely these equations reconstruct a full weak
solution. If a=0, the Q inverse forces w=0. The entire Q tail is in C_V,
whose explicit Neumann series is

    sum_(l>=0) [- (Q T0 Q)^(-1) Q E Q]^l (Q T0 Q)^(-1).

After retaining l=0,...,L its operator tail is at most

    (1/mu) (epsilon/mu)^(L+1)/(1-epsilon/mu).             (6.4)

No eigenfunction at k^2 has been inverted or deleted.

Set M_lin(V)=P T0 P+P E1 P. Equations (5.5) and (6.2) give

    ||M(V)-M_lin(V)|| <=
       R(delta,mu):=r(delta)+epsilon(delta)^2/
                                  (mu-epsilon(delta)).  (6.5)

This finite-amplitude remainder includes BOTH the nonlinear metric and
the return through all complementary modes. It is not merely a Taylor
coefficient or an assertion that the range equation can be solved.

**Nonlinear exclusion test.** Every original nested same-data endpoint
(Theta(D),Theta(Omega)) satisfying these hypotheses must have

    dim_R ker M(V) >= 2.                                 (6.6)

If m<2 this is impossible. If m>=2, order singular values increasingly.
A sufficient condition excluding such an endpoint is

    s_2(M_lin(V)) > R(delta,mu).                          (6.7)

Indeed singular values change by at most the operator norm perturbation:
this follows directly from their min-max formula and
| ||Mx||-||Nx|| |<=||M-N|| ||x||. Thus (6.7) makes s_2(M)>0, allowing
at most a one-dimensional kernel, contrary to section 4.

At a reference shell with exactly a double eigenvalue k^2, take P onto
that entire eigenspace. Then P T0 P=0, and an exact original endpoint
requires the ENTIRE 2 by 2 matrix M(V)=0. In particular

    ||P E1 P|| <= R(delta,mu)                              (6.8)

is necessary. Checking only det M=0 leaves a one-dimensional real
eigenspace and cannot establish the original endpoint. For larger
multiplicity the nullity-two condition replaces the entire-matrix-zero
condition. This limitation is explicit, not a hidden simple-spectrum
assumption on the original theorem.

No candidate-specific mu or matrix has been numerically certified in this
stage. Equations (6.2)–(6.8) are exact conditional author results with
explicit costs, not a certified numerical neighborhood or a near-root.

## 7. The remaining exact physical condition, and its sufficiency

There is a full-function condition beyond (6.6). For any legal outer
material Omega its actual normal source for the original plane is exactly

    q_Omega=(partial_nu-Lambda_Sigma)p|Sigma.              (7.1)

This follows because the scattered trace is -p. It uses the complete
outgoing DtN operator; it is not a freely prescribed complex loading.

For a fixed shell let K=ker(-Delta_A-k^2) with zero Dirichlet data on BOTH
walls. Define N:K_C -> H^(-1/2)(Sigma;C) by Nw=partial_nuSigma w.
The normal points out of the shell on Sigma. N is injective: zero outer
Cauchy data permit weak extension by zero through a patch of Sigma;
elliptic regularity and constant-coefficient unique continuation force w
to vanish. This argument does not divide by a physical normal source.

The exact nested physical realization criterion is

    F_D=F_Omega  <=>  q_Omega belongs to N(K_C).           (7.2)

For necessity, use U_D|A. For sufficiency choose w in K_C with
Nw=q_Omega, set U=w in A and U=U_Omega in G_Omega. The value traces on
Sigma both vanish and their physical normal derivatives agree. Green's
formula therefore has no value jump or delta source on Sigma. The glued
field is a weak homogeneous Helmholtz solution on G_D, smooth by interior
elliptic regularity. It is zero on Gamma and equals the same p plus an
outgoing scattered field at infinity. Exterior uniqueness identifies it
with U_D. Hence the full far fields coincide. This proves both directions,
including the entire source and all walls.

In the deformed chart of section 6, let

    J_Sigma=J |(I+DV)^(-T) nu_Sigma|,
    N_V a = [nu_Sigma . A_V grad w_a]/J_Sigma on Sigma,

where a is in ker M(V), and w_a is (6.3). The denominator is positive.
The transformation formula follows from
nu_new=(I+DV)^(-T)nu/|(I+DV)^(-T)nu| and the chain rule for gradients.
Thus the exact combined equation is

    M(V)a=0,
    N_V a=q_(Theta(Omega)) composed with Theta.            (7.3)

The second equation is an equality of WHOLE functions in H^(-1/2)(Sigma),
or smooth functions for smooth solutions. It includes both real phases.
For a legal, positively separated Theta this system is sufficient as
well as necessary for B in this chart. Nothing supplies its solution
here. In particular finite-dimensionality of the first equation does
not turn the second one into finitely many conditions.

One useful exact test at a fixed shell is to choose any real basis psi_j
of K, put n_j=N psi_j, and use the full L2(Sigma) inner product. The Gram
matrix G_ij=integral n_i n_j is positive definite by injectivity. For the
actual complex q_Omega set b_i=integral n_i q_Omega. Then

    min_(c in C^dim K) ||sum c_j n_j-q_Omega||^2_L2
       =||q_Omega||^2_L2-b^*G^(-1)b.                     (7.4)

It vanishes exactly when (7.2) holds. This uses complete boundary traces;
a finite quadrature or truncated n_j,q does not certify it. It also does
not supply a smooth choice of K as the geometry crosses an eigenvalue.
No such continuity or degree is presumed.

**Countercheck of spectral sufficiency.** For a concentric annulus the
Dirichlet kernel is finite dimensional and is a sum of finitely many
angular modes, even when some eigenvalues have multiplicity two or more.
The actual outer-circle source has, in coordinates d=e1,

    q_(b,n)=-2i i^n/[pi b H_n^(1)(kb)] != 0
                for EVERY integer n.                    (7.5)

The physical radius is b; the factor k from radial differentiation
cancels the k in the Wronskian denominator. Thus its complete normal
trace cannot belong to the finite angular span N(K_C). This is another
proof of the standard concentric exclusion, used only as a stress test
of the proposed inference 'a double shell eigenvalue closes physics.'
It is not another 2/6 certificate or a new radius search.

Such resonant annuli do exist as mathematical shells: start any nonzero
radial order-one Bessel solution with f(a)=0, f'(a)=1. Its large-r
oscillation supplies a next zero b>a, and f(r)cos(theta), f(r)sin(theta)
are independent shell eigenfunctions. Yet (7.5) fails the original
outer Cauchy match. These are diagnostic eigenfunctions, never auxiliary
physical incident fields. Even a complete shell resonance is insufficient.

## 8. Real two-phase wall constraints and nonlinear exclusions

At a hypothetical nested root take u=Re U, v=Im U in K. For any real
smooth deformation velocity V, set h=V.nu_D on Gamma and g=V.nu_Omega
on Sigma. In THIS section P is the projection onto the complete exact
kernel K, without additional nonzero-eigenvalue modes; mu is its full
complement gap. For any two REAL eigenfunctions psi,chi in K, the linear form
in section 5 has the exact boundary expression

    (E1 psi,chi)_H
      = integral_Gamma h (partial_nuD psi)(partial_nuD chi)
        - integral_Sigma g (partial_nuOmega psi)(partial_nuOmega chi).
                                                               (8.1)

For a direct proof take the divergence of

    V(grad psi.grad chi-k^2 psi chi)
       -(V.grad psi)grad chi-(V.grad chi)grad psi.

The Helmholtz terms cancel; the remaining volume terms are exactly E1.
On a zero Dirichlet wall both gradients are normal, giving
- (V.n_A)(partial_n_A psi)(partial_n_A chi). The shell inner normal is
-nu_D, yielding the plus sign on Gamma in (8.1).

For a differentiable curve of actual original nested roots, differentiating
the complete shell equation and testing against EVERY chi in K gives

    E1 u perpendicular to K,  E1 v perpendicular to K.    (8.2)

If dim K=2 these require the full symmetric matrix P E1 P to vanish.
In terms of the ACTUAL physical sources they include exactly these three
real conditions:

    integral_Gamma h |q_D|^2 = integral_Sigma g |q_Omega|^2,
    integral_Gamma h q_D^2   = integral_Sigma g q_Omega^2. (8.3)

The second equality is complex and supplies two real conditions.
For dim K>2, (8.2) also retains all tests by the other eigenfunctions;
(8.3) alone is then incomplete. At a finite nearby endpoint, rather than
along a root curve, the correct condition is (6.5)–(6.8), with the paid
nonlinear remainder. One cannot impose only (8.3) on a finite step.

**A genuine nonlinear local obstruction.** Suppose V.n_A>=0 on the entire
shell boundary and is strictly positive on an open wall patch. Then

    (E1 psi,psi)_H=-integral_boundary(A) (V.n_A)
                                          |partial_n_A psi|^2 < 0

for every nonzero psi in K. If equality held, its normal derivative would
vanish on the positive patch; together with its zero value there this
forces psi=0 by the zero-extension/UCP argument. Thus, on the unit sphere
of the finite-dimensional K, there is an actual c_V>0 with

    P E1 P <= -c_V I.                                    (8.4)

For Theta_t=id+tV, delta_t=|t| ||DV|| and E1(tV)=t E1(V).
Whenever epsilon(delta_t)<mu and

    |t| c_V > R(delta_t,mu),                              (8.5)

the exact M(tV) has no zero eigenvalue. All sufficiently small nonzero t
satisfy (8.5), because its left side is linear and the right side quadratic.
Therefore such a finite deformation cannot end at another original
nested same-data pair. The reversed sign has the same conclusion.

This is a local spectral obstruction to a specified motion, with an
explicit nonlinear cost. It does not exclude sign-changing wall controls
or arbitrary finite moves. Boundary normal zeros are all retained: only
vanishing on an OPEN patch would force an eigenfunction to be zero.

**Failure of a universal sign argument.** Translation by a real vector z
gives, for every original obstacle,

    U_(D+z)(x)=exp(ik d.z) U_D(x-z),
    F_(D+z)(theta)=exp(ik(d-theta).z) F_D(theta).           (8.6)

It follows from direct substitution, zero traces, and the outgoing
asymptotic. Thus a hypothetical same-data pair stays a same-data pair
under common translation at the SAME fixed k,d and unit incident plane.
The common F varies. On the shell take V constant, so DV=0 and E=M-M(0)=0
exactly. Its two real normal controls are h=z.nu_D and g=z.nu_Omega.
All of (8.2)–(8.3) must hold for these controls. A claimed coercive
obstruction for every nonzero pair (h,g) is therefore not available.
Fixed-fiber finiteness is not a contradiction, since (8.6) changes F.

As a second exact check, uniform dilation of the shell by s=1+t has
A_V=I, J=s^2. If P is its complete k^2 eigenspace, the H-orthogonal
complement is also L2-orthogonal to P. Hence Q E P=0 and

    M(t)=-(s^2-1)I/2=-(t+t^2/2)I                         (8.7)

in the local complement-invertibility regime. The surviving mass term
is the entire answer. Omitting it would wrongly predict a family of
fixed-k roots under dilation. Equation (8.7) is a calibration of the
volume terms, not a renewed scalar compensation route.

## 9. Geometry, distinctness, and no hidden limiting endpoint

The diffeomorphism chart gives concrete safety bounds. Since
||DV||<=delta<1, for all x,y,

    (1-delta)|x-y| <= |Theta(x)-Theta(y)|
                    <=(1+delta)|x-y|.                   (9.1)

It maps both complete Jordan interiors and their connected exteriors
homeomorphically. If the original wall separation is d0>0, the new
separation is at least (1-delta)d0. In particular nested materials do
not collapse to the diagonal. If their support lies in a fixed ball,
their new support lies within that ball enlarged by ||V||_infinity.
A prescribed compact source core can be protected by requiring V=0
near it. The actual-field formulations introduce no extra fluid sources.

There is also a quantitative reach bound. Let an original wall have
reach rho>0, and L2=||D^2 V||_infinity. Then its transformed wall has

    reach >= (1-delta)^2 / [(1+delta)/rho+L2].             (9.2)

To verify this, original reach implies for any wall points x,y
dist(y-x,T_x Gamma)<=|y-x|^2/(2rho). Taylor expansion of Theta gives
dist(Theta(y)-Theta(x),DTheta(x)T_x Gamma)
 <= [(1+delta)/(2rho)+L2/2]|y-x|^2.
Combine with (9.1). For completeness, a bound
|(y-x).n_x|<=|y-x|^2/(2r) ensures unique nearest points at distance <r:
if z=x+t n_x, |t|<r, then
|z-y|^2-|z-x|^2 >= |y-x|^2(1-|t|/r)>0 for y!=x.
This proves the needed reach implication, including nonlocal pairs of
points; the original tangent inequality follows by taking |t| up to rho.

V is C-infinity, so every endpoint considered is C-infinity. The finite
norm bounds in sections 5 and 10 do not assert a C-infinity limit of an
infinite iteration. No such iteration or endpoint has been constructed.
No material shrinks away, no support escapes, and no thin neck is broken
inside this specified chart.

For two INDEPENDENT maps Theta_j=id+V_j, as used in section 10, the safe
non-diagonal bound is instead

    d_H(closure(Theta_1(D_1)),closure(Theta_2(D_2)))
       >= d_H(closure(D_1),closure(D_2))
                       -||V_1||_infinity-||V_2||_infinity. (9.3)

This is the triangle inequality and the pointwise displacement bound.
For an initially nested pair, its wall gap is at least
d0-||V_1||_infinity-||V_2||_infinity. If this is positive, the entire
straight deformation path has disjoint walls, and hence preserves its
initial inclusion. A common fixed core is protected by setting BOTH
V_j to zero near it. These bounds, not a small far-field residual, supply
the differentness and separation margins for an independent-control step.

## 10. A distinct attack: an actual far-field nonlinear remainder

The spectral obstruction does not close arbitrary sign-changing motions,
as (8.6) shows. I therefore also execute a different useful estimate in
the original output space, without inverse continuation or phase
desmoothing. This is an explicit resolvent bound for an INEXACT step,
not a requirement that a Newton equation be exactly solvable.

Fix a legal D and a physical circle C_R enclosing every deformation. Let
O=B_R\closure(D), and let H_D={w in H1(O;C): w|Gamma=0}, with norm
integral_O (|grad w|^2+k^2|w|^2). Its exact outgoing variational operator
T_D is represented, using this Riesz norm, by

    a_D(w,z)=integral_O [grad w.grad conj(z)-k^2 w conj(z)]
              - <Lambda_R w,z>_(C_R),
    ell(z)=< (partial_r-Lambda_R)p,z >_(C_R).              (10.1)

T_D is invertible. To justify rather than suppress resonances, the
large-order multiplier lambda_n=-|n|/R+O(1/|n|) gives a Garding inequality
for (10.1), using a trace inequality and a sufficiently large mass shift.
The shift is coercive; compactness H1(O)->L2(O) makes T_D Fredholm of
index zero. A homogeneous solution has zero imaginary outer flux by
(3.3), hence zero outer trace and outgoing exterior field. Its normal
trace on C_R is then also zero; unique continuation gives zero in O.
Thus its Fredholm kernel is zero and its inverse is bounded. This
argument retains ALL interior resonances; it uses no interior DtN
inverse. Smooth-boundary H1 compactness can be proved by finitely many
normal-coordinate reflections to a box followed by Fourier cutoff.

Let mu_D=1/||T_D^(-1)||>0, and let w0=T_D^(-1)ell be the actual total
field. Let Theta=id+V be identity near C_R. Its pulled-back actual field
is EXACTLY

    w_V=(T_D+E_V)^(-1)ell,                               (10.2)

with E_V defined by the same metric and mass differences on O. Both the
incoming forcing ell and the full outgoing DtN in (10.1) are unchanged.
The operator bounds (5.5) hold on H_D too. If epsilon(delta)<mu_D,
the Neumann inverse in (10.2) exists and yields the actual forward
solution on the NEW complete obstacle, not a truncated outgoing ansatz.

The linear material derivative is w1=-T_D^(-1) E1 w0. Differentiating
the pullback at fixed physical points gives W=w1-V.grad U_D; its
boundary trace is -h q_D, its PDE is homogeneous, and it is outgoing.
Since V=0 near C_R, W and w1 have the same far field. This identifies
the derivative in section 2 with the actual forward response.

The exact resolvent identity gives

    w_V-w0-w1 = -T_D^(-1)(E-E1)w0
                 +T_D^(-1) E (T_D+E)^(-1) E w0.          (10.3)

Let Q_R:H_D->L2(S1) be B_R composed with the trace on C_R. It is bounded;
write C_R^out=||Q_R||. Applying it to (10.3) gives the paid actual-output
remainder

    ||F_(Theta(D))-F_D-DF_D[V]||_L2(S1)
      <= (C_R^out ||w0||_H_D / mu_D)
          [ r(delta)+epsilon(delta)^2/
                         (mu_D-epsilon(delta)) ].        (10.4)

All constants are defined norms of a fixed complete forward problem and
all coefficient costs are explicit. They are finite but have not been
numerically bounded for a new candidate in this stage. Accordingly this
is an analytic remainder theorem, not a numerical contraction certificate.
The output is precisely L2(S1,dtheta), not an inverse-phase norm.

For two actual materials apply (10.4) separately and add the two bounds,
obtaining B_N(V1,V2) for their full far-field difference. An inexact step
with actual linear residual e=R+DR[V1,V2] satisfies

    ||R_new||_L2 <= ||e||_L2+B_N(V1,V2).                  (10.5)

In particular ||e||<=eta||R|| and B_N<=beta||R|| with eta+beta<1 would
prove actual full-field decrease, without e=0. Those inequalities have
not been obtained for a non-diagonal candidate here. Repeated decrease,
positive separation of the TWO new geometries, a C-infinity limit, and
an exact root would still require proof. This records exactly what the
estimate pays and what it does not.

## 11. Failures, strongest result, and the first open arrow

The following attempted upgrades have concrete failures, not just missing
checklists:

1. Replacing b by q_Omega off a root changes the derivative by the explicit
   term (2.4). Far-field smallness does not control its trace cost because
   the exact circle inverse has factorially growing multipliers.
2. Deleting the shell body field contradicts (3.4) and its nonzero value
   in A. Deleting the pullback body coefficients contradicts the exact
   dilation computation (8.7).
3. Shell multiplicity two is insufficient for physical realization:
   resonant concentric shells exist, while every high angular coefficient
   of their actual outer-circle q is nonzero, violating (7.2).
4. A sign argument for EVERY pair of real wall controls fails the exact
   translation transformation (8.6). The sign-definite result (8.5)
   is explicitly local and does not eliminate mixed controls.
5. Neither the spectral remainder (6.5) nor the actual-output remainder
   (10.4) establishes a candidate-specific contraction. No such numerical
   bounds or full nonlinear root are reported.

The strongest exact new method formula is the simultaneous system
(6.2),(6.3),(7.3), with the operator remainder (6.5). It separates a
finite real symmetric spectral compatibility problem from the remaining
full actual Cauchy matching. It provides the rigorous nonlinear test
(6.7), and (10.4) separately pays a remainder in the legitimate original
far-field output space. These are R author proofs requiring nonauthor
review before any promotion; the standard components are not claimed
globally novel.

**Exactly one first open arrow for the selected B attack:** find a legal
positively separated deformation and coefficients satisfying BOTH

    M(V)a=0  AND  N_V a=q_(Theta(Omega)) composed with Theta,

with the latter a complete original-p boundary equality. Equivalently,
an exclusion proof would have to show this coupled system impossible in
its stated class. No conclusion here does either. General nonnested
branches are not reduced to this shell chart.

**Useful next attack:** for a mature actual nonlinear candidate, retain
its entire near-k^2 spectral cluster, calculate the FULL outer-source
normal-trace defect (7.4), and test whether its proposed real controls
reduce that defect together with the reduced matrix. The first necessary
check is the actual q of the current outer obstacle, not a free complex
eigenvector amplitude. If a candidate instead supplies an actual inexact
far-field step, (10.4) gives an explicit same-output budget to evaluate.
No reason is supplied to resume the frozen 2/6 seed or scan radii.

## 12. Evidence status and reproduction

U: not established. B: no second original legal same-data material.
N: no certified continuable non-diagonal near-root. P: no complete
general original branch. D: reconstructed standard interfaces, new
author spectral/Cauchy reduction and conditional nonlinear tests,
actual-output remainder, and explicit failed upgrades above.
Original general N2/X2/X0/M and CB2D remain open. Prior finite-fiber and
R014 linear scopes are unchanged. No whole service verification, Lean
proof, final nonauthor audit, or controller stop is claimed.

Reproduction is analytic: check (2.1) by exterior uniqueness, (2.3) by
the actual zero-boundary derivative, (3.2) against the stated Hankel
normalization, (5.4) by 2 by 2 algebra, (6.2) by block elimination, (6.5)
by the Neumann norm, (7.2) by complete Cauchy gluing, and (8.1) by the
displayed divergence. The supplied Node exact polynomial replay checks
only (5.4) and the coefficient formulas; it is not a PDE proof or a
numerical certificate. Its source and raw output are preserved.
An earlier Python launcher returned exit code 1 without output; its
source and failure receipt are retained. The successful Node run used
the ordinary available interpreter with no escalation or configuration
change. Its eight predicates are coefficient checks, not eight separate
mathematical results or nonauthor audits.

The primary literature search found Suzuki–Tsuchiya,
*Hadamard variation of eigenvalues with respect to general domain
perturbations*, arXiv:2309.00273v2, as related background. Only its
[abstract](https://arxiv.org/abs/2309.00273) was read. The attempted local
PDF download returned 'Authentication failed, see inner exception.'
There was no retry, escalation, or alternate download route. No theorem
from that paper is imported: the needed reduction and estimates are
proved explicitly above. Two DLMF TeX endpoints returned unsupported
content-type errors; the formulas were read in their public HTML pages.
Those tool outcomes are preserved in RESEARCH_TOOL_LOG_001.json.

READ_LEDGER_001.json gives the actual reads, hashes, carrying sections,
and limits. No forbidden memory/search-service call was made, no native
memory success is asserted, and no old file, control state, Git/Goal,
service, model role, or environment setting was changed.
