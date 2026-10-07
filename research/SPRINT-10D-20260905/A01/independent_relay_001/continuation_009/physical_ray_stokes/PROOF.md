# The full actual second-order contrast on the physical imaginary ray

Author: azimuthal_audit (Peirce), GPT-6 Astra/ultra. Continuation 009.
This is a new bounded calculation for the prescribed canonical two-sphere first-order solution. All carrying sources are complete mathematical proofs, not native-verifier verdicts. No frozen continuation-008 file is changed.

## 1. Exact assertion and carrying data

Normalize k=1. Let a<b be the first two positive roots of j1, and use the exact canonical first-order solution of COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md. Retain the exact standing comparison, first-radiation correction, finite-index conventions, angular transforms, and complete actual load of ACTUAL_COMPLETED_CONTRAST.md. Those complete proofs are required dependencies of this theorem, with exact byte bindings in SOURCE_BINDING.json. Their previously proved strict-sector asymptotic is not used to infer a boundary value.

Put

    xi=a/b, beta=b^2/a, C=xi/[2b^2(1-xi^2)],
    A_a=C, A_b=C xi,
    gamma_a=2bC/(1-xi^2), gamma_b=xi^3 gamma_a,
    chi_a^3=b^4/a, chi_b^3=b^3,
    kappa_R=j1'(R)=sin(R)/R=cos(R),
    B_*=1/(kappa_a a xi^4)-1/(kappa_b b xi^2).

Here kappa_a<0<kappa_b, so B_*<0. All constants A_R,gamma_R,chi_R are positive. The operation # is f#(t)=conjugate(f(conjugate(t))), and Ev f=(f(t)+f(-t))/2.

The actual central defect, in the positive basis Psi P_l'(t), is

    N(t)=sum_(l>=2) n_l P_l'(t),
    n_l=Re(tau_l)q_(a,l)-q_(b,l),
    tau_l=h_l(b)/h_l(a).

Precisely, let W^(1)=p+V_p be the common canonical first total field for the additive plane direction, and set L_R=f_R partial_r W^(1) on r=R. Then

    q_(R,l)=Im { integral_(S^2) L_R conjugate(Psi P_l')dOmega
                                      /[4pi l(l+1)/(2l+1)] }.

These are the complete load coefficients of SECOND_ORDER_RANGE_AUDIT.md. In particular n_l is real and N#=N. For the interpolation direction W^(1)-U0, the change -kappa_R f_R Psi has zero imaginary coefficient in this formula, so it gives the same q_(R,l). The whole-field construction and complete first-radiation reduction give an entire N. This is the same N, with the same sign convention, as in the complete M46 contrast proof.

For T>0 set

    r=(b^3 T/4)^(1/3),
    w_+=r exp(i pi/3),  w_-=r exp(-i pi/3),
    Phi(r)=3sqrt(3)r/2+2pi/3,
    C_*=8 A_b gamma_b B_*/sqrt(3) != 0.

We prove the actual, full-series asymptotic

    Ev N(iT)=C_* r^5 exp(bT+3r/2)
                        [cos(Phi(r))+O(1/r)].                 (1.1)

The remainder is additive: its absolute value before normalization is bounded by a fixed constant times r^4 exp(bT+3r/2), for every sufficiently large real T. No division by a cubic oscillatory factor occurs.

For n>=1 define

    r_n=4pi(n-1/3)/(3sqrt(3)),  T_n=4r_n^3/b^3.             (1.2)

Then Phi(r_n)=2pi n. Consequently, for all sufficiently large n,

    |Ev N(iT_n)| >= (|C_*|/2) r_n^5 exp(bT_n+3r_n/2).      (1.3)

Since N#=N, Ev N(iT)=Re N(iT), so the same lower bound holds for |N(iT_n)|. In particular neither of these values admits a bound C(1+T)^M exp(bT) for any fixed C,M along the whole positive imaginary ray. This is a statement about this auxiliary base and this full actual defect, not unrestricted obstacle uniqueness.

## 2. The complete load retained throughout

For clarity, the exact carrying reduction used here is recorded before any asymptotic operation. Let nu_l=y_l(b)/y_l(a) on the large tail, with the prescribed real finite extension, and let V(P_l')=nu_l P_l'. Pi removes l=1. With d_l=l(l-1)/[2(2l+1)] and p_l=(-i)^l, set

    e_l^0=nu_l-nu_(l-2), Delta_l=j_l(b)-nu_l j_l(a),
    v_l=-Delta_l/y_l(a), s_l^0=-(Delta_(l-2)+Delta_l)/(2e_l^0),
    (Q_v s)_l=[(1+2d_l)v_l+(1+2d_(l-2))v_(l-2)]s_l
              +2d_(l-2)v_(l-2)s_(l-2)+2(1+d_l)v_l s_(l+2),
    I_l=-[(Q_v s^0)_l+(v_(l-2)j_(l-2)(a)+v_lj_l(a))/2]/e_l^0,
    f_l^0=s_l^0+s_(l+2)^0,
    w_(a,l)^0=I_l+I_(l+2),
    w_(b,l)^0=nu_l w_(a,l)^0+v_l f_l^0,
    K_a^0=sum p_l f_l^0 P_l'',
    K_b^0=sum p_l nu_l f_l^0 P_l'',
    W_R^0=sum p_l w_(R,l)^0 P_l''.

All finite coefficients are the actual carrying conventions, not a redefinition by these large-tail quotients. Let mu_l=y_l'/y_l and J_l^0=1/(R^2 y_l^2), again with the prescribed finite extensions. Superscripts 0 and 2 mean diagonal action in P_l and P_l'' respectively. Write

    D_R f=(mu_R)^0((1-t^2)f)-(1-t^2)(mu_R)^2 f,
    Q_R f=(J_R^0)^0((1-t^2)f)+(1-t^2)(J_R^0)^2 f,
    G_R=-sum (2l+1)i^l P_l/[R^2 y_l(R)],
    P_R=-sum (2l+1)i^l j_l(R)P_l/[R^2 y_l(R)^2].

The exact even first-radiation load is

    q_R^B=-Ev{-K_R^0 D_R(W_R^0)#
                +W_R^0 D_R(K_R^0)#
                +K_R^0 Q_R(K_R^0)#
                +K_R^0 P_R+W_R^0 G_R}/kappa_R.              (2.1)

The complete actual identity is

    Ev N=Pi(Vq_a^B-q_b^B)+E3
               +finite sums of Pi V(U_j E_j) and Pi(U_j E_j), (2.2)

where E_j are entire of order at most 1/7 and U_j are the explicit standing functions K_R^0,G_R,D_RK_R^0 and their # transforms, with possible fixed polynomial factors. The full carrying bootstrap proves Re s-s^0 in A5 and Im s-I in A7; expanding the exact quadratic load gives precisely (2.2). Products of a standing factor with E7 are retained, not classified as E7. Pure E3 terms and the output replacement error are handled separately. Throughout this proof V acts on each completed product appearing in (2.1) or (2.2).

## 3. Two-root endpoint expansion from exact compact integrals

We work in a fixed wedge around the physical ray, not by taking a limit in the earlier strict-sector theorem. Choose 0<eta<pi/4 and, when needed for short translations, a slightly larger eta still below pi/4. Write

    t=iT exp(i theta), |theta|<=eta,
    X=i chi^3 t/4=-(chi^3 T/4)exp(i theta),
    r_chi=(chi^3 T/4)^(1/3),
    w_+(t)=r_chi exp(i(pi+theta)/3),
    w_-(t)=r_chi exp(i(-pi+theta)/3),
    w_0(t)=-r_chi exp(i theta/3).

These are analytic branches on the wedge. Both Re w_+ and Re w_- are at least c r_chi; Re w_0 is at most -c r_chi. Define the positive envelope

    E_chi(t)=exp(3Re w_+(t))+exp(3Re w_-(t)).             (3.1)

On t=iT it equals 2exp(3r_chi/2). The two terms must both be retained.

Let

    F(X)=sum_(n>=0) X^n/[n!(1/2)_n(3/2)_n], D=X partial_X,
    A_F=1/(4sqrt(3)), a_m=-5/36+m(m-3)/6.

The exact compact beta identity is

    F(X)=(1/3) E sum_(j=+, -, 0) exp(3w_j (U_1U_2)^(1/3)),
    U_1~Beta(1/3,1/6), U_2~Beta(2/3,5/6).             (3.2)

The expectation is over independent real beta variables. This follows by their exact moments and the three-root exponential identity, and holds on the entire plane by locally uniform series. It is not an asymptotic choice of one exponential.

Apply complex Laplace expansion separately to the j=+ and j=- integrals. In either one Re w_j>=c|w_j|, uniformly on the enlarged wedge. With v_i=1-U_i and L=v_1+v_2, the exponent and density have the complete endpoint expansions

    3[(1-v_1)(1-v_2)]^(1/3)
       =3-L+(-v_1^2-v_2^2+v_1v_2)/3+O(L^3),
    (1-v_1)^(-2/3)(1-v_2)^(-1/3)
       =1+(2/3)v_1+(1/3)v_2+O(L^2).

On L<=epsilon_0 the absolute omitted integrand, after removing its leading exponential and beta powers, is bounded by

    C[L^2+|w_j|L^3+|w_j|^2L^4] exp(C|w_j|L^2).

Choose epsilon_0 so that this correction is dominated by half the damping from exp(-Re(w_j)L). Integrating on the full positive quadrant bounds the remainder by C exp(3Re w_j)|w_j|^-3. The complement L>epsilon_0 is exponentially smaller for that root, and extending the retained monomial integrals to the quadrant has the same property. The two density powers have exponents 1/6 and 5/6, summing to one. Their gamma integrals give A_F; the first density correction is 7/18, the exponent correction is -19/36, and their sum is -5/36. The third-root integral and all its fixed D derivatives are at most a fixed polynomial in r_chi because its exponential has nonpositive real part on the full compact domain.

The normalized remainder of each positive-root integral is analytic on a slightly larger wedge in its own root variable. Cauchy estimates on disks of radius proportional to |w_j| justify every fixed derivative of that individual remainder. Thus, for each fixed m>=0,

    D^m F(X)=A_F sum_(j=+, -) e^(3w_j) w_j^(m-1)
                      [1+a_m/w_j]
                +O(r_chi^(m-3) E_chi(t)).                (3.3)

The third-root polynomial bound is absorbed in this error. Formula (3.3) is additive even when the two main terms cancel. It is valid uniformly across the physical ray. It is proved directly from (3.2), not from the one-root sector formula.

## 4. Actual symbols, all angular tails, and two-root D/Q terms

We now use the complete coefficient identities in ACTUAL_BESSEL_SYMBOLS_v3.md, FIRST_ENDPOINT_COEFFICIENTS.md, and ANGULAR_SYMBOL_CLOSURE.md. They are identities and all-tail localized-symbol estimates, independently of any strict-sector asymptotic conclusion. A normalized ordinary Taylor symbol has, for every sufficiently small fixed delta>0, a finite signed Mellin measure on [delta,1], the stated atom and analytic endpoint density at one, and an actual O_delta(delta^n) coefficient error. Its geometric components below one are retained in that measure. The infinite lower Legendre powers and the complete D and Q triangular tails have already been summed in this exact symbol representation.

For completeness, this representation passes through (3.3) additively. For either positive root and x near one,

    3w_j(x^(1/3)-1)=-w_j(1-x)+O(|w_j|(1-x)^2).

Since Re w_j>=c r_chi, the same damped complex endpoint integral gives the endpoint-density contribution d/w_j with a remainder O(r_chi^-2) relative to that root's leading envelope. A measure separated from one has a strict cubic gap for both roots. The complete O_delta(delta^n) coefficient error has absolute bound polynomial times exp(3delta^(1/3)r_chi+o(r_chi)); choose delta small enough that 3delta^(1/3) is below the minimum of 3Re(w_j)/r_chi on the enlarged wedge. The representation is available for every such fixed delta, so this choice is valid. Finite angular polynomials are smaller still. No arbitrary small exponential type is being reclassified as a lower entire order.

The exact principal Taylor kernels are

    (W_R^0)# : -gamma_R A4(D)F(X_R),
        A4(n)=2n^4-(7/2)n^2+(3/2)n,
    Q_R(K_R^0)# : -2A_R B4(D)F(i z_R R^2 t/4),
        B4(n)=4n^4-4n^3-n^2+n,
    P_R : -(2D+1)F(iR^3t/4),
        z_a=beta, z_b=b.

The W symbol has atom one. At b its first density is d_b=-3b^2/4; the Q symbol has the same first density. Lower angular conversion changes the symbols only by terms with first four density jets zero. The Q downward tails start at proper inverse orders 3 and 7. The D double tail is also retained in its exact symbol: it has atom zero and first density 2/R. These facts are proven by the whole-symbol and whole-tail identities, not by assuming a general O(1/l) perturbation behaves as a Mellin symbol.

Set c_R=-gamma_R/(2sqrt(3)) and h_b=19/36+d_b. Equations (3.3) and the preceding finite measure integrals give

    (W_R^0)#(t)
       =c_R sum_(j=+, -) e^(3w_(R,j))[w_(R,j)^3+O(r_R^2)],
    D_R(W_R^0)#(t)
       =(2c_R/R) sum_(j=+, -) w_(R,j)^2 e^(3w_(R,j))
                                      +O(r_R E_(chi_R)(t)).       (4.1)

At b, the two finer expansions are

    (W_b^0)#=c_b^rad sum_j e^(3w_j)[w_j^3+h_b w_j^2]
                                      +O(r E_b),
    Q_b(K_b^0)#=c_b c_b^rad sum_j e^(3w_j)
                                 [w_j^3+(h_b-1)w_j^2]
                                      +O(r E_b),                 (4.2)
    c_b^rad=-gamma_b/(2sqrt(3)),
    c_b=4A_b/gamma_b=1/(A_b b^3)=2(1-xi^2)/(b xi^2).

The superscript rad here only distinguishes the negative radiation prefactor from the positive scalar c_b. The -1 in (4.2) is the exact coefficient of D^3 relative to D^4 in B4/A4. The matching density terms cancel. Consequently

    -Q_b(K_b^0)# + c_b(W_b^0)#
       =c_b c_b^rad sum_j w_j^2 e^(3w_j)+O(r E_b).       (4.3)

No ratio by W has been taken. The full outer plane-radiation term is O(E_b), up to a fixed polynomial term; it is three inverse root powers smaller than the W leading envelope. At a the Q cubic scale is a b^2<chi_a^3, and the plane-radiation scale is a^3<chi_a^3. On the physical ray these are strict cubic gaps, also after a fixed positive scaling. All these functions are globally entire of order at most 1/3 by their full factorial series.

## 5. Completed transfer with an additive envelope, allowing zeros

This is the new transfer interface needed on the tying-saddle ray. Let S_s(P_l')=s^(l+1)P_l', with s in a fixed compact subinterval of (0,1]. The exact pure-exponential kernel in COMPLETED_SECTOR_TRANSFER.md gives

    M_(s,t)(z)=S_s(e^(z dot))(t)/(s^2 e^(szt))
                =1+O(1/|t|)                            (5.1)

as a bounded analytic function on a fixed complex disk about each forward carrier -iz_0, z_0>0, uniformly on a slightly enlarged wedge about the positive imaginary ray. This use is legitimate at the physical ray: Re(zt)>=c|t| throughout that fixed disk and wedge. The exact compact beta kernel and its full endpoint error prove (5.1); its earlier proof did not exclude this ray. Its unconditional both-sign bound is

    |S_s(e^(z dot))(t)|
       <=C(1+|t|)^2 exp(max(0,Re(szt)))                  (5.2)

for z in a fixed compact set.

Let G be globally entire of some order sigma<1. Suppose on the enlarged wedge

    |G(z)|<=C E(z),
    E(z)=|z|^p[exp(3Re w_+(z))+exp(3Re w_-(z))],        (5.3)

where p is fixed and the roots have a fixed positive cubic scale. A finite sum of such envelopes is allowed. It is not assumed that G is nonzero. For a fixed circle |zeta|=r0, define the exact translated resolvent

    R_zeta G(z)=sum_(n>=0) G^(n)(z)/zeta^(n+1)
              =integral_(0 to infinity exp(-i arg zeta))
                                      e^(-zeta u)G(z+u)du.       (5.4)

Both formulas and their equality follow from the global sublinear bound and Cauchy estimates, exactly as in the full resolvent proof. The complete infinite ray is retained.

For |u|<=h|z| with a sufficiently small fixed h, the point z+u stays in the enlarged wedge. Each analytic cubic root satisfies |w_j(z+u)-w_j(z)|<=C|z|^-2/3|u|, and the power |z+u|^p/|z|^p is uniformly bounded. Thus

    E(z+u)<=C E(z) exp(C|z|^-2/3|u|).                   (5.5)

Integrating (5.5) against exp(-r0|u|) bounds the short part of (5.4) by C E(z), uniformly in the ray direction. For |u|>=h|z|, the global entire bound gives |G(z+u)|<=C exp(C'|u|^sigma). The envelope E(z) is bounded below by exp(-C''|z|^(1/3)) for large z (in fact it grows exponentially on the cubic scale). Since |u|>=h|z|, division by this lower bound costs only another sublinear exponential in |u|. The entire long tail, after multiplication by exp(-r0|u|), is therefore O(E(z)exp(-c|z|)). This proves

    |R_zeta G(z)|<=C E(z), |zeta|=r0.                   (5.6)

For an analytic multiplier m on a disk containing that circle, the exact contour action m(partial)G=(2pi i)^(-1) integral m(zeta)R_zeta G dzeta therefore satisfies

    |m(partial)G(z)|<=C ||m|| E(z).                    (5.7)

The entire Borel identity, with the pure kernel applied to the already completed product, gives exactly

    S_s[e^(z_0 dot)G](t)
       =s^2 e^(s z_0t) M_(s,t)(z_0+partial)G(st).

Using (5.1) and (5.7) with m=M-1 yields the additive theorem

    S_s[e^(z_0 dot)G](t)
       =s^2 e^(s z_0t)[G(st)+O(E(st)/|t|)].             (5.8)

This remains valid at every zero of G. Polynomial carrier factors are absorbed into G; they only change p. Uniformly bounded polynomial families are treated by the same estimates. Neither a one-root lower bound nor a zero-free logarithmic derivative is used.

## 6. Full standing and output Mellin integrals

The whole standing-symbol theorem gives, for each fixed small delta, a finite signed Mellin representation of K_R^0,G_R,D_R K_R^0 and their # transforms by polynomial carriers exp(+-izqt), delta<=q<=1, plus an entire remainder of exponential type at most delta z. On the wedge around iT the forward endpoint formulas, valid by ordinary complex Laplace damping, are

    K_R^0(t)=2i A_R z_R^3 t e^(-iz_Rt)[1+O(1/t)],
    (G_R)#(t)=-2it e^(-iRt)[1+O(1/t)],
    D_RK_R^0(t)=O(Kenv_R(t)/|t|),                      (6.1)
    Kenv_R(t)=(1+|t|)exp(Re(-iz_Rt)).

The opposite carrier evaluations have arbitrarily small linear type on this wedge, obtained from the full finite measure representation. Thus (6.1) itself has no tying cubic saddle.

Insert the exact standing Mellin integral into the input K_R^0 G before applying S_s. For q near one, (5.8) applies on a fixed carrier disk uniformly in q. The atom gives s^2 K_R^0(st)G(st) up to an additive O(Kenv_R(st)E(st)/|t|). The endpoint density is O(1/|t|) on that same envelope by the strict linear damping exp(-c|t|(1-q)). Support separated from one has a strict linear gap. The standing small-type remainder is represented by its Borel transform on a fixed circle of radius 2delta z; the complete both-sign sublinear estimate derived from (5.2) bounds its transferred product by polynomial times exp(2sdelta z|t|+C|t|^(1/3)). Choose delta sufficiently small. The contour norm is finite and the exact entire kernel justifies interchange. Hence

    S_s[K_R^0 G](t)
       =s^2 K_R^0(st)G(st)
                   +O(Kenv_R(st)E(st)/|t|),            (6.2)

with errors having a strict linear gap also allowed on the right. The same reasoning with the atom-zero standing symbol D_RK_R^0 gives its O(1/|t|) suppression after completed transfer.

The exact localized output identity is

    V f=S_xi f+integral_0^L e^y m(y)S_(xi exp(-y))f dy+R_L f,  (6.3)

where m is real entire on every finite interval and the coefficient multiplier of R_L is O_L((xi exp(-L))^l). For each fixed entire exponential-type completed input, L can be chosen so its R_L output has any prescribed sufficiently small linear type. This is the carrying full coefficient-to-entire estimate, not a formal Mellin inversion on (0,1]. Fix that L once.

Near y=0 the standing carrier in (6.2) is damped by exp(-c|t|y), whereas its envelope satisfies E(xi exp(-y)t)<=C E(xi t) exp(C|t|^(1/3)y). The entire bounded density e^y m(y) therefore has an integral O(Kenv_R(xi t)E(xi t)/|t|). For y separated from zero the linear gap is strict. Applying this to (6.3) yields

    V[K_R^0 G](t)=xi^2 K_R^0(xi t)G(xi t)
                    +O(Kenv_R(xi t)E(xi t)/|t|),      (6.4)

again permitting strict-linear-gap terms. The exact functions D_R(W_R^0)#, not a branch-valued surrogate W/w, are inserted for G. Their envelope is r_R^2 E_(chi_R), by (4.1). All other completed products are transferred using (5.8), (6.2), or their additive upper bounds. At no point is V moved through multiplication.

## 7. Every retained actual error and reflected product

For an arbitrary entire E7 function H and either carrier sign, the pure-kernel shrinking-Borel proof gives

    |S_s[e^(z_0 dot)H](t)|
       <=C(1+|t|)^M exp(max(0,Re(sz_0t))+C|t|^(1/7)).  (7.1)

This is an absolute whole-product bound, valid across the physical ray without zero-free hypotheses. Integrating over the exact standing finite Mellin measures, handling their small-type remainders by a fixed Borel circle, and then applying the full output identity (6.3), bounds every standing-times-E7 term in (2.2), at t=iT, by

    C(1+T)^M exp(bT+C T^(1/7))+C exp(cT), c<b.          (7.2)

All cutoffs are fixed after being chosen; no uniform bound as L tends to infinity is asserted. The pure E3 errors lack the positive linear carrier and are bounded by exp(C T^(1/3)), after changing constants. Pi changes a function by a finite polynomial. Each of these bounds is smaller than exp(bT+3r/2) times every fixed inverse power of r.

For the reflected terms in the exact Ev expansion, a backward standing factor has arbitrary small linear type on the wedge. Its partner is globally E3, so (5.2) and the full Borel argument give a strict linear gap before and after completed V. Finite-index polynomials satisfy the same bound. Thus no backward standing factor omitted in the next section has a hidden positive carrier b. Terms with a forward carrier but smaller cubic scale are kept until their scale is compared after compression by xi.

## 8. Actual inner and outer load on the tying ray

Each of K_R^0,W_R^0,G_R,P_R is phase preserving: f#(-t)=f(t). The real D and Q operators commute with # and parity. Expanding Ev in (2.1) exactly, the potentially forward-carrier terms are

    q_R^B(t)=(1/(2kappa_R)){
        K_R^0 D_R(W_R^0)# -(W_R^0)# D_R K_R^0
        -K_R^0 Q_R(K_R^0)# -K_R^0 P_R
        -(W_R^0)#(G_R)# } + backward-standing terms.    (8.1)

This retains the factor 1/2. The last term comes from reflecting the original W_R^0 G_R term, not from replacing # by a pointwise imaginary part. Section 7 controls the complete backward remainder.

At a, the first product in (8.1) is dominant in envelope. The D K product is suppressed by T^-1. The Q and P products have cubic scales a b^2 and a^3, respectively, both strictly smaller than chi_a^3. The G product has linear carrier a<beta. Apply (6.4) to the exact entire D_a(W_a^0)# factor. Since chi_a^3 xi=b^3, its two compressed root variables are exactly w_+,w_- at t=iT. Define

    S2(t)=w_+(t)^2e^(3w_+(t))+w_-(t)^2e^(3w_-(t)).

Equations (4.1), (6.1), and (6.4) give

    Vq_a^B(iT)=xi^2 K_a^0(xi iT)
                       [c_a/(kappa_a a)] S2(iT)
                   +O(T exp(bT) r E_b(iT)).             (8.2)

For example the Q cubic scale after compression is a^2 b<b^3, and the P scale is a^4/b<b^3. The G term retains a strict linear gap after compression. These comparisons justify absorbing every other term into the displayed additive error, regardless of zeros in S2.

At b, write c_b^rad=-gamma_b/(2sqrt(3)). From (6.1),

    (G_b)#=-c_b K_b^0+O(Kenv_b/T).

Combine this identity with (4.1)--(4.3) in the full bracket (8.1). The outer Q and G leading terms cancel, separately for both root contributions; their matching first density leaves exactly the term in (4.3). The remaining leading coefficient is

    (1/(2kappa_b)) c_b^rad (2/b+c_b)
       = c_b^rad/(kappa_b b xi^2).

The D K product is O(Kenv_b r^3 E_b/T)=O(Kenv_b E_b), and P_b has that same or smaller size. Both are below the stated O(Kenv_b r E_b) error. Hence

    q_b^B(iT)=K_b^0(iT)
                      [c_b^rad/(kappa_b b xi^2)] S2(iT)
                   +O(T exp(bT) r E_b(iT)).             (8.3)

This calculation uses the full first correction of Q, not only its leading constant. It is valid when either the W leading sum or S2 vanishes.

## 9. Two-radius subtraction and explicit real oscillation

The forward standing endpoint formulas give

    K_a^0(xi t)=xi^-3 K_b^0(t)+O(Kenv_b(t)/|t|),
    c_a=xi^-3 c_b^rad.

Substitute these into (8.2) and subtract (8.3). Include every error from (2.2) by Section 7. The result is the additive two-root identity

    Ev N(iT)=c_b^rad B_* K_b^0(iT) S2(iT)
                    +O(T exp(bT) r E_b(iT)).           (9.1)

At the physical ray,

    K_b^0(iT)=-2A_b b^3 T exp(bT)[1+O(1/T)]
             =-8A_b r^3 exp(bT)[1+O(r^-3)],
    S2(iT)=2r^2 exp(3r/2)
                           cos(3sqrt(3)r/2+2pi/3),
    E_b(iT)=2exp(3r/2).

Using c_b^rad=-gamma_b/(2sqrt(3)) in (9.1) proves (1.1), with error O(r^4 exp(bT+3r/2)). The numerical-looking phase 2pi/3 is the exact phase of w_+^2, and the prefactor contains both tying roots, the Ev factor 1/2, and the completed output factor xi^2. No fitted phase or truncated spectrum is involved.

The roots a and b lie respectively in (pi,3pi/2) and (2pi,5pi/2), so B_* is strictly negative by its displayed definition. This proves C_* is nonzero without an interval numerical approximation. Substitution of (1.2) gives cos(Phi(r_n))=1 exactly. The O(1/r_n) error is less than 1/2 for all sufficiently large n, yielding (1.3). The extra exp(3r_n/2) dominates every fixed power of T_n.

## 10. What fails, and the exact conclusion boundary

The earlier one-root relative theorem cannot simply be evaluated at this ray. Both roots have equal exponential modulus and both enter (9.1). Indeed the same direct calculation gives

    (W_b^0)#(iT)=(gamma_b/sqrt(3))r^3 exp(3r/2)
                 [cos(3sqrt(3)r/2)+O(1/r)].

This is real because of the exact phase-preserving symmetry. Its signs alternate on two explicit interlacing sequences where the displayed cosine is +1 and -1. Continuity forces infinitely many zeros on the physical ray. Thus an eventual zero-free/logarithmic-derivative hypothesis for this function on a sector containing the ray is false. The new additive resolvent is necessary, not a cosmetic change. The same sign argument applied to (1.1) gives infinitely many zeros of Ev N(iT), so this proof does not assert a comparable lower bound for every large T. The explicit subsequence is essential.

For comparison, a finite-order distribution g on real S^2 defines a Herglotz wave v(z)=<g(omega),exp(i omega dot z)>. By the defining finite-order seminorm bound on a compact smooth manifold, angular derivatives of the exponential give

    |v(z)|<=C(1+||z||)^M exp(|Im z|).

For the complex quadric point theta_T=(sqrt(1+T^2),0,iT), one has theta_T dot theta_T=1 and |Im(b theta_T)|=bT. Thus the physical Herglotz envelope there is a fixed polynomial times exp(bT). This elementary comparison by itself is not the incident-to-defect equation. That modified second-order equation and its exact angular projections are being derived independently; their full proof must be included before concluding nonexistence of a Herglotz correction. The present theorem supplies the full actual N lower bound needed for that comparison.

No exact equal-data physical family is constructed or excluded for arbitrary entire incidence by this theorem. There is no continuation to parameter one and no resolution of the original coefficient-one single-plane uniqueness Goal. No new native request, numerical experiment, installation, Git/GitHub, Goal/B action, or publication was performed by this author.
