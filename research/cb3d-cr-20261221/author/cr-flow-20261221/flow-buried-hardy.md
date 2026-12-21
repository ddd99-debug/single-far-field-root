# Testing old physical readings by flat defects on the buried face alone

## HD1. Definition and conclusions

Use the fixed positive geometry and scaled notation of HC1–HC2 in [flow-hardy.md](flow-hardy.md). Keep the actual exterior total $Z$ of the sole incident plane. We give a method of bounding the **individual old discrepancy**, including its Blaschke normalization and angular shifts, by real functions on the buried side alone. A singular Cauchy continuation has to be allowed to give infinite cost. The test does not assume that continuation is possible.

Choose a nonempty ball $V$ with closure in the distant exterior. Use finite real sums of
$$
                 K_y(X)=\frac{\cos(b|X-y|)}{4\pi |X-y|},
                             \qquad y\in V ,
$$
in each of the two components. These are comparison functions, never added to the incident wave. Call a sequence $W_j$ of pairs of such sums admissible for the **positive data** if
$$
      W_j\longrightarrow0,\qquad
      \partial_\nu W_j\longrightarrow p_E
                  \quad\text{in }C^\infty(\bar\Sigma).             \tag{HD.1}
$$
Here $p_E$ is the original pair of pressures before optional multiplication in HC1. Only the positive data are used for this approximation. Such sequences always exist when the positive pressure is smooth as assumed here.

For a candidate buried face $I$ write $d_j=W_j|_{\bar I}$. Every fixed jet of $d_j$ at the entire rim tends to zero, including with angular derivatives. One can subtract smooth $b_j^-$ on $\bar I$, tending to zero in every fixed real smooth norm, so that
$$
                         d_j^- = d_j-b_j^-
$$
is flat along the full rim, in every order. This operation is only a definition of the measured defect. It does not alter $W_j$ or either boundary value in (HD.1). For integers $m\ge1$ define
$$
         \mathfrak B_m(I)=
          \inf_{\text{sequences satisfying (HD.1)}}
              \liminf_{j\to\infty}\|d_j^-\|_{C^m(\bar I)} .        \tag{HD.2}
$$
Use the usual maximum of coordinate derivative suprema in fixed charts. The infimum is unchanged by using $d_j$ itself. This is a family of real buried costs defined without the chamber eigenmodes.

The following conclusions hold.

* Under just the positive smoothness and real geometry assumptions, $\mathfrak B_1(I)=0$ holds exactly at a true physical mirror match. If all $\mathfrak B_m(I)$ are finite, the actual Cauchy data of $Z$ on $\Sigma$ have a unique smooth Helmholtz continuation $W$ through the whole closed room, in the sense of a solution smooth up to its faces. In this case $\mathfrak B_m(I)=\|W|_I\|_{C^m}$ for every $m\ge1$. Conversely such a continuation suffices for all these costs to be finite. In its absence, for some finite $m$ **every** sequence (HD.1) has buried norm tending to infinity. The continuation need not vanish on $I$.
* Now use an actual all-order endpoint as in HC1, including both real chamber fields and the full seam equations. For each fixed $\lambda,D,q$ as in HC2 there are a finite $m$ and $C$ uniform on the compact buried family such that
$$
 \begin{split}
  \sup_{\substack{s\in\mathcal D_D\\ |\Im\vartheta|\le\lambda\Re s}}
       |s|^{-q-2}|F(s,\vartheta)|
      &\le C\mathfrak B_m(I),\\
  \left(\sum_{j=1}^{N}\|c_j(F)\|^2\right)^{1/2}
      &\le C\mathfrak B_m(I),\\
  \frac{\|F(R_j)\|_{\lambda R_j}}{R_j^q b_j(D)}
      &\le C\mathfrak B_m(I)
            \qquad\text{if }F(R_i)=0\text{ for }i<j .             \tag{HD.3}
 \end{split}
$$
Here $j$ in the pressure list is unrelated to the approximation sequence. The pressure $F$ and the coefficients $c_j$ are formed from the **physical** pair and the actual chamber modes, never from the comparison fields. The last two bounds have constants independent of the entire finite list. The same bounds hold using the liminf for any one prescribed admissible sequence. This last version allows a sequence depending on $O$ alone for simultaneous tests on different buried faces.
* For any $m\ge1$ and on the same class of all-order endpoints there is also the direct real estimate, with some finite $M$,
$$
                 \|F\|_{C^m(\text{real collar})}
                          \le C_m\mathfrak B_M(I).                 \tag{HD.4}
$$
On the rest of the face use the unscaled pressure difference. These estimates involve no bound on an auxiliary incident spectrum and no selection of an isolated group of eigenvalues.

## HD2. Positive approximation and flattening

We include the density arguments. For one component consider the space of smooth pairs on $\bar\Sigma$ with all the usual derivative norms. A continuous linear functional annihilating the traces and normal derivatives of all $K_y$ defines a compactly supported distribution $T$ on space by evaluating it on $(\phi,\partial_\nu\phi)|_\Sigma$. In particular $T$ is supported on $\bar\Sigma$ and has normal distributional order at most one. Let $K(X)=\cos(b|X|)/(4\pi|X|)$. The distribution $S=K*T$ satisfies
$$
                         (-\Delta-b^2)S=T .
$$
The identity for $K$ follows from the radial equation away from zero and the unit flux for $-\Delta$ at its leading $1/(4\pi|X|)$ singularity. $S$ is analytic away from $\bar\Sigma$ and vanishes on $V$ by the annihilation hypothesis. The complement of the screen $\bar\Sigma$ is connected. In the one-room geometry the connected exterior and room sides connect through the rest of the complete wall when only the screen is removed. Equivalently the two local sides connect around its nonempty boundary, and a path meeting the screen transversely can detour along a collar to that boundary. Thus $S$ is supported on $\bar\Sigma$.

Locally extend the sheet smoothly through the rim and use a smooth normal coordinate $t$. On a smaller chart a distribution of finite order $l$ supported on $t=0$ is a sum of normal derivatives through order $l$ of tangential distributions on that sheet. Indeed subtract the normal Taylor polynomial with a cutoff. The remainder is killed by the distribution, as seen by multiplying it by cutoffs supported on $|t|\le\varepsilon$ and estimating derivatives through order $l$ there by $O(\varepsilon)$. This reasoning allows tangential distributions on the boundary of the screen as well. If the top nonzero normal order of $S$ were $l$, the equation for $S$ would give a nonzero normal order $l+2$ in $T$ by the nonzero coefficient of the pure second normal derivative. This contradicts order at most one. Therefore $S=T=0$. Arbitrary smooth pairs of traces and normal derivatives are realized by smooth ambient test functions using smooth extension through the edge, the normal coordinate and a partition of unity. One may instead use finite-order extensions and smooth approximation through the order of the functional. The functional is zero. Separation by continuous functionals proves the required density, and diagonal approximation in the successive finite norms gives (HD.1).

For the flattening claim, (HD.1) and the noncharacteristic Helmholtz equation prescribe convergence of every ambient jet at the rim. In a fixed smooth chart, the normal second derivative is solved from the equation, and iterating determines all jets from the two traces with tangential derivatives. The limits are the jets of $Z$ from $E$. The other positive arm is a zero wall for $Z$ and its continuation as a smooth signed graph has exactly the jets of $I$. Hence $d_j$ has every tangential and inward face jet tending to zero there. To subtract all of them take a smooth inward face coordinate $r$ and angular coordinate $\theta$ and use the individual terms
$$
         \psi(r/\epsilon_{jk})\frac{r^k}{k!}
                                    \partial_r^k d_j(0,\theta)
$$
with $\psi=1$ near zero, compactly supported in a fixed collar. Take integers $N_j$ tending to infinity sufficiently slowly that the sum through $k=N_j$, with a single fixed collar cutoff, tends to zero in each fixed norm. Such a diagonal choice is possible from the finite jet convergence. For $k>N_j$ choose $\epsilon_{jk}$ so small that the $C^{k-1}$ norm of the term is at most $2^{-j-k}$. The sum is smooth, has all the desired jets and tends to zero in each fixed real norm. It supplies $b_j^-$.

We will use the analogous approximation on $\bar Q$ for a field smooth there and solving Helmholtz in $Q$. The complement of $\bar Q$ is connected. Indeed the boundary of this Lipschitz room is connected since the two connected faces meet along the rim. Each boundary point has just one local open exterior side. The adjacent complementary component is locally constant along the boundary, and every complementary component is adjacent somewhere. For the face connectivity, cutting the connected smooth complete wall along the sole rim leaves one component on each of its two nonempty signed sides, since their connected boundary collars lie in a single component on each side and any other component would be both closed and open on the full wall.

To prove density, a functional on a fixed finite derivative norm of smooth functions on $\bar Q$ gives by restriction of ambient tests a distribution $T$ supported on $\bar Q$. If it annihilates the $K_y$, then $S=K*T$ is again supported on $\bar Q$ by connectedness. For a smooth Helmholtz solution on $\bar Q$ use an ambient extension through sufficiently many finite orders, with a cutoff. Such extensions in the smooth quadrant charts follow by successive one-variable extensions across the faces, for example by finite linear combinations of reflected values with constants chosen to preserve all derivatives up to the requested order. The necessary linear system is Vandermonde on distinct reflection scales. Approximation by smooth tests then permits distributional pairing through the needed orders. Applying $-\Delta-b^2$ to the extension gives zero with all these derivatives on $\bar Q$. More explicitly, take the extension through several orders beyond the order of $S$ and the second derivatives. A function vanishing there with its derivatives through that order pairs to zero with $S$, as follows by multiplying by smooth cutoffs of an $\varepsilon$ neighborhood with derivative bounds $C_j\varepsilon^{-j}$ and using Taylor estimates. Hence the functional on this solution is zero by $T=(-\Delta-b^2)S$. Separation and diagonal choice give approximation on the entire closed room to all orders by sums with poles in $V$.

## HD3. A finite real estimate with nonzero Dirichlet traces

On the compact family and for each fixed integer $l$ there are a finite $m$ and $C_l$ such that every smooth homogeneous Helmholtz solution $w$ on $\bar Q$ satisfies
$$
 \|w\|_{C^l(\bar Q)} \le C_l
 \left(\|w\|_{C^m(\bar I)}
      +\|w\|_{C^m(\bar\Sigma)}
      +\max_{|\alpha|\le m}
             \|\partial_\Sigma^\alpha(\partial_\nu w)|_\Gamma\|_\infty\right).
                                                                    \tag{HD.5}
$$
The last derivatives include the direction inward on $\Sigma$. In particular the estimate does not require the unknown normal traces over the open buried face.

To see this, in the chart $(X,Y,\theta)$ of HC4 first lift the two Dirichlet traces locally by
$$
 \chi(Y)w(X,0,\theta)+\chi(X)w(0,Y,\theta)
                         -\chi(X)\chi(Y)w(0,0,\theta)
$$
with cutoff one near zero. Use a partition and ordinary face lifts elsewhere. This gives an ambient lift on the room with every fixed smooth norm bounded by the corresponding finite norms of the two traces. All corner jets of $w$ are bounded by the indicated data through finite orders, by solving successively for the $Y$ derivatives as in HC4. Subtraction of the lift gives zero Dirichlet traces and smooth forcing controlled through finite orders. The real estimate proved in HC4 and ordinary boundary regularity away from the rim give (HD.5) first with the addition of $\|w\|_{L^2(Q)}$ on the right. For the energy bound use the equation for the lifted difference tested against itself, including the bounded mass.

If the $L^2$ term could not be controlled by any finite order of the displayed data, take normalized solutions with $L^2$ norm one for which these data through order $j$ tend to zero as $j\to\infty$. The bounds just proved give convergence in all fixed orders along a subsequence on a limit room, using the compact charts. The limit is a nonzero homogeneous Dirichlet mode flat at the rim. HC3 excludes this and proves (HD.5). No passage through a family of simple eigenvalues is needed.

## HD4. What a bounded buried cost implies

First suppose all the costs in (HD.2) are finite. For each desired $l$ choose $m$ sufficiently large in (HD.5) for order $l+1$. One may take a subsequence of a positive approximation with bounded $C^m$ traces on $I$, by the definition and the vanishing flattening costs. Its positive data are bounded through all fixed orders by (HD.1). Thus it has a subsequence converging in $C^l(\bar Q)$ to a Helmholtz field with the prescribed positive Cauchy data, taking $l\ge2$. The limit is unique. A field with zero Cauchy data on an open patch of $\Sigma$ extends by zero across it as a weak solution by integration by parts, and then vanishes by interior analyticity and connectedness. The limits for all the different orders must therefore agree and give the claimed smooth continuation. The same argument shows that in its absence at least one finite order in (HD.2) is infinite.

We detail the lower-order compactness used for the vanishing test and for sharpness in the smooth continuation case. On a fixed room, suppose $W_j$ satisfies (HD.1) and the buried traces stay bounded in $C^1$ along a subsequence. Then the fields stay bounded in $H^1(Q)$ there. Otherwise the energy argument with the lift of HD3 shows that their $L^2$ norms become unbounded on a further subsequence. Divide the offending component by its $L^2$ norm. The normalized fields are bounded in $H^1$, their full Dirichlet traces tend to zero and their normal traces on the open test face tend to zero. Rellich compactness gives a limit with $L^2$ norm one. Its equation and the zero Cauchy data on each open subpatch of $\Sigma$ follow by weak convergence in the Green identity with tests supported off the other face. This contradicts Cauchy uniqueness, proving the bound.

If $\mathfrak B_1=0$, a diagonal choice gives a sequence (HD.1) with buried traces tending to zero in $C^1$. Indeed take one sufficiently late term from a sequence with liminf below each prescribed positive tolerance, enforcing the desired growing finite orders of positive approximation at the same time. The preceding argument gives a weak $H^1$ limit with the full zero Dirichlet trace and the prescribed normal trace on $\Sigma$. Glue its complex combination to the actual $Z$ on $E$. Both traces are zero and the normal derivatives in the common direction agree on the open interface. The resulting field is locally of finite energy up to the original complete boundary, with zero trace on both physical faces. Tests compactly supported inside the true fluid avoid the rim, so the flux cancellation gives the homogeneous equation. It is outgoing after subtracting exactly the original plane outside a ball. The true exterior Dirichlet uniqueness and the evenness of $Z$ under the physical mirror give equal far fields for $A,MA$ as in PD6. Conversely at a match the restriction of the true total on the fluid of $A$ is smooth up to $\bar Q$ and has those data by Rellich and the actual boundary conditions. Approximation on $\bar Q$ from HD2 gives $\mathfrak B_m=0$ for every $m$.

If a smooth continuation $W$ exists, HD2 gives $\mathfrak B_m\le\|W|_I\|_{C^m}$ for every $m$. Conversely any sequence with finite liminf admits a subsequence approaching it with bounded $C^m$ buried norms. Its $H^1$ limit after subselection must be $W$ by Cauchy uniqueness. The buried norms dominate the norm of $W|_I$ by weak lower semicontinuity of the derivative suprema. In detail one can extract weak-star limits in each chart through order $m$, identified distributionally as derivatives of the weak trace limit. The smooth limit has those bounds on the entire closed face by continuity. This proves equality of the costs.

## HD5. Recovering the normalized actual pressure on the joint domain

Assume now the all-order endpoint hypotheses of HC1. Subtract its fixed two chamber solutions and set $w_j=W_j-v$. On $I$ the trace is $d_j$, on $\Sigma$ it tends to zero smoothly, and all derivatives of the normal trace at the rim tend to zero by (HD.1) and the seam equalities. For a large finite $l$ take $m$ from (HD.5) at order $l+1$. Along a subsequence realizing a finite liminf one has a $C^l(\bar Q)$ limit $w$ with
$$
 \begin{split}
   (\Delta+b^2)w&=0,\qquad w|_\Sigma=0,\qquad
         \partial_\nu w|_\Sigma=p_E-p_Q,\\
   \|w\|_{C^l(\bar Q)}
           &\le C_l\liminf_j\|d_j^-\|_{C^m(\bar I)} .
 \end{split}                                                       \tag{HD.6}
$$
Every corner jet of $w$ through order $l$ vanishes by the same Cauchy jet calculation. This uses only a finite value at that one sufficiently high order in (HD.2). It does not require all costs to be finite. The real estimate (HD.4) follows at once by taking enough orders for the normal trace and division by $s$.

Apply HC5 only in the chamber to this field. Its possibly nonzero Dirichlet trace on $I$ stays unchanged in the deformation because the chart is fixed at $X=0$. Its zero trace on $Y=0$ is preserved. For the lift one can now take the real field itself. The residual is supported where $X\asymp t,\ Y\le L\delta$. There the finite-order Taylor vanishing and $\delta=\kappa\sqrt t$ give, including the fixed derivatives in HC5, a bound
$$
                 C_l t^{l/2-C_0}\|w\|_{C^l(\bar Q)}
$$
with $C_0$ independent of $l$. The zero-boundary inverse and local derivative bounds of HC5 add only fixed polynomial losses. Thus the continued normal trace divided by $2s$ is bounded by $C|s|^{q+2}\|w\|_{C^l}$ on the asserted joint domain by choosing $l$ sufficiently large. The analytic continuation agrees with the negative of the actual $F$ by the real identity in (HD.6), including the optional fixed multipliers. Taking the infimum gives the first line of (HD.3). HC7 proves the other two lines with that same factor.

## HD6. Scope of the test

The additional information is a bound for the true divided readings by real flat buried defects of a single positive-data approximation, with no free chamber coefficients on the right. The probes can be chosen before the buried wall is chosen. They are not incoming physical solutions for the candidate obstacle. The smallness required on the buried side is convergence in a full real norm for a sequence approximating the entire positive Cauchy pair. Matching finitely many observations, minimizing a cost at one finite truncation, or obtaining a small but nonzero buried error gives no exact instance. Lack of a smooth continuation makes a high-order version of this test infinite. No family of comparisons achieving a vanishing buried cost on an actual candidate is supplied. The result does not turn an arbitrary normalized pressure sequence into a movement of the wall.
