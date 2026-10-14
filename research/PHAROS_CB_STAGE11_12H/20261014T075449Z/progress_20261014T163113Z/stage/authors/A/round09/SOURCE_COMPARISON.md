# Full polarized consumer at the original orthogonal loop

PHAROS. AUTHOR_UNVERIFIED, part of the single A08 proof. No submission.
All formulas below concern the original actual fields. They neither vary
a density nor construct a physical pair. Accepted 19b5305b7bbd1e8b is
the whole finite-period/source input, including Delta=0 and both actual
relations. Its exact statement is carried in ACCEPTED_SOURCE_INTERFACE.md.
The A05 author comparison and the old nested phase scrutiny were read as
overlap checks, not used as accepted results.

## 1. Both actual phase columns, with their whole forced tails

Use the exact setting of statement part 4. The actual common one-sided
jet and two distinct real origins follow from e134fee5ad2d6fa8 and the
entrance already retained in ca96da6a801f83a9. Rotate by its one constant
phase phi_0, and in this file write q_i for e^(-i phi_0)q_i and W for
e^(-i phi_0)W. This is a mathematical description of the same physical
field; the original p remains fixed, and its rotated occurrence is always
e^(-i phi_0)p. Write a_i=Re q_i,b_i=Im q_i.

Let a=f_(1,2), e=f_(2,2), sigma_j=(-1)^(j/2),
gamma_n=alpha>0,gamma_m=beta!=0. The accepted complete first odd section
and the actual conormal calculation in ca96da6a801f83a9 give

    q_1[j]=gamma_j j h_j t^(j-1)
                    {1+[x/2-(j+1)e]t}+O(t^(j+1)),
    q_2[j]=-gamma_j j sigma_j h_j t^(j-1)
                    {1+[y/2+(j+1)a]t}+O(t^(j+1)),       (1.1)
    dS_1=(1-xt+O(t^2))dsdt,
    dS_2=(1-yt+O(t^2))dsdt.

Here j=n gives a_i and j=m gives b_i. Every remainder is that of the
ACTUAL phase column, uniformly with any fixed finite number of s and
t derivatives in the compact tube. It includes every lower forced
section, every later real origin and every homogeneous constant.
No even state has been set to zero to obtain (1.1).

For clarity about the finite data used later, the entire third-period
prescription of 19b530 has all wall coefficients through nine, all
Qhat_0,...,Qhat_6, both binomial wall sums, and the complete states Z1,Z2
with their descendants. Its actual based periodic functions are

    I_R=wJ, I_R'=rho_1 R,
    J5(s)=integral_0^s rho_2 Q5, T7(s)=integral_0^s rho_2 Q7,
    Q5=Vstar(f_(1,5)+f_(2,5))+4L5,
    Q7=f_(1,7)+f_(2,7)+B6,
    J_nm=(D9/2)J5+12D1 T7,
    p_nm=integral rho_1 R J_nm.                           (1.2)

The complete definitions of R,L5,B6,Vstar, all extraction operators and
R_nm are unchanged in the accepted interface. In particular (1.2) does
not mean that Q5 or Q7 is separately a freely selected load. Their
periods vanish, their based primitives vanish at both endpoints, and
all their constant-response descendants remain. We use no part of the
323KB raw coefficient expansion as a new calculation.

## 2. The whole signed collars really have zero relative trace

The tube frame has material-to-fluid normals e_2 for wall 1 and e_1
for wall 2. For sufficiently small tube radius the common fluid sector
X>0,Y>0 (with the actual curved endpoints) is in E; it is the only local
sector lying in both own fluids. On its wall-1 edge U_2=U_1=0 and the
two exposed one-sided normal derivatives agree. On the negative signed
wall-1 branch the other obstacle is material, so U_2^0=0. Consequently
Tr W=0 on BOTH signed halves of the wall-1 collar. Its two slope cases
are (a_+,a_-)=(0,-q_1) and (q_1,0), respectively. On wall 2 they are
(0,q_2) and (-q_2,0). Thus the positive-part wall restrictions are exactly

    mu_(1,phi)=(Re(e^(-i phi)q_1))_+ dS_1,
    mu_(2,phi)=(-Re(e^(-i phi)q_2))_+ dS_2.               (2.1)

At the intersection curve q_i=0 (origins are at least two), and the
no-edge proof in PROOF.md excludes extra curve mass. This calculation
uses only this exposed collar. It does not assert zero relative trace
on the remaining parts of either complete original wall.

The scalar average has density |q_i|. Subtract the FULL real-projection
amplitude, using the exact identity

    |q_i|-|a_i|=b_i^2/(sqrt(a_i^2+b_i^2)+|a_i|).

Since (1.1) bounds |a_i| below by c|t|^(n-1) uniformly for small nonzero
t, substitution gives (12). The total over both collars |t|<epsilon is

    sum_i integral (|q_i|-|a_i|)dS_i
       =[2beta^2m^2/(alpha n(2m-n))]epsilon^(2m-n)
                  integral_0^L h_m^2/h_n ds+O(epsilon^(2m-n+1)). (2.2)

This positive quantity contains beta squared, whereas the skew source
below contains alpha beta. It cannot supply the missing mixed sign.
For the second harmonic, (4.1) of PROOF.md gives on each collar

    3pi average e^(2i phi)mu_(i,phi)=q_i^2/|q_i| dS_i.

Its imaginary part is 2a_i b_i/sqrt(a_i^2+b_i^2), which yields exactly
(13). This retains the sign of beta and the parity sigma_n sigma_m.
The expansion is obtained from the exact quotient, not from a phase
Taylor expansion that fails near cos phi=0.

## 3. The first nonlinear phase source: all internal nodal layers

Here the complete leading bulk term is computed, not labeled a remainder.
Let (X,Y)=(r cos theta,r sin theta), and

    Qocc=(pi/2,pi) union (3pi/2,2pi),
    A_nm(theta)=1_Qocc sign(sin(n theta))sin(m theta).

In the upper-left actual one-material sector W is the first field;
in the lower-right sector it is minus the second. In E and in both
materials it is zero. The common actual finite jets, with real positive
gauge (1-xX-yY)^(1/2), imply in these sectors

    Re W= +/- alpha h_n r^n sin(n theta)+O(r^(n+1)),
    Im W= +/- beta h_m r^m sin(m theta)+O(r^(m+1)),        (3.1)

where the signs are + in the upper-left sector and - in the lower-right.
The curved walls differ from the axes by O(r). All finite forced sections
remain in the O terms. Since |Im H_2(W)|<=2|Im W|, dominated convergence
on compact rescaled tubes gives

    epsilon^(-m) Im H_2(W(Phi(s,epsilon X,epsilon Y)))
       -> V_nm(s,r,theta)=2beta h_m(s)r^m A_nm(theta)      (3.2)

in local L^1. Away from the finitely many rays sin(n theta)=0 this follows
by division by the nonzero leading real coefficient. The bound just
given pays the shrinking neighborhoods of ALL those rays, where such
division is impermissible. The actual forced sections can move a ray
or create a narrow phase layer; they have not been set to zero there.

The complete normalized source also converges as a distribution. Precisely,
for a smooth test eta(s,X,Y) compactly supported in the tube coordinates,
let eta_e(Phi(s,X,Y))=eta(s,X/epsilon,Y/epsilon). Then

    epsilon^(-m)<L Im H_2(W),eta_e>
          -> integral V_nm Delta_(X,Y)eta ds dX dY.       (3.3)

To check this, move L onto eta_e. The tube volume is
epsilon^2(1-epsilon xX-epsilon yY)ds dX dY. Its scaled Laplacian has
leading Delta_(X,Y); curvature first derivatives cost epsilon and the
entire (partial_s-tau partial_theta) and k^2 parts cost epsilon^2.
After integration by parts all coefficient errors act on eta, and the
uniform L^1 bound in (3.2) makes them tend to zero. Thus no derivative
bound for a singular phase has been assumed. This is a distributional
limit, not a claim of bounded total variations at this rescaled order.

Let theta_l=l pi/n, and let Jset be the finite set of integers l for
which theta_l is strictly inside Qocc. Differentiating the piecewise
smooth function A_nm as a distribution gives the FULL limiting source:

    Delta_(X,Y)V_nm = r^(m-2) { Waxes+Ninside },
    Waxes=2beta m h_m[delta_0+delta_pi
                    +sigma_n sigma_m(delta_(pi/2)+delta_(3pi/2))],
    Ninside=4beta h_m sum_(l in Jset)(-1)^l
       [m cos(m theta_l)delta_(theta_l)
                            +sin(m theta_l)delta'_(theta_l)].     (3.4)

Angular deltas are distributions in theta; delta' acts by minus the
angular derivative of a test, and the volume element is r dr dtheta ds.
At an internal ray, sign(sin n theta) has jump 2(-1)^l. Thus the jumps
of V_nm/r^m and its angular derivative are respectively
4beta h_m(-1)^l sin(m theta_l) and
4beta m h_m(-1)^l cos(m theta_l). This proves every coefficient in
Ninside. At the four sector endpoints the function vanishes and its
normal derivative jumps give Waxes, agreeing independently with (13).
There is no source at r=0: the small-circle boundary terms are O(r^m)
and m>=4.

By (6) of the statement, Ninside is the exact limit of the combined
INTERIOR source Im K_2-3 Im(omega^2)a dx. The wall contribution has
already been evaluated independently, so (3.3) identifies the remaining
limit with no omitted term. In particular an internal nodal layer can
produce a signed delta-prime in this normalized limit. This does not
contradict the finite-measure assertion for each unscaled source; it
expresses cancellation inside a layer whose rescaled variation need
not be bounded. It supplies no positive source bound.

## 4. The actual unit-plane test and its full leading cutoff payment

There is an explicit scalar check of all terms in (3.4). Define

    I_nm=integral_0^(2pi) A_nm(theta)dtheta.

Then

    I_nm=2n/m if m/n is an odd positive integer, and I_nm=0 otherwise. (4.1)

Here m>n, so the first case has odd quotient at least three. To verify
(4.1) without an infinite expansion, write n=2a0,m=2b0. On one quadrant
the integral reduces, after x=2theta and the constant parity signs, to

    (1/(2b0)) sum_(l=0)^(a0-1)(-1)^l
        [cos(b0 l pi/a0)-cos(b0(l+1)pi/a0)].

The finite geometric sum with ratio -exp(i b0 pi/a0) is zero in the
resulting expression unless that ratio is one. When it is one the
sum gives a0/b0. The two occupied quadrants have the same sign product;
in the exceptional case it is +1. This proves (4.1).

The angular integral of the ENTIRE brace in (3.4) is

    2beta h_m m^2 I_nm.                                 (4.2)

The walls alone give 4beta m h_m(1+sigma_n sigma_m). Therefore the
complete internal contribution has angular integral

    2beta h_m m^2 I_nm-4beta m h_m(1+sigma_n sigma_m).      (4.3)

Let chi be smooth radial, compactly supported and one near zero,
J_m^chi=integral_0^infinity chi(v)v^(m-1)dv, and let zeta(s) be smooth
periodic. Use the actual test zeta(s)chi(r/epsilon)bar p(x) in (8).
Its leading source coefficient, by (3.3)--(4.2), is

    2beta m^2 I_nm J_m^chi
                       integral_0^L zeta(s)bar p(gamma(s))h_m(s)ds. (4.4)

The full Green defect has exactly this coefficient. Its transverse
radial integral is

    integral_0^infinity v^(m+1)[chi''(v)+chi'(v)/v]dv
                      =m^2 J_m^chi,                    (4.5)

by two integrations by parts; the boundary terms vanish at infinity
and at zero because m>0 and chi is constant there. Derivatives of p,
zeta, the tube metric and its longitudinal terms are one or two powers
later. They remain in the exact equality (8), and (3.3) proves that they
do not change this first coefficient. Thus (4.4) is paid, not set to zero
by the global entire-test identity. The cutoff is not an entire solution.

For the surviving endpoint n=2,m=4, sigma_n sigma_m=-1 and Jset is empty.
The first nonlinear source consists of opposite wall contributions;
its angular mean is zero. For n=2,m=6 the wall mean is nonzero and there
is still no internal ray, but the radial defect (4.5) pays it exactly.
These are evaluations for actual origins if they occur, not auxiliary
physical examples. For general n,m, (3.4) retains every internal ray.
No surviving discrete two-root alternative is removed by this test.

## 5. Full polarized first harmonics and the exact signed bulk quantity

Put lambda=-sigma_n sigma_m and define the actual real source columns

    sigma_R=a_1 dS_1-a_2 dS_2,
    sigma_I=b_1 dS_1-lambda b_2 dS_2.                    (5.1)

On the complete small collars, (2.1) gives exactly

    sigma_R=4 average cos phi (mu_(1,phi)+mu_(2,phi)),
    sigma_I=4 average sin phi (mu_(1,phi)+lambda mu_(2,phi)). (5.2)

All volume first harmonics of mu_phi vanish, by (5) of the statement.
Outside these zero-trace collars the nonzero-trace B_phi must be included
to reconstruct the complete source. Formula (5.2) is used only after
the stated collar cutoffs. When lambda=-1, sigma_I is the SUM of the
two physical imaginary conormals. That sum is retained.

For real smooth periodic A,B, put a_e=chi(r/epsilon)A(s),
b_e=chi(r/epsilon)B(s), with chi now even nonnegative on R and one near
zero. Define H_h=C_k*(h sigma_I) and

    mathcal B_e=<a_e sigma_R,H_(b_e)>-<b_e sigma_R,H_(a_e)>.

Every pairing is the absolutely convergent original two-wall integral.
Let Rrel=Re(e^(-i phi_0)(U_1^0-U_2^0)), so L Rrel=sigma_R.
For C_h=2grad h.grad+Delta h, the complete compact Green identity is

    mathcal B_e=mathcal V_e,
    mathcal V_e=integral Rrel(C_(a_e)H_(b_e)-C_(b_e)H_(a_e))dx. (5.3)

Indeed L(hRrel)=h sigma_R+C_hRrel and L H_h=-h sigma_I. The two
products -a_e b_e Rrel sigma_I cancel with their FULL traces; no trace
is first assigned zero. Moving C_h using its skew-adjointness gives
(5.3). Approximation in H^1 of the compact products justifies the
pairings with the single layers. Consequently the exact positive-part
version is

    mathcal V_e=4 average cos phi integral (u_phi)_+
                      (C_(a_e)H_(b_e)-C_(b_e)H_(a_e))dx. (5.4)

This is the precise signed bulk term that compensates the polarized
wall source. It uses Rrel=-Re(e^(-i phi_0)Phi_k*S), with the decomposition
(1.1) of PROOF.md on every piece. Thus it is an actual q_1,q_2 expression,
not a positive norm or an unnamed remainder.

For the full unit-plane/SUM check set
Z_lambda=Im(e^(-i phi_0)U_1^0)-lambda Im(e^(-i phi_0)U_2^0),
sigma_A^lambda=a_1dS_1-lambda a_2dS_2 and p_I=Im(e^(-i phi_0)p).
The ORIGINAL complete representations give

    C_k*sigma_I=(1-lambda)p_I-Z_lambda
                                      -(Im Phi_k)*sigma_A^lambda,
    H_h=h[(1-lambda)p_I-Z_lambda-(Im Phi_k)*sigma_A^lambda]
                                      +[C_k*,h]sigma_I. (5.5)

For lambda=-1 the first term is 2p_I and Z_lambda retains its unbounded
common-E part. Hidden common fluid retains its two own fields as well.
More explicitly, with U_i^I=Im(e^(-i phi_0)U_i), U^I its common E value,

    Z_lambda=(1-lambda)1_E U^I+1_M1 U_1^I-lambda 1_M2 U_2^I
                              +1_H(U_1^I-lambda U_2^I). (5.6)

It is zero in both materials. No compactness or outgoing assertion is
made for Z_lambda when lambda=-1.
All three h-multiple terms in (5.5) cancel in the skew as equal products
a_e b_e sigma_R; the complete commutators remain. No characteristic
annihilation is applied to this SUM source or to a nonlinear weight.

## 6. Evaluation of the first surviving mixed logarithm

This section reconstructs the required evaluation; A05 is not a premise.
Let N=n+m and M_j=integral_R chi(v)v^j dv. Set

    c_n=alpha n M_n h_n, c_m=beta m M_m h_m,
    c_1j=-x/2-(j+1)e, c_2j=-y/2+(j+1)a,
    c_R=c_1n+sigma_n c_2n, c_I=c_1m-sigma_n c_2m,
    V_R=e_1+sigma_n e_2, V_I=e_1-sigma_n e_2.

For a smooth test v the complete first source moments from (1.1) are

    <h_e sigma_R,v>=epsilon^(n+1) integral c_n h
                           [c_R v(gamma)+V_R.grad v(gamma)]ds+E_R,
    <h_e sigma_I,v>=epsilon^(m+1) integral c_m h
                           [c_I v(gamma)+V_I.grad v(gamma)]ds+E_I,
    |E_j|<=C epsilon^(j+3)||v||_(C^3), j=n,m.             (6.1)

There is the same bound with one longitudinal derivative. The leading
t^(j-1) is odd and integrates to zero. The next transverse power gives
epsilon^(j+1)M_j. The power after that is odd and again cancels; Taylor's
integral remainder has the displayed bound. The actual graph has
r=|t|(1+O(t^2)); its first cutoff correction is even after t=epsilon v
and contributes no earlier term. This proves (6.1) with all forced
sections retained in the bounded error.

Use the exact weight skew Delta_AB(s,s')=A(s)B(s')-B(s)A(s'). Replace
C_k by N_0(z)=1/(4pi|z|). The difference is O(|z|) near zero, with l-th
derivatives bounded by C_l|z|^(1-l), so its complete contribution is
O(epsilon^(N+2)) by the moment and near-region bounds below.

Split |s-s'| into |s-s'|<=Cepsilon, Cepsilon<|s-s'|<h0, and the
separated region. In the near region rescale both signed wall parameters
and s-s' by epsilon. The naive leading scale is epsilon^(N+1), but its
kernel and frozen transverse profiles are even in s-s' whereas Delta_AB
is odd in midpoint coordinates. Its integral is zero. Every unfrozen
coefficient, curvature or amplitude correction costs one more epsilon.
Same-wall and cross-wall singular majorants are respectively
1/sqrt(z^2+(v-v')^2) and 1/sqrt(z^2+v^2+v'^2); both are locally
integrable. The smooth wall charts give uniform comparable distances.
Thus the full near region is O(epsilon^(N+2)), not a missing cap.

In the middle region apply (6.1) to both source slots. A single remainder
uses four kernel derivatives; two remainders use six. Freeze in the
midpoint the profiles, frames and amplitudes. The frozen error kernel is
even in the longitudinal separation, so its product with the exact odd
skew integrates to zero. Unfreezing costs one |s-s'|, in addition to the
one in the skew. Consequently their complete integrated bounds are

    C epsilon^(N+4) integral_epsilon^h0 h^(-3)dh
      +C epsilon^(N+6) integral_epsilon^h0 h^(-5)dh
                         =O(epsilon^(N+2)).              (6.2)

The same parity reasoning applies to the integral Taylor remainders in
(6.1), so no finite list of higher coefficients is discarded. Separated
parts have smooth kernels and are O(epsilon^(N+2)). For C_k-N_0 the
weaker singular derivatives above make these bounds no larger.

Only the two leading dipoles can therefore carry a logarithm. Put
Omega_AB=A B'-B A'. The exact frame relations give

    V_R.V_I=0, V_R.V_I'=2sigma_n tau,
    Delta_AB(s,s+h)=h Omega_AB(s)+O(h^2).

For the Newton kernel,

    partial_(x,V)partial_(y,Z)N_0(x-y)
       =[V.Z-3(V.ehat)(Z.ehat)]/(4pi|x-y|^3).            (6.3)

Here ehat=(x-y)/|x-y|. On the curve the two normal projections are O(h),
so their product in (6.3), after multiplication by the skew, is integrable.
Scalar-scalar and scalar-dipole terms are also integrable. The remaining
term is 2sigma_n tau Omega_AB h^2/(4pi|h|^3). Integrating both signs of
h proves

    mathcal B_e=epsilon^(N+2) ell_AB log(1/epsilon)
                                      +O(epsilon^(N+2)),
    ell_AB=(sigma_n/pi) integral c_n c_m tau Omega_AB ds. (6.4)

This also evaluates the full signed volume quantity mathcal V_e in (5.3)
and the polarized bulk quantity (5.4). They have the same logarithmic coefficient. If ell_AB is nonzero, neither is O(epsilon^(N+2)); without an independent vanishing relation, the displayed identities do not provide that sharper bound.

For completeness its allocation to the original walls is explicit.
The real dipoles are (c_n e_1,c_n sigma_n e_2); the imaginary dipoles
are (c_m e_1,-c_m sigma_n e_2). Each cross-wall block contributes
(sigma_n/(2pi)) integral c_n c_m tau Omega_AB to ell_AB. The same-wall
logarithms are opposite, namely plus and minus
(1/(4pi)) integral Omega_AB(c_n c_m'-c_n'c_m), and cancel. The SUM case
in (5.1) is essential to these signs. Thus all four blocks have been
evaluated, not only a selected positive one.

The direct absolute-value estimate on the SAME double integral is only
|mathcal B_e|<=C epsilon^N: Delta_AB=O(|s-s'|), while the distance is
bounded below by a constant times |s-s'| near the diagonal, and the
absolute transverse source masses are O(epsilon^n),O(epsilon^m).
It is compatible with (6.4). Applying positivity to the phase measures
and taking absolute values discards precisely the signed moment
cancellations used to gain the two extra powers. This calculation does
not rule out a different, independently proved actual-source estimate.

## 7. Exact P-zero consumer and what remains unpaid

Choose A=c I_R, B=c J_nm with c=(h_n h_m|tau|)^(-1/2). Terms containing
c' cancel in Omega_AB. Since every based primitive in (1.2) is periodic,

    integral h_n h_m tau Omega_AB
      =sign(tau) integral(I_R J_nm'-J_nm I_R')
      =-2 sign(tau) p_nm.                                (7.1)

Substitute into (6.4) to obtain exactly (14) of the statement. This is
the first surviving mixed, phase-dependent source term of the full
polarized comparison. It is not supplied by the scalar mean (2.2).

For clarity the retained compensator is the ENTIRE accepted expression

    R_nm=(2D9/3) integral rho_3[Ps0 S5+K Bgeo-H3-2I R2]
          +2D9 integral rho_2 I_R L5
          +D1[C9low-(3/2) integral rho_3 Vstar D7
                                     +12 integral rho_3 J B6],     (7.2)

where Bgeo is B in the accepted interface (distinct from the test weight
B above), S5=f_(1,5)+f_(2,5), D7=f_(1,7)-f_(2,7), and every coefficient
extraction, lower state and periodic kernel in (7.2) has that fact's
complete definition. Accepted 19b5305b7bbd1e8b gives

    R_nm+p_nm=0, D9 C0-8C9=0.                            (7.3)

Thus (6.4) can equally be written with coefficient
+[2alpha beta nm M_n M_m sigma_n sign(tau)/pi]R_nm. Neither (5.3),
the second harmonic equation, nor its whole nodal-layer evaluation sets
R_nm or p_nm to zero separately. The full eighth/ninth source and both
old constants remain in the accepted relation. No regeneration or
re-submission of Delta=0 has been made.

The present method has therefore been evaluated at three distinct
levels: the full nonnested measure with both original wall traces; the
first genuinely nonlinear harmonic, including its signed interior
nodal-layer and cutoff payment for ALL actual n<m; and the mixed source
pairing with its complete p_nm logarithm. Its precise global signed
quantity is (10) of the statement, its nonlinear phase quantity is
B_2+K_2-3omega^2 a, and its polarized mixed quantity is mathcal V_e of
(5.3), explicitly a function of both actual q_i. Positivity of mu_phi
controls none of those signs without an additional source correlation.

The first unpaid arrow is an independent relation or bound on these
ACTUAL signed source quantities strong enough to contradict one of the
two alternatives in 19b530. The all-zero alternative and its discrete
nonzero two-root alternative both remain. This is scoped method
understanding, not a general impossibility result or N/X/CB/SC exclusion.
