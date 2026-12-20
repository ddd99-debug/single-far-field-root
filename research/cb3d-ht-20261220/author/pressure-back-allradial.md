# Large local fields for arbitrary common-center radial pairs

Author extension by ht-pressure. This note combines the displacement idea of [review-proposal.md](review-proposal.md) with the local spectral cutoff and radial transport in [pressure-back-amplitude.md](pressure-back-amplitude.md) and the disjoint sections of [roots-stack.md](roots-stack.md). It uses only §§1–5 of review-proposal.md. In particular the volume exclusion and the later iterations of that manuscript need not be assumed. We give the required changes below, including how the two labels are dispensed with, how the direction of the free cone is treated and how to avoid all global radius losses.

## 1. Local and global statements

Assume the exact experiment and hypotheses of §1 of review-proposal.md: two distinct legal smooth three-dimensional Dirichlet materials given by positive radial functions about a common point, the sole prescribed coefficient-one plane and full equality of their actual complex far fields. No rotation, reflection or crossing is required. The conclusion includes strict nesting. Normalize lengths by multiplying by $k$, the common center to zero and the plane to $e^{iz}$. Use $a,b$ for the radii, $b_*=\max(a,b)$, $a_*=\min(a,b)$, $W=\max(b_*-a_*)$. Then $W>\pi$ by §3 of that manuscript. Write
\[
        R=(1-\pi^2/W^2)^{-1},\qquad X=R^{1/2}.
\]
Choose any $0<\eta<1/20$ and $\sigma=\eta/10$. For $s\ge c_0 X$, with $c_0$ a sufficiently small numerical constant, call $(s,\nu)$ eligible if a nonzero $H^1$ function is supported up to null sets on
\[
              \{b_*\ge s,\quad s|\omega-\nu|\le H\},\qquad
                     H=X^{1/2-\sigma},
\]
with Rayleigh quotient at most $X^{-1+4\sigma}$ in the metric at radius $s$. Choose any $\omega_\dagger$ with $|\omega_\dagger+e_3|=3X^{-.30}$, and put
\[
 \begin{split}
      u(\omega)&=|\omega+e_3|,\qquad v(\omega)=|\omega-\omega_\dagger|,\\
      \mathcal H(x)&=(c|x|-x_3)_+e^{-v(x/|x|)}
                      \quad(x\ne0),\qquad\mathcal H(0)=0 ,
                         \quad -.4\le c\le.4 .
 \end{split}
\]
Let $x_*=S\omega_0$ be any point maximizing $\mathcal H(s\nu)$ over eligible pairs. We prove that for **every fixed $P\ge1$** and all sufficiently large $R$, uniformly in $c,\omega_\dagger$ and this maximizer,
\[
 \exists\,D\in\{A,B\},\ x\in G_D:\qquad
                   |U_D(x)|>(R+|x-x_*|)^P .                        \tag{Z1}
\]
In particular, for every fixed $p>0$, on any sequence of such matches with $W\to\pi$ from above,
\[
 R^{-p}\sup_{D\in\{A_{\rm phys},B_{\rm phys}\},\,y\in\mathbb R^3}
       \left(k^3\int_{B_{1/k}(y)\cap G_D}|U_D(x)|^2\,dx\right)^{1/2}
                           \longrightarrow\infty .                \tag{Z2}
\]
For a half-turn pair either material gives the same supremum. The result does not supply an upper bound for these local amplitudes.

## 2. Input from the true experiment

Use §§2–5 of review-proposal.md with their $R$ as here and their parameter $X=R^{1/2}$. The scale condition (11) holds because $\mathcal V_*\ge c'R$ and $X^{3/4}=R^{3/8}$. Take $w$ to be the sum of the two actual room fields $U_A$ on $B\setminus\bar A$ and $U_B$ on $A\setminus\bar B$, extended by zero. The cited local finite-order argument excludes nonregular contacts for distinct common-center graphs. The room source relation, Kato estimates and outgoing representation are exactly (Y3)–(Y4) of pressure-back-amplitude.md with $w$ in place of $w^\#$, provided we assume the contrary of (Z1) and replace the polynomial bound by $(X+|x-x_*|)^{2P}$. This follows from
$R+|x-x_*|\le(X+|x-x_*|)^2$. Each ray still carries at most one interval of length at most $W\le4$ for $X$ large, with upper conormal $-\beta$ in $(\Delta+1)w$. The two labels are never added on overlapping open sets.

By (12) and (14) there, $N=\int r|w|^2\,dx$ has a fixed fraction in
$\{r\ge 10c_0X,\ u(\omega)\le C/\sqrt X\}$, and
\[
         \int_{r\ge10c_0X} r|\nabla_\omega w|^2\,dr\,d\omega
                                               \le C N/X .
\]
Thus the selection proof of (Y6), replacing the scale $R$ in that proof by $X$, gives
\[
                 1.4 S\ge H_*=\mathcal H(x_*)\ge 5c_0 X .
\]
The displaced angular factor at the initial selection is still $1-o(1)$. In every cutoff energy identity in pressure-back-amplitude.md, the radial subtraction in the interval inequality remains the true $\lambda_0=1-1/R$ and the term on the right is $R^{-1}\le X^{-1}$. The first-sine estimates use $W-\pi=O(R^{-1})=O(X^{-1})$. These observations justify using $X$ for all the large scales in that manuscript while retaining the actual Dirichlet frequency and radial intervals.

## 3. Modified direction and transfer

We list the details where the height or symmetry entered that proof.

* The fixed cone inequality (Y5) persists for the new height. For $x=r\omega$ write $\Pi_\omega$ for orthogonal projection onto $\omega^\perp$. Where $v\ne0$ its directional derivative along $-e_3$ is
\[
       -\frac{\Pi_\omega\omega_\dagger\cdot\Pi_\omega(-e_3)}{r v}
                       \le \frac{3X^{-.30}}{r}.
\]
Indeed subtract $\Pi_\omega\omega_\dagger$ from the second factor and use $|\Pi_\omega\omega_\dagger|\le v$. Changing the direction by $4\delta_0$ costs at most $4\delta_0/r$. Since $(cr-z)_+\le1.4r$ and the derivative of $cr-z$ in this cone is at least $.6-4\delta_0$, the height increases at a fixed positive rate for sufficiently small $\delta_0$ and sufficiently large $X$. Integrate along a line using Lipschitz continuity, with derivative zero for the distance factor on any interval where it is identically zero. The global Lipschitz constant is uniform.
* Consequently (Y7)–(Y10) hold with scale $X$ as explained above. In particular the Fourier cutoff argument uses polynomial growth in $X+$ distance from this specific $x_*$, not any bound on the housing. The nearly full angular disk of §2.2 there has physical radius a fixed multiple of $D_0=X^{1/2-3\sigma}$, lies within $C H$ of the maximizer on the sphere of radius $S$, and misses $\{b_*\ge S\}$ on a fraction smaller than every fixed inverse power of $X$.
* For $u_0=u(\omega_0)\ge X^{-.30}$, the proof of §6 of pressure-back-amplitude.md applies without a symmetry assumption. Indeed if $c-\omega_{0,3}\ge X^{-1/2+\eta}$ then $\mathcal H(\omega)\ge c'X^{-1/2+\eta}$ on the $C\sqrt X$ patch at $S$, and the narrow-cone argument uses only homogeneity and the uniform Lipschitz constant. Use $T=X^{1-\eta}$, so that the radial cutoff scale times the frequency separation is $T X^{-1+2\eta}=X^\eta$. On occupied directions $T u^2\gtrsim X^{.40-\eta}$. Formula (Y16) with gain $X^{-\eta/3}$, tested by $\zeta^2\bar P_j$, therefore forces rapid decay of the room norm on all fixed enlarged disks and radial windows, as at the end of that section. Here and in the next case the signed extraction and the bounded angular chord integral (Y18) are performed with the combined room field. The comparison never uses which label occupies a ray. In particular the growth assumption is used only for the polynomial costs in the local disks and the far test.
  
  One can omit the signed oblique comparison (Y12)–(Y14a) for this contradiction. The local norm just obtained is rapid throughout $B_{C H}(x_*)$ with any fixed enlargement, by $H<\sqrt X$ and $dx=X(r/S)^2 dr\,dQ$ there. Equations (Y3)–(Y4) give rapid pressure variation on this ball by a polynomial unit cover. Yet the three-dimensional compact test (Y11), supported in the nearly full disk just below the winning radius, has modulus $1+o(1)$. By (Y10) it can receive contributions only from this ball for fixed sufficiently large $C$, at a rapid error. Its averaged Newton kernel is bounded by $C/D_0$ by scaling. This is impossible.
* For $u_0<X^{-.30}$ use $T=X^{.56}$ and the whole proof of §§5.1–5.2 of pressure-back-amplitude.md **up to** the choice of terminal square, with the following substitution. In the square argument $n=m_j$ and $m'=m_{j+2}$ are now the full radial norms. No label selection is needed. Their two-cutoff ratio derivative holds because the combined field still has a single occupied radial interval. Estimate (Y21) already concerns these full norms. Thus its exceptional set bounds the corresponding set in the horizontal and vertical line proof directly. The propagation rule from (Y22) uses no disjointness after this change, and keeps the threshold positive through $o(T)$ adjacent squares.
  
  For the terminal step replace motion to the pole by motion toward $\omega_\dagger$. Indeed $v(\omega_0)\ge2X^{-.30}$, so the remaining distance is much larger than $T/S$ by $S\gtrsim X$. For each fixed $K_j$ move on the short meridian toward $\omega_\dagger$ to decrease $v$ by $K_j T/S$, using $O(1+T/\sqrt X)=o(T)$ squares. The path with fixed margins lies in $S|\omega-\omega_0|\le C_2T$ and $u(\omega)\le C_2X^{-.30}$. The change in $\omega_3$ along it is at most $O(X^{-.30})$ times the angular path length, since the spherical gradient of $\omega_3$ has modulus $\sin\theta$. The factor $c-\omega_3$ remains at least $.5$ there. Hence the gain in $\mathcal H(S\omega)$ is at least $c' K_j T-O(\sqrt X)$ throughout the terminal square; this follows by expanding $e^{-v}$ or the mean value theorem at these small distances. With $K_j$ sufficiently large the entire terminal window $|r-S|\le(j+3)T$ has height at least $H_*+T$. The negligible-pressure estimate (Y8), including the room norm, contradicts propagation to this square. This replaces the pole disjointness step, including in a strictly nested room. The final small-supremum contraction of §5.2 now gives rapid local decay. The axial return test of §5.3, unchanged because of the fixed-cone estimate, rules out this case.

We have proved, under the contrary of (Z1), that every remaining maximizing point satisfies
\[
                       0<c-\omega_{0,3}<X^{-1/2+\eta}.             \tag{Z3}
\]

## 4. Disjoint sections at separated depths

For completeness apply §§2–3 of roots-stack.md to this same support. They require only the preceding nearly full disk, (Z3), homogeneity and the local fixed-cone test. Take its center $\xi$ and $m=\lfloor X^{.2}\rfloor$ samples $x_j=(S-jA H)\xi$, with fixed large $A$. Uniformly $S-jA H\sim S$ and
\[
   \mathcal H(x_j)\ge H_*-C H,\qquad |x_j-x_*|\le C X^2,
\]
since $\mathcal H(\xi)\le C X^{-1/2+\eta}$ and $m X^{-1/2+\eta}=o(1)$. The constant in the first bound can be fixed before taking $A$ large. Use (Y10) with $P$ there the identity, $\lambda=-e_3$, $T=D_0$ and a small fixed nonnegative bump of integral one. The measurement on the actual material has modulus $1+o(1)$ by the near-full angular disk. Hence $|\beta|$ in each ball of radius $C_3H$ about $x_j$ cannot be rapid, uniformly, since the averaged kernel is bounded by $C/D_0$. Choose $A>4(C_3+4)$.

For each $j$ at some radius $r_j$ within $(C_3+4)H$ of $S-jA H$ the room section inside that enlarged ball has physical spherical area at least $X^{1-4\sigma}$. Indeed otherwise the two-dimensional small-support Poincaré estimate (Q7) in roots-stack.md and the local energy identity give squared mass contraction $C_n X^{1-4\sigma}/H^2=C_n X^{-2\sigma}$ in each of any fixed number of nested steps through a margin $H$. The initial norm is polynomial by the assumed growth at $x_*$. This would give rapid pressure variation by (Y4), impossible. The slice sets transported by their angular variables to radius $S$ are disjoint since the $r_j$ differ by more than four and the whole room uses at most one interval of length at most four per ray. Each has area at least $X^{1-4\sigma}/2$ there and all lie in a disk of radius $C H$ about $\xi$ at $S$. Thus
\[
                 \lfloor X^{.2}\rfloor X^{1-4\sigma}\le C H^2
                                             =C X^{1-2\sigma},
\]
impossible. This proves (Z1). The zero-extended squared modulus of each actual total lifted by $e^{\sqrt2 t}$ is subharmonic in four dimensions, as in §7 of pressure-back-amplitude.md. The unit-ball mean inequality at the point of failure and any $P>p$ give (Z2).

The remaining case is genuine superpolynomial growth of the actual fields in the stated sense, including possible concentration near the supporting points. This is not excluded by finiteness of the field on each separate geometry. No conclusion for arbitrary topologies follows from the common-center radial restriction alone.

## 5. Where the argument still uses local growth

The size-free conclusion (Z1) forces a quantitative cost near the chosen point, even though it does not specify a fixed distance to that point. For example, for every fixed $\delta>0,p>0$ the unit-ball bound in (Z2) already holds with the supremum restricted, in normalized coordinates, to
\[
                             |y-x_*|\le N^\delta .
\]
To verify this, first $\|w\|_2^2\le C N$ by the radial argument in §4 of review-proposal.md. The actual $w$ vanishes on its room boundaries, and the zero-extended $|w|^2$ satisfies $\Delta |w|^2\ge-2|w|^2$ exactly as for the total in §7 of pressure-back-amplitude.md; at edges use fixed-geometry bounded first derivatives and tube excision. Hence its supremum is at most $C\sqrt N$ for $|w|$. For the common exterior, by (12) of review-proposal.md,
\[
    \int_{\rm room}r^{-1}\,dx
      \le 4\int b_*\,d\omega
      \le C\left(\int(1-\omega_3)b_*^3\,d\omega\right)^{1/3}
            \left(\int(1-\omega_3)^{-1/2}\,d\omega\right)^{2/3}
      \le C N^{1/3}.
\]
The Kato inequality with a cutoff equal to one through the support then bounds the total variation of the conormal by $C N^{2/3}$. The singular part of its single layer is bounded by $C\sqrt N$ by (Y4), and the rest by variation. Thus both true totals are bounded by $C(1+N)^{2/3}$ globally. This estimate also follows from the proof of (20) in review-proposal.md before using its growth hypothesis. Apply (Z1) with $P>\max(p,2/(3\delta))$; $N\to\infty$ by (12) and the scale lower bound there. The failure point is within $N^\delta$ of the support for large $R$. The unit-ball mean bound uses this point as its center. This places the large amplitude at subpower distance in the weighted volume but does not assume a fixed neighborhood.

Two attempted removals of the growth premise from the contradiction are inconclusive:

* A fixed Fourier cutoff in the oscillatory test gives all inverse powers of the test width. Pairing the discarded Schwartz tail directly with the true field still costs a weighted local norm. For instance the resulting estimate has the form $C_{j,P}X^{-j}\sup_x |F^s(x)|(X+|x-x_*|)^{-P}$, with the supremum over the entire weighted product. Choosing arbitrarily high fixed $j$ does not control it on a sequence with growth beyond every fixed power. Absolute values of the unfiltered far kernel only give a $D^{-1}$ factor at source distance $D$; a small fixed inverse power of $X$ does not make its three-dimensional shell sums converge. This is why the exact Fourier cutoff was used.
* Normalizing the fields by a large weighted norm restores that step but changes the signal in every stacked material ball from modulus one to the reciprocal norm. The local Rayleigh contraction proves rapid decay in $X$ in those normalized units. It need not be smaller than the reciprocal signal. The disjoint-section contradiction requires the original absolute unit value, so the homogeneous normalization does not close the proof.

These observations concern the method, not constructions of large-amplitude matched obstacles.
