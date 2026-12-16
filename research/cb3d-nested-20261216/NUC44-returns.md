# NUC44-8. Exact multiplicative returns forced by arbitrary switching

Use the sector extracted in NUC44-4. On a smaller infinite sector about $(0,\infty)$ there is the following structure.

* The limiting marked positions $t_i(w)$ are single valued holomorphic. There is a bounded holomorphic $J_0(w)$, a holomorphic primitive $\Lambda'=\lambda$ with $|\Lambda(w)|\lesssim |w|^{-2}$, and constants $(A_i,C_i)$ locally finite in $\mathbb C^2$, such that
\[
               j(t_i(w))=J_0(w)+w(A_i+C_i\Lambda(w)).              \tag{1}
\]
* For every $\epsilon>0$ there exists $\rho$ with $|\rho|\ge 2$, $|\arg\rho|<\epsilon$, giving the **exact identities**
\[
       G(\rho w)=G(w),\qquad J_0(\rho w)=J_0(w),\qquad
                    \Lambda(\rho w)=\rho^{-2}\Lambda(w)            \tag{2}
\]
on the overlapping sector. Infinitely many pairs of the limiting actual roots satisfy
\[
    t_i(w)=t_j(\rho w),\qquad A_i=\rho A_j,\qquad C_i=\rho^{-1} C_j .
                                                                    \tag{3}
\]
Here $\rho$ may depend on $\epsilon$ and is not assumed real. The angular width of the smaller sector in the first assertion is fixed in advance. All scaling identities concern limiting holomorphic functions on that sector, **not** an assumed symmetry of the physical walls.

## 1. Single-valued positions on the sector

Take a sector about the positive ray where every point has a local reference projection as in NUC44-4 §4. We use ordinary inverse germs at a fixed regular base point and their continuations. NUC44-4 §§2–3 show that every germ can be carried along finite chains of ordinary charts and reaches every exceptional point of the chain with finite power ramification in the ordinary test region. In that argument the preliminary hypothesis of a finite fiber in §3 is used only **after** the removals at the exceptional point. The exclusion of a logarithmic term and of a pole of the test argument there is unconditional.

First suppose some pair has nonzero constant $C$ in NUC44-4 (3). Its continuation to any point and $(J/w)'=C\lambda$ show $\lambda$ has no poles. Indeed locally $J/w$ extends after a power parameter as a finite function, and a pole of its single-valued derivative would give a logarithm or a negative power term. Thus one can choose a single primitive $\Lambda$ on the simply connected sector. The case in which every pair has $C=0$ can provisionally use the simpler difference formula $J=w A$ throughout this section and the next, omitting all terms involving $\Lambda$.

Along ordinary continuation the differences of any two $j_i=j(t_i)$ have the form $w(A+C\Lambda)$ with **the same constants**. Therefore returning on a loop changes the $j_i$ by a common translation $\Delta(w)$ of this form. To see this for repetitions, transport any two of the successive returned germs around that loop, using ordinary detours at exceptional points if needed. The difference is prescribed on the whole sector since the primitive is single valued. Each traversal therefore gives the same increment. Equivalently continue the initial and the once-returned germ together; since their difference is a single-valued function, the latter continues with precisely that difference on every successive turn. The $j$-projection of a continued inverse over a prescribed regular path is uniquely determined by the initial germ. Chains can be chosen avoiding the discrete zeros of $P$ and the finitely many reference ramification loci of the chain, where the chosen references are regular. Extra critical points of $j^{-1}$ are harmless: formula (5) of NUC44-4 already gives the holomorphic $j$-projection there. For general loops the same argument applies to the small detours representing any local monodromy.

Any nonzero $\Delta$ is nonconstant by NUC44-7 §3. The five-consecutive-index overlap argument there and in NUC44-4 §3 therefore excludes such a translation by choosing a chart with $G$ locally injective and $\Delta,\Delta'$ nonzero. All $j_i$ descend. Two inverse returns with the same $j_i$ and equal profiles must agree by the rational deck obstruction, including their common mark by the nonzero entire half-sum. At exceptional points the finite power extensions therefore descend to ordinary holomorphic positions. This proves single-valuedness and (1) initially with a fixed reference in place of $J_0$ and arbitrary primitive in the nonzero-$C$ case. All limiting germs arise this way by reverse transport on a finite chain. Their coefficient set is locally finite by NUC44-7.

## 2. Scale bounds and centering of the constants

Throughout the proof every sequence of positive translates $G(r_\ell s)$ has a subsequence tending holomorphically on compacta to a nonconstant map not confined to an affine line. Nonconstancy is NUC44-4 §1. To see the affine assertion choose a compact opposite position at $s=1$. On a small $s$ disk it stays in a slightly enlarged compact neighborhood uniformly on a subsequence: use a disk of the limiting test point on whose boundary $\Gamma_i$ avoids the limiting profile value, then the uniform bounds and continuity of $G(r_\ell s)$ on compacta. The chosen position is a single-valued holomorphic graph there by §1. Extract its limit. It cannot be constant, so the two-plane comparison for its profile excludes an affine limiting map. This proof also gives a fixed relative disk size and a fixed enlarged compact $Q$ on which the two compact positions available at each positive real $r$ remain compact, uniformly over $r$. One may start with the compact set of NUC44-4 and enlarge to $Q$ once, using a contradiction sequence and the same local argument for both positions.

Under the change $w=r s$, use $n_r(s)=n(rs)/r$, $G_r(s)=G(rs)$ and $U_r(s)=U(rs)/r$. Then $P_r=P(rs)$, $D_{0,r}=rD_0(rs)$ and $\lambda_r(s)=r^3\lambda(rs)$. The corresponding subsequential limits have $P_{\rm lim}$ not identically zero by the affine assertion. In the nonzero-$C$ case $\lambda_r$ is uniformly bounded on compact subdisks of the sector: pass to a limit on a surrounding circle avoiding zeros of $P_{\rm lim}$ using the formula for $\lambda$ in NUC44-7 §2, then use holomorphicity and the maximum principle inside. It follows that $|\lambda(w)|\lesssim |w|^{-3}$ on a slightly smaller sector. Choose
\[
                   \Lambda(w)=-\int_w^\infty \lambda(z)\,dz .
\]
The integral may run along any ray in this sector since the connecting large arcs contribute $o(1)$. In particular $|\Lambda(w)|\lesssim |w|^{-2}$ and its translates $r^2\Lambda(rs)$ have nonconstant subsequential limits: their derivatives converge off the isolated exceptional set to the scaled formula for $\lambda_{\rm lim}$, which cannot vanish identically by the affine assertion.

For any two positions both in $Q$ at positive $w$, boundedness of $K_i$ on those tests and $|U(w)|\lesssim w$ imply
\[
               |C_i-C_j|\lesssim w,\qquad |A_i-A_j|\lesssim 1/w .    \tag{4}
\]
Indeed the first is the determinant formula for $C$ in NUC44-4 and the second follows by subtracting (1), with the bound on $\Lambda$ just proved or with its term absent. Choose a geometric grid in $w$ with ratio sufficiently close to one so the compact positions at one grid point stay in $Q$ at the next. Compare a selected compact position at each grid point to the next one via (4). The $C$ values have a finite limit $C_-$ towards zero and the $A$ values a finite limit $A_+$ towards infinity by summing the geometric bounds. Subtract these limits from the respective coefficients and absorb the corresponding common functions into $J_0$. For any position in $Q$ at any positive $w$, comparison to a nearby selected grid position and summation give
\[
                    |C_i|\lesssim w,\qquad |A_i|\lesssim 1/w.       \tag{5}
\]
If originally every pair had $C=0$, the centered $C_i$ now vanish. At large $w$ the chosen two compact positions would then have $(A_i,C_i)$ tending to zero. Local finiteness forces both coefficients zero on both positions for all sufficiently large $w$, impossible by the rational deck obstruction. Thus this omitted case cannot occur. Finally $J_0$ is bounded on a slightly smaller sector by using the positions staying in $Q$ on fixed relative disks, (5) at their positive centers and (1).

## 3. Coefficients must occur at every large geometric size

There are constants $c,C>0$ such that at every sufficiently small $r>0$ one finds a genuine limiting inverse germ with
\[
                  c/r\le |A_i|\le C/r,\qquad |C_i|\le C r.          \tag{6}
\]
Suppose otherwise. In view of (5) we could choose $r_\ell\downarrow0$ such that all positions in the original compact test set at positive $w=r_\ell s$ with $1/\ell\le s\le\ell$ have $r_\ell |A_i|<1/\ell$. Indeed if this failed, taking any fixed window and fixed positive lower bound giving an occurrence at all sufficiently small scales, (5) would give (6).

Take the above normal limits of $G_{r_\ell},n_{r_\ell}, r_\ell^2\Lambda(r_\ell s)$ and $J_0(r_\ell s)$, denoting limits with tildes. By the compact-pair property, at each $s_m=2^{-m}$ there are two distinct limiting inverse germs in the new scale, with
\[
 j(\widetilde t_i(s))=\widetilde J_0(s)+s\,\widetilde C_i\,
                            \widetilde\Lambda(s),\qquad
                       |\widetilde C_i|\lesssim s_m.               \tag{7}
\]
For details, for each fixed $m$ and every large $\ell$ choose the two compact positions there and take subsequences on their buffered relative disks. Their scaled $A$ coefficients vanish in the limit, and $C_i/r_\ell$ have the asserted bound by (5). A common diagonal extraction serves for all $m$. If marked positions coalesced identically in the limit on their disk, the generic nonzero derivative of a scalar profile entry there would already force equality for large $\ell$ by local inversion of the **same** equation $\Gamma_i(t)=G_{r_\ell}(s)$. Opposite marks with identical nonconstant argument are excluded as before. The two limiting coefficients at the same $m$ must be different, since identical $j$ germs and profiles give identical marked arguments.

Here is why the many scales in (7) can be compared. For each of the countably many chosen sequences, $\phi(t_i(r_\ell s))$ is holomorphic and bounded on the whole smaller sector. Extract normal limits; since there is an ordinary nonconstant limit on its originating disk, the limit lies in the open disk on the entire sector. Its inverse under $\psi$ has no poles: a pole would make $j$ infinite whereas (7) is holomorphic. Thus (7) and the genuine profile identities hold throughout the sector, taking the compatible mark by continuation. The primitives at each ordinary limiting test are the same $K_i$ functions of the limiting argument, so (3) and (4) of NUC44-4 pass to the limit for every two of these germs using the scaled $n$ and $G$. This can also be seen by applying (3) with $U$ divided by $r_\ell$ and constants $C$ divided by $r_\ell$. The resulting family is locally finite in compact test boxes by the scalar equation $\Gamma_i(t)=\widetilde G(s)$ and local Weierstrass preparation. In particular the proof of NUC44-7 §§1–2 applies to it: only local finiteness, single-valued ordinary continuations, the comparison equations and the fixed natural profiles were used for bounded coefficient clusters. But each $m$ supplies two different $\widetilde C_i$ of modulus $O(2^{-m})$ with scaled $A_i=0$. This gives an infinite bounded coefficient sequence, a contradiction. This proves (6).

## 4. Overlap forces equality, not just a small distance

Apply (6) at $r=B^{-n}$ with $B$ so large that consecutive chosen $|A_i|$ increase by a factor at least two. On any fixed relatively compact regular disk about a positive point the selected positions have $j_i/A_i\to w$, and are on the inverse type near $a_*$ by NUC44-7. The convergence holds on every fixed compact subset of the sector by (1), and an inverse type cannot switch there for all large indices on compact connected subregions because the $j$ values are uniformly large. Moreover $(t_i-a_*)A_i\to-1/(4w)$ there. Use one fixed sign of the square root of $-1/(4A_i)$ with a cut in the angle of $A_i$ and the branch of $w^{-1/2}$ on the sector. This labels the two possible marks on all fixed compact subregions for large indices, since the remaining relative error tends to zero.

Partition the angles of $A_i$ into finitely many bins of width smaller than $\epsilon$ and smaller than a fixed small fraction of the opening of the sector. Refine by the two marks, using a consistent cut inside each bin's angular neighborhood. In each consecutive block longer than the number of bins there are two indices in the same refined bin. Order them as $i,j$ with $|A_i|>|A_j|$. Their ratios are bounded above by a fixed constant depending only on the block length and (6), and below by two. Pass to a subsequence of disjoint blocks with $A_i/A_j\to\rho$, $|\arg\rho|<\epsilon$ (choose bin widths strictly smaller than $\epsilon$).

On a small disk of positive centers solve $j_j(w')=j_i(w)$ with $w'\to\rho w$ holomorphically. This follows from (1) by division by $A_j$ and local uniform convergence to the identity on the left. The two inverse arguments are equal, since both are of the same rational inverse type. They have the same mark: the factors $(-1/(4A_i))^{1/2}w^{-1/2}$ and $(-1/(4A_j))^{1/2}(w')^{-1/2}$ have quotient tending to one by the common bin and coherent cuts. Thus $G(w')=G(w)$ identically there. Passing to the limit gives $G(\rho w)=G(w)$ and by identity this holds on the overlapping sector. On a smaller disk where $G$ is locally injective at $\rho w$, this forces $w'=\rho w$ exactly for all large pairs, proving the first equality of (3).

The bounded primitive $n=O(w)$ near zero gives $n(\rho w)=\rho n(w)$ by differentiation and the constant at zero. Consequently $\lambda(\rho w)=\rho^{-3}\lambda(w)$, and the primitive normalized at infinity gives the identity for $\Lambda$ in (2). Subtract (1) for the equal positions of (3). Then $J_0(\rho w)-J_0(w)$ is of the form $w(a+c\Lambda(w))$. Since it is bounded, $a=0$ by sending positive $w$ to infinity; $c=0$ by sending $w$ to zero and using a nonconstant limit of $r^2\Lambda(rs)$ on compact positive intervals. This yields all remaining identities.

The argument does not rule out a nonconstant periodic function in the logarithmic coordinate on a sector. In particular the returns need not be real translations in that coordinate, and (3) does not by itself produce a physical periodic path on either wall.
