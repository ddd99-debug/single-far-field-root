# NRA52-4. A unit-phase four-cycle with a true exterior wave and one high output

This is a countertest to a proposed exclusion based on **limiting** pressure transmission at all consecutive successors of one steep record. It gives an actual Helmholtz exterior solution with the one plane, its conjugate, a single univalent slit chart, and an auxiliary degree-two holomorphic expanding collar. On the four specified windows every scaled successor, low or high, satisfies the leading normalized true value identities for both signs. It is not a zero-wall example. In particular the auxiliary collar is not asserted to be an actual component of the simultaneous zero set, and there is no matching assertion at other input windows.

Keep NRA52-3 throughout, with $0<\tau<1/2$ so the slit is inside the unit circle. We use $r\downarrow0$, $p=14/3$, $h=k/2$. For a solution of NRA52-3 denote by $Z^{\rm tot}_\pm$ a local square-root weight times the **full** field including the prescribed plane. Our test on a successor $Y_b$ is
\[
        r^p Z^{\rm tot}_\pm(\alpha_i e^{-rz},
                            Y_b(\alpha_i e^{-rz}))\longrightarrow0
                     \qquad(\Re z>0).                               \tag{1}
\]
We will have this locally uniformly with compatible local determinations of the two signs on each of the specified windows. In particular the record pressure itself has size $r^{-p}$ with unit coefficient at one center.

## 1. Four angles and the continuous transfer factor

Choose two preimages $\alpha_0,\alpha_1$ of a point $b$ of the slit near the image of $-i,i$ but distinct from it. They have arguments near $-\pi/2,\pi/2$, respectively. Their physical inward speeds are opposite with ratio $d\in(0,1)$, second to first, by continuity and NEE51-7 §2. The two reflected angles under $\alpha\mapsto-\bar\alpha$ are distinct from these and correspond to the reflected physical point. Add two angles $\alpha_2,\alpha_3$ with arguments near $0,\pi$, respectively. Take generic choices so all eight original and reflected angles are distinct, regular, and their physical positions are distinct except for the required pairs over $b$ and its reflection. This needs avoidance of only finitely many angles at each choice. Use cyclic indices from 0 through 3. Then the increasing angular increments modulo $2\pi$ around this ordered four-step list sum to $4\pi$. With (4) of NRA52-3 on each edge put $\omega_i=-\delta_i$, so
\[
                          \prod_{i=0}^3\omega_i=1 .                  \tag{2}
\]

For $0\le a\le1$ define
\[
 K(a)=p\int_0^\infty e^{-p u} F_0(-a(e^u-1))\,du.
\]
Here $F_0(t)={}_2F_1(1/2,1/2;1;t)$ as in NAP36-2. This function of $a$ is continuous strictly decreasing from $K(0)=1$ to $K(1)>0$. In fact the Euler integral of $F_0(-v)$ is the average of $(1+s v)^{-1/2}$ against the positive density $1/(\pi\sqrt{s(1-s)})$ for $0<s<1$. The identity follows from the series and continuation. Strict decrease and positivity follow directly.

With $a=(1+d\Lambda)^{-1}$, choose $1<\Lambda<1/d$ satisfying
\[
                      \Lambda^{4p} K(a)=K(1-a).                    \tag{3}
\]
The difference is negative at 1 and positive at $1/d$. Set $A_0=1$ and take the other amplitudes so
\[
 A_0 K(a)=\omega_0 A_1\Lambda^{-p} K(1-a),\qquad
 A_i=\omega_i A_{i+1}\Lambda^{-p}\quad(i=1,2,3).                     \tag{4}
\]
Consistency follows from (2),(3). The four moduli are $1,\Lambda^{-3p},\Lambda^{-2p},\Lambda^{-p}$. Realize exactly these plus-profile amplitudes by NRA52-3, taking zero at the other angle over each of the two additional physical points. The minus profile on the four original windows is zero by reflection, while on the reflected windows the roles reverse.

## 2. Low successor identity

Suppose a low map $Y_1$ has
\[
                   Y_1(\alpha_i e^{-rz})
                       =\alpha_{i+1}e^{-r\Lambda z+O(r^2)}.          \tag{5}
\]
First test real $z>0$ and the exact scaled second parameter $\Lambda z$. The two angular rays are distinct and the Riemann comparison of NRA52-1 §1 applies to the actual solution **without imposing a root**. Its remote bounds on earlier radii follow from NRA52-3 (2); N420 is a kernel estimate independent of any roots. For the free edges $i=1,2,3$ the two physical centers are distinct, so both kernel integrals vanish in the scaled limit. We obtain
\[
                  z^{-p}(A_i+\delta_i\Lambda^{-p}A_{i+1}).
\]
For $i=0$, the physical charts after common translation and scaling are $z$ and $-d w$. In the first backward integral the parameter $1-\theta$ tends to $1+a(e^u-1)$, where $u$ is backwards log depth. In the second it tends to $1+(1-a)(e^u-1)$. The first trace and integral together have multiplier
\[
 1+\int_0^\infty e^{-pu}\frac{d}{du}F_0(-a(e^u-1))\,du=K(a)
\]
by integration by parts. The second multiplier is $K(1-a)$. This gives
\[
                    z^{-p}(A_0 K(a)+\delta_0\Lambda^{-p}A_1 K(1-a)).
\]
Both displayed values vanish by (4). The minus entry vanishes after normalization because both traces vanish. The plane and sine on these bounded arguments have negligible weighted modulus on this scale.

For the replacement (5) and complex $z$, the normalized functions on compact product neighborhoods in the two scaled half-planes are locally bounded. This follows from N420 and the remote estimates as in NRA52-1, using radial paths with the actual nearby terminal angles. Their angular separation is uniformly positive, and the remote factors and corner costs are uniformly bounded as in N424 §3 before multiplication by the scale. Thus normality, Cauchy and the one-variable identity theorem prove (1) for each low step, including the indicated perturbation. These tests are uniform for every fixed number of iterations, since (5) gives (5) with composed slopes along the word.

## 3. A genuine expanding annular low map with the prescribed angular jets

It is enough to construct a symmetric lift of the angular map in the coordinate $X=i e^{i\theta}$. Reflection becomes $\theta\mapsto-\theta$. On the specified finite set and its reflection prescribe the angular values in (5) modulo $2\pi$. There are no fixed points of reflection in this list. We construct an odd real analytic lift $H$ with
\[
 H'(\theta)\ge\Lambda,\quad H'(\theta_i)=\Lambda,\quad
       H(\theta+2\pi)=H(\theta)+2\pi N
\]
for an integer $N$. On $[0,\pi]$ order the representative nodes, start with $H(0)=0$, and prescribe their lifted values by adding integer multiples of $2\pi$ so that every consecutive increment is strictly larger than $\Lambda$ times the interval length. End at $H(\pi)=N\pi$ with the same strict property. Use an even nonnegative trigonometric polynomial $P$ vanishing exactly at the prescribed nodes and their reflections, for instance the product of $1-\cos(\theta-\theta_i)$ over the full list. We require
\[
                            H'=\Lambda+P R
\]
with $R$ a positive even trigonometric polynomial. The required integrals of $P R$ over the consecutive intervals are positive. First use a small common positive constant and continuous nonnegative bumps inside each interval, then reflect evenly. Approximate the resulting positive continuous function uniformly by polynomials in $\cos\theta$. Exact correction of the finitely many integral errors is possible with arbitrarily small uniform cost. Indeed polynomial approximations to one fixed bump per interval have an invertible moment matrix by proximity to a positive diagonal matrix; correct in their fixed span. Positivity persists. Integration and reflection give the desired $H$.

The map $Y_1=i\exp(iH(\theta))$ is holomorphic and nonvanishing on an annulus. Uniform Taylor expansion in the imaginary direction gives
\[
                -\log |Y_1(X)|\ge\lambda(-\log |X|)
\]
for some $1<\lambda<\Lambda$ on a sufficiently narrow inner collar. This also proves (5).

## 4. Second output at the actual logarithmic high price

We construct a second holomorphic map $Y_2(X)=\psi^{-1}(q(X))$ in a small disk around zero in the output coordinate. At the four windows require
\[
 hq(\alpha_i e^{-rz})=p T-p\log z-\tfrac12\log T+h C_i+o(1),
                          \qquad T=\log(1/r).                       \tag{6}
\]
An additive constant $2\pi i n$ on the right is harmless below. By NRA52-3 the weighted cosine at this high test has normalized limit $A_i z^{-p}$. The weighted plus plane has limit
\[
                   \gamma_i\sqrt{p/h}\,e^{h(b_i+C_i)} z^{-p},
                \qquad b_i=\psi(\alpha_i),\quad \gamma_i^2=-1 .
\]
The signs just specify square-root and cosine determinations. Pick $C_i$ so the latter coefficient is $-A_i$ for a choice of these signs. There are two cosine determinations on the exterior product; one may take the indicated one on each test window. Equivalently square the coefficient condition and then select the appropriate cosine sign. The weighted sine terms have normalized limit zero by their square-root exponential bound, and the minus plane decays there. As the minus cosine has zero profile, this proves (1) for both signs at the high test.

To implement (6), let
\[
 L_i(X)=\log\frac1{1-X/\alpha_i},\qquad
 q_0(X)=h^{-1}\sum_{i=0}^3\big(p L_i(X)-\tfrac12\log(2+L_i(X))\big).
\]
The analytic branches have bounded imaginary parts on the disk since $\Re L_i\ge-\log2$. Define
\[
 q(X)=q_0(X)-\overline{q_0(-\bar X)}+
                         R(X)+2\pi i n/h .
\]
The polynomial $R$ can have arbitrary prescribed values at the four angles while $R(-\bar X)=-\overline{R(X)}$, by ordinary interpolation at the eight nodes and symmetrization. Choose these constants to supply (6), absorbing the regular summands from the other angles. Take a large positive integer $n$ so $q$ has uniformly large positive imaginary part. This achieves (6) up to the harmless additive constant and keeps $q$ in the physical exterior, so $Y_2$ is holomorphic and uniformly small on the disk. On the chosen collar it is nonzero, expanding in depth by the same $\lambda$, and separated from $Y_1$. It is symmetric since $\psi$ and $q$ have the same reflection rule. Apart from the eight exceptional nodes it has ordinary interior values at the boundary. At those nodes it tends to the pole coordinate 0. By symmetry (1) holds also on the reflected cycle, with the two signs interchanged.

## 5. Limits of the countertest

This retains actual outgoing radiation and its conjugate, one unit plane, one physical chart, leading Riemann corrections on the low cycle, and both actual leading plane prices at the corresponding high successors. All four returning low windows are necessary for the unit product in this example, and every step has a strict expansion independent of scale. It defeats an argument that would eliminate all finite phase cycles solely by the limiting transfer equations on a forward orbit, even with the actual Helmholtz field tested at high and low successors.

It supplies only the normalized identities (1) at these windows. The auxiliary maps need not satisfy those identities at other angular inputs, for example at additional preimages of the windows. No attachment to two complete walls or their analytic correspondence, no exact zero, and no divergent pressure law are obtained. In particular the finitely many algebraic spikes here are compatible with rapidly decaying ordinary first-hit probabilities. This experiment is not evidence of a legal NO instance.