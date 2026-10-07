Run_id: 20260909T102555Z_4b1d77a9e8a6. Statement: # Strict-hemisphere entire waves: exact one-way bounds and the remaining curved-trace question

Status: independent analytic candidate, 2026-09-09. No fresh native verification has been requested by this subagent. This packet establishes method boundaries and a precise remaining implication; it does not settle strict-hemisphere bounded nodal domains or the original fixed-plane physical scattering problem.

## Common setting

Let k>0, let g be a complex distribution of arbitrary finite order on S², and set
\[
 W_g(x)=g_\omega(e^{ikx\cdot\omega}).
\]
Assume supp(g) is contained in {ω·v≥a>0}, where v is any fixed real vector. The zero distribution is trivial and is set aside when normalizing. For g≠0 necessarily v≠0 and a≤|v|. Put e=v/|v| and a₀=a/|v|∈(0,1], and rotate e to e₃. All directional statements below use this explicitly normalized direction.

The word “boundary” means the entire boundary of a nonempty bounded smooth open set, unless a local patch is explicitly specified. No general Dirichlet simplicity assumption is made.

## T1. Exact one-way representation and flat uniqueness

There is a compactly supported distribution h on the transverse frequency disk with
\[
 K=\operatorname{supp}h\subset\{|\xi|\le k\sqrt{1-a_0^2}\},\quad
 p(\xi)=\sqrt{k^2-|\xi|^2},\qquad
 W_g(y,z)=h(e^{i(y\cdot\xi+zp(\xi))}).
\]
Consequently ∂zW_g=i p(D_y)W_g on this fixed compact-frequency space.

If W_g vanishes on any nonempty relatively open patch of a plane whose unit normal n satisfies inf_supp(g) ω·n>0, then g=0. This includes every plane z=b·y+c with
\[
 |b|<a_0/\sqrt{1-a_0^2}
\]
when a₀<1, and every finite b when a₀=1. It also excludes a zero graph z=f(y) whose deviation from a qualifying tangent plane is flat to infinite order at one point. It does not exclude a general curved graph merely because its tangent plane qualifies.

## T2. An exact inclined-plane countertest, with its slope restriction

The nonzero two-atom wave
\[
 W(x,y,z)=e^{ik(3x+4z)/5}-e^{ikz}
\]
has support in ω₃≥4/5 and vanishes exactly on a union of planes, including z=3x. It has a regular zero at the origin, with ∂zW(0)=−ik/5.

The plane z=3x does not satisfy the positive-normal condition: the two normal frequency components have opposite signs. Its slope 3 is outside the sufficient small-slope range |b|<4/3. This example refutes unrestricted local graph uniqueness inferred solely from the one-way equation. It refutes neither a proposed small-slope positive-normal graph assertion nor a horizontal-tangent version. This field cannot vanish on the entire boundary of any nonempty bounded open set.

## T3. Exact matching of every finite jet, and its cost

Fix 0<a₀<1 and any nonempty relatively open C⊂{ω₃>a₀}. Let R=π/k, x₀=(0,0,R), and
\[
 J(x)=\frac{\sin(k|x|)}{k|x|},
\]
with its entire continuation at the origin. For every integer N≥1 there is a nonzero finite atomic complex measure μ_N supported in C such that
\[
 \partial^\alpha W_{\mu_N}(x_0)=\partial^\alpha J(x_0)
 \quad (|\alpha|\le N).
\]
At most binom(N+3,3) atoms are needed. Thus all finite jets of a real regular spherical zero wall, including its horizontal tangent and curvature, can be matched by genuine global strict-cap Helmholtz waves. These are exact finite jets, not an actual zero graph. None of these waves vanishes on the whole original sphere |x|=R.

Any finite complex measure μ supported in {ω₃≥a₀} and matching these jets through N≥9 obeys
\[
 \|\mu\|_{\mathrm{TV}}\ge
 \frac{[2/(1-a_0)]^N}{4(N+1)}.
\]
More generally, no sequence of such jet interpolants can have simultaneously a fixed finite distributional order and a uniform bound in its global C^m dual norm. The proof gives an exponential lower bound for every fixed order m and every fixed support buffer 0<ε<a₀.

These cost estimates concern approximation to this particular radial wave. They are not a no-go theorem for a different unknown complete zero wall.

## T4. A complete smooth zero wall would supply a positive-normal analytic graph

If a nonzero W_g with strict-cap support vanished on the entire smooth boundary of a nonempty bounded open set, then some boundary point q would admit coordinates with z along its outward normal such that:

1. every supported frequency has ω·e_z≥a₀/2>0;
2. ∂zW_g(q)≠0;
3. the boundary is locally a real analytic graph z=f(y), with f(0)=0 and ∇f(0)=0;
4. locally in complex variables, W_g=A(y,z)(z−F(y)), where A is nonvanishing holomorphic and F is holomorphic and real on real y. W_g and W_g#(x)=overline{W_g(overline x)} share this local factor.

No extension of this factor to a global entire factor of controlled exponential type or controlled Fourier support is proved.

## Exact remaining implication

For compact K in {|ξ|<k}, p=√(k²−|ξ|²), and a real analytic graph f with f(0)=0 and ∇f(0)=0, consider
\[
 T_fh(y)=h_\xi(e^{i[y\cdot\xi+f(y)p(\xi)]}).
\]
Does T_fh=0 near 0 imply h=0 for every finite-order distribution supported in K?

This local injectivity statement is sufficient, by T4, to rule out the hypothesized bounded zero wall. This packet proves it for f=0 and the qualifying affine planes in T1. It neither proves nor disproves it for a general curved critical graph. The exact infinitely many moment constraints and the invalid flattening shortcut are given in PROOF.md.

The old scalar imaginary-translation obstruction remains a failed intermediate argument at precisely its recorded scope. The present packet does not turn a local Cauchy solution, a finite jet, a nonzero-boundary example, a finite scan, or a high-frequency heuristic into a complete bounded-boundary result.
. Proof:
# Complete proof and exact limits

This is a new independent derivation for STATEMENT.md. The previously captured author packets set the question and rule out several shortcuts; none of their unverified conclusions is used as a premise of T1–T4. Standard foundational inputs are Fourier injectivity for compactly supported distributions, the identity theorem for real/complex analytic functions, the holomorphic implicit function theorem, Green's formula, and interior analytic regularity for the constant-coefficient elliptic Helmholtz operator. Their uses are identified below. No claim of formalization or fresh native verification is made.

## 1. Normalization, entireness, and frequency coordinates

For any complex distribution g on the compact real analytic manifold S², its order is finite. Differentiating the plane-wave kernel in x and in any fixed finite number of angular coordinates shows that
\[
 W_g(x)=g(e^{ikx\cdot\omega})
\]
extends holomorphically to x∈C³. For example on a compact complex set the angular derivatives through the order of g are bounded uniformly, so the exponential series and its derivatives converge in the required test-function topology. Since |ω|=1,
\[
 (\Delta+k^2)W_g=0.
\]
The map g↦W_g is injective: regard g as a compactly supported distribution on R³ carried by the embedded unit sphere and scale its support by k; its Fourier transform is W_g, up to the immaterial choice of transform sign. Fourier injectivity then applies. The embedding is injective because every smooth test function on S² has a smooth extension to a neighborhood in R³.

If g≠0 and supp(g)⊂{ω·v≥a>0}, then v≠0 and a≤|v|. Set e=v/|v|, a₀=a/|v| and rotate coordinates so e=e₃. This replaces the support condition by ω₃≥a₀. It does not assume the original vector v was unit, and does not change k.

The map
\[
 \omega\longmapsto \xi=k(\omega_1,\omega_2)
\]
is a smooth diffeomorphism from the open upper hemisphere to the disk {|ξ|<k}, with inverse
\[
 \xi\longmapsto k^{-1}(\xi_1,\xi_2,p(\xi)),
 \qquad p(\xi)=\sqrt{k^2-|\xi|^2}.
\]
The compact support of g stays a positive distance from the equator. Push g forward by this diffeomorphism, using a smooth cutoff equal to one on a neighborhood of its support to define test functions away from the chart. This gives a compactly supported distribution h in the disk and loses no information. In particular,
\[
 \operatorname{supp}h\subset
 \{|\xi|\le k\sqrt{1-a_0^2}\},\qquad
 W_g(y,z)=h(e^{i(y\cdot\xi+zp(\xi))}).
 \tag{1}
\]
The definition of a pushforward already includes the distributional change of variables; no pointwise density or unrecorded Jacobian is assumed.

Choose any smooth extension of p from a neighborhood of this compact support to all transverse frequencies. The transverse Fourier transform of W_g(·,z), with conventions chosen to represent the kernel by e^{iy·ξ}, is the distribution e^{izp}h. Thus
\[
 \partial_z W_g=i\,p(D_y)W_g.
 \tag{2}
\]
Only the values of the extension near the support matter. Equation (2) is exact for every finite distributional order. It is an evolution equation with a nonlocal transverse operator on this fixed frequency space, not an ordinary local first-order PDE in all variables.

## 2. Proof of T1: the plane and infinitely flat graph cases

Suppose W_g vanishes on a nonempty relatively open part of z=c. The function y↦W_g(y,c) is entire in y∈C², by (1). Its restriction to R² is real analytic. Vanishing on an open real set therefore gives W_g(y,c)=0 for all real y. Fourier injectivity in R² gives
\[
 e^{icp}h=0.
\]
Multiplication by the smooth nonvanishing function e^{icp} is invertible on compactly supported distributions. Hence h=0 and g=0.

The same proof works after any real rotation and translation for a plane with unit normal n satisfying
\[
 \inf_{\omega\in\operatorname{supp}g}\omega\cdot n>0,
\]
because the sphere projects diffeomorphically to the transverse disk in that normal direction near the supported cap.

For the plane z=b·y+c, choose n=(-b,1)/√(1+|b|²). If ω₃≥a₀, then |ω_perp|≤√(1−a₀²), so
\[
 \omega\cdot n
 \ge \frac{a_0-|b|\sqrt{1-a_0^2}}{\sqrt{1+|b|^2}}.
 \tag{3}
\]
The displayed small-slope condition makes this strictly positive. If a₀=1, every supported point is e₃ and its component along this n is positive for each finite b. Distributions supported at that point may have derivatives; the chart argument still covers them.

For the infinite-flatness assertion rotate a qualifying tangent plane to z=0 and translate the point to the origin. Suppose f is C∞, f(0)=0, all derivatives of f at 0 vanish, and W_g(y,f(y))=0 near 0. By the repeated chain rule, the Taylor jet of this composition at 0 equals the Taylor jet of y↦W_g(y,0): every additional term contains a derivative of f. Hence all derivatives of W_g(y,0) at 0 vanish. Its analyticity makes it zero on an open plane patch, and the plane argument applies.

For a general curved graph, second and higher derivatives of f enter this chain rule. Their vanishing is essential to the last argument, and is not a consequence of a horizontal tangent.

## 3. Proof of T2: an actual global wave with a slanted zero plane

Let
\[
 \omega^{(1)}=(3/5,0,4/5),\qquad
 \omega^{(2)}=(0,0,1),\qquad
 g=\delta_{\omega^{(1)}}-\delta_{\omega^{(2)}}.
\]
Both directions have unit length and have third component at least 4/5. The resulting entire wave is
\[
 W=e^{ik(3x+4z)/5}-e^{ikz}
   =e^{ikz}\left(e^{ik(3x-z)/5}-1\right).
 \tag{4}
\]
Therefore its real zero set is exactly
\[
 3x-z=10\pi n/k,\qquad n\in\mathbb Z.
 \tag{5}
\]
This includes z=3x and proves the asserted exact trace, not merely a finite-order contact. At the origin,
\[
 \partial_zW=ik(4/5)-ik=-ik/5\ne0.
\]

For the plane z=3x, a unit normal is n=(-3,0,1)/√10. Its inner products with the two directions are respectively −1/√10 and 1/√10. Thus both signs occur in the normal frequency, despite strict positivity along the original z direction. In the transverse representation (1), the first atom has ξ=(3k/5,0), p=4k/5 and the second has ξ=0, p=k. On z=3x both induced x frequencies equal 3k. This is the exact cancellation lost when the projection along the tilted normal ceases to be injective. The full-cap bound (3) at a₀=4/5 is |b|<4/3, whereas this example has |b|=3. It cannot refute that bound or a graph with horizontal tangent and positive normal frequencies.

Finally W is independent of y. If it vanished on the whole boundary of a nonempty bounded open Ω, fix any interior point (x,y,z). The connected interval containing y in the intersection of the line {(x,t,z):t∈R} with Ω has finite endpoints, and these endpoints belong to ∂Ω. Since W is constant on that line, W(x,y,z)=0. This holds at every point of Ω. Analytic unique continuation then makes W identically zero, contrary to (4). Thus the exact zero planes do not bound a nonempty bounded nodal domain for this wave.

## 4. Proof of T3: exact finite-jet interpolation from any open cap

Write σ for normalized surface area measure on S². Rotational invariance and an elementary integral give
\[
 \int_{S^2} e^{ikx\cdot\omega}\,d\sigma(\omega)
 =\frac12\int_{-1}^{1}e^{ik|x|s}\,ds
 =\frac{\sin(k|x|)}{k|x|}=J(x)
 \tag{6}
\]
for real x, with continuity at x=0. The power series of sin r/r in r² shows that the right side is entire in x∈C³. Thus (6) also determines its entire extension.

Fix N≥1 and let V_N be the finite-dimensional complex vector space with one coordinate for each multi-index α in three variables with |α|≤N. Its dimension is binom(N+3,3). For ω∈S² let
\[
 j_N(\omega)=\left((ik\omega)^\alpha
                e^{ikx_0\cdot\omega}\right)_{|\alpha|\le N}
 \in V_N.
\]
Let L be any complex linear functional on V_N which annihilates j_N(ω) for every ω∈C. There is a polynomial P of degree at most N such that
\[
 L(j_N(\omega))=e^{ikx_0\cdot\omega}P(\omega).
\]
The exponential never vanishes. Thus P vanishes on the nonempty relatively open set C of the connected real analytic sphere. Real analytic continuation on S² gives P=0 on all of S². Applying L to the jet of (6) therefore gives
\[
 L\left((\partial^\alpha J(x_0))_{|\alpha|\le N}\right)
 =\int_{S^2}L(j_N(\omega))\,d\sigma(\omega)=0.
\]
Finite-dimensional linear algebra now implies that this target jet lies in the span of {j_N(ω):ω∈C}: otherwise a linear functional separating it from that span would contradict the preceding conclusion. Choose a finite basis from this set of columns. Expressing the target in that basis gives coefficients c_j and points ω_j∈C, with at most dim V_N points, for which
\[
 \mu_N=\sum_j c_j\delta_{\omega_j}
\]
has all the required derivatives exactly. No limiting approximation, numerical matrix inversion, or density estimate is used here.

For R=π/k and x₀=(0,0,R), J(x₀)=0, while
\[
 \partial_zJ(x_0)=-k/\pi\ne0.
 \tag{7}
\]
Thus μ_N and W_{μ_N} are nonzero when N≥1. Near x₀, using the translated coordinate z=x₃−R, the sphere is the real analytic graph
\[
 z=f_*(y)=\sqrt{R^2-|y|^2}-R,\qquad
 f_*(0)=0,\quad \nabla f_*(0)=0,\quad
 D^2f_*(0)=-I/R.
 \tag{8}
\]
The chain rule shows that the trace y↦W_{μ_N}(y,R+f_*(y)) has all derivatives of order at most N equal to those of the identically zero trace of J. This is a statement about an arbitrary finite jet only. It says nothing about the remaining infinitely many trace derivatives for that same μ_N. In particular neither real-valuedness of a local implicit graph nor a complete zero wall follows.

There is a useful stronger distinction for this fixed sphere: no nonzero strict-cap wave can have its whole boundary trace zero on |x|=R. Here is a direct proof of the required simplicity, without imposing simplicity in the general question. Set w=J. Then w>0 in B_R, w=0 on ∂B_R, and its normal derivative there is the nonzero constant −k/π. If u is any smooth Helmholtz solution with zero trace on that sphere, v=u/w is smooth up to the boundary. Indeed a smooth function vanishing on a smooth boundary is locally the signed normal coordinate times a smooth function, and w has a nonzero coefficient in this division. Direct differentiation gives
\[
 \operatorname{div}(w^2\nabla v)=w\Delta u-u\Delta w=0.
\]
Multiply by \bar v and integrate over B_R. The boundary term is zero since w=0 and v,∇v are bounded up to the boundary. Taking the real part yields
\[
 \int_{B_R}w^2|\nabla v|^2=0.
\]
The ball is connected and w>0 there, so v is constant and u=cJ. If u=W_g is entire, analytic continuation gives W_g=cJ globally. By Fourier injectivity and (6), g=cσ. Strict-cap support then forces c=0. The interpolants above are nonzero by (7), so none vanishes on the entire original sphere. This argument concerns only that first radial ball eigenfunction; it is not a simplicity assertion for arbitrary domains or eigenvalues.

## 5. Proof of the quantitative finite-jet cost

Let μ be a finite complex measure supported in s=ω₃≥a₀ and matching the jets at x₀=(0,0,π/k) through order N. Matching just the z derivatives of orders 0 through N gives
\[
 \int_{S^2} e^{i\pi s}s^j\,d\mu
 =\frac12\int_{-1}^{1}e^{i\pi s}s^j\,ds,
 \qquad 0\le j\le N.
 \tag{9}
\]
The factors (ik)^j are nonzero and have been cancelled. Apply (9) to the degree-N polynomial
\[
 p_N(s)=((1-s)/2)^N.
\]
The required target moment is
\[
 I_N=\frac12\int_{-1}^{1}e^{i\pi s}p_N(s)\,ds
     =-\int_0^1 e^{-2\pi i u}u^N\,du,
 \tag{10}
\]
where s=1−2u. On 5/6≤u≤1, cos(2πu)≥1/2. On 0≤u≤5/6, −cos(2πu)≤1. Hence
\[
 \Re I_N
 \le\frac{-1/2+(3/2)(5/6)^{N+1}}{N+1}.
\]
For N≥9, (5/6)^{N+1}≤(5/6)^{10}<1/6. The last strict inequality is the exact integer comparison
\[
 6\cdot5^{10}=58{,}593{,}750<60{,}466{,}176=6^{10}.
\]
Consequently
\[
 |I_N|\ge\frac1{4(N+1)}.
 \tag{11}
\]
On the cap, |e^{iπs}|=1 and |p_N(s)|≤q^N with q=(1−a₀)/2. Applying (9) and the definition of total variation,
\[
 \frac1{4(N+1)}
 \le|I_N|
 =\left|\int e^{i\pi s}p_N(s)\,d\mu\right|
 \le q^N\|\mu\|_{\rm TV}.
\]
This is the claimed bound.

For completeness, fix a nonnegative integer m, a buffer 0<ε<a₀, and a fixed conventional global C^m norm on S². Put
\[
 q_\varepsilon=(1-a_0+\varepsilon)/2\in(0,1).
\]
Choose a fixed smooth cutoff χ which equals one on a neighborhood of {s≥a₀} and is supported in {s>a₀−ε}. Such a cutoff exists because the two thresholds are separated. For every N≥max(m,1), the product rule and the ordinary derivatives of p_N imply
\[
 \|\chi e^{i\pi s}p_N(s)\|_{C^m(S^2)}
 \le C_{m,\varepsilon}\,N^m
          q_\varepsilon^{N-m}.
 \tag{12}
\]
To see the exponential factor explicitly, a derivative of order j≤m of p_N is a constant of magnitude at most N^j2^{-j} times ((1-s)/2)^{N-j}. On the support of any derivative of χ, and wherever χ is nonzero, (1-s)/2≤q_ε. Derivatives of s on the compact sphere, of e^{iπs}, and of χ have fixed bounds. Since q_ε<1 and j≤m, q_ε^{N-j}≤q_ε^{N-m}. Summing the finitely many product-rule terms proves (12).

Let g_N be any order-at-most-m distribution supported in the cap and matching these jets through N. Define its C^m dual norm by
\[
 B_N=\sup_{\|\phi\|_{C^m}\le1}|g_N(\phi)|.
\]
This is finite for such a distribution. The cutoff equals one near the support, so the moment identity and (11) give
\[
 \frac1{4(N+1)}
 \le |g_N(\chi e^{i\pi s}p_N)|
 \le B_N C_{m,\varepsilon}N^m q_\varepsilon^{N-m}.
\]
Thus, for N≥max(m,9),
\[
 B_N\ge
 \frac{q_\varepsilon^m}{4C_{m,\varepsilon}}\,
 \frac{q_\varepsilon^{-N}}{(N+1)N^m}.
 \tag{13}
\]
A fixed finite order and a uniform bound cannot hold along these interpolants as N→∞. This is an actual asymptotic estimate, not a finite scan. It rules out only a casual compactness passage from these specific jets to J. A different nodal domain, a different target germ, or a sequence without these bounds is not addressed.

## 6. Proof of T4: finding a regular positive-normal analytic wall patch

Assume W=W_g is nonzero and W=0 on the whole C∞ boundary of a nonempty bounded open set Ω. The height x·e attains its maximum on the compact closure of Ω at a boundary point p₀. At that point the outward unit normal is e: the smooth boundary is tangent to the supporting height plane and Ω lies on its lower side locally.

We first show that points with ∂νW≠0 are dense in the boundary. If ∂νW vanished on a nonempty relatively open boundary patch, both the Dirichlet and normal traces would vanish there. In a small ball meeting just that patch, define a function equal to W on the Ω side and zero on the other side. Green's formula, with both traces zero, shows that this piecewise function solves (Δ+k²)u=0 distributionally in that ball: there is no surface delta term or derivative of one. Constant-coefficient elliptic regularity makes u real analytic in the ball. It is zero on its open exterior side, so analytic continuation makes it identically zero. W would then vanish on an open subset of Ω and, being entire, everywhere. This contradicts the assumption. Therefore the closed set {∂νW=0} has empty relative interior, as asserted. This argument does not assume an analytic boundary or a simple Dirichlet eigenvalue.

By continuity of the boundary normal, near p₀ we have |ν−e|<a₀/2. Choose a regular point q in that neighborhood. Then every supported frequency satisfies
\[
 \omega\cdot\nu(q)
 =\omega\cdot e+\omega\cdot(\nu(q)-e)
 \ge a_0-|\nu(q)-e|>a_0/2.
 \tag{14}
\]
Rotate and translate coordinates so q=0 and ν(q)=e_z. The smooth boundary is locally a graph z=f(y), with f(0)=0 and ∇f(0)=0, and
\[
 W(y,f(y))=0,\qquad \partial_zW(0)\ne0.
\]
The holomorphic implicit function theorem applied to the entire function W gives a unique holomorphic graph z=F(y) for its zero set near 0 in C³. For real y the already existing smooth real graph lies in this zero set and is sufficiently close to 0; uniqueness implies F(y)=f(y). Hence f is real analytic, and F is real-valued for real y.

After shrinking the neighborhood, the identity
\[
 W(y,z)=(z-F(y))
       \int_0^1 \partial_zW(y,F(y)+t(z-F(y)))\,dt
       =A(y,z)(z-F(y))
 \tag{15}
\]
defines a holomorphic nonvanishing A. The reality of F on a real open set implies F#=F, where # denotes coefficientwise conjugation, or equivalently F#(y)=overline{F(overline y)}. Conjugating (15) therefore gives
\[
 W^\#(y,z)=A^\#(y,z)(z-F(y)).
\]
This proves the stated common local factor. The integral formula defines it only in a local coordinate neighborhood. Nothing here proves continuation of F or A to an entire factorization, growth control of such a factor, or a Fourier support convolution identity for it.

The point q need not itself be a global height maximum. Its normal is sufficiently close to the maximizing normal to retain the strict support margin (14), which is exactly what is required for the local reduction.

## 7. The exact graph trace and the failure of naive flattening

In the normal coordinates of a regular point, use (1) and define
\[
 T_fh(y)=h_\xi\left(e^{i[y\cdot\xi+f(y)p(\xi)]}\right).
 \tag{16}
\]
If f is real analytic near 0, it has a holomorphic extension to a small complex neighborhood. Compactness of K and finite order of h then show that T_fh is holomorphic there. Therefore its vanishing is equivalent to the complete infinite set of conditions
\[
 h(q_\alpha)=0\quad\hbox{for every multi-index }\alpha\in\mathbb N^2,
 \qquad
 q_\alpha(\xi)=
 \left.\partial_y^\alpha
 e^{i[y\cdot\xi+f(y)p(\xi)]}\right|_{y=0}.
 \tag{17}
\]
Here f(0)=0 and ∇f(0)=0. In index notation the first terms are
\[
 \begin{aligned}
 q_0&=1,\\
 q_i&=i\xi_i,\\
 q_{ij}&=-\xi_i\xi_j+i p f_{ij}(0),\\
 q_{ijk}
 &=-i\xi_i\xi_j\xi_k
   -p\{f_{ij}(0)\xi_k+f_{ik}(0)\xi_j+f_{jk}(0)\xi_i\}
   +i p f_{ijk}(0).
 \end{aligned}
 \tag{18}
\]
These follow by applying the product rule to e^{iA}, with A_i(0)=ξ_i, A_ij(0)=p f_ij(0), and A_ijk(0)=p f_ijk(0). They include repeated indices with the displayed multiplicities.

For f=0, (17) consists of all polynomial moments of h. Equivalently its entire Fourier transform has zero Taylor series, and Fourier injectivity gives h=0. For a curved f the lower transverse-degree terms contain p(ξ) and derivatives of f at every order; the flat polynomial argument does not remove them. T3 shows that for the spherical f_* every finite prefix in (17) has a nonzero strict-cap finite-measure annihilator, even while the matching normal derivative is nonzero. This does not say that the full infinite system has an annihilator.

To check the flattening issue directly, set
\[
 U(y,s)=W(y,s+f(y)).
\]
The physical derivatives are ∂_{x_i}=∂_{y_i}−f_i∂_s for i=1,2 and ∂_z=∂_s. Applying them twice gives the exact equation
\[
 (1+|\nabla f|^2)U_{ss}
 -2\nabla f\cdot\nabla_y U_s
 -(\Delta_y f)U_s+\Delta_y U+k^2U=0.
 \tag{19}
\]
If U(y,0)=0, its tangential derivatives there vanish. At a critical point of f equation (19) only gives
\[
 U_{ss}(0,0)=(\Delta_y f)(0)\,U_s(0,0).
 \tag{20}
\]
It does not force U_s(0,0)=0.

Equation (2) does not turn into ∂_sU=i p(D_y)U with the same translation-invariant multiplier. Indeed the graph restriction of even one plane wave is
\[
 e^{i[y\cdot\xi_0+f(y)p(\xi_0)]}.
\]
For nonconstant curvature this is generally not supported in the original transverse frequency disk. For the explicit quadratic f(y)=c y_1² with c≠0 and ξ₀=0, this restriction is the chirp e^{ikc y_1²}. Its entire continuation grows like exp(2|kc|t²) on a suitable complex line y₁=t±it, whereas a compactly supported transverse distribution has an entire Fourier transform bounded by a polynomial times exp(C|Im y|). Thus the chirp is not in any compact transverse-frequency space. One may still formulate a transformed nonlocal operator by appropriately accounting for the trace map, but simply applying the old p(D_y) is invalid. Defining that operator by an inverse of T_f presupposes the very injectivity at issue.

Local mixed-phase nondegeneracy or ellipticity of a high-frequency Fourier integral model does not by itself prove zero kernel at this fixed k on compactly supported finite-order distributions. No such inference is made here.

## 8. What remains, and what the local factor does not provide

The unresolved sufficient condition is:

(LG) For every compact K⊂{|ξ|<k} and every real analytic f with f(0)=0, ∇f(0)=0, the only finite-order distribution h supported in K satisfying (17) for all α is h=0.

If (LG) is true, T4 and (16) give a contradiction to a nonzero strict-cap wave with a complete bounded smooth zero wall. This implication uses no Dirichlet multiplicity restriction. This packet proves only the flat/qualifying-affine instances and the infinite-flatness variant. It supplies no counterexample to (LG). The exact slanted example violates the positive-normal geometry after flattening into its own tangent coordinates; the finite-jet interpolants satisfy only finitely many equations.

A counterexample to (LG) would still only produce a local analytic zero graph. Extending it to a complete bounded wall would be an additional requirement. Conversely, an argument specific to global bounded geometry could settle the complete-wall problem without proving (LG) for every local graph.

The common factor (15) is a rigorously established local interface. To use Fourier support geometry one would need an additional global factorization and growth theorem, plus valid support control for the factors and their products. Local divisibility alone supplies none of these. Finite exponential sums may make a separate algebraic specialization testable, but passing from that specialization to arbitrary finite-order angular distributions would require another proof.

Finally, the physical total field for coefficient-one single-plane scattering is an exterior field. Identifying its possible difference-region eigenfunction with an entire strict-cap wave remains a separate bridge requirement. No result of this packet supplies it or completes the original physical inverse-scattering goal.



# Complete accompanying file: SOURCES_AND_PROVENANCE.md

```text
# Source, reading, and provenance record

## Authorship, authorization, and snapshot boundary

This independent subagent wrote STATEMENT.md and PROOF.md in the private c013_oneway_nodal_attack directory. The parent proposed testing one-way propagation near a height extremum and subsequently suggested the local/common-factor and Heisenberg-uniqueness-pair interfaces. Those suggestions were hypotheses to test, not accepted premises. The explicit rational countertest, finite-jet interpolation, quantitative norm estimate, complete-wall local reduction, and exact remaining moment system are the calculations actually completed here.

Only this private directory was written for this task. No author source file, prior independent frozen packet, control file, or public material was edited. No extra agent, B lane, Goal/Git operation, native verifier, fresh research CLI, installation, or model API was used.

READ_MANIFEST.json records the eight author-source byte sequences captured at 2026-09-09T09:44:28Z, with original absolute paths, byte lengths, and SHA256. They are stored under snapshot/. This freezes precisely the bytes read, not any later author state. Both captured STATEMENT/PROOF pairs were read completely. The captured FAILED_ATTEMPTS.md, PUBLIC_SOURCES.md, ATTACK_LEDGER.md, and REPAIR_RECORD.md were also read completely. Numerical code, interval output, old native reports, and literature full texts mentioned only inside these author documents were not re-read or independently re-run for this task. Reading a prior verification report's description is not possession of its full underlying audit.

## Exactly what was retained from the old material

The hemisphere_distribution_kernel proof distinguishes a strict positive cap from a closed hemisphere. Its equatorial distribution construction uses normal derivatives of angular distributions; the measure-only inference of translation invariance is therefore unavailable at arbitrary distributional order. Its simplicity argument uses a one-dimensional real Dirichlet eigenspace and cannot be promoted to arbitrary multiplicity. Its current counterexample is a genuine strict-cap wave, but its chosen ball does not have complete zero boundary. The present packet does not reuse that ball as a counterexample to the main question.

The hemisphere_followup_v2 proof gives the exact polynomial-times-exponential decay for imaginary translation, and identifies the complete-wall identities H'(0)=0 and H''(0)>0. Its explicit finite-atom examples reproduce the scalar identities and later energy behavior while failing the complete zero-boundary condition. The translated boundary term remains present at positive translation; the Dirichlet eigenspace is not invariant under translation. These are method limitations. They do not resolve complete-wall existence.

The v2 repair record states a prior v1 wrong verdict caused by unnormalized v. This task did not inspect the underlying native report, and does not transfer a verdict to v2. Our proof explicitly sets e=v/|v| and a₀=a/|v|. No old native result is a premise of T1–T4.

Both author packets distinguish entire incident waves from a coefficient-one physical exterior total field. That original bridge remains unproved here. New proofs in this packet are self-contained apart from the standard foundational inputs listed at the beginning of PROOF.md.

## Primary literature actually inspected

Three retrieved source files are stored only in the private sources/ directory. SOURCE_MANIFEST.json records their exact URLs, retrieval times, byte lengths, and hashes. Third-party full texts are private provenance artifacts, not material to publish with the original mathematical reports.

1. Karlheinz Gröchenig and Philippe Jaming, *The Cramer-Wold theorem on quadratic surfaces and Heisenberg uniqueness pairs*, arXiv:1608.06738v1. The definitions and the hypotheses of Theorems 1.2 and 1.4 were inspected; the entire proofs of Lemmas 2.1 and 2.2 and the projection argument used in Corollary 2.3(i) were read. These passages concern finite measures, hyperplanes, and quadratic-surface projection/reflection structure. They do not directly prove curved-graph uniqueness for arbitrary finite-order distributions. Our positive-normal flat proof independently uses the sphere projection diffeomorphism and distributional Fourier injectivity. The paper is relevant context, not a theorem imported into (LG). [Author preprint](https://arxiv.org/pdf/1608.06738v1).

2. R. K. Srivastava, *Non-harmonic cones are Heisenberg uniqueness pairs for the Fourier transform on Rⁿ*, arXiv:1507.02624 (the retrieved version is identified by the stored bytes; the current abstract page is v6). The abstract, definitions, and introductory scope were inspected. The reported paraboloid result restricts the class of finite measures by symmetry; it cannot be silently applied to arbitrary angular distributions. Its full paraboloid proof was not read, and none of its theorems is used in this packet. [Author preprint](https://arxiv.org/pdf/1507.02624).

3. A. J. Bracken and J. B. McGuire, *Remarks on Quantum Probability Backflow*, arXiv:1608.07644. Only the abstract page was read and captured. It concerns a free one-dimensional nonrelativistic quantum particle and a momentum half-line, including numerical backflow behavior. This is not the fixed-frequency sphere-supported Helmholtz complete-boundary problem. No theorem from that paper is used. [Author abstract](https://arxiv.org/abs/1608.07644).

Targeted searches covered one-way Helmholtz propagation, positive-momentum backflow, bounded nodal domains, and Heisenberg uniqueness pairs. Failure to find an applicable result is not evidence that none exists. There is no exhaustive literature or novelty claim. The attempted older Bracken-source retrieval did not yield a usable full text, and is not listed as a read source.

## Actual proof and checking coverage

The complete new written proof covers normalization, distributional chart pushforward, the exact one-way multiplier, positive-normal plane uniqueness, infinite-flatness, the two-atom inclined-plane example and its bounded-domain exclusion, all finite jets from an arbitrary nonempty open strict cap, both norm-cost inequalities, the special first-ball simplicity argument, regular analytic wall reduction without a multiplicity restriction, the local common factor, the first graph moments, and the exact flattened Helmholtz equation.

The pure-Python check_exact_algebra.py checks the displayed rational directions, norms, cap margin, phase cancellation, derivative, opposite normal components, slope threshold, and the exact integer inequality in the norm estimate. Its detailed JSON and stdout record are supplements to the written proof, not evidence for curved-graph injectivity. No spectral scan or floating-point experiment was used.

The following are explicitly not covered: (LG) on a general critical curved graph; a full infinite-system annihilator or proof of its absence; a complete bounded strict-cap zero wall or its impossibility at arbitrary multiplicity; a global entire common factor with controlled exponential type; support convolution/Minkowski arguments for such a factor; a finite-frequency classification; and the original coefficient-one physical single-plane inverse obstacle goal.

CHECKSUMS.sha256 seals every other file in this directory recursively, including source snapshots and private third-party sources. The manifest does not include itself. The final handoff supplies its separately computed SHA256.


```


# Complete accompanying file: NEXT_NATIVE_INPUT.md

```text
# Checkpoint and next exact input

The one-way propagation route closes the positive-normal **plane** case for every finite-order angular distribution. It also excludes a zero graph flat to infinite order at a qualifying tangent plane. It does not close the general curved case.

The exact wave exp(ik(3x+4z)/5)−exp(ikz) has a regular zero plane z=3x. The spectrum is in ω₃≥4/5, but the two components along that plane's normal have opposite signs. Its slope 3 lies outside the cap's guaranteed range |b|<4/3. Its translation invariance excludes any complete bounded zero wall. Use this only against unrestricted graph-Cauchy uniqueness.

A different rigorous boundary is T3: every finite spatial jet of the first radial zero sphere at its top can be exactly matched by finite atomic waves in any nonempty open strict cap. This is not an actual zero graph. The interpolants have an explicit exponential norm cost, even when one allows distributions of any one fixed finite order with its corresponding dual norm. No boundedness-based passage to the radial wave is available.

The usable remaining interface is the analytic trace operator
\[
 T_fh(y)=h(e^{i[y\cdot\xi+f(y)\sqrt{k^2-|\xi|^2}]}).
\]
PROOF.md equations (17)–(18) give its exact infinite annihilation constraints. T4 shows that any hypothesized complete bounded smooth zero wall yields such a graph with f(0)=0, ∇f(0)=0, nonzero normal derivative, and a strict positive normal spectral margin. Thus proving injectivity on that class would suffice. No finite prefix can supply that proof; the spherical finite-jet interpolants give nonzero annihilators for every finite prefix.

The local shared holomorphic factor of W and W# is established in equation (15). Global extension and exponential-type/Fourier-support control are not established. Neither semiclassical ray escape nor local phase nondegeneracy has been used as a fixed-frequency exact uniqueness theorem.

This is a frozen independent mathematical candidate and method-limit packet, awaiting any fresh verification the parent chooses. The subagent has not called native verification. The strict-hemisphere bounded-wall assertion and original fixed-plane physical scattering goal remain unresolved.


```


# Complete accompanying file: check_exact_algebra.py

```python
"""Exact auxiliary arithmetic for the written one-way nodal packet.

This checks displayed constants only. It is not a curved-trace verifier,
finite spectral scan, or proof of a complete bounded-boundary assertion.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import platform
import sys

ROOT = Path(__file__).resolve().parent
checks = []

def record(name, actual, expected):
    ok = actual == expected
    checks.append({"name": name, "actual": str(actual),
                   "expected": str(expected), "equal": ok})
    if not ok:
        raise AssertionError(name)

def dot(x, y):
    return sum((a*b for a, b in zip(x, y)), F(0))

w1 = (F(3,5), F(0), F(4,5))
w2 = (F(0), F(0), F(1))
raw_n = (F(-3), F(0), F(1))
a = F(4,5)
transverse_radius = F(3,5)
slope = F(3)

record("omega_1_squared_norm", dot(w1, w1), F(1))
record("omega_2_squared_norm", dot(w2, w2), F(1))
record("minimum_z_component", min(w1[2], w2[2]), a)
record("raw_normal_squared_norm", dot(raw_n, raw_n), F(10))
record("raw_normal_dot_omega_1", dot(raw_n, w1), F(-1))
record("raw_normal_dot_omega_2", dot(raw_n, w2), F(1))
record("x_phase_on_graph_from_atom_1_in_units_k",
       w1[0] + slope*w1[2], F(3))
record("x_phase_on_graph_from_atom_2_in_units_k",
       w2[0] + slope*w2[2], F(3))
record("z_derivative_at_origin_in_units_ik", w1[2]-w2[2], F(-1,5))
record("cap_transverse_radius_squared",
       transverse_radius**2, 1-a*a)
record("sufficient_slope_threshold", a/transverse_radius, F(4,3))
record("actual_slope_strictly_exceeds_threshold",
       slope > a/transverse_radius, True)
record("jet_cost_integer_left", 6*5**10, 58593750)
record("jet_cost_integer_right", 6**10, 60466176)
record("jet_cost_key_inequality", F(5,6)**10 < F(1,6), True)
record("N9_real_moment_bound",
       -F(1,2)+F(3,2)*F(5,6)**10 <= -F(1,4), True)

result = {
    "scope": "exact rational auxiliary arithmetic only",
    "python_version": platform.python_version(),
    "python_executable": sys.executable,
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "checks": checks,
    "check_count": len(checks),
    "all_equal": all(c["equal"] for c in checks),
    "not_checked": [
        "general curved graph trace injectivity",
        "complete bounded strict-cap zero wall existence or impossibility",
        "global common factor and its Fourier support",
        "original fixed-plane physical inverse-scattering goal",
    ],
}
text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
(ROOT / "EXACT_ALGEBRA.json").write_text(text, encoding="utf-8")
print(text, end="")


```


# Complete accompanying file: EXACT_ALGEBRA.json

```text
{
  "scope": "exact rational auxiliary arithmetic only",
  "python_version": "3.12.14",
  "python_executable": "C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe",
  "script_sha256": "0f6717f4ab16d22cc8526d62fa53069f7f57aa69e22acc540a61cf95e93e5f47",
  "checks": [
    {
      "name": "omega_1_squared_norm",
      "actual": "1",
      "expected": "1",
      "equal": true
    },
    {
      "name": "omega_2_squared_norm",
      "actual": "1",
      "expected": "1",
      "equal": true
    },
    {
      "name": "minimum_z_component",
      "actual": "4/5",
      "expected": "4/5",
      "equal": true
    },
    {
      "name": "raw_normal_squared_norm",
      "actual": "10",
      "expected": "10",
      "equal": true
    },
    {
      "name": "raw_normal_dot_omega_1",
      "actual": "-1",
      "expected": "-1",
      "equal": true
    },
    {
      "name": "raw_normal_dot_omega_2",
      "actual": "1",
      "expected": "1",
      "equal": true
    },
    {
      "name": "x_phase_on_graph_from_atom_1_in_units_k",
      "actual": "3",
      "expected": "3",
      "equal": true
    },
    {
      "name": "x_phase_on_graph_from_atom_2_in_units_k",
      "actual": "3",
      "expected": "3",
      "equal": true
    },
    {
      "name": "z_derivative_at_origin_in_units_ik",
      "actual": "-1/5",
      "expected": "-1/5",
      "equal": true
    },
    {
      "name": "cap_transverse_radius_squared",
      "actual": "9/25",
      "expected": "9/25",
      "equal": true
    },
    {
      "name": "sufficient_slope_threshold",
      "actual": "4/3",
      "expected": "4/3",
      "equal": true
    },
    {
      "name": "actual_slope_strictly_exceeds_threshold",
      "actual": "True",
      "expected": "True",
      "equal": true
    },
    {
      "name": "jet_cost_integer_left",
      "actual": "58593750",
      "expected": "58593750",
      "equal": true
    },
    {
      "name": "jet_cost_integer_right",
      "actual": "60466176",
      "expected": "60466176",
      "equal": true
    },
    {
      "name": "jet_cost_key_inequality",
      "actual": "True",
      "expected": "True",
      "equal": true
    },
    {
      "name": "N9_real_moment_bound",
      "actual": "True",
      "expected": "True",
      "equal": true
    }
  ],
  "check_count": 16,
  "all_equal": true,
  "not_checked": [
    "general curved graph trace injectivity",
    "complete bounded strict-cap zero wall existence or impossibility",
    "global common factor and its Fourier support",
    "original fixed-plane physical inverse-scattering goal"
  ]
}

```


# Complete accompanying file: EXACT_ALGEBRA.stdout.log

```text
{
  "scope": "exact rational auxiliary arithmetic only",
  "python_version": "3.12.14",
  "python_executable": "C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe",
  "script_sha256": "0f6717f4ab16d22cc8526d62fa53069f7f57aa69e22acc540a61cf95e93e5f47",
  "checks": [
    {
      "name": "omega_1_squared_norm",
      "actual": "1",
      "expected": "1",
      "equal": true
    },
    {
      "name": "omega_2_squared_norm",
      "actual": "1",
      "expected": "1",
      "equal": true
    },
    {
      "name": "minimum_z_component",
      "actual": "4/5",
      "expected": "4/5",
      "equal": true
    },
    {
      "name": "raw_normal_squared_norm",
      "actual": "10",
      "expected": "10",
      "equal": true
    },
    {
      "name": "raw_normal_dot_omega_1",
      "actual": "-1",
      "expected": "-1",
      "equal": true
    },
    {
      "name": "raw_normal_dot_omega_2",
      "actual": "1",
      "expected": "1",
      "equal": true
    },
    {
      "name": "x_phase_on_graph_from_atom_1_in_units_k",
      "actual": "3",
      "expected": "3",
      "equal": true
    },
    {
      "name": "x_phase_on_graph_from_atom_2_in_units_k",
      "actual": "3",
      "expected": "3",
      "equal": true
    },
    {
      "name": "z_derivative_at_origin_in_units_ik",
      "actual": "-1/5",
      "expected": "-1/5",
      "equal": true
    },
    {
      "name": "cap_transverse_radius_squared",
      "actual": "9/25",
      "expected": "9/25",
      "equal": true
    },
    {
      "name": "sufficient_slope_threshold",
      "actual": "4/3",
      "expected": "4/3",
      "equal": true
    },
    {
      "name": "actual_slope_strictly_exceeds_threshold",
      "actual": "True",
      "expected": "True",
      "equal": true
    },
    {
      "name": "jet_cost_integer_left",
      "actual": "58593750",
      "expected": "58593750",
      "equal": true
    },
    {
      "name": "jet_cost_integer_right",
      "actual": "60466176",
      "expected": "60466176",
      "equal": true
    },
    {
      "name": "jet_cost_key_inequality",
      "actual": "True",
      "expected": "True",
      "equal": true
    },
    {
      "name": "N9_real_moment_bound",
      "actual": "True",
      "expected": "True",
      "equal": true
    }
  ],
  "check_count": 16,
  "all_equal": true,
  "not_checked": [
    "general curved graph trace injectivity",
    "complete bounded strict-cap zero wall existence or impossibility",
    "global common factor and its Fourier support",
    "original fixed-plane physical inverse-scattering goal"
  ]
}

```


# Complete accompanying file: READ_MANIFEST.json

```text
[
  {
    "path": "hemisphere_distribution_kernel/STATEMENT.md",
    "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_013\\hemisphere_distribution_kernel\\STATEMENT.md",
    "bytes": 4462,
    "sha256": "1d27150970391b44a192280c2750da1bfb811f0371b156600bb4d41cac49d9a1",
    "read_utc": "2026-09-09T09:44:28.0986441Z"
  },
  {
    "path": "hemisphere_distribution_kernel/PROOF.md",
    "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_013\\hemisphere_distribution_kernel\\PROOF.md",
    "bytes": 15184,
    "sha256": "9b3431a9ee7269c52e3e1191b65ade1a4eeb54f0404eaf3526d9ffb64f837597",
    "read_utc": "2026-09-09T09:44:28.1037516Z"
  },
  {
    "path": "hemisphere_distribution_kernel/FAILED_ATTEMPTS.md",
    "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_013\\hemisphere_distribution_kernel\\FAILED_ATTEMPTS.md",
    "bytes": 4547,
    "sha256": "19bcf99b344d6e9c255edc83e6009ae9535fa0b82206b414202c19ded65037a7",
    "read_utc": "2026-09-09T09:44:28.1049406Z"
  },
  {
    "path": "hemisphere_distribution_kernel/PUBLIC_SOURCES.md",
    "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_013\\hemisphere_distribution_kernel\\PUBLIC_SOURCES.md",
    "bytes": 4226,
    "sha256": "84a57929b56002333098d79b7e3c2a566a48ce7eeaac495e613ac0371f0b3f24",
    "read_utc": "2026-09-09T09:44:28.1060582Z"
  },
  {
    "path": "hemisphere_followup_v2/STATEMENT.md",
    "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_013\\hemisphere_followup_v2\\STATEMENT.md",
    "bytes": 4899,
    "sha256": "9d286852dec50571cef0095551a50333c4453f470def3951f0b80e8e2b373494",
    "read_utc": "2026-09-09T09:44:28.1071172Z"
  },
  {
    "path": "hemisphere_followup_v2/PROOF.md",
    "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_013\\hemisphere_followup_v2\\PROOF.md",
    "bytes": 16265,
    "sha256": "5a61e28dfc33736bb93dab82ceac13592c6b4eafd28c8a601c1d298b0714b907",
    "read_utc": "2026-09-09T09:44:28.1081802Z"
  },
  {
    "path": "hemisphere_followup_v2/ATTACK_LEDGER.md",
    "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_013\\hemisphere_followup_v2\\ATTACK_LEDGER.md",
    "bytes": 3539,
    "sha256": "56864256c37c4a3fe4620da21fee887ae094744e9e0ceea5c60ab7effd7247e8",
    "read_utc": "2026-09-09T09:44:28.1092265Z"
  },
  {
    "path": "hemisphere_followup_v2/REPAIR_RECORD.md",
    "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_013\\hemisphere_followup_v2\\REPAIR_RECORD.md",
    "bytes": 6767,
    "sha256": "ebf8d5414a7999a36d08526453d3d212e01d3cbcdfea057f00f8e66b48f95d29",
    "read_utc": "2026-09-09T09:44:28.1103814Z"
  }
]

```


# Complete accompanying file: SOURCE_MANIFEST.json

```text
[
  {
    "name": "grochenig_jaming_1608.06738v1.pdf",
    "url": "https://arxiv.org/pdf/1608.06738v1",
    "bytes": 281661,
    "sha256": "78c4eed3f9e6f0d03279b9595436ddd4fd36881a1b776992be035f4af8d40e5d",
    "download_utc": "2026-09-09T09:57:44.6743903Z"
  },
  {
    "name": "srivastava_1507.02624.pdf",
    "url": "https://arxiv.org/pdf/1507.02624",
    "bytes": 199112,
    "sha256": "24a6c6c63bcc2e3897ead81541fa79830c423c1e6bd6b31b9b4b66aeae0d25e5",
    "download_utc": "2026-09-09T09:57:45.3414700Z"
  },
  {
    "name": "bracken_mcguire_1608.07644_abstract.html",
    "url": "https://arxiv.org/abs/1608.07644",
    "bytes": 40160,
    "sha256": "2676ac1fd5a175742e6f26b5200af08686a0ce3f68980907fa524b55426e13ea",
    "download_utc": "2026-09-09T09:57:45.9129675Z"
  }
]

```


# Complete accompanying file: INTEGRITY_REPORT.json

```text
{
  "sealed_utc": "2026-09-09T10:11:10.937556+00:00",
  "status": "independent analytic candidate; no fresh native verification",
  "scope": "one-way, plane, finite-jet, norm-cost, and regular-wall reduction",
  "snapshot_count": 8,
  "snapshot_checks": [
    {
      "path": "snapshot/hemisphere_distribution_kernel/STATEMENT.md",
      "bytes": 4462,
      "sha256": "1d27150970391b44a192280c2750da1bfb811f0371b156600bb4d41cac49d9a1",
      "matches_captured_bytes_and_sha": true
    },
    {
      "path": "snapshot/hemisphere_distribution_kernel/PROOF.md",
      "bytes": 15184,
      "sha256": "9b3431a9ee7269c52e3e1191b65ade1a4eeb54f0404eaf3526d9ffb64f837597",
      "matches_captured_bytes_and_sha": true
    },
    {
      "path": "snapshot/hemisphere_distribution_kernel/FAILED_ATTEMPTS.md",
      "bytes": 4547,
      "sha256": "19bcf99b344d6e9c255edc83e6009ae9535fa0b82206b414202c19ded65037a7",
      "matches_captured_bytes_and_sha": true
    },
    {
      "path": "snapshot/hemisphere_distribution_kernel/PUBLIC_SOURCES.md",
      "bytes": 4226,
      "sha256": "84a57929b56002333098d79b7e3c2a566a48ce7eeaac495e613ac0371f0b3f24",
      "matches_captured_bytes_and_sha": true
    },
    {
      "path": "snapshot/hemisphere_followup_v2/STATEMENT.md",
      "bytes": 4899,
      "sha256": "9d286852dec50571cef0095551a50333c4453f470def3951f0b80e8e2b373494",
      "matches_captured_bytes_and_sha": true
    },
    {
      "path": "snapshot/hemisphere_followup_v2/PROOF.md",
      "bytes": 16265,
      "sha256": "5a61e28dfc33736bb93dab82ceac13592c6b4eafd28c8a601c1d298b0714b907",
      "matches_captured_bytes_and_sha": true
    },
    {
      "path": "snapshot/hemisphere_followup_v2/ATTACK_LEDGER.md",
      "bytes": 3539,
      "sha256": "56864256c37c4a3fe4620da21fee887ae094744e9e0ceea5c60ab7effd7247e8",
      "matches_captured_bytes_and_sha": true
    },
    {
      "path": "snapshot/hemisphere_followup_v2/REPAIR_RECORD.md",
      "bytes": 6767,
      "sha256": "ebf8d5414a7999a36d08526453d3d212e01d3cbcdfea057f00f8e66b48f95d29",
      "matches_captured_bytes_and_sha": true
    }
  ],
  "private_primary_source_count": 3,
  "private_primary_source_checks": [
    {
      "path": "sources/grochenig_jaming_1608.06738v1.pdf",
      "bytes": 281661,
      "sha256": "78c4eed3f9e6f0d03279b9595436ddd4fd36881a1b776992be035f4af8d40e5d",
      "matches_downloaded_bytes_and_sha": true
    },
    {
      "path": "sources/srivastava_1507.02624.pdf",
      "bytes": 199112,
      "sha256": "24a6c6c63bcc2e3897ead81541fa79830c423c1e6bd6b31b9b4b66aeae0d25e5",
      "matches_downloaded_bytes_and_sha": true
    },
    {
      "path": "sources/bracken_mcguire_1608.07644_abstract.html",
      "bytes": 40160,
      "sha256": "2676ac1fd5a175742e6f26b5200af08686a0ce3f68980907fa524b55426e13ea",
      "matches_downloaded_bytes_and_sha": true
    }
  ],
  "exact_rational_check_count": 16,
  "exact_arithmetic_json_matches_stdout": true,
  "exact_arithmetic_script_hash_matches": true,
  "scope_exclusions": [
    "general curved critical graph trace injectivity",
    "strict-hemisphere complete bounded zero-wall question",
    "global factorization and Fourier support of factors",
    "original fixed-plane physical inverse scattering"
  ]
}

```


# Complete accompanying file: CHECKSUMS.sha256

```text
0f6717f4ab16d22cc8526d62fa53069f7f57aa69e22acc540a61cf95e93e5f47  check_exact_algebra.py
9ddc9822e918ab59edcac01d640776261a92d4a19878ef3f8d6d850ccc204110  EXACT_ALGEBRA.json
9ddc9822e918ab59edcac01d640776261a92d4a19878ef3f8d6d850ccc204110  EXACT_ALGEBRA.stdout.log
a4c057922686d8119b4c25162e0b39b43cc41a61532617c5052c9aa609003965  freeze_packet.py
0da960740b7093b03766af52cc0314763f79340c6a96318ffddf41afed4e5161  INTEGRITY_REPORT.json
a755f660d2df30a51b0c79cb003efceb62ddfc777addb1e4f14b11dd6ebc76ab  NEXT_NATIVE_INPUT.md
8fe34a919b33cc4a3c38553f5e8919ba8b7ad4d4a1664ecbb9040074401906d4  PROOF.md
15806265ab06290f34b98d0f9cca3e635a7e94bc44d5d0ef1fe6ccda140c39a4  READ_MANIFEST.json
19bcf99b344d6e9c255edc83e6009ae9535fa0b82206b414202c19ded65037a7  snapshot/hemisphere_distribution_kernel/FAILED_ATTEMPTS.md
9b3431a9ee7269c52e3e1191b65ade1a4eeb54f0404eaf3526d9ffb64f837597  snapshot/hemisphere_distribution_kernel/PROOF.md
84a57929b56002333098d79b7e3c2a566a48ce7eeaac495e613ac0371f0b3f24  snapshot/hemisphere_distribution_kernel/PUBLIC_SOURCES.md
1d27150970391b44a192280c2750da1bfb811f0371b156600bb4d41cac49d9a1  snapshot/hemisphere_distribution_kernel/STATEMENT.md
56864256c37c4a3fe4620da21fee887ae094744e9e0ceea5c60ab7effd7247e8  snapshot/hemisphere_followup_v2/ATTACK_LEDGER.md
5a61e28dfc33736bb93dab82ceac13592c6b4eafd28c8a601c1d298b0714b907  snapshot/hemisphere_followup_v2/PROOF.md
ebf8d5414a7999a36d08526453d3d212e01d3cbcdfea057f00f8e66b48f95d29  snapshot/hemisphere_followup_v2/REPAIR_RECORD.md
9d286852dec50571cef0095551a50333c4453f470def3951f0b80e8e2b373494  snapshot/hemisphere_followup_v2/STATEMENT.md
1e86653ff94c33e0b858fa84a8c2e01cb34b859cf0717dd81ef4f35ca25cc3e0  SOURCE_MANIFEST.json
2676ac1fd5a175742e6f26b5200af08686a0ce3f68980907fa524b55426e13ea  sources/bracken_mcguire_1608.07644_abstract.html
78c4eed3f9e6f0d03279b9595436ddd4fd36881a1b776992be035f4af8d40e5d  sources/grochenig_jaming_1608.06738v1.pdf
24a6c6c63bcc2e3897ead81541fa79830c423c1e6bd6b31b9b4b66aeae0d25e5  sources/srivastava_1507.02624.pdf
b23b864e2c490e0d337fefc0225a75fbb98d779f01f43de0cfbda3c9fbb55201  SOURCES_AND_PROVENANCE.md
4b1d77a9e8a6b1db8b6df34848bd03479be2ad4901965b375ef6123aa476455c  STATEMENT.md

```


# Complete accompanying file: PREPARATION_SCOPE.md

```text
# M80 preparation and publication boundary

This file is a mechanical preparation note. The mathematical STATEMENT.md
and PROOF.md are the original frozen byte sequences, without edits or
abridgment. The preparation does not add mathematical claims.

Candidate: M80_oneway_trace_and_finite_jet_cost.
Intended public directory: continuation_013/oneway_nodal_trace.
Preparation only: no export, submission, Git operation, or native request
was performed by the preparing subagent.

## Exact frozen content

The original private CHECKSUMS.sha256 binds 22 files; its SHA256 is
fa9306ebc1fc7ce47d210f56c7caaee9ec9a26c7419247acc7ba2da925d86c39.
All 22 files and that manifest are copied byte-for-byte into the private
frozen_source directory. The original source directory is unmodified.

Nineteen of the 22 files are original UTF-8 mathematical/provenance text or
code, including all eight old source snapshots. Those nineteen files are
retained completely in the prepared public candidate. The original
checksum manifest is additionally retained as FROZEN_SOURCE_CHECKSUMS.sha256.
Its entries describe the original private packet, including three private
third-party files; it is not a manifest of the public destination tree.
The public EXACT_ALGEBRA.stdout.log.txt is a byte-exact filename-only copy
of EXACT_ALGEBRA.stdout.log. No transcoding is performed.

The two third-party PDFs and one third-party abstract HTML remain private.
Their original and frozen-copy paths, exact bytes, and hashes are bound in
EXPORT_BINDING.json and SOURCE_MANIFEST.json. A hash does not establish
reading. SOURCES_AND_PROVENANCE.md states the actual limited reading scope:
complete relevant plane/projection lemmas for the Groechenig-Jaming source,
introductory scope only for Srivastava, and the Bracken-McGuire abstract only.
No theorem from those papers is a premise of the new T1-T4 proofs.

The historical freeze_packet.py is retained as original source code for
the private source packet. Do not run it as a new public-tree freeze: its
original input layout includes the three deliberately private raw sources
and its original checksum filename. The parent will update publication
inventories and checksums in the authorized publication workflow.

## Full fresh request boundary

The spec uses the full frozen STATEMENT.md as statement and the full frozen
PROOF.md as proof. It appends the complete source/provenance and limitation
records, complete 16-check code and both complete output records, original
source/integrity manifests, original frozen checksum manifest, and this
note. It does not embed the eight old snapshots a second time because
T1-T4 do not depend on their substantive conclusions; they are retained
completely in the prepared public candidate for later inspection.

No M74, M76, or other prior PASS verdict substitutes for any proof step.
Standard Fourier/distribution facts, analytic continuation, holomorphic
implicit-function theory, Green's formula, and analytic elliptic
regularity must be checked at their actual uses and exact hypotheses.
The cited external papers are context, not an unexpanded proof dependency.

The 16 rational checks support displayed constants only. They do not
certify the general analytic arguments, the unproved (LG) condition, a
complete bounded strict-cap nodal wall, or the physical scattering bridge.

## Pure mechanical validation, not publication

The prepared EXPORT_BINDING.json uses the unchanged
continuation_013/runtime/validate_continuation.py schema. Its pure
check_exports function is applied to the prepared byte map with
require_current=False. That limited check opens no Git repository,
performs no export, and does not establish publication integrity or any
mathematical verdict. The actual validator and submission script bytes
read for this preparation are separately saved and hashed privately.

The preview is formed using exactly the read/append/request-string logic
of the existing .runtime/submit_c013_complete.py, without executing that
script or sending any request. Root must independently inspect the script,
spec, preview, and export bindings before deciding the actual next action.

```


# Fresh complete verification boundary

Perform one complete, fresh mathematical verification of this entire
candidate M80_oneway_trace_and_finite_jet_cost. Check the complete original
statement against the complete original proof and all appended records.
Do not restrict review to an earlier defect list, a changed-line review,
the arithmetic code, a previous verdict, or an unexplained dependency.

Check every quantified claim T1-T4, including all of the following:
(1) arbitrary complex finite-order distributions on S^2; entireness,
    Helmholtz equation, Fourier injectivity, and the support-preserving
    chart pushforward, rather than a silent restriction to finite measures;
(2) arbitrary real v, with the zero/trivial case and a<=|v| handled before
    normalizing e=v/|v| and a0=a/|v|; the endpoint a0=1 where applicable;
(3) the exact one-way multiplier on the correct compact-frequency space,
    positive-normal flat trace uniqueness, the strict slope bound, and
    the infinite-flatness variant with its actual hypotheses;
(4) the exact two-atom inclined zero plane, every sign and slope constant,
    its nonzero z derivative at the origin, and why it
    has no complete bounded zero wall and does not refute the critical
    positive-normal graph version;
(5) exact finite-jet interpolation for every N>=1 in every nonempty open
    strict cap, finite-dimensional annihilator duality and the atom bound,
    the regular first radial sphere, and the distinction between finitely
    many zero trace derivatives and an actual real zero graph;
(6) the complete first-ball simplicity/division/weighted-energy argument
    and distributional Fourier conclusion, without extending simplicity
    to arbitrary eigenvalue multiplicity or arbitrary domains;
(7) the total-variation lower bound for all N>=9, the complex phase,
    integral sign, exact constants and threshold, and the fixed-order
    distribution dual-norm lower bound including the cutoff and all
    quantifiers; do not confuse cost for this specific radial target
    with impossibility of every unknown bounded zero wall;
(8) the entire-boundary reduction at a height maximum, density of points
    with nonzero complex normal derivative, the zero-extension/analytic
    regularity argument for smooth boundaries, continuity of the normal,
    and the uniform positive normal margin at the selected regular point;
(9) holomorphic implicit-function theory for a complex Helmholtz field
    vanishing on a real smooth graph, the reality and analyticity of that
    graph, the nonvanishing local factor, and sharing with W#;
(10) the exact graph trace operator, its complete infinite moment system
     and first three derivative formulas, the flattened Helmholtz equation,
     and the explanation why the old translation-invariant one-way
     multiplier cannot be reused after a nonlinear flattening.

Inspect the foundational sources and hypotheses at every actual use.
The full proof supplies the new mathematical arguments; the appended
provenance identifies standard foundational inputs and the limited reading
scope of contextual papers. Source hashes bind bytes, not reading or
truth. No source-context theorem, M74/M76 PASS, or other prior native
verdict may be substituted for complete verification of this candidate.
The old eight snapshot files are preserved completely for public retention
but their substantive results are not assumed in T1-T4 and are not added
as a second copy of this native request.

All 16 exact rational checks and their full source/results are present,
but those checks certify only their displayed arithmetic. Check the
analytic proof independently.

(LG) for a general curved critical graph is expressly UNPROVED. Determine
whether the claimed reductions and limitations are correct without using
(LG) as a premise that has already been established. The shared factor is
local only; no global exponential-type factor or Fourier-support
convolution theorem is asserted. No strict-hemisphere complete bounded
zero-wall theorem, counterexample, or original physical fixed-plane
inverse-scattering goal completion is claimed. Verify that these scope
boundaries are consistently maintained.

Return the actual complete fresh verdict, critical errors, gaps, and
full sequential/foundational checks. If a step fails or a hypothesis is
missing, identify its exact location and effect on the stated claims.



Use AGENTS.md to verify the above proof for the statement.