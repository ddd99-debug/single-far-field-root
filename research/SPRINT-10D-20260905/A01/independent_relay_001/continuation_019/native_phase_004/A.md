# The actual finite-cutoff LOG walls have no nonzero global common Helmholtz field

This is an obstruction for the actual phase003 finite-cutoff logarithmic representation, with its prescribed first field and quadratic higher outer-wall coefficients. It does not exclude geometry corrections outside that representation, arbitrary physical outgoing fields, or an original single-plane counterpair. The first failed physical condition here is a complex nodal-angle identity, not a residual fitted at finitely many modes.

All carrying proofs are supplied in this submission: G.md (paired complex geometry and the complex curved nodal-angle lemma), F.md (complete first-field range, analytic tail inverse and reconstruction), core.py/core.json (fresh directed finite-core calculation), and alln.py/alln.json (the new signed invariant with BOTH infinite tails). No old verifier verdict is a premise. The first-field proof is old mathematical input recomputed only because it is load bearing for the new invariant; no new first-order result is counted.

## 1. Precisely the walls being tested

Use a,b,kappa_R,Psi and the canonical full first field W=-q0+A+B exp(2i phi) reconstructed in F.md. Its Legendre function G=sum_(l>=2)G_l P_l obeys

    conjugate(f_a)=(1-mu²)G'',
    conjugate(f_b)=(1-mu²)(T_0G)'',
    v_R/R=Psi alpha_R(mu)+Psi_- alpha_R#(mu),
    alpha_a=-G''/(a kappa_a),
    alpha_b=-(T_0G)''/(b kappa_b).                    (18)

The # operation is conjugation on the real mu line followed by entire extension. It does not conjugate the variable of a holomorphic identity. The plane component in W is exactly exp(i r mu), with every Legendre mode retained.

Set f_(R,1)=v_R and f_(a,n)=0 for all n>=2. The coefficient f_(b,2) is precisely the real quadratic selected by the phase003 P3 recursion at order two, as follows. Put

    F_R=-v_R W'_R+(kappa_R/R)Psi v_R²,
    c=(b² kappa_b²)^(-1) integral theta
                       [b² kappa_b F_b-a² kappa_a F_a]dOmega.

The shell flux identity for W gives Im c_x=Re c_y, as in G.md's complete moment proof. If A0=Re c_x, B0=Im c_x=Re c_y, C0=Im c_y, D0=Re c_z, E0=Im c_z, define

    f_(b,2)=15(3A0-C0)x²/(32pi)+15B0 xy/(4pi)
             +15(3C0-A0)y²/(32pi)+15D0 xz/(4pi)+15E0 yz/(4pi). (19)

Here F_R is the Taylor coefficient load, not the unscaled second derivative. It follows by expanding U=q0+tW+t²u_2 at rho_R=R+t v_R+t² f_(R,2), using q0''(R)=-2 kappa_R Psi/R. Thus the factor in (19) is not the differently gauged second derivative in P2.

For n>=3 permit ANY real quadratic f_(b,n). This includes the actual P3 coefficients, and the conclusion will not require evaluating them or assuming they vanish. Define the formal logarithm coefficients by the finite coefficient identities

    gamma_(R,n)=[tau^n] log(1+R^-1 sum_(j>=1) tau^j f_(R,j)). (20)

For any finite real sequence eta_1,...,eta_N with eta_N!=0, put

    g_R=sum_(n=1)^N eta_n gamma_(R,n),
    rho_R=R exp(g_R).                               (21)

The same eta_n are used for both radii. The actual LOG family has eta_1=t and eta_n=chi(t/epsilon_n)t^n: at each t!=0 some largest active N exists. Formula (21) consequently includes the ACTUAL walls for every such parameter, regardless of the cutoff sizes and of which higher coefficients are active. Its first radius and all formal coefficient choices are retained. Positivity on the real sphere is automatic; the actual sufficiently small parameters are strictly nested and C-infinity admissible. The assertion below is valid even when a different finite choice in (21) does not have physical nesting.

We prove that no nonzero function holomorphic on C* times Q, solving the pulled-back Helmholtz equation, vanishes on both complete real walls (21). In particular no globally entire incident field plus a centered outgoing field holomorphic on this entire radial cover can do so. This is exactly the field class used to establish LOG's global angular residual membership.

## 2. The full signed second coefficient

Let beta be the coefficient of Psi² in f_(b,2)/b; it is independent of mu, since f_(b,2) is quadratic. From (19),

    beta=15/(32pi b) conjugate(c_x+i c_y).            (22)

This keeps all real and imaginary terms. To evaluate it without an angular truncation, write K_a=G'', K_b=(T_0G)'', so f_R=(1-mu²)conjugate(K_R). The azimuthal order -1 in F_R comes only from -v_R A'_R and (kappa_R/R)Psi v_R²: the -q0 part of W' and the B' exp(2i phi) part cannot contribute at that order. Since v_R=-(Psi K_R+Psi_- K_R#)/kappa_R, direct integration gives

    integral Psi [R² kappa_R F_R] dOmega
        =2pi J_R,
    J_R=integral_(-1)^1 [R² f_R A'_R+R f_R²]dmu,
    beta=15/(16 b³ kappa_b²) conjugate(J_b-J_a).      (23)

Both products in J_R are BILINEAR, with no extra conjugation. In complete Legendre coefficients,

    J_R=sum_(l>=0) 2/(2l+1)
                  [R² f_(R,l) A'_(R,l)+R f_(R,l)²]. (24)

Orthogonality proves (24); factorial bounds from F.md justify termwise integration and all products. If h_l=j_l+i y_l and p_(a,l)=(2l+1)i^l j_l(a), the exact derivative is

    A'_(R,l)=(2l+1)i^l j_l'(R)
                  +(f_(a,l)-p_(a,l)) h_l'(R)/h_l(a). (25)

In particular the degree-one plane derivative is included, though j_1(a)=j_1(b)=0. Discarding this term would change beta. Equations (22)–(25) are the beta calculation in alln.py.

## 3. Why one formula covers every active cutoff order

On the latitude chart Psi=z, Psi_-=(1-mu²)/z, any quadratic coefficient has highest Laurent degree at most two. An order-j radius coefficient can contribute to Laurent degree j in a coefficient of (20) only if j=1 or j=2: every j>=3 coefficient is quadratic and has a strict deficit of at least one between its parameter order and its largest possible azimuthal order. Degrees add in a product, so a strict deficit cannot disappear. Thus the coefficient of z^n in gamma_(R,n) is

    c_(a,n)=(-1)^(n+1) alpha_a^n/n,
    c_(b,n)=[w^n]log(1+alpha_b w+beta w²).            (26)

The lower Laurent powers include ALL other terms; none is being set to zero. Their values do not affect the leading coefficient at z=infinity for a fixed finite N.

Near mu=0 factor 1+alpha_b w+beta w²=(1+u w)(1+v w), choosing the two distinct analytic roots with u+v=alpha_b, uv=beta and |v/u|<1 at zero. The interval certificate below proves these properties. Write

    L=alpha_a'(0)/alpha_a(0), r=v(0)/u(0),
    T_infinity=alpha_b'(0)/(u(0)-v(0)),
    T_n=T_infinity (1-r^n)/(1+r^n).                 (27)

Because beta is constant in mu, differentiation of u+v=alpha_b, uv=beta gives u'=alpha_b' u/(u-v), v'=-alpha_b' v/(u-v). Consequently

    c_(b,n)=(-1)^(n+1)(u^n+v^n)/n,
    c'_(a,n)/c_(a,n)=n L,
    c'_(b,n)/c_(b,n)=n T_n                         (28)

at mu=0. All denominators are nonzero by the bounds below.

For the actual g_R in (21), its leading Laurent term is eta_N c_(R,N)(mu)z^N. At mu=0 the bilinear angular metric is

    grad_Q g.dot.grad_Q h = g_mu|phi h_mu|phi +g_phi h_phi.

Here z=s exp(i phi), and partial_mu z at fixed phi is zero at mu=0, while partial_phi z=i z. Hence the leading terms of the three Gram expressions (17) in G.md are, respectively,

    eta_N² N² c_a² (L²-1) z^(2N),
    eta_N² N² c_a c_b (L T_N-1) z^(2N),
    eta_N² N² c_b² (T_N²-1) z^(2N).                 (29)

Every lower Laurent term and the constant 1 in each exact expression are retained before taking this limit. The exact invariant therefore tends as z->infinity to

    K_N=(L T_N-1)²/[(L²-1)(T_N²-1)].                (30)

This is a limit along complex latitude points for a FIXED actual N; the proof below handles all possible N uniformly by a separate analytic sequence estimate. It is not an interchange of the cutoff and angular limits.

## 4. Both infinite tails are rigorously enclosed

The new executable alln.py first runs core.py, which is the finite-core/analytic-tail argument supplied in F.md, with directed Decimal rounding and exact Fraction bounds. It encloses H_2,...,H_65 and

    |H_l|_1 <= X w_l for l>=66,
    w_l=16^l/l!, 10^-12<X<2*10^-12.                 (31)

Here |z|_1=|Re z|+|Im z|. The first-field sequence is the unique solution in its weighted space, not a finite terminal solve. Root brackets, every nonzero pivot and the all-tail contraction are checked afresh. The script is fully supplied; the previous numerical output is not a premise.

For clarity we prove every new omitted-tail bound used after that solve. For l>=66, w_(l+2)<w_l and

    |G_l|_1<=X(w_l+w_(l+2))<=2X w_l,
    |t_l|_1<3.                                     (32)

The transfer bound follows from F.md's eta=99/100,U=8/5 and epsilon_l bounds: writing t_l=(N_l(b)/N_l(a))[(1+uv)+i(v-u)]/(1+u²), with 0<u,v<=epsilon_l, gives |t_l|_1< (U/eta)(a/b)^(l+1)(1+epsilon_l)^2<3. Since w_(l+1)/w_l<=16/67, each parity tail of sum t_l G_l beyond degree 65 has |.|_1 <=9 X w_66. This bound, denoted E_t, is inserted into EVERY low outer tail H^b_l, not only into high rows.

The exact derivatives at zero are

    P_l^(m)(0)=0 if l-m is odd or negative,
    P_l^(m)(0)=(-1)^((l-m)/2)(l+m)!
                     /[2^l((l-m)/2)!((l+m)/2)!] otherwise.

For m=2,3 their absolute values are <=(l+3)^6: factor the displayed expression as (l+m)!/l! times a binomial coefficient divided by 2^l. The ratio of consecutive w_l(l+3)^6 at l>=66 is at most (16/67)(70/69)^6<1/3. The root intervals give |R kappa_R|>.9. Equations (31),(32) then bound the uncomputed parts of each alpha_a,alpha_a',alpha_b,alpha_b' by

    E_v=20 X w_66 69^6 <1.176*10^-13.               (33)

The finitely used G_64,G_65 also contain the enclosed H_66,H_67 from (31), so no first omitted terms are lost.

For the bilinear sums (24), both trace coefficients have the safe bounds

    |f_(R,l)|_1 <=12 X(l+1)² w_l,
    |A'_(R,l)|_1 <=100 X(l+1)³ w_l, l>=66.           (34)

For the first bound use f_(a,l)=conjugate(-l(l-1)G_l+2(2l+1)H_(l+2)) and its outer version with G^b_l=t_l G_l, H^b_l=sum_(j>=l,same parity)t_jG_j. The geometric tail bound just proved gives |H^b_(l+2)|_1<=9X w_(l+2); substitution implies the deliberately loose bound in (34).

For the second, the exact recurrence h_l'=h_(l-1)-(l+1)h_l/R and the same j,y bounds show |h_l'/h_l|_1<l+1 at both radii for l>=66. Indeed in modulus the first ratio is at most 4R/(2l-1), while the second term is (l+1)/R; twice their sum is <l+1 for 4<R<8 and l>=66. Multiplication by |h_l(R)/h_l(a)|_1<=3 yields |h_l'(R)/h_l(a)|_1<=3(l+1). Also |p_(a,l)|_1<10^-30 w_l and |p'_(R,l)|_1<10^-30(l+1)w_l: use j_l(R)<=8^l/(2l+1)!!, (2l+1)!!>=2^l l!, j_l'=l j_l/R-j_(l+1), and (2l+1)4^-l<=133*4^-66<10^-30. Inserting these in (25), using X>10^-12, proves the second bound in (34).

Since R<=8, each summand of (24) is bounded in |.|_1 by 80000 X²(l+1)^5 w_l². Its consecutive ratio is <=(16/67)^2(68/67)^5<1/4. Therefore each complete omitted J_R tail is bounded by

    E_J=110000 X² 67^5 w_66² <4.405*10^-37.          (35)

The sum (24) through l=65 uses every finite signed term, the actual full low-head outer-tail error E_t, and the exact plane derivative (25); (35) encloses all remaining high terms. There is no use of a cutoff residual as a certificate.

The fresh output yields beta near 770.279984941156-3104.863443132762 i and the full intervals in alln.json. The exact acceptance inequalities, proved by the executable with outward intervals, are

    |alpha_a(0)|>150, |u(0)|<60, |v(0)|<60,
    |r|<.99, |L|<13, |L²-1|>150, |T_infinity|<.075,
    .001<Im K_infinity<.002,
    K_infinity=(L T_infinity-1)²/[(L²-1)(T_infinity²-1)]. (36)

Complex square roots in alln.py are enclosed by the formula using sqrt((|D|+Re D)/2) and sqrt((|D|-Re D)/2) for D=alpha_b²-4 beta with positive imaginary part. Each real square-root endpoint is independently checked by directed squaring, so a rounding convention for Decimal.sqrt is not assumed to be outward. Every complex division excludes zero.

For 1<=N<=2047 the complete interval computation of (27),(30) proves

    |Im K_N|>0.000005.                              (37)

The smallest certified lower bound is 0.00000659302003438..., at N=163; 1965 intervals are positive and 82 negative. alln_rows.json retains each exact interval. This finite calculation is accompanied by the following uniform analytic tail for ALL N>=2048. From (27),(36),

    |T_N-T_infinity|
        <=2*.075*.99^2048/(1-.99^2048)
        <1.726*10^-10.                              (38)

On that disc |T|<.08 and

    K'(T)=2(LT-1)(T-L)/[(L²-1)(T²-1)²],
    |K'(T)| <=2*2.04*13.08/[150*(1-.08²)²]<1.        (39)

Integrating along the segment and using (36) proves Im K_N>.0009 for all N>=2048. Thus EVERY integer N>=1 has a nonreal K_N; no growth in a tested cutoff substitutes for an infinite-N statement.

## 5. Intersections at infinity and the exact PDE contradiction

The bounds |alpha_a|>150, |u|,|v|<60 imply

    |u^N+v^N|<=2*60^N<150^N<|alpha_a|^N

for every N>=1. Hence c_(b,N)-c_(a,N)!=0 at mu=0. For the fixed actual finite combination (21), the Laurent polynomial D(z)=g_b(z,0)-g_a(z,0) therefore has positive degree exactly N. Reality gives negative degree exactly -N, as in G.md. For each integer n, its equation

    D(z)=log(a/b)+2pi i n                            (40)

has nonzero roots. Moreover one can select roots z_n with |z_n|->infinity as |n|->infinity. Indeed multiply (40) by z^N. The polynomial of degree 2N has a fixed nonzero leading coefficient while its middle coefficient grows unboundedly with |n|. If all roots had uniformly bounded modulus, the elementary symmetric formula for that coefficient would be bounded. More quantitatively the largest root has modulus at least the Nth root of that middle-coefficient magnitude divided by binomial(2N,N) times the leading magnitude. This tends to infinity.

At theta(z_n,0) the two actual radii coincide and are nonzero. The leading terms (29), with (36)–(39), imply that for sufficiently large n the exact Gram entries have A C (A C-B²)!=0 and the exact ratio B²/(A C) has nonzero imaginary part: its limit is the nonreal K_N. This is an actual complex intersection of the fixed pair, not a freely prescribed boundary value.

If a nonzero global holomorphic Helmholtz field vanished on both real walls, its traces would vanish on both full complex graphs by G.md's identity theorem argument. The complex nodal-angle lemma proved there would require B²/(A C)=cos²(pi q/m), a real number, at this nondegenerate crossing. Contradiction. Vanishing locally instead forces the field to vanish throughout connected C* times Q. This proves the asserted triviality of the full common-field kernel for (21).

## 6. Main conclusion, application, and scope

For the canonical exact first plane direction and the second quadratic outer correction (19), EVERY finite common linear combination (21) of the formal logarithmic coefficients, with arbitrary quadratic higher outer coefficients and zero higher inner radius coefficients, has no nonzero global holomorphic Helmholtz field vanishing on its two real walls. Therefore the ACTUAL unmodified phase003 LOG walls have this property at every sufficiently small nonzero parameter, even though their actual common trial residual is entire angular and their formal boundary jet vanishes at every order.

This is a new obstruction to correcting the field alone on those walls. It is stronger than failure of an inverse on arbitrary residuals: for the ACTUAL residual the only global Helmholtz correction making both traces zero is -U_trial, which destroys the prescribed nonzero seed and plane insertion. Its angular membership and paired gluing remain true. This is also distinct from a finite-order incompatibility: all formal orders can be compatible while the exact complex nodal condition fails for each nonzero parameter.

The obstruction is not to arbitrary geometry corrections. G.md's weighted update rho_b -> rho_b exp((rho_b-rho_a)H) generally creates infinitely many azimuthal orders and changes the nodal-angle geometry; it exits hypothesis (21). Nor is this a general physical uniqueness theorem: an arbitrary outgoing field exterior to a smooth obstacle need not extend to all C* times Q. The original admissible class imposes no such global complex continuation. The first remaining physical implication is an exact COUPLED geometry/field correction, or a different physical construction, retaining entire incidence and the actual outgoing domain. Reaching the fixed coefficient-one plane remains unproved. Original target UNRESOLVED.

Reproducibility: run mat.py once to materialize the exact first-field prefix and F.md within phase004, then run alln.py with the installed interpreter. core.json, alln.json, alln_rows.json and alln.log preserve the executed interval calculation. Source mat0.py/core0.py and FAIL.md preserve the rejected path implementation. No packages, model fallback or altered services were used. G.md's arXiv:1902.05798 primary grounding remains contextual; its planar theorem is not used as a black box.
