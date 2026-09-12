# A substantive repair: nonvanishing logarithmic walls restore the full residual tail class

The preceding flat-load countertest has a specific defect mechanism: the complexified radius b+t mu reaches zero, so composition with an outgoing monopole develops an angular pole. The original task does not require the radial graph to be polynomial in t. We now change that representation, preserving its complete compatible formal jet and all physical constraints.

Dependencies supplied in full in the same verification input: P2's radial facts and direct scattering argument, P3's compatible sequence, and P4 Section 1's complete shrinking-cutoff proof. No M46 estimate or old verdict is a premise.

## 1. The full angular and outgoing spaces

Let Y_lm be orthonormal spherical harmonics, extended as homogeneous harmonic polynomials of degree l in a variable z in C³. Write X for the complete coefficient space with seminorms

    ||F||_A=sum_(l,m) A^l |F_lm|, A=1,2,3,... .          (1)

Every restriction to S² of a holomorphic function on all C³ belongs to X. Indeed subtract its Taylor polynomial of total degree l-1 before projecting onto Y_lm. Orthogonality holds because each lower-degree polynomial decomposes into harmonics of degrees at most its degree. If the function is bounded by M_B on the complex polydisc of radius B>2, the uniform Taylor remainder on the real sphere is at most C_B M_B (l+1)² B^-l. Projection and summation over the 2l+1 values of m add only polynomial factors. Since B is arbitrary, every seminorm (1) is finite.

Conversely coefficients satisfying (1) define a holomorphic polynomial-harmonic series on all C³. To see the requisite uniform polynomial bound, the addition formula gives |Y_lm(x)|<=sqrt((2l+1)/(4pi)) |x|^l for real x. Expand the polynomial on the real cube in tensor Chebyshev polynomials. Each coefficient is bounded by 8 times its real-cube supremum, the total degrees do not exceed l, and there are at most (l+1)^3 terms. The elementary bound |T_j(z)|<=(|z|+sqrt(|z|²+1))^j therefore bounds Y_lm on every complex polydisc by C(l+1)^4 C_B^l. Condition (1) proves normal convergence, and derivatives converge by the Cauchy formula. The extension is not required to be unique off the complex quadric; existence is sufficient.

Let O be the centered outgoing coefficient space with seminorms

    ||b||_A=sum_(l,m) A^l (2l-1)!! |b_lm|,              (2)

where (-1)!!=1. Its series

    s_tilde(r,z)=sum_(l,m) b_lm h_l(r)Y_lm(z)            (3)

is holomorphic on C* times C³. The exact finite h_l formula from P2 proves this directly. Relative to its highest inverse-power coefficient (2l-1)!!, the coefficient l-k is bounded by 1/k! times the highest coefficient. Thus on epsilon<=|r|<=B,

    |h_l(r)|<=C_(epsilon,B)(2l-1)!! epsilon^-l,

and fixed derivatives introduce only fixed powers of l and epsilon^-1. Combine this with the polynomial bounds above and (2). On the physical real domain r>0, theta in S², (3) solves Helmholtz, is smooth, and is outgoing. The uniform Sommerfeld proof is the absolutely convergent finite-h_l estimate already given in P2; its far-field series is smooth. It is important that this conclusion concerns the centered outgoing class explicitly constructed here, not arbitrary outgoing fields on arbitrary obstacles.

## 2. Base interpolation in the COMPLETE supergeometric class

For F_a,F_b in X with F_(b,1m)=t_1 F_(a,1m), use the exact formulas

    A_lm=[F_(b,lm)-t_l F_(a,lm)]/d_l,
    B_lm=[F_(a,lm)-A_lm j_l(a)]/h_l(a), l!=1,
    d_l=j_l(b)-t_l j_l(a).

At l=1 set A_1m=0 and B_1m=F_(a,1m)/h_1(a). The proof in P2 establishes d_l!=0 for l!=1, d_l/j_l(b)->1, and the fixed-radius j_l,y_l estimates. Those estimates show that the regular solid-harmonic series sum A_lm j_l(r)Y_lm(theta) converges normally on every complex spatial compact: after division by d_l, its large-l bound is a geometric factor times |F_(a,lm)|+|F_(b,lm)|, and (1) absorbs every such factor. Explicitly the regular solid harmonic includes 1/(2l+1)!!, canceling that factor in d_l^-1; its remaining radial power series is uniformly bounded on each compact.

Similarly (2l-1)!! |B_lm| is bounded by a geometric factor times |F_(a,lm)|+|F_(b,lm)|, since h_l(a) has magnitude comparable to (2l-1)!! a^-l-1 and |t_l|<=C(a/b)^l. Hence B belongs to O. These are full series bounds, summed over all 2l+1 angular orders; polynomial factors are absorbed by a slightly larger geometric weight. They prove the claimed entire-plus-outgoing interpolation and all derivatives, without any finite-mode premise. Its degree-one ambiguity is fixed by the displayed gauge.

## 3. Logarithmic formal walls and one actual smooth realization

P2–P3 give e_n entire and s_n in O: their boundary coefficients are factorially bounded and the preceding B coefficient estimate implies (2). Each wall coefficient f_(R,n) has an entire extension in the angular variables. For the first coefficient, the explicit pole factors give a linear combination of (theta_x+i theta_y)g(theta_z) and its real counterpart with entire g; for higher coefficients P3 gives quadratic polynomials. All are real on the real sphere.

Define the formal logarithmic coefficients gamma_(R,n) by

    sum_(n>=1)t^n gamma_(R,n)
             =log(1+R^-1 sum_(n>=1)t^n f_(R,n)).        (4)

Each coefficient is a FINITE real polynomial in the preceding f_(R,j), so it extends holomorphically to C³ and is real on S². Gamma_(R,1)=v_R/R. Formal exponentiation of (4) returns the exact original radial jet; this follows either by formal differentiation and matching the constant term, or by the mutually inverse scalar power series log(1+z) and exp(z)-1, whose coefficient at each order is a finite algebraic identity.

Apply the complete cutoff construction of P4 Section 1 simultaneously to

    (e_n, b_n, gamma_(a,n), gamma_(b,n)), n>=2.         (5)

Here the Frechet seminorms include compact polydisc norms of the three entire components, and the first m outgoing seminorms (2); all are finite and form a complete space. Reality on S² and the Helmholtz condition are closed linear conditions. Use the SAME explicitly chosen epsilon_n for all components in (5). Equation (2) of P4 then proves smoothness of all sums and their exact Taylor coefficients, with every complex compact and outgoing seminorm included.

Set

    q(t)=q0+t(p-q0)+sum_(n>=2)chi(t/epsilon_n)t^n e_n,
    s(t)=t s_1+sum_(n>=2)chi(t/epsilon_n)t^n s_n,
    g_R(t)=t v_R/R+sum_(n>=2)chi(t/epsilon_n)t^n gamma_(R,n),
    rho_R(t)=R exp(g_R(t)), U(t)=q(t)+s(t).            (6)

The first field satisfies s_1=W-(p-q0). All sums are finite at each nonzero real t and smooth at zero in the stated Frechet spaces. The incidence is globally entire and q(1)=p because every cutoff vanishes there. The trial U is an ACTUAL entire-plus-outgoing Helmholtz field on r>0 for every t. Positivity of rho_R on the real sphere is automatic. Continuity and b-a>0 give one interval on which the two radial walls are strictly nested and admissible. All spatial boundary functions are real analytic.

The formal jets of U and rho agree exactly with P3. Therefore every Taylor coefficient of the COMPLETE boundary trace is zero. The smooth compact-topology composition in (6) proves that these actual residuals are flat in every C^m real-sphere norm.

## 4. The actual nonlinear residual has no lost angular tail

Fix ANY real t in the constructed interval. Extend g_R(t,z) holomorphically to C³, and put r_R(z)=R exp(g_R(t,z)). It is nonzero at EVERY finite complex z. Thus

    R_R(t,z)=q(t,r_R(z)z)+s_tilde(t,r_R(z),z)           (7)

is holomorphic on all C³. Composition is legitimate on each compact because |r_R(z)| has a positive minimum there and a finite maximum. Formula (7) equals the actual physical trace for z=theta on S². Section 1 consequently proves its complete supergeometric harmonic bounds (1). No estimate uniformly bounded in all complex z is asserted or needed for this membership result.

The critical poles are retained exactly. All f_(R,n) vanish at theta=+/-e_z: f_(R,1)=v_R does by its explicit s factor, and all higher quadratics in P3 have a theta_x or theta_y factor. Hence every gamma_(R,n) vanishes there, rho_R=R at those points, and induction in the formal boundary equation gives u_n(R,+/-e_z)=0 for all n. Formula (6), being a finite sum off zero, has U(t,R,+/-e_z)=0 exactly; the same holds at zero. Thus (7) vanishes at both critical poles for every t.

Deleting degree one from each trace leaves X data satisfying the exact base resonance condition. Section 2 constructs an actual entire-plus-outgoing interpolant of BOTH full remaining traces, with the entire infinite high tail. This closes the angular-membership defect exhibited by FLAT.md for the ACTUAL logarithmic trial residual. It does not impose or silently assert the full unprojected degree-one compatibility at a nonzero parameter; that is a separate finite component of the nonlinear equation.

Finally apply the direct smooth-dependence argument from P2 to the actual graphs and q(t). Their Taylor coefficients through any fixed order are those of P3, hence the actual physical far-field mismatch is flat. Their source reproductions hold exactly at each actual parameter, by Green's formula. The common trial field U and the two exact physical fields need not be equal away from t=0, since the trial residual is not asserted zero.

## 5. The next unproved line is a deformed-operator inverse, not angular membership

Let I denote the canonical complete base interpolator of Section 2. For fixed actual logarithmic graphs define B_t(F)=((I F)(rho_a(t,theta),theta),(I F)(rho_b(t,theta),theta)). It maps into the entire angular class by (7). At t=0 it is the identity on its compatible domain. After projecting out degree one it remains the identity at zero on that subspace. For any fixed data, B_t tends to B_0 in every fixed complex-compact seminorm as t tends to zero. These facts do NOT prove that the full deformed operator has an inverse preserving every entire seminorm at one common nonzero parameter.

For clarity an exact general holomorphic countertest is C_t f(z)=f(z+t z²) on the space of entire functions. It tends to the identity on each fixed compact for each fixed f, and its formal inverse on the target z has polynomial (hence entire) Taylor coefficients. But no entire f can satisfy f(z+t z²)=z for t!=0: the left side has the same value at z=0 and z=-1/t, whereas the right side does not. This refutes the general compactwise-near-identity inference; it is not a PDE counterexample and does not show B_t fails.

The actual first open physical arrow is to invert or otherwise correct the full nonlinear residual of the logarithmic family, including its finite resonance component, while preserving entire incidence and both real admissible walls, to obtain exact zero at a nonzero parameter. Global angular membership of all actual high modes is now proved. A convergent correction on the deformed walls, and then an admissible equal-data continuation to pure p, are still not established. The original problem remains unresolved.

Reproducibility: (1)–(7), P2's exact radial formulas and P4's explicit epsilon_n determine the construction. All estimates concern full infinite coefficient sequences. The native theorem search returned unrelated toric/asymptotic/harmonic-manifold statements; none is used. The radial normalization and cutoff primary-proof grounding remain exactly those read and recorded in the supplied carrying proofs.
