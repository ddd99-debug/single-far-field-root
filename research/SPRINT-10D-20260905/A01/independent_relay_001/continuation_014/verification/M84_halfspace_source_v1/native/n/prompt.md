Run_id: 20260909T135609Z_c01d10144372. Statement: # C014 half-space source test: normalized statements

Author-side mathematical result, 2026-09-09. No native verifier or Lean run has been performed in this helper. The controller must independently check the actual proof before assigning a verification status.

Fix any k>0 and H in R. Coordinates are x=(x',z), and the incident field is exactly p(x)=exp(ikz), with coefficient one. Set Phi_k(x)=exp(ik|x|)/(4*pi*|x|), so (Delta+k^2)Phi_k=-delta_0. For a compact distribution g supported strictly below z=H, put v=Phi_k*g and U=p+v in z>=H.

The two proposed exclusions are distinct:

* PATCH: U cannot vanish on a nonempty open real-analytic graph wholly above H.
* CLOSED: U cannot vanish on the entire boundary of a nonempty bounded smooth domain wholly above H.

Results proved in PROOF.md:

1. **PATCH is false, even for g in C_c^infinity, and even for an upward-oriented graph with normal vertical component greater than sqrt(3)/2.** The exact construction uses the outgoing sound-soft sphere series, its continuation to every positive distance from its center, and a smooth radial cutoff that puts the source strictly below H. No numerical matching, changed incidence, incoming scattered component, or infinite-order point distribution is used.
2. For compact distribution sources, the exact upper-half-space scattered angular amplitude A_H is an L^1 function. The representation retains propagating and evanescent frequencies and has at most an integrable inverse-square-root grazing singularity. The trace need not belong to L^2. Nonzero upper fields of this compact-source class cannot have their evanescent spectrum identically zero.
3. **CLOSED remains unresolved in the general smooth-domain class.** Exact necessary conditions: on every open subset above H, Re U and Im U are linearly independent over R. Thus a connected smooth domain with zero total boundary must have k^2 as a Dirichlet eigenvalue of multiplicity at least two. In particular, simple eigenvalues are excluded. A whole spherical zero boundary above H is excluded, including all spherical eigenvalue multiplicities.

The PATCH example is an auxiliary source counterexample, not a pair of physical obstacles. It reproduces one physical ball's exterior scattered field using an active smooth source below H. That ball itself extends above H. No obstacle lying below H has been shown to reproduce the source field under the same plane incidence. The cutoff source does not supply the sound-soft boundary condition for a smaller obstacle. Neither alternative of ORIGINAL_PROBLEM.md is resolved.

Exact counterexample parameters, requiring no normalization of the given k:

    a=1/k, c=(0,0,H-a/2), r=|x-c|, t=(z-c_3)/r;
    b_l=-(2l+1)i^l j_l(1)/h_l^(1)(1);
    s(x)=exp(ik c_3) sum_{l>=0} b_l h_l^(1)(kr) P_l(t), r>0.

Let chi(r) be smooth, zero for r<=a/8 and one for r>=a/4. Define w=chi*s, extended by zero around c, and g=-(Delta+k^2)w. Then g is smooth and supported in a/8<=r<=a/4, hence in z<=H-a/4. Moreover w=Phi_k*g. On

    Gamma={ (x', H-a/2+sqrt(a^2-|x'|^2)) : |x'|<a/2 },

we have U=exp(ikz)+w=0 exactly, z>H, and nu_z>sqrt(3)/2.
. Proof:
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


# Complete accompanying file: SOURCES.md

```text
# Public primary sources actually consulted

Access date: 2026-09-09. The proof uses elementary identities from the NIST Digital Library of Mathematical Functions. The exact entries and their derivation notes were opened and read; search snippets were not substituted for their statements. DLMF reported version 1.2.7, release date 2026-06-15. No claim about priority or novelty of the classical sphere-scattering formula is made.

## Dependencies retained in the proof

1. [DLMF 10.53.1, spherical j_n power series](https://dlmf.nist.gov/10.53.E1). This is the convergent series used to bound j_l(q), and later to show that only finitely many l have j_l(kR)=0 at a fixed positive argument. The section's note derives the series from the ordinary Bessel power series and the spherical definitions. No large-order uniformity premise is needed.
2. [DLMF 10.49.1, finite coefficients](https://dlmf.nist.gov/10.49.E1) and [10.49.6, exact outgoing finite expansion](https://dlmf.nist.gov/10.49.E6). These are the inputs to the explicit upper bound on h_l and the uniform outgoing estimate. The section explains exactness by termination of the half-integer Hankel expansion.
3. [DLMF 10.49.17, positive coefficients](https://dlmf.nist.gov/10.49.E17) and [10.49.18, sum of squares](https://dlmf.nist.gov/10.49.E18). For real positive argument this finite identity gives an all-l lower bound for |h_l| from its final term. The accompanying note identifies its derivation from the ordinary Bessel modulus expansion and spherical definitions. This replaces the initially considered large-order asymptotic lower bound.
4. [DLMF 10.60.7, Rayleigh plane-wave expansion](https://dlmf.nist.gov/10.60.E7). This supplies the exact boundary cancellation on the sphere. We retain the exp(ik c_3) translation factor, so the global incident coefficient stays one.
5. [DLMF 10.49.2, finite trigonometric formula for j_n](https://dlmf.nist.gov/10.49.E2). This gives O(1/r) for each fixed regular spherical wave in the whole-sphere obstruction. Equivalent fixed-order asymptotics appear in [DLMF 10.52.3](https://dlmf.nist.gov/10.52.E3).

## Consulted but not required by the final argument

* [DLMF 10.19.1-2](https://dlmf.nist.gov/10.19): large-order Bessel/Hankel forms, with fixed nonzero argument. These were read during the first convergence approach, then replaced by exact finite inequalities in the proof.
* [DLMF 10.47](https://dlmf.nist.gov/10.47): definitions of spherical functions in terms of half-integer Bessel functions.
* [DLMF 10.50.1](https://dlmf.nist.gov/10.50.E1): Wronskian identity proving that j_l and y_l do not share real positive zeros. The final positive-modulus bound already proves the needed nonvanishing.

## Standard PDE facts explicitly instantiated

The packet states and instantiates: uniqueness of an entire outgoing Helmholtz solution, analytic unique continuation for constant-coefficient Helmholtz on a connected open set, interior elliptic regularity/derivative estimates, the exterior Green representation for smooth sound-soft scattering, and spherical harmonic expansion of a solution regular at the center of a ball. These are standard theorem dependencies, not claimed new theorems. Short proofs or the decisive argument are provided where needed in PROOF.md. The angular spectrum formula is derived directly by Fourier transform and limiting absorption, including source-distribution bounds and grazing control; no unexamined angular-spectrum theorem is invoked.

## Retrieval provenance limits

The helper read only ORIGINAL_PROBLEM.md, INITIAL_RESEARCH_STATE.md, the local RH skill, and the public entries above, besides its own fresh files. It did not retrieve prior route evaluations or another lane's outputs. A controller message later noted that the multiplicity obstruction had already appeared in earlier A work; this packet presents it only as a freshly derived boundary comparison, with no novelty claim. No native verifier output or Lean certificate exists for this helper execution.

```


# Complete accompanying file: RESEARCH_NOTES.md

```text
# Bounded attack record and first unresolved implication

This is a fresh supporting test, not a replacement of the original fixed-incidence obstacle task.

## Mechanisms considered

1. Finite compact sources, beginning with a monopole: exact modulus and phase equations constrain the zero set too strongly to form a sheet. This is useful as a control but says nothing decisive about infinite multipole content generated by a smooth compact source.
2. Continuation of an exact separated scattering solution: the sound-soft sphere's outgoing series has sufficient factorial decay to continue to every positive radius. Smooth cutoff then retracts the source while leaving the exterior field exact. This mechanism was selected and completed.
3. A full zero domain above the source plane: an internal Dirichlet eigenspace would have to carry two independent real components whose complex combination continues to a plane-plus-outgoing field. The multiplicity obstruction is exact, but does not settle the general domain. For a ball all internal modes are entire and give a contradiction. No general eigenfunction-continuation theorem is assumed.

## Exact monopole control

Let v(x)=A exp(ik r)/r, r=|x-c|, c_3<H and A in C. If A=0, U has no zeros. If A!=0, U=exp(ikz)+v=0 implies

    r=|A|,
    k(z-r)=arg(-A)+2*pi*n, n in Z.

Conversely these two equations give a zero. Thus the zero set is a finite union of intersections of the sphere r=|A| with horizontal planes: circles, isolated points, or empty sets. There are only finitely many relevant n because z lies in [c_3-|A|,c_3+|A|]. A single monopole does not yield an open two-dimensional zero graph. The completed smooth-source construction demonstrates that extrapolating this control to all compact sources would be false.

## Explicitly rejected shortcuts

* A sum of two upward plane waves can vanish on a plane, but its additional plane wave is not a compact-source outgoing scattered field.
* Approximation of a desired wall by Runge sources does not preserve an exact complex zero sheet; no such approximation is offered as a counterexample.
* The convergent sphere continuation near its center is not automatically a finite-order distribution supported at that point. Smooth cutoff avoids this issue entirely.
* The zero sphere surrounding the cutoff source is not a whole zero boundary lying above H. Only its top cap lies above H.
* A global graph over all R^2 is impossible for a different elementary reason: every zero of a plane-plus-outgoing compact-source field lies in a bounded ball, since the scattered field is O(1/|x|). The cap is a bounded open graph.
* The cutoff source does not imply that the small enclosing ball is sound soft. The exact nonzero degree-zero trace coefficient is given in PROOF.md.

## First unresolved implications

For the auxiliary CLOSED question, the first missing step is to prove or refute:

    A complex Dirichlet eigenfunction on a bounded smooth domain above H,
    with at least two independent real components, can be the restriction
    of exp(ikz)+Phi_k*g for a source g compactly supported below H.

The completed source cap does not settle this implication. The simple-eigenvalue and whole-ball cases are excluded, but adding those assumptions does not answer the unrestricted question.

For the original physical question, the source-to-obstacle bridge is missing:

    Does the constructed outgoing field arise as the sound-soft scattered
    field of an admissible obstacle wholly below H under exactly exp(ikz)?

No such obstacle is constructed. A positive answer would itself require a new exact zero boundary and physical admissibility checks. Arbitrary forcing g is not an obstacle boundary density merely because it is compactly supported. There is no claim of two equal-data obstacles.

## Scope of the completed negative result

The invalid broad implication is:

    compact generator below H + plane incidence + outgoing radiation
      => no analytic zero graph above H.

It remains invalid even after requiring the generator to be C_c^infinity and the graph normal to have a strictly positive, uniformly bounded-away-from-zero vertical component. A theorem using the position of the actual sound-soft obstacle might still hold; that premise is stronger than the position of an arbitrary equivalent compact generator.

```


# Fresh complete verification boundary

Independently verify every mathematical assertion in the complete statement and all six proof sections. This is a fresh context with no prior PASS as a premise. Audit the exact normalization for every prescribed k>0 and coefficient-one exp(ikz); the finite positive Hankel modulus identity and all-degree convergence on every positive annulus; the uniform radiation estimate for the infinite series and translation of the center; the flat smooth cutoff, compact-source sign and exact convolution identity; exact cancellation on the graph and its height/normal bounds. Check the tangential Fourier formula for arbitrary complex compact finite-order distributions with strictly separated height, including limiting absorption, grazing domination, all derivatives, evanescent frequencies, and the distinction between the scattered L1 amplitude and the incident delta. Check the physical surface-source sign and regularity with disconnected obstacle allowed. Check the non-L2 trace example, necessity of nonzero evanescent amplitude for nonzero upper fields, independence of real and imaginary components and the finite-spherical-eigenmode exclusion without multiplicity restrictions. Check the explicit nonzero smaller-sphere l=0 coefficient. Review the complete notes and source list for hidden scope changes. PATCH is disproved only for auxiliary compact sources; CLOSED for general smooth domains and the original unrestricted physical two-obstacle problem remain unresolved. A correct verdict must not certify either original alternative. The multiplicity obstruction is an already known necessary comparison, not a novelty claim. If a supplied standard PDE dependency is not sufficient for the exact hypotheses, identify that gap; do not silently repair or substitute a restricted theorem.


Use AGENTS.md to verify the above proof for the statement.