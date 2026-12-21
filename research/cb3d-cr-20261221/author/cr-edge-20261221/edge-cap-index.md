# A stable cap that forces arbitrarily high chamber index

## CI1. Result

Use the one-room mirror model with $Q$ in $x<0$ and no hidden common fluid. We state a local condition on the actual envelope and its true exterior solution $Z$ for $e^{iz_{\rm phys}}$. It involves no chosen chamber modes or conormals.

**Theorem CI.** Fix any positive integer $m$. Choose a sufficiently large but finite physical radius $R$ as below and use a negative satellite center $C=(-L,0,0)$ with $L>3R$. There is a cap on the sphere $|X-C|=R$, away from its axial poles, with the following property. For envelopes sufficiently close to the sphere on the cap in the analytic graph norm of CI2 and with $Z$ sufficiently close on its outer collar in the real norm of CI2, **any matching completion has at least $m$ chamber Dirichlet eigenvalues strictly below one**, counted with multiplicity. The closeness requirements can depend on $m$ and $R$, but are uniform in the buried completion and the axial translation of the satellite. The portion of the envelope at the cap is the exposed interface $\Sigma$. The local cap conditions include the absence of other envelope sheets in the stated box.

In particular $m=2$ excludes every completion in which $\lambda_2(Q)=1$, including the complete doublet $\lambda_1<1=\lambda_2=\lambda_3<\lambda_4$. The mechanism is continuation of the physical pure wave through the cap, forcing a whole nonzero slab into the chamber. The local continuation does not involve a bound on the size of the room modes. A version for a fixed smaller sphere and a sufficiently thin layer appears in CI5.

## CI2. An analytic patch with a radius independent of the scaled frequency

Here is the topology used on the caps. In coordinates $Y=(X-C)/R$ use the outward unit normal of the selected spherical center direction as the last coordinate direction and an orthonormal frame on its tangent plane for $y=(Y_1,Y_2)$. A cap is given by the graph
$$
          Y_3=P(y),\qquad P_0(y)=\sqrt{1-y_1^2-y_2^2}.
$$
Fix for example $a=1/100$ and suppose $P$ is holomorphic close to $P_0$ in supremum on $|y_i|<4a$. Assume the real box $|y_i|<2a$, $|Y_3-P(y)|<2a$ has no other envelope sheet and its upper side is fluid. Compare solutions on the upper side in $L^2$ after the flattening $Y_3=P(y)+t$, with $|y_i|<2a,\ 0<t<2a$. The ideal solution is the outgoing sphere total of SP evaluated on the corresponding side of $P_0$. The graph and comparison conditions will be used on open pieces of larger real analytic patches.

We justify a uniform radius assertion. For any fixed $R$, as the analytic graph and real solution data converge to the indicated ones, the exterior fields extend across their graphs and converge with first derivatives to the continuation of the limiting field on a common smaller central box, including a distance $cR$ into the solid in **physical** coordinates. Here $c>0$ is independent of $R$. The extension and convergence constants and the accuracy required can depend on $R$.

In scaled coordinates a field $Z$ solves $(\Delta+R^2)Z=0$ and vanishes on the graph. Its product with $e^{R\tau}$ in one additional variable is harmonic, at the cost of a possibly large but finite norm for this fixed $R$. Flatten the graph by $t=Y_3-P(y)$ and use $z=(y,\tau)$ as tangential variables. The new divergence matrix $A$ is real uniformly elliptic and independent of $t$. It and the coefficients after solving for the second $t$ derivative are analytic with uniform derivative bounds $C_0 C_1^k k!$ on smaller boxes. This follows directly by the graph change, the positive normal coefficient and the graph norm. It holds for an entire small fixed analytic neighborhood of $P_0$, independently of $R$.

Here are details of the local analytic estimate. Use nested half boxes $D_s$ with a common bottom $t=0$ and all side lengths proportional to $s$, for $1/4\le s\le 1$, inside this smaller region. Write $V$ for the flattened harmonic lift and $M$ for its $L^2$ norm on the largest box. For a tangential derivative indexed by $\alpha$, $k=|\alpha|$, set $G_k(s)=\max_{|\alpha|=k}\|\nabla\partial_z^\alpha V\|_{L^2(D_s)}$. For $s<s'<1$ a cutoff energy estimate gives
$$
 G_k(s)\le C\left[
   (s'-s)^{-1}\max_{|\alpha|=k}\|\partial_z^\alpha V\|_{L^2(D_{s'})}
      +\sum_{j=1}^k\binom{k}{j} C_0 C_1^j j!\, G_{k-j}(s')\right].
                                                                    \tag{CI1}
$$
Indeed the tangential derivatives have zero boundary values, and differentiation puts the commutators with $A$ in divergence form on the right. Testing against the differentiated lift times a squared cutoff and using ellipticity yields (CI1). Smoothness here follows from the ordinary real smooth Dirichlet boundary regularity on the open patch. For $k=0$ the sum is empty and $s'=1$ is allowed. It follows by induction that
$$
                G_k(s)\le M H^{k+1} k!/(1-s)^{k+1}.
$$
For $k\ge1$ take $s'=s+(1-s)/(k+1)$ in (CI1), and bound the first norm by $G_{k-1}(s')$. The ratios to the proposed bound are at most $C/H$ for the first term and $C\sum_{j\ge1}(C_1/H)^j$ for the others, using $(1+1/k)^k\le e$. Choose $H$ large.

On $D_{1/2}$ the equation expresses $\partial_t^2 V$ by derivatives of total order at most two having at most one $t$ derivative. Induction on $j$ gives
$$
     \|\partial_t^j\partial_z^\alpha V\|_2
                    \le M H_1^{k+j+1} B^j (k+j)! .               \tag{CI2}
$$
The two initial orders follow from the previous bounds by enlarging $H_1$. In the induction use independence of $t$ in the coefficients. When $l$ tangential derivatives hit a coefficient the factorial ratio after Leibniz is bounded by $\binom{k}{l}l!(k+j-l)!/(k+j)!\le1$. The remaining ratio costs at most $C B^{-1}(C_1/H_1)^l$ because the normal order has dropped. Choose $H_1$ and then $B$ large. Sobolev embedding with a fixed finite number of extra derivatives gives uniform pointwise analytic bounds on a smaller box, up to $t=0$, of the form $M C_2^{k+j+1}(k+j)!$. The extra fixed factorial shifts have been absorbed in $C_2$.

Consequently the convergent Taylor series give a common analytic extension through a box about the central point whose scaled size is a positive constant depending only on the fixed cap chart bounds. Equality with the real field on the upper side follows from Taylor's theorem there, and the Helmholtz equation persists by identity after removing the extra dimension and the flattening. If $R$ is fixed and the real solution norms stay bounded then $M$ stays bounded. Normal family compactness on a smaller complex box and uniqueness from the real upper box show convergence of the continued fields with all fixed real derivatives under the comparison convergence. One can take a common physical scaled box after undoing the flattening because the graphs converge analytically. This proves the assertion, and shows why the radius, unlike the bounds, does not shrink with increasing $R$.

## CI3. The nonzero slab on every sufficiently close cap

Use SP with $D=24$, $P_{\rm size}=40(m+1)$ for the angular size parameter in (SP2), and $\mathcal A$ as in SP1 with $\omega_x<-1/2$ and $\omega_y>1/3$. We can choose a smaller such region with fixed angular margins also from the two axial poles. Take $R$ sufficiently large that SP holds and the physical patch $|\omega-\omega_R|\le P_{\rm size}/R$, $|s|\le D+1$ in
$$
                          X=C+(R+s)\omega
$$
is strictly inside the common continuation box of CI2, also with a small extra margin. This is possible because its physical dimensions are bounded in terms of $m$ while the box dimensions are proportional to $R$. Fix this $R$ for the rest of the argument.

For close caps their actual graph on this smaller patch has the radial form $s=\gamma(\omega)$ with $\|\gamma\|_{C^1}$ small, by real transversality. Denote the continued solution by $\widetilde Z$. By (SP2) and CI2, with sufficiently accurate comparisons,
$$
       |\widetilde Z(C+(R+\gamma(\omega)+s)\omega)|
                         \ge (c_D/2)|s|
       \qquad(-24\le s\le0,\ |\omega-\omega_R|\le P_{\rm size}/R).
                                                                    \tag{CI3}
$$
Indeed both the continued solution on its own shifted radius and the sphere total on the unshifted radius are zero at $s=0$. Their derivatives in $s$ converge uniformly on this patch, by CI2 and smoothness of the limiting continuation. For the limiting field (SP7) identifies the same continuation by analytic uniqueness. Integrate the derivative difference. These assertions hold in an open neighborhood in the two norms of CI2, by the sequential convergence just proved.

## CI4. Returning to the physical completion

Suppose now that there is a matching completion of such an envelope. The common exterior field on $E$ equals $Z$ by the true incident plane, the exterior zero traces, Rellich and exterior uniqueness. Along each radial line of (CI3), points just inside the interface are in $Q$. The continued function equals the actual $U_A$ there since the open face is interior to $G_A$ and the fields agree on its exterior side. Follow the radial line inward to the first exit from $Q$ or to the depth in (CI3), whichever is earlier. Until an exit the equality continues by analytic uniqueness on the connected piece of the open fluid traversed by that line. An exit cannot be the seam or a further exposed sheet, by the position and local box assumptions. Thus it would be on $I$, the actual complete Dirichlet wall of $A$. Its physical value is zero by continuity, contrary to (CI3). The reasoning follows the line only in the known fluid up to a proposed first contact. It assumes no continuation through an unknown buried wall and no global bound on the chamber energy.

Hence $Q$ contains the full open inward slab. For $R$ sufficiently large choose $m$ centers
$$
          C+(R-12)\omega_R+w_j,\qquad
           w_j\cdot\omega_R=0,\quad |w_j|\le9m,\quad
                 |w_j-w_l|\ge9\quad(j\ne l).
$$
For instance take successive multiples of nine along one tangent line. The closed balls of radius four about them lie in that open slab. To check it, their radial displacements from $R$ lie between $-16-O_m(1/R)$ and $-8+O_m(1/R)$ by the radial norm formula. Their directions differ from $\omega_R$ by at most $2(9m+4)/R$ for large $R$, and we may require $|\gamma|<1$. The balls are disjoint. The first Dirichlet radial mode on a three-dimensional ball of radius four has eigenvalue $\pi^2/16<1$ by the sine solution divided by radius. Its zero extensions on these disjoint supports span an $m$-dimensional trial space with Rayleigh quotient $\pi^2/16$. Min–max proves CI.

## CI5. A thin layer at any fixed radius

If only one short nonzero slab is needed, there is no lower bound on the satellite radius. Choose an open spherical patch away from the axis and attachment. For the isolated sphere there is always a point of that patch at which the complex conormal is nonzero. Otherwise the zero trace and zero conormal give a local zero by zero extension across the smooth patch and interior uniqueness, impossible by the unit plane at infinity. The exact sphere solution extends through the sphere on an annulus by the radial proof of SP2 with a sufficiently short interval. Thus some smaller open patch has (SP2) with some positive depth by the nonvanishing derivative and continuity. CI2 applies with the fixed radius and yields (CI3) with a possibly smaller depth and constant on a smaller patch. Consequently a completion in which a buried wall meets this slab cannot match, irrespective of chamber spectrum. This applies in particular to radius twelve. Unlike CI4 it requires a contact-depth hypothesis on the completion.
