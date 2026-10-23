## P4. Fractional-arclength ambient transport and exact moving moments

All calculations constructing the maps use dimensionless z=kx. Constants
may depend on the entire fixed finite family on J, including its smallest
row, endpoint, tubular and control margins. They do not depend on h.
Parameter derivatives of pulled fields are taken with h and the reference
point fixed. We construct one global map, rather than infer a coefficient
bound from a boundary-only motion.

### P4.1. The missing longitudinal correspondence

Write F_a for the angular route flow of P2, with F_0=id, and let
gamma_0(s), 0<=s<=ell_0, be one of the initial unit-speed centerlines.
Set

 lambda_a(s)=integral_0^s |D F_a(gamma_0(t)) gamma_0'(t)| dt,
 ell_a=lambda_a(ell_0),
 v(a,q)=lambda_a^{-1}(q ell_a),
 Gamma(a,q)=F_a(gamma_0(v(a,q))), 0<=q<=1.          (4.0a)

The inverse is a real one-dimensional inverse. The positive speed and
the finite smooth flow bounds of P2 give a lower bound for lambda_s and
finite upper bounds for all its derivatives used here. For example

 v_q=ell_a/lambda_s,
 v_a=(q ell_a'-lambda_a)/lambda_s,
 v_aa=(q ell_a''-lambda_aa-2lambda_as v_a
                              -lambda_ss v_a^2)/lambda_s.         (4.0b)

In this formula subscripts a on lambda mean partial derivatives before
substitution s=v(a,q). Differentiating these identities in q supplies
the mixed derivatives. Thus Gamma, its endpoint collars and every fixed
mixed jet needed below are bounded independently of h. In particular
|Gamma_q|=ell_a, with a positive lower bound. Continue these labels
along the already specified straight endpoint extensions on fixed short
collars. Only those existing extensions enter the mouth charts below.

The target centerline labels are EXACTLY Gamma(a,q). The labels
F_a(gamma_0(q ell_0)) are not used. No equality between these two maps,
and no proportional-stretching property of F_a, is asserted.

### P4.2. A fixed-width extension with the correct endpoint maps

Choose a positive width rho_* before h, below fixed fractions of all
whole-J route reaches, mutual/nonlocal separations, protected-control
clearances and endpoint-collar lengths. On interior route neighborhoods
use coordinates

 chi_a(q,y)=Gamma(a,q)+Ebar(a,q)y, |y|<rho_*,        (4.0c)

where Ebar is any smooth orthonormal normal frame. It can agree with the
actual inlet rotation on a shorter inlet collar and with a fixed frame
on a shorter outlet collar. To construct it, start with a relatively
parallel frame and rotate its two normal columns by a smooth angle
interpolating the required endpoint angles. Such angles lift smoothly
on the parameter interval J. This auxiliary frame is used only to
construct the ambient extension. The relatively parallel frame used in
the exact tube metric below is retained separately; it need not satisfy
two independent endpoint frame conditions.

The local velocity at fixed (q,y) is

 U_fib(a,chi_a(q,y))=Gamma_a(a,q)+Ebar_a(a,q)y.

It is smooth with all fixed spatial and parameter jets bounded on these
fixed-width neighborhoods. Its value on the centerline is Gamma_a.
We must modify its endpoint extension to preserve the entire fixed
cavity and housing, not merely their endpoint centers.

Here is an explicit endpoint construction. Put e_a=Gamma(a,0) at an
inlet or Gamma(a,1) at an outlet, and take an oriented axial coordinate
u with origin at e_a. Near an inlet u=q ell_a; near an outlet use
u=(q-1)ell_a. The physical centerline point is e_a+u tau_a.
At fixed q it satisfies u'=c_a u, c_a=ell_a'/ell_a. The inlet endpoint
and frame move by the exact rotation O_p(a) of P2; the outlet endpoint
and its chosen endpoint frame are fixed.

Let G_w be the ORIGINAL wall defining function. In these endpoint
coordinates write

 chi_a^e(w,y)=e_a+u_a(w,y)tau_a+Ebar_a^e y,
 G_w(chi_a^e(w,y))=w.                              (4.0d)

The derivative in the axial direction has a nonzero lower bound on a
fixed neighborhood. The equation defines u_a smoothly there. One can
verify this directly by integrating the positive axial derivative and
then differentiating the equation; every denominator is that fixed
positive derivative. On the axis G_w(e_a+u tau_a)=g(u), independent of a:
this follows from the sphere rotation at an inlet and the fixed normal
line at an outlet. The chosen sign of u may make g' negative, but its
absolute value has a fixed positive lower bound. Put

 f_a(w)=c_a g^{-1}(w) g'(g^{-1}(w)),
 U_end(a,chi_a^e(w,y))=partial_a chi_a^e(w,y)
                                      +f_a(w) partial_w chi_a^e(w,y).
                                                               (4.0e)

On y=0 this is e_a'+u tau_a'+c_a u tau_a, exactly Gamma_a at
the corresponding q. Since f_a(0)=0, U_end is tangent to G_w=0.
On the sphere itself it is the given rotation, because y is carried
in the rotated frame. On the fixed housing itself it is zero. All
fixed jets of this construction and its coordinate inverses are bounded
on the fixed-width charts, with no h in a denominator.

Glue U_end to U_fib on fixed interior portions of the straight end
collars; these overlaps are separated from the wall. Both velocities
agree with Gamma_a on the axis, so their combination does too. Off the
routes glue to the P2 angular velocity, using cutoffs supported in the
rho_* neighborhoods and equal to one on smaller neighborhoods of the
axes. At a wall every velocity being combined is tangent to that wall.
The interior tubular patches meeting neither wall have support separated
from both walls. The cutoffs can be made from the fixed coordinates
above and fixed scalar bump functions. Their derivatives are bounded
by powers of rho_*^{-1}, which is fixed before h.

This defines a smooth compactly supported ambient velocity U_a, equal
to zero on a neighborhood of the controls and outside |z|<44. It is
tangent to both fixed walls and agrees with Gamma_a on every route
axis. Its flow M_a with M_0=id therefore satisfies

 M_a(Gamma(0,q))=Gamma(a,q),
 M_a(K0)=K0, M_a(C_b)=C_b.                          (4.0f)

Here K0 and C_b in map equations mean their dimensionless copies.
The first identity follows from uniqueness of the ODE with the specified
axis velocity. Tangency and uniqueness give the two set identities.
M_a fixes the control neighborhood and the observer. Existence on all
J follows from compact support and bounded velocity. If U_r bounds its
spatial derivatives, then |DM_a| and |DM_a^{-1}| are at most
exp(|J|U_1). Differentiating the flow gives

 partial_a DM_a=(DU_a)(M_a)DM_a,
 partial_aa DM_a=[partial_a DU_a+D^2U_a U_a+(DU_a)^2](M_a)DM_a.
                                                               (4.0g)

All factors are bounded independently of h. Higher spatial derivatives
needed in compositions are bounded by the differentiated flow equations.
The reverse flow gives the same statements for M_a^{-1}, including
its first two parameter derivatives at fixed physical points. This is
the missing macroscopic extension. It matches actual fractional
arclength before any shrinking-width cutoff is used.

### P4.3. Exact circular fibers and the fixed-epsilon rounded minimum

Use a relatively parallel normal frame E_p, solving
E_i,s=-(gamma_ss dot E_i)gamma_s. In each middle tube the desired map is
given by identical (q,t) in

 z=gamma_p(a,ell_p(a)q)+R_p(a)E_p(a,ell_p(a)q)t.     (4.1)

The frame and its parameter jets are finite fixed-data quantities.
Its value at the outlet may spin about the fixed axial line. This is
allowed, and will be matched in the straight collar. The local velocity
U_mid is the derivative of (4.1) at fixed (q,t). It transports exact
Euclidean circular fibers, not ellipses. For a point at transverse
distance O(R_p), U_mid-U_a=O(R_p), because both agree on the axis and
have bounded first derivatives there. This argument uses (4.0f);
the original F_a alone would not suffice. Its material first two
parameter jets have the same O(R_p) size by (2.4) and (4.0b).

The middle velocity must be joined to an exact velocity of the literal
rounded mouth. Work first in an inlet frame rotating by O_p(a), or
in the fixed outlet frame. In a straight mouth collar let r be distance
to its line and let e_r and tau be radial and axial unit vectors.
On R_p/2<r<2R_p and |G_w|<c R_p, the independent gradients are
those of G_w and

 G_t=(r^2-R_p^2)/(2R_p).

The endpoint rotation U_rot preserves G_w and r exactly; U_rot=0 at
an outlet. After subtracting U_rot, choose a velocity V_R by

 V_R dot e_r=R_p'(r^2+R_p^2)/(2R_p r),
 V_R dot tau=-(partial_r G_w/partial_tau G_w)(V_R dot e_r),
 V_R dot e_angle=0.                                (4.2)

The derivatives are at fixed endpoint coordinates and include the
actual curved wall. The denominator has its fixed nonzero lower bound.
Thus, with U_face=U_rot+V_R,

 partial_a G_w+U_face dot grad G_w=0,
 partial_a G_t+U_face dot grad G_t=0.                (4.3)

For example partial_a G_t=-R_p'(1+r^2/R_p^2)/2, which proves
the second identity with its required sign and normalization.
These are equations for the UNSCALED defining functions. Therefore
they preserve m_epsilon(G_w,G_t) at the ORIGINAL epsilon=h^2/100
where the two faces are active. Replacing them by mere preservation
of the sharp zero faces would not prove this assertion.

Here is a gluing choice with no epsilon-width cutoff. Take two nested
annular boxes in (r/R_p,G_w/R_p), with fixed inner box containing
r/R_p=1, G_w/R_p=0 and fixed outer box contained in
1/2<r/R_p<2, |G_w/R_p|<c. For small h the whole two-active portion
of the rounded zero set is in the inner box: the compact convolution
has |G_w|+|G_t|<=C epsilon there and epsilon/R_p=O(h).
Use U_face on an open neighborhood of this inner box. Outside it,
every piece of the rounded boundary in the transition region is a
single ORIGINAL zero face. On a tube-only piece blend with U_mid;
both velocities have normal tube speed R_p'. On a wall-only piece
blend with a velocity tangent to G_w=0, such as U_a. Linear
combinations with coefficients summing to one preserve the required
single-face transport equation. Impose tangency also on the ENTIRE
auxiliary fixed wall G_w=0, including its open fluid cap: the weight
of U_mid vanishes on a fixed scaled neighborhood |G_w|<c_0 R_p
there, and only U_face, U_a and the tangent cap extension are blended.
The constant c_0 is fixed and positive. Regions meeting neither the
material boundary nor either auxiliary fixed wall require no equation.
The single-face regions are disjoint from
the smaller two-active box, so a smooth partition with the stated
properties is obtained by fixed cutoffs in the displayed scaled
coordinates. One may enlarge the constants defining the outer box
once to leave nonzero transition margins.

Inside r<R_p/2 replace the apparent 1/r formula by a smooth linear
transverse dilation and its axial correction tangent to G_w=0.
There is no tube wall in this region, and no two-active zero set;
the wall equation is the only constraint there. Use an even radial
cutoff with its transition in r/R_p bounded away from zero.
This preserves the ENTIRE fixed cavity or housing wall, including
the open fluid cap, not just the material part of that wall.

Continue U_mid on |t|<=1 plus a fixed scaled collar along the middle
tube. Outside a slightly larger radius-sized tube neighborhood join
it to U_a, with a cutoff in the squared transverse distance divided
by R_p^2. No material boundary occurs in that outside transition.
At each end all departures from U_mid occur within axial distance
C_end R_p of the endpoint, with C_end fixed by the boxes above.
This constructs one smooth global velocity U_h carrying exactly
the complete literal rounded material, with U_h tangent to both
fixed walls and equal to U_a off the shrinking neighborhoods.
It equals U_mid throughout the middle tubes and in both straight
strips adjoining the artificial cuts below. It fixes the controls
and observer. The map transports the supplied domains; it does
not replace the routes, radius law or smoothing convention.

### P4.4. Low material jets, inverse, and exact cut compatibility

We verify the uniform estimates for a VOLUME map. Pull the difference
velocity into the fixed macroscopic coordinates:

 W_h(a,x)=DM_a(x)^{-1}[U_h(a,M_a(x))-partial_a M_a(x)].
                                                               (4.3a)

Away from the reference tube neighborhoods this is zero. In a fixed
reference interior tubular chart, both physical velocities agree at
the axis. Taylor's formula in its transverse variable therefore
factors their difference by that variable. On the support it has size
O(R_p). At an endpoint M_a sends the fixed endpoint to e_a and is
smooth with bounded jets, so M_a(x)-e_a=O(h) when x is within O(h)
of that endpoint. All endpoint formulas are smooth functions of
these displacements divided by R_p, R_p/h, their parameter jets,
and the fixed wall charts. The ratio R_p/h has positive upper and
lower bounds, with first two parameter derivatives bounded by (2.4).
In particular no derivative of a moving center is divided by h after
this pullback. More explicitly, on a reference endpoint patch write
x=e_0+hX. The pulled difference has the form h W_end(a,h,X),
where W_end and its first parameter derivative and first two X
derivatives are bounded on a fixed scaled box. The rotation and
macroscopic velocities have the same value at e_a; their difference
is factored by M_a(x)-e_a using the integral of its spatial derivative.
The radial term in (4.2) is h times a smooth rational function of
R_p/h and r/h, with r/h bounded away from zero on the annulus.
In the inner core use the smooth linear formula already specified.
Similarly on an interior reference chart x=chi_0(q,hY), equality
on the axis factors the difference by hY; the quotient and its
first parameter and first two Y derivatives are bounded. These
descriptions also apply across the fixed scaled cutoff transitions.
They prove, on the full support, the concrete bounds

 |W_h|+|partial_a W_h|<=C h,
 |DW_h|+|partial_a DW_h|<=C,
 |D^2 W_h|<=C/h.                                    (4.3b)

One spatial derivative of a radius-sized cutoff costs 1/h but
multiplies the O(h) DIFFERENCE velocity. A second costs 1/h^2,
which is why the last line is charged. There is no cutoff multiplying
an h-independent longitudinal discrepancy. Fixed-width macroscopic
cutoffs have already been paid in (4.0g).

Let psi_h solve partial_a psi_h=W_h(a,psi_h), psi_h(0)=id, and put
Xi_h=M_a compose psi_h. From (4.3b), both Dpsi_h and its inverse
are bounded by exp(C|J|). Also

 partial_aa Dpsi_h=[partial_a DW_h+D^2W_h W_h
                              +(DW_h)^2](a,psi_h)Dpsi_h.
                                                               (4.3c)

The possibly large second spatial derivative is multiplied by
W_h=O(h), so every bracket is bounded. The analogous formula for
partial_aa psi_h uses partial_a W_h+DW_h W_h=O(h).
Composition with M_a, using its bounded derivatives through the
necessary spatial orders, now proves

 ||DXi_h||+||(DXi_h)^{-1}||
       +sum_(j=1)^2 ||partial_a^j DXi_h||<=C,
 ||partial_a Xi_h||+||partial_aa Xi_h||<=C.           (4.4)

These are global volume coefficient bounds, uniform on J. The
inverse spatial gradient at the corresponding point is exactly
(DXi_h)^{-1}; its first two material parameter derivatives follow
by differentiating the matrix inverse. Reverse integration gives
the actual global inverse map. This does not assert uniform raw
Eulerian mixed derivatives of Xi_h^{-1} at a fixed physical point
near a translated thin mouth; those are unnecessary for the weak
form and are included in the finite higher costs in P10. The
macroscopic inverse M_a^{-1} itself has the stronger uniform bounds
already proved in P4.2.

Choose the fixed M in P6 larger than 4C_end+4, then decrease h0 so
h max|beta_p|<=1/2 and the cuts q=Mh,1-Mh and adjoining strips of
length 2R_p lie in straight collars outside the endpoint transition.
Their distances from the endpoints are M h ell_p, with ratio to
R_p equal to M/(1+h beta_p). U_h=U_mid on those strips.
Flow uniqueness therefore makes Xi_h EXACTLY (4.1) there and on
the intervening tubes, for identical reference (q,t). The receiver
map is the restriction of this SAME Xi_h to the whole receiver;
there is no independent relabeling on either side of a cut. Values,
conormal densities, area factors and their first two derivatives
thus match in P6. No artificial cut term can be lost by changing
coordinates between the two regions.

Xi_h preserves K0 and C_b as sets and fixes the control neighborhood.
On each outer cap and on the adjoining part of Gamma=partial C_b,
its velocity and acceleration are O(h): the macro map fixes the
outlet, its fixed-wall velocity is zero, and (4.3b) has size O(h).
The same conclusion holds with any harmless endpoint frame spin,
whose value at distance O(h) from the fixed center is O(h).
All supports, partitions and constants were fixed for the entire J.
No parameter interval shrinks with h.

### P4.5. Moving modes, moments and the pulled full form

On K0 the pulled mode and moment are

 s_j(a,x)=phi_j(Xi_h(a,x)),
 L_i(a)z=integral_K0 phi_i(Xi_h(a,x)) z(x) J_Xi(a,x) dx.          (4.5)

Their support is the same K0, but their densities are NOT fixed. In
particular

 partial_a(phi_i compose Xi_h J_Xi)
   =[grad phi_i(Xi_h) dot Xi_a]J_Xi+phi_i(Xi_h)J_Xi,a,
 partial_aa(phi_i compose Xi_h J_Xi)
   =[D^2phi_i(Xi_h)[Xi_a,Xi_a]+grad phi_i(Xi_h) dot Xi_aa]J_Xi
      +2[grad phi_i(Xi_h) dot Xi_a]J_Xi,a
      +phi_i(Xi_h)J_Xi,aa.                          (4.6)

The bounds (4.4) control these densities and the H1 norms of s_j
through order two. On partial K0 the identity phi_j compose Xi_h=0
holds for every a; hence both its parameter derivatives have zero
trace as well. Zero extension is therefore H1 at these orders.
The modes generally have order-one derivatives; the longitudinal
extension adds further such terms rather than eliminating them.
Change of variables on the ENTIRE K0 gives exactly

 L_i s_j=delta_ij,
 L_i' s_j+L_i s_j'=0,
 L_i''s_j+2L_i's_j'+L_i s_j''=0.                    (4.7)

Pull the complete physical form by Theta=T_u compose Xi_h. With
F=DTheta its volume coefficients are det(F)F^{-1}F^{-t} and det(F).
The full sphere DtN and original plane load are unchanged because
the map is identity near that sphere. Formula (4.4), the protected
fixed smooth controls and

 (F^{-1})'=-F^{-1}F'F^{-1},
 (det F)'=det(F) tr(F^{-1}F')

and their second derivatives give uniform operator bounds for B,
B_a,B_aa and the moment jets on the common H1 space. Xi_h is
identity on the control support, so the fixed-u control residual
in P5 is still independent of a. Parameter and control derivatives
are kept separately until composition with the actual six-root
branch. These conclusions, with the exact cut charts just proved,
are the inputs to P5-P8 below.
