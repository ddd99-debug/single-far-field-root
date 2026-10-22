# C1: flux-completed correction of the actual inner-source trace

Status: author construction argument, NOT a native fact and NOT an exact
counterexample. No fact_submit is authorized in this round. The candidate
correction theorem below is conditional on a complete analytic inverse and
quantitative bounds which are not supplied by a finite matrix. Its purpose is
to carry the direct construction beyond a restatement of the two-wall map,
identify one exactly paid compatibility, and expose the first unpaid estimate.

## 1. Fixed physical problem and normalization

Fix k>0 and d in S^1 before selecting the obstacles. Choose O in SO(2) with
O e_1=d. If a pair D_0,Omega_0 and its actual total field U_0 solve the
coefficient-one problem at k=1,d=e_1, define

    D=k^{-1}O D_0, Omega=k^{-1}O Omega_0,
    U(x)=U_0(k O^T x), s(x)=s_0(k O^T x).

Then (Delta_x+k^2)U=0, its incident term is exactly exp(ik d.x), and
sqrt(r)(partial_r s-ik s)->0 follows from the same condition at radius kr.
For the REQUIRED convention F(theta)=lim sqrt(r)e^{-ikr}s(r theta),

    F(theta;d,k)=k^{-1/2} F_0(O^T theta;e_1,1).                 (1)

Indeed the factor sqrt(r) equals k^{-1/2}sqrt(kr). A translation x_0, if
used, changes U to exp(ik d.x_0)U_0(k O^T(x-x_0)) and changes the right
side of (1) by exp(ik(d-theta).x_0); the incident coefficient stays one.
Lengths and positive separation scale by k^{-1}, normals rotate by O,
normal derivatives scale by k (and the stated translation phase), and all
Jordan, connectedness and one-sided smoothness properties are preserved.
No change of illumination or of complex phase data is made.

For the remainder k=1,d=e_1, p(x)=exp(ix_1). Let Gamma bound D and Sigma
bound Omega, with closure(D) contained in Omega. Both are complete smooth
Jordan curves. The normals nu_D and nu_Omega point out of their respective
bounded interiors. Let U_D=p+s_D be the ACTUAL complete exterior solution,
and write

    Phi=U_D|Sigma, q_D=partial_nu_D U_D,
    q_tilde=partial_nu_Omega U_D|Sigma.

In particular q_tilde is not the separately solved actual q_Omega off a
root. Phi=0 makes the restriction of s_D to G_Omega the unique outgoing
scattered field for Omega, so F_D=F_Omega in every direction. Positive
separation makes the two obstacles different. All modes are retained.

## 2. The full actual-source operator and its derivative

Use Phi_1(x,y)=(i/4)H_0^(1)(|x-y|), for which (Delta+1)Phi_1=-delta.
Let V be its boundary single layer, K' the average target-normal derivative,
and K the average source-normal double layer, all with positive arclength.
The actual current is the unique solution of

    A_D q_D=(partial_nu_D-i)p,
    A_D=(1/2)I+K'_D-iV_D,     U_D=p-S_D q_D.                 (2)

The jump convention is partial_nu^+ S=-q/2+K'q and
partial_nu^- S=q/2+K'q. To check the converse, set v=p-Sq in D. Equation
(2) gives partial_nu v=i v on Gamma. The imaginary part of its interior
Green identity gives integral_Gamma |v|^2=0. Thus v and its normal trace
are zero; Cauchy continuation makes v zero in D. The exterior trace of
p-Sq is consequently zero. Exterior outgoing uniqueness and the jump
then identify q as its actual normal derivative. The same reasoning for
the homogeneous equation, with Fredholmness of the smooth-wall compact
perturbation of I/2, gives the inverse. No annular or interior Dirichlet
nonresonance is imposed.

For a real vector displacement V_1 on Gamma let h_1=V_1.nu_D. The Euler
derivative v of the full total field is outgoing, solves (Delta+1)v=0 in
G_D, and has boundary value

    v|Gamma=-h_1 q_D.                                      (3)

This follows by differentiating the complete zero boundary condition and
the pulled-back Helmholtz equation; the Euler derivative subtracts V_1.grad U
from the material derivative, leaving the constant-coefficient equation.
The incident field is fixed, so its Euler derivative is zero. One can also
differentiate the bounded inverse in (2), retaining BOTH the operator and
right-side derivatives. For a smooth finite family, invertibility persists
by the inverse identity; Taylor differentiation is then legitimate on fixed
collars separated from the moving inner wall. This is the same mechanism
as Kirsch (1993), Theorem 2.1; the primary proof uses a fixed-domain
variational formulation. The present two-dimensional layer/jump formulas
are explicit and no three-dimensional kernel is substituted.

Let E_D f denote the trace on Sigma of the complete outgoing solution
with boundary value f on Gamma. For an outer displacement V_2 one gets

    D Phi[V_1,V_2]=-E_D(h_1 q_D)+V_2.grad U_D|Sigma.          (4)

In a normal graph chart the second term is h_2 q_tilde. In a radial graph
chart X_2(theta)=c_2+r_2(theta)e(theta), varying r_2 by a real a_2 gives

    a_2 e.grad U_D
      =a_2[(e.nu_Omega)q_tilde+(e.tau)partial_s Phi].        (5)

The tangential term in (5) is present off a root. Similarly h_1 for an
inner radial variation a_1 is a_1(e.nu_D), because U_D is already zero
on the inner wall. Omitting either the full outgoing term in (4) or the
off-root tangential term in (5) changes the map being differentiated.

For actual computation of (3), use the complete outgoing ansatz

    v=(D_D-iS_D)mu,
    [(1/2)I+K_D-iV_D]mu=-h_1 q_D.                          (6)

If this exterior combined field is zero, its interior value is -mu and
its interior normal derivative equals i times that value. The preceding
impedance argument forces mu=0. Fredholmness then gives the full inverse.

## 3. Which historical linear obstruction transfers

For any fixed legal pair, W=U_D-U_Omega is outgoing outside Omega, with
boundary value Phi. Its exterior Dirichlet-to-Neumann map therefore gives

    q_tilde-q_Omega=Lambda_Omega^+ Phi.                     (7)

R014's reviewed radius-2/radius-6 phase operator uses q_6 from the actual
OUTER scattering problem. At that nonroot its equation is not the normal
version of (4), whose outer coefficient is q_tilde. The difference is the
full nonlocal term h_2 Lambda_Omega^+ Phi. At a root the two coefficients
coincide. Changing from the far-field difference to its near-field trace
therefore changes a Newton equation off a root without altering the roots;
it does not invalidate R014's exact certificate in its stated norm.

The newly probed geometry also changes the seed and permits independent
real modes on BOTH walls. It is not the old real-even circle space or
C001's fixed-inner/two-outer-parameter family. No complete annular kernel
is replaced by a chosen doublet. No common reversing isometry is imposed.
These changes remove applicability of those particular screens; they do
not establish existence, a new index, or payment of the remaining cokernel.

## 4. Exact nonlinear payment of one real compatibility direction

Use any fixed 2pi-periodic parameter theta on Sigma_h and put

    phi(h)(theta)=U_(D_h)(X_2(h,theta)),
    b(h)(theta)=|partial_theta X_2(h,theta)|
                     partial_nu_(Omega_h) U_(D_h)(X_2(h,theta)).

Here b is a conormal DENSITY, not just a normal derivative. The complete
annulus Omega_h\closure(D_h) has boundary orientations nu_Omega and
-nu_D. Its Green identity, with U=0 on the complete inner wall, gives

    Im integral_0^{2pi} conjugate(phi(h)) b(h) dtheta=0.    (8)

This holds for every legal pair, not only an equal-data pair. The omitted
inner contribution is zero because its Dirichlet trace is zero, not because
its actual current is frozen. There is no uncontrolled infinity term.

Fix a reference b_0=b(0) which is not identically zero. Write
    B_0=integral |b_0|^2 dtheta,
    ell_0(f)=Im integral conjugate(b_0)f dtheta,
    P_0 f=f-i b_0 ell_0(f)/B_0,
    g(h)=Re integral conjugate(b_0)b(h) dtheta.
P_0 is a bounded REAL linear projection on any analytic Fourier space
containing b_0, with kernel span_R{i b_0}. It does not divide by b_0 at
any point and allows every real or complex normal zero of b_0.

Assume g(h)>0 on the chosen geometric neighborhood. Then

              P_0 phi(h)=0  if and only if  phi(h)=0.      (9)

For proof, P_0 phi=0 means phi=i t b_0 for one real scalar t. Inserting
this into (8) gives -t g(h)=0, so t=0. More quantitatively, set r=P_0 phi.
Writing phi=r+i t b_0, equation (8) gives exactly

    t=Im integral conjugate(r)b(h) dtheta / g(h).           (10)

Consequently in an analytic norm ||.||_Y which continuously embeds in
L2, the entire residual satisfies

    ||phi||_Y <= ||r||_Y
             + ||b_0||_Y ||b(h)||_L2 ||r||_L2 / g(h).       (11)

Thus it is sufficient to solve the projected equation, provided the pairing
margin remains positive. This is an exact conservation completion of one
scalar equation, not a freely chosen incident coefficient and not a claim
that the entire cokernel is one-dimensional. At a genuine root h_*,
differentiating (8) gives

    Im integral conjugate(D phi(h_*)v)b(h_*) dtheta=0,      (12)

so an ordinary onto derivative into all complex traces is the wrong target.
All additional compatibility directions still need actual geometric controls.

## 5. A sufficient full correction certificate

The following is a CONDITIONAL certificate, with its analytic hypotheses
stated rather than silently supplied by a numerical Jacobian. Let X be a
real Banach space of analytic pairs of shape functions on a positive-width
strip, continuously embedded in C2, with a closed chosen subspace X_0.
Let Y be a real Banach space of complex analytic outer traces, continuously
embedded in L2 and containing b_0. Put Y_0=P_0Y and Psi=P_0 phi.
Suppose a closed ball ||h||_X<=r in X_0 consists of legal positively
separated pairs, phi and b are continuously differentiable there, Psi is
twice continuously differentiable, and the following COMPLETE estimates hold:

    g(h)>=g_*>0;
    A=D Psi(0)|X_0 : X_0 -> Y_0 is a bounded isomorphism;
    B=A^{-1}, ||B||<=M, ||B Psi(0)||_X<=eta;
    ||D Psi(h)-D Psi(h')||_(X_0->Y_0)<=L||h-h'||_X.          (13)

If

    eta+(M L/2)r^2 <= r,       M L r < 1,                  (14)

there is an exact root in the ball. Indeed

    T(h)=-B Psi(0)-B[Psi(h)-Psi(0)-Ah]

maps the ball to itself by the integral Taylor formula and is a contraction
with constant M L r. Completeness gives a fixed point h, and the exact
isomorphism implies Psi(h)=0. Equation (9) gives phi(h)=0. Section 1 then
gives the original full far-field equality and every geometric and source
normalization requirement. This proof uses all Fourier modes in (13).

For example eta<=r/2 and M L r<=1/2 suffice. If a parameterization has
common-translation tangent kernel at a root, X_0 must actually fix that
gauge or select an injective complement; deleting two convenient discrete
columns is not itself a proof of this. Other kernels and cokernels must be
treated explicitly. No such X_0 or full B has yet been certified here.

One route to a COMPLETE L bound retains the full inverse in (2). On fixed
analytic spaces, if ||A(h)^{-1}||<=C_A, ||b_D(h)||<=c_0,
||D^j A||<=a_j and ||D^j b_D||<=c_j for j=1,2, then

    Q_0=C_A c_0,
    Q_1=C_A(c_1+a_1 Q_0),
    Q_2=C_A(c_2+a_2 Q_0+2a_1 Q_1)                         (15)

bound q, Dq, D2q. If C(h) is the COMPLETE inner single layer evaluated
on the moving outer wall and ||D^j C||<=s_j, then

    ||D2 phi|| <= ||D2 p_outer||+s_2 Q_0+2s_1 Q_1+s_0 Q_2. (16)

The arclength, normal, phase, kernel and evaluation derivatives all occur
in these quantities. Analytic-width losses in (15)-(16) must be explicitly
paid; they are not asserted finite with zero loss on an arbitrary norm.

## 6. Positive width and the first full-tail obligation

For concentric circles a<b the full outgoing trace transfer is exactly

    (E f)_n=H_|n|^(1)(b)/H_|n|^(1)(a) f_n, n in Z.        (17)

For large fixed a,b and |n|->infinity, its leading exponential factor is
(a/b)^|n|. An unweighted finite inverse therefore gives no uniform inverse
on the analytic function space. One must conjugate using the actual annular
modulus/width gain, retain all low modes, and verify the full real phase
operator. This is the useful C093--C095 architecture: geometric controls,
fixed spaces after modulus conjugation, actual outgoing transfer, nonlinear
flux completion, and a positive remaining strip. The old spherical exponents,
two special controls and axisymmetric inverse do not supply this planar inverse.

For clarity, an applicable block certificate would act on the COMPLETE
projected derivative after the necessary exact conjugation. Split its
domain and target by low Fourier projections, write

    A=[[A_LL,A_LH],[A_HL,A_HH]],

and provide an explicit high-mode isomorphism T_H with

    ||T_H^{-1}(A_HH-T_H)|| <= epsilon_H <1.                (18)

Then ||A_HH^{-1}|| <= ||T_H^{-1}||/(1-epsilon_H). The low Schur complement
S_L=A_LL-A_LH A_HH^{-1}A_HL must have its true inverse enclosed, and the
cross blocks must have complete norm bounds. A finite A_LL singular value
does not prove (18), nor does it justify dropping its Schur correction.
R014's verified real cokernel warns that such a certificate can fail even
when the complex outgoing transfer in (17) is an isomorphism in its own
correctly weighted spaces. The fixed-source real problem is essential.

The first unpaid construction estimate is (13)'s complete analytic inverse,
in particular (18) and the resulting real Schur compatibility. Neither the
scalar flux identity nor the finite probe below pays it. After that one
still needs eta and L small enough for (14), a positive strip width, and a
geometry radius that keeps positive separation. No near-root is claimed.

## 7. Bounded finite probe and exact finite geometry

The underlying continuous problem uses actual source equation (2), outgoing
derivative equation (6), and the radial derivative (5). The exploratory
discretization uses full Hankel kernels with logarithmic product integration.
It changes independent finite real Fourier coefficients on both walls.
The supplied script records disk calibration, actual-source finite-difference
checks, flux, projected and complete residuals, finite singular values,
whole-angle coefficient geometry bounds, and recomputation of the SAME seed
and endpoint at two quadrature sizes. All numerical observations are
DISCOVERY ONLY. A complete continuum residual, analytic inverse and tail
certificate remain separate obligations.

The specified starting pair is

    c_1=(0,0), c_2=(1/2,0),
    r_1=2+.18 cos(2theta)+.12 sin(3theta)+.08 cos(5theta),
    r_2=6+.24 sin(2theta)+.18 cos(3theta)+.10 sin(5theta).

Each wall is X_j=c_j+r_j e(theta). The inner controls are the constant
and both sine/cosine modes 2 through 6. The outer controls are the constant
and both sine/cosine modes 1 through 6: 24 real parameters in total. The
absent inner first harmonics are a restriction of this exploratory family,
not a claimed exact gauge slice for the complete problem. This restriction
must be reconsidered in a full inverse. No modes of the FIELD are removed
in defining the underlying continuous problem.

This seed has no common Euclidean isometry reversing e_1. Here is an
exact check, avoiding a genericity assertion. A reversing orthogonal map
in the plane is either -I or diag(-1,1). A common half turn forces equal
centroids; a common reversing reflection forces equal x-centroids. For a
radial domain with radius r and center c,

    centroid_x=c_x+[(r^3)_1+(r^3)_(-1)]/[3(r^2)_0],

where the subscripts are complex Fourier coefficients. Direct expansion
of the displayed finite radii gives

    centroid_(1),x=.08(.18^2-.12^2)/
                      [4(4+(.18^2+.12^2+.08^2)/2)],
    centroid_(2),x=1/2-.18(.24^2)/
                      [4(36+(.24^2+.18^2+.10^2)/2)].

The first lies in (0,1/1000), the second in (499/1000,1/2).
Thus they differ. Isometries preserving a bounded set fix its centroid,
which proves the claim. This checks the SEED only; the algorithm does not
impose a symmetry on subsequent curves, and no later absence-of-symmetry
claim is needed for the finite evidence. No rank-two hypothesis is imposed.

Write each finite radius as its constant coefficient minus/plus the sum
of absolute values of its remaining coefficients to bound its minimum
and maximum. Initially these give

    r_(1),min>=81/50, r_(1),max<=119/50,
    r_(2),min>=137/25,
    dist(Gamma,Sigma)>=137/25-119/50-1/2=13/5.

At the last accepted endpoint, interpret the printed decimal coefficients
in computation/max_C1_probe_audit.json as exact rational numbers. The
same direct sums give

    r_(1),min >= 152341306776140941/200000000000000000 > .76,
    r_(1),max <= 588593488313076939/200000000000000000,
    r_(2),min >= 25492192835126012387/5000000000000000000,
    dist(Gamma,Sigma) >= 517334726706193057/312500000000000000 > 1.65.

For completeness, every radial interior with r>0 is nonempty, open,
bounded and path connected by radial segments from its center. Different
angles give different noncentral boundary points, and |X'|^2=r^2+r'^2>0,
so the complete boundary is an embedded analytic Jordan curve. It has a
one-sided smooth collar by its regular embedded parameterization. The
entire exterior is connected by outward radial paths to a sufficiently
large common circle. Since every inner point has distance at most
r_(1),max+1/2 from c_2, the positive difference above puts closure(D)
strictly inside Omega and bounds all interwall distances. Along the
straight interpolation between seed and endpoint coefficients, the
minimum-radius lower bounds and the gap lower bound are concave functions
of the coefficients. They stay above the smaller endpoint bound. Thus this
complete interpolating path has r_1>.76 and separation>1.65. This proves
finite geometry, not scattering equality. The floating computation and
the exact decimal geometry differ by rounding at the printed precision;
no scattering-error claim is made for that difference.

The source solve was recomputed after every accepted change and every
line-search trial. The derivative solve used (6), and radial motion used
(5). Eight steps were allowed, four were accepted, and the fifth met the
preassigned conservative minimum-radius safeguard. The following norms
use dtheta, not physical arclength; q_tilde is weighted by arclength in b.

| diagnostic | seed | final accepted endpoint |
|---|---:|---:|
| complete trace L2 norm | 2.2065341992324674 | 2.1343319467735546 |
| fixed flux-projected trace L2 norm | 2.2065341992324674 | 2.1341937784174703 |
| g(h)/B_0 | 1 | 0.9817490592278856 |
| finite least-squares unmatched residual | 0.6983061042719143 | 0.6818163022170901 |
| unscaled finite inner coefficient l1 correction | 26.210419888334943 | 53.790758108848365 |
| unscaled finite outer coefficient l1 correction | 10.520739414777058 | 13.720808547971723 |
| smallest singular value, stated C2-weighted 24-column matrix | .0017159080298397333 | .0010864848426871171 |

The singular values use column weights 1+n^2 and real L2(dtheta) rows.
All 24 columns survived the prescribed relative cutoff 1e-7. The trust
step limited the maximum of the two coefficient l1 changes to .35 and
tested lengths 1,1/2,1/4,1/8. These numbers explain the small finite progress:
the unconstrained linear correction was far outside the local geometric
budget and still did not solve the finite overdetermined equation.

The SAME seed and endpoint were recomputed at 192 and 384 quadrature
nodes, with matching printed trace norms and flux around 1e-15. Disk
calibration gave current error 4.1e-15 and outgoing-response error 8.4e-16;
whole-source central differences for one inner and one outer coordinate
agreed with (4)-(6) to relative L2 error below 5.0e-11. These are binary64
diagnostics. Node residuals, resolution agreement and sampled flux do not
enclose the complete source error or the complete continuum derivative.

Artifacts:

    computation/max_C1_full_source_probe.py
    computation/max_C1_full_source_probe/result.json
    computation/max_C1_full_source_probe/endpoint_arrays.npz
    computation/max_C1_probe_audit.py
    computation/max_C1_probe_audit.json

The seed is not a certified near-root. The displayed l1 corrections are
not lower bounds over the infinite-dimensional shape family. This failed
small-step diagnostic excludes no exact counterexample in this family or
in the original class. No further high-resolution certification of this
large-residual endpoint is justified by these data alone.

## 8. Dependency and evidence ledger

Native d485c004149d13c6 is a countercheck against falsely excluding all
closed nodal walls: its correlated real multiwave input is explicitly NOT
the present input. It is not used as a one-plane seed. Native f5e1683a4b201c5b
supplies previously completed high-frequency actual-source approximations,
not a root or a full real shape inverse; it is not used to pay (13).
Native f6548348a72fbee7 was checked for existing off-root identities; its
pressure reduction does not assert the construction certificate above.

Historical R014 C003/C004/P005/P006 retain their exact nonroot linear
cokernel and replay status. R017 C001 supplies the explicit nonsymmetric
shear, exact source equations and failed finite decline diagnostic, not
the inverse here. R017 reverse-isometry results retain their full-multiplicity
scope. C093--C095 retain their original three-dimensional reviewed scopes;
only their architecture is used as guidance, not as a native planar premise.

Kirsch, The domain derivative and two applications in inverse scattering
theory, Inverse Problems 9 (1993), Theorem 2.1, was read in the project-local
primary PDF text, statement and fixed-domain proof. It states the outgoing
boundary problem (3) for N=2,3; its printed proof specializes N=3. The
two-dimensional formulas (2),(4)--(6) are retained explicitly above. The
arXiv theorem search for this precise statement returned irrelevant elastic
and layer-potential results, not a new source that pays any missing bound.

Every new assertion above remains an author derivation pending the native
gate. This document does not use a global-memory finding as a verified brick.

## 9. Exact Fourier-tail reduction for the changed trace coefficient

The general desmoothing/symbol mechanism is ALREADY present in historical
R014 C003 (3.6)-(3.9) and C004 (4.5)-(4.10). It is not new here. The
specific additional diagnostic replaces q_6 by the moving-trace normal
q_tilde from (7), so it tests the actual Phi derivative. The following
convolution derivation states the full tail needed for this use, without
treating its symbol as an inverse.

Fix circles a<b, put rho=a/b, ell=log(b/a), t_n=H_|n|^(1)(b)/H_|n|^(1)(a),
and P e_n=rho^|n| e_n for e_n(theta)=exp(in theta). Let f=q_a and let g
be either q_b or q_tilde on r=b. Their coefficients are exactly

    f_n=-2i i^|n|/[pi a H_|n|^(1)(a)],
    (q_b)_n=-2i i^|n|/[pi b H_|n|^(1)(b)],
    (q_tilde)_n=i^|n|[J_|n|'(b)
                       -J_|n|(a)H_|n|^(1)'(b)/H_|n|^(1)(a)]. (19)

Define the holomorphic conjugate f#(z)=conjugate(f(conjugate(z))) and
similarly g#. Thus (f#)_n=conjugate(f_(-n)); for these even circle functions
it also equals conjugate(f_n). On real h the full phase operator is

    L h=P^{-1} Im(conjugate(g)E(fh))
       =(2i)^(-1)P^{-1}[M_(g#) E M_f-M_g Ebar M_(f#)]h,      (20)

where Ebar has multipliers conjugate(t_n). This is a real operator; the
second expression gives its complexification without losing real conjugacy.

Let Pi_+ and Pi_- select strictly positive and negative Fourier modes and
define

    a_+(theta)=[g#(theta-i ell)f(theta)
                        -g(theta-i ell)f#(theta)]/(2i),
    a_-(theta)=[g#(theta+i ell)f(theta)
                        -g(theta+i ell)f#(theta)]/(2i),
    H=M_(a_+)Pi_+ + M_(a_-)Pi_- .                          (21)

On the real circle a_-=conjugate(a_+). Both frequency signs are required.
Here is a direct COMPLETE tail estimate, in normalized L2 or its Fourier
ell2 representation. Write

    d_n=t_n/rho^|n|-1,
    D_*=sup_n |d_n|, D_N=sup_(|n|>N/2)|d_n|,
    A_f=sum_j |f_j|, A_g=sum_j exp(ell|j|)|g_j|,
    R_f(N)=sum_(|j|>=N/2)|f_j|,
    R_g(N)=sum_(|j|>=N/2)exp(ell|j|)|g_j|,

with harmless floor/ceiling adjustments, and let Q_N select |n|>N.
Then, provided these displayed quantities are finite,

    ||(L-H)Q_N|| <= A_g A_f D_N
                     +(D_*+2) A_g R_f(N)+2 A_f R_g(N).     (22)

Proof: consider first P^{-1} M_(g#) E M_f. An input mode n passes through
the f coefficient beta to intermediate j=n+beta, then through the g#
coefficient alpha to m=j+alpha. Its scalar weight is

    rho^(|j|-|m|)(1+d_j),
    |rho^(|j|-|m|)|<=exp(ell|alpha|).

For |n|>N, if |beta|<N/2 and |alpha|<N/2, j and m have the sign of n.
Replacing 1+d_j by 1 therefore gives exactly the coefficient from
g#(theta-i ell)f for positive n and g#(theta+i ell)f for negative n.
For the d_j error, the |beta|<N/2 terms cost at most A_g A_f D_N;
the remaining terms cost at most D_* A_g R_f(N). Failure of either sign
test costs at most twice the corresponding convolution majorant,
2 A_g R_f(N)+2 A_f R_g(N). Each is an ell1 kernel estimate and hence
an ell2 operator bound by Young's inequality. The other term of (20)
has exactly the same estimates, since conjugation preserves the weighted
coefficient sums and |conjugate(t_n)/rho^|n|-1|=|d_n|. The prefactor 1/2
cancels the sum of the two bounds. This proves (22), including all output
modes, not only a finite high-by-high diagonal block.

For fixed a,b, the fixed-argument Bessel series show
t_n/rho^|n|=1+O(1/|n|), and (19) has factorial coefficient decay. One can
also simply retain these as explicit computable hypotheses of (22).
Consequently its bound tends to zero once those series bounds are paid:
L-H is compact. In a positive-width weighted norm the same convolution
proof inserts its exponential weights in A_f,A_g,R_f,R_g; the shifted
symbol and every weight must be adjusted consistently. Equation (22)
alone is not a positive-width right inverse.

The bounded symbol diagnostic uses a=2,b=6 and compares 48 modes/2048
angles with 72 modes/4096 angles. The historically known actual-outer
symbol has sampled winding 6 and sampled minimum modulus 4.5840882282.
For the CHANGED moving-trace coefficient, the corresponding sampled
winding is 5 and the sampled minimum modulus is .4397259809. Both are
stable under this refinement. These are numerical observations ONLY:
no continuous nonvanishing, winding, index or cokernel dimension is
certified by them. The 6 observation exactly reproduces C003's diagnostic
and is not credited as new mathematics. The 5 observation warns against
assuming that the changed trace map has removed all compatibility costs.

The two artifacts are computation/max_C1_circle_symbol.py and
computation/max_C1_circle_symbol.json. No radius or shape sweep was run.

Crucially, historical C004 already showed why the raw bound before source
preconditioning is too large: its actual-outer comparison was >25000.
The useful next step is its positive replacement mechanism: remove the
FULL Laurent source symbol first, then bound the commutator using the
discrete O(n^-2) transfer difference, and assemble the complete low Schur
block. Do not repeat an unfactored O(n^-1) estimate or certify more sample
angles at this far-from-root endpoint.

## 10. Exact next construction obligation

The finite probe changes the geometry and controls and the actual-map
normal coefficient, but supplies no candidate satisfying (13)-(14).
One exact scalar compatibility has been paid by (8)-(11). The first
remaining construction obligation is to produce, for a viable fixed-source
seed, the actual modulus-conjugated real derivative and a full parametrix
with all finite compatibility directions exposed. A convenient quantitative
target, after the compatible subspace and any genuine kernel have been
specified, is

    ||B A-I_(X_0)|| <= z <1,
    ||A B-I_(Y_0)|| <= w <1,
    ||B Psi(0)|| + (||B|| L/2) r^2 <= (1-z)r,
    ||B|| L r <1-z.                                        (23)

One may instead use the exact-isomorphism formulation (13)-(14). The
right error bound is indispensable: a left parametrix alone can coexist
with the R014 cokernel. Indeed the first bound makes A injective and
the second makes A onto. Its exact inverse is (BA)^{-1}B, with norm at
most ||B||/(1-z), and its applied residual has norm at most
||B Psi(0)||/(1-z). Thus the last two inequalities imply (14).

In a Lyapunov--Schmidt alternative with a nonzero finite cokernel, the
remaining finite equations must be written for the SAME actual source
and solved nonlinearly by admissible geometry. Adding more first-order
shape directions inside a domain already containing all real shapes
cannot pay a genuine cokernel by definition. A finite set of incident
controls from C093 cannot be imported into this fixed-input problem.
The C3 seed architecture may supply a new appropriate base point; its
advice will require the same complete physical-source checks here.

Recommended continuation: retain the actual-source evaluator and flux
completion, replace the unsuccessful small correction near the displayed
seed by a phase-preconditioned compatibility calculation at a candidate
with a credible finite reduced zero. Then certify the full tail and (14)
at that candidate. The present data justify no exact root, no nonlinear
exclusion of this family, and no general uniqueness conclusion.
