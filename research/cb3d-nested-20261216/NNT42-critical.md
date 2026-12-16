# NNT42-3. One-sign record limits, reflection separation and the critical pole profile

Use the second alternative of NNT42-1. For the reflection conclusion keep the symmetric normalized union there, or any reflection-invariant subcorrespondence satisfying the same proper finite degree hypotheses. This note extracts what the real-record comparison says about possible heights of order at most one. No angle on the prime-end circle is identified with a regular point of the physical continuum.

## Any positive record slope

Suppose the limsup in NNT42-2 (1) for $s$ is positive. At increasing records of $A(t)-pt$, $A(t)=\log s(t)$, with any fixed positive $p$ below this limsup, the quantities $\delta B'_+(-\delta)$ are bounded. Indeed all of NNT42-2 §§1–4 in the unbounded-derivative case use only $p>0$ in the real-price and summability estimates. The limiting domain in that case is the whole plane, where the nonconstant limit has both signs of its real part by applying Liouville to either $\exp Q$ or $\exp(-Q)$ if a sign were absent. The contradiction of the two growing disks still applies.

On the half-plane normalizations of NNT42-2 with these bounds, the same proof through §2 shows the following. At every fixed $v_0<1$ with $\mathscr R(v_0)>0$ center on the real extremum at that radius, taking subsequences as needed. Then all $d$ limiting functions coincide, and the common nonconstant $Q$ has
\[
       \Re(\epsilon Q)>0\quad\text{everywhere on }\Re u<1
\]
for the maximizing sign $\epsilon$. Otherwise both growing disks exist and the arbitrary-order comparison of NNT42-2 §§3–4 gives the same contradiction. This conclusion is valid also for any sequence of scales satisfying the upper ratio and past record bounds used in those sections for some fixed $p>0$.

Rotate $\phi$ so $\phi(-\bar a)=\overline{\phi(a)}$. This is possible since the involution is antiholomorphic fixing the pole. By exchange of the two actual entries and physical signed reflection, the retained joint correspondence obeys $q_j(-\bar a)=\{-\overline{q_j(a)}\}$ as a multiset. Consequently the angular distance of these maximizing centers $\vartheta_n$ to $\pi\mathbb Z$ divided by $\delta_n$ tends to infinity. Otherwise along a subsequence the point reflected from the center at $v_0$ lies at $v_0+i\tau_n$ in the scaled chart with $\tau_n$ bounded, since $\ell_n=\delta_n$ here. Its maximizing real sign is reversed, contradicting the locally uniform convergence of the whole multiset and the strict sign on the half-plane.

## The critical order

If $\limsup A(t)/t=1$, there is a sequence of actual scales, angles, signs and height normalizations for which all $d$ roots converge after scaling to **the same simple pole**:
\[
     \frac{\epsilon_n q_j(\psi(x_n e^{\delta_n u}))}{s_n'}
                \longrightarrow\frac1{1-u},\qquad
     |x_n|=e^{-\delta_n},\quad \delta_n\downarrow0,\quad
     \frac{\log s_n'}{\log(1/\delta_n)}\longrightarrow1                \tag{1}
\]
locally uniformly as a multiset in $\Re u<1$. This statement is an asymptotic profile only, with no through-extension to $u=1$.

First choose approximate supporting lines of slope one. For $\varepsilon_n\downarrow0$ choose $T_n$ large with $A(T_n)-T_n\ge-\varepsilon_n T_n/4$ and $\varepsilon_n T_n\to\infty$. Maximize
\[
       A(t)-t-\varepsilon_n|t-T_n|\qquad (t\ge t_0)
\]
at $t_n$. A maximum exists since the expression tends to minus infinity. Comparison with $T_n$ shows $t_n\to\infty$ and
\[
     A(t)-A(t_n)\le t-t_n+\varepsilon_n|t-t_n|
\]
for every $t$. In particular these are records with past slope $1-\varepsilon_n\ge1/2$ eventually. Taking $t=t_0$ shows $\liminf A(t_n)/t_n\ge1$, hence the ratios tend to one.

Use the half-plane normalization of NNT42-2 with $\delta_n=e^{-t_n}$, $\ell_n=\delta_n$ and $s_n=s(t_n)$. The height upper envelope now gives
\[
        |Q_j(u)|\le (1-\Re u)^{-1},\qquad
        0\le\mathscr R(v)\le(1-v)^{-1}.
\]
As before $\mathscr R$ is not identically zero. Write $P(v)=(1-v)\mathscr R(v)$. For any $v$ with $\mathscr R(v)>0$ recenter at a prescribed real maximizer and pass to a limit $Q^{(v)}$ as above, multiplying it by its maximizing sign. This holomorphic function has positive real part and $\Re Q^{(v)}(v)=\mathscr R(v)$. Harnack along the horizontal radius towards the left gives, for $v'<v$,
\[
 \mathscr R(v')\ge \Re Q^{(v)}(v')
            \ge\frac{1-v}{1-v'}\mathscr R(v).
\]
Thus $\mathscr R$ is positive everywhere by monotonicity and this inequality, and $P$ is nonincreasing. Let $\sigma=\lim_{v\to-\infty}P(v)\in(0,1]$.

Take $v_j\to-\infty$ and consider
\[
            G_j(u)=(1-v_j) Q^{(v_j)}(v_j+(1-v_j)u).
\]
On the half-plane $|G_j(u)|\le(1-\Re u)^{-1}$ and $\Re G_j(u)\le \sigma/(1-\Re u)$. At zero their real parts tend to $\sigma$. Pass to a normal limit $G$. The Harnack lower bound along the negative real ray equals that last upper bound there. This forces $G=\sigma/(1-u)$: after mapping to the disk by $z=u/(2-u)$, a positive harmonic function with center value $\sigma$ attains the sharp Harnack lower bound at a point of the negative radius. The Poisson kernel there has its unique minimum at the boundary point $1$, so the entire positive measure is $\sigma$ times that atom. Hence the real part is $\sigma\Re(1/(1-u))$. The possible imaginary constant vanishes by the upper bound on $|G|$ towards the left.

Finally take a diagonal sequence of actual maximizing centers converging on an increasing compact exhaustion to these scaled profiles. For fixed $v_j$ the new depth is $(1-v_j)e^{-t_n}$ and the new height normalization is $\sigma s_n/(1-v_j)$. Choose $n$ sufficiently large at each step that $\log(1-v_j)=o(t_n)$ on the diagonal, convergence holds on the prescribed compact set and the depths decrease. This gives (1). Reflection separation persists either by the same argument applied directly to (1) or by diagonal choice.

## Scope

Neither the positive-half-plane limit nor the simple pole in (1) is a physical example. The two-sign comparison needs distinct growing regions at the scale under study. In (1) the opposite pure exponent decreases on the entire limiting half-plane. Controlling the actual subleading cosine and sine fields there, or ruling out this regime by a different argument, remains necessary. The bounded and subpower height cases and the accumulating-tie alternative are also untouched.
