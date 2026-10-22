# Full-cutoff estimate: retained input, exact paths, and the current obstruction

Author max2. COMPLETE UNVERIFIED author derivation, round14. No submission
is authorized this round. This continues the entire round13 finite
calculation, which remains unverified. The only accepted mathematical
premises are 9186596065d1c965 and c3b12ad171482057 at their exact scopes.
The frozen Goursat/cyclic candidates are not accepted premises.

## 1. The precise analytic question

Fix the exact circular model

    Delta_perp V+k^2 V+(1-kappa X)^(-2)L V=0,
    f1=a1 t^4, f2=a2 t^4+epsilon cos(r theta)t^5,
    L=kappa^2(d_theta^2+1/4),
    a2-eta a1=-kappa^3 zeta b/8, b>0,
    alpha in {pi/3,2pi/3}, eta=cos(3alpha), zeta=sin(alpha).

Here k,kappa>0, a1,a2,epsilon are real, r is a positive integer, and
theta is 2pi-periodic. The two wall equations are
V(theta,t v_i+f_i(theta,t)w_i)=0, where v1=(1,0),
v2=(cos(alpha),sin(alpha)), and w_i is v_i rotated by pi/2.
Write 3N={3,6,9,...}, z=X+iY, w=X-iY,
H_p=(z^p-w^p)/(2i), C_p=(z^p+w^p)/2.
Put mu(x)=sqrt(1/4+b(x+1)(x+2)). Fix an EXISTING
admissible starting degree n in 3N with mu(n) a positive integer, and
assume mu'(x)>=r/3+delta for every x>=n, with delta>0. No new arithmetic
instance or physical germ is constructed. Let A_n be all q>=n in 3N
with mu(q) a positive integer.

Fact c3b12ad171482057 supplies the full formal product

    V=sum_(q in A_n,sigma=+/-) c_(q,sigma) V^(q,sigma).

Both signs and EVERY later kernel input are retained. For a homogeneous
polynomial P=sum p_(a,c,ell)z^a w^c exp(iell theta), with z=X+iY,w=X-iY,
let ||P||_tau=sum |p_(a,c,ell)|exp(tau|ell|). Define

    Y_N(rho,tau')=sum_(d<=N)rho^d ||V_d||_tau',
    X_N(R,tau)=sum_(q<=N,sigma)R^q exp(tau mu(q))|c_(q,sigma)|.  (1)

The desired estimate is Y_N<=C X_N for fixed positive rho<R and
0<=tau'<tau, with C independent of N and of the kernel array. V_d here
is the truncation of the accepted FULL formal solution. A finite jet
satisfying walls only through N is insufficient: delayed compatibility
through degree N+3 is needed to control its last free amplitude.

For the actual finite linear maps, the optimal constant is exactly

    sup_(q<=N,sigma) [R^q exp(tau mu(q))]^-1
             sum_(d=q)^N rho^d ||V_d^(q,sigma)||_tau'.      (2)

This is the weighted l1 matrix norm: the triangle inequality gives the
upper bound, and one nonzero input coordinate gives equality. Hence
an all-input estimate cannot omit later c_(q,sigma), and it is precisely
a uniform analytic column bound. The existing factorial upper bound
does not settle (2).

## 2. Complete triangular system and exact path sums

Use the canonical mixed-monomial inverse

    I(z^a w^c)=z^(a+1)w^(c+1)/[4(a+1)(c+1)].

Here is the complete finite extractor used throughout. Set negative
degrees to zero, g1=0, g2=g, J=k^2+L, and, for a coefficient list Z,

    b_(i,d)=-sum_(h>=1,0<=u<=h,j=d-3h-u>=0)
           binom(h,u)a_i^(h-u)g_i^u (d_(w_i)^h Z_j)(v_i)/h!,
    F_d=-J Z_(d-2)-sum_(h=1)^(d-2)(h+1)kappa^h X^h L Z_(d-2-h),
    P_d=I F_d, c_d=b_(1,d)-P_d(v1).

At a nonresonant degree use

    Z_d=P_d+c_d C_d+
         [b_(2,d)-P_d(v2)-c_d cos(d alpha)]H_d/sin(d alpha).

At d in 3N use Z_d=P_d+c_d C_d+A_d H_d and retain the residual

    E_d=b_(2,d)-cos(d alpha)b_(1,d)-P_d(v2)+cos(d alpha)P_d(v1).

All sums are finite at a fixed degree, and transverse derivatives of
excessive order are zero. In b_(i,d), g_i^u multiplies AFTER transverse
differentiation. These formulas keep both monomial exponents, repeated
quartic/fifth displacements, and all inherited PDE sources.

For each p in 3N let U_(d,p) be its clean harmonic response with input
A_p H_p, all later free harmonic amplitudes set to zero, and every
resonant residual RETAINED. It is computed by the accepted PDE/first-
wall/nonresonant-second-wall recurrence, without projecting the PDE.
Then V_d=sum_(p<=d)U_(d,p)A_p. Define M_(q,p) as its second-wall
residual at degree q+3 and K_q=cos(q alpha)kappa zeta q/[8(q+1)(q+2)].
The complete actual equations are

    T_q A_q=sum_(p<q)Braw_(q,p)A_p,
    T_q=L+ kappa^2 b(q+1)(q+2), Braw_(q,p)=-M_(q,p)/K_q.  (3)

Right-divide each current column by T_p, replace the quotient times
T_p A_p by its ENTIRE earlier row, and proceed in decreasing p. This
finite algorithm terminates and gives

    T_q A_q=sum_(p<q)Bred_(q,p)A_p,
    Bred_(q,p)=b0_(q,p)(theta)+b1_(q,p)(theta)d_theta.      (4)

Every quotient contribution goes to smaller actual indices. No spectral
inverse or kernel deletion is used in this algebra. This is the full
matrix (39)--(44) of the continuing round13 derivation, not independent
forcing estimates for separate clean columns.

For one accepted seed origin q and sign sigma, write d_j=q+3j and
Omega_j={sigma mu(q)+hr: h in Z, |h|<=j}. Its harmonic amplitudes are
supported in Omega_j. The centered norm used below is
||F||_(tau',center)=sum_ell |Fhat(ell)|exp(tau'|ell-sigma mu(q)|).
On the indicated support, for j>=1,

    kappa^2(mu(d_j)^2-ell^2)
        >=3kappa^2 delta j mu(d_j)
        >=3kappa^2 delta sqrt(b) j(d_j+1).                (5)

Let K_(j,i) be the finite Fourier matrix of T_(d_j)^-1 Bred_(d_j,d_i),
restricted to these input/output cones. Its individual entry is

    [ b0hat_(d_j,d_i)(ell'-ell)
               +i ell b1hat_(d_j,d_i)(ell'-ell) ]
             /[kappa^2(mu(d_j)^2-ell'^2)].               (6)

The seed recurrence is a_j=sum_(i<j)K_(j,i)a_i, a_0=e_(sigma mu(q)).
At a finite cutoff its solution is the finite path sum (I-K)^-1 a_0.
The accepted cone theorem guarantees the full outside-cone equations;
no nonzero kernel forcing is divided here. The independent kernels
outside this one seed cone reappear as all the other inputs in (1).

Thus the actual polynomial transfer column is exactly

    V_d^(q,sigma)=sum_(i:d_i<=d)U_(d,d_i)[(I-K)^-1]_(i,0)e_(sigma mu(q)). (7)

The unsigned path majorant P=(I-|K|)^-1 dominates the entrywise absolute
value of this signed amplitude resolvent. It is generally a MUCH larger
object: absolute values in P are taken before summing different paths.
The obstruction below is to P, not to the actual column (7).
For reference, A_p=i([z^p]V_p-[w^p]V_p), so
||A_p||_tau'<=||V_p||_tau'. An actual V estimate would therefore
control its actual harmonic amplitudes. This does not turn the larger
positive majorant P into a lower bound on those amplitudes.

## 3. Two components for which analytic summation does close

First keep the exact radial chain. For frequency ell and harmonic degree
p it is

    sum_(h>=0)(-1)^h(k^2+kappa^2(1/4-ell^2))^h
                    (X^2+Y^2)^h H_p/[4^h h!(p+1)_h].     (8)

At |ell|=mu(p), its coefficient norm at radius rho is at most
rho^p exp(chi0(p+2)+k^2 rho^2/4), where chi0=b kappa^2 rho^2/4.
This follows from (p+1)_h>=(p+1)^h and summing the exponential series.
Consequently this component alone satisfies (1) with constant
exp(2chi0+k^2rho^2/4), provided

    log(R/rho)+(tau-tau')sqrt(b)>=chi0.                  (9)

This uses BOTH radial exponents; replacing them by a worst 1/d inverse
at each step would lose the factorial. It does not solve either wall.

There is a corresponding full-PDE reconstruction from pure coefficients,
including the complete curvature multiplier. If H=pi V is the sum of
the pure z^p and w^p monomials, the PDE gives

    V=H-I{[k^2+(1-kappa X)^(-2)L]V}.                    (10)

For one frequency put Q_ell(rho)=k^2+kappa^2(ell^2+1/4)/(1-kappa rho)^2.
Each j-fold integral starting at z^a w^c has denominator at least
4^j(a+1)_j(c+1)_j: multiplication by the full analytic coefficient
adds nonnegative exponents, and each integration raises both by one.
Thus a pure input of degree p has total factor at most
exp(rho^2 Q_ell(rho)/[4(p+1)]). Accepted cone completeness gives
|ell|<=mu(p) for every actual pure degree p, for all kernel arrays.
For rho<1/kappa put

    chi=b kappa^2rho^2/[4(1-kappa rho)^2],
    D_rho=2chi+(rho^2/4)[k^2+kappa^2/(2(1-kappa rho)^2)].

Summing nonnegative coefficients gives, uniformly for truncations,

    sum_(d<=N)rho^d||V_d||_tau'
       <=exp(D_rho)sum_(p<=N)(rho exp(chi))^p||H_p||_tau'. (11)

This is an elementary internal derivation of the previously frozen
Goursat component, not use of that unverified candidate as a fact and
not a new convergence claim. It still requires the pure-data bound on
the right. The same integral construction and the two exact wall traces
are equivalent to the original recurrence; neither wall has vanished.
For the original unconjugated chart field U=(1-kappa X)^(-1/2)V, multiply
the bound by (1-kappa rho)^(-1/2). This controls actual reconstruction
once the correlated pure coefficients are bounded.

## 4. A coefficient estimate that closes on the first-neighbor strip

Write Hcal_p=f_p+c_p[L,g]-gamma_p(k^2+lambda_p)g,
lambda_p=-kappa^2b(p+1)(p+2),
c_p=2p(p+4)/[kappa eta zeta(p+3)], gamma_p=4c_p/(p+1).
In this exact model the constant term of R_p(xi) is zero, so the full
background satisfies f_p=lambda_p s_p, where

    s_p=3a1 p(5p^2+30p+37)/[eta zeta(p+3)(p+1)(p+2)]
       -kappa p{3k^2+kappa^2[(b-1)p^2+(18b-6)p+29b+7]}
                                 /[8(p+3)(p+1)(p+2)].

This identity follows by R_p(lambda)=lambda(r2_p lambda+r1_p);
it is not a homogeneous equation for a later amplitude. For p>=3 set

    S_*=27|a1|/zeta+(kappa/8)[k^2/3+kappa^2(
                  |b-1|+|18b-6|/3+(29b+7)/9)],
    M_b=sqrt(5b/4+1/64), E=|epsilon|exp(tau' r),
    H_*=(5/4)kappa^2 b S_*
       +(2kappa E/zeta)(r^2/4+2r M_b)
       +(8E/(kappa zeta))(k^2/16+5kappa^2 b/4),
    C1=H_*/[3kappa^2 delta sqrt(b)].

The elementary inequalities used here are

    |s_p|<=S_*, |c_p|<=2(p+1)/(kappa zeta),
    |gamma_p|<=8/(kappa zeta), mu(p)<=M_b(p+1).

For the first bound, (5p^2+30p+37)/[(p+1)(p+2)]<=9 for p>=3;
the remaining terms follow from p/(p+3)<=1 and p>=3.
In the Fourier norm centered at the seed frequency, multiplication by
g costs E. The full commutator costs
kappa^2 E[r^2+2r M_b(p+1)]. Consequently

    ||Hcal_p F||_(tau',center)<=H_*(p+1)^2||F||_(tau',center). (12)

This includes f_p and ALL fifth-wall terms. By (5), the first-neighbor
edge p=d_i to d_(i+1) obeys

    ||K_(i+1,i)||<=C1(q+3i+1)/(i+1).                    (13)

Retaining this strip alone in the positive path sum gives coefficients
bounded by

    (3C1)^j ((q+1)/3)_j/j!.

Its radius-weighted sum is therefore at most

    (1-3C1 rho^3)^(-(q+1)/3), 3C1 rho^3<1.            (14)

This is exponential in q, so a fixed input-radius/strip margin can
absorb it. It proves that the familiar O(q) first transfer is NOT by
itself an obstruction: the origin-dependent j denominator is essential.
Equation (14) estimates a component of the full path sum. It is not
asserted for the complete system after omitting the other strips.

## 5. The complete cosine entry on the next inherited strip

The full finite right reduction yields

    Bred_(p+6,p)=Rem_p[-sigma_p Ncal_p/K_(p+6)
                                      +Scal_(p+3)Hcal_p],             (15)

where Rem_p is right remainder modulo T_p and
Scal_u=-a_u L+s_u-gamma_u g,
a_u=3kappa u(u+7)/[16(u+1)(u+2)(u+3)].
Ncal_p is the COMPLETE ninth residual of the clean p column. Its
background polynomial B_p and six g words are explicitly given in the
unchanged round13 NINTH_RESIDUAL_COEFFICIENTS.md, equations(C1)--(C4),
and defined independently by its finite recurrence(27)--(28). Those
files remain part of this same unverified calculation, not premises
being promoted without verification. In particular Ncal_p is linear
in g at this degree; repeated quartic displacements are in B_p.

Let Gphys_p be the full scalar background of (15):

    Gphys_p=-8(p+7)(p+8) B_p(lambda_p)/[kappa zeta(p+6)]
                +(s_(p+3)-a_(p+3)lambda_p)f_p.                       (16)

The actual right remainders, including L^2g and Scal Hcal, are retained
in (43)--(44) of the continuing derivation. Their Fourier shift ZERO,
after all cosine terms have been combined, is the exact scalar

    Z_p=Gphys_p+
      8epsilon^2 p(p+7)/[zeta^2(p+6)]
           *[r^2+4k^2/(kappa^2(p+1))-4b(p+2)].                     (17)

It is independent of the input Fourier frequency ell. To derive (17),
write Hcal_p=h0+h1 d_theta, with
h0=f_p+c_p kappa^2 g''-gamma_p(k^2+lambda_p)g and
h1=2c_p kappa^2 g'. Every term linear in g or its derivatives has zero
mean. The only quadratic terms come from -gamma_(p+3)g Hcal_p.
Use mean(g^2)=epsilon^2/2, mean(gg'')=-r^2epsilon^2/2,
mean(gg')=0. The resulting mean is

    (epsilon^2/2)gamma_(p+3)
            [c_p kappa^2r^2+gamma_p(k^2+lambda_p)].

Finally gamma_(p+3)c_p=16p(p+7)/[kappa^2 zeta^2(p+6)] and
gamma_p/c_p=4/(p+1), giving (17). No g term is set to zero, and
the nonzero g'''' coefficient alone is NOT used as a lower bound.

For completeness, the shifts +/-2r in (15) have exact multipliers

    4epsilon^2 p(p+7)/[zeta^2(p+6)]
       *[r^2+4k^2/(kappa^2(p+1))-4b(p+2)+/-2r ell].                 (18)

The two shifts +/-r contain every linear-g word and are recorded in
COMPLETE_COSINE_ROW.md by explicit rational formulas. Thus (17) is
the true zero-shift entry of the complete cosine row; (18) and the
linear shifts are still present in every full matrix/path sum.

The direct background expansion in the continuing derivation gives

    Gphys_p=-6a1^2 b kappa^2 p^3+O(p^2).                            (19)

Here the apparent normalized p^5 and p^4 terms have ALREADY canceled
using the complete earlier equations and reconstruction. Specifically,
the paired highest radial/wall terms obey

    beta4 lambda_p+cD=-3zeta kappa^3 b p(3p+11)/(512W),
    W=(p+1)(p+2)(p+3)(p+4)(p+5)(p+7)(p+8),
    cD=p(a2-eta a1)(p^2+11)/[384(p+1)(p+2)(p+3)(p+7)(p+8)].

The next raw-background coefficients 4D^3/3,-D^3,-D^3/3 sum to zero,
where D=a2-eta a1. Combining the remaining normalized coefficient
with (s_(p+3)-a_(p+3)lambda_p)f_p leaves precisely (19). These are
the explicit cancellations (48)--(50) of the whole preceding proof.
Equation (17) adds only O(p^2) to (19), with leading cosine term
-32epsilon^2 b p^2/zeta^2.

There is a finite explicit constant behind this asymptotic. Put
D6(p)=product_(h=1)^6(p+h). After the displayed exact rational
expressions are combined,

    N(p)=D6(p)[Z_p+6a1^2 b kappa^2p^3]
         =sum_(u=0)^8 n_u p^u.                                    (20)

The denominator cancellations follow directly from (16): the p+7,p+8
factors cancel those in B_p, and the second term has denominators
among p+1,...,p+6. The degree-nine numerator cancels by (19).
Define C_Z=sum_(u=0)^8|n_u|. Since D6(p)>=p^6 for p>=1,

    |Z_p+6a1^2 b kappa^2p^3|<=C_Z p^2.                             (21)

This is an explicit constant obtained by a degree-eight polynomial,
not an unspecified large-p threshold. The default symbolic audit
checks (17),(20) for both eta signs; its raw files stay in computation/.

## 6. Reachability from an EXISTING input, not an arbitrary old load

Assume now epsilon!=0 and a1!=0. Fix ANY accepted canonical input
(q,sigma); set that input equal to one and all other kernel inputs to
zero. No assumption that admissible degrees are infinite is needed.
At a first-neighbor row p->p+3, the Fourier edge ell->ell+hr,
h in {+1,-1}, is nonzero exactly when

    F_h(p,ell)=4b(p+2)-r^2-2hr ell-4k^2/[kappa^2(p+1)] !=0.        (22)

Its numerator before T inversion is
(epsilon/2)c_p kappa^2 F_h. This follows by applying the ENTIRE
Hcal_p to exp(iell theta); the scalar background contributes only
to the zero-shift edge.

There exists an infinite nonzero-edge first-neighbor path starting at
ell=sigma mu(q). Here is an explicit rule and its only possible trap.
For ell!=0, choose the edge moving away from zero if its coefficient
is nonzero; otherwise choose the other edge. Both cannot vanish,
because F_+-F_-=-4r ell. At ell=0 choose either edge if it is nonzero.
A zero-frequency trap could only have been entered from ell=+/-r.
Under the rule, its preceding outward edge would have vanished. If
the preceding degree is p, that would require

    k^2/kappa^2=(p+1)[b(p+2)-3r^2/4].

For both outgoing edges at degree p+3, ell=0, to vanish would require

    k^2/kappa^2=(p+4)[b(p+5)-r^2/4].

The second right side minus the first is

    6b(p+3)+(2p-1)r^2/4>0.                                      (23)

Hence the trap is impossible. The initial frequency is nonzero, so
the rule constructs the path indefinitely. All frequencies remain in
the accepted origin cone, and every T denominator is strictly positive
by (5). This proves actual reachability in the positive path majorant
from the existing source coordinate in (1).

## 7. A factorial obstruction to absolute path summation

Set

    P0=max{8,C_Z/[3a1^2 b kappa^2]},
    c_*=3a1^2 b/(4b+1/4)>0.                                      (24)

Follow the finite path of section6 until a degree p0>=P0 is reached;
let ell_* be its final frequency and B_*>0 the product of its absolute
edge weights. From that point use only the complete zero-shift edges
p->p+6 of (17). Their exact weights in |K| are

    |Z_p|/[kappa^2(mu(p+6)^2-ell_*^2)].

The denominator is positive. Equations(21),(24) give a numerator at
least 3a1^2 b kappa^2 p^3. For p>=8,
mu(p+6)^2<= (4b+1/4)p^2. Therefore each edge weight is at least c_* p.
After J such edges, the corresponding entry of the COMPLETE positive
path majorant obeys

    P_(p0+6J,ell_*;q,sigma mu(q))
      >=B_* (6c_*)^J (p0/6)_J
      >=B_* (6c_*)^J J!.                                      (25)

All other paths in P are nonnegative, so they cannot invalidate (25).
For every rho>0, its radius-weighted output contains

    B_*rho^p0 exp(tau'|ell_*|) (6c_*rho^6)^J J!,                (26)

which is unbounded as J grows. The input norm is the SINGLE fixed
number R^q exp(tau mu(q)). Any angular-strip loss is only a fixed
factor along the final constant-frequency chain. Thus no positive
analytic radius and no finite C can make the absolute-edge path
majorant satisfy the requested estimate uniformly in the cutoff.

This is a precise obstruction to one fully specified proof method,
not a lower bound on A_p, V_d, a physical field, or the signed solution
operator. It keeps the complete cosine row and an actually reachable
origin cone. It does not infer divergence from a p^3 envelope. The
factorial comes from the explicit composable family of exact entries
and a proved nonzero bridge from an existing kernel coordinate.

Consequently, if (1) is true in this parameter range, essential
cancellation must occur BETWEEN different inherited-degree/Fourier
paths in (I-K)^-1 before absolute values are taken. Combining all
terms inside the individual p+6,p coefficient has already been done
in (17) and is insufficient for an absolute-path proof.

## 8. Where a positive estimate would close, and what is still unsummed

Here is a concrete all-column criterion. Suppose, for some fixed B,A>0,
the full reduced operators on the degree-linear bandwidth satisfy

    ||Bred_(p+3h,p)F||_(tau',center)
        <=B A^h(p+1)^2||F||_(tau',center), h>=1.                 (27)

With C0=B/[3kappa^2 delta sqrt(b)], (5) would give
j u_j<=C0 sum_(i<j) A^(j-i)(q+3i+1)u_i for the positive amplitudes.
The exact comparison generating function is

    U(z)=[1-(1+3C0)Az]^(-C0(q+1)/(1+3C0)).                     (28)

To verify it, let H(z)=Az/(1-Az). The equality majorant satisfies
zU'=C0 H(z)[(q+1)U+3zU']; solving this scalar equation with U(0)=1
gives (28). Its nonnegative coefficients dominate the recurrence by
induction. This is exponential in q at any fixed z inside its radius.
It would control the resonant amplitudes after a fixed input margin;
the complete pure coefficients/reconstruction in (7),(11) must still
be controlled as well.

For a1!=0, (27) is false already at h=2 by the EXACT entry (17).
When a1=0, that specific obstruction is absent. The complete five
Fourier shifts on h=2 have constant-symbol degree at most two in p
and derivative-symbol degree at most one; explicit formulas and a
finite coefficient constant are in COMPLETE_COSINE_ROW.md. Thus the
h=1 and h=2 strips alone admit an exponential-in-q majorant in this
subcase, with g retained. No bound for all h>=3 is claimed. The
all-column condition(27) and the nonresonant pure reconstruction are
the precise remaining positive-majorant questions there.

For the general a1!=0 model, the exact object that must instead be
summed with signs is

    sum_(0=i0<i1<...<is=j) K_(is,is-1)...K_(i1,0),              (29)

with the intermediate Fourier indices summed BEFORE taking its norm,
and then the full U reconstruction in (7). In particular, (29) must
cancel the subfamily (25) against other paths on the same accepted
state. Bounding Chat or Cbar as independent loads would erase exactly
this correlation. The enlarged (B,R)<->(Bhat,R) equivalence in
SUPPLEMENT_AUDIT.md does not by itself bound either correlated load.

This distinction can also be expressed by an exact finite row identity.
Let Eraw=(diag(T)-Braw)A and Ered=(diag(T)-Bred)A. At each descending
column p of row q, denote its right-division quotient by Q_(q,p), with
all preceding substitutions already made. The update adds
Q_(q,p) Ered_p to the current row. Therefore, for the complete finite
strictly lower triangular operator matrix Q so obtained,

    Eraw=(I-Q)Ered.                                        (29a)

The product order is the displayed one; its entries are differential
operators and are not commuted. This identity follows by summing the
actual row updates, so it retains every inherited term. It explains
why a large unsigned reduced resolvent need not reflect a large
actual solution: the row transformation also transforms its forcing.
If the initial kernel amplitude is held fixed, T_q A_q=0 at its
origin, and the remaining affine forcing transforms covariantly by
the same identity. Dropping that covariance would amount to replacing
correlated sources by independent ones. No cutoff-independent norm
bound for Q or its inverse is asserted. Reversing (29a) is not an
analytic estimate and does not restore the refuted projected inverse.

One sufficient final form would be a uniform bound for the actual
PURE transfer columns H^(q,sigma)=pi V^(q,sigma):

    sum_d s^d||H_d^(q,sigma)||_tau'
          <=C R^q exp(tau mu(q)),
    s=rho exp(chi),                                          (30)

which (11) would turn into (1) with constant C exp(D_rho). Equation
(30) includes both pure coefficients, every old column and every
kernel input. It has not been proved. This identifies the exact
unpaid estimate without reviving the refuted arbitrary-complement
inverse or replacing the requested model by g=0.

Outside strict slope none of the origin-cone inverses(5)--(6) are used:
actual resonant forcing must satisfy both zero-mode compatibilities,
and each true kernel amplitude needs its own input control. This work
claims no unconstrained product there. No convergence/divergence of
an individual canonical seed, actual fluid-slice relation, source
consumer, or general N/X/CB/SC theorem is established.
