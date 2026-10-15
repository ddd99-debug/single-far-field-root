# C140 — full axial prolate response and compact-segment common-curve rigidity

Complete author candidate for independent review; no independent verdict.
RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
Fixed parameters: k>0, f>0, x0>1, q=k f. Here x0 is the task's xi0.

## 1. Angular basis and quantitative tails

Write P(z)=z^2-1, d_l=l(l+1), and L_l(t)=sqrt((2l+1)/2) P_l(t), where
P_l(1)=1. The regular zonal-sphere realization of
A=-((1-t^2)v')'+q^2t^2v on L2(-1,1) has real orthonormal eigenfunctions S_n
and ordered eigenvalues

    d_n <= lambda_n <= d_n+q^2.                            (1.1)

This follows from the restricted compact-form construction in C048_P.md §2:
the Legendre basis diagonalizes the unperturbed form, its form-domain
inclusion in L2 is compact, and the bounded nonnegative potential preserves
this construction. Min-max gives (1.1). The exact imported statements and
bindings are in DEPENDENCIES.md. No special-function asymptotic is a premise.

Let V be multiplication by t^2, with norm <=1. Its real symmetric matrix V_ml
in the L_l basis is zero unless m-l is 0 or ±2. Define

    c_nl=<S_n,L_l>,          N=max(2,ceil(q^2)+2).

### Lemma 1.1 — high and low degree leakage

For n>=N and 1<=j<=floor(n/2),

    ||Proj_{l<=n-2j}S_n||_2 <= (q^2/n)^j/j!.              (1.2)

For every integer p>=max(n,N) and j>=0,

    ||Proj_{l>=p+2j}S_n||_2
       <= (q^2/2)^j/[j!(p+1)...(p+j)]
       <= (q^2/2)^j/(j!)^2.                              (1.3)

Empty products are 1.

**Proof.** The compression of A to degrees <=m is bounded above by d_m+q^2.
Projecting the exact eigen-equation, and using bandwidth two, gives

    E_m <= q^2/[lambda_n-d_m-q^2] E_{m+2},

whenever the denominator is positive. At m=n-2j>=0 it is at least

    2j(2n-2j+1)-q^2 >= n j,

since j<=n/2 and n>=N. Iterate from E_n<=1. For the high projection, the
compressed form is bounded below by d_m, so its positive resolvent gives

    F_m <= q^2/[d_m-lambda_n] F_{m-2}.

At m=p+2j, j>=1, its denominator is at least
2j(2p+2j+1)-q^2 >=2j(p+j). Iterating from F_p<=1 proves (1.3).
These are bounded resolvents of compressed forms; no nonzero tail has been
discarded. ∎

### Lemma 1.2 — entire angular continuation, parity and global growth

Each S_n extends to an entire function. Its eigenspace is one dimensional,
S_n(-z)=epsilon_n S_n(z) with epsilon_n in {1,-1}, and S_n(±1)!=0.
For n>=N, epsilon_n=(-1)^n. Put

    M=1+2|z|,   C_S=4(N+2),   a=N+1+2q.

For all n>=0 and z in C,

    |S_n(z)| <= C_S(n+1) M^n exp(a M).                    (1.4)

**Proof.** The Legendre recurrence gives |P_l(z)|<=M^l, so
|L_l(z)|<=sqrt(l+1)M^l. For fixed n, apply (1.3) to both chains starting at
p and p+1, p>=max(n,N). Their factorial-square tails make
sum_l c_nl L_l normally convergent on every disk. Its real L2 sum is S_n.
Termwise derivatives give the entire equation

    (P S_n')'+(q^2 z^2-lambda_n)S_n=0.                    (1.5)

Two entire solutions of (1.5) have constant P times their Wronskian;
evaluation at 1 makes that constant zero. This proves simplicity.
Reflection therefore multiplies S_n by a sign. An analytic solution
vanishing at 1 has every Taylor coefficient zero: the coefficient solving
for its (j+1)st Taylor coefficient has nonzero factor 2(j+1)^2. The analogous
coefficient at -1 is nonzero as well. Thus neither endpoint value vanishes.

For n>=N, restricting (L-lambda_n)S_n=-q^2 V S_n to l!=n gives
||Proj_{l!=n}S_n||_2<=q^2/n<1. Indeed below n the spectral gap is at least
2n, and above n at least 2n+2-q^2>=n. Hence c_nn!=0, forcing parity (-1)^n.

For n>=N, Cauchy-Schwarz bounds the head l<=n by (n+1)M^n. The remaining
parity chain is bounded, using (1.3), by

    sqrt(n+1)M^n sum_{j>=1} sqrt(2j+1)(q^2M^2/2)^j/(j!)^2
       <= sqrt(n+1)M^n exp(2qM),

because sqrt(2j+1)<=2^j and sum x^j/(j!)^2<=exp(2sqrt(x)).
For n<N, keep the head l<=N+1 and use the two chains starting at N,N+1.
Their head and tails are bounded by
3(N+2)M^(N+1)exp(2qM). Since M^(N+1)<=exp((N+1)M), the displayed C_S,a
work for every n. ∎

### Lemma 1.3 — factorial decay of the actual plane coefficients

Let t0=q x0 and define

    I_n(xi)=integral_{-1}^1 exp(iq xi t)S_n(t)dt,
    B=exp(t0+q^2),
    C_I=2exp(t0^2/6)[1+exp(t0)max(1,t0)]+sqrt(2)N!.

Then, for every n>=0,

    |I_n(x0)| <= C_I B^n/n!.                              (1.6)

No I_n is assumed nonzero or used as a denominator.

**Proof.** Rodrigues integration by parts gives the plane's complete
Legendre coefficients b_l(t)=sqrt(2(2l+1))i^l j_l(t). Substitution into
the spherical Bessel equation gives

    j_l(t)=t^l/(2l+1)!! sum_{r>=0}
       (-1)^r t^(2r)/[2^r r! product_{h=1}^r(2l+2h+1)].

Thus, for the fixed positive t0,

    |b_l(t0)|<=2exp(t0^2/6)t0^l/l!,                       (1.7)

using sqrt(2(2l+1))/(2l+1)!!<=2/l!. For n>=N, parity and (1.2) bound
the head of sum_l c_nl b_l(t0), after the factor 2exp(t0^2/6), by

    sum_{j=0}^{floor(n/2)}
             (q^2/n)^j t0^(n-2j)/[j!(n-2j)!]
       =[z^n]exp(t0z+q^2z^2/n)
       <=n^(-n)exp((t0+q^2)n) <=B^n/n!.

The positive-coefficient bound is evaluation at z=n. The rest is bounded by

    sum_{l>n} t0^l/l! <=exp(t0)t0^(n+1)/(n+1)!
                     <=exp(t0)max(1,t0)B^n/n!,

using |c_nl|<=1. For n<N, |I_n(x0)|<=sqrt(2) by Cauchy-Schwarz; the last
term in C_I covers those indices. All scalar products converge absolutely. ∎

The entire integral I_n(xi) also satisfies exactly

    (P I_n')'+(q^2xi^2-lambda_n)I_n=0.                    (1.8)

This follows by two integrations by parts; the endpoint terms vanish because
1-t^2 vanishes and S_n is regular. Equivalently, applying the two separated
operators to exp(iqxi t) gives opposite terms. The angular convention is
+q^2t^2 throughout, without an unannounced eigenvalue shift.

## 2. Outgoing radial construction and combined monodromy

Set Omega=C\[-1,1]. This complex radial domain differs from the physical
focal segment. Its fundamental loop surrounds both regular singularities.

### Lemma 2.1 — a convergent outgoing construction at infinity

For every n a nonzero radial solution R_n^+ satisfies

    R_n^+(xi)=exp(iqxi)/xi [1+O_n(1/xi)]

on the positive real axis, with differentiated asymptotics.
The amplitude xi exp(-iqxi)R_n^+(xi) is holomorphic for |xi|>sqrt(8),
including infinity. This assertion comes from a convergent series.

**Proof.** The exact spherical outgoing functions are

    h_l(w)=(-i)^(l+1)exp(iw)Q_l(i/w)/w,
    Q_l(v)=sum_{m=0}^l (l+m)!v^m/[2^m m!(l-m)!].

They follow by substitution in the spherical radial equation and its l=0,1
initial values. Define

    H_n(xi)=sum_{l>=0} c_nl sqrt(2(2l+1))i^l h_l(qxi).    (2.1)

For fixed r>sqrt(8) and |xi|>=r, positivity of the absolute coefficients,
followed by comparison with the top coefficient of Q_l, gives

    |Q_l(i/(qxi))|<=exp(2qr)(2l-1)!!/(qr)^l
                  <=exp(2qr)2^l l!/(qr)^l.              (2.2)

Indeed the term m=l-p divided by the top term at |xi|=r is at most
(2qr)^p/p!. Include l=0 with (-1)!!=1. For a high-degree chain l=p+2j,
(1.3) gives |c_nl|<=(q^2/2)^j/(j!)^2. Its contribution to
xi exp(-iqxi)H_n is bounded by a fixed-n constant times

    (p+2j+1)^(p+1)(8/r^2)^j.

Here (p+2j)!/(j!)^2 <=(p+2j)^p 4^j, with the j=0 term treated separately.
This series converges; fixed derivatives cost only further polynomial
factors on smaller exterior domains. In w=1/xi it is a normally convergent
sum of polynomials on |w|<=1/r, so the amplitude is holomorphic at w=0.

It remains to check the differential equation. With
J_l=sqrt(2(2l+1))i^l h_l(qxi), the spherical degree derivative recurrence
v_l'=q[l v_{l-1}-(l+1)v_{l+1}]/(2l+1), applied twice, gives

    J_l''=-q^2 sum_m V_ml J_m,
    (P J_l')'+q^2xi^2 J_l=d_l J_l-J_l''.

Only degrees l-2,l,l+2 occur. The negative-degree coefficients vanish at
l=0,1. The i^l factors supply the off-diagonal signs; the normalization is
the same as that of multiplication by t^2 on L_l. Since

    d_m c_nm+q^2 sum_l V_ml c_nl=lambda_n c_nm,

termwise summation proves the radial equation for H_n. The proved derivative
convergence justifies all reindexings. Its amplitude at infinity is

    -i/q sum_l c_nl sqrt(2(2l+1))=-2i S_n(1)/q !=0.

Divide by this constant to define R_n^+. ∎

### Lemma 2.2 — single-valued continuation to Omega

Every solution of the nth radial equation continues single-valuedly to
Omega. Neither individual endpoint is asserted removable.

**Proof.** The entire S=S_n solves the same radial equation. Away from its
zeros, reduction of order gives the second solution

    S(xi) integral dxi/[P(xi)S(xi)^2].                   (2.3)

At a zero z!=±1, ODE uniqueness gives S'(z)!=0. Write
S=a t+b t^2+..., t=xi-z. The equation gives 2b/a=-P'(z)/P(z);
hence 1/(PS^2) has a double pole but zero residue. Its primitive is
single-valued meromorphic there and multiplication by S removes the pole.
At the endpoints the residues are exactly

    1/[2S(1)^2],              -1/[2S(-1)^2],             (2.4)

whose sum is zero by parity. Any loop in Omega winds equally around the two
endpoints. The finitely many zeros of S enclosed by a compact loop have
zero residue. All periods of the integrand therefore vanish, after its zeros
are punctured temporarily; their apparent singularities in (2.3) remove.
This and S span all local solutions. The ODE has no other finite singularity.
Individual endpoint loops are not loops in Omega, and may have logarithmic
monodromy. ∎

On the positive real interval the flux is

    P Im(conjugate(R_n^+)(R_n^+)')=q.                    (2.5)

Differentiation proves constancy and Lemma 2.1 fixes the value. Therefore
R_n^+(x0)!=0. Put r_n=R_n^+/R_n^+(x0). Flux is not being misused as a
uniform denominator bound: that bound is supplied by the next argument.

## 3. Fixed physical boundary and scaled radial propagation

Write the physical prolate map as

    X(xi,omega)=c+f(sqrt(P(xi))omega_perp+xi omega_3 d).

It is smooth for xi>1 in sphere charts including the poles.
Let E={xi<x0}, h=1/2, x1=x0+h, R=f(x1+1), and
X_R=B_R(c)\closure(E). Let T_k be the exact outgoing spherical DtN on
S_R(c), and define on H1(X_R)

    a_k(u,v)=integral_XR(grad u.grad conjugate(v)-k^2u conjugate(v))
                      -<T_k gamma_R u,gamma_R v>.

Let V_0 have zero inner trace. Choose C_a>=1 with
|a_k(u,v)|<=C_a||u||H1||v||H1 on H1(X_R), and put

    beta=inf_{0!=u in V_0} sup_{0!=v in V_0}
                |a_k(u,v)|/(||u||H1||v||H1)>0.           (3.1)

These are independent fixed-domain forward constants. C048_P.md Appendix F
proves their finiteness and positivity: its explicit outgoing multipliers
bound T_k; a coercive zero-frequency form plus a compact perturbation gives
Fredholm index zero; the positive imaginary flux and connected-exterior
continuation give zero kernel. Thus its inverse V_0*->V_0 is bounded.
No all-mode continuation norm or uniformity over different geometries is
assumed in (3.1).

For an explicit lift use chi(xi)=1-(xi-x0)/h on [x0,x1], zero above x1,
and G_n(X(xi,omega))=chi(xi)S_n(omega_3). Define

    C_E^2=f^3 x1^2 h/3+f(x1^2-1)/h+f h/3,
    C_*=C_a(1+C_a/beta)C_E^2/f,
    sigma_n=sqrt(1+lambda_n),       gamma=q+2.

The prolate volume and gradient factors give

    ||G_n||H1(X_R)^2<=2pi C_E^2 sigma_n^2.               (3.2)

The three terms are bounded by 2pi times f^3x1^2 integral chi^2,
f(x1^2-1) integral |chi'|^2, and f lambda_n integral chi^2.
Here integral chi^2=h/3, integral |chi'|^2=1/h.
The piecewise linear lift is H1, sufficient for this argument.

### Lemma 3.1 — actual initial derivative bound

For every n,

    P(x0)|r_n'(x0)|<=C_*sigma_n^2.                       (3.3)

**Proof.** For fixed n, u_n=r_n(xi)S_n(eta) is smooth on the exterior of E,
solves Helmholtz, has inner datum S_n, and is outgoing by Lemma 2.1.
The real-coordinate relation xi=|x-c|/f+O(|x|^(-1)) and its derivatives
give the physical Sommerfeld condition. Thus u_n is the actual outgoing
Dirichlet solution by uniqueness. In X_R, u_n=G_n+w_n, w_n in V_0, with
a_k(w_n,v)=-a_k(G_n,v). Consequently

    ||u_n||H1<=(1+C_a/beta)||G_n||H1.

Green's identity against G_n gives exactly

    a_k(u_n,G_n)=-2pi f P(x0)r_n'(x0).

The minus sign comes from the outward normal of X_R on its inner wall;
dS/h_xi=fP(x0)d omega and integral S_n^2 d omega=2pi.
Combine this identity with (3.2). ∎

### Lemma 3.2 — compact exponential propagation and exterior amplitude

For paths in Omega starting at x0, of lengths at most ell, lying in
|xi|<=rho, |P(xi)|>=delta>0, put b_path=1+delta^(-1)+q^2rho^2.
At their endpoints,

    |r_n|<=(1+C_*sigma_n)exp(b_path ell sigma_n).         (3.4)

Finite path families plus small endpoint disks cover any radial compact
set. Cauchy estimates on slightly enlarged compact sets give each fixed
derivative with its factorial/disk-radius factor.

For the global exterior set define

    r=max(4,x0+1),     ell=r-x0+2pi r,
    b=1+P(x0)^(-1)+q^2r^2,
    H=exp(b ell),
    C_R=r exp(qr)(1+C_*gamma)exp(b ell gamma).

For every n and |xi|>=r,

    |xi exp(-iqxi)r_n(xi)|<=C_R(n+1)H^n.                 (3.5)

**Proof.** The state (r_n,P r_n'/sigma_n) has derivative matrix

              [ 0                     sigma_n/P ]
              [ (lambda_n-q^2xi^2)/sigma_n      0 ].

Its induced l1 norm is at most b_path sigma_n. Its initial l1 norm is
at most 1+C_*sigma_n by (3.3). Gronwall along arc length proves (3.4).
Use 1<=sigma_n<=n+gamma and
1+C_*sigma_n<=(1+C_*gamma)(n+1).

To reach |xi|=r, travel from x0 to r on the positive real axis and then
around the circle. The length is at most ell, |xi|<=r, and
|P|>=P(x0). Lemma 2.2 ensures consistent continuation around the whole circle.
Multiplying (3.4) by |xi exp(-iqxi)|<=r exp(qr) gives (3.5) there.
By Lemma 2.1 this amplitude is holomorphic at infinity. The maximum principle
in 1/xi extends the same bound throughout |xi|>=r. ∎

## 4. The full actual field and explicit summable tails

Define on Omega x C

    S_out(xi,eta)=sum_{n>=0} I_n(x0)r_n(xi)S_n(eta),
    W(xi,eta)=exp(iqxi eta)-S_out(xi,eta).                 (4.1)

### Lemma 4.1 — full normal convergence and physical identification

The sum (4.1) is holomorphic on Omega x C, with every fixed mixed derivative
normally convergent on compact sets. In physical space,

    U_tilde_E(x)=exp(ik d.c)W(xi(x),eta(x))                (4.2)

is real analytic and solves Helmholtz on R3\Sigma, where
Sigma={c+s d:|s|<=f}. It restricts to the actual total field outside E, for
exactly the prescribed coefficient-one incident plane.

**Proof, including the quantitative tail.** For a radial compact K choose
finitely many paths and slightly enlarged endpoint disks as in (3.4). Put

    H_K=exp(b_path ell),
    D_K=(1+C_*gamma)exp(b_path ell gamma).

For an angular compact with |eta|<=Y set M_Y=1+2Y and X_K=B H_K M_Y.
Lemmas 1.2, 1.3, 3.2 bound the nth summand by

    C_I D_K C_S exp(a M_Y)(n+1)^2 X_K^n/n!.

Since (n+1)^2<=4^n for every n>=0, the tail from n=m is at most

    C_I D_K C_S exp(a M_Y+4X_K)(4X_K)^m/m!.               (4.3)

For derivative orders alpha,beta, use the bound on the enlarged product
compact and multiply by
alpha! beta! epsilon_xi^(-alpha) epsilon_eta^(-beta), where the fixed
polydisk radii stay inside that enlarged set. This proves all the stated
derivative convergence with an actual summable tail, rather than an
undefined norm of the desired sum. Termwise second derivatives pass the
separated Helmholtz equation to the sum.

At xi=x0 completeness gives sum I_n(x0)S_n=exp(iq x0 eta) in L2(-1,1).
Normal convergence makes it a pointwise identity there, and the entire
angular identity theorem extends it to all complex eta. Thus W has the
whole zero reference-wall trace.

The coordinate functions
xi=(|x-c-fd|+|x-c+fd|)/(2f) and eta=(x-c).d/(f xi)
are real analytic off Sigma, including the exterior parts of the rotation
axis. Formula (4.2) is therefore analytic there. The coordinate PDE holds
off the axis and extends across it by analyticity. No vanishing polar
coordinate is divided out in this argument.

Radiation is also verified for the full sum. By (3.5), the amplitude
xi exp(-iqxi)S_out has a normally convergent series, including at infinity,
on |xi|>=r and bounded eta; angular derivatives do too. Cauchy estimates
in 1/xi show that it is bounded and its xi derivative is O(xi^(-2)) in the
real far region. Hence S_out=O(1/xi) and
(partial_xi-iq)S_out=O(xi^(-2)), uniformly for real |eta|<=1.
For s=|x-c| and fixed physical direction,
xi=s/f+O(s^(-1)), partial_s xi=1/f+O(s^(-2)), and
partial_s eta=O(s^(-3)), uniformly in direction. The angular derivative
bound gives (partial_s-ik)S_out=O(s^(-2)).
Thus -exp(ikd.c)S_out is outgoing. Exterior Dirichlet uniqueness identifies
(4.2) as the actual total field. Its fixed phase restores exp(ikd.x)
exactly, without altering amplitude, direction or frequency. ∎

### Lemma 4.2 — global correlated-phase estimate

On the conjugation-invariant domain Omega x C define

    W^sharp(xi,eta)=overline(W(conjugate(xi),conjugate(eta))),
    A_out=exp(-iqxi)S_out.

These are holomorphic coefficient reflections, not antiholomorphic
conjugations at complex arguments. Let

    C_A=max(1,C_I C_R C_S),    b_A=a+4BH,
    L=max(1,qr,log(C_A)+2b_A).

For |xi|>=r and all eta,

    max(|A_out|,|A_out^sharp|)
             <=C_A exp(b_A(1+2|eta|))/|xi|.              (4.4)

At every common zero of W and W^sharp,

    exp(iqxi(eta-1))=A_out,
    exp(-iqxi(eta-1))=A_out^sharp,                        (4.5)
    |Im(qxi(eta-1))|<=L(1+|eta|).                        (4.6)

For every Y>=0, such zeros with |eta|<=Y satisfy

    |xi|<=max(r,C_A exp(b_A(1+2Y))).                      (4.7)

**Proof.** Sum (3.5), (1.4) and (1.6), using (n+1)^2<=4^n, to get (4.4).
Reflection has the identical bound and the incoming radial phase.
The two exact zero equations give (4.5), so their larger modulus is
exp(|Im(qxi(eta-1))|). For |xi|>=r this gives

    |xi| exp(|Im(qxi(eta-1))|)
                  <=C_A exp(b_A(1+2|eta|)).              (4.8)

Dropping the exponential proves (4.7). Taking logarithms and using r>=4
gives (4.6) in that region. When |xi|<r, the elementary estimate
|Im(qxi(eta-1))|<=qr(1+|eta|) gives (4.6) directly.
There is no field bound or assigned field value at a slit end in this step. ∎

## 5. Every finite and infinite curve end is paid

### Lemma 5.1 — compact maximum comparison with the segment retained

Let C be a closed connected pure one-dimensional analytic subset of
C_eta x Omega_xi. Suppose |xi| is bounded on C over each bounded eta disk.
For a bounded base disk D, let K be the closure in C^2 of C over closure(D).
Then K is compact. Every point of K not in C has xi in [-1,1].

Suppose F is holomorphic on a neighborhood of the actual portion of C
under consideration, extends continuously to K, and |F|<=b0 on both the
base-circle portion and every added segment end. Then |F|<=b0 on C over D.

**Proof.** Local boundedness of xi gives compactness. Closedness inside
C x Omega shows that only the deleted segment can contain an added radial
point. If |F(p)|>b0, choose b'>b0 with 0<b'<|F(p)|. Let M_K bound
|eta|^2+|xi|^2 on K. Choose epsilon>0 with
epsilon M_K<log(|F(p)|/b'). The upper-semicontinuous function

    log|F|+epsilon(|eta|^2+|xi|^2),  log 0=-infinity,

attains a finite maximum away from zeros of F, added ends and the base circle.
On a nonconstant local parametrized analytic branch through that point,
log|F| is harmonic, while the other term has Laplacian
4epsilon(|eta'|^2+|xi'|^2). This is nonnegative and is not identically zero
on any branch disk. An interior maximum would make the pullback constant,
a contradiction. A ramified parametrization may have derivative zero at its
center, but not identically on a neighborhood. Vertical branches are covered
by the xi' term. ∎

The local branch facts used here are the precise elementary analytic-set
construction reconstructed in C139_PROOF.md §2.2: near each point a proper
analytic set in a complex surface has finitely many nonconstant local
parametrizations of each one-dimensional component, obtained from
Weierstrass root polynomials, finite local monodromy and removable bounded
roots after a power substitution. The one-dimensional part is closed and
pure, and its connected components are closed analytic subsets. No finite
global sheet count or proper projection is asserted. See DEPENDENCIES.md
for the complete imported statement and fixed local binding.

### Lemma 5.2 — constant radial coordinate for curves through xi>1

Suppose the C of Lemma 5.1 satisfies, for q>0 and L>=qr with r>=4,

    |Im(q(eta-1)xi)|<=L(1+|eta|).                         (5.1)

If C contains a point with real xi=b>1, then xi is constant on C.

**Proof: global radial bound with nonzero endpoint costs.**
For R>1 put L_R=L(R+2), g=q(eta-1)xi and, over |eta-1|<=R,

    F_R=tanh(pi g/(8L_R))/(eta-1),
    F_R(1,xi)=pi q xi/(8L_R).                            (5.2)

On the curve, (5.1) implies |Im g|<=L_R. The tanh argument has imaginary
part at most pi/8, so no pole occurs near this compact curve portion and
|tanh|<=1 there: use
|tanh(x+iy)|^2=(sinh^2x+sin^2y)/(sinh^2x+cos^2y).
The apparent singularity at eta=1 is removable, since F_R is xi times an
analytic function of g. On the base circle, |F_R|<=1/R.

At every added end xi is in [-1,1]. Thus
|pi g/(8L_R)|<=pi q R/(8L_R)<=pi/32<1/2.
The elementary estimate |tanh w|<=2|w| for |w|<=1/2 gives

    |F_R|<=pi q/(4L_R)<=1/R                             (5.3)

there, also at eta=1. For completeness the elementary estimate follows
from |sinh w|<=sinh|w| and
|cosh w|>=1-(cosh|w|-1)=2-cosh|w|:
sinh s/(2-cosh s)<=2s for 0<=s<=1/2. One may bound
sinh s/s<=sinh(1/2)/(1/2)<11/10 and 2-cosh s>4/5 to obtain it.
The segment's nonzero xi is retained in (5.3); neither xi nor the field
has been assigned zero.

F_R is continuous on the compact K from Lemma 5.1: its poles avoid the
actual curve by (5.1) and avoid the added segment ends by the displayed
small-modulus bound. The lemma now gives |F_R|<=1/R over the whole disk.
At a fixed curve point let R tend to infinity. The tanh Taylor expansion
at zero, including the removable eta=1 value, yields

    |xi|<=8L/(pi q)=:R_bar.                              (5.4)

This rules out every infinite radial end without assuming a proper
projection or an algebraic curve.

**Proof: floor envelope and all remaining finite ends.**
Define on the entire eta plane

    u(eta)=log max(1,sup{|xi|:(eta,xi) in C}),             (5.5)

where an empty fiber contributes 1. It is finite, nonnegative and bounded
above by log R_bar. Whenever the supremum exceeds 1, a maximizing sequence
has an attained limit inside Omega: its modulus excludes the deleted segment.
For eta_j tending to eta, a positive limsup of u similarly has a limiting
actual fiber point. If the limsup is 0, nonnegativity suffices.
Therefore u is upper semicontinuous, including at empty fibers.

Let h be harmonic on a neighborhood of a closed disk, with u<=h on its
circle. Since u>=0, the harmonic minimum principle gives h>=0 in the disk.
Choose a holomorphic H with Re H=h. Apply Lemma 5.1 to

    F=xi exp(-H(eta)).

On the base circle |F|<=1. At an added segment end,
|F|<=exp(-h)<=1 because |xi|<=1. Consequently all actual fiber values
satisfy |xi|<=exp(h), and the floor 1 does too. Thus u<=h throughout.
For h harmonic in the disk and continuous on its closure, replace h by
h(center+s(eta-center)) plus the uniform boundary error, 0<s<1, and let
s increase to 1. These functions extend past the original disk and converge
uniformly to h. This proves full harmonic comparison, hence subharmonicity
of the finite upper-semicontinuous u.

A bounded-above subharmonic function on C is constant. The precise
one-variable fact is recalled in C139_PROOF.md §2.5: any positive mass of
its nonnegative distributional Laplacian would force logarithmic growth
of circle means by the Jensen/Riesz formula; zero mass leaves a harmonic
function bounded above, hence constant. Here the constant is positive
because the given fiber has b>1.

Take an attained fiber maximum xi_* with |xi_*|=exp(u)>1. The holomorphic
coordinate xi has this global maximum modulus on C. The maximum modulus
principle makes xi=xi_* on every local branch through a point with that
value. By the finite local branch description the locus {xi=xi_*} is
relatively open, and it is closed. Connectedness makes it all of C.
The original point forces xi_*=b. ∎

### Lemma 5.3 — positive-real common germs of the actual field

For the complete W in (4.1), any nonconstant holomorphic curve germ gamma
satisfying W∘gamma=W^sharp∘gamma=0 and xi(gamma(0))=b>1 has b=x0.

**Proof.** The common zero set is a proper analytic subset of Omega x C:
for example W(xi,0)=1+O(1/xi) on the large positive real axis, so W is not
identically zero. Its pure one-dimensional part and a closed connected
analytic component C carry the germ, by the local analytic-set statement
in Lemma 5.1. Equations (4.6),(4.7) supply exactly the hypotheses of
Lemma 5.2, including local radial boundedness and a single finite L.
It follows that xi=b on C. Since the original germ is nonconstant, its
eta coordinate is nonconstant; its open image and the entire identity
theorem give W(b,eta)=0 for all eta.

If b!=x0, the same full field is smooth outside the smaller of the two
confocal spheroids, has its whole inner-wall zero trace, is the prescribed
plane plus a complete outgoing field, and also vanishes on the whole larger
confocal surface. Lemma 4.1 and exterior uniqueness identify it as the
actual field of the smaller spheroid. This contradicts precisely C048
statement (A) with empty common outside obstacle: at the same k and axial
coefficient-one plane, the actual field of E_a, 1<a<b, cannot vanish on all
of partial E_b. Translation to center c multiplies by exp(ikd.c), a fixed
nonzero phase, and does not change the physical incident data.
Thus b=x0. No old C048 finite-mode elimination was used before the second
whole confocal wall had actually been proved. ∎

## 6. Arbitrary smooth CB competitors

### Lemma 6.1 — punctured own-exterior comparison without focal containment

Let O be connected and open in R3 and Sigma a closed line segment.
Then O\Sigma is path connected when nonempty.

**Proof.** First connect two points by a finite polygonal path in O.
A compact path is covered by finitely many convex balls with closures in O;
subdivide it and choose intermediate points in successive open overlaps,
outside Sigma. Within each ball connect its two chosen points by two
segments through a further point of that ball. For a fixed endpoint not
in Sigma, points whose joining segment meets Sigma lie in the affine
span of that endpoint and Sigma, of dimension at most two. The two bad
affine subspaces cannot cover a three-dimensional ball. Choose the further
point outside them. Both connecting segments stay in the ball and avoid
Sigma. Concatenation proves the assertion. It uses neither simple
connectivity nor containment of Sigma in O. ∎

Assume now F_D=F_E for the same fixed plane. Far-region Rellich equality
and Lemma 4.1 give U_D=U_tilde_E there. Both solve Helmholtz on
G_D\Sigma, which is connected by Lemma 6.1. Analytic continuation gives

    U_D=U_tilde_E on G_D\Sigma.                           (6.1)

Let M=partial D and q_D=partial_nu U_D, with nu pointing into the actual
exterior. At every point of M\Sigma, taking the actual exterior traces in
a small one-sided wall neighborhood gives

    U_tilde_E=0,          grad U_tilde_E=q_D nu.          (6.2)

This comparison uses U_D only on its own physical exterior. There is no
relative-position condition between D and E, and no assumption Sigma⊂D.

### Lemma 6.2 — dense regular meridian germs

The set of off-axis points in M where q_D!=0 is open dense in M.
At each such point the actual wall supplies a nonconstant holomorphic
common-zero germ of W,W^sharp through a real xi>1.

**Proof.** The detailed zero-extension and local-meridian construction in
C139_PROOF.md §§4–5 applies in the following exact form. If q_D vanished
on an open wall patch, extend U_D by zero across that patch. Both interface
terms in its distributional Helmholtz equation vanish because both Cauchy
traces are zero. Interior elliptic regularity and the harmonic lift
exp(ks)U_D(x) make the extension real analytic; zero on one open side
forces zero in a ball and then throughout the connected G_D.
This contradicts U_D=p+O(1/|x|) with |p|=1. Hence q_D has no open zero
patch. A two-dimensional smooth embedded wall has no open patch in the
axis c+R d. These two open dense conditions give the asserted dense set.

At such a point, the nonzero rotational vector X=d cross (x-c) satisfies
X U_tilde_E=0 by (4.2). Equation (6.2) implies X.nu=0, so X is tangent to
the actual wall locally. ODE uniqueness for its local flow makes a meridian
half-plane transverse to the wall and supplies a regular smooth meridian arc.

The meridian field is complex real analytic and has gradient equal to the
nonzero scalar exp(-ikd.c)q_D times a real meridian normal (with the harmless
coordinate scale accounted for). Rotate by a constant phase so that the real
part has nonzero gradient. Its regular zero curve is analytic by the analytic
implicit function theorem. The smooth wall arc contained in that curve is
a relatively open analytic subarc: project to a coordinate with nonzero
tangent derivative and use uniqueness of the local implicit graph.

Off the axis, the map
rho=f sqrt((xi^2-1)(1-eta^2)), z=f xi eta
has Jacobian

    f^2(xi^2-eta^2)/[sqrt(xi^2-1)sqrt(1-eta^2)]>0.

Thus the analytic meridian arc becomes a nonconstant analytic (xi,eta) arc,
with real xi>1. Complexify its parameter in a small disk. Both W and W^sharp
vanish on its real subarc, so the holomorphic identity theorem gives their
vanishing on the complex disk. No radial graph, proper projection, simple
radial zero or global analyticity of D was assumed. ∎

Lemma 5.3 now gives xi=x0 at every point of this dense wall set.
The coordinate xi(x), defined by the continuous focal-distance formula
even on Sigma, is continuous everywhere. Hence M is contained in
{xi=x0}=partial E. Points of M on Sigma are excluded by this same limit,
since xi=1 on Sigma and x0>1.

The inclusion of the compact smooth full boundary M into the connected
ellipsoid surface is a local diffeomorphism: its tangent spaces have the
same dimension and its derivative is injective. Its image is nonempty,
open and closed, and so M=partial E. The complement of an ellipsoid surface
has exactly its bounded inside and unbounded outside components, as follows
also by an invertible affine map from the sphere. On each component D has
no relative boundary, so it contains that whole component or none of it.
Boundedness excludes the outside and nonemptiness forces the inside.
Therefore D=E. Every stipulated CB hypothesis is preserved; some of its
connectedness assumptions are stronger than this argument needs.

## 7. Proof status and reproduction boundary

The preceding lemmas are a complete author derivation, subject to independent
review. No verification response has been fabricated. The proof uses all
modes and the actual same-plane correlations, not free scattering coefficients.
Its only inherited research claim used to classify the final constant is
C048(A), with the exact request/return binding stated in DEPENDENCIES.md.
The C139 material supplies explicit local analytic-set and physical-wall
arguments, not a claimed spheroidal theorem.

Reproduce by checking the banded projection gaps, the factorial plane bound,
the h_l derivative recurrence and normal sum at infinity, the two endpoint
residues, the fixed-boundary Green pairing, the scaled propagation, and the
tail (4.3). Then check (4.8), both nonzero-end estimates in §5, and the
arbitrary-position physical comparison in §6. No numerical scattering,
optimization, parameter search, interval exhaustion or formal proof is used.

The exact final theorem and complete original input follow at the end of the
frozen manuscript. All auxiliary proofs precede the final target statement.
# theorem T_pro — exact final target

## statement

The complete original input follows verbatim. Its unique mathematical target
is T_pro in §1, with every stated quantifier and CB hypothesis retained.
Its historical operational text is reproduced for exact binding and is not
executed in place of the user's finite C140 run instructions.

````text
# C140：轴向长旋转椭球的全实际场与共同零壁刚性

状态 PREPARED。网页发布仅准备任务，不启动本机。用户向本地控制入口派发固定启动语后，授权一次 C140。接续 Rethlas C139，不恢复旧 Goal、C138/C139 或 Pharos。

## 1. 唯一主目标

终极目标仍是一般 CB 唯一性。本轮攻下一非球形原场，而不是继续优化球附近的扰动半径。

固定 k>0、d∈S²、c∈R³、a_parallel>a_perp>0，取

    E={x: ((x-c)·d)^2/a_parallel^2
          + (|x-c|^2-((x-c)·d)^2)/a_perp^2 < 1}。

入射严格为系数一的 p(x)=exp(ik d·x)，轴线与入射方向平行。这是对参考障碍的公开限制，不是旋转原数据后增加入射。主目标为

    F_D(·;d,k)=F_E(·;d,k)  =>  D=E，                    (T_pro)

其中 D 是任意合法光滑 CB 竞争障碍：非空有界、材料路径连通、完整边界紧致嵌入单侧 C∞ 且连通、自身外域连通。D 不预先是旋转体、椭球、解析、星形、凸或近参考；不要求与 E 嵌套，也不要求包含其焦线。全部共振及原完整复远场保留。

T_pro 是待研究命题，不是已存在结果。即使完成，也不是任意两件非球形障碍的一般 CB；非轴向照射、三轴椭球及一般 N/X 仍分别记范围。

## 2. C139 基线和旧机制边界

仓库 ddd99-debug/single-far-field-root。
C139 数学 ref=6a5d2a2dc566e78aaf92dfedae0cbd329ba58848；最后回执 ref=7cc51ec9ce79bf19e49b0514fa8bfce5756096df。
固定目录、原生响应及旧 C048 入口见 SOURCES.md。

先读取 C139 PROOF/DEPENDENCIES/实际响应/NEXT_DECISION。C139 现有 correct 已覆盖球对任意原 CB 竞争者的 B_all，不重复提交。该回执不覆盖本轮椭球命题。旧文中的 pending 标题按实际冻结绑定解释，不改旧正文。

C048 已有共焦长旋转椭球的原平面波排除、完整角算子和径向方程。这些优先复用，不能再次作为本轮新成果。特别注意：C048 通过“两张共焦零壁”先消去全部高角模，再延拓剩余有限和；它没有自动证明原单椭球实际场的无穷和在整个焦线补集收敛。

MATH_NOTE.md 是本次提出的推导入口，不是新接受事实。先核对每个公式、归一化、域与极限；不得因任务书给出就当作前件。

## 3. 首要困难与必要取舍

先尝试证明指定原实际椭球场有一个单值数学延拓

    U_tilde_E ∈ C^omega(R³\Sigma)，
    Sigma={c+s d: |s|≤f}， f=sqrt(a_parallel²-a_perp²)， (P1)

并在原实际外域等于 U_E=p+s_E，保留全模态及完整出射尾。P1 尚未证明，焦线 Sigma 只是本轮首先检验的充分例外集，不预设它恰为最小非可去奇异集。

不把“精确找出每一个不可去奇点”设为强制先决条件。一个足以支持任意竞争者比较的已证延拓域即可；只有其边界妨碍后续比较时，再支付所需不可去性或端部结构。若 P1 过强，须区分：某种级数不收敛、某条路径有单值化问题、真实场不能延拓——三者不等同。寻找另一合法表示或给出准确失败行，不伪称反例。

P1 本身是工具入口，不是新的唯一性机制。本轮继续追求来自同一实际场两相位的限制，排除任意原竞争壁提供的共同零曲线。优先争取

    W(gamma)=W^sharp(gamma)=0，
    gamma 是通过实 xi>1 点的非恒定全纯曲线芽
          => 该实点 xi=xi0，                           (P2)

或只对原竞争壁产生的曲线芽证明同样结论。P2 不要求消除所有孤立零点，也不预设每点横截。若更强的“所有复共同曲线 xi 恒定”失败，不因此放弃足够的原壁结论。

## 4. 具体数学推进顺序

### 4.1 全场表示与首个统一估计

按 MATH_NOTE 的规范建立轴对称角算子、积分定义的完整入射系数 I_n 和真实出射径向解 R_n^+，避免混淆不同手册的特征值位移或径向归一化。

从 k,f,xi0 固定且 n→∞ 的估计，证明无穷和在声明实/复域中的紧集正规收敛，包括所需固定阶导数、实际轴线处的光滑性、原壁迹和出射性。不得用固定 n 的远场渐近去控制全 n 尾；不得用大 kf 渐近当固定 kf 的全阶定理。

若对复 eta 的全平面估计不能立即成立，写出真实已证域和全尾，说明它是否够用。只列标准球长函数或定义一个未知“全和范数”不是已完成的新估计。

### 4.2 两相位与焦点端部：本轮核心研究

对同一场写出完整 W 和系数共轭全纯化 W^sharp，保留原散射系数。计算 MATH_NOTE 的双相指数关系，证明能用于共同零集的界，而非仅给任意输入的正问题有界性。

具体检查复径向变量 xi=1、xi=-1、分支切口、可能的无穷端及 ramification。区别：真实焦线、坐标轴退化、选定单值化切口、实际场不可去集。每个比较函数必须在全部新增边界端有已证明的值/符号/界；不能照抄球的 t→0 赋零操作。

不要仅把 t 改名 xi 或 xi-1 后调用 C138 的曲线定理。若采用最大模/包络方法，重新证明紧化、边界控制、上半连续性与所用复基域条件。若实际端部不允许同一方法，允许采用保留精确场相关性的另一证明，不强制一般 Cauchy 传递或稳定逆。

### 4.3 任意原竞争者的真实比较

若 P1 已付清，核实三维连通开集去掉固定闭直线段仍路径连通；由同远场在 G_D\Sigma 比较 U_D 和 U_tilde_E。不要要求 Sigma⊂D；边界与焦线相交处仅用远离该集合的稠密正规点再取极限。

从实际 q_D 非开片恒零及旋转切向得到局部正规子午弧，并复化为 P2 所需的实际 germ。只用局部切向即可，不强制先证明整个竞争者有径向图。条件闭合证明见 MATH_NOTE；它本身较短，不应代替首个真正新的全场或端部估计。

若只能证明焦线包含于竞争者等额外条件，准确降低范围；不得仍称任意 CB。若 P2 仅得到常数 xi，再按完整场延拓与 C048 的真实共焦排除证明该常数为 xi0。

## 5. 成果分级与去留标准

主成功：T_pro 的完整原对排除得到实际独立原生 correct，全部承重前件可读，范围准确。
实质中间成果：新的全模态继续域与完整尾估计，或可用于原壁的焦点端部/两相位定量限制；明确其尚未闭合的下一箭头，不算已经扩大唯一性覆盖。
仅表示、分离变量、标准 ODE、去线段连通和条件闭合均是参考/入口；不单独作为本轮主成果。

约90分钟用关键公式回答：新证据是什么、它限制了哪个实际对象、还欠哪个具体全尾或端部估计。没有定理不是默认停机点；在本轮时间内继续实算该难点或改实施办法。禁止为了填满时间重做 C048、再证球唯一性、优化 C137 局部常数或转成大规模辅助入射反测试。

发现合法反向证据要保存，不压下；但不授权原题反例参数搜索或用近零远场冒充精确反例。未证不能写成已否定。

## 6. 执行、审查与 Archon Horizon

初始 RH_MODE=RETHLAS_ONLY；HISTORY_VISIBILITY=V2_FULL_HISTORY，按实际依赖读取。一个主作者和一个独立原生验证者为核心，最多3个同时活动模型角色，包含协调器、helper、verifier 与 Horizon；最多一个原生审查在途。不要复建 Pharos 大编排。

成熟对象先冻结完整陈述、证明、依赖和来源；新验证者必须实际收到所用 C139/C048 原文和新推导，重点独立检查全 n 估计、复域、端部、实际数据入口与任意竞争者范围。不以作者报告/旧 correct 代替。拒绝、修复、未返和最终正确版本分别保存。

本机 Archon Horizon 可在完整新承重非形式证明与语义冻结后、现有权限及剩余时间允许时调用；先检查本机帮助和当前安装，不升级重装、不绕过本机工具限制。只形式化 ODE 或最后条件推论不等于证明 T_pro；记录 Lean 构建、公理依赖及未形式化分析。不要为调用 Horizon 而提前牺牲关键研究窗口。

## 7. 时限和交付

一次新 C140，上限4小时。首次本机处理授权（含准备、阅读、上传）之前登记唯一 T0 和 T_stop=T0+14400秒；同轮已活动继承时钟，已结束不重启，有后继不覆盖。更早真实账户硬限额或用户停止优先，不购额、不自动切按量后端、不以耗尽周额度为目标。

前20分钟核对输入/旧范围；20—90分钟实际处理全模态延拓；90—180分钟集中新的两相位或端部难点；约180分钟优先冻结最强成熟对象，及时原生审查；240分钟停止全部本轮模型活动与修订。时间点是安排不是要求第一阶段必须成功才能继续；若直接出现完整反证可提前送审。

保持一份连贯数学主稿和必要配套：STATEMENT.md、PROOF.md、DEPENDENCIES.md、DOMAIN_AND_ENDS.md、RESULT.md、STATE_DELTA.json、DEPENDENCY_GRAPH.mmd、真实审核/计算/形式化记录。每次实质成果及终场增量上传私有 GitHub author/* 新分支，完整对象索引、哈希、远端逐路径回读齐全；回复给固定仓库链接，不只给本机路径。复用旧固定对象，不反复复制长证明包。

保护 main、C064、原分叉、canonical/control、PR91、C138/C139 冻结证据。旧 Goal 只读确认 paused，旧外层定时任务暂停或不存在均不恢复。停止/保存/上传独立处理，旧任务已删除不能使归档中断。截止后仅非模型工具处理已有字节，不补开模型写总结。结束不自动启动 C141；用户贴回结果后由网页协调者继续评估和准备任务。
````

## proof

Set f=sqrt(a_parallel^2-a_perp^2), q=kf and x0=a_parallel/f.
Sections 1–4 establish the actual coefficient-one axial field, its complete
all-mode analytic continuation off the physical focal segment, and its
correlated complex phase bounds. Section 5 pays all finite segment ends,
all radial-infinity ends and local ramification, then proves the real
positive common-germ classification; its final constant classification uses
only the accurately bound C048 confocal assertion. Section 6 compares the
actual competitor on its connected own exterior with the segment removed,
constructs the requisite germs on a dense set of its actual wall, and closes
the entire boundary and material argument. Hence equal complete complex far
fields imply D=E for every parameter and competitor in the exact statement.
This is the complete author proof proposed for independent review; acceptance
is not inferred before the coordinator's actual review returns.
