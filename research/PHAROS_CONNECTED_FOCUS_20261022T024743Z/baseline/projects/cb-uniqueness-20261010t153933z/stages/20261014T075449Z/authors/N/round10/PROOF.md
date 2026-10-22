# N10 whole carrying proof — AUTHOR_UNVERIFIED

This is one continuing derivation for STATEMENT.md. All new arguments are internal to this unverified object. No new claim is cited as an accepted fact. The only accepted physical/source premises are ddd197d425ff2446, a47c11bc04d476f2 and ccec61f8b1a236b2. Accepted84ae5203b092dee7 supplies comparison and technique, but its rank-two local conclusion is NOT applied to rank one. The global phase calculation is reconstructed below rather than weakening that fact's hypotheses. MAIN30 and MAIN27 are exposed advice only.

## 1. Actual coordinate entrance and the retained metric

Along an interval, the nonzero rank-one image line of dU has a smooth unit complex lift exp(i alpha). Dividing grad U by this lift gives a nonzero real normal vector, because the tangential derivative of the zero field is zero. Its length is A>0 and its unit direction is N_1. Choose N_2 to complete a smooth orthonormal normal frame. Compact subarcs have uniform lower bounds for A and, under the additional finite-type hypothesis, |b|.

Start from the physical Fermi chart gamma(s)+xi N_1(s)+y N_2(s). The derivative in xi of Re(exp(-i alpha(s))U) at xi=y=0 equals A(s). The inverse-function theorem applied to (s,xi,y)->(s,Re(exp(-i alpha)U)/A(s),y) therefore replaces xi by an EXACT real coordinate x, with identity normal differential at the arc. The resulting coordinate map is smooth and has expansion Xi=gamma+xN_1+yN_2+O(x²+y²). It changes neither the actual field nor its PDE.

On x=0 let the imaginary field be B_old(s,y). The extra entrance says B_old=b(s)y^ell u(s,y), u(s,0)=1, with u smooth and positive in a smaller tube. Replace y by y u(s,y)^(1/ell). Its derivative at zero is one and it is a smooth invertible change on a uniform smaller chart. After this replacement B=b(s)y^ell EXACTLY. The smooth division identity

    Im(exp(-i alpha)U)-B = x integral_0^1 partial_x Im(exp(-i alpha)U)(s,tx,y)dt

defines c. Rank one gives c(s,0,0)=0. Thus c=O(r), r=sqrt(x²+y²), with all ordinary smooth derivative bounds on the compact tube. These bounds, not a polynomial model for U, are used below.

Write j(s,x,y)=|det dXi| and g^{ij} for the inverse Euclidean metric in coordinates (s,x,y). Uniformly,

    j=1+O(r), g^{ij}=delta_ij+O(r),
    rho²=A²x²+(B+xc)² comparable to x²+B².             (1.1)

The first-order identity includes the longitudinal arclength coordinate. Coordinate derivatives of A and alpha are in the s direction; their physical gradients are obtained using this same metric. The zero set in the chart is exactly x=y=0. There has been no claim that every rank-one arc has the finite order or a nonzero unit needed here.

The inverse-function input is stated and sourced in SOURCE_READINGS.md. All divisions here are by A, a positive unit, or x in the displayed integral identity; there is no division by the actual field at its zeros.

## 2. Global circle measure and the full canonical first moment

The accepted amplitude input a47c11bc04d476f2 gives a in L¹, its complete nodal/two-wall measure, and integral a>0. Since rho>0 wherever a has positive mass, integral mu>0. Direct complex algebra off Z gives

    div J=0, J·grad theta=mu, 0<=mu<=|grad U|²,
    |J|<=rho|grad U|.                                  (2.1)

Take any smooth periodic H and a smooth cutoff chi_epsilon(rho) which is zero for rho<=epsilon and one for rho>=2epsilon. Its product with H(theta) is supported away from every zero and both walls. Testing div J=0 yields

    integral chi_epsilon H'(theta)mu
       =-integral chi_epsilon'(rho)H(theta)J·grad rho.

The absolute value of the right integrand is at most C_H |grad U|² on 0<rho<2epsilon. Dominated convergence sends it to zero. It follows that the finite pushforward theta_*(mu dX) annihilates every derivative of a smooth periodic function. Every smooth zero-mean function is such a derivative. Uniform periodic approximation extends the identity to continuous tests, so this measure is kappa dtheta, where 2pi kappa=integral mu>0.

If a phase-null set has zero mu mass, its preimage has mu=0 almost everywhere. Because rho>0 off Z and a=0 on Z, it also has zero a mass. Conversely mu<=||rho||_infinity a. Thus the a pushforward has density lambda with lambda>=kappa/||rho||_infinity. Its null sets and Lebesgue circle null sets agree. This proves the representative assertion before any rough-phase coordinate substitution.

For clarity, on every phase-submersion chart, using theta as one coordinate gives the full densities

    lambda(theta)=sum_charts integral_fiber rho |grad theta| dH²,
    m_g(theta)=sum_charts integral_fiber rho |grad theta| g dH²,
    n_g(theta)=sum_charts integral_fiber rho²|grad theta| g dH².

A nonnegative partition on a countable chart cover retains every component. The omitted critical points have a=mu=0. Absolute integrability follows from bounded g and finite a,mu. Conditional expectation gives phi_a=m_g/lambda. The density of theta_*(mu psi_a dX) is n_g-kappa phi_a.

Both U and conjugate(U) belong to the entire E. The accepted normal equations F_a(E)=0 therefore give

    integral(n_g-kappa phi_a) exp(i theta)dtheta=0,
    integral(n_g-kappa phi_a) exp(-i theta)dtheta=0.

Taking their sum and difference proves (5.1). The full Gram formula (5.2) follows from minimizing on all of E: ddd197 proves E intersection T_a={0}; hence the Gram of (I-P_a)e_j is positive definite, and its normal equations are C times the coefficient vector = beta. No two-mode replacement of e_a occurs.

This proof uses no local rank-two hypothesis. It uses the accepted original canonical problem, and the strict amplitude phase term, in their actual scope.

## 3. A transverse bound for the actual source

Set V=B+xc, so exp(-i alpha)U=A x+iV. The physical current is exactly

    J=-A B grad x + A x grad B + A x² grad c
          -x(B+xc)grad A + rho² grad alpha.             (3.1)

For example grad(Ax)=A grad x+x grad A, and the two Axc grad x terms cancel. Thus the mixed x c terms, longitudinal phase and varying amplitude are all present. With B_y=ell b y^(ell-1), B_s=b' y^ell and (1.1),

    |J|² <= C[B²+x²|y|^(2ell-2)+x^4+rho^4].

After division by rho³, the second term is bounded by
C |y|^(2ell-2)/sqrt(x²+B²)<=C |y|^(ell-2), and the third by C|x|. This proves (3.2), including ell=2. Consequently, for every sufficiently small R and |y|<=R,

    integral_(-R)^R a j dx <= C,
    integral_(-R)^R |x| a j dx <= C(|B|+R²)<=C R².     (3.2)

These follow by integrating K_B(x)=B²/(x²+B²)^(3/2): its full mass is two and its absolute first moment is at most 2|B|. The bounded remainder contributes O(R) and O(R²), respectively. Every bound also holds for |f_a| with a fixed factor ||psi_a||_infinity. The exceptional slice y=0 can be omitted in integrations; the actual value a there causes no mass.

The accepted all-center estimate integral_(B_R)|f_a|<=C R² is retained from ddd197. The local estimate here explains its anisotropic concentration rather than replacing that result by a pointwise 1/r bound, which would be false in the layer.

## 4. Exact phase change, both signs of y and quantitative collapse

Fix s,y with 0<|y|<=R. Put sigma=sign B. Choose a fixed small h_0>0 so that

    h=h_0 sqrt(|B|)<=R,
    |x² c_x|<=|B|/2 for |x|<=h.                        (4.1)

Uniform bounds on b and c_x allow the same h_0 throughout the compact arc. Let beta be a continuous argument of A x+i(B+xc) on this x interval. Direct differentiation gives

    beta_x=A(x² c_x-B)/rho²,
    beta_y=A(x B_y+x² c_y)/rho².                       (4.2)

The first derivative never vanishes and has sign -sigma. The variable theta=sigma beta, with the appropriate 2pi lift, runs monotonically from pi+O(R) to O(R) as x goes from -h to h. At an endpoint, the ratio of the imaginary part to the real part is B/(A x)+c/A=O(sqrt(|B|)+R)=O(R), which proves these endpoint estimates.

We now estimate the transformed ACTUAL weight, without differentiating phi_a. Using the full metric,

    a j / |beta_x| = rho j |grad(alpha+beta)|²/|beta_x|.

Its principal x contribution is

    rho |beta_x|=A |B-x²c_x|/rho
               =A sigma sin beta+O(|x|+|c|)
               =A sin theta+O(R).                    (4.3)

The inverse-metric and Jacobian correction to this principal contribution is O(R), because rho|beta_x| is bounded. For the squared y contribution,

    rho beta_y²/|beta_x|
      <=C[ |x| |y|^(ell-2) + |x|³/|B| ]<=C R.         (4.4)

The first inequality uses rho>=c|x|, and (4.1) proves the last. Mixed metric contributions obey the same bound: rho|beta_y|<=C(|B_y|+|x|)<=CR, while rho|partial_s(alpha+beta)|<=CR. For the squared s contribution, its numerator is bounded by C rho^4 plus terms bounded by C(x²+|xB|)². Dividing by rho |B-x²c_x| bounds it by C[rho³/|B|+|x|³/|B|], which is O(R) on (4.1). Thus

    a j / |beta_x|=A sin theta+O(R)                    (4.5)

uniformly on the monotone interval, with an ordinary bounded error. This computation includes all longitudinal and mixed derivatives in (3.1).

The contribution outside |x|<=h, but inside |x|<=R, is at most

    C integral_(|x|>h) K_B dx + C R
       <= C B²/h²+C R <= C R.                         (4.6)

Since g(Xi(s,x,y))=g(gamma(s))+O(R), (4.5), the endpoint bounds and bounded phi_a imply

    integral_(-R)^R f_a(Xi(s,x,y))j dx=w_sigma(s)+O(R). (4.7)

All integrations of phi_a in this step are in the EXACT phase theta, including the small endpoint intervals; its Lebesgue null-set changes have zero contribution. No continuity modulus for phi_a has been assumed.

For a C¹ function K of the physical source point, first replace K(Xi(s,x,y)) by K(Xi(s,0,y)). Equation (3.2) bounds that error by C R²||grad K||_infinity. Equation (4.7) then gives the per-slice error

    C R (||K||_infinity+R||grad K||_infinity).           (4.8)

The extension to a supported test instead of a full interval follows by subtracting its value at x=0; (3.2) applies to the difference. Use an x interval of length comparable to R containing the support. All constants merely change by fixed factors.

It remains to freeze s and the physical geometry. For k_sigma(theta)=sin(theta)1_(0,pi)(theta), periodically extended with the appropriate orientation, its distributional second derivative is -k_sigma plus the two endpoint point masses. Consequently

    H_sigma''+H_sigma=phi_a(alpha)+phi_a(alpha+pi)

in distributions, and the right side is bounded. Its first derivative is the convolution with an L¹ derivative kernel. Therefore H_sigma is C^(1,1), with norm controlled by ||phi_a||_infinity. In particular w_±(s)-w_±(s0)=O(|s-s0|).

On |s-s0|,|x|,|y|<=C R, Taylor's formula gives

    Xi(s,x,y)=gamma(s0)+(s-s0)T(s0)+xN_1(s0)+yN_2(s0)+O(R²).

After integrating (4.8) over an (s,y) rectangle of area O(R²), freezing w and the chart adds at most C R³||K||+C R^4||grad K||. This proves (3.1) in the statement. Compactly supported tests eliminate artificial box-edge terms. Both signs of y are retained; changing y orientation exchanges the two half-rays exactly as stated.

## 5. The full three-dimensional potential value

The outgoing correction to the free potential is smooth near the compact interior arc by the accepted complete own-fluid Green construction. Remote source points are separated from the target. The difference Phi_k-N_0, N_0(X)=1/(4pi|X|), has bounded first derivative near zero. Each of these contributions has an O(r_h) value increment. We may therefore analyze the local Newton potential, retaining the smooth terms in the remainder.

Fix s0 and h=N_1 h_1+N_2 h_2, r_h=|h|. Split a local source ball into |X-gamma(s0)|<=C_0 r_h and dyadic annuli outside it. The actual all-center mass bound, and the same bound for the frozen plane measure, imply

    integral_(|X-Y|<b) |X-Y|^-1 d|f_a|(Y)<=C b.

The near increment for both actual and tangent source is thus O(r_h), including the displaced singularity. This is a potential estimate, not a bound on its derivative.

On an annulus of radius R>=C_0 r_h, apply (3.1) to a smooth annular cutoff times N_0(h-Y)-N_0(-Y). The test and its derivative are bounded by C r_h/R² and C r_h/R³. Its error is C r_h R. Summing the decreasing annuli is O(r_h). Taylor-expanding the remaining tangent-source increment to first order costs C r_h²/R³ times its O(R²) mass per annulus. The sum is O(r_h). Hence the only logarithmic term is

    h·integral_(C_0 r_h<|Y|<delta) Y/(4pi|Y|³) dm_s0(Y).

The t component vanishes by reflection. On the plane x=0, write t=R cos beta, y=R sin beta. The y angular integral is 2(w_+-w_-). The displayed expression therefore equals

    h_2 (w_+-w_-)/(2pi) log(delta/(C_0 r_h)).

This proves (3.3) with c_y=-(w_+-w_-)/(2pi). The sine integral over the entire circle is H_+-H_-, so the two parity formulas follow with exactly the sign of b in (3.4). This argument is in three dimensions and includes the full finite source remainder through (3.1).

The straight Fermi target and the normalized Xi target differ by O(r_h²). The accepted global modulus gives an O(r_h²(1+|log r_h|)) change, which is O(r_h). Thus either legitimate coordinate description gives the same coefficient and remainder.

## 6. Curve differentiation and the precise gradient boundary

Let N_epsilon be N_0 convolved with a nonnegative smooth radial unit-mass bump of radius epsilon. Ordinary differentiation and scaling give

    |D^j N_epsilon(Y)|<=C_j(|Y|+epsilon)^(-1-j),
    |D^j(N_epsilon-N_0)(Y)|<=C_j epsilon²|Y|^(-3-j)
       for |Y|>=2epsilon.                             (6.1)

The second estimate follows by Taylor's formula and the zero first moment of a radial bump. Let v_epsilon be the local source potential with this smoothed Newton kernel, plus the already smooth or twice-controlled remainder. Its curve restrictions converge uniformly to v_C, by the all-center O(R²) source bound.

At gamma(s0), the tangent derivative T(s0)·grad N_epsilon integrated against the frozen plane measure, with a fixed cutoff even in t, is zero for EVERY epsilon. For the actual-minus-tangent measure, apply (3.1) on each dyadic annulus. A tangent first-derivative kernel at radius R gives an error O(R), since its norm is O(R^-2) and its derivative O(R^-3). These errors are summable down to zero. For the difference of regularized derivatives, (6.1) gives errors O(epsilon²/R) on R>=2epsilon and O(R) on R<=2epsilon. Their sums are O(epsilon). The small regularized core obeys the same conclusion directly from (3.1) with a test of norm O(epsilon^-2) and derivative O(epsilon^-3). Separated cutoff terms are smooth. Thus

    ||(v_epsilon composed with gamma)' - D_C||_infinity<=C epsilon

on compact subarcs, for a continuous uniform limit D_C. Uniform convergence of the functions and their derivatives proves v_C is C¹ and v_C'=D_C. This is not a formal restriction of the ambient H¹ gradient.

For its modulus, differentiate the regularized curve potential twice. The principal term is T^T D²N_epsilon T. Against the frozen plane source it is bounded uniformly: integrate twice in t onto the fixed t cutoff, whose derivatives are separated from t=0. The actual-minus-tangent estimate (3.1) gives O(1) per annulus for this second-derivative kernel; summation gives O(1+|log epsilon|). The other curve term is gamma''·grad N_epsilon, bounded by the same logarithm using the O(R²) mass bound. Therefore

    ||(v_epsilon composed with gamma)''||_infinity
          <=C(1+|log epsilon|).

The Phi_k-N_0 remainder has locally bounded first derivatives and second derivatives bounded by C/|Y|; the latter are absolutely integrable against the source by the same mass bound. It obeys the asserted, weaker estimate too. Choosing epsilon=|h| and using the O(epsilon) first-derivative approximation proves (3.5). No derivative of phi_a enters this proof.

Away from C, (3.2) makes f_a locally bounded. The inverse-square kernel is locally integrable against a bounded density; splitting a small ball from its complement proves continuity of the gradient integral there. The accepted distributional derivative is this integral, so v_a is C¹ on the punctured tube.

At a point a distance r_h from C, all source points in a ball of radius c r_h have a<=C r_h^-ell. Indeed if |y| is comparable to r_h, then |B| is comparable to r_h^ell; otherwise |x| is comparable to r_h and K_B is bounded by C r_h^(2ell-3). Integrate the derivative kernel first on a ball of radius c r_h^ell: its contribution is O(1). On dyadic shells from this radius to a fixed delta, the all-center mass bound gives O(1) per shell. This proves (3.6).

If |h_1|>=tau|h|, the target is separated from the real-zero sheet at scale r_h, since the sheet's physical displacement from its tangent plane is O(r_h²). Near that target (3.2) is uniformly bounded; the rest of the source ball of radius C r_h is separated by c_tau r_h and has mass O(r_h²). Its gradient contribution is O_tau(1). On the far annuli (3.1) applies to the gradient kernel, giving summable O(R) errors. The tangent-source integral is the derivative coefficient already calculated in section 5. This proves (3.7).

Inside |x| on the order of |y|^ell, this near-gradient argument fails: the source height is on the order of |y|^-ell, not 1/r_h. An absolute derivative-kernel bound over the scales between |y|^ell and |y| can grow logarithmically. Tangential cancellation might improve it, but is not proved here. Thus (3.3) is not differentiated to claim a uniform bounded remainder, and an even-ell bounded-gradient conclusion remains unestablished.

## 7. Actual regulator measure and its power coefficient

We compute the regulator from the actual field before taking a limit. Direct differentiation, using LU=0, gives the nonnegative identity

    V_epsilon=(|J|²+epsilon²|grad U|²)/(rho²+epsilon²)²
                         +k²epsilon²/(rho²+epsilon²).  (7.1)

It is identical to the complete formula in ddd197, including the filled-core and k² terms. It is useful here because its numerator has no division by rho.

Put D²=B²+epsilon² and Q_0=A²x²+B². The principal expression is

    V_epsilon^0=A²(B²+epsilon²)/(A²x²+B²+epsilon²)².

It is derived from the normal component -AB grad x of J and the leading derivative of U, not from replacing U by a solution of a model PDE. By (1.1), rho²+epsilon² and Q_0+epsilon² are uniformly comparable and their relative difference is O(r). The smooth metric has the same relative error in the leading component.

Here are estimates which pay every omitted term. From (3.1), all nonprincipal current components have squares bounded by

    C[r² B²+x²|y|^(2ell-2)+x^4+rho^4],

where a term bounded by C r²B² absorbs the variation of grad x and A. The nonprincipal contribution to epsilon grad U has square bounded by C epsilon² r². The last assertion follows from grad U=exp(i alpha)A N_1+O(r). The terms rho^4/(rho²+epsilon²)² are uniformly bounded. For the y derivative, use

    integral_R x²/(x²+D²)² dx=pi/(2D),
    |y|^(2ell-2)/sqrt(b²y^(2ell)+epsilon²)
                                  <=C |y|^(ell-2).     (7.2)

Its integral in y is uniformly bounded because ell>=2. The x^4 term divided by (x²+D²)² is bounded on the fixed tube. The k² term is uniformly integrable, for example its x integral is at most C epsilon²/D<=C epsilon. Thus, apart from terms carrying r² V_epsilon^0, every squared error has uniformly bounded integral. Cross terms are controlled by Cauchy--Schwarz against the principal integral. Denominator/Jacobian errors carry O(r)V_epsilon^0.

The exact principal x integral is

    integral_R V_epsilon^0 dx=pi A/(2sqrt(B²+epsilon²)). (7.3)

Truncating to a fixed x interval changes its total y integral by a bounded amount. With y=(epsilon/|b|)^(1/ell)Y, the total principal mass in a transverse section is

    epsilon^(1/ell-1) pi A |b|^(-1/ell) I_ell+o(epsilon^(1/ell-1)).

The integral I_ell is finite because its integrand is O(Y^-ell) at infinity. The normalized principal measures concentrate at x=y=0: outside any fixed y neighborhood, (7.3) has bounded integral; outside any fixed x neighborhood the same follows directly. Hence their integrals against r or r² tend to zero after normalization. Their masses are uniformly bounded after multiplication by epsilon^(1-1/ell).

Now apply the error estimates preceding (7.3). The squared-error integral divided by the principal scale tends to zero; Cauchy--Schwarz shows the normalized cross terms also tend to zero. The O(r) denominator and volume errors vanish by concentration. This proves, against continuous compactly supported tests in the actual tube,

    epsilon^(1-1/ell) V_epsilon dX
         weakly tends to K_ell(s)ds delta_(x=y=0).     (7.4)

The same argument gives its uniform total-mass bound. No differentiated weak limit is being taken.

For a fixed bounded continuous H¹ w, (7.4) tested against chi|w|² proves the P limit. For fixed epsilon, expansion of the square and weak integration by parts gives

    E_epsilon^chi(w)-P_epsilon^chi(w)
       =integral chi(|grad w|²-k²|w|²)
           +integral |w|² grad chi·grad log rho_epsilon. (7.5)

This is valid first for smooth w, then by local H¹ approximation since epsilon is fixed and its multipliers are smooth. The cutoff has compact support in the actual shell, so no wall term is discarded. Moreover

    |grad log rho_epsilon|<=C/sqrt(x²+B²+epsilon²),
    integral_tube |grad log rho_epsilon|<=C.           (7.6)

To see the second inequality, first integrate x, obtaining C(1+|log(|y|^ell+epsilon)|), then integrate y on a fixed bounded interval; |log|y|| is integrable. The first term of (7.5) is fixed and finite, and the second is uniformly bounded by (7.6) and ||w||_infinity². Since epsilon^(1-1/ell) tends to zero, (7.5) proves the E limit in (4.1).

This argument proves a fixed-vector leading limit only. It has not produced an O(1) remainder: for larger ell, Taylor corrections may themselves have divergent lower powers. It also has not justified taking an infimum over epsilon-dependent resonance coefficients.

## 8. Entire-E boundedness, without a false invisible-block reduction

Fix a small open ball W in the active tube, separated from C, with chi>=c_W>0 and a>0 on W. Such a ball exists: on x=0, y nonzero sufficiently small, (3.1)'s -AB grad x term dominates its longitudinal O(B²) correction, so a>0, and continuity preserves positivity on a nearby ball.

The finite-dimensional form

    B_W(z)=integral_W rho²|grad(z/rho)|², z in E,

is positive definite. If it vanishes, the smooth function z/rho is constant on W, hence z=C rho there. Since Lz=0 and Lrho=a>0 on W, C=0. Accepted interior continuation in the connected shell gives z=0. Consequently B_W(z)>=c||z||_E² for any fixed norm on E. Smooth convergence of rho_epsilon to rho on W makes the regularized forms uniformly positive definite there for sufficiently small epsilon.

For each fixed epsilon, the full form E_epsilon^chi is also positive definite on E. A zero vector of that form would satisfy z=C rho_epsilon on an active open set. The exact expression (7.1) gives Lrho_epsilon=rho_epsilon V_epsilon>0 there, since k>0 and epsilon>0. Thus C=0 and then z=0. A finite-dimensional positive-definite quadratic therefore has a unique minimizing vector for v_a+E.

Suppose M_(epsilon_n) is bounded along a sequence epsilon_n->0, and write its minimizers z_n. On W the triangle inequality for the quotient gradients gives

    E_(epsilon_n)^W(z_n)
       <=2c_W^-1 M_(epsilon_n)+2 E_(epsilon_n)^W(v_a)<=C.

The final term is bounded because v_a is H¹ and rho is bounded away from zero on W. Uniform positive definiteness implies ||z_n||_E<=C. Pass to a subsequence converging in every smooth norm on the compact tube to one z in E. Off C all integrands converge pointwise; Fatou gives

    integral chi rho²|grad((v_a+z)/rho)|²<infinity.

This is an argument for the ENTIRE E; it uses no trace-block decomposition and no a priori control of minimizing coefficients.

Conversely, suppose w=v_a+z has finite unregularized local quotient energy for one fixed z. Because grad w is L², the relation

    rho grad(w/rho)=grad w-w grad log rho

shows that w grad log rho is L² with weight chi. Off C,

    grad log rho_epsilon=[rho²/(rho²+epsilon²)]grad log rho,

so the regularized integrands are bounded by
2chi|grad w|²+2chi|w grad log rho|². Dominated convergence proves E_epsilon^chi(w) tends to its finite unregularized energy. This proves (4.2), and shows that any bounded subsequence of minima implies boundedness for all sufficiently small epsilon. Its contrapositive is M_epsilon->infinity when no fixed finite-energy adjustment exists.

Now consider a fixed smooth z. If w_C=v_C+z|_C is nonzero at an active point, continuity bounds |w| below on a smaller arc and normal tube. On strips

    x=t |B|/A, 1<=t<=2, 0<|y|<delta,

the exact expression for rho shows |partial_x log rho|>=c/|B|. Indeed its numerator is A²x+(B+xc)(c+xc_x)=A|B|t+O(|B|r); its denominator is comparable to B². The true metric preserves this lower bound for |grad log rho|. The x strip has width comparable to |B|. Therefore integral chi |w|²|grad log rho|² dominates a positive constant times integral_0^delta y^-ell dy, which diverges. Finite energy forces w_C=0 throughout the active interval.

If ell is odd and c_y is nonzero at an active point, choose a smaller interval on which |c_y| is bounded below. After the only possible curve cancellation, (3.3) and smoothness of z give throughout the same strip

    w(Xi(s,x,y))=c_y(s)y log|y|+O(|y|).

The coordinate normalization changes this by only lower-order terms, because x=O(|y|^ell) and the physical normal displacement is (x,y)+O(y²). Thus |w|>=c|y log|y|| for sufficiently small |y|. The preceding gradient lower bound implies

    integral chi |w|²|grad log rho|²
              >=c integral_0^delta y^(2-ell)log²y dy=infinity. (8.1)

Every odd ell under consideration is at least three. Since grad w is L², this divergence is equivalent to divergence of its quotient energy; it cannot be canceled by the ordinary H¹ derivative term. No smooth fixed E vector cancels a y log|y| term. Equations (4.2) and (8.1) prove the whole-E divergence claim and the moment necessity (4.3).

When ell=2, c_y=0. If w_C=0, (3.3) gives |w|<=C sqrt(x²+y²) in the normalized chart. By (1.1),

    |w|²|grad log rho|²<=C(x²+y²)/(x²+y^4).

Its integral in (x,y) on a bounded normal rectangle is finite: the x² part is bounded, and the x integral of y²/(x²+y^4) is at most pi. Together with w in H¹ this proves finite quotient energy. This establishes the exact ell=2 criterion without giving a sharp minimum rate.

For ell>=3 the same upper test would involve integral |y|^(2-ell)dy, which is no longer finite. Thus zero moment and matched curve value alone do not pay higher sheet-jet conditions. A mode vanishing on C can still have a leading y^j sheet value, producing integral |y|^(2j-ell)dy. For ell=3 a first sheet jet is logarithmically costly; for ell>3 it has a power divergence. This is the concrete reason accepted84ae's bounded positive trace-invisible matrix cannot be reused.

For still higher ell, epsilon-dependent large coefficients can affect even the leading power. In the elementary transverse principal form, after y=(epsilon/|b|)^(1/ell)Y, an epsilon^(-j/ell) multiple of a y^j jet has nonzero limiting profile Y^j. Its squared integral against (1+Y^(2ell))^(-1/2)dY is finite precisely when 2j<ell-1. Even jets can correlate with the constant profile. This is a diagnostic of the missing multiscale Gram problem, not an assertion that an arbitrary such jet occurs in the actual E. Every actual E mode must be retained before a sharp minimum coefficient can be asserted.

## 9. Both original wall evaluations of the coefficient

Define B_l=Phi_k*(mu u_l(theta)). The density is bounded, compactly supported in the closed shell. Accepted a47c11bc04d476f2 supplies the actual layer identities

    p=S_+r in ALL of D_+, p=U+S_-q in G_-.

Insert each separately into (5.1). The integral of the free kernel's absolute value over either compact smooth complete wall is uniformly bounded in the other variable. Bounded mu and smooth q,r justify Fubini. This gives the two expressions in (5.3). Their difference is exactly

    integral_Omega mu u_l(S_+r-S_-q-U)=0.

It does not eliminate integral mu e_a u_l. That term carries every coefficient in (5.2). No p amplitude or prescribed source is changed.

For odd ell, changing variables in the sine moment gives

    integral phi_a(alpha+theta)sin theta dtheta
                     =(-sin alpha,cos alpha)·b_phi.

Hence (4.3) is (5.4), with the full p-e_a. If two alpha values are distinct modulo pi, the two real row vectors are linearly independent. Their two complex equations force both components of the complex vector b_phi to vanish. This is conditional on finite adjusted local energy. Neither the canonical normal equations nor delta_a²>0 imply that energy hypothesis, or its negation.

## 10. Source-defined curve average and actual value distance

Use the new smooth positive weight dnu_ell=eta K_ell ds. Because its support is compact inside the larger arc, the accepted Green kernel obeys

    |G_-(gamma(s),Y)|<=C(1+|gamma(s)-Y|^-1).

Let R_C(Y) be distance to the curve in its tube, and choose w_0(Y) comparable to 1+log_+(1/R_C(Y)) there and bounded away from the tube. Integration along the smooth curve gives

    integral_C |G_-(gamma(s),Y)|dnu_ell(s)<=C w_0(Y).   (10.1)

The second Schur estimate is

    sup_s integral_Omega a(Y)|G_-(gamma(s),Y)|w_0(Y)dY<=C. (10.2)

Here is its anisotropic check. In the tube use a<=C(K_B+1), integrate x first, and bound the singular kernel by C/sqrt((t-s)²+y²). The logarithmic weight is at most C(1+|log|y||), because R_C is comparable to sqrt(x²+y²)>=|y|. The x integral of K_B is bounded by two. The t integral of the remaining kernel is at most C(1+|log|y||). The final integral in y is bounded by C integral_0^delta(1+|log y|)²dy<infinity. The bounded part of a causes no larger singularity. Outside the tube, the pole is separated and a is integrable. This proves (10.2) in the actual geometry.

Weighted Cauchy--Schwarz, followed by (10.1)--(10.2), yields

    ||k_h||_a<=C||h||_(L²(nu_ell)).                    (10.3)

The same positive-kernel calculation proves absolute convergence of the double integral defining (v_C,h), since psi_a is bounded. Fubini in the accepted literal Green formula gives (v_C,h)=F_a(k_h). Projection gives F_a(k_h)=(p,Q_a k_h)_a, with all of E retained in Q_a.

Put zeta_h=Q_a k_h. It is orthogonal to U in H_a because U is in E. The two original layer identities therefore give

    (p,zeta_h)_a=(p-U,zeta_h)_a
                =(S_-q,zeta_h)_a=(S_+r,zeta_h)_a.     (10.4)

The compact density a conjugate(zeta_h) defines an H^-1 source: use weighted Cauchy--Schwarz and the all-H¹-to-H_a bound of ddd197. Its free potential has the accepted local-H¹ meaning and complete-wall trace. The wall pairings also equal the iterated integral in (10.4), because integral a|zeta_h| is finite and the integrated absolute surface kernel is uniformly bounded. Approximation in H_a by bounded functions identifies the weak trace pairing with this literal integral. This proves all of (5.5).

The finite-dimensional image H_C is closed in L²(nu_ell). The actually defined h_*=v_C-Pi_(H_C)v_C satisfies (v_C,h_*)=||h_*||²=d_C². The curve regularity already proved and smoothness of E show h_* is bounded and C¹ on the support, sufficient for the subsequent line-source argument. No rank-two smooth trace has been inherited. By (10.3), |(v_C,h)|<=C delta_a||h||, hence d_C²<=C delta_a².

The difference of the two wall expressions in (10.4) is (U,zeta_h)_a=0. Their agreement is therefore fully accounted for by the original source relation, and supplies no new sign. In particular a nonzero Q_a k_h does not determine its correlation with the fixed p. The actual value distance d_C is necessary for bounded energy and is sufficient at ell=2, but is not the unproved general sharp coefficient of M_epsilon.

## 11. Line radiation, original returns and the entire shell reconstruction

For bounded h define Z_h^out and its incoming conjugate-kernel version Z_h^in=k_h. Their absolute singularities near C are at most C(1+|log R_C|). Equation (3.2) and integration first in x show their squares are integrable against a dX; thus both belong to H_a. They are not H¹ across the curve in general.

To justify Green pairing, smooth h along s if necessary, then replace its line source h dnu_ell by a smooth nonnegative unit-mass normal bump of radius epsilon in a physical tube, with the true Jacobian in the denominator. The volume sources tend to h dnu_ell. Their outgoing and incoming Green responses converge on separated compact sets, at both complete walls, and in far field. They converge also in H_a. Indeed integration of the absolute Newton kernel first in s bounds each response by C(1+log_+(1/(R_C+epsilon))), at most C(1+|log R_C|). This square is a dX-integrable by (3.2), so dominated convergence applies for bounded h. Smoothing h afterward, or before the normal regularization, has the same limit; for h_* bounded continuity suffices. The accepted outgoing correction is uniformly smooth here because the line is separated from the inner wall.

For the smooth volume approximants f_(h,epsilon), incoming reciprocity gives

    F_a(Z_(h,epsilon)^in)=integral v_a conjugate(f_(h,epsilon)).

The right side tends to (v_C,h) by continuity of v_a. For the two outgoing fields, Green's second identity on the COMPLETE own fluid truncated by a remote sphere gives

    -F_a(Z_(h,epsilon)^out)+integral v_a conjugate(f_(h,epsilon))
           =2i kappa_ff integral_S² A_a conjugate(A_(h,epsilon)).

Both fields have zero inner value. The sign is fixed by the sphere integrand partial_R v_a conjugate(Z)-v_a partial_R conjugate(Z), whose FF4 limit is 2ik/(16pi²) times the far-field pairing. Pass to the limit using H_a convergence and the accepted separated exterior mappings. This proves (5.6), including its radiation term. Replacing k_h by Z_h^out in (10.4) gives both q/r evaluations with Y_h^out, so the difference has the claimed full-wall value.

Applying the smooth shell Green identity to the same approximants and each z in the ENTIRE E gives in the limit

    integral_Gamma+ t_h conjugate(r_z)
                    =integral_C h conjugate(z|_C)dnu_ell.

Zero extension into D_- gives L(Z_h^out)^0=-h dnu_ell+q_h delta_Gamma-. Its free representation and FF4 evaluation in direction d give

    <q_h,p|Gamma->=integral_C h conjugate(p|_C)dnu_ell-A_h(d).

These are auxiliary mathematical source responses, not added illuminations or measurements. For the original canonical response, ddd197's full source-defined Green law gives exactly (5.7). Its inner value is zero, but its inner conormal is retained.

For completeness the full signed shell sector can be displayed without introducing a general curve trace on H¹ series. Let (e_n,lambda_n) be the complete real Dirichlet Laplace eigenbasis and I_E={n:lambda_n=k²}. Put f_n=F_a(e_n), so f_n=0 for every n in I_E. The accepted dual-energy inverse is

    w_D=sum_(n notin I_E) f_n e_n/(lambda_n-k²) in H_0¹(Omega).

It retains the negative denominators below k². With h_(t_a) the homogeneous lift of traces (0,t_a) chosen L²-orthogonal to E, the actual field has

    v_a=w_D+h_(t_a)+e_v, e_v in E,
    q_va=q_(w_D)+q_(h_(t_a))+q_(e_v),
    r_(w_D)+r_(h_(t_a))+r_(e_v)=Lambda_+^out t_a.

All compatibility conditions integral_Gamma+ t_a conjugate(r_z)=0 remain. The function w_D has a continuous curve value through the identity w_D=v_a-h_(t_a)-e_v; we do not restrict its H¹ series term by term to the curve. Pairing this identity with h retains its complete E component, which vanishes only at h=h_* by the actual projection. Likewise every canonical coefficient remains inside Q_a and e_a.

A variational addition z in E has global zero-extension source q_z delta_Gamma- minus r_z delta_Gamma+. It is not the outgoing response to f_a, and it cannot be used to alter t_a, A_a, or (5.7). The global ddd197 cost at scale 1/epsilon still contains the entire outer trace, every regular interior nodal sheet and both wall terms. The rank-one local power is strictly smaller than 1/epsilon; no global upper estimate follows from it.

## 12. Completed local implication and the exact remaining source

The complete original source throughout this proof is

    f_a=a[p-sum_j(C^(-1)beta)_j e_j-m_g(theta)/lambda(theta)].

No part of its spatial residual, both-wall source or outgoing correction has been deleted. The half-ray calculation pays its local value asymptotic and the anisotropic regulator calculation pays the fixed-vector power coefficient. The full-space boundedness argument proves a new conditional restriction: for odd finite type, bounded adjusted local quotient energy forces the projected original first moment (5.4) to vanish. A nonzero moment forces the entire-E minimum to infinity. This behavior differs from accepted84ae's rank-two finite-energy comparison.

The response value remains the literal whole-source correlation (5.5). At h_* the complete outgoing comparison is

    F_a(Z_(h_*)^out)=d_C²-2i kappa_ff integral_S² A_a conjugate(A_(h_*)).

Neither a sign for this expression, a value of b_phi, bounded local energy, nor outer nonradiation has been derived from the original pair. The accepted positive gap alone determines none of them. Thus the finite-energy necessity is a usable conditional source restriction, but there is currently no physical estimate supplying its antecedent. A sharp varying-E energy coefficient, full layer-uniform gradient remainder, higher finite-type sufficiency and any forced occurrence of the arc remain explicitly open. No general N, X, CB or SC conclusion is asserted.
