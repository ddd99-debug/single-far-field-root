# C1: nonlinear width obstruction and the actual complex normal-zero coordinate

Author research, UNVERIFIED. The current TASK does not authorize a native
submission. No result below is being adopted as a fact or as a premise of a
separate proof. This is one construction-method unit, with its internal
arguments included. It supplies neither a physical counterexample nor a
finite compatibility zero.

The new obstruction concerns the fixed mixed-width nonlinear trace map left
conditional in the earlier C1 drafts. Its linear mapping property can hold
while its outer-wall Hessian is unbounded in the proposed target. This occurs
for the COMPLETE actual coefficient-one plane-wave field and persists at a
pair having no nontrivial common Euclidean symmetry. It is not an obstruction
to every analytic-scale scheme or to the C3 general-input SECTION.

The positive replacement is an exact, quantitative coordinate: solve for the
complex normal zero of the actual field and require that zero to be real.
This removes the outer geometric variable before desmoothing, retains the
complete physical source derivative, and has an exact nonlinear scalar flux
completion. It does not supply the missing full high inverse or a near-root.

## 1. Physical normalization and the two precise conclusions

Normalize k=1 and d=e1, so p(x)=exp(ix1). For the original prescribed k,d,
use x=k^(-1)Oy with Oe1=d. The incident coefficient stays one, and the far
field in the problem's convention scales as

    F_phys(theta)=k^(-1/2) F_norm(O^T theta).

For a complete embedded Jordan wall Gamma bounding D, U_D=p+s_D denotes
its actual sound-soft total field; s_D is outgoing, and all source integrals
below are over the whole Gamma. A real outer Jordan wall Sigma strictly
containing D is a matching wall exactly when U_D vanishes on all of Sigma.
The outgoing solution then agrees with the physical solution for its interior
Omega, so the two complete complex far fields agree. No incoming or density
parameter is introduced.

For sigma>0 and s>=6 define the real analytic Hilbert space

    A_sigma^s={h=sum h_n exp(in theta):
                sum exp(2sigma|n|)(1+|n|)^(2s)|h_n|^2<infinity,
                h_-n=conjugate(h_n)}.

Complexification removes the last condition. For a holomorphic function f on
a symmetric angular strip put f#(theta)=conjugate(f(conjugate(theta))). Thus
Re f=(f+f#)/2 and Im f=(f-f#)/(2i) are holomorphic extensions of their real
axis values; conjugation is never applied pointwise to a complex theta.

If g is nonzero on a strip wider than sigma, and gamma>0, set

    Y(g;sigma,gamma)={y in A_sigma^s(C):
                      Im(g# y) in A_(sigma+gamma)^s(R)},
    ||y||Y=||Re(g# y)||_(sigma,s)+||Im(g# y)||_(sigma+gamma,s). (1.1)

This is a real Banach space whenever g,g^(-1) are analytic on a strip wider
than sigma. Its coordinates are the two real components in (1.1); recovery
uses y=(r+i t)/g# only on the THIN strip.

The first conclusion is the following method-local negative statement.
There are a>0, b>a and arbitrarily small nonzero delta for which

    D={r<a},
    Sigma_delta={r=r0(theta)},
    r0(theta)=b+delta(cos(theta)+sin(2theta)),                (1.2)

are strictly separated admissible obstacles, have no nonidentity common
isometry, and have the following property. Put

    V(theta,z)=U_D((r0(theta)+z)e(theta)),
    F0=V(theta,0), g=V_z(theta,0),
    F(h)(theta)=V(theta,h(theta)).

The coefficients are analytic on a fixed strip wider than sigma+gamma,
g is nonzero there after making the choices below, and F0 is in Y.
The outer derivative DF(0)h=gh is bounded A_sigma^s -> Y. Nevertheless
there is NO C2 map from a neighborhood of zero in A_sigma^s into Y
agreeing with this complete actual trace map. In particular it has no
uniform quadratic Newton remainder estimate in this target. The failure
survives a fixed bounded finite-rank output removal and bounded invertible
preconditioning. For delta=0 one may take gamma=log(b/a), the exact circular
outgoing gain. At delta!=0 any fixed small gamma>0 is sufficient for the
negative conclusion; no noncircular transfer modulus is asserted.

Even the alternative moving RADIAL phase

    h -> Im(V_z(theta,h(theta))# V(theta,h(theta)))          (1.3)

fails to be C1 into A_(sigma+gamma)^s for the same choices. This tests that
specific attempted trivialization. It does not rule out correctly designed
conformal moving spaces with explicit losses and a new nonlinear theorem.

The second conclusion is a conditional, quantitative LOCAL equivalence for
the actual physical field. Given a real analytic reference outer wall X,
its outward unit normal nu, a positive complex tube, and the explicit
contraction inequalities in Section 5, there is a unique small holomorphic
normal zero zeta of the complete U_D. The real defect

                        C(D)=Im zeta                       (1.4)

vanishes if and only if the tube contains a real matching normal graph.
Its complete derivative, its flux identity, and its precise width guarantee
are proved below. The hypotheses include positive real separation and a
nonzero normal derivative on the ENTIRE required complex strip, not just
on the real wall. No particular original-plane pair is claimed to satisfy
the required near-root inequalities.

## 2. The exact actual disk source used in the countertest

Write H_n=H_n^(1)=J_n+iY_n and use order |n| for n in Z. Separation and the
Wronskian give the complete convergent physical field

    U_a(r,theta)=sum_(n in Z) i^|n|
        [J_|n|(r)-J_|n|(a)H_|n|(r)/H_|n|(a)] exp(in theta), (2.1)
    q(theta)=partial_r U_a(a,theta),
    q_n=-2i i^|n|/[pi a H_|n|(a)].                          (2.2)

Every summand has the original incident coefficient prescribed by exp(ix1).
No source modes are selected or discarded. H_n(a) is nonzero for positive
a because the real Wronskian of J_n,Y_n is 2/(pi a). Formula (2.1) has zero
inner trace and an outgoing correction of p, so it is the actual solution.
The Bessel series imply factorial Fourier decay on every fixed radial
compact subset of 0<r<infinity, including fixed radial derivatives. They
also give factorial decay of (2.2). Thus the coefficients needed below are
holomorphic on every finite angular strip at the circles.

Here is a uniform small-a argument ensuring that q has no zeros on a
specified finite strip; individual fixed-order asymptotics are not being
summed without a bound. Let y_n=-Y_n(a). The exact small-argument formulas
give, for all sufficiently small a>0,

    y0>0, y1>=c/a, y0<=y1/a, a<=1,
    |H0(a)|<=C |log a|.

The recurrence y_(n+1)=(2n/a)y_n-y_(n-1) gives y2>=y1/a. Inductively,
if y_n>=(n-1)y_(n-1)/a for n>=2, then

    y_(n+1)>=[2n/a-a/(n-1)]y_n >= n y_n/a.

Consequently y_n>=c(n-1)!a^(-n) for every n>=1. From (2.2),

    |q_n|<=C a^(|n|-1)/(|n|-1)!       (n!=0),
    |q0|>=c/[a |log a|].                                  (2.3)

For each fixed H>0 the sum of exp(H|n|)|q_n| over n!=0 stays bounded as
a decreases to zero, whereas |q0| tends to infinity. Choose a so small
that this sum is less than |q0|/2. Then |q(theta)|>=|q0|/2 on |Im theta|<=H.
All choices are exact existential inequalities, not floating certificates.

The essential phase coefficient is

                      T(theta)=Im(q# q_thetatheta).         (2.4)

It is NOT identically zero, for every a>0. To prove this, suppose T=0.
The real current j=Im(q# q_theta) then has derivative zero. The complete
field (2.1) is even in theta, so q_theta(0)=0 and j=0 everywhere. On a
nonempty interval where q is nonzero, its phase is constant. Analytic
continuation of q-e^(2i alpha)q# shows that q has the same constant phase
on the whole circle, including any zeros. q is not identically zero,
by (2.2).

The imaginary part of e^(-i alpha)U_a would then have zero Dirichlet AND
normal data on r=a. Each of its Fourier radial equations has zero Cauchy
data, so it is zero throughout r>a. But s_a=O(r^(-1/2)) along the ray e1;
realness would imply sin(r-alpha)=O(r^(-1/2)), contradicted by a sequence
with sin(r-alpha)=1. Therefore (2.4) is nonzero. This argument uses the
fixed unit plane at infinity and the whole outgoing source.

## 3. The first unsmoothed nonlinear terms and legal nonsymmetry

At the inner circle, the polar Helmholtz equation and U_a(a,theta)=0 give

    U_rr(a)=-q/a,
    U_rrr(a)=(2/a^2-1)q-q_thetatheta/a^2.                   (3.1)

For b=a+t, t>0 small, define

    B_b=Im(U_r(b)# U_rr(b)),
    M_b=Im(U_rr(b)# U_a(b)).                               (3.2)

Differentiating (3.2) at t=0 using (3.1), or multiplying the full Taylor
series, gives the UNIFORM expansions on any fixed smaller angular strip

    B_(a+t)=-(t/a^2)T+O(t^2),
    M_(a+t)= (t^2/a^2)T+O(t^3).                            (3.3)

For the second formula, the first possibly imaginary product is
t^2 U_rrr(a)#q. Its imaginary part is T/a^2. For the first formula,
the derivative of U_r#U_rr has the real term U_rr#U_rr and the remaining
imaginary term Im(q#U_rrr)=-T/a^2. This also checks the signs.

Choose theta_* with T(theta_*)!=0, and then choose a fixed positive t
small enough that both functions in (3.3) are nonzero there. By (2.3)
and continuity, g_b=U_r(b) remains nonzero on a preselected finite strip.
Choose sigma>0 and gamma>0 with sigma+gamma strictly inside that strip.
At the circular pair gamma may be log(b/a), after reducing t if necessary.

Now choose a nonzero delta sufficiently small. In (1.2), the following
conditions hold simultaneously:

    |delta| sup_real |cos theta+sin 2theta| < t/4,
    r0(theta)>a+3t/4 on the real circle,
    r0 is positive and real analytic,
    g=U_r(r0(theta),theta) is nonzero on the chosen wider strip,
    B=Im(g# U_rr(r0,theta)) and
    M=Im(U_rr(r0,theta)# F0) are both not identically zero.  (3.4)

The strip assertions follow by uniform continuity of the radial series on
a small complex neighborhood of r=b. The nonzero values at theta_* persist.
The radial interior of r0 is a bounded star-shaped Jordan domain; its
boundary and complete exterior are connected, and it strictly contains D.
All these margins persist on a small A_sigma^s ball of further real radial
outer motions. Fourier exponential weights give a bounded embedding into
C2, so one ball works for every direction used below.

Any isometry preserving D is an orthogonal map about its center. The first
harmonic cos theta in r0 excludes every nontrivial rotation and fixes the
only possible reflection axis to the x1-axis. The second harmonic sin 2theta
changes sign under that reflection. Hence the pair (1.2) has no nonidentity
common isometry. This construction breaks the common symmetry genuinely;
the fixed inner disk source remains the full source of p.

The radial coefficient g=U_r is used deliberately. For a noncircular wall,
it is (e_r.nu_Sigma)partial_nu_Sigma U plus
(e_r.tau_Sigma)partial_s U. Thus it includes the off-root tangential term.
Replacing it by the separately solved outer obstacle current would change
the map and is not done here.

## 4. Exact failure of the fixed positive-gain nonlinear target

The trace derivatives for outer-only motion are pointwise exact:

    DF(0)h=g h,
    D2F(0)[h,h]=U_rr(r0,theta)h^2.                         (4.1)

At the concentric pair the full two-wall derivative has the paid linear
mapping property as well. Outgoing Fourier separation gives
E exp(in theta)=[H_|n|(b)/H_|n|(a)]exp(in theta). The integer Bessel
series give H_n(b)/H_n(a)=(a/b)^n[1+O(1/n)] for n tending to infinity;
all finitely many remaining multipliers are nonzero. Thus E is an
isomorphism A_sigma^s(C) -> A_(sigma+log(b/a))^s(C), and
D Phi[h,k]=-E(qh)+gk is bounded (A_sigma^s(R))^2 -> Y.
The nonlinear failure therefore occurs even where this FULL linear
mapping property has been proved, not only for its outer columns.

Consequently Im(g#DF(0)h)=0, whereas the phase component of the Hessian
is B h^2, with B nonzero by (3.4). All coefficients are the actual field's
coefficients at the same real geometry.

Let B_j!=0 be one Fourier coefficient and put

    h_n=sqrt(2) exp(-sigma n)(1+n)^(-s) cos(n theta), n>=1.

Then ||h_n||_(sigma,s)=1. The coefficient of B h_n^2 at index 2n+j is

    exp(-2sigma n)(1+n)^(-2s)
          [B_(2n+j)+(B_j+B_(4n+j))/2].                    (4.2)

For sufficiently large n its modulus is at least
|B_j|exp(-2sigma n)(1+n)^(-2s)/4. The target weight at that index gives

    ||B h_n^2||_(sigma+gamma,s)
                 >= c exp(2gamma n)(1+n)^(-s) -> infinity. (4.3)

If F were C2 into Y, its second derivative would be a bounded bilinear
map and, by the continuous embedding Y -> C0, would have to equal (4.1)
on these trigonometric directions. Equation (4.3) contradicts boundedness.
This proves the first conclusion without making any assertion about exact
membership of F(h) in Y for every rough h. Failure of C2 already rules out
the proposed C2 Newton theorem. More directly, a bound
||F(h)-F0-gh||Y<=C||h||^2 would, for h=t h_n and t tending to zero, bound
each weighted Fourier coordinate of B h_n^2 by 2C. The coordinate in
(4.2)-(4.3) contradicts that bound. Thus even this weaker uniform quadratic
remainder estimate is impossible. Every h_n is itself an
entire trigonometric polynomial, and the same real geometry ball is legal.

For the moving radial phase (1.3), differentiation at zero instead gives

    D[Im(V_z(h)# V(h))](0)h=M h.                           (4.4)

The term g#gh is real; the term in (4.4) is precisely the discarded
derivative-of-phase times the nonzero residual. With M_j!=0, the nth
harmonic test gives ||M h_n||_(sigma+gamma,s)>=c exp(gamma n). Thus (1.3)
cannot be C1 into the fixed gained-width target. A moving coefficient
does not justify freezing its derivative off a root.

Finite compatibility removal cannot repair this defect. The Y-normalized
outputs in (4.1), or the normalized phase outputs in (4.4), converge weakly
to zero: each fixed weighted Fourier coordinate tends to zero, while their
norms are one. The thin real component of the first sequence is bounded
before normalization and hence disappears after division by (4.3).
Every bounded finite-rank operator takes such a sequence to a norm-null
sequence. Its removal leaves an unbounded sequence of Hessian outputs.
Likewise a bounded invertible target preconditioner preserves a fixed
positive lower bound on their norms. A bounded invertible domain change
cannot turn an unbounded bilinear derivative into a bounded one.

In particular full Laurent-symbol removal and the whole Schur complement,
although necessary for the LINEAR inverse, do not by themselves supply
the nonlinear mapping estimate. Nor can one scalar flux projection pay
this infinite tail loss. The statement concerns a fixed target and full
independent outer motions; it does not criticize an iteration that proves
different moving-space estimates or restricts corrections with explicit
analytic reserves.

For comparison, even at a hypothetical simple zero wall this issue need
not stop at second order. With arclength s and outward curvature kappa,
normal coordinates have

    U_tt=-kappa g,
    U_ttt=(2kappa^2-1)g-g_ss          on U|wall=0.            (4.5)

The second phase derivative vanishes there, but the third is
-Im(g# g_ss)h^3. If this coefficient is nonzero, the same harmonic argument
rules out C3 in a fixed positive-gain target. Equation (4.5) follows by
differentiating the exact normal-coordinate Helmholtz operator. No claim
that its coefficient is nonzero at every possible physical root is made.

## 5. Quantitative complex normal-zero coordinate for the actual field

This section is a replacement coordinate, not a claimed root finder at the
failed disk or triple-annulus examples.

Let X(theta) be a real analytic embedded outer Jordan curve, with speed
j0=|X_theta|>0, material normal nu(theta), and positive distance from a
complete inner wall Gamma bounding D. The bounded interior of X is assumed
to contain closure(D). Both X and nu have holomorphic continuations to
the strip S_H={|Im theta|<H}, H>0. Let B_H be bounded periodic holomorphic
functions on S_H with the supremum norm, restricted when desired to
functions continuous on the closure. Its reflection f# is as in Section 1.

Assume the actual field U_Gamma has a single-valued holomorphic extension
to the parametrized tube

    x(theta,z)=X(theta)+z nu(theta), theta in S_H, |z|<R.

Write V_Gamma(theta,z)=U_Gamma(x(theta,z)). This hypothesis refers to the
TWO complex spatial coordinates of Helmholtz continuation, not a function
holomorphic in the one physical complex coordinate x1+i x2. Choose
0<rho<R, and require that real normal graphs of size at most rho remain
embedded, strictly outside D, and inside the same physical tubular collar.

Let G in B_H be nowhere zero, with

    m=inf_(S_H)|G|>0, M_G=sup_(S_H)|G|<infinity.

The following two complete-field inequalities are sufficient:

    ||V_Gamma(.,0)/G||_H <= (1-c)rho,
    sup_(theta in S_H, |z|<=rho)
               |1-V_Gamma,z(theta,z)/G(theta)| <= c<1.     (5.1)

Use strict inequalities or a slightly larger available tube when uniform
parameter neighborhoods are needed. No condition is checked only on real
theta. In particular real nonvanishing alone does not imply (5.1).

For f in the closed B_H ball of radius rho, define

    T_Gamma(f)=f-V_Gamma(.,f)/G.

By integrating its z derivative along a segment, (5.1) gives

    ||T_Gamma(f)-T_Gamma(h)||_H<=c||f-h||_H,
    ||T_Gamma(0)||_H<= (1-c)rho.

Hence the ball is invariant. Starting at zero gives a uniformly Cauchy
sequence of holomorphic periodic functions and a unique limit zeta_Gamma
there. It satisfies

    V_Gamma(theta,zeta_Gamma(theta))=0,
    ||zeta_Gamma||_H<=rho,
    |V_Gamma,z(theta,zeta_Gamma)|>=m(1-c).                  (5.2)

Uniqueness holds pointwise for every zero in the disk as well: two zeros
would be two fixed points of the scalar contraction. Thus there is no
unstated branch choice when theta traverses the complete outer wall.

A more familiar sufficient check is available at a single field. If
g=V_z(.,0) is zero-free on S_H, epsilon=||V(.,0)/g||_H, and
L=sup_(S_H x {|z|<=rho})|V_zz/g|, then

    epsilon+L rho^2/2<=rho, L rho<1                         (5.3)

make the Taylor-remainder contraction work. In that formulation

    ||zeta+V(.,0)/g||_H <= L rho^2/2.                       (5.4)

This states exactly the size and width in which the usual complex normal
Newton displacement is only an approximation to the actual zero.

Write alpha=Re zeta and beta=Im zeta using analytic reflection. These are
real functions on the real circle. On every smaller strip S_tau, tau<H,
they lie in A_tau^s for every fixed finite s: the Fourier coefficient
bound |f_n|<=||f||_H exp(-H|n|), or its limit from smaller strips, gives

    ||f||_(tau,s)<=C_(H-tau,s)||f||_H.                      (5.5)

No claim of same-width Sobolev control at tau=H is hidden in (5.5).
By the prescribed collar margin the real graph

                        X_alpha=X+alpha nu                (5.6)

is an admissible complete outer wall and strictly contains D. Its physical
trace is zero if beta=0. Conversely any real normal graph h with
||h||_H<=rho and U_Gamma(X+h nu)=0 equals zeta pointwise by uniqueness,
so beta=0 and h=alpha. This proves the exact local equivalence (1.4).

## 6. Why this is the complete physical source map, and its derivative

The tube assumption has a concrete full-source meaning. With
Phi_1(x,y)=i H0^(1)(sqrt((x1-y1)^2+(x2-y2)^2))/4, the actual normal
q_Gamma is determined by

    [(1/2)I+K'_Gamma-i S_Gamma]q_Gamma=(partial_nu-i)p,
    U_Gamma=p-S_Gamma q_Gamma.                              (6.1)

The signs follow from partial_nu^+S=-I/2+K' and
partial_nu^-S=I/2+K'. If q solves (6.1), then v=p-Sq inside D satisfies
partial_nu v=i v. The imaginary Green identity gives v=0 on Gamma;
zero Cauchy data then give v=0 in D. Exterior uniqueness and the jumps
identify q with the actual physical current. The homogeneous argument,
with the compact perturbation of I/2 on the smooth wall, gives the inverse.
Interior Dirichlet resonances have not been excluded or inverted.

For real source y on the whole Gamma, the squared complex distance in
the tube must avoid zero and carry the branch obtained from the real
separated configuration. A sufficiently small positive H,R has this
property by compactness and real separation. The real theta loop has
zero logarithmic winding of that positive squared distance, so its branch
continues on the small periodic tube. This pays SOME positive width only;
it does not pay an arbitrary annular gain. Stronger H must be proved.

For small C^(4,eta) normal graphs of Gamma, 0<eta<1, the source inverse
and its first two parameter derivatives are bounded on a fixed source
space C^(0,eta). One direct check pulls (6.1) to the reference parameter.
The squared chord factors as 4sin^2((theta-phi)/2) times a positive
diagonal-regular factor. The logarithmic single-layer kernel becomes a
fixed log-sine singularity times smooth parameter-dependent coefficients
plus a regular kernel. The K' quotient has the second-order numerator
nu(theta).(X(theta)-X(phi)), so its diagonal singularity is bounded.
Two geometric derivatives retain these estimates on a small embedded
ball. Boundedness follows by splitting the weak logarithmic integral into
a small diagonal interval and its smooth complement. The inverse identity
and its norm-convergent Neumann series then give the two derivatives of
the complete density. The separated complex evaluation kernels in the
tube have bounded derivatives, so integration gives the same C2 dependence
into B_H, uniformly for |z| in a smaller closed disk. Analytic shape spaces
A_sigma^s embed into this real geometric space; no extra illumination is
introduced by this extension.

The familiar Euler derivative can also be read off directly. For a real
inner velocity with normal component h, differentiation of the COMPLETE
zero boundary condition gives an outgoing field v_h satisfying

    (Delta+1)v_h=0, v_h|Gamma=-q_Gamma h.                    (6.2)

Subtracting the material transport from the pulled-back equation leaves
the constant-coefficient equation; p is fixed. Let E_Gamma f denote the
complete outgoing solution with boundary value f, evaluated wherever its
specified holomorphic continuation is defined. Thus v_h=-E_Gamma(qh).
This is a field operator, not a truncated matrix or a density control.

Differentiate (5.2) while keeping X,nu fixed. The exact derivative is

    D zeta_Gamma[h](theta)
       = E_Gamma(q_Gamma h)(x(theta,zeta_Gamma(theta)))
          / V_Gamma,z(theta,zeta_Gamma(theta)),
    D C_Gamma[h]=Im D zeta_Gamma[h].                        (6.3)

Equation (6.3) holds OFF a real root: evaluation is at the complex zero
and the denominator is the actual field's transverse derivative there.
Freezing either at the reference real wall is an approximation, not the
derivative of C. All full-source responses and evaluation changes remain.

For any fixed inner chart, the exact second parameter derivative satisfies

    V_z zeta_hk = -V_hk - V_hz zeta_k - V_kz zeta_h
                            - V_zz zeta_h zeta_k,           (6.4)

with every term evaluated at z=zeta. If the corresponding complete-field
norm bounds are M1,M2,M1z,Mzz and a_*=m(1-c), then

    ||D zeta|| <= M1/a_*,
    ||D2 zeta|| <= [M2+2M1z M1/a_*+Mzz(M1/a_*)^2]/a_*.    (6.5)

These are B_H bounds and imply smaller-strip bounds through (5.5).
They remove the free outer composition from the nonlinear map. They do
not assert that an inverse of (6.3) is bounded between those same spaces.

## 7. Exact scalar flux completion in the zero coordinate

Define on the real theta circle

    A(theta)=integral_0^1 V_z(theta,alpha+i t beta) dt,
    f(theta)=U_Gamma(X_alpha(theta)),
    b(theta)=|partial_theta X_alpha| partial_nu_alpha U_Gamma(X_alpha).

Since V(theta,alpha+i beta)=0, integration along the complex normal gives

                         f=-i beta A.                     (7.1)

For complex theta the integration points stay in the certified tube:
alpha+i t beta=[(1+t)zeta+(1-t)zeta#]/2 is a convex combination of two
functions bounded by rho. Thus A is holomorphic on S_H and satisfies
||A||_H<=(1+c)M_G; its later Cauchy estimate uses the same paid width.

The imaginary Green identity in the COMPLETE annulus between Gamma and
X_alpha, whose inner Dirichlet trace is zero, is

    Im integral conjugate(f)b dtheta=0.

Substituting (7.1) proves the exact nonlinear identity

    integral beta(theta) mu(theta) dtheta=0,
    mu=Re(conjugate(A)b).                                  (7.2)

Here b is the physical conormal density, including the moved tangent and
the actual normal. It is not a frozen g or an independently solved outer
current. The identity is an ordinary physical annular Green identity; it
uses no complex-domain integration and no outgoing flux at infinity.

The positivity needed to use (7.2) can be checked without presupposing a
real matching root. Let s be base arclength, nu_s=kappa tau, and assume

    c<=1/4, ||kappa||_infinity rho<=1/2,
    j_min=inf_real j0>0,
    8rho^2(1+c)^2 M_G^2/(H^2 j_min^2) <= 7m^2/64.          (7.3)

Take a slightly smaller H first if boundary regularity is needed for the
Cauchy estimates. Put a=1+kappa alpha and
w=a+alpha_s^2/a. The normal and tangent of (5.6) give, with conormal
density relative to ds rather than dtheta,

    b_s=w V_z(theta,alpha) - (alpha_s/a) f_s.

Using f=-i beta A yields

    Re(conjugate(A)b_s)
       =w Re(conjugate(A)V_z(theta,alpha))
          -(alpha_s/a) beta Im(conjugate(A)A_s).            (7.4)

The beta_s term is purely imaginary and vanishes in this real expression.
Both A/G and V_z(theta,alpha)/G are within c of one by (5.1), so

    Re(conjugate(A)V_z(theta,alpha))
                  >=(1-2c-c^2)|G|^2 >=7m^2/16.

Moreover w>=a>=1/2. Cauchy's estimate on a disk of radius H/2 gives
|alpha_s|<=2rho/(H j_min), |A_s|<=2(1+c)M_G/(H j_min).
The second term of (7.4) has modulus at most the left side of the last
inequality in (7.3). Therefore

                       mu>=j_min 7m^2/64>0.               (7.5)

If the explicit sufficient bounds (7.3) are inconvenient, the directly
computed condition inf_real mu>0 is enough; it must still be established.

Let P remove the ordinary real angular mean:

    P beta=beta-(1/(2pi)) integral beta dtheta.

On this geometric neighborhood,

                       P C_Gamma=0 iff C_Gamma=0.         (7.6)

Indeed the left side makes beta a real constant, and (7.2),(7.5) force
that constant to vanish. Thus exactly ONE real scalar compatibility is
paid. P C has a fixed zero-mean positive-width target and uses no pointwise
division in its flux completion. The zero coordinate itself still requires
the nonzero complex transverse derivative specified in (5.1).

## 8. True kernel, remaining finite equations, and what is still unpaid

At an actual real root, choose its outer wall as X, so zeta=0 and put
g=partial_nu_Sigma U_D. The full real shape derivative is

    L_full[h,k]=-E(qh)|Sigma+g k,
    A h=D C[h]=Im(E(qh)|Sigma/g).                          (8.1)

Every genuine kernel vector has

    h in ker A, k=Re(E(qh)|Sigma/g).                        (8.2)

Likewise L_full[h,k]=y is equivalent to

    A h=-Im(y/g),
    k=Re((y+E(qh)|Sigma)/g).                               (8.3)

These equivalences require the stated analytic multiplications and ranges;
at a mere real-axis level they are only smooth equivalences. They do not
turn smooth residual membership into the gained analytic membership needed
for an inverse. All outer degrees of freedom in (8.2)-(8.3) have already
been eliminated and cannot be counted again as new cokernel controls.

Joint translations remain true geometric kernel directions. With t in R2,
the translated physical field is exp(i e1.t)U_D(x-t). Differentiation gives
v= i(e1.t)U_D-t.grad U_D. At the zero outer wall this is -t.grad U_D.
Comparing with (6.2) yields

    h=t.nu_D, k=t.nu_Sigma, A h=0.                         (8.4)

The two real translation normals are independent for a bounded Jordan
curve. They are not deleted as a parametrization gauge, and no corresponding
off-root kernel statement is made. The source coefficient remains one.

At a zero, differentiation of (7.2) gives integral mu D C[h]=0. Hence
P D C has the same kernel as D C. Flux completion removes only the one
weighted-mean range restriction, not all cokernel equations.

To obtain a finite nonlinear compatibility map one STILL needs full
positive-width spaces X,Y for P C, the complete actual high-frequency
inverse after Laurent-symbol removal, the integer shift, and the entire
low Schur correction. If a normalized actual derivative has blocks A_LL,
A_LH,A_HL,A_HH and B_H=A_HH^(-1) is certified on the whole high tail, then

    S=A_LL-A_LH B_H A_HL,
    Lambda_l(y)=l.[y_L-A_LH B_H y_H], l in ker S^T.          (8.5)

These are the FULL real cokernel functionals, and the full kernel is
(v,-B_H A_HL v), v in ker S. An actual slice must be chosen from this
kernel, with translations retained or factored only by a justified real
geometric normalization. A finite section alone does not define (8.5).

Only a proved nonlinear range/smallness estimate lets one solve high and
low-range equations and form the finite residual C_fin(xi), xi in ker S.
Its zero or boundary degree remains the physical construction task. The
positive-width normal-zero coordinate above supplies neither that inverse
nor its residual size. A smaller strip obtained by complex separation in
Section 6 cannot be substituted for the annular gain demanded by the
desmoothed operator. Nor may the finitely many regular fields of C3 be
added to the fixed incident p.

The thin pair of Sections 2-4 is not a candidate for this last step. As
t=b-a tends to zero, F0/g=t+O(t^2), whereas an admissible transverse tube
excluding the inner wall has radius less than t/2. Thus its vanishing
ordinary trace as t tends to zero does not pass (5.1) or (5.3) with a legal
root radius. More explicitly, the zero-free q of Section 2 gives
U_a(a+u,theta)=u q(theta)[1+R(u,theta)] with |R|<1/2 for |u|<=2t,
after reducing t. On the disk |z|<=t/2 about r=b, u=t+z is nonzero;
there is no complex normal zero there at all. Its small residual comes
from collapse of the gap. The old
large-residual 24-control endpoint and the small C3 source-selected family
were not revisited numerically or promoted to candidates.

## 9. Research decision, sources, and exact status

The construction choice is to leave the small spectral seed behind as an
actual-p launch and use the full-source complex zero coordinate as a
screen for a genuinely different finite geometry. The new negative result
settles a specific formerly unpaid premise: a fixed mixed-width target
with all independent outer A_sigma motions cannot be supplied merely by
the circular linear gain and a full Laurent parametrix. The positive input
is the exact zero coordinate, its actual source derivative (6.3), and the
checkable nonlinear flux completion (7.3)-(7.6).

No viable nonsymmetric original-source zero, strict boundary degree, full
actual symbol certificate, Schur rank, or inverse certificate was found.
The first remaining construction input is a finite pair with a separated
complex tube, full actual residual satisfying its root-radius inequalities,
and enough exact gained width to make the desmoothed real derivative
Fredholm. This is more specific than a request for another least-squares
decrease. A near-root still has to be found; the coordinate does not create
one from the auxiliary C3 input.

Memory was searched before this argument. No accepted duplicate of this
actual-source nonlinear width countertest or zero-coordinate construction
was found. The earlier C1 findings and the C3 proof are advisory only; no
unverified statement from them is used as a brick. Historical R014's full
symbol/commutator/whole-Schur method remains a valuable LINEAR mechanism.
The present negative result does not alter its exact reviewed scope.

Primary sources consulted:

* NIST DLMF 10.7.1 and 10.7.4, real a decreasing to zero with fixed orders
  zero and one: Y0(a)~(2/pi)log a and Y1(a)~-2/(pi a). The all-order bound
  needed here is then proved by the exact recurrence, not assumed from
  fixed-order asymptotics. DLMF 10.6.1 gives
  Y_(n+1)=(2n/a)Y_n-Y_(n-1). The exact Wronskian convention is DLMF 10.5.
  URLs: https://dlmf.nist.gov/10.7 , https://dlmf.nist.gov/10.6 .
* Andreas Kirsch, The domain derivative and two applications in inverse
  scattering theory, Inverse Problems 9 (1993), 81-96, Theorem 2.1 and
  Section 2, pp. 83-88. Its precise domain-derivative characterization is
  the outgoing Helmholtz solution with boundary value -(velocity.nu)
  partial_nu U for fixed k,d. The paper states N=2,3 but writes its proof
  for N=3. The fixed-domain differentiation was read in the saved exact
  PDF/text; the planar complete Hankel kernel and jumps in (6.1)-(6.2)
  are supplied explicitly here rather than importing spherical formulas.
  DOI 10.1088/0266-5611/9/1/005; no arXiv identifier is known or asserted.

The targeted Matlas query for a parameter-dependent Helmholtz zero graph
returned unrelated results, none used. The graph in Section 5 is proved
by the explicit holomorphic contraction instead of quoting an unidentified
implicit-function theorem. No new literature theorem pays the finite root.

Operations: no mathematical computation, no extra actor, no fact_submit,
no external message/publication, and no model/account/Goal change. The
required report and internal findings accompany this author manuscript.
The original fixed-plane-wave target remains OPEN.
