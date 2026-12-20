# No nonpolar escape of a common zero divisor in a clear axial chart

## Statement

Use the one prescribed experiment in the measured radius theorem reproduced in Appendix A. The obstacle is nonempty, bounded, open and path connected, with a connected compact smooth embedded one-sided full boundary and connected full exterior. Its topology is arbitrary. Take \(k>0\), \(d\) real unit, \(p(X)=\exp(ikd\cdot X)\) with coefficient one, Sommerfeld radiation and complex far field \(F\) in the normalization \(\exp(ikr)F/(4\pi r)\). For a real orthonormal frame \(n,v_0,d\) use
\[
 w=n+i v_0,\quad B=\bar w/2,\quad w(u)=w+ud-u^2B/2,\quad
 X=\lambda^2 w(u)+aB,\qquad Z=d\cdot X=\lambda^2 u .
\]
Suppose the lines \(w(u)\cdot y=a\) miss the wall on a neighborhood of a closed nontrivial disk \(\bar D\) times \(|u|\le b_0\), with coherent leading square roots of \(2(a-w(u)\cdot y)\) as in Appendix A. On this chart consider the signed total fields \(e^{\pm ik Z}-A_\pm\) of that appendix, with both signs of the lifted variable \(\lambda\).

Over **each compact subset** of \(D\times\{0<|u|<b_0\}\), the common zero divisor of these fields is bounded in \(|\lambda|\). Isolated simultaneous zeros and lower-dimensional simultaneous loci that lie on no common hypersurface are not counted. The assertion does not settle escape solely toward zero tilt or address charts disjoint from the axial directions. No claim that a second real wall forces such an escape is made.

## Proof

Suppose there is an unbounded sequence over such a compact set. The measured radius theorem R2416 in Appendix A, and its nested fixed-axis, scale and count theorems R2413, R2410 and R2407 apply. We use their proofs as well. In particular one has a fixed transverse point \(o\), \(P=w\cdot o\notin D\), and a fixed holomorphic \(c(a)^2=2(a-P)\). The stronger coefficient condition referred to below as (515.1) means
\[
 (j!|f_{jm}|)^{1/j}\to 0
 \quad\text{on every sequence } j\to\infty,\quad |m|/j\to1 ,
 \qquad f=e^{ik\theta\cdot o}F .
\]
Appendix A says precisely that it fails under our assumption since \(L_*>0\). We show it must hold.

We give the local arguments of native author records 75-LOW1–2 and 75-ZM1–5 in sequence. In LOW1–2, ADJ3 denotes the scaled signed upper bounds of the fixed-axis theorem on \(v=\lambda/R,\ \zeta=R u\), on compact sets with \(v\ne0\). RIG2–3 denote the corresponding entire regular jump and angular estimates (2)–(3) there. In particular these inputs now hold at every scale \(R\to\infty\). Throughout, a polynomial or subharmonic estimate on compact subsets can be taken on a countable exhaustion with interior margins. In ZM1–5 we change from \(h=r/R\) to the inverse variable \(b=R/r\) when indicated. The operator identity used from LC1 in ZM2 follows directly from the spherical Laplacian. With \(T=W\partial_W\) it is
\[
 \Delta_{S^2}=-T^2-T-2s T\partial_s+\partial_s((1-s^2)\partial_s).
\]
Indeed in real angles \(W=\sqrt{1-s^2}e^{-i\varphi}\), the derivative at fixed azimuth is \(\partial_s-sT/(1-s^2)\) and \(\partial_\varphi^2=-T^2\). Substitution gives the formula and continuation gives the complex version.

### LOW1. Separating the markings


Under ADJ3 and RIG2–3 we can separate the two markings on the actual selected scales, to exponential accuracy on the whole trapped disk, without analytic continuation of a signed layer through the wall. Here and below the estimates refer to the actual subsequence. Translate by the real transverse o of RIG3. Put r²=(X−o)², r/R=h→c(a)v, ω=(X−o)/r. Use complex directions ω²=1 parametrized by s=d·ω and L=bar w·ω/R≠0, so w·ω=(1−s²)/(RL). For ε=±1 put g_+=−e^{ikθ·o}F(θ)/(4π), g_- the complex conjugate on the real sphere. Denote by g_{ε,n} their orthogonal degree n spherical harmonics, holomorphically extended. For a single integer sequence N_R=o(R), N_R→∞, define
   Q_ε(h,L,s)= Σ_{n≤N_R} g_{ε,n}(ω) B_{ε,n}(R h),
   B_{ε,n}(r)= Σ_{j=0}^n (ε i/(2k r))^j (n+j)!/[j!(n−j)!].
These are polynomials in 1/h and Laurent polynomials in L. On every compact set where h≠0, |s| bounded, W=RL has 1≤|W|≤C R they have modulus ≤ exp(o(R)). This holds also for any fixed lower cutoff |W|≥c_0>0. On compact parts of the signed layer chart (v,a,ζ) of ADJ3 we have
    r e^{-εik r} A_ε(X)=Q_ε(h,L,s)+O(exp(−δ R)),                     (1)
for some δ>0 depending on the compact part.

Proof. In the (v,a,ζ) variables h²=2v²(a−P)−(bar w·o)(a−P−v²ζ²/2)/R², and bar w·(X−o)=2R²v²−bar w·o. Thus the holomorphic root with h→c(a)v is well-defined on connected subproducts with margins for large R and changes sign under v↦−v, with L tending to 2v/c(a). In (h,L,s) the transformed regular jump J_ε equals, for a finite harmonic truncation of the measured density, exactly
   r^{-1} [ e^{εik r} Q_ε(h,L,s)− e^{-εik r} Q_ε(−h,−L,−s)] .        (2)
To verify constants and signs, from the signed layers the full jump is εik/(2π) times the sphere integral of g_ε(θ) exp(εik r θ·ω). For the constant the identity follows by sine integration. For a harmonic homogeneous polynomial H_n apply H_n(∂_Y)/(εik)^n to the constant case in Y=rω. Contracting derivatives with its trace-free coefficients gives H_n(Y)(r^{-1}∂_r)^n. Applying the latter to each exponential over r gives the two displayed terms. Indeed the radial multiplier of the positive-ε exponential satisfies B_{n+1}=B_n+(B_n'−(n+1)B_n/r)/(εik), verified by the sum, and the opposite exponential brings the parity (−1)^n from H_n(−ω). Continuation gives the identity for complex directions.

We give the cutoff estimates in detail. A normalized weight m harmonic costs ≤C^{n+1} max(1,|W|)^{|m|} for bounded s and |W|≥c0. To see this, its homogeneous extension on bounded complex triples costs ≤C^{n+1}, by the real addition identity followed by polarization (the real symmetric multilinear norm costs n^n/n! via the signed polarization sum). Evaluate first at W=1 and then use its single rotation weight, which only multiplies by W^{±m}. Also |B_{ε,n}|≤exp(C n²/R) when h stays on a compact annulus. The physical density bound gives |g_{ε,nm}|≤C_0^{n+1}/n!, by expanding its compact-source exponential on the real sphere. Thus for n≤αR with α small the normalized sum costs at most exp(Cα log(C/α) R+O(log R)). For αR≤n≤βR, the estimate of RIG3 costs an arbitrarily small exponential base in n times n!/(n+|m|)!, absorbing all angular and radial factors even by n!/(n+|m|)!≤1/|m|! and exp(CR). This includes both signs. Hence on every fixed such interval the sum costs exp(−M R) for every M after passing sufficiently far out.

For n>βR we bound the complete regular term rather than its two parts. The scalar radial multiplier in the sphere integral after removing H_n(ω) costs ≤C^{n+1}(C R)^n e^{C R}/n! by Taylor on real ω and orthogonality to lower degrees (take a unit normalized harmonic and a real direction where its modulus is at least 1/√(4π); the scalar is independent by the differentiation identity). After angular evaluation and multiplication by the density, the bound is e^{C R}(C'R/n)^{2n} times polynomial factors. Taking β sufficiently large gives any required exponential loss. By a diagonal choice of N_R between successively smaller fixed αR cutoffs, on a countable exhaustion of h annuli, bounds on s, and W ranges with margins, (2) differs from J_ε by exp(−M R) for each fixed M. On the same choice all normalized truncated sums are exp(o(R)), using the small-n bound. This choice can be made independent of the two signs.

On the initial connected clear product the actual normalized A_ε is exp(o(R)) above by ADJ3, as is the error in (1). On a nonempty open set with Re(εik c(a)v)>0 the opposite-marking term is exponentially small in this normalization, for both the actual and truncated fields. Subtract the jump identity and (2) to obtain (1) on that set. It propagates on every fixed compact of the product by subharmonicity: an upper bound o(R) on compacta for the logarithm of the error and a strict negative multiple of R on one ball give such a strict bound on successively overlapping balls by three circles on lines with fixed ratios. One may enlarge the product first to contain the starting ball and the negatives of the desired points. This gives (1) on BOTH signs throughout. None of the steps presumes the infinite outgoing Hankel expansion converges through a trapped source cut.

### LOW2. Arbitrary exponential accuracy

In (1) of LOW1 one can take every fixed δ>0. Indeed for a compact set of (a,ζ) with a in a smaller disk, consider the normalized error as a function of v. Its logarithm divided by R is ≤o(1) on every compact of C*, uniformly over those parameters. At sufficiently large fixed |v| on an open sector where Re(εik c(a)v)>2M, the dominant-marking proof of (1) gives ≤−3M there, with M as large as desired. This works on a covering by finitely many smaller a disks and sectors. If the conclusion fails at points with convergent parameters and v≠0, take their (a,ζ) parameters varying as given, and take a subsequence with a noncollapsed subharmonic limit on C* in v. The compact upper bounds are uniform and a finite lower rate at convergent points precludes collapse. The limit is bounded above by zero, hence constant by removable singularities and subharmonic Liouville. This is impossible because on the indicated sectors that same limit is at most −3M for each integer M. No positive lower bound on |c(a)| outside compacta is used.

### ZM1. Choosing a scale at the forward direction

Angular scales adapted to the signed transport. Assume R2413 and write g_+=−exp(ikθ·o)F/(4π), g_- its sharp conjugate. Then either (515.1) holds at the fixed transverse center o, or the following sequence exists. Use W=bar w·ω, V=w·ω, s=d·ω, WV=1−s². After a real transverse recentering o_R=o+o(1), write G_ε=g_ε exp(εik(o_R−o)·ω). There are R→∞, η→0, M=ηR=R^{1−o(1)} such that in W=R L, s=1+ηy:
(A) log|G_ε|/M is bounded above locally on C*×C. For any fixed t>0 on |L|=t the limsup of the supremum for |y|≤1 is ≤C t(1+|log t|). For t≥1 the same uniform estimate holds before the limit. On |y|≤K fixed put a constant depending on K.
(B) No further linear exponential compensation can remove the peak: for every bounded a∈C,
  max_{ε, |L|=1, |y|≤1} log|G_ε exp(ε M a L)| ≥ M−O(1),
uniformly. Also G_ε(L,0) is restriction of an entire function in W with constant term g_ε(d)≠0.

Details. The usual optical identity gives g_+(d)≠0: if F vanished identically, Rellich and continuation would leave the nonzero plane zero on the wall. Nonzero forward value follows from Im F(d)=k∥F∥²/(16π²), equivalently by integrating the free flux with the plane on large spheres. Define
 A(r,h)=inf_{α∈C} max_{ε,|W|=r,|s−1|≤h} log|e^{εα W} g_ε|
for r≥1, 0≤h≤1. This continuous minimum is attained. Indeed log|g_+(W,1)| has fixed lower bound on its circle mean by its constant term, and its upper bound is O(r+1), so averaging the two upper bounds with and without compensation on a semicircle where Re(αW)>0 proves coercivity locally uniformly, and boundedness of all minimizers. More precisely, if two compensations have upper bounds U_1,U_2 on this same circle at s=1, averaging their pointwise minimum after demodulation by their mean compensation gives
   |α_1−α_2|r ≤ C(U_1+U_2+C).
Bounds at s=1 transfer to every smaller circle by maximum modulus. By (3) of R2413 the uncompensated bound on |s−1|≤1 is o(r) for |W|=r. Indeed a normalized weight m harmonic costs C^{n+1} r^{|m|} as in LOW1 and n!/(n+|m|)!≤1/|m|!. Therefore all minimizing α are o(1) uniformly at large r.

For r sufficiently large let h(r) be the largest h∈[0,1] with A(r,h)≥hr, or zero if empty. Then h(r)→0, h is upper semicontinuous, and A(r,h(r))=rh(r) if positive. If h(r)≤r^{-δ} eventually for some 0<δ<1/2, take H(r)=2r^{-δ} and minimizers at H. The estimate comparing compensations at r and 2r gives |α(r)−α(2r)|≤C r^{-δ}; since the minimizers tend to zero, the UNcompensated bound on |W|=r, |s−1|≤H is O(r^{1−δ}). Write the m≥0 term of g_ε as W^m Σ_{j≥0} a_{mj}(s−1)^j. Absolute coefficients satisfy |a_{mj}|≤C^{m+j+1}/(m+j)! by the compact source bound on harmonic coefficients and the fact the polynomial multiplying W^m in degree n has degree ≤n−m and cost C^{n+1} on |s−1|=1. For r=m^{1+δ/2} Cauchy now gives
   |a_{mj}|≤ e^{O(m)} r^{-m+δ j}.
For j≤m/8 the right side is ≤ e^{O(m)}m^{−m(1+δ/4)}. For j>m/8 the original factorial estimate suffices. Thus the m-th Fourier projection on the entire real sphere is at most e^{O(m)}m^{−m(1+δ/4)} (use |s−1|≤2, |W|≤1). Project onto the normalized harmonics of that weight and let m/n→1. Both signs cover either orientation, giving (515.1).

Otherwise for every small δ>0, r^δ h(r) is unbounded. There are R arbitrarily large with h(r)≤h(R) max(1,(R/r)^δ) for all sufficiently large r, threshold fixed. Indeed choose a record value of r^δh(r), then take R at a maximum of h on the remaining tail; it is still a record for r^δh(r). Existence follows by upper semicontinuity and decay. Choose δ→0 and R with R^δ h(R)>1. Put η=h(R), M=Rη. At r=tR use the minimizer for radius H_t=(K+2)η max(1,t^{−δ}) for K≥1, first fixing t>0 or allowing any t≥1. Its log bound is ≤H_t tR. Compare to the minimizer at (R,η) via successive dyadic radii between the two, using the comparison inequality at the smaller radius. This costs O_K((1+|log t|)η max(1,t^{−δ})) in α. Thus the compensation at R gives (A) including the uniform t≥1 version, and the assertion on compact annuli follows by the same uniform bounds. Take o_R−o real transverse with ik w·(o_R−o)/2 equal to that compensation. The added V-term contributes O(1) on each stated annulus, uniformly also for t≥1. This gives (A) and (B) by the minimizing property at R. Translation is a device on the angular expansions and changes no physical datum.

### ZM2. Transport of the measured angular expansion

Hankel transport at the ZM1 scale. Use the actual G_ε and o_R there. With r²=(X−o_R)², ω=(X−o_R)/r and
        W=RL, s=1+η y, b=R/r,
on the determination r/λ→c(a) the actual r exp(−ε ikr)A_ε is within exp(−D R), every D fixed, of
 Q_ε=Σ_{n≤N_R} G_{ε,n}(ω) B_{ε,n}(R/b)
of LOW1. This holds where the physical chart applies, uniformly including s in bounded sets, L,b on compact annuli. The polynomial is defined also off the chart and at b=0. We use the cutoff N_R=o(R), chosen slowly enough that N_R/M→∞. The LOW1–2 proof applies unchanged to the moving centers. To justify the intermediate harmonic bound in it for those centers: the centered regular sum at the moving null cone has upper rate zero there uniformly on every fixed scaled compact by (2) of R2413 and o_R→o (use its null-cone parametrization in the proof of (3)). The Cauchy argument there for n/R in compact subintervals of (0,∞) gives the same arbitrary exponential base as in LOW1. The compact source bound is uniform. In addition one can require the angular tail n>N_R to be ≤exp(−D R) on all fixed |W|≤C R, |W|≥1, bounded s, by exactly these bounds and the large n factorial estimate. The rate comparison in v of LOW2 is unchanged by the recentering.

On all b,y compacta and L∈C*, pass to simultaneous subsequential psh limits
        log |Q_ε|/M → I_ε(L)   in local L¹.                       (1)
They are independent of y,b. Each I is subharmonic on the whole plane, I(0)=0, and
        I_ε(L)≤ C |L|(1+|log |L||) .                             (2)
The same uniform limsup bound holds on compacta (with vanishing slack) for Q, with C independent of the y,b compactum. Both cannot be opposite real parts of a single complex linear form in L by ZM1(B) and the angular tail at b=0.

Here is the estimate. For m≥0 the angular polynomial W^m(s−1)^j has total degree n=m+j. Under −Δ_S it goes to n(n+1) times itself plus 2jn W^m(s−1)^{j−1}, by the formula in LC1. Write the radial multiplier with index p as (ε i b/(2k R))^p/p! times ∏_{i=0}^{p−1}(−Δ_S−i(i+1)), and use 0≤p≤n. Expanding by the h lowering steps, the diagonal steps each cost C n² and the successive lowering steps cost 2n times the current exponent j−h'. The binomial choice of steps divided by p! thus gives the total bound
      |W|^m exp(C n²/R) (|s−1|+ C n/R)^j .                       (3)
Here C depends on the b disk. The same holds with V in place of W. Expand the angular truncation in W^m(s−1)^j and V^m(s−1)^j (the latter m>0), with n≤N_R. The coefficients satisfy C^{n+1}/n! uniformly by the argument of ZM1, also for the V sector by reflecting the transverse frame. The latter sector contributes O(1) on compact sets and even at bounded s. For W powers their coefficients may be replaced by the actual Taylor-Laurent coefficients a_{mj} of G_ε up to exp(−D R) total error on fixed compacta: Cauchy on |W|=C' R with C' larger than required, |s−1|=C'' sufficiently large, using the angular tail and (3). Negative powers in W do not affect this extraction.

For n≥δ M, j≥δ' n, any fixed δ,δ'>0, the factorial bound and (3) give exp(−c n log R), locally uniformly even for bounded s, since M=R^{1−o(1)}. For n≥K M, j<n/8, put u=n/M. Cauchy at |W|=√u R, |s−1|=η and ZM1(A) gives
      |a_{mj}| R^m η^j ≤ exp(C M√u (1+log u)) u^{−m/2}.
Thus (3) costs exp(−c n log u) for K sufficiently large on fixed compacts. In fact for |L|≤C_0, y and b fixed in arbitrary large disks, K can first depend on these disks. Of all the terms n≤K M only j=o(M) need be retained at any finite exponential rate, by the first bound and diagonalization. On them the growth from (3) after removing |W|^m η^j is exp(o(M)). Cauchy at |W|=t R, t=|L|, |s−1|=η gives the exact upper estimate (2), independent of the b,y sizes. The same bounds apply locally uniformly in t on compact annuli.

Compactness for psh functions and the upper-limit property apply. No collapse is possible by the circle mean at y=b=0 from ZM1(B) and the angular tail. Liouville in y and b gives (1). Each circle maximum of I is ≥0 by the same circle test. Removability with (2) gives I(0)=0. If I_ε=ε Re(α L), apply the compact upper bound by I_ε to b=0, |L|=1, |y|≤1 with compensation −α, contrary to (B).

### ZM3. A proper family with controlled mean

Recovering an actual bounded fiber over every compact part of the new zoom. Write v=λ/R, c_R(a)²=2(a−w·o_R) with c_R→c, and
        x=(Z−c_R(a)λ)/M.
Take the common divisor with multiplicities of R2413. On any smaller offset disk and any 0<|v|≤B, the following statement holds on compact subannuli. There is a fixed sufficiently large K, with a choice of cutoff K' between K and 2K, giving proper finite families in |Re x|<K', |Im x|<K/2 of degree n(M)+O_K(1)→∞. K may depend on B, and one may take arbitrarily large K. On overlaps the larger such choices add only O(1) roots. Here n is the counting function of R2413, not a count in the new variables.

First prove the bound at common roots, uniformly on η/4≤τ=|v|≤B and |x|≤4K for any fixed large K,
               |Im x|≤C_B τ^{1/3} .                                 (a)
The constant is independent of K, but the required lateness may depend on K. Since |Z|≤C_K |λ|, we have r=c_R λ+O_K(1/|λ|), |W|≤C |λ| and |s−1|≤C K η/τ, by the exact radius formula in LOW1. On τ bounded below we can use ZM2 and its uniform upper-limit property directly, as |y| is bounded for each such K. At a common root log|r exp(−εikr)A_ε|=log|r|+Re(ε ik(Z−r)). Thus it remains to bound the upper rate for τ≤τ_0 sufficiently small.

Use ZM2's truncation and calculation (3) at scale ρ=τ R in place of R, so |ρ/r| is bounded, |W|≤Cρ. The signed approximation and coefficient replacement up to exp(−Dρ) hold at this scale along any such sequence by the same proof, with o_R→o and all s bounded for fixed K. The V terms are O_K(1). In the W terms n≤N_ρ=o(ρ) every j≥δ_K n has negligible contribution when n≥M τ^{1/3}/log R, since then n=R^{1−o(1)} and the factorial estimate at bounded s gives exp(−c_K n log R). Terms below this n cutoff together cost ≤exp(C M τ^{1/3}) by the elementary C^{n+1}/n! bound and (3), with C independent of fixed K for late R. For j<δ_K n set u=n/M and t=√(τ max(1,u)). Apply the coefficient Cauchy bound at tR, |s−1|=η. The compensated estimate of ZM1 for t<1 still gives
  log(|a_{mj}|(tR)^m η^j)≤ C M t^{1−δ}(1+|log t|),
where δ→0 is the record exponent there. Indeed t≥√(η/4), so the enlarged radii in s are still o(1) and the same dyadic comparison applies, also absorbing bounded constants. For t≥1 use the bound there with t to power one. Thus in (3) the logarithm is at most
 C M τ^{1/3}(1+u^{2/3}) + m log(C τ/t) + j log(C(K+u)/τ)+o(n).
The second term is at most −c n(1+log(max(1,u)/τ)) for τ_0 small, δ_K≤1/8. Take δ_K small depending on K to absorb the third. The remaining expression is ≤C' M τ^{1/3} since −c' u absorbs C u^{2/3}. Counts of terms contribute O(log R). This proves (a). For fixed nonzero v the more precise bound from (2) of ZM2 is |Im x|≤C |v|(1+|log |v||)+o(1) on compacts, with constant independent of K and of the compact v-annulus.

At |λ| comparable to M, part 2 of the count theorem in R2413 confines the large |Re x| roots to a fixed additive constant of H/M. By relative separation there is an interval centered at K'∈[K,2K] of length ≥cK missing every |H|/M, for fixed c>0 independent of K and R. K' may vary with R and can be fixed after subselection and narrowing the interval. Use K sufficiently large. The intervals of half this length around ±K' are therefore free at η/2<|v|<2η. By (a) there are no roots at |Im x|=K/2 on the needed rectangle. Move the free intervals dyadically up to |v|=B. The gap estimate in the proof of the count theorem, applied with a fixed and the base variable λ, costs at most C_B τ^{1/3} at each endpoint on moving from one scaled annular patch at τ to the next. Use slightly enlarged ranges from the outset. Its proof maximizes |z^{-1}exp(−α(x−x0)^2/l²)| on the restricted analytic set in a unit base disk, for strip half width l and sufficiently small fixed α, so no degree factor occurs. The total loss is bounded independently of K, as the geometric series ends at fixed B. Thus neither vertical face meets a root for large K, with margins. The projection is proper and finite, as a full fiber would hit the boundary. At |λ|=M its degree is n(M)+O_K(1) by enclosing and being enclosed by sufficiently large fixed central disks of the count theorem (use the common-root confinement in Z of that theorem, or (a) to include every root in a fixed smaller disk). This proves the assertion, including comparison by nested rectangles on overlaps.

The mean x of each such family, upon diagonal extraction over compacta, has a single holomorphic limit
                        β+v α(a),    β real constant.                (b)
Indeed larger proper choices add O(1) bounded roots on compacts and the degrees tend to infinity. For a fixed smaller disk we get a holomorphic limit on all v≠0. Its imaginary part is bounded by C |v|(1+|log |v||). For fixed a that harmonic function extends across zero and has vanishing derivatives of order two by the interior estimates on growing disks. This gives (b), with β independent of a by holomorphy. Relabeling the roots or their possibly unbounded multiplicities does not change this argument.

### ZM4. Characteristic disks and the limiting divisor current

A contact and transport lemma for moving divisors of arbitrarily high degree. This is local in complex (L,z,q), z≠0, l=L z/2. Use complex derivatives p defined by real differentials Re(p·dX). Let M→∞, η→0, a fixed nonzero constant a, and f_j holomorphic solving in (l,z,q)
 (2∂l∂q+η∂z²+2a M∂z) f_j=0,                                      (1)
with
 u_j=M^{-1}log|f_j|−Re(a L q/2) → I(L)                             (2)
in local L¹, I subharmonic. Suppose χ_j are psh with L¹_loc limit χ and pluriharmonic off analytic sets supported where f_j=1. The same proof works for χ_j pluriharmonic off { |f_j|=1 }. For almost every L put p=2∂_L I in the weak sense and J=I(L)+Re(a L q/2). Then at fixed L the current i∂∂bar χ(L,·,·) in (z,q) vanishes for J<0 and, on J>0, annihilates
           a∂z + (2p+a q)/z ∂q.                                    (3)
In particular the conclusion is about the whole current on the open fiber, even if singular there. We prove it, including the full-measure issue for starting points of characteristic disks.

All estimates are inside compact boxes with several margins. The gradients in (2) converge to the weak gradient in local L¹: the positive real Laplacians have uniformly bounded mass on compacta by (2) with cutoffs. Subtract the potentials of these measures localized with a smooth cutoff equal to one on a larger compactum. The fundamental solution of the real Laplacian and its first derivatives are locally integrable. Approximation in L¹ by smooth kernels and weak convergence of the measures give L¹ convergence of the potentials and their gradients. Apply harmonic interior estimates to the remainders. In particular all limit gradients are finite almost everywhere.

For a large parameter C maximize on a closed larger box
       u_j(X)−|X−Y|_C²,    X=(L,z,q),    |X|_C²=C|L|²+(|z|²+|q|²)/C
for centers Y in an interior box. For C→∞ sufficiently slowly as j→∞ the following hold:
 (i) maximizers are interior, converge in distance to their centers uniformly, and satisfy the upper contact inequality with quadratic remainder |ΔX|_C²;
 (ii) the set of these contacts covers the interior box except for volume tending to zero;
 (iii) at contacts, the complex q and z derivatives of u_j (in this coordinate system) are o(1/C).
Indeed for fixed C any limit of maximizers maximizes the limit penalized function at the limiting center, by the psh upper-limit property and recovery at every point of finite limit value by submeans. That maximizer has the same z,q as its center and, for large C, L arbitrarily close uniformly. For the latter assertion use fixed small balls around center values of L, each containing a point where I is bounded below, with a uniform lower bound by finite covering. Thus take C in a slow diagonal, also with M/C→∞ and η C→0. Differentiating at the maximum gives (iii). In real coordinates scaled to convert the norm to the ordinary Euclidean one, the contact-to-center map is X↦X−∇u_j/2. It is smooth near contacts since f_j does not vanish there. Its derivative at contacts is symmetric nonnegative with trace the real dimension, as u_j is pluriharmonic there. Thus its determinant is ≤1. By change of variables with multiplicities, the contact set has volume at least the volume of the center box. One may use the elementary bound on image volume by the integral of absolute Jacobian, from linear approximation on fine cubes on a neighborhood of the compact contact set. The contacts are compact by the maximum property and continuity away from zeros. Their part outside the box has vanishing volume by (i). This proves (ii).

Retain contacts with |2∂_L u_j|≤G for a fixed large G. In affine (l,z,q) write P for the complex differential at that contact of M^{-1}log|f_j|. Write D=2∂l∂q+η∂z², and V=(P_q,a+ηP_z,P_l). With g(H)=f_j(X+H)e^{−M P·H}/f_j(X) in these affine coordinates, one has
   (∂_V+b_j)g=−Dg/(2M),  b_j=M(2P_l P_q+ηP_z²+2aP_z)/2.
We claim uniformly on a disk |s|≤c_G independent of j,
   M^{-1}log |f_j(X+sV)|=M^{-1}log |f_j(X)|+Re(s P·V)+O_G(1/M).   (4)

For details, use linear scaled increments
 U=√C(Δl−L Δz/2), Z'=Δz/√C, Q'=Δq/√C
at the contact. In these coordinates D has bounded coefficients since η C→0. On a ball of radius c/√C,
          log|g|≤K_G M (|U|²+|Z'|²+|Q'|²).
Indeed ΔL=2U/(√C(z+Δz)), and the remainder from replacing it by its linear part after pairing with the bounded L differential costs O_G(|U Z'|); the phase aLq/2 adds also O(|U Q'|). The asserted estimate follows from the contact quadratic. The scaled length of V is O_G(1/√C) because P_q=a L/2+o(1/C), P_l and P_z are bounded. Thus a fixed s disk stays inside that ball, after shortening it. At zero g=1, ∂g=0, so Cauchy at radius c'/√M gives b_j=O_G(1). All coefficients are constant and commute. As in the characteristic disk argument in R2413, the j'-th Taylor coefficient of e^{b_j s}g(sV) is (−1)^{j'}D^{j'}g(0)/((2M)^{j'}j'!). For 1≤j'≤c' M/C the bound at radius c''√(j'/M) gives modulus ≤K_G'^{j'}, using (2j')!/(j'! j'^{j'})≤2^{j'}. Beyond that cutoff Cauchy on the fixed s circle gives the same form because the cost there is at most exp(K_G'' M/C). On a sufficiently small fixed disk the Taylor sum is within 1/2 of one. This proves (4). The shrinkage of the Gaussian neighborhood does not shorten the disk.

For each small s the map from retained contacts to their disk points has a uniformly bounded inverse volume distortion. We supply the estimate since existence of just one good disk would not justify passing a divisor limit. In scaled (L,z,q) coordinates the scaled gradients of u_j are Lipschitz on the contact set with fixed constant at distances d<c/√C. In fact the two supporting quadratics majorize the same subharmonic function globally on the working box. In a ball of radius 2d about each contact their respective nonnegative gaps have averages at most 4d² by submeans. On the overlap their difference is affine with average absolute value O(d²) on a ball of comparable size. Hence its gradient is O(d). At larger distances the same Lipschitz bound with G-dependent constant follows on retained contacts from (iii) and |2∂_L u_j|≤G. The exact disk map expressed in (L,z,q) is
     z_s=z+s(a+ηP_z),  q_s=q+sP_l,
     L_s=L+s(2P_q−L(a+ηP_z))/z_s.
Here P_l=(2p_j+a q)/z, P_z=u_{j,z}^*−(p_j+a q/2)L/z, P_q=u_{j,q}^*+a L/2, with p_j=2∂_L u_j and stars denoting the other two complex differentials of u_j in the contact coordinates. Thus in the scaled norm the displacement map has Lipschitz constant O_G(|s|), using η C→0, the cancellation in 2P_q−La and (iii). Explicitly for scaled distance d the differences of P_l,P_z are O_G(√C d); the numerator 2P_q−L(a+ηP_z) is o(1/C) and its differences O_G(d/√C). Shorten the s disk to make the constant <1/2. The inverse is Lipschitz on its image in that norm, so Lebesgue volume pulls back with a fixed upper bound (ball coverings suffice, the constant scaling Jacobian cancels).

Pass to a subsequence with almost everywhere convergence of values and gradients and almost every point eventually a contact, using (ii). For the measurable set of starting points with |p|<G−1, J>δ>0 in the box, almost all are eventually retained and (4) excludes |f_j|=1 throughout a fixed shorter s disk, depending only on G,δ and compact margins. The same applies for J<−δ. The maps converge there to
        L_s=L, z_s=z+a s, q_s=q+s(2p+a q)/z.
For completeness, the pullbacks of χ_j converge to the pullback of χ in local L¹ of starting points times the s disk on these retained sets. The error χ_j−χ is controlled by the inverse volume estimate and Fubini. Approximate χ in L¹ by continuous functions, using the same estimate, and for the limit map use Fubini in L and the nonvanishing triangular (z,q) Jacobian (z+a s)/z. The continuous pullbacks converge by bounded convergence. One may set the approximating pullbacks to zero on the omitted starting points, of vanishing measure. To ensure the harmonicity on the whole s disk restrict also to points with actual initial rates >δ/2, or <−δ/2, as appropriate. In the limit the pullbacks are harmonic in s distributionally, hence for almost every starting point. For almost every L these disks are exactly the flow of (3) and fill the relevant open part of its (z,q) fiber for a.e. starting point, with a uniform radius on each smaller compact with strict margin. In coordinates z,(q+2p/a)/z, this proves distributional harmonicity along z at fixed second coordinate by Fubini, hence annihilation by positivity. Use countably many boxes and parameters. On J<0 one can also obtain vanishing of the entire current directly by the psh upper limit locally since I is upper semicontinuous. This gives the stated result without any regular-sheet assumption.

### ZM5. The two radial derivative inequalities

Exclusion by the two actual signs after the near-linear zoom. Suppose ZM1–3 hold. Use the physical affine coordinates
   X−o_R=R² l w+R z d+η q B,    L=2l/z.
For L≠0 take z so A=P+z/L is in a fixed smaller disk of D. Take q on arbitrary bounded sets. The inverse chart is chosen with r/R→z; thus v=λ/R→L c(A)/2, a→A. Indeed a=w·X+Z²/(2λ²), 2λ²=2R² l+bar w·o_R. All these expressions are locally holomorphic with the indicated limits, and
    r/R=√(z²+2η l q)=z+η Lq/2+O(η²),
    x=(Z−λ c_R(a))/M→−Lq/2 .
Put a_ε=ε ik, f_ε=exp(−a_ε R z) A_ε. The equation on f_ε is exactly (1) of ZM4 with a=a_ε by constant coordinates and M=Rη. Its value is 1 on the actual common divisor. By ZM2 the log rates divided by M converge in local L¹ to
                  J_ε= I_ε(L)+Re(a_ε L q/2).
Indeed the coordinates (W/R,y,b) tend to (L,−Lq/(2z),1/z) by locally invertible maps with locally bounded inverse Jacobians. The exp(−D R) absolute errors do not change convergence in measure of log rates by M since the limiting values are finite a.e.; the psh compact upper bounds then give the same L¹ limits. The factors r have logarithm o(M).

Use the proper families ZM3 on compact annuli of L with margins. For degree N form
             χ_j^0(v,a,x)=N^{-1}Σ_i log |x−x_{i,j}(v,a)|.
It is psh by the monic polynomial, has local upper bounds and no collapse (test at large |x|). Extract L¹_loc limits in the original coordinates, including x on all bounded disks. For a.e. (v,a), applying i∂∂bar in x with the constant chosen so log|x| gives unit mass produces a probability measure supported on a fixed compact disk with first moment β+v α(a). This follows by testing against compactly supported functions equal to 1 and x on that disk, then using Fubini and ZM3. After pullback to (L,z,q) the χ_j converge in local L¹ to that same limit composed with (L c(A)/2,A,−Lq/2), by approximation by continuous functions and local uniform inverse Jacobian control. Denote the limit by χ. Each χ_j is pluriharmonic off {f_+=f_−=1}, because the actual roots of the polynomial belong to the common divisor. For a.e. fixed L the positive closed current
                      T=i∂∂bar χ(L,·,·) in (z,q)
has on almost every vertical q-slice the above probability measure in the coordinate x=−Lq/2 (using the same normalization), with mean
                m(L,A)=β+L c(A) α(A)/2 .                            (1)
The compact q bounds can be taken uniform on a slightly smaller product. In particular the support is nonempty. The arguments work on countably many products, choosing a q disk large enough to see the full vertical measures. No single branch through a collision was chosen.

Put S=I_++I_- and p_ε=2∂_L I_ε. For almost every L, ZM4 forces T supported on J_±≥0. In particular S≥0 and for the mean (1),
                 I_ε(L)≥Re(a_ε m(L,A))                              (2)
for all A on the smaller disk, first almost everywhere and then by continuity of the right side in A. On J_ε>0 the support is invariant locally under the complex flow of
         a_ε∂z+(2p_ε+a_ε q)/z ∂q.                                  (3)
Indeed in the holomorphic coordinates z,(q+2p_ε/a_ε)/z the current annihilates the z direction. Positivity forces the mixed coefficients to vanish, and closedness forces the remaining coefficient to be constant in z in the distributional sense. Its support therefore contains the local plaques through each support point.

We show Re(L(p_++p_-))≤0 almost everywhere. If this radial derivative were positive, one can assume S>0 since a weak W^{1,1} gradient vanishes a.e. on any fixed level, by absolute continuity on a.e. coordinate line. Both J's cannot be strictly positive at a support point: the directions (3) then span since p_++p_-≠0, forcing the current zero nearby. Suppose J_ε>0 and J_{−ε}=0 at a support point. The harmonic function J_{−ε} on the plaque (3) achieves minimum zero inside, so is constant. Differentiating gives 2p_ε+a_ε q=0 since L≠0. Hence
                 Re(Lp_ε)=−I_{−ε}(L).
If both kinds of support point occur, summation gives radial derivative −S, impossible. Otherwise only one sign ε is strict throughout the support. Then equality holds in (2) for −ε by taking the mean on the vertical slices, for every A. Fix one A independent of L. Almost everywhere on this equality set the gradients agree, by the same weak level-set argument. Since β is real and a_ε imaginary, the right side is homogeneous of degree one in L, so Re(Lp_{−ε})=I_{−ε}. Summation gives zero, again impossible. This proves the radial inequality.

The subharmonic S has S(0)=0, S≥0 a.e. Its circle averages are nondecreasing in radius by subharmonicity and nonincreasing by the radial inequality (use the weak derivative on annuli). Thus S=0. Both I_ε are harmonic and opposite; (2) of ZM2 forces real linearity by the interior second derivative estimates and the values at zero. This contradicts ZM2 and ZM1(B). Consequently (515.1) must hold under the hypotheses of R2413. This contradicts the strict positive lower bound for L_* in independently checked R2416–18. Therefore there is NO such escaping common divisor over an open clear axial packet containing zero tilt. Conditional author proof, not independently verified. This conclusion still does not show that any two real walls must force this escape.

### Appendix A. The measured radius theorem and supporting proofs

#### A measured transverse radius and unbounded height gaps for an escaping common divisor

##### Statement

Assume the hypotheses of the fixed-axis theorem in Appendix I, reproduced with its proof and all supporting proofs. This is the three-dimensional sound-soft experiment with prescribed \(k>0,\ |d|=1\) and coefficient-one plane \(e^{ikd\cdot X}\), Sommerfeld radiation and leading scattered term \(e^{ikr}F(\theta)/(4\pi r)\). The material is nonempty, bounded, open, path connected, with compact one-sided smoothly embedded connected full boundary and connected full exterior, with no genus constraint.

In the same frame put \(w=n+i v_0,\ B=\bar w/2,\ w(u)=w+ud-u^2B/2\) and
\[
                 X=\lambda^2 w(u)+aB,\qquad Z=\lambda^2u .
\]
The real lines \(w(u)\cdot y=a\) miss the wall over a neighborhood of a closed disk \(\bar D\) times \(|u|\le b\), with coherent leading square roots on the wall. Use the two signed total fields \(e^{\pm ikZ}-A_\pm\) of the fixed-axis theorem, allowing both signs of the marked \(\lambda\). We suppose that the common zero **divisor** is unbounded in \(|\lambda|\) over some compact subset of \(D\times\{0<|u|<b\}\).

Let \(P,c(a),o\) be as in that theorem, \(c^2=2(a-P),\ w\cdot o=P,\ d\cdot o=0\), and \(f_{jm}\) the orthonormal spherical harmonic coefficients of \(f(\theta)=e^{ik\theta\cdot o}F(\theta)\) with weights about \(d\). Define the measured length
\[
 L_*=\frac{2}{k}\lim_{\delta\downarrow0}\limsup_{j\to\infty}
            \max_{(1-\delta)j\le |m|\le j}
                                 (j! |f_{jm}|)^{1/j}.
\]
Then
\[
       0<\sup_{a\in D}|a-P|\ \le\ L_*
                      \ \le\ \max_{y\in\Gamma}|w\cdot y-P|          \tag{1}
\]
for any complete realizing wall \(\Gamma\) on the right. In particular the estimate (3) of the fixed-axis theorem holds whereas the stronger condition (515.1) of native author record 74-BOR2 must fail.

There is a further restriction coupling the **same measured coefficients** to the real height labels \(H\) of the count theorem reproduced below. Use the increasing list of distinct positive numbers \(T=\sqrt{|H|}\). For any sequence of indices with
\[
         j\to\infty,\qquad q=1-|m|/j\to0,\qquad
                          \liminf (j! |f_{jm}|)^{1/j}>0,            \tag{2}
\]
one has \(q\log j\to\infty\). For **every** sequence of list entries with \(T=o(j)\) one has
\[
                              q\log(j/T)\to\infty .                 \tag{3}
\]
In particular there are successive entries \(T_-<T_+\) with \(T_-\to\infty\), \(T_+\ge c_1 j\) for a fixed \(c_1>0\) on (2), and \(q\log(T_+/T_-)\to\infty\). Thus the ratios of successive absolute heights are unbounded. The argument allows arbitrarily slow decay of \(q\) in (2). It does not claim that every real double wall yields such an escape or settle the original uniqueness problem.

##### Proof

We call the first three nested theorems below the fixed-axis, scale and count theorems. The exclusion in the proof of (1) uses the angular annulus method of Proposition 256 of the historical blueprint, here applied to an extension constructed directly from the measured coefficients. The coefficient estimate used for (3) develops the argument of native 75-LOW3. We include the details of both.

###### Spherical estimates at weights close to the degree

For complex \(\omega^2=1\) write
\[
                 W=\bar w\cdot\omega,\quad V=w\cdot\omega,\quad
                   s=d\cdot\omega,\qquad W V=1-s^2 .
\]
Use \(\mathscr Y_{jm}\) for orthonormal harmonics with homogeneous harmonic extensions. Write \(l=j-|m|\), and \(M=\max(|W|,|V|)\). We have
\[
 |\mathscr Y_{jm}(\omega)|
      \le C(j+1)^C K_{jl}\, M^{j-l}(1+|s|)^l,\qquad
 K_{jl}\le C_0^j,\quad
   \lim_{\tau\downarrow0}\limsup_{j\to\infty}\max_{l\le\tau j} K_{jl}^{1/j}
                \le1.                                               \tag{4}
\]
One can take \(K_{jl}\) to be the sum of the multinomial coefficients times \(2^{l-2i}\) for counts \(j-l+i,l-2i,i\), \(0\le 2i\le l\). Indeed the null-cone coefficient formula at the end of the fixed-axis proof takes the indicated extreme-side coefficient of
\((t^2 V/2+t u_0 s-u_0^2 W/2)^j\), or exchanges \(W,V\). Its norm is at least \(2^{-j}/(C(j+1)^C)\) by that formula. In each term pair \(i\) factors of \(W,V\), using \(|WV|\le(1+|s|)^2\). The stated bounds follow since for \(l\le \tau j\) at most \(\tau j\) choices fall outside the most frequent category, with sum bounded by \(2^l\sum_{p\le \tau j}\binom jp 2^p\) for small \(\tau\). Here and below constants can absorb low orders. The same homogeneous bound holds for real \(Y=y-o\) in place of \(\omega\), with \(M=|w\cdot Y|\) and \(1+|s|\) replaced by \(C(1+|Y|)\), by the very same polynomial expansion.

A compact source formula for any realizing wall gives
\[
                   f(\theta)=\int e^{-ik\theta\cdot Y}\,d\mu(Y)
\]
for a finite complex measure on that translated wall. In particular \(j!|f_{jm}|\le C^{j+1}\) by Taylor expansion and orthogonality. The exact projection of the kernel against \(\overline{\mathscr Y_{jm}}\) is
\[
 \frac{4\pi(-ik)^j}{(2j+1)!!}\overline{\mathscr Y_{jm}(Y)}
 \sum_{h\ge0}
       \frac{(-k^2 |Y|^2/2)^h}
            {h!\,\prod_{p=1}^h(2j+2p+1)} .
\]
For example expand the scalar integral \(4\pi\sin(k|Y|)/(k|Y|)\) and apply the conjugate harmonic differential polynomial divided by \((-ik)^j\). Trace freeness leaves on \(|Y|^{2n}\) the multiplier \(2^j n!/(n-j)!\) times \(|Y|^{2n-2j}\) and the harmonic polynomial, giving the formula. The sum is uniformly bounded, and \(j!/(2j+1)!!\le C(j+1)^C 2^{-j}\). Applying the real version of (4) proves the upper bound in (1).

###### What would be accessible beyond the measured length

Suppose \(|a_0-P|>L_*\) at some \(a_0\in D\). Use a closed smaller disk about \(a_0\) with this strict inequality. For \(r^2=(X-o)^2\ne0,\ \omega=(X-o)/r\), consider the signed spherical series
\[
 \begin{split}
 Q_\epsilon(r,\omega)&=\sum_{j=0}^\infty g_{\epsilon,j}(\omega)
                                             B_{\epsilon,j}(r),\\
 B_{\epsilon,j}(r)&=\sum_{p=0}^j
        \left(\frac{\epsilon i}{2 k r}\right)^p
                    \frac{(j+p)!}{p!(j-p)!},
 \qquad \epsilon=\pm1 .
 \end{split}                                                        \tag{5}
\]
Here \(g_{+,j}\) is the degree \(j\) part of \(-f/(4\pi)\) and \(g_{-,j}\) that of its conjugate on the real sphere. Thus the estimates apply to both signs, including (3) of the fixed-axis theorem.

Fix \(M_0>0\) with \(L_* M_0<1\). There is \(\eta_0>0\) such that for large \(R_0\) the series (5) converge normally with
\[
             |Q_\epsilon|\le e^{C R_0}
 \quad\text{if}\quad |r|\ge R_0,\quad M\le M_0 R_0,\quad
                                  1+|s|\le\eta_0 R_0 .              \tag{6}
\]
Constants do not depend on larger \(|r|\). To see this, bound the radial sum by the absolute sum at \(R_0\). The last coefficient there is
\[
               \frac{(2j)!}{j!(2kR_0)^j}
                        \le j!\left(\frac2{k R_0}\right)^j .
\]
The term \(j-h\) relative to it is bounded by \((k R_0)^h/h!\), since each factor \((j-i)/(2j-i)\le1/2\). This gives an extra factor of at most \(e^{kR_0}\). For \(l\le\tau j\) and large \(j\), combine (4) and the definition of \(L_*\) with a small slack in \(L_*\) and in \(K_{jl}^{1/j}\). Taking \(\tau>0\) sufficiently small and \(\eta_0\le M_0\), the remaining factor decays geometrically, since \(L_*M_0<1\). For \(l>\tau j\) use \(j!|f_{jm}|\le C^{j+1}\) and choose \(\eta_0\) sufficiently small so the factor \(\eta_0^{\tau j}\) gives geometric decay even after all fixed exponential costs. This proves (6), with margins when the constants are taken strictly. It also shows the part \(j>B_0 R_0\) is exponentially small for sufficiently large fixed \(B_0\).

When \(1+|s|\) is bounded the bound in (6) improves to \(\exp(o(R_0))\). Indeed keep only \(j\le B_0 R_0\). The radial sum there is at most \(\exp(Cj^2/R_0)\), by \((j+p)!/(j-p)!\le(2j)^{2p}\). Absorb this and the fixed angular costs in an exponential in \(j\). For every \(\delta>0\) the fixed-axis bound gives for these terms, after increasing constants,
\[
                     C_\delta (C\delta)^j
                           \frac{(M_0 R_0)^{|m|}}{|m|!}.
\]
Summing first over \(j\ge |m|\) then over the weights and taking \(\delta\) arbitrarily small proves the improvement.


###### Identification on the prescribed marking

Choose \(M_0\) strictly greater than the supremum of \(1/|a-P|\) on the small offset disk, with \(L_*M_0<1\), shrinking the disk if necessary. In the actual chart
\[
 \begin{split}
     r^2&=2\lambda^2(a-P)-\bar P(a-P-\lambda^2u^2/2),\\
     r W&=2\lambda^2-\bar P,\qquad r V=a-P-\lambda^2u^2/2,\qquad
     r s=\lambda^2 u .
 \end{split}                                                        \tag{7}
\]
Use the root with \(r/\lambda\) close to \(c(a)\) for \(|u|\) small and \(|\lambda|\) large. This changes sign at \(-\lambda\) with \(u,a\) fixed. By (7), (6) holds with margin at \(R_0=|r|\) over this whole chart for sufficiently small \(|u|\).

Write \(\widetilde A_\epsilon=e^{\epsilon ikr}Q_\epsilon(r,\omega)/r\). It gives exactly the same regular sum as \(A_\epsilon\) under reversal of \(\lambda\). Indeed that sum is
\[
           \frac{\epsilon ik}{2\pi}
                    \int_{S^2} g_\epsilon(\theta)
                              e^{\epsilon ik r\theta\cdot\omega}\,d\theta ,
\]
where \(g_\epsilon=\sum_j g_{\epsilon,j}\), by the regular sum identity in the fixed-axis proof. For one homogeneous harmonic \(H_j\), apply \(H_j(\partial_{X-o})/(\epsilon ik)^j\) to the identity for constants. Trace freeness reduces the differentiation of a radial function to \(H_j(X-o)(r^{-1}\partial_r)^j\). Applied to the two exponentials divided by the signed radius, this gives the polynomials (5) at \((r,\omega)\) and \((-r,-\omega)\). In detail the polynomial for the first term satisfies
\[
       B_{\epsilon,j+1}
          = B_{\epsilon,j}+
            (B'_{\epsilon,j}-(j+1) B_{\epsilon,j}/r)/(\epsilon ik)
\]
by differentiation and direct substitution in (5), and the other term uses the parity of \(H_j\). The integrated series converges by real-sphere convergence of the densities, the two radial series by (6).

Now fix \(a\) in the smaller disk and take \(Z=\lambda y\) with \(y\) in a fixed bounded disk about zero. On this chart \(s\) stays bounded. Both \(r e^{-\epsilon ikr}A_\epsilon\) and \(Q_\epsilon\) are bounded by \(\exp(o(|\lambda|))\), the former by (1) of the fixed-axis theorem and \(r=c(a)\lambda+O(1/|\lambda|)\), the latter by the last part of (6). These upper estimates hold in all arguments of \(\lambda\). For fixed \(a,y\), the difference \(E(\lambda,y)\) of these two normalized quantities is holomorphic in an exterior annulus. Equality of the two regular sums gives
\[
                  E(\lambda,y)=e^{-2\epsilon ikr} E(-\lambda,-y).
\]
The second argument changes sign to keep the physical point fixed. On some fixed open sector the difference therefore decays at a strictly positive exponential rate since \(c(a)\ne0\). Its circular log mean would be bounded above by a negative constant times the radius, impossible for a nonzero function as in the last step of the fixed-axis theorem. Hence \(E=0\). By holomorphic identity in \(u=y/\lambda\), first at each sufficiently large fixed \(\lambda\), the marked fields equal the spherical formulas on the entire smaller product for small \(|u|\). This identification did not use a path of physical clear lines out of the offset disk.

###### Exclusion on an angular disk

Take the offset \(a_0\). For a fixed arbitrarily small nonzero tilt \(u_*\) there are common divisor points at \((\lambda_j,a_0,u_*)\), \(|\lambda_j|\to\infty\), by the fixed nonpolar graphs in the count theorem's proof. This assertion uses both sheets as in the definition of the list, with a choice of \(\nu^2=u_*\). Take \(r_j,\omega_j\) by (7) and use \(W_j,s_j\) for their angular coordinates. In what follows \(j\) indexes these points. One has \(|W_j|\asymp |r_j|\), \(|s_j-1|\asymp |u_*|\,|r_j|\) at large \(j\), with upper constants uniform for small \(|u_*|\). In particular \(A_j=s_j-1\ne0\). Use the angular disk
\[
       W=\xi W_j,\quad s=1+A_j\xi,\quad
                    V=-(2+A_j\xi)A_j/W_j .
\]
It is holomorphic also at \(\xi=0\) and contains \(\omega_j\) at \(1\).

Choose \(0<\beta<1<L\) sufficiently close to one with \(L\beta<1\). With \(R_j=\beta |r_j|\), the bounds (6) hold for \(|r|\ge R_j,\ |\xi|\le L\), with margins, taking \(|u_*|\) small enough. Indeed the limiting ratio \(|W_j|/|r_j|\) at zero tilt is \(1/|a_0-P|<M_0\), so first choose \(\beta,L\) with \(L/(\beta |a_0-P|)<M_0\). The ratios for \(V\) and \(1+|s|\) on this disk are \(O(|u_*|^2+|u_*|/|r_j|)\) and \(O(|u_*|+1/|r_j|)\) relative to \(R_j\).

On the cylinder in \((r,\xi)\) the two equations are
\[
                  e^{\epsilon ik r A_j\xi}=Q_\epsilon/r,\qquad
                                                    \epsilon=\pm1 .
\]
Every simultaneous root obeys, for a fixed \(C>0\),
\[
             |\Im g|\le C R_j,\quad |r|\le e^{C R_j},
                               \qquad g=r A_j\xi ,                  \tag{8}
\]
by (6) and the two opposite signs. The original common hypersurface at the specified point gives a common analytic curve there by restriction. In detail, \((r,\omega)\) are local coordinates since \(r\ne0\), and the physical chart is locally invertible for large \(\lambda\). The common defining factor cannot pull back identically to zero on an open subset, since the cylinder equations would then hold identically, contrary to (8). Its pullback through a zero defines a curve. Use the one-dimensional components of the common analytic set on the cylinder, retaining margins up to its boundaries.

For completeness put \(\alpha_j=e^{-(C+3)R_j}\), \(D_j=(2C+2)R_j\). On the curves over \(\alpha_j\le|\xi|\le L\) compare each of
\[
      2\Re\exp\big((L R_j |A_j|\pm g)/D_j\big)
                 \quad\text{to}\quad
                    \frac{\log(L/|\xi|)}{\log(L/\alpha_j)} .
\]
The two functions on the left are positive by (8), and both are at least one at \(|r|=R_j\) and at \(|\xi|=\alpha_j\), since \(|A_j|=O(R_j)\) and the bound on \(|r|\) makes \(g\) small on the latter side. The comparator is zero on the outer side. All functions are harmonic on curve normalizations. The inequalities persist by the minimum principle, since (8) makes the relevant part compact, and a negative minimum could only propagate to a boundary or give a compact positive-dimensional analytic component in complex Euclidean space.

At \(|\xi|=1\) the comparator is at least \(c_2/R_j\), so
\[
           |\Re g|\le L R_j|A_j|+O(R_j\log R_j),\qquad
           |r|\le L R_j+O(R_j\log R_j/|A_j|).
\]
Here \(|A_j|\) is at least a fixed positive multiple of \(R_j\) for our fixed nonzero tilt, so the last error is \(o(R_j)\). This contradicts \(r=r_j\) at \(\xi=1\) since \(L\beta<1\). This proves (1).


###### Location of the large coefficients

First, the fixed-axis bound (3) gives \(q\log j\to\infty\) on (2). Indeed
\[
            \frac{(j!)^2}{(j+|m|)!}
                  \le j^{\,j-|m|}
\]
by cancelling \(j!\) and bounding the remaining factors. A bounded subsequence of \(q\log j\) would contradict (2) by taking the exponential constant in the fixed-axis bound arbitrarily small.

Suppose that (3) here fails. Pass to a subsequence with \(q\log(j/T)\) bounded and \(j/T\to\infty\). Since \(q\log j\to\infty\), we have \(\log T/\log j\to1\). Write \(J=T^2=|H|\) for the chosen labels, fixing the sign \(\sigma\) on a subsequence, and put \(S=j\). In particular
\[
                        T\ll S\ll J
\]
with both ratios tending to infinity in the increasing direction. We claim on this sequence that for \(\lambda=S\sqrt\sigma v,\ u=h\zeta,\ h=J/S^2\), the regular sums have the compact upper estimate
\[
          S^{-1}\log |J_\pm|\le
                 |\Re(ik c(a)\sqrt\sigma\, v)|+o(1)                 \tag{9}
\]
on \(\mathbb C^*_v\times\mathbb C_a\times\mathbb C_\zeta\), interpreting the right side by any square root of \(2(a-P)\) also outside \(D\).

Indeed the proof of the zero-free disk in Appendix I, through (6) there and the upper contact and rectangle estimates immediately following it, uses only \(h\to0,\ Sh\to\infty,\ T/S\to0,\ S/J\to0\) in recovering the rates. Formula (4) there applies on each compact annulus in \(v\). The Laurent slopes tend to the fixed signed \(c(a)\). Thus on the original offset disk the two full log rates divided by \(S\) tend to \(\pm\Re(ik c(a)\sqrt\sigma\,v)\) in local \(L^1\), with uniform upper bounds on compacta. For the entire regular sums replace the radial variable \(v\) by \(\sqrt\sigma v\) as the free complex variable. The estimate by the compact physical sine integral and the large-offset bound in the whole-plane argument of Appendix I are unchanged, because the tilt \(h\zeta\to0\) on compacta. The two markings give the absolute value on \(D\) as before. For clarity the contact equation on the full plane now comes from (6) of that proof with \(\epsilon=1/(2S^2h^2)\to0\) and \(V=\sqrt\rho J_\pm\), using the local maximum calculation there. A compact factor \(\sqrt\rho\) away from zero does not change the rate. Thus every subsequential limit is independent of \(\zeta\), even in the new radial variable, and has \(p_\rho p_a=-k^2/2\) at upper tests. The entire homogeneous envelope argument of Appendix I applies with these exact hypotheses, proving (9).

Use again the null-cone coefficient calculation in Appendix I for \(X=o+Y\), with \(\bar w\cdot Y=t^2,\ w\cdot Y=-u_0^2,\ Z=t u_0\). This time take
\[
                         |t|=M S,\qquad |u_0|=J/S
\]
for arbitrary fixed \(M>0\). Then \(2\lambda^2=t^2+\bar P\), \(a=P-u_0^2\bar P/(t^2+\bar P)=P+O_M(h^2)\), and \(u=O_M(h)\), with \(|\lambda|/S\) in a compact annulus. Hence (9) bounds both regular sums by \(e^{o(S)}\). Cauchy for \(p=j+|m|\) gives
\[
                |f_{jm}|
                 \le C^{j+1}j! e^{o(j)}
                        (M j)^{-j-|m|}(T^2/j)^{-j+|m|} .
\]
Thus
\[
            (j! |f_{jm}|)^{1/j}
               \le C^{1+1/j} e^{o(1)}
                      M^{-1-|m|/j}(j/T)^{2q}.
\]
The constant \(C\) is independent of \(M\), which is fixed before taking limits. Our supposed boundedness and arbitrarily large \(M\) contradict (2). This proves (3).

By (1) and the definition of \(L_*\), sequences (2) do exist, by diagonal extraction. For any such sequence \(q>0\) eventually. Choose \(T_-\) the largest list entry at most \(j\exp(-1/\sqrt q)\), which tends to infinity since \(q\log j\to\infty\). The list is locally finite and unbounded. The next entry \(T_+\) cannot have a subsequence \(T_+/j\to0\), since along it \(q\log(j/T_+)\le\sqrt q\), contradicting (3). Thus \(T_+\ge c_1 j\) eventually. Apply (3) to \(T_-\) to obtain \(q\log(T_+/T_-)\to\infty\). This proves the remaining assertions.
###### Appendix I. The fixed-axis theorem and its complete supporting proofs

###### A fixed measured axis for all scales of nonpolar return

###### Statement

Use the single experiment and the hypotheses of the all-scales theorem reproduced in Appendix I. The sound-soft material is a bounded nonempty path connected open set with connected smooth compact one-sided embedded full boundary and connected full exterior. The topology is arbitrary. The preassigned incident is exactly \(e^{ik d\cdot X}\), \(k>0,\ |d|=1\). The outgoing correction has leading term \(e^{ikr}F(\theta)/(4\pi r)\). In a real orthonormal frame \(n,v_0,d\), put
\[
 w=n+i v_0,\quad B=\bar w/2,\quad w(u)=w+ud-u^2B/2,\quad
 X=\lambda^2 w(u)+aB,\qquad Z=d\cdot X=\lambda^2u .
\]
The totals are \(e^{\pm ikZ}-A_\pm\), from the physical solution and its conjugate with common marked distances. As in Appendix I, require that the lines \(w(u)\cdot y=a\) miss the wall on a neighborhood of a closed offset disk \(\bar D\) times \(|u|\le b\), with coherent leading square roots of \(2(a-w(u)\cdot y)\) over the wall, holomorphic in the parameters. Allow both signs of \(\lambda\). Suppose the common zero divisor has unbounded \(|\lambda|\) over a compact subset of \(D\times\{0<|u|<b\}\).

Then the center \(P\) and the signed holomorphic slope \(c(a)\), \(c^2=2(a-P)\), \(P\notin D\), of Appendix I are **fixed on the entire sequence of scales**. In particular with \(\lambda=Rv,\ u=\zeta/R\), as positive real \(R\to\infty\),
\[
  R^{-1}\log |A_\pm(Rv,a,\zeta/R)|\ \longrightarrow\
                          \pm\Re(ik c(a)v)                          \tag{1}
\]
in local \(L^1\) on \(\mathbb C^*\times D\times\mathbb C\), with the separate moving slices of Appendix I. The regular sums
\(J_\pm=A_\pm(\lambda,a,u)+A_\pm(-\lambda,a,u)\) satisfy
\[
  R^{-1}\log|J_\pm(Rv,a,\zeta/R)|\ \longrightarrow\
                 |\Re(ik\sqrt{2(a-P)}\,v)|                         \tag{2}
\]
in local \(L^1\) on \(\mathbb C^*\times\mathbb C\times\mathbb C\), with the regular sums interpreted by their entire extensions. The corresponding upper bounds have vanishing slack uniformly on compact subsets.

For the real point \(o\) with \(w\cdot o=P,\ d\cdot o=0\), set \(f(\theta)=e^{ik\theta\cdot o}F(\theta)\). In orthonormal spherical harmonics of degree \(j\), weight \(m\) about \(d\), for every \(\delta>0\) there is \(C_\delta<\infty\) with
\[
                    |f_{jm}|\le C_\delta \delta^j
                                  \frac{j!}{(j+|m|)!}.              \tag{3}
\]
The transverse point satisfying (3) is unique for this column, hence the physical axis is independent also of the chart or realizing body giving such an escape. The sign of \(c\) uses the chosen marking. These statements give neither the existence of the escape for a real comparison nor a solution of the original uniqueness question.

###### Proof

We refer to the first theorem of Appendix I as the scale theorem, and to its first appended theorem as the count theorem. We use their proofs as well. We first compare one high label with the mean of *all* the labels up to a comparable cutoff. The comparison uses the modulus of the individual fields on disks of heights, and a Fourier coefficient of a proper trace. A summable change of the mean will fix the axis. The argument for extension of the resulting rates to the entire regular waves and recovery of the coefficients uses the native author arguments 75-RIG1–3, which we detail below.

###### A uniform disk free of individual zeros

Use the signed list \(H\) of the count theorem. Shrink offsets to any compact subdisk with margins and use the estimates there, including the fixed reference offset in a larger subdisk if needed. Write \(J=|H|\) in this part only and \(T=\sqrt J\). For the simple graph \(Z_H\) on \(A T<|\lambda|<c_0 J\) define \(b_H(a)\) to be the constant Laurent coefficient of
\[
                     (Z_H-H)/\lambda .
\]
This quotient is uniformly bounded. Cauchy on inner and outer circles gives
\[
           Z_H=H+\lambda b_H +O(T+|\lambda|^2/J)                    \tag{4}
\]
on \(2A T<|\lambda|<c_0 J/2\), enlarging \(A\) and decreasing \(c_0\) initially to have margins. Along any sequence of high labels take a subsequence of fixed sign \(\sigma\) on which the scale theorem applies at \(R=J\). Then \(b_H\to c(a)\) locally uniformly, by taking the coefficient at a fixed small positive ratio \(|\lambda|/J\) and using the limiting graph \(\sigma+c(a)v\). This \(c\) could so far depend on the subsequence.

We need the following fact, also related to native 75-TR4(B) and 75-LOW3. With \(S=J^{7/8}\) there is a constant \(\gamma>0\) such that on
\[
             |\lambda|=S,\qquad |Z-H|<\gamma J                     \tag{5}
\]
neither correction \(A_\pm\) has a zero, uniformly on the indicated offset compact for all sufficiently high labels. This is stronger than isolation of a common zero.

Here is the verification. It suffices to get such a fixed disk on a further subsequence of every sequence, since failures with radii tending to zero would otherwise be possible. Use the extraction above and write
\[
 h=J/S^2,\quad \lambda=S\sqrt\sigma\,v,\quad
 \rho=\sigma v^2,\quad u=h\zeta,\quad Z=J\rho\zeta .
\]
Use local inverse charts. For \(v\) on compact annuli (4) gives the graph in the form
\[
 \zeta=\sigma/\rho+(S/J)(c(a)\sqrt\sigma\,v/\rho+o(1)).
\]
By holomorphic convergence on products with margins this can be inverted locally as \(\rho=f(a,\zeta)\to\sigma/\zeta\). The data and equation for \(V_\pm=\sqrt\rho A_\pm\) are
\[
 \begin{split}
 &(\partial_\rho\partial_a+\epsilon\rho^{-2}\partial_\zeta^2
                          +k^2 S^2/2)V_\pm=0,\qquad
                         \epsilon=1/(2S^2 h^2)\to0,\\
 & V_\pm|_f=\sqrt f\,e^{\pm ik H}e^{\pm S q},\qquad
 q=ik(Z_H-H)/S\longrightarrow ik c(a)\sqrt\sigma\,v|_{\rho=\sigma/\zeta}.
 \end{split}                                                       \tag{6}
\]
The signs of the inverse coordinates are understood on each local chart.

The full log rates divided by \(S\) have compact upper bounds \(C|v|+o(1)\) independent in the limit of \(\zeta\) by the marked layer formula. The data prevent collapse. Every simultaneous plurisubharmonic subsequential limit \(F_\pm\) is independent of \(\zeta\) by Liouville. From the trace data at each base point and the upper limit property it is at least \(\pm\Re(ik c(a)\sqrt\sigma\,v)\).
At any smooth upper contact in \(\rho,a\) for either limit the covector satisfies \(p_\rho p_a=-k^2/2\) with the real differential convention of Appendix I. Indeed also test in \(\zeta\), strictify quadratically at a chosen lift and maximize against the log rates. The maximizing points approach contact and the values converge by submeans and local \(L^1\) convergence. At such points the first log derivatives divided by \(S\) are exactly the complex test covectors. After demodulation by the corresponding linear exponent and normalization to value one, the holomorphic solution has zero gradient and modulus at most \(\exp(C S|\Delta|^2)\) on a fixed small ball, as in the disk argument of Appendix I. Cauchy bounds the demodulated second derivatives by \(O(S)\). Substitution into (6) and division by \(S^2\) give the assertion since \(\epsilon\to0\).

If there is strict excess over the lower bound, a smooth upper contact in strict excess exists by maximizing against a large positive quadratic about that point in a small closed ball. Its \(a\)-derivative is nonzero. Apply the rectangle integration estimate in the proof of (5) of the count theorem, now to the actual field (6) with no residual. Specifically fix the center at contact and use \(\zeta_0=\sigma/\rho_0\). Moving \(a\) a distance \(l\) in the decreasing direction of the upper test lowers the upper bound by at least \(c_1 l\) there, on \(\rho,\zeta\) disks of radii constant multiples of \(l^2\). The trace on the moving graph in the same neighborhood also has a strict loss by the starting excess. Thus both initial data have the required loss for small fixed \(l\) and sufficiently late indices. The nested integrations use \(f_a=o(1)\) and bounded \(f_\zeta\), giving the same bound
\[
           \frac{(C l^3)^j}{(j!)^2}
                     (k^2S^2/2+C\epsilon j^2/l^4)^j
\]
in the \(j\)-th iterate and cost \(O(l^{3/2})\) in rate. This contradicts attainment of the contact, exactly as in that estimate. Consequently (4) of the count theorem's proof holds on this sequence with its scale denoted by \(S\) and \(C(a)=ik\sqrt\sigma\, c(a)\).

All inputs to the analytic phase and amplitude argument for (5) there have now been verified. In its notation \(\eta^{-2}=\zeta\) and \(z=v/\eta\) near \(1\) on the graph. In particular \(C^2=-2\sigma k^2(a-P)\), the limiting phase has nonzero offset derivative, the graph and trace converge holomorphically, and the two full upper rates have the required signs. The construction and error estimate there give \(A_+A_-\to z^{-4}\) on a fixed neighborhood of the graph. Since \(z^2=Z/H\), a finite cover of the unit \(v\) circle and offset compact gives (5).

###### Comparing the new slope with the old mean

Fix \(|\lambda|=S\) and an offset. Center disks in the \(Z\)-variable at the actual root \(Z_H\). Use
\[
               u_\pm(Z)=S^{-1}\log|A_\pm(\lambda,a,Z/\lambda^2)|.
\]
In this paragraph \(u_\pm\) denote real functions. They are subharmonic with a common constant upper bound on the disk of radius \(c_2 S^2\), by the clear layer chart, since \(J=o(S^2)\). At the center they have values \(\pm\Re(ik Z_H)/S=O(1)\), since \(H\) is real. They are harmonic on the disk of radius \(4r\) with \(r=\gamma J/10\), by (4)–(5). For either sign let \(M(t)\) be the maximum on the disk of radius \(t\). Convexity of \(M\) in \(\log t\), with the given uniform upper bound and lower bound at the center, gives for each fixed \(K_1\ge 2\)
\[
                M(K_1 r)-M(r)\le C(K_1)/\log J .
\]
Indeed \(\log(c_2 S^2/r)=(3/4)\log J+O(1)\). Apply Harnack on the disk of radius \(2r\) to \(M(2r)-u_\pm\), comparing the center to a maximum point for \(M(r)\). Thus \(M(2r)-u_\pm(Z_H)=O(1/\log J)\). Combining the two estimates and choosing \(K_1\) large enough gives, for all \(|Z|\le 6J\),
\[
             u_\pm(Z)\le \pm\Re(ik Z_H)/S + C/\log J .
\]
At every common zero in this disk both incident values are attained. Subtracting the consequences for their imaginary heights and using (4) gives
\[
               |\Im(Z-b_H\lambda)|\le C S/\log J.                   \tag{7}
\]
All constants are uniform on the compact offset disk. No count or separation for the zeros of one individual field away from (5) was used.

For a large good level \(L\) in the count theorem, let \(D_L=n(L)+d_0\) be its proper degree on \(A_1\sqrt L<|\lambda|<c_1' L\), and let \(W_L\) be the **sum** of the \(Z\) values with their multiplicities inside the rectangle \(|\Re Z|<L\) in that proof. It is holomorphic in \(\lambda,a\), including at branching, by the finite projection and symmetric functions of the roots. Let \(P_L\) be its Laurent coefficient of \(\lambda^1\), and put \(m_L=P_L/D_L\), for levels high enough to have positive degree. For any two large good \(L<L'\),
\[
            P_{L'}-P_L=\sum_{L<|H'|<L'} b_{H'} .                     \tag{8}
\]
Indeed for \(L'\le4L\) compare on the common circle \(|\lambda|=2A_1\sqrt{L'}\) as in the count theorem's proof of (8), enlarging \(A_1\) beforehand. The added points are precisely the corresponding simple graphs there. Take Laurent coefficients. For general levels chain the comparisons by good levels with successive ratios at most four, which exist by the count theorem.

For our \(J=|H|\) take any good \(L\in[2J,4J]\). The whole group of \(D_L\) roots on \(|\lambda|=S\) is within \(|Z|\le6J\) by the strip bound of the count theorem. Hence
\[
          |\Im(W_L/D_L-b_H\lambda)|\le C S/\log J
                              \quad (|\lambda|=S).
\]
The coefficient \(d_{-1}\) of \(\lambda^{-1}\) in \(W_L/D_L\) has modulus \(O(J^{3/2})\) by Cauchy at \(|\lambda|=2A_1\sqrt L\), where the mean is \(O(J)\) by the same strip bound and cutoff. Taking Fourier frequency \(+1\) on \(\lambda=S e^{i\theta}\) in the imaginary part gives
\[
    |(m_L-b_H)S-\overline{d_{-1}}/S|\le 2C S/\log J.
\]
In particular
\[
                      |m_L-b_H|\le C'/\log J                       \tag{9}
\]
since \(J^{3/2}/S^2=J^{-1/4}\). The small negative coefficient after rescaling is important. Control of an imaginary part alone on one circle would not generally give (9).

To see the summability, order all high labels by increasing magnitude, resolving ties arbitrarily, starting after a fixed good cutoff \(L_0\) of positive degree. Write \(H_j\) for this enumeration. With \(D_0=D_{L_0}\) put
\[
            m_j=\frac{P_{L_0}+\sum_{i=1}^j b_{H_i}}{D_0+j}
\]
in this paragraph, using integer subscripts for the enumerated means. The functions are uniformly bounded on each compact disk. By (8), the good-level mean in (9) for \(H_j\) coincides with one at index \(j+O(1)\), since the number of labels in \([|H_j|,4|H_j|]\) in absolute value is bounded by relative separation. Thus the difference between that mean and \(m_j\) is \(O(1/j)\), by boundedness. The same separation gives \(j=O(\log |H_j|)\). It follows from (9) that
\[
      |b_{H_j}-m_j|=O(1/j),\qquad
      |m_j-m_{j-1}|=\frac{|b_{H_j}-m_j|}{D_0+j-1}=O(1/j^2).          \tag{10}
\]
Consequently both the means and the individual \(b_H\) tend to the same holomorphic function \(c\) locally uniformly. The coefficient extraction from (4) at label scales gives \(c^2=2(a-P)\) with \(P\notin D\). The argument on an exhaustion is consistent because the large simple graphs agree on overlaps.

Take now **any** sequence of scales and a subsequence of the scale theorem, with putative slope \(\tilde c(a)\). For the trace argument (7) there, on a fixed annulus about \(|v|=1\), use a good level \(L\in[C_3 R,2C_3 R]\) for sufficiently large fixed \(C_3\). The bounded central \(z=Z/R\) values belong to boundedly many groups away from \(z-\tilde c v=0\) at any fixed positive tolerance, each nonzero limiting label having degree one. This follows from the compact convergence to the scaled label set and the simple graph conclusion there, since away from zero only finitely many labels are possible in a compact range. Equivalently in a gap all the values collapse. Thus \(W_L/(R D_L)\to\tilde c(a)v\) uniformly on the unit circle, as \(D_L\to\infty\). Its coefficient of \(v^1\) is \(m_L\to c\), proving equality of slopes. This proves (1) and the slices by the subsequence principle.


###### Whole-plane continuation of the rate of the regular sum

The two opposite markings reverse every distance, so \(J_\pm\) are integrals of the entire kernel proportional to \(\sin(k r_y)/r_y\), where \(r_y^2=(X-y)^2\). This gives entire regular Helmholtz solutions with no need to continue a single marking through the projection of the wall. In the variables of (2),
\[
                 r_y^2=2R^2v^2(a-w(\zeta/R)\cdot y)+(aB-y)^2 .
\]
By \(|\sin(k r)/r|\le k e^{k|\Im r|}\) and compactness, the rates have upper bound in the limit
\[
             \max_{y\text{ on the wall}}
                            |\Re(ik v\sqrt{2(a-w\cdot y)})| .
\]
This applies uniformly with vanishing slack on compacta, including where the square root vanishes. For \(a\in D\), (1) evaluated at opposite \(v\)'s gives opposite rates, so the larger exponential dominates in measure off the real equality set, which has measure zero. Thus no subsequence collapses. Each plurisubharmonic limit \(I_0\) is independent of \(\zeta\) by Liouville, is even in \(v\), and equals the right side of (2) on \(D\) by equality of representatives. At smooth upper contacts in \((\rho=v^2,a)\) it satisfies \(p_\rho p_a=-k^2/2\) by the constant-coordinate contact calculation of Appendix I, which only needs the Helmholtz equation. In particular these assertions apply on the whole offset plane. The last upper bound is \(O((1+\sqrt{|a|})|v|)\), and for large \(|a-P|\) it is at most the right side of (2) plus \(K |v|/\sqrt{|a-P|}\).

We give the rigidity argument for this upper bound in detail. Take \(I\) to be the upper semicontinuous regularization of \(\sup_{t>0} I_0(tv,a)/t\). This is plurisubharmonic by local uniform upper bounds and submeans (on shrinking translations of a fixed disk one can pass to the upper limit by reverse Fatou). It is positively homogeneous of degree one in \(v\), is even, and satisfies the same bounds and equality on \(D\). It has the same upper contact rule. Indeed the two covectors for a dilate are scaled by \(t\) and \(1/t\) respectively. At a strictified upper contact for the envelope take points and individual dilates approaching its value and maximize their difference from the test on a closed ball. The maximizing points converge to contact by upper semicontinuity of the envelope.

Pass to
\[
              b'=1/(a-P),\qquad \eta=ik\sqrt{2(a-P)}\,v ,
\]
and denote the resulting function by \(G(\eta,b')\). In the rest of this section write \(b\) for \(b'\). This is well defined by evenness, and plurisubharmonic. For small \(|b|\),
\[
                  G(\eta,b)\le |\Re\eta|+C|\eta|\,|b| .             \tag{11}
\]
We use the removable upper extension across \(b=0\) and \(\eta=0\). For each \(b\) the function is convex nonnegative in \(\eta\) and Lipschitz with constants uniform on compact \(b\) sets. In fact an even positively one-homogeneous subharmonic function, unless identically minus infinity, is convex and nonnegative. Writing it as \(r h(\theta)\) gives \(h''+h\ge0\) in distributions. Smooth by angular convolution. The tangential second derivative is nonnegative with radial direction in the Hessian kernel. Also \(h(\theta)+h(\theta+\pi)\ge0\) by integration of \(h''+h\) against a nonnegative half-sine. This proves convexity through zero and nonnegativity by evenness, and the result for the original function follows by distributional convergence and subharmonic representatives. Almost all slices are noncollapsed by local integrability, so joint upper semicontinuity gives nonnegativity everywhere, and the argument applies to all slices. The bound by a constant times \(|\eta|\) on compact \(b\) sets now gives the Lipschitz assertion by subadditivity.

At an upper test at nonzero \(\eta,b\) write \(T=2\partial_\eta G\), with derivatives of a real function at contact denoting derivatives of the test. Convexity in \(\eta\) gives a supporting covector with \(\Re(\eta T)=G\). In the new coordinates the rule becomes
\[
                  2 b\partial_b G=\eta(T-1/T)/2.                    \tag{12}
\]
Indeed \(p_\rho=\eta T/(2\rho)\), \(p_a=b\eta T/2-2b^2\partial_b G\).

We record two upper-test facts. A test after fixing some coordinates can be lifted to nearby full contacts by making the restricted test strict with a quartic, adding to it a large quadratic penalty in the frozen coordinates and maximizing the difference on a small closed ball. By compactness and upper semicontinuity the contacts, values and free derivatives converge to the prescribed ones. At differentiability points of a locally Lipschitz function nearby upper contacts can recover the first derivative by the shrinking quadratic argument in Appendix I. Also if every upper test of a locally bounded upper semicontinuous function has nonnegative derivative in one real coordinate, the function is nondecreasing in that coordinate. Freeze the other coordinates as just described. If there is a drop between two points, subtract an affine function of small negative slope retaining the drop, and also subtract a small positive multiple of the reciprocal distance to a point just left of the first one. The difference still drops between the points and tends to minus infinity at the pole. An interior maximum supplies a test of negative derivative, impossible. For zero test derivatives use both orientations.

At a positive upper contact of \(G(i,b)\), lift to (12). A limiting \(T\) is bounded by the slice Lipschitz estimate and nonzero by \(\Re(iT)=G(i,b)>0\). The derivative in \(\log |b|\) is \(G(i,b)(1+|T|^{-2})/2\ge0\). At zero the derivative is zero by nonnegativity. Hence \(G(i,b)\) is nondecreasing along each ray from zero. On the open offset disk of equality it vanishes. Thus it vanishes on an open angular sector down to zero. There by evenness, homogeneity and subadditivity \(G(\eta,b)=g(b)|\Re\eta|\). On \(\Re\eta>0\) its Levi matrix has zero \(\eta\bar\eta\) entry, so the mixed entries vanish by positivity and \(g\) is constant on a connected such sector touching the equality disk. This uses positivity of the matrix of distributional measures, equivalently smoothing locally on smaller products. Thus \(G=|\Re\eta|\) on that sector and at \(b=0\) by (11).

On compact subsets of \(\Re\eta>0,\ B'\in\mathbb C\) we claim the locally uniform upper estimate
\[
                 \limsup_{t\downarrow0}
                    \frac{G(\eta,tB')-\Re\eta}{t}\le0.              \tag{13}
\]
These plurisubharmonic functions are locally bounded above by \(C|\eta|\,|B'|\) by (11), and are zero on the fixed open sector in the \(B'\)-variable on compact sets for small \(t\). Any sequence admits a subsequential limit \(J_0\) with that upper bound and equality to zero on the sector. Strictify upper contacts, obtain approaching contacts by local \(L^1\) convergence and submeans, and substitute \(T=1+t\cdot 2\partial_\eta\mathrm{Test}\) in (12). Division by \(t\) yields at upper tests for \(B'\ne0\)
\[
                 B'\partial_{B'} J_0=\eta\partial_\eta J_0.
\]
In coordinates \((s=\eta B',\eta)\) both real \(\eta\) test derivatives vanish. Apply the zero-derivative fact to \(\max(J_0,-m)\) and then let \(m\to\infty\). Connected fibers give \(J_0=j_0(s)\), where \(j_0(s)=J_0(1,s)\) is subharmonic and bounded above by \(C|s|\), with removable upper extension at zero. It is zero in an angular sector of opening strictly greater than \(\pi\), since the fixed open sector in \(B'\) is multiplied by the whole right half-plane. On a sector of opening \(\alpha<\pi\) containing all remaining directions in its interior, compare with \(\varepsilon |s|^p\cos(p\arg(s/s_0))\) about its bisector \(s_0\), with \(1<p<\pi/\alpha\). This harmonic function is positive in that sector, dominates on large circles and suffices on the sides and at zero. Let \(\varepsilon\downarrow0\), then use the maximum principle on the whole plane to conclude \(j_0=0\). This proves (13) by the upper limit property.

Set \(H(\eta,b)=\max_{|\omega|=1}G(\eta,\omega b)\). It is plurisubharmonic, with (12) at upper tests by an attaining rotation. It is nondecreasing and convex in \(\log|b|\) at each \(\eta\), with limit \(|\Re\eta|\) at zero by the sector and (11). Put \(h(r)=H(1,b)\), \(r=|b|\). At an upper test in log radius, lift the angularly constant test in \(\eta\). The limiting \(T\) has \(\Re T=h\ge1\). The imaginary part of (12) gives \(\Im T=0\), so \(dh/d\log r=(h-1/h)/2\) at upper tests and almost everywhere by local convexity in log radius. Hence \(h^2=1+A r\) with \(A\ge0\), and (13) gives \(A=0\).

Finally \(m(r)=\max_{|\eta|=1}H(\eta,b)\) is continuous and convex nondecreasing in log radius. Where \(m(r)>1\), at a radial upper test choose an attaining \(\eta=e^{i\theta}\). Multiplying that test by \(|\eta|\) gives a full test with \(T=m e^{-i\theta}\). Since the left side of (12) is real, \(\sin(2\theta)=0\). The horizontal choices are impossible by \(h=1\). Therefore \(i\) is a maximizing direction, by evenness. Such test radii are dense in the open set \(m>1\) by approximation at differentiability points, so the conclusion holds throughout it by continuity.

At any such radius put \(u(\theta)=H(e^{i\theta},b)\), which is Lipschitz and \(>1\) near \(\pi/2\). At differentiability points there, lift approaching angular upper tests (using homogeneity in the modulus of \(\eta\)) to full tests. The covector satisfies \(e^{i\theta}T=u-i u'\) in the limit. The left side of (12) is real, since the \(b\) angle does not enter \(H\). Thus
\[
          (-u')(u^2+(u')^2+\cos 2\theta)=u\sin 2\theta .
\]
Just to the left of \(\pi/2\) this forces \(u'<0\) almost everywhere, contradicting the maximum at \(\pi/2\). Hence \(m\le1\) everywhere. The bounded convex function \(H(i,b)\) of the whole log radius is constant, and so zero by its limit at zero. Thus \(G(i,b)=0\) everywhere. The earlier convexity and Levi argument gives \(G=|\Re\eta|\) globally. Equality at \(a=P\) for \(I\) follows by plurisubharmonic representatives.

Returning to \(I_0\), for fixed nonzero \(v\) it lies below the claimed harmonic function in \(a\) on the connected plane slit along the ray where the right side of (2) vanishes. Equality on an open part in \(D\) and the strong maximum principle give equality throughout this slit plane. Equality of subharmonic representatives yields (2) everywhere. This proves the claimed convergence and upper bounds.


###### From the regular waves to the measured axis

On the real sphere the signed layers and the convention for \(F\) give
\[
        J_+(X)=-\frac{ik}{8\pi^2}\int_{S^2} F(\theta)e^{ik\theta\cdot X}\,d\theta .
\]
Indeed if \(A_+=\int e^{ik r_y}/r_y\,d\mu(y)\), then \(F=-4\pi\int e^{-ik\theta\cdot y}d\mu(y)\) and the two markings sum to \(2i\int\sin(k r_y)/r_y\,d\mu(y)\). The other sign has the reflected conjugate formula. Both identities extend to all complex \(X\).

Put \(X=o+Y\) on the null cone parametrized by
\[
           \bar w\cdot Y=t^2,\qquad w\cdot Y=-u_0^2,\qquad
                                      d\cdot Y=t u_0 .
\]
On \(|t|=M R,\ |u_0|=1\) for any fixed positive \(M\), \(2\lambda^2=t^2+\bar P,\ Z=t u_0\) and \(a=P-u_0^2+Z^2/(2\lambda^2)=P+O(R^{-2})\). Since \(R u\) stays bounded, both regular waves cost \(\exp(o(R))\) on the whole torus by (2).

For clarity the coefficients \(P_{jp}(\theta)=[t^p u_0^{2j-p}](\theta\cdot Y)^j\) are spherical harmonics of degree \(j\) and weights \(p-j\) (up to the common choice of orientation), with
\[
       \|P_{jp}\|_2^2
         =\frac{4\pi\,j!\binom{2j}{p}}{2^j(2j+1)!!}.
\]
Nullity gives harmonicity, rotations give the weights from the three monomials, and orthogonality separates them. To check the normalization, integrate \(|\theta\cdot Y|^{2j}\) by polarizing the identity \(\int(\theta\cdot x)^{2j}d\theta=4\pi(x^2)^j/(2j+1)\). Nullity leaves \(4\pi j!(Y\cdot\bar Y)^j/(2j+1)!!\) with \(Y\cdot\bar Y=(|t|^2+|u_0|^2)^2/2\), giving the formula. Thus the reciprocal norm costs at most \(C^{j+1}\). Taking \(R=j\) and \(p=j+|m|\), the two signs give the two angular weights (the densities are \(f\) and its conjugate). Cauchy applied to the regular waves, using that total degree \(2j\) only receives the indicated exponential term of order \(j\), gives
\[
          |f_{jm}|\le C^{j+1}j! e^{o(j)}(M j)^{-j-|m|}.
\]
Since \((j+|m|)!\le(2j)^{j+|m|}\), arbitrary \(M\) yields (3) after absorbing finite orders.

Lastly the compact physical source formula and Taylor expansion on the real sphere give \(|f_{jm}|\le C^{j+1}/j!\), by orthogonality to every degree below \(j\). At a fixed real nonpolar latitude, use the complexified azimuthal parameter \(\xi=e^{i\varphi}\). On \(|\xi|=R\) or \(1/R\) a normalized harmonic costs at most \(C\sqrt{2j+1}R^{|m|}\) by the real addition identity and its weight. For \(0<\delta<1/2\), sum (3) using \(j!/(j+|m|)!\le1/|m|!\) and \(\sum_{j\ge m}(2j+1)^{1/2}\delta^j\le C(2\delta)^m\) for \(m\ge0\) and \(\delta\le1/4\). This gives a bound \(C'_\delta e^{2\delta R}\), hence exponential type zero at both ends. Equality with the holomorphic latitude continuation follows from local uniform convergence and equality on the real circle. The compact source estimate also gives such local convergence before using (3).

Choose a latitude on which the field is not identically zero. Such a latitude exists by exterior uniqueness for zero far field and impossibility of the incident plane vanishing on the wall. For different transverse centers the ratio of the two centered patterns away from zeros is \(\exp(A\xi+B_1/\xi)\) with \(A\ne0\) by reality of their transverse difference. Thus one pattern is exponentially small on an arc of fixed positive angular measure at every large radius \(R\), with log modulus at most \(o(R)\) everywhere on that circle. Its circular log mean would be \(\le-c_4 R\), impossible as the finite circular log mean is convex in \(\log R\) by subharmonicity and bounded below by an affine function of \(\log R\). This proves uniqueness of the axis. A change of orthonormal transverse frame preserves (3), since it changes phases or exchanges the two weights.

###### Appendix I. The scale theorem and its complete supporting proofs

###### A characteristic disk test and the two physical growth rates at every axial scale

###### Statement

We use the original three-dimensional Dirichlet experiment. The nonempty bounded open material is path connected, the entire one-sided embedded compact smooth boundary is connected, and the full own exterior is connected. No topological restriction is imposed. The incident field is only the prescribed unit plane \(e^{ikd\cdot X}\), \(k>0,\ |d|=1\). The outgoing correction has far-field convention \(e^{ikr}F/(4\pi r)\). Write the two totals as \(U_\pm=e^{\pm ik Z}-A_\pm\), using the physical field and its conjugate with the same marked distances. Here
\[
 w=n+i v_0,\quad B=\bar w/2,\quad
 X=\lambda^2(w+ud-u^2 B/2)+aB,\quad Z=d\cdot X=\lambda^2 u
\]
for a real orthonormal frame \(n,v_0,d\). Use the full hypotheses of the count theorem in the appendix. In particular on a neighborhood of \(\bar D_a\times\{|u|\le b\}\), \(D\) a bounded disk and \(b>0\), the lines
\((w+ud-u^2B/2)\cdot y=a\) miss the physical wall and the leading square roots are coherent on the wall. The radial variable \(\lambda\) includes its sign. Suppose \(|\lambda|\) is unbounded on the common zero **divisor** over a compact subset of the nonpolar part \(a\in D,\ 0<|u|<b\). Use the signed real labels \(H\) of the appendix.

For **every** sequence of positive real \(R\to\infty\), including scales arbitrarily far in ratio from every label magnitude, there is a subsequence with
\[
 \begin{gathered}
 \lambda=R v,\quad u=\zeta/R,\quad Z=R z,\quad z=v^2\zeta,\\
 \frac1R\log |A_\pm|
       \longrightarrow \pm\Re(ik\,c(a)v)
      \quad\text{in } L^1_{\rm loc}
      (\mathbb C_v^*\times D_a\times\mathbb C_\zeta),                 \tag{1}\\
 c(a)^2=2(a-P),\qquad P\notin D,
 \end{gathered}
\]
where \(c\) is holomorphic. The same conclusion in the two remaining variables holds on slices \(a=a_R\to a_0\in D\), with \(c(a_0)\), and on slices \(v=v_R\to v_0'\ne0\), with \(v_0'\) in the formula. The slice assertions are separate.

Here are more precise statements about the common divisor. On bounded scaled sets over compact parts of \((v,a)\), write \(y=z-c(a)v\). On further extraction the nonzero finite accumulation values of the scaled reference list \(H/R\) form a discrete relatively separated real set \({\cal L}\) away from zero (possibly empty). The distance of every common divisor value \(y\) to \(\{0\}\cup{\cal L}\) tends uniformly to zero there. At any \(\ell\in{\cal L}\) a fixed sufficiently small disk about \(\ell\) in \(y\) contains one simple graph, converging locally uniformly to \(y=\ell\). In particular each high label admits, on subselection at \(R=|H|\), a holomorphic graph over every prescribed compact radial annulus in \(v\) and smaller offset disk, with \(z\to\operatorname{sign}(H)+c(a)v\). Taking a local root in \(v\) gives exact intersections at \(Z=0\) for late indices. On the other hand, in the gaps where the ratio from \(R\) to every label magnitude tends to infinity in one direction or the other, **all** bounded scaled common divisor values have \(y\to0\).

The statements concern complex continuation. The center in (1) is allowed to depend on the sequence. They neither imply a point source nor assert that a real equal-data comparison gives the required escape. These are auxiliary conclusions only.

###### Proof

We use the count and separation theorem reproduced below, including its proof of the moving residue. The central mean and the offset compatibility calculation at a critical graph draw on the native author records 75-CT1 and 75-ADJ2–3. We prove the needed facts here. In particular we give a direct maximum argument for the constant-coefficient equation which also works at characteristic contacts and on collapsed families with growing degree.

###### A disk on which a holomorphic solution cannot be exponentially small

Let \(M\) be a constant symmetric matrix in fixed complex coordinates \(X\), write \(D_M=\sum M_{ij}\partial_i\partial_j\), and suppose
\[
                       (D_M+k^2 R^2)f_R=0 .
\]
Suppose at the origin the rates \(R^{-1}\log|f_R|\) admit the uniform upper estimate on a fixed ball
\[
              m+\Re(p\cdot X)+C|X|^2+o(1),                         \tag{2}
\]
and the height \(m\) is attained in the limit at points tending to zero. Then \(p^t M p=-k^2\). Moreover there are points \(X_R\to0\) and \(p_R\to p\) such that, on a fixed complex disk about zero in \(s\),
\[
      \frac1R\log|f_R(X_R+s M p_R)|
                    \longrightarrow m+\Re(s p^t M p)               \tag{3}
\]
uniformly. In particular these disks have no zeros for late indices. Everything is local, and additions of vanishing errors in (2) are harmless.

Maximize the rate minus \(\Re(p\cdot X)+(C+1)|X|^2\) on the closed ball, taking \(C>0\). The maximizers \(X_R\) tend to zero with rate tending to \(m\). Set \(p_R=p+2(C+1)\overline{X_R}\). Then
\[
  g_R(H)=\frac{f_R(X_R+H)}{f_R(X_R)}e^{-R p_R\cdot H},
  \qquad |g_R(H)|\le e^{(C+1)R|H|^2},\quad
                   g_R(0)=1,\quad \nabla g_R(0)=0 .
\]
The equation at the origin and Cauchy at radius of order \(R^{-1/2}\) give \(b_R=R(p_R^tM p_R+k^2)/2=O(1)\). The conjugated equation is
\[
           (\partial_{M p_R}+b_R)g_R=-D_M g_R/(2R).
\]
All coefficients commute. Thus the Taylor coefficient of \(s^j\) of \(e^{b_R s}g_R(s M p_R)\) is precisely
\[
                     \frac{(-1)^j D_M^j g_R(0)}{(2R)^j j!}.
\]
For \(1\le j\le c_0R\) its modulus is at most \(C_1^j\) by Cauchy on polydisks of radii \(c\sqrt{j/R}\), using
\((2j)!/(j!j^j)\le 2^j\). Choose the constants to stay in the original ball. For \(j>c_0R\), Cauchy on a fixed small \(s\) circle of radius \(r_0\) bounds it by \(\exp(C_2 R)r_0^{-j}\), also bounded by \(C_3^j\). On a sufficiently small fixed \(s\) disk the whole Taylor sum is within \(1/2\) of one. This proves (3).

###### Scaled coordinates and the contact rule

Take any sequence \(R\to\infty\). Write
\[
 l=v^2,\quad x=w\cdot X=a-\frac{z^2}{2l},\qquad
                      X=R^2 l w+R z d+x B.
\]
The letter \(X\) now again denotes physical coordinates. On either inverse chart in \(v\) for \(l\), the exact equation in \((x,l,z)\) is
\[
                (2\partial_x\partial_l+\partial_z^2+k^2R^2)A_\pm=0. \tag{4}
\]
Thus \(M\) exchanges the first two coordinates and fixes the third. In \((l,a,\zeta=z/l)\) the principal polynomial is \(2p_l p_a+p_\zeta^2/l^2\), by the chain rule. We always work over compact subsets avoiding \(v=0\).

Take simultaneous subsequential plurisubharmonic limits \(F_\pm\) of the rates on the full domain in (1). Indeed physical separation and the layer formula give the upper bound \(C|v|+o(1)\) on compact sets, with the same \(C\) independent of the compact. By (1) of the count theorem there are common points over a fixed base \((v,a)\) with bounded \(z\) on the sequence. Their two incident values exclude collapse to minus infinity. The upper limits have upper bound \(C|v|\), and are independent of \(\zeta\) by subharmonic Liouville. We use the plurisubharmonic representatives. Standard compactness, submeans and the resulting uniform upper limit property are also used and justified in the appendix.

At a smooth upper test \(T\) for one such \(F\) at \((l,a)\), write
\[
                dT=\Re(p_l\,dl+p_a\,da).
\]
It gives (2) in the coordinates of (4) after translation at **any** lifted point of that base. The attainment needed in (2) follows from local \(L^1\) convergence and submeans by shrinking balls slowly. The change of coordinates here is a fixed local biholomorphism. In particular
\[
                          p_l p_a=-k^2/2.                            \tag{5}
\]
Suppose that near the base point there is a limiting holomorphic graph \(z=G(l,a)\) of the common divisor. For the following rule it suffices that locally a nonempty finite proper family over \((l,a)\) converge to this graph in the sense that the maximum distance in \(z\) tends to zero. The degree may tend to infinity. Let \(g=G/l\). For the physical sign \(m'=+1\) or \(-1\), if \(F> \Re(m'ikG)\) at contact, then
\[
                         g_l p_a+g_a p_l=0.                          \tag{6}
\]
Indeed otherwise the limiting disk of (3) is transverse to \(\zeta=g\), by the principal polynomial in the new coordinates. The nearby disks meet the actual family arbitrarily near the center. To see this use the monic polynomial of the \(\zeta\)-values (local holomorphic coefficients by finite projection). On a small disk boundary in \(s\), replace every root by \(g\) of the current base, linearly, retaining the moving disk. This homotopy of the product is continuous even through branching, and is nonzero on that boundary. The winding is the positive degree times one by transversality. Thus the original product vanishes inside, on disks of any sufficiently small fixed radius. This contradicts (3) and the strict gap to the common incident values, taking the disk small. This argument uses no normal derivative datum and no noncharacteristic hypothesis on the graph.


###### A holomorphic mean and a compatibility condition

Denote \(N_R=n(R)\to\infty\) in the notation of the count theorem. Over each compact \(v\) annulus and smaller offset disk the sum of \(z_i=Z_i/R\) in \(|Z|\le M_1|\lambda|\), divided by \(N_R\), converges after extraction to
\[
                              c_*(a)v                               \tag{7}
\]
with \(c_*\) holomorphic on \(D\). Indeed by (7)–(8) in the proof of that theorem we can replace the linear disk count by a proper family over the compact with margins, using a good real cutoff \(L\in[C_4R,2C_4R]\) for \(C_4\) sufficiently large. The rectangle contains the disk roots and has only boundedly many extra roots, with bounded \(z_i\), by the count and proportional spacing. Thus the normalized holomorphic sum differs by \(o(1)\). These sums are locally bounded and their possible choices agree up to \(o(1)\) on overlaps. Montel extraction on an exhaustion gives a holomorphic limit. The same \(M_1\) can be used for all \(v\) annuli on a given offset compact, so its modulus is bounded by \(M_1|v|\), proving (7). From the values at common roots, the uniform upper limit property and averaging,
\[
                         F_\pm(v,a)\ge\pm\Re(ik c_*(a)v).            \tag{8}
\]

Suppose first there is a limit graph \(G\) as in (6). The same upper limit property gives \(F_\pm\ge\pm\Re(ik G)\). Write \(r=g_l,\ t=g_a\). On any region where \(rt\ne0\) define locally
\[
           b_1^2=k^2t/(2r),\qquad
           \alpha=b_1\,da-\frac{k^2}{2b_1}\,dl .
\]
If \(d\alpha\) is nowhere zero there, then
\[
                             F_\pm=\pm\Re(ik G).                    \tag{9}
\]
To prove this, suppose there is strict excess for one sign. Choose a constant \(h\) between the two values, on a small ball where the prescribed real part is \(<h\). Every smooth upper test of \(\max(F,h)\) has locally bounded gradient, since it is zero at a contact with the constant and otherwise is \(\pm\Re\alpha\) by (5)–(6).

Here are details of the regularity implication used also below. For an upper semicontinuous function with locally bounded upper-test gradients, maximize its value at \(X'\) minus \(m|X'-Y'|^2\) on the closed ball for \(Y'\) in a smaller ball. The functions here are locally bounded above and below. For large \(m\) the maximizers are interior and \(2m|X'-Y'|\) is uniformly bounded by the test condition. Comparing the suprema in both directions at nearby centers costs at most \(C|\Delta Y'|+m|\Delta Y'|^2\), hence \(C|\Delta Y'|\) by subdivision. The suprema decrease to the function by upper semicontinuity. Thus it is locally Lipschitz. At differentiability points, limits of upper-test differentials recover the differential: subtract the linear approximation and the penalty \(\varepsilon |X'-Y'|^2/r_1\) in a ball of radius \(r_1\) so small that the error is below \(\varepsilon r_1/2\), then maximize and send \(\varepsilon\) to zero.

There is now a nonempty open set with \(F>h\) on which \(dF=\pm\beta\) almost everywhere, \(\beta=\Re\alpha\). Thus \(dF\wedge\beta=0\), and exterior differentiation in distributions gives \(dF\wedge d\beta=0\). This is impossible as \(\beta\wedge d\beta\) has nonzero \((2,1)\) part \(\bar\alpha\wedge d\alpha/4\) in complex dimension two. This proves (9). If the conditions fail on a proper analytic subset, (9) extends by equality almost everywhere of the plurisubharmonic representatives with the smooth pluriharmonic functions.

###### At a high reference label

Take \(R=|H|\to\infty\), \(\sigma=\operatorname{sign} H\) fixed. By part 2 of the count theorem a simple graph \(Z_H\) exists from \(A\sqrt R\) up to \(c_0 R\) in \(|\lambda|\), locally uniformly in the offsets, with \(|Z_H-H|\le C|\lambda|\). By Montel on punctured disks we can assume its scaled limit is
\[
                G(v,a)=\sigma+c(a)v+O(v^2),\qquad c^2=2(a-P),
                     \quad P\notin D.                               \tag{10}
\]
To check the linear term, start the construction of the count theorem with the given reference intersections. Its isolated graph is the present one by uniqueness at the reference and on connecting annuli. In its notation the final reference real part \(T\) is \(\sqrt R\) (even a bounded shift would not affect the computation). For \(r_j=\sqrt{h_j}\to0,\ r_j\sqrt R\to\infty\), use its moving annulus \(\lambda=\sqrt{\sigma}(\sqrt R/r_j)v'\), \(|v'|\) comparable to one. There \(t/\sqrt R\to1\) and \(\eta=r_j/\nu=v'\sqrt R/t\to v'\). The graph over this circle can equivalently be obtained by solving for \(t\) near \(\sqrt R\) with \(\nu=\sqrt\sigma\,t/\lambda\): the displacement is \(O(1/r_j)=o(\sqrt R)\) on this annulus, so Rouché on a small fixed relative circle and the uniqueness in part 2 identify it. Equation (3) of the count theorem's proof gives
\[
             (Z_H-H)/\lambda
                  = \sigma(t-\sqrt R)(t+\sqrt R)/\lambda
                      \longrightarrow C(a)/(ik\sqrt\sigma).
\]
The degree-zero Laurent coefficient of the left side in \(\lambda\) is the same there and on \(|\lambda|=\epsilon R\) for any sufficiently small fixed \(\epsilon>0\). Its limit is \(G_v(0,a)\) by removability. This proves (10), using \(C^2=-2\sigma k^2(a-P)\) in that proof. Use offset exhaustions, with the radii of the initial punctured disks allowed to shrink on enlargement of the offsets.

The compatibility condition for (9) holds near \(v=0\) away from zero on a smaller offset disk. In fact, \(c'=1/c\) and
\[
 g_l=-\sigma/v^4+O(v^{-3}),\qquad
 g_a=1/(cv)+O(1),\qquad
 b_1^2=-k^2v^3/(2\sigma c)\,(1+O(v)).
\]
Thus \(\partial_l b_1/b_1=O(v^{-2})\), whereas
\(\partial_a(-k^2/(2b_1))/b_1=\sigma/(2c v^3)+O(v^{-2})\).
All expansions are holomorphic Laurent expansions with differentiated bounds on smaller disks. Consequently (9) holds there. Both inequalities in (8) imply that \(G-c_*v\) is a real constant on the initial region. By (10) it is \(\sigma\) and \(c_*=c\).

###### Propagation using the whole set of scaled labels

Along a further subsequence the scaled lists \(H'/R\) converge locally away from zero to \({\cal L}\), in the sense of all limits of bounded sequences separated from zero and approximation of each such limit along the full extracted sequence. This follows by relative separation and diagonal extraction on compact annuli with margins. The set \({\cal P}=\{0\}\cup{\cal L}\) is closed and countable, with no finite accumulation except possibly zero.

Over the initial punctured disk in \(v\) and any smaller offset disk, **every** bounded scaled common root satisfies
\[
                           {\rm dist}(y,{\cal P})\to0,
                     \qquad y=z-c(a)v,                              \tag{11}
\]
locally uniformly. Indeed (9) and both upper bounds give \(|\Im y|=o(1)\). Any real interval with closure disjoint from \({\cal P}\) stays empty over a sufficiently small fixed annulus in \(v\), within \(|\Im y|\le1\), by part 2 of the count theorem. There \(\Re Z/R=\Re y+O(|v|)\) stays away from zero, and each such root would be within \(O(|v|)\) in the \(y\) coordinate of a scaled label. Enlarge or shrink the interval slightly within the same complement as needed. The gap estimate of that theorem propagates the empty interval to any fixed compact annulus inside this initial region with loss \(o(1)\) at its endpoints. This proves (11).

We explain a way to propagate (11) to arbitrarily large fixed annuli **without** any previously known rate equality there. Take a connected relatively compact annulus in \(v\), times a smaller open offset disk, joining an initial open subproduct to the desired compact set. Enlarge slightly to have margins. Use a single good cutoff \(L\asymp R\) as in (7) above, so its proper root family includes all bounded \(z\) of interest, and all its \(z\)'s are bounded. Enumerate the finitely or countably many elements \(p_j\) of \({\cal P}\) in a larger closed disk containing all its possible bounded \(y\)-limits here. On the \(y\) disk take
\[
                h_0(y)=\sum_j 2^{-j}\log(|y-p_j|/M_0)
\]
with \(M_0\) so large that every summand is nonpositive. This is subharmonic by decreasing limits, minus infinity on the listed set, and continuous finite off that closed set. Take the maximum of \(h_0(y)\) over the finite fibers of the family. This is plurisubharmonic or identically minus infinity: first use finite sums, for which the maximum has this property by the maximum of finitely many holomorphic log moduli with positive weights on regular sheets and removable extension at branch values. Continuity of the unordered roots gives the upper extension there, including value minus infinity when appropriate. One may first truncate each logarithm below to get continuous subharmonic functions. Decreasing limits commute with maxima on each finite fiber.

The maxima are bounded above by zero and tend uniformly to minus infinity on compacta of the initial open region by (11) and upper semicontinuity. The same holds on the connected product by the submean inequality, propagating through overlapping balls, or by plurisubharmonic compactness. Since \(h_0\) is bounded below on compact sets away from \({\cal P}\), this proves (11) throughout.

In particular a small fixed circle about \(y=\sigma\) stays free on each such product. The count there is one by the initial graph and its fixed relative isolation at sufficiently small \(|v|\). Thus a single holomorphic graph converging locally uniformly to \(G=\sigma+c(a)v\) persists. Apply (9) on the enlarged region: for this affine \(G\) the nonvanishings hold generically, by the calculation near zero and analytic continuation of the rational expressions \(rt,\ b_1^2\) and \(d\alpha/b_1\) in \(v,a\) wherever defined. This proves (1) at the label scales. The limiting graph has a simple zero in \(v\) at \(-\sigma/c(a)\). Rouché with parameters gives the claimed exact intersections at \(Z=0\).

All sequences with some label magnitude comparable to \(R\) are covered after extraction by a fixed-ratio limit of these scales. Indeed if \(|H|/R\to t_0\in(0,\infty)\), replace \(v\) in the label coordinates by \(Rv/|H|\), and \(\zeta\) there by \(|H|\zeta/R\). The local \(L^1\) convergence is preserved by these converging invertible dilations, and the slope is unchanged. For each other nonzero limit label on such a sequence we can use the same argument with its own comparable label. Its slope agrees by (1), since equality of the real parts for all complex \(v\) fixes the coefficient. Thus on further countable diagonal extraction the simple graph assertion holds at each \(\ell\in{\cal L}\).


###### Annuli arbitrarily far from labels

It remains to consider sequences between consecutive distinct label magnitudes \(H_-<H_+\), with \(H_-/R\to0\) and \(H_+/R\to\infty\). Both neighbors tend to infinity. If there are tied magnitudes choose either label there. Extract simultaneously for the two label scales, and write \(c_-,c_+\) for their limiting slopes. We show that they agree and that every bounded scaled common value satisfies \(z-c_-v\to0\) uniformly on compacta.

Use a smaller offset disk with margins. In the following argument the radius \(|\lambda|\) varies on
\[
                  M_2 H_-\ \le |\lambda|\le \epsilon H_+             \tag{12}
\]
for a sufficiently large fixed \(M_2\) and a sufficiently small fixed \(\epsilon>0\). Use the count theorem part 2 to make a proper family inside \(|Z/\lambda|<B_2\), with \(B_2\) a large fixed constant. Indeed a root at \(|Z/\lambda|=B_2\) would have \(|\Re Z|\) between \((B_2-C)|\lambda|\) and \(B_2|\lambda|\) by (2) of the count theorem's proof, so would lie within \(C'|\lambda|\) of a label. Choose \(B_2\) much larger than the constants involved, \(M_2\) large and \(\epsilon\) small enough to place all such possible label magnitudes strictly between \(H_-\) and \(H_+\), even on a neighborhood of (12). The same bounds exclude any full fiber. Take \(B_2\) above the central threshold in (1) of that theorem, so the family is nonempty. It can be taken as large as needed for any prescribed scaled compact set.

At the inner circle of (12), the already proved label conclusions (11) give for all these roots
\[
                         |Z/\lambda-c_-|\le 1/M_2+o(1).
\]
Indeed the bounded scaled labels at scale \(H_-\) have absolute limiting values at most one because of the gap. At the outer circle
\[
                         |Z/\lambda-c_+|=o(1).
\]
At scale \(H_+\) any nonzero limiting label has modulus at least one, while \(\epsilon(B_2+\sup|c_+|)<1/2\) on taking \(\epsilon\) small. The mean of \(Z/\lambda\) over the proper family is holomorphic in \(\lambda\), and its circular mean is the same at the two radii. Therefore \(|c_--c_+|\le 1/M_2\). We can use arbitrarily large fixed \(M_2\) on the same limiting pair, so \(c_-=c_+=c\). Now the maximum modulus principle on this proper family bounds \(|Z/\lambda-c|\) by \(1/M_2+o(1)\) throughout (12). The prescribed compact annulus in \(v=\lambda/R\) lies inside for late indices for every such \(M_2\). This proves collapse to \(z=c v\), including families on products with margins.

Apply (5)–(6) with \(G=c v\) to an upper test where \(F>h=\pm\Re(ikcv)\) for the corresponding sign. There \(g_l=-c/(2v^3),\ g_a=1/(cv)\). In particular the graph is characteristic for (4) in these coordinates. The disk argument still gives (6). Together the equations give exactly the two possible real differentials \(dh,-dh\), since \(p_a^2=-k^2 v^2/c^2\). At a point of equality \(F=h\), which is a lower bound by the root values, any upper test has differential \(dh\). Hence \(F\) is locally Lipschitz with \(dF=\pm dh\) almost everywhere, using the regularity argument above.

Use coordinates \(\xi=\pm ik c(a)v,\ a\). In these coordinates \(F\) is independent of \(a\), and locally of \(\Im \xi\), by the vanishing distributional derivatives. It therefore depends only on \(t=\Re\xi\), also across the two parts of the punctured imaginary axis by continuity from \(t\ne0\). Its scalar function is convex by subharmonicity (also about \(t=0\) by testing near a nonzero imaginary point). Its value at zero is zero from the upper bound \(C|v|\) and the lower bound \(h\), by approaching \(\xi=0\). It majorizes \(t\), and its derivative is either \(1\) or \(-1\) almost everywhere. Thus necessarily
\[
                  F=\max\{h,-h-B_3\},\qquad 0\le B_3\le\infty .       \tag{13}
\]
The value \(B_3=\infty\) means just \(h\). Each sign is considered separately.

###### A one-sided change of scale excludes the extra term

This step uses arbitrarily high later labels, no matter how far apart they are. Choose a smooth probability density supported in a compact product in \(v,a,\zeta\), with \(v\) in an annulus, invariant under rotation of \(v\), and positive on some open subproduct. Write \(d\mu\) for this measure. For one sign set
\[
           E(R)=\int R^{-1}\log|A_\pm(Rv,a,\zeta/R)|\,d\mu .
\]
Here the arguments are \(\lambda,a,u\). It is continuous for all sufficiently large real \(R\), by local integrability of the holomorphic logarithmic modulus and change of variables in the smooth compactly supported tests. The fields are nontrivial by the existence of common values. Every sequence has a subsequence of the types above. At all label magnitudes \(E\to0\) by (1) there. The integral of \(h\) itself is always zero.

For any gap limit (13) at \(R_j\), the limits of \(E(R_j)\) and \(E(2R_j)\) are respectively
\[
              \int(-2h-B_3)_+\,d\mu,\qquad
              \int(-2h-B_3/2)_+\,d\mu .                             \tag{14}
\]
Indeed at twice the scale the limiting function is \(F(2v,a,\zeta/2)/2\). With \(B_3=0\) the first integral has a uniform positive lower bound \(b_*>0\) because \(|c|^2=2|a-P|\) is bounded below uniformly on the compact offset support for every \(P\notin D\), and the \(v\)-density is rotationally invariant. Consequently every limiting value in \((0,b_*)\) forces the second integral to be strictly larger than the first: \(0<B_3<\infty\) and the first integrand is positive on a set of positive measure.

Suppose \(\limsup E>0\). Choose \(e\in(0,b_*)\) below this limsup. At arbitrarily large scales \(E>e\), and at the next higher label magnitude it is \(<e\). Let \(R_j\) be the last crossing of \(e\) in each such interval, choosing a sequence tending to infinity. There cannot be a label magnitude comparable to \(R_j\) on any subsequence, by the comparable-scale result. Thus \(2R_j\) eventually lies before the higher label, and \(E(2R_j)\le e\). After extraction (14) contradicts this. All subsequential limits of \(E\) are nonnegative, so \(E\to0\). Repeat with any such test, for instance a countable family exhausting the radial variable. A finite \(B_3\) in (13) would have positive integral for some test at large fixed \(|v|\). This proves (1) in the gaps and finishes the full-scale conclusion.

###### Slices

For the moving slice \(a=a_R\to a_0\), fix a point of the limit slice. The smooth limit (1) itself is an upper test there. In (4) its direction \(M p\) is transverse to this slice, since the \(a\)-component in \((l,a,\zeta)\) is \(p_l=\pm ik c/(2v)\ne0\). Thus (3) gives points on the actual slices tending to the given point where the limiting rate is attained (intersect the moving disks with the slices by transversality). Similarly for \(v=v_R\to v_0'\) use \(p_a=\pm ik v/c\ne0\). On either moving slice we have the locally uniform upper bound by the full limit with vanishing slack. Plurisubharmonic compactness and the upper limit property now force convergence on the slice in local \(L^1\), since at every point the upper bound is attained in the indicated moving-point sense. This proves the separate slice claims.

###### Appendix. The counting theorem and its full supporting proofs

###### How all high returns enter the axial region and accumulate with multiplicity

###### Statement

Consider a bounded nonempty path connected open obstacle in three dimensions with smooth compact connected one-sided embedded complete boundary and connected own exterior, of any topology. At the prescribed \(k>0,\ |d|=1\), take the outgoing sound-soft total with the single incident \(e^{ikd\cdot X}\), in the far-field convention \(e^{ikr}F/(4\pi r)\). Continue that total and its physical conjugate in the one common layer chart of the appendix. In particular
\[
 w=n+i v_0,\quad B=\bar w/2,\quad
 X=\lambda^2(w+ud-u^2 B/2)+aB,\quad
 Z=d\cdot X=\lambda^2 u,\qquad U_\pm=e^{\pm ikZ}-A_\pm.
\]
Here \(n,v_0,d\) is real orthonormal. The lines \((w+ud-u^2B/2)\cdot y=a\) miss the physical wall in a neighborhood of a closed offset disk times \(|u|\le b\), with a continuous square root of twice the offset difference on the wall, holomorphic in the parameters. Write \(D\) for the open offset disk. Use the radial determination with leading distance \(\lambda\) times that root. Both signs of \(\lambda\) occur. Write \({\cal X}\) for the common zero divisor of the two totals, with minimum multiplicities. The chart is taken at sufficiently large \(|\lambda|\).

Fix a smaller closed offset disk \(K\Subset D\), an interior reference point \(a_*\) of \(K\), and \(0<|\nu_*|<\sqrt b\). For \(\sigma=\pm1\), choose \(\sqrt\sigma\) and take the reference intersections
\[
 u=\nu_*^2,\quad a=a_*,\quad
 \lambda=\sqrt\sigma\,t/\nu_*,\quad Z=\sigma t^2,\quad
 \Re t>0,\quad |\Im t|<\Re t/2.
\]
Retain all sufficiently high intersections with \({\cal X}\) and label them by the real numbers \(H=\sigma(\Re t)^2\). Fix a lower cutoff high enough in what follows. Put \(n(S)=\#\{H:|H|\le S\}\). A finite change of cutoff affects only bounded terms.

If \({\cal X}\) has unbounded \(|\lambda|\) over a compact subset of \(D\times\{0<|u|<b\}\), then:

1. The reference list is infinite. Its sufficiently high entries are simple and there is a constant \(\delta>0\) such that distinct entries satisfy
\[
                        |H-H'|\ge\delta\max(|H|,|H'|).
\]
In particular \(n(S)=O(\log(2+S))\).
2. For sufficiently small fixed \(b_0>0\), all intersections over \(a\in K,\ |\lambda|\) large, with
\[
                      M|\lambda|\le|\Re Z|\le b_0|\lambda|^2
\]
are simple graphs in \(Z\), each within \(C|\lambda|\) of its own distinct label. Here \(M\) is a sufficiently large constant. Conversely the graph for **every** large label exists on a neighborhood of the range
\[
             a\in K,\qquad A\sqrt{|H|}\le|\lambda|\le c|H|
\]
for suitable \(A\) large and \(c>0\) small. There it is unique in \(|Z-H|<\delta'|H|\), with \(\delta'>0\) fixed, and has \(|Z-H|\le C|\lambda|\). The constants are chosen so the displayed regions in the first assertion are covered by the graph ranges in the converse.
3. For every sufficiently large fixed \(M_1\), uniformly in \(a\in K\) and the argument of \(\lambda\), the number in the central region satisfies
\[
  \#\big\{Z:(\lambda,a,Z)\in{\cal X},\quad |Z|\le M_1|\lambda|\big\}
                  = n(|\lambda|)+O(1) \quad (|\lambda|\to\infty).     \tag{1}
\]
Here and throughout, fiber intersections are counted with multiplicity. In particular **every** sufficiently large radial fiber has arbitrarily many axial intersections as the radius tends to infinity. The central count is not a claim of distinct roots at a branch value.

4. For a sequence \(R\to\infty\), some \(\sigma=\pm1\), and a holomorphic \(C(a)\) with \(C(a)^2=-2\sigma k^2(a-P),\ P\notin D\), put \(\lambda=R\sqrt\sigma\,v\). On any fixed compact annulus \(0<r_1\le|v|\le r_2<\infty\) and \(a\in K\), for each fixed \(\epsilon_1>0\) all but a uniformly bounded number of the roots counted in (1) satisfy
\[
        \left|\frac Z\lambda-\frac{C(a)}{ik\sqrt\sigma}\right|<\epsilon_1,
             \qquad \left|w\cdot X-P\right|
           =\left|a-\frac{Z^2}{2\lambda^2}-P\right|<\epsilon_1 .
\]
Thus an unbounded number counted with multiplicity concentrate about the same transverse coordinate on these scales, even if other returns enter the central region.

No real double wall is assumed to force the escape hypothesis. The result does not by itself exclude the resulting unbounded central degree or settle real uniqueness.

###### Proof

###### A gap estimate independent of multiplicity

In a complex unit base disk \(x\), suppose a divisor in a cylinder over that disk with real horizontal coordinate \(\Re y\) is confined to \(|\Im y|\le l\), where \(l>0\). All cylinders below have extra room in the imaginary direction, so the divisor never touches their horizontal sides. Let a real interval be free of its points over \(|x|<r<1\). Over \(|x|\le r'<1\), with \(r<r'\), the same interval shortened by \(C(r,r')l\) at each end is free. Only the indicated cylinder and a neighborhood of its closure are needed.

Indeed at a purported point with \(\Re y=y_0\), restrict to \(|\Re y-y_0|\le C l\) strictly inside the given interval. On this part \(|x|\ge r\). The modulus of
\[
                     x^{-1}\exp(-(y-y_0)^2/l^2)
\]
at the point is at least \(1/r'\). On \(|x|=1\) the bound as written is \(e\), so replace the exponent by \(-\alpha(y-y_0)^2/l^2\) with \(0<\alpha<\log(1/r')\). Now the outer circle gives strictly less than \(1/r'\), and the two vertical sides cost at most \(r^{-1}\exp(\alpha(1-C^2))\). Take \(C\) large. This contradicts the maximum principle on the analytic set. A positive-dimensional component cannot be compact inside the cylinder. The same reasoning works on base line slices of a hypersurface, since the restriction of a local defining equation in two variables has no isolated zero. Equivalently one can work in a single base parameter at a time. No trace over the sheets is taken.

In particular we may pass from an annular open patch containing a full circle in a base variable to the adjacent doubled or halved annulus at cost \(O(l)\) in each gap endpoint. In rescaled disk coordinates finitely many disks with fixed radius ratios suffice. More explicitly one can start with a narrow open annulus around the unit circle, cover a path to each point of the closed target annulus in \(1/4<|x|<4\) by a chain of disks there with overlapping smaller disks, then use compactness. This gives a new open annulus, and the same chains rescale at each stage. When \(l\) is proportional to radius on outward doubling or to inverse radius on inward halving, the sum of all losses is bounded by a constant times the largest such width. In applying this argument at a fixed offset it suffices to work with cylinders on which the restrictions are locally divisors. A whole fiber in the height direction is excluded by the strip bound itself, using the extra imaginary room. We propagate *empty intervals* and use fiber degree separately.

Two strip bounds used below follow from the physical integral over the compact wall. At common zeros
\[
        |\Im Z|\le C|\lambda|,\qquad
        |\Im t|\le C/|\nu| \quad
        \left(\lambda=\sqrt\sigma\,t/\nu,\ u=\nu^2,\
                  |\Re t|\ge |t|/2\right).                           \tag{2}
\]
In fact each correction is bounded by \(\exp(C|\lambda|)\) and the incident factors there are reciprocal. The bounds hold on all compact subcharts including \(u=0\) in the first case. They apply in particular on the common divisor. In fixed nonzero tilt a high root lies near one of the two real \(t\)-axes in the charts for \(\sigma=\pm1\), allowing both signs of \(\nu\), by the first bound. Roots with negative real \(t\) are handled by reversing both \(t,\nu\).

###### Obtaining a relative gap on a moving annulus

We give the analytic estimate needed to pass from the additive isolation in the appendix to proportional isolation. We use the analytic transport argument of native author record 75-TR2 and supply it below, including why a single trace suffices in this application.

Start with **any** sequence of high common divisor points over a fixed compact nonpolar set, with \(\sigma\) fixed on a subsequence and positive real part of \(t\) in the appropriate lift. The construction in the appendix gives, after subselection, graphs centered at real \(T\to\infty\) with \(T/\Re t_{\rm initial}\to1\). Indeed the initial sparse cuts may be taken immediately on either side of the given point with gaps of diverging widths and separation \(o(\Re t_{\rm initial})\). At fixed small \(h\) its base is in the lifted product for all late indices, and the height selected by the maximal count belongs between these same cuts. The successive extractions and slow diagonal in that proof can all be made within the given sequence. We use \(T\) for the final real reference center.

Write \(r=\sqrt h,\ R=T/r\). We have \(r\to0,\ Tr\to\infty\). On each compact lifted product in \(a,\eta\ne0\), put
\[
 \nu=r/\eta,\quad u=h\zeta,\quad \zeta=\eta^{-2},\quad
 \lambda=R\sqrt\sigma\,v,\quad \rho=\sigma v^2,\quad z=t/T=v/\eta.
\]
On the selected holomorphic graph \(t=t_g\) the appendix gives
\[
             r(t_g-T)\longrightarrow C(a)\eta/(2ik\sigma),
               \qquad C(a)^2=-2\sigma k^2(a-P),\quad P\notin D.     \tag{3}
\]
This is its moving Laurent limit. Also in the full variables \(v,a,\zeta\), the log moduli of \(V_\pm=\sqrt\rho A_\pm\) divided by \(R\) have uniform upper bounds on compacta of the form
\[
                         \pm\Re(C(a)v)+o(1).                        \tag{4}
\]
This follows from the full local \(L^1\) limit in the single-center argument of the appendix, using submeans and continuity of the limit. That convergence can be included in the same diagonal, which already selects both rate limits. Replacing the real midpoint there by the final reference center changes \(R\) by a factor tending to one, so only dilates \(v\) by a factor tending to one.

We claim that on a fixed complex collar of \(z=1\) over any given compact product of this kind,
\[
                        A_+ A_-\ \longrightarrow\ z^{-4}             \tag{5}
\]
locally uniformly. Work in local charts in \(\rho,a,\zeta\) with the indicated inverses chosen. The graph is \(\rho=f(a,\zeta)\to f_0(\zeta)=\sigma/\zeta\). By the scaled equation of the appendix,
\[
 (P_R+k^2R^2/2)V_\pm=0,\qquad
 P_R=\partial_\rho\partial_a+\epsilon\rho^{-2}\partial_\zeta^2,
 \qquad\epsilon=1/(2R^2 h^2)\to0 .
\]
On the graph the fields are \(\sqrt f\exp(\pm ik\sigma T^2)\exp(\pm R q)\), where
\[
       q=ik\sigma(t_g^2-T^2)/R\longrightarrow C(a)\eta .
\]
All indicated graph limits are holomorphic on fixed neighborhoods locally. Drop the reciprocal unit constants for the computation.


Take \(\phi_0=C(a)v\). There is a holomorphic solution near this branch on a fixed smaller chart of
\[
 \phi_\rho\phi_a+\epsilon\rho^{-2}\phi_\zeta^2=-k^2/2,\qquad
                         \phi|_f=q
\]
converging there to \(\phi_0\). Indeed \(\phi_0\) solves the limiting equation, and in coordinates \(\tau=\rho-f,\ x=(a,\zeta)\) the derivative of the limiting Hamiltonian in the normal derivative at the initial surface is \(\partial_a(C(a)\eta)\ne0\). Solve by the implicit function theorem for \(\phi_\tau=H(\tau,x,\phi_x)\). Starting with \(x=y,p=q_y\) and value \(q(y)\), use the holomorphic flow \(x'=-H_p,\ p'=H_x\), value derivative \(H-p\cdot H_p\). Differentiation in \(y\) gives the value derivative \(p\cdot x_y\). Local inversion of \(y\mapsto x\) gives the assertion, uniformly by holomorphic convergence of coefficients and initial data.

For each sign \(m=\pm1\) form
\[
   e^{mR\phi}\sum_{j=0}^N R^{-j}b_{m,j},\qquad
   L=\phi_a\partial_\rho+\phi_\rho\partial_a+
                   2\epsilon\rho^{-2}\phi_\zeta\partial_\zeta+P_R\phi,
\]
with the last term acting by multiplication. Solve \(L b_{m,0}=0\) with trace \(\sqrt f\) and \(L b_{m,j+1}=-m P_R b_{m,j}\) with zero trace. The vector part is uniformly transverse, so one can straighten it by its flow from the graph and use an integrating factor, equal to one there, for the scalar part. The recursion is then integration in the straight coordinate \(x_0\) from zero of an order at most two operator with uniformly bounded holomorphic coefficients on a fixed neighborhood. On a smaller diamond \(d_0=\delta_0-|x_0|-\sum |y_i-y_i^0|>0\), the transformed coefficients satisfy
\[
                       |\widetilde b_{m,j}|\le C H_0^j j! d_0^{-j}.
\]
For induction use Cauchy radii \(c d_0/(j+2)\), which cost \(C(j+2)^2d_0^{-2}\) on the majorant for two derivatives. Straight integration of \(d_0^{-j-2}\) costs at most \(d_0^{-j-1}/(j+1)\). On smaller fixed diamonds, with \(N=\lfloor c_0 R\rfloor\) and \(c_0>0\) small, the sum is \(b_{m,0}+O(1/R)\) and the residual after removing its exponential is \(O(e^{-c_1R})\) for \(c_1>0\). Indeed only \(R^{-N}P_R b_{m,N}\) remains, and the bounds follow from the factorial estimate with a fixed positive margin. The approximate trace is exact.

We justify comparison to the actual fields without a second datum. Fix a center on the limiting graph and let \(M_0=m\Re\phi_0\) there. Take an offset \(a_0\) at a small distance \(l>0\) from the center in a direction decreasing this real part by at least \(c_2 l\), possible since \(\phi_{0,a}\ne0\). By (4) and the holomorphic convergence, at \(a_0\) both actual and approximate fields have rate at most \(M_0-c_2 l/2\) on neighborhoods of \(\rho,\zeta\) of radii fixed multiples of \(l^2\), for small fixed \(l\) and late indices. Throughout the product with offsets along paths of length at most \(2l\) from \(a_0\) to near the center, the residual has rate at most \(M_0-c_1/2\), choosing \(l\) after \(c_1\).

Subtract and denote the difference by \(E\). At each target integrate its mixed derivative over the rectangle from \(a_0\) to \(a\) and from \(f(a,\zeta)\) to \(\rho\), keeping that lower radial endpoint fixed during this double integration. The three data are \(E(a_0,\rho,\zeta),\ E(a,f(a,\zeta),\zeta)=0,\ -E(a_0,f(a,\zeta),\zeta)\). Together with the integrated residual they have rate at most \(M_0-c_3 l\) for some \(c_3>0\). Iterate the remaining double integral with integrand
\[
              -k^2R^2 E/2-\epsilon\rho^{-2}\partial_\zeta^2 E.
\]
For clarity, in \(j\) integrations use angular Cauchy steps of size \(\delta_1/j\), with \(\delta_1\) comparable to \(l^2\), applied to the whole inside expression including the moving endpoints. All evaluations remain on the enlarged neighborhoods above. Along a nested path the offsets move a total of at most \(2l\), and the total change of the successive lower radial endpoints is at most \(2l\sup|f_a|+\delta_1\sup|f_\zeta|=O(l^2)\) for late indices. The initial radial length is \(O(l^2)\) for targets sufficiently close to the center since \(f\to f_0\) independently of \(a\) in the limit. The sum of the nested radial step lengths is at most this initial length plus the total changes, by the triangle inequality along each straight segment. Thus in absolute length coordinates the integration domains are bounded by simplices with volumes \((2l)^j/j!\) and \((C l^2)^j/j!\), even when an endpoint depends on previous steps. The iterate norm costs at most
\[
       \frac{(C l^3)^j}{(j!)^2}
          (k^2R^2/2+C\epsilon j^2/\delta_1^2)^j .
\]
Splitting the power by \((x+y)^j\le 2^j(x^j+y^j)\) yields a sum bounded by \(C e^{C R l^{3/2}}\) plus a convergent geometric series for small \(\epsilon\) at fixed \(l\), using \(j!\ge(j/e)^j\). The remainder goes to zero at each sufficiently late fixed member as the iteration length tends to infinity, since the actual difference is bounded on the larger compact. Choose \(l\) small so the rate cost is less than \(c_3l/2\). Shrink the fixed target neighborhood to keep \(m\Re\phi>M_0-c_3l/3\). The actual field after removal of the exponential thus agrees with the approximate amplitude up to an exponentially small additive error.

The product of the two leading amplitudes converges by holomorphic flow dependence to \(B_0\) with trace \(f_0\), satisfying
\[
 (\partial_v+2(a-P)\partial_a/v) B_0=-2B_0/v .
\]
Indeed one doubles the scalar term in \(L\) at the limit. Hence \(B_0=\sigma/(v^2\zeta^2)\), and division by \(\rho\) proves (5). A finite cover gives a fixed collar over any specified compact set. This calculation used both signs and the common determination.

###### The fixed nonpolar list

On an open annulus about \(|\nu|=r\) and a neighborhood of a prescribed compact offset disk, (5) and the argument principle give exactly one zero of \(A_+A_- -1\) in \(|t/T-1|<\gamma\) for some fixed small \(\gamma>0\). It is the known graph. It tends to \(1\) in \(t/T\) and is simple. Thus two vertical gaps, for example
\[
      0.2\gamma < |\Re t/T-1| < 0.8\gamma ,
\]
are free of common intersections there in the strip near the positive real \(t\)-axis. The convention here and in propagating these gaps is to use cylinders with imaginary sides at height, say, \(\gamma T\) above and below the real axis. By (2) any common points inside are confined to height \(O(1/|\nu|)=o(T)\), including the closures.

Propagate the gaps outwards in \(\nu\) from radius \(r\) to any prescribed fixed compact annulus in \(0<|\nu|<\sqrt b\). The total endpoint losses by the gap estimate are \(O(1/r)=o(T)\). Near a fixed outer radius use a finite chain inside \(|\nu|<\sqrt b\). The cuts \(\Re t/T=1\pm\gamma/2\) thus stay free on the joining region. Degree along the proper projection is constant there, by local preparation or continuity of the roots with multiplicity. It is one, and the single graph is exactly the one in the appendix. On every prescribed fixed compact product its displacement from \(T\) is \(O(1)\) by that appendix. The originally given point is in this group since its \(t/T\to1\). We can include its compact base, the reference parameter, and any other prescribed compact subproduct throughout by taking a sufficiently large relatively compact product.

We spell out the uniform consequences. Every sequence of high reference points admits this argument on a subsequence. In particular there must be infinitely many reference points if the escape hypothesis holds. A sequence of multiple reference points or pairs of distinct same-sign reference points with relative separation tending to zero would contradict the degree-one conclusion. The two signs already have separated real labels. The list is locally finite at high levels by the strip bound and analyticity, so it has the asserted uniform separation after a finite cutoff. More generally for each prescribed fixed compact product with margins, enlarged to contain the reference point, **all** sufficiently high reference labels produce unique simple graphs in a fixed relative window about \(\sqrt{|H|}\) with bounded additive shifts in \(t\), and all high common points in that product are accounted for in this way. Indeed if there were no uniform relative radius and additive bound, take failures with candidate radius \(1/m\), bound \(m\), and height larger than \(m^2\), allowing the lower cutoff to grow as needed. The preceding subsequence has a fixed larger relative window and a bounded shift, which is impossible. An unaccounted point sequence would itself generate the reference point and same graph in that construction. In this use a relative window is a complex disk about the positive real center, and (2) puts all pertinent high points in its thin horizontal part.

There is no additional factor of two in the list. At any target in \((\lambda,Z)\) with \(|\Re Z|\gg|\lambda|\) take \(\sigma=\operatorname{sign}\Re Z\), \(t=\sqrt{\sigma Z}\) with positive real part and \(\nu=\sqrt\sigma\,t/\lambda\). This fixes the lift uniquely. The point with the same \(u,Z\) and opposite \(\lambda\) uses \(-\nu\).


###### Continuing the graphs in the marked radial coordinate

We use a large fixed \(A\). On an open annulus about \(|\lambda|=A\sqrt{|H|}\), a small fixed relative disk about \(H\) in \(Z\) gives \(u\) in a compact nonpolar annulus, with room on both sides. In those variables the graph equation is
\[
                t=t_H(a,\sqrt\sigma\,t/\lambda),
                        \quad t_H=\sqrt{|H|}+O(1).
\]
By the preceding results every common intersection near \(H\) is on this graph, taking the relative radius smaller than the fixed separation, with the same \(a,\lambda\). There is precisely one, simple, by Rouché on such a circle in \(Z\), since there \(|t-\sqrt{|H|}|\gtrsim\sqrt{|H|}\) and the local change \(Z\mapsto t\) is univalent. Its shift in \(Z\) is \(O(\sqrt{|H|})\). The argument is uniform on offset compacta and closed slightly smaller radial annuli.

Thus we have two initial gaps, on either side of \(\Re Z=H\), of widths comparable to \(|H|\) at distances comparable to \(|H|\) from the center. They propagate to \(|\lambda|\le 2c |H|\) with endpoint losses at most \(C' c |H|\) by (2) and the annular gap estimate in \(\lambda\). Here and below cylinders have \(|\Im Z|\) up to twice the strip bound on the base disks in use, and all cylinders lie in the chart by taking \(A\) sufficiently large at the start. Take \(c>0\) sufficiently small. Choose symmetric vertical cuts inside the two remaining gaps. Throughout, the proper degree between them remains one. Taking \(c\) smaller still, this proves uniqueness and simplicity on a disk of fixed relative radius \(\delta'\) in \(Z\) (the strip is much narrower than the remaining gaps). On the resulting graph, \(|\Im Z|\le C|\lambda|\) gives \(|d Z/d\lambda|\le C'\) by the interior harmonic gradient estimate on disks of radius comparable to \(|\lambda|\), with room from the original open annulus and the factor two at the other end. Integrating on radial segments from the initial annulus gives
\[
                           |Z-H|\le C|\lambda|.                      \tag{6}
\]
Use a slightly larger offset compact throughout to have neighborhoods at its boundary.

For exhaustion suppose \(|\Re Z|=L\to\infty\), \(L/|\lambda|\to\infty\), \(L\le b_0|\lambda|^2\) at common points. For every such sequence the distance from \(\Re Z\) to the list is \(o(L)\). Otherwise on a subsequence a fixed relative interval around \(\Re Z\) contains no label. At \(|\lambda'|\) about \(A\sqrt L\) a slightly smaller interval is free by the fixed nonpolar conclusion. Propagating it to the given radius costs \(O(|\lambda|)=o(L)\), impossible. We choose \(b_0\) so small that this propagation is outward with room, for example \(b_0<1/(16 A^2)\). By (2) the complex distance to the label is also \(o(L)\). It follows that the stated fixed relative disks account for all the points in part 2 on choosing a sufficiently large fixed \(M\): otherwise take failures with \(M\to\infty\). In this contradiction the given radius eventually lies strictly between \(A\sqrt{|H|}\) and \(c|H|\) for the nearby label. Distinct disks are disjoint on reducing \(\delta'\) if needed.

###### Counting even after branching

We give the count explicitly, using also the idea of the good levels of native author record 75-AG2. Call \(L>0\) good if \(|L-|H||>4\theta L\) for all labels, for a sufficiently small fixed \(\theta>0\). There is a good value in every \([S,2S]\) for large \(S\). The number of absolute labels in \([S/2,4S]\) is uniformly bounded by the separation on each sign, so removing the forbidden intervals leaves positive length. Write \(n(L)\) as in the statement.

For all large good \(L\) and
\[
                          A_1\sqrt L<|\lambda|<c_1 L                \tag{7}
\]
with \(A_1\) large and \(c_1\) small, the central count in \(|\Re Z|<L\) within a smaller chart \(|Z|<b'|\lambda|^2\), \(0<b'<b\), is a constant \(d(L)\). Indeed take \(A_1,c_1\) so that the cuts are in the range of part 2 and the bound (6) at the cuts is smaller than \(\theta L\), contradicting goodness if there is a point there. Horizontal sides above and below the strip in (2) close the rectangles within the chart, using local rectangles in \(\lambda\) if needed. With \(A_1\) large, no points in the indicated central region can reach the chart edge. Finite proper projection and connectedness give the count, for all \(a\in K\).

For two large good values \(L\le L'\le4L\), compare at \(|\lambda|=2A_1\sqrt{L'}\) which satisfies both (7) for large \(L\). The difference is exactly one point for each reference label of absolute value between the levels. In this range (6) has error \(O(\sqrt L)\) and all required graphs exist by part 2. Thus \(d(L')-d(L)=n(L')-n(L)\). Chaining dyadic good levels, inserting any intervening good level, gives a fixed integer \(d_0\) with
\[
                            d(L)=n(L)+d_0.                            \tag{8}
\]
For arbitrary \(|\lambda|\) large choose a good \(L\) in \([2|\lambda|/c_1,4|\lambda|/c_1]\). Its rectangle lies, as far as roots are concerned, in \(|Z|\le M_1|\lambda|\) for \(M_1\) sufficiently large, by (2). Another good level at a sufficiently large fixed multiple of \(M_1|\lambda|\) bounds this disk's count from above. The two values of \(n\) differ from \(n(|\lambda|)\) by bounded amounts, proving (1).


###### Concentration of the central roots on the selected rate scales

Use the same \(R,\sigma,C,P\) as in (3)–(4). Put
\[
           \lambda=R\sqrt\sigma\,v,\qquad
           y=\frac{Z}{R}-\frac{C(a)v}{ik}.
\]
On each compact set with \(v\ne0,\ a\in D\) and \(y\) bounded, all common points satisfy
\[
                                  |\Im y|=o(1).                      \tag{9}
\]
In fact \(u/h=Z/(\sigma R^2 v^2 h)=O(1/(Rh))=o(1)\). The two upper bounds (4) applied at the common point squeeze \(\Re(ik Z/R)\) to \(\Re(C(a)v)\), with the harmless \(\sqrt\rho\) factor removed. In particular the strip width tends to zero on *every* compact scaled annulus in this assertion.

We prove that over \(a\in K\) and \(v\) in any fixed compact annulus, for every \(0<\beta<B_1<\infty\), the number of roots with
\[
                            \beta\le |y|\le B_1                     \tag{10}
\]
is uniformly bounded. This is not an immediate consequence of (9). We can pass from any subsequence to one on which the sets of real scaled labels \(H/R\) converge locally away from zero to a locally finite set \({\cal H}\). This follows by the proportional spacing, extracting in compact annuli and using margins. Thus any claimed unbounded count can be tested on such a subsequence. Cover the two real intervals \(\beta/2\le|\Re y|\le 2B_1\) by interiors of finitely many closed real intervals away from zero with endpoints outside \({\cal H}\). Choose small open gaps about those endpoints with closures away from zero and \({\cal H}\).

First use an annulus about \(|v|=\epsilon_0>0\), where \(\epsilon_0\) is fixed sufficiently small for these gaps. There all roots with \(\Re y\) in those intervals or gaps and \(|\Im y|\le1\) satisfy part 2, since \(\Re Z=R(\Re y+O(\epsilon_0))\), with \(|\Re y|\) bounded above and separated from zero, and \(|\lambda|\) comparable to \(R\epsilon_0\). Each is within \(O(\epsilon_0)\) in \(y\) of its scaled label, with constants independent of \(\epsilon_0\), by (6). The number is bounded by the uniform label bound on a fixed annulus. By taking \(\epsilon_0\) small the gaps, reduced slightly if needed, are empty on this annulus for all late indices.

Propagate the gaps in \(v\) to the prescribed compact annulus. On the connecting fixed compact set (9) applies on each relevant closed rectangle with \(|\Im y|\le1\). There are finitely many disk steps, hence total endpoint loss \(o(1)\) regardless of the degrees. Use the original endpoints inside the gaps as vertical cuts and \(|\Im y|=1\) as the empty horizontal sides. The counts in all the resulting rectangles remain bounded by the initial bound, by proper projection. By (9) they cover (10) for late indices. This proves the asserted uniform bound by contradiction on subsequences.

In the central disk of (1) the values of \(y\) are bounded uniformly on the chosen compact annulus. Since
\[
 \frac{Z}{\lambda}-\frac{C(a)}{ik\sqrt\sigma}
                         =\frac{y}{\sqrt\sigma\,v},\qquad
 \left(\frac{C(a)}{ik\sqrt\sigma}\right)^2=2(a-P),
\]
all but a bounded number of its roots satisfy the two inequalities of part 4, for any fixed tolerance. This proves the concentration claim, including multiplicities. The estimates give neither a uniformly bounded number of central sheets nor analytic continuation of individual sheets to the axial limit.

###### Appendix. Proofs of the graph, rate and sparseness results used above

###### Isolated holomorphic return graphs on the punctured tilt cover, with their residue fixed

###### Statement

We use the physical pair and local hypothesis of the single-center theorem reproduced in Appendix A. Explicitly the obstacle is a bounded nonempty path connected open material with smooth compact connected one-sided embedded full boundary and connected full exterior, without a topological restriction. The incident plane is exactly \(e^{ikd\cdot X}\), with arbitrary prescribed \(k>0,\ |d|=1\). Take the sound-soft exterior Helmholtz total \(U\) with outgoing scattered part normalized by \(e^{ikr}F(\theta)/(4\pi r)\), and its conjugate. Use the holomorphic continuations \(U_\pm=e^{\pm iksu}-A_\pm\) in the common marked single-layer chart
\[
 X=s w(u)+a B,\qquad
 w(u)=w+ud-u^2B/2,\quad w=n+i v_0,\quad B=\bar w/2 ,
\]
where \(n,v_0,d\) is a real orthonormal frame. The lines \(w(u)\cdot y=a\) miss the entire physical wall on a neighborhood of \(\bar D\times\{|u|\le b\}\) for a bounded open disk \(D\) and \(b>0\), with a continuous holomorphic-in-parameters choice of \(\sqrt{2(a-w(u)\cdot y)}\) over the wall. Use that root times \(\sqrt s\) and the factor near one from the full squared distance. Assume unbounded \(|s|\) on common complex zero hypersurfaces over a compact subset of \(D\times\{0<|u|<b\}\), with either determination allowed.

Write \(\nu^2=u\). There is a sequence of single holomorphic graphs
\[
 t=t_j(a,\nu),\qquad s=\sigma t^2/\nu^2,\quad
 \sqrt s=\sqrt\sigma\,t/\nu,\quad \sigma\in\{+1,-1\}\ \text{fixed},      \tag{S}
\]
on products exhausting \(D\times\{0<|\nu|<\sqrt b\}\), with both totals zero. Fix an interior reference parameter in this product. Put \(T_j=\Re t_j\) at that point. Then \(T_j\to+\infty\) and after subselection
\[
              t_j-T_j\longrightarrow f(a,\nu)
                    \quad\text{locally uniformly},                   \tag{T}
\]
where \(f\) extends meromorphically across \(\nu=0\) with a simple pole and
\[
           \left(\operatorname{Res}_{\nu=0} f(a,\nu)\right)^2
                      =\frac{a-P}{2\sigma},\qquad P\notin D.         \tag{U}
\]
At every fixed compact part of the punctured product, for every fixed \(L\), all sufficiently late graphs have the following isolation property. On the determination in (S), in \(|t-t_j(a,\nu)|\le L\), there is just this one intersection with the common zero divisor and it has fiber order one. We count the common divisor with minimum multiplicities. Isolated simultaneous roots off this divisor are not included. Opposite markings are treated by the opposite points of the tilt cover. No bounded-degree or regular-projection hypothesis on the original returns is imposed.

The pole in (U) concerns a limit after centering, not a Laurent expansion of any particular graph down to zero. The theorem concerns escape in a complex continuation. It does not claim that arbitrary real double walls produce this escape or that uniqueness is settled.

###### Proof

###### Setup from the two rate limits

Use the proof of Appendix A, allowing the upper radii of its \(u\)-annuli to tend to \(b\), with lower radii \(h^2\) and offset disks exhausting \(D\). Work with both signs on the one specified lift. To avoid confusion the real midpoint \(T\) in Appendix A will be called \(T_*\). Its scale is \(R=T_*/\sqrt h\), and
\[
 Q=(a,\eta),\qquad \nu=\sqrt h/\eta,\quad
 v=\eta(1+\xi/R),\quad t=T_*+\sqrt h\,\xi,\quad
 \rho=\sigma\eta^2(1+\xi/R)^2 .
\]
For fixed \(h>0\) use the finite family between the two sparse cuts of that appendix. We take the cuts surrounded by empty intervals of widths tending to infinity as allowed there, and include all the common divisor in between. In particular, for **every** \(Q\) in a fixed compact subproduct there is a common return in \(|\xi|\le L_h\), with \(L_h\) independent of \(R\) at fixed \(h\). No estimate uniform as \(h\to0\) is needed here.

Write \(W_\pm=\sqrt\rho\,A_\pm\) in these coordinates. We work first on a fixed closed small product \(K\) with nonempty interior in \(D\times\mathbb C^*_\eta\), with fixed room on all sides. Write
\[
 {\cal N}_{R,L}(Q)=\max_{|\xi|\le L}|W(Q,\xi)|,\quad
 m_{R,L}=R^{-1}\log{\cal N}_{R,L},\quad
 n_R=R^{-1}\log|W(Q,0)| .
\]
A missing sign means either one. In this proof the dependence of these quantities on \(h\) is often suppressed. For fixed \(h\) and fixed \(L\ge1\), the \(m_{R,L}\) converge in local \(L^1\) on the chosen subsequences to the same \(m_h\). They are uniformly bounded on slightly smaller products for all sufficiently large \(R\), by Appendix A. In the next limit \(m_{\pm,h}\to \pm\Re(C(a)\eta)\) in local \(W^{1,1}\). In particular for small \(h\) the two tangential derivatives \(g_{\pm,h}=2\partial_a m_{\pm,h}\) are both nonzero outside a set of measure tending to zero. On this good set the normal profile (10) in Appendix A holds for almost every point for all fixed integer radii at once. Its proof also gives
\[
 \frac{{\cal N}_{R,L}(Q)}{|W(Q,0)|}\longrightarrow
       \max_{|\xi|\le L}\left|\exp(-K_0\xi/g_h(Q))\right|,
                      \qquad K_0=k^2\sigma\eta^2 .                    \tag{11}
\]

The next steps obtain one order beyond that profile at suitably chosen points. The derivative in \(a\) is always at fixed \(\eta,\xi\). The first logarithmic derivative at zero will be denoted by \(g_R=R^{-1}\partial_a\log W(Q,0)\), and the second by \(\gamma_R=R^{-1}\partial_a^2\log W(Q,0)\). Classical logarithmic derivatives are used only off zeros.

###### Selecting points with control at the next order

For all sufficiently small fixed \(h\) in a subsequence, we can pass to \(R\to\infty\) and choose \(Q_R=(a_R,\eta_R)\) in \(K\) with the following properties, simultaneously for both signs.

* \(Q_R\to Q_*\), and \(g_R,\gamma_R\) at \(Q_R\) have limits \(g,\gamma\), with \(g\ne0\). They can be required as close as desired, by first restricting \(h\), to \(\pm C'(a_*)\eta_*\) and \(\pm C''(a_*)\eta_*\), respectively. In particular for the positive sign
\[
                   |1+K_* \gamma/g^3|>1,\qquad K_*=k^2\sigma\eta_*^2, \tag{12}
\]
since \(K_* C''(a_*)\eta_* /(C'(a_*)\eta_*)^3=1\).
* For each fixed integer \(L\), \({\cal N}_{R,L}(Q_R)/|W(Q_R,0)|\) is bounded, and \(2\partial_a m_{R,L}(Q_R)-g_R\to0\). The other complex first derivative \(2\partial_\eta m_{R,L}(Q_R)\) is bounded for each such \(L\).
* Put \(\ell=(\log R)^2\). For each \(L\), uniformly for complex increments \(|b'|\le 3\ell\) in the two base variables (Euclidean norm),
\[
 R\,[m_{R,L}(Q_R+b'/R)-m_{R,L}(Q_R)]
         \ \le\ \Re(2\partial_Q m_{R,L}(Q_R)\cdot b')+o(1).          \tag{13}
\]
For scalar complex \(|b'|\le 3\ell\), the initial data have a zero-free logarithm on the indicated \(a\)-disk and
\[
 \log\frac{W(a_R+b'/R,\eta_R,0)}{W(Q_R,0)}
          =g_R b'+\frac{\gamma_R b'^2}{2R}+o(1/R)                    \tag{14}
\]
uniformly, taking the log zero at \(b'=0\).

We justify the selection. On a slightly larger connected parameter product use compactness on \(n_R\le m_{R,1}\) for fixed small \(h\). The almost everywhere result (10) of Appendix A on the good set of positive measure excludes collapse. Pass to limits \(n_h\) in local \(W^{1,1}\). They agree with \(m_h\) almost everywhere on the good set and have the same first derivatives there almost everywhere, by the level-set rule. As \(h\downarrow0\), the \(n_h\) converge locally in \(L^1\) and in first derivatives to \(\pm\Re(C(a)\eta)\). Indeed \(n_h\le m_h\) gives locally uniform upper bounds, and agreement off sets of vanishing measure gives convergence in measure. Apply compactness and the potential argument of Appendix A. It follows also that the mass of the positive distribution \((2\pi)^{-1}\Delta_a n_R\) on the working product and a margin can be made arbitrarily small in the successive limits, using smooth compact cutoffs, since the limit is pluriharmonic.

Here are details for the classical second derivative. Work on nested \(a\)-disks. For almost every \(\eta\) write \(n_R\) as a potential of its slice zeros of weight (order)/\(R\) with a fixed smooth cutoff equal to one on an intermediate disk, plus a harmonic function there. The masses integrated in \(\eta\) tend to zero in the successive limits as just proved. The potentials thus tend to zero in \(L^1\), and the classical second derivatives of the harmonic parts converge in \(L^1\) on smaller disks to those of the limiting harmonic profile, by the interior estimate with integration in \(\eta\). The classical second derivatives of the potentials tend to zero in measure. We give the weak bound used for this last assertion.

For a finite positive atomic measure of mass \(M\) in the plane, the classical second derivatives of its log potential off the atoms exceed \(B>0\) in modulus on area at most \(C M/B\). One proof is the usual dyadic decomposition. Take maximal dyadic squares where mass exceeds \(B\) times area, with disjoint half-open conventions. Their total area is at most \(M/B\), and the average on each is at most \(4B\) by its parent. They include every atom. Replace the measure on each by this constant density. The new density has squared \(L^2\) norm at most \(4BM\), and the distributional second derivatives of its log potential have \(L^2\) norm at most a constant times that of the density by Plancherel, with multipliers \(2\pi\xi_i\xi_j/|\xi|^2\) from \(\Delta\log|x|=2\pi\delta_0\). Equivalently this estimate follows first for smooth compact densities by integrating by parts twice, using the decay of the potential derivatives at infinity, and then by approximation. Outside the concentric squares with side multiplied by five, each difference of measures has zero total mass, so its classical second derivative contribution is bounded by a constant times its original mass times the side length divided by distance to the center cubed. The integral there is at most a constant times its mass. Chebyshev's inequality with the enlarged areas proves the bound. Applying it on the slices proves the assertion about the potentials. Our Wirtinger convention gives
\[
                 g_R=2\partial_a n_R,\qquad
                 \gamma_R=2\partial_a^2 n_R
\]
off the zeros. Thus \(\gamma_R\) is close in measure in the successive limits to the indicated holomorphic second derivative.

For (14) the Taylor remainder can be controlled at fixed \(h\) without an assumed quantitative convergence rate. Omit \(a\)-disks of radius \(R^{-3/4}\) around the included zeros on the enlarged disk where the cutoff equals one. Their total area integrated in \(\eta\) is \(O_h(R^{-1/2})\) since the integrated number is \(O_h(R)\). For poles in the transition of the cutoff there is fixed separation. At the remaining points the supremum of the third derivative of the local holomorphic log divided by \(R\) on radius \(3\ell/R\) has integral \(O_h(1+R^{3/4})\). Indeed integrate the inverse cube of the distance outside the omitted disks with the scaled weights, and use the interior estimates for the harmonic parts. Taylor's formula for the unscaled log now gives an error times \(R\) tending to zero in measure since \(R^{-1}\ell^3(1+R^{3/4})\to0\).

To check (13), use the real four-dimensional potential decomposition of the subharmonic function \(m_{R,L}\) on nested balls, with bounded local masses and \(L^1\) norms at fixed \(h,L\). The fundamental solution is a negative constant times \(|x|^{-2}\). For \(r=3\ell/R\), the positive part of the Taylor remainder after the first derivative, maximized over increments of length at most \(r\), has integral \(O_{h,L}(r^2(1+|\log r|))\). Indeed at a pole distance \(d_0\le 2r\) use the upper bound zero for the translated negative kernel and the bound \(C(d_0^{-2}+r d_0^{-3})\) for the subtracted terms. For \(d_0>2r\) use \(C r^2 d_0^{-4}\). Integrate in the base and then against the bounded mass. The harmonic remainder is controlled by interior estimates. These upper bounds apply to the subharmonic representatives, using the potential with its upper semicontinuous values. Multiplication by \(R\) still gives convergence to zero in measure.

These estimates give the points as follows. First restrict to small \(h\) so the exceptional sets for the desired fixed closeness of \(g_R,\gamma_R\) have combined measure less than a quarter of \(|K|\) for large \(R\). Also restrict to a part of the good set in \(K\) of measure greater than half of \(|K|\) where the \(g_{\pm,h}\) are bounded away from zero and the first derivatives of \(m_{\pm,h}\) are bounded. Equation (11) gives the bounds on the ratios outside sets of arbitrarily small measure for large \(R\) at each fixed \(L\), and the first derivatives of \(m_{R,L},n_R\) converge in measure to those of \(m_h,n_h\). Use (13)–(14), making the remaining errors small for finitely many integer radii at a time. A diagonal selection with the radii increasing, followed by compactness of the selected bounded values, proves all the properties.

###### Transport through the bounded radial window

Keep \(h\) fixed as in the selection. Use scalar \(p'\) for the scaled \(a\)-increment and define
\[
 Z(p',\xi)=\frac{W(a_R+p'/R,\eta_R,\xi)}{W(Q_R,0)},\qquad
 X_R(\xi)=\xi+\xi^2/(2R),\qquad K_R=k^2\sigma\eta_R^2 .
\]
We prove, locally uniformly in the two complex variables for either sign,
\[
 Z(p',\xi)
 =\left.\left(1+\frac{\gamma_R}{2R}\partial_G^2\right)
       \exp\!\left(Gp'-K_R X_R(\xi)/G\right)\right|_{G=g_R}
      +o(1/R).                                                      \tag{15}
\]
The normal derivative at \(\xi=0\) is not freely specified.

For a proof choose a fixed complex unit \(e\) with \(\Re(g e)>0\), depending on the sign. At \(p'=p_0-e x,\ 0\le x\le\ell\), with \(p_0\) in any fixed compact disk, (13) and the ratio estimate give
\[
                    |Z|\le C e^{-c x}\quad (|\xi|\le L+1).
\]
The same bound holds for the unnormalized numerator divided by \(W(Q_R,0)\) when \(\eta_R\) there is varied by at most \(1/R\), by (13) for the two-variable increments. Indeed the coefficient of the \(a\)-increment converges to \(g\), and the coefficient of the \(\eta\)-increment remains bounded. Here \(c\) may be any sufficiently small positive constant. On the smaller \(\xi\)-disk, apply (13) of Appendix A with \(R^{-1}\partial_a=\partial_{p'}\). Cauchy estimates with this \(\eta\)-margin and a fixed radial margin show that
\[
      Z_{p'\xi}=-K_R(1+\xi/R) Z+O_h(R^{-2})e^{-c x}.                  \tag{16}
\]
In fact \(\mathcal D^2\) there costs \(O(R^2)\) including the coefficients. The proposed approximation in (15) solves the displayed equation without error by differentiation in \(G\); it too is bounded by \(C e^{-c x}\) for smaller \(c\). Its initial values at \(\xi=0\) have error \(o(1/R)e^{-c x}\) on the full segments by (14) and expansion of the exponential, since \(\ell^4/R^2=o(1/R)\).

For precision subtract the approximation, and at \(x\in[0,\ell]\) integrate the difference equation in \(p'\) from \(p_0-e\ell\) and in \(\xi\) from zero. In the norm \(\sup_{0\le x\le\ell}e^{c x/2}|\cdot|\) integration in \(p'\) costs at most \(2/c\). The far endpoint data are \(O(e^{-c\ell/2})\) in the resulting bound. The initial error is \(o(1/R)\), and the integrated forcing error is \(O_h(R^{-2})\). The remaining radial integral has bounded coefficient in this norm and fixed path length. Gronwall's inequality along radial segments proves (15) at \(p_0\), uniformly on compact sets.

###### The product has a simple radial zero after subtracting one

Use subscripts \(+,-\) for the two selections and write \(g_\pm,\gamma_\pm\) for their limits. At the chosen points \(g_-=-g_+\). For instance, at fixed \(h\) the sum of the two limiting first derivatives in \(a\) is zero almost everywhere on the good set by (14) of Appendix A and the level-set rule. The selection can and does require that the approximating derivatives differ from those limits at \(Q_R\) by \(o(1)\). Alternatively one may take the leading product of (15) and use the returns for all fixed \(p'\) as in the next argument. Put \(g=g_+\) and
\[
              \delta_R=g_{+,R}+g_{-,R},\quad
              D(p',\xi)=p'+K_*\xi/g^2 .
\]
Here \(D(p',\xi)\) is a linear form, unrelated to the offset disk. Let \(J=A_+A_-\) in the displayed \(p',\xi\) coordinates. There is a return for \(p'=0\) at bounded \(\xi\), so (15), \(\delta_R\to0\), and \(\rho(\xi)/\rho(0)\to1\) give \(J(0,0)\to1\). In fact \(J\to1\) locally uniformly. Use the logarithm near one, with \(c_R=\log J(0,0)\). Formula (15) yields
\[
\begin{split}
 \log J(p',\xi)
   ={}& c_R+\delta_R
               \left(p'-\frac{K_R X_R(\xi)}{g_{+,R}g_{-,R}}\right)\\
     &+\frac1R\left\{\frac{\gamma_++\gamma_-}{2}D(p',\xi)^2
        -\left(2+\frac{K_*(\gamma_+-\gamma_-)}{g^3}\right)\xi\right\}
          +o(1/R) .                                                 \tag{17}
\end{split}
\]
Indeed \(\partial_G^2\exp(Gp'-K_R X_R/G)\) divided by that exponential is \((p'+K_R X_R/G^2)^2-2K_R X_R/G^3\). Dividing the product by \(\rho\) supplies \(-2\xi/R\) in the logarithm.

For every fixed complex \(p'\) there is a return in the **same bounded disk** \(|\xi|\le L_h\) for all sufficiently large \(R\) along this sequence. The reason is that \(Q_R\) is in a fixed compact set with margin and \(p'/R\to0\). At every such return \(\log J=0\). First \(R(|c_R|+|\delta_R|)\) is bounded. Otherwise divide (17) by \(|c_R|+|\delta_R|\) along a divergent subsequence on that scale, extracting limits of the two normalized coefficients. We obtain a nontrivial affine function of \(D(p',\xi)\) which for every \(p'\) has a zero in \(|\xi|\le L_h\), impossible by taking \(|p'|\) large. The zeros may be extracted separately for each fixed \(p'\), since the functions themselves converge locally uniformly.

Now take limits of \(Rc_R,R\delta_R\). The limiting polynomial for \(R\log J\) must again have a bounded \(\xi\)-zero for every \(p'\). The quadratic and linear coefficients in \(D\) must both vanish, in that order by letting \(|p'|\to\infty\). Hence
\[
            \gamma_-=-\gamma_+,\qquad R\delta_R\to0,\qquad
       R\log J(p',\xi)\longrightarrow
                  c_* -2(1+ K_*\gamma_+/g^3)\xi                       \tag{18}
\]
along a subsequence, with \(c_*=\lim Rc_R\). The last slope is nonzero by (12). Thus at \(Q_R\) there is exactly one zero of \(J-1\) on each sufficiently large fixed disk of \(\xi\) for sufficiently large \(R\), counted with multiplicity, by the argument principle on circles about zero enclosing the limiting root. This is the required common return by (3) of Appendix A. In particular the count for the selected family there is one, and every other point of that family goes to unbounded distance from \(T_*\) in \(t\), since \(h\) is fixed.

###### Transport of the isolation over the whole parameter product

We give details because a single fiber and convergence of the normalized counting measures alone would not establish a single holomorphic graph. Work still at fixed \(h\), in the finite family defining \(T_*\). Use the positive harmonic sums of Appendix A with parameters \(c,c/2\) and center \(T_*\), on the connected lifted product. Denote the largest initial unit-interval count there at the chosen reference fiber by \(J_0\). Then \(J_0\) is bounded along our sequence. In fact over the compact set of \(Q_R\) the \(c\)-sum of real parts is at least \(c_1 J_0\) and the tail \(|\Re t-T_*|>L'\) is at most \(C e^{-cL'/2}J_0\) as in (3) there. Taking \(L'\) large and fixed, the central part contains just one point, for a larger fixed radius in \(\xi\) if necessary, since all imaginary parts are bounded at this \(h\). This proves the bound.

For **every** real center \(y'\) the same positive harmonic sum with parameter \(c\) and center \(y'\) is now bounded uniformly at the reference fiber by the geometric series over unit intervals. Harnack gives a bound uniform over the compact set of \(Q_R\), independent of \(y'\). Consequently every unit interval has uniformly bounded count at \(Q_R\). Let \(L_R'\to\infty\) sufficiently slowly that at \(Q_R\) the interval \(|\Re t-T_*|\le 2L_R'\) contains just the one bounded return. At each center \(T_*\pm L_R'\) the \(c\)-sum tends to zero at \(Q_R\) by the unit counts, the diverging gaps, and the bounded distance of the single central point from \(T_*\). Harnack again shows the sums tend to zero uniformly on each compact subset of the lifted product. Thus the two vertical cuts avoid the family on every such subset for large \(R\).

Use any connected relatively compact subproduct containing the selected compact set in its interior. The family between the new cuts has constant degree one, by the fiber at \(Q_R\). It is a single holomorphic graph there, with fiber order one. This graph has \(t-T_*\) bounded on each smaller connected compact subproduct at fixed \(h\). Indeed its imaginary part is bounded and a value at \(Q_R\) is bounded, so interior harmonic gradient estimates and the Cauchy–Riemann equations bound the other values along compact paths. By choosing the subproducts with margins, the same applies to any prescribed compact subsets. All other points of the finite family tend to infinite distance from the graph uniformly on compact subsets. Points of the common divisor outside the original finite family are also uniformly distant by the original empty intervals about its cuts. In particular the graph is isolated in bounded windows as claimed.

###### Centering on a fixed cover and computing the pole

Return to \(\nu=\sqrt h/\eta\) and take a diagonal sequence of graphs. The lifted products have outer radii tending to \(\sqrt b\) in \(\nu\), inner radii \(h\), and offset disks exhausting \(D\). At each step take the fixed-\(h\) subproducts large enough to include the chosen reference parameter, the selected compact set in \(Q\), and the parts needed below. In particular one can include \(2h\le|\nu|\le b_1\) for any fixed \(0<b_1<\sqrt b\), and \(1/j\le|\eta|\le j\) at step \(j\), by taking \(h\) small enough first. The offset disks can grow to \(D\) with margins at each step. The isolation on each such compact set can be made larger than \(j\) in \(t\), by taking \(R\) large. Require also \(R\ge j h^{-j}\).

To specify one additional condition for this diagonal, at each fixed \(h\) the isolated graph near a prescribed compact set in \(Q\) has \(|\xi|\le C_h\) there uniformly in sufficiently large \(R\), by the bounded shift just proved. Choosing any larger fixed integer in (10) of Appendix A gives, almost everywhere on the good set,
\[
   R^{-1}\log|A_+(t_j(a,\nu),a,\nu^2)|-m_{+,h}(a,\eta)
                       \longrightarrow 0                              \tag{19}
\]
at fixed \(h\), where evaluation uses (S). The selected points \(Q_R\) used in proving isolation are not used for this convergence. All extractions at fixed \(h\) preserve the almost everywhere limits of Appendix A. The exceptional measure on compact sets tends to zero as \(h\downarrow0\), so the diagonal can enforce convergence of the left rate in (19) to \(\Re(C(a)\eta)\) locally in measure. Here \(C\) belongs to the second limit of Appendix A. Also require \(t_j/T_*\to1\) uniformly on each of the compact sets chosen at step \(j\), which is possible by the first cuts. In particular \(T_j/T_*\to1\).

Write \(f_j=t_j-T_j\). The uniform physical estimate at common roots is
\[
                          |\Im f_j|\le C_1/|\nu| .                    \tag{20}
\]
Indeed \(|\Im(\sigma t_j^2)|\le C_2 |t_j|/|\nu|\) by the separated physical layers. The constants can be fixed over the initial closed line chart, and \(\Re t_j\ge |t_j|/2\) on our sets for large \(j\). By harmonic interior gradients and the reference normalization, \(f_j\) is locally bounded on the fixed punctured product, so a subsequence converges there as in (T).

We need also the behavior at the moving arguments \(\nu=\sqrt h/\eta\). On each smaller offset disk expand \(f_j=\sum_{m\in\mathbb Z}d_{m,j}(a)\nu^m\) in the available annulus. At a fixed positive radius \(b_2<\sqrt b\), local boundedness gives \(|d_{m,j}|\le C b_2^{-m}\) for \(m\ge0\) and convergence of \(d_{-1,j}\) to the residue \(d_{-1}\) of \(f\). On \(|\nu|=2h\), taking the negative Fourier coefficients of the imaginary part in (20) gives
\[
             |d_{-m,j}|\le C(2h)^{m-1}+|d_{m,j}|(2h)^{2m},
                          \qquad m\ge1 .
\]
Thus all limiting orders below \(-1\) vanish, and
\[
               \sqrt h\, f_j(a,\sqrt h/\eta)
                       \longrightarrow d_{-1}(a)\eta                 \tag{21}
\]
locally uniformly for \(a\in D,\ \eta\ne0\). This follows by summing the geometric bounds for \(m\ge2\) and the ordinary positive series. There is at most a simple pole.

At the graph \(A_+=e^{ik\sigma t_j^2}\). Since \(T_j\) is real, \(T_j/T_*\to1,\ R=T_*/\sqrt h\), equations (19) and (21) imply
\[
                    \Re(2ik\sigma d_{-1}(a)\eta)=\Re(C(a)\eta).
\]
The quadratic error is \(O(1/(Rh))\) on compact sets and the real parts agree everywhere by continuity. Varying complex \(\eta\) gives \(2ik\sigma d_{-1}=C\), proving (U) and nonvanishing throughout \(D\). This proves the theorem.

###### Appendix A. The single-center rate and its sparse-band input

###### A single center for the two exponential rates forced by nonaxial returns around a clear axial line

###### Rate theorem statement

Use the original three-dimensional experiment with any given \(k>0,\ |d|=1\), unit plane \(p=e^{ikd\cdot X}\), zero Dirichlet total \(U=p+s_{\rm out}\), exterior Helmholtz equation and outgoing convention \(s_{\rm out}(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). The material is a bounded nonempty path connected open set with smooth compact connected embedded one-sided complete boundary and connected full exterior. No topological restrictions are added. Put \(A_+=p-U,\ A_-=\bar p-\bar U\) on the real exterior. Use their single-layer continuations with a common determination of the distances from the wall as in the appendix.

Take a real orthonormal frame \(n,v_0,d\), and set
\[
 w=n+i v_0,\qquad B=\bar w/2,\qquad
 w(u)=w+u d-u^2 B/2,\qquad X=s w(u)+aB .
\]
Thus \(d\cdot X=su\). A real translation of the frame, if desired, is accompanied by division by the two constant incident phases. Let \(D\) be a bounded open disk of offsets \(a\). Suppose the lines \(w(u)\cdot y=a\) miss the wall on a neighborhood of \(\bar D\times\{|u|\le b\}\), \(b>0\), with a continuous choice of \(\sqrt{2(a-w(u)\cdot y)}\) there over all \(y\) of the wall, holomorphic in the parameters. Such disks can be taken locally at any clear axial line with a lift. The radial lift is fixed by using this choice times \(\sqrt s\) and the factor near one from the lower order terms in the actual distances.

Suppose there are points on common zero **hypersurfaces** of \(U_\pm=e^{\pm iksu}-A_\pm\), with \(|s|\to\infty\) and \((a,u)\) in a compact subset of \(D\times\{0<|u|< b\}\). Both markings are allowed. We prove a necessary condition involving only the physical corrections. The hypothesis refers to nonaxial escape in the same line neighborhood as a clear axial line. It does not require a coherent graph or any bounds on the return multiplicities.

There are \(\sigma\in\{1,-1\}\), a sequence \(h\downarrow0\), and scales \(R\to\infty\), with \(R h^N\to\infty\) for every fixed \(N\), such that, in
\[
             u=h\zeta,\qquad s=R^2\rho,\qquad
                    \rho=\sigma v^2,\quad \sqrt s=R\sqrt\sigma\,v
\]
for a fixed square root of \(\sigma\), we have
\[
 \frac1R\log|A_\pm(s,a,u)|
             \ \longrightarrow\ \pm\Re\big(C(a)v\big)
       \quad\text{in }L^1_{\rm loc}
        \big(\mathbb C^*_v\times D_a\times\mathbb C_\zeta\big),          \tag{1}
\]
where \(C\) is holomorphic, \(C(a)^2=-2\sigma k^2(a-P)\) for one \(P\notin D\). This is a point-source **rate**, with one center for both signs and on the full lifted radial plane. No representation by a point source is asserted. The root choices in (1) use the same \(v\) for both physical signs.

There is also a conclusion at much smaller radial distances on these scales. Write
\[
       \zeta=\eta^{-2},\quad v=\eta(1+\xi/R),
        \qquad \eta\ne0 .
\]
Along the same diagonal sequence, for every fixed \(L<\infty\),
\[
 \sup_{|\xi|\le L}|A_+A_--1|\ \longrightarrow 0
                  \quad\text{locally in measure in }(a,\eta).        \tag{2}
\]
Lebesgue measures in complex coordinates are used. The scales in the proof have selected common returns within bounded \(\xi\)-distance on every compact parameter set when \(h\) is held fixed and \(R\) tends to infinity first. That bound is allowed to deteriorate as \(h\) tends to zero. In fact the proof gives (1) for subsequences of the successive limits described below. No exclusion of all escape, general uniqueness or counterexample is asserted.

###### Rate theorem proof

###### Returns on compact annuli of tilts

Use the sparse band result in the appendix with \(\alpha=u\). Pass to a subsequence with \(\Re t\to+\infty\), \(t^2=\sigma su\) and a fixed \(\sigma\). For every sufficiently small fixed positive \(h\), take a connected relatively compact product of an offset disk and a puncture-free annulus in \(0<|u|<b\), containing the compact set of the hypothesis in its interior. Here the annulus surrounds zero without containing it. Choose the products so that in the offset variable the disks exhaust \(D\), and in the coordinates \(u=h/\eta^2\) the lifted annuli exhaust \(\mathbb C^*_\eta\) on compact sets as \(h\downarrow0\). For example one may use lower radius \(h^2\) and an outer radius fixed sufficiently near \(b\).

For fixed \(h\) the appendix supplies radial cuts on either side of arbitrarily high selected points, common to the closed product and both markings. We can take the two cuts at ratios tending to one relative to the height of the point, since their successive gaps are sublinear. Between the cuts the common divisor gives a finite proper family, including multiplicities. Pull back to \((a,\eta)\) and use \(\sqrt{s}=\sqrt{\sigma}\,t\eta/\sqrt h\). The family on this particular determination is nonempty because both values of \(\eta\) are present, and changing \(\eta\) to \(-\eta\) changes the determination at fixed \(t\). On the connected lifted product its degree is constant and positive, by the local monic polynomial descriptions with the fixed cuts. This argument needs no globally labeled roots.

We specify a real height \(T\) for each such family. At one fixed interior base point choose a unit interval with the largest number \(J\) of the \(\Re t\)'s in it and take its midpoint \(T\). Thus \(T\to\infty\). On each compact subset of the lifted product there is at every parameter some return satisfying
\[
                              |t-T|\le L_h' .                         \tag{3}
\]
Here the constant may depend on the compact set but not on the family. To prove this, the imaginary parts of all the \(t\)'s have a fixed bound for fixed \(h\) on the closed product. For \(c>0\) sufficiently small, both \(c\) and \(c/2\) give positive harmonic real parts of
\[
                          \sum_i\frac1{\cosh(c(t_i-T))}
\]
on the base. The sums are holomorphic by symmetric summation, and each real part of a summand is comparable to \(e^{-c|\Re t_i-T|}\) since \(|c\Im t_i|\le\pi/4\). At the chosen point the sums of these real parts are comparable to \(J\) by the choice of the interval and a geometric series. Harnack's inequality gives the same comparability on compact subsets. For the \(c\)-sum, the part with \(|\Re t_i-T|>L\) is at most a constant times \(e^{-cL/2}J\) by the \(c/2\)-sum. This proves (3).

Put \(R=T/\sqrt h\). In the coordinates of (2), \(t=T+\sqrt h\,\xi\), so (3) puts a return in \(|\xi|\le L_h\) on each compact set, for one finite constant per set at fixed \(h\). All limits below first use such sequences \(R\to\infty\) at fixed \(h\). The fixed-\(h\) subsequences may depend on \(h\).

###### Full rates and rates on the shrinking radial disks

Suppress the choice of physical sign when convenient, and put \(V=\sqrt{\rho}\,A\) on the radial double cover. The explicit distances have
\[
            (X-y)^2=2R^2\rho(a-w(h\zeta)\cdot y)+(aB-y)^2.
\]
The layers and separation show on compact sets of \(v\ne0,\ a\in D,\ \zeta\in\mathbb C\) that \(R^{-1}\log|V|\) has upper bound \(C_0|v|+o(1)\) with one \(C_0\) independent of the compact set, for \(h\) sufficiently small there. At fixed \(h\) use \(|h\zeta|<b\). As in the appendix the metric gives
\[
 V_{\rho a}=-\frac{k^2 R^2}2 V-\frac1{2R^2 h^2\rho^2}V_{\zeta\zeta}.   \tag{4}
\]
Multiplication by \(\sqrt\rho\) has canceled the first derivative.

For a compact range of \(Q=(a,\eta)\) write
\[
 W(Q,\xi)=V\big(\rho=\sigma\eta^2(1+\xi/R)^2,\ a,\ \zeta=\eta^{-2}\big),
 \qquad
 m_{R,h,L}(Q)=\frac1R\log\max_{|\xi|\le L}|W(Q,\xi)|.
\]
For fixed positive \(L\) these are plurisubharmonic rates, by taking the maximum over a fixed disk in the indicated analytic family. On the larger disk \(|\xi|\le c_0 R\) the fields are bounded by \(e^{C_1 R}\) locally uniformly, with \(c_0>0\) fixed sufficiently small. At one \(|\xi|\le L_h\) both \(A_\pm\) equal their incident phases with product one by (3). Thus each maximum on that disk is at least \(e^{-C_2R}\), with \(C_2\) independent of small \(h\) on each fixed compact parameter set for sufficiently large \(R\) at that \(h\). Applying the three-circles inequality up to \(c_0 R\) shows that the difference between rates on any two fixed positive radii is \(o(1)\) at fixed \(h\). Indeed compare both to a larger fixed radius including \(L_h\), using that its interpolation weight on the largest circle is \(O_h(1/\log R)\). In particular on the unit disk the rates are bounded above and below on compact sets with limiting bounds independent of sufficiently small \(h\).

Take subsequential local \(L^1\) limits at fixed \(h\) of the full rates and of the unit disk rates, denoted by \(F_h(v,a,\zeta)\) and \(m_h(a,\eta)\), for both signs at once. Use the entire fixed-\(h\) full domain above and the lifted products for the disk rates. The lower bound at the disk maxima excludes locally uniform collapse of the full rates. We use plurisubharmonic representatives. The elementary upper limit property for local \(L^1\) convergence of plurisubharmonic functions (by submeans on balls) gives
\[
                       m_h(a,\eta)\le F_h(\eta,a,\eta^{-2}).           \tag{5}
\]
For example apply the upper limit property at points of almost everywhere convergence of the disk rates, then use the submean characterization of the representatives. Extract again as \(h\downarrow0\) to get local \(L^1\) limits \(F,m\). The preceding bounds and (5) exclude collapse. Since \(F\le C_0|v|\) on the whole domain, it is independent of \(\zeta\) by the one-variable subharmonic Liouville theorem, allowing identically minus infinity on a slice. In particular
\[
                              m(a,\eta)\le F(\eta,a).                 \tag{6}
\]
All extractions and comparisons can be done along countable exhaustions.

The full limits satisfy, in a local coordinate \(\rho=\sigma v^2\),
\[
                     2(2\partial_\rho F)(2\partial_a F)=-k^2
                               \quad\text{a.e.}                     \tag{7}
\]
Indeed at fixed \(h\) divide (4) by \(R^2 V\). The first derivatives of the scaled logarithmic moduli converge in local \(L^1\), and classical second derivatives of the local holomorphic logs divided by \(R^2\) tend to zero in measure, by the slice argument in the appendix. The \(\zeta\) term after division has the additional factor \(1/(R^2h^2)\) on the normalized second derivative of the field relative to itself. Thus (7) holds first for \(F_h\). The first derivative convergence also holds in passing to \(F\), proving (7). In particular \(2\partial_a F\ne0\) almost everywhere. No restriction of this almost-everywhere identity to a preassigned diagonal for \(F_h\) is made.

###### There is no loss of rate on the diagonal in the second limit

We prove equality in (6). We include the propagation estimate, which uses the mixed equation and a prescribed *value on the diagonal*, without requiring any single-valued return graph. This part uses the moving lower limit idea of the native 75-VO1 calculation.

In local \(\rho,a,\zeta\) coordinates let \(f(\zeta)=\sigma/\zeta\), corresponding to \(v=\eta\) on the sheet in use. For a fixed starting \(a_*\) integrate (4) between \(a_*,a\) and between \(f(\zeta),\rho\). The known term is
\[
  V(\rho,a_*,\zeta)+V(f(\zeta),a,\zeta)-V(f(\zeta),a_*,\zeta).
\]
Suppose the lengths in \(a,\rho\) are at most \(r,d_1\), respectively, on the evaluation set, and allow an additional complex margin \(\delta>0\) in \(\zeta\), with all straight \(a\)-segments and the resulting radial paths in the chart. If \(L_f\) bounds \(|f'|\), the radial paths needed stay within distance \(d_1+2L_f\delta\) of the initial \(f(\zeta)\). Use a radial chart bounded away from zero. If the three known terms are bounded in modulus by \(N\) each over these evaluations including the margins, then for fixed \(r,d_1,\delta,h\) and all sufficiently large \(R\)
\[
         |V|\le 6 N\exp\!\left(C R\sqrt{r(d_1+L_f\delta)}\right).       \tag{8}
\]
The constant \(C\) can be fixed locally independently of small \(r,d_1,\delta,h\). The threshold on \(R\) can depend on them.

For a proof, iterate the double integral operator \(j\) times. At each occurrence of \(\partial_\zeta^2\) use a Cauchy circle of radius \(\delta/j\), acting on the entire inner expression with its moving lower limits, costing at most \(2j^2/\delta^2\). Thus in each integral its current \(\zeta\) differs from the previous one by at most \(\delta/j\). The nested \(a\)-integrations contribute at most \(r^j/j!\). For the radial integrals follow straight segments toward the current \(f\). If the step has length \(l\), the remaining distance to the current target decreases by \(l\) and then increases by at most \(L_f\delta/j\) in changing target. Thus the nonnegative step lengths have sum at most \(D_1=d_1+L_f\delta\), and their integration volume is at most \(D_1^j/j!\). This also proves the claimed bound on where the paths run. On taking absolute values the bound for the iterated operator acting on bounded data, relative to their enlarged supremum, is therefore
\[
             \frac{(r D_1)^j}{(j!)^2}
                \left(\frac{k^2 R^2}{2}
                         +\frac{C'j^2}{R^2 h^2\delta^2}\right)^j .
\]
The estimate uses the Cauchy integrals before estimating any inner operator, so differentiations of its coefficients require no extra count. Split the power using \((b+c)^j\le(2b)^j+(2c)^j\) for nonnegative \(b,c\). The second series from \(j=1\) is bounded by a geometric series of sum at most one for sufficiently large \(R\), by \(j!\ge(j/e)^j\). The first series from \(j=0\) is bounded by the exponential in (8) by comparison with the square of the exponential series. The iterated remainder tends to zero for fixed sufficiently large \(R\), using boundedness of the actual field on the enlarged compact sets. This proves (8).

Identify \((a,\eta)\) with \((a,v)\) on the diagonal. If \(F>m\) at a point, choose real numbers \(l_0<l_1\) between their values. On a neighborhood \(m<l_0\) and somewhere \(F>l_1\). There is an upper smooth test for \(F\) touching at a point \(P\) of this neighborhood with value \(F(P)>l_1\) and nonzero derivative in \(a\). Here is a justification. If not, every smooth upper test for \(G=\max(F,l_1)\) has zero \(a\)-derivative, since at the lower level it also touches a constant from above. On small closed product balls maximize \(G(X)-M|X-X'|^2\), for \(X'\) in a strictly smaller product. For all large \(M\) the maximizers are interior and the test property implies \(X_a=X'_a\). Varying only \(X'_a\), the maximum changes by at most \(M\) times the squared displacement by using the two maximizers in turn. Subdivision gives independence of \(X'_a\). Letting \(M\to\infty\) proves local independence of \(G\) in \(a\). But \(\{F>l_1\}\) has positive measure by submeans, and there \(G\) and \(F\) have equal weak first derivatives almost everywhere by the Sobolev level-set rule. This contradicts (7).

Use \((a,\rho)\) for the upper test near \(P\), and put \(M_0=F(P)\). Choose \(a_*\) at distance \(r_0\) in the strictly decreasing \(a\)-direction of the upper test. At this fixed \(a_*\) and for \(\rho\) within \(O(r_0^2)\) of \(\rho(P)\) the bound on \(F\) is \(M_0-c r_0\), with \(c>0\) fixed and \(r_0\) sufficiently small. On the moving diagonal in the same patch \(m<l_0\). Use (8) near the point \((P,\zeta=1/v(P)^2)\), with \(r\le2r_0\), \(d_1,\delta\) of order \(r_0^2\), and the \(a\)-paths in the given neighborhood. Work first with closed sets containing a fixed smaller open set about that point. The upper bounds on \(F,m\) yield the corresponding bounds on the known terms with rates at most \(M_0-c r_0/2\), successively for sufficiently small \(h\) and sufficiently large \(R\) on its subsequence. This follows by applying the upper limit property twice with a little slack, using the unit disk maximum for the diagonal data, and the independence of \(F\) from \(\zeta\) for the starting data. The cost in (8) divided by \(R\) is \(O(r_0^{3/2})+o(1)\). This gives a strict upper bound below \(M_0\) for the full limiting rate on a neighborhood of the point, impossible by submeans. Thus
\[
                             m(a,\eta)=F(\eta,a).                    \tag{9}
\]

###### A normal profile at almost every point of nonzero tangential derivative

We now keep \(h\) fixed. Write \(g_h=2\partial_a m_h\). We show that after subselection, for almost every \(Q=(a,\eta)\) with \(g_h(Q)\ne0\), the values of \(W\) on any fixed bounded \(\xi\)-disk are nonzero for sufficiently large \(R\), and
\[
 \begin{split}
      \frac1R\log|W(Q,\xi)|&\longrightarrow m_h(Q),\\
     \frac{W(Q,\xi)}{W(Q,0)}&\longrightarrow
                  \exp\!\left(-\frac{k^2\sigma\eta^2}{g_h(Q)}\xi\right)
 \end{split}                                                         \tag{10}
\]
uniformly there. We prove this without interchanging limits on shrinking tubes with limits of logarithmic derivatives off those tubes.

Fix an integer disk radius \(L\ge1\). Set \(M_R=m_{R,h,L}\), \(N_R=\exp(R M_R(Q))\) at the point being studied. The convergence to \(m_h\) is in local \(W^{1,1}\) by the first derivative argument in the appendix. For a further subsequence and almost every \(Q\), on every fixed bounded set of increments \(b'\in\mathbb C^2\) we have
\[
    R\big(M_R(Q+b'/R)-M_R(Q)\big)
       \longrightarrow \Re\big(2\partial_Q m_h(Q)\cdot b'\big)
                       \quad\text{in local } L^1(db').               \tag{11}
\]
Indeed the error tends to zero in local \(L^1(dQ\,db')\) by integrating the gradients on segments, using the strong first derivative convergence and continuity of translations of the limiting gradient in \(L^1\). The segment formula follows also by smooth approximation in that norm. Extract over countably many compact sets and radii, also giving \(M_R(Q)\to m_h(Q)\) almost everywhere.

The left side in (11) is plurisubharmonic in \(b'\), so on compact sets it is bounded above by the displayed limiting linear function plus \(o(1)\), by submeans. It follows that
\[
 \sup_{|\xi|\le L}
 \left|N_R^{-1}\left(R^{-1}\partial_a W(Q,\xi)-g_h(Q)W(Q,\xi)\right)\right|
                         \longrightarrow0 .                         \tag{12}
\]
In fact for any sequence of \(\xi\)'s in the closed disk, the normalized holomorphic functions of \(b'\),
\[
                      W(Q+b'/R,\xi)/N_R ,
\]
are locally uniformly bounded and every limit on \(\mathbb C^2\) is a constant times \(\exp(2\partial_Q m_h(Q)\cdot b')\) by (11) and Liouville's theorem. Taking derivatives at zero proves (12) by contradiction. This argument includes moving boundary maximizers.

At fixed \(\rho\), \(\partial_\zeta\) in (4) becomes
\[
              \mathcal D=-\frac{\eta^3}2
                       \left(\partial_\eta-\frac{R+\xi}{\eta}\partial_\xi\right).
\]
Using \(\rho_\xi=2\sigma\eta^2(1+\xi/R)/R\), we have
\[
 \partial_\xi(R^{-1}W_a)
       =-k^2\sigma\eta^2(1+\xi/R)W
        -\frac{\sigma\eta^2(1+\xi/R)}{R^4 h^2\rho^2}\mathcal D^2 W .   \tag{13}
\]
The last term integrated from 0 to any \(\xi\) on the closed disk is \(o(N_R)\), uniformly for the fixed \(h,Q,L\). We give details on the boundary of the disk. By (11) and Cauchy estimates,
\[
          |W|+R^{-1}|W_\eta|+R^{-2}|W_{\eta\eta}|\le C N_R .
\]
Also \(|W_\xi|\le C R N_R\) throughout the closed disk. To see this, truncate the Taylor series at zero at degree \(\lceil R\rceil\), using the \(e^{C R}\) upper bound up to \(c_0R\) and the lower bound \(N_R\ge e^{-C'R}\). The discarded tail and its derivative on the fixed disk are \(o(N_R)\). For a polynomial of that degree, its maximum on radius \(L(1+1/R)\) is at most a fixed multiple of its maximum on \(L\) by inversion at infinity. Cauchy's estimate gives the derivative bound. In (13) the coefficients of \(W_{\xi\xi},W_{\eta\xi},W_{\eta\eta}\), including the prefactor of the last term, have orders \(O_h(R^{-2}),O_h(R^{-3}),O_h(R^{-4})\), respectively, with the same bounds on their first \(\xi\)-derivatives. The first-order terms in \(W_\xi,W_\eta\) have bounds \(O_h(R^{-3}),O_h(R^{-4})\). Integrate by parts once on each second-order term containing a \(\xi\)-derivative. The stated bounds give the desired \(o(N_R)\).

Let \(Y_R=W(Q,\cdot)/N_R\). By (12) and integration of (13) we get uniformly on the disk
\[
          g_h(Q)(Y_R(\xi)-Y_R(0))
              =-k^2\sigma\eta^2\int_0^\xi Y_R(\tau)\,d\tau +o(1).
\]
When \(g_h(Q)\ne0\), iteration of the integral equation on straight segments (or Gronwall's inequality) gives \(Y_R(\xi)=Y_R(0)\exp(-k^2\sigma\eta^2\xi/g_h(Q))+o(1)\). Since the supremum of \(|Y_R|\) is one, \(|Y_R(0)|\) stays bounded below. The limiting exponential has no zeros, which proves (10).

###### Identifying the two signs and the center

Take the extractions in (10) for both signs. For fixed \(h\) restrict to the measurable set where both \(g_{+,h}\) and \(g_{-,h}\) are nonzero. Almost everywhere on this set (3) and (10) imply
\[
                           m_{+,h}+m_{-,h}=0 .                        \tag{14}
\]
Indeed choose a common return in the bounded disk supplied on a compact set at this \(h\), using an integer \(L\) larger than its bound. At the return \(W_+W_-=\rho\), whose modulus stays bounded above and away from zero there. This uses neither a choice continuous in the parameters nor a limit of the chosen roots. By the Sobolev level-set rule the two \(g_h\)'s are then opposite almost everywhere on the same set. Consequently the two exponentials in (10) multiply to one. Comparing again at the return, and using the ratio of the two values of \(\rho\) at bounded \(\xi\)'s tending to one, gives \(A_+A_-\to1\) uniformly on every fixed bounded \(\xi\)-disk at almost every such \(Q\).

By (9), convergence of first derivatives in local \(L^1\) as \(h\downarrow0\) and (7), the complement of these good sets has measure tending to zero on every compact subset. In particular (14) implies \(F_++F_-=0\) almost everywhere, where we use the independence from \(\zeta\) and identify \(v=\eta\). The two limits are plurisubharmonic, so they are opposite pluriharmonic functions everywhere. Their moduli are bounded by \(C_0|v|\). For each \(a\) the function \(F_+\) is therefore harmonic through \(v=0\), is zero there, and has at most linear growth on the plane. It is \(\Re(C(a)v)\) by the interior derivative estimates. The function \(C=2\partial_v F_+\) is holomorphic in \(a\) by pluriharmonicity. Equation (7) gives \(CC'/\sigma=-k^2\). Thus \(C(a)^2=-2\sigma k^2(a-P)\) for a constant \(P\), which cannot be in \(D\) because a holomorphic square cannot have a simple zero.

Finally choose a diagonal sequence. On successively larger compact sets ensure that the full rates are close in \(L^1\) to their fixed-\(h\) limits, and that the errors in the asserted product convergence on the good sets tend to zero in measure for successively larger integer disks. This is possible by (10)–(14) at fixed \(h\) and the shrinking measure of the excluded sets in the second limit, passing to a further subsequence of \(h\)'s if necessary. At step \(j\) take \(R\ge j h^{-j}\). The factor \(\sqrt\rho\) in \(V\) does not affect (1). This proves both statements.

###### Appendix. Sparse bands and the logarithmic limit facts used above

The following is the underlying argument from R2398, supplied here to make the dependence explicit. Its \(v\) in the frame is the real vector called \(v_0\) above. Its radial variable \(z\) is scaled by the incident projection. Its letters \(R\) and \(q\) refer only to this appendix.

###### Sparse band statement

Fix \(k>0,\ |d|=1,\ p(X)=e^{ikd\cdot X}\). The scattering problem has a nonempty bounded path connected open material \(A\), connected compact embedded one-sided smooth complete wall, connected full exterior, zero Dirichlet total \(U=p+s_{\rm out}\) on the wall, and outgoing correction with expansion \(e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). Topology is unrestricted. The result concerns both physical signs \(U_+=U,\ U_-=\bar U\), with holomorphic continuation of the latter from real points. Use
\[
                   A_\pm=e^{\pm ikd\cdot X}-U_\pm .
\]
In continuation the squared distances for the two signs use the same determination, continued from the real exterior. The local assertions hold on either available kernel lift separately and on their union. All complex spatial dot products are bilinear.

Use a bounded real center \(Y\), real orthonormal \(n,v,e\), and
\[
 B=(n-iv)/2,\quad w(u)=n+iv+u e-u^2 B/2,\quad
 X=Y+s w(u)+a B,\qquad q=(a,u),\quad \alpha=d\cdot w(u).
\]
The two complex parameters \(q\) describe the oriented real line \(w(u)\cdot(y-Y)=a\). Work locally where \(\alpha\ne0\) and this line misses the wall. In particular the assertion includes trapped components of line space. For either \(\sigma=1,-1\) take the radial coordinate
\[
                 t=\sqrt{\sigma\alpha s},\qquad \Re t>0 .
\]
We consider points at large \(|s|\) on the **common hypersurfaces** of both totals over the open parameter chart. Equivalently take their common zero divisor with minimum vanishing multiplicities. One can reduce the multiplicities. On each fiber count the orders of this divisor restricted to the fiber, without adding accidental coincidences of higher codimension in the ambient space.

For every compact parameter subset \(K\) in such charts, the following hold.

1. In a neighborhood of the indicated positive radial end, \(|\Im t|\le C_K\) on the common divisor. The two choices of \(\sigma\) cover all sufficiently high common points by such strips.
2. The number of integers \(m\in [R,2R]\) for which the band
\[
                      m\le\Re t\le m+1
\]
contains even one such point over **any** \(q\in K\), within the strip, is \(o(R)\) as \(R\to\infty\). The other determination and both signs of the end may be included at the same time. In particular there are arbitrarily long entirely empty runs of bands simultaneously over \(K\).
3. At any \(q=q_R\in K\) the counts with \(R\le\Re t\le2R\) are \(O(R)\), including multiplicities. Put mass \(1/R\) per count at \((\Re t)/R\). Every weak subsequential limit of these measures is singular with respect to length and has no atoms. In particular a band of width \(o(R)\) in this range contains \(o(R)\) counts uniformly over individual fibers.

Consequently high common returns, if present, can be separated into finite proper families over each relatively compact open base polydisk in the chart. One can take separating radial cuts with gaps between successive cuts \(o(R)\) at height \(R\), the cuts themselves surrounded by empty intervals of width tending to infinity. This produces no uniform bound on the degrees of the families. The assertions permit sparse infinite returns. There is no assertion that any two real walls force returns over these lines, nor that there are no returns or no second wall.

###### Sparse band proof

###### The scaled equation

It suffices to work over a sufficiently small fixed base polydisk with closure in a larger one. Write \(z=\alpha s/R^2\) and use fixed small rectangles in \(z\) about compact intervals of the nonzero real axis. They can be enlarged slightly without meeting zero. The notation \(A_\pm\) will also denote the pullbacks, with index \(R\) implicit.

Green's formula applied to the zero extension gives the outgoing conormal single layer for \(A_+\), with kernel \(e^{ikr_y}/(4\pi r_y)\), conormal pointing into the fluid and \(r_y^2=(X-y)^2\). Conjugation gives the other sign with conjugated density. The leading term of \(r_y^2\) is \(2s(a-w(u)\cdot(y-Y))\) with bounded remainder. It is uniformly separated from zero after division by \(s\). If there is a continuous leading root on the wall at the center, it extends on a small base disk by the near-one square root, and the same construction gives the actual distances using a square root of \(s\). Otherwise no such marked points are available locally at high radius. The connected wall gives just two choices. This proves on each of our product neighborhoods
\[
                      |A_\pm|\le e^{C R}.
\]
At common zeros \(A_\pm=e^{\pm ikd\cdot X}\), so \(|\Im(\alpha s)|\le C\sqrt{|s|}\) for large \(|s|\) without initially restricting the argument. This proves part 1 and confines the scaled common divisor to \(|\Im z|\le C/R\) in the rectangles. In particular it has no entire radial fiber. The zero divisor of
\[
                         H=A_+A_- -1
\]
contains the common divisor with its indicated multiplicities whenever \(H\) is not identically zero. This follows by substitution of \(A_\pm=e^{\pm ikd\cdot X}-U_\pm\).

The spatial metric is \(2\,ds\,da+s^2du^2\) by direct differentiation. Thus for either correction, on each scaled chart,
\[
 2\alpha A_{za}+\frac{\alpha}{z} A_a+
 \frac{\alpha^2}{R^2 z^2}D^2 A+k^2R^2 A=0,\qquad
 D=\partial_u+\frac{\alpha'}{\alpha}z\partial_z.                       \tag{1}
\]
Here \(D\) differentiates at fixed \(s,a\). In particular the coefficient of \(A_a\) is present even though the leading product calculation below does not need it.

###### Excluding cancellation on an open set

It is impossible, on any fixed smaller open product along a sequence, that
\[
                              |H|\le e^{-\delta R},\qquad\delta>0.      \tag{2}
\]
In fact both factors would be nonzero and bounded in modulus between \(e^{-C'R}\) and \(e^{C'R}\). On a smaller simply connected product take \(l_R=R^{-1}\log A_+\), choosing bounded imaginary part at an interior point. By the holomorphic real-part estimate on disks these functions are locally bounded. A subsequence converges holomorphically to \(l\). The other scaled log is \(-l_R+O(e^{-\delta R}/R)\) with all fixed derivatives on smaller sets by taking the small logarithm of \(1+H\). Divide (1) by its solution. Taking the sum divided by \(2R^2\) and the difference divided by \(2R\) gives
\[
                 2\alpha l_z l_a+k^2=0,\qquad
                         2l_{za}+l_a/z=0 .
\]
For fixed \(u\), \(l=C(a)/\sqrt z+E(z)\) locally. Hence
\[
                \alpha C'(a)(2E'(z)/\sqrt z-C(a)/z^2)=-k^2 .
\]
Divide by \(C'(a)\ne0\) and subtract at two different \(z\)'s with different squares. This forces \(C(a)\) constant, impossible. This argument rules out identically zero \(H\) for arbitrarily large \(R\) as well.

###### Limits of logarithms and their first derivatives

We detail the regularity needed for taking limits on a real radial slice. We use ordinary subharmonic and plurisubharmonic compactness and the planar logarithmic potential representation, as in D.-V. Vu, [An introduction to pluripotential theory](https://www.mi.uni-koeln.de/~vuviet/Vu_lectures.chapter1-3.pdf), Sections 1.5–1.6 and 2.4. The derivative and slice arguments used here are given below.

Take an arbitrary sequence \(R\to\infty\). Pass to subsequences for the upper bounded plurisubharmonic functions
\[
       m_{\pm,R}=R^{-1}\log|A_\pm|,\qquad M_R=R^{-1}\log|H| .
\]
On connected charts each either tends to \(-\infty\) locally uniformly above or converges in local \(L^1\) to a plurisubharmonic function. If the first alternative holds for a correction there are no common zeros on smaller charts for large \(R\), by the other correction's bound. For \(H\) this alternative is excluded by (2). Write the limits \(m_\pm,M\). We have
\[
                   M=\max(0,m_++m_-).                                 \tag{3}
\]
Indeed \(M\ge0\) everywhere. A strictly negative value would give a strictly negative bound on a neighborhood by upper semicontinuity, hence (2) on a smaller one by the submean inequality and \(L^1\) convergence. The upper bound in (3) holds almost everywhere by the triangle inequality and subsequential pointwise convergence. At positive sums equality holds directly. Plurisubharmonic representatives agreeing almost everywhere agree everywhere.

For any one of the three convergent sequences the first real derivatives converge in local \(L^1\). Here and below derivatives of the logarithms are weak derivatives, equal to the classical ones almost everywhere. To see the convergence, on an inner ball decompose by cutting off the positive Laplacian measure on a slightly larger ball and convolving it with the fundamental solution, leaving a harmonic term. The measures have uniformly bounded local masses by distributional convergence. Both the fundamental solution and its first derivatives are locally integrable, and the convolutions converge in \(L^1\) on smaller balls by approximation of the kernels by continuous kernels. The harmonic remainders converge with derivatives by interior estimates. This argument applies also to a single variable.

For \(A=A_\pm\) the classical second derivatives of the local holomorphic logarithm divided by \(R^2\) tend to zero in measure on compact subcharts. Here are details to avoid any inference from a distributional second derivative at zeros. Slice by complex lines in any fixed coordinate direction, or a sum of two such directions, on smaller product charts in linear coordinates. In the one-dimensional decomposition of \(R^{-1}\log|A|\) each zero of order \(j\) contributes \((j/R)\log|\zeta-\zeta_i|\). On an inner disk the integrated mass of these atoms on an enlarged disk is bounded after integrating over the other variables, by testing the positive slice Laplacian against a cutoff and using the \(L^1\) bound. Identically zero slices are negligible by that same bound. With a cutoff on the enlarged disk equal to one on an intermediate disk, the harmonic remainder has bounded integrated interior second derivatives by the integrated \(L^1\) bound and the log kernel. Omit disks of radius \(R^{-2}\) about all the included zeros, losing integrated area \(O(R^{-3})\). The classical second derivatives of each log kernel integrate in absolute value to \(O(1+\log R)\) on what remains. Thus the second derivatives of the scaled log modulus divided by one further \(R\) tend to zero in measure. The Cauchy–Riemann identities and polarization give the assertion for the holomorphic logarithm.

Write \(g_\pm=2\partial_a m_\pm,\ b_\pm=2\partial_z m_\pm\), with Wirtinger derivatives. Substitution of the logarithmic derivatives into (1), after division by \(R^2 A\), now gives almost everywhere
\[
                        2\alpha g_\pm b_\pm=-k^2 .                    \tag{4}
\]
In fact the scaled holomorphic first derivatives are twice the Wirtinger derivatives of the scaled log moduli and converge in measure. Their products converge in measure as well. The terms from \(D^2\) have an extra \(R^{-2}\), with locally bounded coefficients. No eikonal relation on a preassigned exceptional slice has been assumed.

###### Normal derivatives across the real radial line

Write \(z=x+iy\), with \(x,y\) real. We work on smaller compact rectangles and base polydisks, with conclusions understood locally. We give the trace facts for \(m\) equal to any of \(m_\pm,M\). For almost every \(q\) its \(z\)-slice is subharmonic with Riesz measure
\[
                \mu_q=(2\pi)^{-1}\Delta_z m(\cdot,q).
\]
The mass on an inner rectangle is integrable in \(q\), by the same cutoff argument. Locally the slice is a harmonic function plus the potential
\[
                     \int \log|z-\zeta|\,d\mu_q(\zeta)                \tag{5}
\]
with measure restricted by a larger cutoff, equal to one around the rectangle. The sup norms of the harmonic terms and of their first derivatives on smaller rectangles are integrable in \(q\), by the interior estimate. Thus \(m(x+iy,q)\to m(x,q)\) in local \(L^1(dx\,dq)\) as \(y\to0\). Indeed for each pole the convergence in \(L^1(dx)\) follows by splitting off a small interval about its real part, on which the absolute log integrals are uniformly small. These integrals on the full interval are uniformly bounded for poles in a compact set. This also gives local integrability of the real trace.

On these slices \(2\partial_a m(x+iy,q)\) converges in measure in \((x,q)\) to the tangential weak derivative of the real trace, along heights of full measure as \(y\to0\). To see this, take any such sequence of heights and pass to a further subsequence with local \(L^1\) convergence in \(a\) for almost every \((x,u)\). The restrictions in \(a\) are subharmonic, including the limiting one, for almost all these parameters, by plurisubharmonicity and integrability. The one-variable first derivative argument above gives \(L^1\) convergence in \(a\) on inner disks for these parameters. Integrating the measures of the exceptional sets gives convergence in measure on the product. The subsequence criterion proves the claim. We take good heights also for Fubini's theorem for all the identities and representatives being used, including both \(y\) and \(-y\).

For the derivatives \(2\partial_z m(x+iy,q)\) we need two facts.

* They are bounded in measure uniformly as \(y\to0\) through good heights.
* If their imaginary parts have difference tending to zero in measure between heights \(y,-y\) for \(y\downarrow0\), then for almost every \(q\) the restriction of \(\mu_q\) to the real interval is singular with respect to length.

Here are proofs. The derivative of the potential (5) in this convention is the integral of \(1/(z-\zeta)\) almost everywhere. The imaginary part has uniformly bounded \(L^1(dx)\) by the Poisson kernel and integration of the mass. For the real part we include a weak estimate. At fixed good height and parameter replace the denominator by
\[
                    x-\Re\zeta+i|y-\Im\zeta|.
\]
This preserves the real part. There is no mass at \(\Im\zeta=y\) for almost every such slice, and the integrals of the absolute original kernels are locally finite for almost every \(x\) by Fubini with the height variable. Add \(i\epsilon,\ \epsilon>0\), to the denominator and write \(C_\epsilon(x)\) for the new integral against the cutoff measure of mass \(m_0\). This is the boundary value of a holomorphic function on the upper half-plane with nonpositive imaginary part. For \(L>0\),
\[
         \int_{\mathbb R}\log|1+i C_\epsilon(x)/L|\,dx=\pi m_0/L .
\]
Indeed the argument of the logarithm before taking the modulus has real part at least one, and its holomorphic log has expansion \(i m_0/(Lz)+O(|z|^{-2})\) at infinity. Integrate on a large upper semicircle closed by the real segment and take real parts. The integrand is nonnegative and at least \(\log\sqrt2\) where \(|\Re C_\epsilon|\ge L\). The bound passes to the limit by pointwise convergence almost everywhere and Fatou's lemma. Integrate in \(q\) to get the stated boundedness in measure.

For the second fact, the contribution of the off-real poles to the difference of imaginary parts tends to zero in local \(L^1(dx\,dq)\). For each such pole the two kernels approach the same integrable kernel, with \(L^1(dx)\) norms bounded by \(\pi\). The harmonic part has vanishing difference as well. The real poles contribute exactly
\[
              -2\pi\, (P_y*\mu_q^{\,0})(x),\qquad
                  P_y(x)=\frac{y}{\pi(x^2+y^2)}
\]
for \(y>0\), where \(\mu_q^{\,0}\) is the real part of the support in the sense of restriction of the positive cutoff measure to the real axis. By positivity this dominates in absolute value the Poisson convolution of its absolutely continuous part times \(2\pi\). If the difference tends to zero in measure, take a subsequence with almost everywhere convergence to zero and apply the approximate identity at Lebesgue points of the density for almost every \(q\). It follows that the density vanishes. This proves both facts.

Apply these observations first to \(m_\pm\). Let \(g_\pm^0\) be twice the tangential Wirtinger derivatives in \(a\) of their real traces. Equation (4), the tangential convergence and the boundedness in measure of the radial derivatives show
\[
        g_\pm^0\ne0\ \text{almost everywhere},\qquad
        b_\pm(x+iy,q)\ \longrightarrow\
                    -k^2/(2\alpha g_\pm^0)
                         \quad\text{in measure from both sides}.        \tag{6}
\]
Indeed on a positive-measure zero set of \(g_\pm^0\), the left product in (4) would converge to zero in measure.

Finally let \(h=m_++m_-\). By (3) and the weak derivative rule for the positive part,
\[
                   2\partial_z M=1_{\{h>0\}}(b_++b_-) \quad\text{a.e.}
\]
On the sets where the real trace of \(h\) is positive or negative this right side has matching limits in measure from the two sides by the already proved trace convergence. On its zero set \(g_+^0+g_-^0=0\) almost everywhere, since a Sobolev function has zero derivative almost everywhere on a fixed level. This is applied in \(a\) for almost every \((x,u)\), using the one-variable potential decomposition, or absolute continuity on almost every coordinate line. Therefore on that set the sum of the limits in (6) vanishes, which suffices regardless of the indicator. The second trace fact, now for \(M\), proves
\[
  \left.(2\pi)^{-1}\Delta_z M(\cdot,q)\right|_{\mathbb R}
         \ \text{is singular with respect to length for a.e. }q.      \tag{7}
\]
The slice measures are also atomless there. An atom in a log potential forces value \(-\infty\) at its point, whereas \(M\ge0\).

###### The common divisor on the moving fibers

For clarity we pass from the almost-everywhere assertion to a simultaneous one. Averages of unrelated singular measures need not be singular. We will use positivity of traces of the common divisor in the base variables before averaging.

Denote by \(\nu_{R,q}\) the radial counting measure of the common divisor on a fiber, divided by \(R\), in the \(z\) variable. It is locally finite on our product. The associated measures \(d\nu_{R,q}\,dq\), with \(dq\) ordinary four-dimensional volume, are dominated on the product by
\[
                            (2\pi)^{-1}\Delta_z M_R .                  \tag{8}
\]
Indeed almost every fiber of \(H\) is not identically zero, and the one-variable log formula counts all its zeros, including the indicated divisor with at least its fiber orders. Fubini's theorem gives (8). The possible exceptional fibers of \(H\) do not affect this inequality of product measures.

We explain the traces used below. In a compact subrectangle take any nonnegative subharmonic radial test that vanishes near the rectangle boundary on the support of the common divisor. It suffices to have this vanishing near the two vertical edges in a fixed narrow strip about the real axis, since the divisor is inside \(|\Im z|\le C/R\). Then its fiber sum against \(\nu_{R,q}\) is plurisubharmonic for the continuous tests used below. Locally on the base, around the finitely many relevant radial zeros one uses disjoint small disks with root-free contours and the monic Weierstrass polynomials of the common divisor there. No extra terms enter from the edges by the vanishing condition. The unordered roots with multiplicities vary continuously, and on any complex base line the sum is subharmonic. Indeed away from the discrete branch values the roots are holomorphic with fixed multiplicities, separating persistent multiplicities by square-free factorization over the field of meromorphic functions on that line. Continuity gives the conclusion across the discrete set. This works also on exceptional base lines using the restricted monic polynomials. All tests below are positive parts of real parts of holomorphic functions. They can be applied on just the specified rectangle and summed there.

For a compact inner interval of the real axis there is such a test at least one on the interval and its shrinking strip, with fixed bound. Use a multiple of
\[
                \big(r^2-\Re((z-x_0)^2)\big)_+
\]
with real \(x_0\) and radius placing the two real ends strictly between the interval and the rectangle ends. The submean inequality on fixed base balls, (8) and local convergence of \(M_R\) bound \(\nu_{R,q}\) on smaller rectangles uniformly for **every** \(q\) in smaller compact base sets.

Along a further subsequence let \(d\nu_{R,q}\,dq\) converge vaguely to a measure \(\Lambda\) on smaller products. It is supported on the real radial line in the radial variable. By (8) it is dominated by the corresponding restriction of \((2\pi)^{-1}\Delta_z M\). The latter measure before restriction is precisely the integral of the slice measures against \(dq\), by the definition of the distributional derivative. Thus
\[
                        d\Lambda=d\nu_q(x)\,dq
\]
with \(\nu_q\) singular and atomless for almost every \(q\), by (7) and measure domination. One can take the Radon–Nikodym density of \(\Lambda\) against that dominating measure and multiply each slice by it.

Fix an inner open base ball \(B_1\) with compact closure in a larger ball \(B_2\), and an open real interval \(I\) compactly inside the rectangle. Write \(\lambda_i=\int_{B_i}\nu_q\,dq\) restricted to \(I\). We claim
\[
         \nu_q\le C\lambda_2\quad\text{on }I
                    \quad\text{for a.e. }q\in B_1 .                  \tag{9}
\]
In fact the same domination holds for every vague limit on \(I\) of the individual fibers with \(q_R\in\bar B_1\) along the selected subsequence. For any nonnegative continuous test compactly supported in \(I\), extend by zero over a slightly larger closed interval. Approximate uniformly there by real polynomials \(P\) made strictly negative at both ends by a small downward shift. Then \((\Re P(z))_+\) is an admissible subharmonic test on the associated rectangle for all sufficiently large \(R\). Its sum at any \(q\in\bar B_1\) is bounded by \(C\) times its integrated sum over \(B_2\), using the same fixed ball radius in the submean inequality for all tests. The integral converges to the corresponding integral of \(P_+\) against the base average, since the limit charges no base sphere, the tests vanish at the vertical edges near the support and the radial supports collapse to the real axis. Equivalently insert a fixed cutoff in the imaginary direction equal to one near zero. Passage to individual weak limits and then uniform approximation gives the individual assertion. Integrating the same inequality against continuous nonnegative base tests supported in \(B_1\) before passing to the limit gives (9), using a countable dense family of real interval tests. These arguments work on intervals slightly enlarged around any compact range of interest.

Now \(\lambda_1\) is singular and atomless. Indeed let \(N\) be a length-null carrier for the singular part of \(\lambda_2\). Off \(N\) almost every slice in \(B_1\) is absolutely continuous by (9), and is also singular. Thus it vanishes there, proving the assertion by integration. Atomlessness follows directly from the slices. Taking three successively nested balls in place of two shows that all individual limits for base points in the innermost ball are dominated by a fixed **singular atomless** middle average times a constant. Finitely many such balls suffice on a compact subset.

Local bounds and this domination prove part 3. In passing to \((\Re t)/R\) use the smooth change \(x=\sigma ((\Re t)/R)^2+O(R^{-2})\) in the strip, a diffeomorphism in the limit on intervals away from zero. The lack of atoms on slightly larger intervals handles the endpoints. A concentration of a positive normalized mass in intervals of length tending to zero would give an atom on taking subsequences.

###### Simultaneously empty bands

Take a compact base subset inside the innermost ball. For each occupied integer band of part 2 select a point of its common divisor over this subset. The holomorphic radial coordinate \(t=R\sqrt{\sigma z}\) in our rectangle uses the positive real determination on the central interval. With \(t_m=m+1/2\), take the test
\[
                         W_m=\big(1-\Re((t-t_m)^2)\big)_+ .
\]
It is at least \(3/4\) at the selected point. On the divisor it is bounded by \(1+C^2\) and can be nonzero only for \(|\Re t-t_m|\le\sqrt{1+C^2}\), with \(C\) fixed for the larger ball. The test is used on a slightly enlarged radial range. By the same submean inequality, applied to this test for each \(R,m\), the integral of the **unnormalized** number of points in that enlarged band over the middle ball is bounded below by a positive constant independent of \(m,R\).

If the occupied integers are given mass \(1/R\) each at \(t_m/R\), their weak limits are absolutely continuous with density at most one by the mesh spacing. On the other hand these limits are dominated by a constant times the pushforward of the singular middle average by \(x\mapsto\sqrt{\sigma x}\). To see this, multiply the preceding band estimates by a nonnegative continuous test at \(t_m/R\), divide by \(R\), and sum. Each point of the divisor is counted at most a fixed number of times, and replacing the test value by its value at \((\Re t)/R\) costs \(o(1)\) by uniform continuity and the integrated mass bound. Vague convergence on a larger interval gives the domination. Thus every such limit is zero. Since the argument starts from any sequence, this proves part 2. Finite covers of the base and real interval and finite unions of markings or signs do not affect the conclusion.

Finally in the dyadic range \([R,2R]\), \(R=2^j\), let \(N_R=o(R)\) count occupied unit bands, using the compact closure of the proposed base polydisk. Choose integers \(l_R\to\infty\) so slowly that \(l_R(1+N_R)=o(R)\). Forbid the \(2l_R\)-neighborhoods of occupied bands and of the two endpoints. This removes total length \(o(R)\). Select, for instance, one cut in each unit interval left wholly available. Consecutive cuts, also across dyadic endpoints, have separations \(o(R)\), and have empty neighborhoods of radii tending to infinity. Between two cuts the projection of the common divisor in the strip is proper over the open base by the uniform confinement and those empty boundaries. It has finite fibers by isolated radial intersection. The local polynomial description above gives finite families, allowing branching. No passage to a single holomorphic root on a fixed disk has been used.
