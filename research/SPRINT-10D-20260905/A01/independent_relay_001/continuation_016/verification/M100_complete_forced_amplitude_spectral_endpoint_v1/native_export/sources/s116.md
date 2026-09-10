# Complete abstract operator proof

AUTHOR_CANDIDATE_NOT_FRESH_VERIFIED. The only separate mathematical
dependency is the good-radii lemma used in Section 6; its full author
statement and proof are preserved in dependencies. Sections 1--5,
including the nonannihilation and exact kernel classification for
0<p<1, do not use that lemma.

## 1. A derivative majorant with every constant fixed

Suppose 0<p<1 and |F(z)|<=A exp(B|z|^p), with A,B>0 fixed.
The inequality (u+v)^p<=u^p+v^p for u,v>=0 follows, for example,
by differentiating (1+x)^p-1-x^p and using p-1<0.
By Cauchy's derivative formula on any circle of radius s>0 about z,

    |F^(n)(z)|<=A exp(B|z|^p) n! exp(Bs^p)/s^n.

For n>=1 choose s=(n/(Bp))^(1/p). Put

    d_0=1,
    d_n=n!(e Bp/n)^(n/p),  n>=1.

Then, simultaneously for all z and all n>=0,

    |F^(n)(z)|<=A exp(B|z|^p) d_n.                       (1)

For n>=1, n!<=n^n gives

    d_n <=(e Bp)^(n/p) n^(-(1/p-1)n).

Consequently for every fixed L>0 and fixed integer s>=0,

    sum_n (n+1)^s L^n d_n <infinity.                    (2)

The nth root of its summand tends to zero, which proves (2) directly.
All fixed derivatives of F belong to E_p by (1). There is no asymptotic
constant depending on the derivative index hidden in this estimate.
The restriction B>0 costs nothing: any originally constant bound can
be enlarged to one with B>0.

## 2. Analytic germs, normal convergence and composition

Let psi(w)=sum a_n w^n be an analytic germ at zero. Choose epsilon>0
strictly inside a disk on which a representative is analytic. Cauchy's
coefficient formula gives |a_n|<=M epsilon^(-n), with
M=max_|w|=epsilon |psi(w)|. Combining (1) and (2),

    sum_n |a_n F^(n)(z)|
       <= A exp(B|z|^p) M sum_n epsilon^(-n)d_n.

This proves absolute convergence, uniform convergence on compact sets,
entireness and membership of psi(D)F in E_p. Its definition depends
only on the germ's Taylor coefficients, not on epsilon.

Now take another analytic germ phi(w)=sum b_k w^k. There are
constants M1,M2,L>0 with |a_j|<=M1 L^j and |b_k|<=M2 L^k.
For every z,

    sum_(j,k>=0)|a_j b_k F^(j+k)(z)|
      <= A exp(B|z|^p) M1 M2
                    sum_(n>=0)(n+1)L^n d_n <infinity.   (3)

The bound is uniform on compact sets. The normally convergent series
phi(D)F can be differentiated term by term. For precision, use
Cauchy's integral formula on a fixed slightly larger compact circle
to differentiate the locally uniform series; for each fixed derivative
order the resulting series also converges absolutely by (1)--(2)
with the corresponding fixed shift. It follows that

    (phi(D)F)^(j)=sum_k b_k F^(j+k).

Every fixed additional derivative of the double series is also
absolutely locally uniformly convergent: its majorant is a constant
times sum_n(n+1)L^n d_(n+s) for fixed s, which converges by reindexing
(2). Thus the differentiated-double-series claim includes all fixed
orders, not merely the zeroth order in (3).

Apply psi(D) to phi(D)F and use (3) to interchange the two sums.
Grouping by n=j+k gives

    psi(D)phi(D)F
      =sum_n [sum_(j=0)^n a_j b_(n-j)]F^(n)
      =(psi phi)(D)F.                                  (4)

Thus there is no merely formal composition: the entire double series
is absolutely locally uniformly convergent. The identity germ acts as
the identity operator, and the germ w acts as differentiation.

If psi(0)!=0, choose a smaller disk where
|psi(w)/psi(0)-1|<1/2. The convergent geometric series constructs the
analytic reciprocal germ chi=1/psi there. By (4),

    chi(D)psi(D)F=F=psi(D)chi(D)F.

If a nonzero psi has zero order ell at zero, write psi(w)=w^ell phi(w)
with phi(0)!=0. The preceding inverse and (4) show

    psi(D)F=0 if and only if F^(ell)=0.

The entire Taylor series of F shows that this is equivalent to F
being a polynomial of degree less than ell. For ell=0 the only
solution is zero. If psi is identically zero, its operator vanishes
on all of E_p and no finite zero order is assigned.

## 3. General complex measures with an exponential moment

Let mu be a complex Borel measure with M_a=integral e^(a|h|)d|mu|<infinity
for some a>0. It is a finite measure. For all z,h,

    |F(z+h)|<=A exp(B|z|^p)exp(B|h|^p).

Because p<1, the function Bx^p-ax is bounded above on x>=0.
An explicit bound is

    Bx^p-ax
      <= B(1-p)(Bp/a)^(p/(1-p)).

Thus the defining integral for T_mu F is absolutely convergent and

    |T_mu F(z)|
      <=A exp(B|z|^p)M_a
          exp(B(1-p)(Bp/a)^(p/(1-p))).                  (5)

On each compact set in z the integrand has the same integrable
majorant. Hence its integral is holomorphic, for instance by dominated
Morera on finite triangles followed by the usual continuity argument,
or by the corresponding locally uniform Cauchy integral. This proves
T_mu F is entire and in E_p.

For |w|<a the integral

    psi_mu(w)=integral e^(wh)dmu(h)

is analytic. Expanding the exponential under its absolutely summable
majorant e^(|w||h|) gives the exact Taylor coefficients

    [w^n]psi_mu=integral h^n/n! dmu(h).                 (6)

Moreover, from (a|h|)^n/n!<=e^(a|h|),

    integral |h|^n/n! d|mu|(h)<=M_a a^(-n).

Consequently (1)--(2) imply, locally uniformly in z,

    sum_n integral |F^(n)(z)| |h|^n/n! d|mu|(h)
        <=A exp(B|z|^p)M_a sum_n a^(-n)d_n <infinity.   (7)

Expand the entire Taylor series F(z+h) and apply (7). Equations (6)
and (7) prove the exact identity

    T_mu F=psi_mu(D)F.                                 (8)

In particular if mu(C)=psi_mu(0)!=0, Section 2 gives injectivity on
E_p, and a reciprocal-germ operator supplies a two-sided inverse.
The measure need not be positive or discrete.

For two measures mu,nu with exponential moments, choose a>0 no
larger than either permitted exponent. Their convolution satisfies

    integral e^(a|u|)d|mu*nu|(u)
       <=M_a(mu)M_a(nu),

because |h+k|<=|h|+|k| and total variation is bounded by the pushforward
product total variation. Also

    |F(z+h+k)|<=A e^(B|z|^p)e^(B|h|^p)e^(B|k|^p),

which is absolutely integrable by (5). Fubini therefore proves
T_mu T_nu=T_(mu*nu). The same absolute integration proves
psi_(mu*nu)=psi_mu psi_nu near zero. This agrees with the independently
proved germ composition, without exchanging a conditional series.

## 4. Every analytic germ has the proposed measure representation

Fix epsilon strictly inside an analytic disk for psi and define
mu_psi,epsilon exactly as in STATEMENT. More formally it is the
pushforward of the finite complex measure with density
psi(epsilon e^(i theta))e^(-t)/(2pi) relative to dtheta dt.
For M=max_|w|=epsilon |psi(w)| and 0<a<epsilon,

    integral e^(a|h|)d|mu_psi,epsilon|(h)
       <=M integral_0^infinity exp(-(1-a/epsilon)t)dt
       =M/(1-a/epsilon).                              (9)

The formula remains valid if the actual pushforward total variation
is smaller. Its total mass is

    integral_0^infinity e^(-t)dt
       (1/(2pi))integral_0^(2pi)psi(epsilon e^(i theta))dtheta
       =psi(0).

Writing w=epsilon e^(i theta), dw/w=i dtheta, its translation operator is
exactly the contour/Laplace expression in STATEMENT.

The full coefficient interchange can be proved independently of (8).
The integral of the absolute Taylor majorant, including the bounded
psi factor, is at most

    M sum_n |F^(n)(z)|epsilon^(-n)/n!
                  integral_0^infinity e^(-t)t^n dt
       =M sum_n |F^(n)(z)|epsilon^(-n)<infinity.         (10)

The elementary gamma integral here is n!: integration by parts gives
the recursion from integral e^(-t)dt=1, with boundary terms zero.
Equation (10) is uniform on compact z sets by (1)--(2).
After the justified interchange, Cauchy's coefficient formula gives

    (1/(2pi i))integral_|w|=epsilon psi(w)w^(-n)dw/w=a_n.

The t integral n! cancels exactly the Taylor coefficient's 1/n!,
leaving sum_n a_n F^(n). No extra n! is present in the operator.

The analytic symbol of this measure equals psi for |s|<epsilon.
Indeed its nth moment is n!a_n; alternatively expand e^(sh) using
|s|<epsilon in (9). Thus the symbol is sum a_n s^n=psi(s).
All admissible epsilon choices give the identical germ operator.
The measures themselves need not be unique.
In particular the two-sided reciprocal-germ inverse is an OPERATOR
inverse on E_p. The convolution of chosen representing measures need
not equal delta_0 as a measure: it may differ by a nonzero measure
whose analytic symbol is identically zero.

## 5. Concrete restrictions and counterattacks

The exponent restriction is material. At p=1, take lambda=1,
F(z)=e^z and psi(w)=1-w. Then psi(0)=1 but psi(D)F=0.
Equivalently mu=delta_0-e^(-1)delta_1 has every exponential moment,
mass 1-e^(-1)!=0, yet T_mu e^z=0. Therefore neither invertibility
nor nonannihilation extends to arbitrary exponential-type functions
by the present theorem. An application to a positive-type large
factor would cross this boundary and is not granted by this result.

The identically zero symbol must also be distinguished from a zero of
finite order. Let mu be normalized angular measure on the unit circle
minus delta_0. This measure is nonzero, but all its holomorphic moments
vanish, including its mass. Cauchy's mean-value identity gives
T_mu F=0 for every entire F. Its symbol is identically zero.
Thus "nonzero measure" cannot replace "nonzero analytic symbol".

Conversely, zero mass alone does not imply a zero operator: for
mu=delta_1-delta_0 the symbol is e^w-1, with a simple zero.
On E_p its kernel is exactly the constants, by Section 2.
This is compatible with, but stronger than, a ratio tending to zero.

The analytic-germ assumption cannot be replaced by arbitrary
coefficients a_n. Its geometric coefficient bound is what permits
(2) to justify every single and double sum.
Likewise the exponential moment has a strictly positive exponent a;
mere finite total variation would not bound arbitrary unbounded
translations of all E_p functions.

Both failures have elementary concrete examples. Set

    F(z)=sum_(n>=0)z^n/(n!)^3.

For r=|z| its absolute series is bounded by
(sum_n r^(n/3)/n!)^3=exp(3r^(1/3)), so F belongs to E_(1/3).
Its nth derivative at zero is 1/(n!)^2. Choosing a_n=(n!)^2
makes every term a_n F^(n)(0) equal to 1, so the purported
nonanalytic-germ operator diverges even at zero.

For a finite positive measure with insufficient tail control, take
mu=sum_(j>=1)2^(-j)delta_(j^3). Its mass is finite. For j>=2 put
k=floor(j/2). Since k!<=k^k and k<=j/2,

    F(j^3)>=j^(3k)/(k!)^3>=2^(3k)>=2^(3j/2-3).

Hence sum_j 2^(-j)F(j^3) diverges. This is a function in the
same p<1/2 range as the good-circle assertion, and proves why that
assertion cannot rescue a translation integral without adequate
measure moments.

## 6. Good-circle ratio, with a separate full dependency

Here impose 0<p<1/2 and fix p<q<1-p. Let G be nonzero and satisfy
|G(z)|<=A exp(B|z|^p). The complete author good-radii lemma supplied
in dependencies gives, for each sufficiently large R, a nonempty
set of radii r in [R,2R] on which simultaneously

    |G(z)|>=exp(-K R^p log R),                    |z|=r,
    |G(z+h)/G(z)-1|<=K R^(p+q-1)log R,           |h|<=R^q. (11)

Its actual stronger statement permits fixed finite families and a
full annulus; only (11) is used here. It is not replaced by a numerical
minimum or a pointwise selection depending on h.

Write H=R^q. Split the exact quotient integral into |h|<=H and |h|>H.
The first part, after subtracting the truncated mass, has modulus at most

    K R^(p+q-1)log R times |mu|(C).                      (12)

For |z|=r<=2R, the growth bound and (11) give

    |G(z+h)/G(z)|
      <=A exp(B(2R)^p+K R^p log R) exp(B|h|^p).

Since p<1, for all sufficiently large H and |h|>H,
B|h|^p<=a|h|/2. Multiplying by e^(-a|h|) and using M_a yields

    integral_|h|>H |G(z+h)/G(z)|d|mu|
      <=A M_a exp(B(2R)^p+K R^p log R-a R^q/2).        (13)

The subtracted omitted mass is bounded by M_a e^(-aR^q).
Equations (12)--(13) prove the full uniform ratio estimate in STATEMENT.
Because q>p, R^q dominates R^p log R. Because p+q<1, the first
term tends to zero. These are separate strict inequalities; both
are needed in this particular proof.

The same estimate applies to the representing measure of any fixed
analytic germ, by (9), and to its reciprocal whenever it exists.
In particular if mu(C)!=0, the quotient is separated from zero on
these circles for all large R, proving nonannihilation again. Unlike
Sections 2--3, this geometric quotient argument was stated only for
p<1/2, so that an admissible q exists.

All integrals in this section already define entire functions by
Section 3. Good circles are used for the lower denominator estimate,
not as a substitute for convergence of the original translation integral.

## 7. What remains outside this theorem

No argument above identifies the true acoustic Q multiplier, the
actual forced radiation data, the retained-head approximant or its
full mixed signed transform with T_mu or psi(D). If an application
needs a parameter-dependent measure, its moment constants and
symbol/inverse estimates must be proved with the needed uniformity.
A different kernel for every output degree is not covered merely
by the existence of each individual analytic germ.

The operator statements do not give a lower bound for a difference
of independently represented products, and do not remove the positive
exponential-type boundary demonstrated in Section 5. No contour
deformation, original obstacle alternative, QTAIL or QTAIL4 conclusion
is inferred. There was no numerical test, new model, native verifier,
Lean run or Git/public operation in this mathematical derivation.
