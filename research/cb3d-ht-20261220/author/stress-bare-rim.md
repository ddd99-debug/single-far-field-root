# Testing the degree-four equality without a common inner ball

Author-side mathematical stress test, not a verification receipt. No independent verification was launched. The earlier notes [waist](waist.md), [physical estimates](stress-waist-physical.md) and [ray test](stress-waist-rays.md) supply the preliminary estimates used below.

## Scope and normalization

Use $L=\Delta+1$, $p=e^{iz}$, and $R(x,y,z)=(-x,-y,z)$, with $Rf=f\circ R$. Let $A_j,B_j=RA_j$ be the smooth positive radial graphs of the question, interpreted as solids. Put $Q_j=B_j\setminus\overline{A_j}$, $O_j=A_j\cup B_j$, and $Q_j^\pm=Q_j\cap\{\pm z>0\}$. Assume the shrinking waist of waist.md, so that the equatorial cut can be removed by cutoffs equal to zero near that cut and tending to one with vanishing $H^1$ cost on the fixed housing. Assume the lower radial bound is $a\ge0$ and the upper radial bounds tend to $b=b_4(a)$, the first degree-four radial Dirichlet zero at unit energy above $a$, regular at zero if $a=0$. This includes arbitrary positive inner radii tending to zero. Enlarging the upper bounds also treats $\limsup$ of the actual outer radii at most $b$.

Write $U_j,Z_j$ for the zero-extended exterior totals of $A_j,O_j$, and $W_j$ for the zero extension of a mode $w_j\in H^1_0(Q_j;\mathbb C)$ with $Lw_j=0$ in $Q_j$. Define
\[
 \beta_j=LZ_j,\quad \Sigma_j=\partial B_j\cap G_{A_j},\quad
 r_j=(-LW_j)|_{\Sigma_j}+R_*[(-LW_j)|_{\Sigma_j}],\quad
 E_j=\|\beta_j-r_j\|_{\rm TV},\quad m_j=\|W_j\|_2 .
\]
Here $G_{A_j}=\mathbb R^3\setminus\overline{A_j}$. The assumed pressure fit is $E_j/(1+m_j)\to0$.

**Conclusion.** Such a sequence is impossible if $m_j\ge m_0>0$. In fact it suffices that each $Q_j$ admit some nonzero Dirichlet mode at this frequency, in particular if each $w_j$ is nonzero. This includes a sequence of distinct true matches with the stated transverse seams by §3 of the physical estimates and uniqueness of continuation of the genuine $A_j$ field. That field cannot vanish on a nonempty open chamber because it has the prescribed plane at infinity.

## 1. Uniform estimates, and why the mass assumption can be weakened

Sections 2 and 4 of the physical estimates use the multiplier wall sign $X\cdot\nu\ge0$, a fixed upper enclosing radius and local estimates of zero extensions. Those arguments require no family-uniform positive inner radius. Smooth approximation of the maximum radial graph is performed separately for each $j$. In particular $U_j,Z_j$ are bounded in $H^1$ on each fixed ball, $\|\beta_j\|_{\rm TV}$ is bounded, $\|r_j\|_{\rm TV}\le C m_j$ by (P3), and (P7) gives, for any fixed sufficiently large $T$,
\[
  \|U_j-Z_j-W_j\|_{L^2(B_T)}\le C_T E_j,\qquad
  m_j\le C_T(1+E_j).
\]
For this application enlarge the fixed outer housing used in (P7) to include $B_T$ and use that all three extensions vanish in $A_j$. The normalized fit now gives bounded $m_j$ by absorption and $E_j\to0$. Testing with the mode gives $\|\nabla W_j\|_2=m_j$.

If $m_j\to0$ on a subsequence, then $\|\beta_j\|_{\rm TV}\to0$. Since $Z_j=p-S\beta_j$ with $S$ convolution by $e^{i|X|}/(4\pi|X|)$, this gives strong local $L^2$ convergence of $Z_j$ to $p$ by the local square integrability of the three-dimensional kernel and uniform compact support of the measures. Take *any* normalized mode $H_j$ at unit energy on $Q_j$, extended by zero. Its gradient norm equals one, so a subsequence converges strongly in $L^2$ to an $H$ of norm one. But $Z_j H_j=0$ almost everywhere gives $pH=0$ in $L^1_{\rm loc}$, impossible. Hence $\liminf m_j>0$. Without a nontriviality condition small obstacles could have a vanishing pressure error against the zero trial function.

Take weak local $H^1$ and strong local $L^2$ limits $U,Z,W$ and a weak-* measure limit $\beta$ of the $\beta_j$. Then
\[
 U=Z+W,\quad LZ=\beta,\quad Z=p-S\beta,\quad
 ZW=0,\quad W(RW)=0,\quad W\ne0.
\]
The layer passes in distributions by convolution against smooth test functions, and its source is supported in the closed radius-$b$ ball. Products pass in $L^1_{\rm loc}$ by strong $L^2$ convergence. The support of $W$ lies in $a\le |X|\le b$. In particular $U=Z$ beyond $b$.

## 2. Independence only where mass survives

For a nonempty angular open set $C$ let $\mathcal C$ be the cone of all positive radii in directions $C\cup RC$. Write $P_\alpha h=\Re(e^{i\alpha}h)$. The following implication replaces the fixed-core lower bound (67):
\[
  \int_{\mathcal C}|W|^2>0\quad\Longrightarrow\quad
  \int_{\mathcal C}|P_\alpha W|^2>0\quad\text{for each }\alpha .
\]
Indeed if $P_\alpha W=0$ there, apply the local inequality (P3) to $P_\alpha W_j$. For any compact $K\Subset\mathcal C$ use a cutoff supported in $\mathcal C$ and equal to one near $K\cup RK$. It gives
\[
 |P_\alpha r_j|(K)\le C_K\int_{\operatorname{supp}\chi}|P_\alpha W_j|\longrightarrow0.
\]
The absolute error tends to zero, so $P_\alpha\beta=0$ in $\mathcal C$. Hence $P_\alpha Z$ is real analytic on each component of that cone. Since $ZW=0$, it vanishes on a set of positive volume in some component, and thus identically on that component. Along a ray with nonzero vertical direction in the same component the behavior $\cos(z+\alpha)+O(1/|X|)$ contradicts such vanishing. In particular the two quadratures are independent on each **active** open half-space, meaning one with nonzero $W$ there. On an inactive open half-space the same argument with both phases gives $\beta=0$ there. Neither inference uses a neighborhood of the origin. No assertion is made that every open paired cone carries mass.

## 3. Spectral conclusions confined to an active half

Fix an active half, say the upper half. For the two quadratures $u_j$ of $W_j$ the waist cutoffs $\chi_j$ of waist.md give $h_j=\mathbf1_{z>0}\chi_j u_j\in H^1_0(Q_j^+)$, converging strongly in $L^2$ to the respective restricted quadratures. For clarity, $0\le\chi_j\le1$ and $\|1-\chi_j\|_2+\|\nabla\chi_j\|_2=o(1)$ on the housing. Uniform boundedness of $u_j$ follows from the Dirichlet resolvent of $-\Delta+1$ dominated by the whole-space Yukawa kernel applied to $2|u_j|$, which is bounded in $L^2$. Testing the uncut mode with the cut square times $u_j$ gives
\[
    \|\nabla h_j\|_2^2-\|h_j\|_2^2
       =\int_{Q_j^+}u_j^2|\nabla\chi_j|^2=o(1).
\]
These statements hold for every fixed real combination, uniformly on the unit coefficient circle. By independence in §2 their two-dimensional Gram matrices stay positive definite. In particular $\limsup\lambda_2(Q_j^+)\le1$.

If $\lambda_1(Q_j^+)\to1$ along a subsequence, the bottom cluster construction in §5 of the ray test gives a finite-dimensional space $V$ of strong limits closed under modulus, with a disjoint nonnegative basis $F_1,\dots,F_d$. Both restricted quadratures belong to $V$ by the last energy identity and the gap above the whole bottom cluster. Choose $F_i$ with **nonzero coefficient in at least one of these two quadratures**. Such a choice is essential now. Each $F_l$ has nonnegative approximants with the varying-domain dual residual in (W2). Sections 2–4 of the ray test give a small cap $D$ about a positive Lebesgue point of the angular radial norm of $F_i$, on whose paired cone all other $F_l$ vanish. The cap has positive $F_i$ mass by the choice of the point. The hypotheses for the rotated cap hold because directions of $Q_j^+$ require $\rho_{A_j}(\omega)<\rho_{A_j}(R\omega)$, disjoint from their rotations. The ray argument uses separated annuli away from zero only for the logarithmic test. At the cap vertex it uses the Lipschitz solid cone and a narrow-slab Poincaré inequality, with no core truncation. Thus $W$ has positive mass on this pair but its quadratures there are multiples of one real function. This contradicts §2 and proves $\limsup\lambda_1(Q_j^+)<1$.

To obtain the third level directly let $\psi_j$ be a normalized real first eigenfunction on the cut half, again uniformly bounded by the Yukawa estimate. Subtracting the two weak equations gives
\[
   (\lambda_{1,j}-1)\langle h_j,\psi_j\rangle
        =\int_{Q_j^+}\nabla\chi_j\cdot(u_j\nabla\psi_j-\psi_j\nabla u_j)=o(1).
\]
Thus projection away from $\psi_j$ preserves the limiting Gram matrices and energy identity, proving $\limsup\lambda_3(Q_j^+)\le1$. This is the only level upper bound needed below. The resolvent argument of waist.md §2 also supplies the two near-one levels if desired, since those estimates use only the fixed upper housing.

## 4. Equality and the limit of one side of the odd extension

Consider the fixed limiting upper half-shell $a<r<b$, $z>0$, with odd symmetry under $R$. Odd reflection in $z=0$ leaves only even harmonic degrees with odd azimuthal orders. The first two levels, counting multiplicity, come from degree two and are strictly below one. The next eigenspace at one consists exactly of the first degree-four radial mode times degree-four harmonics of the indicated parity. For $a>0$ this is the radial comparison in §6 of waist.md. For $a=0$ put $u_2=r j_2^{\rm sph}(r)$, so that $(\partial_r-4/r)(\partial_r-3/r)u_2=r j_4^{\rm sph}(r)$ by the radial recurrences. At the first and second positive zeros of $u_2$ this equals $-7u_2'/r$ with opposite signs. Thus the first degree-four zero lies strictly before the second degree-two zero. Strict increase of the radial form in the angular degree excludes all higher levels from equality.

Choose a real linear combination $e_j$ from the first three Dirichlet eigenfunctions of $Q_j^+$, extended by zero and of $L^2$ norm $1/\sqrt2$. Impose the two homogeneous conditions that $v_j=e_j-Re_j$ be orthogonal to the first two fixed limiting odd eigenfunctions extended by zero. Disjoint supports up to measure zero give $\|v_j\|_2=1$ and $\|\nabla v_j\|_2^2\le1+o(1)$. After extraction its weak $H^1$ and strong $L^2$ limit $v$ belongs to the limiting odd Dirichlet space. Indeed it vanishes off the closed half-shell, and the half-shell, or half-ball at $a=0$, is Lipschitz. This works even if the enclosing radii approach $b$ from outside. Orthogonality and the spectral gap below one force equality, whence
\[
          v_j\to v\ \text{strongly in }H^1,\qquad
          v=R_4(r)Y_4(\omega).
\]
Here the radial factor is strictly positive on $(a,b)$, and $Y_4$ is nonzero and real analytic on the upper hemisphere. Its zero set has area zero.

Take $e_j\rightharpoonup e$ in $H^1$ and strongly in $L^2$. Then $v=e-Re$ and $e(Re)=0$ a.e. Since the gradient of an $H^1$ function vanishes a.e. on its zero set, $\|\nabla v\|_2^2=2\|\nabla e\|_2^2$, as for the approximants. Hence $e_j\to e$ strongly in $H^1$ too. On each connected angular nodal sector $P$ of $Y_4$ the ratio $e/v$ belongs to $H^1_{\rm loc}$ on $(a,b)\times P$ and takes values in $\{0,1\}$ a.e. It is constant by connectedness and the zero gradient property.

Two product limits are important.
* $Z_jv_j=0$ gives $Zv=0$. Thus $Z$ vanishes throughout this active half-shell up to a null set. The core $r<a$, if present, already has $Z=0$.
* $W_j(Re_j)=0$ gives $W(Re)=0$. On a sector with $e=0$, one has $Re=-v\ne0$ almost everywhere in the shell, so $W=0$ there. The bare convergence $e_j\to0$ would not imply this without the rotated product.

Apply the argument on every active half, extracting a common subsequence when both are active.

## 5. Which exterior field survives

Let $D$ be the radius-$b$ ball if both halves are active, and the open radius-$b$ half-ball on the active side if only one is active. We have $Z=0$ a.e. in $D$. Moreover $LZ=0$ in $\mathbb R^3\setminus\overline D$. In the half-ball case the open inactive half-space has no source by §2, and outside the closed full ball there is no source by compact support. These two open sets cover the entire required exterior. No control of thin material protrusions in the inactive half is postulated. A source on the flat equatorial disk is allowed. The $H^1_{\rm loc}$ zero extension has zero trace on the Lipschitz boundary of $D$, and $Z-p$ is genuinely outgoing by its layer representation. Exterior uniqueness and rotational invariance of both $D$ and $p$ make $Z$ axisymmetric, including its zero extension. When $a>0$ a single active half is in fact impossible: on the inactive half $Z$ would be analytic and zero on an open piece of the core, contradicting the incident plane at infinity.

## 6. Passage from a lower radial interval to the full exterior sector

Take an active sector $P$ where $e=v$ and a test $\phi\in C_c^\infty(\{r>a,\ \omega\in P\})$. Choose
\[
   a<r_0<r_1<\min(b,\inf_{\operatorname{supp}\phi}r),\qquad
   \eta\in C_c^\infty(r_0,r_1),\qquad \int\eta=1,
\]
and $\kappa\in C_c^\infty(P)$ equal to one near the angular support of $\phi$. Set
\[
  \zeta_j(\omega)
    =\kappa(\omega)\int_{r_0}^{r_1}\eta(s)
                \frac{e_j(s\omega)}{v(s\omega)}\,ds .
\]
All divisions occur on a fixed compact set with nonzero denominator. The strong $H^1$ convergence of $e_j$ and boundedness of radial averaging from this cylinder to angular $H^1$ give $\zeta_j\to\kappa$ strongly in $H^1(S^2)$, extending by zero outside $P$. Thus $\phi\zeta_j\to\phi$ strongly in $H^1$ in space. This argument uses no angular $L^\infty$ embedding.

Each $\phi\zeta_j$ is an admissible $H^1_0(G_{A_j})$ test. Indeed its support can only have directions with $\rho_{A_j}(\omega)\le r_1$, because on the open set $\rho_{A_j}>r_1$ the integrand is zero a.e. throughout the lower interval. Every tested radius strictly exceeds $r_1$. Continuity of each radial graph and compactness of the support give positive clearance for that index. Equivalently approximate $e_j$ in $H^1_0(Q_j^+)$ by smooth compactly supported functions and use the same radial integral before taking the strong limit. No fixed tube in the moving exterior is asserted.

Pass in the weak equation for $U_j$ using these strong tests. We obtain
\[
                  LU=0\qquad(r>a,\ \omega\in P).
\]
The connected domain includes the full exterior part of that sector, where $U=Z$ and the rotational derivative $XU=0$ for $X=x\partial_y-y\partial_x$. Since $X$ commutes with $L$, unique continuation gives $XU=0$ throughout this sector. Consequently $XW=X(U-Z)=0$ there.

The other sectors have $W=0$ in the shell by §4. Outside the shell and on inactive halves $W=0$ a.e. The angular nodal sets, equator, axis and radial endpoints have zero spatial volume. Since $W\in H^1$ there is no singular derivative on these sets. Hence $XW=0$ a.e. globally. Slicing in azimuth away from the axis gives $RW=W$. But $W(RW)=0$ a.e., contradicting $W\ne0$.

## Limits of the check

The argument excludes the limiting degree-four equality, hence also sequences with shrinking waist, upper radius bounded by $b_4(a)+o(1)$ and normalized pressure error tending to zero in the stated nontrivial class. It needs no continuation of the half-ball solution into its material. It does not imply a radius bound for unpinched geometries, or exclude arbitrarily large enclosing radii. If the nontriviality condition is discarded entirely, common small dilations of a fixed pair of distinct half-turn-related radial graphs with zero trial mode have $\|\beta_j\|_{\rm TV}\to0$ by (P3), uniform local $H^1$ bounds and scaling: a cutoff at scale $t$ has $\|L\chi_t\|_{6/5}=O(t^{1/2})$ and $\|Z_j\|_6$ is bounded on a fixed ball by the local $H^1$ estimate. Here (P3) is used in its integral form $\int |Z_j|\,|L\chi_t|$ for each real component, directly from the positive part inequalities. This illustrates why an unrestricted zero trial cannot serve as a physical match in the absence of a core.
