# D009 — explicit full-profile trial for D007's actual source
AUTHOR_RESEARCH candidate derivation. This is NOT an adopted theorem, independent review or a claimed physical endpoint. It tests the finite variable-radius family already under study, without a new numerical experiment. D2 is asked to reconstruct/attack it.

## Claim being tested
Keep fixed R,h=pi/k,m>0 with m below D2's allowed beta cap, and b_i=m(R+ih)/N. Let N grow through admissible finite integers. Write L=log N. The proposed full actual density bound is
  ||v_j||_(l²X) <= C sqrt(N) L^(-2/3).
With the count-uniform L2 radiation operator bound proposed in D008, this would imply
  ||F_(1,N)-F_(2,N)-(F_1-F_2)||_L2 ->0.
Thus this formal fixed-m averaging family would NOT produce the advertised fixed fraction contraction as N increases. Finite-N small improvements and other designs would remain open.

## 1. A complete one-sphere rank-two trial, not prescribed charges
Set beta_i=b_i/h=m(i+R/h)/N, a_i=pi beta_i, c_i(xi)=cos(a_i xi.d), s_i(xi)=sin(a_i xi.d). Let S_ai be the full free sphere single layer in D2's exact X/Y norms. Define the BILINEAR moments
 M_c(a)=int c_a S_a^(-1)c_a, M_s(a)=int s_a S_a^(-1)s_a.
Parity makes both mixed moments zero EXACTLY on the whole sphere. Analyticity of S_a at a=0 in X->Y and its complete inverse, plus c_a=1+O_Y(a²), s_a=a(xi.d)+O_Y(a³), gives
 M_c=4pi+O(a), M_s=4pi a²+O(a³).
These follow from S0^(-1)1=1 and S0^(-1)(xi.d)=3xi.d. Shrink the fixed beta cap so Re M_c>=c0>0, Re M_s>=c0 a² and their absolute values/first derivatives have the corresponding upper orders. The analytic inverse and parity, not a truncation, pay these bounds.

Define the actual trial density
 tauhat_i=e^(-ikR){ S_ai^(-1)c_i/[1+(beta_i L/(2pi))M_c(a_i)]
                 -i S_ai^(-1)s_i/[1+(beta_i L/(2pi))M_s(a_i)] },
 vhat_i=sqrt(b_i)tauhat_i.
It solves EXACTLY
 [S_ai+(beta_i L/(2pi))(c_i tensor c_i+s_i tensor s_i)]tauhat_i
       =e^(-ikR)(c_i-i s_i).
Here tensor means f int f(.)tau(.), with no conjugation in the physical source integral. Denominators are bounded below by 1+c beta_i L and 1+c beta_i³ L through their real parts. Every sphere harmonic in S_ai^(-1)c_i and S_ai^(-1)s_i is retained. This is a lawful trial for a full complex forward system, not freely installed physical loading.

It follows that
 ||vhat||² <= C sum_i [beta_i/(1+c beta_i L)²
                       +beta_i³/(1+c beta_i³ L)²]
             <= C N[L^(-2)log(2+L)+L^(-4/3)]
             <= C N L^(-4/3).
The constants include fixed h,m,R. The last sum estimate follows by monotone-piece integral comparison on the arithmetic beta grid: the two continuum substitutions z=beta L and z=beta L^(1/3) give the displayed orders. The finitely shifted endpoint R/h changes only the constants. No finite mode or floating sum is used.

## 2. Residual of the FULL array
Split D2's leading operator into its Hermitian real part K and Hermitian imaginary part iJ. The latter has a count-uniform norm by the discrete Hilbert transform test D008; E and each old B_j already do as well. Their action on vhat is therefore O(sqrt(N)L^(-2/3)), not omitted.

For K, define
 f_c(beta)=beta M_c(pi beta)/[1+(beta L/(2pi))M_c(pi beta)],
 f_s(beta)=-i beta M_s(pi beta)/[1+(beta L/(2pi))M_s(pi beta)].
Uniformly on the fixed beta interval, |f_c|+|f_s|<=C/L and |f_c'|+|f_s'|<=C. The derivative formula is z'/(1+Lz/(2pi))² with z=beta M; the positive-real lower bounds pay the denominator. Thus for the actual arithmetic grid,
 |f(beta_l)-f(beta_i)|<=min(C|l-i|/N,C/L).

The real off-diagonal action is
 sqrt(b_i)/(4pi) [c_i sum_(l!=i) f_c(beta_l)/|l-i|
                     +s_i sum_(l!=i) f_s(beta_l)/|l-i|],
apart from the common phase. The local trial term replaces each sum by 2L f(beta_i). The difference-of-values part is bounded by
 C sum_(n=1)^N min(n/N,1/L)/n <= C log(2+L)/L.
The remaining factor H_(i-1)+H_(N-i)-2log N is bounded by
 C+|log(i/N)|+|log((N+1-i)/N)|.
Its squared sum weighted by b_i is O(N), since beta_i is bounded and these endpoint logarithms have finite squared integral (the few endpoint terms also obey this bound). With |f|<=C/L this part has l²Y norm O(sqrt(N)/L).

Therefore the complete real long-range residual is O(sqrt(N)log(2+L)/L). The actual old scattered source in g_j has norm O(sqrt(S_N))=O(sqrt(L/N)). Combining all pieces,
 ||A_j vhat-g_j|| <= C sqrt(N)L^(-2/3)
for large N. Applying the already proposed complete uniform inverse yields the claim on the ACTUAL v_j. This is not an isolated-sphere approximation.

## 3. Entire pair output if D008's radiation bound is closed
D2's exact resolvent difference and source bounds give
 ||v_1-v_2|| <= C sqrt(L/N)+C (L/N) sqrt(N)L^(-2/3)
             =O(sqrt(L/N)).
Also ||Q_1-Q_2||<=C sqrt(S_N)=O(sqrt(L/N)).
If ||Q_1||<=C independently ofN as in D008, the EXACT pair identity implies
 ||F_N-F|| <= C sqrt(L/N)+C sqrt(L/N)*sqrt(N)L^(-2/3)
            <=C sqrt(L/N)+C L^(-1/6) ->0.
All constants may depend on the ACTUAL two fixed backgrounds; no comparison inverse or source replacement occurs. Individual array far fields need not be small. The conclusion concerns their difference and shows why isolated positive first weights m/N cannot be substituted for solved charges.

## Scope and first remaining arrow
This is a candidate nonlinear SOURCE countertest for one complete finite disconnected family, using exact multiple scattering rather than only its Taylor derivative. It remains to be independently checked as an author calculation, especially the operator decomposition, weighted endpoint sums and full radiation identity. It does not say every finite N fails to improve, every positive array fails, or any legal CB pair is impossible. A connected, non-shared-wall realization and cumulative legal endpoint are not supplied. Original CB/SC remain unresolved.

