Let $k>0$. For the radiation-range theorem, an obstacle $D\subset\mathbb R^3$ is assumed nonempty and open. It is bounded, has $C^\infty$ boundary $\Gamma$, and has connected exterior $G_D=\mathbb R^3\setminus\overline D$. Its exterior normal points from the material into $G_D$. For the coefficient-one plane wave

\[
p_d(x)=e^{ikx\cdot d},\qquad d\in S^2,
\]

write $U_D=p_d+u_D^s$, where $u_D^s$ is outgoing and $U_D|_\Gamma=0$, and write $g_D=\partial_\nu U_D$. All assertions are at this same, fixed $k$.

Let $P_D^+$ be the outgoing exterior Dirichlet Poisson operator, $T_D^+=\partial_\nu P_D^+$ its Dirichlet-to-Neumann map, and $T_D^-$ the incoming analogue. We use

\[
J_D=\frac{T_D^+-T_D^-}{2i}.
\tag{1.1}
\]

For real Dirichlet data, this is the ordinary imaginary part of the outgoing normal derivative. Reciprocity and Green's identity give $T_D^-=(T_D^+)^*$ on the usual Sobolev duality, so (1.1) is also the operator imaginary part. The proof below constructs its unique smoothing extension to all distributions on $\Gamma$.

The complete conclusions are:

1. Actual strictly nested concentric sound-soft balls can have identical full far field for a nonzero **$L^2$ Herglotz input**, while a scattering eigenphase moves strictly through a complete turn. Thus a strict phase derivative alone does not exclude an endpoint kernel.
2. For every nonempty admissible $D$, every $d\in S^2$, and every $|\zeta|=1$,
   \[
   \operatorname{Im}(\zeta g_D)\notin J_D\bigl(\mathcal E'(\Gamma;\mathbb C)\bigr).
   \tag{1.2}
   \]
   This includes, in particular, the $H^{1/2}$ version. The distributional conclusion includes the boundary-regularity justification, not an assumption that a rough Poisson field has classical traces.
3. For each prescribed $k>0$, there are actual bounded smooth obstacles $\overline D\subset H=B_R$ and a nonzero real solution
   \[
   (\Delta+k^2)W=0\text{ in }H\setminus\overline D,
   \qquad W=0\text{ on all of }\partial(H\setminus\overline D),
   \tag{1.3}
   \]
   whose outer normal derivative satisfies
   \[
   \partial_r W|_{\partial B_R}\notin
   J_{B_R}\bigl(\mathcal E'(\partial B_R;\mathbb C)\bigr).
   \tag{1.4}
   \]
   Consequently the full, genuine Dirichlet shell equations do **not** imply the radiation-range membership needed to combine them with (1.2).

4. There are such genuine smooth shells with a two-dimensional real Dirichlet eigensubspace whose entire nonzero outer-flux span is disjoint from $J_{B_R}(\mathcal E')$. This remains true after taking the complex span. The full proof, including smoothness at the polar axis, is in Section 9.

We also prove a calibration result: one plane wave distinguishes concentric balls of different radii, despite conclusion 1. This identifies an actual additional physical constraint which the phase-wrap argument discards.

Also prove the exact physical nested trace factorization on all finite-order angular distributions in Section 7, and the complete strengthening in Section 9: for every prescribed k>0 there is one real analytic smooth nested shell H\closure(D), H=B_(2pi/k), with two linearly independent real Dirichlet eigenfunctions W_c,W_s at k^2 whose complex two-dimensional outer normal-trace span intersects J_H(Eprime) only in zero. The claim concerns this specified two-dimensional eigensubspace, not the entire eigenspace dimension and not a prescribed-plane-wave physical same-data pair. All other quantitative choices and regularity statements are exactly those in the complete proof.

