# Quantitative local density and physical field growth for an individual matching pair

Let \(A_1,A_2\) be distinct smooth original sound-soft CB obstacles with the same full complex far field for one fixed plane \(e^{ikd\cdot x}\), \(k>0\). Write \(G_i\) for the connected own fluid, \(E\) for the unbounded common fluid, \(W_i=G_i\setminus\overline E\), \(W=W_1\cup W_2\), and \(\widetilde U_i\) for the actual own total field extended by zero through its material. Hidden common fluid can carry two different fields. Put
\[
 M(s)=\left(\sum_{i=1}^2\|\widetilde U_i\|_{L^2(B_s(x))}^2\right)^{1/2}.
\]

**Theorem.** Universal constants \(c,C>0\) have the following property. For every \(x\in\mathbb R^3\) and \(r>0\) for which \(M(2r)>0\) and \(B_r(x)\) meets the complement of \(E\),
\[
 \boxed{\quad
 \frac{|W\cap B_{8r}(x)|}{r^3}
     \ \ge\ \frac{c}{[1+kr+\log(M(8r)/M(2r))]^6} .
 \quad}                                                            \tag{1}
\]
Equivalently, if \(\delta=|W\cap B_{8r}(x)|/r^3>0\), the same situation requires
\[
    \frac{M(2r)}{M(8r)}
       \le C\exp\{Ckr-c\delta^{-1/6}\}.                            \tag{2}
\]
Thus a thin comparison region meeting an inaccessible part of a small ball entails a quantitative loss of physical field mass inside the ball. The estimates hold for changing pairs and for blowups with \(kr\to0\), without assuming any convergence of the obstacles or fields. Where \(M(2r)=0\), both zero extensions vanish there and no positive lower-density implication is claimed.

The proof uses the verified physical source inequality underlying [the hidden-volume theorem](hidden-common-fluid-volume-and-core-field-recovery.md) and develops the successive free replacements of [the local clearance argument](exact-local-clearance-through-limiting-nodal-sets.md). Here the replacements are four-dimensional harmonic functions, the lower derivatives are obtained quantitatively from the *measured-on-the-two-balls* norm ratio, and no limiting nonzero field is prescribed.

## Rescaled equations and four-dimensional harmonic replacements

Translate and rescale to \(x=0,r=1\), write \(t=kr\), and divide both fields by their joint \(L^2(B_8)\) norm so that it becomes one. Set \(m=M(2r)/M(8r)\in(0,1]\). For either one common real quadrature \(u_i\) put \(w_i=\mathbf1_{W_i}u_i,\ f_i=2|w_i|+|w_{3-i}|\), using the same rescaled coordinates. The zero extensions and the \(w_i\) are continuous, and
\[
       L_t |w_i|\ge0,\qquad |L_tu_i|\le L_t f_i,\qquad
       u_1-u_2=w_1-w_2,\qquad L_t=\Delta+t^2 .                    \tag{3}
\]
These are the full-wall estimates; the last identity also follows by zero extension of the common field on \(E\). In addition \(L_t|u_i|\ge0\) for the real physical field extended by zero across its own Dirichlet wall. One proof is to apply the convex positive-part truncation to its real positive and negative nodal sets, then sum the two nonnegative distributions. In each case lifting \(a(y)\) to \(a(y)e^{t\eta}\) in \(\mathbb R^3_y\times\mathbb R_\eta\) turns \(L_t a\) into the Laplacian, with the same positive factor. From the subharmonic mean bound on a four-ball of radius \(1/2\), the normalization gives \(\sup_{B_7^3}(|u_1|+|u_2|)\le C e^{Ct}\).

On \(B_R^3\subset B_7^3\) where \(|W\cap B_R^3|\le b\), the lifted mean inequality at \((y,0)\), for \(B_\rho^3(y)\subset B_R^3\) and \(t\rho\le1\), gives
\[
 |w_i(y)|\le C\rho^{-3}\!\int_{B_\rho^3(y)} |w_i|
         \le C b\rho^{-3}\sup_{B_\rho^3(y)}|w_i|.
\]
Choose \(\rho=b_0 b^{1/3}\) for a universal \(b_0\) making the coefficient at most \(1/2\). Iteration across a gap \(h\) therefore gives
\[
  \sup_{B_{R-h}^3}|w_i|\le C e^{Ct}\exp[-c h b^{-1/3}],           \tag{4}
\]
whenever \(t b_0 b^{1/3}\le1\). The radius floor only changes \(C\).

Let \(H_{i,s}\) be the *four-dimensional harmonic extension* into \(B_s^4(0,0)\) of the continuous boundary function \(g_i(y,\eta)=e^{t\eta}u_i(y)\). By (3), for \(F_i=e^{t\eta}f_i(y)\), both \(F_i+(g_i-H_{i,s})\) and \(F_i-(g_i-H_{i,s})\) are subharmonic. The maximum principle and \(F_i\ge0\) give
\[
       \sup_{B_s^4}|g_i-H_{i,s}|
          \le e^{st}\sup_{B_s^3}f_i .                              \tag{5}
\]
This estimate has no Dirichlet resonance or positive lower bound on \(t\). We only take horizontal spatial derivatives when testing the resulting sublevel sets.

In the rest of the proof write \(\delta=|W\cap B_8^3|\) in the normalized coordinates and \(A=\delta^{-1/3}\). The case \(\delta=0\) follows directly from (3): the two real quadratures of both zero extensions solve the free equation on \(B_8^3\); at least one is nonzero and both agree. Their analyticity rules out open material there, and a joint fluid ball missing both \(W_i\) belongs to \(E\). Suppose therefore that \(\delta>0\). We prove clearance if
\[
       N=\left\lceil C_0(1+t+\log(1/m))\right\rceil,\qquad
       A\ge C_1 N^2,                                                \tag{6}
\]
for suitable absolute constants. The condition \(t b_0\delta^{1/3}\le1\) is then automatic and remains valid at each smaller volume.

## Derivatives controlled by the original field mass

Use (4) on \(B_7^3\) and (5) with \(s=6\). The initial replacements \(H_{i,6}\) have sup norm at most \(C e^{Ct}\), and their errors in (5) are at most \(\epsilon_{-1}=C e^{Ct-cA}\). One of the two sides and one of its real or imaginary quadratures has magnitude at least \(c m\) at some point \(y_*\in B_2^3\), by the definition of \(m\) and the fixed volume of \(B_2^3\). Choose that same quadrature on both sides. Equations (3),(4),(5) and (6) give
\[
              |H_{i,6}(y_*,0)|\ge c' m,\qquad i=1,2.               \tag{7}
\]

For each \(y\in B_{3/2}^3\), the sphere of radius \(17/4\) about \((y,0)\) lies inside \(B_6^4\). The homogeneous harmonic expansion in this sphere bounds the \(j\)-th Taylor coefficient on each real unit ray by \(C e^{Ct}(j+1)^3(17/4)^{-j}\). To see the polynomial factor directly, at unit radius the four-dimensional Poisson kernel is proportional to \((1-q^2)(1-2q\cos\theta+q^2)^{-2}\). Expanding the two factors \((1-qe^{\pm i\theta})^{-2}\) gives coefficients of magnitude \(O((j+1)^3)\), uniformly over real angles. The distance to \((y_*,0)\) is at most \(7/2\). For \(C_0\) large, the tail after \(N\) at this point is at most \(c'm/2\). By (7), for each \(i,y\) there is an order \(0\le j\le N\) and a unit *horizontal* direction \(e\) such that
\[
         |\partial_e^j H_{i,6}(y,0)|/j!\ \ge\ e^{-C_2 N}.           \tag{8}
\]
Take the direction from \(y\) to \(y_*\) when they differ. If they agree use order zero. For the finite-sum lower bound, divide \(c'm/2\) by \((N+1)4^N\).

The ordinary harmonic derivative estimates on fixed smaller balls bound the spatial gradient of each normalized derivative in (8) by \(e^{C_3N}\). The same Poisson estimate gives pure directional derivatives, and polarization of a symmetric derivative tensor costs at most \(j^j/j!\le e^j\) to control mixed unit directions. A cover of \(B_{3/2}^3\) by at most \(e^{C_4N}\) balls of radius \(a=e^{-C_5N}\) therefore suffices. In each cover ball choose its center's derivative and direction for each side. The bound (8), with a factor \(1/2\) and a common lower value \(\lambda=e^{-C_6N}\), holds throughout that cover ball in the relevant region. Centers may be chosen in \(B_{3/2}^3\) and the fixed-radius derivative estimate applied in a slightly larger spatial ball.

## Volume improvement on a fixed inner ball

Take \(R_0=3/2,\ h_n=2^{-n-3},\ s_n=R_n-h_n/2,\ R_{n+1}=R_n-h_n\), so that \(R_n\downarrow5/4\). Put \(\delta_n=\delta^{2^n}\) and \(B_n=2^{-n} A^{2^n}\). We show by induction that \(|W\cap B_{R_n}^3|\le\delta_n\). Under this inductive assumption, (4) bounds both \(w_i\) on \(B_{s_n}^3\), and (5) bounds both replacement errors throughout \(B_{s_n}^4\), by
\[
       \epsilon_n=C e^{Ct-c B_n}.                                 \tag{9}
\]
When \(A\ge8\), \(B_n\ge A4^n\). At any step \(n\ge0\) the sup difference of consecutive harmonic replacements on \(B_{s_n}^4\) is at most \(\epsilon_{n-1}+\epsilon_n\), with the initial radius \(s_{-1}=6\). The normalized horizontal derivatives of any order \(0\le j\le N\) of this difference on \(B_{R_{n+1}}^3\times\{0\}\) are at most
\[
       (C2^n)^{N+1}(\epsilon_{n-1}+\epsilon_n).                    \tag{10}
\]
This follows from the harmonic expansion at radius \(h_n/2\). For \(C_1\) large in (6) the sum of (10) over all \(n\) is at most \(\lambda/2\). Indeed after \(n=0\) its terms are bounded by \(\exp[Ct+C(n+1)(N+1)-cA4^{n-1}]\). Consequently on each chosen cover ball intersected with \(B_{R_{n+1}}^3\) the designated derivative of \(H_{i,s_n}\) has magnitude at least \(j!\lambda/2\). Telescoping is valid there since the spatial balls are nested.

For \(y\in W_i\cap B_{R_{n+1}}^3\) one has \(u_i(y)=w_i(y)\), so \(|H_{i,s_n}(y,0)|\le2\epsilon_n\). In an intersection of two balls where \(|\partial_e^j H|\ge j!\lambda/2,\ 1\le j\le N\), the set \(|H|\le 2\epsilon_n\) has length at most \(C(\epsilon_n/\lambda)^{1/j}\) on each line in direction \(e\). Indeed on a line with sublevel length \(\ell>0\), select \(j+1\) ordered points separated by at least \(\ell/[2(j+1)]\), by removing successive short neighborhoods. The divided difference is at most \(2\epsilon_n[2(j+1)/\ell]^j 2^j/j!\); the mean value theorem bounds it below by \(\lambda/2\). Since \((j+1)/(j!)^{1/j}\) is uniformly bounded, the length estimate follows. The intersections are convex, so the intermediate points stay in the derivative-control region. Order zero gives an empty sublevel once \(2\epsilon_n<\lambda/2\). Integrating over the transverse disks of bounded area and summing the cover yields
\[
  |W\cap B_{R_{n+1}}^3|
     \le C e^{CN}\bigl(\epsilon_n/\lambda\bigr)^{1/N}
     \le C\exp[CN-c B_n/N].                                     \tag{11}
\]
This is at most \(\delta_{n+1}\) uniformly in \(n\) under (6). In fact \(A\ge C_1N^2\) implies \(cA/N\ge C N+6\log A+C\) after increasing \(C_1\), and \(B_n\ge A4^n\), whereas \(\log(1/\delta_{n+1})=3\cdot2^{n+1}\log A\). This proves the induction.

The open set \(W\) is absent from \(B_{5/4}^3\). Equation (3) for both quadratures now makes both complex zero extensions free there, and \(u_1=u_2\). The common field is nonzero on this ball. In fact the surviving derivative bound also proves this at once if a chosen initial value \(y_*\) lay outside it. On any smaller ball in \(B_{5/4}^4\), the \(H_{i,s_n}\) converge uniformly to \(g_i\) by (9). Harmonic interior estimates identify the derivatives of the limit. The assigned normalized derivative on a cover ball centered near the origin stays bounded below by \(\lambda/2\), so the selected quadrature cannot vanish identically. No open material can meet the ball by analyticity, and its wall cannot be there by closure from inside the material. It is thus in the joint fluid. If its joint-fluid component were bounded it would be in \(W\), which was excluded. Hence \(B_1^3\subset E\) under (6), and taking the contrapositive gives (1) and (2).

## Blowups and the reach of the estimate

In particular, on scales with bounded \(kr\), a sequence of bad inner balls with \(\delta\to0\) forces the physical mass ratios to tend to zero at least as fast as (2). In a fixed smooth legal pair one obtains a lower density at every \(x\in\partial E\) where the physical quadratures have finite vanishing order up to a meeting wall. More precisely, let \(a\) be the smallest of the finite Taylor orders of the sides whose own fluid meets \(x\), counting a full-fluid germ in the same way and omitting sides that vanish in a whole neighborhood. At a smooth wall a Taylor expansion from the fluid side and convergence of its dilated domains to a half-space give
\[
 M(2r)/M(8r)\ \longrightarrow\ 4^{-(a+3/2)} .
\]
A nonzero leading homogeneous polynomial has positive \(L^2\) mass on the open tangent half-space, so there is no cancellation in the sum of squares. The same result holds if an additional side is flat and therefore \(o(r^q)\) for every fixed \(q\). It follows that
\[
       \liminf_{r\downarrow0}\frac{|W\cap B_{8r}(x)|}{r^3}
               \ \ge\ c(1+a)^{-6}.                                \tag{12}
\]
At an ordinary exposed face the other side already has an analytic full-fluid germ. The theorem itself needs no boundary Taylor-order hypothesis. It does not supply a geometry-independent upper bound on physical growth \(M(8r)/M(2r)\) in all inaccessible configurations or a contradiction to the existence of a single macroscopic matching pair. The unrestricted CB problem remains **OPEN / NOT_LEAN_FORMALIZED**.

**Independent audit of the nonquantitative proof.** The physical source bound (3) requires the original single-component smooth-wall contact theorem on the visible faces as used in [its verified derivation](visible-flux-capacitary-reconnection.md). The local clearance proof retains that class. Its four-dimensional lift, endpoint derivative estimate, and induction with prescribed volume upper bounds work without geometric regularity constants. The two limiting true fields in its geometric application arise from separate Mosco limits; joining them in the unbounded common fluid by Rellich and continuation supplies precisely the phases used in the estimates. No agreement in a hidden fluid component is invoked. I found no failing step in that proof. Equation (1) removes the limiting-field hypothesis and makes the growth dependence and the case \(kr\to0\) explicit.
