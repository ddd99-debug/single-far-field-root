## P.9. Independent profiles, common carriers, and the full mixed estimate

All domains, collars and reference data are fixed as in S. The finite
q-image construction in P.7 can retain ANY initially chosen strictly
interior disks/annuli: in the reference q_* coordinate shrink delta
until Q_f is C1-close to identity on a larger convex disk. The contraction
argument there keeps W+ and all its positive margins fixed. A reference
chart cutoff, equal to one on every Z_f(closure A), restricts all
following expressions to this one injective disk. Its complement
is separated from the supports. Extending by zero creates no other
q-preimages on the rest of the wall.

In polar q coordinates w=R exp(i theta), with theta periodic, use the
actual metric, J=Im(conj(q_f)grad q_f), and physical density mu_f:

  J^flat=R² dtheta, b_c=mu_f^-1 partial_theta,
  P_J=I-J tensor J/|J|²,
  S_0=(b_c tensor b_c)/(b_c·J)+P_J,
  K_0=chi² S_0,                                            (89)

where chi is a fixed Gevrey-s radial cutoff compactly supported in
(a,b), equal to one near [a_0,b_0]. Since b_c·J=R²/mu_f>0,
S_0 is positive definite: a vector in its nullspace would be both
parallel to J and orthogonal to b_c. S_0 J=b_c and the actual divergence

  div V=(mu_f R)^-1[partial_R(mu_f R V^R)
                                  +partial_theta(mu_f R V^theta)] (90)

gives div(K_0J)=0. The uniform metric/area bounds give a common positive
minimum eigenvalue on the support of chi.

For r_f in (S7), put F(R,theta)=mu_f R r_f=mu_0 R rhat. In particular
this weighted right side is independent of f. Choose fixed Gevrey-s
eta_0 compactly supported in (a_1,b_1), integral one, and set

  A_r(theta)=integral_(a_0)^(b_0) F(v,theta)dv,
  B_r(theta)=integral_0^theta A_r(t)dt,
  V^R=(mu_f R)^-1 integral_(a_0)^R [F(v,theta)-eta_0(v)A_r(theta)]dv,
  V^theta=(mu_f R)^-1 eta_0(R)B_r(theta),
  L_r=(V tensor J+J tensor V)/|J|²
                              -(V·J)J tensor J/|J|⁴.       (91)

The exact area mean says integral_0^(2pi)A_r=0, so B_r is periodic
with matching derivatives. Below a_1 both components vanish; above
b_1 the radial integral is A_r-A_r=0. Flat boundary jets give smooth
zero extension. Formulas (90),(91) show L_rJ=V and div(L_rJ)=r_f.

Every operation in (89),(91) has a common Gevrey-s pair. Use a finite
collection of analytic polar charts, at the fixed positive radial
margins, with (17) for each conversion. Radial and angular integration
bound the zeroth derivative by the interval length or 2pi times the
input norm; positive-order derivatives either pass under the integral
or evaluate one fewer input derivative. Replace each growth constant
B by max(1,B). Positive divisions by mu_f,R,|J| use (15),(17) and
the common positive lower bounds. Thus the amplitude of L_r is
bounded by C_L M with a fixed growth constant B_L, and its C0 bound
is common. There is no frequency in these bounds.

For completeness fixed Gevrey-s cutoffs are obtained from
beta=1/(s-1), b(t)=exp(-t^-beta) for t>0 and zero otherwise. On
|z-t|<=delta_b t, delta_b=min(1/4,1/(8beta)), its positive branch
obeys Re z^-beta>=c_b t^-beta, c_b=(1+delta_b)^-beta/2.
Cauchy and maximization in t^-beta give

  |b^(n)(t)|<=[delta_b^-1(c_b beta)^(-1/beta)]^n (n!)^s.

Products of translates/rescalings and the transition
b(t-a)/(b(t-a)+b(a'-t)) on [a,a'] give the required cutoffs.
The denominator has a positive compact minimum. All derivatives
at the zero extension edge vanish. This supplies their actual pairs,
with the deterioration as s decreases to one retained.

At f=0 choose the finite positive tensor basis of native91c §3:
at each point three equiangular unit vectors transformed by S_0^1/2
have linearly independent rank-one squares and a strictly positive
decomposition of S_0. Choose constant real q-covectors perpendicular
to those vectors in the actual metric. The tensors

  Q_kappa=|grad(kappa·w)|^-1(I-e_kappa tensor e_kappa)

then form a basis on a small neighborhood, with positive coefficients
for S_0. Take a finite subcover of the compact support of chi and
fixed Gevrey-s functions zeta_l with sum zeta_l²=1 there. Such a
partition is formed from bumps divided by the positive square root
of their squared sum. These choices depend only on the reference.

Shrink delta again, using the finite C1 q-chart and metric convergence,
so all the same three-tensor bases remain invertible and their
S_(0,f) coefficients are at least gamma>0 on their fixed compact sets.
Their inverse matrix norms are common. The coefficients representing
L_r have absolute value at most C_B M. Set

  lambda=1+2 C_B M/gamma.                                  (92)

The coefficients c_(lj)^tau of S_(0,f)+tau L_r/lambda in these bases
are at least gamma/2. Pair recipes for the basis matrix inverse and
positive square roots give common order-s pairs for
sqrt(lambda) chi zeta_l sqrt(c_(lj)^tau), divided by sqrt(lambda).
Their squared tensors sum to lambda K_0+tau L_r exactly.

Enumerate all these finitely many covectors. Rescale the j-th by a
positive c_j until its MINIMUM gradient norm over the entire family
and compact support exceeds twice the maximum of all earlier ones.
The uniform metric bounds make this a finite choice before f,rhat,N.
Multiply its amplitude by sqrt(c_j). Since Q_(c_j kappa)=Q_kappa/c_j,
the tensor identity is unchanged. All doubled and signed distinct
covector sums are now uniformly nonzero. Denote their Euclidean
minimum length by kappa_mix>0 and the individual minimum by
kappa_min>0. We have produced (S8) and common amplitude pairs

  ||D^m a_j^tau|| <= A_a sqrt(lambda) B_a^m(m!)^s,           (93)

in Cartesian q coordinates, including every zero-extension edge.
This constructs the carriers for the independent balls (S3),(S6).

We next give the uniform quadratic calculation explicitly. In the
actual q chart let u=w_1,v=w_2, j=(-w_2,w_1) and

  A_q h=Im(conj(q_f)Lambda_f(q_f h))=(C+R_op)h,
  C=M_u L_f M_v-M_v L_f M_u,
  R_op=M_u K_f M_u+M_v K_f M_v.                            (94)

These are exact operators. C^t=-C for physical area and R_op has
the full uniformly bounded radiative kernel from P.8. Thus for real
h and any complex test b,

  integral b h C h dS_f=(1/2)integral h [M_b,C]h dS_f.      (95)

Localize with fixed nested q-chart cutoffs equal to one at all supports.
The exact localized C symbol is c=-i j·partial_xi ell_f. By (87),

  c=c_0+c_-1, c_0=i J·xi/|xi|_g,
  p_(b,-1)=-|xi|_g^-1 grad b·(I-xihat tensor xihat)J,        (96)

where p_(b,-1) is the principal symbol of [M_b,C], even in xi.
The coordinate kernel already contains mu_f(y). These expressions
therefore use actual area, not Lebesgue symmetry of the scalar symbol.

For a fixed compact extension btilde, the EXACT commutator symbol is

  p_b(w,xi)=-(2pi)^-2 integral exp(iw·eta)
                       [c(w,xi+eta)-c(w,xi)] btilde_hat(eta)deta. (97)

Fourier integration by parts through order eight gives
integral(1+|eta|)^j|btilde_hat|<=C||b||_C8 for j<=5.
On |eta|<=|xi|/2 Taylor expansion of c leaves a bound
C|xi|^-2|eta|². On its complement use C(1+|eta|) and
|xi|²<=4|eta|². The derivative of c_-1 contributes order -2.
Using the COMMON bounds (87), at low and high xi this gives

  sup <xi>² |p_b-vartheta p_(b,-1)|+sup |p_b|
                                               <=C_*||b||_C8. (98)

No family-symbol norm is hidden in C_*. For a supported amplitude a,
the exact Fourier shift evaluates p_b at N kappa+eta. Split at
|eta|=N|kappa|/2, use (98) and homogeneity on the first part and
the tail weight N^-2(1+|eta|)² on the second. It follows that

  ||[b,C](a exp(±iN kappa·w))
       -N^-1 exp(±iN kappa·w)p_(b,-1)(w,±kappa)a||_L2
                              <=C_*||b||_C8||a||_C8 N^-2.  (99)

For outputs outside the localization, integrate twice in the supported
input direction. P.8's separated C2 kernels and the physical density
give the same bound over the entire wall. The radiative R_op has
the same O(N^-2) bound by two such integrations. Nothing from K_f
has been removed.

For h_N=sum a_j cos(N kappa_j·w), (95),(99) give the diagonal
average factor 1/2 from the cosine and 1/2 from the skew identity.
Every other leading product has phase N times a doubled covector
or one of ±kappa_i±kappa_j. Integrate once in that constant direction;
its positive kappa_mix and the outside factor N^-1 give O(N^-2).
The differentiated leading amplitude uses only b C2, a C1 and fixed
metric derivatives. Summing ALL ordered pairs gives

  |N integral b h_N A_q h_N dS_f
                   -(tau/4)integral b r_f dS_f|
       <= C_* (sum_j||a_j||_C8)^2 ||b||_C8/N.               (100)

The final integration by parts is div((lambda K_0+tau L_r)J)=tau r_f.
P.6–P.7 bound the entire test families omega P_f/conj(q_f) and
omega K_f^FF/conj(q_f) in C8, and (93) gives sum||a_j||_C8<=C sqrt(lambda).
For the exact compensated second jet

  W_N=-E_f[q_f h_N],
  Z_N=DO_f(0)g_N+D²O_f(0)[h_N,h_N],
  Z_N|Gamma_f=2i h_N A_q h_N/conj(q_f),                    (101)

we obtain the uniform ENTIRE observation estimate

  ||N Z_N-tau(i/2)E_f[r_f/conj(q_f)]||_X<=C_Z lambda/N.     (102)

The jet formula follows by differentiating the zero wall trace:
W=-h q_f and Z=2h Lambda_f(q_f h)+H_f h²q_f-g q_f on Gamma_f.
The equation gives partial_nu² U_f=-H_f q_f there. Substituting the
TOTAL compensator (S9) yields (101), including every mixed carrier.

## P.10. Uniform decay, full compensator growth, and chart losses

For the first jet use the actual kernel representations in P.6.
In q coordinates every near-field or FF4 value is a finite sum of
integrals of mu_f(w) q_f(w) a_j(w) times the corresponding full kernel
and exp(±iN kappa_j·w), with the cosine factors 1/2. Products and
composition with Z_f, using P.7, give one derivative bound
C_A sqrt(lambda)B_A^m(m!)^s for the supported integrand, uniform on
the ENTIRE fixed complex compacts. Include unit directional derivatives
in B_A. Integrating m times yields

  ||W_N||_X <= C sqrt(lambda)[B_A/(N kappa_min)]^m(m!)^s.

For x=(N kappa_min/(2B_A))^(1/s)>=2 take m=floor x. Since m!<=m^m,
the last factor is <=2^-m. Therefore

  ||W_N||_X<=C_1 sqrt(lambda)exp(-c N^(1/s)),
  c=(log 2)/2 (kappa_min/(2B_A))^(1/s)>0, N>=N_0.           (103)

This is actual PDE-derived Gevrey decay; the unknown radiative
smooth kernel is not assumed to have factorial bounds. The PDE
kernel estimate retained its full starting norm and K_*.

Let v=s_+, p_+=1/v. Choose

  r_h=min(1,(2B_a)^-1,rho_r,eta_ann/8)>0,
  b=v max_j(r_h||kappa_j||_1)^(1/v).                       (104)

The order-s amplitudes have bounded order-v norm at this width.
For x>=0, sum_n x^n/(n!)^v<=exp(v x^(1/v)), by comparing the
l^v and l^1 norms of x^(n/v)/n!. The multi-index exponential sum
is bounded by this expression with x=r_h N||kappa||_1. Hence

  |h_N|_(v,r_h;q chart)<=C_h sqrt(lambda)exp(b N^p_+).       (105)

Perform the physical chart composition before the DtN. Convert (105)
to the pair (C_h sqrt(lambda)exp(b N^p_+),r_h^-1) and compose with
the common pair (A_Q,B_Q) of Q_f on the slightly larger injective
reference patch, with its fixed support cutoff. Formula (17) gives
growth B_h=2B_Q(1+2A_Q/r_h), independent of N and lambda. Set

  r_in=min((2B_h)^-1,r_q,r_coeff,r_cutoff)>0.

Product with q_f and the cutoffs gives

  |(q_f h_N) composed X_f|_(v,r_in)
                          <=C_b sqrt(lambda)exp(b N^p_+).  (106)

Any extra fixed factor from the reference cutoff is included in C_b
and the width; every component conversion includes its dimension.
The complete trace is zero off this one patch. Thus its global H1/2
norm is bounded by C_tr(1+2/r_in) times (106), using the common
physical chart and area bounds. This pays the global term in (49).

Apply the FULL nonhomogeneous estimate P.5 at order v, input width
r_in. Its explicit forced recurrence (50)–(53) supplies a COMMON
r_Lambda>0 and

  |Lambda_f(q_f h_N) composed X_f|_(v,r_Lambda)
                       <=C_Lambda sqrt(lambda)exp(b N^p_+). (107)

C_Lambda includes C_E, K_*, the trace factor, and the nonzero starting
norm. The exact tangential boundary term in (53) remains. A Gevrey
cutoff times 1/q_f is constructed on a larger fixed annulus with
the reciprocal recipe and then composed with Q_f; denote its width
and bound by r_m,C_m. The physical H_f has a common pair from two
embedding derivatives, the metric inverse and the normal; denote
its width by r_H. Take

  rho_+=(1/2)min(r_in,r_Lambda,r_m,r_H,1).                  (108)

Algebra and real part give the WHOLE compensator bounds

  |h_N composed X_f|_(v,rho_+)<=C_h sqrt(lambda)e^(b N^p_+),
  |g_N composed X_f|_(v,rho_+)<=C_g lambda e^(2b N^p_+).    (109)

This is g_N=H_f h_N²+2h_N Re[(omega/q_f)Lambda_f(q_f h_N)]
with the total h_N. Its product factor makes its zero extension
Gevrey at the same supported edges, despite the nonlocal DtN.

The finite width losses, in order, are: local coefficient and
Dirichlet recurrence; real q inverse and physical density; polar
changes, integrations, cutoffs and positive tensor coefficients;
the q-to-reference composition giving B_h; multiplication by q_f;
the nonhomogeneous DtN forcing-width loss and boundary recurrence;
annular reciprocal and curvature; and the final minimum (108).
Their amplitudes can grow with the fixed full K_*, but none depends
on f,N,epsilon. The factor m in pair-to-summed-norm conversion is
included at each vector/matrix conversion.

## P.11. Common actual Taylor domain and every nonlinear term

There is one bounded linear extension, for each base f, of a normal
height rho on Gamma_f to an ambient vector field: transport the fixed
reference collar by Phi_f, multiply rho nu_f by a fixed transverse
cutoff, and extend by zero. Its C1 and C6 operator norms are common
by the finite G_j. It is supported away from the complete observer
and representation surfaces. For a common small C1 radius r_T,
I+V_(f,rho) is an actual ambient diffeomorphism. Pull back the new
problem first by this map and then Phi_f to the SAME reference domain.
The exact coefficients are determinant times inverse-Jacobian products
and the mass determinant, while the outer sphere DtN and load ell_p
are unchanged. A common perturbation bound C_pert||rho||_C1 and the
full inverse bound 2K_* give, for example, the additional requirement
4K_* C_pert r_T<=1/2. All geometric and complex-observation gaps impose
further positive finite upper bounds on r_T; take their minimum.

The coefficients extend analytically to the complex C1 ball and its
inverse is bounded by 4K_* there. Complete representation on the fixed
outer surfaces is a bounded linear map to X on O+ and Q_sigma's
enlargement. Consequently O_f(rho)=U_(D_(f,rho))-U_f is analytic
into X on one common ball. Cauchy on its concentric half ball gives
common first/second derivative bounds and the complete cubic remainder
C_T||rho||_C1³. This pays a genuine family of Taylor domains using
the actual full weak inverse, without assuming a quadratic model.

The finite estimates from (76),(93) give for every fixed m

  ||h_N||_C^m<=C_m sqrt(lambda)N^m,
  ||g_N||_C^m<=C_m lambda N^(m+3).                          (110)

For g, a product with j derivatives on h and m-j on Lambda(qh)
uses H^(m-j+3)->H^(m-j+2)->C^(m-j), so its power is N^(m+3).
These are used for Taylor control only; the entire norms are (109).
Put tau_t=sqrt(lambda)t and rho=t h_N+t²g_N/2. Subtract exactly
tW_N+t²Z_N/2 from O_f(rho). The remaining mixed Hessian term,
pure-g Hessian term, and full cubic remainder obey

  ||Rem||_X<=C[|tau_t|³N^5+|tau_t|^4N^8
                                +(|tau_t|N+|tau_t|²N^4)^3]. (111)

Choose c_T<=1 so |tau_t|N³<=c_T lies inside the common Taylor ball.
Then (111)<=C_R lambda^(3/2)|t|³N^5. No mixed term is omitted.
At t=sqrt(epsilon N), divide by epsilon and use (102),(103).
This proves (S13), with C_2=C_Z/2, C_3=C_R, provided

  sqrt(lambda epsilon)N^(7/2)<=c_T.                        (112)

## P.12. Fixed positive width, explicit threshold and lawful geometry

Fix alpha in (0,1/2), put a=s/s_+<1, delta_a=1/2-alpha,
A=max(1,2/c), L=log(1/epsilon), N=ceil((AL)^s). For L>=1,
(AL)^s<=N<=2(AL)^s. From (109), after increasing C_G,

  |rho composed X_f|_(v,rho_+)
       <=C_G lambda L^s exp(-L/2+B_0 L^a),
  B_0=2^(1+1/v)b A^a.                                    (113)

Since log L<=sqrt L for L>=1, choose

  L_G=max(1,(2B_0/delta_a)^(1/(1-a)),(2s/delta_a)^2).       (114)

Then (113)<=C_G lambda epsilon^alpha. In particular the explicit
order-gap exponent is 1/(1-a)=s_+/(s_+-s). There is no bound
independent of that gap or as s approaches one.

Let D_1=sqrt(2)C_1 A^(s/2),
D_3=2^(13/2)C_3 A^(13s/2), D_T=2^(7/2)A^(7s/2).
For L>=(26s)^2 the three terms of (S13) are bounded respectively by

  D_1 sqrt(lambda)e^-L,
  C_2 lambda/(AL)^s,
  D_3 lambda^(3/2)e^(-L/4).                               (115)

The same lower bound makes (112) follow from
D_T sqrt(lambda)e^(-L/4)<=c_T. Let T_6 be a common norm from
the scalar norm (108) to the C6 ambient extension. It is bounded
by the common extension/chart constant times
sum_(j=0)^6 (j+1)(j!)^v rho_+^-j.

Choose delta_geom>0 so that, in addition to the common Taylor
conditions, an ambient C6 perturbation of that size preserves half
the positive observer/representation gaps, a quarter of the common
collar thickness, and derivative norm less than 1/2. Use native
9c6765dbbdd8695f Part II on a fixed ambient C6 neighborhood of D_*.
Shrink the independent f-ball to occupy its inner half. The two
pulled maps Phi_f and (I+V_(f,rho))Phi_f then stay in this same ball.
The actual scalar-conormal C1 Lipschitz bound on it is common,
because its continuously differentiable map has locally bounded
derivative. Composition with the common q chart costs a fixed factor.
Thus on a fixed small |w|<=r_zero<a disk, where the new height
vanishes, the new actual conormal differs from w by at most
C_shape||V_(f,rho)||_C6 in C1. Include

  delta_geom<=min(r_zero/(4C_shape),1/(4C_shape))           (116)

and the radius of that C6 neighborhood. The boundary degree remains
one; the derivative remains invertible; a nearby transverse actual
zero exists. It is not prescribed to stay at the old point.

With log_+(x)=max(0,log x), take

  L_* = max {
    1, N_0^(1/s)/A, (26s)^2, L_G,
    log_+(3D_1 sqrt(lambda)/eta),
    A^-1(3C_2 lambda/eta)^(1/s),
    4log_+(3D_3 lambda^(3/2)/eta),
    4log_+(D_T sqrt(lambda)/c_T),
    alpha^-1 log_+(T_6 C_G lambda/delta_geom)
  },  epsilon_*=exp(-L_*).                                (117)

Further finite reference-chart smallness requirements in P.13 are
included in delta_geom: if P.13 requires |u|_(v,rho_+)<=u_0,
impose delta_geom<=T_6 u_0. The last condition in (117) then
supplies this Gevrey-norm smallness as well as the ambient C6 bound.
All these constants precede epsilon and
are common to f,rhat and both signs. Equations (115)–(117) prove
(S11),(S12) for EVERY sufficiently small prescribed epsilon.

The ambient map and its straight isotopy are globally one-to-one
by solving x=y-V(x) as a contraction. They carry the ENTIRE material,
boundary and own exterior to their entire images; all connectedness,
one-sidedness and topology conditions persist. They are the identity
near the observer and outside the supported collar, so the connected
shell and all prescribed observation sets persist. The actual plane
load remains exactly p. These facts are not conclusions from a formal
boundary jet: they hold for the exact finite graph and exact solution.

## P.13. Actual reference physical charts and regraphing

Multiplying the scalar pullback in (S12) by the common order-v pair
of nu_f composed X_f gives the full vector displacement at a fixed
minimum width rho_vec>0, with a fixed factor. The named reference
physical chart is X_0, its f-parametrization is X_f, and the actual
perturbed embedding is

  Y(z)=X_f(z)+u(z)nu_f(X_f(z)), u=rho composed X_f.          (118)

For a normal graph over Gamma_* let Pi and h_* be the reference
tubular projection and signed normal height on the analytic source
collar. In coordinates F_f(z)=Pi_coord(Y(z)). At u=0 this is exactly
z, and h_*(X_f(z))=f(X_0(z)). The analytic maps Pi_coord,h_* have
fixed complex neighborhoods in this local analytic collar, positive
tubular Jacobian and finite analytic bounds. Outside the support
the map is the identity; no remote analytic chart is needed.

Apply the real pair composition formula to their derivatives and
write the EXACT integral difference

  F_f(z)-z=u(z) integral_0^1
     D Pi_coord(X_f(z)+t u(z)nu_f(z))nu_f(z)dt.             (119)

The analogous formula holds for h_*(Y)-f. The arguments have a
common order-v bound once |u|_(v,rho_+) is below a fixed number.
Consequently the multiplier in (119) has a common pair and a
fixed-width norm; (119) has amplitude at most C|u|_(v,rho_+).
Its derivative is C1-small after a further fixed width loss, with
constants from (13). Take delta_geom small enough that this derivative
norm is <=1/4 and its displacement is below the protected chart gap.
The inverse T_f=F_f^-1 exists on the required chart by contraction,
is identity off the supported region, and has a COMMON positive
order-v width by the scalar majorant proof (67)–(70). All component
factors are included. This proof applies to these real Gevrey maps;
it does not continue them holomorphically.

Moreover T_f-id=-(F_f-id) composed T_f. The composition rule, whose
output growth is independent of the outer amplitude, bounds this
difference by C|u|_(v,rho_+) at another fixed positive width. The
new reference height is f_new=h_*(Y) composed T_f, and exactly

  f_new-f = [h_*(Y)-f] composed T_f + f composed T_f-f.       (120)

For the second term use
f(T_f(z))-f(z)=(T_f(z)-z)·integral_0^1
                 Df(z+t(T_f(z)-z))dt.
The independent base f has a common order-v bound since it is in
the stronger order-s ball. Products and the same composition rule
therefore give, at a common rho_ref>0,

  |(f_new-f) composed X_0|_(v,rho_ref)
                          <=C_ref |u|_(v,rho_+)
                          <=C_ref C_G lambda epsilon^alpha. (121)

In (120) f denotes its X_0-coordinate function. Finite atlas overlaps
use the analytic reference transitions on the support. All functions
are unchanged off the supported region, and their flat jets supply
the zero extensions. This proves the additional chart statement in S.

The output widths (108),rho_vec,rho_ref are positive and independent
of epsilon,f and the profile. The output is of order s_+; no assertion
places it back in (S3). The candidate does not pay actual target
membership or cost, seed smallness at this same fixed design, or a
convergent sequence of changing orders and widths. It proves only
the stated uniform one-step claim at AUTHOR_UNVERIFIED status.
For a real exponent alpha<=0, the requested estimate with that
alpha follows from any positive alpha'<1/2, since epsilon<=1 and
epsilon^alpha'<=epsilon^alpha. Thus every fixed alpha<1/2 is covered.
