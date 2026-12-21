# A finite smooth neighborhood of the tilted spherical collars

Author supplement to **edge-limit-real.md** and **edge-limit-samples.md**. This is a uniform finite obstruction for smooth perturbations. The perturbed wall need not be analytic. No compactness, topology bound or smoothness bound is imposed on the remote part of the wall beyond legality. The hypotheses include a bound on the local physical field and one fixed-width route to the outer shell. The proof gives existence of a finite differentiation order and a positive neighborhood size, not numerical values of those two constants.

## 1. Geometric and physical hypotheses

Use the unit receiver normalization of **edge-limit-collar.md**. Allow $\epsilon$ to vary in a compact subinterval of $(0,\pi/2)$ and $K$ in a compact subinterval of $(0,\infty)$. In the fixed mirror $x=0$, $P=0$ and $n,n^\perp$ are a fixed orthonormal pair, the incident wave is $e^{iK n\cdot X}$ of coefficient one and $|\eta|=1$ is arbitrary but fixed for the readings of a given body. Put $b=\cos\epsilon$, $C=-bn$ and $O=C-e_x\sin\epsilon$. The reference sphere $\Sigma$ is the unit sphere about $O$, and $\Gamma$ its mirror intersection.

Fix a small collar size $\xi>0$ independent of $\epsilon$. On the spherical band
$$
                      Z\in\Sigma,\qquad |Z_x|<2\xi ,
$$
take normal coordinates $X=Z+a(Z-O)$, $|a|<2\xi$. Choose $\xi$ sufficiently small for all these bands to be regular tubular bands of the circles. Suppose the entire physical wall in this neighborhood is a single smooth graph $a=f(Z)$, with fluid $a>f(Z)$, $f(P)=0$. Norms on the band can be taken in the regular coordinates $(Z_x,y)$, where $y$ is the azimuth about $C$ in the mirror coordinates. In particular
$$
   Z=C+Z_x e_x+
      \sqrt{1-(Z_x+\sin\epsilon)^2}\,(n\cos y+n^\perp\sin y).
$$

All bodies lie in a fixed $B_R(C)$, $R>3$. Fix a small $t_*>0$ so $P+t_* n$ lies in the smaller collar on its exterior side with a positive margin at every reference tilt. Assume a clear path from that point to the shell $R+1\le |X-C|\le R+2$ of fixed minimum fluid clearance and bounded length, all in a fixed larger ball with a margin. Fix a bound $\mathcal M_0$ for
$$
       1+\|U\|_{L^2(G_A\cap B_{R'}(C))}\le\mathcal M_0,
$$
where the ball with radius $R'$ includes the collar, path, shell and fixed-width neighborhoods used for interior estimates. A bound restricted to those neighborhoods suffices. As before $U$ always denotes the genuine complex exterior total for the given material.

There are a finite integer $r\ge4$, $\delta>0$, $c>0$ and $t_0>0$, depending only on the fixed parameters, such that if $\|f\|_{C^r}<\delta$, then for some $0\le i,k\le r-3$ the real function
$$
               F_i(t)=\Re(\eta\,\partial_x U(P+t e_i)),
          \qquad e_i=n\cos\lambda_i+n^\perp\sin\lambda_i,\quad
                          \lambda_i=\pi/[12(i+1)]
$$
satisfies
$$
                   |F_i^{(k)}(t)|\ge c\qquad(0\le t\le t_0).      \tag{F1}
$$
Only fluid-side values and their smooth boundary limits occur. All these segments are in the fluid except at the starting point, by the positive angle margin and small $C^1$ perturbation at $P$.

## 2. Proof of the uniform finite-order assertion

We first prove that some finite order and positive constant work at $t=0$. Otherwise we can take integers $s\to\infty$ and legal examples as above such that $\|f_s\|_{C^s}<1/s$ and
$$
        |F_{s,i}^{(k)}(0)|<1/s,\qquad 0\le i,k\le s-3 .
$$
Pass to a subsequence on which the reference tilt, frequency and phase converge. On smaller fixed bands and a smaller collar the fields pulled back by the normal charts with graph shift $a\mapsto a+f_s(Z)$ have a subsequence converging in every fixed $C^k$ on the closed fluid side. Here are the bounds behind this extraction. In local charts the coefficient matrices are uniformly elliptic and converge with every fixed number of derivatives to those of the limiting spherical chart. The Dirichlet trace on the flattened wall is zero. The fixed local $L^2$ bound and local Dirichlet estimates give uniform $H^p$ bounds for every fixed $p$ on smaller closed half boxes once $s$ is large. Explicitly the initial local $H^1$ estimate follows by testing the divergence equation against a cutoff squared times the conjugate solution. Difference quotients parallel to the flat boundary retain zero trace; testing their equations in the same way estimates one gradient of each successive tangential derivative, since differentiated coefficients multiply only earlier gradients and cutoff terms. The equation, whose normal-normal principal coefficient is bounded away from zero, then expresses two normal derivatives by terms with at most one normal derivative, and differentiated versions give all higher derivatives by induction on normal order. These estimates use only fixed derivatives of coefficients for each fixed $p$. Shrinking the boxes a fixed amount and using Sobolev embedding and compactness gives the asserted convergence by diagonal selection and a finite covering. In particular fixed Cartesian derivatives at $P$ converge by the chain rule.

Simultaneously pass to the limit along one path. A uniformly bounded chain of overlapping balls with a positive clearance margin is obtained by sampling each path at arclength steps at most one eighth its clearance, reducing the common radius further if needed at the starting collar and terminal shell. Pass to a subsequence on which the number of balls is fixed and their centers converge. Smaller fixed balls at the limit positions remain in the fluid of the sequence, with successive overlaps. Interior elliptic estimates and the same compactness also give convergence on these balls and a slightly larger open shell than a fixed interior subshell of the limiting shell. These limits agree with the collar limit and with each other on open overlaps. It is unnecessary to take a limit of the exterior domains themselves.

The resulting Helmholtz field $U_\infty$ has a genuine clean spherical Dirichlet collar, and a connected chain to the shell. Apply the local spherical extension in §5 of **edge-limit-collar.md**. The limit real reading on the mirror is analytic there. Every homogeneous Taylor part at $P$ vanishes on all $e_i$ by the extracted derivatives, hence is zero by polynomial interpolation. The real reading therefore has zero jet to every order.

Although the extracted solution was defined only in this collar and connected region, it still has exactly the outer-shell incoming data required in **edge-limit-real.md**. Indeed for each fixed $j$ the projected coefficients of the scattered wave on the shell are multiples of $H_j(K_s r)$ about the centers $C_s$. These identities pass to the limit because the fields on the shell converge, the centers and frequencies converge and the one-dimensional outgoing span varies continuously there. Concretely one may recover each multiplier by orthogonal projection on a fixed compact radial subinterval, using the nonzero squared norm of $H_j$. This is an identity for every integer $j$ of a single limit field. The regular coefficient is still that of the limiting incident plane. Thus the proof of **edge-limit-real.md** applies: only the spherical germ, the path, a shell neighborhood and these projected identities were used. Equivalently apply its estimates for each number of zero jet orders, with a finite bound for the limit on smaller fixed neighborhoods. They would force an unbounded norm, a contradiction.

We have proved the required finite derivative lower bound at $P$. Increase the finite regularity order $r$ further if necessary and shrink $\delta$ so that every derivative appearing there has a uniform next-derivative bound along short fluid segments, by the same local boundary estimates with a fixed number of differentiations. The mean value theorem and the angle margin give (F1) with a smaller $c$ and $t_0$. This completes the proof.

## 3. Weak sign tests and an explicit power once the order is known

Keep $D,\beta_s,X_j^\pm,d_j$ as in **edge-limit-samples.md**, and restrict to the selected direction $i$. Every weak pass with $\tau(2j)\le t_0$ supplies a distinct zero of $F_i$ on $[0,t_0]$. By Rolle's theorem there are at most $k$ such passes on the entire tail. This includes $k=0$, when no passes occur.

For $J\le j<2J$ large with $i(j)=i$, if $d_j\le d_*$ the corresponding interval contains a point $t_j$ with $|F_i(t_j)|\le d_*$ as before. Distinct such points are separated by at least $a_* J^{-1-1/\beta_s}$ for a positive fixed $a_*$. If there were $k+1$ of them, their divided difference of order $k$ would have magnitude at least $c/k!$ by (F1) and the interpolation mean-value theorem. On the other hand the explicit barycentric formula bounds it by
$$
                (k+1)d_*\,a_*^{-k} J^{k(1+1/\beta_s)} .
$$
Consequently, with a uniform positive $c'$ over the finite orders, all but at most $k$ indices of the selected direction in that block obey
$$
                         d_j>c' J^{-k(1+1/\beta_s)}.              \tag{F2}
$$
The derivative test at order zero gives this directly when $k=0$. Since $i$ belongs to a fixed finite list, at least a fixed positive fraction of every sufficiently large dyadic block obeys the corresponding lower bound with the largest allowed exponent. The selected direction and derivative order may vary from body to body. They are fixed before choosing the block.

The same separated-point conclusion applies to other schedules with a comparable separation bound in a block. In particular one need not infer failure from the tiny size of natural near-wall readings. Here the quantitative test is a repeated-point divided difference of a real physical trace with an actual nonzero derivative on a fixed segment.

The finite smooth neighborhood result presupposes the stated field bound and the clear path. It is not a proof that those bounds hold uniformly over arbitrary families of obstacles. No independent global compactness of the remote shapes was used.
