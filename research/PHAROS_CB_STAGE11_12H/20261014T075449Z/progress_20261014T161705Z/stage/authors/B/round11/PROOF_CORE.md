# Proof attempt — simple-C endpoint with its entire forced lower state

Complete B11 proof attempt, Sections 1--6. Sections 7--12 retain the
entire original source comparison; Section 13 records inherited sources
and Section 14 reconstructs every disputed row. No part has new native
acceptance. Symbols and physical hypotheses are fixed in the statement.

## 1. Accepted entrance and what is not inherited

Accepted e134fee5ad2d6fa8 supplies the common exposed own-fluid jet and
delta=0 on the zero-twist interval. In a chart of the two fluid defining
functions their common positive quadrant is connected and meets E; hence
it lies in E. Only its one-sided limits are used to name both wall jets.
Accepted 352e15c5acb74e86 supplies delta flatness when tau is flat and
the complete undivided tube operator. Smoothness makes tau flat at this
genuine zero-arc endpoint. Both tau and delta therefore have zero Taylor
series at0, though both can be nonzero on the other side.

Accepted 2c98210dc59fde04 supplies finite full boundary order for every
nonzero actual real phase. The real space span{Re U_1,Im U_1} has dimension
two: a nonzero constant real combination has a nonzero sinusoidal incident
part along R d and an O(R^-1) scattered part, and cannot be identically
zero in its connected own fluid. Finite boundary order rules out all its
normal sections vanishing identically on any open interval. Thus a least
nonzero section exists on the FIXED I. The lowest transverse PDE and the
two tangent-wall values make this section A H_n, n positive even. All
lower sections vanish on I and are flat at0. This is not a conclusion
that they vanish as positive-side functions.

Accepted 13151e527ea18cb0 applies on I, where C!=0, and gives exactly
L_n A=0 and (Cw)'+(n+2)D w=0. Its zero-arc equation uses no division
by C and hence its coefficients extend smoothly to0. Its separate
double-zero point theorem does not cover the present C'(0)!=0 case.
The accepted regular-endpoint conclusions d7d67e80115d22f9 and
c199c6b3b0cd3c89 are NOT applied at this endpoint. Their universal finite
algebra is reconstructed below from 352e15; the required singular-domain
argument and physical rank consumer are proved here.

## 2. Entire finite tower and the full forced scalar source

Put rho=xX+yY, J=-Y partial_X+X partial_Y,
mathcal D=partial_s-tau J, beta_geo=mathcal D rho, R2=X^2+Y^2.
The exact gauged operator from 352e15 is

 Delta_perp+mathcal D(h^-2 mathcal D)+k^2+K/(4h^2)
             +(mathcal D beta_geo)/(2h^3)+5beta_geo^2/(4h^4).

For a>=0 its part raising normal degree by a is

 Q_a=(a+1)rho^a(mathcal D^2+K/4)
   +a(a+1)rho^(a-1)beta_geo mathcal D
   +a(a+1)rho^(a-1)(mathcal D beta_geo)/4
   +5a(a-1)(a+1)rho^(a-2)beta_geo^2/24+k^2 1_(a=0).     (2.1)

Zero-prefactor terms are omitted before powers are taken. This follows
by the finite Taylor expansion of h^-2,h^-3,h^-4 at each requested
degree. Every derivative acts on the entire expression to its right.

Let v_1=(1,0),w_1=(0,1),v_2=(0,1),w_2=(-1,0). Start W_0=W_1=0.
At degree l define the full source and full wall shifts

 Gcal_l=-sum_(a=0)^(l-2)Q_a W_(l-2-a),
 S_(i,l)=sum_(j<l)sum_(q=1)^j
  [(partial_(w_i)^q W_j)(v_i)/q!]
                      [t^(l-j+q)]f_i(s,t)^q.               (2.2)

The bracket in the second line is coefficient extraction, not an
asymptotic omission. Homogeneity and Taylor expansion in the displacement
f_i w_i prove this formula directly. Let P_l be the harmonic-free
inverse of Delta_perp: replace R2^q H_m or R2^q C_m in a source by
R2^(q+1)H_m/[4(q+1)(m+q+1)] or its cosine counterpart. Applying
Delta_perp gives the original source. Its denominators are positive
integers; it has no top degree-l harmonic.

Set c_l=-S_(1,l)-(P_l Gcal_l)(v_1). At odd l use

 W_l=P_lGcal_l+c_l C_l
       +[-S_(2,l)-(P_lGcal_l)(v_2)]H_l/sin(lpi/2).          (2.3)

At positive even l use W_l=P_lGcal_l+c_l C_l+z_l H_l and impose

 Rcal_l=Pi_l Gcal_l+l[S_(1,l)-sigma_l S_(2,l)]=0,
 Pi_l F=int_0^(pi/2)sin(ltheta)F(cos theta,sin theta)dtheta,
 sigma_l=(-1)^(l/2).                                      (2.4)

Twice integrating the angular polynomial equation gives
Pi_l Delta_perp W_l=l[W_l(v_1)-sigma_l W_l(v_2)], so (2.4) is
necessary and sufficient for the remaining ray value. Equations
(2.1)--(2.4) are a finite explicit recipe at every specified degree.
They are used on the actual tower, not to assert realizability of an
arbitrary set of free functions.

A change z_j H_j at even j has complete next odd response
-j z_j[a C_(j+1)+e H_(j+1)]. In Rcal_(j+2) its PDE contribution is
K_j[tau z_j'+tau' z_j/2] and the two wall shifts contribute
j(j+2)delta z_j, where K_j=j(j+2)/(j+1). This can be checked by
Pi_(j+2) C_j=(j+2)/[2(j+1)]; the C_j part of -Q_0(z_jH_j) is
j(2tau z_j'+tau' z_j), and the quadratic wall products cancel
only after the odd response is restored. Consequently the actual row is

 K_j T_j z_j+F_j[z_<j]=0,
 T_j=tau partial_s+tau'/2+(j+1)delta.                       (2.5)

F_j is precisely (2.2)--(2.4) at l=j+2 with z_j set to zero and ALL
earlier coordinates and forced sections retained. It is a finite
smooth linear differential expression in them. In particular it preserves
their flatness at0, without estimating F_j/tau.

To identify the delayed scalar source at every j, let Z=z_(j+2).
With lower coordinates zero and A=z_j, use the averaged raw column

 V_j=A H_j, V_(j+1)=-jA[a C_(j+1)+e H_(j+1)],
 V_(j+2)=R2(PH_j+Q C_j)+B_j C_(j+2),
 P=-[A''+(k^2+K/4-j^2tau^2)A]/[4(j+1)],
 Q=j(2tau A'+tau'A)/[4(j+1)],
 B_j=j[(f-b)/2+(j+1)ae]A.                                (2.6)

Determine its entire V_(j+3) by (2.2)--(2.3), using both wall shifts.
The residual (2.4) at j+4 defines a real operator mathcal R_j on A.
It has order at most two: possible third/fourth derivatives occur only
in Q_0 applied to the radial P,Q terms, with angular modes H_j,C_j;
both have zero Pi_(j+4) projection. All remaining source and wall terms
have at most two derivatives. This gives every coefficient of mathcal R_j.

The first-wall convention differs at degree j+2 from (2.6) by

    eta C_(j+2), eta=-j T_j A/[2(j+1)].                   (2.7)

For l=j+2 this change has no next odd response: the first normal
derivatives of C_l on both rays are zero and the next odd PDE sees only
lower degrees. Its complete contribution to degree l+2 is

 Dcal_l eta=-(l+2)/[2(l+1)]
   {eta''+[k^2+K/4-l^2tau^2+l(l^2-1)(a^2+e^2)]eta}.       (2.8)

Here the first part is the projection of -Q_0(eta C_l); the two second
normal wall shifts contribute -l(l-1)(a^2+e^2)eta/2 before multiplication
by l+2. No cubic first-normal shift or odd response is missing.

Define G_j^raw to be the complete residual Rcal_(j+4) from (2.1)--(2.4)
with z_j=z_(j+2)=0 and every earlier coordinate retained. Linearity,
(2.7) and (2.8) yield the exact actual row operation

 G_j=G_j^raw+Dcal_(j+2)F_j/[2(j+2)],
 Rcal_(j+4)+Dcal_(j+2)Rcal_(j+2)/[2(j+2)]
       =mathcal R_j z_j+K_(j+2)T_(j+2)z_(j+2)+G_j=0.       (2.9)

The derivatives of F_j in this formula are part of the source, including
all derivatives of its geometric multipliers. No lower source has been
replaced by its leading coefficient.

On I the accepted zero-arc computation gives mathcal R_j=kappa_j L_j,
so (2.9) gives the exact forced equality L_j z_j=-G_j/kappa_j there.
At0 their coefficient Taylor series also agree: every term distinguishing
the full formula from tau=delta=0 contains tau,delta or their derivatives,
all flat. Since the actual z_(j+2) is smooth, T_(j+2)z_(j+2) is flat.
Taking ALL Taylor coefficients in (2.9) therefore gives (S3), with
H_j=-G_j/kappa_j. This proves the full-source entrance to (S2).
For j=n, all earlier coordinates are flat, so G_n and H_n are flat.
For later j, G_j includes the earlier nonflat coordinates and must remain.

## 3. Exact Taylor recurrence and no flat homogeneous solution

For fixed even r, write C=s c(s), c(0)=c1!=0. On a short interval c
never vanishes. Dividing L_r u=H by c, define smooth p,q,f by

    (C'+(r+2)D)/c=1-M_r+s p(s),
    q=E_r/c, f=H/c.

The first quotient minus its constant value vanishes at0; its division
by s is smooth by u(s)-u(0)=s int_0^1 u'(ts)dt. The equation becomes

    s u''+(1-M_r+s p)u'+q u=f.                         (3.1)

For Y=(u,su')^T, (3.1) is equivalent, off0, to

 sY'=Acal(s)Y+s f e_2,
 Acal(s)=[[0,1],[-s q,M_r-s p]],
 Acal_0=[[0,1],[0,M_r]].                                 (3.2)

Here e_2=(0,1)^T, a coordinate vector, not the geometric normal frame.
If u is flat, Y is flat. If a nonzero homogeneous solution Y vanished
at an interior point, its integral equation would force zero in a small
interval: successive substitutions bound its supremum by
K^m length^m/m! times that same supremum. Continuing adjacent intervals
would give zero throughout the punctured interval. Thus a nonzero Y has
nonzero norm there. On that interval

    |d log|Y|/ds| <= ||Acal(s)||/|s| <= K_0/|s|.

Integrating from s to a fixed s_* gives
|Y(s_*)|<=constant*|s|^(-K_0)|Y(s)|. Flatness makes the right side tend
to zero, a contradiction. This proves no nonzero flat homogeneous solution
without an analytic regular-singular theorem. It also proves uniqueness
for two smooth inhomogeneous solutions with the same full Taylor series.

For the unnormalized equation, the coefficient of s^(j-1) in C u''
and [C'+(r+2)D]u' involving u_j is
[c1 j(j-1)+(c1+(r+2)D_0)j]u_j=c1 j(j-M_r)u_j.
For u_l with l<j, the C and C' parts combine to
[l(l-1)+(j+1-l)l]C_(j+1-l)u_l=j l C_(j+1-l)u_l.
The remaining D,E_r,H terms are exactly (S2). This proves its complete
coefficient formula, including all source jets, rather than only the
coefficient of the highest wall derivative.

## 4. Smooth sufficiency of the finite resonance; repeated roots retained

Here is an elementary smooth-domain construction, included to avoid
importing analytic Frobenius convergence or a formal-series realization.
Choose an integer N>max(M_r,0). Recursively choose u_0,...,u_N satisfying
(S2) for j<=N, including the resonance if it occurs. Let P(s) be the
vector (P_u,sP_u') with P_u=sum_(j=0)^N u_j s^j. Its complete residual

    Acal(s)P(s)+s f(s)e_2-sP'(s)=s^(N+1)R(s)             (4.1)

has a smooth R. Indeed (S2) makes the first N coefficient equations
vanish, and the first coordinate residual is identically zero. Finite
Taylor division supplies the smooth factor; no infinite series is used.

Seek Y=P+s^(N+1)Z. It must satisfy

 sZ'=[Acal_0-(N+1)Id]Z+(Acal(s)-Acal_0)Z+R(s).           (4.2)

For a bounded solution, the exact integral equation is

 Z(s)=int_0^1 t^(N Id-Acal_0)
                [(Acal(ts)-Acal_0)Z(ts)+R(ts)]dt.        (4.3)

Here t^A means exp((log t)A) for a constant real matrix A. To verify
the equation, differentiate t^((N+1)Id-Acal_0)Z(ts) and integrate
from0 to1. Its limit at0 is zero. When M_r!=0, Acal_0 has the two
distinct real eigenvalues0,M_r and is diagonalizable; the norm of the
kernel is bounded by a constant times t^N+t^(N-M_r). When M_r=0,
Acal_0^2=0 and the kernel is t^N[Id-Acal_0 log t]. Both are integrable.
Thus the repeated root, including its logarithmic matrix kernel, is
explicitly covered.

On [-epsilon,0], the integral of the kernel norm times
sup||Acal(s)-Acal_0|| tends to zero with epsilon. Choose it less than
1/2. Starting Z_0=0 and iterating the right side of (4.3) gives a
uniformly convergent series of differences, with ratio at most1/2.
This proves existence and uniqueness of a continuous fixed point.

The fixed point is smooth. One detailed justification is as follows.
Each iterate is smooth. In the j-th derivative of its difference from
the preceding iterate, the term containing the j-th derivative of the
previous difference is multiplied by the SAME small coefficient
Acal(ts)-Acal_0 and the kernel acquires an extra t^j. Its norm is still
at most1/2. Every other product-rule term involves a lower derivative
of that difference and a bounded derivative of Acal or R. If the lower
derivative differences are summable in the uniform norm, the inequality
d_(m+1,j)<=d_(m,j)/2+sum_(l<j)C_(j,l)d_(m,l) shows the j-th differences
are summable after summing over m. Induction starting with j=0 proves
uniform convergence of all derivatives. This also justifies every
differentiation under the integrable kernel. It follows that Z is smooth
and solves (4.2). For the latter implication put
G=(Acal-Acal_0)Z+R. Differentiate (4.3) and integrate
t^((N+1)Id-Acal_0) partial_t G(ts) by parts: the endpoint at0 is zero
and the one at1 is G(s), giving
sZ'=[Acal_0-(N+1)Id]Z+G(s). The first
coordinate of (3.2) gives Y_2=sY_1', so Y_1=u solves (3.1).

This smooth solution has the prescribed coefficients through N. All its
later Taylor coefficients must satisfy (S2). Beyond N there is no zero
diagonal, so these are determined. Two constructions with the same free
data have identical full jets and differ by a flat homogeneous solution,
which Section3 excludes. This proves the entire smooth-domain assertion.
The interval [-epsilon,0] here is an auxiliary scalar parameter
interval. When coefficients and forcing are supplied on both sides,
the same construction works there too, but no extension theorem is
needed for the stated one-sided domain. This construction does not
extend a physical field across material or impose the zero-arc equation
on the actual positive-side field.

If M_r is not a positive integer, every j>=1 has nonzero diagonal and
u_0 is the single free constant, including M_r=0. If M_r is a positive
integer, all coefficients below M_r are affine functions of u_0 and H;
F_(r,M_r)=0 is its exact finite affine restriction, u_(M_r) remains free,
and all later coefficients are fixed. For H=0 this restriction is
rho_r u_0=0. If rho_r!=0, u_0=0 and every coefficient below M_r is zero;
a nonzero u_(M_r) gives order M_r. If rho_r=0, choosing (u_0,u_(M_r))
as (1,0) and (0,1) gives the basis in the statement. If no resonance
exists, the solution with u_0=1 has order0. No nonzero solution with
both free data zero is possible by the no-flat argument.

For flat H, all its source coefficients are zero. Set all free data
to zero; every coefficient from (S2) is zero and the constructed
solution is flat. It is unique among flat solutions. Adding every
homogeneous solution gives all smooth solutions for this H. This is
the precise flat-source domain statement; flat forcing does not remove
the homogeneous endpoint constants.

## 5. The actual rank-two branch and its endpoint power

On I the leading real coefficient image has rank one or two. For two
independent real solutions of the regular equation where C!=0 their
Wronskian cannot vanish: its scalar law and interior ODE uniqueness
otherwise make them constant multiples. The complex leading A in the
rank-two case therefore has w=Im(conj(A)A') nowhere zero on I.

Since C=s c(s), writing d0=D(0) gives D/C=d0/(c1 s)+mu(s) with smooth
mu. Integrating w'/w=-C'/C-(n+2)D/C gives

    w(s)=K |s|^(M_n-1)b(s), b(0)!=0, K!=0.              (5.1)

The unit b is real and smooth; its sign can be put into K. A negative
power is unbounded, and a nonnegative noninteger power has a divergent
derivative at the first integer strictly above that power. Multiplication
by a smooth nonvanishing unit does not remove that first singular term.
Thus actual smoothness forces M_n-1 a nonnegative integer. The kernel
classification now forces rho_n=0, since there are two independent
smooth solutions. Every nonzero leading combination has order0 or M_n.

In the basis of Section4 write A=a h_0+(r_0+i beta)h_M after one
constant phase rotation, where a=A(0)>0 and beta!=0; otherwise the
two real solutions would be dependent. This gives
w=s^(M-1)[M a beta+O(s)]. Actual smoothness carries these Taylor
coefficients to the positive side, so w has a fixed nonzero sign on
each sufficiently small punctured side. Also Re A remains nonzero in
the whole neighborhood. Consequently (Im A/Re A)'=w/(Re A)^2 has a
strict fixed sign on the punctured positive interval, and every nonzero
constant real phase combination of Re A,Im A has at most one zero there.

If the leading image instead has rank one, a constant phase rotation
makes its coefficient real on I. The other physical real phase is
nonzero and has a finite later even normal origin m>n on this SAME I,
by the finite-boundary-order entrance. Its leading equation is L_m A_m=0.
Section4 applies separately to both coefficients. This justifies all
distinct-origin alternatives without continuing independence through a
different zero of C or asserting finite order of a selected coefficient
merely from whole-field finite order.

## 6. Complete positive-side transfer and the actual endpoint consumer

On a component J of {tau!=0}, eliminate lower derivatives in (2.5)
sequentially. For Z_<j=(z_2,...,z_(j-2))^T with already computed system
Z_<j'=B_<j Z_<j, a derivative row is reduced by

 E_(i,0)=the i-th coordinate row,
 E_(i,a+1)=E_(i,a)'+E_(i,a)B_<j.                         (6.1)

Substitute E_(i,a)Z_<j for each derivative z_i^(a) in the FULL F_j.
The j-th row is then

 z_j'=alpha_j z_j+sum_(i<j)b_(j,i)z_i,
 alpha_j=-tau'/(2tau)-(j+1)delta/tau,
 sum b_(j,i)z_i=-F_j/(K_j tau).                          (6.2)

All coefficients are real smooth at interior points of J. This defines
every off-diagonal term and retains every forced section. Ordinary
first-order uniqueness follows from the successive-integral estimate
used in Section3. On a compact subinterval the iterated-integral series
for a fundamental matrix has its m-th term bounded by (K length)^m/m!
and therefore converges. Constructing the solution of Psi'=-Psi B with
identity initial value in the same way and differentiating Psi Phi gives
the inverse. Thus the fundamental matrix and its inverse exist on compact
subintervals, so the real rank of the two lower phase columns is constant
on J. No endpoint norm is inferred from their interior invertibility.

For an adjacent J=(0,beta), suppose the lower rank is zero. Both z_n
then solve the same scalar homogeneous T_n equation, hence w=0 on J,
contradicting (5.1) and its positive-side Taylor power. Suppose it is one.
Choose a fixed nonzero real phase v annihilating ALL lower coordinates
at one interior point. Uniqueness of the entire lower triangular system
annihilates them throughout J, including every reconstructed lower
section. Its g=z_n[v] solves T_n g=0. It cannot be identically zero,
since the two phase values at degree n would otherwise have w=0 near0.
It is nowhere zero on J. An independent phase has a least nonzero
lower normal degree m<n on J; its f=z_m solves T_m f=0 and is nowhere
zero. Both are smooth actual coefficients up to0, and f is flat there.

Subtracting their logarithmic equations, then integrating, gives

    g^(m+1)=c_J tau^((n-m)/2) f^(n+1), c_J!=0.           (6.3)

All powers are integers, since m,n are even; the signs are included in
c_J. In detail (m+1)g'/g-(n+1)f'/f=(n-m)tau'/(2tau).
The right side of (6.3) is flat at0, so a smooth g could not have a
finite nonzero first Taylor coefficient. It is flat. But the same
actual combination has an independent homogeneous leading solution on
I, where Section4 proves that no such nonzero solution is flat. This
is the contradiction for an adjacent component.

For a component J=(a,b) with 0<a<b sufficiently small, rank zero is
again impossible. Rank one gives the same f,g,m and (6.3). Actual
smoothness bounds f at a,b. Since tau(a)=tau(b)=0 and n>m, the equation
forces g(a)=g(b)=0. Section5's strictly monotone phase ratio permits
at most one zero of this fixed nonzero phase, a contradiction. No
constant c_J is compared between different components.

If there is no adjacent nonzero component but nonzero points approach0,
there are complete components arbitrarily close to0: choose any zero
point between0 and the right edge of the chosen neighborhood and then
nonzero points still closer to0. Their components are bounded by zeros
inside that neighborhood. Thus the actual zero-set geometry is fully
covered. Rank two is required on every component of the stated types.

For n=2 the lower matrix is empty, and for n=4 it has one row. Neither
can have rank two. This proves the new same-origin n=2,4 restriction.
For n=2 alone there is also a direct check: T_2 z_2=0 has no lower load,
so w_2=0 on every nonzero-twist component. Such zeros approach0 and
force the smooth w_2 flat at0, contradicting its finite order in (5.1).
The n=4 proof above does not delete its nonzero order-two source.

An exact adjacent-component smooth extension domain can be stated without
an estimate: fix s_* in J and terminal even degree N. It consists of
initial vectors c for which the complete fundamental solution
Phi_N(s,s_*)c extends smoothly to0 and all coordinates below n are flat.
The undivided reconstruction (2.1)--(2.4) then gives smooth sections.
The actual two phase vectors lie in this domain. This is not a claim
that arbitrary c are physical or that the singular transfer is bounded.
In scalar notation its last coordinate is

 z_n=h_n[c_n-int_(s_*)^s F_n/(K_n tau h_n)],
 h_n=|tau|^(-1/2)exp(-(n+1)int_(s_*)^s delta/tau).         (6.4)

Only the complete expression and its derivatives must have endpoint
limits. The homogeneous and integral summands are never required to
have separate limits.

The two conormal maps, the complete first surviving load and the original
source comparison are proved in SOURCE_COMPARISON.md, the continuation
of this same whole proof.
