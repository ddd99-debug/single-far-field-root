The sole native predecessor is fact_id **1a8e9272aeee0a0b**, used for
its complete local-input section, including its fixed seed and control
list, wide Laurent norm, actual outgoing solution, and continuity of
outgoing Cauchy data on a fixed surrounding circle. We do not assume
continuity of the moving inner-wall normal density. All conclusions
about the modified source component and its boundary law are proved here.
In particular, the original-plane hypotheses of facts 62d3bf00a06845a8
and 45afb76ace565c1e are not invoked.

## 1. Analytic conventions and the incident perturbation

We first work in normalized coordinates k=1, alpha=0. We restore all
physical units in section 10. We write phi for phi_epsilon and use
Gamma,Sigma,D,Omega,f,h,s,U for the normalized objects during this proof.

The special-function identities used below have the following precise
normalizations. J_n is the power-series solution in the predecessor;
J_n Y_n'-J_n'Y_n=2/(pi r). The order-zero outgoing fundamental solution
is (i/4)H_0^(1)(k r), with (Delta+k^2)Phi_k=-delta. For positive real
r tending to infinity and each fixed nonnegative integer n,

 J_n(r)=sqrt(2/(pi r))cos(r-n pi/2-pi/4)+O(r^(-3/2)),
 H_n^(1)(r)=sqrt(2/(pi r))exp(i(r-n pi/2-pi/4))(1+O(1/r)).       (1.1)

The corresponding differentiated expansions have the differentiated
leading terms and an O(r^(-3/2)) error. These are the positive-real
fixed-order cases of NIST DLMF 10.17.3, 10.17.5 and 10.17(ii)-(iii),
version 1.2.8; no large-order or complex-sector assertion is used.
The order-zero series DLMF 10.8.2 gives exactly

 (i/4)H_0^(1)(k sqrt(v))=E_k(v)-J(v)log(v)/(4pi).              (1.2)

The left side initially uses positive v and its positive square root;
the right side then specifies its analytic continuation on any
logarithm sheet. In particular its physical conjugate uses E_k^c,
not E_k and not a reciprocal incident field. The generating identity
exp(r(t-t^(-1))/2)=sum_(n in Z)J_n(r)t^n (DLMF 10.12.1)
also follows by multiplying the two exponential power series and
collecting Laurent coefficients. Setting t=i exp(i theta) and using
J_-n=(-1)^n J_n gives

 p1(r,theta)=sum_(n in Z)i^|n| J_|n|(r)exp(in theta).          (1.3)

Thus its coefficients in the predecessor's factorial-normalized basis
have absolute values 1/(2^|n| |n|!), and p1 belongs to its fixed X_L.
For epsilon sufficiently small the predecessor applies to q0+epsilon p1.
Its output satisfies

 ||phi-bt||_(16,ell+7/2)+|Q-q|+|c_epsilon|=O(epsilon).         (1.4)

The constants here and all subsequent smallness choices can depend on
the fixed section and chi. The complete outgoing response is
s_tilde_epsilon and the complete total field before division is
q0+epsilon p1+sum c_epsilon,psi Q_psi+s_tilde_epsilon. Division by the
positive real epsilon gives exactly f=p1+h and s as in the statement.
Linearity preserves the radiation condition and both entire zero walls.
For the outer obstacle, s restricted to its exterior has data -f on
Sigma. Uniqueness of the outgoing Dirichlet problem identifies it as
the actual response there. Consequently its far field is the same
function in every observation direction.

Every control in the fixed list is a finite combination of strictly
positive angular orders. This includes its special order-three controls,
which are built from orders six and nine. The zero angular coefficient
of h is therefore exactly -i exp(i chi)H_0^(1)(a)/epsilon. The Wronskian
prevents J_0(a) and Y_0(a) from vanishing together, so this coefficient
is nonzero. All nonzero angular orders vanish at the origin, proving
the stated h(0). All these fields have the entire characteristic-variable
extensions displayed in the statement.

This also proves that h is not outgoing. Its zero angular component is
a nonzero multiple of J_0=(H_0^(1)+H_0^(2))/2; (1.1), or the
Wronskian, shows its H_0^(2) coefficient violates the Sommerfeld
condition. Angular projection preserves that condition. Thus h+s
cannot be outgoing. For fixed epsilon, (1.1) applied to the finitely
many modes gives h(r theta)=O_epsilon(r^(-1/2)), uniformly in theta.
The same decay holds for the actual scattered field s.

## 2. The closed enlarged annulus and the two exact exit faces

Put K={exp(-(ell+1))<=|t|<=exp(ell+1)}. The accepted bound
|log(Q/q)|<=1/4 puts closure(A_Q), with a positive collar, inside K,
and K has a positive collar inside the accepted Laurent domain. Write
e(t)=phi(t)-bt. From its norm,

              sup_K |e'| <= exp(ell+1) ||e||_(1,ell+7/2).

For t1,t2 in K join them by the shorter angular arc on the smaller
radius and then by a radial segment. This stays in K. If the smaller
radius is r and their angular separation is theta in [0,pi], then
2r sin(theta/2)<=|t1-t2| and the radial length is <=|t1-t2|.
Since theta/(2sin(theta/2))<=pi/2, the whole length is at most
(1+pi/2)|t1-t2|. Integration of e' along this path and (1.4) give,
after choosing epsilon smaller,

 |phi(t1)-phi(t2)| >= (b/2)|t1-t2|,
                         |phi'(t)|>=b/2 on K.                  (2.1)

This proves global univalence on the enlarged CLOSED annulus. It
does not infer complex univalence from two embedded physical circles.
The reflected map phi*(t)=conjugate(phi(conjugate(t))) has the same
property. Both coordinates z=phi(t), w=phi*(1/t) are therefore
univalent with nonzero derivatives on A_Q and holomorphic past its
closure.

Choose epsilon so small that |phi(t)-bt|<b|t|/4 on K. This implies
uniform positive lower and upper bounds m<=|z|,|w|<=M on closure(A_Q).
The loop phi(Q T) is homotopic to bQ T through loops avoiding the
closed disk of radius a/4. Since Q->q and phi->bt, that disk is in
its bounded interior. This justifies the fixed anchor rho=a/4.

The set phi({Q<|t|<=Q^(-1)}) avoids Gamma by injectivity. It is
connected, contains Sigma, and Sigma lies in the exterior of D by
the predecessor. Jordan separation therefore puts the entire set in
G. Applying the same reasoning to 1/conjugate(t) gives w in G* on
A_Q. Its exact two boundary limits are

 |t|=Q:       (z,w) in Gamma x Lambda*,
 |t|=Q^(-1):  (z,w) in Lambda x Gamma*,
                   Lambda=phi(Q^(-1)T) compactly contained in G. (2.2)

The compact containment follows because the last circle is compact,
disjoint from Gamma, and in G. In particular neither endpoint is a
corner and Lambda is not the physical second wall Sigma.

n is an immersion and an injection. Suppose a sequence of its
parameters escapes every compact subset of A_Q. A subsequence tends
to one of the two parameter boundary circles. Formula (2.2) forces
one coordinate to tend to a point outside P=G x G*. Thus its images
cannot remain in a compact subset of P. This proves properness into
P. It also proves that the image is closed there. Near every image
point z is a coordinate, so the image is locally the graph of the
holomorphic function w composed with z^(-1). At a point outside the
image, closedness gives a neighborhood where it is empty. Hence it is
a closed smooth analytic curve in P. It is connected and irreducible:
in a connected complex one-manifold every proper analytic subset is
discrete, and a locally finite union of such proper subsets cannot
contain an open coordinate disk.

On the other hand, a sequence tending to |t|=Q^(-1) has z tending
to Lambda inside G, while |t|=Q has w tending to Lambda* inside G*.
These sequences prove nonproperness of the respective coordinate
projections. Product properness has not been substituted for either
one-coordinate assertion.

Uniformly on K, P_A(t)=phi(t)phi*(1/t) tends to b^2. Make epsilon
smaller so that |P_A/b^2-1|<1/2 on K and set

              R_A=2log b+Log(P_A/b^2).                         (2.3)

The power series for Log(1+u) bounds its absolute value by
-log(1-|u|)<=log 2. On T, P_A=|phi(t)|^2, so (2.3) has the physical
real logarithm there. It extends holomorphically across both parameter
boundary circles. The winding numbers of phi(t) and phi*(1/t) on
a positive parameter generator are 1 and -1, by their nonvanishing
homotopies to bt and b/t. Their product and R_A have zero period.

## 3. Complete actual sources and the two rows

The actual density j is smooth on Gamma. This is the local boundary
regularity of the constant-coefficient Dirichlet equation on its
analytic embedded wall with analytic incident data. Only smoothness
for each fixed epsilon is needed, not a uniform density estimate.
For a direct source identity extend U by zero into D and call the
extension U^0. Integration by parts, with the material-to-fluid
normal and zero Dirichlet trace, gives

 (Delta+1)U^0=j delta_Gamma,
                    U^0=f-S_Gamma j.                         (3.1)

Here S uses (i/4)H_0^(1) and the whole wall. To justify the second
identity, its difference is a distributional entire homogeneous
solution and is outgoing outside a circle. Elliptic regularity makes
it a smooth entire solution. Its angular mode of order n is a multiple
of J_|n| inside that circle and of H_|n|^(1) outside it. Matching
the value and radial derivative and using their nonzero Wronskian
forces both coefficients to vanish for every n. Thus the difference
is zero. The same proof gives (3.1) with Sigma and its actual normal
derivative. In particular f=S_Gamma j inside D.

An exterior loop has equal winding about xi in Gamma and 0 in D:
the winding number is constant on the connected closed Jordan
interior, which is disjoint from the loop. Thus (z-xi)/z has zero
logarithmic period on every exterior loop. Its logarithm tending to
zero at infinity exists and is unique. The same reasoning gives the
reflected logarithm on G*. Uniformity on compact subsets, including
in the source variable, permits differentiation under all source
integrals in the statement. Thus H,H# are entire and V,V# are
holomorphic on P.

On the physical slice w=conjugate(z), a product logarithm L with
L=log|z|^2 gives

 L+l_xi(z)+l_xi*(w)=log|z-xi|^2.

Equation (1.2) and (3.1) identify the two physical fields as

             U=V-HL/(4pi),  conjugate(U)=V#-H#L/(4pi).        (3.2)

For the second identity, conjugation changes i/4 in the entire
kernel to -i/4; it therefore produces E_k^c=E_k-iJ/2. It also
changes the incident field to f#, not to 1/f.

Compose (3.2) with n on the physical circle T, where U vanishes.
The two functions
4pi V composed with n-(H composed with n)R_A and its # companion
are holomorphic on the connected annulus A_Q and vanish on T.
The one-variable identity theorem makes them zero on A_Q. These
are exactly the full two source equations in the statement. This
derivation retains f, h, every control, the complete j, and the
conjugate kernel.

## 4. H is nonzero on this curve, using only accepted Cauchy continuity

Use the undivided fields in this section. At epsilon=0 the accepted
seed is U0=exp(i chi)[phi_0(r;a)+zeta phi_3(r;a)cos(3theta)].
The Wronskian gives its inner material-to-fluid normal derivative

       j0(theta)=gamma exp(i chi)(1+zeta cos(3theta)),
                         gamma=-2/(pi a).                    (4.1)

The plane-wave average, obtained by integrating its absolutely
convergent exponential series, is

 J((z-xi)(w-conjugate(xi)))
  =(1/(2pi))integral_0^(2pi)
    exp((i/2)[exp(-i beta)(z-xi)+exp(i beta)(w-conjugate(xi))])d beta.
                                                               (4.2)

For physical z=r exp(i theta), xi=a exp(i varphi), insert (1.3) in
this formula. Orthogonality of the angular exponentials shows that
the zeroth source angular coefficient is J_0(a)J_0(r), and integration
against cos(3varphi) gives J_3(a)J_3(r)cos(3theta). Substitution of
(4.1), with ds=a dvarphi, gives

 H_base(b exp(i theta),b exp(-i theta))
 =4 exp(i chi)[J_0(a)J_0(b)+zeta J_3(a)J_3(b)cos(3theta)].       (4.3)

The seed resonance and the real nonzero E_m=H_m^(1)(b)/H_m^(1)(a)
give J_m(b)=E_m J_m(a) for m=0,3, by taking real parts of this
identity. The two values J_0(a),J_3(a) cannot both vanish. Indeed
the power series give J_0'=-J_1 and the recurrence
J_(n+1)=(2n/x)J_n-J_(n-1), hence

        J_3(x)=(8/x^2-1)J_1(x)-(4/x)J_0(x).

If J_0 and J_1 vanished at the same positive point, uniqueness of
the second-order Bessel ODE with zero Cauchy data would contradict
J_0(0)=1. A common zero of J_0 and J_3 would consequently require
x^2=8. But J_0(sqrt(8))=sum_(r>=0)(-2)^r/(r!)^2: its terms
r=0,1,2 sum to zero, and each consecutive pair r=3,4;5,6;...
has strictly negative sum since the positive term has ratio
2/(r+1)^2<1 to the preceding negative magnitude. Absolute
convergence proves J_0(sqrt(8))<0. Formula (4.3) is therefore
not identically zero on T. Fix one t_star in T where it is nonzero.

We now transfer this nonvanishing to the actual perturbed source
without assuming continuity of its boundary density. Choose a fixed
circle C_R outside all the small perturbed walls, and write
J_(z,w)(y)=J((z-y)(w-conjugate(y))). It is an entire Helmholtz
solution in real y, also for complex (z,w). Green's formula in the
region between Gamma and C_R, using zero Dirichlet trace on Gamma,
gives

 H_tilde_epsilon(z,w)=-integral_C_R
 [J_(z,w) partial_nu s_tilde_epsilon
             -s_tilde_epsilon partial_nu J_(z,w)]ds.            (4.4)

The same pairing for the entire undivided incident field is zero,
which is why only scattered Cauchy data occur in (4.4). The trace
pairing is continuous (it can be read in H^(1/2),H^(-1/2) duality);
the smooth test traces depend continuously on (z,w), with bounded
seminorms on every compact complex coordinate set. The predecessor's
continuous Cauchy data on C_R therefore imply uniform convergence
H_tilde_epsilon->H_base on each such compact set. Combining this
with n_epsilon(t_star)->(bt_star,b/t_star), its value stays nonzero.
After division H=epsilon^(-1)H_tilde_epsilon, so H composed with n
is not identically zero.

## 5. The determinant and the WHOLE component

Expanding the compact source in (3.1) with (1.1) gives, in the
normalization currently k=1,

 F_old(theta)=-integral_Gamma exp(-i theta.xi)j(xi)ds,
 F_new(theta)=exp(i pi/4)F_old(theta)/sqrt(8pi).                 (5.1)

Formula (4.2) gives H(x,conjugate(x))=(1/(2pi))integral
F_old(theta)exp(i theta.x)dtheta. Thus H nonzero implies F_old
is not identically zero. This proof does not use the incorrect
altered-input assertion that f is nowhere zero.

Suppose D_f vanished identically. On the physical slice H#=conjugate(H),
V#=conjugate(V), and (3.2) would give
U conjugate(H)-conjugate(U)H=0. The J_0 expansion in (1.1), uniformly
over the compact source, yields

 H(r theta)=[A_theta exp(ir)+B_theta exp(-ir)]/sqrt(2pi r)
                         +O_epsilon(r^(-3/2)),
 A_theta=exp(-i pi/4)F_old(theta),
 B_theta=exp(i pi/4)F_old(-theta).

Because h and s decay like r^(-1/2) for this fixed epsilon,
U(r theta)=exp(irc)+O_epsilon(r^(-1/2)), c=e1.theta.
Multiplying the putative identity by sqrt(2pi r) gives

 conjugate(A_theta)exp(i(c-1)r)+conjugate(B_theta)exp(i(c+1)r)
 -A_theta exp(i(1-c)r)-B_theta exp(-i(1+c)r)
                                       =O_epsilon(r^(-1/2)).   (5.2)

For c outside {-1,0,1}, the four real frequencies are distinct.
Multiply by the negative of any one frequency and average over
[T,2T]. Its own coefficient remains; each other exponential has
average bounded by 2/(T times its nonzero frequency difference),
and the error has average O_epsilon(T^(-1/2)). Let T tend to
infinity. All four coefficients vanish. Continuity fills the
finitely many excluded directions, contradicting (5.1) and H!=0.
Hence D_f is not identically zero on P.

Section 3 puts the closed analytic curve n(A_Q) in its zero set.
We explain why this is already an entire reduced irreducible
component. Locally use coordinates (u,v) in which n(A_Q) is v=0.
A nonzero holomorphic equation vanishing there has the form
v^m a(u,v), m>=1, with a(u,0) not identically zero on that
coordinate disk. Such a factorization follows by taking the first
nonzero coefficient in its convergent Taylor series in v.
The exceptional zeros of a(u,0) are discrete. Away from them,
the reduced zero set near the curve is just v=0. Local
factorization (or Weierstrass preparation at an exceptional point)
gives finitely many local branches. A global irreducible component
containing this local open branch cannot strictly contain the
closed analytic subcurve n(A_Q): restriction of a local defining
equation of the subcurve to that component vanishes on an open
branch and continues to vanish, whereas a proper analytic subset
of an irreducible curve has dimension zero. Thus it equals n(A_Q).
Closedness in P is essential to this step. Possible other components
meet it only in a locally discrete set; repeated factors are
removed in taking the reduced component.

The physical normal derivative on Sigma is not identically zero.
Otherwise U and its normal derivative would vanish on a physical
interior curve in G. In analytic coordinates along this curve the
Helmholtz equation recursively makes every normal derivative zero
from its zero value and first normal derivative. Analyticity gives
U=0 in a neighborhood, hence throughout connected G, contradicting
U(r theta)=exp(irc)+O_epsilon(r^(-1/2)). The normal derivative on
Sigma is real analytic and its zero set is therefore discrete unless
it is identically zero. H restricted to Sigma is likewise analytic
and not identically zero by section 4. The exceptional intersections
with other determinant components are also discrete. On the compact
physical circle they are finite. Choose t0 outside their union.
Then H(x0,conjugate(x0)) partial_nu_Omega U(x0)!=0, and the selected
physical germ lies on exactly the component C=n(A_Q).

The embedding n identifies the smooth curve C with A_Q; its
normalization is the same annulus. We have not continued into a
different ambient domain across either source face. Sections 2 and
3 give 4pi V=HR_A everywhere on A_Q. Since H is not identically
zero, its zeros there are isolated. At each one the identity shows
that V vanishes to at least the same order. The quotient extends
there and equals R_A. The second row remains valid there too.
No punctures or additional sheets are introduced at those zeros.

## 6. Source traces, arc jumps, and fixed integers

The source logarithms in sections 1 and 3 are globally fixed on the
two exterior domains. At a source-face limit one coordinate reaches
a smooth point of Gamma while the other remains in the compact
curve Lambda* away from Gamma*, or conversely. The source integral
then has just one integrable logarithmic singularity. Here is a
uniform trace argument: in arclength coordinates near an arriving
point, the wall is a smooth graph with nonzero tangent, and the
integral over an interval of length delta of the absolute logarithmic
singularity is bounded by C delta(1+|log delta|), uniformly in the
one-sided approaching point. This follows by comparison with
integral_(-delta)^delta |log sqrt((s-s0)^2+t^2)| ds after shrinking
the graph chart. The smooth compact kernels and density are bounded
there. On the complementary source arc the integrands converge
uniformly. First let the arrival approach the wall, then delta tend
to zero. This proves continuity of both full source rows to every
point of each closed parameter boundary. It also applies to their
regular numerator expressions. Their other factors R,z,w already
extend across those parameter boundaries. No derivative-kernel
absolute-integrability assertion is needed.

For explicit cut bookkeeping, parametrize Gamma counterclockwise by
arclength gamma:[0,T_Gamma]->Gamma, and choose the cut gamma(0)
outside the current endpoint chart. Define the local source logarithms

 ell_z(s;z)=log(z-gamma(0))+
                  integral_0^s gamma'(v)/(gamma(v)-z)dv,
 ell_w(s;w)=log(w-conjugate(gamma(0)))+
                  integral_0^s conjugate(gamma'(v))/(conjugate(gamma(v))-w)dv.

The initial logs are fixed on this chart. Their source derivatives
are the derivatives of log(z-gamma(s)) and
log(w-conjugate(gamma(s))). Their increments as s runs from 0
to T_Gamma are 2pi i for z in D, -2pi i for w in D*, and zero
for the respective exterior coordinates. At z=gamma(sigma) the
exterior-minus-interior jump of ell_z is
-2pi i 1_(s>sigma); at w=conjugate(gamma(sigma)) that of ell_w
is +2pi i 1_(s>sigma). For example these signs follow by deforming
the positive source contour near the crossing to its oriented
tangent: the interior value of the positive Cauchy contour acquires
2pi i, and conjugation reverses its orientation. The initial arc
before sigma is unchanged; after sigma the enclosed crossing
contributes that full increment. This establishes the indicated
step functions including their signs.

For sigma,tau in {i,e}, form the FULL local reference field

 U_f^(sigma tau)=f-integral E_1(v_gamma(s))j(s)ds
       +(1/(4pi))integral J(v_gamma(s))
                   [ell_z^sigma(s;z)+ell_w^tau(s;w)]j(s)ds.

Its # companion replaces f,E_1,j by f#,E_1^c,conjugate(j) and
uses the same source logarithms. In this formula sigma,tau label
sides, not the arclength endpoint used next. Define
A_v[j]=integral_v^T_Gamma J(v_gamma(s))j(s)ds. The integrated
trace jumps are precisely

 U_f^ee=U_f^ie-(i/2)A_v[j]             on the z-source face,
 U_f^ee=U_f^ei+(i/2)A_v[j]             on the w-source face,     (6.1)

with the identical two signs and conjugated density for the # row.
Every integral is over its actual indicated source arc; no source
segment or full-wall term is omitted.

To relate the cut reference to the canonical quotient, define locally

 L_cut=log(z-gamma(0))+log(w-conjugate(gamma(0)))
                   -l_gamma(0)(z)-l_gamma(0)*(w).

Then exp L_cut=zw and
ell_z^e(s;z)+ell_w^e(s;w)=L_cut+l_gamma(s)(z)+l_gamma(s)*(w).
Consequently U_f^ee=V-H L_cut/(4pi). The actual common-zero sheet
therefore has, with the SAME integer N=(R_A-L_cut)/(2pi i),

 0=U_f^ie-(i/2)A_v[j]-(iN/2)H,
 0=U_f^(#;ie)-(i/2)A_v[conjugate(j)]-(iN/2)H#                 (6.2)

on the z-face; on the w-face replace ie by ei and both minus
arc signs by plus. The integer is locally constant on each arriving
tail because both logarithms exponentiate to zw. A change of
reference by 2pi i m changes U_f^ee by -imH/2 and changes N to
N-m, leaving the actual row unchanged. The # row has the same
transformation. Thus reference changes cannot remove compensation.

There is also a single reference near the entire compact product
image, namely 2log b+Log(zw/b^2); relative to it the integer is
zero. This concerns only the product logarithm. For the cut source
logs the nonzero increments and arc terms in (6.1)-(6.2) are still
present. The coordinate winding pair (1,-1) proved in section 2
is compatible with this zero product period. For example, moving
the z-source endpoint once positively around Gamma changes
A_(T_Gamma)[j]-A_0[j]=H at the common endpoint. The corresponding
continued ie reference changes by iH/2: its interior z-log has
zero target winding about each fixed source point, whereas its
exterior w-log has winding -1. These two changes cancel in (6.2).
The # identity replaces H by H#. This verifies the full source
period bookkeeping without declaring either term separately periodic.

## 7. The original universal cover and its exact boundary probability

Let ell_Q=log(1/Q)>0. The Mobius map eta->(1+eta)/(1-eta) maps
Delta biholomorphically onto the right half-plane. Its logarithm
has imaginary part in (-pi/2,pi/2). Multiplication by 2ell_Q i/pi
and addition of i theta0 maps it biholomorphically onto

                 T_Q={tau:-ell_Q<Re tau<ell_Q}.

Exponential is the usual covering of this simply connected strip
onto A_Q, with deck translations 2pi i m for integers m. It is
therefore the universal cover, and t(0)=t0. Composing with the
normalization n gives exactly the cover in the statement.

For eta=exp(i varphi), varphi outside {0,pi}, the Mobius boundary
value is i cot(varphi/2). On 0<varphi<pi its argument is pi/2,
so Re tau=-ell_Q and |t|=Q. On pi<varphi<2pi its argument is
-pi/2, so Re tau=ell_Q and |t|=Q^(-1). On each of these open
semicircles all formulas extend analytically across a neighborhood,
which proves nontangential, not only radial, limits. The exceptional
points eta=1,-1 have m-measure zero. Formula (2.2) identifies these
limits as exactly the two mixed faces, each with m-mass 1/2. There
are no corner endpoints. This gives the stated mu directly on the
original disk, without choosing an alternate boundary law.

For a continuous function on the two circles of boundary A_Q,
its harmonic extension composed with t is bounded harmonic on
Delta. Its disk mean and bounded convergence at the limits just
computed show that the t-boundary distribution is the harmonic
measure of A_Q at t0. The map t->1/conjugate(t) fixes t0 and
exchanges the two boundary circles. It preserves this harmonic
measure, by uniqueness of the bounded Dirichlet extension. It
changes n(t) to (conjugate(w),conjugate(z)), and R_A to its
conjugate. Hence it gives the asserted invariance of the same mu.

For completeness let b0>=0 be continuous on Gamma, and let u_b0
be its bounded exterior harmonic extension to G, including infinity.
Its existence follows by inversion about the interior anchor to
a bounded Jordan domain and the Dirichlet solution there; smooth
boundary supplies barriers and boundary continuity. Positivity
comes from the maximum principle. Since u_b0 composed with Z is
bounded harmonic, its disk mean yields

 integral u_b0(z_b)dmu=u_b0(x0)=integral b0 d omega_G^x0.

The contribution from the face z_b in Gamma is integral b0 there;
the other face has a nonnegative contribution. This proves the
source-face marginal domination for continuous nonnegative tests,
then for Borel sets by regularity of finite measures. The argument
for W gives its stated domination.

## 8. Singular loss and all finite logarithmic moments

The bounds m<=|z|,|w|<=M and (2.3) on the closed annulus put
Z,W,Rcal,1/Z,1/W in H^infinity(Delta). They immediately prove all
the stated coordinate and canonical-log moments. They also bound
the positive harmonic functions

          Re L_z=log(|Z|/rho), Re L_w=log(|W|/rho)

above and below by finite positive constants. A bounded harmonic
function on the disk is the Poisson integral of its bounded
boundary function: apply the Poisson formula at radius r and
bounded convergence along r increasing to one. Uniqueness of the
Fourier coefficients identifies its representing measure. Thus
both Herglotz measures have bounded densities with respect to m;
they have neither atomic nor diffuse singular part. This direct
proof uses no altered application of the original-plane singular-
loss theorem. Calibration at zero and exponentiation give
L_z+L_w=Rcal-2log rho.

Individual logarithms need not be bounded in imaginary part. Their
finite moments can nevertheless be checked on this same disk.
The smallness used in section 2 gives the single-valued bounded
Laurent-annulus log a_z(t)=Log(phi(t)/(bt)). Its reflected version
a_z*(u)=conjugate(a_z(conjugate(u))) is also bounded. Up to the
opposite constants 2pi i n required by the selected beta0,

 L_z=log(b/rho)+tau+a_z(exp tau),
 L_w=log(b/rho)-tau+a_z*(exp(-tau)).                           (8.1)

The sum has exactly the already calibrated product logarithm.
The function tau is a constant plus (2ell_Q i/pi)
[Log(1+eta)-Log(1-eta)]. The imaginary parts of the latter two
logs are bounded. Uniformly in 0<r<1, the angular measure of
{|1-r exp(i varphi)|<s} is at most C s for 0<s<1/2, by the chord
length on the unit circle; the same holds with plus. Integrating
this exponential tail after s=exp(-u) proves
sup_r integral |Log(1+/-r exp(i varphi))|^p dm<infinity for every
finite p>0. Formula (8.1) proves the claimed H^p bounds. This also
specifies the logarithm branches through arbitrary windings of
the original disk cover.

## 9. Full Green areas, the covering sum, and the surviving boundary term

The bounded circular annulus has its positive Dirichlet Green
function G_A, with pole -log|t-t0| and normalization
-Delta G_A=2pi delta_t0. One construction subtracts from
log(R0/|t-t0|) its harmonic extension of the boundary values;
the annular Dirichlet extension can be obtained mode by mode from
the Fourier series on its two circles. The maximum principle gives
positivity and uniqueness, and comparison under compact exhaustion
identifies this with the minimal positive Green function. It
vanishes at the boundary, is smooth away from its pole, and is
bounded by C+|log|t-t0|| on a small pole disk and by a constant
elsewhere. Consequently integral_A_Q G_A dA<infinity.

The functions z,w,R_A,exp(R_A/4) are holomorphic on a neighborhood
of closure(A_Q), so each has bounded derivative there. A bounded
weight on its compact image therefore gives both claimed full
area integrals. This is integration over the entire normalization;
the measure |u'|^2 dA=(i/2)du wedge dconjugate(u) retains every
projection multiplicity. Moreover
|exp(R_A/4)|^2=|zw|^(1/2)<=sqrt(3/2)b, so its whole image is
inside a disk of that squared radius. Its image area is at most
pi sqrt(3/2)b, as asserted.

We prove the cover identity used for the disk integral and N_W,
including its infinite repetition. Let psi:T_Q->Delta be the
inverse of the map tau(eta) in section 7, and put

     g_T(tau)=log(1/|psi(tau)|).

It is the strip Green function with pole tau0=i theta0. With
v=exp(pi(tau-i theta0)/(2ell_Q i)), one has
psi(tau)=(v-1)/(v+1). Thus g_T=log|(v+1)/(v-1)|.
As Im(tau) tends to either infinity it is bounded by
C exp(-pi|Im(tau)-theta0|/(2ell_Q)), uniformly over the closed
strip once away from the pole. This follows by expanding that
logarithm in v when |v| is small and in 1/v when |v| is large.
It is zero on the finite horizontal-coordinate edges Re tau=+/-ell_Q.
The nonnegative series

        sum_(m in Z) g_T(tau+2pi i m)                          (9.1)

therefore converges locally uniformly away from the pole lifts,
is 2pi i-periodic, has the required logarithmic pole on the
annulus quotient, and vanishes on both boundary circles. By
Dirichlet uniqueness it equals G_A(t0,exp tau). Each summand is
log(1/|eta|) for one lift of exp tau, so

        G_A(t0,t)=sum_(eta:t(eta)=t) log(1/|eta|).              (9.2)

Splitting the disk into fundamental covering pieces and using
nonnegative change of variables and (9.2) gives

 integral_Delta log(1/|eta|)a_u(u(t(eta)))|(u composed with t)'|^2 dA
 =integral_A_Q G_A(t0,t)a_u(u(t))|u'(t)|^2 dA.

Boundary pieces of such a decomposition have planar measure zero;
the equality can alternatively be obtained on disjoint evenly
covered disks and then by countable additivity. No finite covering
degree has been assumed.

The maps z:A_Q->B and w:A_Q->B* are conformal bijections. For
xi in B* there is exactly one surface preimage of w; all disk
preimages are its covering lifts, each simple. Equation (9.2)
therefore proves N_w=N_W. Outside B* there are no preimages,
and the Green boundary value on Lambda* is zero. At the pole
value the value is positive infinity, as is usual for the Green
singularity; this causes no local integrability problem.

Under the conformal map w, G_A becomes the Dirichlet Green
function g_B of B* with pole w(t0). Extend it by zero to G*.
For any test function phi0 in C_c^infinity(G*), Green's second
identity on B* with a small pole disk removed gives, on taking
the disk radius to zero,

 integral_B* g_B Delta phi0 dA
   =-2pi phi0(w(t0))
                   -integral_(partial B*) phi0 partial_nu g_B ds.

The boundary term on Gamma* vanishes because the test function
is supported away from that boundary of G*. On Lambda*,
-(1/(2pi))partial_nu g_B ds is exactly its harmonic measure
density based at w(t0). This identification follows from the
same Green formula applied to any harmonic Dirichlet extension.
By section 7 and the conformal map w this measure is the
pushforward of mu restricted to Mixed_z. This proves

 (Delta N_w)/(2pi)=(w_b)_*(mu|Mixed_z)-delta_(w(t0)).           (9.3)

Its positive mass is exactly 1/2. The image B* lies in a bounded
annular region, so N_w is zero outside its closure and all distant
tail-shell integrals vanish. Interchanging z and w gives the
other formula with Mixed_w. Formula (9.3) exhibits the finite
interior projection-boundary term despite all the finite area
and moment conclusions.

## 10. Nonzero retained compensation and fixed physical units

We already proved h(0)!=0 and the incoming component. We also
verify the strict failure of ff#=1 on this component. At epsilon=0
the value of q0 on the outer physical circle is

 -i exp(i chi)[H_0^(1)(a)J_0(b)
                         +zeta H_3^(1)(a)J_3(b)cos(3theta)].

By section 4 at least one of J_0(a),J_3(a) is nonzero, and its
corresponding J_m(b)=E_mJ_m(a) is nonzero. The two Hankel values
are nonzero by the Wronskian. Hence this function is not
identically zero. Fix one nonzero point on that circle. From
phi_epsilon->bt, c_epsilon->0, and the compact convergence of
the entire incident fields, the undivided incident value at
the corresponding perturbed outer-wall parameter tends to that
nonzero value. Thus |f| is bounded below by a positive constant
times epsilon^(-1) there. For all sufficiently small epsilon it
is greater than one. On the physical slice ff#=|f|^2, proving
that ff# is not identically one on C. The algebraic identity
ff#=1+p h#+p^(-1)h+hh# follows without any cancellation assumption.

For y in D, (3.1) gives f(y)=integral_Gamma Phi_k(y,xi)j(xi)ds.
The fundamental solution is symmetric in its two arguments.
Multiply this identity by each coefficient a_l and sum over
the finitely many specified y_l. This proves the full inner-wall
point-pole pairing in the statement. The same zero-extension
identity for Sigma holds in Omega, which contains D, and proves
the outer-wall equality. For y=0 the value is exactly
1-i exp(i chi)H_0^(1)(a)/epsilon, including its nonzero correction.
This is a concrete source compensation, not merely an upper bound
on an error. It cannot be removed by knowing moments or quotient
classes. We do not assert the nonnested two-color hypotheses
of other point-pole constructions for these nested walls.

Finally set x=k^(-1)Oy with the prescribed k,d. The predecessor
gives this scaling of the actual fields, walls and radiation
condition. Characteristic coordinates transform by
z=k^(-1)exp(i alpha)z1 and w=k^(-1)exp(-i alpha)w1.
The density and arclength satisfy j_phys=k j_norm and
ds_phys=k^(-1)ds_norm, so the source measure j ds is unchanged.
The logarithms l_xi are unchanged under the simultaneous scaling
and rotation. Directly from their definitions,

 J_k(v)=J_1(k^2 v),
 E_k(v)=E_1(k^2 v)-(log k)/(2pi)J_1(k^2 v).

Consequently H_phys=H_norm under the coordinate map,
V_phys=V_norm-H_norm log k/(2pi), and the same relation holds
for the # row. The determinant is unchanged by these common
row corrections, and

              R_phys=R_norm-2log k.

All source equations and their integer/arc corrections therefore
transform exactly to the statement's conventions. The annulus,
the based cover, and the masses of its two faces are unchanged.
The anchor becomes rho=a/(4k), the coordinates and their lower
and upper bounds scale by k^(-1), and the image area of exp(R/4)
scales by k^(-1). The physical far field obeys
F_phys(theta)=k^(-1/2)F_norm(O^T theta), exactly as in the
predecessor. Neither k nor d is selected from the geometry.

All five conclusions now hold in the fixed physical coordinates.
The only field with radiation is the actual s for the input f=p+h;
the nonzero h and its source compensation are part of the result.

## Source metadata

Native predecessor: 1a8e9272aeee0a0b, invoked only in sections 1,
2 and 4 for its precise section output. The auxiliary derivation
that suggested this proposition is not a premise. Original-plane
facts 62d3bf00a06845a8 and 45afb76ace565c1e were read to check
their interfaces and are not invoked.

External formula source: NIST Digital Library of Mathematical
Functions, chapter 10, version 1.2.8 (2026-09-15),
https://dlmf.nist.gov/10.8 (10.8.2),
https://dlmf.nist.gov/10.12 (10.12.1), and
https://dlmf.nist.gov/10.17 (10.17.3, 10.17.5, derivative and
positive-real remainder statements). Section 1 states all of the
formula input actually used. The generating and recurrence
identities also follow from the predecessor's specified power
series as shown in this proof. A targeted search_arxiv_theorems
query for the fixed-order asymptotics returned related asymptotic
statements including arXiv:1107.2007 Theorem 1; none of those
additional papers is used as a premise. The primary DLMF formulas
were read directly and their positive-real fixed-order hypotheses
checked. No numerical computation, finite truncation evidence,
period/optical identity, or unproved boundary-density continuity
is used.
