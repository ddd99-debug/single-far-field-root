# Full reentrant jet agreement on finite resonant rooms for a single exterior experiment

## RA1. Assertion and dependencies

Use the real envelope and local comparison of FA2 in the circular one-room construction. Here $M(x,y,z)=(-x,y,z)$, $J(x,y,z)=(x,-y,z)$, the plane is exactly $e^{iz}$, $k=1$, and $E$ is the exterior of the envelope $O$. Fix the entire experiment $O,Z,g$ as there, with $Z$ the actual outgoing total on $E$ and $g=g_1+i g_2$ its conormal from $Q$ into $E$ on $\Sigma$. The fixed choice can include the CU cap selection of FA2. We use the following notation.

* The actual smooth obstacles are $A$ and $MA$. The room $Q$ on the negative side has faces $I,\Sigma$ as in U. The exterior of $A$ consists of $E,Q,\Sigma$ together, and that of the auxiliary intersection $D=A\cap MA$ consists of $E,Q,MQ,\Sigma,M\Sigma$ together. Write $U_A,Y$ for their actual totals for the same unit plane. Both $Y$ and $Z$ are $M$-even. All constructions will also be $J$-even.
* Use the charts and coefficients of RP2, RH1, RI1 from [flow-pole.md](flow-pole.md), [flow-hierarchy.md](flow-hierarchy.md), [flow-integer.md](flow-integer.md). Keep $\alpha=3\pi/2$ for the reentrant angle and write $\delta>0$ for the small mass scaling called $\alpha$ in (U.7). Thus $\sigma=b\theta$ is arclength, $B$ the signed wall graph, $a_\mu$ the free coefficients of $\sqrt{\rho/b}\,Y$ at $\mu\in\mathcal S=\{(2j+1)2/3:j\ge0\}$. The targets $a_\mu^*$ are taken from $\sqrt{\rho/b}\,Z$ as in RI6, with all nonintegral entries zero.
* Keep the fixed four-power impedance of the Robin theorem (formula (5) in the prompt) with the prescribed sufficiently small positive coefficient and $H\ge\mathrm{Id}/2$ on the fixed face. Use the actual two Robin solves and their loss $\Phi$. The proof also works for any fixed bounded symmetric impedance of that theorem with $H\ge c\,\mathrm{Id}$.

**Theorem RA.** There are finite smooth physical rooms, in a sequence with the same $O,Z,g$ and with the topology, positive symmetric-difference lower bound and complete spectral placement
$$
                 \lambda_1<1=\lambda_2=\lambda_3<\lambda_4
$$
of U, with uniform neighboring gaps and a real $J$-even frame $v_1,v_2$ for the doublet. On **each** member the physical fields satisfy
$$
         a_\mu(Y)=a_\mu^* \quad\text{on the circle for every }\mu\in\mathcal S,
           \qquad j^\infty_\Gamma (Y-Z)|_{E}=0.                    \tag{RA.1}
$$
In particular all derivatives at the whole rim of the Dirichlet trace of $Y$ on $\Sigma$ vanish and its conormal has exactly the jet of $g$. Both real phases are included with the correct incoming normalization. In addition, along the sequence,
$$
\begin{split}
 \|\partial_n(v_1+i v_2)-g\|_{L^2(\Sigma)}
   +\sqrt\Phi+\|\gamma_\Sigma Y\|_{L^2}
   +\|\gamma_\Sigma U_A\|_{L^2}&\longrightarrow0,\\
 \|Y-Z\|_{H^1(E\cap B_R)}+\|U_A-Z\|_{H^1(E\cap B_R)}
   +\|F_A-F_{MA}\|_{C^t(\mathbb S^2)}&\longrightarrow0
\end{split}                                                         \tag{RA.2}
$$
for fixed large $R$ and every fixed $t$. The zero-extended $\delta v_i$ converge in energy to the independent reservoir modes of U. The changes used to obtain (RA.1) from the approximating rooms below can be arbitrarily small in any prescribed finite collection of ordinary graph norms, with summable costs at every fixed order. The final room has positive passage sizes. No limiting room is used for (RA.1).

In the optional CU selection the spectral exclusion of FA2 still applies. Thus even the conjunction of the full actual jet identity (RA.1) with this complete spectral placement need not make the open-face trace vanish. In this assertion the exact jets concern the physical intersection field. We claim only the indicated pressure approximation for the doublet. The chamber jet construction of FA1 is separate.

The proof uses the fixed local pair of FA2, the finite passage construction U3–U6, the spectral control of U7 and the reentrant control RP2, RH2–RH7, RI2–RI6. We verify the uniformity needed for the first entrance test of RI on these particular degenerating geometries. Fixed-member bounds for the outgoing inverse in the full energy norm would not suffice. We also check the extra linear term from keeping the entire doublet exactly at one.

## RA2. Initial rooms and the actual residual

FA2 supplies a fixed smooth local chamber pair $w$ solving the equation near $\Gamma$, with both side values zero there, whose conormal agrees with $(g_1,g_2)$ to all orders. Its signed wall jets and the exterior have the fixed five-jet of RH1 and RI1 and the smooth log-free Taylor solution of RI6. In the normalization for the formal extension of $Z$ put $G_*=2a_2^*$. The leading term multiplying $uv$ is $-G_*$ by the orientation in RP2. The strict margins from U2 and FA2 give
$$
        \min |G_*|>0,\qquad [G_*,G_*']\ \text{has nonempty simple zeros}.
$$
Indeed a constant invertible real change of the pair multiplies the bracket by its determinant and a constant positive rescaling of the angle derivative changes only its scale. The simple-zero and nonvanishing tests in those constructions are preserved in physical units.

Use the fixed layer $S$ and reservoir $\Omega$ of FA2. Let $a\downarrow0$ inside the local comparison neighborhood. Use $V_a,K_a$ of U4, in the quadrant chart of RP2 with the angular origin appropriate to $Q$. One may take this same radius throughout by the choice of charts in U4. A quantity called $O(a^\infty)$ below is $O_L(a^L)$ for each fixed $L$ along the chosen sequence. On the first exposed strip $r\le2a$ take the target pair to be $\partial_n w$ and beyond $r\ge3a$ take it to be $(g_1,g_2)$, interpolating by a smooth cutoff in $r/a$. The discrepancy from the latter pair is $O(a^\infty)$ in every fixed smooth norm by flatness. Now use (U.7) for each fixed $a$, with errors $O(a^\infty)$, e.g. below $\exp(-1/a)$ in its two observations. Require $\delta\to0$, recovery of the two reservoir modes in energy, the neighboring gaps, the independent remote derivative and the volume and compact-interior properties of U6. This is a diagonal choice among finite approximations, using only the fixed target at each given $a$ and the freedom to increase each accuracy before proceeding to the next $a$.

On the initial room let $e_i$ be the orthonormal doublet and $v_i=e_i/\delta$. Put $p_i=\partial_n v_i$ on $\Sigma$. We have
$$
    \sum_i\|v_i\|_{H^1(V_{3a/4})}\le C,\qquad
          d_a=\|g-p_1-i p_2\|_{L^2(\Sigma)}=O(a^\infty).            \tag{RA.3}
$$
Indeed the two differences from $w$ solve the homogeneous equation with zero side values in $V_a$. The cutoff energy estimate followed by the local $H^2$ estimate in the right-angle charts bounds their $H^1(V_{3a/4})$ norms and $L^2$ conormals there by a fixed power of $a^{-1}$ times their $L^2(V_a)$ norms. One can apply the fixed local Dirichlet $H^2$ estimate to a cutoff supported in $V_{7a/8}$ with commutator controlled by the previous energy estimate, as in YP2 of [flow-ports.md](flow-ports.md). The remaining face is covered by $K_a$. This proves (RA.3) without a uniform bound on the normalized modes in the reservoir.

## RA3. A uniform inverse in the scale of the observed modes

Work for now on the initial rooms. Use three variational problems, each at one.

1. Use the Dirichlet exterior of $D$ on the $M$-even subspace, with the exact outgoing condition at a fixed sphere. Write its energy form as the room form plus one half of the exterior form on $E$ with its sphere term. Traces match at $\Sigma$ and on the reflected interface, and the buried traces are zero.
2. Use the Dirichlet exterior of $A$ with the same sphere condition. Its form is the room form plus the full exterior form on $E$. The exterior value on $M\Sigma$ is zero and the value on $\Sigma$ is the room trace.
3. Use the room problem with the impedance term of that theorem and zero buried value.

For the first two problems all sources for the inverse have zero incident part. Take the forms linear in the field and antilinear in the test. Write $H_E$ for the exterior part of a field on the truncation, omitted for problem 3. In the room decompose the field as
$$
                   u=z+\sum_i c_i v_i,\qquad z\perp e_i
                         \quad\text{in } L^2(Q).
$$
Give the field space the norm
$$
       \|u\|_{\mathcal X}
          =\|z\|_{H^1(Q)}+|c|+\|H_E\|_{H^1(E\cap B_R)} .            \tag{RA.4}
$$
It is equivalent on each finite room to the energy norm. It controls the room $H^1$ norm in $V_{3a/4}$ uniformly by (RA.3), controls $\delta$ times that norm globally, and controls the $L^2$ trace on $\Sigma$ by the fixed layer estimate for $z$. Conversely the ordinary energy norm controls (RA.4) uniformly, since $c_i=\delta\int_Q u\bar e_i$ and $\|e_i\|_{H^1}=\sqrt 2$. Both occurrences of a doublet vector in the room energy form give zero when paired together. When one is paired with $z$ only the trace term with $p_i$ remains, by Green's identity. The forms are therefore bounded uniformly in (RA.4).

For forces $\mathcal F$ supported away from a fixed neighborhood of the truncating sphere we claim
$$
                  \|u\|_{\mathcal X}
                         \le C\|\mathcal F\|_{\mathcal X'}          \tag{RA.5}
$$
for solutions of each problem. The inverse exists on each finite member by the usual outgoing uniqueness and Fredholm property, or by the Robin theorem. The support convention only avoids an irrelevant inhomogeneous sphere neighborhood in the proof.

Assume to the contrary that the left side is one and the right side tends to zero along a subsequence. Let $f$ be the room trace on $\Sigma$, equal to the trace of $z$. Testing against each $v_i$, extended by zero to $E$ and with the mirror copy if applicable, gives
$$
                            \int_\Sigma f p_i=o(1).
$$
The two mixed terms in the room energy tested against $u$ thus tend to zero. In problems 1 and 2 the imaginary part of the energy identity forces the outgoing far field to tend to zero by the sphere flux, with the same positive factor $1/2$ or $1$ as for the exterior form. In problem 3 it forces $f\to0$ in $L^2(\Sigma)$ by the lower bound on the impedance.

For problems 1 and 2 take a weak limit in the fixed exterior energy space, with strong volume and trace $L^2$ convergence by compactness. Testing inside the exterior gives the homogeneous equation and the outgoing sphere condition in the limit. In fact the solutions are homogeneous near the sphere and extend outward by the outgoing condition. The exterior continuation is continuous from the sphere trace to local energy on fixed outer annuli by the spherical inverse. Thus the far field of the limit vanishes and Rellich and continuation give zero throughout $E$. The sphere values and derivatives converge strongly there by interior estimates on the extended annuli. In particular $f\to0$ also in these problems.

Extend $z$ by zero across the buried boundary into the fixed negative half housing. This is bounded in $H^1$ since that trace is zero and the layer reaches the exposed face. Its plane trace is zero, and its remaining outer trace tends to zero in $L^2$. As in U11 a subsequential weak limit with strong volume $L^2$ convergence is supported on $\bar S\cup\bar\Omega$ by the volume convergence and has restrictions in $H^1_0(S),H^1_0(\Omega)$ by zero extension across the housing boundary. Compact interior tests in these two sets give the homogeneous Helmholtz equation for that limit. Indeed they have bounded $\mathcal X$ norm, and the subtracted modes are homogeneous. The first Dirichlet level of $S$ exceeds three and orthogonality to the entire reservoir doublet passes to the limit by convergence of $e_i$. Hence the limit is zero. Taking real parts in the energy identity now gives vanishing of the gradient norms of $z$ and $H_E$ as well, since the mixed terms, volume masses, sphere terms and impedance work in the corresponding problems all tend to zero.

Finally take two fixed smooth trace tests compactly inside the open face with independent pairings with $g_1,g_2$. Such tests exist by pure-wave independence, or by the leading near-rim directions and (RA.3). Lift them in the unchanged layer and in $E$ as appropriate, with bounded energy. Testing gives $\sum_i c_i p_i\to0$ on these two tests since the other terms vanish. Their matrix tends to an invertible one by (RA.3), so $c\to0$. This contradicts normalization and proves (RA.5). The argument uses a scaled coordinate for **each** resonant state. It makes no assumption of bounded global normalized mass.

In problems 1 and 2 take as initial comparison the field given by $Z$ on $E$ and $v_1+i v_2$ on $Q$, also reflected on $MQ$ for problem 1. For problem 3 take $v_i$ for real load $g_i$. Each comparison has residual bounded by $C d_a$ in $\mathcal X'$, with only the real interface mismatch in problem 3 and the complex mismatch in problems 1 and 2. This follows by integration by parts with $n$ from $Q$ into $E$ and the zero traces of the comparisons. The comparison norms in $\mathcal X$ are bounded uniformly. Thus the actual solutions differ from these comparisons by $O(d_a)$ in (RA.4).

## RA4. The retuned chart and the weighted outgoing bound on it

Use a real $J$-even buried graph change $\xi$ at $0<r<a/16$, flat at $r=0$, with its reflected copy. Use the pullback of RP2 in wedge variables, adding $\xi(-V,\sigma)$ to $u$ and $\xi(-X,\sigma)$ to $v$ on the respective negative signs, multiplied by a cutoff equal to one for $r<a/8$ and zero for $r>a/4$. This map is identity in $E$ and on the exposed faces. It respects each sector and gives the same coordinates as RP2 on the changed short tube. Its $C^1$ change is bounded by $C\|\xi\|_{C^1}$ since the cutoff derivative is multiplied by a function vanishing at zero. Its higher derivative bounds at each fixed order cost at most fixed powers of $a^{-1}$ times ordinary graph norms. Use disjoint fixed remote controls in the buried reservoir as in U7. Let $\lambda(\xi)\in\mathbb R^3$ be the vector of these motions restoring the whole doublet. Then, writing $v_i(\xi)$ for the continued frame of fixed interior moments divided by $\delta$, we have in the pulled coordinates
$$
\begin{split}
          |\lambda(\xi)| &\le C\delta^2\|\xi\|_{C^1},\\
          \|v_i(\xi)-v_i(0)\|_{H^1(Q)}
                         &\le C\|\xi\|_{C^1}.                       \tag{RA.6}
\end{split}
$$
These estimates hold on a small fixed $C^1$ ball and for the corresponding multilinear derivatives with fixed-order constants, preserving the factor $\delta^2$ in the first line.

For clarity, apply the U7 bordered problem with fixed interior moments on $\Omega$. The neighboring spectral gaps and the nonsingular moment matrix give the uniform bordered inverse. The form change with $\lambda$ fixed at zero is supported where each initial column before division by $\delta$ has energy $O(\delta)$ by (RA.3). It costs $O(\delta\|\xi\|_{C^1})$ in global energy of the columns. The symmetric matrix in (F.8) therefore changes by $O(\delta^2\|\xi\|_{C^1})$ by integration of its derivative. Its three-control derivative is uniformly invertible. Small form perturbations in the disjoint charts have bounded derivatives by the energy inverse and geometric series, so the contraction in the three remote variables gives the first line. Their change costs $O(|\lambda|/\delta)$ in global energy after division, proving the second line. The same estimates hold in a small complex ball by matrix inversion and the same contraction, giving the derivative bounds on a smaller ball. In particular the entire retuning map is controlled in the high angular estimates below by the $C^1$ norm of its arguments, even when the chart varies with $a$. All other spectral gaps required in U7 stay open. The two modes remain even by the choice of moments and symmetry.

Measure the field in the fixed initial (RA.4) norm after pullback. A central form perturbation of each problem in RA3 has operator norm $O(\|\xi\|_{C^1})$ from $\mathcal X$ to $\mathcal X'$ by the local bound there. The remote form perturbation has norm $O(\delta^{-2}|\lambda|)$ using two global energies. Therefore (RA.5) persists by a geometric series, uniformly in the retuned chart, with all new form sources still supported away from the truncating sphere. Equivalently, apply (RA.5) on the initial domain with the change of form moved to the right, and absorb its norm on the left. For a **remote derivative alone** with parameter vector $\lambda'$ this gives, for the zero-incident change of a bounded field in (RA.4),
$$
                     C\delta^{-2}|\lambda'|                       \tag{RA.7}
$$
as a bound in the same norm. For the true solutions use the initial comparisons of RA3. Their pulled residuals are now $O(d_a+\|\xi\|_{C^1})$. Consequently (RA.2), apart from the first pressure term, holds with that bound on its left hand sides. This uses the fixed trace estimates, the bounded $H$ and the sphere representation in the common exterior for all angular far-field derivatives.

For the normalized doublet conormal the extra error is bounded by $C a^{-C_0}\|\xi\|_{C^2}$ if this is sufficiently small, with fixed constants independent of the passages. In detail, the frame difference has zero Dirichlet values in the pulled layer and global energy as in (RA.6). On the changed part of the layer the initial normalized field has $H^2$ norm at most a fixed power of $a^{-1}$ by (RA.3) and a cutoff estimate. The local right side for the difference in the changed equation is the divergence form perturbation applied to that initial field, of $L^2$ norm bounded by a fixed power of $a^{-1}$ times $\|\xi\|_{C^2}$. Use a cutoff of the difference equal to one near the whole exposed face in the fixed layer, supported away from the reservoir and the inner face except on $I$ near the seam. Its commutator is bounded by the difference energy. The fixed-layer $H^2$ estimate for this cutoff persists by absorption of the small $C^1$ coefficient change from the $C^2$ chart change. More explicitly the cutoff can be chosen zero near all other layer edges so that only the smooth and right-angle charts just used enter the estimate. The trace theorem bounds the conormal of the difference, and the additional transformed matrix on the initial field costs the same bound. This proves the asserted estimate including the change of conormal. The initial normalized size off this collar in the reservoir never enters it.

We record the dependence of the local expansions on this chart. In all estimates below a factor called polynomial in $a^{-1}$ means $C a^{-d}$ at each indicated finite collection of orders, with $d,C$ independent of the small mass $\delta$ and the passage geometry. The constants can change with the orders.

* Angular energy estimates for $Y$ follow exactly by the pulled flow of RP2 with its angular generator equal to $\partial_\sigma$ for $r<a/3$ and zero for $r>a/2$ in the reference chart. All differentiated forms are supported where (RA.4) controls the local energy, with at most polynomial factors in $a^{-1}$ from cutoff derivatives. The field in (RA.4) itself is bounded. The proof also applies to the regular outgoing corrections of RH3, for their local source with zero incoming data. In particular for $R_s=s^{2/3}/4<a/16$ the local dual energy cost of their cutoff forcing is at most $C_m R_s^{-\mu}\|\psi\|_{C^{d_m}}$ by side Poincaré and the local bound in (RA.4). Thus (RH.7) holds with polynomial constants, as does its remainder. Lower-branch normalizations use the same finite jets. For the room modes use the local homogeneous Dirichlet equation and (RA.3), (RA.6), or differentiate the bordered form after the same cutoff angular flow. In this last proof each differentiated source uses only the bounded local energy of the divided frame and previously bounded lower derivatives there. The interior moments do not change under the flow. The bordered inverse bounds the resulting derivatives without an inverse mass factor.
* The cylinder estimates of RP2 on the shorter initial tube have the same polynomial dependence. One can first put $r=a t$ and use fixed smaller $t$ intervals. The transverse energy is scale independent, side Poincaré bounds the zero-order cylinder norm, the extra longitudinal terms acquire $a^2$, and the coefficients have the same bounded Taylor expansions in $t$ with the indicated chart bounds. Returning to $r$ through a fixed weight costs only powers of $a^{-1}$ and logarithms. The fixed-length stripped expansions in $r/R_s$ for (RH.7) or $r/s$ for (RH.16) continue to have the scale factors given there. This argument applies also to derivatives in the angular variables, using the preceding energy estimates. When differentiating in $\xi$, (RA.5)–(RA.7) give the same estimates as RP2 for one and two variations with the prescribed graph norms. The form equations then have terms supported in both parts of the chart. Angular differentiation by the local flow hits no remote coefficients, and every parameter derivative of the retuning uses the factor $\delta^2$ to cancel the cost of (RA.7). Products involving a remote form and a field variation obey the same bound by (RA.4). These estimates preserve the angular interpolation of RP2, since at each fixed order the extra cutoff constants are independent of the angular frequency bound. In particular for growing angular order there is still a fixed additive loss in the growth exponent in (RH.16), with order-dependent polynomial constants.

## RA5. Why remote spectral retuning leaves the reentrant pivots intact

Take a step as in RH3–RH6, RI3–RI5 on the retuned chart, with profile scale $s$ and unchanged tube of radius $R_s=s^{2/3}/4$. A direct variation $h=\mathcal H_s\mathbf h$ without retuning has exactly the derivative computed by (RH.5), (RH.9), (RI.6). Here and below the profiles use the enlargement described momentarily. This direct variation is allowed inside the field derivative whether or not the doublet levels move. The extra term on the retuned manifold is the remote field derivative due to $\lambda'(\xi)[h]$. A mere estimate by $\delta^2\|h\|_{C^1}$ would be too large. We now show the cancellation for this term.

At the exact doublet, the derivative of its symmetric level matrix in the direct direction is, up to sign and a uniformly bounded change of basis, the matrix with entries
$$
     \delta^2\int h(r,\sigma)\,q_i(r,\sigma) q_j(r,\sigma)
                                                      \,dr\,d\sigma ,
    \qquad q_i=\partial_N\big(\sqrt{\rho/b}\,v_i(\xi)\big)|_I .     \tag{RA.8}
$$
Indeed the bordered columns are combinations of the exact eigenfunctions since the restored matrix is zero. The moment matrix and its inverse stay bounded. Differentiating the Dirichlet form as in (F.8) gives the boundary product with normal speed, by integration by parts on the supported smooth wall patch. The graph slope factors of the speed and area cancel, and the remaining area factor $\rho/b$ is precisely the product of the two conjugations. The sign of $N$ does not matter for this product. Multiplication by the inverse remote matrix derivative gives the same bound for the parameter derivative. The inverse remains bounded in the retuned chart.

In the right-angle quadrant the two functions in (RA.8) come from actual regular homogeneous solutions with zero sides. Their product on the ray has only integer powers with possible logs, starting at $r^2$. It has **no logs at $r^2$ or $r^4$**. To see this directly, the free chamber degrees are $2,4,6,\ldots$. At degree two the leading polynomial is a multiple of $uv$. There is no shift one. At degree four a particular solution of the constant potential and angular forcing is a multiple of $(u^2+v^2)uv$, with zero straight side traces. The two side errors from displacement of the leading term are equal multiples of $B_3 r^4$, and a multiple of $\Re(u+iv)^4$ cancels both. This uses exactly the same signed cubic coefficient on the two rays. Any remaining free term of degree four is ordinary. Passing to the flattened chart and differentiating the normal now proves the claim. For any fixed power, the finite expansion with bounded remainders follows by the same cylinder proof in the right-angle quadrant, using RA4. In particular retain all product powers through degree 17, with remainder $O(a^{-d}s^{17+1/2})$ on the working annulus. For this estimate take a sufficiently high fixed low bound on the chart, increasing the orders in RI5 once independently of the terminal list. It is enough to take the union of all possible finite log orders at these powers, omitting logs known to be absent.

Include these product pairs in the radial Gram list of RH4 and RI3. None is selected by a profile. Indeed among the selected ordinary powers, only $4/3$ is strictly positive. The selected positive powers with log order one are $16/3,8/3,4/3,4,2$. Only the last two are integral and they have just been excluded for the product. The same cancellation holds for both profiles in (RI.6). The enlarged finite Gram inversion costs the same powers of $s$ as before, with possibly larger log polynomials. Thus
$$
   |\lambda'(\xi)[\mathcal H_s\mathbf h]|
         \le C_m\delta^2 a^{-d_m}s^{8}\|\mathbf h\|_\infty .       \tag{RA.9}
$$
Here the radial measure contributes $s$, the maximum cost of the profiles is $C_m s^{-10}$ after absorbing their logarithms, and the remainder has power $17+1/2$.

By (RA.7) the remote contribution to the field derivative has norm at most $C_m a^{-d_m}s^8\|\mathbf h\|_\infty$ in (RA.4). It is homogeneous near the rim, and the same estimate with order-dependent polynomial constants holds for the finitely many angular derivatives needed in the extraction of the list. Indeed the forcing is entirely remote and the differentiated cutoff-flow equations use that bound and the chart bounds of RA4. At growing angular orders on the finite iteration include the angular growth factors of (RH.22) in that estimate. Extract on the unchanged $r<s/2$ tube, or equivalently set $r=s t$ there and apply the strip argument of RH5. At fixed list and $L^2$ output this costs $C_m a^{-d_m}s^{-1}N^{d_m}$ including all log-polynomial changes of scale, where $N=s^{-1/B_0}$ is the angular cutoff of RH5. The weight $s^\mu$ is used on **each** output. Increase $B_0$ for this list to make $N^{d_m}\le s^{-1}$. The extra derivative is then bounded even in the strong $L^2$ norm by
$$
                          C_m a^{-d_m}s^6\|\mathbf h\|_\infty .
$$
For the weak estimate one may use this bound directly at all the current states satisfying (RH.22). Thus (RH.14) holds on the retuned charts, with the identical main operator and polynomial constants. For (RH.16)–(RH.17) use the ordinary chart estimates of RA4 without any moment gain, including the two-derivative bound on $\lambda$. The power $D_*=2j_0+36$ of RI5 still works after increasing $j_0$ for the fixed low expansions. This proves the required estimates also for the true nonlinear trial changes, whose spectral corrections are recomputed from the full matrix at each trial.

The free field data and the target are $J$-even. The diagonal main operator is equivariant for $\sigma\mapsto-\sigma$ by its formulas, or by the same reflection in the differential and resolved coefficients. For an even target use the average of the real angular right inverse in RH4 and RI4 with its reflected output. The average solves the same equation and has the same estimates. Use even Fourier cutoffs and minimize in even triples throughout. There is no lost interval condition at an endpoint fixed by reflection.

## RA6. The entrance threshold is reached and all jets are realized

We first verify at the initial rooms that, for every fixed $m,k$,
$$
            \max_{\mu\in\mathcal S_m}
                  \|a_\mu-a_\mu^*\|_{C^k}=O(a^\infty).            \tag{RA.10}
$$
By RA3 the discrepancy $Y-Z$ has $L^2$ norm on the common truncated exterior bounded by $C d_a$. For fixed nonexceptional weight $P>m+1$ the two complete finite expansions have polynomial constants there by RA4 and the fixed smooth exterior. Use the annulus argument of RI6 on a shared closed subsector strictly inside $\pi/2<\phi<\pi$, at radius $t<a/16$. The $L^2(d\phi\,d\sigma)$ coefficient bounds for the differences through weight $m$ cost at most
$$
         C_P a^{-d_P}(1+|\log t|)^{d_P}t^{-m}(d_a/t+t^P).
$$
This follows by the finite power-log duals on $1<r/t<2$ with lower degrees included. The difference of the integer jets is measured against the formal polynomial continuation of $Z$, which uses precisely the same signed wall jets on this sector. For any specified power of $a$ first set $t=a^T$ with fixed $T$ large enough for the last term, then use (RA.3) at the required power. Interpolation with higher angular estimates, again at most polynomial in $a^{-1}$, gives any fixed derivative bounds with the same freedom in the power. Subtract the known forced lower terms successively and project the remaining sine coefficient on that subinterval as in RI6. This proves (RA.10).

It follows that the tests in (RH.2) hold with uniform margins on the initial rooms. The finitely many bump tests of RI4 can be chosen once, at the limiting coefficients determined by $Z$. Indeed their proof uses only the limiting finite formal jets, nonvanishing and the simple zeros, and the leading calculation (RI.14). Every selected bump has support in the interior of its interval and its reading converges by (RA.10). Thus these tests, with the simple-zero neighborhoods, remain strict for all large initial indices. They remain strict also if the subsequent total motion is sufficiently small in a fixed high finite norm, with required smallness at worst a fixed power of $a$ by the fixed-order shape estimates in RA4.

Here is the choice of the initial iteration scales. Prescribe the desired ordinary motion order $k$, first taking it at least as large as the low orders of RA4–RA5 and RI5. Choose the low parameters of RI5 and (RH.19), in particular $L_0$ so large that $L_0-p_*/2-11-2k>0$, then $m_0>2L_0+50$. Apply the initial induction of RH6 for this list with the changes of RI5 and RA5. For this induction fix one $P'>2L_0+4$ in (RH.23). All required numerical estimates in that proof have polynomial constants in $a^{-1}$. We give the details governing this assertion.

1. The formal coefficients and the fixed radial Gram inverses use the initial common chart, independent of $a$ near the rim. The fields and the local inverse corrections through the required finite orders have the polynomial bounds of RA4. The tests and lower denominators in the angular inverse have uniform margins. The ordinary graph estimates are those of (RH.21)–(RH.22) with the two extra powers of RI5, since the moving reservoir vectors are estimated separately by (RA.6).
2. The interpolation in (RH.18), the Fourier tail estimates of (RH.24) and the finitely many linear corrections for this $P'$ involve finitely many products, sums, powers and fixed finite linear operators with the preceding bounds. Constants stay polynomial. The correction exponents are fixed in advance. In passing to the small contraction factor $s^{1/4}$ there is positive slack since the strong error uses $s^{1/2}$ and the low-frequency cost uses at most $s^{-1/8}$. The retuned contribution is covered by RA5. The nonlinear Taylor error has the same fixed power budget as in RI5, by RA4. Thus the requirements to absorb constants in the initial proof are finitely many inequalities of the type $C a^{-d}s^\epsilon\le c$ with $\epsilon>0$. This includes fitting the unchanged tube well inside the designated chart and preserving the finite margins. In the last induction inequality the slack is $2L_0-p_*-3L_0/2>0$.
3. Take $s_0=a^T$, $N_0=s_0^{-1/B_0}$, with $T$ fixed sufficiently large for these finitely many requirements. The induction and (RH.25), with exponent $L_0-p_*/2-11-2k$, allow the cost in $C^k$ to be below any prescribed fixed power of $a$ by increasing $T$ once more. At this fixed choice the initial mismatch is at most $s_0^{L_0}$ for all sufficiently small $a$ by (RA.10). The increasing scales $N_{j+1}=N_j^{3/2}$ preserve the absorption requirements. This uses no estimate on how small $\delta$ has become compared with $a$.

For clarity the minimization at each step is the actual nonlinear minimization (RH.20) with the weighted mismatches of RI3 and the full retuning. It uses compact finite-dimensional even controls. Its value satisfies the initial (RH.23) as just proved, and for each higher fixed $P'$ the same inequality eventually on the same run by the finite-order estimates for that member. RH6 therefore gives rapid decay in $s_j$ and absolute summability in every fixed ordinary graph norm. The remote controls have summable increments by (RA.6), and their charts are fixed and smooth. The entire initial list is restored exactly by the unweighted coefficient convergence of RH6.

Now hold this finite member fixed. For every further frequency use the new actual smooth chart as reference for that list. The old entries agree exactly so the first weighted error for the enlarged list is $s_0^m\|a_m-a_m^*\|_2$, below $s_0^{m/2}$ for sufficiently small $s_0$. Constants for the smooth reference may by now depend on the member and the list. The retuned manifold remains in the same small ball, its center for evaluating $\lambda$ still the original room. The derivative estimates and the vanishing moments of RA5 apply since all changes are flat at the rim and the short tube for each step is unchanged relative to the current list reference. Thus RI5 and RH7 apply with $L=m/2$, preserving the low margins and with arbitrarily small summable budgets through the increasing orders $\lfloor(L-p_*/2-12)/2\rfloor$. We may take $m_0$ sufficiently large to cover $k$ already in the first such budget. The limit is smooth, has the same signed wall jets and satisfies the exact full list (RA.1). The second assertion of that formula and the conormal statement follow by RI6. These are actual differentiated asymptotic expansions to every order.

Finally choose the initial motion budget smaller than $a^{C_0+2}$ in RA4, or any higher fixed power requested. Then (RA.2) follows from RA3–RA4. Geometry is preserved by the supported small diffeomorphisms on the fixed collars and remote controls, and the scaled energy limit follows from (RA.6). This proves Theorem RA. One can make the budget tend to zero in every fixed ordinary norm along a diagonal sequence by prescribing increasing $k$ before each choice of sufficiently small $a$.

The proof gives neither a uniform inverse for a limiting physical room nor equality of $Y$ and $Z$ on an open set. The remaining condition for a mirror match in this formulation is $\gamma_\Sigma Y=0$ on the whole open face, by K2 of [flow-core.md](flow-core.md). In the cap-excluded selection even the exact jet and small-loss properties here leave this trace nonzero on every member. Status of the general matching question remains OPEN.
