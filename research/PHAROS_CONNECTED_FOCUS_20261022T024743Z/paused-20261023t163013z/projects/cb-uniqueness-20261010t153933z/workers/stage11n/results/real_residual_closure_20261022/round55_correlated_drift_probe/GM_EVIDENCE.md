# N55 complete correlated two-wall drift probe

AUTHOR_UNVERIFIED. One bounded probe; no native gate. Plan GM04f027af0bfe3180.

<!-- BEGIN S.md -->
# N55 — a complete correlated-strain tangent discriminator

execution_backend: PHAROS. AUTHOR_UNVERIFIED. One bounded probe.
No native submission is authorized or made. The new assertions below
are candidates proved internally in P.md, not accepted predecessors.

## Fixed initial object and notation

Fix k>0, an orthonormal frame (e1,e2,e3) with e3=d, and the sole
incident field p(x)=exp(ikx3), with coefficient one. Use ONE jointly
selected initial member of accepted affc6ad13adab66d at its parameter
tau=0. Write n for its finite even grid size, s=2pi/n, and h>0 for
its initially selected channel parameter. No previously frozen
R27 or N54 numerical instance is substituted. The original outer
material is

 B={ (sqrt(x1^2+x2^2)-R0)^2+x3^2<a^2 },
 R0=32/k, a=8/k.

Its initial inner housing C has minor radius b=a-delta, where
delta>0 is the accepted fixed inward gap. The complete inner
material D_h, including its cavity, every channel and all rounded
junctions, is the literal affc initial construction. Write Dhat_h
for its untuned dimensionless body, so D_h=T_u_h(k^-1 Dhat_h).
Let W be the accepted continuation of the ORIGINAL U_B to G_C,
g=W|partial C, and phi the usual azimuthal angle about e3. Define
H^0=(P_C Re g,P_C Im g,P_C cos phi), F^0=(H^0)^infinity and
G^0=(F^0)^*F^0. The notation H0,G0 in P means these continuum
objects, not a different finite design. The reference cavity is
K0=B_R(x0), x0=R0 e1, R=z1/k, with z1 the first positive
zero of j1. Its real orthonormal reference modes are

 phi_j(x0+r omega)=N j1(kr)Y_j(omega),
 Y_j=sqrt(3/(4pi)) omega_j, j=1,2,3,

extended by zero. Keep the SAME reference moments ell_j(w)=int_K0
phi_j w, the full infinite-dimensional nullspace of these moments,
and the SAME six protected real cavity controls T_u as in affc.
Their six profiles are f_a(omega)=chi_cav(omega)Y(omega)^T T_a Y(omega),
where (T_a) is Frobenius-orthonormal in Sym_3(R). All use the same
protected cutoff chi_cav and are disjoint from the mouths and routes.

Put theta_h=h^3 exp(-mu/h), where mu is the full disk ground
frequency in affc. This theta_h is an aperture scale, not the strain
parameter t. Let A_n be the actual affc real symmetric target at
tau=0, and let u_h be its small real root. Define the limiting
three-column map and its linked data by

 H_n=sum_p P_C,y_p r_p^T, F_n=H_n^infinity,
 G_n=F_n^*F_n, b_n=4pi F_n(-d),
 M_n=A_n-ikG_n, c_n=M_n^-1 b_n=rho_n(1,i,0)^T.

All rows r_p, routes, endpoints, the feedback row and rho_n are
the actual initial affc data; 3/4<rho_n<5/4. Superscript infinity
means ORDINARY far field. The norms below always use COMPLETE FF4,
which is 4pi times ordinary far field. No third coefficient, Gram
cross term, or complementary background is omitted.

Use the exact squared-sum master norms

 X=H^2({50/k<|x|<52/k};C) direct-sum H^2(S^2;C),
 Y_plus=H^2({46/k<|x|<54/k};C) direct-sum H^2(S^2;C).

The second component is full complex FF4. The annular norms include
all Cartesian weak derivatives through order two; the sphere norm
includes the function and covariant derivatives through order two
with area 4pi. Let L0 be the nonzero leading initial signed residual
field L in affc (S5)-(S6), and put ell0=||L0||_X>0. Thus ell0 is
fixed before n and h; the accepted initial selection can ensure
||U_B-U_Dh-s^2 L0||_X<=s^2 ell0/32.

Fix a smooth real radial cutoff chi that equals one on |x|<=41/k
and zero on |x|>=44/k, and set

 V(x)=chi(x)x1 e1, Phi_t=I+tV,
 B_t=Phi_t(B), D_h,t=Phi_t(D_h).

Choose T>0 before n,h with T||DV||_infinity<1/2 and T<=1/100.
Use 0<=t<=T. Every point of both complete initial bodies lies in
the affine core. Normals nu_E point from material into its own
fluid, q_E=partial_nu_E U_E is the ACTUAL conormal, and E_E denotes
the full outgoing Dirichlet solver on that complete own fluid.

## Candidate conclusions

1. This is a geometrically nontrivial legal motion. Both bodies,
all connectedness conditions, positive gap and positive channels
are transported by the same diffeomorphism. For t>0 the outer B_t
is not a rigid image of a circular torus: its volume covariance has
three distinct eigenvalues. P1 supplies full geometry, normal,
area and finite C^j costs. This does not certify escape from every
exact-endpoint exclusion or from any paid field-continuation class.

2. The derivative of the complete physical residual at the unchanged
observer exists in Y_plus and is exactly

 Z_h=d/dt (U_Bt-U_Dh,t)|_0
     =E_Dh(q_Dh V.nu_Dh)-E_B(q_B V.nu_B).             (N55.1)

The cutoff preserves p pointwise, but does not preserve Helmholtz.
No interior continuation of a new U_Bt is used in (N55.1).

3. Define Q_str=-(2k^2/5)diag(3,1,1). For each fixed final n and
its actual finite routes, as h decreases through eligible INITIAL
affc members,

 theta_h^2 Z_h --> K_n:=H_n M_n^-1 Q_str c_n
                         in Y_plus.                 (N55.2)

This limit follows from bounded UNNORMALIZED complementary
derivatives and accepted zeroth-order normalized transfer, not
from differentiating that transfer. K_n is nonzero. More strongly,
there is an explicit k/initial-source constant kappa_*>0, fixed
before large n and positive h, such that ||K_n||_X>=kappa_* for
all sufficiently large eligible n. Its value is specified in P4.
Consequently, after a further design-dependent initial h threshold,

 ||Z_h||_Y_plus >= ||Z_h||_X >= kappa_*/(2 theta_h^2). (N55.3)

For any proposed finite C_pair fixed before n,h, and each such
fixed n, all sufficiently small eligible h violate
||Z_h||_Y_plus<=C_pair s^2 ell0. This refutes a small-h uniform
relative tangent certificate for THIS literal prescribed strain.
It does not exclude an isolated larger h, every possible initial
scale selection, compensated motion, or general two-wall controls.
The claim is a leading-term lower bound, not an inference from a
large inverse upper bound.

4. There is a distinct, explicitly defined six-control compensation.
On the SAME untuned reference domain use the physical map
Psi_t,u=Phi_t composed with T_u. Let S_h(t,u) be its complete
three-moment Schur matrix, with the reference moments frozen as
defined above. Preserve the actual real normalized Schur target:

 Re S_h(t,u_h(t))=theta_h^2 A_n, u_h(0)=u_h.           (N55.4)

The six-dimensional derivative J_h=D_u Re S_h(0,u_h) is invertible.
The uniquely determined REAL initial velocity is

 u_dot_h=-J_h^-1 Re(partial_t S_h(0,u_h)).             (N55.5)

P5 supplies a quantitative local root interval and costs from the
actual root equations. In particular its velocity is bounded by
4||Q_str||_F/sigma_n for small h, where sigma_n>0 is the smallest
singular value of the explicit closed quadratic-profile Gram map.
It tends to -J_0^-1 Q_str, which is nonzero. The cost is generally
order one at fixed design, not O(theta_h^2) or O(h^3).

The compensated body is D_h,t^comp=Phi_t(T_u_h(t)(Dhat_h/k)).
It is NOT the literal affine image of D_h. Its velocity includes
the six actual cavity displacements in (N55.5), in addition to V.
They are already used by (N55.4), not six unused extra controls.

5. Write w_h, v_h, S_h, F_h and b_h for its full physical lifts,
complementary field, Schur matrix, ordinary far-field columns and
original-plane load. At the base, put

 Hhat_h=w_h/theta_h, Fhat_h=F_h/theta_h,
 Ghat_h=Fhat_h^*Fhat_h, bhat_h=4pi Fhat_h(-d),
 Mhat_h=A_n-ikGhat_h, c_h=Mhat_h^-1 bhat_h.

A dot in the following formula is the derivative along the
compensated ACTUAL path, with fixed theta_h. Exactly,

 Z_h^comp=U_dot_B-v_dot_h-Hhat_dot_h c_h
   -Hhat_h Mhat_h^-1(bhat_dot_h+ik Ghat_dot_h c_h),     (N55.6)
 bhat_dot_h=4pi Fhat_dot_h(-d),
 Ghat_dot_h=Fhat_dot_h^*Fhat_h+Fhat_h^*Fhat_dot_h,
 U_dot_B=-E_B(q_B V.nu_B).

All these are finite-h physical derivatives. P5 proves the finite
upper bound ||Z_h^comp||_Y_plus<=C_n/theta_h, with C_n independent
of small h but allowed to depend on the fixed design and control
patch. Thus theta_h^2 Z_h^comp-->0: the specific leading term in
(N55.2) is canceled. This upper bound is NOT a lower bound, and
does not decide whether (N55.6) is residual-relative. No normalized
common-strain derivative estimate paying (N55.6) is established.

The exact remaining question and the linked real row/entry/route
requirements are in RESULT.md and P6. Accepted 428d11a65fe08077
is a one-path C0 transfer theorem, with fixed reference cavity and
literal circular tubes; it supplies no derivative of this affine
cavity/elliptical-channel family. N52 is not used as a predecessor.
Neither tangent outcome implies a finite escape, H, a no-go for
all controls, or an exact equal-FF4 pair.

<!-- END S.md -->

<!-- BEGIN P.md -->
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

<!-- END P.md -->

<!-- BEGIN RESULT.md -->
# N55 bounded outcome

Status: AUTHOR_UNVERIFIED_COMPLETE_LITERAL_TANGENT_DISCRIMINATOR;
COMPENSATED_RELATIVE_TANGENT_UNRESOLVED. No native gate was requested
or used. The target theorem, H and an exact CB pair remain open.

The prescribed common transverse strain is geometrically relevant:
it changes the original circular outer torus into a body with three
distinct volume-covariance eigenvalues. It moves both complete bodies,
including the cavity and every rounded channel, with explicit positive
gap, channel and reach bounds and finite full smooth costs. It keeps
the original p pointwise and still changes the Helmholtz operator.
This geometric distinction is not a proof of finite escape from any
particular field-continuation or exact-endpoint exclusion.

For ONE jointly selected affc tau0 design, the new proof derives the
exact physical two-wall tangent, using actual q_B, and its asymptotic

 theta_h^2 [E_D(q_D V.nu_D)-E_B(q_B V.nu_B)]
     --> H_n(A_n-ikG_n)^-1 Q_str c_n,
 Q_str=-(2k^2/5)diag(3,1,1).

The right side is nonzero in full master X/Y_plus. P4 gives a positive
lower coefficient kappa_* from the initial source data before n,h.
All sufficiently small eligible INITIAL h at each large fixed n
therefore give an actual tangent at least kappa_*/(2theta_h^2).
No C_pair chosen before n,h can bound this entire small-h tail by
C_pair s^2||L0||_X. This is the complete cavity-detuning term, with
all complementary and radiation terms retained and proved lower order.
It is not a lower bound deduced from a large generic inverse norm.
No isolated larger h or all-control impossibility is asserted.

The proof does not differentiate accepted C0 source convergence.
It differentiates the exact complete weak form with frozen reference
moments and bounds RAW lift/background derivatives by its uniformly
invertible three-moment complement. Multiplication by theta_h^2 makes
those raw terms vanish; the one normalized zero-order limit suffices.
This is the new mechanism beyond the prior uncontrolled boundary
reduction in the advice.

The separately defined six-real-control path preserves all six entries
of theta_h^-2 Re S_h. Its actual velocity is
u_dot=-[D_u Re S_h]^-1 Re(partial_t S_h), with the concrete quadratic
Gram and finite price given in P5. It has a real local branch, moves
the physical protected cavity patch, and consumes those same six
controls. It is not the literal affine image. It cancels the displayed
theta_h^-2 leading term exactly. The proved bound becomes only
||Z_comp||_Y_plus<=C_n/theta_h; this upper bound proves neither failure
nor success of a residual-relative bound.

What remains is the exact finite-h quantity Xi_h in (P6.1): the actual
outer derivative minus the compensated background and normalized
three-column derivative, with linked original load and FULL Gram.
No paid common-strain normalized derivative estimate has been found.
Accepted 428d11a65fe08077 now replaces the old unverified R42 status,
but is expressly C0 on one supplied circular-tube/fixed-reference-cavity
path. It cannot be differentiated or applied as an affine elliptical
channel/cavity strain theorem. N52's radius-specific author theorem
is not used. Common bulk cancellation and zero extension do not
supply the missing near-wall or inner-fluid control.

One next finite-family question is stated, not constructed: can actual
REAL row/entry/route velocities, including their junction and six-root
costs, cancel Xi_h to C_pair s^2||L0||_X at this same initial h, with
the price fixed before n,h and a proved normalized derivative error?
P6 prints the exact linked response they must cancel. If a passive
rho(1,i,0) source target is chosen, its rho derivative, original load,
full Gram, actual third column and new A-root velocity are compulsory.
No arbitrary complex trace or continuation of a new U_Bt is supplied.

Route worth continuing: YES for that sharply limited compensated
physical derivative question; NO for the literal unretuned strain's
small-h relative certificate. Do not allocate a whole new source
family on the strength of a hypothesized moving target trace. The
next decision should be based on Xi_h or a newly proved normalized
derivative estimate, not a repeated boundary-identity reduction.

The N54 packet is preserved byte-for-byte. No new actor, mathematical
computation, fact submission, automatic successor, goal/model/account
operation, or outward message/action was used in this round.

<!-- END RESULT.md -->

<!-- BEGIN SELF_AUDIT.md -->
# N55 audit of the achieved scope

1. Same start: all objects come from one affc tau0 initial design.
   The h limit is a proof about selecting that initial scale, not
   a later h reselection or iteration. No R27/N54 instance is glued in.
2. Physical normalization: fixed k,d and coefficient-one p. Complete
   own fluids, inner walls, volume forcing, original load, full FF4,
   Gram cross terms and all three coefficients remain.
3. Strain is fixed before success. Both whole bodies move. The
   geometry test proves loss of circular-torus symmetry only.
4. Raw/normalized distinction: bounded raw w_dot and v_dot do NOT
   imply bounded normalized derivatives. Only theta_h^2 times the
   literal physical tangent is passed to a limit. All four terms
   in (P4.1) are paid, including the actual outer derivative.
5. Sign test: residual is U_B-U_D. Therefore its exact derivative
   is +E_D(q_D f_D)-E_B(q_B f_B). Its leading detuning term is
   +H M^-1 Q_str c/theta_h^2, while U_dot_D has the negative sign.
6. Center-translation test: the R0 term in V.n_K is odd and has
   zero Schur integral. The nonzero term comes from strain.
7. Full-mode test: Q_str is a 3-by-3 matrix obtained after solving
   the full complementary problem. It is not the scalar response
   of a chosen mode. Its negative definiteness ensures Q_str c!=0.
8. Radiation test: the lower bound uses the COMPLETE ordinary
   far-field Gram, multiplied by 4pi for the actual X norm. It
   gives a lower bound on the identified vector, not on every
   control direction and not by reversing an inverse upper bound.
9. Initial-scale quantifiers: kappa_* is fixed before n,h. The
   convergence threshold may depend on the final finite design.
   The negative conclusion covers every sufficiently small h at
   that n; it does not cover every isolated larger h.
10. Compensation test: preserve theta_h^-2 Re S_h with the same
    frozen reference moments and all six actual equations. Its
    velocity is real and has a nonzero, generally order-one,
    fixed-design limit. The compensated geometry is stated
    separately. The affine geometry is not used as its geometry.
11. Countertest of overreach: after compensation Re S_dot=0, so
    the literal theta_h^-2 lower bound disappears. This explicitly
    prevents using the literal result as an all-control no-go.
12. Compensated upper bound: C_n/theta_h is only an upper bound.
    There is no sign or residual-relative lower bound for Xi_h.
    An exact finite-h cancellation by additional real controls
    remains possible and unproved.
13. C0 derivative countertest: epsilon sin(t/epsilon^2) preserves
    the initial value and converges uniformly to zero but has
    unbounded derivative at zero. This is a logical diagnostic,
    not a physical counterexample. Neither affc nor 428 C0 error
    is differentiated. No derivative claim from N52 is used.
14. Geometry: all channels are transported ellipses in the literal
    path. The protected tuning map is identity near the channels,
    mouths and housing. Full reach, gap, maps, normals, area and
    finite regraphs are charged by actual formulas. No Gevrey or
    transverse-conormal condition unused by this probe is imposed.
15. Endpoint scope: no finite relative field path, new U_Bt deep
    continuation, finite escape theorem, H input/reentry, exact
    second zero wall or equal-FF4 pair is claimed.
16. Correctness status: all new mathematics is AUTHOR_UNVERIFIED.
    No new lemma is used as a fact downstream. Current accepted
    428 status is acknowledged; historical N54 files are untouched.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN SOURCE_READINGS.md -->
# N55 source bindings and direct-reading ledger

TASK.md was read first. Its bounded N55 scope, no fact_submit,
no new actors and no automatic successor control this round.
The query-memory, obtain-immediate-conclusions, direct-proving
and construct-counterexamples SKILL.md files supplied by the
developer were read; these are procedural sources, not mathematical
premises. There was no external literature import or computation.

Controlling assigned paths read directly:

- ../../expert_guidance/GUIDANCE.md, current controlling opening
  and the 2026-10-23 status/scope correction. The historical portion
  displayed below it was not treated as a new instruction.
- ../../materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/
  dc4f365a51aa19b283172bfefb050ddf2ba50858/PHAROS_LONG_TERM_TASK.md,
  in particular complete sections 3.1-3.3 and 4.1-4.3. Those sections
  were reread separately when the first combined output was truncated.
- The complete shared INTERFACE.md and MIGRATION_INTERFACE.md at
  ../../activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/.
- Complete subagents/sub65/COUPLED_WALL_DRIFT_CANCELLATION_ADVICE.md
  and subagents/sub66/COMPLETE_HOUSING_DRIFT_MECHANISM_ADVICE.md,
  at the explicitly assigned project paths. Sub66 was reread alone
  after a combined output was truncated. Both are saved locally.

Native GM4ccb18f0f80312c3 and GMfcf6eccbde5350b4 were retrieved
completely as main's receipts for those two advice files. They are
awareness, never predecessors. Their advice motivated the actual
strain test but does not prove the new detuning argument.

Local notes/events were recalled through N54. Targeted gm_search
and fact_search preceded proof work. Searches included correlated
wall drift, affine cavity/Schur strain, current 428 acceptance and
relevant verification history. No shared store was scanned.

Native accepted sources, freshly retrieved with full proof strings
and saved separately under sources/:

| fact_id | Direct mathematical reading and use |
|---|---|
| affc6ad13adab66d | Complete statement; P3 actual passive interpolation, P4 complete source expansion and nonzero L, P6 exact linked solve and C0 normalized transfer, and P1 full observer mechanism as needed. Supplies the SAME initial source, geometry, rho c0, full Gram margin, six roots and fixed ell0. No new parameter derivative is attributed to it. |
| be009316fe50f7a8 | P2 original load/full Gram/passive identity; P3 finite geometry and protected six-control passages; complete P4 complementary inverse, moment lifts and Schur derivative; P5 complete source, Wronskian, radiation and complementary background. The strain adaptation is written in P2-P5, not quoted from this fact. |
| 9c6765dbbdd8695f | Part I P0-P1, full fixed outgoing inverse and actual Eulerian shape derivative, including complete spherical DtN and fixed-chart regularity. Supplies physical differentiability at each positive h, not uniform common-strain normalized estimates. |
| 428d11a65fe08077 | Complete current native statement read; full proof retrieved for provenance but NOT freshly whole-reviewed. Its one-path C0/circular-channel/fixed-cavity scope is used to explain why it does not provide the missing strain derivative. It is accepted now; old N54 status is historical. No mathematical step of N55 depends on an unproved extension of 428. |

Native retrieval establishes present fact membership despite inherited
AUTHOR headings in some accepted texts. SOURCE_BINDINGS.json records
the source files, hashes and comparison to the retrieved native strings.
The proof's carrying accepted ids are affc, be009 and 9c. The new
strain matrix, lower bound, geometry test and root-velocity analysis
are internal AUTHOR work, not separately promoted facts.

Own N54 SOURCE_READINGS.md, R42_MATCHING.md and RESULT.md were read
for history and to prevent a scope mix-up. N54 mathematical files
were not edited. Its historical statement that R42 was unverified
is not adopted as current status. No N54 source/geometry result is
a premise in N55. N52's claims were recalled from local notes only
and are not used as proof inputs.

The packet includes all new mathematical evidence in S/P/RESULT and
the audit. The evidence is to be published whole through gm_add as
an unverified proof attempt. No external_refs are needed. Filesystem
hashing, source comparison and report assembly are recordkeeping,
not mathematical computations. No worker private memory, protected
packet, unrelated project or truth-store file was scanned or edited.

<!-- END SOURCE_READINGS.md -->

<!-- BEGIN SOURCE_BINDINGS.json -->
{
  "generated_utc": "2026-10-23T07:57:23.107Z",
  "sources": [
    {
      "fact_id": "affc6ad13adab66d",
      "part": "statement",
      "file": "sources/affc6ad13adab66d_statement.md",
      "status": "accepted native retrieval",
      "comparison": "one archive LF added",
      "file_sha256": "72ade9f5a102004c020783abd9b8339eb3dc6f8ea66f00271022fa1389a09305",
      "native_sha256": "c7ec867b9a8d077aafca399e1a70177db2b4942e4468dcba1ab7f6f288cbbae6",
      "file_bytes": 15786,
      "native_bytes": 15785,
      "predecessors": [
        "be009316fe50f7a8",
        "0344a2af43a272ae",
        "9c6765dbbdd8695f"
      ]
    },
    {
      "fact_id": "affc6ad13adab66d",
      "part": "proof",
      "file": "sources/affc6ad13adab66d_proof.md",
      "status": "accepted native retrieval",
      "comparison": "one archive LF added",
      "file_sha256": "5cfbe9d4f87c64858e016b09c99b540006d3c8953419b2c55b4f63e7f4390787",
      "native_sha256": "696f4e008f3f61faf9d0354efc7f466407a83d27451d22c34a09c1ac93604745",
      "file_bytes": 47196,
      "native_bytes": 47195,
      "predecessors": [
        "be009316fe50f7a8",
        "0344a2af43a272ae",
        "9c6765dbbdd8695f"
      ]
    },
    {
      "fact_id": "be009316fe50f7a8",
      "part": "statement",
      "file": "sources/be009316fe50f7a8_statement.md",
      "status": "accepted native retrieval",
      "comparison": "one archive LF added",
      "file_sha256": "9024d680f972eb47fca357231de0fa59bda329aa539046e0aefd0c84ab96ec4a",
      "native_sha256": "791ff7f58190835835b3c602a951c377f984f307c790a965dd636140486ae7ab",
      "file_bytes": 7801,
      "native_bytes": 7800,
      "predecessors": [
        "edce6d1507222d53",
        "c9b870abbc056ca4",
        "536348d713ad1b11",
        "c20a00c4648e849b"
      ]
    },
    {
      "fact_id": "be009316fe50f7a8",
      "part": "proof",
      "file": "sources/be009316fe50f7a8_proof.md",
      "status": "accepted native retrieval",
      "comparison": "one archive LF added",
      "file_sha256": "dfd7f0b7dca11e8fd1acaf9ad198c61ab746b9f661db8da127010095e7c71838",
      "native_sha256": "c41dc38dbf487d0c59717c11f0abfff3d0f1faec17aeb93086f20b8e860eaafb",
      "file_bytes": 52609,
      "native_bytes": 52608,
      "predecessors": [
        "edce6d1507222d53",
        "c9b870abbc056ca4",
        "536348d713ad1b11",
        "c20a00c4648e849b"
      ]
    },
    {
      "fact_id": "9c6765dbbdd8695f",
      "part": "statement",
      "file": "sources/9c6765dbbdd8695f_statement.md",
      "status": "accepted native retrieval",
      "comparison": "one archive LF added",
      "file_sha256": "43ad986e4ee4dd6b42492cbf8e6cd26c59e0361fd1c674cdb267b8a4ae32969b",
      "native_sha256": "44f39687e9c199b56eecbdb2678304706b8adb65e1d4d79f620116de5e52896b",
      "file_bytes": 5280,
      "native_bytes": 5279,
      "predecessors": [
        "2c98210dc59fde04",
        "edce6d1507222d53",
        "e069ec44db95bf21"
      ]
    },
    {
      "fact_id": "9c6765dbbdd8695f",
      "part": "proof",
      "file": "sources/9c6765dbbdd8695f_proof.md",
      "status": "accepted native retrieval",
      "comparison": "one archive LF added",
      "file_sha256": "10ddb888f2f27eb97e9dab842e8c636675e22152d7f53136e44e0bc460401f07",
      "native_sha256": "97a559a42b877a5785208a902fbe93a592bc74be3041ef903f6262d15ec8ffe8",
      "file_bytes": 146675,
      "native_bytes": 146674,
      "predecessors": [
        "2c98210dc59fde04",
        "edce6d1507222d53",
        "e069ec44db95bf21"
      ]
    },
    {
      "fact_id": "428d11a65fe08077",
      "part": "statement",
      "file": "sources/428d11a65fe08077_statement.md",
      "status": "accepted native retrieval",
      "comparison": "one archive LF added",
      "file_sha256": "2c89e75be1b9d20f625742923f2c7d9a74fe770725f36e4e181e8a6c10e0a23c",
      "native_sha256": "7e4af8f44f67fa6e374d7387dce97b9df0ff25de1d6e8deb4007c40e1acb7959",
      "file_bytes": 11580,
      "native_bytes": 11579,
      "predecessors": [
        "be009316fe50f7a8",
        "affc6ad13adab66d",
        "edce6d1507222d53"
      ]
    },
    {
      "fact_id": "428d11a65fe08077",
      "part": "proof",
      "file": "sources/428d11a65fe08077_proof.md",
      "status": "accepted native retrieval",
      "comparison": "one archive LF added",
      "file_sha256": "ce89355f0ad437f3ba2627ec88039cbdfc8a954ca44523cb5f88a0e4b10ed8d6",
      "native_sha256": "084ee043b1aeb6e4eadfd6b31e90302bc275099f84cba26b79294618c96ffc09",
      "file_bytes": 58204,
      "native_bytes": 58203,
      "predecessors": [
        "be009316fe50f7a8",
        "affc6ad13adab66d",
        "edce6d1507222d53"
      ]
    }
  ],
  "assigned_files": [
    {
      "file": "TASK_AT_START.md",
      "role": "per-worker direction",
      "sha256": "b5c9814091ac8f3dee4859ace57fcfbbc329320aaba301abd3fce800607b177a"
    },
    {
      "file": "sources/ADVICE65.md",
      "role": "complete assigned advice, not a predecessor",
      "sha256": "003b9bc968b61ed1599565e94c9b5d842d2b14140f864b9c35547d42c7550f83"
    },
    {
      "file": "sources/ADVICE66.md",
      "role": "complete assigned advice, not a predecessor",
      "sha256": "6cbbb82bfef7a8a4b6ec59d8ad0e7ced67e1ebd2bec7b06b1fb25c7600986ad2"
    }
  ],
  "named_context_files": [
    {
      "path_from_worker": "../../expert_guidance/GUIDANCE.md",
      "sha256": "f48083570c87a341aff281e781dea3ba7875658d51cb71fa432c455e5e7d271d",
      "role": "direction or historical context only; reading scope in SOURCE_READINGS.md"
    },
    {
      "path_from_worker": "../../materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858/PHAROS_LONG_TERM_TASK.md",
      "sha256": "d3a7f7a9a270ca8f072444eef2a81c7344229fe05a78342667e338381a54dea5",
      "role": "direction or historical context only; reading scope in SOURCE_READINGS.md"
    },
    {
      "path_from_worker": "../../activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/INTERFACE.md",
      "sha256": "10ef3f80d24c4e39fd4021c3db5da07d2a8b6e53aeaaa210993d2fa8d5b08971",
      "role": "direction or historical context only; reading scope in SOURCE_READINGS.md"
    },
    {
      "path_from_worker": "../../activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/MIGRATION_INTERFACE.md",
      "sha256": "374f68fdfe9d9d5cb8a3bb0c75af834732f5533532cee7479dca3d31216e1de7",
      "role": "direction or historical context only; reading scope in SOURCE_READINGS.md"
    },
    {
      "path_from_worker": "results/real_residual_closure_20261022/round54_migration_source_family/SOURCE_READINGS.md",
      "sha256": "b53b9586079d4d649318defceea27541bf4b806e73ffab708b8bf6382991cb80",
      "role": "direction or historical context only; reading scope in SOURCE_READINGS.md"
    },
    {
      "path_from_worker": "results/real_residual_closure_20261022/round54_migration_source_family/R42_MATCHING.md",
      "sha256": "cbbd840c9cd4c5ab2e448b5539213b4fa62b81ffeb215f74353ca85cee4fc05e",
      "role": "direction or historical context only; reading scope in SOURCE_READINGS.md"
    },
    {
      "path_from_worker": "results/real_residual_closure_20261022/round54_migration_source_family/RESULT.md",
      "sha256": "1729457d6875a677d59cbcf422d8777084bc0a872c3fec5c889d436f26f50cdb",
      "role": "direction or historical context only; reading scope in SOURCE_READINGS.md"
    }
  ],
  "carrying_fact_ids": [
    "affc6ad13adab66d",
    "be009316fe50f7a8",
    "9c6765dbbdd8695f"
  ],
  "scope_only_current_fact": "428d11a65fe08077",
  "advice_receipt_ids": [
    "4ccb18f0f80312c3",
    "fcf6eccbde5350b4"
  ],
  "mathematical_computation": false
}

<!-- END SOURCE_BINDINGS.json -->

<!-- BEGIN PARAMETER_LEDGER.json -->
{
  "status": "AUTHOR_UNVERIFIED",
  "branch": "N55 correlated two-wall tangent",
  "scope": "One joint INITIAL affc tau0 design. No change of n or h during either actual path.",
  "fixed_before_grid": [
    "k,d,unit p; original B and inner housing C; master X/Yplus",
    "original actual continued W and source g, continuum H0/F0/G0",
    "the affc theta_star and nonzero L0, ell0=||L0||X",
    "chi and V=chi*x1*e1; T<=1/100 and T||DV||<1/2",
    "a bounded source neighborhood, B_*,G_*,g_*,M_*,kappa_* in P4"
  ],
  "fixed_after_large_finite_n_before_h": [
    "s=2pi/n; every actual affc row, feedback, route, endpoint and clearance",
    "same six protected real profiles and their quadratic Gram singular value sigma_n",
    "A_n, H_n, F_n, G_n, b_n, rho_n, c_n",
    "complete complementary inverse C_W,n and coefficient derivative bounds",
    "root geometry rectangle r_n and T_n, C1_n,C2_n in P5"
  ],
  "initial_h_conditions": [
    "all accepted affc initial source/geometry/root/transfer thresholds",
    "complete initial residual differs from s^2 L0 by at most s^2 ell0/32 in X",
    "||J_h-J_0||<=sigma_n/2 and |u_h| lies in inner control rectangle",
    "eta_n(h)=||theta_h^2 Z_h-H_n M_n^-1 Q_str c_n||Yplus<=kappa_*/2",
    "for testing a proposed positive C_pair: theta_h^2<kappa_*/(2 C_pair s^2 ell0)"
  ],
  "literal_geometry_costs": {
    "map": "Phi_t=I+tV; all initial geometry has affine restriction diag(1+t,1,1)",
    "gap": ">=(1-T||DV||)delta",
    "channels": "initial width multiplied by at least 1-T||DV||; transported ellipses retained",
    "reach": ">=m^2 r_h/M",
    "all_Cj": "T||V||Cj ambient; exact affine chart, cofactor normal/area and inverse formulas in P1"
  },
  "compensated_path": {
    "body": "Phi_t(T_u_h(t)(Dhat_h/k)); a distinct physical path",
    "target": "Re S_h(t,u_h(t))=theta_h^2 A_n with all three moments fixed on the reference",
    "velocity": "u_dot_h=-J_h^-1 Re partial_t S_h; real; <=4||Q_str||F/sigma_n",
    "cost_scope": "fixed-design finite bounds; generally order-one velocity, not h^3 or theta_h^2",
    "reach": "use relative map Phi_t composed T_u_h(t) composed T_u_h^-1; >=m^2 r_h/(M+K r_h)",
    "full_response": "exact Xi_h=P6.1; only C_n/theta_h upper bound proved",
    "missing": "controlled residual-relative normalized column/background derivatives or paid actual real source-control cancellation"
  },
  "quantifier_limits": [
    "kappa_* precedes n,h; convergence and root thresholds may depend on the selected finite design",
    "literal lower bound is a small-h-tail statement, not a classification of every positive h",
    "no C_pair is defined as an observed ratio",
    "compensated upper bound is not a lower bound and does not disprove a relative tangent",
    "no finite-path relative budget, H, exact escape or exact CB pair"
  ]
}

<!-- END PARAMETER_LEDGER.json -->
