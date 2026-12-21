# Quantitative cost of a nonzero continued second phase

## Theorem Q

Fix an exterior, a fixed projection and a physical continuation as in Theorem B in the one-chamber setting of Theorem L. Assume $\mathcal R$ of (B5) is not identically zero. Consider any family of smooth legal completions with this same exterior and the following uniform priors.

* There is a fixed enclosing ball and a common bound on the truncated Dirichlet radiation inverse for $G_A$ in the spaces of (L3).
* There are uniform smooth charts through order two, with controlled coordinate inverses, multiplicity and positive sizes, a uniform normal collar and extension constants as used for (L3)–(L6). Near the circle use a common graph tube for each whole wall, with $C^2$ bounds and with no other sheets in that tube.

Use the same bounds $H\ge c_*\mathrm{Id}$ and $\|C\|\le C_*$ on the auxiliary operator. Then there is a uniform positive lower bound on $\Phi$ throughout this family, without higher-order edge-jet priors and without any chamber spectral gap assumption.

More explicitly, take a sufficiently small fixed $s>0$ and an angle $\theta_*$ with
$$
                   D=|\mathcal R(-s,\theta_*)|>0 .
$$
Such an $s$ exists arbitrarily close to zero by analyticity on the negative interval. Then with positive constants uniform for these completions,
$$
            \Phi\ \ge\ c\exp\big[-C\min(1,D)^{-M}\big].       \tag{Q1}
$$
The constants may depend on $s$, the fixed exterior continuation, its bounds and those of the priors. No uniformity is asserted as the site tends to the edge, as an exterior varies without these controls, or as the geometric or inverse bounds degenerate. For the examples of G with a nonzero $b_j$ the hypothesis holds despite identical zero values for all the exterior logarithm coefficients.

## Proof

Let $H_I(u,\theta)$ be the actual wall graph of a completion, including its negative arm, written in the variables of E. The matching tangent and the $C^2$ bounds give $H_I=O(u^2)$, $\partial_uH_I=O(|u|)$ uniformly there. At the actual boundary point
$$
              P=(u=-s,\ a=H_I(-s,\theta_*),\theta=\theta_*)
$$
we have
$$
                         |Z^{\rm ext}(P)|\ge c_0 D ,           \tag{Q2}
$$
where $Z^{\rm ext}$ is the continuation from B. Indeed both graphs at that argument lie in the fixed small-slope cone of (B6). Along the segment between them the derivative in $a$ of $\Re(\bar\xi_0W)$ has one sign and modulus at least $c s$, by (B3) and the projection margin. The derivative of the other projection has size at most $Cs$. Hence the distance between the graphs there is at most $C|W(P)|/s$ and the residual on the first-phase graph is at most $C|W(P)|$. The positive scalar relating $W$ to $Z$ is bounded above and below in this tube. This proves (Q2).

Use the difference $V=U_A-Z^{\rm ext}$ wherever the continuation sector intersects $G_A$. At $P$ it has the boundary value $-Z^{\rm ext}(P)$ because the physical wall is Dirichlet. In a fixed annular neighborhood at radius comparable with $s$ the value on the fluid side is uniformly $1/2$-Hölder up to the wall. In fact (L3) with the fixed incident boundary term gives a uniform local $H^2$ bound on $U_A$. Use the three-dimensional Sobolev estimate $H^2\hookrightarrow C^{0,1/2}$ in smooth charts, extending locally through the flattened boundary by linear combinations of two reflected values matching value and first derivative. The continuation is smooth and uniformly bounded with its first derivatives on a slightly enlarged compact annular region in (B2). Thus
$$
 |V(X)-V(P)|\le C|X-P|^{1/2}                                 \tag{Q3}
$$
for nearby points in the fluid, and $V$ is uniformly bounded along the arc below. On the exterior starting sector, the transposition inequality (L6) gives
$$
             \|V\|_{L^2(\mathcal A_{3s/4})}\le C\sqrt\Phi .     \tag{Q4}
$$
The transposition argument only used the source bound up to two derivatives, not the high Taylor estimates at the end of L. For the seam term one uses the bounded derivative from (B3).

We specify a chain inside the region of comparison. Keep $\theta=\theta_*$ and the physical meridian radius $r_P=(s^2+H_I(-s,\theta_*)^2)^{1/2}=s(1+O(s^2))$. The angle $\varphi_P$ of $P$ is $-3\pi/4+O(s)$. Let $X(\alpha)$ denote the point on this circle with angle $\varphi_P+\alpha$, for $0<\alpha\le\alpha_0=-\varphi_P$. The starting center is $X(\alpha_0)$ at angle zero. The arc lies in the continuation sector and on the fluid side of the actual wall. More specifically a ball of radius $\kappa r_P \alpha$ about each point lies in the comparison region for fixed sufficiently small $\kappa>0$. To see this, near the endpoint the derivative of $a-H_I(u,\theta_*)$ in the direction of increasing angle is at least a fixed multiple of $r_P$, since $a=r_P\cos(\varphi+\pi/4)$ and $|\partial_u H_I|\le C s$. On the rest of the arc the difference is bounded below by a positive multiple of $r_P$. A uniform spatial Lipschitz bound for the defining graph and absence of other sheets in the uniform tube give the distance estimate. The slight angular enlargement in (B2) leaves a fixed positive angular margin, and the chosen annular neighborhood can include all these balls. The starting ball can also be taken inside $\mathcal A_{3s/4}$ by reducing $\kappa$.

Lift $V$ to the harmonic function $e^\tau V(X)$ in four variables near the arc, centering the balls at $(X(\alpha),0)$. Take radii $R(\alpha)=\kappa r_P\alpha/4$. Write $M(\alpha)$ for the square root of its mean squared modulus on the ball of this radius. It is at most a fixed $K\ge1$, also for the fourfold radii. On concentric balls the mean squared modulus of a harmonic function is a sum of nonnegative constants times $r^{2j}$, by its expansion in homogeneous harmonic polynomials and their spherical orthogonality. Thus the square root of this mean at $2R$ is bounded by the geometric mean of its values at $R$ and $4R$. Use $\alpha_j=\alpha_0\lambda^j$ for a fixed $0<\lambda<1$ sufficiently close to one. Consecutive centers are at distance at most $r_P\alpha_j(1-\lambda)$, so the next ball is in the ball of twice the current radius. The ratio of volumes is uniformly bounded. Consequently for a uniform constant $A\ge1$,
$$
       M(\alpha_{j+1})\le A\big(K M(\alpha_j)\big)^{1/2},
       \qquad M(\alpha_0)\le C_s\sqrt\Phi
$$
by (Q4) at the start. Thus for $K_1=A^2 K$,
$$
 |V(X(\alpha_j))|\le M(\alpha_j)
    \le K_1 \big(C_s\sqrt\Phi/K_1\big)^{2^{-j}},              \tag{Q5}
$$
the pointwise estimate following from the harmonic mean-value formula.

Set $D_0=\min(1,D)$. By (Q2)–(Q3) take the first $j\ge0$ such that
$r_P\alpha_j\le c_1 D_0^2$ with $c_1>0$ small enough for the boundary comparison and Hölder estimate. Then $|V(X(\alpha_j))|\ge c_0D_0/2$. For this choice $2^j\le C_s D_0^{-2\log 2/|\log\lambda|}$. Substitution in (Q5) and rearrangement gives
$$
 \sqrt\Phi\ge (K_1/C_s)
       \big(c_0D_0/(2K_1)\big)^{2^j}.
$$
Reduce $c_0$ if necessary so the base is less than one. Absorb $1+|\log D_0|$ by a further inverse power of $D_0$ to obtain (Q1), as claimed.

This is a quantitative obstruction to small loss in the fixed physical experiment with the listed priors. It is compatible with arbitrarily small losses along paths that collapse the geometry or lose those uniform bounds.
