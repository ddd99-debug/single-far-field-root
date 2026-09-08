# First-alias obstruction for regular polygons, without symmetry of the zero surface

Status: AUTHOR_CANDIDATE_UNVERIFIED. This is a bounded extension written after the previous candidate freeze. It changes none of the earlier frozen proofs or certificates. Its all-N statement is conditional on an explicitly nonzero coefficient; that coefficient is certified here only for N=4,5,6. No original physical counterexample or uniqueness theorem is claimed.

## 1. Local divisibility theorem for every N>=4

Write w=x+i y and let F(w,z) be complex valued and real analytic near an axis point (0,z_0). Suppose, for theta=2 pi/N,

    F(exp(i theta)w,z)=exp(i theta)F(w,z).                    (1.1)

Let A(z) be the coefficient of w in its transverse Taylor expansion, and B(z) the coefficient of conjugate(w)^(N-1). If

    A(z_0)=0,       A'(z_0)!=0,       B(z_0)!=0,              (1.2)

then no embedded C-infinity two-dimensional zero-surface patch of F can pass through (0,z_0). No symmetry, radial-graph form, or preassigned tangent plane is imposed on that surface. The derivative and coefficient in (1.2) may be complex.

Proof. Expand F as a convergent power series in w, conjugate(w), and t=z-z_0. These are valid complex-linear coordinates for the complexification of a real analytic expansion in x,y,t. Covariance (1.1) says that a nonzero monomial w^p conjugate(w)^q t^r must obey

    p-q = 1 modulo N.                                      (1.3)

In particular F is zero on the axis. For N>=4 there is no allowed quadratic transverse term other than w t; since A(z_0)=0, its homogeneous quadratic Taylor polynomial is exactly

    A'(z_0) t w.                                            (1.4)

At every tangent vector of a C2 zero surface through the point, (1.4) must vanish. The common real zero set of t w is the union of the horizontal plane {t=0} and the vertical axis {w=0}. A two-dimensional real linear plane contained in that union must be the horizontal plane. Hence the hypothetical smooth surface is locally a graph

    t=h(x,y),       h(0)=0,       Dh(0)=0,

with h real and smooth. This conclusion was derived, not assumed.

Now examine the Taylor polynomial of F(w,z_0+h(w,conjugate(w))) through degree N-1 in the two transverse variables. Every monomial with p>=1 in the original expansion remains divisible by w after substitution, regardless of the shape coefficients of h. If p=0, the covariance rule forces q=N-1,2N-1,3N-1,... . The first such term is B(z_0)conjugate(w)^(N-1). Its terms with positive powers of t acquire at least two further degrees because h=O(|w|^2). All later aliases already have higher degree. Therefore the homogeneous term of degree N-1 in the composition has the form

    B(z_0)conjugate(w)^(N-1) + w Q_(N-2)(w,conjugate(w)),    (1.5)

for some homogeneous complex polynomial Q_(N-2), with arbitrary shape corrections included in it.

If the composition vanished on a surface, its Taylor polynomial would vanish identically as a polynomial in real x,y. The invertible complex-linear change w=x+i y, conjugate(w)=x-i y identifies these polynomial coefficients with those in C[w,conjugate(w)]. The first term in (1.5) is not divisible by w while the second term is. Thus (1.5) cannot be the zero polynomial when B(z_0)!=0. This is the contradiction.

Only a finite Taylor jet is used; the argument does not presume an analytic zero surface. In particular smooth nonanalytic or flat shape corrections cannot remove the displayed nonzero coefficient. This proves the theorem.

## 2. What lower shape corrections can and cannot cancel

The lowest rotationally allowed non-alias terms have the form w times functions of |w|^2 and z. A real displacement h can sometimes absorb radial terms of this form, provided the needed coefficients after division by A'(z_0) are real. Other terms having a factor w can also interact with lower shape corrections. This proof does not assume these lower equations are solvable; their failure would only give an earlier obstruction.

Even if every lower equation is solvable, all these corrections remain divisible by w. The pure conjugate(w)^(N-1) coefficient in (1.5) survives. It cannot be canceled by arbitrary real smooth shape coefficients of any lower degree or by a horizontal tilt, which (1.4) already disallows. The first-alias condition is therefore a rigorous obstruction after all such possible corrections have been allowed.

If B(z_0)=0, this theorem says nothing about higher aliases or existence of a zero surface. If A'(z_0)=0, the tangent-plane reduction may fail. Neither missing condition is silently dropped.

## 3. Exact regular-polygon Poisson fields

Fix the unit-frequency normalization k=1. For general originally fixed k>0, set y=kx and L=kR; the kernel scales as K_R^k(x,R omega)=k^2 K_L^1(kx,L omega), so this change preserves all zero-surface assertions.

For N>=4 let

    phi_j=2 pi j/N,
    omega_j=(cos phi_j,sin phi_j,0),
    c_j=exp(i phi_j),       j=0,...,N-1.

At a nonresonant radius R, let

    F_(N,R)(x)=sum_j c_j K_R(x,R omega_j),
    K_R(x,R omega)=1/(4 pi R^2) sum_(l>=0)(2l+1)
         [j_l(|x|)/j_l(R)]P_l(xhat dot omega).

These are exact real-kernel Poisson sums. Rotating by 2 pi/N permutes the sources and proves (1.1). Reflection in y conjugates the field, so the coefficients below are real for real z; evenness in z follows from the equatorial source positions.

The linear and first-alias coefficients on the positive axis are

    A_(N,R)(z)=N/(8 pi R^2 z) sum_(l>=0)(2l+1)
                              [j_l(z)/j_l(R)]P_l'(0),

    B_(N,R)(z)=N/[4 pi R^2 2^m m! z^m]
                  * sum_(l>=0)(2l+1)[j_l(z)/j_l(R)]P_l^(m)(0),
    m=N-1.                                                  (3.1)

For the first formula use sum_j c_j cos(phi-phi_j)=(N/2)exp(i phi). For the second, the coefficient of exp(-i m phi) in sum_j c_j cos(phi-phi_j)^m is N/2^m when m=N-1. This is the first angular alias. Radial corrections from |x|=sqrt(z^2+|w|^2) multiply lower monomials by powers of |w|^2 and retain a factor w; they cannot contribute to the pure conjugate(w)^m coefficient. The Legendre Taylor factor 1/m! gives (3.1).

All expansions converge with every derivative on compact interior sets. They extend evenly and analytically to z=0.

## 4. Simple axis roots near the second degree-one pole

Let a in (pi,3pi/2) and R_* in (2pi,5pi/2) be respectively the first and second positive zeros of j_1. The j_1 zero at R_* is simple, and no other angular degree vanishes there: the supplied certificate checks l=0,2,...,7, while l>=8 is excluded by the centrifugal bound l(l+1)>=72>R_*^2.

For each fixed N and each compact |z|<=s<R_*, isolate the l=1 term in A. Its remainder is uniformly bounded with derivatives near R_*. The large-degree part converges geometrically; the finitely many other denominators remain nonzero. Consequently

    j_1(R) A_(N,R)(z)
       -> [3N/(8 pi R_*^2)] j_1(z)/z                       (4.1)

in C1 and higher fixed norms there. The limit is nonzero at zero and has simple zeros only at z=+a and z=-a inside (-R_*,R_*).

Since m=N-1>=3, the l=1 derivative in B vanishes identically. Thus B_(N,R)(z) is continuous through R=R_* near z=+a and z=-a. If B_(N,R_*)(a)!=0, it is also nonzero at -a by evenness and stays nonzero near both points. Equation (4.1) then puts all zeros of A_(N,R) on any fixed |z|<=s in those neighborhoods, where they are simple. At such roots the hypotheses (1.2) apply. At every other axis point A!=0 and the real Jacobian already has rank two, which also precludes a two-dimensional zero surface.

Therefore, CONDITIONAL ON B_(N,R_*)(a)!=0, for every 0<s<R_* and every sufficiently close nonresonant R, no smooth zero-surface patch of F_(N,R) can cross the axis segment |z|<=s. Every bounded smooth whole-zero-boundary domain compactly contained in B_s and intersecting the axis would have a boundary point there and is consequently excluded. This includes smooth radial graphs close to S_a after choosing a<s<R_*.

The coefficient condition is certified below only for N=4,5,6. No all-N sign or nonvanishing assertion is made.

## 5. Bounded rigorous coefficient checks for N=4,5,6

The new standalone `alias_certificate.py` ran using the existing Python executable specified in `../REPRODUCE.md`; it does not import or execute the frozen triangle script. Its output JSON records Python 3.12.14, python-flint 0.7.1, FLINT 3.2.0, and 768-bit working precision.

As in the earlier independently saved calculation, the script brackets roots of sin z-z cos z by 180 exact-rational bisections, starting at [4.4,4.6] and [7.7,7.8]. Endpoint signs and the fixed sign of z sin z prove existence and uniqueness in these brackets. All comparisons are checked with Arb. The rational endpoints and all low-degree nonresonance intervals are saved.

For l>=m with l-m even the derivative coefficient is the exact rational

    P_l^(m)(0)=(-1)^((l-m)/2) (l+m)!
                 /[2^l ((l-m)/2)! ((l+m)/2)!],              (5.1)

and it is zero otherwise. Finite sums are evaluated through l=100 by the rigorously enclosed half-integer Bessel formula j_l(z)=sqrt(pi/(2z))J_(l+1/2)(z). Every denominator is checked to exclude zero.

Here is the full analytic tail bound, including all omitted orders. Let M=101, q=a_+/R_-<1 from the rational root endpoints, and

    C=1/[1-R_+^2/(2(2M+3))].

The alternating spherical-Bessel series gives 0<j_l(a)/j_l(R_*)<=C q^l for every l>=M, because its successive terms decrease and its first correction bounds the denominator below. From (5.1), with u=(l-m)/2 and v=(l+m)/2,

    |P_l^(m)(0)|
      =[(l+m)!/l!] * binomial(l,u)/2^l
      <=(l+m)^m <=(2l)^m.

Thus the absolute tail is bounded by

    3*2^m*C sum_(l=M)^infinity l^(m+1)q^l
      <= 3*2^m*C M^(m+1)q^M
                    /[1-q(1+1/M)^(m+1)].                  (5.2)

The denominator is checked positive for each of the three tested m. The inequality follows by bounding every successive ratio of l^(m+1)q^l by q(1+1/M)^(m+1). The program adds the entire tail as a symmetric outward-rounded ball.

The resulting first-alias intervals are:

    N=4: B in [-0.0006315525363408571 +/- 5.44e-20],
    N=5: B in [ 0.000092128608348168  +/- 1.91e-19],
    N=6: B in [ 0.000002669255251053  +/- 8.56e-19].

Each excludes zero. Hence the conditional conclusion of section 4 is established for these three fixed N at author-plus-computation level, pending its own fresh independent verification. The actual sum tail bounds before the harmless coefficient prefactor are respectively less than 1.260e-14, 2.584e-12 and 5.302e-10. No unbounded-error numerical residual is used.

## 6. Scope, dependencies and stop boundary

This completes the bounded requested extension. Its general mathematical lemma covers arbitrary smooth zero surfaces, and specifically identifies why the first non-w-divisible alias cannot be canceled by any lower shape correction. The finite coefficient checks cover only N=4,5,6. No further coefficient scan or unbounded research queue was started.

The polygon coefficients are freely specified auxiliary drives. They are not asserted to arise from the actual closed-sphere normal derivative under the originally prescribed coefficient-one incident plane wave. The proof excludes certain candidate closed zero surfaces; it does not produce a second obstacle, eliminate off-axis domains, or solve original single-far-field uniqueness.

The real analytic expansion and rotational identities are derived above. Spherical conventions use [DLMF 10.47](https://dlmf.nist.gov/10.47) and [10.51](https://dlmf.nist.gov/10.51). [FLINT real hypergeometric documentation](https://flintlib.org/doc/arb_hypgeom.html) and [python-flint real-ball documentation](https://python-flint.readthedocs.io/en/latest/arb.html) specify the ball/Bessel interfaces; the local runtime version is recorded separately from these newer online documentation versions. No native verifier or Lean checker was run by this helper. Earlier frozen inputs remain byte-for-byte intact.
