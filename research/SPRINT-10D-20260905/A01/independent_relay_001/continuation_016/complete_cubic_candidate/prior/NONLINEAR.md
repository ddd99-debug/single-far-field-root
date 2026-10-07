# The first nonlinear compatibility problem and a scoped repair

This continues the exact all-degree first derivative in `PROOF.md`. It fixes
the forced first derivative constructed there, with other homogeneous sectors
initially zero. Statements here are author claims pending the controller's
separate verification. The original endpoint is not resolved.

# Proposition 7: exact second-order equations, including the poles

## statement and hypotheses

Keep the notation and solution of Theorem 6. Suppose a twice differentiable
real-wall equal-data family exists for the affine illumination
I_epsilon=(1-epsilon)U0+epsilon p, and expand

    U_epsilon=U0+epsilon W+epsilon^2 Z/2+o(epsilon^2),
    r_epsilon=r+epsilon H_r+epsilon^2 K_r/2+o(epsilon^2).

The field Z must be outgoing. Set F=W+U0=p+s1, and L_r=K_r-2H_r.
At both r=a,b it must satisfy

    Z+2H_r partial_r F+H_r^2 j1''(r) q=-A_r q L_r,        (N)

where L_r is real and smooth. Write

    F=u+v exp(2i phi),  partial_r F=U+V exp(2i phi),
    H_r=h exp(-i phi)+conjugate(h)exp(i phi),
    h=-u/(A_r rho),  v=conjugate(u) at the wall.

It is sufficient to seek Z in azimuthal modes -1,1,3. Its necessary real-wall
conditions are

    z3-conjugate(z_minus1)=2 conjugate(h)(conjugate(U)-V),  (N13)
    Im z1=g_r(t),
    g_r=2 Im[partial_r(u v)]/(A_r rho).                   (N1)

Here u,v in partial_r(uv) are differentiated before restricting to the wall.
The boundary values of g_r are smooth m=1 scalar amplitudes: g_r=rho times
a smooth function of t. Every solution of (N1),(N13) with the indicated
smooth spherical mode behavior makes the quotient defining L_r in (N)
smooth at the poles as well as real.

## proof

Twice differentiating the zero wall trace gives
Z+2H_r partial_r W+H_r^2 j1''q=-A_r q K_r.
Since partial_r W=partial_r F-A_r q on the wall, this is (N).
The radial ODE at j1(r)=0 gives j1''=-2A_r/r, a real number.
The term H_r^2 j1''q divided by q is real and hence drops out of the
phase conditions. In the remaining terms, pairing modes -1 and 3 gives
(N13); taking the imaginary part of the m=1 coefficient gives

    Im z1=-2 Im[conjugate(h)U+hV]
          =2 Im[vU+uV]/(A_r rho),

which proves (N1). The factors u and v at either wall each contain rho^2,
so g_r/rho is smooth; the normal derivatives U and V are also smooth,
and V contains rho^2.

More explicitly, put B=Z+2H partial_r F+H^2j1''q. Its m=3 amplitude is
rho^3 times a smooth t function, as is required for a smooth m=3 field.
Equation (N13) makes B_minus1=conjugate(B3), so this coefficient has the
extra rho^3 factor, beyond the ordinary rho factor of an m=-1 field.
Thus B_minus1/q has the required rho^2 exp(-2i phi) smooth behavior.
The m=3 quotient similarly has rho^2 exp(2i phi). The m=1 quotient is a
smooth real axisymmetric function by (N1). These facts prove full pole
removability, rather than merely a phase identity away from the axis.

# Lemma 8: the scalar m=1 system separates an exact resonance from the tail

## statement

Let R_l(t)=rho P_l'(t), l>=1, with no Condon sign. Expand

    g_r(t)=sum_{l>=1}g_(r,l)R_l(t),   g_(r,l) real,
    z1(r,t)=sum_{l>=1}a_l h_l(r)R_l(t).

The degree-one solvability condition is

    b^2 A_b g_(b,1)=a^2 A_a g_(a,1).                     (COMP1)

It holds exactly for the first derivative of Theorem 6. For l>=2, define

    D_l=y_l(a)j_l(b)-y_l(b)j_l(a),
    r_l=[g_(a,l)j_l(b)-g_(b,l)j_l(a)]/D_l,
    s_l=[y_l(a)g_(b,l)-y_l(b)g_(a,l)]/D_l.                (RS)

Then D_l is nonzero and the unique modewise outgoing coefficient is
a_l=r_l+i s_l. The sequence r_l h_l(a) is rapidly decreasing.
Consequently (N1) has a smooth outgoing solution if and only if

    for every M>=0,
    sum_{l>=2}(1+l)^M |h_l(a)|
       *|y_l(a)g_(b,l)-y_l(b)g_(a,l)|/|D_l|<infinity.    (QTAIL)

The free degree-one imaginary coefficient does not affect this criterion.

## proof

For real r, Im[(r_l+i s_l)h_l]=r_l y_l+s_l j_l.
The two wall equations are a real two-by-two system, whose solution is
(RS). At l=1 both j1 values vanish. The Wronskian at a root is
-A_r y1(r)=1/r^2, so consistency of the two remaining equations is
(COMP1); Re a1=-a^2 A_a g_(a,1), while Im a1 is free.

To show D_l is nonzero for l>=2, consider z(r)=r j1(r) on (a,b).
It has no interior zero and solves -z''+2z/r^2=z. For any compactly
supported smooth f, integration by parts gives

    integral_a^b (|f'|^2+(2/r^2-1)|f|^2)
      =integral_a^b z^2 |(f/z)'|^2>=0.

By density the inequality holds for H1_0(a,b). Replacing 2 by l(l+1)
strictly increases the quadratic form, by at least
[l(l+1)-2]b^-2 ||f||^2. Thus no nonzero l>=2 radial solution at energy
one has zero endpoint values. Such a solution would exist if D_l=0.

For completeness, (COMP1) is not an unexplained favorable residual.
On the shell, F and U0 solve Helmholtz and F=-A_r q H on the walls.
The scalar source has

    Im[conjugate(q)H partial_r F]
      =-Im[conjugate(F)partial_r F]/A_r.

Let sigma_b=1 and sigma_a=-1. Green's identity gives
sum_r sigma_r r^2 Im integral_(S2) conjugate(F)partial_r F=0,
since the shell integral of |gradient F|^2-|F|^2 is real. The azimuthal
average of Im[conjugate(q)H partial_r F] is -rho g_r/2.
Orthogonality of the R_l, in particular R1=rho, turns
this exact flux identity into (COMP1). All integrations are on the smooth
fixed shell, and all series converge with derivatives by Theorem 6.

It remains to separate a true tail issue from a spurious one. For large l,
(JB) and its first-term alternating-series lower bound give

    j_l(r) >= (1/2)r^l/(2l+1)!!, r=a,b,
    |j_l(a)/j_l(b)|<=4(a/b)^l.

Also (HB),(E) give |y_l(r)| comparable to |h_l(r)|. Hence
|y_l(b)j_l(a)/(y_l(a)j_l(b))| tends to zero geometrically, and for all
sufficiently large l

    |D_l| >= (1/2)|y_l(a)j_l(b)|
            >= (1/4)|h_l(a)j_l(b)|.

The formula for r_l now implies

    |r_l h_l(a)|<=4|g_(a,l)|+16(a/b)^l |g_(b,l)|.

These are rapid sequences because the wall sources are smooth. The
finitely many remaining degrees do not matter. Finally
|a_l|=(r_l^2+s_l^2)^(1/2) for real r_l,s_l, so the full outgoing trace
is rapid exactly when the weighted s_l sequence is rapid. This is (QTAIL).

# Lemma 8a: an exact analytic-data counterexample to a sufficiency shortcut

## statement

There are real analytic auxiliary scalar wall data g_a,g_b satisfying
(COMP1) for which (N1) has no smooth outgoing solution, even though every
individual degree is solvable. These auxiliary data are not asserted to
equal the actual quadratic sources in (N1).

## proof

Fix s=1/2 and take

    g_a=0,
    g_b=rho[s(1-2st+s^2)^(-3/2)-s]
       =sum_{l>=2}s^l R_l(t).

The Legendre generating function follows by substituting its power series
into the Legendre recurrence; differentiation in t gives this identity.
The displayed functions times exp(i phi) are real analytic on the sphere,
and their degree-one coefficients vanish. Thus (COMP1) holds exactly.
Formula (RS) gives

    a_l h_l(a)=-s^l |h_l(a)|^2/D_l, l>=2.

The upper bounds (HB),(JB) show, for large l,
|D_l|<=C |h_l(a)| b^l/(2l+1)!! with fixed C. The lower bound (HB) then gives

    |a_l h_l(a)| >= C^-1 s^l
       (2l-1)!!(2l+1)!!/[a^(l+1)b^l].

Each double factorial dominates the corresponding ordinary factorial, so
this grows faster than every polynomial. It violates (QTAIL), indeed the
polynomial growth necessary for distributional angular traces. This proves
that even analytic forcing plus exact resonance compatibility is insufficient.
It does not decide (QTAIL) for the actual source from Theorem 6.

# Actual nonlinear countertest

`second_order_diagnostics.py` forms the actual quadratic sources from the
first derivative. It retains 480 Decimal digits, computes Legendre
polynomial products, and projects the source using exact polynomial
identities before the Decimal evaluation. Its source relation at each wall
uses the exact identity u=conjugate(v); finite mismatch is separately logged.
The runs at N=40,60,80 are retained in
`logs/relay001/continuation_016_all_mode/second_order_diagnostics_N40_60_80.json`;
the later N=100,120 runs are in `second_order_diagnostics.json` there.
These are rounded exploratory computations, not interval certificates.

For N=120 the necessary inner outgoing coefficient magnitudes are:

| l | Magnitude of a_l h_l(a), rounded |
|---|---:|
| 20 | 7.1502708185e14 |
| 40 | 2.5249724166e41 |
| 60 | 8.9992974297e70 |
| 80 | 3.6339874408e102 |
| 100 | 8.0110911370e135 |

N=100 and N=120 agree in the printed 30-digit degree-80 trace. At degree
100 their relative difference is about 1.8e-10. The N=120 degree-one
compatibility residual is about 1.66e-98; the finite outer-wall mismatch
is about 7.91e-100. The tiny resonance residual does not cancel the large
higher-degree trace. The r_l contribution is small; it is s_l h_l(a) that
dominates these values. For example at l=100 the computed s_l is about
9.2884685608e14, whereas r_l is about 1.1857675932e-183.

These data identify a concrete obstruction candidate, but they do not
prove failure of (QTAIL): any finite collection of large coefficients is
consistent with rapid eventual decay. There is no claimed infinite-growth
theorem, no claimed nonlinear no-go theorem, and no original counterpair.

# Proposition 9: the radial kernel does not alter this high-degree countertest

## statement

One unforced first-order kernel, at fixed auxiliary seed illumination, is

    F_rad=i tau h1(r)q,  H_rad,r=tau y1(r)/A_r, tau real.

Adding it to the constructed first derivative changes the scalar m=1
quadratic source only in degree one. It cannot cancel any l>=2 term in
(QTAIL). This statement does not classify other homogeneous sectors.

## proof

At either root, F_rad=-tau y1(r)q=-A_r q H_rad,r; it is outgoing.
Products of its m=1 field or m=0 height with the forced m=0,2 field or
m=±1 heights have azimuthal modes 0 or 2. They do not contribute to m=1.
The pure radial product contributes

    -2 Im[H_rad partial_r(i tau h1)]rho
       =-2 tau^2 y1(r)rho,

using j1'=A_r. This is solely R1=rho. The real radial Hessian term
divided by q remains real and cannot change the phase criterion.

# Proposition 10: an explicit entire-illumination repair of the scalar block

## statement and scope

For the particular first derivative of Theorem 6, all the quadratic source
coefficients g_(a,l),g_(b,l) obey a bound C K^l/l! after adjusting fixed C,K.
Define r_l,s_l by (RS), set s1=0, and use the compatible degree-one value
of r1. The regular field

    J(r,theta,phi)=i sum_{l>=2}s_l j_l(r)R_l(t)exp(i phi)  (J)

is an entire Helmholtz solution. The field

    Z1_repaired=J+sum_{l>=1}r_l h_l(r)R_l(t)exp(i phi)     (ZR)

has a smooth outgoing scattered part and satisfies the scalar condition
(N1) at both walls. This is an actual all-degree repair of that block if
the auxiliary illumination path is explicitly changed to

    I_tilde_epsilon=(1-epsilon)U0+epsilon p
                      +epsilon^2(1-epsilon)J/2.          (IP)

This path retains I_tilde_0=U0, I_tilde_0'=p-U0 and I_tilde_1=p, but has
I_tilde_0''=J. It changes the affine interpolation. It does not solve the
remaining second-order block, integrate zero walls, or construct an
epsilon=1 physical equal-data pair. No outgoing field is being substituted
for the incoming part of J.

## proof

The proof of Lemma 4 gives more than rapidity: its forcing is bounded by
an exponential in l divided by (2l-3)!!. The off-diagonal bounds are
superfactorial. The bounded solution's own recurrence therefore gives
|x_l|<=C K^l/l! after absorbing polynomial factors into K. Formula (C)
gives the same form for c_l h_l(a). Radial derivatives add only polynomial
factors. The corresponding estimates hold on the outer wall by (HB).

The elementary recurrence for P_l implies
|P_l(z)|<=[2(1+|z|)]^l; Cauchy's estimate on a circle of radius one
gives analogous bounds for each fixed derivative. Summing the factorial
coefficient bounds proves that u,v,U,V, and v/(1-t^2) on the walls
extend to entire functions of t with bounds C exp(T|t|), after enlarging
constants to absorb polynomial factors. Products preserve this property.
Complex conjugation of a real-axis analytic function here means conjugating
its Taylor coefficients, also an entire function with the same bound.
Thus g_r/rho is entire of finite exponential type, by the expression in (N1).

Here is a direct coefficient bound to avoid invoking a Paley-Wiener theorem.
Let B(t) be an entire antiderivative of g_r/rho. It has a bound
C exp(T|t|) with enlarged constants. Cauchy's derivative estimate on a
circle of radius l/max(T,1), and l!<=l^l, bounds |B^(l)(t)| on [-1,1]
by C K^l. Rodrigues' formula and integration by parts then bound the
Legendre coefficient b_l of B by C(2l+1)K^l/(2^l l!). Differentiation
shows g_(r,l)=b_l for l>=1, proving the stated factorial estimate.

The determinant bound in Lemma 8 and the lower j bound show

    |s_l|<=C [|g_(b,l)|+(a/b)^(l+1)|g_(a,l)|]/|j_l(b)|

for large l, with harmless fixed constants. Since
(2l+1)!!/l!<=(2l+1)2^l, the factorial estimate implies |s_l|<=C K1^l
after enlarging K1. The regular j series now proves uniform convergence
of (J), with all derivatives, on every bounded set. The origin is removable:
r^l R_l(t)exp(i phi) is a homogeneous harmonic polynomial, and j_l(r)/r^l
is an entire power series in r^2. Thus J is entire and solves Helmholtz.

Lemma 8 already proved that r_l h_l(a) is rapid, so the scattered part
in (ZR) is a genuine smooth outgoing field. Its imaginary wall coefficient
is r_l y_l+s_l j_l, exactly g_(r,l). The compatible l=1 component is
handled by r1 with s1=0. Finally twice differentiating the added term in
(IP) at zero gives J. It vanishes at epsilon=1. This proves precisely
the scoped repair claimed, with its incident-field change explicit.

# The remaining coupled block, written exactly

To retain the rest of the nonlinear problem, put T_l=rho^3 P_l''' for l>=3.
The exact identity

    T_l=-(l-1)(l-2)R_l
          +4 sum_{j<=l-2, l-j even}(2j+1)R_j              (L13)

follows by differentiating the telescoped Legendre identity and combining
it with the differentiated Legendre ODE. Write
z3=sum E_l h_l T_l, z_minus1=sum D_l^out h_l R_l, and expand the right
side of (N13) as sum S_(r,j)R_j. Then at both radii

    -(j-1)(j-2)E_j h_j(r)
       +4(2j+1)sum_{l>=j+2, l-j even}E_l h_l(r)
       -conjugate(D_j^out)conjugate(h_j(r))=S_(r,j), j>=1,
    E1=E2=0.                                            (M13)

This has the same tail-sum structure as (M), with shifted coefficient
kappa_j=(j-1)(j-2)/[4(2j+1)] and with a quadratic two-wall forcing.
Its smoothness, its low-mode conditions, and compatibility with full (N)
must be proved separately. The J repair changes only the scalar block,
so (M13) is unchanged by that repair at this order.

# First open arrow, limitations, and reproduction

For the selected original affine path and its constructed forced first
derivative, the one first open arrow is:

    The exact quadratic sources g_a,g_b satisfy (QTAIL).

The numerical countertest does not decide this arrow. The radial-kernel
repair does not change it. The explicit J repair changes the interpolation
and solves only its scalar second-order block. None of these statements
rules out other derivatives, other seeds, non-differentiable routes, or
arbitrary original equal-data pairs.

Reproduce the diagnostic with the permitted installed interpreter:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_all_mode/second_order_diagnostics.py 100,120 100

Its default output is the current lane's changing diagnostic log. Preserve
an existing log before rerunning with different arguments. The retained
scripts and raw outputs specify all normalizations and phases. No external
paper theorem is used in these nonlinear reductions or the scalar repair.
