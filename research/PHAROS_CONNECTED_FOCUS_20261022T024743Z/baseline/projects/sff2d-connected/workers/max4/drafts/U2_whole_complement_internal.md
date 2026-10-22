## 6. The complete physical complement, with both complex seams

This section proves (T1) using the SAME w_M fixed in Section 3.
In particular no finite coefficient or endpoint sequence is reselected.
The canonical estimates are the internally proved (F5) and (F7), with
    c_minus=min(nu_0,sqrt(3)/2)>0, c_plus=c_star/|D_1|>0.
They are conclusions of Section 4, not premises.

### 6.1 Exact local normal value and the retained incident remainder

At tangency g use the native arclength u increasing into shadow.
At g_1, du/ds=+1; at g_2, du/ds=-1. Both have X_g'(0)=d and
    d.nu_g(u)=kappa_g(0)u+O(u^2).
Put
    sigma=u/epsilon, y_o=t/epsilon^2,
    c_g=(2kappa_g(0))^(1/3), x=c_g^2 sigma/2, y=c_g y_o,
    E_g(u)=exp(iK[d.g+u]).
Here c_1=(2/(1-8eta))^(1/3) and
c_2=(2/(1+8eta))^(1/3). Since c_g^6/24=kappa_g(0)^2/6
and c_g^3/2=kappa_g(0), the leading incident envelope p_0
in Section 3 becomes exactly exp(-ix^3/3+i omega x y).
The scattered field becomes precisely the Fourier field in (F1).
The physical normalized normal derivative is
    omega^(-1)K^(-1)partial_t
       =epsilon omega^(-1)partial_(y_o).
Consequently the leading current at EACH tangency is
    j_(g,0)(u,K)=epsilon c_g E_g(u) F(c_g^2 sigma/2).       (W1)
Reversing the second tangential coordinate has not reversed the
material-to-fluid normal; there is no second minus sign in (W1).

The exact finite glancing field is mathcalG_g=p_c+mathcalS_g,
not the finite Taylor sum of its incident part. Both the normal
cutoff and bottom lift have zero normal derivative at the wall.
Writing G_(g,j)=p_j+S_(g,j), its wall current is exactly
    j_g=epsilon omega^(-1)E_g
        [sum_(j=0)^Q epsilon^j partial_(y_o)G_(g,j)(sigma,0)
                              +r^p_(g,Q)(epsilon,sigma)],       (W2)
where
    r^p_(g,Q)=partial_(y_o)p_epsilon(sigma,0)
              -sum_(j=0)^Q epsilon^j partial_(y_o)p_j(sigma,0),
    partial_(y_o)p_epsilon(sigma,0)
       =i omega epsilon^(-1)[d.nu_g(epsilon sigma)]
          exp(i epsilon^(-3)[d.X_g(epsilon sigma)-d.g-epsilon sigma]).
                                                               (W3)

Here is a uniform real-parameter Taylor proof of its needed bound.
The functions epsilon^(-1)d.nu_g(epsilon sigma) and
epsilon^(-3)[d.X_g(epsilon sigma)-d.g-epsilon sigma] have
removable singularities at epsilon=0. Indeed d.nu_g(0)=0,
d.X_g'(0)=1 and d.X_g''(0)=0. Taylor's integral formula and
fixed geometric derivative bounds give, for every fixed r,
bounds C_r(1+|sigma|)^(r+1) and C_r(1+|sigma|)^(r+3)
for their rth epsilon derivatives. The second expression is real
on the real wall, so its exponential has modulus one.
Repeated differentiation produces only a finite polynomial in
sigma. Taylor's integral remainder therefore yields
    |r^p_(g,Q)|<=C epsilon^(Q+1)(1+|sigma|)^P.              (W4)
The same reasoning includes the finite derivatives placed in
the table of Section 3.2. No exponential cost in |sigma| appears.
The estimate is uniform while |epsilon sigma| lies in a fixed
tangency chart. This covers both growing windows actually used.

For later use the complete finite wall decomposition is
    w_M=h_I j_GO+sum_g h_g j_g+h_S sum_g beta_g Z_g,        (W5)
where
    j_GO=omega^(-1)K^(-1)partial_t(p_c+S_GO)|_0,
    Z_g=epsilon B_g(u,epsilon) E_g(u)
                  exp(-z N integral_0^u E(v)dv),
    B_g=sum_(j=0)^Q epsilon^j omega^(-1)partial_y a_(g,j)(u,0),
    E(v)=a_1(2kappa_g(v))^(2/3), z=-i omega/2.
This is (P4) on J and the entire native G3 elsewhere. Every cutoff
is real, nonnegative and bounded, and h_I+h_1+h_2+h_S=1.
The two original carriers and every finite coefficient are retained.

### 6.2 Growing illuminated and shadow glancing windows

On -2rho_K<=u<=0, Gamma=0 and |sigma|<=2epsilon^(-delta).
The full-real LP2 bounds in Section 3.2 control every scattered
wall coefficient. The incident coefficients are derivatives at
epsilon=0 of (W3), so they too have finite polynomial growth.
Using the same finite P and delta P<1/2, (W2)--(W4) give
    |sum_(j=1)^Q epsilon^j partial_(y_o)G_(g,j)+r^p_(g,Q)|
       <=C epsilon(1+|sigma|)^P
          +C epsilon^(Q+1)(1+|sigma|)^P
       =O(epsilon^(1-delta P))=o(1).                      (W6)
By (F5) and (W1) the whole leading modulus is at least
c epsilon(1+|sigma|). Subtracting the error in (W6) proves
    |j_g(u,K)|>=c epsilon(1+|sigma|)
                    >=c'(epsilon+|u|), -2rho_K<=u<=0.    (W7)
Thus no finite illuminated interval is left unexamined.

A different estimate is essential on the shadow side. From (N1),
for sigma>=2 all TOTAL coefficients have
    G_(g,j)=exp(-z a_1c_g^2 sigma)W_(g,j)+R_(g,j),
    ||partial_(y_o)R_(g,j)||_2
          +||partial_(y_o)^2R_(g,j)||_2
       <=C(1+sigma)^P exp(-d_(2,g)sigma).                  (W8)
If h,h' are in L2(0,infinity), integration of (|h|^2)' to a
sequence tending to infinity on which h tends to zero gives
|h(0)|^2<=2||h||_2||h'||_2. Apply this to
h=partial_(y_o)R_(g,j). Thus (W8) controls its full wall
normal derivative; it is not a finite-pole approximation.
The polynomial W_(g,j) and its decaying normal profiles then give
    exp(d_(1,g)sigma)|partial_(y_o)G_(g,j)(sigma,0)|
       <=C(1+sigma)^P, sigma>=2.                          (W9)
Smoothness on 0<=sigma<=2 supplies a common finite bound there.

By (F7), the leading normal value satisfies
    |c_g F(c_g^2 sigma/2)|>=c_g c_plus exp(-d_(1,g)sigma).
On 0<=sigma<=2D log K, (W9) bounds the normalized sum of all
higher TOTAL terms by C epsilon(1+log K)^P. Formula (W4)
adds at most C epsilon^(Q+1)K^(C_D)(1+log K)^P after the
same exponential weight. Their sum tends to zero by the already
fixed Q. This argument does not use an absolute polynomial bound
for scattered terms next to an exponentially small leading field.

On this entire window the path from g is the shorter one, and
    N Gamma(u)=lambda epsilon^(-1)
                    integral_0^(epsilon sigma) kappa_g(v)^(2/3)dv
               =d_(1,g)sigma+O(epsilon sigma^2).           (W10)
Hence exp(N Gamma-d_(1,g)sigma)=exp(O(epsilon log^2 K))=1+o(1).
This restores the exact physical action rather than introducing
a new frozen-curvature weight. We obtain, at both tangencies,
    inf_(0<=u<=2D epsilon log K) exp(N Gamma(u))|j_g(u,K)|
                   >=c epsilon.                         (W11)

### 6.3 Entire illumination and its complex overlap

On illumination let mu_I=d.nu<0 and a=-mu_I>0. The reflected
coefficients have wall values A_0^r=-1 and A_j^r=0 for j>=1;
psi|_0=d.X and partial_nu psi=a. Differentiating the exact
finite reflected field at the wall therefore gives
    j_GO=exp(iK d.X)
        [2i mu_I+sum_(j=0)^(L_GO) K^(-j-1)partial_nu A_j^r|_0].
                                                               (W12)
The native ray charts have relative u,l radius comparable to a,
normal spatial radius comparable to a^2, and
|A_j^r|<=C_j a^(-3j). Cauchy's bound for one physical normal
derivative gives |partial_nu A_j^r|<=C_j a^(-3j-2).
Relative to 2a, its jth contribution is at most
C_j(Ka^3)^(-j-1). Since a>=c rho_K throughout the GO support
and K rho_K^3=K^delta, the full finite sum satisfies
    j_GO=T_I(1+O(K^(-delta))),
    T_I=2i(d.nu)exp(iK d.X), |j_GO|>=a                    (W13)
after increasing K_0. This covers a fixed illumination core and
its tails up to the glancing overlaps.

It remains to control the complex difference of j_g and j_GO,
because separate lower bounds would not control their mixture.
For each g choose chi_o supported in
    -4rho_K<u<-rho_K/2,
equal to one on a neighborhood of [-2rho_K,-rho_K], with
first two derivatives O(rho_K^(-1)), O(rho_K^(-2)).
Both native scattered fields are defined on this full buffer.
Let
    E_diff=mathcalS_g-S_GO, v=chi_o E_diff.
Their lower traces are both exactly -p_c, and both fields vanish
above 2h_K+2/K<b_K/2. Thus v has both zero end traces and its
zero extension is smooth and periodic on the entire collar.

Fix 0<gamma_0<(lambda/2)min kappa^(2/3).
There is a smooth real periodic varphi<=0, identically zero
near the target interval, such that
    |varphi'|<=gamma_0 N, |varphi''|<=C_0 N^2,
    exp(varphi)<=exp(-cN rho_K) on supp d chi_o.             (W14)
For an explicit construction, take a fixed smooth nonnegative
profile of u/rho_K, zero on a slightly enlarged target, bounded
below on the two cutoff buffers and constant beyond the chart.
Multiply its negative by a sufficiently small fixed multiple of
N rho_K, and extend the constant to the rest of the circle.
Its second derivative is O(N/rho_K)<=C N^2 because N rho_K
tends to infinity. All constants in (W14) are fixed.

The COMPLETE equation, including every forcing term, is
    P_Kv=chi_o(P_K mathcalS_g-P_K S_GO)+[P_K,chi_o]E_diff,
    [P_K,chi_o]E_diff
       =-2A^(-2)chi_o' partial_u E_diff
         -A^(-2)chi_o'' E_diff+A^(-3)A_u chi_o' E_diff.     (W15)
The first term in exp(varphi)-weighted L2 norm is O(K^(-T))
by f5 proof (22),(37); on this illuminated buffer Gamma=0.
All fields and derivatives in the second term are bounded by a
fixed K power because they are finite constructions. By (W14)
their weighted contribution is at most
K^(C_(Q,L_GO))exp(-cK^(delta/3)), hence O(K^(-T)).
There is no unknown actual source at the buffer in (W15).

Apply the native H^2 estimate (P5) with energy deficit 1/2,
the SAME width b_K=c_b log K/N, and weight varphi.
All its domain, slope and second-derivative hypotheses hold:
eventually C_* b_K<=1/8 and N/2>=2C_err/lambda.
For V=exp(varphi)v it gives
    ||V||_(H^2)<=C K^(2/3-T).
Using the explicitly scaled trace (P13) yields
    f=omega^(-1)K^(-1)V_t|_0
        =exp(varphi)chi_o(j_g-j_GO),
    ||f||_(H^(1/2))<=C K^(-T-1/6)(log K)^(-1/2).           (W16)
The full finite currents and their first tangential derivatives
are polynomially bounded; exp(varphi)<=1 and
|varphi'|<=C N. Consequently ||f||_(H^1)<=C K^(Q_0)
for one finite Q_0, allowed to depend on the already fixed L_GO,Q.
It enters no earlier choice. The critical Fourier inequality
(P19), proved internally, now loses only O(sqrt(log K)).
On the target varphi=0 and chi_o=1, so
    sup_(-2rho_K<=u<=-rho_K)|j_g-j_GO|
           <=C K^(-T-1/6)=o(rho_K).                       (W17)

This is a difference of FULL complex values, with both exact
carriers, every finite amplitude and (W3) included. On this
overlap (W5) is
    j_GO+h_g(j_g-j_GO)=T_I(1+o(1)),
and has margin c rho_K. This pays the illumination seam with
the actual finite construction, independently of any formal
phase identification. Formula (F6) supplies a compatible check:
K[d.X_g(u)-d.g-u]=-x^3/3+O(epsilon sigma^4), and
epsilon sigma^4 tends to zero because delta<1/8.

### 6.4 Shadow matching to the identical complete launch

On D log K<=sigma<=2D log K compare j_g to the same Z_g
in (W5). Expanding the native transport at u=epsilon sigma
and factoring exp(-z a_1c_g^2 sigma), its coefficients through
order Q are precisely the W_(g,j). To recall the carrying
identity from fact_id f5e1683a4b201c5b, proof Section 6.3:
if lower coefficients agree, the difference at order j is a
polynomial V_j-W_(g,j) satisfying
    (partial_sigma+z(H_g-a_1c_g^2))(V_j-W_(g,j))=0.
The reduced spectral gap kills its complementary highest
coefficient and then every lower coefficient. The remaining
ground component is constant. Its value is zero because native
C4 uses b_j(0)=<phi_0,W_(g,j)(0,.)>. Thus the comparison
includes every finite launch, not just the first coefficient.

The extra exponential in this Taylor expansion is
    exp(-z sum_(r>=1) E^(r)(0)epsilon^r sigma^(r+1)/(r+1)!).
The finite-profile derivative bounds along the full path justify
normal differentiation of its Taylor remainder. After the common
first-mode exponential, the remainder is bounded by
C epsilon^(Q+1)(1+log K)^P, with the harmless additional
exp(O(epsilon sigma^2)) factor. Keep also the entire R_(g,j)
in (W8), and the exact incident remainder (W4). Restoring the
exact action by (W10) gives
    sup_(D epsilon log K<=u<=2D epsilon log K)
       exp(N Gamma)|j_g-Z_g|
    <=C epsilon[
        epsilon^(Q+1)(1+log K)^P
        +(1+log K)^P K^(-Delta_d D)
        +epsilon^(Q+1)K^(C_D)(1+log K)^P]
      =o(epsilon).                                       (W18)
These are respectively the complete finite matching error,
the full spectral-complement normal trace, and the exact-plane
Taylor remainder. No term is replaced by a scattered-only
polynomial error. Normal cutoffs are one near the wall and the
bottom lift has zero wall normal derivative; their bulk defects
and the full off-layer incident field were already included in
the exact global residual (P3).

Uniformly along each entire fixed directed shadow path,
    B_g(u,epsilon)=B_(g,0)(u)+O(epsilon),
    B_(g,0)(u)=omega^(-1)c(u)^(3/2)/(D_A sqrt(c_g)),
    0<b_0<=|B_g(u,epsilon)|<=b_1<infinity.                 (W19)
This follows from the full finite coefficient bounds and native
C6; all their u derivatives needed later are also bounded.
At u=0, its leading value is omega^(-1)c_g/D_A, agreeing
with the derivative of W_(g,0)=Ai(c_g y_o-a_1)/D_A^2.
The modulus of the exact carrier of Z_g is exp(-N Gamma_g).

On the logarithmic seam, beta_g=1 and beta_(other)=0,
because their action fractions tend respectively to zero and
one. Formula (W5) is therefore exactly
    Z_g+h_g(j_g-Z_g).
By (W18),(W19) its exp(N Gamma)-weighted modulus is at least
b_0 epsilon-o(epsilon). The mixture is controlled only after
the two complete complex fields have been matched.

### 6.5 All other shadow points, terminal branches, and periodicity

On the shadow outside int J, the fixed difference between actions
has a positive minimum
    Delta_J=lambda min(-H(s_-),H(s_+))>0,
    |Gamma_1-Gamma_2|>=Delta_J, H=S_1-S_2.                 (W20)
At points beyond both shadow seams, h_S=1. The short branch has
action fraction at most 1/2, so its terminal cutoff is exactly one.
The long branch remains in the expression whether its cutoff
equals one, is transitioning, or is zero. Equations (W19),(W20)
give
    exp(N Gamma)|Z_short|>=b_0 epsilon,
    exp(N Gamma)|beta_long Z_long|
                      <=C epsilon exp(-N Delta_J).        (W21)
Thus the COMPLETE sum has margin b_0 epsilon/2 eventually.
On the derivative support of each terminal cutoff, the native
gap Gamma_g-Gamma>=A_sh/2 pays its full commutator; none
of those forces has been omitted from (P3).

The following covers the entire complementary wall, with one
and the same exact action weight throughout:
- the fixed illuminated core has a fixed positive margin by (W13);
- its GO tails have margin c rho_K by (W13);
- both illuminated seams have margin c rho_K by (W17);
- both growing illuminated glancing intervals have margin
  c(epsilon+|u|) by (W7);
- both shadow glancing intervals have weighted margin
  c epsilon by (W11);
- both shadow seams have weighted margin c epsilon by (W18),(W19);
- the remaining shadow complement, including every terminal
  transition, has weighted margin c epsilon by (W21).

These regions include all their endpoints. Their supports are
eventually disjoint except for the specified two-field overlaps.
To check periodicity, cut the boundary chart inside the illuminated
core, where only the single globally defined reflected construction
is active. This chart choice does not change s modulo 2pi.
Every original tangency carrier is used only on its proper
supported arc. No condition exp(iK 2pi)=1 is required.
We have proved for this entire finite approximation that
    inf_(s outside int J) exp(N Gamma(s))|w_M(s)|
                    >=c_0 epsilon.                       (W22)

Finally the global bound (P21) holds on the complete wall for
every real K>=K_0. Subtracting it from (W22) yields
    exp(N Gamma)|w_K|>=c_0 epsilon
                          -C K^(-5/3)(log K)^(-3/2)
                       >=(c_0/2)epsilon
on the entire complement. This proves (T1). Its error-to-margin
ratio is O(K^(-4/3)(log K)^(-3/2)).
The separate K^(-1) rectangle margin remains essential below;
it is not replaced by this stronger complement margin.


