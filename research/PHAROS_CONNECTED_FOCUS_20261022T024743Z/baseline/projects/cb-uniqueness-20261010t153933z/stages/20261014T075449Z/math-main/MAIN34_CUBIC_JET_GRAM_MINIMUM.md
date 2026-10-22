# MAIN34 — conditional exact cubic leading minimum with the actual first-jet image

PHAROS. Personal AUTHOR_UNVERIFIED continuation of MAIN32, not a new worker assignment or submission. Same actual U, canonical v_a, full E, fixed incident plane and both physical walls. N11's developing §§8A/8B have now been read in full; they reconstruct the quadratic minimum and MAIN32 cubic lower bound. This note goes further only under an explicit curve-matching hypothesis. It is not in the existing frozen A review, and receipt by N11 is not presumed. All accepted source/response dependencies retain the precise scopes stated in MAIN32. No mathematical code is used.

## 1. Actual conditional data and statement proposed

Use the ACTUAL cubic-type rank-one chart of MAIN32/N11:

 exp(-i alpha(s))U(Xi(s,x,y))=A(s)x+i[b(s)y³+x c(s,x,y)],
 A>0, b!=0, c(s,0,0)=0, Xi=gamma+xN1+yN2+O(x²+y²).

The source-defined actual response v is bounded, continuous and H1 locally. Assume its uniform carrying value estimate

 v(Xi(s,x,y))=v_C(s)+c_*(s)y log sqrt(x²+y²)+O(sqrt(x²+y²)). (34.1)

N11 supplies an author proof of this estimate for its original source; no acceptance is asserted here. Let chi(Xi)=eta(s)zeta(x,y), eta nonnegative smooth and nonzero with compact support inside the arc chart; zeta is smooth nonnegative and one near zero. Define

 E_e(w)=integral chi |grad w-w grad log sqrt(rho²+e²)|²,
 M_e=min_(z in E) E_e(v+z), L=log(1/e), rho=|U|.

EXTRA hypothesis: there is a FIXED z0 in E such that v_C+z0|_C=0 on {eta>0}. This is equivalent to the vanishing actual curve-distance condition in N11, not assumed for every matching obstacle pair. Retain the ENTIRE invisible space and its ACTUAL first-jet image

 K={z in E:z|_C=0 in L²(eta ds)},
 J={partial_y(z composed with Xi)(s,0,0):z in K}
                                      subset L²(domega),
 domega=eta(s) A(s)/|b(s)| ds.

The finite-dimensional image J is closed; it can be zero. No chosen eigenmode or unrealizable jet is inserted. Let Pi_J denote its complex Hilbert orthogonal projection, and use complex modulus norms with the positive real weight domega. The proposed exact leading formula is

 lim_(e->0) M_e/L³
     =pi[ ||c_*||²_domega/324
                    +dist²_domega(c_*,J)/108 ]
     =pi[ ||c_*||²_domega/81-||Pi_J c_*||²_domega/108 ]. (34.2)

In particular the lower coefficient of MAIN32 is attained at leading order only if the actual first-jet image contains c_*. If J=0 the fixed-adjustment coefficient pi/81 remains. Formula (34.2) is not a general source upper bound or a claim that c_* is nonzero.

## 2. What is inherited from the directly proved estimates

The exact actual-field current formula, not a model PDE, gives

 V_e=(|J_U|²+e²|grad U|²)/(rho²+e²)²+k²e²/(rho²+e²),
 V_e<=C[(y6+e²)/(x²+y6+e²)²+x²y4/(x²+y6+e²)²+1].       (34.3)

Here J_U=Im(bar U grad U), unrelated to the first-jet image J. The middle summand has uniformly bounded integral; all metric and leading-denominator errors relative to the first summand have an extra O(r), r=sqrt(x²+y²), and nonprincipal squared-current terms have uniformly bounded integral as in MAIN31/N11§7. Cross terms are controlled by Cauchy--Schwarz in that identity. The principal exact x integral is pi A/[2sqrt(b²y6+e²)].

For a fixed smooth member of E, all compact-chart C^j norms are bounded by a fixed norm on E. The actual off-curve positive form from MAIN32 gives, for the genuine minimizer z_e,

 ||z_e||_E²<=C(1+M_e).

Since the fixed comparison v+z0 is O(r(1+|log r|)), the calculation in MAIN32§6 proves M_e=O(L³). Therefore ||z_e||_E=O(L^(3/2)). These estimates retain every resonance. They do not say that coefficients in K are bounded.

## 3. A short inner strip pins the curve-visible coefficients

Choose a fixed complement H so E=H direct-sum K, and write

 z_e=z0+h_e+k_e, h_e in H, k_e in K.

Its residual curve value is a0_e=h_e|_C. Use an inner anisotropic strip

 e^(1/3)<=|y|<=2e^(1/3),
 x=e u/A(s),       u in [u0,u1], 0<u0<u1 fixed.         (34.4)

All coefficient bounds are uniform on the compact arc; |b| has positive bounds. On (34.4), rho_e² is comparable to e², and the exact numerator A²x+(b y³+xc)(c+xc_x) shows |partial_x log rho_e|>=c/e for small e. The metric/Jacobian are uniformly close to identity. The strip volume per s is comparable to e^(4/3).

From (34.1), smooth Taylor expansion and ||z_e||=O(L^(3/2)), throughout this strip

 v+z_e=a0_e+R_e, |R_e|<=C e^(1/3)L^(3/2).

The bound includes c_* y log r and all smooth first jets; no derivative of (34.1)'s remainder is taken. The elementary square inequality first discards the ordinary derivative at cost C||grad v||²+C L³e^(4/3), and then removes R_e at cost O(L³). The positive weight (partial_x log rho_e)² integrated over (34.4) is bounded below by c e^(-2/3). Consequently

 M_e >=c e^(-2/3)||a0_e||²_(L²(eta ds))-C L³,
 ||a0_e||_(L²(eta ds))<=C e^(1/3)L^(3/2).              (34.5)

The trace map on H is injective. Finite dimensionality and equivalence of the positive arc weights give

 ||h_e||_E<=C e^(1/3)L^(3/2)=o(1).                     (34.6)

This is the needed actual curve-visible control; it is stronger than simply declaring that a leading trace measure exists. The conclusion uses the fixed matching z0 hypothesis, and does not assign a curve trace to arbitrary H1 fields.

## 4. Lower limit retains the constrained first-jet space

Use MAIN32's two strips, for fixed K0>3 and 0<d<M<infinity:

 e^(1/3)L^K0<=|y|<=L^(-K0),
 x=|b||y|³u/A, d<=|u|<=M.

The exact metric/denominator calculation gives the positive x-weight
A/(|b||y|³) times u²/(1+u²)², up to a uniform factor1+o(1). Taylor expansion yields

 v+z_e=a0_e+y[c_* log|y|+a1_e]+O(|y|),
 a1_e=partial_y(z_e composed with Xi)|_C.

The O(|y|) is uniform for this family, since L^(3/2)|y|²<=C|y|. As in MAIN32, removing the weak ordinary derivative and this remainder costs o(L³). Pair the positive and negative y copies before discarding anything; their constant cross terms cancel exactly. Thus

 M_e >=(1-o(1))2J_(d,M) integral domega
        integral_(e^(1/3)L^K0)^(L^-K0)
              |c_* log y+a1_e|² dy/y-o(L³),            (34.7)

where J_(d,M)=integral_(d<=|u|<=M)u²/(1+u²)²du.

The bound M_e=O(L³) and completion of this scalar square imply
||a1_e/L||_domega<=C. By (34.6),

 a1_e/L = partial_y k_e|_C/L+o(1) in L²(domega),

because the fixed z0 derivative divided by L tends to zero as well. Hence along a subsequence its finite-dimensional J component converges to some a in J. No compactness of the full k_e/L vector is claimed; modes with zero first jet can still grow faster, and all were already controlled in the strip error by O(L^(3/2)).

Divide (34.7) by L³ and substitute t=-log y/L. Its interval converges to [0,1/3]. Strong finite-dimensional convergence and the explicit polynomial integral give

 liminf M_e/L³ >=2J_(d,M) integral domega
                                 integral_0^(1/3)|-c_* t+a|²dt.

Now let d decrease to zero and M increase to infinity, so2J_(d,M)->pi. For any complex a,c,

 integral_0^(1/3)|-ct+a|²dt
                 =|c|²/324+(1/3)|a-c/6|².             (34.8)

Minimizing the second term over a in the ACTUAL closed linear image J yields the right side of (34.2), since dist(c/6,J)=dist(c,J)/6. The subsequence argument applies to every finite normalized liminf. This proves the lower half without replacing J by arbitrary pointwise constants, unlike the weaker universal bound.

## 5. Matching upper limit from an actual fixed jet lift

Let a=Pi_J c_*/6. By definition of the finite-dimensional image, choose one FIXED z1 in K with partial_y z1|_C=a. This is an actual resonance vector; the statement does not assume an arbitrary prescribed jet is realizable. Use the comparison

 w_e=v+z0+L z1.

On the normalized chart it has

 w_e=y[c_* log|y|+L a]+R_e,
 |R_e|<=C r+C L r²+C|x|(1+L+|log r|),                (34.9)

in the part |x|<=|y|. The last term pays replacing log r by log|y| and any x-linear Taylor contribution; a simpler bounded multiple of r suffices for the fixed-response remainder. On |x|>|y| use the global bound |w_e|<=Cr(1+|log r|+L).

First consider the principal potential
V_e^0=A²(b²y6+e²)/(A²x²+b²y6+e²)². The exact x integral and both y signs show

 lim_(e->0) L^-3 integral chi V_e^0
                  |y[c_* log|y|+L a]|²
       =pi integral domega integral_0^(1/3)|-c_* t+a|²dt. (34.10)

For a direct limit proof, the region |y|<e^(1/3) is O(L²) by y=e^(1/3)Y and integrability of Y²(1+|log Y|²) on(0,1). On e^(1/3)<|y|<delta the weight differs from1/(|b||y|³) only on a bounded logarithmic transition region, giving O(L²); the substitution t=-log|y|/L then yields (34.10). Fixed outer cutoffs contribute O(L²). Smooth variation in s and the fixed positive bounds on A,b justify dominated integration.

Here are the needed error controls, so (34.10) is not a fixed-vector limit illegally applied to w_e. The x-tail |x|>|y| contributes O(L²), by V_e^0<=C/(x²+y6+e²), r~|x| and integrability of1+log²|x|. On |x|<=|y|, a fixed O(r) error has principal potential norm squared O(L), while the L r² error has norm squared O(L²). The x-linear terms have O(L²) or smaller norm by direct x integration (their x² factor removes its singularity). Cauchy--Schwarz against the leading O(L³) square makes each cross term o(L³). Thus (34.9) changes (34.10) only by o(L³).

Actual coefficient/Jacobian errors carry O(r)V_e^0. Against |w_e|² this has O(L²) integral: after x integration its near-layer integrand is bounded by C(1+|log y|+L)²dy instead of dy/|y|; the x-tail is integrable as above. For all squared nonprincipal current and e-gradient terms in (34.3), the unweighted integral is uniformly bounded, so their weighted integral is O(L²) because ||w_e||_infinity=O(L). Cross terms between these and the principal numerator cost at most O(L^(5/2)) by Cauchy--Schwarz, again o(L³). Terms with an extra r² principal factor obey the same conclusion. The k² term is uniformly integrable. This accounts for the actual current, all mixed/longitudinal geometry and filled core.

Finally the exact cutoff identity for fixed e gives

 E_e(w_e)-P_e(w_e)=integral chi(|grad w_e|²-k²|w_e|²)
                   +integral |w_e|² grad chi.grad log rho_e.

Its absolute value is O(L²): v is fixed H1, z0,z1 are fixed smooth vectors, ||w_e||_infinity=O(L), and integral_tube |grad log rho_e|<=C. This identity is used for each finite e and the family bounds are explicit. Therefore E_e(w_e) has the same normalized limit as (34.10). Minimizing M_e below this actual comparison and applying (34.8) proves the upper half of (34.2).

## 6. Scope, remaining checks and original-source meaning

This is a complete proposed asymptotic argument at the explicit cubic actual-arc and trace-matching hypotheses, not an independently checked or accepted result. Its real new input beyond MAIN32 is the inner-strip estimate (34.5), which forces the curve-visible part to vanish, while retaining the constrained first-jet image of all trace-invisible resonances. No higher jet is discarded: its coefficient bound and strip/upper comparison estimates pay it at lower order.

The coefficient c_* still comes from the SAME canonical phi_a and mu(p-e_a), and matching v_C still means the SAME full q/r source correlation has zero curve distance. Neither premise is forced by equal far fields in this work. Formula (34.2) gives a strictly positive leading cost when c_*!=0; global ddd197's1/e budget is compatible with that cost. It does not bound that budget above by o(log³), force c_*=0, remove outgoing radiation or supply an opposite inner-plane return. General N/X/CB/SC remain OPEN.

N11 already has its own complete bounded task. This note is saved as personal carrying mathematics and possible later scoped follow-up only; it does not amend its current assignment, require another review, or permit a second submission. All original clocks and source protections remain.
