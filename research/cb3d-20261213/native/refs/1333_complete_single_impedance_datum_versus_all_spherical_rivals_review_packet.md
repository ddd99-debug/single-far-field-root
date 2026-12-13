# A single calibrated boundary datum excludes all distinct spherical rivals of a compact family

## Statement

Let \(\mathcal K\) be a compact family of original three-dimensional smooth sound-soft solids in the smooth boundary topology with bounded material sides. Materials, complete embedded one-sided walls and own exteriors are connected; genera are unrestricted. Fix a compact band \(J\Subset(0,\infty)\). There exist an integer \(s\ge0\) and \(\epsilon>0\) depending only on \(\mathcal K,J\) with the following property. For \(A\in\mathcal K,k\in J,d\in S^2\), let \(p=e^{ikd\cdot x}\) with unit coefficient and let \(I\) be any entire solution of \((\Delta+k^2)I=0\) satisfying
\[
 \|(\partial_{\nu_A}-ik)(I-p)\|_{H^s(\partial A)}<\epsilon .             \tag{1}
\]
If a ball \(B(o,R)\), with any center and positive radius, has the same complete complex Dirichlet far field as \(A\) for \(I\), then \(A=B(o,R)\). The sphere may initially cross \(A\), and the incidence may have arbitrarily large growth outside the reference material. All statements compare the physical responses for the *same* illumination. The pure-plane singleton theorem for a sphere used below is the original archived result.

The same exclusion holds for a distinct strictly enclosing smooth original body \(B\) whose complete wall has a positive-surface-measure subset on one sphere, with no lower bound on that measure or on the wall clearance. The sphere and the subset are allowed to depend on the experiment. If the entire field is calibrated to \(p\) in \(L^2\) on one fixed open ball containing the closure of every member of \(\mathcal K\) compactly, a sufficiently small error there also suffices.

## Proof

We first locate an exact center without estimates on \(I\). About \(o\) expand \(I\) in regular harmonics \(a_{\ell m}j_\ell(kr)Y_{\ell m}(\theta)\). The scattered wave of the ball has outgoing coefficients
\[
 b_{\ell m}=-a_{\ell m}j_\ell(kR)/h_\ell^{(1)}(kR).
\]
This outgoing expansion extends as a Helmholtz solution throughout \(r>0\). Indeed on an arbitrary fixed test sphere \(r=L\) the regular coefficients times \(j_\ell(kL)\) have bounded \(\ell^2\) norm. For all sufficiently large \(\ell\) this Bessel factor is nonzero. At bounded positive arguments the large-order ratios \(j_\ell(kR)/j_\ell(kL)\) and \(h_\ell^{(1)}(kr)/h_\ell^{(1)}(kR)\) are bounded by constants times \((R/L)^\ell\) and \((R/r)^{\ell+1}\), uniformly on a compact positive radial band in \(r\). Choose \(L>R^2/\min r\). Polynomial factors for angular and radial differentiation are harmless by choosing \(L\) larger. Normal convergence on real compact bands with derivatives gives the asserted continuation by elliptic analyticity. This works for every entire incident solution. A nonzero such scattered wave has a nonremovable singularity at \(o\), since an entire outgoing solution is zero.

Consequently for a nonzero common pattern \(o\in\overline A\). Otherwise \(G_A\setminus\{o\}\) is connected and the physical scattered field of \(A\) and the punctured-space field just constructed agree there by continuation from infinity. The physical field of \(A\) would remove the singularity. No nesting or common-fluid hypothesis enters.

Argue by contradiction using \(s=j\) and errors tending to zero on a subsequence of a purported family of failures. Use intrinsic Sobolev norms defined by \(1-\Delta_{\partial A}\), or equivalently use fixed smooth charts in a finite covering of the compact family, so that convergence in every fixed order follows. Pass to \(A_j\to A\), \(k_j\to k>0\), \(d_j\to d\). Write \(p_j=e^{ik_jd_j\cdot x}\), \(I_j\) for the illuminations. The interior impedance problem with \(\partial_\nu-ik_j\) is invertible at all these frequencies. The imaginary part of Green's formula for homogeneous data gives zero trace and then zero Cauchy data for the homogeneous solution; Fredholm solvability follows from the elliptic Robin problem. Pullback under smooth domain perturbations and elliptic estimates yield
\[
       \|I_j-p_j\|_{C^m(\overline A_j)}\longrightarrow0
                   \qquad\hbox{for each fixed }m .                         \tag{2}
\]
Here estimates are on the bounded material with boundary; the imaginary impedance also controls frequencies that are interior Dirichlet eigenfrequencies. The exterior Dirichlet problem for the scattered wave depends only on the trace of \(I_j\) on the same complete wall. Hence the scattered fields \(v_j\) of \(A_j\) converge, with all derivatives outside a fixed enclosing ball, locally, to the genuine scattered field \(v\) of \(A\) for \(p\). Their full patterns converge in every smooth norm, by the outgoing representation on a common sphere. The limit pattern is nonzero since a vanishing scattered field would force \(p=0\) on the wall. We may assume all patterns are nonzero.

The centers \(o_j\in\overline A_j\) thus stay in a compact set and converge, on a subsequence, to \(o\in\overline A\). In the expansions about \(o_j\) the regular coefficients converge for each fixed degree and index to
\[
 a_{\ell m}=4\pi i^\ell e^{ikd\cdot o}\overline{Y_{\ell m}(d)}.           \tag{3}
\]
This uses only (2), including when \(o_j\) is on the wall. Indeed the degree-\(\ell\) harmonic projection of the homogeneous Taylor term of degree \(\ell\) at \(o_j\) is \(k_j^\ell\sum_m a_{j,\ell m}Y_{\ell m}/(2\ell+1)!!\) on the unit sphere, since lower angular degrees are orthogonal to it. The outgoing coefficients \(b_{j,\ell m}\to b_{\ell m}\) likewise, by projecting \(v_j\) on a fixed sufficiently large sphere about \(o_j\) and dividing by its nonzero outgoing radial function. These are coefficients of \(v\) about \(o\).

If \(R_j\to0\), the sphere multiplier tends to zero in each fixed degree. Equations (2)–(3) give \(b_{\ell m}=0\) for all \(\ell,m\), a contradiction. If \(R_j\to\infty\), pass to \(e^{-2ik_jR_j}\to\tau\), \(|\tau|=1\). The fixed-order Hankel asymptotic and \(j_\ell=(h_\ell^{(1)}+\overline{h_\ell^{(1)}})/2\) on the positive axis give
\[
 b_{\ell m}=-\tfrac12[1+(-1)^{\ell+1}\tau]\,a_{\ell m}.
\]
Multiplying by \(4\pi(-i)^{\ell+1}/k\) gives the centered FF4 coefficients. Formula (3) and parity of spherical harmonics identify this angular distribution with
\((8\pi^2 i/k)e^{ikd\cdot o}(\delta_d-\tau\delta_{-d})\).
The actual centered pattern \(e^{ik\theta\cdot o}F_A[p](\theta)\) is smooth. The two distinct nonzero atoms give a contradiction. This fixed-degree argument is the bounded-center argument of the archived compactness theorem; the center bound here is forced by the actual data.

The remaining subsequence has \(R_j\to R\in(0,\infty)\). The exact sphere multiplier then gives equality between the full pure-plane columns of \(A\) and \(B(o,R)\) by (3). The original sphere singleton theorem implies \(A=B(o,R)\). In particular both \(A_j\) and \(S_j=B(o_j,R_j)\) contain \(B(o,R-\eta_j)\) and are contained in \(B(o,R+\eta_j)\) for some \(\eta_j\to0\).

We rule out a sequence of distinct matched bodies converging this way. For two distinct such smooth bodies at least one of their fluids has a bounded, nonempty open component of \(G_i\setminus\overline{E}\), where \(E\) is the unbounded common fluid. Indeed at least one material has an open portion outside the other closure. That portion belongs to the indicated open set for the opposite body. Both true totals coincide on \(E\). On each component of \(G_i\setminus\overline E\) the corresponding analytic total solves Helmholtz and vanishes on its full boundary. At the body's own wall this is the Dirichlet condition. A boundary point in its own open fluid is in \(\partial E\) and must be on the other wall, where the common exterior trace vanishes. This follows also by taking a small ball avoiding both walls at any supposed interior joint-fluid point of \(\partial E\). A nontrivial real quadrature restricts to \(H^1_0\) on the component. For detail, the physical quadrature is smooth up to its own wall, its gradient is bounded in the housing, and it is zero on the component boundary. Truncate it above and below at absolute value \(\varepsilon\), approximating the resulting compactly supported Sobolev functions in the component, then let \(\varepsilon\downarrow0\). The gradient convergence uses that the gradient of a Sobolev function vanishes almost everywhere on its zero set. Unique continuation and a nonzero physical total provide a nonzero quadrature. The weak equation and Faber–Krahn give volume at least \((4\pi/3)(\pi/k_j)^3\). Every such component lies in the annulus between \(R-\eta_j\) and \(R+\eta_j\), whose volume tends to zero. This contradiction proves (1), including the existence of a finite order and positive tolerance.

For the strictly enclosing variant the inner total is analytic across the whole outer wall and vanishes there. Take a nontrivial real quadrature. At every wall point its real-analytic zero set has dimension at most two, and contains the smooth two-dimensional wall germ there. Malgrange's equal-dimension theorem for a smooth submanifold in a real analytic set makes the wall germ analytic even at critical zeros (chapter VI, proposition 3.11 in the original reference). The restriction of the sphere equation to the connected analytic wall vanishes on a set of positive surface measure, hence identically. A compact embedded two-manifold contained in one sphere is open and closed there, so is the full sphere. Finally interior elliptic estimates on the fixed calibration ball control the stated finite boundary norm by the \(L^2\) calibration error, uniformly over the compact family and the frequency band.

The original pure-plane sphere field and all-size sheet proof are in C139, archived blob fa0f19f0edd7bb0c12aa9c95128b6c926b7b0b87. The single-wall datum, the treatment of centers at the material boundary, and the quantification over all sphere centers and radii under unrestricted entire illumination are used here to control an auxiliary construction. See [NIST, spherical Bessel functions](https://dlmf.nist.gov/10.52) and [B. Malgrange, *Ideals of Differentiable Functions*](https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf).



# Archived C139 physical sphere proof

# C139 — B_all: full physical closure and explicit predecessor interface

Complete author candidate for a new independent review. No C139 correct return exists at this freeze. The mathematical proof below uses the exact full-mode sphere field and the audited intermediate C138 positive-radius law; it does not apply the narrower final theorem T_sph as a black box. The full original C138 and C059 texts accompany this proof in the review packet with byte bindings.

## 1. Field, notation and exact imported statements

Let k>0, d∈S², a>0 and c∈R³. Put A=ka, r=|x-c|, t=kr, μ=(x-c)·d/r and z=tμ. Let j_l,y_l be the spherical Bessel functions with j_0(t)=sin(t)/t, y_0(t)=-cos(t)/t and the usual recurrence v_{l+1}=(2l+1)v_l/t-v_{l-1}; let h_l=j_l+i y_l and let P_l be the Legendre polynomial normalized by P_l(1)=1. Define

    a_l(A)=(2l+1)j_l(A)/h_l(A),
    Q_l(w)=sum_{m=0}^l (l+m)!/[m!(l-m)!] (w/2)^m,
    B_A(t,z)=sum_{l=0}^∞ a_l(A) Q_l(i/t)P_l(z/t),
    V_A(t,z)=exp(iz)+i exp(it) B_A(t,z)/t,
    W_A(t,μ)=V_A(t,tμ).                                      (1)

All sums retain every nonnegative angular degree. The Wronskian j_l y_l'−j_l' y_l=t^{-2} implies h_l(A)≠0 for every real A>0. On real t>0 the same function is

    W_A(t,μ)=sum_{l=0}^∞ (2l+1)i^l
        [j_l(t)−j_l(A)h_l(t)/h_l(A)]P_l(μ).                  (2)

The mathematical continuation of the ball's total field is

    Ũ_B(x)=exp(ik d·c) W_A(k|x-c|,(x-c)·d/|x-c|), x≠c.     (3)

The constant factor in (3) restores exactly p(x)=exp(ik d·x), with coefficient one. It does not change the incident data.

**P1 (complete response and continuation).** For every A>0, (1) is holomorphic on C*×C, (2) converges with every finite derivative on compact punctured real sets, and (3) is a real analytic solution of (Δ+k²)Ũ_B=0 on R³\{c}. Its restriction to r>a is the actual total field of the sound-soft ball. It is invariant under rotations about c+R d and equals p+O(1/r) in the real far region. In particular it is not identically zero. Define

    W_A^sharp(t,μ)=overline(W_A(overline(t),overline(μ))).      (4)

This is holomorphic on C*×C and equals the complex conjugate of W_A at real arguments.

P1's exact source is C138_PROOF_PACKET_002.md §§1–2, together with C059_P.md/C059_P_BODY.md §§1–2 and §6 for the real smooth convergence, outgoing condition and physical identification. These are all supplied in full. Their fixed commits, full paths and hashes are in DEPENDENCIES.md and SOURCE_CHECK_001.json. This is a scoped mathematical dependency, not an inference from their acceptance labels.

**P2 (positive-radius common-germ classification).** Fix any A>0. If a nonconstant holomorphic curve germ γ:(Δ,0)→C*×C satisfies W_A∘γ=W_A^sharp∘γ=0 and its t-coordinate at 0 is a positive real number b, then b=A. There is no upper bound assumed on b. There is no hypothesis concerning an obstacle, its position, its center, a proper coordinate projection, global sheet number, a single-valued radial graph, or removability at t=0.

P2 is precisely the intermediate conclusion of C138_PROOF_PACKET_002.md §§3–9, reconstructed below to check the claimed range. C138's separate physical §§10–11 and its final strictly nested T_sph are not imported for C139's physical comparison.

## 2. Reconstruction and scope audit of P1/P2

### 2.1 Full-mode estimates and the two phases

The elementary radial formulas used in the supplied proofs are

    j_l(t)=t^l/(2l+1)!! sum_{m≥0}
       (-1)^m t^{2m}/[2^m m! product_{r=1}^m(2l+2r+1)],
    h_l(t)=(-i)^{l+1}exp(it)Q_l(i/t)/t.                       (5)

The first follows by the radial ODE and the second by the recurrence and the l=0,1 initial values. Rodrigues' formula and integration by parts give exp(itμ)=Σ(2l+1)i^l j_l(t)P_l(μ), yielding (2). The finite expression for h_l gives the positive identity

    |h_l(A)|²=sum_{m=0}^l
      (2m)!(l+m)!/[4^m(m!)²(l-m)!] A^{-2m-2}.                (6)

For example, writing |A h_l(A)|²=Σb_m A^{-2m} in the differentiated radial ODE gives b_0=1 and b_m=(2m−1)[l(l+1)−m(m−1)]b_{m-1}/(2m), which proves (6). Its last term and the absolute series for j_l imply

    |a_l(A)|≤A exp(A²/6)(A²)^l/(l!)².                       (7)

For T=|t|>0 and M=2|z/t|+1, the Legendre recurrence gives |P_l(z/t)|≤M^l. The finite polynomial satisfies |Q_l(i/t)|≤(1+l/T)^l≤2^l[1+(l/T)^l] for l≥1. Using Σx^l/(l!)²≤exp(2√x) and Σx^l l^l/(l!)²≤exp(ex), including l=0, gives

    |B_A(t,z)|≤K_A(T,M),
    K_A(T,M)=A exp(A²/6)
       [exp(2√2 A√M)+exp(2e A² M/T)].                       (8)

These majorants sum uniformly on compact subsets of C*×C, so the series is holomorphic with all local holomorphic derivatives. The real composition in (3) is analytic even on the rotation axis away from c, since r is real analytic there. The separated summands satisfy Helmholtz, and compact derivative convergence passes the equation to the sum.

For physical identification, C059's full outgoing estimate uses (5): on r≥a, the term m=l−p in Q_l(i/(kr)) relative to its top absolute term at kr=A is bounded by (2A)^p/p!. Combined with (7) or the sharper double-factorial estimate, this gives a summable factorial majorant for r times every scattered mode, with any fixed derivatives gaining only polynomial factors in l. The series obeys radiation and cancels the whole trace at r=a. Exterior Dirichlet uniqueness identifies it with the ball field. On real t→∞, |μ|≤1, (8) also gives the uniform scattered bound O(1/t). Thus P1 retains the full outgoing response, including the infinite tail.

Define B_A^sharp by conjugating coefficients and replacing i/t with −i/t; the corresponding V_A^sharp is exp(−iz)−i exp(−it)B_A^sharp(t,z)/t. At a common zero of W_A and W_A^sharp, with g=(μ−1)t, their two equations give exactly

    exp(ig)=−i B_A(t,tμ)/t,
    exp(−ig)= i B_A^sharp(t,tμ)/t.                            (9)

Neither equation divides by an angular coefficient or by a derivative. Since each exponential is nonzero, both B factors are nonzero at that point. Taking the larger modulus in (9) gives

    T exp(|Im((μ−1)t)|)≤K_A(T,2|μ|+1).                       (10)

For |μ|≤R, this yields |t|≤H_A(R), where

    H_A(R)=max{1,A exp(A²/6)[exp(2√2 A√(2R+1))
                                  +exp(2e A²(2R+1))]}.

Indeed use T≥1 in (10), and otherwise T<1. Taking logarithms when T≥1, and using |(μ−1)t|≤1+|μ| when T<1, also gives

    |Im((μ−1)t)|≤L(1+|μ|),
    L=1+|log(2A)|+A²/6+4A+4e A².                            (11)

These bounds apply to every complex common zero, with no lower bound on |t|.

### 2.2 Closed pure analytic curve carrying the germ

Let Z={W_A=W_A^sharp=0} in M=C_μ×C*_t (the order of coordinates here is μ,t). It is closed analytic and has no two-dimensional component, since W_A is nonzero somewhere: for example W_A(t,0)→1 along real t→∞.

The local analytic-set facts used here are supplied with their construction in C138 §4. A nonzero defining holomorphic f near a point can be put in coordinates (u,v) such that f(0,v) is not identically zero. Choose a small v-circle enclosing just its root at 0. For small u, the argument principle fixes a finite root count. Contour integrals of v^j f_v/f and Newton identities give a monic polynomial in v with holomorphic u-coefficients and those roots. Removing repeated factors over the field of meromorphic u-germs and shrinking the base disk leaves distinct roots on the punctured disk, with finite monodromy. A finite power substitution u=w^m makes each monodromy cycle single-valued. The root is bounded and tends to 0, so it extends holomorphically to w=0. The resulting finitely many nonconstant disks w↦(w^m,v(w)) exhaust the local zero set of f. Restricting the other defining functions to these disks either retains the entire branch or leaves only an isolated zero after shrinking.

Consequently Z's one-dimensional part Z_1 is relatively closed, analytic and pure one-dimensional. It is locally connected; at each of its points a sufficiently small representative consists of finitely many branches through that point. A connected component C of Z_1 is therefore relatively open and closed in Z_1, locally a union of all the branches through each of its points, and closed analytic in M. It is pure one-dimensional. A nonconstant common-zero germ lies in Z_1 and its connected representative lies in one such C. This construction requires finitely many branches locally, not finitely many sheets globally. It does not claim closedness in all of C² or analytic structure at t=0.

### 2.3 Compact comparison including arbitrary center ends

For any bounded μ-disk Ω, take

    K=closure in C² of { (μ,t)∈C : μ∈closure(Ω) }.

The local bound H_A makes K compact. Every point of K with t≠0 belongs to C by its relative closedness in M; only t=0 points can have been added. Suppose F is holomorphic on a neighborhood of the indicated nonzero portion of C, continuous on K, zero at all its added t=0 points, and |F|≤b_0 on C over ∂Ω. Then |F|≤b_0 over Ω.

To prove this, if |F(p)|>b_0 choose b'>b_0 with 0<b'<|F(p)|. Let N bound |μ|²+|t|² on K and choose ε>0 with εN<log(|F(p)|/b'). The upper-semicontinuous function

    log|F|+ε(|μ|²+|t|²), with log 0=−∞,

attains a finite maximum on K. It cannot attain it at a zero of F, a center end or over ∂Ω. Hence a maximum occurs at a nonzero point of C over Ω. On a nonconstant local branch through that point, log|F| is harmonic nearby and the squared-norm term has Laplacian 4ε times the sum of the squared coordinate derivatives. The pullback is subharmonic and has a local maximum, so would be constant. Its Laplacian is not identically zero on a neighborhood, since the branch is nonconstant. This contradiction proves the comparison. A ramified branch may have zero derivative at its origin; nonconstancy still makes the squared derivative nonzero somewhere arbitrarily nearby, which is all that the argument requires.

No sequence escapes to |t|=∞ over this disk. All t→0 limits are included, with no asserted continuation of W_A through them. This is the precise compactness used below.

### 2.4 Uniform radius bound

On |μ−1|≤R set L_R=L(R+2), g=(μ−1)t and

    F_R(μ,t)=tanh(πg/(8L_R))/(μ−1),
    F_R(1,t)=πt/(8L_R).                                     (12)

Equation (11) implies |Im g|≤L_R. The tanh argument has imaginary part at most π/8, so it has no pole on a neighborhood of this curve set and its modulus is at most 1, by

    |tanh(x+iy)|²=(sinh²x+sin²y)/(sinh²x+cos²y).

The apparent singularity at μ=1 is removable. In fact F_R=t ψ_R(g) with ψ_R holomorphic near 0. Thus F_R tends to zero at every added center point, including μ=1. On the base circle |F_R|≤1/R. The preceding comparison yields this bound throughout C over the disk. Fix a point of C and let R→∞. Using tanh w=w+O(w³) if μ≠1, or the displayed value in (12) if μ=1, gives

    |t|≤8L/π everywhere on C.                               (13)

This is a uniform bound without a proper projection or a global finite covering.

### 2.5 Fiber envelope, maximum and constant radius

Define on the entire μ-plane

    r(μ)=sup({|t|:(μ,t)∈C}∪{0}),
    u(μ)=log r(μ), log 0=−∞.

A positive fiber supremum is attained: (13) bounds a maximizing sequence, and a limit with nonzero modulus remains in C. Similarly, for μ_n→μ_0, any positive limsup of r(μ_n) is attained in the limit by a nonzero fiber point over μ_0. Hence r, and therefore u, is upper semicontinuous, also at empty fibers where r=0. The function u is bounded above by log(8L/π) and finite somewhere because C is nonempty.

If h is harmonic on a neighborhood of a closed disk and u≤h on its boundary, take a holomorphic H with Re H=h on a slightly larger disk. Apply the compact comparison to F=t exp(−H(μ)), which is zero at every added center end. Its boundary modulus is at most 1, so u≤h throughout the disk. For h only harmonic in the disk and continuous on its closure, dilate its argument toward the center by 0<s<1 and add the uniform error of this dilation. These harmonic majorants extend past the original boundary and converge uniformly to h. The same comparison follows by taking s↑1.

Thus u satisfies the full harmonic-comparison criterion for a subharmonic function on C. This criterion permits the value −∞: decreasing continuous boundary majorants, after lower truncation, give the sub-mean inequality by their Poisson extensions and monotone convergence. An upper-semicontinuous locally upper-bounded function with these inequalities, not identically −∞, is subharmonic. A bounded-above subharmonic function on the entire plane is constant: positive mass of its nonnegative distributional Laplacian in any fixed disk would force logarithmic growth of its large-circle means by the Jensen/Riesz formula; zero mass leaves a harmonic function bounded above, hence constant. Since u is finite somewhere, its constant is finite. Write r_0=exp(u)>0.

Take an attained maximum (μ_*,t_*) with |t_*|=r_0. The coordinate t has global modulus at most r_0 on C. On every local branch through any point where t=t_*, the maximum modulus principle makes it constant t_*. The set {t=t_*} in C is closed and, by the finite local branch description, also open. It is nonempty, so connectedness gives t=t_* on C.

This checks in particular that empty fibers and arbitrary center ends were not discarded from the envelope, and that a maximum on one branch was not silently propagated to unrelated branches.

### 2.6 The positive constant equals A

For a common germ starting at t=b>0, the preceding argument makes t≡b on its carrying curve. The germ is nonconstant, hence its μ-coordinate is nonconstant; its image contains an open subset of C. The entire function W_A(b,μ) vanishes on that subset, so is identically zero.

For every fixed real s>0, (5) and the singular Frobenius series give

    j_l(s)=s^l/(2l+1)!! [1+O_s(1/l)],
    y_l(s)=−(2l−1)!! s^{−l−1}[1+O_s(1/l)].                   (14)

To retain the whole tail for the second assertion, its exact relative series is Σ_{m≥0}(−1)^m(s²/4)^m/[m!(1/2−l)_m]. For 1≤m≤floor(l/2), the absolute denominator product is at least (l/2)^m, so the sum after 1 is O_s(1/l); for larger m every half-integer factor has modulus at least 1/2, and the tail is bounded by Σ_{m>floor(l/2)}(s²/2)^m/m!=o_s(1/l). The analogous estimate for j_l follows immediately from (5).

For fixed A,b>0 and all sufficiently large l, the ratios are nonzero and

    [j_l(A)/h_l(A)]/[j_l(b)/h_l(b)]
       =(A/b)^{2l+1}[1+O_{A,b}(1/l)].                        (15)

If b≠A, its modulus tends to zero or infinity. Therefore the lth Legendre coefficient

    (2l+1)i^l h_l(b)[j_l(b)/h_l(b)−j_l(A)/h_l(A)]             (16)

cannot vanish for all sufficiently large l. Uniform convergence on μ∈[−1,1] and Legendre orthogonality contradict W_A(b,·)≡0. At b=A all coefficients vanish by (2). Thus b=A, proving P2 for the entire range b>0. Neither b<A nor c∈D occurs anywhere in this reconstruction. In the old C138 proof those assumptions enter only its separate physical use and final contradiction.

## 3. Punctured exterior comparison in every center position

Let D satisfy the complete conditions in the final statement, and assume its full complex far field equals that of B_a(c) for the same p. Denote its actual exterior total field by U_D=p+s_D, defined on G_D=R³\closure(D).

A connected open subset O of R³ is polygonally path-connected: the points reachable from a fixed point by finite polygonal paths form a nonempty relatively open and relatively closed subset of O. Moreover O\{c} is path-connected whenever nonempty. If c∉O there is nothing to remove. Otherwise choose a finite polygonal path between two points different from c, and a small closed ball centered at c contained in O and excluding the endpoints. Replace the path from its first entry into that ball to its last exit by a path on its sphere, which is path-connected. The resulting path avoids c; outside this replaced interval the path is outside the ball. Tangencies can be left unchanged. This proves the assertion with no simple-connectivity hypothesis.

Outside a sufficiently large ball containing both closed obstacles, s_D−s_B is outgoing with zero far field. Rellich's conclusion gives s_D=s_B there. In this setting the conclusion can be read directly from the outgoing spherical-harmonic expansion: the far-field coefficients determine every outgoing radial coefficient; all of them vanish. Thus U_D=Ũ_B on that exterior open set.

Both U_D and Ũ_B solve the same Helmholtz equation on

    O_D=G_D\{c}.

This is connected by the preceding argument and is nonempty since it contains the far region. Their difference is real analytic on O_D, so unique continuation gives

    U_D=Ũ_B on all of O_D.                                 (17)

If c∈D, O_D=G_D. If c∈G_D, the comparison is made only on G_D\{c}; no removability at c is used. If c∈∂D, c is already excluded from the open exterior, so (17) is again legitimate. All comparisons use U_D only where its actual physical solution is defined. The value of the mathematical continuation Ũ_B inside the ball, wherever outside c, is permitted by P1 and makes no assertion about a physical field inside either material.

Write M=∂D and let ν be the unit normal from D into its exterior. Smooth-boundary regularity makes U_D smooth up to the exterior side of M; set

    q_D=∂_ν U_D on M.

For each x∈M\{c}, choose a sufficiently small neighborhood avoiding c in which the one-sided embedded wall separates material and exterior. Equation (17) holds on its fluid side. Taking the smooth exterior limits of the field and its first derivatives, and using the analyticity of Ũ_B across this local wall, yields

    Ũ_B(x)=0,    ∇Ũ_B(x)=q_D(x)ν(x).                       (18)

The second identity includes the zero tangential derivatives of the Dirichlet trace. It does not assume that the two obstacles share a local fluid collar or that x lies outside the reference ball.

## 4. Actual Neumann regular points are dense on the entire wall

The continuous function q_D cannot vanish identically on any nonempty relatively open patch of M. Suppose it did. Choose a small coordinate ball meeting only that smooth wall patch, in which the two sides are material and exterior. Extend the actual U_D from the exterior side by zero to the material side, calling the resulting locally integrable function w. For every compactly supported smooth test function φ in this ball, Green's formula computes the distribution (Δ+k²)w. Its possible interface terms are U_D times a normal derivative of φ and φ times the normal derivative of U_D. Both vanish since U_D=0 and q_D=0 on this patch. Hence (Δ+k²)w=0 distributionally in the whole ball.

Interior elliptic regularity makes w smooth. The function w(x)exp(ks) is harmonic in the extra real variable s together with x, and hence real analytic; thus w is real analytic. It vanishes on the nonempty open material side, so it vanishes throughout a smaller connected ball. Consequently U_D vanishes on a nonempty open subset of its connected exterior G_D; analyticity and continuation imply U_D≡0 on G_D. But in the far region U_D=p+s_D with |p|=1 and s_D=O(1/|x|), which precludes this. The contradiction proves the density assertion.

This proof used the actual physical U_D, not a potentially singular value of Ũ_B. It applies unchanged to a patch containing c if c∈M. Define L_d=c+R d. A two-dimensional embedded smooth surface has no nonempty relatively open patch contained in a line; its coordinate parametrization has rank two. Thus M∩L_d is closed with empty relative interior. Both {q_D≠0} and M\L_d are relatively open dense sets, so

    P={x∈M:q_D(x)≠0 and x∉L_d}                              (19)

is relatively open and dense in all of M. In particular P is nonempty, every point of P differs from c, and no claim is made that q_D is nonzero everywhere.

## 5. Every point of P supplies the precise common germ

Fix x_0∈P. Shrink its wall neighborhood so that it avoids the axis and c and has q_D≠0. Let X(x)=d×(x-c), the infinitesimal rotation about L_d. Axisymmetry of Ũ_B and (18) imply on this neighborhood

    0=XŨ_B=q_D X·ν,
    hence X·ν=0.                                           (20)

Thus X is a nonzero smooth tangent field on this wall neighborhood. Its local intrinsic integral curves agree with ambient rotations by ODE uniqueness, for the short times for which they remain in the neighborhood. Global rotational symmetry of D is unnecessary.

Use dimensionless cylindrical coordinates (ρ,z,φ) centered at c, with axial coordinate z=k(x-c)·d and ρ=k times the distance from L_d. At x_0, ρ>0. The ambient rotation field is the nonzero φ-direction. Since it lies in the tangent plane of M, φ restricted to M has nonzero differential. Therefore a local level set φ=φ_0 cuts M transversely in a regular smooth meridian arc through x_0. This step uses neither a spherical parametrization of M nor a radius graph.

On that half-plane define u(ρ,z)=exp(−ik d·c)Ũ_B(x). It is complex real analytic, and u=W_A(t,μ), where t=√(ρ²+z²)>0 and μ=z/t. Equation (18) and (20) show that at x_0 its meridian gradient equals a nonzero complex scalar α times a nonzero real meridian normal vector: explicitly the dimensionless gradient has scalar exp(−ik d·c)q_D/k. Choose a constant phase θ with exp(−iθ)α positive real. Then

    f(ρ,z)=Re(exp(−iθ)u(ρ,z))

is real analytic and has nonzero gradient at x_0. The real analytic implicit function theorem makes {f=0} a regular analytic curve near x_0. The smooth meridian wall arc is contained in this curve, because u=0 on the wall. Both are regular one-dimensional curves. Project onto a coordinate having nonzero derivative along their common tangent at x_0; both curves are locally graphs over intervals in that coordinate, and the uniqueness in the implicit function theorem forces the smooth graph to equal the analytic graph on a smaller interval. Thus this actual wall arc is a relatively open analytic subarc. No claim about global analyticity of M has been made.

Parametrize it real analytically by s near 0, with nonzero velocity and x(0)=x_0. The coordinate map

    (ρ,z)↦(t,μ)=(√(ρ²+z²),z/√(ρ²+z²))

has Jacobian ρ/t²≠0. Its image along the arc is therefore a nonconstant real analytic curve (t(s),μ(s)); it extends holomorphically to a small complex s-disk, with t remaining nonzero. For real s, both W_A and W_A^sharp vanish along it, by u=0 and the real-conjugation property (4). The one-variable identity theorem gives both vanishing identities on the complex disk. This is exactly the nonconstant common germ in P2, with

    t(0)=k|x_0-c|>0.

No assumption that μ is a parameter, t is a single-valued function of μ, or a radial zero is simple enters this construction. Apply P2 to obtain

    |x_0-c|=a for every x_0∈P.                              (21)

## 6. Dense wall conclusion, full sphere, and full material

The distance function is continuous and P is dense in M. Equation (21) therefore implies

    M⊂S_a(c)={x:|x-c|=a}.                                  (22)

If c were on M, take a sequence from P approaching c. Equation (21) would give a=0, contrary to a>0. This excludes the center-on-wall case as a consequence, without ever taking a trace of Ũ_B at c.

The nonempty full boundary M is a compact embedded smooth two-manifold without boundary. Differentiating (22) gives T_xM⊂T_xS_a(c). Both tangent spaces have dimension two, so the derivative of the inclusion M→S_a(c) is an isomorphism at every point. The inverse function theorem makes its image open in the sphere; compactness makes the image closed. It is nonempty, and S_a(c) is connected, hence

    ∂D=M=S_a(c).                                           (23)

Finally D is open and disjoint from its boundary. The two connected components of R³\S_a(c) are B_a(c) and {x:|x-c|>a}. On each component, D has no relative boundary, so its intersection with that component is both open and closed and is therefore either empty or the entire component. Boundedness excludes the unbounded component; nonemptiness forces the bounded component to be included. Thus D=B_a(c). In particular equality also forces c∈D after the conclusion, rather than assuming it beforehand.

## 7. Dependencies, limitations and reproduction

The only nonlocal carrying mathematics is the exact supplied C138 §§1–9 and the stated C059 response material; the preceding reconstruction exposes the entire interface and its range. Basic holomorphic and subharmonic theory, smooth implicit functions, distributional Green identities, constant-coefficient elliptic regularity and outgoing spherical-harmonic uniqueness are used in the precise forms spelled out here and in DEPENDENCIES.md. No external research-paper theorem or novelty assertion is an omitted premise.

The author audit found no first unsupported mathematical implication in this connected proof. That is an author finding, not an independent verdict. The first open validation arrow at freeze is: this exact full B_all packet, together with its carrying predecessor texts, receives the coordinator-dispatched independent native review. No verified blueprint, general N/X/CB conclusion, center removability assertion, numerical certificate or formal proof is claimed.

To reproduce, compare source bytes to SOURCE_CHECK_001.json; read §§1–2 against complete C138 §§1–9 and C059 §§1–2,6; then check §§3–6 for the arbitrary-position physical closure. The coordinator must provide the full predecessor texts inline in the independent review request. File hashes identify the object under review and are not mathematical evidence by themselves.

# theorem B_all

## statement

For every k>0, d∈S², a>0 and c∈R³, and every nonempty bounded path-connected open material D whose full boundary is compact, embedded, one-sided C∞ and connected and whose own exterior R³\closure(D) is connected, consider ordinary three-dimensional sound-soft scattering with the same coefficient-one incident plane p(x)=exp(ik d·x). Equality of the complete complex far-field patterns of D and B_a(c) on S² at this one k and d implies D=B_a(c). No relative-position or center-location assumption is imposed; all original physical conditions of the stipulated CB class remain in force. The competitor is an arbitrary member of that class, not an a priori ball. No general N/X/CB assertion is made.

The original complete fixed input is included verbatim below for exact task binding; operational historical text is not executed by this author proof.

````text
# C139 — 球对任意合法 CB 竞争障碍的单入射可识别性

状态 PREPARED。固定任务发布不启动本机。用户把启动语派发给本地执行端后，授权执行一次 C139；不恢复 C138 或 Pharos，不自动开启 C140。

## 1. 唯一目标与范围

一般 CB 唯一性仍是终极目标。本轮只补足和核验 C138 已有机制可能支持的更广范围：

    对任意 k>0、d∈S²、a>0、c∈R³，及任意合法光滑 CB 障碍 D，
    F_D(·;d,k)=F_{B_a(c)}(·;d,k)  =>  D=B_a(c)。        (B_all)

D 非空有界、材料路径连通；完整边界紧致、嵌入、单侧 C∞ 且连通；自身外域 G_D=R³\closure(D) 连通。保留原仓库其余物理条件。入射始终是系数一的 p(x)=exp(ik d·x)，只用这一频率、这一方向的完整复远场。

不假设 c∈D；允许 c 在材料内、流体内或原边界上。不假设 D 与球嵌套、相交、分离或接触中的任何一种关系；不假设 D 球形、解析、凸、星形、近球、无共振或简单谱。只要求竞争者属于上述原 CB 类。

成功得到的是“其中一件原障碍为球时，对全部 CB 竞争者的唯一性”，不是两件任意非球形障碍的一般 CB 唯一性。不得用“球类可识别”模糊成竞争者也预先被假设为球。

## 2. 固定前件与准确接受状态

仓库：ddd99-debug/single-far-field-root。
C138 数学固定提交：da9c4f9a6f8d3da072ef7416aa756a0926451809。
前缀 R138：

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_138/activations/20261015T045235Z/publication/archives/final_002/files/math/

读取 R138/PROOF_PACKET_002.md、DEPENDENCIES_PACKET_002.md、ACCEPTANCE.json、review_002/ACTUAL_RESPONSE.json；请求/返回/文件绑定从同目录及父级 MANIFEST.json 恢复。实际接受范围仍是旧 T_sph（c∈D 且 closure(D) 严格在球内），不得先修改旧接受记录以包含 B_all。

本轮承重前件是完整证明中 §§1–9 已经给出的球场去中心延拓与共同零曲线半径律，不是旧 T_sph 最后一句结论。须核实这些中间结论本身只要求初始实半径 b>0，并不使用 b<A 或 c∈D。§§10–11 的物理入口需要按本轮新几何重新证明。

新非作者验证工作区必须实际获得所用 C138 正文和依赖，登记 SHA-256、原 commit/path 和本地路径。不要重复 C138 第二审查中“历史文件不在工作区却声称认证历史哈希”的潜在歧义。C059 的历史元数据不与数学复核混算；如直接继承其公式，按 C138 的来源绑定取得原文；若将公式自含重建，明确记录。

CANDIDATE.md 是网页側提出的待核候选证明及来源表，不是新接受事实。发现缺口就修正或保留准确断点，不以任务要求为理由采信结论。C138 末尾复制的旧四小时启动文字仅是历史任务绑定，不作为本轮指令执行。

## 3. 要完成的证明链

按候选稿完整核实以下四步，可以选更短的正确实现：

1. 同远场 => U_D=U_B~ 在 G_D\{c}。先证明三维连通开集去一个点仍路径连通；区分实际场 U_D 与球场的数学延拓 U_B~。不要求球心奇点可去，不穿过 D 延拓 U_D。
2. 对每个离轴、非中心且实际 q_D≠0 的壁点，从球场局部旋转不变性得到旋转场切于壁面；经正规子午弧、实解析隐函数和复化，产生 W_A、W_A^sharp 的非恒定共同零曲线 germ。
3. C138 的正实半径律使上述每个点满足 |x-c|=a。通过正规点稠密和连续性推广到整张边界，特别处理 c∈∂D 与 q_D 的临界零点。
4. 从 ∂D⊂S_a(c) 推出 ∂D=S_a(c)，再由非空、有界、单侧完整边界得到 D=B_a(c)。不能从“存在一个球面壁片”直接跳到整壁相等。

本轮不要求先全局证明 D 轴对称；局部旋转切向已够用。不得在球心不属于材料时直接沿用旧“G_D 内处处是球场定义域”说法。不能将非恒定参数误当作 μ 必须是参数、t 必须是 μ 的单值函数。

## 4. 独立核验重点

冻结一份完整新陈述、连贯证明与依赖后，通过现有真实 Rethlas 原生独立上下文提交完整对象。仅一个提交在途。审查至少重建：

- 去点外域连通及唯一延拓的精确域；c 在三种位置时均合法；
- 球场相等给出的外侧迹和法向是否足够，是否偷用了材料内物理延拓；
- q_D 非零点稠密的局部零延拓证明；离轴正规点仍稠密；
- 局部旋转流/横截子午弧/解析零弧/全纯 germ 的每一接口；
- C138 §§3–9 的正半径律无嵌套前提，保留中心端点、无限全局分支及完整模态；
- 稠密点结论到整壁，以及开闭性到整个球和整个材料的末步。

可复用未变的前件，不为每个小引理安排两份整包冷审；但不能只让审查者看旧 correct 标签。记录作者稿接触情况，不称操作系统级盲审。若发现 C138 承重引理中的疑点，冻结最小问题与证据，C139 记 CHECKPOINT；没有授权撤销或改写旧事实图。

有完整修订可针对真实问题再提交；拒绝、修复前版本和最终绑定均保留。correct 只对应实际冻结版本，未返回记 pending/interrupted；不把无回执当数学错误。RETHLAS_VERIFIED、Lean、人工终审及 root 最终裁决分开记录。

## 5. 角色、时限与本机工具

RH_MODE=RETHLAS_ONLY；HISTORY_VISIBILITY=V2_FULL_HISTORY，按实际依赖分工读取。一个主作者及一个独立原生验证者为主，最多三个同时活动模型角色，包含协调器、helper、verifier 和 Horizon。最多一个原生验证请求在途。不启动 Pharos。

这是短程范围闭合，不另开非球形场探索。上限90分钟，从首次本地处理本启动授权（含准备、阅读和上传）起登记唯一T0，T_stop=T0+5400秒。约30–35分钟汇总准确证明接口，成熟整稿即送审；不等待统一时点。约60分钟优先冻结修订和交付，到点停止全部模型研究与审查。完成可提前收束，不以时间、额度或fact_id数量为目标。

先核对 C139 和本机活动状态：同轮 active 沿用已有T0，已结束不重启，有后继不回退，其他任务冲突先报告。使用现有已授权账号/后端，不购额、不自动溢出付费API、不升级重装。

本机已有 Archon Horizon。若非形式证明已完成且语义冻结，可以在现有权限允许和剩余时限内调用；本轮不把库开发或完整复分析形式化设为门槛。形式化去点连通等辅助引理不等于整个球可识别性已形式化。保存构建/公理审计，不使用 sorry/admit 或目标等价黑箱；权限不允许就记录，不绕过。

## 6. 定向历史比较与完成后的决策

在不拖延数学闭合的前提下做一次有界的原始文献/旧库对照（建议不超过15分钟，计入本轮时限）。比较准确量词：单个固定实频率与方向、完整复远场、三维声软、参考障碍为球但竞争者任意CB。球半径恢复、竞争者先验为球、共振区小频率、多次照射、仅模数据的特殊结果不能自动视为同一命题。取得原始定理全文才声称覆盖；访问不到则标未核实，不从未搜到推断世界首次。不把文献新颖性作为数学正确性的前提。

若 B_all 完成，在 NEXT_DECISION.md 只做后续评估：哪些步骤特属于球（单点外的全局延拓、轴对称、两相位增长律、正半径分类），哪个非球形子类可能有一个可明确检查的替代接口。最多选一个有依据的下一命题，并列首个未证箭头；没有依据则写明，不编造“直接推广”。本轮不启动这些推导、不自动C140。

用户后续贴回新结果时，网页协调者默认读取评估并给下一轮任务，无需用户重复“制定下一轮”；这不是无限本地续跑、恢复旧Goal或跨轮额度授权。

## 7. 交付、上传和停止

成果先保存为一个完整可复核对象：STATEMENT.md、PROOF.md、DEPENDENCIES.md、REVIEW_REQUEST/RESPONSE与绑定、RESULT.md、SCOPE_DELTA.md、NEXT_DECISION.md、STATE_DELTA.json、DEPENDENCY_GRAPH.mmd。旧C138正文只按固定链接复用；给验证者的本地副本登记来源。SCOPE_DELTA逐项对照去掉的两项几何前提及仍保留的CB条件。

沿 Rethlas continuation_138 接续到 continuation_139 的新activation，写独立 author/* 分支。成熟数学交付与终场均增量上传私有 GitHub，固定 commit/path 并逐路径回读，生成全对象索引及 SHA-256。回复必须给完整证明、范围、真实验证与回读链接，不仅本机路径。不把归档成功当数学验收。网页任务单独 root/* 分支，不改旧归档、main、C064、原分叉、canonical/control、PR91。

启动时准备不依赖剩余额度的保存/停止/最小归档流程。到点、用户停止或更早真实硬限额时，停止本轮所有模型活动与待返请求；记录取消可见性。旧Goal只读确认paused，旧定时任务暂停或不存在均不重建。停止与上传独立处理，失败单独记录。截止后只允许非模型工具处理已有字节，不继续模型写总结，不自动C140。

本轮最高完成标准：完整 B_all 新范围证明获得准确绑定的独立原生 correct，并已固定归档。若只有范围草图、条件性推论或证据未返，准确CHECKPOINT，不扩大旧C138接受范围。

````

## proof

Assume the far fields are equal. Section 3 compares the actual competitor field with the ball's mathematical continuation precisely on the connected punctured own exterior. Section 4 supplies a dense set of actual nonzero-Neumann off-axis wall points. At every such point Section 5 supplies the nonconstant common holomorphic germ, and the fully scoped positive-radius law of Sections 1–2 forces its radius to be a. Section 6 extends that conclusion to the entire boundary and then to the entire material, obtaining D=B_a(c). All k,d,a,c,D above were arbitrary. This completes the author candidate for B_all, pending the independent review of the exact frozen packet.


# Supporting original proof sphere-data-isolation-at-arbitrary-frequency.md

# An open region of single-realizer data around every sphere at every frequency

## Statement

Let \(S=B_a(c)\) be any sphere, with no restriction on \(ka\). All obstacle realizers in this statement obey the original three-dimensional smooth CB hypotheses, allow arbitrary topology, and use exactly one prescribed coefficient-one plane and its complete complex scattered far field. Write \(F^S_{k,d}\) for the sphere column in the convention \(s=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). For a measured column \(F\), put \(f_{\ell m}=(e^{ikc\cdot\theta}F(\theta))_{\ell m}\) in area-orthonormal spherical harmonics. Use the extended-valued observable
\[
 N_{\rho,k,c}(F)^2={k^2\over16\pi^2}\sum_{\ell,m}
                   |h_\ell^{(1)}(k\rho)|^2\,|f_{\ell m}|^2 .        \tag{1}
\]
This is the squared angular \(L^2\) norm of the outward spherical expansion at radius \(\rho\), whenever finite.

Fix any band \(0<k_-\le k\le k_+<\infty\). There exists a radius \(0<\rho<a\) such that for **each** finite \(M\) there is some \(\varepsilon>0\) with the following property, uniformly in the band and all \(d\in S^2\):
\[
  \|F-F^S_{k,d}\|_{L^2(S^2)}<\varepsilon,\qquad
                    N_{\rho,k,c}(F)\le M
      \ \Longrightarrow\ F\text{ has at most one original realizer}.       \tag{2}
\]
One may use **any** \(0<\rho<a\) with \(4\pi k_+\rho<c_{\rm cap}\), where \(c_{\rm cap}>0\) is the universal constant in [the small-capacity single-obstacle theorem](absolute-capacity-singleton.md), in the \(\int|\nabla v|^2\) convention. In particular a neighborhood of the sphere column in the norm (1) contains only data with at most one realizer. In the weaker ordinary \(L^2\) topology, every sequence of distinct-pair data tending to sphere data must instead have \(N_{\rho,k,c}\to\infty\). Neither candidate is assumed close to a sphere, in any shape class, or confined to a prescribed housing.

There are actual nonsymmetric single-realizer obstacles in these regions for spheres of arbitrary wavelength size. For any fixed finite-dimensional space of real spherical polynomials \(P\), all sufficiently small radial perturbations \(r=a(1+P(n))\) about \(c\) are uniquely determined against **all** original smooth CB competitors at all the indicated experiments. The permitted coefficient size depends on the space, radius and band. An infinite-dimensional sufficient version is smallness on a sufficiently wide fixed complex rotation neighborhood of the real sphere (specified in the proof). No data at any other incident direction or frequency enter the uniqueness assertion for any one experiment. General unrestricted data remain open.

## Proof

**Direct consequences of the single column.** Argue by contradiction in (2), along \(k_j\to k>0,d_j\to d\) after extraction, and with two distinct original matching bodies at each data set \(F_j\to F^S_{k,d}\) in ordinary \(L^2\) (sphere forward continuity is used here). In centered coordinates let
\[
 V_j(c+rn)=e^{ik_jd_j\cdot(c+rn)}
      +{k_j\over4\pi}\sum_{\ell,m}i^{\ell+1}
           f_{j,\ell m} h_\ell^{(1)}(k_jr)Y_{\ell m}(n).
\]
For \(r>\rho\) these are freely defined homogeneous Helmholtz fields, with the measured germs at infinity. Bound (1) gives local \(C^m\) convergence for every fixed \(m\), to the analogous physical sphere continuation \(V\). Indeed each fixed coefficient converges; on \(\rho<r_0\le r\le r_1\) the large-degree spherical Hankel ratio to its value at \(\rho\) is bounded by \(C(\rho/r)^{\ell+1}\) uniformly in \(k\) in the compact band. Fixed angular and radial derivatives cost polynomial factors in \(\ell\) on smaller annuli. This follows from the fixed-argument large-order Hankel expansion and the derivative recurrence. Cauchy–Schwarz with the exponentially decaying tail proves the convergence. The same estimates give uniform Cauchy data on a fixed larger sphere. The outgoing exterior ball representation gives a uniform \(O(1/r)\) bound for the scattered parts at large radius. Thus \(|V_j|\ge1/2\) there for all large \(j\). Both original bodies lie in a common bounded housing: otherwise their farthest wall point from \(c\), beyond this radius, can be approached along an exterior ray where the actual total equals \(V_j\); its true Dirichlet trace contradicts the bound. For each individual body the equality with \(V_j\) holds precisely where needed below by Rellich and continuation from infinity.

**Geometry of the limiting field.** The sphere input is the actual physical sheet theorem C139 (full proof fa0f19f0edd7bb0c12aa9c95128b6c926b7b0b87; see also C142 c466ae4eac3653b03fb737d5d8f8d77c54ec2354, §9.3). The total \(V\) continues real analytically to \(r>0\). Its only two-dimensional real analytic zero patches there are portions of \(r=a\). The local common-zero complexification and ruling lemma in those proofs applies to any regular real analytic zero sheet, using the conormal solely because a nonzero complex gradient annihilating the real tangent plane is a scalar times a real normal. The angular regular zeros off the exceptional coordinate curves produce complete zero spheres; no second complete zero sphere exists by their radial coefficient argument. A two-dimensional zero stratum with vanishing gradient throughout a patch is impossible by the Cauchy uniqueness theorem. Therefore the zero set in \(r\ne a,\ r>0\) is locally real analytic of dimension at most one. On \(r=a\) the exceptional set where the true normal derivative vanishes has dimension at most one as well: the derivative is real analytic and cannot vanish on an open patch by the same Cauchy uniqueness. Let \(Z\) be the union of these sets restricted to \(r>\rho\). It is polar there: real analytic stratification gives a countable union of smooth arcs and points, which have zero Newtonian capacity in three dimensions. In each of the two connected shells \(r>a\) and \(\rho<r<a\), the nonzero locus of \(V\) is path connected. Polygonal paths on finitely many balls can avoid a relatively closed countable union of smooth arcs by small generic choices of their vertices (the cone over any arc from a fixed point off it has volume zero).

Write \(C_{ij}\) for the two closed physical materials and \(P_{ij}\) for the unbounded component of \(\mathbb R^3\setminus(C_{ij}\cup\overline{B_\rho(c)})\). Its actual field equals \(V_j\) on \(P_{ij}\). In \(r>\rho\), any boundary point of this component is on the actual smooth wall and has \(V_j=0\) by continuity. It follows that any connected open set in \(r>\rho\) on which \(V_j\ne0\) and which meets \(P_{ij}\) lies entirely in it. In particular, on each compact path in the exterior nonzero locus of \(V\) coming from an outer nonzero point in the common distant fluid, \(V_j\) is bounded away from zero in a fixed small tube for large \(j\). Every fixed exterior point where \(V\ne0\) thus has a neighborhood lying in both \(P_{ij}\) for large \(j\).

**At least one realizer reaches the interior nonzero locus.** Choose one regular point on the sphere, where the complex conormal does not vanish. In a small real coordinate cylinder about it choose a constant phase so the radial derivative of the corresponding real quadrature of \(V\) is positive on the cylinder. Choose the cylinder with fixed top and bottom at nearby radii above and below \(a\); the quadrature has strictly opposite signs there. The same properties hold for \(V_j\) for large \(j\). Its quadrature has exactly one smooth real zero graph across the cylinder, dividing it into a connected top region and a connected bottom region. The complete complex field is nonzero off this graph. An exterior seed point near the top is eventually in both \(P_{ij}\), so the whole top region is in both. For a given side, if the bottom region is not accessible in \(P_{ij}\), the whole intervening graph is in its physical wall: any graph point in its open fluid would have a small ball, away from the cutoff \(r=\rho\), joining the accessible top to the bottom; any graph point in the interior material is impossible because of the fluid directly above. If neither bottom were accessible, the original walls would consequently contain the very same open smooth graph, exposed to their common unbounded fluid. Indeed the open upper region is joined to infinity in the *joint* fluid by the same outside nonzero tube for both. The C030/C033 exposed-common-wall theorem for original distinct CB matching pairs excludes this. Alternatively one can see joint accessibility along the exterior path used above and use the exact historical common-patch conclusion. Thus for each \(j\) at least one side has its entire bottom region in \(P_{ij}\). Extract a subsequence with this same index \(i\). A fixed point just below the sphere belongs to that bottom region and is nonzero for \(V\).

Path connectivity of the inner nonzero locus now propagates membership in this same \(P_{ij}\) to a neighborhood of *every* fixed inner point where \(V\ne0,\ r>\rho\), just as in the exterior. At any regular sphere point, choose another small cylinder with the quadrature sign and graph property above. Its fixed top and bottom seed points now both belong to \(P_{ij}\) for all large \(j\). Hence the two open portions of the cylinder off the graph are entirely in \(P_{ij}\). No actual material of side \(i\) can meet a smaller cylinder, since the closed material is the closure of its open interior and a graph has empty interior. This clearing argument uses independent paths inside and outside; it does not assume that \(V_j\) itself vanishes identically on that zero graph.

**Capacity contradiction.** On a further subsequence the nonempty material compacts of side \(i\) converge in Hausdorff distance to a compact \(K\) in the common housing. The preceding neighborhoods at every fixed point outside \(\overline{B_\rho(c)}\cup Z\) show
\[
                K\subset\overline{B_\rho(c)}\cup Z.
\]
The countably covered polar set \(Z\) contributes zero capacity, including its exceptional curves on the actual sphere. Outer regularity and monotonicity of Newtonian capacity with compact Hausdorff limits give
\(\limsup_j\operatorname{cap}_N(C_{ij})\le \operatorname{cap}_N(K)\le4\pi\rho\).
The original [absolute capacity theorem](absolute-capacity-singleton.md) gives uniqueness against *all* original competitors when \(k_j\operatorname{cap}_N(C_{ij})<c_{\rm cap}\), which now holds for large \(j\). This contradicts the two distinct realizers and proves (2).

For a sphere column the continued field is smooth at every fixed positive radius and its norm in (1) is finite. The norm (1) also controls the ordinary \(L^2\) norm for fixed parameters, since the smallest modulus of the spherical Hankel multipliers at the given positive argument is strictly positive. This yields the asserted open neighborhood. Conversely a bounded subsequence of (1) for nonunique data ordinarily converging to sphere data would violate (2).

**Admissible actual perturbations for arbitrary \(ka\).** For details of the complex rotation estimate used here see [the angular spectrum calculation](resume-sommerfeld-angular-wall-recovery-09.md), section “Evaluation of the sum and physical data that pass it.” Only its continuation mechanism is needed; we give the argument for arbitrary positive \(ka\). Work about the center, take \(r_0=2a\) and an outer truncating sphere of radius \(3a\). Pull the varying Dirichlet problem to the annulus \(a<r<3a\) by \(r\mapsto r+a\chi(r)P(\omega)\) with \(\chi=1\) near \(a\), zero near \(2a\) and beyond. At \(P=0\) the variational problem with the exact outgoing DtN condition is uniquely solvable for every real \(k>0\). Its bounded inverse is uniform on the compact \(k\) band by norm continuity. For complex small \(C^1\) values of \(P\) the pullback form with the Jacobian and inverse derivatives extended holomorphically is a small perturbation of this bounded inverse (the second trial/test derivative uses the holomorphically continued real coefficient matrix, not a conjugated complex Jacobian). The true scattered Dirichlet value is the negative incident trace at the deformed inner wall, holomorphic in these parameters. For a complex incident direction in a fixed compact part of the unit complex quadric its norms remain bounded. Lifting that trace on a fixed collar or solving for the total gives a uniformly bounded holomorphic solution in the pulled-back annulus. Near \(r_0\) the PDE is unchanged, so interior elliptic regularity allows point evaluation there and bounds it uniformly by the variational norm, for each \(k\) in the band. This construction is used at complex parameter values only to estimate real physical traces.

Let \(R_t\) be any rotation about a real unit axis continued to complex angle \(t\). On real \(t\), evaluating the actual trace at \(r_0 R_t\omega\) equals the reference-angle trace of the problem with rotated graph \(P(R_t\cdot)\) and rotated incident direction \(R_{-t}d\), with the original center phase retained. If \(P\) is small in the supremum over real axes and \(|\Im t|\le\sigma\) of \(\|P(R_t\cdot)\|_{C^1(S^2)}\) and analytic in these rotations, the same equality provides holomorphic continuation and a uniform bound for the angular traces throughout the strip. Any finite-dimensional spherical polynomial space has that property for sufficiently small coefficients, for every prescribed finite \(\sigma\). One may equivalently use bounded holomorphic shapes on a complex neighborhood containing all these rotated spheres together with sufficient margin for one angular derivative.

To see the spectral tail, fix a pole \(n\) and average the trace \(f\) over the great-circle meridians \(R_t n\) with uniform longitude, rotating about all tangent axes. The resulting even \(2\pi\)-periodic function is uniformly bounded and holomorphic in \(|\Im t|<\sigma\). Its cosine-series tail above degree \(\ell-1\) is \(O(e^{-\sigma'\ell})\) for any \(0<\sigma'<\sigma\). Thus the averaged function as a function of \(u=\cos t\) is approximated uniformly on \([-1,1]\) by a polynomial of degree at most \(\ell-1\) to that error. Orthogonality of the Legendre polynomial \(P_\ell(u)\), \(|P_\ell|\le1\), and the spherical addition theorem bound the degree-\(\ell\) projection of \(f\) at every pole by \(C(2\ell+1)e^{-\sigma'\ell}\). Here \(f\) is the scattered trace at \(r_0\). The exact outgoing spherical radial factor taking that projection to \(\rho\) is \(h_\ell^{(1)}(k\rho)/h_\ell^{(1)}(kr_0)\), of size at most \(C(r_0/\rho)^{\ell+1}\) uniformly on the band. Choose \(\sigma>\sigma'>\log(r_0/\rho)\). The true columns of all such sufficiently small analytic perturbations then have a uniform finite bound (1). On the real domain their far fields converge ordinarily to the reference sphere data with the deformation norm tending to zero, uniformly in the band and in \(d\), by the same real variational problem and compactness. Equation (2) gives the advertised all-competitor identification.


# Supporting original proof 2026-12-02-inner-compactness-enclosure-dichotomy-and-escaping-beam-volume.md

# Limits of exactly matching double walls when only the inner body is compact

## Statement

Fix \(k>0\), \(d\in S^2\), and \(p(x)=\exp(ikd\cdot x)\). An original body is a bounded path-connected smooth solid with compact connected entire boundary and connected exterior, as in CB.md. Let \(A_j\Subset B_j\) be original bodies and let \(I_j\) be entire complex Helmholtz solutions. The sound-soft scattered fields of \(A_j\) and \(B_j\), for the same \(I_j\), have exactly equal complete complex far fields. Assume \(A_j\to A\) smoothly as original bodies, for example by smooth normal graphs over \(\partial A\) with their bounded material sides. Write \(U=U_A[p]\), \(G_A=\mathbb R^3\setminus\bar A\),
\[
  N_\infty=\text{unbounded component of }\{x\in G_A:U(x)\ne0\},
  \qquad T_A=G_A\setminus N_\infty,\qquad
  v_k=\frac{4\pi}{3}\left(\frac{\pi}{k}\right)^3 .
\]
All distances and volumes below are Euclidean. The assumptions on the illumination are stated separately in each case.

1. Suppose all \(\bar B_j\) lie in a compact set \(K\) contained in an open ball \(Q\), and \(I_j\to p\) in \(L^2(Q)\). Then
   \[
     2v_k\ \le\ \liminf_j|B_j\setminus\bar A_j|
          \ \le\ \limsup_j|B_j\setminus\bar A_j|
          \ \le\ |T_A\cap K|.                                             \tag{1}
   \]
   Also
   \[
      \limsup_j\operatorname{dist}(\bar A_j,\partial B_j)
                    \le\operatorname{dist}(\bar A,N_\infty).               \tag{2}
   \]
   In particular a limit \(A\) with connected physical nonzero set rules out the entire bounded construction. A single point of \(\partial A\) in \(\overline{N_\infty}\) rules out uniformly positive clearance in that construction. The exterior bodies need no uniform geometric regularity for (1) or (2).

2. Under the same bounded-housing hypotheses, assume \(\operatorname{dist}(\bar A_j,\partial B_j)\ge\delta>0\). Take any Hausdorff-convergent subsequence of the compact outer walls and call its limit \(M\). Then \(M\Subset G_A\). If
   \[
               (U(x),\nabla U(x))\ne(0,0)\qquad(x\in M),                  \tag{3}
   \]
   \(M\) is the compact connected real-analytic boundary of an original body \(B\), the outer walls on this subsequence converge smoothly to \(M\), \(A\Subset B\), and \(A,B\) give **exactly equal complete complex far fields for the prescribed single unit plane**. A sufficient condition for (3) is a uniform positive lower bound on the absolute values of the actual complex normal derivatives on the approximating outer walls. In particular failure to yield a smooth outer wall on a given Hausdorff subsequence requires at least one point of \(M\) where the full complex first jet vanishes. This statement applies to arbitrary genera and nonconvex solids.

3. Now assume \(I_j\to p\) in \(L^2_{\rm loc}(\mathbb R^3)\), with no common housing assumption on \(B_j\). On any subsequence on which \(\sup_{x\in B_j}|x|\to\infty\), every fixed centered closed ball is contained in \(B_j\) eventually. Thus, if \(|T_A|<2v_k\), every exactly matching sequence must exhaust space in this sense. The same conclusion holds if there is a uniform positive clearance and \(\operatorname{dist}(\bar A,N_\infty)=0\).

   There is a quantitative version for \(I_j=H\alpha_j=\int_{S^2}e^{ik\omega\cdot x}\,d\alpha_j(\omega)\), where \(\alpha_j\) are finite complex measures. Assume \(\alpha_j(S^2)\to1\) and both absolute moments
   \[
      s_j^\perp=\int_{S^2}|\omega-(\omega\cdot d)d|\,d|\alpha_j|,\qquad
      s_j^\parallel=\int_{S^2}(1-\omega\cdot d)\,d|\alpha_j|
   \]
   tend to zero. On every such escaping subsequence, all sufficiently large \(B_j\) contain the cylinder
   \[
      |x-(x\cdot d)d|<\frac1{16k s_j^\perp},\qquad
      |x\cdot d|<\frac1{16k s_j^\parallel}.                              \tag{4}
   \]
   A zero denominator means the corresponding extent is infinite and therefore prevents escape through such indices. If \(\|\alpha_j\|_{\rm TV}\le M_0\) and the supports lie in forward caps of half-angle \(\delta_j\downarrow0\), the required transverse radius and axial half-length are respectively at least \(c/(M_0 k\delta_j)\) and \(c/(M_0 k\delta_j^2)\). The required outer volume is at least \(c'/(M_0^3 k^3\delta_j^4)\), with absolute positive constants. The mass hypothesis remains in force.

4. Under \(I_j\to p\) in \(L^2_{\rm loc}(\mathbb R^3)\), even escape through **exact spherical** outer walls is impossible if their centers stay bounded. More generally take \(I_j=H\alpha_j\) with finite complex measures. Suppose \(R_j\to\infty\), the centers \(o_j\) stay bounded, and each point of the sphere \(S(o_j,R_j)\) is within distance \(\eta_j\) of \(\partial B_j\), where
   \[
                        R_j\eta_j(1+\|\alpha_j\|_{\rm TV})\to0.            \tag{5}
   \]
   Such a sequence is also impossible. The condition is one-sided in the distance from the comparison sphere. For exact spheres no bound on the growth of the entire incident fields at infinity is needed.

## Proof

**Convergence from the inner body.** Let \(u_j=I_j+w_j\) be the total field for \(A_j\). The functions \(I_j-p\) solve the Helmholtz equation. Interior estimates give smooth convergence on compact subsets of every open set on which the stated local \(L^2\) convergence holds. On any fixed housing ball compactly containing the inner solids this gives convergent Dirichlet data, with every derivative, after pullback to \(\partial A\). The usual exterior Dirichlet solution then gives \(w_j\to w_A[p]\) smoothly on compact subsets of \(G_A\) and convergence of the far fields in every smooth norm. One way to see this is to truncate outside the inner solids at a fixed sphere inside the calibration ball. Pull back by diffeomorphisms equal to the identity near the sphere and use its exact outgoing exterior Dirichlet-to-Neumann map. The pulled-back variational operators converge in norm \(H^1\to (H^1)^*\) on the subspace with zero inner trace. The limiting operator is invertible by exterior uniqueness and the Fredholm alternative, so the inverses converge as well. Subtracting smooth lifts of the inner data gives \(H^1\) convergence. Interior elliptic regularity gives convergence in all smooth norms on interior compact sets. The outgoing representation on a slightly larger, fixed sphere also gives this convergence on arbitrary compact exterior patches and
   \[
            |w_j(x)|+|\nabla w_j(x)|\le C/(1+|x|)
                       \quad\text{outside a fixed ball}.                   \tag{6}
   \]
   The second assertion concerns the scattered fields, whose entire exterior propagation is determined by their Cauchy data on the fixed sphere. To choose this sphere for an arbitrary calibration ball \(Q\), use its own center and a slightly smaller radius enclosing the compact housing. Relation (6) does not require \(\|\alpha_j\|_{\rm TV}\) to be uniformly bounded.

Rellich's lemma and connectedness of \(G_{B_j}\) give equality of the two total fields in \(G_{B_j}\). Strict nesting and continuity give \(u_j=0\) on the entire \(\partial B_j\), inside \(G_{A_j}\). The unit modulus of \(p\) and the outgoing decay give \(U\ne0\) outside a fixed ball, so \(N_\infty\) is well defined and \(T_A\) is bounded.

**Trapped volume and clearance.** A fixed point \(x\in N_\infty\cap K\) can be joined inside \(N_\infty\) to a point outside \(K\) by a compact path inside \(Q\). Indeed, start with a path to the unbounded region and stop it at its first hit on a sphere compactly contained in \(Q\) and enclosing \(K\). The minimum of \(|U|\) on the path is positive. The \(u_j\) converge uniformly there and hence the path meets no \(\partial B_j\) eventually. Its endpoint lies outside \(\bar B_j\), so \(x\) also lies outside \(\bar B_j\). Every fixed interior point of \(A\) lies inside \(A_j\) eventually. Integrating the resulting upper bound for the pointwise upper limit of \(\mathbf 1_{B_j\setminus\bar A_j}\) on \(K\), using that \(\partial A\) has measure zero, gives the upper bound in (1).

For any \(x\in N_\infty\), the preceding argument applies if \(x\in K\), and \(x\notin\bar B_j\) holds automatically if \(x\notin K\). For \(y\in\bar A\), choose \(y_j\in\bar A_j\) tending to \(y\). The segment from \(y_j\) to \(x\) must meet \(\partial B_j\). Taking the limiting upper bound and then the infimum over \(x,y\) proves (2).

No real phase multiple of \(U\) is real-valued on an open fluid ball. Such real-valuedness would extend through connected \(G_A\) by unique continuation of the missing quadrature, whereas evaluating \(p+O(|x|^{-1})\) along \(x=td\) arbitrarily far away gives every phase. Consequently for large \(j\) no real linear combination of the two quadratures of \(u_j\), with unit coefficient vector, vanishes identically in its own fluid. Otherwise extract a limiting real unit vector and pass to the limit on a fixed fluid ball in \(Q\). Unique continuation also gives independence on every nonempty open subset of that fluid. The real and imaginary parts on \(W_j=B_j\setminus\bar A_j\) are therefore independent, vanish on the whole boundary and are Dirichlet eigenfunctions at \(k^2\). Choose a nonzero real combination with integral zero over \(W_j\). Both its positive and its negative parts have nonzero \(L^2\) norm. Each belongs to \(H^1_0\) of its respective sign domain, by truncating at positive levels and using the zero trace on the smooth shell walls. Testing the eigenfunction equation on the signed parts gives Rayleigh quotient \(k^2\) for both. The Faber–Krahn inequality in dimension three gives volume at least \(v_k\) for each sign domain. This proves the lower bound in (1). If the nonzero set is connected then \(T_A\) is a zero set of a nonidentically vanishing real-analytic function, for instance \(|U|^2\), and has volume zero.

**Smooth recovery of a bounded outer wall.** The positive clearance, smooth inner convergence and uniform housing imply \(M\Subset G_A\cap Q\), with \(\operatorname{dist}(M,\bar A)\ge\delta\). The Hausdorff limit of nonempty connected compact sets is nonempty, compact and connected. For every \(x\in M\) choose \(x_j\in\partial B_j\) tending to \(x\). Smooth local convergence gives \(U(x)=0\). Equation (3) gives a real quadrature \(f\) with nonzero gradient at \(x\). In a small coordinate cylinder around \(x\), \(\{f=0\}\) is a single real-analytic graph over a disk. Choose its smaller concentric disks and its top and bottom so that \(f\) has fixed opposite signs on the two faces and its vertical derivative is bounded away from zero in the closed cylinder. The corresponding quadrature \(f_j\) of \(u_j\) then has exactly one smooth graph in this cylinder, converging to the graph of \(f\) in every smooth norm after restricting to a smaller disk.

Every point of \(\partial B_j\) in the open cylinder lies on this graph. The set of graph points belonging to \(\partial B_j\) is relatively closed and relatively open. Openness follows since two embedded surfaces of equal dimension, one locally contained in the other, agree locally by the inverse function theorem. The graph is connected and the chosen \(x_j\) intersect it for all sufficiently large \(j\). Thus the **whole graph** belongs to \(\partial B_j\). Hausdorff passage shows the same whole graph belongs to \(M\); every point of \(M\) in the smaller cylinder belongs to that graph by the limit equation. These neighborhoods prove that \(M\) is a compact connected embedded real-analytic surface without boundary. A finite cover and the local smooth graph convergence imply that, for large \(j\), the nearest-point projection makes \(\partial B_j\) a single global normal graph over \(M\), converging smoothly. In detail, Hausdorff convergence puts all of \(\partial B_j\) in a tubular neighborhood; any two points above the same base point of \(M\) would eventually lie in one of these smaller cylinders, in which the normal projection of the converging single graph is locally injective with a uniform inverse neighborhood. Surjectivity follows by compactness and openness of the projection on the connected \(M\).

Jordan–Brouwer separation gives a bounded inside \(B\) and connected unbounded outside. The sidedness of the convergent graphs identifies the inside as the limit of \(B_j\): exterior points far from the housing are outside all bodies, and a small ambient isotopy supported in the tubular neighborhood carries \(M\) onto \(\partial B_j\) and thus carries its bounded side onto \(B_j\). Smooth convergence of \(A_j\) and the clearance give \(A\Subset B\). The zero trace \(U|_M=0\) and the same incident and outgoing conditions identify \(U\) in \(G_B\) as the physical field of \(B\). Its complete far field agrees with that of \(A\). Finally \(\nabla u_j\) on \(\partial B_j\) is the complex scalar normal derivative times the real unit normal. A positive uniform lower bound there passes to \(|\nabla U|\) on \(M\), proving the sufficient condition and its contrapositive.

**Escape and the angular moments.** Fix any sufficiently large \(R\) with \(U\ne0\) on \(S_R=\partial B_R(0)\) and \(\bar A_j\subset B_R(0)\) for large \(j\). Local convergence gives no zeros of \(u_j\) on \(S_R\) for all sufficiently large \(j\). On a subsequence escaping in circumradius, \(B_j\) has a point outside \(S_R\) eventually. A material path from \(A_j\) to this point gives \(B_j\cap S_R\ne\varnothing\). Since \(S_R\) is connected and misses \(\partial B_j\), it lies entirely in \(B_j\). If a fluid point were inside \(S_R\), it could not reach infinity in the connected open \(G_{B_j}\). No boundary point can be inside the sphere either, since every boundary point has fluid points arbitrarily close. This proves \(\bar B_R(0)\subset B_j\). Apply this to every fixed sufficiently large \(R\). Under either extra hypothesis in part 3, (1) or (2) forbids every bounded subsequence, so the full sequence escapes.

For the angular version write \(x_\perp=x-(x\cdot d)d\). Factoring out \(p(x)\) and using \(|e^{it}-1|\le|t|\) yields
\[
  |I_j(x)-p(x)|\le|\alpha_j(S^2)-1|
           +k s_j^\perp |x_\perp|+k s_j^\parallel|x\cdot d| .             \tag{7}
\]
This implies local convergence and is \(<1/4\) on (4) for large \(j\). Take a fixed \(R\) so large that \(|w_j|<1/4\) outside \(B_R(0)\), by (6). The part of the cylinder (4) outside the closed ball is connected for large \(j\); every radial direction contains its segment of radii between \(R\) and \(2R\), and each other point can be joined to the sphere of radius \(3R/2\) along its ray. The whole connected set misses \(\partial B_j\) by (7), and it meets \(B_j\) since \(\bar B_{2R}(0)\subset B_j\) eventually. The portion inside the closed ball already lies in \(B_j\). This proves (4), including the infinite-extent interpretation. The cap estimates follow from \(s_j^\perp\le M_0\sin\delta_j\) for small \(\delta_j\), \(s_j^\parallel\le M_0(1-\cos\delta_j)\), and the cylinder volume formula.

**Large spherical walls.** Pass to a subsequence on which \(o_j\to o\) and \(e^{-2ikR_j}\to\tau\), \(|\tau|=1\). Use orthonormal complex spherical harmonics \(Y_{\ell m}\). The regular expansion of \(I_j\) about \(o_j\) has coefficients \(a_{j,\ell m}\) multiplying \(j_\ell(kr)Y_{\ell m}(\theta)\). For each fixed \(\ell,m\), convergence on a fixed ball about the moving centers yields
\[
    a_{j,\ell m}\longrightarrow
       a_{\ell m}=4\pi i^\ell e^{ikd\cdot o}\overline{Y_{\ell m}(d)}.
\]
For example, project onto that spherical harmonic at one fixed radius with \(j_\ell\ne0\). The scattered expansions outside a common large sphere about those centers have coefficients \(b_{j,\ell m}\) multiplying \(h_\ell^{(1)}(kr)Y_{\ell m}\), and each converges to \(b_{\ell m}\), the corresponding coefficient of \(w_A[p]\) about \(o\). This follows by the same projection at a fixed radius, using smooth scattered convergence and the nonvanishing of \(h_\ell^{(1)}\) on positive real arguments.

For exact spheres \(u_j(o_j+R_j\theta)=0\). Under (5), a segment of length at most \(\eta_j\) joins each sphere point to a wall point in the far fluid of \(A_j\), where \(u_j\) is smooth. The full gradient is bounded there by \(k\|\alpha_j\|_{\rm TV}+C/R_j\). Hence the trace on the sphere is uniformly \(o(1/R_j)\). Project it at each fixed \(\ell,m\) and use the fixed-order asymptotic \(h_\ell^{(1)}(z)\sim(-i)^{\ell+1}e^{iz}/z\). In both cases
\[
  b_{\ell m}=-\tfrac12 a_{\ell m}\bigl[1+(-1)^{\ell+1}\tau\bigr],
\]
since \(j_\ell=(h_\ell^{(1)}+\overline{h_\ell^{(1)}})/2\) on the positive axis. In the specified \(e^{ikr}/(4\pi r)\) convention the centered far-field coefficient is \(4\pi(-i)^{\ell+1}b_{\ell m}/k\). All these coefficients together are those of the distribution
\[
       \frac{8\pi^2 i}{k}e^{ikd\cdot o}
                   \bigl(\delta_d-\tau\delta_{-d}\bigr).
\]
Here \(Y_{\ell m}(-d)=(-1)^\ell Y_{\ell m}(d)\). The true centered far field is \(e^{ik\theta\cdot o}F_A(\theta)\), a smooth function. It cannot equal a distribution with two distinct nonzero atoms. This contradiction proves part 4.

The bounded recovery criterion isolates the remaining existence step. It requires actual exact matches calibrating throughout a housing of the inner body and the prospective second wall. The compact double-wall construction with calibration on a slit exterior does not supply that hypothesis. The unbounded estimates allow outer walls departing sufficiently from spheres, and they do not control families in which the inner body also escapes.


# Supporting original proof CB.md

# 三维固定单位平面波声软障碍的 CB 唯一性问题

任意预先固定实数 \(k>0\) 和方向 \(d\in S^2\)。唯一物理入射是系数严格为一的 \(p(x)=e^{ikd\cdot x}\)。

障碍 \(D\subset\mathbb R^3\) 是非空、有界、路径连通的开集。它的整个边界是一侧嵌入的紧致连通 \(C^\infty\) 曲面，自身的完整外域 \(G_D=\mathbb R^3\setminus\overline D\) 连通。允许一切符合这些条件的嵌入和拓扑。两个物体的共同流体可以有有界分支。

在整个 \(G_D\) 上取声软总场 \(U_D=p+s_D\)，满足 \((\Delta+k^2)U_D=0\) 和 \(U_D|_{\partial D}=0\)。散射场 \(s_D\) 满足出射 Sommerfeld 条件。固定远场约定
\[
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}),\qquad \theta\in S^2 .
\]

解决以下数学问题。证明对于每对这样的障碍，在所有观察方向上 \(F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)\) 推出 \(D_1=D_2\)，或构造满足上述全部条件、在同一预设入射下有完全相同复远场的两个不同障碍。若使用标准化频率和方向，须给出返回给定 \(k,d\) 的精确变换。两种结论都要求完整论证和独立的全链核验。
