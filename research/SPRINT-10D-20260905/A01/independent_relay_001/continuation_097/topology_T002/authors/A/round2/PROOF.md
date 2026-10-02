# A round2 — physical calculations and test of an analytic starting construction

This is a record of a finite existence attack and its precise stopping arrow, not a proof of the original CB/SC target. No verifier or independent reviewer was called. Fixed k,d and coefficient-one p are unchanged.

## 1. Geometry and the nonseparable shell

Use exactly the finite box in GEOMETRY_AND_EQUATIONS.md. The bounds |P2|,|P4|<=1 give r1>=4.4/k, r1<=13.05/k, r2>=16.5/k and r2<=44.95/k. Since D1 is contained in B_(13.05/k), and D2 contains B_(16.5/k), their walls are separated by at least3.45/k. Every point at radius15/k is in D2 and outside closure(D1).

Each positive smooth radial graph is a smooth embedded sphere with a one-sided bounded interior. The interior contracts radially to the origin, so it is path connected and simply connected. Any exterior point can escape radially to a common large sphere, hence each own exterior is connected. Strict nesting makes the common exterior exactly the connected outer exterior; there is no hidden fluid component.

The nonzero fourth-degree coefficient prevents either wall from being an ellipsoid. A centered rotational ellipsoid would have r(eta)^(-2)=A+B eta^2. Substituting the nonconstant degree-four polynomial r into this identity and comparing polynomial degrees is impossible, also when B=0. The stated symmetries force the center of any putative ellipsoid to be the origin. In particular the separated prolate-coordinate argument of round1 is unavailable. Its demonstrated control neighborhood has outer radius at most10/k+1/(16k), whereas the new outer radius is everywhere at least16.5/k.

For h=r2-r1 and R(t,eta)=r1+t h, put v(t,eta)=U(R(t,eta),eta). The coordinate identities are

    U_r=v_t/h,
    U_eta at fixed r = v_eta-(R_eta/h)v_t,
    dV=2pi R^2 h dt d_eta.

The spherical gradient energy therefore gives exactly

    (1/2pi) integral_shell (|grad U|^2-k^2|U|^2)
      =integral [R^2/h |v_t|^2
          +h(1-eta^2)|v_eta-(R_eta/h)v_t|^2
          -k^2R^2h|v|^2] dt d_eta.                       (1.1)

All mixed terms, eta dependence, both Dirichlet walls and regular polar endpoints are retained. The real symmetric form defines the full axisymmetric shell realization; no modes or kernel multiplicities are discarded.

## 2. The actual source-dependent response

The smooth fixed-geometry exterior Dirichlet problem determines U1=p+s1 and its physical q1=partial_nu1 U1. Exterior Green representation for the outgoing scattered part, followed by the interior Green identity for the entire p, gives

    s1(x)=-integral_Gamma1 G_k(x,y)q1(y)dS_y,
    G_k(x,y)=exp(ik|x-y|)/(4pi|x-y|),  x in G1.           (2.1)

For example the two incident terms cancel because, for x outside D1,

    integral_Gamma1 [G_k partial_nu p-p partial_nu G_k]dS=0.

Equation (2.1) uses an already defined actual conormal. Solving only a potentially resonant single-layer equation for a freely chosen q would not be equivalent without the full physical conormal condition; that substitution is not made.

The legally evaluated actual residual is

    F(eta)=exp(ik r2(eta)eta)
       -integral_Gamma1 G_k(r2(eta)omega,y)q1(y)dS_y.      (2.2)

Rellich uniqueness for all spherical harmonics and connected continuation prove F=0 iff the two original full complex far fields agree. The converse uses the restriction of U1 to G2 with all its zero walls and original outgoing remainder. No quantitative equivalence for small residuals is asserted.

Rotational symmetry about d implies that the actual U1 is axisymmetric, by exterior uniqueness. For r>R1=13.05/k the complete spherical expansion is

    U1(r,eta)=sum_(l>=0)[A_l j_l(kr)+B_l h_l^(1)(kr)]Y_l0(eta),
    Y_l0=sqrt((2l+1)/(4pi))P_l,
    A_l=sqrt(4pi(2l+1))i^l,
    B_l=-ik integral_Gamma1 j_l(k|y|)Y_l0(y/|y|)q1(y)dS_y. (2.3)

This follows from the plane expansion and the outgoing addition formula, with the latter applied only where |y|<r. Since r2>=16.5/k, the expansion is valid at every point of the actual outer wall. No Rayleigh-type extension of an unknown outer field into its solid has been assumed. Writing j_l=(h_l^(1)+h_l^(2))/2 exhibits the fixed nonzero incoming coefficient A_l/2 at EVERY order l. All other m vanish by actual symmetry, not truncation.

The source equations on the variable wall are genuinely coupled. For example their complete Legendre projections read

    integral_(-1)^1 exp(ik r2(eta)eta)P_n(eta)d_eta
      +sum_l B_l integral_(-1)^1 h_l^(1)(k r2(eta))
                                    Y_l0(eta)P_n(eta)d_eta=0,
                      for every n>=0.                  (2.4)

B_l are simultaneously determined by the actual inner solve in (2.3). Neither their phases nor their values are free geometry controls. The fixed-radius rule of setting individual radial channels to zero would not imply (2.4), nor follow from it, for this nonspherical wall.

Public formula context: NIST DLMF, paper_id=DLMF-Ch10, arXiv id=not applicable, equation10.60.7 states exp(iz cos(theta))=sum_l(2l+1)i^l j_l(z)P_l(cos(theta)); equations10.60.1–2 combine to the outgoing Green addition formula when the source radius is smaller than the observation radius. Exact downloaded pages and relevant definitions were read. Their use here satisfies that strict radius condition.

## 3. Full nonlinear forward tail bounds at finite amplitude

For real z>=0 the exact spherical Bessel power series yields

    |j_l(z)| <= z^l/(2l+1)!! exp[z^2/(2(2l+3))].          (3.1)

Indeed, after factoring the leading term, the absolute value of the m-th series coefficient is at most [z^2/(2(2l+3))]^m/m!, because every factor in (2l+2m+1)!!/(2l+1)!! is at least2l+3.

For z>0 the exact outgoing finite polynomial is

    h_l^(1)(z)=(-i)^(l+1)exp(iz)/z
         sum_(m=0)^l [(l+m)!/(m!(l-m)!)] [i/(2z)]^m.

Rewrite the sum relative to its last term by setting m=l-j. The absolute ratio of its j-th reversed coefficient to the leading one is

    [product_(i=0)^(j-1) (l-i)/(2l-i)] (2z)^j/j!
        <=z^j/j!.

Consequently, including l=0 with (-1)!!=1,

    |h_l^(1)(z)| <= (2l-1)!! z^(-l-1) exp(z).             (3.2)

These are exact inequalities, not large-order numerical approximations. Their source formulas are DLMF10.53.1 and10.49.1/10.49.6; the estimates themselves are derived above.

Let A_max be the maximum inner wall area over the compact box, and let Q_max be the supremum of the ACTUAL ||q1||_infinity. Both are finite. Explicitly,

    |partial_theta r1|<=a(3|alpha|+10|beta|)<=21.6/k,
    A_max<=4pi (13.05/k) sqrt[(13.05/k)^2+(21.6/k)^2].    (3.3)

To justify Q_max, truncate each exterior on the fixed sphere50/k and retain its whole outgoing DtN and the inhomogeneous load (partial_r-Lambda_out)p. The associated zero-inner-wall variational operator is Fredholm of index zero: subtract the Laplace DtN principal multipliers -(l+1)/R, and use a positive volume shift and compact remainder. The outgoing flux identity, full Rellich theorem and connected exterior exclude its kernel at every k>0. Pulling the compact smooth graph family locally to fixed reference domains gives norm-continuous invertible operators. The inverse identity and a finite parameter-space cover bound their norms. Uniform local boundary elliptic estimates then bound the conormal in C0, because the graphs have positive radius and uniformly bounded smooth coefficients. Thus Q_max is a proved finite actual response constant, not a guessed bound or an assumed interior inverse.

Using |Y_l0|<=sqrt((2l+1)/(4pi)), (2.3), (3.1) and (3.2), each scattered term at any point of Gamma2 satisfies

    |B_l h_l^(1)(k r2)Y_l0|
       <=[A_max Q_max/(4pi R2)]
          exp[(kR1)^2/6+kR3] (R1/R2)^l,

where R2=16.5/k and R3=44.95/k. The factor2l+1 from the two spherical harmonics cancels the double-factorial ratio exactly. Since R1/R2=87/110<1, summing yields the full remainder bound stated in STATEMENT.md. The plane term can remain as the exact exponential in (2.2), so it introduces no omitted tail. Derivatives on any fixed material-free smaller collar are controlled either by differentiating these uniformly convergent series with polynomial order factors or by interior elliptic regularity.

This bound is at the actual finite amplitudes in the box. It justifies full residual evaluation and would justify passage from a sequence of sufficiently accurate complete residuals to a limiting root on this compact parameter set. It does NOT produce that sequence or a nonzero degree. No finite subset of (2.4) has been called an exact root.

## 4. Test of an even/odd resonance starting seed

Let J(x_perp,z)=(x_perp,-z). Both chosen materials are J-invariant. From the ONE actual field define

    V_c=(U1+U1 o J)/2,
    V_s=(U1-U1 o J)/(2i).

Their incident parts are the real functions cos(kz), sin(kz), respectively; their remainders are outgoing. These fields are forced by the original U1 and symmetry. They are not extra adjustable illuminations.

For either V=V_c or V_s, Re V and Im V are independent on every nonempty fluid open set. If A Re V+B Im V vanished on such a set, real Helmholtz continuation would propagate this relation to G1. Along an unbounded sequence on the axis where the relevant real incident cos or sin equals1, V equals1+O(1/r). Thus A=0. If B is nonzero, V and hence its scattered remainder would be real. A real outgoing Helmholtz field has zero imaginary outgoing flux, hence zero far field and is zero by Rellich. This would force the incident real function to vanish on the WHOLE inner wall. Cos(kz) equals1 on its equator. Sin(kz) does not vanish on the whole radial wall because z=r1(eta)eta varies continuously through an interval about0. Both are contradictions.

If F=0, all four real functions vanish on both shell walls. Re V_c and Im V_c are even; Re V_s and Im V_s are odd. Each pair is independent, and the two parity subspaces intersect trivially. The complete real axisymmetric shell kernel must therefore have dimension at least2 in EACH parity sector.

This test rejects the proposal to use just one real even shell mode and one real odd shell mode as a matched starting construction. We do not assume any shell eigenvalue is simple, and we do not infer that the required multiplicities cannot occur. Even an actual four-vector kernel would leave the source-specific Cauchy equations unproved. Consequently eigenvalue retuning alone supplies no seed or degree here. This diagnostic is subordinate to the source-dependent continuation test below, not a substitute main exclusion theorem.

## 5. Exact analytic transfer range: what it does and does not give

Consider the actual material-free annulus 14/k<r<16/k, which lies in G1 and below every Gamma2. For an outgoing axisymmetric Helmholtz field, transfer of its spherical trace coefficients between these spheres is

    (Tg)_l=t_l g_l,
    t_l=h_l^(1)(16)/h_l^(1)(14).

The denominators and numerators have no positive-real zero by the Bessel Wronskian. The reversed finite polynomial used in Section3 has, after its leading term is factored, the limit exp(-iz): each j-th coefficient tends(-iz)^j/j!, dominated by z^j/j!. Thus

    h_l^(1)(z) /[-i(2l-1)!! z^(-l-1)] ->1

uniformly on compact positive z intervals. In particular there are constants0<c<C<infinity such that for EVERY l>=0,

    c exp[-L(l+1)] <= |t_l| <= C exp[-L(l+1)],
    L=log(8/7).                                         (5.1)

For the precisely defined sequence norms

    ||g||_(A_tau^s)^2=sum_l (l+1)^(2s)exp(2tau l)|g_l|^2,

T is a bounded isomorphism A_tau^s -> A_(tau+L)^s, for arbitrary complex outgoing trace sequences. Inverting it consumes exactly L of angular analytic width; no finite derivative loss replaces this exponential loss. For example, if0<tau<L/2, coefficients g_l=exp(-2tau l)/(l+1)^(s+2) belong to A_tau^s, but their inverse coefficients grow exponentially and do not even define a distribution on the inner sphere. This is an exact counterexample to a generic same-width analytic inverse.

It is essential to test the ACTUAL load rather than stop at this generic counterexample. The original-plane trace on r=16/k has coefficients A_l j_l(16). By (3.1), their inverse under T decays faster than every exponential despite the factor exp(Ll). Therefore that particular spherical plane trace DOES belong to the transfer range with arbitrary finite analytic width. The current scattered trace is also in the range, because it already comes from an actual field on r>=14/k. Thus generic compactness or analytic loss does NOT refute the original-plane load.

However these facts do not make the nonspherical trace map onto. Prescribing the actual boundary value on Gamma2 and asking for an outgoing extension to r>14/k is a different, source-specific continuation problem. Nor does the complex sphere trace isomorphism produce the restricted real-wall data -h1 q1, or satisfy the simultaneous outer real-wall phase. No analytic real-control right inverse has been inferred from (5.1).

## 6. The source-specific outgoing continuation condition

Let s be any actual axisymmetric scattered field with outgoing coefficients B_l about the origin, fixed by its full complex far field. Define

    R_c=(1/k)limsup_(l->infinity)[(2l-1)!! |B_l|]^(1/l).  (6.1)

This is the infimum R for which the same field admits a regular outgoing Helmholtz continuation throughout {|x|>R}. Here is the precise proof, which does not identify a far field with freely chosen complex loads.

If r>R_c, the root test and the fixed-argument Hankel asymptotic in Section5 make the spherical series and all its derivatives converge uniformly on each closed subannulus with inner radius greater thanR_c. Polynomial l factors from angular or radial derivatives are absorbed by the strict exponential margin. The resulting field solves Helmholtz, is outgoing at infinity and agrees with the original exterior field by its coefficients.

Conversely, if that field is regular and outgoing on {|x|>R}, its smooth trace on every sphere r>R has spherical coefficients B_l h_l^(1)(kr) bounded in l (indeed rapidly decreasing). The same Hankel asymptotic gives R_c<=r. Let r decrease toR. This proves the asserted infimum characterization. Nothing is asserted about regularity exactly on r=R_c.

For the actual inner graph, its single-layer coefficients in (2.3) and (3.1) imply R_c<=R1=13.05/k. If it has the same full far field as an outer member, all outgoing B_l coincide, hence

    R_c(s_D2)<=13.05/k                                  (6.2)

is necessary. The relevant B_l of s_D2 must be those of the actual fixed-plane outer solve, initially defined only outside D2. Formula (6.2) is an all-order source-sensitive condition on that solve, not permission to evaluate it inside material before continuation has been proved.

The generic upper bound obtained just from the outer wall's own single-layer representation is only R_c<=44.95/k. It does not establish (6.2). Likewise the forward tail of the actual inner field does not establish that the actual outer response lies in its reachable coefficient class.

## 7. Actual-plane counterexample to automatic continuation

This section tests a claimed construction premise, using an exact finite physical response. It is not a claim that the P2/P4 box has no solution and is not substituted for that unresolved family.

Let x_star=(20/k)d and let D_star=B_(40/k)(x_star). This is an analytic SC body. It contains B_(20/k)(0), and therefore strictly contains every inner graph of our box, with separation at least(20-13.05)/k. Its radial graph about the original origin is

    r_star(eta)=(20/k)[eta+sqrt(3+eta^2)],

positive and analytic for real eta in[-1,1]. Put rho=|x-x_star| and mu=d.(x-x_star)/rho. The original fixed plane is exp(i20)exp(ik rho mu), so the physical sound-soft scattered field is exactly

    s_star(x)=-exp(i20) sum_(l>=0) i^l(2l+1)
       [j_l(40)/h_l^(1)(40)] h_l^(1)(k rho)P_l(mu).       (7.1)

All orders l are included. The phase exp(i20) is forced by the prescribed p and this translation; it is not a second incidence or adjustable phase. The nonzero denominator follows from the Wronskian. Exterior convergence and the zero wall at rho=40/k identify this as the actual field by outgoing uniqueness.

For completeness, the useful denominator bound holds for all positive z:

    |h_l^(1)(z)|^2=j_l(z)^2+y_l(z)^2
       =sum_(m=0)^l [(2m)!(l+m)!/(2^(2m)(m!)^2(l-m)!)] z^(-2m-2)
       >=[(2l-1)!!]^2 z^(-2l-2).                        (7.2)

This finite identity follows by multiplying the explicit polynomials for h_l and its conjugate and collecting equal powers; equivalently the recurrence verifies the displayed coefficients starting from l=0. It is the complete identity in DLMF10.49.17–18, read locally. Its positive coefficients give the inequality without an asymptotic sign assumption.

Combining (3.1), (3.2), and (7.2), on every compact rho interval bounded away from zero the magnitude of the l-th term in (7.1) is bounded by a fixed constant times

    (2l+1) 40^(2l+1)/[(2l+1)!! (k rho)^(l+1)].          (7.3)

The double factorial beats every fixed exponential. All derivatives converge on compact punctured annuli by the same bound with polynomial factors, or by interior elliptic estimates. Thus (7.1) gives an actual analytic continuation to R^3\{x_star}.

Its singularity at x_star cannot be removable. Otherwise s_star would be a regular entire outgoing Helmholtz solution. The imaginary Green identity on a ball would then give zero outgoing flux and far field; Rellich would give s_star=0. But p has modulus1 on the sphere, so p+s_star could not have zero wall there. This is a contradiction.

Because s_star is analytic outside the point x_star, it is analytic outside every centered sphere of radius greater than20/k, hence R_c<=20/k by Section6. If R_c<20/k, Section6 would extend s_star regularly through a neighborhood of x_star. Unique continuation in the connected punctured overlap would agree with (7.1), making its singularity removable. Hence

    R_c(s_star)=20/k.                                   (7.4)

In particular no regular outgoing continuation on ALL {|x|>14/k} exists, despite an analytic enclosing zero wall, strictly interior sphere, and the actual coefficient-one plane. This disproves the generic analytic starting premise. It involves no fabricated Green source and no truncated response.

## 8. What happened to the proposed degree and analytic seed

The attempted analytic construction was: select an outer member; use its actual fixed-plane response as a seed; continue it to the inner fluid; find a real closed zero wall in the allowed inner shape class; then establish a real-control continuation or degree without losing the complete angular tail. This would use the original source throughout and would avoid the forbidden free-phase ansatz.

Sections5–7 directly test its first step. Generic analytic continuation is false even for a genuine unit-plane response. The correct source-specific replacement is the all-order condition (6.2), and it has not been proved at any member of the P2/P4 outer box. We consequently have no actual seed on which to define the proposed nonlinear degree. Defining a formal homotopy from zero incident amplitude would give an identically zero field and every geometry as a root at its initial endpoint; it has no isolated root or nonzero degree for this task and changes the source. Starting on the diagonal is likewise outside the positive-gap family. Neither is used as evidence.

A different attempted seed based only on even/odd shell resonance colliding fails the physical rank test in Section4 if it supplies only one direction in each parity. Supplying a larger entire kernel still leaves the fixed Cauchy data unproved. Thus this route does not create an alternative valid base here.

The finite forward tail estimate is useful and exact, but there is no sequence of complete approximate roots with a controlled limit, no proven boundary exclusion for an actual degree, and no right inverse for the restricted real geometry controls. None is inferred from the formulas or from count of parameters. These are missing evidence, not a refutation of the P2/P4 existence question.

At this draft boundary the first open arrow for the P2/P4 route was (6.2). The user then requested a specific actual centered-sphere bypass. That test, with all calculations, is in CENTERED_SPHERE_SEED_TEST.md: R_c=0 is proved, but no finite maximum singular order or total-flux contradiction is available, and a hypothetical zero wall is forced only to be axisymmetric. The current selected first open arrow is the existence or exclusion of a smooth closed interior common zero wall of that actual centered-sphere field enclosing0. The earlier P2/P4 continuation condition and its later wall/control gates remain unresolved; the bypass is not silently transferred to it.

REAL_CONTROL_COMPATIBILITY.md records the exact nonlinear finite-amplitude real phase and magnitude equations for the original P2/P4 box and its complete geometric and response tails. It makes explicit why an arbitrary complex spherical inverse does not furnish allowed real shape controls. No whole-stage stop or terminal CB/SC assertion is made.

## 9. Provenance and reproducibility

ROOT_CONTRIBUTION_CORRECTION.md and the complete pinned C033 source were read. Its SHA256 is afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c. The exposed-wall and crossing-angle facts are historical; none is resubmitted or used as a new result here. The lead's real-control range diagnostic was read and its distinction between generic surjectivity and a special actual load is respected in Section5.

NIST DLMF10.49,10.53,10.60 were downloaded into this round2 directory and relevant text read. The complete formulas used, their normalization and radius assumptions occur above. No returned arXiv theorem is used: the query results concerned unrelated rough-surface, Maxwell or relativity problems. The Rayleigh-hypothesis papers found on the web are not imported; no conclusion is drawn from abstracts about inward convergence.

Reproduce the calculations by checking the radial coordinate substitution in (1.1), actual Green representation (2.1), exact Bessel coefficient bounds (3.1)–(3.2), parity independence via the original field, the root-test proof of (6.1), and the complete sphere series (7.1) with bound (7.3). No numerical scattering search, finite-mode root, nested agent, reviewer, verifier, Goal/Git action or write outside round2 has been performed in this continuation. The original author packet's files remain unchanged.
