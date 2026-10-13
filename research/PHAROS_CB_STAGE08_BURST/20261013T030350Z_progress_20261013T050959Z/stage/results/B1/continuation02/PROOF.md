# B1 continuation02 — smooth passage through every simple zero

AUTHOR-UNVERIFIED continuation of the whole continuation01 theorem. No native call, descendants, computation or physical construction. The original body is preserved. Same Stage08, original T0 and account/model; the cancelled clock cutoff has no force.

The exact candidate family from continuation01 is

    L_n A=P A''+[P'+2 nu_n F]A'+[C+nu_n F'+g_n H]A=0,
    nu_n=n+3/2,  g_n=(n+1)(n+2)/(3 zeta),  n in 3N.

All coefficients are real smooth and periodic. At an actual simple zero s_j of P set x=s-s_j, p(x)=P(s_j+x)/x, and

    b_n(x)=[P'+2 nu_n F](s_j+x)/p(x),
    c_n(x)=[C+nu_n F'+g_n H](s_j+x)/p(x),
    rho_(n,j)=1-b_n(0)=-2 nu_n F(s_j)/P'(s_j).

Then the exact normalized equation is x A''+b_n(x)A'+c_n(x)A=0. Its smooth Taylor coefficients obey, for EVERY r>=1,

    r(r-rho) a_r
       +sum_(l=1)^(r-1) b_l(r-l)a_(r-l)
       +sum_(l=0)^(r-1) c_l a_(r-1-l)=0.                 (E1)

Here a_r=A^(r)(s_j)/r!, b_l=b_n^(l)(0)/l!, and c_l=c_n^(l)(0)/l!. In particular

    [P'(s_j)+2nu_n F(s_j)]A'(s_j)
       +[C(s_j)+nu_n F'(s_j)+g_n H(s_j)]A(s_j)=0.

If rho=m is a positive integer, the r=m row in (E1) is a genuine compatibility condition; it cannot be used to divide for a_m. The scalar obstruction and smooth realization/uniqueness proof, followed by all-zero cyclic matching, are developed below. Negative, zero, positive noninteger and positive-integer indicial cases will all be retained.

The MAIN_06 nonzero-drift positive-potential consumer is valid as a scalar ODE implication. Section 1 checks it and strengthens its two-phase consumer. Sections 2--7 prove the complete smooth simple-zero passage and cyclic constraint. Every assertion here remains author-unverified; R2's separate geometric audit has not been claimed completed.

## 1. Checked regular consumer, with the complete degree count

Assume in this section that P is nowhere zero. Put

    I=int_0^L F/P,  phi(s)=int_0^s F/P,
    Q=C/P-F^2/(4P^2)-P''/(2P)+P'^2/(4P^2),
    W=H/P-3 zeta F^2/P^2,
    y_n=sqrt(|P|) exp(nu_n phi) A.

The direct substitution from continuation01 gives

    y_n''+V_n y_n=0,  V_n=Q+g_n W,
    (y_n,y_n')(L)=exp(nu_n I)(y_n,y_n')(0).            (1.1)

For clarity, the cancellation before the square-root gauge is

    (P b')'+[C+g_n H-nu_n^2 F^2/P]b=0,
    b=exp(nu_n phi)A,
    nu_n^2=3 zeta g_n+1/4.

Both derivative endpoint multipliers in (1.1) follow because the logarithmic derivative P'/(2P)+nu_n F/P is periodic. Thus no periodic endpoint condition is imposed on y when I is nonzero.

Let g_*=g_3=20/(3 zeta), Q_-=max(-Q,0), and assume

    D(s)=W(s)-Q_-(s)/g_*>0 for every s.

Then V_n>0 for every allowed n. Define

    V_*=int_0^L (|W'|+|Q'|/g_*)/D.

For a nonzero complex solution the strictly positive energy

    E_n=|y_n'|^2+V_n|y_n|^2

obeys E_n'=V_n'|y_n|^2. The mixed terms cancel using the real coefficient V_n and its equation. Therefore

    |(log E_n)'|<=|V_n'|/V_n,
    E_n(L)=exp(2nu_n I)E_n(0),
    2nu_n |I| <= int_0^L |Q'+g_n W'|/(Q+g_n W)
                  <=V_*.                              (1.2)

The last inequality uses g_n>=g_* and W+Q/g_n>=D>0. Q_- need not be differentiable: no derivative of Q_- or D is used. This proves MAIN_06 with precisely its hypotheses, including its strict threshold 9|I|>V_* for exclusion of every single nonzero leading amplitude.

There is a stronger COMPLETE TWO-PHASE conclusion. If I!=0, the real Hill monodromy H_n has determinant one. Its required eigenvalue is exp(nu_n I)!=1. The other eigenvalue, if the required one exists, is exp(-nu_n I), which is distinct. Consequently the periodic real A-kernel has dimension exactly one or zero, and it is nonzero precisely when

    tr H_n=2 cosh(nu_n I).                            (1.3)

Equivalently the original A-monodromy has determinant exp(-2nu_n I)!=1 and cannot have a two-dimensional fixed space. Writing n=3ell, ell>=1, (1.2) gives the exact finite candidate count

    ell <= V_*/(6|I|)-1/2,
    N_*=max(0,floor(V_*/(6|I|)-1/2)).                 (1.4)

Thus the total real leading dimension is exactly

    sum_(ell=1)^N_* 1_{tr H_(3ell)=2cosh((3ell+3/2)I)}
       <=N_*.                                       (1.5)

In particular, D>0, I!=0 and

                         V_*<15|I|                 (1.6)

already give total real leading dimension at most one. The range 9|I|<=V_*<15|I| may leave one n=3 amplitude, but cannot supply the two real phase origins of the prescribed unit plane. Equality at 15|I| is not included; at that threshold degrees 3 and 6 both remain candidates. This strengthening uses the full all-degree two-phase filtration, not a claim that MAIN_06's single-amplitude threshold is wrong.

No condition in this section is asserted for arbitrary original geometry, and no gauge in this section will be continued through a zero of P.

## 2. Exact local smooth germ theorem

Fix an allowed n and one simple zero s_j. Use the normalized smooth b,c,rho from (E1), and suppress n,j. All local coefficients and solutions are REAL; complexification gives the complex version. A smooth germ means a function on a two-sided neighborhood, C-infinity through x=0, solving the UNDIVIDED equation everywhere.

If rho is NOT a positive integer, every a_r, r>=1, is uniquely determined by a_0 through (E1). There is exactly one real smooth germ for each a_0. Thus the germ space has dimension one, and a nonzero germ has a_0!=0. This includes rho<0, every negative integral indicial difference, the repeated root rho=0, and positive noninteger rho.

If rho=m is a positive integer, define t_0=1 and, for 1<=r<m,

    t_r=-[sum_(l=1)^(r-1)b_l(r-l)t_(r-l)
                  +sum_(l=0)^(r-1)c_l t_(r-1-l)]/[r(r-m)].

Define the exact finite-jet obstruction

    O_m=sum_(l=1)^(m-1)b_l(m-l)t_(m-l)
                   +sum_(l=0)^(m-1)c_l t_(m-1-l).      (2.1)

Then the full local data are

    O_m a_0=0,  a_m arbitrary,
    a_r=t_r a_0 for 1<=r<m,                           (2.2)

and all a_r for r>m follow uniquely from (E1). Every such formal jet is realized by exactly one smooth germ. Hence

    dim_R G_(n,j)=2 if rho=m in N and O_m=0;
    dim_R G_(n,j)=1 otherwise.                        (2.3)

When O_m!=0, every nonzero germ has a_0=...=a_(m-1)=0 and a_m!=0: its exact vanishing order is m. When O_m=0, one may choose basis germs u,v with

    u(0)=1, u_m=0,      v(x)=x^m+O(x^(m+1)).          (2.4)

The first three possible resonance obstructions illustrate that the point-value equation alone is insufficient:

    m=1: O_1=c_0;
    m=2: O_2=c_1+(b_1+c_0)c_0;
    m=3: t_1=c_0/2,
         t_2=((b_1+c_0)t_1+c_1)/2,
         O_3=(2b_1+c_0)t_2+(b_2+c_1)t_1+c_2.

All b_l,c_l in each line are evaluated for THAT n and THAT zero. In particular c includes both nu_n F' and g_n H. Neither the coefficient g_n nor any longitudinal geometry derivative is frozen when n changes.

### Necessity of the recurrence

The coefficient of x^(r-1) in xA''+bA'+cA is precisely (E1): the diagonal coefficient is r(r-1)+b_0 r=r(r-rho). Smooth differentiation at zero justifies every row without an analytic-coefficient assumption. There is only one possibly missing diagonal row, at r=m>0. Substitution of the lower rows gives exactly O_m a_0=0; the a_m coefficient in that row is zero. All later diagonal coefficients are nonzero. This proves the formal classification, but formal Taylor algebra alone does not yet prove smooth realization. The next section pays that step.

## 3. Smooth realization, and the absence of flat solutions

We give an elementary proof valid for C-infinity coefficients. No convergence of the formal Taylor series is assumed.

First any formal scalar jet (a_r) has a C-infinity realization A_0. Choose a smooth compactly supported cutoff chi equal to one near zero. Take the series

    A_0(x)=sum_(r>=0) a_r x^r chi(x/epsilon_r).

For each r choose epsilon_r>0 sufficiently small that the C^h norm of its term is at most 2^(-r) for every h<=r/2 (discard finitely many small r from this restriction). This is possible because the corresponding norms are bounded by constants times |a_r|epsilon_r^(r-h), and r-h>0. Then the series and each fixed number of derivatives converge uniformly. Its Taylor coefficients are exactly a_r, because every cutoff is one near zero and all terms of degree above a fixed derivative order have zero derivative at zero. This proves the required smooth jet realization directly.

For a jet satisfying (E1), f=xA_0''+bA_0'+cA_0 is flat at zero. We solve

    xw''+bw'+cw=-f                                      (3.1)

by a UNIQUE flat w, first on each side. Set v=(w,xw')^T. Then

    x v'=M(x)v+g(x),
    M(x)=[[0,1],[-xc(x),1-b(x)]],  g(x)=(0,-xf(x))^T.   (3.2)

For 0<t<=x<epsilon let U(x,t) be the ordinary fundamental matrix of v'=M(x)v/x on the punctured positive interval. Choose K with ||M(x)||<=K. The integral equation and Gronwall's inequality in the logarithmic variable give

    ||U(x,t)|| <= (x/t)^K.                             (3.3)

One can derive this bound directly by iterating the integral equation: its h-th term is bounded by [K log(x/t)]^h/h!, whose sum is (x/t)^K. Now set

    v(x)=int_0^x U(x,t)g(t)dt/t.                       (3.4)

For every integer N>K, flatness gives |g(t)|<=C_N t^N. The integral converges and is bounded by C_N x^N/(N-K). Since N is arbitrary, v is flat in value. Differentiating (3.4) on x>0 gives (3.2). That equation gives v'=(Mv+g)/x, again flat in value. Repeated differentiation inductively shows every derivative is flat, because division of a flat smooth function by x preserves flatness. Thus v extends C-infinity by zero at x=0. Its first row is xv_1'=v_2, so w=v_1 solves (3.1).

On x<0, put t=-x>0. Equation (3.2) becomes t d(v(-t))/dt=M(-t)v(-t)+g(-t), to which the identical construction applies. The two flat solutions glue smoothly at zero. Therefore A=A_0+w realizes the formal jet and solves the original normalized equation on both sides, including at zero.

For uniqueness, let v be a flat solution of the homogeneous system. For 0<t<x, v(x)=U(x,t)v(t); (3.3) and |v(t)|<=C_N t^N, N>K, imply v(x)=0 by taking t to zero. The negative side is identical. Thus there is no nonzero flat solution and two smooth germs with the same jet coincide. This proves all existence and uniqueness claims in Section 2.

The same proof works for a one-sided smooth solution: its Taylor data determine a unique two-sided smooth continuation. In the resonant case m>=2, A(0)=A'(0)=0 alone is NOT sufficient to determine it; the m-th Taylor coefficient may still be nonzero. But that coefficient has the same value from both sides in the signed coordinate x. One cannot independently choose two coefficients multiplying x^m on the two sides, or replace x^m by |x|^m without tracking the derivative sign. There is no arbitrary smooth restart at a simple zero.

For rho=0 the second indicial root coalesces with zero. The recurrence is still invertible at EVERY r>=1; any logarithmic or other nonsmooth branch is excluded by the C-infinity requirement. For a positive noninteger rho, a possible punctured power branch cannot be added as an independent smooth germ. These conclusions were proved by the jet/flat argument, not by an analytic Frobenius-series assumption.

## 4. All zeros: a finite, exact cyclic passage matrix for each degree

Assume P is not identically zero and EVERY zero of P on the circle is simple. If there are zeros, they are a finite even number J: otherwise compactness supplies an accumulation zero with derivative zero, and each simple zero changes sign. Number them cyclically s_1,...,s_J. The case J=0 is the regular monodromy of Section 1 and continuation01.

Fix one n in 3N. At each zero let d_(n,j) be (2.3). Use the canonical local jet bases above: a_0=1 when nonresonant; a_m=1 when obstructed resonant; and the two data (a_0,a_m)=(1,0),(0,1) when unobstructed resonant. Section 3 produces unique germs from these data. Choose disjoint sufficiently small neighborhoods [s_j-epsilon_j,s_j+epsilon_j]. Set

    E_(n,j)^- = columns (a,a') of that germ basis at s_j-epsilon_j,
    E_(n,j)^+ = columns (a,a') of that germ basis at s_j+epsilon_j.

These are real 2 by d_(n,j) matrices of full column rank. Indeed a nonzero germ whose value and derivative vanished at one punctured endpoint would vanish by regular initial-value uniqueness on that side, hence have zero full jet and vanish by Section 3.

On every complementary closed interval from s_j+epsilon_j to s_(j+1)-epsilon_(j+1), integrate the REGULAR companion equation

    d/ds (A,A')^T = K_n(s)(A,A')^T,
    K_n=[[0,1],[-(C+nu_n F'+g_n H)/P,
                         -(P'+2nu_n F)/P]],

and call its invertible real transfer matrix T_(n,j). The end interval wraps once through L; the coefficients are periodic. Define the block matrix B_n by the J vector equations

    (B_n c)_j = E_(n,j+1)^- c_(j+1)
                         -T_(n,j)E_(n,j)^+ c_j,
    c_j in R^d_(n,j),    j modulo J.                  (4.1)

Thus B_n has 2J rows and sum_j d_(n,j) columns. Every local resonance obstruction is built into its column spaces. EVERY zero, EVERY regular interval, and the cyclic endpoint condition occurs in (4.1).

There is an exact linear isomorphism

    ker_R B_n  <-->  K_n^sm
       ={A in C-infinity(R/LZ;R): L_n A=0},
    dim_R K_n^sm = nullity_R B_n <= min_j d_(n,j)<=2.   (4.2)

To prove surjectivity, use c_j to form the smooth solution near each zero, and solve the regular equation from its right-hand state along the next interval. Equation (4.1) makes this agree with the next smooth germ in both regular Cauchy data; regular uniqueness gives agreement on overlaps. The last vector equation glues the period. Conversely every global solution has unique local germ coordinates and obeys every equation. Injectivity is immediate; also restriction of a global solution to any one germ is injective by successive uniqueness through all intervals and zeros. This proves the bound in (4.2).

This is a finite ordinary-transfer calculation for each n, not an undefined choice of a singular fundamental matrix. Changes of germ bases only multiply block columns by invertible matrices, and changes of epsilon_j compose with invertible regular transfers. Therefore the kernel dimension is independent of those choices. The neighborhoods may depend on n; no uniform large-degree existence radius or transfer norm is claimed or needed for this exact dimension statement.

The COMPLETE total leading dimension, before imposing any later jet equation, is

    D_lead = sum_(n in 3N) nullity_R B_n.              (4.3)

The sum may be infinite. Formula (4.3) is an exact upper container for all physical leading origins, not a claim that its elements lift to actual Helmholtz germs. It is useful with all-degree estimates such as Sections 1, 6 and 7; merely knowing each summand is at most one does not bound the sum by one.

## 5. The genuinely two-dimensional resonant monodromy

If any d_(n,j)=1, (4.2) already proves the same-degree dimension bound one, but the rest of the matrix constraints remain necessary. Suppose instead d_(n,j)=2 for EVERY zero. Thus each rho_(n,j)=m_(n,j) is a positive integer and each O_(n,j)=0. Each E^- is now invertible, so the UNIQUE smooth passage is the genuine invertible matrix

    S_(n,j)=E_(n,j)^+ (E_(n,j)^-)^(-1).               (5.1)

Compose these passages and regular T's once around the oriented circle, starting at a punctured base point, to obtain M_n. Then

    dim_R K_n^sm = dim ker(M_n-I_2).                  (5.2)

Its determinant contains a discrete resonance sign that must not be discarded. Let

    I_PV=PV int_0^L F/P,

where the principal value uses symmetric arclength excision at EACH simple zero. This finite value exists. For the local basis (2.4), the Wronskian is

    W_j=u v'-u'v=m_j x^(m_j-1)(1+O(x)).

On the punctured interval W_j'=-(P'+2nu_n F)W_j/P. Since its residue is 1-m_j, the quotient W_j/x^(m_j-1) is smooth and nonzero through zero and has logarithmic derivative

    -[(P'+2nu_n F)/P-(1-m_j)/x].

Consequently passage from -epsilon_j to +epsilon_j contributes determinant

    (-1)^(m_j-1) exp(-int_(-epsilon_j)^(epsilon_j)
                  [(P'+2nu_n F)/P-(1-m_j)/x] dx).

Multiplying by all regular-interval determinants proves

    det M_n=(-1)^(sum_j(m_j-1)) exp(-2nu_n I_PV).       (5.3)

Here PV int P'/P=0: integrate log|P| on each cut interval, telescope its outer endpoints, and use |P(s_j+epsilon)|/|P(s_j-epsilon)|->1. Thus (5.3) includes every endpoint contribution.

A two-dimensional periodic kernel at degree n therefore requires ALL of:

    rho_(n,j) in N and O_(n,j)=0 for every j;
    sum_j(m_(n,j)-1) even;
    I_PV=0;
    M_n=I_2.                                         (5.4)

The first three conditions do not imply the last. If the parity is odd or I_PV!=0, the dimension is at most one. This is only a same-degree consequence; Section 4's sum and the next all-degree estimates are still needed for the two-phase question.

## 6. An exact signed energy with ALL simple-zero point terms

The following identity has no division by P. For any smooth periodic real or complex solution, put sigma(s)=sign P(s) off the zeros. Integrating on every sign interval gives

    int_0^L |P||A'|^2
      =int_0^L sigma(C+g_n H)|A|^2
              -2nu_n sum_j sign(P'(s_j))F(s_j)|A(s_j)|^2
      =int_0^L sigma(C+g_n H)|A|^2
              +sum_j |P'(s_j)|rho_(n,j)|A(s_j)|^2.     (6.1)

Indeed L_n A=(PA')'+nu_n[2FA'+F'A]+(C+g_nH)A. The real part of the drift term multiplied by conjugate A is nu_n(F|A|^2)'. The P A' conjugate-A endpoint term tends to zero because A is smooth and P vanishes. At s_j the jump of sigma is 2sign P'(s_j), giving exactly the displayed point term. None of these terms is an optional defect or a deleted endpoint.

An explicit degree-independent sufficient coefficient class is

    sigma H<=0,
    sigma(C+g_3 H)<=0 on every regular interval,
    F(s_j)/P'(s_j)>=0 for EVERY zero,                 (6.2)

with (F,C,H) not all identically zero. All inequalities concern the ACTUAL coefficients. They are NOT consequences of CB topology or of a simple zero. Because g_n>=g_3 and rho_(n,j)<=0, every term on the right of (6.1) is nonpositive. Hence A is constant on every regular interval, and continuity across all zeros makes it one common constant.

Here is the exact resulting classification, which compares ALL n:

* If C+g_3 H is not identically zero, no degree has a nonzero kernel: its signed value is strictly negative on an open regular interval and forces that constant to zero.
* Otherwise C=-g_3 H. If H is not identically zero, every n>3 is excluded. For n=3 a nonzero constant additionally requires F'=0 from the full differential equation and F(s_j)=0 from every point term. Since there is at least one zero, these conditions force F identically zero. If F=0, the constants give exactly one real n=3 kernel.
* If H is identically zero as well, then C=0. A nonzero constant requires F'=0 and F(s_j)=0, hence F=0. This is precisely the excluded fully degenerate case (F,C,H)=(0,0,0), in which constants occur at EVERY degree.

Therefore under (6.2) and the stated nondegeneracy,

             sum_(n in 3N) dim_R K_n^sm <=1.           (6.3)

More precisely the sum is one exactly in the possible coefficient case F=0, C=-g_3 H, H not identically zero; otherwise it is zero. This is a new singular-P sufficient class and a complete all-degree bound. The proof does not assert that any original geometry realizes the class, and the positive-residue cases excluded from (6.2) remain in the general passage theorem.

## 7. Retaining useful positive resonances in the energy filter

The sign condition on F/P' in (6.2) can be relaxed DEGREE BY DEGREE using the exact obstruction. Keep only the two signed bulk inequalities in (6.2). For a particular n suppose every zero with rho_(n,j)>0 satisfies

    rho_(n,j)=m_(n,j) in N,  O_(n,j)!=0.              (7.1)

Section 2 then forces A(s_j)=0 at each such zero. Their positive point terms in (6.1) vanish for an actual smooth solution; the remaining point terms are nonpositive. Thus every solution is again constant. If ANY positive-residue zero exists, that constant is zero. If any negative-residue zero exists, its negative point term likewise forces zero. If all residues are zero, the exact constant-solution test from Section 6 remains.

Define the explicit remaining degree set

    B_bad={n in 3N: for some j, rho_(n,j)>0 and
       [rho_(n,j) is not an integer OR O_(n,j)=0]}.     (7.2)

In (7.2), O is only evaluated when rho is a positive integer. If F is not identically zero, every degree OUTSIDE B_bad is excluded: a nonzero endpoint F gives one of the strict/forced-zero cases just described. If F vanishes at every zero, all residues are zero. A nonzero constant then forces sigma(C+g_n H) to vanish on every regular interval, since it is nonpositive and its integral must be zero. Hence C+g_n H=0 everywhere, and the FULL equation forces F'=0, so F=0 after all. Thus under the two bulk inequalities and F not identically zero,

    D_lead=sum_(n in B_bad) nullity B_n.               (7.3)

If B_bad is finite, (4.1) is now a finite complete all-degree test, with the exact bound sum of its finitely many nullities. If that sum is at most one, the two-phase consumer applies. Finiteness of B_bad is an ADDITIONAL condition; no arithmetic, sign or vanishing statement for the actual residues is assumed. An unobstructed positive resonance cannot be treated as an obstructed one, and a positive noninteger residue still carries its single nonzero-value smooth branch.

The direct signed-energy method fails in the remaining cases for a precise reason: the positive term |P'(s_j)|rho_(n,j)|A(s_j)|^2 in (6.1) can survive. The all-zero matrices still constrain it, but (6.1) alone has no upper bound or cancellation for that term. Dropping it would manufacture a false all-degree exclusion.

## 8. Conditional original-source consumer and exact remaining arrow

The continuation01 coefficient formulas and all its previous conclusions are retained unchanged. Its actual curved third-angle data are

    K=-kappa1-2epsilon zeta kappa2, T=kappa2-2epsilon zeta kappa1,
    delta=2(b2-epsilon b1)/zeta, e=b1+epsilon b2,
    P=K-delta, F=delta'+tau(3T-8e),
    H=Lambda+3zeta[8tau e'-(K+delta)tau^2],
    C=(|kappa|^2P+P''-delta'')/4-k^2delta
                       -tau'T/4+4tau e'+(delta-9K/4)tau^2,
    Lambda=24[(d2-epsilon d1)-(c2 r2-epsilon c1 r1)
                                      -(b2^3-epsilon b1^3)],
    r1=(b1 cos alpha-b2)/zeta, r2=(b1-b2 cos alpha)/zeta.

Here b_i,c_i,d_i are the factorial-normalized t^2,t^3,t^4 wall coefficients, epsilon=cos(3alpha), zeta=sin alpha, and every original wall and one-sided physical region has the scope printed in continuation01. The independent check of these general curved coefficients is assigned to R2. This continuation has checked the scalar consequences; it has not replaced R2's task or claimed a native geometric theorem.

For an actual hypothetical equal-data pair in that exposed class, the inherited physical entrance supplies the two-dimensional REAL space span{Re U,Im U}, with no nonzero constant real combination vanishing on a fluid open set: along rd the original coefficient-one plane gives sin(kr-theta)+O(r^-1) for every rotated imaginary phase. Its smooth zero-wall finite-order argument supplies a finite normal leading degree for each nonzero member. The decreasing normal-order filtration of this TWO-dimensional real space stabilizes at zero, and each degree-n quotient injects into K_n^sm. Hence

                         2 <= D_lead.                 (8.1)

The elementary filtration assertion does not require every K_n^sm element to be physically realizable; necessity is enough. To see its total dimension directly, the subspaces with all normal sections below n zero form a decreasing chain inside a two-dimensional space. Its intersection is zero by finite order. Each nonzero drop is measured injectively by its first section, and the sum of drop dimensions is two.

Consequently the regular class (1.6), the singular class (6.2)--(6.3), or the exact finite test (7.3) with total nullity at most one excludes equality of the original complete far fields, CONDITIONAL on the whole inherited geometric/physical entrance. On the accepted planar f240adcc527d81d1 scope, the printed necessary equation can be used directly with its exact coefficient identification; that accepted scope is not the general twisted curve.

No construction of an obstacle, physical field, density or incoming wave appears here. Original own exteriors, complete Dirichlet walls, hidden fluid and every later resonance remain as in the fixed problem. The amplitude family is a necessary container and does not prescribe higher amplitudes or claim a material Helmholtz extension.

FIRST UNPAID GENERAL IMPLICATION: for arbitrary original curved third-angle geometry, prove that its COMPLETE original-source amplitudes satisfy a total leading-dimension restriction across the actual B_n for all n, especially when the positive simple-zero point terms survive. The exact passage has now been paid at the scalar level; arbitrary continuation at singular P is not an available escape. Multiple/infinite-order zeros or zero arcs of P, and other rational angles, remain outside this new scalar simple-zero theorem.

CONCRETE UNUSED NEXT INPUT: for the actual coefficients, the finite-jet obstructions O_(n,j), regular-interval transfers T_(n,j), and the later coupled two-wall resonant equations are now separate explicit inputs. A full-source relation or an all-n estimate controlling the surviving positive point terms / residual B_bad matrices would reduce the total dimension. Neither the new accepted axial source-budget theorem nor MAIN_06 supplies that bound automatically. No frozen max2 packet has been read or reviewed.

Natural boundary: the complete smooth simple-zero passage, cyclic matrix, determinant sign, all-degree signed-energy class and integrated regular Floquet consumer are proved here as AUTHOR CANDIDATES. Native submission and acceptance: NONE. General N/X/CB/SC remain OPEN.
