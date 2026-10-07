# Independent proof and identification of the original M102-G1 moments

This new author proof addresses the actual missing evidence, not a new substitute counterexample. The original terminal failure is preserved separately. No earlier verdict or author-check statement is a mathematical premise.

## 1. Exact original instance and its relation to the native claim

The staged sources are authors/all_orders/STATEMENT.md and PROOF.md under the immutable continuation_016_explicit_source.refs directory. Their corresponding originals are under .runtime/c016_all_orders_countertest_001. The byte-binding program in this packet compares the two copies for every original package file and preserves their full bytes.

They define, with fixed tau,d,b>0,

    k(s)=exp(-1/s-1/(1-s))  (0<s<1), zero elsewhere,
    mu_n=integral_0^1 exp(-ns)k(s)ds,
    rho_n=(-1)^n mu_n,                                   (1)
    Phi(z)=sum_(n>=0)z^n/(n!)^3,
    J(z)=sum_(n>=1)z^n/[n(n!)^3],
    E(z)=sum_(n>=1)mu_n z^n/(n!)^3,
    A(z)=Phi(tau z)+E(-tau z), W(z)=-d J(tau z).           (2)

All finite entries in (1)--(2) are as displayed; in particular A(0)=1 and E(0)=W(0)=0. The alternating sequence in the native phrase is rho_n, the normalized correction to the coefficients of A. The nonalternating sequence is mu_n. The generating function with the asserted finite singularity is the ORDINARY generating function of rho_n, not the entire factorial-weighted function E or A. This distinction is essential.

Native SOURCE_BINDINGS.json explicitly lists the staged all_orders STATEMENT and PROOF with SHA256 f44e34a735c8d69300807b977cd3c11d655952db4da643be3775ffa569e1d621 and 66bdaae7a875257a69ee860929271c6bb0d9ac0e28ef807f7a9b8abe6cc45309 respectively. The new byte receipt checks those values against the actual files; the argument below proves their properties independently instead of treating a hash as mathematical evidence.

The original exploration suggested exp(-sqrt(n)), then explicitly selected (1). The final original SOURCES_AND_SCOPE explains that distinction. We preserve that history and do not identify the suggestion with the final moment sequence.

## 2. Flatness, all orders, and the original quantitative lower bound

Let f(s)=exp(-1/s) for s>0 and zero for s<=0. On s>0 every derivative is exp(-1/s) times a polynomial in 1/s. Each tends to zero at the origin because x^m exp(-x) tends to zero for every fixed m. The derivative difference quotients have the same property. Induction therefore makes f and all its zero-extended derivatives continuous; f is C-infinity and flat at zero. Thus k(s)=f(s)f(1-s) is C-infinity, supported in [0,1] and flat at both endpoints. It is positive at every point of (0,1). An analytic germ with all Taylor coefficients zero would vanish in a neighborhood; hence k is not analytic at zero.

Since 1/s+1/(1-s)=1/[s(1-s)]>=4, one has

    0<mu_n<exp(-4)<1.                                    (3)

For every integer N>=0 the quotient k(s)/s^N is bounded on (0,1), by the exponential flatness at zero and compactness away from zero. Consequently

    mu_n<=C_N integral_0^infinity exp(-ns)s^N ds
         =C_N N!/n^(N+1).                               (4)

The integral identity follows by scaling and N integrations by parts. This proves decay beyond every fixed inverse power without assuming any uniform control of C_N as N grows.

For n>=16 put v=sqrt(n). The interval [1/v,2/v] lies in (0,1/2]. On it ns<=2v, 1/s<=v and 1/(1-s)<=2. Its length is 1/v, so

    mu_n>=v^(-1) exp(-3v-2).                             (5)

This is exactly the original proof's inequality. It already implies lim mu_n^(1/n)=1 together with (3), because log(mu_n)/n is squeezed between a quantity tending to zero and zero. It also implies mu_n/exp(-Tn) tends to infinity for every T>0. Thus the original precise bound alone proves the required obstruction to exponentially small remainders.

## 3. Strengthening the literal exp(-3sqrt(n)) wording for the SAME moments

The native paragraph abbreviates its lower bound as exp(-3sqrt(n)). It would be invalid simply to omit the factor n^(-1/2)exp(-2) from (5). We instead prove that literal bound for all n>=256 by a different subinterval of the same defining integral (1).

For n>=256 and v=sqrt(n)>=16 use [1/v,3/(2v)], of length 1/(2v). It lies in (0,1/2). On that whole interval

    ns<=3v/2, 1/s<=v, 1/(1-s)<=2.

Hence

    mu_n >= (2v)^(-1) exp(-5v/2-2).                      (6)

For v>=16 we have log(2v)<=v/4. At v=16 this is log32<4, since the first five terms of exp4 already sum to 103/3>32; the derivative of v/4-log(2v) is 1/4-1/v>0 thereafter. Also v/4+2<=v/2 for v>=8. Thus log(2v)+2<=v/2, and (6) gives

    BOX: mu_n>=exp(-3sqrt(n)), n>=256.                   (7)

This is a new elementary strengthening for the exact original sequence. It is neither a change of instance nor an assertion that the original source printed (7). Its proof is entirely analytic; the small rational checks accompanying this package only confirm constants such as 103/3>32.

## 4. The ordinary generating-function singularity

Define B(z)=sum_(n>=1)mu_n z^n. Its radius is exactly one by lim mu_n^(1/n)=1. For every nonnegative integer j, (4) gives sum n^j mu_n<infinity. It follows that every termwise differentiated series converges absolutely and uniformly on the closed unit disk.

Suppose B extended holomorphically to a neighborhood of 1, agreeing with its original series inside the unit disk. Continuity of every derivative up to that boundary then gives

    B^(j)(1)=sum_(n>=max(1,j))(n)_j mu_n>=0,              (8)

where (n)_j is the falling factorial, and (n)_0=1. Choose delta>0 sufficiently small that the Taylor series of that continuation about 1 converges absolutely at 1+delta. Tonelli's theorem applies to the nonnegative terms in (8), so

    sum_(j>=0)delta^j B^(j)(1)/j!
       =sum_(n>=1)mu_n sum_(j=0)^n binom(n,j)delta^j
       =sum_(n>=1)mu_n(1+delta)^n<infinity.               (9)

But the terms on the last right side have nth root tending to 1+delta>1 and do not even tend to zero. This contradiction proves that B has no holomorphic continuation near 1.

The alternating ordinary generating function is R(z)=sum_(n>=1)rho_n z^n=B(-z). If it extended holomorphically near -1, composition with z->-z would extend B near 1. Therefore R has the required singularity at -1.

Several distinctions are material. Radius one by itself would only give some singular boundary point, not identify -1. Positivity and the complete derivative convergence in (8)--(9) identify the point. R nevertheless has a finite value and derivatives of every order at -1 from the closed disk, since the differentiated coefficient series are absolutely summable. We do not assert a pole, an isolated essential singularity or blow-up there. The property is precisely failure of holomorphic extension across that point. Finite changes of rho_n alter R by a polynomial and cannot remove this obstruction.

## 5. Why every positive-interval K1 representation excludes rho_n

Assume for contradiction that for some T>0, complex polynomial P and K in L1(0,T),

    rho_n=P(n)+integral_0^T exp(-ns)K(s)ds+epsilon_n,
    |epsilon_n|<=C exp(-Tn),                             (10)

for all sufficiently large integer n. Extend the identity to n>=1 by modifying the finitely many errors; the same bound holds after increasing C. Equivalently one may retain a finite polynomial correction in the generating function. For |z|<1, absolute integrability and the geometric series give

    R(z)=sum_(n>=1)P(n)z^n
          +integral_0^T [z exp(-s)/(1-z exp(-s))]K(s)ds
          +sum_(n>=1)epsilon_n z^n.                     (11)

The first term is a finite linear combination of (z d/dz)^j[z/(1-z)], hence rational with its only possible finite pole at 1. Near -1 the integral denominator is uniformly nonzero: for |z+1|<1/2, Re z<0 and Re(1-z exp(-s))>=1. The integrand and all its local analytic power series are uniformly bounded by constants times |K(s)| on smaller disks, so the integral is holomorphic there. The error series has radius at least exp(T)>1; choose the disk at -1 small enough also to lie within that radius. Thus (11) would extend R holomorphically near -1, contradicting Section4.

This excludes (10) even with a complex integrable kernel and a SINGLE positive cutoff. Native K1, requiring a single entire kernel and every fixed cutoff, is strictly more restrictive and is therefore also excluded. The sign (-1)^n cannot be absorbed into a positive-real interval kernel under these exact error hypotheses. In multiplicative coordinates the original sequence is the moment of the negative interval: rho_n=integral_0^1(-exp(-s))^n k(s)ds.

## 6. Why the nonalternating moments do not have a zero analytic germ

For the SAME unsigned moments, the original smooth kernel does give for every 0<T<1

    mu_n=integral_0^T exp(-ns)k(s)ds+epsilon_(n,T),
    |epsilon_(n,T)|<=||k||_infinity exp(-Tn)/n;            (12)

for T>=1 the remainder is zero. Thus smooth flatness alone does not force exponential decay. The failure is analyticity at zero.

Suppose instead there were one polynomial P and one kernel K holomorphic on a neighborhood of zero, with

    mu_n=P(n)+integral_0^T exp(-ns)K(s)ds+O_T(exp(-Tn))   (13)

for every sufficiently small fixed T>0 within that neighborhood. Fix one such T. For each fixed integer J, Taylor expansion with its bounded remainder on [0,T] and elementary Laplace moments give

    integral_0^T exp(-ns)K(s)ds
       =sum_(j=0)^J K^(j)(0)n^(-j-1)+O_J(n^(-J-2)).      (14)

Indeed the Taylor remainder is bounded by C_J s^(J+1); its integral is bounded by C_J(J+1)!n^(-J-2). Extending any of the finitely many monomial integrals to infinity introduces only exp(-Tn) times a fixed polynomial in 1/n. This proves (14), rather than assuming a Watson expansion.

Equation (4) first forces P=0 in (13). Comparing the first nonzero inverse-power term in (14), successively for each J, forces every K^(j)(0)=0. Holomorphy forces K to vanish on a disk about zero. Choose a positive T in that disk. Equation (13) would then say mu_n=O(exp(-Tn)), contradicting either (5) or the literal bound (7). This proves the unsigned exclusion, with every finite change still harmless.

The original proof also states exclusions for 1+rho_n and w_n/a_n. They can be checked without adding a new premise. The former follows by subtracting the constant 1 in (10). For the latter, from (1)--(2),

    w_n/a_n=-d/[n(1+rho_n)],
    w_n/a_n+d/n=d rho_n/[n(1+rho_n)].                  (15)

Its full inverse-power expansion is -d/n by (4). If it had (13)'s analytic-germ structure, (14) would force P=0 and K identically -d near zero. It would follow that the left difference in (15) is O(exp(-Tn)). But (3),(5) give its magnitude at least d mu_n/[(1+exp(-4))n], which is not exponentially small. This independently checks the related original assertion without using it as a premise of the two native properties.

## 7. Full-source read audit and the repair boundary

The original STATEMENT, all eight PROOF sections, all ADVERSE_CHECKS, SOURCES_AND_SCOPE and READOUT were read in full. The prior countertest snapshot was also read in full; the original all_orders proof rederives all its needed torus and elementary growth arguments, so that antecedent is provenance rather than an omitted theorem premise.

The other original properties were checked for consistency with the exact instance: 0<mu_n<exp(-4) gives positivity of the full A coefficients and the uniform ratio denominator; the three-exponential diagonal majorant and a positive term near n=floor((tau r)^(1/3)) give order/type; the double-torus constant-term integral bounds Phi(-x) by exp(3x^(1/3)/2); combining (5) with that positive term bounds E(x) below by exp(3s-3sqrt(s)) times the displayed reciprocal power. These bounds give the negative-ray and full even-reflection comparison in the original proof. The full proof, not this check summary, is supplied for any fresh reviewer asked to assess those broader original assertions. The present new acceptance target is the exact missing-instance evidence and K1 exclusions in Sections1--6.

The original M102 report says wrong with no critical errors and one evidence gap; its bytes remain preserved. The native PROOF_BOREL Section7 sentence, duplicate blueprint paragraph and ADVERSE item4 remain unchanged and are byte-bound. This supplement supplies missing original definitions and full proofs, plus the literal lower-bound strengthening (7). It does not replace the example, omit a claim from the exhaustive acceptance scope or assert that a new verifier has accepted the repair.

No computation of mu_n is required by the proof. No numerical fit, finite tail scan, model/native/verifier call, package installation, Git action, public edit or change to the original physical problem was made. The actual full signed-source B17 is neither reproved nor re-adjudicated by this bounded repair.
