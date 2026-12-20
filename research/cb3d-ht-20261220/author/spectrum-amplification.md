# Does one prescribed plane wave and its full complex far field determine every legal three-dimensional sound-soft material?

## Amplification at a tilted support, and the first obstruction to amplitude selection

Author calculations on the first open step after [roots-tilted-power.md](roots-tilted-power.md), here **T**, using [review-proposal.md](review-proposal.md), here **D**. I use their definitions and estimates, independently of any review verdict. The main new estimate is (M34) in §§10–11. A large room amplitude forces a signed incoming projection of the actual common exterior total on a whole outward strip, with no estimate of the inward sources beyond the initiating window. Applied to a linear radial or tilted reward it gives the power savings (M35), (M36) on the room part of the weighted winner. These results can be read directly from §10 using the notation in §1 and the room identity of D. Sections 2–4 give separate local suppression relative to the sublinear weight of T16, including at near-tangential supports. Sections 5–9 test scalar selection and the outgoing impedance. The remaining gap is an upper bound for the amplified common-fluid contribution. No unrestricted exclusion is asserted.

### 1. A local result for each support

Use the normalized matched pair of distinct positive smooth radial graphs of D and T. The only illumination is $e^{iz}$ at unit wave number, with the actual three-dimensional outgoing condition. Write $R=(1-\pi^2/W^2)^{-1}$ for $W>\pi$ close to $\pi$. Let $w$ be the sum of the two zero-extended room fields, $Z$ the common exterior total extended by zero, $F^s=Z-e^{iz}$, and $\beta=(\Delta+1)Z$ the upper conormal measure of D(1)–(3). There is at most one occupied radial interval of length $\le4$ per ray. On the own exteriors each actual total is a room value or the common total, up to zero traces.

Take any maximizing pair $x_*=S\omega_0$ of T §2 for $P(x)=-x_3+x_1/2$, $P_*=P(x_*)$, $p_0=P(\omega_0)>0$. Thus $S\ge cR$ and $P_*\ge cR$. Put
\[
 H=R^{.49},\quad J=\lfloor R^{.01}\rfloor,\quad b_R=J\log R,\qquad
 \Phi(d)=(d/R^2)^{.15},
\]
\[
 M(x)=\max\left(1,\ \max_{D'\in\{A,B\}}\sup_{y\in G_{D'}}
                   |U_{D'}(y)|e^{-\Phi(|y-x|)}\right),\qquad M_*=M(x_*).
\]
This is finite at each fixed geometry. By T16, $\log M_*\ge c b_R$. Write $\mathcal E$ for an error bounded by $C e^{-c b_R}$ with fixed $c>0$, allowing a fixed number of decreases of $c$. The original power of $\log R$ in the exponent matters here.

Define the following combined local room and pressure quantity
\[
 L(y)=|w(y)|+\|w\|_{H^1(B_2(y))}+|\beta|(B_1(y))+
        \int_{|y-y'|<1}|y-y'|^{-1}\,d|\beta|(y').
\]
The pointwise room value uses the continuous representative. Then the following bounds hold uniformly as $R\to\infty$, with no volume or maximum-radius hypothesis:
\[
 \begin{array}{ll}
 p_0\ge R^{-.10}:&
         \displaystyle\sup_{|y-x_*|\le R^{.74}} L(y)
                                      \le C e^{-c b_R} M_* ,\\[2mm]
 0<p_0<R^{-.10}:&
         \displaystyle\sup_{|y-x_*|\le C_0 H}L(y)
                                      \le C_{C_0} R^{-.005} M_*
                      \quad\text{for each fixed }C_0 .
 \end{array}                                                        \tag{M1}
\]
In particular the weighted maximum cannot come from the room on these neighborhoods. The second conclusion uses a transverse barrier in place of T(10). One cannot assume T(10) for an unnormalized match, since its proof uses a field growth assumption.

Let $\xi$ be a center of the nearly full disk of T §2.2, of physical radius $c_0 R^{.40}$ at $S$, $S|\xi-\omega_0|\le C H$. This disk follows solely from eligibility. On a smaller disk both true totals obey
\[
 \max_{D'}\ \sup_{\substack{y\in G_{D'},\
       y=r\omega,\ S|\omega-\xi|\le c_0 R^{.40}/2\\ |r-S|\le c_1 A_R}}
           |U_{D'}(y)|\ \le C e^{-c_2 A_R}M_* ,
 \quad
 A_R=
 \begin{cases}
 b_R,&p_0\ge R^{-.10},\\
 \log R,&p_0<R^{-.10}
 \end{cases}                                                        \tag{M2}
\]
for fixed positive $c_1,c_2$. This rules out a weighted maximum in that two-sided strip, even on the fluid side of the envelope. It does not put a weighted maximum in the strip.

### 2. Proof for the non-tangential support

Denote division by $M_*$ by a hat. We have globally
\[
 |\widehat w(y)|+|\widehat F^s(y)|+|\widehat Z(y)|
     +|\widehat\beta|(B_1(y))+
            \int_{|y-y'|<1}|y-y'|^{-1}\,d|\widehat\beta|(y')
       \le C e^{C\Phi(|y-x_*|)} .                                  \tag{M3}
\]
Indeed the bound for the fields is the definition of $M_*$ and the pressure estimates are D(2), (3) using fixed-radius cutoffs. A unit Caccioppoli estimate controls the room gradient locally. The incident term inside the material is now exactly $-e^{iz}/M_*=\mathcal E$ in $\widehat F^s$. Division is an estimate on the true solution, with no new physical incident field.

The proofs of T(5)–(8) with the distance cutoff $R^2$ and T §7.3 apply since (M3) satisfies T(18) with bounded prefactor. They use the homogeneous Dirichlet room equation, (M3) and above-plane ineligibility. They do not require the unit lower bound in T(9). In particular they apply in the following single radial regime regardless of the direction's distance to $-e_3$. Take
\[
 T_0=R^{.86},\quad H_0=R^{.875},\quad
            S|\omega-\omega_0|\le 10 R^{.74}.
\]
Here $P(\omega)\ge R^{-.10}/2$ since $R^{.74}/S\le C R^{-.26}$. For $r'-S\ge R^{.85}$ on this patch,
\[
 P(r'\omega')-P_*\ge \tfrac12(r'-S)R^{-.10}-C R^{.74}
                         \ge c(r'-S)R^{-.10}.                      \tag{M4}
\]
This replaces T(12) since $.85-.10=.75>.74$ and $R^{.85}=o(H_0)$. In the frequency-filtered radial test at $x_c=S\omega$ a direction $v$ within $cR^{-.10}$ of $\omega$ has $P(v)\ge c'R^{-.10}$. Thus the same score gain $\gtrsim dR^{-.10}$ holds for $y=x_c+dv$ with $d\ge H_0$ because $.875-.10>.74$. Off this cone $1-v\cdot\omega\ge c''R^{-.20}$. These are precisely the alternatives needed in T §§3, 5.2. In particular for $d>R^2$ the two estimates with $\lfloor d^{.20}\rfloor$ contractions or $\lfloor d^{.17}\rfloor$ Taylor terms pay for (M3) in the two ranges. On $H_0\le d\le R^2$ the unfiltered radial test can be used with the same cone separation. The retained spherical truncation $S|\omega-\omega'|\le10H_0$ has polynomial physical area. No global factor $S^2$ is introduced on the uniform kernel error. The test centers satisfy $|x_c-x_*|\le10R^{.74}$, so all bounded-window estimates used in those sections remain uniform.

To be explicit, use the quantities $A_j,m_j,P_j,M_{m,j}$ of T §5, computed with the hatted fields, radial length $T_0$, and $1\le j\le C J$ for any fixed $C$. The metric of the angular disks is $dQ=S^2d\omega/R$. The active upper tail of the room norms beyond (M4) is summably $\mathcal E$ exactly as in T(12), by using (M4) in T(5) and its large-distance variant. The comparison of T(13) gives
\[
 \begin{split}
 \|P_j\|_{H^1_Q}&\le C M_++\mathcal E,\\
 \big\||P_j|-m_j/\sqrt{2\pi}\big\|_2+
       \|P_j-\theta_j(b_*) P_{j+2}\|_2&\le C R^{-1/2}M_++\mathcal E,\\
 \left|\int g(A_j+P_{j+2})\,dQ\right|
           &\le (C R^{-.01} M_++\mathcal E)\|g\|_{H^1_Q}.
 \end{split}
\]
Here $M_+$ increases the unit-disk radius and radial index by fixed constants. The cutoff and support hypotheses are those of D(29). For $g=\zeta^2\bar P_j$ with fixed taper, the averaging segment lies inside $O$ wherever $g\ne0$, so $|A_j|\le1/M_*=\mathcal E$ there. Both angular regimes now satisfy
\[
                 M_{1,j}^2\le C R^{-.01} M_+^2+\mathcal E            \tag{M5}
\]
by the signed first-sine comparison D(38). In particular no axial transport is needed. The terms after $J$ iterations have disk enlargement $O(R^{.51})$ in physical angle, index increase $O(J)$, and bounded terminal mass by (M3) through (M4), with its upper tail in $\mathcal E$. The terminal multiplier is $(C R^{-.01})^J$ and the additive errors sum geometrically. Thus $M_{1,1}=\mathcal E$ in the patch of radius $2R^{.74}$. This bounds all physical unit-ball room norms for $|y-x_*|\le R^{.74}$ with fixed margins. Conversion costs only powers of $R$ since $dx=R(r/S)^2\,dr\,dQ$ there. The harmonic-lift mean estimate for the room with zero extension, Caccioppoli and D(2), (3) give the first row of (M1).

### 3. A barrier for $p_0<R^{-.10}$

The high-angle radial averaging would lack a uniform incident cone in this case. Instead use the near-tangency of the radial direction to the supporting plane. Put $q=(q_1,q_2)$ in stereographic angular coordinates centered at $\omega_0$, rescaled for the metric at $S/\sqrt R$, with unit metric factor at zero. Orient $q_1$ along the spherical gradient of $P$ at $\omega_0$, of length $\kappa=\sqrt{5/4-p_0^2}\ge1$ for large $R$. Locally
\[
 P(r\omega(q))-P_*
     =p_0(r-S)+\kappa\sqrt R\,q_1+O(R/S)
 \quad(|q|\le4,\ |r-S|\le4\sqrt R).
\]
Indeed the quadratic angular Taylor remainder is $O(R/S)$ and the error of replacing $r$ by $S$ in the linear term is of that order too. The radial term is $O(R^{.40})$.

Let $\theta$ be supported on $|r-S|\le4\sqrt R$, equal to one on $|r-S|\le2\sqrt R$, with $|\theta'|\le C/\sqrt R$. Write
\[
                    F(q)=\int\theta(r)^2|\widehat w(r\omega(q))|^2dr .
\]
Then $0\le F\le C$ by the interval length and (M3). Pair the radial equation for $r\widehat w$ by $\theta^2 r\overline{\widehat w}$ with an angular nonnegative test as in D §8.1. The radial difference is nonnegative for every cutoff interval. This gives
\[
       -\tfrac12\Delta_Q F
         \le \frac R{S^2}\int (R^{-1}\theta^2+|\theta'|^2)r^2|\widehat w|^2 dr
         \le C .
\]
The same inequality $-\Delta_q F\le C$ holds in the coordinates by uniform comparability of the conformal factor. The profile $F$ is continuous at fixed geometry. For $q_1\ge b=A R^{-.01}$ and $|q|\le4$, with a fixed sufficiently large $A$, $P(r\omega(q))-P_*\ge c H$ throughout the support of $\theta$. Using T(5) at $D=H$ with (M3), and the local room mean inequality, gives $F=\mathcal E$ there. This estimate did not require T(10).

In the rectangle $0\le t=b-q_1\le1$, $|q_2|\le1$, compare $F$ with
\[
                      C_1\big(t(2-t)+q_2^2/2\big)+C e^{-c b_R}.
\]
Its negative Euclidean Laplacian is $C_1$ and its boundary values dominate $F$ for large enough constants, by the preceding smallness at $t=0$ and the uniform bound on the other three sides. The weak maximum principle gives the same bound in the rectangle. Therefore $F\le C_{C_0}R^{-.01}$ for $|q|\le C_0 R^{-.01}$ for every fixed $C_0$, using also the smallness for $q_1>b$. For every fixed-radius ball about $|y-x_*|\le C_0H$, its angles belong to this range after increasing the constant. The angular area of that ball in the metric at $S$ is bounded and $\theta=1$ on its radial range for large $R$. Thus the physical $L^2$ norm of $\widehat w$ there is $O_{C_0}(R^{-.005})$. The same local estimates as in §2 prove the second row of (M1).


### 4. Suppressing both true totals on the smaller disk

Choose a point $x_c=S\omega$ in the disk of (M2) and let $D=c_1 A_R$. The estimate $D=o(R^{.40})$ holds in both cases. Center a ball at $y_0=x_c-2D\omega$. Its subball $B_D(y_0)$ lies in $O$ except for volume at most $C R^C\mathcal E$. Indeed all its radii are less than $S$ and every point projects into the larger angular disk of T §2.2. Its missing angular area in the metric at $S$ is bounded by $CR^{.80}\mathcal E$, and the possible radial length is at most $2D$ for each angle. Consequently
\[
                \|\widehat Z\|_{L^2(B_D(y_0))}\le C e^{-\gamma A_R}
\]
for a fixed $\gamma>0$, using (M3) where $\widehat Z$ need not vanish. Decrease $\gamma$ if necessary so that also $L/M_*\le C e^{-\gamma A_R}$ throughout $B_{12D}(y_0)$ by (M1). In the tangential case the fixed $C_0$ in (M1) can cover that whole ball, since the center of the chosen disk is within $CH$ of $x_*$ and $R^{.40}=o(H)$. These exponents can be fixed before making $c_1$ small.

Set
\[
         Y=-G*(\mathbf 1_{B_{10D}(y_0)}\widehat\beta),\qquad
         H_1=\widehat Z-Y .
\]
By the unit Newton bound in $L$ and a unit-ball cover for the nonsingular portion,
\[
             \sup_{B_{9D}(y_0)}|Y|\le C(1+D)^3 e^{-\gamma A_R}.
\]
Distributionally $(\Delta+1)H_1=0$ in $B_{10D}(y_0)$. This passage across the upper face uses the exact conormal measure. It does not continue an individual total through its own wall.

For the harmonic lift $h(x,t)=e^t H_1(x)$ in four dimensions consider the root mean squares in balls about $(y_0,0)$ of radii $D$ and $8D$. They are bounded by $C(1+D)^C e^{D-\gamma A_R}$ and $C(1+D)^C e^{8D}$ respectively. The square mean is a sum of nonnegative constants times even powers of the radius, by orthogonal expansion in homogeneous harmonic polynomials. Hence the root mean square is logarithmically convex in the logarithm of the radius. At $4D$ the exponent of the smaller norm is $1/3$. By the mean inequality on balls of radius $D$,
\[
         \sup_{B_{3D}(y_0)}|H_1|\le C(1+D)^C e^{8D-\gamma A_R/3}.
\]
Take $c_1<\gamma/100$. Since $B_D(x_c)\subset B_{3D}(y_0)$, restoring $Y$ and applying (M1) to the room proves (M2) for both actual totals by continuity.

At fixed geometry $M_*>1$ is attained. Each true total is continuous up to its zero wall, bounded at infinity and has weighted modulus tending to zero there. Thus every maximizing point is outside the strip of (M2). If it is in a room its distance from $x_*$ exceeds $R^{.74}$ in the first case and grows faster than $H$ along a sequence in the second case. These assertions leave open the size of the **unnormalized** field even on the strip.

### 5. An outward dependence test for an amplitude-selected point

There is a useful comparison entirely independent of eligibility. For any $x=S\omega_0$ with $S\ge c_0 R$ let
\[
 \mathcal C(x)=
 \left\{y:\ d=|y-x|\ge\tfrac12 R^{.85},\
       |(y-x)/d-\omega_0|\le10 R^{-.10}\right\},\qquad
 B(x)=\sup_{y\in\mathcal C(x)}
             (1+d)^{20}\|w\|_{L^2(B_5(y))}.
\]
Here $d$ in the supremum is $|y-x|$. For each $a>0$ there are $b,C>0$ such that the following implication holds for all large $R$:
\[
 M(x)\ge e^{a b_R},\qquad B(x)\le e^{-a b_R} M(x)
 \quad\Longrightarrow\quad
       \sup_{|z-x|\le R^{.53}}L(z)\le C e^{-b b_R} M(x).           \tag{M6}
\]
The cutoff in $B$ is on room amplitudes alone, although the denominator includes both true exterior responses.

To prove this normalize by $M(x)$, giving (M3) with $x$ in place of $x_*$. Use $T_0=R^{.86}$ and $H_0=R^{.875}$ and angles $S|\omega-\omega_0|\le10R^{.55}$. If $y=r'\omega$ here and $r'-S\ge R^{.85}$, its direction from $x$ differs from $\omega_0$ by at most $C R^{.55}(1/S+1/(r'-S))$. Similarly the cone of aperture $R^{-.10}$ about $\omega$ from $S\omega$ at distance at least $H_0$ is included in $\mathcal C(x)$. Indeed the errors for the center and axis are at most $C R^{.55}/H_0+C R^{.55}/S=o(R^{-.10})$. Both inclusions hold with unit margins.

There are only two uses of the winning plane in the comparison of §2, and on both sets the assumption on $B(x)$ replaces the plane estimate. Specifically, on unit balls there the normalized room supremum, $H^1$ norm, variation and unit Newton bound are at most
\[
                            C e^{-a b_R}(1+d)^{-20}
\]
by the local estimates of D. Covering a dyadic shell of radius $D'$ costs $C(1+D')^3$ such balls. Consequently the upper radial tail is summably $\mathcal E$, with room gradients and pressure, even with extra fixed powers $(r'/S)^i$ for $0\le i\le 6$. This suffices for the angular $H^1$ norm of the radial norm of $(r'/S)w$, since one scaled angular derivative costs at most $\sqrt R(r'/S)$ physical derivatives and fixed factors polynomial in $R$ can be absorbed. For the cone portion of the filtered kernel the total variation and the uniform Newton bound also sum to $\mathcal E$, so this part costs $\mathcal E$ even in the unbounded range using $\|\tilde f\|_1\le C$. Off this cone the nonstationary and frequency-filter inequalities of §2 apply with no change. The cutoff angular area and all local room comparisons of T §5 remain as there. Thus (M5) holds, with the error exponent now also depending on $a$. The $J$-fold enlargement $O(R^{.51})$ fits inside the available $R^{.55}$ patch for every center at distance at most $2R^{.53}$, so the same terminal bound proves (M6).

In particular along any sequence of candidate points with $S\ge c_0R$,
\[
 \liminf\frac{\log M(x)}{b_R}>0,\qquad
      \log^+\frac{M(x)}{L(x)}=o(b_R)
   \quad\Longrightarrow\quad
                 \log^+\frac{M(x)}{B(x)}=o(b_R) .                 \tag{M7}
\]
This is the contrapositive along subsequences for each sufficiently small fixed $a$. It puts a lower bound on a weighted **outward** source, independently of the sign of $P(\omega_0)$ or the direction of the incoming plane. Its one-sided power of distance cannot be removed by taking a point of largest room modulus.

### 6. The first incompatibility for a scalar choice of winner

What would be enough for the proposed selection? One needs a point $x$ with $|x|\ge c_0R$, a large $M(x)$ and $L(x)$ which has not lost a fixed exponential fraction of $M(x)$. One would also need a fixed exponential gain on all radially advanced sources as in the hypothesis on $B(x)$ of (M6). At a point winning a score $\log A(x)+F(x)$, the sole conclusion of maximization for positive scalar amplitudes is
\[
                    \log\frac{A(y)}{A(x)}\le F(x)-F(y).
\]
To obtain the outward gain by this inequality alone requires increments of $F$ at least $a b_R$ along each successive cone step. To preserve as well the comparison to a denominator with weight $\Phi$, one would want to bound the reverse gain over the entire chain by $\Phi(\text{distance})+o(b_R)$. The incompatible estimates on the same endpoints are
\[
    n a b_R\le F(x_n)-F(x_0)
          \le \Phi(|x_n-x_0|)+o(b_R) .                            \tag{M8}
\]
This objection involves more than a possible steepness of a linear score. Even allowing an adaptive nonlinear score, the two amplitude conclusions can fail simultaneously for **every** candidate as a matter of selection alone.

Here is an explicit scalar stress test. Take $e=-e_3$, $e_1\perp e$ unit, $n=\lceil R^4\rceil$, $S=\exp(4n)$, and
\[
        x_j=(S+j R)e + 10j\sqrt R\,e_1,\qquad
        A_j=\exp(n-j+R^{.03}),\qquad 0\le j\le n .
\]
Each step has length $R(1+o(1))$ and direction within $O(R^{-1/2})$ of the local radius, hence $x_{j+1}\in\mathcal C(x_j)$. Even the angular disks of physical radius $2\sqrt R$ at the successive sites are pairwise disjoint. Indeed the angular coordinate is $\arctan(10j\sqrt R/(S+jR))$ with successive increments $(10+o(1))\sqrt R/S$, uniformly in the whole list. Thus the one-interval organization of sites by angle does not cure the scalar problem. All $A_j$ are below a fixed power of the housing radius and all are above $\exp(c b_R)$.

Define $\widetilde M_j=\max_i A_i e^{-\Phi(|x_i-x_j|)}$. For $j<n$, any comparison $A_j\ge e^{-o(b_R)}\widetilde M_j$ forces
\[
             A_{j+1}=e^{-1}A_j\ge e^{-o(b_R)}\widetilde M_j .
\]
The outward gain fails even without the polynomial factor in $B$. At $j=n$ the exterior cone is empty of further sites, but
\[
   \log(\widetilde M_n/A_n)\ge n-\Phi(|x_n-x_0|)
                         \ge n-O(R^{.45})\gg b_R .
\]
Here $\Phi(|x_n-x_0|)=O((n/R)^{.15})$. In particular a maximizer of $P$ on this finite test is the last site and the value seen by the distance weight there is much larger than the amplitude at the site itself.

This is a test of scalar inequalities only. It imposes neither the global pressure identity nor the wave equation or the full angular boundary conditions. It is not an approximate equal-data claim. It also illustrates a limitation of replacing $\Phi$ by a linear exponential weight in the present proof. A growth allowance $e^{\lambda d}$ with any fixed $\lambda=\lambda(R)>0$ defeats the available off-cone bound $e^{-c d^{.17}\log d}$ of T §7.3 as $d\to\infty$ at fixed $R$. Using that bound without controlling the housing would leave a divergent majorant.

### 7. Why a one-sided improvement of the frequency filter also fails

There is an exact obstruction to repairing the last estimate by keeping the missing frequency interval and improving just the inward tail of the filtered test. Suppose $f\in L^1(\mathbb R)$ has, for some $\lambda>0$,
\[
               \int_{t<0}e^{\lambda|t|}|f(t)|\,dt<\infty .
\]
Then $\widehat f(\xi)=\int e^{-it\xi}f(t)\,dt$ cannot vanish on a nonempty real open interval unless $f=0$. Indeed it extends continuously to the upper edge of the strip $-\lambda<\Im\xi<0$, and is holomorphic in its interior by dominated differentiation on smaller strips. Across an interval of zeros it extends by zero to a small upper half-disk. The extension is holomorphic by splitting triangles at that interval and using continuity in Morera's theorem. The identity principle and uniqueness of the Fourier transform give the assertion.

In particular it is not necessary to ask for an exponential moment at *both* ends in this obstruction. Reflected signs give the corresponding statement at the other end. Also at fixed $R$, any sequence of tests tight in $L^1$ (uniformly bounded norms and uniformly small mass beyond large compact sets), with uniformly bounded one-sided exponential moment, fixed nonzero integral and transforms going to zero pointwise on an open gap, is impossible. Extract weak limits as finite measures by compact exhaustion and tightness. The mass and each Fourier value pass to the limit, the exponential moment is lower semicontinuous by bounded truncations, and the strip proof applies unchanged to finite measures. Hence a housing-dependent approximation with these uniform controls cannot remedy the issue. This applies to a scalar filter meant to pay the inward absolute-value cost in (M8) by a one-sided exponential moment. It leaves open methods using additional information about the fields on the inward continuation of each ray.

### 8. An exact alternative using the outgoing radial impedance

There is a way to annihilate all deeper sources with **no** Gevrey remainder or assumption on their amplitude. It trades the scalar obstruction for a specific angular term. Here are the physical calculation and the term that is still uncontrolled.

Use the unit-sphere $L^2$ pairing $\langle v,w\rangle=\int\bar v w\,d\omega$. Write
\[
 f=r Z,\qquad u=r w,\qquad
 \varphi_l(r)=r h_l^{(1)}(r),\qquad
 \Gamma_l=\frac{\varphi_l'}{\varphi_l}=-\mu_l+i\gamma_l,\qquad
 \alpha_l=\frac{l(l+1)}{r^2},\qquad \rho_l=(\alpha_l-1)_+ .
\]
The subscript $lm$ means coefficients in an orthonormal spherical harmonic basis. In the next formulas $\Gamma$ acts diagonally and $a=f_r-\Gamma f$ is an angular function, unrelated to the first radial graph. All slice assertions below hold for almost every $r\ge1$.

Define the radial complex measure $d\sigma_{lm}$ by pushing forward $|y|^{-1}\bar Y_{lm}(\widehat y)\,d\beta(y)$ under $y\mapsto|y|$, where $\widehat y=y/|y|$ in this section. Then
\[
 a_{lm}(r)=a^p_{lm}(r)-\int_{s>r}
                \frac{\varphi_l(s)}{\varphi_l(r)}\,d\sigma_{lm}(s),
 \qquad
 a^p_{lm}=(\partial_r-\Gamma_l)(r p)_{lm}.                         \tag{M9}
\]
Indeed $f_{lm}''+(1-\alpha_l)f_{lm}=\sigma_{lm}$ in distributions by D(1). Multiplication by $\varphi_l$ gives $(\varphi_l a_{lm})'=\varphi_l\sigma_{lm}$. The scattered term has zero Wronskian with $\varphi_l$ above the whole support by outgoing radiation. Integration gives (M9), ignoring the countable atomic radii. The formula uses the coefficient-one plane exactly.

For use below put $g_l=|\varphi_l|^2$. The elementary radial identities are
\[
 \begin{split}
  g_l&=\sum_{j=0}^l c_{lj}r^{-2j},\qquad c_{l0}=1,\qquad
  \frac{c_{l,j+1}}{c_{lj}}=\frac{2j+1}{2j+2}\,[l(l+1)-j(j+1)],\\
  \gamma_l&=g_l^{-1},\qquad
  \mu_l=\frac{\mathbb E j}{r},\qquad
  \Re\Gamma_l'=\frac{\mathbb E j+2\operatorname{Var}j}{r^2}\ge0,
 \end{split}                                                       \tag{M10}
\]
where the weights in the mean are $c_{lj}r^{-2j}/g_l$. For verification, the solution with outgoing unit leading modulus is $e^{ir}$ times a polynomial in $r^{-1}$ up to a constant phase: substitution into the radial equation gives the recursion $d_{j+1}/d_j=[j(j+1)-l(l+1)]/(2i(j+1))$ from $d_0=1$, terminating after $j=l$. Its squared modulus has only even powers and solves $g'''+4(1-\alpha_l)g'-2\alpha_l'g=0$, giving the displayed coefficients. The current $\Im(\bar\varphi_l\varphi_l')=1$ is constant by the real radial equation, and differentiating the positive polynomial gives the two real-part identities. In particular the kernel ratio in (M9) has modulus at most one.

For $r\ge1$ set
\[
 \mathfrak P^2(r)=\sum_{lm}
  \frac{\left|\int_{s>r}(\varphi_l(s)/\varphi_l(r))\,d\sigma_{lm}(s)\right|^2}
       {\gamma_l+\rho_l},\qquad
 \mathfrak H^2(r)=\sum_{lm}\rho_l|f_{lm}(r)|^2 .
\]
Then
\[
 \boxed{\quad
   |\langle u,a\rangle|
       \le C \|r^{-1}\nabla_\omega u\|_2
                     \big( r+\mathfrak P(r)+\mathfrak H(r) \big).
       \quad}                                                       \tag{M11}
\]
The $r$ term includes the full plane, $\mathfrak P$ uses only the actual upper pressure farther out in radius, and $\mathfrak H$ uses precisely the evanescent angular energy of the true common total on that sphere. No truncation in angular order was made.

To prove this, first note that $f,u$ are in $H^1$ on almost every sphere, $f_r,u_r$ are in $L^2$ there, and $a$ is in $L^2$ by (M10). The regularity follows from the zero-trace extensions in D §2. From $\gamma_l+\rho_l>0$ and $\rho_l\to\infty$ at fixed $r$, the weighted $a$ sum is finite there. The plane term obeys
\[
                       \sum_{lm}\frac{|a^p_{lm}|^2}{\gamma_l+\rho_l}
                                            \le C r^2 .             \tag{M12}
\]
Indeed the plane expansion gives $(rp)_{lm}=4\pi i^l\bar Y_{lm}(e_3)\,r j_l(r)$ and $r j_l=(\varphi_l+\bar\varphi_l)/2$. Thus $|a^p_{lm}|=4\pi |Y_{lm}(e_3)|\sqrt{\gamma_l}$. The addition formula then bounds the sum over $l\le 2r$ by $C r^2$. For $l>2r$, the $j=3$ term of (M10) gives $\gamma_l\le C(r/l)^6$, and $\rho_l\ge1$, proving the remaining summable estimate. In particular $\mathfrak P$ is finite by (M9).

The current of $Z$ through every such sphere is zero. Integrate $\operatorname{div}\Im(\bar Z\nabla Z)=0$ using the zero trace, or test the zero-extended equation with a real radial cutoff times $\bar Z$. There is no contribution at the origin since both materials contain a ball about it. Hence
\[
 \sum\gamma_l|f_{lm}|^2=-\Im\langle f,a\rangle .
\]
By Cauchy with weights $\gamma_l+\rho_l$ and (M9), (M12),
\[
               \left(\sum(\gamma_l+\rho_l)|f_{lm}|^2\right)^{1/2}
                           \le C r+\mathfrak P+\mathfrak H .         \tag{M13}
\]
Here, if $X$ denotes the left side, use $X^2\le X(Cr+\mathfrak P)+\mathfrak H^2$.

On each sphere the room vanishes off the inner part of the union and $Z$ vanishes inside the union. Thus
\[
     \langle u,f_r\rangle=\langle u,f\rangle
                           =\langle\nabla_\omega u,\nabla_\omega f\rangle=0.
\]
The last equality uses weak derivatives of zero extensions, or the vanishing of Sobolev gradients almost everywhere on level sets. Consequently, with the differential term interpreted in the $H^1$ form,
\[
        \langle u,a\rangle
              =-\langle u,(\Gamma-i(1+r^{-2}\Delta_\omega)) f\rangle .
\]
The second-order subtraction is important at the transition $\alpha_l=1$. The symbol estimate needed here is
\[
        |\Gamma_l-i(1-\alpha_l)|^2\le C\alpha_l(\gamma_l+\rho_l).
                                                                    \tag{M14}
\]
If $\alpha_l\le1/2$, (M10) is majorized termwise by $\alpha_l^j$ in the polynomial, giving $\gamma_l\ge1/2$, $1-\gamma_l\le C\alpha_l$, $\mu_l\le C\alpha_l$. For $\alpha_l\ge1/2$, the Riccati equation gives
\[
          \mu_l^2=\gamma_l^2+\alpha_l-1-\Re\Gamma_l'
                                           \le\gamma_l^2+\alpha_l-1.
\]
For $\alpha_l\le1$ this gives $1-\alpha_l\le\gamma_l^2$ and $\mu_l\le\gamma_l\le1$. For $\alpha_l>1$ use $\mu_l^2\le\gamma_l^2+\rho_l$ and $(\gamma_l+\rho_l)^2\le\alpha_l(\gamma_l+\rho_l)$. This proves (M14), including zero residual at $l=0$. Cauchy with the angular gradient of $u$ and (M13) now yields (M11).

### 9. An exponentially weighted identity with only a tangential exterior error

A different treatment of the radial step avoids the angular loss at the transition in a pointwise bound for $\mathfrak P$. More importantly, it gives a comparison under the **linear exponential** weight that was unavailable to scalar selection in §§6–7. Only the genuine tangential radiation error remains in this estimate, including an explicit outgoing boundary term. No assumptions on volumes, graphs or angular orders beyond §1 are used.

Set $V=rF^s$, $p_1=r e^{ir\omega_3}$, $D_-=\partial_r-i$, $u=rw$ and $L_0=\max b_*$, which is at least $cR$ by T(4). In this section $\nabla$ is angular, and the norm without a sphere subscript uses $dr\,d\omega$. For $0<\lambda\le1$ put
\[
 \begin{split}
  U_\lambda&=\|e^{\lambda r}u\|_2,\qquad
  \delta_\lambda=(R^{-1}+\lambda^2)^{1/2},\\
  \mathcal A_\lambda^2
    &=\int_{S^2} e^{2\lambda b_*}(1+b_*^2)\,d\omega,\\
  \mathcal T_\lambda^2
    &=\int_{0}^\infty e^{2\lambda\min(r,L_0)}
                            \|r^{-1}\nabla V(r)\|_{S^2}^2\,dr.
 \end{split}
\]
For $\lambda=R^{-1/2}$ we prove
\[
           \boxed{\quad U_\lambda\le C\mathcal A_\lambda
                              +C R^{-1/4}\mathcal T_\lambda .\quad} \tag{M15}
\]
A sharper version retains only the traces of outgoing modes at $L_0$ in place of the tail integral. The inequality does not control $\mathcal T_\lambda$ by $\mathcal A_\lambda$.

Write $d\sigma$ for $|y|^{-1}d\beta(y)$ in polar coordinates. Consider the following absolutely continuous radial primitive
\[
                 g(r,\omega)=\int_0^r e^{i(r-t)} e^{2\lambda t}
                                                \bar u(t,\omega)\,dt .
\]
It vanishes on the lower endpoint of every occupied interval and hence the lower pressure contributes exactly zero. It satisfies $g_r=ig+e^{2\lambda r}\bar u$. On bounded radial intervals its angular derivative passes under the integral, and its traces agree with the radial representative almost everywhere on the smooth faces. These facts also follow by approximation in $H^1$ and radial trace in graph coordinates. It vanishes near the origin at each fixed geometry.

Use $-(\partial_r^2+1+r^{-2}\Delta_\omega)u=\sigma+\sigma_{\rm low}$, where $\sigma_{\rm low}$ is the lower measure multiplied by the same $1/r$. The sign and the coefficient follow by testing D(1) with $g/r$ and the Jacobian $r^2$ of polar coordinates. Bilinear pairing gives
\[
 \begin{split}
  \int g\,d\sigma
       &=\int\big(u_r g_r-u g+r^{-2}\nabla u\cdot\nabla g\big)\\
       &=-(i+\lambda) U_\lambda^2
                                  +\int r^{-2}\nabla u\cdot\nabla g . \tag{M16}
 \end{split}
\]
For the second line integrate $i u_r g$ by parts, leaving $e^{2\lambda r}(u_r\bar u-i|u|^2)$. The real part of the weighted $u_r\bar u$ integral is $-\lambda U_\lambda^2$, and its imaginary part vanishes by the Dirichlet current. Indeed testing the homogeneous room equation by $e^{2\lambda r}\bar u$ gives exactly $2\lambda$ times that imaginary part equal to zero. A radial cutoff identically one on the whole support makes this test compact without error.

For $D>L_0$ the exterior equation
$(\partial_r^2+1+r^{-2}\Delta_\omega)V=\sigma$ instead gives
\[
 \int g\,d\sigma
     =\int e^{2\lambda r}\bar u\,D_-p_1
       -\int_{r<D} r^{-2}\nabla V\cdot\nabla g
       +\int_{S^2} g(D)\,D_-V(D)\,d\omega .                       \tag{M17}
\]
To see this use $(\partial_r+i)D_- V$ for the radial part, integrating once by parts. The remaining term is $-\int e^{2\lambda r}\bar u D_-V$, which has the displayed sign since $V=-p_1$ on the rooms. All identities are valid weakly by testing the exact measures of D(1). In particular no differentiation of $b_*$ is used in (M16) or (M17).

Testing the room equation and applying the interval inequality to $e^{\lambda r}u$ gives
\[
     \|e^{\lambda r}r^{-1}\nabla u\|_2\le \delta_\lambda U_\lambda .
\]
The gain from a single occupied interval is
\[
 \begin{split}
  \|e^{-\lambda r}r^{-1}\nabla g\|_2&\le C\lambda^{-1/2}\delta_\lambda U_\lambda ,\\
  \|e^{-\lambda D}D^{-1}\nabla g(D)\|_{S^2}&\le C\delta_\lambda U_\lambda .
 \end{split}                                                       \tag{M18}
\]
Indeed the integrand for the weighted gradient of $g$ is bounded by
$e^{-\lambda(r-t)} e^{\lambda t}|\nabla u(t)|/t$ for $t<r$. For almost every angle the integrand is supported on at most four units of $t$. The square of the integral is thus bounded by four times the integral of its square. For the first bound integrate in $r>t$ and use $1/(2\lambda)$. For the second simply discard the decaying factor.

The plane term in (M17) is at most $C\mathcal A_\lambda U_\lambda$, since $D_-p_1=e^{ir\omega_3}(1+i r(\omega_3-1))$ and only four units of $r$ per angle can contribute. For the last term of (M17), outgoing radiation gives $(D_-V)_{lm}(D)=(\Gamma_l(D)-i)V_{lm}(D)$. Put
\[
      \mathcal J(D)^2=\sum_{l\ge1,m}
          \frac{|\Gamma_l(D)-i|^2}{\alpha_l(D)}|V_{lm}(D)|^2 .
\]
The $l=0$ term in $D_-V$ is zero. Hence by Cauchy and (M18) the last term is at most $C e^{\lambda D}\delta_\lambda U_\lambda\mathcal J(D)$. We have a uniform bound
\[
                      \mathcal J(D)^2\le C\int_D^\infty
                                     \|r^{-1}\nabla V(r)\|_{S^2}^2dr .
                                                                    \tag{M19}
\]
In fact the polynomial formula (M10) and $\varphi_l$ being the outgoing radial solution give
\[
 \int_D^\infty \alpha_l(r)|V_{lm}(r)|^2\,dr
    \ \ge\ \frac{\alpha_l(D)D}{2l+1}|V_{lm}(D)|^2 .
\]
This follows by integrating each power in the polynomial, or from
$g_l(r)/g_l(D)\ge(D/r)^{2l}$. For $\alpha_l(D)\le1/2$ the argument of (M14) gives $|\Gamma_l(D)-i|\le C\alpha_l(D)$, with $D/(2l+1)\ge c$ in this case. Otherwise $|\Gamma_l(D)-i|\le C\sqrt{\alpha_l(D)}$ by (M10) and $\alpha_l(D)D/(2l+1)\ge c$. This proves (M19).

Combining (M16)–(M19), dividing by $U_\lambda>0$ and taking $D\downarrow L_0$, we obtain
\[
 \begin{split}
 U_\lambda \le\ & C\mathcal A_\lambda
       + C\lambda^{-1/2}\delta_\lambda^2 U_\lambda \\
   & + C\lambda^{-1/2}\delta_\lambda
               \|e^{\lambda r}r^{-1}\nabla V\|_{2,\ r<L_0}
       + C\delta_\lambda e^{\lambda L_0}
                                     \liminf_{D\downarrow L_0}\mathcal J(D) .
 \end{split}                                                       \tag{M20}
\]
The integrals pass to the limit by local $H^1$ regularity and the limiting trace term is bounded by (M19). The integral of the angular energy to infinity is finite at fixed geometry by outgoing asymptotics. The choice $\lambda=R^{-1/2}$ gives $\lambda^{-1/2}\delta_\lambda^2=2R^{-3/4}$ and $\lambda^{-1/2}\delta_\lambda=\sqrt2 R^{-1/4}$, proving (M15) after absorption.

In particular, if $U_\lambda/\mathcal A_\lambda\to\infty$ at this choice of $\lambda$, then necessarily $\mathcal T_\lambda\ge c R^{1/4}U_\lambda$. This compares weighted room growth to weighted tangential radiation without deriving the former from a large pointwise total in (T16). It is stronger in (M20) if only the outgoing traces are responsible. None of (M15)–(M20) assumes that a cap of large $b_*$ has controlled shape or that the support radius is bounded by a function of $R$.

### 10. One-sided propagation of a large room field to the true exterior

Here one can remove arbitrarily large sources **on the inward side**, without an angular spectral hypothesis. The following test uses the primitive of §9 only on a finite window, and smooths it in angle before the exterior test. The radial single-interval support is essential in estimating the smoothing error. The conclusion concerns the actual exterior total, rather than only the high-angular radiation term of (M15).

Put $D=\sqrt R$. Fix $0<\eta<1/2$, let $x=S\omega_0$ with $S\ge c_0R$, and take
\[
              10 D\le T\le R^{1-\eta}.
\]
Use $dQ=(S/D)^2d\omega$. Denote the angular cap $S|\omega-\omega_0|\le j D$ by $C_j$. Suppose for some scale $A\to\infty$ that both true totals have modulus at most $C A$ in their own exteriors on
\[
                      C_{10},\qquad S-10D\le r\le S+4T,             \tag{M21}
\]
where $C$ is fixed. Suppose also that $|w(x)|\ge c A$ for fixed $c>0$. Then for all sufficiently large $R$,
\[
             \boxed{\quad
                \frac1T\int_{C_4}\int_{S+T}^{S+2T}
                                  |Z|\,dr\,dQ\ \ge\ c' A .
                     \quad}                                       \tag{M22}
\]
Here $c'>0$ depends only on the fixed parameters. The hypothesis and conclusion are uniform as $R\to\infty$ for sequences as stated. The source positions, pressure, and field amplitudes below $S-10D$ are wholly unrestricted. Thus a room maximum at these scales cannot be followed by a rapid drop of the actual field, even when an inward absolute-value bound or filtered extension is unavailable. The conclusion uses the common fluid. The sum of room lengths on each ray would be far too short to account for this average.

#### 10.1. Local energy, lower mass and the primitive

Write
\[
 v=\frac{r w}{SA},\qquad H=\frac{rF^s}{SA},\qquad P_1=\frac{r p}{SA},
 \qquad
           d\sigma=\frac{(S/D)^2}{SA |y|}\,d\beta(y)
\]
with the last measure in polar coordinates. In this section the angular measure for differential equations and all integrals is $dQ$, so the normalized upper forcing is precisely $\sigma$. The letter $H$ here is a function, unrelated to the winning radius of §1. Derivatives $\nabla$ and $\Delta$ still refer to the unit sphere. The window assumption gives $|v|+|H|\le C'$ there, including the zero extensions and the incident subtraction. In this section as in §9 use $D_-=\partial_r-i$. All radii of the window are $(1+o(1))S$.

We use the following energy estimates on $C_8$, $S-8D\le r\le S+3T$, with fixed margins. In this region
\[
       \|v\|_2+\|v_r\|_2\le C,\qquad
                        \|r^{-1}\nabla v\|_2\le C/D .               \tag{M23}
\]
Moreover the full radial deficits on the rays whose interval meets $[S-7D,S+5T/2]$ in this cap have integral $\le C/D^2$. To check this, take a product cutoff equal to one on the stated larger region with taper to zero in (M21), physical gradients $O(1/D)$. The cutoff energy identity (T6) for $v$ has right side $\le C/D^2$ since every contributing ray has at most four units of radial support. The angular and radial-deficit terms are both nonnegative. The radial derivative bound follows by adding the bounded zeroth-order term. Whole intervals meeting the smaller region are inside the uncut region. In particular, retaining only intervals that meet a fixed $O(D)$ collar of $S$, we can replace $v$ by its first sine on intervals of length at least $\pi/2$, and by zero on shorter ones, at total $L^2(dQ;H^1(dr))$ cost $O(1/D)$. This follows from the fixed gap to the second radial eigenvalue, and from the gap to the first one on the shorter intervals. All sines are zero-extended and have bounded coefficients by the uniform bound on $v$.

Take a smooth real $\theta$ equal to one on $|r-S|\le D$, supported on $|r-S|\le2D$ with first derivative $O(1/D)$. Choose a real smooth $\zeta$ equal to one on $C_1$, supported on $C_2$, with $|\nabla\zeta|\le CS/D$. Put $\psi=\theta^2\zeta^2$. Then
\[
                            \int\psi |v|^2\,dr\,dQ\ge c_2>0.        \tag{M24}
\]
Indeed the zero-trace lift mean inequality at $x$ gives a lower bound for the physical unit-ball $L^2$ norm of $w/A$. That ball projects to a cap of area $O(D^{-2})$ in $dQ$, so at some angle within $O(1/S)$ of $\omega_0$ the profile $\int\theta^2|w/A|^2\,dr$ is at least a fixed positive constant. This uses $dx=D^2(r/S)^2dr\,dQ$. The negative Laplacian of that profile in scaled stereographic coordinates is bounded above by a fixed constant as in §3. The mean inequality on a sufficiently small fixed disk about the chosen angle thus preserves half the pointwise lower bound in the average. This yields (M24).

Let
\[
       a=\psi\bar v,\qquad g(r,\omega)=\int_0^r e^{i(r-t)}a(t,\omega)\,dt .
\]
Choose $\chi(r)$ equal to one below $S+T$, zero above $S+2T$, with derivatives bounded by $C_j T^{-j}$ in orders $j=1,2$. The function $g$ is bounded since $a$ is bounded and has radial support of length at most four on every ray. At each fixed $r$ in the window,
\[
       S^{-1}\|\nabla g(r)\|_{L^2(dQ)}\le C/D .                    \tag{M25}
\]
This follows by Cauchy along at most four units of $t$ on each angle and (M23) for $\nabla a$. In particular the same bound holds for the $L^2(dr\,dQ)$ norm of $S^{-1}\nabla g$ **restricted to occupied intervals**, by using the pointwise-in-angle bound
\[
           \sup_r|\nabla g(r,\omega)|
                            \le\int|\nabla a(t,\omega)|\,dt
\]
before integrating in $r$ on such intervals.

Testing the room equation by $\chi g$ as in (M16), the lower trace is zero. Along each ray on which $a$ is nonzero the entire occupied interval is below $S+T$, so neither the radial taper nor its derivatives contribute there. On angles where $a$ is identically zero, $g$ is zero as well. Thus
\[
       \int\chi g\,d\sigma
             =-i\int\psi |v|^2+\int\psi v_r\bar v+O(D^{-2}).        \tag{M26}
\]
For the angular error use (M23), (M25) on occupied intervals. The imaginary part of the middle radial product is $O(1/D)$ by the first-sine replacement in (M23), since for a real sine times a complex constant the radial product is real. In particular the modulus on the left is bounded below by a fixed positive constant.

#### 10.2. Angular smoothing, including the wall measure

Set $h=R^{1/2-\eta/2}$, so $h/D\to0$ and $T/(Dh)\le R^{-\eta/2}$. We use a positive normalized angular convolution $J_h$ by small rotations supported on angles $\le h/S$. It acts only on the angular variable. The needed bounds in the indicated caps with one fixed enlargement on the right are
\[
 \|(J_h-I)z\|_2\le C(h/S)\|\nabla z\|_2,\qquad
 \|\nabla J_h z\|_2\le C\|\nabla z\|_2,\qquad
 \|\Delta J_h z\|_2\le C(S/h)\|\nabla z\|_2 .                       \tag{M27}
\]
For instance average $z(Q\omega)$ on $SO(3)$ with a smooth probability bump in exponential coordinates at scale $h/S$ relative to Haar measure. Small rotation paths and invariance of angular measure give the first bound. Rotations are isometries, giving the second. For the last bound use that the sphere Laplacian is the sum of the squares of the three infinitesimal coordinate rotations. Indeed at the north pole this follows by the two great circles and the vanishing axial rotation there, and rotational invariance gives the identity everywhere. For $z(Q\omega)$ one can apply the first derivative as a left variation of $Q$ in a fixed generator, and integrate the second by parts in the same variation, using the invariance of the Laplacian. Each derivative of the probability density costs $O(S/h)$ in its $L^1$ norm by smooth coordinates near the identity. This proves (M27), also for weak first derivatives by approximation.

Write $G=\chi J_h g$. We claim
\[
              \left|\int (G-\chi g)\,d\sigma\right|=o(1).          \tag{M28}
\]
For a compact test $b$ in this window the second estimate of D(2), with test $|b|/r$ and the normalization above, gives
\[
 \int |b|\,d|\sigma|
   \le C\int_{\rm occupied}\left(
          |v|\,|b|+
     (|v_r|+|v|/r+r^{-1}|\nabla v|)
          (|b_r|+|b|/r+r^{-1}|\nabla b|)\right)dr\,dQ .
\]
The estimate is valid for these $H^1$ tests. At each angle a difference of $a$ with a small rotation of itself is supported in at most eight units of the radial variable. The $L^2(dr\,dQ)$ norm of this difference is $O(h/D)$ by the small rotation path estimate and (M23). Consequently
\[
 \left\|\sup_r|(J_h-I)g(r,\cdot)|\right\|_{L^2(dQ)}\le C h/D
\]
by integrating such differences in absolute value over $t$ and then averaging rotations. With $b=G-\chi g$, this proves $\|b\|_{2,\rm occupied}\le C h/D$. The same holds for $b_r$ by $g_r=ig+a$ and the taper. The occupied norm of $r^{-1}\nabla b$ is $\le C/D$ using (M25) in its pointwise-in-angle version, with rotations averaged after taking the bound. All these tests are supported on $C_3$ within the radial interval of (M23). This proves (M28). In particular the smoothing has not replaced a graph trace by a hypothetical pointwise pressure bound.

#### 10.3. Exterior test and the radial derivative error

There is a further useful bound, now in $L^1$ over the entire window,
\[
    \|(J_h-I)a\|_1+\|\partial_r(J_h-I)a\|_1=o(1).                   \tag{M29}
\]
For the first term use the eight-unit support for each rotation difference and the $L^2$ estimate in §10.2. For the second, write $a_0$ for the same $\psi$ times the conjugate first-sine replacement of §10.1. Its derivative differs from $a_r$ in $L^1$ by $O(1/D)$ by (M23) and the interval support. On each ray the derivative of $a_0$ has variation bounded by a constant. This includes its endpoint jumps, since the retained lengths are between $\pi/2$ and $4$, the sine coefficients are bounded, and the smooth radial cutoff can be taken with $|\theta''|\le C/D^2$. For each small rotation let $d$ be the difference of $a_0$ with that rotation. Then $\|d\|_1\le C(h+1)/D$ by the first-sine approximation, and the integral in angle of the variation of $d_r$ is bounded. The one-dimensional estimate
\[
                \|d_r\|_1\le 2 t^{-1}\|d\|_1+C t
\]
follows by replacing $d_r$ by its mean over $[r,r+t]$ at cost $\le t$ times that integrated variation. The radial functions here are extended by zero. Taking $t=((h+1)/D)^{1/2}$, restoring $a$, and averaging the rotations gives (M29). This step avoids bounding any mixed derivative of the true field uniformly at the unknown wall.

Test the common exterior equation with $G$. Since $G$ is compactly supported, integrate twice in angle and once in radius as in (M17) to get the exact expression
\[
    \int G\,d\sigma
        =-\int (J_h a) D_-H
         -\int \chi'(J_h g)D_-H
         +\int r^{-2}\chi(\Delta J_h g)H .                         \tag{M30}
\]
Indeed $\chi=1$ on the support of $a$. In the first term the error of replacing $J_h a$ by $a$ is $o(1)$ by integration by parts in $r$, (M29), and $|H|\le C'$ on (M21). The remaining term is $\int a D_-P_1=O(1/A)$ because $H=-P_1$ on the rooms and $|D_-P_1|\le C/A$ in this window. The last term of (M30) is bounded by
\[
                         C T/(D h)=o(1)
\]
using (M25), (M27), the bounded scaled angular area and $|H|\le C'$. This use of angular smoothing gains the small factor that an absolute estimate of the tangential radiation in §9 lacks.

In the second term of (M30) integrate the derivative off $H$. Throughout the support of $\chi'$, $J_h g$ has derivative $iJ_h g$ in radius. Therefore this term is precisely
\[
                     \int(\chi''+2i\chi')(J_h g)H .
\]
The bound on $g$ and (M26), (M28)–(M30) imply
\[
                   T^{-1}\int_{C_4}\int_{S+T}^{S+2T}|H|\,dr\,dQ
                                         \ge c_3>0 .
\]
Using $H=(r/S)(Z-p)/A$ and $r/S=1+o(1)$ proves (M22).

The argument in fact retains an oscillatory signed lower bound. On the terminal support, $J_h g=e^{ir}J_h a_0^\flat$, where
$a_0^\flat=\int e^{-it}a(t,\omega)\,dt$. The $\chi''$ term is $O(1/T)$. Since $H=r(Z-p)/(SA)$, the result also gives
\[
   \left|\int \chi'(r)e^{ir}(J_h a_0^\flat)(\omega)
                         \frac{Z(r,\omega)}{A}\,dr\,dQ\right|\ge c_4>0
                                                                    \tag{M31}
\]
after decreasing constants. Thus it is an incoming radial projection of the true exterior which must persist. Large outgoing amplitudes alone that cancel from this projection would not suffice.

### 11. Quantitative separation for the exponentially weighted winner

We can make the conclusion of the preceding calculation quantitative without assuming either that $A$ diverges or that $|w(x)|$ is a fixed fraction of $A$. This also identifies which physical field can win with a linear radial reward.

For a fixed integer $m\ge2$ take the radial cutoff of §10 to be $\theta=\theta_0^m$, where $0\le\theta_0\le1$ is a smooth cutoff with the indicated support and plateau. Write $E=\int\psi |v|^2\,dr\,dQ$. The following strengthening of (M24) holds for every $A\ge1$ under (M21):
\[
                  |w(x)|/A\le C_m E^{(1-1/m)/2}.                  \tag{M32}
\]
Indeed on $C_1$ let $F=\int\theta^2|w/A|^2dr$. The scaled profile inequality of §3 and the estimate $D^2|\theta'|^2\le C_m\theta^{2-2/m}$ give
$-\Delta_q F\le C_m F^{1-1/m}$ by Hölder, using $|w/A|\le C$ and the four-unit support. The metric factor on this fixed cap is uniformly comparable to one. At every point of a smaller disk, the value of $F$ is bounded by $C\int F$ on the larger disk plus a constant times the local potential with kernel $\log(C/|q-q'|)$ against $C_m F^{1-1/m}$. This follows by the disk Green formula for $-\Delta$ and averaging the boundary radius in a fixed interval contained in the cap, or by smoothing the distributional inequality first. The logarithmic kernel has a bounded $L^m$ norm there. Hence $\sup_{C_{1/2}}F\le C_m E^{1-1/m}$, since $E$ is bounded and $r/S=1+o(1)$ on the cutoff. The unit-ball mean estimate for $w$ at $x$ is bounded by this same supremum, up to a constant. This proves (M32).

One may also improve (M29) to $C(h+1)/D$ by the following elementary observation on first sines. For two zero-extended functions $s_j(t)=c_j\sin(\pi(t-a_j)/b_j)$ on their respective intervals $(a_j,a_j+b_j)$ with $\pi/2\le b_j\le4$, including the option of zero coefficient,
\[
                      \|(s_1-s_2)'\|_1\le C\|s_1-s_2\|_2 .         \tag{M33}
\]
Divide by the maximum modulus of the two coefficients if nonzero, and translate $a_1$ to zero. Disjoint intervals give the bound directly. For intersecting intervals all parameters belong to a compact set. A failure of (M33) would require a sequence with $L^2$ difference tending to zero, since the left side is bounded. The limiting functions must coincide with a nonzero common coefficient, forcing equal intervals and coefficients. At such parameters the map to $L^2$ is continuously differentiable, by translation and dilation of the zero-trace $H^1$ profile. More explicitly the derivatives inside the interval are multiples of $\sin(\pi t')$, $\cos(\pi t')$ and $t'\cos(\pi t')$, $t'=(t-a)/b$, for coefficient, shift and length. There are no endpoint masses in first derivatives and the derivatives are continuous in $L^2$ by dominated convergence on bounded intervals. The differential is injective over real parameters (complex coefficient allowed), by independence of these three functions. Thus the $L^2$ difference dominates a fixed multiple of the parameter distance near the common limit, by subtracting the differential at that limit and estimating the derivative remainder on a segment. The $L^1$ difference of the derivatives is at most a fixed multiple of that distance, by differentiating the bounded trigonometric formulas on the common interval and bounding the remaining interval lengths. This contradicts failure of (M33).

For application with the cutoff $\psi$, use (M33) on the sines **before** multiplying by $\psi$. To avoid a sharp radial selection of the rays in this step, choose an additional cutoff $\theta_2=1$ on $|r-S|\le 3D$, zero on $|r-S|\ge4D$, with derivative $O(1/D)$. The first-sine replacement of $\theta_2 v$ can be taken as one full sine with coefficient multiplied by $\theta_2$ at the interval midpoint, or zero on the discarded short rays. Its $L^2(dQ;H^1(dr))$ cost on the enlarged angular cap is $O(1/D)$, by the whole-interval result in §10.1 and bounded variation of $\theta_2$ over four units. The small-rotation $L^2$ difference of these replacements is $\le C(h+1)/D$ by comparison to $\theta_2 v$. By (M33) and bounded angular area the radial derivative difference in $L^1(dr\,dQ)$ satisfies the same estimate. Multiplying by $\psi$ now costs only another $O(h/D)$ from the angular taper's change under rotation, and bounded factors for the radial derivative. Restoring the exact functions proves the improved (M29).

Consequently we may take $h=\sqrt T$ in §10. Keeping the errors explicitly in (M26), (M28), (M30) gives
\[
 \left(\frac{|w(x)|}{A}\right)^{2m/(m-1)}
   \le C_m\left(
          \sqrt{\frac{T}{R}}+\frac1A+
        \frac1{TA}\int_{C_4}\int_{S+T}^{S+2T}|Z|\,dr\,dQ
            \right).                                                \tag{M34}
\]
Here (M21) alone is imposed on the two fields, with $A\ge1$. All derivative estimates of (M29) were used only after radial integration by parts, with $H$ bounded. The last term in (M34) may also use the signed test of (M31) with its absolute value, up to an additional $O(T/S+1/T)$ on the right when $r/S$ is removed, which is absorbed by the displayed square-root error.

Take now $T=D\log R$ and $\lambda=1/D$. Define two numbers
\[
 \begin{split}
 B_{\rm room}&=\sup_{c_0R\le |y|\le L_0} e^{\lambda |y|}|w(y)|,\\
 B_{\rm all}&=\max_{D'\in\{A,B\}}\sup_{\substack{y\in G_{D'}\\
                   c_0R-10D\le |y|\le L_0+4T}}
                                     e^{\lambda |y|}|U_{D'}(y)|.
 \end{split}
\]
Then for each fixed $\epsilon>0$,
\[
                  B_{\rm room}\le C_\epsilon
                                 R^{-1/8+\epsilon} B_{\rm all}.     \tag{M35}
\]
In particular the room cannot furnish a maximizer on the stated central range. There is a lower-radius buffer in $B_{\rm all}$, and the positive radial weight is used only on a bounded set. An unrestricted positive exponential weight at infinity would be infinite for the prescribed plane.

To verify the denominator first, on the free annulus $L_0+4T-2<r<L_0+4T$ the true total has supremum at least a numerical $c>0$. Indeed for $f=rZ$ there, $a=f_r-\Gamma f$ is exactly $a^p$ by (M9). By the plane calculation of (M12),
\[
            \sum_{l\le r/2,m}|a^p_{lm}|^2\ge c r^2
\]
since $\gamma_l\ge c$ on these rows. The impedance $\Gamma_l$ is bounded on the same rows. Thus $\|f_r\|_{S^2}^2+\|f\|_{S^2}^2\ge c r^2$, and integration on the middle unit of the annulus plus a fixed radial Caccioppoli cutoff on the full annulus proves the asserted supremum. It follows that $B_{\rm all}\ge c e^{\lambda(L_0+4T-2)}$.

For any $x=S\omega_0$ in the range of $B_{\rm room}$ set $A=e^{-\lambda S}B_{\rm all}$. Then $A\ge c R^4$, (M21) holds with constant $e^{10}$, and $|Z|/A\le e^{-\lambda T}=R^{-1}$ on the terminal strip. In (M34) the leading error is $R^{-1/4}\sqrt{\log R}$. Taking $m$ large enough for the prescribed $\epsilon$ and absorbing the logarithm proves (M35). This argument used the true plane and both physical exterior fields in the denominator. It gives no upper bound on a winner in the common fluid or the inner buffer.

### 12. Applying the estimate to the actual tilted score

The radial weight in (M35) can be replaced with the true linear function $P(y)=-y_3+y_1/2$ of T. Retain the winning point $x_*$, the distance penalty $\Phi$ of §1, and put
\[
 \begin{split}
 \Lambda(y)&=(P(y)-P_*)/D-\Phi(|y-x_*|),\\
 B_P&=\max\left(R^{10},\
        \max_{D'\in\{A,B\}}
        \sup_{\substack{y\in G_{D'}\\P(y)\le P_*+10D\log R}}
                           e^{\Lambda(y)}|U_{D'}(y)|\right),\\
 \mathscr W&=\{x=S\omega_0:S\ge c_0R,\ P(x)\le P_*,\
                                    P(\omega_0)\ge R^{-.10}\}.
 \end{split}
\]
For all large $R$ and every fixed $\epsilon>0$,
\[
                \sup_{x\in\mathscr W} e^{\Lambda(x)}|w(x)|
                       \le C_\epsilon R^{-.10+\epsilon} B_P .       \tag{M36}
\]
Indeed, for each such $x$ take
\[
             T=2D\log R/P(\omega_0),\qquad A=e^{-\Lambda(x)}B_P .
\]
We have $A\ge R^{10}$, $10D\le T\le2 R^{.60}\log R$ eventually, so (M34) applies at fixed $\eta$, for instance $.3$. On the entire window (M21),
\[
              P(r\omega)-P(x)=P(\omega_0)(r-S)+O(D).
\]
This follows by $r/S=1+o(1)$ and the angular radius $10D/S$. Hence the cap on the height in $B_P$ is respected, including the largest required increase $8D\log R+O(D)$. Also $\Phi$ changes there by $o(1)$, by subadditivity and $|r\omega-x|\le C R^{.60}\log R$. Thus (M21) follows with a fixed constant, and on the terminal strip $|Z|\le C A R^{-2}$. Substitution into (M34) gives (M36) by letting $m$ be sufficiently large.

This is an actual upper bound for the room part of the attempted amplitude selection relative to the allowed denominator. It holds for every point of $\mathscr W$, including points that do not themselves have angular witnesses. In particular if the room amplitudes in this region after weighting exceed $R^{10}$, the supremum in $B_P$ must exceed that scale as well, by a positive power of $R$. Its large values must come from the common fluid or a room outside $\mathscr W$. The linear reward only has to be paid up to $10D\log R$ above the winning plane. An arbitrary inward growth is allowed outside the test window.

### 13. First remaining failure and checks

The short argument for (M34)–(M36) uses D(1)–(4), the cutoff energy identity and the interval inequality. The denominator of (M36) uses the support selected in T, but no growth estimate at that point enters its proof. The angular smoothing in §§10–11 is on test functions *after* deriving the exact measure equation, within an actual exterior pairing. It is not a truncation of the physical modes or a replacement of the original true pressure by an auxiliary incident field. Smoothing the room support first and declaring the smoothed function supported inside $O$ would invalidate (M30). The integration by parts and (M29) instead pay for its leakage. The signed incoming test uses only the $r$-derivative after multiplication by $r$ and keeps the term with $r^{-2}\Delta_\omega$. Dropping either the $\chi'$ contribution of (M30) or the angular term without estimating it would give a false contradiction.

The unsolved issue for the true fields is the size of a winning **common-fluid** response. At distance $T$ ahead of a large room (M31) requires a nonvanishing incoming radial mean. At a proposed exponential winner for both fields this gives a contradiction when the room itself wins, as quantified by (M35) and (M36). If instead a common-fluid response wins, the primitive starts with no lower bound on the pressure pairing comparable to that response. In particular, when its angular rays do not carry a room within the initiating collar, $a=\psi\bar v$ there may be zero and (M26) gives no lower bound. The pressure integral formula for $Z$ does not repair this by an absolute bound. For example at a point $y$ with $P(y)=P_*$ and a source $z$ with $P(y)-P(z)=t>0$, a bound on $e^{\Lambda(z)}|w(z)|$ costs $e^{t/D}$ on returning to the physical integral. Even along a ray with $t\asymp|y-z|$, the kernel decays in modulus only as $|y-z|^{-1}$. Control from the inward cone would have to use more than this envelope estimate. Section 7 explains the corresponding one-sided obstruction for an exact frequency gap. The current estimate (M13) alone controls only the propagating part, with the evanescent term $\mathfrak H$. In (M14) that term cannot be removed at the symbol level. For instance along $\alpha_l=2$ with $l\to\infty$, $\gamma_l\to0$ by (M10) (already the terms with $1\le j\le l/4$ grow geometrically after the first few factors), while $|\Gamma_l-i(1-\alpha_l)|\ge1$ by its imaginary part.

Thus no uniform upper bound for $M_*$ or for the common-fluid part of $B_P$ has been obtained. In particular (T16) and (M36) cannot be combined by identifying their winning points or by assuming that a maximizing point of a true exterior solution is close to a room. The scalar example of §6 is only a check of that inference and is not a counterexample to the underlying mathematical problem.
