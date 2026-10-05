# Complete actual real remainder: a quantitative row-tail estimate

AUTHOR_RESEARCH. This is an analytic estimate at the prescribed actual C111
state. It is not a newly certified inverse, section, continuation interval,
or original-plane result. No numerical value of a state constant or cutoff
is asserted. The constants below are defined by actual complete coefficients
and forward bounds; the finite-core inequality in section 8 remains unpaid.

## 1. Exact statement and dependencies

Fix the positive C111 graph, t0=tau/4, lambda0=lambda_+(t0), its actual
centered geometry and recovered z0, and c=0. Write Q=Q0, D=log(1/Q),
p=1/4. Fix sigma>0 and H=sigma+D strictly inside the actual retained
meridian/normal domain. Choose eta>0 and a short *fluid* collar delta>0
so that all multiplier ellipses used below have additional margin and
H+3eta+2delta lies inside the retained geometry domain. This chooses
spaces at the SAME state; it neither changes t0 nor shrinks the definition
of OLD SECTION. The strict old forward neighborhood permits a sufficiently
short collar at this fixed state. C109's substantially longer far-level
hypotheses are not assumed to follow and are not needed here.

Let a,b,R,S,m,c0,E,K^+,K^- be the actual quantities in 001, with

    aR=R a, aI=S a, U=M_1^(-1/2), V=M_Q^(1/2),
    m=(S b)/(R b), c0=v alpha/gamma,
    K^+-=sqrt(Q) I+R^+-.

All scalar functions have their actual centered source and geometry.
The only reciprocal phase denominator is bR=R b. It is nonzero on the
whole used outer ellipse by the old chart, with a positive reserve.
The C108 short-collar proof gives R^+-:A_sigma^p -> A_sigma^(p+1)
bounded. Its entire proof, not a review label, is a dependency here.
Sections 2–3 recall the exact source of that bound.

On coefficient space put

    W_tau f={exp(tau n)(n+1)^p f_n},
    H0=l2(N0), H1={x: sum (n+1)^2 |x_n|^2<infinity}.

Let B_S be the full shifted real shape high operator, with the ORIGINAL
Legendre row denominators D_n(Q,u0), including every degree. Let Ltilde_S
be its complete real augmentation with the actual two source columns,
and physical rows1,2, ordered (high,low1,low2). Define the complete symbol

    mu_tau(z)=(exp(tau)z+exp(-tau)z^(-1))/2,
    a_sym(z)=c0 Q U(mu_H(z)) V(mu_sigma(z))
       *[aI(mu_sigma(z))-m(mu_H(z))aR(mu_sigma(z))],
    d_inf=(5v/16)(alpha qbar^3-beta),
    r_inf=Q^2 exp(-3sigma)/d_inf,
    Lambda(z)=r_inf z^(-3) a_sym(z).                    (2.1)

The estimate proved here is

    W_sigma B_S W_sigma^(-1)=T_Lambda+K_B,
    ||K_B x||_H1 <= C_B(S0,sigma,eta,delta)||x||_H0.    (2.2)

The complete augmented version, identifying its two finite coordinates
with R2 in domain and range, is

    Lcal_S=diag(T_Lambda,-I_R2)+Kcal_S,
    ||Kcal_S x||_(H1 x R2) <= C_aug ||x||_(H0 x R2).    (2.3)

In particular, if Pi_N keeps high coordinates0,...,N-1 AND both finite
coordinates, and Q_N=I-Pi_N, then

    ||Q_N Kcal_S|| <= C_aug/(N+1).                    (2.4)

Every constant is a finite expression in actual scalar multiplier norms,
the actual short-collar forward bound and complete radial normalizers,
as specified below. No MC epsilon_seed<1/2 bound on the *real shape
operator difference* is used in deriving (2.2)–(2.4). Existence of this
particular state and of the forward collar still comes from the old
domain. These estimates alone certify no state outside it.

Dependencies at the mathematical scopes actually used:

* C105 PROOF Parts I, III–V, VII: the complete actual domains, reflected
  slots, physical forward solvers, full normal/control bounds, and exact
  row coordinates; not its arc-selection theorem or old local step.
* C095 analytic foundations: radial series, physical variational problem,
  whole outgoing DtN, regular gauge/poles, all-mode multipliers and exact
  Green kernels; its actual real projection, flux and Laurent formulas.
* C095 infinite_inverse: explicit normalizers and all-degree radial
  asymptotics. The old numerical contraction is NOT a new estimate here.
* C108 H_OPERATOR_DERIVATION, sections1–5: actual short-collar gain and
  ordered real product. Its obsolete centered x3-z row is excluded.
* C111 packet001 and center repair007: the specified state, complete
  source, exact centering and correct x3 moment.

No imported public theorem, historical verdict, or independent-review
label is used as a premise. The coefficient proof below supplies the
additional quantitative gain beyond the prior compactness assertion.

## 2. The short collar and its actual constants

Put sA=log Q and extend the actual real fluid foliation a short distance
to s=delta. Rescale Phi_c(w)=Phi(exp(delta)w), Q_c=Q exp(-delta).
For sufficiently small delta the old *strict* forward bounds persist at
the fixed S0 on the chosen smaller angular domains. This follows by
continuity of the finitely differentiated coefficients, low radial
denominators and actual variational inverse in their normalized spaces;
the entire radial tail is uniform on the resulting compact radii.
There is no new material wall, no new zero boundary, and no evaluation
of B's exterior field inside B. The field is always A's actual exterior
solution. The incoming slot is its coefficient reflection.

For gauged inner datum h and y(s)=exp(s/2)sqrt(M_(exp s))w(X_(exp s)),
write the actual bound on the complete increasing-width space as

    sup_(sA<=s<=delta)||y(s)||_(H+s,p) <= C_col ||h||_(sigma,p).

Let M_V bound multiplication by the actual gauge potential

    Vpot(s)=exp(2s)(J-b_seed^2)+(J/M^2-1)/(4(1-mu^2))

on these spaces. Its polar singularities are removable by the exact
even pole expansions of the meridian gauge. Let C_out bound the actual
outer gauged conormal difference at s=delta from A_(H+delta)^p to
A_(H+delta)^(p-1), with its actual surface density. C095's correct r=0
signature is enough; no false zero-order DtN estimate is used.

The exact inner-zero/outer-outgoing spherical Green kernel satisfies

    |G_l(s,s')| <= C_G/(l+1) exp(-(l+1/2)|s-s'|),
    |Z_l(0)| <= C_Z/(l+1) exp(-(l+1/2)delta).

At s=0, after Q^-N, multiplication of the volume estimate by l+1 gives
the factors exp(s'/2) for s'<=0 and exp(-(2l+1/2)s') for s'>=0.
They are integrable on [sA,delta]. The boundary term, whose input has
order p-1 and desired output order p+1, has bound

    C_Z sup_(l>=0) (l+1)exp(-(2l+1/2)delta) C_out C_col.

Finally the normalized direct radial lift has diagonal
Q^(-l-1/2)H_l(b_seed)/H_l(b_seed Q)=sqrt(Q)+O((l+1)^(-1)).
The complete radial series prove this estimate with a finite supremum
C_rad, including the finite low degrees with nonzero Hankel denominators.
Consequently an admissible actual complete bound is

    C_K = C_rad
      + C_G (D+delta) exp(delta/2) M_V C_col
      + C_Z sup_l[(l+1)exp(-(2l+1/2)delta)] C_out C_col.  (2.5)

Use the larger of the two reflected constants. The reflection is an
isometry at this real geometry. This proves the gain needed below in
the SAME angular width. Its proof has no physical mode cutoff.

## 3. Exact real product before any asymptotic simplification

Write C_Q(f)=Q^-N M_f Q^N. Directly substituting the two reflected slots
and the regular gauge gives

    Q^-N A_S = c0 sqrt(Q)/(2iv) [
       C_Q((1+m zeta#)U) K^+ M_(V a)
      -C_Q((1+m zeta)U) K^- M_(V a#)].                 (2.6)

Inserting K^+-=sqrt(Q)I+R^+- gives EXACTLY

    c0 Q [C_Q(U)M_(V aI)-C_Q(m U)M_(V aR)] + Rprop.   (2.7)

There has been no replacement of C_Q(f) by M_f and no division by a
complex normal. If M_(tau,s)(f) denotes any valid complete multiplier
norm on A_tau^s, then

    C_prop=|c0|sqrt(Q)/(2v) * C_K * [
       M_(H,p+1)((1+m zeta#)U) M_(sigma,p)(V a)
      +M_(H,p+1)((1+m zeta)U) M_(sigma,p)(V a#)]        (2.8)

bounds W_sigma Rprop W_sigma^-1:H0->H1. Output multipliers use H,
including the extra polynomial order, because

    W_sigma C_Q(f) W_sigma^-1=W_H M_f W_H^-1.

This exact identity holds on H1 as well, where W uses polynomial order
p+1. It is why a bounded multiplier after the gain preserves that gain.

For concreteness an available complete scalar bound is the convergent sum

    M_(tau,s)(f) <= sum_(j>=0) |f_j^P|(2j+1)(j+1)^|s| exp(tau j),

where f_j^P are the unnormalized Legendre coefficients. Multiplication
by P_j has bandwidth j and each normalized entry has modulus<=1;
conjugating the weights gives the displayed Schur row/column majorant.
The actual spare ellipse implies convergence of this sum. It is a
bound on ALL entries, not on a truncated multiplication matrix.

## 4. Quantitative Legendre-to-Toeplitz remainder

Here is the additional coefficient argument. It is stated for a scalar
f holomorphic on an ellipse strictly larger than E_tau; all actual
functions used in (2.7) meet this condition at the paid widths.

Let S_+ be the unilateral forward shift and put

    J0_tau=(exp(tau)S_+ + exp(-tau)S_+*)/2,
    J_tau=W_tau M_mu W_tau^-1.

The exact Legendre Jacobi coefficient is

    a_n=(n+1)/sqrt((2n+1)(2n+3)).

The upper/lower shift coefficients of J_tau are
a_n exp(tau)((n+2)/(n+1))^p and
a_n exp(-tau)((n+1)/(n+2))^p. Hence

    C_J(tau,p)=sup_n (n+2)|exp(tau)[a_n((n+2)/(n+1))^p-1/2]|
       +sup_n (n+1)|exp(-tau)[a_n((n+1)/(n+2))^p-1/2]|

is finite and bounds J_tau-J0_tau:H0->H1. Finiteness follows directly
from a_n=(1/2)(1-1/[4(n+1)^2])^(-1/2) and the mean-value bound for
(1+1/(n+1))^(+/-p). The finite initial coefficients remain included.
No asserted smallness of C_J is needed.

Choose a Cauchy contour Gamma=boundary E_(tau+eta), inside f's domain.
For xi on it take w=xi+sqrt(xi^2-1), |w|=exp(tau+eta), with the
exterior branch, and put A=exp(tau)/w, B=exp(-tau)/w. Both moduli are
strictly less than1. The exact shift factorization is

    xi-J0_tau=(w/2)(I-B S_+*)(I-A S_+),
    R0(xi)=(2/w)(I-A S_+)^-1(I-B S_+*)^-1.             (2.9)

Geometric shift sums therefore bound R0 on H0 and H1. For example

    ||R0||_(H1->H1) <= (2/|w|)(1-|A|)^(-2)(1-|B|)^(-2).

The true Jacobi resolvent is exactly

    RJ(xi)=W_tau M_(1/(xi-mu)) W_tau^-1.

It is bounded by the complete multiplier sum above; the rational scalar
function is holomorphic on E_(tau+eta/2) with a positive distance from
its pole. Thus the resolvent identity gives the gain

    RJ-R0=R0(J_tau-J0_tau)RJ : H0 -> H1.              (2.10)

There is also an explicit boundary-rank correction between R0 and the
Toeplitz operator of the reciprocal scalar symbol. Direct multiplication
of the two geometric matrices gives, for i,j>=0,

    [R0-T_(1/(xi-mu_tau))]_(ij)
       =-(2/w) A^(i+1) B^(j+1)/(1-AB).              (2.11)

For verification, reversing the order of the two inverse triangular
matrices sums from max(i,j) to infinity; the order in R0 sums only to
min(i,j). Their difference is the displayed rank-one matrix. Its
H0->H1 norm is at most

    C_rank(xi)=(2/|w|)|AB/(1-AB)|
       *sqrt((1+|A|^2)/(1-|A|^2)^3)*(1-|B|^2)^(-1/2).

Integrate (2.10) and (2.11), multiplied by f(xi)/(2pi i), over Gamma.
Pointwise Cauchy integration gives f(M_mu)=M_f and
f(mu_tau(z)) on the unit circle. Boundedness just proved permits both
operator integrals. Consequently

    W_tau M_f W_tau^-1=T_(f(mu_tau))+R_tau(f),
    ||R_tau(f)||_(H0->H1) <= C_tau(f),                (2.12)

where the entirely specified bound is

    C_tau(f)=length(Gamma)/(2pi) sup_Gamma |f|
      *sup_Gamma[ ||R0||_(H1->H1) C_J ||RJ||_(H0->H0)
                  +C_rank ].

Every factor is a scalar contour/coefficient bound. This proof avoids
an unjustified power-series expansion on a disk larger than the actual
ellipse. It requires only the stated spare ellipse and so does not
silently spend an unprovided long angular domain.

## 5. Products, full symbols, and all feedback tails

For a symbol f on a thin annulus around the unit circle let

    W1(f)=sum_(n in Z)(1+|n|)|f_n|,
    H(f,g)=sum_(r>=1)
       [sum_(i>=0)(i+1)^2 |f_(i+r)|^2]^(1/2)
       [sum_(j>=0)|g_(-r-j)|^2]^(1/2).

Both sums converge exponentially for the symbols here, because their
spare physical ellipses give a spare Laurent annulus. Shift summation
gives ||T_f||_(H1->H1)<=W1(f). Also the EXACT product defect is

    (T_f T_g-T_(fg))_(ij)=-sum_(r>=1) f_(i+r)g_(-r-j).

Each r summand is a rank-one operator; the displayed H(f,g) is the
sum of its H0->H1 norms. This proves the complete, quantitative
product-remainder bound, without dropping reverse shifts.

Write f_tau=f(mu_tau(z)), and set

    C_prod(f at tau, g at rho)
      =C_tau(f) M_(rho,p)(g)+W1(f_tau) C_rho(g)+H(f_tau,g_rho).

Expanding the product as R_tau(f) times the FULL second multiplier,
plus T_(f_tau)R_rho(g), plus the Toeplitz product defect, proves this
bound even when tau and rho differ. The double remainder is already
included in the first term. Applying it to (2.7) yields

    W_sigma Q^-N A_S W_sigma^-1=T_(a_sym)+R_A,
    ||R_A||_(H0->H1) <= C_A,
    C_A=C_prop+|c0|Q[
       C_prod(U at H, V aI at sigma)
       +C_prod(m U at H, V aR at sigma)].              (2.13)

All a,b,m,U,V are the actual state functions. In particular m(mu_H)
has not been replaced by m(mu_sigma). The complete incoming/outgoing
difference and its potential cancellation remain in a_sym.

## 6. Exact shifted-row normalizer and augmentation

Let d_n=D_n(u0)/qbar^(n+1). In normalized Y_l0 coefficient coordinates
the row shift n+3 -> n includes sqrt((2n+7)/(2n+1)). Therefore the
EXACT diagonal after W_sigma is

    r_n=Q^2 exp(-3sigma) d_n^-1 sqrt((2n+7)/(2n+1))
                              *((n+1)/(n+4))^p.      (2.14)

No fixed-head exception is omitted: use the original fixed-at-u=0
D_n for n<32 and the actual old tail normalization for n>=32.
The complete radial asymptotics and rational Legendre multiplication
formula give

    d_n=d_inf+O((n+1)^(-1)),
    r_n=r_inf+O((n+1)^(-1)).

Indeed Re E_n/qbar^(n+1)=1+O((n+1)^(-1)),
M_(n+3,n)=5/16+O((n+1)^(-1)), and the imaginary radial terms are
superfactorially small. The exact parity exclusion removes the two-M
term from this diagonal. d_inf!=0 and all finite d_n are nonzero.
Thus the actual complete constants

    Rmax=sup_n|r_n|,
    Rdiff=sup_n(n+1)|r_n-r_inf|

are finite, with the finite head evaluated symbolically and the remaining
supremum bounded by the complete radial-series remainder if desired.
They are normalization constants, not a new scattering computation.

Writing S_+*^3 for the backward shift,

    W B_S W^-1=diag(r_n) S_+*^3 [T_(a_sym)+R_A].

The identity S_+*^3 T_f=T_(z^-3 f) is EXACT. S_+*^3 is a contraction
on H1. Therefore (2.2) holds with

    C_B=Rmax C_A+Rdiff ||a_sym||_(L-infinity circle).    (2.15)

This step includes the complete radial normalizer, not just its limit.

The actual two control columns are -N_high G_j. Their H1 norms after
W_sigma are finite: actual forward propagation at polynomial order p+4
and the actual multiplier bounds put G_j in A_H^(p+1), before the exact
row identification. Q_j are entire fixed regular waves with REAL control
amplitudes; no free complex loading is introduced. Let C_controls be
the square root of the sum of the squared H1 column norms.

Let C_low be the norm of the complete two low rows of Lcal_S minus
the finite block (0,-I). These are bounded coefficient functionals of
the actual full products and full control responses; equivalently their
entire coefficient rows have finite l2 dual norms. An upper bound follows
from (2.6)'s actual multiplier/forward norms and the two fixed coordinate
functionals. No high response is dropped from these rows.

For example C_aug=C_B+C_controls+C_low is a valid bound in (2.3).
The tail inequality (2.4) now follows from

    sum_(n>=N)|y_n|^2 <= (N+1)^(-2) sum_(n>=N)(n+1)^2|y_n|^2.

This finishes the proof of the actual-state remainder estimate.

## 7. What the actual phase and poles do, and do not, imply

The high symbol in (2.1) is exactly source-specific. There is no new
independent proof here of a positive numerical lower bound for |Lambda|
or of an enlarged zero-free annulus. At S0, the OLD full high inverse
already proves Fredholmness and index zero. Together with the established
Toeplitz-plus-compact identity it implies that Lambda has no unit-circle
zero and has winding zero. A circle zero would give weakly null long
coefficient packets concentrated at its phase on which T_Lambda, hence
the compact perturbation, tends to zero; this contradicts a bounded
inverse. Laurent factorization then identifies the index with minus
the winding. This is an INHERITED qualification at S0, not a new inverse.

Thus the actual nonconstant phase does not block the correctly ORDERED
principal factorization at this old state. It blocks an unjustified
commutation: for a nonzero Fourier coefficient mu_d of the actual m,

    ||C_Q(m)-M_m||_essential
       >= |Q^(-d)-1| exp(sigma d)|mu_d| >0.           (2.16)

Proof: apply the difference to the real unit vectors
exp(-sigma n)(n+1)^(-p)Y_n0. The weighted (n+d)-coordinate tends to the
right-hand signed coefficient, by the exact Jacobi recurrence and
polynomial approximation to m. Compact operators send this weakly null
sequence to zero. The actual m is nonconstant: otherwise the complete
normal b would have constant phase on an open zero-wall patch. A rotated
imaginary part of U would then have both Cauchy data zero and vanish in
its own exterior, contradicting t0 exp(ix3)+O(1/r) along axial rays.
The auxiliary finite solid waves remain O(1/r) after the fixed translation.
This physical argument and its qualitative noncompactness version are
already in C108; (2.16) is recorded as a guard on the present attempt,
not as the new contribution.

Nor is real nonvanishing of a or b a license to invert them on the whole
complex ellipse. No location of individual complex zeros at the specific
t0 is certified here. Such poles therefore cannot honestly be named as
an ACTUAL obstruction to (2.1). The bR chart is valid on the whole used
ellipse and (2.6) never divides the individual complex factors. The
positive weighted flux is a separate complete physical row, not a
symbol-ellipticity or finite-core lower bound.

## 8. Concrete finite-core trial and its first unpaid inequality

Because the actual S0 symbol has winding zero in the inherited sense,
write Lambda=exp(h_-+h_+) on a thin zero-free annulus, splitting the
Laurent logarithm into negative and nonnegative powers. A constant sign
can be assigned to one factor to keep real coefficients. Then

    T_Lambda=T_(exp h_-) T_(exp h_+),
    P=diag(T_Lambda,-I),
    ||P^-1||_(H1xR2) <= max(1,W1(exp(-h_+))W1(exp(-h_-))).

The real symmetry of the actual matrix and triangular factorization
makes the inverse preserve real sequences. It does not create additional
physical fields. Put Ecal=P^-1 Kcal_S and

    C_E=||P^-1||_(H1xR2) C_aug,
    epsilon_N=C_E/(N+1),
    A_N=I+Pi_N Ecal Pi_N,
    B_N=Pi_N Ecal Q_N, C_N=Q_N Ecal Pi_N,
    D_N=I+Q_N Ecal Q_N.

For epsilon_N<1 the entire tail D_N is invertible with norm at most
(1-epsilon_N)^(-1). The ACTUAL finite Schur matrix is

    S_N=A_N-B_N D_N^-1 C_N.                          (2.17)

This keeps all tail-to-head returns, including source/control couplings.
It gives an inverse if A_N is invertible and the actual inequality

    ||A_N^-1|| ||B_N|| epsilon_N/(1-epsilon_N) < 1     (2.18)

is paid. It is equally possible to use the exact finite-rank left
preconditioner of I+Pi_N Ecal; its defect bound is

    (1+||A_N^-1|| ||Pi_N Ecal||) epsilon_N < 1.        (2.19)

Neither (2.18) nor (2.19) has been established here for a specified N
from evaluated actual coefficients. C111's 2x2 D_lambda d inverse is
NOT A_N^-1: its columns already contain the old complete shape inverse.
Using that core or the old seed inverse to declare this trial successful
would be circular as a proposed new real estimate.

This is the exact failure point of the attempted replacement of seed
Neumann smallness. The new remainder bound supplies a full tail rate;
it supplies no lower bound for the actual finite Schur feedback. Symbol
nonvanishing, the positive flux row, and complex propagation do not
provide that missing lower bound. No inability theorem is inferred.

## 9. Scope, physical recovery and reproducibility

Two complete real normal speeds are reconstructed from a successful
projected solve using bR^-1, then the actual weighted shell flux recovers
the constant. Both Laurent means, the modulus, the pole-regular gauge,
and the corrected centered moment remain exactly as in 001 and repair007.
To avoid double centering, solve pre-centering velocities with f0 having
NO independent dz term; then set s=ell_c(H_A), X_i=H_i-s nu_i,3 and
f_true=f0+s(partial3-i)I0. Alternatively use X_i and f_true from the
outset. These are two coordinate descriptions of one physical equation.

Off-zero states additionally require derivatives of the actual projection,
normal, area, source, transport and Gamma maps. No closure claim about
those nonlinear residuals follows from (2.2); the lead handles that task.
Any c/t normalization uses original t, never t-t0. All exterior fields
retain the complete outer-sphere inhomogeneous incident DtN relation.

To reproduce, use the exact state maps defined by C111/C105, keep their
actual coefficients symbolic, verify the three elementary matrix identities
(2.9), (2.11), and the product identity in section5, apply the complete
Green bounds to (2.6), and include the row factors (2.14). No seed solver,
floating scan, finite physical field, or service request is involved.

Relative to the fully read C108 principal derivation: its remainder was
proved compact after composition, with no retained output-tail rate.
Here (2.2)–(2.4) prove that rate for the complete real augmented operator
in fixed spaces with actual coefficients. It remains an author-derived
diagnostic estimate. Worldwide/full-corpus novelty UNKNOWN. No new chart,
larger protected range, auxiliary t=1/2 milestone, or t=1 result follows.

Terminal lane verdict remains CHECKPOINT, pending lead synthesis and any
independent review the lead chooses. Service NOT_EXECUTED / NO_MATHEMATICAL_VERDICT.
