# Three simultaneous two-phase aperture tests on one wide chamber

HM author proof, supplement to [rooms-bridge.md](rooms-bridge.md). The transmission of the plane derivative in that proof would require $h_I=0$ at a true mirror match. The two restrictions of the room mode would then have Neumann data on the aperture. Each of the two mixed eigenspaces and the assembled Dirichlet eigenspace would need both real quadratures. Here we tune all three requirements on their dimensions, including the correct symmetries. Even on those same bodies the physical pressure has the strict sign (L1).

## 1. Statement

For any prescribed positive frequency and real unit incidence direction, there are finite legal mirror and half-turn pairs in the strip construction, with one connected hidden aperture $I$ and one bounded joint fluid $H$. The main aperture, the large reverse chamber of §7.1 of the strip proof and its neck can exceed any prescribed finite number of wavelengths in size. There are also three small aperture lobes with thin connections. There is no claim that every passage is wide.

At the prescribed $k^2$ all of the following hold on **one** such pair.

* The real Dirichlet eigenspace of $Q$ has dimension exactly two, both modes $J$-even.
* The real eigenspace of $Q_-$ with Dirichlet data off $I$ and Neumann data on $I$ has dimension exactly two, both modes $J$-even.
* The real Dirichlet eigenspace of $H$ has dimension exactly two, both modes even under $M$ and $J$. Thus $Q_+$ with Dirichlet data off $I$ and Neumann data on $I$ likewise has just two real modes.

In particular, at this one frequency the three complex dimensions
\[
       \dim\ker(C_+ C_- -1),\qquad
       \dim\ker(C_-+1),\qquad
       \dim\ker(C_++1)                                             \tag{S1}
\]
all equal two. The last two spaces need not coincide. At this experiment there is no common solution of (4). The complete complex far fields differ, and the four real quadratures of the two actual fields are independent on $H$. We will also show that the last two spaces in (S1) can be made disjoint except for zero. These are dimension and pressure tests with a genuine cavity. We do not infer positive reachability of the actual $\beta$.

Use $e^{ikz}$ and the housing coordinates in the strip proof before rescaling. Choose $b$, then $a$ and $\varepsilon$ as there, making $kb$ sufficiently large. The small auxiliary parameters in this proof are distinct from the visible aperture radius $\varepsilon$. An extra finite avoidance in choosing the tuned frequency is specified next.

## 2. Reference dimensions

Put $\Lambda=k^2/\pi^2$. In the overlap well away from the strip, visible bay and main aperture we will use three auxiliary planar rectangles $D_j$ centered at $(y,z)=(0,z_j)$, with sides $B_j,C_j$ in $y,z$. Index the rectangles by the target symbols $j=-,Q,H$. For the moment model the back by $x=-6$. The three reference tests at **each** rectangle concern
\[
  (-6,0)\times D_j,\qquad (-6,h_j)\times D_j,\qquad
                         (-h_j,h_j)\times D_j,                    \tag{S2}
\]
in the order negative mixed, assembled Dirichlet and hidden Dirichlet. The mixed top $x=0$ is the only Neumann face.

Choose
\[
 \begin{array}{c|c|c}
 j & h_j & \mu_j \\\hline
 - & \pi/(8k)<h_-<\pi/(4k)&1/144\\
 Q & \pi/(8k)<h_Q<\pi/(4k)&1/(6+h_Q)^2\\
 H & \pi/k<h_H<2\pi/k &1/(2h_H)^2
 \end{array}
 \qquad
 B_j^{-2}=\frac{3(\Lambda-\mu_j)}{35},\qquad
 C_j^{-2}=\frac{8(\Lambda-\mu_j)}{35}.
\]
All the lateral lengths and positive heights are $O(1/k)$. At the target the first $x$ mode gives the double level $k^2$, with lateral indices $(3,1),(1,2)$. These are precisely the positive solutions of $3n_y^2+8n_z^2=35$. The $y$ sines are even and the first $x$ sine on the doubled hidden box is even.

Make the remaining choices so the other two tests at each rectangle miss the level, and every target double is isolated from all other modes. To check this explicitly, put $a_n=(3n_y^2+8n_z^2)/35$. A coincidence is
\[
        \mu(n_x)+a_n(\Lambda-\mu_j)=\Lambda,                     \tag{S3}
\]
with $\mu(n_x)$ equal to $(n_x-1/2)^2/36$, $n_x^2/(6+h_j)^2$ or $n_x^2/(2h_j)^2$, respectively, for positive indices.

For the first target a non-prescribed coincidence in the first box would require $a_n\ne1$, so (S3) forbids only finitely many values of $\Lambda$ in a compact interval about the large selected bay frequency. In fact the indices there are bounded by positivity and the lower bound for $\Lambda-1/144$. Fix $a$ with (B3) of [rooms-bay.md](rooms-bay.md). The real tunings $k_\varepsilon^2$ of (B8) are strictly below $3\pi^2/(2a^2)$ and tend to that number as $\varepsilon\downarrow0$, so this finite avoidance is possible with both required physical signs. Next vary $h_-$. The second box coincidences each exclude at most a single value. The third box is above the prescribed level by its vertical ground frequency.

For the $Q$ target vary $h_Q$. The third box is again above the level. In the first box (S3) is nonconstant in $h_Q$ because $a_n>0$. In the second it is an identity only for $a_n=n_x^2=1$. For the $H$ target vary $h_H$. The first box condition is nonconstant, the third gives an identity only for the prescribed pair, and in the second box the rational equation has an uncancelled pole at $h_H=0$. Thus the countably many exceptional values in the three intervals can be avoided. From now on these choices are fixed. All gaps needed for the individual finite boxes are strictly positive. No uniform gap as $k$ increases is used.

## 3. Actual back, local controls and the separated spectra

Choose an open smooth rounded rectangle $R$ inside
\[
        |y|<b/2,\qquad -14+3b<z<-14+7b ,
\]
containing neighborhoods of the three centers with $z_j=-14+\gamma_j b$, $\gamma_j=3.5,5,6.5$ respectively. For large $kb$ all rectangles and their support neighborhoods fit disjointly well inside $R$. Use the physical finite fitting of [rooms-bridge.md](rooms-bridge.md) through §7.1, taking $\tau$ small and the analytic approximation sufficiently accurate. On a fixed neighborhood of $\bar R$ the fitted $f<0$, $g$ can be made arbitrarily close to $6$ in $C^4$, and $f$ is close to $-1/2$. We have dropped the subscripts on the fitted sheets. The visible pressure sign at this fixed $a,\varepsilon,k$ holds for all sufficiently accurate finite choices. The required $C^4$ tolerance for $g$ here will depend only on the isolated rectangle tests and their controls.

Replace $-6$ in (S2) by $-g(u)$, $u=(y,z)$. For each rectangle choose three small $J$-symmetric pairs of disjoint smooth nonnegative bump velocities on its upper $z$ side, inward of the corners and away from $y=0$. Extend them in the plane to a narrow neighborhood of that side, acting in the $z$ direction. The three pairs for a rectangle give three scalar control parameters. Write $\psi_\alpha$ for the identity plus their linear combination on the plane, using all nine parameters on the three separated rectangles. For sufficiently small parameters these are diffeomorphisms, commuting with $J$ and equal to the identity near $\partial R$ and the center line $y=0$. The rectangular domains move by replacing $D_j$ with $\psi_\alpha D_j$, using the same $g$ in physical coordinates and leaving the tops at $0,h_j$ unchanged.

Here is the rank calculation including the mixed case. Use the inverse of the positive Laplacian and the rank-two cluster at $\mu=k^{-2}$. Pull it unitarily to the fixed reference box. For a small graph perturbation of the bottom take an $x$ motion equal to the required shift near $-6$ and zero near the top. Together with the planar maps this preserves the respective form domains under pullback. The gradient coefficients and Jacobian of the pulled-back forms, with the square root of the Jacobian for unitary $L^2$ identification, are continuously differentiable in the parameters and $C^4$ graph near the model. Dirichlet faces supply Poincaré and the forms stay coercive. The inverse identity for form operators and the contour formula for the spectral projection therefore give $C^1$ dependence of the transported inverse $K$ and projection $\Pi$. With $\phi_i$ the real orthonormal target modes use the three independent entries of
\[
           \left\langle (K-\mu)\Pi\phi_i,\Pi\phi_j\right\rangle . \tag{S4}
\]
At the box the differential under normal speed $V_n$ is
\[
                        k^{-4}\int V_n q_i q_j ,                 \tag{S5}
\]
where $q_i$ are the normal derivatives on the moving vertical Dirichlet side.

Indeed derivatives of the basis terms vanish in (S4) at the double level. The inverse derivative on the double space is $-k^{-4}$ times the derivative of the gradient form minus $k^2$ times the mass form, with that difference inside the factor. This follows by differentiating the inverse identity, using $K\phi_i=k^{-2}\phi_i$. One can switch from the unitary to plain composition for the difference of forms because derivatives of the argument factors cancel by the eigen-equations. For spatial velocity $V$ the derivative of that difference evaluated at $\phi_i,\phi_j$ is the volume integral of
\[
 \operatorname{div}V\,(\nabla\phi_i\cdot\nabla\phi_j-k^2\phi_i\phi_j)
      -\nabla\phi_i\cdot(DV+DV^\top)\nabla\phi_j .
\]
It is the flux of
\[
 V(\nabla\phi_i\cdot\nabla\phi_j-k^2\phi_i\phi_j)
   -(V\cdot\nabla\phi_i)\nabla\phi_j
   -(V\cdot\nabla\phi_j)\nabla\phi_i
\]
by the two equations. The normal component is $-V_n q_i q_j$ on the Dirichlet side. The tangential velocity on the possible top Neumann face gives zero flux there because both normal derivatives vanish. The explicit box modes are smooth through the edges, so this proves (S5) without a mixed edge formula.

On the controlled side both mode derivatives have the same first longitudinal $x$ factor. Their ratio where defined is a nonzero constant times $\cos(3\pi y/B_j)/\cos(\pi y/B_j)$ or its reciprocal. The first expression is nonconstant on any interior subinterval of $0<y<B_j/2$. Choose three distinct ratios there. Integration in $x$ gives a strictly positive common factor, and pairing the symmetric bumps doubles each contribution. By the Vandermonde determinant, sufficiently narrow unit-integral bumps give rank three in (S5).

The implicit function theorem therefore places each entire target cluster exactly at $k^2$ for every sufficiently close $g$, at small controls $\alpha^0$ where the differential still has full rank. The other two tests at each rectangle still miss the level. This choice needs only the box gaps, so we can and do fix the physical fit sufficiently accurate for this step. The rank-two spaces retain their parities, because the projections commute with the reflections and the projected box modes remain a basis. For the hidden test use the symmetric doubled box in the pullback.

## 4. Main domains and finite smooth connections

For the comparison limit delete the closed vertical column over $\bar R$ from the original $Q_-$ and $Q$ of §7.1 of the strip proof. Call the resulting negative and assembled domains the main domains, and keep the original $H$ as the main hidden domain. They are Lipschitz and connected. The column is in the interior of the annular part of the footprint, with a strictly positive graph gap there, so it adds only the two transverse joins of a vertical side to smooth graphs. The remaining base is connected, the positive chamber is unchanged and the aperture is still the original $I_0$. The main domains are used only as components of a limit.

Ensure that these three main-domain tests miss $k^2$. First enlarge the positive chamber slightly on an unused smooth graph patch and its $J$ image away from strip and bulb. This makes the main hidden and assembled Dirichlet domains strictly increase. Next enlarge the negative room by a small upward motion on an unused buried negative graph patch outside $\bar R$, keeping the graph strictly negative and away from the strip. The main negative mixed problem now has strictly decreasing indexed eigenvalues, and the assembled levels already away from $k^2$ can be kept away by smallness. To justify strict decrease, each earlier form space embeds by zero into the later one with the same mass and energy, including in the mixed case because the aperture is fixed and the changed boundary is Dirichlet. If the $i$-th level were unchanged, a nonzero combination of the first $i$ earlier modes could be chosen orthogonal to all later modes strictly below that value. Equality of the resulting Rayleigh quotient with the threshold would give a later eigenfunction vanishing on the added open set, impossible by connectedness. Avoid at most countably many parameters. The negative motion does not change $H$. These small changes can be performed on the actual body, since their supports are away from $\bar R$ and the visible faces. Retain the same symbols $f,g,I_0$ off the overhang.

We now construct the finite members converging to the union of the respective main domains and the three boxes of §3. We first describe the zero-control geometry. Let $s>0$ tend to zero, much smaller than each lateral length. Add to $I_0$ the three rectangles joined to it and each other by one strip $|y|<s$ running from just inside the top of $I_0$ through the centers of the rectangles to the last center. Smooth the transverse corners and rectangular corners within $o(s)$, retaining the straight controlled portions and $J$. The top of the initial aperture is transverse to the connecting sides near $y=0$ by the accurate smooth fit. The result is one smooth disk $I_s$.

Keep the upper back $g$. In the region of these changes choose the lower graph $f_s$ as follows.

1. Away from shrinking collars use $h_j$ on $D_j$ and a positive height $s$ on the new joining strip outside the rectangles. In $\bar R$ away from those pieces and their collars use $-g+s$. Across the edge of $R$ away from the connecting strip interpolate between that negative value and the original negative graph in a shrinking collar.
2. Near the new boundary of $I_s$ take signed distance, positive inside the new aperture, in a tubular collar thin compared to $s$ and to its own admissible smooth distance radius. Blend to the preceding values by smooth convex cutoffs on each side. All transitions can have widths tending to zero. Use the original graph away from the new pieces, including along the old aperture except in shrinking neighborhoods of the join. Where the collars return to the old aperture boundary its original defining function and signed distance have the same signs and the same gradient there, so a convex interpolation retains the slope. These prescriptions can equivalently be joined by a smooth partition of unity away from the zero contours, using the common strict signs. Retain $J$ throughout.
3. In particular $-g<f_s<g$ on the altered compact region and $|\nabla f_s|=1$ on the new aperture boundary. At the controlled straight portions the gradient is a signed unit vector in the $z$ direction. The narrow region between $-g$ and $-g+s$ is negative fluid. It prevents a disconnection of the real room at finite $s$.

For the nonzero controls use the following ambient motion, which keeps the filled envelope exactly fixed as a set. Send $u$ to $u'=\psi_\alpha(u)$ and set
\[
 x'=x+\operatorname{sgn}(x)\chi(|x|)\,[g(u')-g(u)]
                    +x\theta(x)(m_\alpha(u)-1),
 \qquad m_\alpha(u)=|D\psi_\alpha(u)^{-\top}e_z|^{-1}.            \tag{S6}
\]
Here $e_z$ is the planar unit vector in $z$. The motion is the identity outside the control supports in the plane. Choose $\chi=0$ up to $3$, $\chi=1$ from $4$ on, and $\theta$ smooth and even, equal to one near zero, supported in $|x|<\min_j h_j/2$. The map is increasing along each fiber for small controls, sends $\pm g(u)$ to $\pm g(u')$, fixes the prescribed top heights, and commutes with both reflections. It does not alter the inside of the main aperture or the connecting strip near $y=0$. On the moving inner contour, the transformed gradient is $m_\alpha D\psi_\alpha^{-\top}\nabla f_s$, still of norm one. The transformed limiting boxes have precisely the domains used in §3.

These are legitimate finite materials. Over the modified region the two smooth sheets enclose intervals of positive width and their common center is positive. They join the unchanged material without a cut. The old large bulb and its clearances are untouched. Thus each own exterior is connected, the material remains connected and its entire smooth embedded wall remains connected and one-sided. The graph changes are compactly inside the original projected outer zero contour. The aperture is one disk, still surrounded by overlap, the central fluid over it joins the old bulb, and there is exactly one bounded common component, symmetric across $x=0$. In particular the reflected positive fluid is still inside the negative own fluid. The exterior $E$, the actual pressure, the chamber strip including its hidden-side patch, and the one-sided negative wall sign are unchanged. When the new negative graph is very close to the back, the compact stencil in (L1) is used as a function on $\Sigma$. If extended off it, its neighborhood can be reduced at each finite fit. The regularity and sign argument of (L3) needs only the on-face stencil.

## 5. Simultaneous spectral convergence and tuning

For each of the three tests use the inverse with zero extension in a fixed ambient box, restricted to the negative half box for the negative mixed problem. At $s\downarrow0$ the inverses converge in operator norm to the direct sums for the corresponding main domain and three components of (S2) with the actual back and controls. This convergence holds also for any convergent sequence of controls in a sufficiently small closed parameter ball, with its limiting control in the direct sum.

Here are the details of this assertion. On compact subsets of the stated limiting components there is eventual inclusion. On compact subsets of a planar aperture interior of any limiting negative mixed component there is also inclusion of a fixed one-sided neighborhood, after shrinking it if necessary. For the main domain the only potential complication inside it is the shrinking joining strip outside $R$. On that part, off shrinking neighborhoods of the original rim, the old negative upper endpoint can only be raised by the positive opening and the shallow distance collars. Near the original rim, any compact subset strictly inside the negative or assembled domain is still included because the heights near the seam converge to zero there, or remain above the former negative endpoint up to an error tending to zero. In more detail, at a projected limit point outside $\bar R$ on the new connecting line in the strictly negative old graph, the altered heights have lower limit at least that old graph value. At the original aperture boundary the old height tends to zero and all changed heights in the connection there are at least $-o(1)$ or the old value. On compact subsets of the old positive interior the join may be confined to a shrinking neighborhood of the boundary, with no change elsewhere. Choose the starting segment inside $I_0$ to have length tending to zero. The large reverse chamber is untouched.

Off the closed limiting components the only possible remaining limit points of the domains lie on null sets. These consist of the back graph over the collapsed part of $R$, columns over the projected edges and over the joining line, and their appropriate reflections. This follows directly from the plateau values away from the shrinking collars. The inclusion and exclusion statements persist for smoothly converging (S6), by using inverse images. The limiting components have positive separation and Lipschitz boundaries.

For Dirichlet problems the zero extensions of the form functions are in $H^1$ with the same norm. For the mixed problem take the form domain in $H^1(Q_-)$ with zero trace on the boundary off $I_s$ or its transformed image. Extension by zero into $x<0$ only is $H^1$ there, since all internal faces of the extension have zero trace. The same holds for the limiting components with their open aperture pieces. Conversely an ambient $H^1$ function that vanishes almost everywhere outside the closed components belongs on them to the specified form domains, by the Lipschitz trace theorem on faces and the fact that their edges have zero surface measure.

The following tests are dense in the negative mixed form space. Use smooth tests supported strictly inside the domain together with smooth tests allowed up to compact subpatches of the open planar Neumann face and otherwise away from the boundary. For a justification first truncate the real and imaginary parts to bounded functions in $H^1$. Cut out the finitely many aperture edges by cutoffs equal to zero within distance $\gamma^2$, one beyond distance $\gamma$ and linear in the logarithm of distance in between. The squared gradient integral is $O(1/|\log\gamma|)$ by the quadratic tubular volume bound for a finite union of smooth arcs. The cutoff error tends to zero by boundedness, absolute continuity of the gradient integral and the product rule. Away from these edges use a partition of unity. On the open aperture pieces extend across the plane by reflection and mollify. On the other pieces use the zero-trace characterization of $H_0^1$ on the Lipschitz component. This proves density.

For bounded, weakly converging right sides the extended inverse solutions are uniformly bounded in $H^1$. Poincaré comes from zero extension into the fixed box with zero trace on its outer sides, also valid in the half box with plane left free by integration from the bottom. Take a subsequence strongly converging in $L^2$. The exclusions above imply vanishing outside the closed components, and the inclusions permit testing against all compact interior tests, as well as the just described plane tests for the mixed case. This identifies the limit as the inverse on the direct sum. The limiting inverse is compact by the same bounds, so convergence on these weakly converging right sides implies norm convergence by contradiction. The argument with converging parameters gives uniform convergence on small closed balls by compactness and continuity of the limiting operators. The same transport argument at fixed positive $s$ gives continuity in norm for the finite operators. One may use (S6) to transport a compact operator by unitaries strongly continuous with strongly continuous inverses, together with norm continuity of the pulled-back variational inverse.

For each direct sum at $\alpha^0$ the level is isolated, with a two-dimensional real eigenspace on just its own target rectangle. Choose a projection circle for the inverse at $k^{-2}$ for each test. Restrict to a closed small parameter ball about $\alpha^0$ so the three ranks remain two. Norm convergence and the contour formula give the same ranks for all sufficiently small positive $s$, and uniform convergence of the projections on the ball.

Take the three matrix maps (S4) together. To use them in ambient space, take as test vectors in each case the same reference modes transported unitarily to the moving target box with actual back, and then extended by zero. Use these vectors also for the finite operators. They have norm one and depend continuously in $L^2$ on the parameters. The limiting maps are then exactly those of §3, since the projections select the one target component. Their joint differential $B$ at $\alpha^0$ is invertible and block diagonal. Denote the nine real entries by $\mathcal F_s$, including $s=0$ for the direct sum maps. For sufficiently small ball radius $r$,
\[
       |\alpha-\alpha^0-B^{-1}\mathcal F_0(\alpha)|
                              \le |\alpha-\alpha^0|/3.
\]
Uniform convergence now shows that $\alpha-B^{-1}\mathcal F_s(\alpha)$ maps the closed ball into itself for all sufficiently small positive $s$. Brouwer gives an exact zero of all nine entries. The projected test vectors remain bases by continuity and the uniform convergence. Thus each entire rank-two cluster is at $k^{-2}$, with no overlooked modes. The parities persist, since the operators commute with $J$ and, in the hidden domain, with $M$. All choices are made with $s>0$. The controls at these zeros tend to $\alpha^0$ as $s\to0$ by the preceding bound and uniform convergence.

## 6. What is still missing from the three fixed spaces

At a finite tuned member an assembled Dirichlet mode gives an $L^2$ aperture input by smoothness of the assembled solution across the aperture and up to the smooth wall at the inner rim. It corresponds exactly to a fixed input of $C_+C_-$, as in §7.4 of the strip proof. A mixed Neumann mode gives the input $-i w|_I$, with output $i w|_I$. Conversely $C_\pm a=-a$ forces zero normal derivative on $I$. The trace determines the mode by Cauchy uniqueness. Even reflection across the aperture identifies the positive Neumann modes with the $M$-even part of the hidden Dirichlet modes. This follows by testing the reflected weak solutions and using the zero trace on the remaining wall, with the density argument of §5 at the rim. Thus (S1) holds.

In these particular tunings there is a further mismatch. The traces of the negative and positive mixed eigenspaces can be separated by an angle bounded away from zero for all sufficiently small $s$. To see this, take any normalized sequence of negative or positive mixed modes in their volume $L^2$ norms. For the positive side one may use the even hidden extension. The compactness argument in §5 gives subsequential convergence to a nonzero normalized mode on the respective target component. On the fixed half boxes the aperture traces converge strongly in $L^2$ on the plane by the compact trace embedding, after extension by zero through the other faces. Their limits are nonzero by Cauchy uniqueness. The negative limits are supported over the moved rectangle $D_-$, the positive limits over the disjoint moved $D_H$. Consequently the supremum of the absolute normalized trace inner products tends to zero. The last two spaces of (S1) therefore have trivial intersection. This provides a second obstruction for these tuned members. The physical sign obstruction covers arbitrary later changes of the returning chamber preserving the strip and the hypotheses of §1 of the strip proof, with no need to keep the two trace spaces separated.

In particular no auxiliary joint choice of phases in the first fixed space gives the actual pressure. An exact solution of both equations of (4) would give a physical mirror match by the two trace gluings. The strip would force the zero derivative on the aperture whereas (L1)–(L3) require a strictly positive real pairing for the actual plane. This contradicts the physical data at this same experiment. In these tunings the two actual hidden branches are moreover independent in all four real quadratures. Each branch has two independent real quadratures by continuation to its plane at infinity. A common nonzero real linear combination in $H$ would vanish on both parts of the hidden wall and hence be a hidden Dirichlet mode. All such modes at this frequency are $M$-even, so this fixed real projection of the actual $U_A$ would have zero $x$ derivative on $I$. The reverse implication in §5 of the strip proof would give a complete mirror match, already contradicted.

Rescale as in §7.5 there. The spectra scale by inverse length squared. The impedance coefficient can be chosen afresh as $i$ at the prescribed physical scale since (S1) follows from the homogeneous Neumann and assembled Dirichlet characterizations. The actual pressure sign, all parities, genuine opening, chamber dimensions in wavelengths, and the full far-field inequality persist. These are exclusion examples. The three simultaneous spectral equalities alone say nothing about whether some other geometry with the required aperture traces could meet the genuine whole pressure.

## 7. Simultaneous tuning with an analytic overhang

The same assertions can be achieved with the entire physical wall real analytic, including the reverse chamber and the three additional lobes. In this variant re-evaluate the true pressure before solving the final nine equations.

Use §8 of [rooms-bridge.md](rooms-bridge.md) on a fixed sufficiently small $s>0$ and the **whole closed ball of controls** of §5, before selecting a Brouwer zero. The main-domain changes, the large bulb, the joining strip and all the new rectangles can be chosen supported a projected distance bounded below by a fixed multiple of $b$ from the analytic strip, and $L\delta$ was made sufficiently small compared to this distance. The defining functions can be chosen smoothly in the controls by transporting a zero-control function by (S6). The resulting differences from the initial analytic defining function remain supported off the projected strip. Smooth division at the simple plane zeros for $H_*$ is uniform in the parameters, as follows by using the local coordinates including $D_*$ and the controls. Thus the analytic fit (L14) converges smoothly on the real box uniformly for the parameter ball and retains the holomorphic strip bounds. All transversality and graph margins at this fixed $s$ are positive by compactness of the parameter ball. The exact true pressure sign persists uniformly by §8.3 of that proof. Although the exposed problem varied with the fit, its limiting sign before this final approximation was fixed on the entire ball.

Use the symmetric near-identity diffeomorphisms of that section also on the three room problems. They preserve $x=0$, the two half spaces and the aperture interfaces. The pulled-back variational argument of §§3 and 5, or the same compactness proof with inverse images, gives norm convergence of the three extended inverses, uniform on this ball for fixed $s$. For example along any sequence with converging controls, the finite unapproximated rooms are images of a single fixed one under (S6), and the additional maps tend smoothly to the identity. Pulling the forms to that fixed domain gives norm convergence there. Zero-extending back gives norm convergence on the ambient box by compactness of the inverse and strong continuity of composition on $L^2$. Continuity in the controls at sufficiently accurate fixed fitting follows by the same argument using the regular level-set flow.

Consequently the spectral matrices of §5 retain the strict Brouwer margin and the projection ranks and parities. Use the same transported rectangle test vectors. Take the analytic approximation sufficiently accurate at each $s$, with the uniform matrix errors and the smooth real diffeomorphism errors tending to zero as $s\downarrow0$. The finite zeros of the new maps still tend to $\alpha^0$ and all three target spaces at each zero have exactly the required dimensions. The trace separation argument persists. Indeed weakly compact $H^1$ and strongly compact $L^2$ sequences of the extended modes have the same limiting support inclusions and compact interior tests as before, using the near-identity inverse images and preservation of the plane for the mixed tests. Compact convergence of the traces again separates the two limits. Thus even the simultaneous spectral version is available without a smooth break in the continuation of an otherwise analytic physical wall. One picks a single sufficiently small positive $s$ and an accurate finite analytic fit for the experiment.
