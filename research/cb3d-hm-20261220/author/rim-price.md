# The price of a local failure in the real pressure equation

HM author proof. Use the finite paired chambers and the normal conventions of ports.md and a smooth crossing of the kind in rim-moments.md. Position the aperture away from the exposed rim. We only use the genuine $Q_-$, the free exterior and the wall of $A$ in a collar. The result applies to (G), and does not require the prescribed back, or a positive graph in the hidden component. Assume the bounded connected Lipschitz $Q_-$ with its impedance estimate as in ports.md. Assume locally at the full outer circle that $G_A$ is split by the open face $\Sigma$ into $E$ and $Q_-$, with the remaining local sides Dirichlet on $\partial A$. This holds in geometry.md. Keep the given mirror pairing and $p=e^{iz}$.

Denote by $P$ an open part of $\Sigma$ containing its full collar at the rim, for instance $P=\Sigma$. For $P$ away from the rim we state the additional analyticity condition in §4. Write $T_P a=(Ta)|_P$, $\beta_P=\beta|_P$. At any collar satisfying (M1) or (M7),
$$
     \beta_P\notin \operatorname{ran} (T_P T_P^*)^{\gamma/2}
             \quad\text{for all }\gamma>1-\theta
           \qquad\text{for some }0<\theta<1 .                    \tag{C1}
$$
In fact there are normalized adjoint tests $\psi_j$ supported in $\bar P$ along infinitely many integer bands $j\to\infty$, with
$$
   \|T^*\psi_j\|\le 2^{-j},\qquad
   \langle\beta,\psi_j\rangle\ge 2^{-\gamma j},
                \quad 1-\theta<\gamma<1 .                       \tag{C2}
$$
The subsequence may depend on $\gamma$. In particular $Ta=\beta$ is impossible even on that patch. When $J$ symmetry is desired one can use a symmetric patch and project to the even spaces, or replace the patch by its union with its mirror.

## 1. Conditional estimate near a full edge

Let $W=w_-[a]$. For any $F\Subset Q_-$ we have
$$
 \|W\|_{H^1(F)}\le C_F\|a\|^{1-\theta_F}\|T_Pa\|^{\theta_F}
                         \quad(0<\theta_F<1).                    \tag{C3}
$$
To start this estimate choose a small ball crossing only $P$. Extend $W$ by zero there on the exterior side. Its distributional source for $\Delta+1$ is $-T_Pa$ on the interface. Subtract the single layer over the patch to obtain a Helmholtz field in that ball. Its volume norm is bounded by $C\|a\|$ by the chamber estimate and the integrable squared volume kernel. On an exterior subball it is bounded by $C\|T_Pa\|$. Propagate to an interior subball, put back the layer, then use ordinary interior propagation through the connected chamber and interior gradient estimates. These propagations use finitely many three-ball inequalities, with constants allowed to depend on the chosen compact subset.

We detail why this works up to compact subsets of either open Dirichlet face away from their edge. In local normal coordinates the harmonic lift $e^t W$ in one extra variable has a weak odd extension with uniformly elliptic real Lipschitz divergence coefficients, exactly as in §5 of rim-moments.md. One can use that frequency argument in balls centered anywhere in this chart, with a fixed linear normalization of the matrix at the center. The following gives the needed three-ball inference. On comparable radii below a fixed chart size, $\log(H(r)/r^{d-1})$ has derivative $2N(r)/r+O(1)$ and $e^{Cr}N(r)$ increases, for $N=rD/H$. For complex functions one adds the two real energies, using the real parts in the mixed integrals. Partial zero components are harmless. A vanishing ball would imply zero in the physical fluid by the reflection and ordinary harmonic continuation. These formulas also apply across the reflected interface after a linear change by continuity of gradients and the Lipschitz coefficients. Thus for any fixed ratio $L>1$, integration on $[r,Lr]$ and $[Lr,L^2r]$ bounds the first log increment above by a fixed positive multiple of the second plus a constant. Exponentiating gives interpolation with a fixed positive power. Moreover $H/r^{d-1}$ is increasing up to a bounded exponential factor. Hence the volume squared on $B_r$ is at most $C rH(r)$ and that on $B_{2r}$ is at least $c rH(r)$. This gives the same interpolation for volume norms with inner ball $B_{2r}$, middle $B_{Lr}$ and outer $B_{2L^2r}$. Choose $L$ large enough compared to the uniform distortion of the linear normalization. Uniformly over a compact subchart this transfers a bound on sufficiently small balls to balls of twice their radius with a fixed positive exponent. Finite chains give the required estimate in that chart. The lift has comparable local norms on fixed cylinders by integration in $t$ and the Jacobian bounds. For gradients use the energy inequality with a cutoff, obtained by testing with the solution times a squared cutoff. This proves (C3) in such enlarged compact sets. The same argument with identity coefficients gives the initial three-ball estimates. If the lift of a real component is constant on a ball it must be zero because of the exponential in $t$.

For small fixed $b>0$ take the tubular part $D_b$ of $Q_-$ of distance below $b$ to the rim. On its annulus $D_{2b}\setminus D_b$ the closure meets only open Dirichlet faces and the interior, so we have (C3) there. Let $\chi$ be one in $D_b$, supported through $D_{2b}$, with gradient controlled by $C/b$. Then $\chi W$ belongs to $H^1_0(D_{2b})$ and
$$
  \int |\nabla(\chi W)|^2-\int|\chi W|^2
                         =\int|\nabla\chi|^2|W|^2 .
$$
In fixed normal disk coordinates around the smooth circle, zero extension and disk Poincaré give $\|\chi W\|_2\le C b\|\nabla(\chi W)\|_2$. The tubular map and its inverse have bounded distortion independently of small $b$, and the two transverse faces cut the tube in a Lipschitz region. Taking $b$ small proves
$$
       \|W\|_{H^1(D_b)}
          \le C\|a\|^{1-\theta}\|T_Pa\|^\theta.                 \tag{C4}
$$
This use of a small collar requires no smallness of the physical body or the resonance chamber. It bypasses any estimate for Cauchy continuation directly through a corner.

## 2. Summing only what can be paid

The map $T_P$ is compact with dense range and is injective, by ports.md followed by restriction and Cauchy uniqueness. Denote its complete singular system by $(s_i,u_i,v_i)$ and let $P_j$ be the orthogonal projector onto all left vectors for $2^{-j-1}<s_i\le2^{-j}$. There are only finitely many nonempty negative bands. Let $b_j=\|P_j\beta_P\|$. Write $a_j$ for the finite singular inverse of $P_j\beta_P$ on that band. Then
$$
 \|a_j\|\le 2^{j+1}b_j,\qquad
 \|w_-[a_j]\|_{H^1(D_b)}\le C 2^{(1-\theta)j} b_j .
$$
If (C2) failed for all sufficiently large bands, taking $\psi_j=P_j\beta_P/b_j$ whenever $b_j>0$ would imply $b_j<2^{-\gamma j}$ eventually. The sum of the chamber solutions would then converge in $H^1(D_b)$, without needing convergence at the port. Its limit $w$ is Helmholtz with zero wall traces and normal derivative $\beta$ on the open $\Sigma$ collar. Indeed take $b$ within the observed collar, then pass to the limit in local Green identities using $\sum_j P_j\beta_P=\beta_P$. We may take $b$ this small at the outset.

## 3. The local physical contradiction

Glue $w$ to $Z$ across $\Sigma$ near the rim. The traces agree, so the field is $H^1$ on the local *own* fluid. Testing compactly inside this open set only crosses the open interface, where the outward derivatives cancel. Thus the field is a weak Helmholtz solution and has zero Dirichlet trace on both portions of the smooth own wall. The seam itself has surface measure zero. Boundary regularity on the single smooth wall makes the field smooth to the rim, with finite order by the argument of rim-moments.md §5 and nonvanishing of the true exterior solution. The filled obstacle and the incident wave are mirror invariant, so $Z_x=0$ on the visible plane. This is impossible by the rim theorem. In particular the same gluing argument already excludes an exact input.

This proves (C2) with the actual spectral projectors, hence with an explicit choice of testing rows. For any $\gamma'>1-\theta$ choose $\gamma<\min(\gamma',1)$ above $1-\theta$. Membership in the range in (C1) would imply $b_j\le C2^{-\gamma'j}$, a contradiction. The tests also imply
$$
 \inf_{\|a\|\le 2^{(1-\gamma)j}/2}
       \|\beta_P-T_Pa\|\ \ge\ 2^{-\gamma j}/2
$$
on the selected bands. There is no bound on the gaps between those indices. This last estimate alone is not a power law at every budget. The all-budget estimate (P2) in pocket.md uses extra information at the cap.

## 4. A remote test under an extra condition

Suppose $P$ contains a nonempty patch on the connected real analytic open face $\Sigma$, as it does for (G). Here it may be disjoint from the rim. In (C3)–(C4) include in the compact sets a finite strip of open face neighborhoods joining that patch to the full small annulus between distances $b/2$ and $b$ from the rim along $\Sigma$. Paths exist on the open face, and the closed annulus is compact there. Reduce $\theta$ as needed. If (C2) fails, the same sum defines $w$ also along this strip. Its normal derivative agrees with $\beta$ initially on the patch. Both normal derivatives are real analytic in the open face coordinates throughout the strip and the open collar connected to it. They therefore agree on the full open collar, which gives the same contradiction.

For clarity, analytic dependence here can be seen directly. Flatten a small real analytic boundary chart on one side and restrict the solution to a small half-ball where the Dirichlet form on $H^1_0$ is coercive by Poincaré and ellipticity. Pull the solution back by $X\mapsto X+\chi(X)(v,0)$ with $v$ a small real tangential translation and $\chi$ smooth, one on a smaller chart and zero near the spherical boundary. This is a diffeomorphism fixing the spherical boundary and preserving the flat zero condition. The pulled-back divergence coefficients and mass are analytic in $v$ in sup norm by the analytic chart, bounded cutoff derivatives and inverse matrix series. The trace is fixed on the entire half-ball boundary. Lift by the original solution and use the norm-convergent inverse series on $H^1_0$. The translated solutions thus depend analytically on $v$ in $H^1$ in the smaller chart. The co-normal distributions on the flat subpatch also depend analytically in a local $H^{-1/2}$ norm by Green testing with bounded lifts there. These are precisely the translations of the original flux density relative to chart area coordinates. Each tangential derivative of order $n$ therefore has norm $\le C^{n+1}n!$ locally in that negative norm. Taking two more derivatives and using a fixed cutoff gives the same factorial bounds in sup norm on a yet smaller two-dimensional patch by Sobolev embedding ($H^{3/2}$ suffices). The analytic positive area density can be divided out. This proves the assertion for each physical side. Smooth nonanalytic faces need not have this propagation property.

The power loss here uses one fixed patch and one fixed physical configuration. It is independent of any attempted input, any expansion order, and the completion of the positive chamber at fixed $Q_-,I,O$. In particular, in (G) this estimate for the measured pressure costs no continuation of a special back arc at all.
