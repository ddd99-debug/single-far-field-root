# Proof packet: compact-source spectrum and an exact upper zero cap

This packet establishes the scoped statements in STATEMENT.md. It does not certify the original inverse-obstacle problem. Symbols j_l, y_l, h_l=h_l^(1)=j_l+i y_l denote spherical Bessel and outgoing spherical Hankel functions, and P_l is the Legendre polynomial normalized by P_l(1)=1. We use (-1)!!=1. Public identities actually read are listed in SOURCES.md.

## 1. Exact source class and angular representation

Let g be a compactly supported distribution in R^3 with max{y_3:y in supp g}<H. For x outside supp g, define

    v(x)=<g(y), Phi_k(x-y)>,   Phi_k(x)=exp(ik|x|)/(4*pi*|x|).

The distribution pairing is bilinear, with no complex conjugation. Such a v is smooth and real analytic away from the source, solves (Delta+k^2)v=0 there, and is outgoing. Derivatives in y of the standard far-distance kernel expansion show uniformly in direction that v=O(1/|x|) and (partial_|x|-ik)v=O(1/|x|^2). Compact distributions have finite order, so only finitely many derivatives of that kernel expansion are required. These bounds apply outside a fixed ball containing supp g.

Use the tangential Fourier convention

    F[f](xi)=integral_R2 exp(-i xi dot x') f(x') dx',
    F^{-1}[a](x')=(2*pi)^(-2) integral_R2 exp(i xi dot x') a(xi) dxi.

For real xi let

    gamma(xi)=sqrt(k^2-|xi|^2)                 if |xi|<k,
               i sqrt(|xi|^2-k^2)             if |xi|>k.

Its value on the measure-zero grazing circle is immaterial for the following integrals. Define

    A_H(xi)= i/(2 gamma(xi))
       * <g(y), exp(-i xi dot y') exp(i gamma(xi)(H-y_3))>.

Then A_H belongs to L^1(R^2), and for every z>=H,

    v(x',z)=(2*pi)^(-2) integral_R2
         A_H(xi) exp(i xi dot x') exp(i gamma(xi)(z-H)) dxi.       (1)

The integral is absolutely convergent. Any fixed finite collection of x',z derivatives can be taken under the integral. In particular, (1) is a classical representation in the closed upper half-space, without assuming a square-integrable trace.

### Proof of (1), including grazing and large frequencies

First replace k by k+i epsilon, epsilon>0, and take the square root gamma_epsilon with positive imaginary part. The tangential Fourier transform of Phi_{k+i epsilon} satisfies the one-dimensional equation

    (partial_z^2+gamma_epsilon^2) F_{x'}Phi_{k+i epsilon}=-delta_0(z).

Its decaying solution is i exp(i gamma_epsilon |z|)/(2 gamma_epsilon): the derivative jump is -1. Thus convolution with g gives (1) with k+i epsilon and gamma_epsilon. This calculation is initially justified for smooth sources using the decaying fundamental solution, and then for compact distributions by distributional convolution/differentiation; alternatively one can directly pair the kernel identity with g.

Choose a compact neighborhood of supp g whose height is at most H-delta for some delta>0, and an order-N distribution estimate on that neighborhood. Differentiating the exponential in y contributes at most a polynomial in |xi| and |gamma|. Consequently, near the bounded grazing circle the absolute amplitude is bounded by C/|gamma|, while for |xi|>=2k it is bounded by

    C (1+|xi|)^N exp(-delta sqrt(|xi|^2-k^2)) / sqrt(|xi|^2-k^2).  (2)

Changing N or the constant absorbs all fixed derivative factors. Near |xi|=k, |gamma| is comparable to ||xi|-k|^(1/2), which is integrable against the two-dimensional polar measure. Estimate (2) is integrable at infinity, even after multiplication by any fixed polynomial. This proves the stated L^1 and derivative conclusions.

The same bounds, with harmless changed constants, dominate the epsilon amplitudes for 0<epsilon<k/2. Indeed |(k+i epsilon)^2-|xi|^2| is bounded below by a constant times |k^2-|xi|^2|: when |k^2-|xi|^2|>=2epsilon^2 use the real part, and in the complementary case use the imaginary part 2k epsilon. At large |xi| the imaginary part of gamma_epsilon is bounded below by a positive constant times |xi|. Dominated convergence therefore gives (1) from limiting absorption. No additional delta distribution on the grazing circle occurs: the boundary value here is the locally integrable inverse square root. The compact source-field convolution converges at every point separated from supp g, including its required derivatives, by the same finite-order distribution estimate.

The total field is obtained by adding exp(ikz) separately. In tangential Fourier language its incident term is (2*pi)^2 exp(ikH) delta_0 at z=H; it is not an L^1 amplitude or an L^2 trace.

The far-distance bound also implies that U has no zeros outside some ball: there |v|<1 while |exp(ikz)|=1. Thus an entire graph over all of R^2, or any other unbounded zero set, is excluded immediately. This does not exclude a bounded open graph such as the cap constructed below.

### Why this class contains physical scattered fields above an obstacle

For a bounded C^infinity sound-soft obstacle D with connected exterior, let nu be its normal directed into the exterior and let U_D be its physical total field. Exterior Green representation and U_D=0 give, for exterior x,

    u_D^s(x)=-integral_{partial D} Phi_k(x-y) partial_nu U_D(y) dS_y.

For a smooth boundary and plane incidence the boundary density is smooth by boundary elliptic regularity. It defines the compact distribution g=-(partial_nu U_D)dS, supported on partial D. Thus (1) applies for every H strictly above the obstacle's supporting height. Equivalently, extending U_D by zero inside D and subtracting p produces the same surface-source representation. Disconnected obstacle components do not change this argument.

### A trace need not be L^2

Take g=delta_c, where c_3<H. After translating the tangential origin, the squared trace modulus is

    |v(x',H)|^2 = 1/[16*pi^2 (|x'|^2+(H-c_3)^2)].

Its integral over R^2 diverges logarithmically. Its Fourier amplitude nevertheless belongs to L^1 by the argument above. This also displays the failure of a blanket Plancherel-based L^2 premise.

### A nonzero compact-source upper field requires evanescent spectrum

Suppose A_H vanished almost everywhere for |xi|>k. Then the right side of (1), with the integral restricted to |xi|<=k, defines an entire Helmholtz solution V in R^3: the frequency vector (xi,gamma(xi)) is real and has norm k, and its L^1 amplitude has compact support. The integral and every derivative converge locally uniformly even for complex x. In the upper half-space V=v. By unique continuation, equality extends to the unbounded component of R^3\supp g, and in particular to the exterior of a ball containing the source. Thus V is an entire outgoing Helmholtz solution.

An entire outgoing Helmholtz solution is zero. One elementary proof expands it in regular spherical waves j_l(kr)Y_lm about the origin; outgoing radiation excludes each nonzero regular coefficient, since j_l=(h_l^(1)+h_l^(2))/2 has a nonzero incoming part. The same conclusion follows from the exterior Green identity, Rellich's lemma and unique continuation. Therefore v=0 above H. Contrapositively, every nonzero upper field in this compact-source class has nontrivial evanescent amplitude. This is an exact structural reason that truncation to a real angular cap does not describe the present physical source class.

## 2. A sphere-scattering series that continues to every r>0

We prove the continuation directly, to avoid presuming that an infinite multipole series is a finite-order point source.

Temporarily choose any a>0 and center c. Put r=|x-c|, t=(z-c_3)/r, and q=ka. Define

    b_l=-(2l+1)i^l j_l(q)/h_l(q),
    s(x)=exp(ik c_3) sum_{l=0}^infinity b_l h_l(kr) P_l(t).      (3)

All denominators are nonzero. In fact the finite positive identity

    |h_l(q)|^2=j_l(q)^2+y_l(q)^2
      =sum_{m=0}^l [(2m)!(l+m)!/(2^(2m)(m!)^2(l-m)!)] q^(-2m-2)

implies the exact lower bound

    |h_l(q)| >= (2l-1)!! q^(-l-1), q>0.                       (4)

This follows from the m=l term; it includes l=0. This is DLMF 10.49.17-18 specialized to real q, and also proves nonvanishing without any asymptotic argument.

The convergent power series for j_l yields

    |j_l(q)| <= q^l/(2l+1)!! * exp(q^2/[2(2l+3)]).

Indeed its mth absolute term is q^l(q^2/2)^m/[m!(2l+2m+1)!!], and each additional double-factorial factor is at least 2l+3. Combining with (4), and writing C_q=exp(q^2/6), gives

    |b_l| <= C_q q^(2l+1)/[(2l-1)!!]^2.                     (5)

The finite outgoing formula is

    h_l(t)=(-i)^(l+1) exp(it)/t
        * sum_{m=0}^l i^m (l+m)!/[m!(l-m)!(2t)^m], t>0.       (6)

Let C_{l,m}(t)=(l+m)!/[m!(l-m)!(2t)^m]. For m=l-s,

    C_{l,l-s}(t)/C_{l,l}(t)
      =(2t)^s/s! * product_{j=0}^{s-1} (l-j)/(2l-j)
      <=t^s/s!.

For l=0 the empty-product formula has the same conclusion. Hence

    |h_l(t)| <= exp(t) (2l-1)!! t^(-l-1).                    (7)

On any annulus r_0<=r<=r_1 with r_0>0, |P_l(t)|<=1 for real t in [-1,1], and (5)-(7) bound the lth term of (3) by

    C_{q,k,r_1} (a/r_0) * (ka^2/r_0)^l/(2l-1)!!.           (8)

The ratio of consecutive majorant terms tends to zero. Thus (3) converges uniformly on every compact subset of R^3\{c}. Every term solves Helmholtz there, so the uniformly convergent series solves Helmholtz in distributions (pass the equation against a compactly supported test function). Interior elliptic regularity then makes the sum smooth and real analytic. Moreover interior derivative estimates applied to tails on a slightly larger compact annulus imply convergence in every C^m norm on smaller compact annuli. This proves all regularity needed below, including across the sphere r=a.

At r=a the Rayleigh expansion gives

    exp(ikz)=exp(ik c_3) sum_{l=0}^infinity (2l+1)i^l j_l(ka)P_l(t).

Consequently exp(ikz)+s(x)=0 on the entire sphere r=a, with exact cancellation of the convergent series.

### Outgoing behavior of the whole infinite series

It remains to check radiation for the sum, rather than merely for each summand. Write (6) as

    h_l(kr)=(-i)^(l+1) exp(ikr)/(kr) p_l(1/(kr)),
    p_l(v)=sum_{m=0}^l i^m (l+m)! v^m/[2^m m!(l-m)!].

Fix R>0. For r>=R, the sum of the absolute polynomial terms is at most

    Q_l(R)=sum_{m=0}^l (l+m)!/[m!(l-m)!(2kR)^m]
          <=exp(kR)(2l-1)!!/(kR)^l.

By (5), both sum_l |b_l|Q_l(R) and sum_l (l+1)|b_l|Q_l(R) converge. Each inverse power r^-m has derivative bounded in magnitude by (m/r) times that term's magnitude, so uniform summation proves

    s=O(r^-1),       (partial_r-ik)s=O(r^-2), r -> infinity,

uniformly in angle about c. The polynomial series and its angular first derivatives have the same convergent majorants with only polynomial factors in l; one can use the polynomial bound sup_{[-1,1]}|P_l'|<=l^2. Hence grad s=O(1/r). The unit radial directions about c and about the origin differ by O(1/|x|), so their directional derivatives of s differ by O(1/|x|^2). This transfers the Sommerfeld estimate to the coordinate origin. The far-distance expansion can likewise be differentiated and |x-c|=|x|-hat{x} dot c+O(|x|^-1) transfers its far-field form. This verifies that s is genuinely outgoing, not an entire incident superposition disguised as a scattered field.

We have now constructed and checked the usual ball scattered field outside r=a and its Helmholtz continuation to every r>0. We have NOT asserted that the singularity at c is a finite-order point distribution. The next step deliberately avoids that false inference.

## 3. Exact smooth compact-source zero-cap counterexample

Return to the prescribed k>0 and arbitrary H. Set

    a=1/k,   c=(0,0,H-a/2).

Use (3) with this a and c. The factor exp(ik c_3) ensures the incident field remains exactly exp(ikz), with coefficient one in the original coordinates.

For an explicit smooth cutoff, let eta(t)=0 for t<=0 and eta(t)=exp(-1/t) for t>0. Define

    chi(r)=eta(r-a/8)/[eta(r-a/8)+eta(a/4-r)].

The denominator never vanishes. Then chi=0 for r<=a/8, chi=1 for r>=a/4, and chi is C^infinity, flat at both transition endpoints. Put

    w(x)=chi(|x-c|)s(x) for x!=c, and w=0 near c;
    g=-(Delta+k^2)w.

Because s is smooth on each positive-radius annulus and solves Helmholtz there,

    g(x)=-[chi''(r)+2chi'(r)/r]s(x)-2chi'(r)partial_r s(x).

Thus g is a genuine C_c^infinity complex-valued function, with

    supp g subset {a/8<=|x-c|<=a/4}
           subset {z<=H-a/4}.

It is strictly below H. The function w is globally smooth and outgoing, since w=s outside the small ball. By construction (Delta+k^2)w=-g. Therefore

    w=Phi_k*g.                                               (9)

To justify uniqueness in (9), subtract the right side from w. The difference is an entire outgoing Helmholtz solution, which is zero by the lemma in Section 1. This also proves that the smooth source just defined actually generates the claimed outgoing field, without relying on an approximate equivalent-source fit.

Let

    Gamma={ (x', H-a/2+sqrt(a^2-|x'|^2)) : |x'|<a/2 }.

Every point of Gamma lies on r=a, where chi=1. Section 2 hence gives

    exp(ikz)+Phi_k*g(x)=exp(ikz)+s(x)=0 on Gamma.

This is a nonempty open real-analytic graph. Its minimum-height infimum is

    H+(sqrt(3)/2-1/2)a > H,

and its upward sphere normal has

    nu_z=sqrt(a^2-|x'|^2)/a>sqrt(3)/2.

The graph is a finite cap, not a globally defined graph over all R^2. The complete sphere r=a is also a zero boundary of the total field, but it crosses below H and surrounds the source. It therefore does not refute CLOSED, whose entire zero boundary must lie above H.

All hypotheses of PATCH's negation have now been checked: arbitrary prescribed positive k, exact coefficient-one incident plane, smooth compact source strictly below H, genuine outgoing Sommerfeld field, source-free Helmholtz equation above H, full valid angular spectrum, and an exact analytic zero graph wholly above H.

## 4. Why the source construction does not produce two obstacles

The ball B_a(c) is a physical sound-soft obstacle whose exterior scattered field is s. It is not below the plane H. Replacing its exterior field by the equivalent smooth source g changes the physical model: g supplies forcing, and no Dirichlet zero surface below H has been constructed that could replace it.

For example the obvious smaller ball B_{a/4}(c), which encloses the source and is below H, is not a sound-soft replacement. The degree-zero spherical coefficient of exp(ikz)+s at r=a/4, after removing the nonzero factor exp(ik c_3), is

    j_0(1/4)-j_0(1) h_0(1/4)/h_0(1)
      =4[sin(1/4)-sin(1)exp(-3i/4)].

Its imaginary part is 4 sin(1)sin(3/4)>0. Thus the total trace on that smaller sphere is not identically zero. The source itself is contained in its closed ball, but its induced field fails the required boundary condition. This is the precise missing physical interface: find an admissible obstacle entirely below H for which the same source-generated field is the physical plane-wave total field. No such obstacle is given here.

## 5. Necessary structure for a complete zero boundary above H

Let U=exp(ikz)+Phi_k*g with the source class of Section 1. On every nonempty open subset O of z>H, Re U and Im U are linearly independent over R.

Suppose instead that alpha Re U+beta Im U=0 on O for some real (alpha,beta)!=(0,0). This real linear combination solves Helmholtz and is real analytic throughout the connected half-space z>H. Unique continuation gives zero throughout that half-space. Along the vertical ray x'=0, however, the outgoing bound gives

    alpha cos(kz)+beta sin(kz)+O(1/z)=0, z -> infinity.

A nonzero real sinusoid attains its positive amplitude on an unbounded sequence of positive z, a contradiction. This proof includes the possibilities that Re U or Im U alone vanishes locally. Thus U cannot be a constant complex multiple of a real Helmholtz solution on any open upper subset.

Now let Omega be a connected bounded smooth nonempty domain with closure in z>H, and suppose U=0 on partial Omega. Both Re U and Im U are smooth Dirichlet eigenfunctions with eigenvalue k^2. Neither is zero, and they are independent by the preceding paragraph. Therefore

    dim_R ker(-Delta_Dirichlet,Omega-k^2) >= 2.                (10)

In particular k^2 cannot be a simple Dirichlet eigenvalue, and cannot be the first Dirichlet eigenvalue of a connected domain. For a disconnected domain the same conclusion applies separately to each connected component. A bounded smooth domain whose entire boundary lies strictly above H also has its closure strictly above H, by minimizing the linear height function on its compact closure.

### Whole spherical boundaries above H are impossible

Suppose the entire sphere partial B_R(b) lies above H and U vanishes there. Its closed ball lies above H as well. In the ball, expand the regular analytic Helmholtz solution in spherical harmonics:

    U(x)=sum_{l,m} a_lm j_l(k|x-b|)Y_lm((x-b)/|x-b|).

The boundary condition says a_lm j_l(kR)=0. Only finitely many l can have j_l(kR)=0: the power-series bound used in Section 2 gives

    |j_l(q)/(q^l/(2l+1)!!)-1|
       <=exp(q^2/[2(2l+3)])-1 -> 0, q=kR>0.

Thus U inside the ball is a finite sum of regular spherical waves. That finite sum has an entire Helmholtz continuation E on R^3; regular spherical waves are entire by their solid-harmonic power series. Unique continuation gives U=E throughout z>H. Along a vertical ray to infinity, each fixed-degree regular spherical wave is O(1/z), from the finite sine/cosine formulas for j_l. Hence E=O(1/z), while U=exp(ikz)+O(1/z), a contradiction.

This argument does not assume spherical eigenvalues are simple or that distinct degrees have distinct zeros. Their finite number suffices. It does not generalize automatically to an arbitrary smooth zero domain: its eigenspace need not consist of eigenfunctions with such entire continuation. No proof or counterexample for CLOSED in that unrestricted class is asserted.

## 6. Minimal dependency and status record

* A compact source with positive separation from the plane gives (1), with integrable grazing and exponentially controlled evanescent frequencies. This includes the ordinary physical boundary-source representation.
* Exact finite identities for spherical functions imply the factorial majorant (8), which gives continuation through every positive radius and a valid smooth cutoff construction.
* The cutoff construction (9) and the Rayleigh identity give a precise zero-cap source counterexample.
* Upper-half-space unique continuation and the vertical far-distance asymptotic give the multiplicity obstruction (10), but no general closed-boundary exclusion.
* Source equivalence does not imply sound-soft obstacle equivalence. The original uniqueness/counterexample alternatives remain unresolved.

No numerical experiment, source installation, external model call, native Rethlas verifier, or Lean formalization was used in this helper. The proof packet is frozen for the controller's independent mathematical audit; its existence is not a verifier status.
