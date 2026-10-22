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
the angular delta is inserted. This is Appendix A (A.8) of [NAA] with its source strength A=-1, in coordinates (0,Omega).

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

3a. Exact grazing kernel, complete geometric term, and zero moments.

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
For c_0, integrate first over [epsilon,infinity). The integral of H_nu(2pi,v) from zero to infinity is -1/nu;
with lower limit epsilon it is -1/nu+O(epsilon). Meanwhile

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

Insert the integral representation [DLMF 10.32.4, real z>0]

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
derivative nu B_nu' is -2(v^2-epsilon^2)/(v^2+epsilon^2)^2,
independent of nu. The unsigned H term alone has the positive sign.
The difference has a smooth limit. This yields c_0 in (13), with no
unpaid grazing pole or residue.

For completeness, the remaining slit kernel follows directly from (8).
At Omega=2pi and beta=pi only m=2l+1 survive in its boundary derivative.
For w<s, put lambda=l+1/2 and

    F_l=J_(lambda-1)(w)H_lambda^(1)(s)
                              +J_lambda(w)H_(lambda-1)^(1)(s).

The Bessel recurrence C_(lambda-1)(x)+C_(lambda+1)(x)
=2lambda C_lambda(x)/x for C=J,H^(1) [DLMF 10.6.1] gives

    [2lambda(s+w)/(sw)]J_lambda(w)H_lambda^(1)(s)=F_l+F_(l+1).

The alternating sum telescopes. Its limiting upper term vanishes when
w<s. The half-order sine/cosine formulas [DLMF 10.16.1] give
F_0=-2i exp(i(s+w))/(pi sqrt(sw)). Substitution into the derivative
of (8) gives sqrt(w)exp(i(s+w))/(2pi sqrt(s)(s+w)). The case w>s
uses the same identity with the smaller argument in J. Continuity at
w=s follows by the Abel limit of (8), or by taking either adjacent
limit; source and target are distinct there. This proves the first term
of (13) entirely in the two-dimensional normalization.

3b. Bounds on the full transfer, with every preselected derivative.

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
|W_s|/W=|A-2|z/[(As+z)(2s+z)]<=C/s. For a direct all-order check put
P=z^2+2Asz+2As^2. Then W_z=P/[2(As+z)^2] and
rho=P/[2(As+z)]. Every s derivative of a monomial of P costs
at most C/s. Every l-th z derivative of P has size at most
C_l P/(s+z)^l: for l=1 multiply 2z+2As by s+z and compare
termwise with P, for l=2 compare 2(s+z)^2 with P, and for l>2
the derivative is zero. Derivatives of the denominator cost
A/(As+z)<=1/s or 1/(As+z)<=1/(s+z).
Leibniz's rule therefore proves the W_z and rho bounds, including
mixed derivatives, with constants independent of A>=2.
For W itself use its numerator z(2s+z), so a z derivative costs
1/z and an s derivative costs 1/s. On a positive compact interval
of A the identical comparisons hold with constants depending on that
interval. These relations show explicitly
why a large cosh v does not cost an uncontrolled angular factor.

Write H(rho)=exp(-i rho)Phi(rho). For rho>=c_*>0 its fixed-order symbol
bounds are |H^(l)(rho)|<=C_l rho^(-1/2-l), and the same holds for
exp(-i rho)Phi'(rho). These follow from the differentiated fixed-order
Hankel expansion [DLMF 10.17.5 and Section 10.17(ii)]; on a fixed compact
positive radial interval they follow by smoothness. For the diffuse
kernel rho>=s>=1. For the geometric kernel choose c_*>0 using its
fixed compact alpha interval; rho>=c_*s for all w>=0. Thus this
symbol use does not assume rho>=1/2 at a small but fixed geometric angle.
The diffuse part of the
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
and b. The estimates use at most j+3 derivatives of b for j<=N;
constants may depend on N, never on D or on an unbounded diffuse A. A smooth split at z=1 keeps the integrations free of endpoint
regularity assertions about sqrt(w).

For the near-vertex estimate set N=0, so A_b=D^(-3/2)B_3(b).
For 0<s<=1, (15) has modulus at most C A_b s^(-1/2): integrate
w<=1 absolutely and w>=1 once by parts. The geometric term in (14)
is bounded by C A_b(1+|log s|), since rho_- is comparable to s+w,
|Phi'(rho_-)|<=C/rho_- near zero, and its large-w part is treated by
the same nonstationary phase substitution.

For the diffuse terms define

    E(s,A)=integral_0^infinity exp(iw)b(D+w)Phi(rho)dw,
    E(0,A)=integral_0^infinity exp(iw)b(D+w)Phi(w)dw=E_0.

For w<=1, rho>=w bounds |Phi(rho)| by C(1+|log w|), uniformly
even when A is large; this has a finite integral. On w>=1 use (16).
There z>=2w>=2, rho is comparable to s+z, and W_z/W<=C/z.
A smooth cutoff at w=1 becomes a cutoff in W; its z derivatives
are bounded by corresponding powers of 1/z on its support.
The amplitude and its first two z derivatives are bounded by
C A_b z^(-1/2-l), l=0,1,2, using (17) with j=0.
Two integrations in exp(iz) therefore give
|E(s,A)|+|E_0|<=C A_b uniformly for s<=1,A>=2.
If delta=sA<=1, split at w=sqrt(delta).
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
