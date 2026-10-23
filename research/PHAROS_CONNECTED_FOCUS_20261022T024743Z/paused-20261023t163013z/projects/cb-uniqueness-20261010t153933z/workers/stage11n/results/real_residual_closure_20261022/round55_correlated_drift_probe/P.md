# N55 proof of the achieved candidate discriminator

AUTHOR_UNVERIFIED. The accepted inputs are affc6ad13adab66d,
be009316fe50f7a8, and 9c6765dbbdd8695f at the scopes cited below.
All new steps are internal parts of this one candidate. Advice is
not a predecessor. No external theorem is imported.

## P1. Literal geometry and the independent geometric test

Put L=||DV||_infinity. If |t|L<1/2, the map Phi_t has global
lower and upper distance factors m_t=1-|t|L and M_t=1+|t|L.
Indeed integrate DV along the segment between two points. It is
onto: x=y-tV(x) is a contraction for each y. Its inverse is smooth
because I+tDV is invertible, and it is identity outside |x|<44/k.
This transports material, boundary and own-fluid connectedness,
embeddedness, one-sidedness and strict nesting. Initial gap delta
becomes at least m_t delta. Each initial channel contains its
specified positive tubular cross-sections; their images retain
width at least m_t times the old width. No circular reconstruction
is made. Junctions and rounding are moved as part of the body.

On all complete initial geometry, Phi_t is exactly the linear map
A_t=diag(1+t,1,1). An initial boundary parametrization X gives
X_t=A_t X, so every derivative through order j is bounded by
||A_t|| times the original chart norm, and the cumulative C^j
displacement cost is T||e1 e1^T X||_Cj. Ambient costs are
T||V||_Cj. The exact normal and area formulas are

 nu_t(Phi_t x)=A_t^-T nu(x)/|A_t^-T nu(x)|,
 dS_t=det(A_t)|A_t^-T nu| dS.                           (P1.1)

Thus all finite normal, area and inverse-chart costs are bounded
by derivatives of these printed rational formulas, with denominator
at least 1/||A_t||. They involve the entire initial boundary,
including its h-dependent derivatives. If the initial reach is
r_h, the transported reach is at least m_t^2 r_h/M_t. To check
this bound, use the initial normal-chord inequality
|nu_x.(y-x)|<=|y-x|^2/(2r_h) and (P1.1); the new inequality has
constant M_t/(2m_t^2 r_h). The normal-chord criterion follows
directly from the nearest-point condition: a point on a normal
segment of length less than the reciprocal constant cannot have
a second closest boundary point, by expanding its squared distance.
It applies to the full compact embedded boundary. In particular
the accepted initial r_h>=c_n h^2/k gives a positive full reach.

For a general smooth map Psi with lower distance factor m, upper
derivative bound M and ||D^2 Psi||<=K, the identical argument with
Taylor's remainder gives reach at least m^2 r_h/(M+K r_h).
This is the version used for the compensated geometry below.
Finite regraphs can be made by subdividing a compact path until
the displacement in C1 is below its positive normal-chart margin;
the inverse-function formula and (P1.1) give all finite regraph
derivatives. No globally valid single normal graph is assumed.

Here is a geometric test that does not use the fields. The volume
centroid of B is zero. Its normalized covariance is

 diag(c_perp,c_perp,c_parallel),
 c_perp=R0^2/2+3a^2/8, c_parallel=a^2/4.

For verification, write points as ((R0+u)cos phi,(R0+u)sin phi,v),
u^2+v^2<a^2, with volume element (R0+u)du dv dphi.
Disk odd moments vanish, and its normalized u^2 and v^2 moments
are a^2/4. Integrating phi gives the displayed values. Under A_t
the determinant cancels in normalized averages, giving

 diag((1+t)^2 c_perp,c_perp,c_parallel).                (P1.2)

For t>0 these three eigenvalues are distinct. Every rigid image
of a circular torus has two equal covariance eigenvalues, because
its rotational symmetry forces a scalar quadratic form on the
plane perpendicular to its axis. Hence the motion immediately
leaves that geometric class. This is only a geometric distinction:
it does not prove escape from all uniqueness or continuation
restrictions. No new toroidal guard is constructed.

## P2. Complete fixed-space derivative and bounded raw quantities

Fix one finite n, all its actual routes, protected profiles and
initial row data. Let Dhat_h/k be the untuned rounded reference
body. Work on

 V_h={v in H^1(B_45/k): v=0 a.e. on Dhat_h/k},
 W_h={v in V_h: ell_1(v)=ell_2(v)=ell_3(v)=0}.

For Psi_t,u=Phi_t composed with T_u set J=det D Psi and
C=J(D Psi)^-1(D Psi)^-T. Define the complex BILINEAR form

 B_t,u(v,w)=int(C grad v.grad w-k^2 J v w)
               -<Lambda_45/k Tr v,Tr w>.              (P2.1)

The whole spherical outgoing DtN is retained. All coefficients
are real for real t,u. The load
l_p(w)=<partial_r p-Lambda_45/k p,Tr w>
is fixed, since the map is identity near the truncation sphere.
Preservation of p in the affine core is not needed for this fact.

By accepted be009 P4, the whole restriction to W_h has inverse
bounded by C_W,n independent of small h on a fixed small u ball.
The t perturbation of (P2.1) is O(|t|) in the H1-to-dual form
norm, uniformly in h: DV and all fixed parameter derivatives of
Psi are bounded on the fixed ball. A Neumann series therefore
gives a fixed small (t,u) rectangle, depending on this finite
design but not on h, with a uniform complementary inverse.
No inverse for the complete resonant problem is being bounded
by C_W,n. Only the complement with all three moments removed is.

Let w_j have moments delta_ij and B_t,u(w_j,z)=0 for z in W_h.
Let v have zero moments and B_t,u(v,z)=l_p(z) on W_h. Their
H1 norms are bounded uniformly on the smaller rectangle: write
w_j=phi_j+z_j, solve for z_j, and use the bounded form and C_W,n.
Differentiating the fixed-space equations in a real parameter a
gives

 w_j,a in W_h, B(w_j,a,z)=-B_a(w_j,z),
 v_a in W_h, B(v_a,z)=-B_a(v,z).                       (P2.2)

Consequently their unnormalized first derivatives are bounded
by C_W,n ||B_a|| times their bounded H1 norms. Repeated derivatives
are finite by the recurrence

 B(D^alpha w,z)=-sum_(0<beta<=alpha) binom(alpha,beta)
                   (D^beta B)(D^(alpha-beta)w,z),      (P2.3)

and the analogous equation for v. Moments of every positive
derivative vanish. This proves actual differentiability by
operator-norm difference quotients, rather than an asymptotic
claim about mouths. All regions of the full fluid are integrated
in (P2.1), including cavity and channels.

Because Psi is identity near S_45/k, these derivatives have
unchanged outer coordinates and outgoing extensions. The map
from H1(B_45/k) outgoing traces to Y_plus is bounded independently
of h. One way to see the smoothing explicitly is to expand the
full trace in all spherical harmonics. Propagation from radius
45/k to radius at least 46/k multiplies degree l by a factor
bounded by a polynomial in l times (45/46)^l. Its derivatives
through order two and the full far-field map are therefore bounded
from H^(1/2) traces to the stated H2 norms. The finitely many low
degrees have nonzero Hankel denominators. These are the same
full-sphere estimates in accepted 9c Part I P0 and affc P1.
Thus w_a, v_a and their full far fields have O_n(1) Y_plus bounds.
Far-field point evaluation for b_a is bounded by the full H2
sphere norm, and no angular sampling is substituted for that norm.

Let S_ij=B(w_i,w_j). Symmetry and zero derivative moments give
the EXACT formula

 S_ij,a=B_a(w_i,w_j).                                 (P2.4)

The identities from accepted be009 P5 remain exact for (P2.1):

 U_D=v^phys+w^phys alpha, S alpha=b,
 b=l_p(w)=4pi F(-d), S=Re S-ik F^*F.                  (P2.5)

For clarity, their proof uses only the frozen real moments and
the complete form: B(w_j,z)=sum_i S_ij ell_i(z) on V_h;
the lift volume densities are the real moment densities transported
by Psi with its Jacobian. The complementary volume forcing has
the opposite coefficient b and cancels in U_D. Taking Hermitian
imaginary energy of a complex combination of the lifts yields
Im_Herm S=-kF^*F. Bilinear symmetry makes F^*F real symmetric.
The original load identity is the full plane/outgoing Wronskian
on the unchanged sphere. Thus (P2.5) is valid off root as well,
without treating the lifts as globally homogeneous solutions.

For the actual full field at any fixed positive h, differentiating
the fixed-space outgoing problem is justified by the complete
inverse in accepted 9c Part I P0-P1. Its Eulerian derivative solves
the homogeneous Helmholtz equation with wall trace -q_E V.nu_E
and zero incident derivative. This proves (N55.1) in Y_plus.
In particular U_dot_B uses the actual q_B. Its Y_plus norm is a
fixed finite constant depending on B and V, independent of n,h.

## P3. The actual limiting Schur drift

At t=0,u=u_h, accepted be009 P4 and affc's initial root give

 |u_h|=O_n(h^3), ||w_j-phi_j||_H1=O_n(h^(3/2)).         (P3.1)

The first t derivative of (P2.1) is a bounded form. Replacing the
lifts by phi_j and T_u_h by the identity therefore changes
partial_t S by O_n(h^(3/2)). On K0 the derivative coefficients
for V=x1 e1 are

 J_dot=1, C_dot=I-2e1 e1^T.

Hence its closed limit is

 Q_ij=int_K0[(I-2e1e1^T)grad phi_i.grad phi_j
                         -k^2 phi_i phi_j].           (P3.2)

To evaluate it without an eigenvalue-perturbation black box, take
the divergence of

 V(grad phi_i.grad phi_j-k^2 phi_i phi_j)
 -(V.grad phi_i)grad phi_j-(V.grad phi_j)grad phi_i.

The PDE makes its divergence the integrand in (P3.2). On the zero
Dirichlet sphere the flux is -(V.n_K)q0^2 Y_iY_j. Here
V.n_K=(R0+R omega1)omega1. The R0 term integrates to zero by
oddness; translation of the cavity center has no closed spectral
drift. The remaining integral is

 Q_ij=-R^3 q0^2 int_S2 omega1^2 Y_iY_j.               (P3.3)

The identity R^3q0^2=2k^2 follows by using V=x-x0 in the same
divergence calculation: its volume integrand is
grad phi_i.grad phi_j-3k^2 phi_i phi_j, whose integral is
-2k^2 delta_ij by the PDE and L2 normalization. Its boundary
integral is -R^3q0^2 delta_ij. Finally spherical symmetry gives
int omega1^4=4pi/5, int omega1^2 omega2^2=4pi/15, and all odd
products vanish. Substitution into (P3.3) yields

 Q_str=-(2k^2/5)diag(3,1,1),
 partial_t S_h(0,u_h)=Q_str+O_n(h^(3/2)).             (P3.4)

This is the complete Schur derivative, not a single-mode truncation.
The full infinite complement entered (P2.4) and (P3.1). Equivalently,
its imaginary part is -k(F_dot^* F+F^*F_dot); accepted F=O(theta_h)
and the raw derivative bound make it O_n(theta_h). No inner wall
or radiation term is dropped to obtain the real limiting matrix.

## P4. A nonzero observed leading term, with a preselection lower bound

At the initial root, use hats as in S. Accepted affc P6 gives

 Hhat_h-->H_n in Y_plus, Fhat_h-->F_n in full H2,
 Mhat_h-->M_n, c_h-->c_n, G_n>=g_* I,

where we may take g_*=lambda_min(G0)/2>0 for all large n.
These are C0 estimates only. For fixed n, Mhat_h^-1 and c_h are
bounded independently of small h by full Gram positivity.

Differentiate S alpha=b along the LITERAL path (u held at u_h).
At the base S=theta_h^2 Mhat_h, w=theta_h Hhat_h,
alpha=theta_h^-1 c_h. Exact algebra gives

 theta_h^2 Z_h
 =Hhat_h Mhat_h^-1 S_dot c_h
  +theta_h^2(U_dot_B-v_dot)
  -theta_h w_dot c_h
  -theta_h Hhat_h Mhat_h^-1 b_dot.                    (P4.1)

Every dot on the last line is UNNORMALIZED. P2 bounds it O_n(1)
in the appropriate complete norm; b_dot=4pi F_dot(-d) also has
that bound. Combining (P4.1), (P3.4) and the displayed C0 limits
proves (N55.2). In particular the three remainder terms vanish.
This explicitly rules out their cancellation of the leading term.
There is no differentiation of a C0 transfer assertion.

Here is a lower bound fixed before n and h. Choose once a source
neighborhood of H0 that contains all sufficiently large initial
affc H_n. Let B_* bound |4pi H^infinity(-d)| and G_* bound
||H^infinity* H^infinity|| on this neighborhood. These are finite
from its full Y_plus norm and sphere H2 evaluation, and depend
only on the original housing/source data. Accepted affc P3's
explicit interpolation has

 ||A_n||<=3||[Re b_n-kG_n Im c_n,
                     Im b_n+kG_n Re c_n]||/rho_n
         <=4B_*+3sqrt(2)kG_*=:A_*.

Put M_*=A_*+kG_* and

 kappa_*=(4pi sqrt(g_*)/M_*)
                         (2k^2/5)(3sqrt(10)/4)>0.     (P4.2)

All constants in (P4.2) precede n,h. Full FF4 in X and the
ordinary far-field Gram give

 ||H_n M_n^-1 Q_str c_n||_X
 >=4pi sqrt(g_*) |M_n^-1 Q_str c_n|
 >=4pi sqrt(g_*) |Q_str c_n|/||M_n||
 >=kappa_*.

The exact norm |Q_str c_n|=(2k^2/5)rho_n sqrt(10) was used.
This is a lower bound on an actual nonzero response, not the
reverse of an upper inverse estimate.

For each fixed n, let eta_n(h) be the norm of the difference in
(P4.1) from K_n. It tends to zero by the proof; it can be bounded
by a fixed-design constant times the accepted column/coefficient
moduli, h^(3/2), and theta_h. Taking eta_n(h)<=kappa_*/2 proves
(N55.3). Given any predeclared finite C_pair, also take

 theta_h^2<kappa_*/(2 C_pair s^2 ell0)

when C_pair>0; C_pair=0 is already impossible. This proves the
claimed violation on a whole small-h tail for each final n.
All accepted initial accuracy, root and geometry conditions can
hold simultaneously on this tail. A single eventual threshold
is not an assertion about an arbitrary older h. The lower bound
does not classify every isolated positive h outside that tail.

## P5. Six real root compensation, actual velocity and price

Use the Frobenius isometry vec:Sym_3(R)->R6 associated with T_a.
The closed real root derivative is the concrete map

 J_0 u=-2k^2 int_S2 [sum_a u_a chi_cav Y^TT_aY] YY^T. (P5.1)

Its six-by-six matrix is -2k^2 times the Gram matrix of the six
quadratic functions Y^TT_aY in L2(chi_cav d omega). This matrix
is positive definite before its minus sign: a zero quadratic on
the nonempty protected open spherical patch is identically zero,
and its axis and pair-sum values determine all coefficients.
Let sigma_n be its smallest singular value, fixed once this
finite design and protected patch are chosen. Accepted be009 P4,
or directly (P2.4) and (P3.1), gives

 J_h=J_0+O_n(h^(3/2)), ||J_h^-1||<=2/sigma_n.          (P5.2)

The equation to preserve is precisely (N55.4), with all six real
entries and fixed reference moments. Differentiating it proves
(N55.5). Equations (P3.4)-(P5.2) imply

 |u_dot_h|<=4||Q_str||_F/sigma_n,
 u_dot_h-->-J_0^-1 Q_str !=0.                         (P5.3)

Thus this is an actual determined real velocity with a specified
design-dependent price. It is not a freely chosen complex trace
or an arbitrary complex coefficient. The six displacement vector
fields at the base are

 W_a(x)=(partial_u_a T_u)(T_u_h^-1 x)|_(u=u_h).

The compensated inner velocity is V+sum_a u_dot_h,a W_a. It
changes the entire protected cavity patch according to its real
profiles. The outer velocity remains V. Its physical residual
derivative is therefore (N55.1) with precisely this replacement
on D_h, not with an unchanged inner geometry.

For completeness a local path, not only a formal velocity, exists
with costs before h. On the small rectangle of P2 let C1_n and
C2_n bound respectively the first and second derivatives of
vec Re S, uniformly in small h. These constants are obtained
from (P2.4), the coefficient derivatives of (P2.1) and C_W,n. For
example bounds for first and second derivatives are
||B_a|| C_w^2 and (||B_ab||+2C_W,n||B_a||||B_b||)C_w^2,
with the finite R6 factors included. Here C_w bounds all lifts.
Choose r_n>0 inside the fixed control/geometry rectangle with
r_n<=sigma_n/(16 C2_n), and take

 T_n<=min(T, r_n, sigma_n/(16 C2_n),
                         sigma_n r_n/(8 C1_n)).       (P5.4)

For h small enough u_h lies in its inner half. The map
u -> u-J_h^-1[Re S_h(t,u)-theta_h^2 A_n]
is a contraction of the ball |u-u_h|<=r_n into itself: its
derivative is at most 1/4 and its value at the center differs
from the center by at most r_n/4. This proves a unique real
smooth branch on |t|<=T_n, after shrinking the original rectangle
if required. In particular
|u_h(t)-u_h|<=4 C1_n |t|/sigma_n. Higher derivatives follow by
differentiating the same six equations and using their inverse
bound; (P2.3) supplies every form derivative involved. Unlike
the initial u_h=O_n(h^3), this moving branch need not remain in
an O(h^3) control ball.

The maps Phi_t composed with T_u_h(t) are actual smooth ambient
diffeomorphisms. Their C^j bounds and total costs follow by the
chain rule from (P5.3)-(P5.4) and the fixed profile norms. More
explicitly, a jth derivative of a composition is the sum over
partitions pi of {1,...,j} of the outer derivative of order |pi|
applied to the inner derivatives of orders |block|; this finite
polynomial, integrated in t, bounds the C^j displacement and
velocity costs. Inverse derivatives follow by differentiating
Psi^-1 composed with Psi=I with the same partition formula and
the positive smallest singular value. For the reach and initial
atlas comparison use the relative map Phi_t composed with T_u_h(t)
composed with T_u_h^-1, from the actual initial D_h to D_h,t^comp.
Apply the general reach bound in P1 with its actual m,M,K.
Channels and junctions are
untouched by T_u and are affinely transported by Phi_t; the
protected collar is separated from them. T_u also leaves the
housing fixed, so the gap to B_t remains at least m_t delta.
The finite normal/area/regraph costs use the cofactor formula
of P1 with D Psi. Constants may depend on the finite design and
on the initial full boundary atlas, including h. This pays all
geometry, without claiming a finite-path relative field budget.

On this branch Re S_dot=0 EXACTLY. Differentiate (P2.5) to get

 S_dot=-ik(F_dot^*F+F^*F_dot)=O_n(theta_h) at t=0.      (P5.5)

The raw derivatives along the branch are O_n(1), by (P2.2) and
(P5.3). Formula (P4.1) now yields
||Z_h^comp||_Y_plus<=C_n/theta_h for theta_h<=1.
In particular theta_h^2 Z_h^comp tends to zero, proving that
the specific detuning blow-up is removed. Dividing the exact
coefficient equations by the fixed theta_h and differentiating
gives (N55.6), including both Gram cross terms and the original
load derivative. This is the full remaining finite-h response.

If a full inverse bound on a short physical interval is needed,
P2 bounds raw F_dot by C_F,n while the initial normalized Gram
has a fixed positive margin. An additional interval of size at
most theta_h sqrt(g_*)/(8 C_F,n) keeps that margin by the
triangle inequality. The Schur inverse then has the bound
2/(k g_* theta_h^2), with the bounded complementary factors.
This is a valid local price; its shrinking interval supplies no
finite geometric transition. No lower bound is inferred from it.

## P6. Exact remaining obligation and its scope

The unretuned direction has been discriminated by an actual
nonzero observed leading term. For the compensated direction,
two direct approaches do not yet close a relative estimate.

First, in the common reference exterior, the pulled fields have
the same differential operator and their incident loads cancel.
If r_t=U_Bt composed with Phi_t-U_Dh,t composed with Phi_t, then
L_t r_t=0 there. In the affine core,

 (Delta+k^2)r_dot_0=2 partial_11 R_0,
 R_0=U_B-U_Dh.

On partial B, however, its exact material derivative is
E_Dh(q_Dh V.nu_Dh)-V.grad U_Dh; the compensated version includes
the added six-control term. Master X has no paid bound on this
trace or on R0 in the forcing support. Nor is B minus D a common
fluid domain. Thus the bulk identity cannot replace (N55.6).
Zero extension merely records the physical wall source
q_E delta_partialE and its deformation; it does not remove it.

Second, (N55.6) isolates a genuine remaining physical quantity:

 Xi_h=U_dot_B-v_dot_h-Hhat_dot_h c_h
       -Hhat_h Mhat_h^-1[4pi Fhat_dot_h(-d)
          +ik(Fhat_dot_h^*Fhat_h+Fhat_h^*Fhat_dot_h)c_h]. (P6.1)

It is exactly Z_h^comp. The current raw estimates are absolute,
and yield only C_n/theta_h. There is no proved bound
||Xi_h||_Y_plus<=C_pair s^2 ell0 with C_pair fixed before n,h.
There is also no lower bound refuting it. No normalized derivative
is inferred from accepted affc or 428 C0 convergence. The elementary
functions f_epsilon(t)=epsilon sin(t/epsilon^2) have sup norm at
most epsilon, f_epsilon(0)=0, and derivative 1/epsilon at zero;
this diagnoses the invalid inference even with exact same-start
values. It is not a physical counterexample for Xi_h.

Here is the precise extra finite-family cancellation problem.
An actual real row/entry/route parameter xi must first define a
smooth deformation of the existing complete body at the SAME h,
including junctions and six-root retuning. Its exact normalized
column derivative K_xi, background derivative v_xi and far-field
derivative F_xi are constrained by that physical deformation.
If A is held fixed, its contribution to the residual is

 T_xi=-v_xi-K_xi c_h-Hhat_h Mhat_h^-1
          [4pi F_xi(-d)+ik(F_xi^*Fhat_h+Fhat_h^*F_xi)c_h].

To cancel the remaining correlated drift one needs real velocities
z_j in a predeclared physical budget with

 ||Xi_h+sum_j z_j T_xi_j||_Y_plus<=C_pair s^2 ell0.     (P6.2)

If the real Schur target varies by A_dot, the additional term in
the residual is +Hhat_h Mhat_h^-1 A_dot c_h, and the very same
six root velocities must solve
J_h u_dot=theta_h^2 A_dot-Re S_dot_uncompensated.
They are not an extra available set after that equation is imposed.

At source-model level, if such a family has actually proved
normalized derivative transfer, its column derivative must include

 H_dot=sum_p [P_C,y_p r_dot_p^T
       +(partial_t P_Ct,y_p + D_y P_C,y_p y_dot_p)r_p^T].

Rows r_dot_p are REAL. Moving their directions moves the actual
cavity entries; changing their lengths changes the calibrated
radii. For circular families the accepted calibration differentiates
as beta_dot_p=mu^-1(r_p.r_dot_p/|r_p|^2-3 ell_dot_p/ell_p).
The literal affine path instead has elliptical sections and a
deformed cavity, so this model derivative is not automatically its
physical derivative. A new differentiated transmission theorem is
required before this formula can represent K_xi or Hhat_dot_h.

If one chooses the alternative passive source target c=rho c0,
c0=(1,i,0)^T, then the linked scalar derivative is necessarily

 rho_dot=[-Im(c0^* b_dot)
       -2k rho Re <F c0,F_dot c0>]/(k||F c0||^2),
 b_dot=4pi F_dot(-d), G_dot=F_dot^*F+F^*F_dot.

The corresponding leading cancellation equation is
U_dot_B-U_dot_C-rho H_dot c0-rho_dot H c0=O(s^2 ell0)
in Y_plus, together with a proved derivative error at that scale.
It retains the original load, full Gram, third column and passive
scalar. It requires a new A target and its six real root cost,
not free prescription of complex coefficients or of a new W_t.
No continuation of U_Bt inside B_t is assumed in this equation.

The next finite-family question is therefore sharply limited:
can an independently specified real row/entry/route compensation,
starting at this exact affc member and added to the displayed
Schur-compensated strain, satisfy (P6.2) with a price fixed before
n,h, with its normalized derivative error actually proved?
The present probe does not build that family or hypothesize its
target trace as supplied data. Tangent success would still leave
finite-path control, geometry eligibility and H reentry to prove.
