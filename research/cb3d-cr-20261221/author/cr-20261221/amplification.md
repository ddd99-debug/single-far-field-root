# Local field cost of the first true exterior logarithm

## LA1. The estimate

Keep the single right-angle circular room and the coefficient-one wave of Theorem E. Assume that the first nonzero logarithmic obstruction of the actual exterior occurs at an order $m=2\bmod4$ in (E5). Set $\ell=2m+1$. Only a small fixed neighborhood $V$ of **one** edge point where $T_m\ne0$ needs to be controlled. In it fix the physical wall, the crossing and the incident-side geometry. Allow arbitrary smooth legal buried completions elsewhere, keeping the same envelope. No a priori bound on a global inverse, on the geometry outside $V$, on the multiplicities, on the volume of the room, or on its eigenvalue gaps is required. Use any of the following triples $(e,L,w)$ with $L=2+\|w\|_{L^2(V\cap Q)}$.

* For the actual impedance problems take $w=v_1+i v_2$ and $e=\sqrt\Phi$. Bound $\|C\|$ above and $H$ below by a fixed positive multiple of identity.
* For **any** complex Dirichlet mode $w$ at one (allow zero), take $e=\|\partial_\nu w-q\|_{L^2(\Sigma)}$. In particular this applies to the optimal pressure approximation in the full eigenspace, with the usual norm-equivalence factors when a fixed positive invertible metric is used.
* For the actual physical total take $w=U_A|_Q$ and $e=\|U_A|_\Sigma\|_{L^2(\Sigma)}$.

If the common fixed wall patch through the edge is real analytic, then
$$
             e\ \ge\ c(1+\log L)^{-\ell}.                         \tag{LA1}
$$
If it is $C^\infty$, for every $\gamma>0$ one has
$$
             e\ \ge\ c_\gamma L^{-\gamma}.                        \tag{LA2}
$$
The constants are strictly positive. In particular the tenth-order obstruction forces $L\ge\exp(c' e^{-1/21})$ for sufficiently small errors on an analytic patch. The result concerns local mass at the obstruction itself. Divergence of a single unobserved component in a remote resonator would not by itself pay this cost.

## LA2. Local repair in the true physical half-neighborhood

Take a smooth bounded cap $P\subset G_A\cap V$ whose boundary contains a smaller physical patch through the chosen edge point, and whose interior covers the adjacent fluid side there up to the patch. In flattened wall coordinates take a small half ball and smooth off the artificial corner away from the target. Use a cap small enough that its first Dirichlet eigenvalue is greater than two by containment in a small ball. It is common to all completions. Denote the part of $\Sigma$ inside it by $S$, and use bilinear pairings in local Green identities. On the two parts use $Z$ in $E$ and $w$ in $Q$. The pair $u$ so defined has zero boundary trace on the physical wall patch, with value jump $j_0=w-Z$ and derivative jump $j_1=\partial_\nu(w-Z)$ across $S$. In the first two cases
$$
                   \|j_0\|_2+\|j_1\|_2\le K e .                     \tag{LA3}
$$
In the first case $j_0=\gamma(v_1+i v_2)$ and $j_1=-C\gamma(v_1+i v_2)$ restricted after application of the full operator. The energy identity bounds both trace norms. In the second case $j_0=0$. Edge traces and conormals are legitimate by the mixed weak formulation or the mode estimate at the right angle. A conormal on the other open face for a mixed solution need not be estimated.

For these two cases construct a correction $D$ on $P$ by transposition. For $f\in L^2(P)$ let $\phi$ solve $(-\Delta-1)\phi=f$ with zero trace. Define
$$
           \int_P D f=\int_S(j_1\phi-j_0\partial_\nu\phi).
$$
This gives $\|D\|_2\le Ke$ by the $H^2$ estimate on $P$ and the ordinary trace estimate on a smooth cut. Since $\int_P[u(-\Delta-1)\phi-\phi(-\Delta-1)u]$ on each part equals the integral of $\phi\partial_n u-u\partial_n\phi$, the function $W=u-D$ is homogeneous in the interior of $P$ and zero on the selected wall patch in the transposition sense. In detail, for all smooth $\phi$ supported close to that patch up to the boundary with zero trace, the jumps give exactly the defining pairing with $D$. On the room side such $\phi$ are admissible in the weak problem, and in integrating the derivatives onto $\phi$ the value trace on the buried arm is zero.

This identity gives all usual smooth boundary estimates for $W$ on smaller patches controlled by its $L^2$ norm. Indeed if $\chi$ is a smooth local cutoff, testing the identity with $\chi\phi$ gives an equation for $\chi W$ with right side of order at most one bounded in $H^{-1}$ by $K\|W\|_2$. Solve with zero trace by coercivity. Equality in $L^2$ with $\chi W$ follows by testing against the Dirichlet inverse of smooth data. Interior and smooth Dirichlet estimates then apply on smaller patches. Thus for $e\le1$ we have $\|W\|_{L^2(P)}\le K L$ with these local estimates.

For the third case set $W=U_A$ directly. By the fixed exterior $L^2$ Poisson estimate (N4), $\|W-Z\|_{L^2(E\cap P)}\le K e$. This gives the same bound on $W$. For this case the difference of its normal derivative on $M\Sigma$ from that of $Z$ has $H^{-1}$ norm on the open face at most $K e$, by the bilinear transpose of the outgoing Dirichlet-to-Neumann estimate $H^1\to L^2$ on the fixed right-angle exterior. Use zero-extended compactly supported tests on that face, and the bilinear symmetry from the outer sphere.

We prove the same derivative bound in the first two cases. Let $\psi$ be smooth compactly supported on the open part of $M\Sigma$ in a sufficiently small fixed subpatch. Distances of its support to the edge are not bounded below in the estimate. Extend it by zero to $\partial P$ and solve $(-\Delta-1)h=0$ in $P$ with this trace. Then
$$
             \|h\|_{L^2(S)}+\|\nabla h\|_{L^2(S)}
                    \le K \|\psi\|_{H^1(M\Sigma)} .                \tag{LA4}
$$
The function estimate is by energy and trace. For the gradient use the Green representation on $P$. Its single layer uses the conormal of $h$, bounded in boundary $L^2$ by the usual Rellich identity on the smooth cap (integrate the stress against an extension of the normal to bound the squared normal derivative by tangential energy, boundary mass and interior energy). Away from the physical patch the conormal is smooth with uniform bounds times the data norm by homogeneous boundary estimates. The field from this latter density has bounded gradient up to the cap there by the smooth layer estimate. Directly for the single layer one subtracts the density at the nearest point, leaving an integrable kernel. On the local constant term the tangent-plane integral of tangential derivatives vanishes on a centered disk by oddness and the integral of the normal derivative is bounded by the normal-offset Poisson integral. The graph error is integrable by quadratic departure from the tangent plane. Cutoffs away from the crossing therefore cause no difficulty.

Near the crossing the differentiated single-layer kernel is bounded by $K/d^2$ with $d$ the source-target distance. The differentiated double-layer kernel is bounded by $K/d^3$ and acts on $\psi$, whose quotient by the distance $v$ to the edge is in $L^2$ with controlled norm by the one-dimensional Hardy inequality on the positive side. Since $v\le Kd$, the same $K/d^2$ kernel suffices. In local edge coordinates its bound is $K/(s^2+v^2+|\theta-\theta'|^2)$, $s$ the other side distance. Integration first along the edge and Schur's estimate with weights $s^{-1/2},v^{-1/2}$ give the needed $L^2$ bound. In this argument the boundary density near the crossing can be cut off to the physical patch slightly larger than the support subpatch. The homogeneous estimates on the complement then have a fixed distance to the data. This proves (LA4).

For any smooth lift $\phi$ of $\psi$ supported near the physical patch, apply the definition of $D$ to $(-\Delta-1)\phi$, whose zero-trace inverse is $\phi-h$. Subtract the two Green formulas for $u$ and $W$. With the outward cap normal $n$ this gives
$$
        \int_{M\Sigma}\psi\,\partial_n(W-Z)
                    =\int_S(j_1 h-j_0\partial_\nu h).
$$
This calculation involves no unknown derivative on the buried face, since $\psi$ vanishes there. From (LA3) and (LA4) the right side is bounded by $K e\|\psi\|_{H^1}$. We have therefore obtained in all three cases a smooth homogeneous solution $W$ on the same local fluid half-neighborhood with zero boundary data there, norm controlled by $K L$, and derivative discrepancy controlled by $K e$ in the indicated negative norm.

## LA3. A one-variable consequence

Use $u$ again for the edge coordinate of E. Choose a fixed smooth angular test $\beta$ supported near the point so that $\int\beta T_m\ne0$. Using the normal into the exterior (the negative of $n$) write $q_W(u)$ and $q_Z(u)$ for the integrals of the corresponding conormals on $M\Sigma$ against $\beta\,d\theta$, without surface density. In testing against a function of $u$ divide by the smooth positive area density. On a fixed interval $0<u<a$ this gives
$$
       \|q_W-q_Z\|_{(H^1_0(0,a))^*}\le K e.                        \tag{LA5}
$$
The conormal of $Z$ includes by (E5) the term $(4m/\pi)T_m u^{m-1}\log u$. Indeed the leading derivative is $-r^{-1}\partial_\varphi$ at $\varphi=\pi/4$, $r=u+O(u^3)$, and the conjugation factor is one to leading order. Thus
$$
        q_Z(u)=P_{m-1}(u)+b_* u^{m-1}\log u+O_*(u^{m-1/2}),
                        \qquad b_*\ne0 ,                           \tag{LA6}
$$
where the polynomial has degree at most $m-1$ and $O_*$ permits any finite number of Euler derivatives. No information about the continuation of the physical exterior past the exposed arm was used.

The function $q_W$ has every fixed smooth norm bounded by a corresponding constant times $L$. On a real analytic wall it extends across zero to a complex disk of fixed radius with bound $K L$. We give a short argument to track this linear dependence. Use an analytic wall chart with coordinates $(u,\theta,v)$, $v$ normal distance, and in its half-neighborhood transport by a small translation in $u$ cut off smoothly in all variables, equal to a translation near the smaller patch and zero well before the artificial sides. For real parameter $z$ this map preserves the flat side and is identity near the other sides. In pulled-back energy coordinates the coefficient matrices and mass densities are holomorphic in $z$ on a fixed complex disk, bounded there in $C^1$. Indeed the original chart is analytic on a neighborhood of the compact support, and the cutoff is evaluated at the **original** chart point. Shrink to a fixed small subdomain with coercive zero-trace Dirichlet problem. The pulled-back homogeneous solution has the same boundary data for all such real translations because it is zero on the flat portion and unchanged near the other boundaries. These data have a lift of $H^1$ norm $O(L)$ by the prior estimate for $W$ on a larger patch. The inverse of the pulled-back zero-trace form continues on a fixed disk by a Neumann series. Thus the translated solution is holomorphic there into $H^1$ and bounded by $K L$. Its boundary conormal in chart measure has the same property into local $H^{-1/2}$ by the weak equation and a trace lift. Divide by the translated analytic surface density in the smaller patch. Cauchy's inequalities give for each $n$ bounds $K L C^n n!$ on the $n$th $u$ derivative in this distribution norm. After angular testing this controls the $H^{-1}$ norm on a smaller interval across zero. To pass to a pointwise bound, localize on that interval and use the negative norm estimates also on derivatives $n+1,n+2$. The Fourier inequality controlling $H^1$ by $H^{-1}$ of the function and its first two derivatives, followed by one-dimensional embedding, gives the same factorial bound with a larger $C$. This proves the asserted disk bound by Taylor's formula, after shrinking $a$.

Put $F(x)=\int_0^x q_Z(a t)\,dt$ and $G(x)=\int_0^x q_W(a t)\,dt$ on $[0,1]$. From (LA5),
$$
                 \inf_{\lambda\in\mathbb C}\|F-G-\lambda\|_2\le K e. \tag{LA7}
$$
Indeed derivatives of zero-endpoint $H^1$ functions exhaust the mean-zero $L^2$ space with bounded primitive. By (LA6) the function $F$ is a polynomial through $m$ plus a nonzero multiple of $x^m\log x$ and a remainder $R=O_*(x^{m+1/2})$ smooth up to the right endpoint.

## LA4. Separating a logarithm with finite polynomials

For the orthonormal shifted Legendre polynomials $p_n$ on $[0,1]$, with positive leading coefficients, one has
$$
 \int_0^1 x^z p_n(x)\,dx
     =\sqrt{2n+1}\,
      \frac{\prod_{h=0}^{n-1}(z-h)}{\prod_{h=1}^{n+1}(z+h)}.
$$
This follows by $n$ integrations by parts using $p_n=\sqrt{2n+1}\,\partial_x^n[x^n(x-1)^n]/n!$ first at large real $z$ and then by continuation to $\Re z>-1$. Differentiating at $z=m<n$ gives absolute value
$$
           \sqrt{2n+1}\,(m!)^2\frac{(n-m-1)!}{(n+m+1)!}
                             \asymp n^{-2m-3/2}.
$$
The norm of the block of coefficients at $N\le n\le2N$ of $x^m\log x$ is therefore comparable to $N^{-\ell}$.

For the remainder use the operator $D_0=-\partial_x(x(1-x)\partial_x)$ with eigenvalues $n(n+1)$ on $p_n$. Through $j=m$, $D_0^jR=O_*(x^{m+1/2-j})$ at zero. Integration by parts $m$ times has no endpoint terms and the derivative of $D_0^mR$ is square integrable with weight $x(1-x)$. By Bessel's inequality applied to $p'_n/\sqrt{n(n+1)}$ in this weighted space, and one further integration by parts,
$$
          \sum_{n\ge1}[n(n+1)]^{2m+1}|\langle p_n,R\rangle|^2
                                      <\infty .
$$
Thus its block costs $o(N^{-\ell})$. The block of $F$ has norm at least $cN^{-\ell}$ for all sufficiently large $N$.

In the analytic case choose $a$ with the radius for $G$ in the $x$ variable larger than two. Taylor truncation at degree $N-1$ bounds its block by $K L\,2^{-N}$. Take $N$ the next integer above $C_0(1+\log L)$ with $C_0$ large enough that the last bound is at most $c N^{-\ell}/2$ and $N$ is in the preceding range. Apply (LA7), the constant being invisible, to get (LA1). In the smooth case repeated integration by parts with $D_0$ bounds its block by $K_p L N^{-2p}$ at any fixed $p$. Choose $2p>\ell$ and $N$ of order a sufficiently large multiple of $L^{1/(2p-\ell)}$, then take $p$ large for the prescribed $\gamma$. This proves (LA2). The case $e>1$ is immediate by decreasing constants. All constants are independent of what the completion does away from the prescribed patch.

## LA5. Nonvacuity at the same finite geometries

Use the actual analytic version O9, whose initial wall and its reflection are real analytic, without a rotational open patch, with the indicated five-jet and two pressure directions. Here $T_{10}\ne0$. We apply the port construction with this envelope in place of the one used in the original Z1. We specify the substitutions to avoid any presumption of a simultaneous vanishing and nonvanishing obstruction.

Use the following winding fact at the dihedral geometry O4, with the real even and odd chamber basis of O8. On a buried collar circle the odd conormal has strictly opposite signs on the open semicircles by the half-chamber ground state and Hopf's lemma. At their two endpoints a rotation of this odd mode by $2\pi/3$ has opposite nonzero conormals, since the two points lie in opposite rotated open halves. This rotation is a combination of the two basis vectors, so the even conormal has nonzero opposite signs at these points. The pair therefore has degree of absolute value one and is nowhere zero. All changes to O9 can be taken small enough in the local smooth norms and in energy-form pullback for this to persist. The full first excited doublet, topological disk faces and the three controls used in Z1 also persist as shown in O. For this application replace the initial housing exclusion and reference choice in Z1 by the strict obstruction and geometry just given. No other part of the proof Z1–Z6 depends on the earlier envelope choice. In particular the collar is a fixed portion of the resulting analytic reference room, although the completed buried walls need only be smooth away from that collar.

This gives one fixed exterior and a sequence of genuine legal finite completions for which **all three errors in LA1 tend to zero together** (take the optimal Dirichlet fit, or the explicit scaled pair of modes). The full isolated second and third levels remain exactly one, with common adjacent gaps. The pressures of the exterior are fixed. The three local field norms on **each** fixed neighborhood of a point with $T_{10}\ne0$ must obey their individual exponential lower bounds along this sequence. These may be paid by resonant amplification, without bound on the input-to-interior operator in the changing room. In particular (LA1) gives a logarithmic restriction on the port sizes:
$$
 \left\|q-\alpha_j^{-1}
       (\partial_\nu e_{1,j}+i\partial_\nu e_{2,j})\right\|_2
                  \ \ge\ c(1+|\log\alpha_j|)^{-21}
$$
for all late indices, by the global orthonormality of the two modes. No rate of the reverse inequality is assumed.
