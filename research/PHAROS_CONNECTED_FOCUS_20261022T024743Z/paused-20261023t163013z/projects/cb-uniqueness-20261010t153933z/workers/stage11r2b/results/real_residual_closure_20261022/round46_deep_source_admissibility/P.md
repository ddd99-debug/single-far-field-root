# Complete conditional proof — R46

AUTHOR_UNVERIFIED. All new steps below are internal to this one result.
The hypothesis HW in S is not asserted to have been proved. In particular
neither closuredeep's author packet nor sub65's applicability advice is a
predecessor.

Native scopes used: be009316fe50f7a8 supplies the original torus,
degree-one cavity, original-source Poisson convention and the fixed
three-column passive construction; edce6d1507222d53 part 1 supplies
complete outgoing uniqueness, Green and FF4 normalizations;
9c6765dbbdd8695f supplies the complete fixed exterior inverse and
physical pullback calculus at its actual scope. The compact radial
family, shell spectral selection and deep actual-source conclusions
are proved below. Accepted 428d11a65fe08077 is a downstream consumer,
not an assertion that its input family already exists. 0344a2af43a272ae
is used only to identify which physical source-chart condition is NOT
being supplied.

## P1. The exact conditional field, geometry and orientation

The meridional disk defining C_b stays away from the axis since
b<R0. Its rotation gives an embedded analytic solid torus with
connected material and connected complete boundary. The exterior is
connected: in the meridional half-plane the complement of the closed
disk connects to the axis and infinity, and rotating these paths
connects the corresponding three-dimensional points. The coordinates
(r,theta,phi) on a toroidal annulus have metric
 dr²+r² dtheta²+(R0+r cos theta)² dphi²
and volume factor r(R0+r cos theta). All factors are positive on
the shells used here. This proves the asserted physical area formula.

Increasing b at fixed angles moves in the material-outward normal
nu_b. The outward normal of the shell Omega_b at its INNER boundary
is -nu_b, whereas at its OUTER boundary it is nu_B. These are the
normals used in the flux computation in P6.

The distance r(x) to the core circle is a 1-Lipschitz function. Thus
the distance between the level surfaces r=b and r=a is at least
a-b, and following a meridional normal segment attains this value.
The normal coordinates to Gamma_b are Y_(b+t), and are injective
for 0<b+t<R0; a common normal radius, for example
(1/2)min_{b in closure I0} min(b,R0-b), is positive. The full angular
charts, their metric inverses, and each fixed derivative are bounded
uniformly on closure I0. Also |x|<=R0+b<40/k on closure C_b.

For the cavity in S, j1(z)=(sin z-z cos z)/z². The numerator is
positive on (0,pi], because its derivative is z sin z>0 on (0,pi).
It changes sign between pi and 3pi/2. Therefore its first positive
root z1 is below 3pi/2<33/7. The last strict inequality is the
elementary pi<22/7; it also follows by integrating the positive
function x^4(1-x)^4/(1+x²) on (0,1), whose integral is 22/7-pi.
If |x-x0|<=z1/k then r(x)<=|x-x0|<=z1/k. The Lipschitz estimate
therefore puts the closed cavity inside C_b with clearance at least
b-z1/k>949/(200k)-33/(7k)=43/(1400k).
This proves S14 only on the displayed band. We do not enlarge a
previously specified control support or claim its collar already
has this small width.

Under HW, W is real analytic in its open domain. One direct
constant-coefficient argument is that e^(kt)W(x) is harmonic in
four real variables (x,t). Local harmonic power series imply real
analyticity of W. Its domain G_Cc_deep is connected. Hence two
choices of W agreeing on the nonempty open set G_B coincide
everywhere. Since HW agrees with the actual exterior field up to
Gamma_B and is smooth across that surface, W=0 on Gamma_B.

For any rotation Q about the d-axis, W(Qx) and W(x) solve the same
equation on this same invariant connected domain. On G_B they agree:
the geometry B and the actual coefficient-one plane are invariant
and the outgoing Dirichlet problem is unique. Analytic continuation
therefore proves W(Qx)=W(x) on the entire conditional domain. This
gives the axisymmetry of g_b. It uses neither a new illumination nor
an unproved reflection identity across x3=0.

W-V_b is outgoing on G_Cb: outside B it is s_B-s_Cb. Its trace is
g_b, so complete exterior uniqueness gives W-V_b=P_b g_b. This
holds on the whole connected G_Cb, including its full toroidal
hole, not only on an exterior observation component.

## P2. All eigenvalues: strict monotonicity and finite resonances

The following argument is for the full three-dimensional Dirichlet
Laplacian. It is not an axisymmetric spectral calculation.

For a bounded smooth domain Omega, the form integral |grad u|² on
H0¹(Omega) has a discrete positive spectrum, with multiplicities,
and its min-max characterization. One can obtain the needed version
by solving the coercive form integral (|grad u|²+|u|²), composing its
inverse with the compact embedding H0¹->L², and applying the spectral
theorem for this positive compact self-adjoint operator. This gives
an orthonormal eigenbasis and, for every u in H0¹,
 integral |grad u|²=sum_j lambda_j |(u,e_j)|².              (P2.1)
The eigenvalues tend to infinity. These facts are also the form
framework used in the accepted be009 cavity proof. No thin-domain
approximation to this operator occurs here.

Take 0<b1<b2<a, Omega_small=Omega_b2 and Omega_large=Omega_b1.
Zero extension embeds H0¹(Omega_small) isometrically for both the
energy and L² forms into H0¹(Omega_large). Min-max gives
lambda_j(b1)<=lambda_j(b2).

Suppose equality holds for one j, with common value lambda. In
Omega_small let E be the span of its first j orthonormal
eigenfunctions, extended by zero. It has dimension j, and every
v in E has Rayleigh quotient at most lambda in Omega_large.
Let p be the number of eigenvalues of Omega_large STRICTLY below
lambda, counting their entire multiplicities. Since its j-th
eigenvalue is lambda, p<j. There is a nonzero v in E orthogonal
to that p-dimensional lower spectral space. By P2.1 its quotient
is at least lambda. Equality follows, and P2.1 further says v
belongs to the COMPLETE lambda eigenspace on Omega_large.
Thus v is an interior real analytic eigenfunction there.
It vanishes on the nonempty open toroidal region
{b1<r<b2}, because it was extended by zero. Unique continuation
on connected Omega_large forces v=0, a contradiction.
Consequently
 lambda_j(b1)<lambda_j(b2) for EVERY j.                    (P2.2)

This proves strictness even at multiple eigenvalues. It does not
differentiate an eigenvalue, choose a simple branch, or discard
azimuthal modes. Analytic eigenfunctions in this argument can be
obtained by the same harmonic-lift argument with sqrt(lambda).

For continuity fix b_ref in (0,a). On the reference annulus map
(r,theta,phi) to
 (b+(a-b)(r-b_ref)/(a-b_ref),theta,phi).
It maps both walls to the correct walls and is smooth with positive
Jacobian for b near b_ref. The energy and mass forms on the fixed
reference H0¹ have smooth uniformly elliptic coefficients. For
|b-b_ref| small, each form lies between (1-C|b-b_ref|) and
(1+C|b-b_ref|) times its reference form, with one finite C determined
by this compact annular geometry. Applying min-max to the quotient
gives continuity, and local Lipschitz bounds for each fixed ordered
lambda_j. No simplicity is required.

Now let [l,u] be any compact interval in (0,a). Since lambda_j(l)
tends to infinity, only finitely many indices satisfy
lambda_j(l)<=k². If k²=lambda_j(b) somewhere on [l,u], that index
is among this finite list, by monotonicity. Each index crosses k²
at most once by P2.2. The exceptional radii in [l,u] are finite.

Apply this to closure I0. Choose b0 in I0 outside its finite
exceptional set; a rational multiple of 1/k may be selected if
desired. Its actual spectral distance from k² is positive.
Continuity of the finite relevant eigenvalues gives an open
interval about b0 free of resonance. The higher eigenvalues
remain uniformly above k² by their monotonicity and one fixed
lower endpoint. On a smaller compact interval this proves the
positive distance delta_sp in S2. All later shrinkings preserve it.

Literature check and scope. A narrow primary search found Katsiaryna
Krupchyk, "Inverse transmission problems for magnetic Schroedinger
operators," arXiv:1112.3983v1 (2011), Proposition 4.2, pp.15-17.
It proves strict monotonicity for a semibounded self-adjoint
transmission operator when D compactly contained in Omega contained
in Omega_tilde, Omega_tilde\closure Omega is nonempty, and both
Omega\closure D and Omega_tilde\closure D are connected, with
the Section 4 real-coefficient, positive a,b, ab=1 hypotheses.
Its mechanism is min-max, zero extensions and unique continuation.
The paper's D is an interior TRANSMISSION region, not the removed
Dirichlet torus in this proof. We do not substitute the two meanings
or invoke its statement as a black box. P2.1-P2.2 give the whole
Dirichlet-shell argument directly, including all multiplicities.
The exact source/version and proof reading are in the source ledger.

## P3. Original-plane phase independence and the opposite entry

Fix a nonresonant b in the interval from P2. If Re g_b and Im g_b
were real-linearly dependent, some real chi would make
w=Im(exp(-i chi)W) have zero trace on Gamma_b. This includes
g_b identically zero or one component identically zero. The same
w has zero trace on Gamma_B, is a real Helmholtz solution smooth
on the closed shell, and lies in H0¹(Omega_b). Nonresonance says
w=0 on Omega_b. The real analytic identity principle on the
connected G_Cc_deep then makes w zero on G_B.

For large t>0 the point td lies in G_B, and the actual original
field has
 w(td)=sin(kt-chi)+O(t^-1).                                (P3.1)
Taking t_n=(chi+pi/2+2pi n)/k tending to infinity contradicts
w(td)=0. Thus the two actual phases are independent. This is the
place where the actual unit plane and the complete outgoing
condition enter. Replacing W by an arbitrary analytic Helmholtz
field would invalidate P3.1 and this conclusion.

A real relation alpha Re g_b+beta Im g_b+gamma cos phi=0, for all
theta,phi, first gives gamma=0 by its phi dependence, then
alpha=beta=0. The three profiles are real-linearly independent.

At b0 put j(theta)=Im(conjugate(g_b0) partial_theta g_b0).
If j vanished identically, choose any interval on which g_b0
is nonzero. There the derivative of its local argument is
j/|g_b0|²=0, so that interval has a constant complex phase.
For one fixed chi, the real analytic function
Im(exp(-i chi)g_b0(theta)) then vanishes on an open interval.
It vanishes on the full circle by real analyticity, contradicting
the independence just proved. Hence {theta:j(theta)!=0} is
nonempty and open.

The analytic function g_b0 is not identically zero. Its zero set
on the circle is finite: at an accumulation point both real and
imaginary Taylor series would vanish to every order, and analytic
continuation would make g_b0 identically zero. Thus the translate
{theta:g_b0(theta+pi)=0} has empty interior. Select theta0 with
 j0=|j(theta0)|>0,
 a0=|g_b0(theta0)|>0,
 a1=|g_b0(theta0+pi)|>0.                                  (P3.2)
No conjugation relation between these values is used.

For clarity the uniform selection can be quantified in actual data.
Choose a preliminary compact rectangle in (b,theta) inside the
nonresonant interval and around theta0. HW makes
L_j=sup(|partial_b j_b|+|partial_theta j_b|) and
L_g=sup(|partial_b g_b|+|partial_theta g_b|)
finite there and on the pi-translated rectangle.
Choose positive eta and theta-width sigma with
 (eta+sigma)(1+L_j)<=j0/2,
 (eta+sigma)(1+L_g)<=min(a0,a1)/2.                         (P3.3)
Then S4 holds with j_*=j0/2, a_*=a0/2, a_opp=a1/2.
If M_g bounds |g_b| on the rectangle, take
omega_*=j0/(2 M_g²)>0. The current's sign is constant by
continuity and its nonzero lower bound. Taking the intervals a
little smaller leaves an open neighborhood on which the same
strictly positive margins hold.

The opposite weighted entry obeys
 |J_b(theta0+pi)g_b(theta0+pi)|
 >=min_I b(R0-b) a1/2>0.                                 (P3.4)
This pays exactly the opposite source coefficient, with physical
area, not merely the value of the added third profile.

## P4. A compact actual exterior inverse, with all derivatives

We supply the sealed-housing estimates rather than assume them from
the deep continuation. Let T=45/k. All C_b here lie strictly inside
the sphere S_T. Fix b_ref=b0. On a toroidal collar choose a smooth
cutoff chi(r), equal to one near all radii in a preliminary interval,
zero near the core circle and outside a larger toroidal neighborhood.
The map
 (r,theta,phi)->(r+(b-b_ref)chi(r),theta,phi)               (P4.1)
and the identity elsewhere is a smooth ambient diffeomorphism for
|b-b_ref| ||chi'||_infinity<1/2. The support is away from the
rotation axis and S_T. It maps C_bref onto C_b and is identity
near K0 if the cutoff collar is chosen within the positive
clearance of P1. Every fixed derivative of the map and inverse
is bounded on a fixed compact parameter interval. This is an
auxiliary pullback for estimates, not a transported tube design.

On Omega_ext=B_T\closure C_bref use the Hilbert space
V={u in H¹(Omega_ext):Tr_Gamma_bref u=0}. The full sphere outgoing
DtN is T_T. Its spherical multipliers for every l=0,1,... are
 k (h_l^(1))'(kT)/h_l^(1)(kT).
Their imaginary parts are strictly positive, and their real
leading part is -(l+1)/T with an O((l+1)^-1) remainder.
These are the complete fixed-inverse formulas in fact_id
9c6765dbbdd8695f P I.0 and be009 P4; none is a truncation.

The physical weak form is
 a_b(u,v)=int_(B_T\C_b)(grad u·grad conjugate(v)-k²u conjugate(v))
             -<T_T Tr u,conjugate(Tr v)>.                 (P4.2)
At b_ref, replacing T_T by the negative Laplace multiplier and
deleting the mass term gives a coercive form. Its gradient and
outer trace terms control H¹: a contrary normalized sequence
would converge in L² to a constant of zero outer trace on the
connected exterior, hence to zero. The mass and sphere-operator
differences are compact. The original form is Fredholm of index
zero. The imaginary part of a homogeneous null solution's energy
kills its full outgoing far field; Rellich and continuation in
the connected exterior give zero. This proves invertibility,
with a finite norm M0 of the inverse V*->V.

Pulling P4.2 back by P4.1 leaves T_T unchanged. The volume
coefficients are det(DPhi_b)DPhi_b^-1 DPhi_b^-t and det(DPhi_b).
They are smooth in b with all fixed spatial derivatives. Thus
the operator A_b:V->V* satisfies
 ||A_b-A_bref||<=L_A |b-b_ref|.                            (P4.3)
Choose eta smaller if necessary so that M0 L_A eta<=1/2.
The Neumann series gives
 ||A_b^-1||<=2M0=:R0_inv                                (P4.4)
on the same closed interval. This full inverse requires no
Dirichlet nonresonance INSIDE C_b: it is the outgoing exterior
inverse, distinct from the shell inverse in P2.

Let A_j=sup_I ||partial_b^j A_b||. Define R_0=2M0 and recursively
 R_l=R_0 sum_(j=1)^l binom(l,j) A_j R_(l-j).               (P4.5)
Differentiating A_b A_b^-1=Id proves
sup ||partial_b^l A_b^-1||<=R_l. This is a finite recurrence
for each l, on the same interval for every l. Higher derivatives
do not require a further shrinking of the parameter interval.

Boundary lifts solve nonzero trace problems. In a fixed flattened
chart, tangential difference quotients of the weak equation give
the next tangential Sobolev estimate; the uniformly positive
second-normal coefficient solves for the two additional normal
derivatives. Iteration yields finite collar estimates of every
fixed order. The constants use the fixed chart radius, the inverse
bound P4.4, uniform ellipticity, and the finitely many coefficient
derivatives needed at that order. Apply the same procedure to the
parameter-differentiated equation, whose forcing includes the
full derivatives of A_b, lifts and physical load. Together with
P4.5 this proves the stated uniform bounds for the pulled-back
Lambda_b:H^(s+1)->H^s and all fixed b derivatives. The physical
normal factor is obtained from DPhi_b^-t nu/|DPhi_b^-t nu| and
the gradient pullback; its derivatives are bounded as well.

In particular
 V_b=p-P_b(p|Gamma_b), q_b^C=partial_nu_b p-Lambda_b(p|Gamma_b)
                                                        (P4.6)
have uniform fixed-order bounds with the original plane unchanged.
All derivatives of p in the pullback are charged; p is not
reselected as b varies.

HW separately supplies finite bounds for W on any compact toroidal
neighborhood of the selected walls lying in G_Cc_deep. Choose its
inner radius strictly between c_deep and 949/(200k). Chain rules
with Y_b and nu_b then bound every fixed derivative of g_b and
q_b^W. The constants depend on the actual W supremum and derivatives
on this compact set. No estimate across the unproved continuation
frontier is used.

## P5. Full Poisson, far-field and separated conormal kernels

Use the source convention of be009 and edce, with
Phi_k(z)=exp(ik|z|)/(4pi|z|), (Delta+k²)Phi_k=-delta_0.
For an observation point x separated from Gamma_b,
 P_b,y(x)=partial_nu_y Phi_k(x-y)
                -Lambda_b[Phi_k(x-·)|Gamma_b](y).          (P5.1)
It follows by subtracting the outgoing Dirichlet solution from
the fundamental solution and taking its source normal derivative,
with the material-to-fluid normal. Green's identity then represents
P_b f as the integral of P_b,y f(y) against PHYSICAL dS_y.

For x in the closure of the larger annulus 46/k<=|x|<=54/k
and y in any wall of closure I0,
 |x-y|>9/k.                                              (P5.2)
Consequently the free kernel, all needed x derivatives and
pulled-back source/b derivatives in P5.1 are bounded. Applying
the uniform Lambda bounds at a sufficiently high Sobolev order,
then Sobolev embedding on the compact two-dimensional wall,
bounds each fixed source derivative of P5.1. Taking x derivatives
through order two gives the full H² annulus norm. The same
estimates at one higher order establish continuity and justify
differentiating in these Banach norms.

Taking the full far field in P5.1 gives
 4pi P_b,y^infinity(omega)
 =partial_nu_y exp(-ik omega·y)
       -Lambda_b[exp(-ik omega·(·))|Gamma_b](y).            (P5.3)
All angular derivatives through order two, all fixed source
derivatives, and fixed b derivatives are bounded by the identical
argument. The plane in this formula is a Green-kernel test, not
an extra physical incident field. No directions or harmonic
components are omitted. P5.1-P5.3 prove S9.

For off-diagonal wall conormals, fix epsilon_sep>0. We use the
complete DtN kernel construction in fact_id 9c6765dbbdd8695f
P I.2-I.4, with its parameter constants paid as follows.
In each of our fixed pulled-back charts, the single layer S_b
has elliptic symbol 1/(2|xi|_g_b), and the double layer C_b has
order -1. Their weakly singular kernel expansions, including
physical area, have uniform differentiated remainder bounds:
the chart embeddings, normals and all required b derivatives
are bounded on the compact interval. The recursive reciprocal
symbol construction gives a left parametrix E_b of order one,
S_b need not be invertible, and E_b S_b=Id+R_b with R_b
smoothing. For any specified finite derivative order, taking
the recursion sufficiently far gives that order of smoothing
with uniform constants. The exact identity is
 Lambda_b=-E_b/2+E_b C_b-R_b Lambda_b.                    (P5.4a)
It is obtained from S_b Lambda_b=-Id/2+C_b and does not invert
a possibly resonant single layer. Transpose reciprocity lets
Lambda_b act in the second variable of the smooth kernel of
R_b. P4 bounds that action and every fixed b derivative, so
the last term has the required uniformly smooth kernel.

The symbol kernels of the first two terms are uniformly smooth
off the diagonal: on |x-y|>=epsilon_sep, integration by parts
in xi in their localized Fourier integrals can be repeated
more times than the symbol order plus dimension plus requested
derivative count. The resulting integrals are absolutely
bounded by the already paid symbol seminorms and inverse
powers of epsilon_sep. The remaining chart-cutoff kernels
are smooth. A finite cover now supplies all fixed mixed
x,y,b derivative bounds for K_b. Normal factors and coordinate
changes are included. This uses the full outgoing correction
in P5.4a; no diagonal finite bound is claimed.

For the continuous columns one may differentiate
 H_b^0=int_T² calP_b,Y_b(z) f_b(z)^t J_b(z) dz.             (P5.4)
P4-P5 bound every fixed derivative of all factors, and the
parameter torus has finite measure. This proves smoothness of
H_b^0 in Y_plus, of its full far field in H²(S²), and of its
load and Gram. In particular, with
 M_F=sup_I ||F_b^0||_(C³->L²), M_F1=sup_I ||partial_b F_b^0||,
one has ||partial_b G_b^0||<=2 M_F M_F1. These are actual
finite constants, determined by W and the full exterior inverse.

## P6. Positive real Gram and exact original passivity

For smooth real profiles f_i and f_j, full exterior bilinear
reciprocity gives
 int f_i Lambda_b f_j dS=int f_j Lambda_b f_i dS.
The conjugated outgoing Green identity, in the ordinary
far-field convention, gives
 int (f_i Lambda_b f_j-f_j conjugate(Lambda_b f_i))dS
             =2ik int_S² conjugate(F_i)F_j dOmega.        (P6.1)
If z_ij=int f_i Lambda_b f_j, the left side is
z_ij-conjugate(z_ij)=2i Im z_ij. Thus every Gram entry is real,
and Hermitian symmetry makes the Gram real symmetric. This
argument retains every angular cross term.

If a complex vector z has z^*G_b^0 z=0, the outgoing field
P_b(sum_j z_j f_b,j) has zero full far field. Rellich uniqueness
makes the field zero, hence its entire Dirichlet trace zero.
The real and imaginary parts of the trace relation, and real
independence in P3, give z=0. This proves positive definiteness
without an abstract rank assumption.

For completeness, rotational averaging of P_b(cos phi) is zero,
because the operator is rotation covariant and the averaged
trace is zero. The first two fields and their far fields are
rotation invariant. Invariance of the sphere measure therefore
gives G_13^0=G_23^0=0. At the rotation-fixed direction -d,
the same averaging gives F_3^0(-d)=0. It does not force G_12^0
to vanish. Thus the smallest eigenvalue at b0 is at least
gamma0 in S6: for the positive two by two block the smaller
eigenvalue is its determinant divided by its larger eigenvalue,
and the latter is at most its trace.

Using P5.4, reduce eta so that
 eta (1+2 M_F M_F1)<=gamma0/2                            (P6.2)
with M_F,M_F1 taken on the preliminary interval. Then
G_b^0>=gamma0 Id/2. This explicit actual-data inequality gives
the requested uniform outgoing margin. No numerical value or
lower bound uniform over arbitrary analytic W is implicit.

The mixed plane/outgoing Green identity in the conventions of
be009 P2 and edce part1 is
 4pi(P_b f)^infinity(-d)=int_Gamma_b f q_b^C dS.           (P6.3)
It is complex bilinear in f. To check the nature of the load,
write V_b=p-P_b(p|Gamma_b). The pure outgoing Wronskian between
P_b f and P_b(p|Gamma_b) has zero boundary contribution at
infinity. The plane/outgoing Wronskian between P_b f and the
fixed p evaluates to 4pi(P_b f)^infinity(-d), with no conjugate
on f. Its boundary evaluation is the right side of P6.3.
This is exactly the original-plane load, not a new port datum.

Now use the actual shell field W. Multiplying its equation by
conjugate(W), integrating over Omega_b, and taking imaginary
parts gives
 0=Im[int_Gamma_B conjugate(W)partial_nu_B W dS
             -int_Gamma_b conjugate(g_b)partial_nu_b W dS].
The first integral is zero since W=0 on Gamma_B. Therefore
 Im int_Gamma_b conjugate(g_b)partial_nu_b W dS=0.         (P6.4)
All shell modes and both complete walls are retained. By S3,
partial_nu_b W=q_b^C+Lambda_b g_b. The outgoing flux is
 Im int conjugate(g_b)Lambda_b g_b
             =k ||(P_b g_b)^infinity||L²².               (P6.5)
Since g_b=f_b,1+i f_b,2, P6.3-P6.5 give S7 exactly.
Shell nonresonance was used to prove independence, not to
discard a flux term.

Here and below a concrete symmetric interpolation keeps all three
equations. Write boldb=u+i v, let G be the full real symmetric
Gram, and suppose c=rho c0, rho>0, satisfies the optical equality.
Set
 A_11=u_1/rho-kG_12,
 A_12=A_21=v_1/rho+kG_11=u_2/rho-kG_22,
 A_22=v_2/rho+kG_12,
 A_13=A_31=u_3/rho-kG_23,
 A_23=A_32=v_3/rho+kG_13, A_33=0.                         (P6.6)
The equality between the two formulas for A_12 is equivalent to
 Im(c0^*boldb)+k rho (G_11+G_22)=0,
which is the optical equality divided by rho. Direct multiplication
then gives all three equations S12. Apply this first with rho=1,
G=G_b^0,boldb=boldb_b^0 to obtain A_b^0 and S8. Its dependence
on b is smooth.

For any real symmetric A and G>=gamma Id, any complex z obeys
 |z^*(A-ikG)z|>=|Im(z^*(A-ikG)z)|
              =k z^*G z>=k gamma |z|².
Cauchy-Schwarz gives |(A-ikG)z|>=k gamma |z|. Finite dimension
then gives the full inverse bound. This includes the third
coefficient and does not assume a diagonal Gram.

## P7. Finite real sources with uniform explicit margins

This step establishes source data, not a finite cancellation,
new halving, route family, or physical body.

Partition the fixed parameter torus into finitely many small
rectangular cells Q_p, with distinct sample points z_p and
diameter tending to zero with the mesh. Define y_p(b)=Y_b(z_p)
and use the ACTUAL physical-area rows
 a_p^raw(b)=int_Qp f_b(z) J_b(z) dz.                       (P7.1)
All rows are real and smooth. If the mesh has phi-centered
intervals with centers avoiding cos phi=0, their third entry
is nonzero: J_b depends only on theta, so the third integral
is a positive theta integral times 2 sin(s_phi/2)cos(phi_p).
One common grid shift avoids the finite list of prohibited
centers. Thus these rows have positive lower norms on compact I.

Let tau be a common physical diameter bound for the cells, let
K_0,K_1 be the kernel and first physical-source derivative
bounds of P5, and set
 M_f=sup_I int_Gamma_b |f_b|_Euclidean dS<infinity.
For a cell, subtract P at its sample point from P at the
integration point. The triangle inequality and the mean value
bound in the surface chart give
 sup_I ||sum_p P_b,y_p (a_p^raw)^t-H_b^0||
                <=K_1 tau M_f.                          (P7.2)
Changing rows by constant real vectors e_p costs at most
K_0 sum_p |e_p|. Choose the mesh and these perturbations with
K_1 tau M_f+K_0 sum|e_p|<=epsilon.

At b0 choose e_p arbitrarily small, successively, to make every
row direction distinct from the previous finite directions and
different from the two poles. The forbidden set at each choice
is a finite union of rays and lines, so it cannot contain an
open ball in R³. Take each perturbation also less than half
the original uniform row-norm lower bound. Rows stay nonzero
on I. At b0 the finite directional and polar separations are
positive; continuity preserves them on one compact subinterval
I_epsilon about b0 of positive length. Endpoints, already
distinct in their fixed parameter torus, have a uniform positive
physical separation on I. This proves S10 and the stated I2
row/end-point portion with its exact interval quantifier.

Let epsilon denote the operator error in Y_plus. Since the
sphere norm is the complete H² FF4 norm, its ordinary far-field
L² error is at most epsilon/(4pi). Let C_ev be the norm of
point evaluation at -d from H²(S²) to C. Operator norms and
Euclidean row duality give
 delta_b=C_ev epsilon,
 delta_G=(2M_F+epsilon/(4pi))epsilon/(4pi),
 ||boldb-boldb^0||<=delta_b, ||G-G^0||<=delta_G.            (P7.3)
All full products of far fields occur in the second inequality.
No independent adjustment of boldb or deletion of Gram entries
is permitted.

For atomic real traces the Gram is still real symmetric. To
verify this without an invalid global H¹ claim at a point
source, replace every boundary Dirac mass by a real smooth
approximate identity on the same wall, with physical-area
normalization. P6.1 applies to these smooth traces. The far-field
kernel in P5.3 is smooth in the source variable, so the complete
far fields converge in H²(S²), and the full Gram converges.
The real symmetric property passes to the limit. Similarly
P6.3 passes to
 boldb_j=sum_p a_pj q_b^C(y_p).                           (P7.4)

Put E0(b)=c0^*G_b^0 c0 and E_min=min_I E0(b)>0; E_min>=2gamma_*.
Choose epsilon so that
 delta_G<=min(gamma_*/2,E_min/4),
 sqrt(2)delta_b+2k delta_G<=k E_min/8.                    (P7.5)
Then G>=gamma_* Id/2, E>=E_min/2. Define rho by S11. Subtracting
the exact continuous optical identity gives
 |rho-1|
 <=[sqrt(2)delta_b+2k delta_G]/[k(E_min-2delta_G)]
 <=1/4.                                                 (P7.6)
This proves the positive phase-coefficient margin and the
complete scalar passive equality, with no free loading.

The derivative at this nonzero root of the scalar polynomial
t Im(c0^*boldb)+kt²E is k rho E>=3k E_min/8. The real and
imaginary coefficient columns [Re c,Im c]=rho[e1,e2] have
smallest singular value at least 3/4. Use P6.6 to specify A
and every one of its six independent entries. Its full third
row uses the actual, potentially nonzero boldb_3,G_13,G_23.
The inverse estimate of P6 gives 2/(k gamma_*).
Every fixed b derivative of rho and A is finite because all
numerators are smooth and these denominators have positive
lower bounds on I.

Finally,
 Hc-P_b g_b=rho(H-H_b^0)c0+(rho-1)H_b^0 c0.
Since |c0|=sqrt(2), S13 follows. The identity W=V_b+P_b g_b
shows that this is the complete source bias, including the
actual background V_b and original plane. It is not a
physical error estimate at a chosen positive h.

## P8. Simultaneous choices, costs and exact handoff

First fix k,d,B and the conditional actual W. Choose b0 by P2
and theta0 by P3. On preliminary compact neighborhoods obtain
the actual W derivative bounds and sealed exterior inverse.
Then choose a single positive eta meeting:
- containment in I0 and in the nonresonant interval;
- the phase and opposite-value inequalities P3.3;
- diffeomorphism injectivity and M0 L_A eta<=1/2 in P4;
- the full Gram inequality P6.2.
Every right-hand margin is strictly positive and every constant
was defined before this final shrink. Slightly stronger
inequalities leave the asserted neighborhood of I. This
selection does not depend on any thin-channel h.

At every fixed derivative order the source and exterior costs
are controlled by finite actual W seminorms, the geometry,
the complete inverse norm M0, the recurrences P4.5, and the
trace/elliptic constants used in P4-P5. P5.4 includes derivatives
of physical area. If b is parametrized by an affine lambda in
[0,1], each ell-th parameter derivative is multiplied by the
ell-th power of the interval length. Thus all fixed path
seminorms and their finite integrated costs are paid. No
bound is uniform over arbitrary W, epsilon, or changing
finite designs, and no all-orders summability is asserted.

For a requested source tolerance choose the finite mesh and
real perturbations, then I_epsilon if necessary. The constants
and all actual row data are fixed before any h. The interval
restriction is explicit; we do not assert uniform independent
controller rectangles or a previously frozen same-start
family. The geometry still gives the same cavity clearance,
outer gap and master observation separation.

The resulting finite data provide the actual positive Gram,
load, full A, coefficients and sealed estimates required in
428 I4-I5, along with the housing/cavity/nesting part of
I1/I6 and rows/endpoints in I2. Its complete I2 routes must
still be supplied with disjointness, straight normal collars,
actual lengths, clearance, protected supports and all
derivative bounds. I3 requires the literal distance-tube
defining functions and original rounded junction construction.
A chosen old cavity-control collar and exact initial material
need their own equality/containment checks. None is inferred
from this source theorem.

Even once those data exist, 428 only transfers at a jointly
selected positive h after its actual error inequalities hold.
Its error E_plus(h)->0 does not pay a shrinking or h-amplified
recovery allowance, nor a net improvement relative to an
existing original residual. The deep source phases in S4
are not the actual conormal-zero chart assumptions in 0344
or 428; such source charts and their physical transfer must
be checked on the new finite data.

There is no source-rank obstruction on this selected conditional
deep band: the author argument supplies it from original-plane
physics. It neither supplies HW nor asserts rank through all
intervening resonances. The first remaining arrows are the
exact domain acceptance, complete route/control/same-start
family, actual physical source-recovery/net price, and
independent class/first-return handoff. The original exact
CB target remains open.
