# N-CY. Returned periods on the full-profile cross

This concerns N129 with the signed disk $K$ of an axis-meeting inner body, $E$ its exterior, and the actual first inward full-profile surface $X$ over $s$. Keep the coordinates $a=\rho+iz,\ c=-\rho+iz$ and the fixed exterior $T$. We use the weighted cosine fields $Y(s,t)=\sqrt{s-t}\,W(s,t)$ and $F(s)=Y(s,T)$ in the signs of N129 and N131. The entire half-sum $H$ is added **only once** after dividing the period by the tracked square root. The reconstruction keeps both entries of the physical pair and their original kernels.

## NCY-18-1. Integral formula on the inside-outside cross

Let a transported period of N129 have $a\in K^\circ$, $c\in E$, $c\ne T$. Choose a slightly enlarged smooth Jordan disk $K'$ with $c,T$ outside, and put $M=\pi^{-1}(\operatorname{int}K')$. There is a local formula for the weighted cosine period
\[
             Z(a,c)=\sum_{j=1}^N l_j\,Y(x_j,c)+2P_\gamma(a,c),        \tag{1}
\]
with finite $N$, lifts $x_j$ over $a$, signed local determinations, integers $l_j$, and an **integral sign cycle** $\gamma$ on $M$ avoiding the fiber over $a$. Here
\[
          P_\gamma(a,c)=\frac{1}{2\pi i}
                       \int_\gamma\frac{Y(s,c)}{s-a}\,ds
\]
is as in N133. The sign with the last term can be absorbed in the orientation of $\gamma$. Exactly one lift, the transported odd label $x_a$ of N129, has odd coefficient after combining repetitions with consistent signs. Other lifts may have even coefficients. All quantities are germs in both variables. The result makes no assertion that every expression on the right is attained by transport.

### Eliminating the exterior ends over the integers

Use a collar slightly enlarged or shrunk within the physical annular part if needed. Inside $M$ the regular coefficient $e_a=R(a,c;s,T)$ is single-valued in the plane up to the sign of the multiplying $dF$, and holomorphic in $s$ through $a$. More precisely take a path from $T$ to $c$ in the exterior of $K'$ and continue the Riemann function backwards from its regular value $1$ at $t=c$. The disk in $s$ is disjoint from that path. The moving projection $a$ lies in the disk, but the regular solution continues through $s=a$ with $R(a,c;a,t)=1$. To see this directly, the singular values of its cross ratio are $0,-1,\infty$, attained in $s$ at $a,c,t$ respectively, and at $0$ the regular germ is holomorphic. Equivalently continue the mixed equation from $s=a,t=c$ on the disk times a tube covering the given $t$ path. This normalized regular vector is primitive in the integral lattice and is the same regular line used at the moving disks in N129. The companion continued from $-iR_c$ has monodromy $e_c\mapsto e_c-2e_a$ about $s=a$, with a simultaneous change of orientation or sign allowed. All these statements refer to the kernel coefficients before the separate sign of $dF$.

As in N129, the net radial coefficient at each moving circle, in a frame on its attaching arc, is an integer times the regular vector. One may choose finite representatives and short terminal arcs so these coefficients are unambiguous for the chosen representatives. Changes of arcs can alter integers by even amounts. Their parity is fixed by the integral coinvariant boundary. To remove an $a$ end use a reference chain from the exterior carrying $Y(x_j,c)$ with radial coefficient $+1$ or $-1$ there, no other $a$ ends, and one odd contribution at each of $c,T$. Here are details to avoid assuming arbitrary simultaneous movement of even legs. Pick the entrance and a finite inward path realizing the profile $x_j$. Start with (4) of N129 in the exterior product, continue there to this exterior entrance approach with opposite coordinate $c$, and keep its $c$ leg and exterior stems off a slightly smaller inner rim. Continue the regular $a$ leg along the chosen inward path with $c$ fixed. The horizontal part inside the rim can be appended directly, since the regular kernel has no monodromy through $s=a$, including at crossings of earlier portions of this same leg. One may use short detours through regular charts to avoid intermediate marked points, without changing the period. The local value of this integral is exactly the continued profile by (4) and analytic continuation. More explicitly the kernel of the appended leg is the regular kernel just described, and the identity (2) below shows that the continued part has end term $Y(x_j,c)$ with the entering value subtracted. The exterior segments can be chosen in the one-sheet collar with the common base and their integral lattice signs. Only the existence of a relative chain with this period and end coefficients is needed, not an assertion that arbitrary other transported chains can be moved along the same path.

Subtract multiples of these chains to make the net coefficients at every $a$ circle zero. Use the same local attaching arcs to match the regular vectors exactly, and the sign choices of the profiles to account for orientation. This operation changes the two exterior radial scalars by odd integers in total. At $c,T$ the remaining radial scalars are therefore both even, lying on the primitive regular lines used in N131. To make the exterior calculation explicit, choose exterior spokes and a circuit near infinity by deforming the configuration of N131 §2, moving the old exterior $a$ mark through the inside rim away from the $c,T$ spokes. During this operation the two latter frames and the outside circuit keep their coefficients. Such a configuration is available by first moving $c$ from the initial exterior configuration to its prescribed location in the exterior, and keeping $T$ fixed. The change of base paths can equivalently be made before fixing the local chain coordinates. The outer circuit has zero period for both coefficient vectors: this persists by analytic continuation of the zero integral in N131 since it can always be kept in a large fixed exterior annulus for the compact parameter path. Its two exterior scalars for the integral input $(x,y)$ are $-2x+4y,\ 2x-2y$ as in N131. They range over **all** pairs of even integers. Subtract such a circuit to make both scalars zero. The circuit does not enter any $a$ disk.

The residual chain can be represented entirely in $M$ as an integral cycle without radial ends. In fact retract the planar exterior of the rim, with its two small relative circles, onto the rim, the two spokes and the two relative circles. A compact calculation can omit a neighborhood of infinity. The two spoke coefficients are precisely the net radial vectors just canceled, since a loop coming back from a puncture becomes a spoke with coefficient $I-M_{\rm loc}$ times its incoming vector in the relative quotient. Thus the remaining exterior portion is carried by the rim, which can be pushed slightly inside. This argument can use the rim itself as a subcomplex throughout, so a chain cut at the rim need not be closed there by introducing a half-integral coefficient. At each $a$ circle remove its net zero terminal vector by the analogous annular retraction. We obtain a closed finite chain $\Gamma$ on $M$ away from the fiber over $a$ with the full kernel and sign coefficients. The construction works on small parameter charts with fixed contours away from the moving points.

### Interior period calculation

Continue $Y(s,t)$ along the same vertical path as the regular kernel. Throughout the interior surface,
\[
 \Phi(s)=Y(s,c)-\int_T^c R_t(a,c;s,t)Y(s,t)\,dt,\qquad
                  d_s\Phi=e_a\,dF,\quad \Phi(a)=Y(a,c) .               \tag{2}
\]
The derivative follows from $\partial_s(R_tY)=\partial_t(RY_s)$, using the source mixed equation and $R=1$ at $t=c$. The endpoint value follows from $R_t=0$ at $s=a$. The notation there means evaluation on each lift separately. This is the primitive from N131, now with the regular kernel continued through the interior mark.

In a branch of the logarithm write
\[
               e_c=\kappa\log(s-a)e_a+G(s),\qquad
                         \kappa=\pm 1/(\pi i).
\]
The monodromy just described and the single-logarithm local expansion at $a$ in N129 make $G$ single-valued holomorphic on the disk. It suffices to work on a slightly smaller Jordan disk containing the compact cycle and $a$. A common change of companion by a regular multiple has no effect on what follows. The $e_c$ coordinate of the chain $\Gamma$ gives a closed sign cycle $\gamma$, since the transition at $a$ only adds the regular coefficient and elsewhere in the disk one has just the sign of $dF$.

On a local edge of vector $b_1 e_a+b_2 e_c$, use
\[
 (b_1 e_a+b_2 e_c)\,dF
   =d\big[(b_1+\kappa b_2\log(s-a))\Phi\big]
       +b_2 G\,dF-\kappa b_2\frac{\Phi}{s-a}\,ds .
\]
The primitive terms telescope on $\Gamma$: the change of the regular coefficient when the logarithm is changed keeps the displayed combination invariant, and the common sign is compensated by that of $\Phi$. The second term integrates to zero by integration by parts and N133 applied to $G'(s)$ against $F(s)\,ds$. Indeed the polynomial identity there applies to every holomorphic weight on a neighborhood of a smaller closed Jordan disk by polynomial approximation on that disk. In the third term we can replace $\Phi$ by $Y(s,c)$ since $R_t(a,c;s,t)/(s-a)$ is holomorphic on the disk, and N133 applies at each exterior $t$ of the compact path. Consequently the residual integral is $-\kappa\,2\pi i\,P_\gamma(a,c)$, proving (1).

The reference kernel and profile signs in this derivation may be fixed by one family of exterior arcs. With the opposite convention the sign of the Cauchy cycle or of individual profiles is reversed. Neither changes the parity assertion. The formula with the roles of $a,c$ exchanged follows by using the exchange at the physical axis as in N129.


## NCY-18-2. Whole exterior response and the nonanalytic terminal of a returned cross

Keep $a$ in a small open disk inside $K^\circ$. Every germ (1) has a continuation as a **whole weighted profile in $c\in E$**. Moreover, at each nonanalytic off-axis point $c_*$ of the true signed wall, the active input $Y(P,c)$ for one fixed exterior $P$ has odd integer coefficient. More precisely the weighted **total** has the form
\[
 \sqrt{a-c}\,H(a,c)+Z(a,c)
   =n\left(F_P(c)+\int_{c_0}^c L(a,c;\xi)F_P(\xi)\,d\xi\right)
       +J(a,c),\qquad n\in2\mathbb Z+1,                             \tag{3}
\]
with $F_P(c)=Y(P,c)$, $J$ holomorphic through the terminal product neighborhood, and the *usual* mixed-equation kernel $L$ of NRS-3 and NRS-6. The choices of square root are local in the last assertion. The integer may depend on the terminal and the determination. Formula (3) also holds after analytic continuation in the $a$ variable within the open disk $K^\circ$ along which the whole $c$-profile continues. In particular it holds if only one horizontal trace continues and the rest of the profile is then constructed by NRS-4, retaining its actual initial vertical data. Such continuation of an effective profile does not require its individual summands to continue separately.

### Continuation over the exterior

On a compact $c$ path in $E$ shrink the outer rim in (1) to any thinner positive collar excluding the path. This can be done by homotopy inside the original collar, with $a$ safely inside $K^\circ$, before varying $c$. For fixed $c$ initially, Cauchy's theorem with the sign coefficients keeps the integrals unchanged. The compact contour then permits ordinary continuation under the integral along the $c$ path. An exterior circuit enclosing $K$ also encloses all the shrunken contour and all $a$ marks. For each $s$ on that contour the sign of $W(s,c)$ is minus, by the physical monodromy and its continuation to the first inward charts. The square root also changes sign. Thus $Y(s,c)$ and $Y(x_j,c)$ are unchanged. As every exterior circuit is built from this generator, the weighted profile is single-valued there. Shrinking collars for a compact homotopy gives the same continuation by uniqueness. This is the profile of the cosine period. The added weighted entire term retains its known square-root sign.

### Slitting at a nonanalytic point

Take a thin smooth true exterior collar as above, with radial coordinates given by the true outward normal. Cut $M$ along the normal exterior segment starting from $c_*$ and extending to the outside rim. Call the resulting open surface $M'$. The endpoint $c_*$ itself has no lift on $X$, since only true analytic entrances are included over the wall. $M'$ is connected. The slit physical annulus is connected and every inward point admits a connection via a genuine entrance. A compact path in $M'$ stays a positive distance in projection from $c_*$. The sign system of $Y(s,c)$ on $M$ for $c$ beyond the rim agrees with that of $F(s)$. Its restriction to $M'$ is trivial.

To check the last assertion take any compact loop in $M'$ joined to a fixed physical $P$ of the slit collar. Continue the opposite coordinate from outside the rim down the slit, staying on the open exterior side of the wall. It never meets a projected point of this compact path. In particular the sign of the loop in the weighted field is unchanged. If the sign is minus, the Goursat transport along the loop from $P$ back to $P$ gives both $-F_P(c)$ and $F_P(c)$ plus a holomorphic remainder and a Volterra integral with holomorphic kernel, for $c$ in a sufficiently small one-sided disk at $c_*$. Indeed the path has compact projection off $c_*$, so the mixed equation is regular along the path times that disk, and the initial opposite value $c_0$ may be chosen arbitrarily near $c_*$ on the slit. Initial horizontal data along the path at $c_0$ are actual holomorphic traces. The regular series argument of NRS-6 also shows that the integral kernel for a return to $P$ is zero. Even without this last simplification the factor $-2$ yields a Volterra equation of the second kind forcing through-extension of $F_P$. The weighted entire part is regular here, so the same is true of the physical pair at $P$. The reality and Goursat rectangle argument at the end of NRS-6 forces real analyticity of the actual wall at the off-axis point, a contradiction.

Every compact integral sign cycle $\gamma$ on $M$ avoiding the fiber of $a$ is therefore homologous, still avoiding that fiber, to one in $M'$. For an explicit argument put a second thin open strip around the cut segment, with width tending to zero at the inner end so that the strip lies entirely in the physical exterior. Its intersection with $M'$ has two connected sides. Choose the trivialization on $M'$ just proved and one on the strip. On the two sides the changes of trivialization have opposite signs by the sign minus of a true exterior rim. Deleting the discrete $a$ fiber keeps $M'$ connected and preserves triviality. The degree-zero map from the two sides into the two open sets is thus given, up to signs of columns and rows, by
\[
                           \begin{pmatrix}1&1\\1&-1\end{pmatrix}.
\]
Its kernel is zero over the integers. The degree-one Mayer–Vietoris sequence, or just cutting the cycle at the two sides and rejoining the zero net endpoints there, proves the assertion. The strip is contractible. All homologies here are finite, hence remain applicable on sufficiently small $a$ charts. These changes of contour are made before approaching the terminal.

### The odd coefficient

Use the common sign on $M'$ to make each $l_j$ a signed ordinary coefficient, and $\gamma$ an ordinary integral cycle. Choose paths in $M'$ from $P$ along the compact cycle and to the finitely many endpoint lifts, using a finite covering by charts. The slit provides a common final approach in $c$. The mixed equation starting at $P,c_0$ on these horizontal paths, with the **same** $F_P(c)$, gives
\[
          Y(s,c)=F_P(c)+\int_{c_0}^c L(s,c;\xi)F_P(\xi)d\xi+J_s(c).
\]
Here $J_s$ is jointly holomorphic through $c_*$ in each terminal chart. The kernel is the same function of the projected endpoint $s$ for all the paths. Indeed the cross ratio in the regular Riemann series is uniformly small for $c,\xi$ close to $c_*$ along the fixed paths, which stay off $c_*$. Signs are consistent by the preceding argument. The same estimate shows that $L(s,c;\xi)$ is holomorphic in $s$ on every fixed compact region away from $c_*$ for $c,\xi$ sufficiently near $c_*$, using its regular formula in NRS-6. The winding number of the projected cycle is zero on a disk around $c_*$, because the slit reaches the outside and the projected cycle is compact in the slit domain. Hence ordinary Cauchy integration gives
\[
 \frac{1}{2\pi i}\int_{\gamma}\frac{L(s,c;\xi)}{s-a}\,ds
       =w(a)L(a,c;\xi),\qquad
 w(a)=\frac{1}{2\pi i}\int_\gamma\frac{ds}{s-a}\in\mathbb Z .
\]
This use of Cauchy's theorem needs only a large bounded disk containing the cycle with the small disk at $c_*$ deleted. Integrating the regular remainders and adding the weighted entire term proves (3) with
\[
                            n=\sum_j l_j+2w(a).
\]
The parity follows from (1). A different common choice of sign changes $n$ by a sign.

Finally, along any further compact $a$-continuation inside $K^\circ$ with full profile over $E$, restart the mixed equation at the initial $a$ and a closer $c_0$ if necessary. The fixed horizontal path once more avoids $c_*$. The kernel for the common singular part is obtained by composing two successive Goursat transports. By uniqueness it is the one along the concatenated path from $P$, hence has the same regular formula. The regular part continues through $c_*$ by the double Volterra series along this path with the actual horizontal trace as data. The odd coefficient is unchanged. This proves the claimed extension of (3).

### Terminal comparison

Consequently the nonanalytic physical-exit comparison in NRS-6 applies to all these **returned effective profiles**, for terminal $a$ in a fixed interior chart of such a profile. One need not suppose each term in (1) ends in a regular chart. Namely divide by the nonzero $n$ in (3) for each arriving determination. Different opposite endpoint projections give the two synchronized kernels of NRS-3. If projected germs coincide, the analytic-difference and regular-graph argument of NRS-6 applies after the normalizations. Nonconstant projections are retained. Identical normalized fields on the same projected germ can still have distinct relative classes, for which N125 suffices. The countable atlas argument uses finite marked chains, countably many local continuation charts and exterior bases, with the terminal slit serving only to produce a compact contour avoiding an open neighborhood of the terminal point. Each resulting representation is valid on such an open neighborhood. Compact path and local chart choices can therefore be reduced to countably many as in NRS-6. This statement concerns arrivals with a fixed cross determination on the tail or its indicated continuation within $K^\circ\times E$.

It does not provide the common kernel at a joint singularity of the *effective* horizontal trace and the physical exterior variable. It also does not make the odd lift of the true first inward surface the active singularity of every effective profile. These distinctions affect the use of N125.


## NCY-18-4. Separation of inward components and detection by several physical ends

Fix $m\ge 2$ distinct off-axis nonanalytic points $p_1,\ldots,p_m$ of the true wall in positive cyclic order. The following assertions only apply when such points exist. Write $J_j$ for the open interval of the true wall from $p_j$ to $p_{j+1}$, with cyclic indexing. No claim is made that the whole interval is analytic.

* A connected component of $\pi^{-1}(K^\circ)$ on the first inward profile surface can touch genuine entrance charts in at most one of the intervals $J_j$.
* Take finitely many first inward profiles over a small common $a$ disk. At the different $t$ terminals $p_i$ make the coherent choices below for the common input kernels. There is a choice of individual profile signs such that all profiles from the same entrance interval $J_j$ have the same column of singular coefficients, and the columns for different intervals are linearly independent. Thus a sum regular through all $m$ terminals has zero sum of its signed coefficients **in each entrance interval separately**.

For the first assertion suppose two entrances in distinct intervals are joined by a path remaining inward apart from its endpoints. Close this path in the physical collar in the two possible ways using complementary boundary arcs. Each resulting loop avoids a slit from one of the $p_i$ to the outside rim, since there is a marked point in each intervening boundary arc. By NCY-18-2 both signs are plus. But composing one with the reverse of the other cancels the common part and leaves one circuit of the true collar, of sign minus. This is impossible.

For the second assertion choose a reference $P$ in the exterior collar between $p_m$ and $p_1$, after all the finitely many selected entrance points in $J_m$ in the positive orientation. Use the same lateral starting point $T$ beyond the collar as in (1) and normalize $Y(P,T)$ once. Approach each $p_i$ in the second variable along its slit, starting from $T$ by a path beyond the rim. This gives the required common inputs $Y(P,t)$ near the $p_i$. Choose one inward path to each profile and a collar path from $P$ to its entrance in the positive direction. Normalize the profile at $T$ by transport along that path. In order to compute the singular coefficient at $p_i$ one can instead use the path avoiding its slit. The two paths differ by a collar circuit exactly when the positive path crossed that slit. Such a change reverses the weighted sign at $T$. The resulting coefficient in the normalization fixed above is
\[
          D_{ij}=\begin{cases}
                  -1,&i\le j,\\
                  +1,&i>j .
                 \end{cases}
\]
Here the positive order past $P$ sees $p_1$ first, as stipulated. The columns are independent, since consecutive differences are $-2$ times the corresponding coordinate vectors and the last column is all minus ones. Changing reference signs multiplies rows or columns by signs and does not affect independence. A regular sum must have coefficient zero at each $p_i$, since a nonzero coefficient in (3) would solve a holomorphic Volterra equation for the genuinely singular $F_P$. This gives the asserted separation. The same reasoning applies to sums of first inward profiles with distinct endpoint $a$ values only after putting them on a common $a$ chart as in the statement. It makes no assertion of a similar independence for arbitrary Cauchy cycle contributions.

The two slit arguments and the local countertest use no characterization of a pure and a mixed experiment by the terminal count. In particular a globally valid separation must still use additional physical data beyond these results. The no-common-curve consequence for the *actual pure* exterior in N131 is a different constraint, and is not transferred to arbitrary interior corrected fields by any of these calculations.
