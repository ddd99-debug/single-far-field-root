# C1: an exact grazing-source correction of the two-node cluster

max4, continuation round, 2026-10-22. **AUTHOR / UNVERIFIED.**
No fact_submit is authorized in this round. This is one proposed partial
result for the actual three-edge screen. It is not the actual illumination
theorem. The result replaces the sharp first cluster residual by four
explicit smaller continuation sources. The whole finite-screen inverse,
both real-tip traces, and every later reflection remain in the final identity.

## 1. Statement and the remaining actual pairing

Work first at k=1 and d=(1,0). Fix theta in (pi/6,pi/3),
L_minus,L_plus in [1/32,1/16], and a bounded translation interval.
Define

    phi=theta/2, eta=cos(phi), h=sin(phi),
    n=(eta,h), t=(-h,eta), u=(cos(theta),sin(theta)),
    r=R/(1+cos(theta)), P=r u,
    ell=sqrt(r)/(4eta), D=2ell,
    A=P-ell t, B=P+ell t,
    e_minus=(1,-1)/sqrt(2), e_plus=(1,1)/sqrt(2),
    M_e=L_e R, E_minus=A+M_minus e_minus,
    E_plus=B+M_plus e_plus.

The actual complete finite screen is

    T=[A,B] union (A+[0,M_minus]e_minus)
                union (B+[0,M_plus]e_plus).

Call these three edges Gamma0,Gamma_minus,Gamma_plus in the order shown.

It has the common trace/Friedrichs interpretation, including both faces,
both nodes and both tips. Set p(x)=exp(ix1), Phi(x,y)=i H0^(1)(|x-y|)/4,
and S_E q=integral_E Phi(.,y)q(y)ds_y. Thus (Delta+1)Phi=-delta.
The convention for a total field is U=p-Sq, with q the current into its
nonzero fluid sector when the other sector has zero total field.
Write D_T[f] for the actual outgoing solution with common trace f on T,
and s_T[p]=D_T[-p] for the scattered field of the original incident plane.

Here are the two prescribed panel-tail inputs. If U_A and U_B are the
coefficient-one incoming-plane Dirichlet solutions in the exposed sectors
of the infinite two-ray wedges at A and B, set

    j_A,0(s)=partial_(fluid normal) U_A(A+s t),
    j_B,0(s)=partial_(fluid normal) U_B(B-s t),
    b_A(s)=p(A)^(-1)e^(-is)[j_A,0(s)+2i eta p(A+s t)],
    b_B(s)=p(B)^(-1)e^(-is)[j_B,0(s)+2i eta p(B-s t)].       (1)

The exposed sector angles are Omega_A=5pi/4-phi and
Omega_B=5pi/4+phi. The total fields are zero in the other sectors.
Section 2 fixes their exact normalization and proves the symbol estimates
needed here. Define free potentials on the whole plane by

    E_A(x)=p(A)e^(iD) integral_0^infinity
                Phi(x,B+w t)e^(iw)b_A(D+w)dw,
    E_B(x)=p(B)e^(iD) integral_0^infinity
                Phi(x,A-w t)e^(iw)b_B(D+w)dw,
    e_cl=(E_A+E_B)|T.                                    (2)

These are precisely the two discarded panel continuations, not substitute
sources. The integrals have their ordinary oscillatory meaning, and the
kernel logarithm at w=0 is locally integrable.

Let A_R be the entire finite-screen single-layer trace operator and let
mu_(R,x)=A_R^(-1)[Phi(.,x)]. Pairings are complex bilinear, without complex
conjugation. Let H_R be any common trace for which the outgoing solution
is defined. The actual application is

    H_R=h_minus+h_plus+e_far,                              (3)

where h_e is the total Sommerfeld free-tip field minus its full-line total
field, restricted to T, and e_far is the sum of the four original
long-leg continuation potentials. Their explicit definitions are recalled
in Section 8. No estimate replacing H_R by a small norm is assumed.

The proposed conclusion is the following single cluster-correction result.
There are explicitly defined finite currents q^(1) on T, a finite field
F_R=-S_T q^(1), and four explicit continuation potentials e_cl^(1) such that

    e_cl+F_R|T=e_cl^(1),
    -<mu_(R,x),H_R+e_cl>
             =F_R(x)-<mu_(R,x),H_R+e_cl^(1)>.              (4)

For every fixed central real ball B_b={x in R^2: |x|<b} and every
nonnegative integer N,

    max_(|gamma|<=N) sup_(x in B_b)|partial_x^gamma F_R(x)|
                                          <=C_(b,N) R^(-5/4),
    ||e_cl^(1)||_(H1(T))
                  <=C D^(-3/2)[D^(-3/2)+R^(-3/2)]
                                  sqrt(log(2+R))
                  <=C R^(-3/2)sqrt(log(2+R)).              (5)

The H1 space is arclength H1 on the complete connected arc, with common
node values. Its norm bounds the common quotient trace norm by a uniform
extension. Formula (4) is an identity for the complete actual inverse.
In particular, (5) alone does not assert that its last pairing is small.

The local transfer estimate underlying (5) is an operator estimate on
outgoing symbol data, not a product of two formal diffraction amplitudes.
For each finite N it loses three symbol derivatives. It is therefore not
an asserted Neumann-series contraction on one fixed Banach space of
arbitrary traces. One exact correction is sufficient for (5).

## 2. Exact primary inputs and their outgoing phase

The wedge conventions are those of Nethercote--Assier--Abrahams,
*Analytical methods for perfect wedge diffraction: a review*,
arXiv:1905.10562v1, Sections 2.1, 5.1--5.2 and Appendix A,
Wave Motion 93 (2020), 102479, DOI 10.1016/j.wavemoti.2019.102479.
Its fluid sector is (-a,a), its incident field is
exp[-i s cos(vartheta-I)], and its vertex condition is finite energy.
The local angles for our incident plane are

    mu_A=9pi/8+phi/2, a_A=5pi/8-phi/2, I_A=-pi/8-phi/2,
    mu_B=7pi/8+phi/2, a_B=5pi/8+phi/2, I_B= pi/8-phi/2,
    vartheta=arg(x-V)-mu_V, nu_V=pi/(2a_V).

The residue-one spectral function is

    S_V(z)=nu_V cos(nu_V I_V)/[sin(nu_V z)-sin(nu_V I_V)].

The exact Sommerfeld-contour solution, or equivalently its locally
convergent series, is

    U_V=p(V)/(2pi i) integral_(gamma_++gamma_-)
                         exp(-is cos z) S_V(vartheta+z)dz,
    U_V=4nu_V p(V) sum_(m>=1) exp(-i pi nu_V m/2)
         J_(nu_V m)(s) sin(nu_V m(vartheta-a_V))
                         sin(nu_V m(I_V-a_V)).             (6)

The series fixes the pole coefficient and finite-energy tip behavior.
On either face the geometric normal current is -2i(d.N)p.
Taking that residue out and using the steepest contour
z=v+i log(sec v-tan v), -pi/2<v<pi/2, gives the remainder integrand

    p(V)e^(is)/(2pi i) exp[-s sin v tan v]
      [S_V(vartheta+pi+z)-S_V(vartheta-pi+z)](1-i sec v).

In fixed face neighborhoods the remaining spectral factors are analytic
and pole-free. Normal differentiation introduces 1/s; rescaling
v by s^(-1/2) gives

    |b_V^(j)(s)|<=C_j s^(-3/2-j), s>=1, j>=0.             (7)

To justify differentiated remainders, split |v|<=s^(-2/5), Taylor expand
the analytic factor there, and dominate each remainder by a Gaussian.
On the complement sin(v)tan(v)>=c s^(-4/5), giving exponential decay.
Repeated differentiation uses the same split and Gaussian moments.
Near zero (6) gives an integrable bound C(1+s^(nu_V-1)) for each primary
defect. In particular the outgoing sign e^(+is) in (1) is fixed by the
exact current; it is not a choice in the transfer estimate.

Only the bounds on s>=D>=1 are needed for the new correction.
No prior AUTHOR statement is used as a fact-graph predecessor here.

## 3. The complete wedge transfer to be estimated

Fix pi<Omega<2pi with Omega in a compact subinterval and put nu=pi/Omega.
In polar coordinates let the fluid wedge be 0<vartheta<Omega, let its
panel face be vartheta=0, and put the source ray at vartheta=pi. Thus the
source ray is the continuation opposite the panel face; it lies in the
fluid sector. The other face is at angle Omega. Write alpha=Omega-pi.

Let G_Omega(x,y) be the outgoing Dirichlet Green kernel, normalized by
(Delta_x+1)G_Omega=-delta_y and the Friedrichs condition at the vertex.
With s_< =min(s,w), s_> =max(s,w), its exact series is

    G_Omega(s,vartheta;w,beta)
       =i nu sum_(m>=1) J_(nu m)(s_<)H_(nu m)^(1)(s_>)
                         sin(nu m vartheta)sin(nu m beta). (8)

The coefficient follows by angular orthogonality and
J_l H_l'-J_l'H_l=2i/(pi s). The radial derivative jump is -1 after
the angular delta is inserted. This is Appendix A of the cited primary
source with its source strength A=-1, in coordinates (0,Omega).

Let Q_0(s,w) and Q_Omega(s,w) be its inward normal derivatives on the
two faces, with source (w,pi). For D>=1 and a smooth b on [D,infinity)
set

    f_D(w)=e^(iw)b(D+w),
    q_j(s)=integral_0^infinity Q_j(s,w)f_D(w)dw,
                           j in {0,Omega}.                (9)

The source amplitude has norm

    B_m(b)=max_(0<=j<=m) sup_(v>=D) v^(3/2+j)|b^(j)(v)|.

For an outgoing current q on a ray define

    J_N(q)=integral_0^1 |q(s)|ds
           +max_(0<=j<=N) sup_(s>=1)
                     s^(3/2+j)|partial_s^j(e^(-is)q(s))|.

The transfer estimate proved below is

    J_N(q_0)+J_N(q_Omega)<=C_N D^(-3/2) B_(N+3)(b),
    |q_j(s)|<=C D^(-3/2)B_3(b)s^(-2/3), 0<s<=1.           (10)

It controls the whole source ray and both complete receiving rays.
The constants are uniform on the stated compact interval of Omega.
They do not depend on an artificial cutoff of either long ray.

## 4. An exact treatment of the grazing part

Write Phi(r)=i H0^(1)(r)/4 and

    rho_+(s,w,v)=sqrt(s^2+w^2+2sw cosh v),
    C_nu(v)=cosh(nu v),
    H_nu(beta,v)=[cos(nu beta)C_nu(v)-1]
                        /[C_nu(v)-cos(nu beta)]^2.

Define two smooth functions on v>=0 by

    c_0(v)=(1/pi){nu^2[H_nu(2pi,v)-1/(C_nu(v)-1)]
          -(1/4)[H_(1/2)(2pi,v)-1/(cosh(v/2)-1)]},
    c_1(v)=(nu^2/pi)[H_nu(pi+alpha,v)-H_nu(pi-alpha,v)].    (11)

The apparent singularity of c_0 at zero is removable: each subtracted
bracket after multiplication by its squared frequency has principal
part -2/v^2. Both functions and every fixed number of derivatives decay
exponentially. One may use |c_j(v)|<=C exp(-v/2).
Moreover

                  integral_0^infinity c_j(v)dv=0.         (12)

For c_1, use
integral_0^infinity sin(beta)/(cosh x-cos beta)dx=pi-beta
for 0<beta<2pi and differentiate in beta. Its two H integrals are equal.
For c_0, integrate first over [epsilon,infinity). The H_nu(2pi) term
has integral -1/nu, while

    integral_epsilon^infinity 1/(cosh(nu v)-1)dv
                       =[coth(nu epsilon/2)-1]/nu.

Each squared-frequency bracket integrates to -2/epsilon+O(epsilon).
Their difference tends to zero. These computations also establish (12)
without separating two divergent integrals at zero.

The exact boundary kernels are

    Q_0(s,w)=sqrt(w)/(2pi sqrt(s)(s+w)) exp(i(s+w))
                 +(1/s) integral_0^infinity
                            c_0(v)Phi(rho_+(s,w,v))dv,     (13)

    Q_Omega(s,w)=-2w sin(alpha)Phi'(rho_-)/rho_-
                 +(1/s) integral_0^infinity
                            c_1(v)Phi(rho_+(s,w,v))dv,
    rho_-=sqrt(s^2+w^2-2sw cos(alpha)).                    (14)

In (13) the first term is the exact one-face slit kernel, not its
large-distance asymptotic. It retains the geometric transition at the
common face. In (14) the first term is the complete direct-plus-reflected
geometric normal derivative. Dropping it would not give the transfer.

Here is a derivation, including the grazing normalization. The heat kernel
of the cone of circumference 2Omega has angular series

    exp[-(s^2+w^2)/(4t)]/(4Omega t)
       [I_0(sw/(2t))+2 sum_(m>=1)I_(nu m)(sw/(2t))cos(nu m delta)].

Insert the integral representation

    I_l(z)=(1/pi) integral_0^pi exp(z cos a)cos(l a)da
        -(sin(pi l)/pi) integral_0^infinity exp(-z cosh v-lv)dv.

Summing the second term by the geometric series gives the cone correction

    -(nu/(2pi)) integral_0^infinity B_nu(delta,v)Phi(rho_+)dv,
    B_nu(delta,v)=sin(nu(pi+delta))/(C_nu(v)-cos(nu(pi+delta)))
                +sin(nu(pi-delta))/(C_nu(v)-cos(nu(pi-delta))).

The first integral gives the free geometric images whose angular
separation is less than pi. This identity can first be integrated against
exp(-kappa^2 t), kappa>0, so all heat integrals converge; continuation from
k=i kappa to k=1+i0 selects the outgoing kernel. The last v integrals
converge also at the limiting real frequency.

Odd reflection in a face gives the Dirichlet wedge kernel as the cone
kernel at vartheta-beta minus that at vartheta+beta. Its inward derivative
at zero is (nu/(pi s)) integral B_nu'(beta,v)Phi(rho_+)dv, plus geometric
terms. Since B_nu'=nu[H_nu(pi+beta)-H_nu(pi-beta)], this proves (14).

At beta=pi subtract the same formula for Omega=2pi before taking the
limit. The grazing image terms are identical and cancel. In variables
beta=pi+epsilon and v near zero the singular part of the angular
derivative is 2(v^2-epsilon^2)/(v^2+epsilon^2)^2, independent of nu.
The difference has a smooth limit. This yields c_0 in (13), with no
unpaid grazing pole or residue.

For completeness, the remaining slit kernel follows directly from (8).
At Omega=2pi and beta=pi only m=2l+1 survive in its boundary derivative.
For w<s, put lambda=l+1/2 and

    F_l=J_(lambda-1)(w)H_lambda^(1)(s)
                              +J_lambda(w)H_(lambda-1)^(1)(s).

The Bessel recurrence gives

    [2lambda(s+w)/(sw)]J_lambda(w)H_lambda^(1)(s)=F_l+F_(l+1).

The alternating sum telescopes. Its limiting upper term vanishes when
w<s. The half-order sine/cosine formulas give
F_0=-2i exp(i(s+w))/(pi sqrt(sw)). Substitution into the derivative
of (8) gives sqrt(w)exp(i(s+w))/(2pi sqrt(s)(s+w)). The case w>s
uses the same identity with the smaller argument in J. Continuity at
w=s follows by the Abel limit of (8), or by taking either adjacent
limit; source and target are distinct there. This proves the first term
of (13) entirely in the two-dimensional normalization.

## 5. Bounds on the full transfer, with derivatives

Put A_b=D^(-3/2)B_(N+3)(b). Then
|b^(j)(D+w)|<=A_b(D+w)^(-j) for j<=N+3. Constants below multiply A_b.

First take s>=1. The slit part of e^(-is)q_0 is

    (1/(2pi sqrt(s))) integral_0^infinity
                 exp(2iw)sqrt(w)b(D+w)/(s+w)dw.            (15)

Integrate directly on w<=1. On w>=1 use a smooth split and integrate
twice in exp(2iw). Each differentiated amplitude is bounded by
C A_b s^(-1-j)w^(1/2-l), where j is the number of s derivatives on
1/(s+w) and l is the number of w derivatives. With l=2 this is integrable.
The smooth split supplies bounded terms on [1,2]. Differentiating
s^(-1/2) as well proves the claimed s^(-3/2-N) symbol bounds.

The two remaining kernels have an exact phase substitution. For any
A>0 write

    rho=sqrt(s^2+w^2+2sw(A-1)), z=w+rho-s,
    w=W(s,z,A)=z(2s+z)/[2(As+z)], rho=s+z-W.              (16)

For the diffuse integral A=1+cosh v>=2. Here
0<W_z<=1/2 and (s+z)/2<=rho<=s+z. For the geometric term in (14),
A=1-cos(alpha) is in a fixed positive compact interval; then W_z is
bounded above and below by positive constants, W is comparable to z,
and rho is comparable to s+z. All these comparisons are uniform in
the applicable parameter set.

The rational formula (16) gives, for j>=0 and l>=0,

    |partial_s^j W|<=C_j W s^(-j)             (j>=1),
    |partial_s^j partial_z^l W_z|
                           <=C_(j,l) W_z s^(-j)(s+z)^(-l),
    |partial_s^j partial_z^l rho|
                           <=C_(j,l) rho s^(-j)(s+z)^(-l)
                                  (j+l>=1),              (17)

with the last inequality interpreted only for derivatives of positive
order. Also |partial_z^l W|<=C_l W z^(-l) for l>=1,z>0.
For example W_s=-(A-2)z^2/[2(As+z)^2], and
|W_s|/W=|A-2|z/[(As+z)(2s+z)]<=C/s. The other bounds follow by
differentiating the same positive-denominator rational function; for
A>=2 the constants are independent of A. These relations show explicitly
why a large cosh v does not cost an uncontrolled angular factor.

Write H(rho)=exp(-i rho)Phi(rho). For rho>=1/2 its fixed-order symbol
bounds are |H^(l)(rho)|<=C_l rho^(-1/2-l). The diffuse part of the
inner w integral, with its exp(is) removed, becomes

    integral_0^infinity exp(iz)
           b(D+W) H(s+z-W) W_z dz.                        (18)

On 0<=z<=2 the j-th s derivative of its amplitude is bounded by
C A_b s^(-1/2-j). On z>=1 its additional l-th z derivative is
bounded by C A_b s^(-1/2-j)z^(-l), using (17) and the symbol bounds
on b. Twice integrating in exp(iz) therefore bounds (18), together
with j s derivatives, by C A_b s^(-1/2-j). The factor 1/s in
(13)--(14) gives the desired current bounds. Integrate c_j(v) afterwards;
its L1 norm is uniform. This controls the entire v integral, including
arbitrarily large v, and not only a saddle neighborhood.

For the geometric term replace H by exp(-i rho)Phi'(rho), another
symbol of order -1/2, and insert -2sin(alpha)W/rho. Its amplitude in
(18) is bounded, after j s derivatives and l z derivatives, by

    C A_b s^(-3/2-j) z^(1-l), z>=1,

and by C A_b s^(-3/2-j) on z<=2. Three integrations by parts in
exp(iz) give the required s^(-3/2-j) bound. This is the source of the
three-derivative loss in (10); no derivative of an unknown inverse is used.
All boundary terms at infinity vanish by the decaying Hankel amplitude
and b. A smooth split at z=1 keeps the integrations free of endpoint
regularity assertions about sqrt(w).

For 0<s<=1, (15) has modulus at most C A_b s^(-1/2): integrate
w<=1 absolutely and w>=1 once by parts. The geometric term in (14)
is bounded by C A_b(1+|log s|), since rho_- is comparable to s+w,
|Phi'(rho_-)|<=C/rho_- near zero, and its large-w part is treated by
the same nonstationary phase substitution.

For the diffuse terms define

    E(s,A)=integral_0^infinity exp(iw)b(D+w)Phi(rho)dw,
    E(0,A)=integral_0^infinity exp(iw)b(D+w)Phi(w)dw=E_0.

Formula (16), the locally integrable logarithm of Phi, and two
integrations in exp(iz) on z>=1 give |E(s,A)|+|E_0|<=C A_b
uniformly for s<=1,A>=2. If delta=sA<=1, split at w=sqrt(delta).
On the lower interval the integrated logarithmic kernels contribute at
most C A_b sqrt(delta)(1+|log delta|). Between sqrt(delta) and 1,
|rho-w|<=C delta and |Phi'|<=C/w give C A_b delta |log delta|.
For w>=1, write Phi(rho)-Phi(w) as exp(iw) times a symbol of size
C delta w^(-1/2); its first two derivatives have the corresponding
symbol bounds. An integration in exp(2iw) gives C A_b delta.
Consequently

    |E(s,A)-E_0|<=C A_b min(1,(sA)^(1/3)).                (19)

Use (12) to subtract E_0 in the v integral. Since
A=1+cosh v<=2exp(v) and |c_j(v)|<=C exp(-v/2), (19) gives

    (1/s)|integral c_j(v)E(s,1+cosh v)dv|
                                  <=C A_b s^(-2/3).

This is integrable at zero and proves all of (10). It also keeps the
current in the local dual trace class: s^(-2/3) belongs to L^p(0,1)
for some p>1, and one-dimensional H^(1/2) embeds in every finite L^q.
Thus the estimates apply to the common finite-energy trace problem,
not an independently prescribed value on each wedge face.

## 6. Exact correction currents and every new continuation

Apply the preceding construction at B to E_A. The panel face is -t,
the source ray is +t, and the other face is e_plus. Multiply its two
currents by p(A)e^(iD), and call them q_B,0(s),q_B,+(s).
At A apply it to E_B, with panel face +t, source ray -t, other face
e_minus, and multiplier p(B)e^(iD). Call them q_A,0(s),q_A,-(s).
They satisfy (10), uniformly in R. In particular each full-ray L1 norm
is O(D^(-3/2)), and each demodulated tail symbol has that same factor.

Here the use of an infinite wedge is exact and limited. Form

    V_B(x)=integral_0^infinity G_(Omega_B)(x,B+w t)
                       p(A)e^(i(D+w))b_A(D+w)dw

in its fluid sector, and put V_B=0 in the other sector. Distributional
Green representation gives

    V_B-E_A=-S_(B-[0,infinity)t)q_B,0
                              -S_(B+[0,infinity)e_plus)q_B,+.    (20)

Both sides have no free source: the line sources of V_B and E_A cancel.
The only distribution left is the common normal-current jump on the
two rays. Finite energy at the vertex excludes an additional point mass.
One can prove (20) first with an outgoing frequency regulator and then
pass to the limit using (10); the L1 currents and their outgoing symbol
tails also give the limiting radiating layer directly. The analogous
identity holds at A.

Every point of the opposite finite leg Gamma_minus lies in the zero
sector of the B wedge, with A on its panel face. Hence V_B=0 on ALL
three actual edges. Similarly V_A=0 on T. This geometry can be checked
from t.e_minus=-(eta+h)/sqrt(2), t.e_plus=(eta-h)/sqrt(2), and
e_minus.e_plus=0. Therefore the two infinite corrections in (20) have
combined trace -e_cl on the complete actual finite screen.

Now restrict the four currents to their actual finite edges:

    F_R=-integral_0^D Phi(.,B-s t)q_B,0(s)ds
        -integral_0^Mplus Phi(.,B+s e_plus)q_B,+(s)ds
        -integral_0^D Phi(.,A+s t)q_A,0(s)ds
        -integral_0^Mminus Phi(.,A+s e_minus)q_A,-(s)ds.     (21)

Define e_cl^(1) on T to be the restriction of exactly these four tails:

    integral_D^infinity Phi(.,B-s t)q_B,0(s)ds,
    integral_Mplus^infinity Phi(.,B+s e_plus)q_B,+(s)ds,
    integral_D^infinity Phi(.,A+s t)q_A,0(s)ds,
    integral_Mminus^infinity Phi(.,A+s e_minus)q_A,-(s)ds.   (22)

Subtracting the full rays in (20) from the finite integrals proves the
first identity in (4), with the positive signs in (22). In particular the
new long-leg tails in (22) are retained. Neither wedge has replaced the
actual tip boundary condition, nor have the two finite tips disappeared.

## 7. Central output and the size of the new full trace

All source points in (21) are at distance comparable to R from any fixed
central real ball. The separated Hankel kernel, with any prescribed
finite number of physical target derivatives, is O(R^(-1/2)). The four
L1 bounds following (10) therefore prove the first estimate in (5).

For a tail starting at length S along one of the four rays in (22),
write q(s)=exp(is)c(s), where
|c^(j)(s)|<=C D^(-3/2)s^(-3/2-j). With w=s-S>=0, at any actual edge
the derivative of w+|Q+wz-x| is bounded below by a positive constant.
Here (Q,z) ranges over

    (A,-t), (B,t), (E_plus,e_plus), (E_minus,e_minus).

The lower bounds on the three target edges (panel,lower,upper) are,
respectively,

    (2,1-a,1), (2,1,1-b), (1,1,2), (1,2,1),
    a=(eta+h)/sqrt(2)<1, b=(eta-h)/sqrt(2)<1.

The derivative is increasing along w, so checking its initial value
suffices. For a target distance v>=1 from the nearest endpoint, a
Hankel expansion and one integration by parts give

    |tail(v)|+|partial_v tail(v)|
           <=C D^(-3/2) S^(-3/2)(1+v)^(-1/2).             (23)

For 0<v<1 the logarithmic kernel gives a bounded value and a first
derivative bounded by C D^(-3/2)S^(-3/2)(1+|log v|).
Integration of their squares up to a distance O(R) yields
C D^(-3/2)S^(-3/2)sqrt(log(2+R)). Nonadjacent edges have positive
initial separation and the same nonstationary bound. Summing S=D,D,
M_plus,M_minus proves the second estimate in (5).

Each tail potential has the same limiting value on both incident edges
at a node, so these are common H1 traces. To see uniform quotient-trace
control, extend the graph x1=f(x2) of T beyond its tips with its terminal
slopes; its Lipschitz constant is at most one. Reflect each endpoint
trace for unit arclength and cut it off, obtaining a whole-graph H1
extension with uniform bound. The shear (x1,x2)->(x1-f(x2),x2) is uniformly
bi-Lipschitz. The flat H^(1/2) lift with multiplier
exp(-|x1|sqrt(1+xi^2)) has H1 norm bounded by that trace norm. Undo the
shear. No independent endpoint or node control is introduced.

Finally F_R is an outgoing homogeneous solution in the actual screen
complement, with trace -e_cl+e_cl^(1). Outgoing uniqueness and the
symmetry of the whole single-layer kernel give

    D_T[-e_cl]=F_R+D_T[-e_cl^(1)],
    D_T[-f](x)=-<mu_(R,x),f>.

These identities prove the second equality in (4). They retain all
later scattering inside the same A_R^(-1), and require no large-R
estimate on that inverse.

## 8. Application to the prescribed primary current, and scope

To identify H_R in (3) without changing the physical input, on each
actual edge retain its illuminated line current j0=-2i(d.N)p and the
two endpoint defects from the canonical fields at its endpoints. The
panel normals and leg normals into the shadow side are n,e_plus,e_minus.
The node fields are (6). At a free tip E_e the ray points -e_e; let
X=(-e_e).(x-E_e), Y=(-N_e).(x-E_e), rho=sqrt(X^2+Y^2), and let
omega in (0,2pi) be its slit angle. With alpha0=pi/4 put

    F(z)=1/2+exp(-i pi/4)/sqrt(pi) integral_0^z exp(iv^2)dv,
    a_-=sqrt(2rho)cos((omega-alpha0)/2),
    a_+=sqrt(2rho)cos((omega+alpha0)/2),
    U_He=p(E_e)[exp(-i rho cos(omega-alpha0))F(a_-)
                         -exp(-i rho cos(omega+alpha0))F(a_+)].

The full supporting-line total field U_Le is zero on the shadow side
and p minus the reflected plane on the exposed side. Define
h_e=(U_He-U_Le)|T. Let b_Ve,e and b_He be the corresponding demodulated
normal-current defects from j0 along each ray, in the same convention
as (1). To check the tip symbol rather than assume it, put
c=-1/sqrt(2), beta=1/sqrt(2), C_F=exp(-i pi/4)/sqrt(pi).
Differentiating the displayed tip field on its two faces gives

    j_He(s)=p(E_e)exp(ics){-2i beta[2F(sqrt((1-c)s))-1]
                      +2C_F sqrt((1+c)/s)exp(i(1-c)s)}.

The expansion 1-F(z)=-C_F exp(iz^2)/(2iz)+O(z^(-3)) cancels the
two s^(-1/2) terms because beta^2=(1-c)(1+c). Its differentiated
tails give b_He^(j)=O(s^(-3/2-j)); at zero the defect is O(s^(-1/2)).
Thus this current has the same integrable defect and symbol bounds.
Their definitions fix the exact four remaining continuations:

    e_far=sum_(e=minus,plus) [
      integral_Me^infinity Phi(.,V_e+s e_e)p(V_e)e^(is)b_Ve,e(s)ds
      +integral_Me^infinity Phi(.,E_e-s e_e)p(E_e)e^(is)b_He(s)ds ]|T,
    V_minus=A, V_plus=B.                                 (24)

Adding the four complete canonical source identities and subtracting
the three complete line identities gives incident coefficient 4-3=1.
On every actual edge the two opposite wedge total fields vanish in the
appropriate zero sectors. The unrestricted sources left after restricting
to the finite edges are exactly the two in (2) and four in (24).
Thus the primary finite field v_* has complete residual
p+v_*=h_minus+h_plus+e_far+e_cl on T. This re-establishes the precise
input to (4); no freely selected incident coefficient is present.

The original comparison source has central coefficient

    g_R(x)=-m exp(iR)exp(-iu.x),
    m=exp(-i pi/4)/sqrt(2pi)
                              integral_(-1/4)^(1/4) exp(iv^2/2)dv.

Indeed its finite panel integral has phase
y1+|y-x|=R-u.x+eta^2 s^2/(2r)+O(R^(-1/2)) for |s|<=ell.
Setting v=eta s/sqrt(r) gives exactly these two endpoints. All primary
endpoint defects have bounded L1 norms by (7) and the exact slit formula;
their central contribution is O(R^(-1/2)). Each finite leg has phase
derivative bounded away from zero and gives the same order by one
integration by parts. Therefore the additional field (21), of order
R^(-5/4), leaves the finite-panel coefficient m unchanged. It never
introduces the two-arm coefficient (1+m)/2.

The exact actual remainder is now

    s_T[p]-g_R=(v_*-g_R)+F_R
                -<mu_(R,x),h_minus+h_plus+e_far+e_cl^(1)>.(25)

The four original far tails remain O(R^(-3/2)sqrt(log R)) in H1:
their source symbols have the bound (7), or its explicit slit version,
and the same nonstationary proof as (23) applies with S=M_e.
This estimates the trace only, not its actual response.

If an O(R) supported-trace-to-central bound for THIS complete three-edge
family were proved, the e_far+e_cl^(1) portion of (25) would be
O(R^(-1/2)sqrt(log R)). This is now a sufficient estimate for those
tails; the earlier D^(-3/2) trace did not have that property. No such
inverse bound is asserted here. Native fact 7408e92180c4a7e1 has that
type of inverse for a different fixed-shape two-arm family and is not a
predecessor of this result.

Even under that additional inverse hypothesis, the exact paired response
of h_minus+h_plus would remain to be bounded. The primary tip trace has
positive limiting L2 mass on an O(R) opposite-leg window. It is not in
the outgoing source-symbol class (9) merely because its pointwise values
look like a cylindrical wave on that window. Extending that local
description to a whole wedge can cross its geometric transition sectors.
Consequently (10) is not used to discard either tip, nor to claim that
the complete M_R tends to zero.

For clarity about this restriction, reversing the sign in (9) destroys
the estimate even in the exact slit model. For b(D+w)=(D+w)^(-3/2)
and source exp(-iw)b(D+w), the slit current is

    exp(is)/(2pi sqrt(s)) integral_0^infinity
                     sqrt(w)(D+w)^(-3/2)/(s+w)dw.

On D<=s<=2D, restrict w to [D,2D]; the integrand is positive and the
current is at least c D^(-3/2). Its L1 norm on that window is at least
c D^(-1/2), incompatible with C D^(-3/2). The phase restriction in
(10) is thus substantive. This is only a diagnostic of the transfer
class, not a counterexample to the actual C1 output.

## 9. Physical translation, full observation norms and original k,d

Every finite and infinite object used here translates by tau n. Its
source multiplier becomes exp(i eta tau), so exactly

    F_(R,tau)(x)=exp(i eta tau)F_R(x-tau n),
    partial_tau F_(R,tau)
           =exp(i eta tau)(i eta-n.grad)F_R(x-tau n).       (26)

The actual M_R and the full right side of (25) obey the same covariance.
No additional arbitrary shape derivative estimate is needed or claimed.

Define psi_j=2^|j| |j|! J_|j|(|x|)exp(ij arg x), j in Z, and
||sum c_j psi_j||_(X_a)=sum |c_j|a^|j|, with independent complex
positive and negative coefficients. For a Helmholtz solution on B_b,
angular orthogonality and the Bessel series give

    |c_j|<=C_b sqrt(|j|+1)b^(-|j|-1)||f||_(L2(B_b))

for large |j|; the remaining finitely many orders obey a fixed bound.
Summation gives the full X_a bound whenever a<b. The entire series also
gives |psi_j(z)|<=exp(K^2/2)(sqrt(2)K)^|j| on |z|<=K in C^2.
Choose b>max(a,sqrt(2)K)+T0+2 and use the cutoff energy identity to
bound one real derivative on a slightly smaller ball. Combining this
with (26) gives O(R^(-5/4)) for F in the complete physical C1(X_a)
and fixed complex-ball observation norms. No mode truncation is used.

For the originally fixed frequency k>0 and direction d, choose O with
Oe1=d and set y=k O^T x. The physical screen is k^(-1)OT, and the
incident field remains exactly exp(ikd.x). A normalized tau means
physical displacement (tau/k)On. If displacement is parametrized by
sigma=tau/k, its derivative is k(i eta-n.grad_y). Fixed physical
derivative and observation norms change constants only. Formulae (4),
(5), (25) and their exact remaining pairing retain their stated powers
of the normalized large parameter R.

## 10. Status and next mathematical consumer

The new proposal is an exact finite correction and a finite-regularity
operator estimate for the actual short-panel outgoing continuation
sources. Its proof includes the shared-face grazing kernel, the other-face
geometric normal term, near-vertex integrability, differentiated symbols,
all four generated continuations, and the whole actual paired remainder.

It does not establish an infinite cluster Neumann series, a uniform full
resolvent, the remote-tip paired estimate, positive thickness, many-panel
controls, or an original smooth-obstacle counterexample. The full-wave
alternative still needs uniform two-scale propagation and a late inverse;
a fixed separated-cone compactness argument remains inapplicable.

The immediate useful consumer is a proof of the whole three-edge inverse
at the now-sufficient O(R) scale together with an oscillatory estimate
for the exact h_minus+h_plus pairing. The current argument removes the
previous norm obstruction specific to e_cl, while leaving those two
distinct obligations visible in (25).
