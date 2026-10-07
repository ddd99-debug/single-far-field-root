# Complete proof

All logarithms of positive real numbers are natural. Complex logarithms
are used only where their construction is stated. Zeros are always
counted with multiplicity. No active native material is an input.

## 1. A zero count and an absolutely summable reciprocal tail

Write G(z)=z^m g(z), where m is the finite multiplicity at zero and
c=g(0) is nonzero. Let (a_n) be all nonzero zeros, repeated according
to multiplicity, and let n(t)=#{n:|a_n|<=t}. The sequence may be empty
or finite. For t>=1 choose s in [2t,3t] that is not the modulus of a
zero. Such s exists because a nonzero entire function has only finitely
many zeros in a compact disk. Jensen's identity applied to g gives

    sum_{|a_n|<s} log(s/|a_n|)
      =(1/(2pi)) integral_0^(2pi) log|g(se^(i theta))| dtheta
         -log|c|.

For completeness, the identity on a circle without zeros follows by
factoring the finitely many zeros inside that circle. The quotient is
zero-free on the closed disk and has a holomorphic logarithm there;
the real part satisfies the mean-value identity. For each |a|<s,

    mean_theta log|se^(i theta)-a|=log s:

expand log(1-(a/s)e^(-i theta)) in its uniformly convergent power
series and integrate its real part. Combining the factors and the
zero-free quotient gives the stated identity, including multiplicities.
Thus no limiting convention at a boundary zero is needed here.

Since |g(z)|=|G(z)|/s^m on this circle and s>=1, each zero with
|a_n|<=t contributes at least log 2, and therefore

    n(t) log 2 <= C(1+(3t)^p)-log|c|.

Consequently there is a finite B>0, depending on G and the displayed
growth data, such that

    n(t)<=B t^p  (t>=1).                                  (5)

For example B=[C(1+3^p)+|log|c||]/log 2 is sufficient.
The multiplicity m at zero is kept separately throughout.

Define T(X)=sum_{|a_n|>X}1/|a_n| for X>=1. Splitting into annuli
(2^j X,2^(j+1)X], j>=0, gives

    T(X) <= sum_{j>=0} n(2^(j+1)X)/(2^j X)
          <= B_* X^(p-1),
    B_* = B 2^p/(1-2^(p-1)) < infinity.                  (6)

Only finitely many nonzero zeros lie in |a|<=1, so (6) implies
sum_n 1/|a_n|<infinity. It also proves the precise far-zero scale
required later. Counting only distinct moduli would not prove (5)--(6)
for the logarithmic derivative; multiplicities have not been discarded.

## 2. Radius selection from a positive sum

Fix A>0 and q as in the statement. Let H=A R^q, N=n(4R), and take
R sufficiently large that R>=e, H<=R/2 and

    4H N<=R/2.                                           (7)

This is possible because (5) bounds the left side by a constant
times R^(p+q), and p+q<1. Put

    E_R=[R,2R] \ union_{|a_n|<=4R}
                       (|a_n|-2H,|a_n|+2H).

Repeated intervals do not increase the union's measure beyond the
sum of their lengths; hence |E_R|>=R-4HN>=R/2. On E_R define the
nonnegative finite sum

    S_R(r)=sum_{|a_n|<=4R} 1/abs(r-|a_n|).

For any 0<rho<=4R, the distance |r-rho| is at most 4R when
r belongs to [R,2R]. Therefore

    integral_{E_R} dr/|r-rho|
       <= integral_{r in [R,2R], |r-rho|>=2H} dr/|r-rho|
       <= 2 integral_(2H)^(4R) dt/t
        = 2 log(2R/H).

The possible contribution on each side of rho is separately bounded
by this one-dimensional integral. Summing the N finite terms yields

    integral_{E_R} S_R(r) dr <= 2N log(2R/H).              (8)

If N>0, let

    J_R={r in E_R:S_R(r)<=8N R^(-1)log(2R/H)}.            (9)

Markov's inequality and (8) remove at most R/4 of measure from E_R.
Thus |J_R|>=R/4. If N=0 take J_R=E_R=[R,2R]; every sum in (8)--(9)
is zero. These are measurable sets, and every selected r satisfies

    abs(r-|a_n|)>=2H   for |a_n|<=4R,                     (10)
    S_R(r)<=8N R^(-1)log(2R/H).                           (11)

Only nonnegative sums were averaged. Neither phases nor angular
positions can cancel to hide a near-zero contribution in (8).

## 3. The canonical product and its minimum on the selected annulus

Set P(z)=product_n(1-z/a_n), with empty product equal to 1. This
defines an entire function with exactly the nonzero zeros of G and
their multiplicities. Here are the convergence details. On any fixed
disk |z|<=T, all sufficiently late factors have |z/a_n|<=1/2. On
that tail use the convergent analytic series

    Log(1-z/a_n)=-sum_{k>=1}(z/a_n)^k/k.

Its absolute value is at most 2T/|a_n|. The reciprocal sum proved
above makes the tail series locally uniformly convergent. Its
exponential is holomorphic and never zero. Multiplication by the
finitely many earlier factors proves the claims, including exact
zero multiplicities. This also covers a finite product.

For r in E_R and w satisfying abs(|w|-r)<=H, one has |w|<=3R.
For a near zero |a_n|<=4R, (10) and the reverse triangle inequality
give

    |w-a_n|>=abs(|w|-|a_n|)
             >=abs(r-|a_n|)-abs(|w|-r)>=H,
    |1-w/a_n|>=H/(4R).                                   (12)

For a far zero |a_n|>4R, |w/a_n|<=3/4. The elementary real bound
log(1-t)>=-t/(1-t), 0<=t<1, gives

    log|1-w/a_n|>=log(1-|w/a_n|)>=-4|w|/|a_n|.

Taking finite products and then their nonzero limit, using absolute
convergence for the far logarithms, proves

    log|P(w)|>=-N log(4R/H)-12R T(4R).                    (13)

No factor vanishes on this annulus: (12) excludes the near zeros and
|w|<4R excludes the far zeros. From (5)--(6), the right side of (13)
is at least -K_0 R^p log R for a fixed K_0. The fixed A contributes
only an additive constant to log(4R/H)=(1-q)log R+log(4/A).

Crucially, (13) is a statement about the already constructed product;
it has not assumed that G is a constant times P. This permits a
noncircular proof of that factorization in the next section.

## 4. Proof of the required genus-zero factorization

Since G and z^m P have exactly the same zeros and multiplicities,
Q(z)=G(z)/(z^m P(z)) extends to an entire, nowhere-zero function.
The holomorphic function Q'/Q has a primitive on the simply connected
plane. Choose its primitive F with exp(F(0))=Q(0)=c. Differentiating
Q exp(-F) shows it is the constant 1. Hence

    G(z)=z^m P(z) exp(F(z)),                              (14)

for an entire F. We now prove F is constant rather than assuming it.

For every sufficiently large R choose any r in E_R. On |z|=r,
the growth bound, (13), r>=R>=1 and m>=0 imply

    Re F(z)=log|G(z)|-m log r-log|P(z)|
             <=K_1 R^p log R.

The maximum principle for the harmonic function Re F then bounds
Re F by K_1 R^p log R throughout |z|<=R. This is available for every
sufficiently large R, not just for one exceptional sequence.

We give the short real-part-to-full-function estimate needed to
finish. If f is holomorphic on |z|<=2T, f(0)=0, and Re f<=D with
D>0, then phi=f/(2D-f) is holomorphic, |phi|<=1, and phi(0)=0:

    |2D-f|^2-|f|^2=4D(D-Re f)>=0.

Schwarz's lemma on the disk of radius 2T gives |phi(z)|<=1/2 for
|z|<=T; solving f=2D phi/(1+phi) or directly taking absolute values
in phi=f/(2D-f) gives |f(z)|<=2D there. Apply this with f=F-F(0)
and D=1+max(0,sup_{|z|<=2T}(Re F(z)-Re F(0))). The preceding
upper bound gives D=O(T^p log T). Cauchy's derivative estimates yield,
for every integer k>=1,

    |F^(k)(0)|<=k! O(T^(p-k)log T) ->0 as T->infinity.

Since p<1, every nonconstant Taylor coefficient vanishes. Thus F
is constant and exp(F)=c. We have proved the full special case

    G(z)=c z^m product_n(1-z/a_n),  c!=0.                 (15)

This is the genus-zero, order-below-one consequence of Hadamard's
factorization theorem. The argument above proves the needed case,
including the absence of a nonconstant exponential factor.

## 5. Uniform logarithmic derivative and minimum modulus

On compact subsets avoiding the zeros, differentiation of the tail
logarithm series is legitimate: the derivative terms 1/(z-a_n)
are bounded by 2/|a_n| for sufficiently large |a_n|, locally
uniformly. Equation (15) therefore gives

    G'(w)/G(w)=m/w+sum_n 1/(w-a_n).                       (16)

For r in J_R and abs(|w|-r)<=H, w is nonzero since |w|>=R-H>=R/2.
For near zeros, write d_n=abs(r-|a_n|)>=2H. Then

    |w-a_n|>=d_n-H>=d_n/2.

For far zeros, |w|<=3R and |a_n|>4R give
|w-a_n|>=|a_n|/4. Using (6), (11) and (16),

    |G'(w)/G(w)|
       <= 2m/R + 2S_R(r) + 4T(4R)
       <= 2m/R + 16N R^(-1)log(2R/H)
                     +4B_*(4R)^(p-1)
       <= K_2 R^(p-1)log R.                              (17)

The constants do not depend on w, r or R beyond the stated threshold.
This proves (1), as well as the asserted zero-free annulus.

Using (13) and (15), and increasing R0 so that R-H>=1, gives

    log|G(w)|>=log|c|+m log|w|
                      -N log(4R/H)-12R T(4R)
               >=-K_3 R^p log R.                         (18)

The fixed term log|c| is absorbed into K_3. In particular, small
normalization of G cannot be ignored when discussing uniformity of
constants. Equation (18) proves (2) on the same whole annulus and
therefore on the entire circle |z|=r.

## 6. Every complex shift at once, without an annular logarithm

Let |z|=r and |h|<=H. For 0<=t<=1 the point z+th belongs to the
annulus, because abs(|z+th|-r)<=|th|<=H. It never meets a zero.
Define the ordinary one-dimensional integral

    L(z,h)=integral_0^1 h G'(z+th)/G(z+th) dt.

Differentiating the ratio along the segment, or solving the scalar
linear differential equation for it, gives the exact identity

    G(z+h)/G(z)=exp(L(z,h)).                             (19)

It does not assert existence of a single-valued logarithm on the
annulus. Equations (17) and |h|<=A R^q give

    |L(z,h)|<=A K_2 R^(p+q-1)log R =: epsilon_R.

Because p+q<1, epsilon_R tends to zero. For R large enough that
epsilon_R<=1, the elementary inequality |exp(v)-1|<=2|v| for
|v|<=1 proves (3). All bounds were independent of the angle and
of h, so the conclusion has exactly the simultaneous quantifiers
in T2. It also includes h=0. No choice of r depends on h or z.

## 7. A fixed finite family, including fixed complex scales

Apply Sections 1 and 4 individually to each fixed G_j. Take the
multiset union of all their nonzero zeros, retaining multiplicities
from every factor. Its count is bounded by B_total t^p with
B_total=sum_j B_j. Perform Section 2 once for that multiset. In
particular all distances used by every individual function satisfy
(10), and each individual's nonnegative S_j is at most S_total.
The far reciprocal tail is bounded in the same way. The origin
multiplicities m_j and constants c_j are finite and fixed, so
(17)--(19) and the individual product lower bounds hold for every
j with a common constant after taking a maximum. This proves T3
with a single set of radii of measure at least R/4.

Equivalently the finite product has precisely this zero multiset,
but product-ratio closeness by itself would not bound individual
ratios. It is the positive zero-distance bound in the proof that
passes to each factor; cancellation of logarithmic derivatives
plays no role.

For T4 put F_j(z)=G_j(c_j z), with c_j!=0. Each F_j is nonzero entire
and satisfies (H) with a changed constant because

    log max(1,M_(F_j)(t))<=C_j(1+|c_j|^p t^p).

Choose the fixed shift multiplier

    A_*=max(1, max_j |c_j|^(-1)),

and apply T3 to the finite family F_j using A=A_*. For a complex
h with |h|<=R^q, apply T2 for F_j with shift h/c_j to obtain the
first ratio in (4); apply it with shift h to obtain the version
with c_j(z+h). The minimum modulus follows from (2) for F_j.
All shifts are covered by A_* R^q and all scales are fixed, proving
every assertion of T4. This also explains why a scale depending
on R or a zero scale with G_j(0)=0 is not silently included.

## 8. Exact dependency and stopping boundary

The argument used only elementary one-variable complex analysis
(isolation of zeros, local uniform convergence of holomorphic series,
primitive on a simply connected zero-free quotient, mean value and
maximum principles, Schwarz lemma and Cauchy estimates) and elementary
real integration. Sections 1 and 4 supply the needed Jensen and
Hadamard special-case arguments. No actual-source asymptotic theorem,
numerical experiment, pending verdict or native assertion was used.

The asserted good-radius theorem is completely derived under (H).
It does not establish (H) or nonzero entire source representation for
the ongoing physical problem, and does not justify an exchange with
an infinite signed convolution. Those are further mathematical arrows.
