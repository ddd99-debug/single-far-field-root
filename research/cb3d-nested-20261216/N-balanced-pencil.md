# N266. Alternating translations in a balanced diagram and a clock test for rank loss

Consider (1) of NSC22-01 with the actual regular chart and terminal assumptions, on a finite connected bipartite **unmarked** diagram with $n$ vertices. Assume balance: one can multiply the vertex inputs and their memories by vertex constants and the edge equations by edge constants so each edge has the form
\[
        F_i-F_j+M_i(x_i,x_j)-M_j(x_j,x_i)+H_{ij}(x_i,x_j)=0.            \tag{1}
\]
In particular the obstruction to balance is the nonsingular scalar closure already treated in N258. Both entries are retained. All cycle assertions below can use any fixed fundamental cycle basis. Let $\sigma_i$ equal $+1$ on one color and $-1$ on the other. Set
\[
    J_i(t)=\int_{T_i}^t V(x_i-b)\,db,\qquad
    V(r)=(k^2+r^{-2})/4,\qquad H(r)=(r^{-1}-k^2r)/4.
\]
Thus $J_i(t)=H(x_i-t)-H(x_i-T_i)$. Form the scalar matrix $A$ with $n$ columns by
\[
                   (Av)_C=\sum_{i\to j\ {\rm on}\ C}
                                  H(x_i-x_j)(v_i+v_j).                 \tag{2}
\]
There is no repeated-incidence sign in this formula after (1); walk orientation is used. In particular $A\sigma=0$. Suppose that $A$ has rank $n-1$ on the germ. This is a substantive, coordinate-only assumption.

Write $F=F_1$ and use the admissible controls and Lie space of N161 and N258. Say that there is a free variation if some **control**, not just a bracket, fixes every $x_i$ and moves $F$. Then the following hold.

1. With a free variation, any two proportional coordinate rows on the Lie space satisfy
\[
                      \sigma_i x_i-\sigma_j x_j=\mathrm{constant}.     \tag{3}
\]
No terminal boundedness of the memories is needed here. In fact any differentiated coordinate identity in the calculus must admit the alternating infinitesimal translation $\sigma$ at the level of its first differential.
2. Without requiring a free variation, there is an explicit two-entry matrix $C$ on the current states, obtained below, of rank at most $n-1$. If its rank is at most $n-2$ as germs, all states converge at almost every specified terminal and proportional rows on the Lie space give through-analytic coordinate relations as in N258.
3. If its rank is $n-1$ and no free variation exists, genuine terminal nonextension forces
\[
                        \int |F|^2\,dT=+\infty,\qquad
                  dT=\sum_i d[\Re x_i]                               \tag{4}
\]
almost surely on the specified events. On such paths, asymptotically all this quadratic weight is on velocities close to the alternating direction, in the following precise sense. Use $v$ for the coordinate velocity vector in a conformal parameter, normalized by $\sum|v_i|^2=1$. From a fixed restart take the first time the integral in (4) reaches $R$. On the event in (4), up to that time
\[
              \frac1R\int |F|^2\operatorname{dist}(v,\mathbb C\sigma)^2
                       \,dT\longrightarrow 0                         \tag{5}
\]
in probability. This is an energy test, not a derivative limit along all paths.

## The cycle matrix

Eliminate $F_i=F+h_i$ by the edges of a fixed tree, $h_i$ affine in the memories independent of $F$. For a normalized compact terminal chart take the Bergman norms used in N161 on slightly larger evaluation polydisks and their finite sum $\|M\|$. In particular $|h_i|\le C_0(1+\|M\|)$. Differentiate the cycle sum of (1) leaving $dF_i$ free; their contributions telescope. Each memory contributes its two frozen evaluation derivatives, and at its first coordinate the source term $J_i(x_j)(F+h_i)\,dx_i$. The terms involving $F$ sum to (2) times $F$, since the terms at $T_i$ telescope. Thus, for each of the two rows,
\[
                (F^\ell A+B^\ell)v=0,\qquad \ell=1,2.                \tag{6}
\]
Here $B^\ell$ contains all remaining terms just listed including the $h_i$ terms and the derivatives of $H_{ij}$. It is independent of $F$ at fixed positions and memories and satisfies $|B^\ell|\le C_1(1+\|M\|)$ by interior estimates. Use $C$ for the vertical stack of the two matrices in (6). The actual velocity gives its nonzero kernel vector. Identities are on the true simultaneous analytic germ.

## A vertical orbit

Let $L$ be a genuine free variation, and choose a control $D$ with $Dx_1=\sigma_1$. In choosing the local flow of $L$ one can set the vanishing coordinate coefficients to zero identically, and use $L F_i=LF$ for all $i$: these are identities on the germ and hence in the differentiated calculus. More explicitly select the normalized control in the kernel with the coordinate rows set equal to zero. All positions and all memories remain fixed on its ambient holomorphic flow. On that flow every control identity continues by Taylor expansion using successive $L$ derivatives. Choose one entry $f=F^\ell$ moving nontrivially, and use it as parameter. $A,B^\ell$ are constant on this orbit.


The vector $v_i=Dx_i$ on this orbit solves $(fA+B^\ell)v=0$ and $v_1=\sigma_1$. The $n-1$ columns other than the first of $A$ have rank $n-1$. A corresponding minor of these columns in the pencil has leading degree $n-1$ with nonzero leading coefficient. The normalized vector is rational in $f$, with limit $\sigma$ at infinity by solving just those rows. No assertion that the actual flow reaches an infinite field is needed.

If two coordinate rows are proportional on the Lie space, $Lv_i/v_i=Lv_j/v_j$ as germs since $[L,D]x_i=L v_i$ and $[L,D]x_j=L v_j$. All higher $L$ derivatives of the vanishing derivative of $v_i/v_j$ vanish too. Thus $v_i/v_j$ is constant on the local orbit and equals $\sigma_i/\sigma_j$ by the rational limit. From every generic state this holds. Proportionality on the controls and the actual velocity give (3). For a coordinate-only identity its differential on $v$ similarly vanishes along the orbit with unchanged coefficients, proving the last assertion of part 1.

A refinement: either the velocity is exactly alternating, or **the free curve of values of $F$ at a fixed generic state lies in an affine line**. Indeed where $Av\ne0$, the other entry of $F$ is rational in the chosen moving one by (6). The same is true in every generic linear coordinate frame on the entries since (6) holds for any constant scalar projection. At that ordinary state write $F=(f,R(f))$. A generic combination $a f+b R(f)$ has a rational inverse to $f$, hence degree one. Any finite pole of $R$ would give an additional pole besides infinity for generic $a,b$; any polynomial degree greater than one also violates degree one. If $Av\equiv0$ on the orbit the normalized vector is $\sigma$. The same minor shows uniqueness of the normalized coordinate velocity at a generic orbit point.


## Finite-clock bound

The nonzero coordinate minor in (2) has a nonzero limit almost surely by point polarity after clearing denominators. Its entries involve only the convergent coordinates and are regular on the prescribed terminal charts. Near each such end, with a finite path-dependent bound,
\[
     \operatorname{dist}(w,\mathbb C\sigma)\le C_2|Aw|.
\]
If $C$ has rank at most $n-2$, take a unit vector in its kernel perpendicular to $\sigma$ for the Hermitian norm. Equation (6) implies $|F|\le C_3(1+\|M\|)$. No holomorphic choice of this vector is needed. The memories are stochastic integrals with coefficient bounded by a constant times $1+\|M\|$ relative to the finite clock $T$; holomorphic composition introduces no drift. Localize on smaller charts, a fixed lower bound on the minor and a fixed upper clock bound. Stop at norm $N$, use the stopped square isometry and Doob inequality on sufficiently short clock intervals, absorb the supremum norm term and iterate finitely many times. Letting $N$ grow gives a.s. boundedness and finite quadratic norm on these localized intervals. Countably many late restarts suffice.

Thus the memories converge and $F$ is bounded, hence also converges by its scalar holomorphic Brownian clocks. The pivot and ODE argument of N258 §3 now applies unchanged. This proves part 2. More generally if (4) fails, the same stopped estimate yields convergent memories with $|F|$ an additional integrable-in-square coefficient, stopping also on its integrated square. To conclude convergence of $F$ itself in this case needs care.


Use the countable calculus **rational in the current variables and memory evaluations** throughout, allowing the fixed analytic geometric data and their evaluation derivatives. It is closed under the required derivatives by the memory equations. In this calculus no free variation implies that both components of $F$ are algebraic over the field of the remaining germ expressions. Indeed over the field generated along the actual germ by positions, geometric expressions and memory evaluations without $F$, a transcendental extension generated by the two components admits a nonzero derivation killing the smaller field. Choose a transcendence basis from the components and differentiate in one such element, extending uniquely across the algebraic remainder in characteristic zero. Its values give a free variation since all identities differentiate to zero, positions and memories are fixed, and tree and edge equations are preserved.

The polynomial relations so obtained have coefficients in the countable calculus. When memories converge, every denominator and nonzero leading coefficient has a finite nonzero limit almost surely by the pivot argument. The polynomial root bound gives bounded $F$, and thus convergence. With rank $n-1$ and no free variation the velocity system has just one direction since the kernel of (6) is a line and the actual velocity has nonzero projection. The holomorphic ODE of N161 §2 continues the states through the terminal, a contradiction. This proves (4).


For (5), up to the first time $\int |F|^2dT$ reaches $R$, the same isometry estimate gives
\[
                   \mathbb E\sup\|M\|^2\le C(1+R)
\]
on the localized stopped process with bounded initial norms and bounded total coordinate clock. On (4), the stopping times tend to the end since the input is regular on earlier compact intervals. Therefore $R^{-1}\int(1+\|M\|^2)dT\to0$ in probability on that event: the initial part up to any fixed earlier integrated threshold has a finite integral there, and the remaining clock tends to zero as this earlier threshold grows while the normalized supremum is tight. Intersect with the paths staying within the localization and remove it by increasing bounds. Since (6) gives $|F|\operatorname{dist}(v,\mathbb C\sigma)\le C_4(1+\|M\|)$ near the end, (5) follows.

These statements do not presume that every dense incidence pattern has the rank in (2). Nor does (5) identify a physical planar wall. If an **adjacent** pair obeys (3), the corresponding zero graph has constant $x_i+x_j$, excluded for a branch continuing to the actual complete analytic outer oval. For a nonadjacent pair the same relation is not a zero edge. The graph estimate of N258 still needs separation or another argument there. No full-shell conclusion follows.
