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

