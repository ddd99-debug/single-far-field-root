### P10.1. Explicitly charged geometry after the repaired transport

The uniform bounds in P4 concern one spatial derivative and two
material parameter derivatives. They do not bound the second spatial
derivative of the ambient velocity uniformly. This distinction is
required even though the field is observed on a separated fixed annulus.

For any fixed integer j>=1, differentiating the scaled formulas in
P4.3-P4.4 gives

 ||D^j W_h||<=C_j h^(1-j),
 ||U_h||C^j<=C_j(1+h^(1-j)).                         (10.3)

Every cutoff here has radius-sized width, the amplitude is O(h), and
the fixed-width M_a factors have bounded derivatives of every required
order. These are sufficient upper bounds for the constructed transport.
In particular its ambient C2 velocity is charged by C_2(1+h^-1).
They are not lower bounds for all possible identifications of the same
physical domains. In a mouth formula (4.2) the more specific contribution
is C_j |R_p'| R_p^(-j); the extra fractional-label transition and frame
terms are retained in C_j h^(1-j). The route/radius/row derivatives in
these constants are precisely (2.1)-(2.4), not length-preserving data.

The differentiated flow equation has highest term DU_h D^j Xi_h and
remaining terms D^l U_h times products of lower spatial derivatives
whose orders sum to j. Induction with Gronwall and (10.3) gives

 ||D^j Xi_h||+||D^j Xi_h^{-1}||<=C_j(1+h^(1-j)).       (10.4)

For j=1 use the independent uniform bounds (4.4). For j>=2 each
remaining product has worst h power h^(1-j): if l factors have
orders r_1,...,r_l, their product costs at most h^(l-j), and
D^l U_h costs h^(1-l). Reverse-time integration proves the inverse
bound. Parameter derivatives at fixed physical points of the inverse,
or further mixed derivatives, are obtained from the exact chain rule;
their finite negative powers of h are charged, with no additional
uniform claim. Composing with T_(u_h) retains these statements:
the supports are protected and its first two parameter jets are
O(h^3) by P5. Its higher parameter costs use the full root recurrence.
For an ambient path starting at the ACTUAL tuned initial body use
T_(u_h(a)) compose Xi_h(a) compose T_(u_h(0))^(-1).
The final factor is fixed in a and is charged by the same protected
control-map bounds. Thus the cost statements cover actual initial-to-
current body maps, as well as the untuned reference used by the saddle.

There is a separate scalar-normal cost on the ACTUAL rounded wall.
Write nu for its material-to-fluid normal and v_n=U_h dot nu, with
the tuning contribution added on its protected support. Derivatives
of the fixed convolution satisfy |D^r m_epsilon|<=C_r epsilon^(1-r).
The original defining-function gradients have the positive angle
margin, hence the rounded defining function has |grad F|>=c>0
on its zero set. The tube functions' r-th spatial derivatives cost
at most C_r R_p^(1-r) in their relevant annuli; these costs are no
larger than C_r epsilon^(1-r) for small h. Differentiating
nu=-grad F/|grad F|, projecting tangentially, and differentiating
the projection at each step gives

 ||nabla_surface^j nu||<=C_j epsilon^(-j),
 ||v_n||C^j(surface)<=C_j(1+epsilon^(-j))
                    =C_j(1+h^(-2j)), j=0,1,2,... .  (10.5)

In the last bound each differentiated velocity factor is paid by
(10.3), and every remaining derivative of the normal or tangential
projection is paid by epsilon^(-1). These are conservative upper
bounds in the intrinsic current metric, not sharp lower bounds.
Thus scalar-normal C2 is explicitly allowed to cost h^-4 even while
the material low jets in P4 are bounded. Formula (10.2) and its first
two material derivatives give bounded pulled normal vectors and area
ratios; they do not replace (10.5) by a uniform intrinsic C2 bound.

Cumulative path costs integrate these actual bounds over the specified
parameter interval. A supplied geometry allowance B must be compared
at the SAME initially selected n,h and traverse length, for example
by the sufficient ambient test C_2 |a|(1+h^-1)<=B when that is the
chosen norm. The observation condition S9 alone does not imply this
test, or a scalar-normal allowance using (10.5). The proof does not
assert a useful joint accuracy/geometry-budget intersection. A large
sufficient upper bound is not a physical obstruction or a lower bound.

All higher full-field estimates still contain the appropriate complete
inverse (10.1), finite boundary charts and root/normal/area derivatives.
No geometry bound is inferred from the separated source C2 bound, and
no separated source bound is inferred from the full resonant inverse.
