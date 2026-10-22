# F2 — finite Killing derivatives with the actual second-wall forcing

Status: complete finite Cauchy/source identity candidate; unverified helper advice, not a fact. No fact_submit.
UTC first save: 2026-10-13T03:13:22 UTC (stage hard stop 03:33:50.871359).

Scope: k>0 and the unit plane wave p(x)=exp(ik d dot x) are fixed.
Each original U_j=p+s_j solves the sound-soft problem on its entire
connected own exterior G_j, with complete smooth boundary Gamma_j.
The global identities below require no exact X geometry and hold for
each such original field separately. For the local application ONLY,
assume the full exact circular two-wall/actual analytic entrance of
24e75b775030b033 and 652aba28e912217b, with their actual sides, common
exterior sector, and no-other-wall conditions. Here R is that circle's
radius, alpha is pi/3 or 2pi/3, v_2=(cos alpha,sin alpha), and w_2 is its
positive quarter turn. In the local leading-jet calculation n denotes
the ACTUAL first nonzero order, which may exceed the lower cutoff named
n in the source. Thus n is an existing multiple-of-three resonance,
m=mu(n)>r, and no mode, geometry, or root is chosen to force it.

Main result: F2.21–F2.24 give the complete finite Cauchy matrix and whole
original-source pairing. F2.3–F2.8 show the exact local second-wall
forcing; F2.26–F2.29 retain the complete weighted-detector volume source.
These are candidate identities, not a proof of analytic-kernel exclusion.

Let K=(a_axis cross (x-o)) dot grad be the globally defined axial rotation,
so K=partial_theta in the exact circle chart. Put H=Delta+k^2. For every
finite polynomial P and each ORIGINAL actual exterior field U_j=p+s_j,

    H[P(K)U_j]=0 on G_j,
    (partial_R-Lambda_out)P(K)U_j
       =P(K)(partial_R-Lambda_out)p on an enclosing sphere.       (F2.1)

The second equality uses a sphere centered at o, where K is tangent and
commutes with both radial differentiation and the outgoing DtN map. It
retains P(K)s_j, the derivative of the whole response; P(K)U_j is not
asserted to obey the second zero wall.

For the exact second wall write B_2 U(theta,t)=U(theta,t v_2+f w_2),
f=a_2 t^4+g(theta)t^5, g=epsilon cos(r theta), and N_2=w_2 dot grad_(X,Y).
Differentiation at fixed t gives the exact first commutator

    B_2 K U = partial_theta(B_2 U)-g'(theta)t^5 B_2 N_2 U,
    B_2 K U = -g'(theta)t^5 B_2 N_2 U       when B_2 U=0.          (F2.2)

On the exact first wall, whose defining function is theta-independent,
B_1 K U=0. Thus even the first propagated derivative has a definite
second-wall forcing. All further finite projections must retain its
higher-order commutators. Their full finite formula and the whole
original-exterior source pairing are supplied below.

Sources opened: fixed PROBLEM; stage TASK; 24e75b775030b033 statement and
proof sections 1–3; 652aba28e912217b statement. Native fact_search/get were
attempted first and returned tool errors; exact project fact files used
as the task expressly permits. At first save no sibling draft had been read; later exposure is recorded in SOURCE_LEDGER.md.

## First finite annihilator and its unpaid boundary term

For the ACTUAL first nonzero degree n write V_n=F H_n, where
F=c_+ exp(i m theta)+c_- exp(-i m theta), m=mu(n). The accepted
source theorem gives this only for an existing n; no root is selected.
Take W=(K^2+m^2)U. It is a legitimate actual-exterior Helmholtz field
and its leading carrier coefficient is zero. But exact wall composition
at degree n+4 gives

    [t^(n+4)]B_2 W=-n cos(n alpha)(g''F+2g'F').          (F2.3)

More generally that coefficient is
-n cos(n alpha)[P(partial_theta),g]F for W=P(K)U. Indeed the only
non-theta-constant wall coefficient contributing a commutator at this
first degree is the single displacement g t^5 of V_n. Every other term
commutes at this order. The theta-independent restoring multiplier
(1-kappa X)^(-1/2) changes no first nonzero commutator coefficient.
For g=epsilon cos(r theta), m>r, the outer frequencies +/- (m+r)
in (F2.3) have coefficients

    n cos(n alpha) epsilon*r*(r+2m)c_+/2,
    n cos(n alpha) epsilon*r*(r+2m)c_-/2,

respectively. They are distinct, and at least one is nonzero. This is the
explicit source retained when the finite carrier annihilator is used.

## Exact finite normal-jet implementation

Use orthonormal transverse coordinates (t,b) along (v_2,w_2). Write
f(theta,t)=a_2 t^4+g(theta)t^5 and rho=b-f(theta,t). Set

    uhat(theta,t,rho)=U(theta,t v_2+(rho+f(theta,t))w_2),
    h_l(theta,t)=partial_rho^l uhat(theta,t,0).

These are jets of the SAME actual germ, and h_0=0. The original rotation
is pulled back to D=partial_theta-f_theta partial_rho. For every j>=1,

    B_2 K^j U
      = sum_(l=1)^j (-1)^l j!/l!
          sum_(a_1+...+a_l+b=j; a_i>=1,b>=0)
          (prod_i partial_theta^(a_i)f)/(a_1!...a_l! b!)
             partial_theta^b h_l.                           (F2.4)

Proof: with an auxiliary scalar z, differentiate at z=0 the exact identity

    U(theta+z,t v_2+f(theta,t)w_2)
      =uhat(theta+z,t,f(theta,t)-f(theta+z,t)).

Only l<=j contributes to its jth derivative; finite Taylor's formula
therefore proves (F2.4) without any infinite-order closure assumption.
In particular

    B_2 K U=-f_theta h_1,
    B_2 K^2 U=-f_thetatheta h_1-2f_theta partial_theta h_1
                                      +f_theta^2 h_2.       (F2.5)

Here is the COMPLETE PDE closure of h_2. Put c=cos(alpha), s=sin(alpha),
X=c t-s(rho+f), A=(R-X)^(-2), B=(R-X)^(-1). The original physical U
satisfies

    U_XX+U_YY-B U_X+A U_thetatheta+k^2 U=0.

In (theta,t,rho) variables this is exactly

    (1+f_t^2+A f_theta^2) uhat_rhorho
      -2f_t uhat_trho-2A f_theta uhat_thetarho
      +uhat_tt+A uhat_thetatheta-B c uhat_t+k^2 uhat
      +[-f_tt+B(c f_t+s)-A f_thetatheta]uhat_rho=0.    (F2.6)

Evaluate coefficients A,B at rho=0 and set J=1+f_t^2+A f_theta^2>0.
Since all tangential derivatives of h_0 vanish,

    h_2=J^(-1){2f_t partial_t h_1+2A f_theta partial_theta h_1
           +[f_tt-B(c f_t+s)+A f_thetatheta]h_1}.      (F2.7)

Differentiating (F2.6) l times in rho determines h_(l+2) from the
already retained h_0,...,h_(l+1) and their tangential derivatives. The
coefficient of the new h_(l+2) is J>0. Thus any FIXED finite polynomial
P(K) has a genuine finite Cauchy formula with explicit PDE remainders;
no resonance inverse, formal seed deletion, or common convergence claim
is involved.

For either physical orientation choose sigma in {+1,-1} so that the
actual material-outward normal on this patch is

    nu=sigma [w_2^phys-f_t v_2^phys-(f_theta/(R-X))e_theta]/sqrt(J).

Then h_1=sigma q/sqrt(J), q=partial_nu U, and

    K dot nu=-sigma f_theta/sqrt(J),
    B_2 KU=(K dot nu)q.                                (F2.8)

This keeps the angular slope as well as the meridional slope. In
particular neither sqrt(1+f_t^2) nor a transverse-only normal may replace
sqrt(J). All calculations take place in the existing analytic germ;
the globally propagated quantity is the differential field P(K)U on G_j.

## Whole original-exterior consumer: exact torque and full response

This section implements the main's 03:16 follow-up. It is global on EACH
original G_j and does not discard the rest of either complete wall.
Let nu_j point from material into its own exterior, q_j=partial_nu_j U_j,
a_j=K dot nu_j, and H_j=div_Gamma_j nu_j. All quantities below use the
physical U_j, not its conjugate V. Since K is a Euclidean Killing field,

    [Delta,K]=0,
    KU_j|Gamma_j=a_j q_j,
    partial_nu_j KU_j=K_T dot grad_Gamma_j q_j-H_j a_j q_j,
    K_T=K-a_j nu_j.                                    (F2.9)

To prove the last line, differentiate KU along nu. The term
(D_nu K) dot nu is zero because D K is skew. On a zero Dirichlet wall,
Hess U(nu,T)=Tq and U_nunu=-H_j q; these give (F2.9) directly.

For any radius L enclosing the complete obstacles, apply the second
Green identity on G_j intersect B_L(o) to U_j and KU_j. The inner normal
of that truncated exterior is -nu_j. One obtains

    -int_Gamma_j a_j |q_j|^2
      =int_S_L [bar U_j partial_L(KU_j)
                         -(KU_j)partial_L bar U_j].     (F2.10)

This is an exact finite-radius equality. K is tangent to S_L, commutes
with partial_L and with Lambda_out there. Therefore for any finite P,

    C_L(P(K)U_j):=(partial_L-Lambda_out)P(K)U_j
                     =P(K)C_L p.                      (F2.11)

In particular both the complete outgoing response and original p occur
in (F2.10); the differentiated field is not declared outgoing.

The full right side of (F2.10) can also be evaluated explicitly in FF4.
Define the far field about o by

    s_j(o+rho omega)=exp(ik rho)F_o(omega)/(4pi rho)+O(rho^(-2)),
    A=exp(ik d dot o),  p(o+rho omega)=A exp(ik rho d dot omega),
    K_omega=(a_axis cross omega) dot grad_(S^2).

If F in PROBLEM is based at the original coordinate origin, then
F_o(omega)=exp(ik omega dot o)F(omega). Equal original far fields give
one and the same F_o. The exact resulting scalar identity is

    int_Gamma_j (K dot nu_j)|q_j|^2
       = 2 Re{bar A (K_omega F_o)(d)}
          + k/(8pi^2) Im int_(S^2) bar F_o K_omega F_o.   (F2.12)

Proof of every term: write B_L(f,g)=int_S_L(f partial_L g-g partial_L f).
For an entire Helmholtz test exp(-ik d dot(x-o)) and an outgoing field w
with FF4 amplitude F_w about o, Green representation gives
B_L(exp(-ik d dot(x-o)),w)=-F_w(d). This follows by applying Green's
formula outside S_L with outgoing fundamental solution exp(ik|x-y|)/
(4pi|x-y|), then taking its coefficient at infinity. Thus

    B_L(bar p,Ks_j)=-bar A(K_omega F_o)(d).

Integration by parts in the angular Killing field on the COMPLETE
sphere gives B_L(Kf,g)=-B_L(f,Kg). Conjugation then gives

    B_L(bar s_j,Kp)=-A overline{(K_omega F_o)(d)}.

The incident-incident term B_L(bar p,Kp) is zero: both fields are entire,
so Green's identity on B_L has no inner boundary. Finally, smooth
outgoing spherical expansion, differentiated a fixed finite number of
times, gives

    lim_(L->infinity) B_L(bar s_j,Ks_j)
       = i k/(8pi^2) int_(S^2)bar F_o K_omega F_o.

The last integral is purely imaginary because K_omega is skew adjoint
on S^2. Combine these four terms with (F2.10) to obtain (F2.12). This
uses only the given full F and its observation-angle derivative, never
an incident-angle derivative or another physical illumination.

Consequently the original equal-data pair satisfies the WHOLE-WALL
coupling

    int_Gamma_1 (K dot nu_1)|q_1|^2
       =int_Gamma_2 (K dot nu_2)|q_2|^2.                 (F2.13)

The local second-wall contribution occurring in F1 has a precise place
inside (F2.12). On its exact parametrized patch,

    dS=(R-X)sqrt(J) dtheta dt,
    (K dot nu)|q|^2 dS=-sigma(R-X) f_theta |q|^2 dtheta dt
                     =-sigma R f_theta J
                             |partial_(w_2)V|^2 dtheta dt,    (F2.14)

where V=sqrt((R-X)/R)U and sigma is the actual side from (F2.8).
The rotational first-wall patch contributes zero. If T_patch denotes
(F2.14)'s integral, the EXACT unremoved remainder is

    T_patch + int_(Gamma_j minus patch) (K dot nu_j)|q_j|^2
       =2 Re{bar A(K_omega F_o)(d)}
          +k/(8pi^2) Im int bar F_o K_omega F_o.          (F2.15)

No smallness or sign of the complement term is known. It includes every
other portion of the complete original wall. Equal far fields do not
make either scalar on the right zero. Even at axial incidence, where
Kp=0 and the evaluation derivative vanishes at d, the scattered angular
momentum integral remains; it cannot be silently dropped.

## Full finite-polynomial pairing and a nonnegative radiation term

The same Green calculation has a useful finite-order extension, stronger
than merely repeating the first commutator. Let P have real coefficients,
b_P=P(K)U|Gamma and q_P=partial_nu P(K)U on one COMPLETE original wall.
Define Q(z)=P(-z)P(z). Angular integration by parts is performed ONLY on
the complete exterior sphere, where K preserves area and normal. Then

    int_Gamma bar q b_P
       =bar A[P(K_omega)F_o](d)
          -A overline{[P(-K_omega)F_o](d)}
          -i k/(8pi^2) int_(S^2)bar F_o P(K_omega)F_o.  (F2.16)

This follows from the same four terms used above; each of finitely many
K derivatives is retained. In particular P=1 reproduces the exact FF4
optical theorem, Im(bar A F_o(d))=k||F_o||_2^2/(16pi^2), checking the
normalization and signs independently of the P=K calculation.

Apply Green to P(K)U with itself and move the P derivatives on the outer
sphere, never on a noninvariant wall. This gives the exact whole-response
radiation budget

    Im int_Gamma bar b_P q_P
       =-Im{bar A[Q(K_omega)F_o](d)}
                         +k/(16pi^2)||P(K_omega)F_o||_2^2.      (F2.17)

All boundary Cauchy terms in (F2.17) are those of the SAME original U,
computed by the finite wall commutators/PDE above. The radiation term
is nonnegative; the forward source derivative and whole boundary load
are still present, so this is not by itself a coercive estimate.

For P=K, its entire wall load simplifies to

    int_Gamma a Im(bar q K_T dot grad_Gamma q)
       =Im{bar A(K_omega^2 F_o)(d)}
                          +k/(16pi^2)||K_omega F_o||_2^2.      (F2.18)

It includes the complete normal response in (F2.9); the curvature term
is real and drops only AFTER taking imaginary parts. There is also the
exact second boundary formula

    K^2 U|Gamma
       =2a K_T dot grad_Gamma q
                          +div_Gamma(a K_T) q.          (F2.19)

Proof: write Hess U in the tangential/normal decomposition. Its TT
part is q II, its T-nu part is Tq, and its nu-nu part is -H q. The
coefficient multiplying q is II(K_T,K_T)-H a^2+(D_K K) dot nu.
Since D K is skew, div_Gamma K_T=-aH and
K_T a=(D_(K_T)K) dot nu+II(K_T,K_T); therefore that coefficient is
exactly div_Gamma(a K_T). This also checks that the operator in
(F2.19) is skew adjoint on a closed complete wall. Its integrated real
part is zero without deleting any patch.

For the carrier annihilator P(z)=z^2+m^2, retain Q(z)=(z^2+m^2)^2 in
(F2.17). Its boundary value is still (F2.19), because U=0, and its normal
value is q_(K^2)+m^2 q. Neither term may be replaced by zero. Its outer
source is explicitly nonzero even for axial incidence: the spherical
mean of C_L p on S_L(o) is A exp(-ikL)/L. Hence

    mean_(S^2) C_L[(K^2+m^2)U]=m^2 A exp(-ikL)/L !=0.   (F2.20)

To verify this, the mean of p is A j_0(kL)=A sin(kL)/(kL); the outgoing
DtN eigenvalue on constants is ik-1/L. Direct differentiation gives
(partial_L-ik+1/L)j_0(kL)=exp(-ikL)/L. Every positive K power has zero
spherical mean, so only P(0)=m^2 remains. No added incident direction,
frequency, measurement, or rotationally symmetric obstacle is assumed.

**First remaining arrow, now explicit.** The finite carrier-annihilating
field has (i) the forced local second-wall Cauchy data F2.3–F2.8, (ii) the
whole original-wall signed loads F2.15/F2.17, and (iii) the nonzero complete
source channel F2.20. To exclude it one must prove a bound or cancellation
of the WHOLE boundary/forward terms in F2.17 from the original two-wall
constraints. The current local signed load controls neither the rest of
either original wall nor the forward source derivative. No such bound is
proved here. All displayed identities are author derivations, not new
accepted facts; K=0, X, N, CB and SC remain unproved by this manuscript.

## A closed finite Cauchy matrix on every complete original wall

There is a direct implementation of all finite derivatives that retains
normal and tangential coupling everywhere on the original boundary.
It uses no local Fourier projection or analytic inverse. On a complete
smooth Gamma with material-outward normal nu set

    a=K dot nu, V=K-a nu, H=div_Gamma nu,
    A_Gamma=V dot grad_Gamma,
    B_Gamma=-div_Gamma(a grad_Gamma)-k^2 a,
    C_K = [ A_Gamma       a              ]
          [ B_Gamma      A_Gamma-Ha     ].              (F2.21)

For EVERY actual Helmholtz solution u smooth up to Gamma, with its
Cauchy pair c(u)=(b,r)=(u|Gamma,partial_nu u|Gamma), one has exactly

    c(Ku)=C_K c(u),
    c(P(K)U)=P(C_K)(0,q).                              (F2.22)

These are finite differential formulas; P(C_K) uses its genuine
noncommuting variable coefficients. In particular

    b_(K^2)=A_Gamma(aq)+a(A_Gamma-Ha)q,
    q_(K^2)=B_Gamma(aq)+(A_Gamma-Ha)^2 q.               (F2.23)

The first line equals (F2.19). Thus F2.17 can be evaluated on the ENTIRE
original wall as the explicit finite expression

    Im int_Gamma overline{[P(C_K)(0,q)]_1}
                              [P(C_K)(0,q)]_2
       =-Im{bar A[Q(K_omega)F_o](d)}
                         +k/(16pi^2)||P(K_omega)F_o||_2^2.     (F2.24)

Proof of the lower row of (F2.21): the tangential gradient of a is
S V-D_nu K, where S=D_Gamma nu; skewness of D K proves this identity
by pairing with any tangent vector. Consequently

    partial_nu Ku
      =V dot grad_Gamma r-Ha r
         -a(Delta_Gamma+k^2)b-grad_Gamma a dot grad_Gamma b.

This is precisely the asserted lower row. The top row is the ordinary
tangential/normal decomposition of K. Repetition is legitimate because
[Delta+k^2,K]=0, so each K^m U is again an actual solution on the SAME
exterior. No formal mode is substituted for it.

This coupled matrix also exposes why the identities alone have no sign.
On a complete closed Gamma, div_Gamma V=-Ha and hence
A_Gamma^*=-A_Gamma+Ha, while B_Gamma is formally self adjoint. If
J_symp=[0 I; -I 0], then

    C_K^* J_symp+J_symp C_K=0.                         (F2.25)

Direct block multiplication proves this equality; integration by parts
has no artificial edge because Gamma is complete. It is a skewness law
for the Cauchy flux, not a positive quadratic-form bound. In particular
the true source term in F2.24 cannot be erased by treating a local
projected germ as another homogeneous two-wall field.

## F1's weighted angular detector: the exact global forcing that remains

After reading the fixed F1 draft's signed-current and weighted-detector
sections (03:27 UTC), the following is a complementary GLOBAL coupling;
it is not an independent review of F1's coefficient calculation.
Let psi be any real smooth ambient function equal to 1 outside a compact
set, and set w=psi KU on the actual original G_j. Then

    (Delta+k^2)w=R_psi,
    R_psi=(Delta psi)KU+2 grad psi dot grad(KU),
    w|Gamma_j=psi (K dot nu_j)q_j.                       (F2.26)

The forcing is compactly supported and includes the full U=p+s. At
infinity w=KU, so its incident and outgoing pieces are exactly Kp and Ks.
Green's identity with bar U on the complete truncated G_j gives

    int_Gamma_j psi(K dot nu_j)|q_j|^2
       -int_G_j bar U_j R_psi
       =2 Re{bar A(K_omega F_o)(d)}
           +k/(8pi^2) Im int bar F_o K_omega F_o.         (F2.27)

The volume integral is finite because R_psi has compact support. Its
imaginary part is zero in this identity; neither its real part nor its
sign is omitted. Formula F2.27 is the finite scalar consumer for the
weighted local detector, with all original walls and the full outgoing
response retained.

Here is an explicit whole transition source. In the exact circle tube
choose a rotational cutoff chi(X,Y), equal to 1 on the chosen smaller
wall patch and zero outside the tube. Put

    psi=1+chi(X,Y)(phi(theta)-1),

where the product is smoothly extended by zero off the tube; the tube
avoids the rotation axis. Thus psi is globally smooth, even though theta
by itself would not define a smooth global angular weight at that axis.
Since grad chi dot grad phi=0, the COMPLETE forcing is

    R_psi=chi(R-X)^(-2)[phi'' KU+2phi' K^2 U]
           +(phi-1)[(Delta chi)KU+2grad chi dot grad(KU)].       (F2.28)

In this equation Delta chi and grad chi are the actual Euclidean ones,
including the circle-metric drift. The second bracket contains precisely
the meridional transition derivatives that cannot be replaced by zero.
On chi=1, choose phi=-sigma g' with the actual wall orientation sigma
of F2.8 (or the sign adjusted for the selected negative-t ray). Then
psi(K dot nu)dS has the corresponding nonnegative local factor
(R-X)(g')^2 |t|^5 dtheta dt. This local sign does not extend to all of
Gamma_j, nor does it control the volume term in F2.27.

Expanding U=p+s, that unremoved volume source is exactly

    int_G (bar p+bar s){(Delta psi)K(p+s)
                           +2grad psi dot grad[K(p+s)]}.       (F2.29)

It has all four incident/response pairings; no response or mixed term
has been absorbed into a nominally homogeneous field. Equal far fields
make the right side of F2.27 the same for the two original obstacles,
but do not separately bound either complete volume integral. This is
the precise next estimate required by the weighted F1 consumer.

A final exact limitation on cutoff optimization follows by subtracting
F2.27 for two real weights agreeing near the complete Gamma and outside
a compact set: their volume functionals int_G bar U R_psi are equal.
Equivalently their difference is a compactly supported Green commutator
with zero boundary trace. Altering only the intermediate extension thus
cannot shrink this complete signed number; a useful new estimate must
use the actual source and wall constraints, not an uncharged cutoff.
