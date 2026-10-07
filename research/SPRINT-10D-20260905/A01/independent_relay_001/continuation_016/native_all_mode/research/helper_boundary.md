# Boundary and second-order analysis of the degree-one seed

RH_MODE=RETHLAS_ONLY. Requested role: gpt-6-astra / ultra; effective backend
identity is not independently certified. Allowed history: the original
continuation task, matching staged references, and this continuation lane.
This is an author-side bounded helper, not the controller's independent audit.

The new substantive result is an exact reduction of the first nonlinear
condition to an outgoing azimuthal-order-one scalar problem and an
outgoing/conjugate order-minus-one/order-three problem. An apparent scalar
resonance condition is automatic, but rapidity in the scalar problem is not.
Actual rounded diagnostics give very large, cutoff-stable scalar outgoing
traces. They do not prove infinite growth or disprove the original problem.

## Inputs, dependencies, and scope

The authoritative input was read before the references and an independent
assessment was appended to native memory. The matching `PROOF.md`,
`SCOPED_STATEMENT.md`, `spectral_diagnostics.py`, and `COMPUTATION_RAW.json`
were inspected. The proof's complete degree-one seed and equations
(T), (C), (L), (M), (REC), (R) were checked algebraically here.

The seed is dimensionless, with the prescribed physical coordinates related
by r=k|x|. Let a,b be the first two positive zeros of j_1, and put

    t=cos(theta), rho=sqrt(1-t^2), q=rho exp(i phi),
    U0(r,theta,phi)=j_1(r)q,  A_r=j_1'(r),  r in {a,b}.

The incident interpolation remains exactly
I_epsilon=(1-epsilon)U0+epsilon p. Only epsilon=1 gives the original
coefficient-one plane wave. No incident field is changed in the calculations
below. Dimensionless wall heights must be divided by k physically.

Dependencies used in the new derivations are Taylor's formula, integration
by parts for smooth functions, the Legendre ODE and its three-term recurrence,
and the spherical Bessel ODE/normalizations explicitly given in the staged
proof. No retrieved external theorem is used as a black box. Exact theorem
search was called for the coupled system and the second-order compatibility.
It returned no theorem solving the coupled problem. A related exterior
radiation-flux inequality in arXiv:1605.06626, Lemma 2.8 has a different domain
and conclusion from the elementary bounded-shell identity needed here; it
is not an imported dependency. The web search likewise supplies no premise.

All nonlinear statements below are conditional on a smooth solution of the
first-order all-mode problem. This helper does not duplicate the lead's
linear tridiagonal construction or its certificate.

## 1. Exact first-order boundary interpretation

Suppose a C1 family has radial walls r+epsilon H_r+o(epsilon), with H_r
real and smooth, and a common field derivative

    W=p-U0+s1.

Taylor expansion of the zero trace gives W=-A_r q H_r on both walls. For
the selected sector write

    F=W+U0=u(r,t)+v(r,t) exp(2i phi),
    u=p+outgoing m=0,   v exp(2i phi)=outgoing m=2.

Since U0 vanishes on the two walls, their exact condition is

    v(r,t)=conjugate(u(r,t)),  r=a,b.                    (B1)

If v exp(2i phi) is smooth, v=rho^2 V0(t) with V0 smooth on [-1,1].
Consequently u=rho^2 conjugate(V0) on the walls and

    H_r=h_r exp(-i phi)+conjugate(h_r) exp(i phi),
    h_r=-u/(A_r rho)=-rho conjugate(V0)/A_r.             (B2)

This is a smooth real function on the sphere. In local coordinates
x=rho cos(phi), y=rho sin(phi), both summands are smooth multiples of
x-iy and x+iy. It vanishes at both poles. Thus exact smooth m=2 matching
does justify the polar division; approximate matching alone does not.

For another useful formulation, let P_m denote outgoing propagation from
r=a to r=b in azimuthal order m. In the associated-Legendre basis it has
eigenvalues h_l(b)/h_l(a). If f=u(a)=conjugate(v(a)), then

    (P_0-conjugate(P_2))f=P_0 p(a)-p(b).                (B3)

The conjugated propagation acts on the same scalar amplitude f using the
order-two basis. Equation (B3) preserves the incoming/outgoing distinction.
Its propagation eigenvalues decay geometrically in l, so an ordinary
unweighted Fredholm or implicit-function theorem cannot be asserted from
this reformulation alone.

## 2. Exact second-order Taylor equation in the original parameter

Assume the stronger C2 expansion

    U_epsilon=U0+epsilon W+(epsilon^2/2)Z+o(epsilon^2),
    R_{r,epsilon}=r+epsilon H_r+(epsilon^2/2)K_r+o(epsilon^2),

with real smooth H_r,K_r and smooth differentiated traces. Because the
incident interpolation is affine in epsilon, Z must be purely outgoing.
The second derivative of the zero boundary condition is

    Z+2H_r partial_r W+H_r^2 j_1''(r)q=-A_r q K_r.    (B4)

The radial ODE gives j_1''(r)=-2A_r/r at a zero of j_1. Since W=F-U0,
set L_r=K_r-2H_r. This is an algebraic change of the unknown height, not a
change of the parameter or incident field. Equation (B4) becomes

    Z+2H_r partial_r F+H_r^2 j_1''(r)q=-A_r q L_r.    (B5)

Away from the poles it implies

    Im[conjugate(q)(Z+2H_r partial_r F)]=0.            (B6)

The term H_r^2 j_1''(r)|q|^2 is real and drops out. To recover a real
smooth L_r one also needs smooth division by q at the poles.

## 3. The three second-order azimuthal sectors and polar recovery

Write, on either wall,

    partial_r F=U+V exp(2i phi),
    H=h exp(-i phi)+conjugate(h) exp(i phi),
    Z=z_-1 exp(-i phi)+z_1 exp(i phi)+z_3 exp(3i phi).

The inhomogeneous second-order source has only these three sectors.
Homogeneous sectors can be zero for this selected continuation. Direct
multiplication shows that (B5) has a real L exactly when

    z_3-conjugate(z_-1)
       =2 conjugate(h)(conjugate(U)-V),               (B7)

    Im z_1=-2 Im(conjugate(h)U+hV)=:g_r(t),           (B8)

at r=a and r=b, with the regularity conditions described next.
The radial H^2 term gives conjugate outer coefficients and a real central
coefficient and therefore cancels out of both (B7) and (B8).

More explicitly, put

    E_-1=z_-1+2hU+j_1''(r)rho h^2,
    E_1 =z_1+2(conjugate(h)U+hV)+2j_1''(r)rho |h|^2,
    E_3 =z_3+2conjugate(h)V+j_1''(r)rho conjugate(h)^2.

Then (B7) says E_3=conjugate(E_-1), and (B8) says E_1 is real.
Smooth azimuthal sectors have the forms

    z_-1=rho f_-1(t),  z_1=rho f_1(t),
    z_3=rho^3 f_3(t),  h=rho h0(t),  V=rho^2 V0(t).

Thus E_3 is rho^3 times a smooth function. Exact equality (B7) forces the
same order-three vanishing of E_-1, including cancellation of its potentially
order-one term. Consequently

    L_r=ell_-2 exp(-2i phi)+ell_0+conjugate(ell_-2)exp(2i phi),
    ell_-2=-E_-1/(A_r rho),   ell_0=-E_1/(A_r rho)

is smooth and real, with ell_-2=rho^2 times a smooth function. This proves
that (B7),(B8), together with smooth outgoing sector fields, include the
second-order polar degeneracy correctly. Checking values only at the
poles would miss the order-one cancellation in E_-1.

## 4. The exact outgoing m=1 scalar test

Since u=conjugate(v) on either wall, (B2) converts (B8) into

    g_r(t)=2 Im[v partial_r u+u partial_r v]/(A_r rho)
          =2 Im[partial_r(uv)]/(A_r rho).             (B9)

The numerator vanishes to order rho^2, so g_r exp(i phi) is smooth.
Use the real order-one basis

    R_l(t)=rho P_l'(t),  l>=1,
    g_r=sum_(l>=1) g_{r,l} R_l,   g_{r,l} real,
    z_1(r,t)=sum_(l>=1) a_l h_l(r) R_l(t).

There is no Condon-Shortley sign in this definition of R_l. Put
a_l=x_l+i y_l^*, where y_l^* here is a coefficient and y_l(r) below is
the real spherical Neumann function. Equation (B8) is exactly

    x_l y_l(a)+y_l^* j_l(a)=g_{a,l},
    x_l y_l(b)+y_l^* j_l(b)=g_{b,l}.                  (B10)

For l>=2 define

    D_l=y_l(a)j_l(b)-y_l(b)j_l(a).

Then

    a_l = [g_{a,l}j_l(b)-g_{b,l}j_l(a)
            +i(y_l(a)g_{b,l}-y_l(b)g_{a,l})]/D_l.   (B11)

D_l is nonzero: if it vanished, a nonzero separated radial degree-l
solution would vanish on both walls. The l=1 shell radial ground state
rj_1(r) has eigenvalue 1 and no interior zero; increasing the potential
from 2/r^2 to l(l+1)/r^2 gives every l>=2 radial Rayleigh quotient strictly
above 1. One may verify the ground-state claim directly from

    integral(|f'|^2+(2/r^2-1)|f|^2)
      = integral (rj_1)^2 |(f/(rj_1))'|^2

for compact tests, followed by density. Hence degree l>=2 has no such
Dirichlet solution. This reproduces the exact scope of the seed argument.

For l=1, j_1(a)=j_1(b)=0. Therefore the necessary and sufficient finite
resonance condition is

    g_{a,1}/y_1(a)=g_{b,1}/y_1(b),
    equivalently a^2 A_a g_{a,1}=b^2 A_b g_{b,1}.     (B12)

Here the Wronskian gives y_1(r)=-1/(r^2 A_r) at the roots. The real part
of a_1 is then fixed; its imaginary part is free.

The full scalar smooth-outgoing condition still is

    for every M>=0,
    sum_(l>=2) (1+l)^M |a_l h_l(a)| < infinity.       (B13)

For smooth boundary amplitudes, these coefficients are rapidly decreasing
up to the polynomial normalization of R_l; hence (B13) is necessary. It is
also sufficient for the series and all angular/radial derivatives to
converge smoothly at r=a and on compact exterior annuli. The fixed-radius
radial derivative multipliers grow only polynomially in l. Thus (B11),
(B12), and (B13) give an exact conditional scalar criterion. A large finite
coefficient does not contradict (B13); an infinite tail statement is needed.

## 5. The scalar resonance is automatic for an exact first-order field

Let Omega={a<r<b} and sigma_b=+1,sigma_a=-1. Integration by parts gives

    sum_r sigma_r r^2 integral_(S2) conjugate(F) partial_r F
       =integral_Omega (|grad F|^2-|F|^2),

which is real. On a wall F=-A_r q H_r, so

    sum_r sigma_r r^2 A_r
       Im integral_(S2) conjugate(q)H_r partial_r F=0. (B14)

The azimuthal integral of the expression inside Im is
2pi integral_(-1)^1 rho(conjugate(h)U+hV)dt. By (B8), this equals
-pi integral rho g_r dt after taking imaginary parts. Orthogonality gives
integral rho g_r=(4/3)g_{r,1}. Equation (B14) is therefore exactly (B12).

This is an exact conservation identity. It says nothing about the high
degrees in (B11). In particular, satisfying (B12) is not sufficient for a
smooth outgoing z_1.

## 6. An exact counterexample to that sufficiency shortcut

This subsection concerns arbitrary auxiliary scalar data g_a,g_b, not the
actual quadratic source (B9). It demonstrates why (B13) cannot be skipped.
Take s=1/2 and

    g_a=0,
    g_b=rho[s(1-2st+s^2)^(-3/2)-s]
       =sum_(l>=2) s^l R_l(t).                       (B15)

The generating function follows from the Legendre recurrence and its value
at s=0, and differentiating it in t gives the displayed expansion. The
sphere field g_b exp(i phi)=q times the displayed analytic function is
real analytic on the real sphere. There is no degree-one coefficient, so
(B12) holds exactly.

The unique l>=2 outgoing trace forced by (B10) is

    a_l h_l(a)=-s^l |h_l(a)|^2/D_l.                  (B16)

For a fixed positive r, direct estimates of the stated Bessel formulas give

    j_l(r)=r^l/(2l+1)!! (1+O(1/l)),
    y_l(r)=-(2l-1)!!/r^(l+1) (1+O(1/l)).            (B17)

For completeness the first estimate follows by bounding all nonconstant
terms of the j_l series by exp(r^2/[2(2l+3)])-1. For the second, reverse
the finite outgoing-Hankel sum to write

    h_l(r)=-i (2l-1)!! r^(-l-1) exp(ir)
              sum_(s=0)^l alpha_{l,s}(-ir)^s/s!,
    alpha_{l,s}=product_(u=0)^(s-1) 2(l-u)/(2l-u).

The numbers alpha lie in [0,1] and
1-alpha_{l,s} <= s(s-1)/(2l). Comparing the finite sum to exp(-ir) and
bounding its tail by the exponential series proves a relative O(1/l)
bound. Taking the imaginary part gives the y_l estimate. This is an
elementary derivation, not an external asymptotic premise.

Since b>a, the first term y_l(a)j_l(b) dominates D_l and (B16) has size

    (1+o(1)) s^l
      (2l-1)!!(2l+1)!!/[a^(l+1)b^l].               (B18)

Both double factorials exceed the corresponding factorials, so this grows
faster than every polynomial in l. It cannot be the harmonic coefficient
sequence of a distribution, much less a smooth outgoing trace. Thus smooth,
even analytic, two-wall imaginary data and exact scalar resonance
compatibility do not imply a smooth outgoing solution. This refutes only
that shortcut; it is not a counterexample to the original obstacle problem.

## 7. The m=-1,m=3 block is a shifted all-mode system

Define T_l=rho^3 P_l''' for l>=3. The exact polynomial identity is

    T_l=-(l-1)(l-2)R_l
          +4 sum_(j<=l-2,l-j even) (2j+1)R_j.       (B19)

Indeed tP_l'-lP_l=sum_(j<=l-2,l-j even)(2j+1)P_j follows from the
Legendre recurrence. Differentiate it, and substitute in the differentiated
Legendre equation

    (1-t^2)P_l'''-4tP_l''+[l(l+1)-2]P_l'=0.

This gives (B19) immediately. Write the right side of (B7) as
S_r=sum_(j>=1) S_{r,j}R_j and expand outgoing fields as

    z_3=sum_(l>=3) E_l h_l T_l,
    z_-1=sum_(j>=1) D_j^* h_j R_j.

Then, with E_1=E_2=0, the exact necessary equations for every j>=1 and
both radii are

    -(j-1)(j-2)E_j h_j(r)
      +4(2j+1)sum_(l>=j+2,l-j even)E_l h_l(r)
      -conjugate(D_j^*)conjugate(h_j(r))=S_{r,j}.     (B20)

This is the same outgoing/conjugate structure as first-order (M), with
shifted polynomial weights. Its natural diagonal factor is
(j-1)(j-2)/[4(2j+1)]. Smooth summability must be imposed on both E_l h_l(a)
and D_l^* h_l(a). No inverse estimate for this block is proved here. Even a
solution of this block would not repair a failure of the independent m=1
criterion (B13).

## 8. Actual second-order countertest and reproducibility

The source code is `second_order_diagnostics.py` in this results directory.
It imports the lead's `normalized_diagnostics.py` and the matching staged
arithmetic with bytecode writing disabled. It uses a parity-separated
tridiagonal solve at 480 Decimal digits, retains the full computed precision,
and reconstructs the finite first-order coefficients e_l,c_l. No installed
package, environment, service, or runtime was changed.

For each wall it constructs polynomial traces v, partial_r u, partial_r v.
The exact wall identity u=conjugate(v) is used to form

    J=Im[v partial_r u+conjugate(v) partial_r v],
    g=2J/(A_r rho).

Because J is rho^2 times a polynomial, integration by parts gives the
projection formula used in the code:

    if J'=sum_l B_l P_l, then
    g_{r,l}=-2 B_l/[A_r l(l+1)], l>=1.               (B21)

Here integral R_l^2=2l(l+1)/(2l+1), and the endpoint term vanishes.
The Legendre polynomial coefficients are first constructed with exact
Fraction arithmetic and then converted to Decimal. Polynomial convolution,
projection, Bessel evaluation, and linear solves are rounded computations.

The runs N=40,60,80 are preserved in
`logs/relay001/continuation_016_all_mode/second_order_diagnostics_N40_60_80.json`.
Runs N=100,120 through quadratic degree 100 are in
`logs/relay001/continuation_016_all_mode/second_order_diagnostics.json`.

Selected N=120 results are:

| degree l | magnitude of forced inner outgoing m=1 trace |
|---:|---:|
| 20 | 7.1502708184810e14 |
| 30 | 1.0800729338210e27 |
| 40 | 2.5249724166052e41 |
| 50 | 8.0519772328126e55 |
| 60 | 8.9992974296924e70 |
| 80 | 3.6339874408105e102 |
| 100 | 8.0110911369774e135 |

The N=100 and N=120 degree-80 values agree to the 30 digits stored for the
complex trace; degree 100 changes relatively by about 1.8e-10. The N=120
finite outer-wall mismatch is about 7.91e-100, and the scalar flux
compatibility residual is about 1.66e-98. The corresponding N=40 residuals
are much larger; they consistently decrease as the finite tail improves.

These observations strongly motivate an exact high-degree obstruction
analysis for (B11). They do not establish a lower bound on infinitely many
degrees, a validated infinite enclosure, failure of (B13), or a nonlinear
counterpair. In particular, no huge finite coefficient alone refutes smoothness.

Reproduce from the generation workspace with the permitted interpreter:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_all_mode/second_order_diagnostics.py 100,120 100

The script writes only the current lane's second-order JSON. Preserve the
current raw JSON under a new versioned filename before rerunning with new
parameters. The N=40,60,80 original raw result has already been preserved.

## 9. A radial kernel cannot change this high-degree scalar test

There is an unforced first-order radial direction

    F_rad=i tau h_1(r)q,   tau real,
    H_rad,r=tau y_1(r)/A_r.

Indeed h_1=i y_1 at both roots, so F_rad=-A_r q H_rad,r there. Its
height is constant on each sphere. Add this direction to the forced
F,H used above. Products H_rad partial_r F_forced and
H_forced partial_r F_rad have azimuthal orders 0 and 2. Therefore they
do not change the second-order m=1 source. The radial-radial term does:

    -2 Im[H_rad partial_r(i tau h_1)rho]
       =-2 tau^2 y_1(r)rho,

because Im(i h_1')=j_1'=A_r. This has only degree l=1. All H^2 j_1''q
terms continue to cancel from the phase equation by reality.

Hence every l>=2 scalar coefficient (B11) is unchanged by adding this
radial first-order kernel. It cannot repair a high-degree failure of
(B13). This statement concerns this radial direction only. It does not
classify or exclude homogeneous kernels in all other paired azimuthal
sectors.

## 10. A precise incident-field repair of the scalar second-order block

This optional repair explicitly changes the affine incident interpolation;
it preserves both endpoints and the first derivative at epsilon=0. It is
not used to reinterpret any preceding calculation under the original affine
interpolation.

For l>=2 split (B11) as a_l=r_l+i s_l with r_l,s_l real, and set

    J(r,theta,phi)=i sum_(l>=2) s_l j_l(r)R_l(t)exp(i phi),
    Z_1^out(r,theta,phi)
       =sum_(l>=1) r_l h_l(r)R_l(t)exp(i phi).        (B22)

Choose r_1=g_{a,1}/y_1(a), using (B12), and set s_1=0. Then, at both
walls, the scalar amplitude of J+Z_1^out has imaginary part

    s_l j_l(r)+r_l y_l(r)=g_{r,l}

degree by degree. Thus it solves the same scalar phase equation without
putting i s_l into an outgoing Hankel coefficient.

The fixed-radius estimates (B17) and the nonvanishing of D_l imply, for a
constant C independent of sufficiently large l,

    |r_l h_l(a)| <= C(|g_{a,l}|+(a/b)^l|g_{b,l}|).   (B23)

Indeed D_l/[y_l(a)j_l(b)] tends to 1,
|h_l(a)/y_l(a)| is bounded, and |j_l(a)/j_l(b)| is bounded by a constant
times (a/b)^l. Finitely many degrees are absorbed into C. Therefore rapid
g coefficients produce a smooth outgoing Z_1^out.

For the incident series one needs the stronger factorial hypothesis

    |g_{a,l}|+|g_{b,l}| <= C0 C1^l/l!.               (B24)

Under (B24), the formula for s_l and (B17) imply |s_l|<=C2 C3^l after
absorbing polynomial factors into C3. To see this directly, its dominant
term is g_{b,l}/j_l(b), and (2l+1)!!/l! grows only exponentially up to a
polynomial factor; the remaining term carries an additional (a/b)^l
factor. The series defining J then converges with all derivatives on every
compact subset of real space, since each regular separated function is an
entire Helmholtz solution and j_l(r) has the factorial denominator
(2l+1)!!. The same power-series bounds for the associated solid harmonics
give normal convergence on complex compact sets. Thus J is an entire
Helmholtz incident field. Hypothesis (B24) must come from the actual
first-order construction; it is not inferred from mere smoothness here.

The modified illumination

    I_epsilon^repair=(1-epsilon)U0+epsilon p
                        +(epsilon^2(1-epsilon)/2)J  (B25)

has the same value U0 at epsilon=0, the same first derivative p-U0 there,
the new second derivative J there, and exactly p at epsilon=1. Its scalar
second-order total field can use J+Z_1^out from (B22). This is a genuine
equational repair of the scalar outgoing obstruction mechanism.

It does not solve the m=-1,m=3 second-order block, construct nonlinear
zero walls, prove convergence of a perturbation series, or give continuation
to epsilon=1. It is therefore neither an equal-data pair nor a solution of
the original fixed-incidence problem. If the original affine interpolation
is retained, the unresolved condition remains (B13).

## 11. First open arrow and terminal boundary

The first open arrow for this bounded nonlinear analysis is:

    The exact first-order field and actual quadratic source (B9)
      imply, or fail to imply, the rapid outgoing scalar condition (B13).

The explicit coefficient formula (B11) and the actual countertest make this
a concrete tail question. The generic analytic counterexample in section 6
shows why smooth forcing and Green compatibility cannot settle it. This
helper supplies no proof of either original alternative and no verifier
acceptance. The controller owns the separate fresh verification stage.

CHECKPOINT
