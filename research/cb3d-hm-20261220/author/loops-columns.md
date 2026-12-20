### focus-jets.md, conventions and regularity for the helical comparison

We expand explicitly on the applications of the preceding estimates. The analytic parabolic variables used below are
$$
     t e^{-i\theta}=S+\mathrm i X_0,\quad
     \xi=1+(S+X_0)/2,\quad\eta=1+(S-X_0)/2,\quad
     \varrho=\xi\eta,\quad x_0=(\xi^2-\eta^2)/2.                 \tag{F28}
$$
They give precisely the stated conformal map. The vertical-translation chart applies in the smaller mixed collar, including at complex shifts. The flat heights are extended by zero past the rim. Inside the physical strip the conjugated meridian potential at integer character $n$ is $H^2(k^2+(1/4-n^2)/\varrho^2)$. All coefficients and pressure transformations in the proof use three-dimensional cylindrical volume. We use $(\mathrm{AC}4)$ throughout to specify the regular free coefficients.

Hereafter **focus-jets.md §3** means the regular strip expansion proved in rooms-oblique-any.md §2 together with the following consequences. For the comparison subtract the regular coefficients of the chosen exact local solution (Y1) from the coefficients of the normalized mixed field to get $a_j(\ell)$. The same expansion applies to the difference since the operator change on the germ is flat to every needed order. With all $a_j$ zero through index $K$ and $\nu_K<\beta<\nu_{K+1}$ avoiding the exceptional powers, the conjugated field difference is $O(t^\beta)$ in the strip norm. With arbitrary differences the explicit lower terms through that weight are linear combinations of the $a_j$ and their angular derivatives by (AC4). The pressure therefore splits as
$$
             q=q_{\rm germ}+q_a+e,\qquad
 \|e(su,\ell)\|_{H^d_\ell L^2(1<u<2)}\le C_d s^{\beta-1},\qquad
 |q_a|\le C t^{-1/3}\sum_{j=0}^K\|a_j\|_{C^b}.                    \tag{F30}
$$
For the last bound use the leading $t^{2/3}$ and the strict margins of all higher powers with logarithms. The pressure estimate follows by tracing the first derivatives on the translated strips and dividing by $t$. Flat metric changes times the finite terms may be included in the error. For a fixed smaller collar use smooth cutoffs for all expansions away from zero.

Higher fixed derivatives of remainders on a compact translated strip follow from the equation by tangential differentiation, recovery of the second normal derivative and Sobolev embedding, enlarging the initial regularity count. In detail, use the unweighted estimates on scaled single-face and interior balls to estimate all fixed derivatives of the original field with the corresponding scale factors. Boundary tangential differences preserve zero Dirichlet values, or one reflects evenly through the flat Neumann plane. Coefficients and their scaled derivatives are bounded on these balls. Thus all fixed differentiated flat errors are above the chosen weight by using sufficiently many vanishing jets. The equation for the remainder on translated strips has the fixed transverse Laplacian as principal part after putting those errors on the right. The remaining potential with two azimuthal derivatives gains two powers, so at each successive regularity step one uses two more azimuthal estimates from the same strip proof. Since all operations use finitely many inverses and bounded estimates on smaller charts, the coefficients and remainders have the corresponding bounds for nearby geometries and for small complex shifts. They vary holomorphically for holomorphic pullbacks: the energy solution is holomorphic by (F16), local estimates give the same bounds in the stronger spaces for Cauchy integrals on smaller balls, and extraction is by the fixed strip inversions. This argument requires a finite number of graph derivatives fixed before taking a sufficiently small radius. The later estimates at large higher norms use a polynomial bound proved separately in helix-limit.md §2.

For the high-frequency controls and just the finite initialization take the reciprocal normalization in (AC9)–(AC10). Use both real components of
$$
      \mathcal R_{j,n}=(1+|n|)^{\lambda-\nu_j}
                   [T_n(a_{l,n})_{0\le l\le K}]_j,\qquad
                   \lambda=\nu_0,                                \tag{F31}
$$
after the character shift described in helix-start.md. This transform and its inverse have at most polynomial growth in the absolute character $n$ by the finite triangular recurrence. At fixed lower order the coefficients converge under (TS7) and graph convergence on the indicated local balls. Indeed local energy converges on the larger chart by (TA3). A difference of local solutions after pullback satisfies the same local equation with a load from coefficient differences times the comparison solution. The differences of graph errors are flat to the required finite order and small in the corresponding weighted bounds. The localized angular differences, scaled estimates and strip calculation therefore give convergence on smaller charts. The same argument applies to the regular corrections of the singular tests at any fixed frequency. The explicit singular models agree up to changes of the local operator in their cutoff errors. Every such error has the stated local load bound, so (TS7) controls the energy correction.

**focus-jets.md §4** denotes (AC2)–(AC3) applied to the high columns. In (AC9) the projected area is $(1-t/\sqrt2)\,dt\,d\ell/\sqrt2$. For input $M^{1-\lambda}h(Mt)$ and leading pressure $\phi'_1(\alpha)t$ after character removal, the limit moment is therefore
$$
        L_j(h)=\frac{\kappa_j\phi'_1(\alpha)}{2\sqrt2\,\nu_j}
                              \int_1^2 h(s) K_{\nu_j}(s)\,ds .     \tag{F33}
$$
In (AC13) the first weight-adjusted profile for $z=|n|/M$ is $z^{1+\lambda}\kappa_j K_{\nu_j}(zs)/(zs)$ with an additional common smooth factor $1+O(M^{-1})$ for $z$ near 1. Hence relative character shifts of one unit must be retained even though estimates of the errors may use (AC3). We will use the analytic-in-$1/M$ model through relative order one only. The exact higher-order columns will act through a different signed-test convention; the two sets of rows are related by a triangular change with polynomial costs on finite blocks.
