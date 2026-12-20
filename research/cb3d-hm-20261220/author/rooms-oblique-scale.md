# A shrinking active annulus and the exact mixed coefficient map

HM author proof for one update about a **fixed** member. We use the mixed collar, coefficient convention and actual outgoing inverse of rooms-oblique-any.md (AC1)–(AC14). In particular this can be the mixed field on a fixed finite apparatus with distant material and connecting branches. The graph of this member has the parabolic jets to all orders at the circular rim. The background may have no collar in which it is exactly parabolic. All constants below may depend on that fixed member and the finite number of desired rows. They are independent of the new annulus radius. The new changes need only be small in a scaled first derivative norm. The proof does not assume bounded high derivatives of the changing graph or a global rotation symmetry of the mixed problem.

## 1. Precise bounds

Write $s=1/R$, $R\to\infty$, and retain the letters $t,\theta,\ell$ from (AC1). Thus $\theta$ is the transverse angle and $\ell$ the azimuth. Fix rows $0\le j\le N$ with $\nu_j=(2j+1)2/3$. Use the transform $T_n$ of (AC9) for this finite list, adding the final row to the list there. Write $C(Y)_{j,n}$ for the ordinary free coefficient of index $j$ of $Y$ in Fourier index $n$, with the logarithmic convention (AC4). Use a fixed mixed background total $U_*$ for the prescribed incident wave. For complex parameters below, use its pullback to the fixed chart.

A height update on the Dirichlet graph is
$$
      h=s H(t/s,\ell),\qquad
              H(v,\ell)=0\quad\text{off }1<v<2 .
$$
Use Lipschitz profiles extended by zero, or smooth profiles compactly supported in the interval. Set
$$
       \|H\|_{X_s}=\|H\|_\infty+\|\partial_v H\|_\infty
                                   +s\|\partial_\ell H\|_\infty .
                                                                    \tag{SA1}
$$
We will use a real displacement acting on the fixed graph and its fixed-coordinate analytic continuation. The update is supported away from $t=0$ for each $s$. Write $U(H)$ for the full updated total brought back to the background chart, with no change of the incident wave. Define
$$
  \begin{split}
    \mathcal E_s(H)_{j,n}
       &=s^{\nu_j} [ C(U(H))-C(U_*)]_{j,n},\\
    \widetilde{\mathcal E}_s(H)_{j,n}
       &=s^{\nu_j} [T_n (C(U(H))-C(U_*))_n]_j,\\
    \|y\|_{s,q}^2
       &=\sum_{j=0}^N\sum_{n\in\mathbb Z}
                               (1+s|n|)^{2q}|y_{j,n}|^2 .
  \end{split}                                                       \tag{SA2}
$$
All statements hold for either output. The exponent $q\ge0$ is any fixed finite order. For a fixed background smooth to the required order there exist constants $c,C,s_0>0$ such that for $0<s<s_0$, $\|H\|_{X_s},\|H+K\|_{X_s}<c$,
$$
 \begin{split}
   \|\mathcal E_s(H)\|_{s,q}
           &\le C\,\mathcal M_s\|H\|_{X_s},\\
   \|D\mathcal E_s(H)[K]\|_{s,q}
           &\le C\,\mathcal M_s\|K\|_{X_s},\\
   \|\mathcal E_s(H+K)-\mathcal E_s(H)
                     -D\mathcal E_s(H)[K]\|_{s,q}
           &\le C\,\mathcal M_s\|K\|_{X_s}^2 .                     \tag{SA3}
 \end{split}
$$
Here $\mathcal M_s$ can be the energy norm of $U_*$ on an enlarged **volume band** $c_1s<t<c_2s$ in the reference chart with fixed $0<c_1<1<2<c_2$ chosen below. It obeys
$$
       \mathcal M_s=O(s^{2/3}),\qquad
       \mathcal M_s=O(s^2)\quad\text{if } C_0(U_*)=0.               \tag{SA4}
$$
Indeed the leading allowed power then is $2$, and these are the orders of the transverse gradient in volume $L^2$ on such bands, by the strip expansion (AC4). The strip exponents following the first nonzero power have a strict gap, which absorbs fixed logarithms. The maps are holomorphic in small complex profiles. Estimates for both real components and their complexifications follow as well.

There is also a version of (SA3) on a **fixed positive angular strip** when the background admits the local angular continuation of (F16)–(F17) in the required finite norms. This is the hypothesis used for the analytic iterates. The real estimates themselves require no angular analyticity. We specify the strip and finite-mode consequences in §5.

## 2. Uniform synthesis of singular tests in a volume band

Let $\mathcal A_s=\{c_1s<t<c_2s,\ 0<\theta<\alpha\}$ including all azimuths. Use an equivalent energy norm in the reference chart given by
$$
 \int_{\mathcal A_s}
    \left(|Y|^2+|\partial_tY|^2+t^{-2}|\partial_\theta Y|^2
                        +|\partial_\ell Y|^2\right)t\,dt\,d\theta\,d\ell .
$$
This expression is the squared norm. Equivalence constants are uniform since the chart is fixed and the perturbations of its coefficients bounded. In particular we use this diagonal norm even in the absence of rotational invariance of the true apparatus.

For the **unmoved** background singular tests $Z_{j,n}$, any $q\ge0$ and finite scalar sequence $(a_n)$,
$$
   \left\|\sum_n a_n s^{\nu_j}(1+s|n|)^q Z_{j,-n}\right\|_{H^1(\mathcal A_s)}
                      \le C_q\left(\sum_n|a_n|^2\right)^{1/2}.
                                                                    \tag{SA5}
$$
Take the model (AC12) to a fixed sufficiently high order $L_0>\nu_N+q+4$, increasing it also to meet (AC14). The pressure is not needed here. Write $\nu=\nu_j$, $m=|n|\ge1$. For $v=mt\le1$, (AC7) bounds each model profile and its first scaled transverse derivatives by $C v^{-\nu}$, since the logs occur only at strictly higher powers. For $v\ge1$ the same quantities decrease exponentially. Restoring the factors $m^{\nu-l}$ gives on the band the pointwise bound
$$
   |S_{j,n}|+t|\partial_tS_{j,n}|+|\partial_\theta S_{j,n}|
                          +t|\partial_\ell S_{j,n}|
         \le C_{q'}s^{-\nu}(1+sm)^{-q'}
$$
for **any fixed** $q'$. The azimuthal derivative adds just a factor $mt$ in the scaled bound. The cylindrical weight and its scaled derivatives are bounded uniformly. For the zero frequency use the cutoff (AC8) in its zero-mode convention. It obeys the same bound since every lower power with logarithms is dominated by the leading power. On the band, integrating the squared gradient in transverse area of order $s^2$ therefore costs at most $C s^{-2\nu}(1+sm)^{-2q'}$. For the model the $\ell$ dependence is exactly the single character. The squared norm of the sum in the displayed diagonal chart norm is thus the sum of squares, giving (SA5) for this part with $q'\ge q$.

The energy correction in (AC14) and the following inverse estimate has norm at most $C m^{\nu-L_0}$ on the whole fixed inner chart, with a separate constant for zero order. Hence the weighted correction norms in (SA5) are square summable in $n$ uniformly in $s\le1$. Cauchy–Schwarz proves (SA5) for this rest, without orthogonality or separation of its angular modes. The proof applies under the small complex continuations of the fixed background uniformly on any smaller parameter set with the prescribed bounds.

## 3. Transposition on compact weak loads

Let $F$ be a bounded weak load acting on the energy restrictions to $\mathcal A_s$, and let its norm $\|F\|_s$ be in the dual of the local $H^1$ norm above. The tests have zero trace on the graph. Equivalently extend a functional on that subspace to its ambient $H^1$ by Hahn–Banach without increasing its norm. The weak convention is $(-\Delta-k^2)Y=F$, with $F$ antilinear on the test. Write $F^\flat(Z)=F(\bar Z)$ for its bilinear version. Extend this load by restriction of global energy tests. Let $Y$ be the corresponding outgoing solution for the unmoved operator with all homogeneous mixed conditions. Near $t=0$ it solves the ordinary homogeneous equation since the volume band is separated from the edge. The exact identity is
$$
          [T_n C(Y)_n]_j
                   =\frac1{4\pi\nu_j}\,F^\flat(Z_{j,-n}|_{\mathcal A_s}).
                                                                    \tag{SA6}
$$

For an interior smooth load apply Green's identity off a small tube about the edge. The volume integral of $Z(-\Delta-k^2)Y-Y(-\Delta-k^2)Z$ is the boundary integral of $Y\partial_{\rm out}Z-Z\partial_{\rm out}Y$. The outgoing end and ordinary homogeneous faces have zero contributions. The tube gives $2\nu_j$ times the transformed azimuthal pairing, with another $2\pi$ from the Fourier convention, exactly as in (AC9)–(AC10). This proves (SA6). For general weak loads, smooth interior densities in $\mathcal A_s$ are norm dense in the dual of the local energy space or its graph-zero subspace, by Hilbert space duality: a vector annihilating all such densities is zero as a distribution in the open band. Restriction and the outgoing inverse give energy convergence. The coefficient maps of these homogeneous solutions near the rim are continuous for fixed $s$ by (AC4) on a tube of radius below $c_1s$. No uniform bound from that smaller-tube extraction is required. The right side of (SA6) is continuous by the regularity of the tests on the band. This proves the weak-load identity, including loads obtained by perturbing a principal coefficient up to the wall. For the shifted complex background the same identity follows by holomorphic continuation on the fixed chart, or by the bilinear Green identity for the symmetric pulled-back forms.

Now transpose (SA5) against $F^\flat$ to obtain
$$
       \big\|(s^{\nu_j}[T_n C(Y)_n]_j)_{j,n}\big\|_{s,q}
                      \le C_q\|F\|_s .
$$
This bound holds for all Fourier modes together. For the original coefficients, (AC11) gives $|(T_n^{-1})_{jh}|\le C(1+|n|)^{\nu_j-\nu_h}$ for $h\le j$. Thus
$$
    s^{\nu_j-\nu_h}|(T_n^{-1})_{jh}|
                  \le C(1+s|n|)^{\nu_j-\nu_h}.
$$
Apply the transformed estimate first with $q+\nu_N-\nu_0$ to get the untransformed estimate with $q$. In summary,
$$
     \|(s^{\nu_j}C(Y)_{j,n})_{j,n}\|_{s,q}
       +\|(s^{\nu_j}[T_n C(Y)_n]_j)_{j,n}\|_{s,q}
                      \le C_{N,q}\|F\|_s .                        \tag{SA7}
$$
The number of base derivatives needed for (SA5) can depend on $N,q$. This uses only the fixed member, once and before the new update.

## 4. First derivative and exact quadratic remainder

We realize the new graph by a uniformly controlled change of variables in the band. Let $t_\Gamma=\sqrt2(1-\rho)$ on the adjacent inner side. Starting with the fixed chart $x=x_0+e(u)$ add the vertical displacement
$$
       w_s(x_0,u)=s H(t_\Gamma/s,\ell)\,
                    \chi((x_0-f_{\rm par}(\rho))/s),
      \qquad f_{\rm par}(\rho)=(\rho^2-1)/2,                       \tag{SA8}
$$
where $\chi$ is smooth, equal to one near zero and supported in a fixed bounded interval. This chart is used only inside the original collar. The displacement gives precisely the height $h$ on the graph, vanishes on the Neumann plane, and has support in an $\mathcal A_s$ as above. Indeed $1<t_\Gamma/s<2$ keeps $|\rho-1|$ bounded below by $s/\sqrt2$, the cutoff gives $|x_0|=O(s)$, and the transverse chart (W1) is nonsingular at zero. Direct differentiation gives
$$
            s^{-1}\|w_s\|_\infty+\|\nabla w_s\|_\infty
                                      \le C\|H\|_{X_s}.
$$
Thus a small fixed ball of real updates gives a bi-Lipschitz displacement, smooth for smooth profiles. All statements for complex profiles use only the analytic fixed-domain coefficients.

Write $B_s(H)$ for the difference of weak forms from that of the fixed member. It is supported in the volume band, so it acts from local energy there to its dual. For real changes its coefficients are differences of the usual matrices $\det J\,J^{-1}J^{-T}$ and mass factors $-k^2\det J$ for the background Jacobian with and without the gradient in (SA8). These formulas extend holomorphically near zero using the ordinary transpose. In particular without **any** second derivative of $H$,
$$
 \begin{split}
   \|B_s(H)\|&\le C\|H\|_{X_s},\\
   \|D^j B_s(H)[K_1,\ldots,K_j]\|
          &\le C_j\prod_i\|K_i\|_{X_s}\quad(j\ge1)
 \end{split}
$$
on a fixed smaller profile ball. This follows from the uniformly convergent matrix inverse series and the bound on $Dw_s$. No end data change because the displacement is compactly supported and the total, rather than an independently changed incidence, is pulled back.

Let $G$ be the outgoing inverse of the unmoved member, including any fixed angular change of coordinates in the continuation. Let $G_s$ be its restriction from band loads to band energy. Its norm is bounded independently of $s$: extension of a band load by restriction of the test costs at most the uniform local norm equivalence, and the fixed inverse is bounded on the larger chart. Put $u=U_*|_{\mathcal A_s}$. Then the exact relations for the updated solution and its compact load are
$$
 \begin{split}
   U(H)|_{\mathcal A_s}&=(I+G_s B_s(H))^{-1}u,\\
   F_s(H)&=-B_s(H)(I+G_s B_s(H))^{-1}u,\\
   U(H)-U_*&=G F_s(H).                                            \tag{SA9}
 \end{split}
$$
These follow by subtracting the two weak equations. Conversely the right side reconstructs the solution and the same argument gives uniqueness. The inverse series converges uniformly after choosing the radius in (SA1) small. Hence $F_s(H)$ is holomorphic with norm at most $C\mathcal M_s\|H\|_{X_s}$. Cauchy estimates or direct differentiation give first and second derivative norms bounded by $C\mathcal M_s$ on a smaller ball. Using (SA7) on $F_s(H)$, its derivative and its second-order Taylor remainder proves (SA3), including holomorphy. Even when $H$ is only Lipschitz, coefficient extraction is legitimate because the actual equation is unchanged for $t<c_1s$. No high derivative bounds of $H$ enter the inverse or transpose estimates.

At the original member the linear load is $-D B_s(0)[K]u$. For smooth profiles this also gives the ordinary wall formula
$$
   (D\widetilde{\mathcal E}_s(0)[K])_{j,n}
             =\frac{s^{\nu_j}}{4\pi\nu_j}
                \int s K(t/s,\ell)\,q_{U_*} Q_{j,-n}\,du
$$
by (AC9). For varying profiles the uniform estimates use the volume load in (SA9), not pressure derivatives on a rapidly changing wall.

## 5. Angular strips and polynomial costs

Assume now that the fixed member admits the local angular change of (F17) on a complex neighborhood $|\tau|<2\sigma_0$ of zero, with bounded local energy inputs, the required finite chart coefficients and jets, and the inverse comparison of (F16). A fixed graph whose active collar heights have such a strip of angular analyticity in these finite radial norms satisfies the local continuation requirement for sufficiently small $\sigma_0>0$. The transition of (F17) must also have the stipulated coefficient continuation. The true incidence at infinity stays fixed. Take $\sigma_0$ independent of $s$ after fixing the member and the finite number of derivative estimates.

For $0\le\sigma\le\sigma_0$ put
$$
      [H]_{s,\sigma}=\sup_{|\eta|\le\sigma}
                      \|H(v,\ell+i\eta)\|_{X_s},\qquad
      |y|_{s,q,\sigma}^2=\sum_{j,n}
                e^{2\sigma|n|}(1+s|n|)^{2q}|y_{j,n}|^2 .
$$
Use angular analytic profiles with the indicated bounded shifts on the closed strip, or take limits from smaller widths. Equivalently the output norm is comparable within a factor $\sqrt2$ to the supremum of the unweighted Hilbert norms over these shifts, by using the two boundary lines for the positive and negative frequencies. Then (SA3) holds with these strip norms on both sides and $\mathcal M_s$ taken uniformly over the shifted backgrounds. The estimate (SA4) holds there as well. In fact a vanishing background coefficient stays zero under the shifts by analytic continuation from real translations.

To verify this, for real $\tau$ near zero perform (F17) before the band change, using the profile $H(v,\ell+\tau)$ in the shifted coordinates. The support and the cutoff in (SA8) lie where (F17) is a constant translation. Every corner coefficient transforms by translation since the angular differentiation and the strip normalizations commute with it. Both real components transform in the same way, and $T_n$ is a fixed real matrix independent of the parameters. Thus the Fourier coefficient $n$ of the changed problem equals the original coefficient times $e^{in\tau}$, also for the difference of updated and original problems. The two sides are holomorphic in $\tau$ by the fixed-coordinate formulas and (SA6)–(SA9), so this correspondence holds at $\tau=i\eta$ as well. Derivatives and remainders transform by the same argument. Apply (SA3) separately at each shift. In particular one does not divide an unweighted error by a small strip width or estimate an exponentially large carrier prefactor. The shifted estimates use unit real-coordinate carriers in the shifted problem.

Purely $C^\infty$ flatness by itself is **not used as a source of angular analyticity**. Without continued angular coefficients of the fixed background one still has (SA3) on the real circle. If only real smooth angular derivatives in the background are available, differentiation of (SA9) and the local test estimates under real rotations gives corresponding fixed finite Sobolev versions under fixed derivative bounds. A fixed positive strip in the statement above uses the stated additional continuation, as for the analytic iteration.

For the low-mode bounds, let $M=\lfloor R^\alpha\rfloor$, $0<\alpha\le1$, and consider a fixed finite number of profiles per order:
$$
     H(v,\ell)=\sum_{|m|\le M}\sum_l x_{l,m}A_{l,m}(v)e^{im\ell},
       \qquad
     \|A_{l,m}\|_{W^{1,\infty}(1,2)}\le C(1+|m|)^a ,
$$
with zero endpoint extension and fixed $a\ge0$, which may depend on $N$. Let $|x|_\sigma$ denote the weighted $\ell^2$ norm with $e^{\sigma|m|}$. The elementary estimate is
$$
    [H]_{s,\sigma}
       \le C(1+M)^{a+1/2}(1+sM)|x|_\sigma .
$$
Indeed bound each summand after translation and apply Cauchy–Schwarz to the finite index set. The factor $s$ on the angular derivative in (SA1) is essential. Thus on the ball of allowed profiles the derivative cost from these column coordinates to (SA2) is at most $C\mathcal M_s(1+M)^{a+1/2}$, and the quadratic cost at most $C\mathcal M_s(1+M)^{2a+1}$. These estimates hold already for the full output. Projecting to $|n|\le M$ is contractive in the displayed output norms. If $b$ more ordinary angular derivatives are charged on the projected output, multiply by at most $(1+M)^b$. Choosing $\alpha$ so that $\alpha(2a+1+b)\le1$ bounds **both** costs by $C\mathcal M_s R$, with exponent one independent of $N$. For uniformly bounded radial profiles $a=0$ no growth of radial regularity is needed. Other specified fixed polynomial costs in $M$ can be included before choosing $\alpha$. On a strip narrowed by $\delta>0$ the tail $|n|>M$ instead gains $e^{-\delta M}$ from the full estimates.

For comparison, without analytic coefficients one can bound the projected norm with weight $e^{\delta |n|}$ by $e^{\delta M}$ times the real-circle bound, which is polynomial in $R$ if $\delta M\le C\log R$. This observation does not supply a fixed positive strip. The fixed-strip result above needs uniform translated chart inputs but no high-order derivative estimate on the newly deformed wall.

These bounds are forward estimates for one update. They neither give a uniform right inverse for the changed coefficient rows nor show that infinitely many such updates preserve a smooth wall. In particular, a constant bounded as $s\to0$ for one fixed member can still depend on the member obtained at the preceding step.

## 6. Coexisting controls away from the inner annulus

Here are variants useful with fixed earlier controls. Suppose a weak load acts on energy restrictions to a subregion of the fixed chart where $t>r$, $0<r<r_0$ small. It need not be confined to a single annulus. For either $D(Y)=C(Y)$ or $D(Y)_n=T_n C(Y)_n$, and $s\le r$, one has for each row
$$
   \Big\|\big(s^{\nu_j}(1+s|n|)^q D(Y)_{j,n}\big)_n\Big\|_{\ell^2}
                  \le C_{N,q}(s/r)^{\nu_j}\|F\| .                 \tag{SA10}
$$
In this display the load norm is the dual norm on the indicated energy restrictions. To prove this, extend the test synthesis argument of (SA5) to $t>r$ with normalization $r^{\nu_j}(1+r|n|)^q$. Sum squared model bounds on dyadic bands $t\asymp 2^l r$; the resulting constants are summable by $\sum_l 2^{-2l\nu_j}<\infty$. Restriction to a nonsymmetric subregion costs only the norm on the full chart, where angular orthogonality for the model was used. The correction is bounded on the whole chart already. Thus (SA6) gives (SA7) at $r$ for these loads, with the same triangular argument. Multiply by $(s/r)^{\nu_j}$ and use $s\le r$. If only $s\le C_* r$ is assumed, allow the fixed extra constant for the angular weight. The same argument works on nested active charts with a uniform local inverse on the larger one.

For two disjoint changes let the first use the inner band of (SA8) and let a second be supported in the chart at $t>r\ge c_2s$, away from the inner displacement. Use norms $x,y$ of the two profiles so that the respective form changes $B_{\rm in},B_{\rm out}$ and their derivatives satisfy the bounds of §4 with $x,y$ in place of the size in (SA1). For example the outer norm can be the $W^{1,\infty}$ norm of a compact volume displacement. It may include a cost for extending a height control into the fluid. Use $\mathcal M_{\rm out}$ for the original energy on the larger outer support, which is $O(1)$ for a fixed member. Then the contribution of the first differential at zero to a normalized row in (SA10) is at most
$$
         C\left[x\mathcal M_s+(s/r)^{\nu_j}y\mathcal M_{\rm out}\right].
$$
The quadratic remainder at zero in the same norm is at most
$$
  C\left[
        x^2\mathcal M_s
      + xy\big(\mathcal M_{\rm out}+(s/r)^{\nu_j}\mathcal M_s\big)
      + (s/r)^{\nu_j}y^2\mathcal M_{\rm out}
      + (x+y)^2(x\mathcal M_s+y\mathcal M_{\rm out})\right].
                                                                    \tag{SA11}
$$
Indeed write $B=B_{\rm in}+B_{\rm out}$ by disjointness. Expand (SA9) for the total load as $-Bu+BGBu$ plus all terms of degree at least three in the two form changes. Apply (SA10) or (SA7) according to the outermost factor. The two individual quadratic errors of $B$ at zero give the first and third terms, the cross interaction the second, and the inverse series the final term. In particular a local source on the outer support does not in general preserve the $O(s^2)$ **inner** energy bound, so that factor has not been inserted on its way through the inner control. The estimates extend to the fixed strip by the same argument as §5. More crudely, for all controls in a sufficiently small fixed profile ball the first and second differential norms for the combined normalized output are $O(1)$ by the common inverse series. This uses the full fixed energy for the outer controls.

For example, if $r\gtrsim (1+M)^{-1}$, (SA10) supplies $(C s(1+M))^{\nu_j}$ on the outer derivative of the normalized row. If a **fixed** initial list of rows $0\le j\le j_0$ is instead kept without the $s^{\nu_j}$ normalization, this costs at most the additional factor $R^{\nu_{j_0}}$ on the crude derivative and Taylor estimates, independent of how many further rows are included. On the remaining rows a common extra normalization by $s^{-2}$ costs $R^2$. Shifting the output Fourier index by a fixed integer such as one, followed by taking the two real components, preserves these estimates up to fixed constants since the weights at neighboring indices are comparable and real components use opposite Fourier indices.

## 7. The background strip at high finite derivative orders

There is a useful distinction between an analytic norm of all derivatives on a closed strip and what is needed for each fixed step. Suppose the fixed active height in the background is $C^\infty$ on the real annulus up to the rim and its translations have a bounded angular continuation even just in $C^0$ on a strip of positive width $\sigma_*$. Then all fixed finite radial and azimuthal derivative norms are bounded on **every** smaller strip. Indeed its angular Fourier coefficients $e_n(\rho)$ satisfy $\|e_n\|_\infty\le C e^{-\sigma'|n|}$ for every $\sigma'<\sigma_*$, and $\|e_n\|_{C^L_\rho}\le C_L$ for every fixed $L$ by real smoothness. On a fixed radial interval the interpolation inequality gives
$$
       \|e_n\|_{C^P_\rho}
           \le C_{P,L}
                \big(\|e_n\|_\infty^{1-P/L}\|e_n\|_{C^L_\rho}^{P/L}
                          +\|e_n\|_\infty\big)\qquad(0<P<L).
$$
For example take one-sided equally spaced nodes in the longer available direction at each point, use Taylor's formula through degree $L-1$, bound the coefficients by inverting the fixed rescaled Vandermonde matrix and optimize the spacing. If the optimizing spacing does not fit the interval, using a fixed spacing gives the second term with an interval-dependent constant. Choosing $L$ large compared with $P$ preserves any exponent strictly below $\sigma_*$, including after summation with fixed powers of $|n|$. Flatness of all translated jets follows term by term. Thus the collar for the local parametrix can be made sufficiently small in the requisite fixed norms by restricting toward the rim. This argument concerns the coefficients themselves. The fixed inverse on the translated chart and the transition of (F17) must still be controlled as in §5. In the small-form comparison setting only the low-order norm controlling the weak form is needed to keep the inverse bounded.

## 8. Freezing an inner tube after arbitrary earlier outer changes

An important uniform variant keeps derivative bounds of past updates out of the scaled expansion. Fix a smooth seed as in §1, with the angular continuations when needed. Denote its operators and tests by $G_*,Z^*_{j,n}$. Make any further changes represented by a weak form perturbation $B_{\rm past}$ supported at $t\ge r$ in the chart, with $r$ possibly small. Assume just a small uniform norm $x$ from restricted energy on that region to its dual and, when using shifted estimates, the same bound under the local shift. The changed mixed solution and inverse are denoted by $U',G'$ and its tests by $Z'_{j,n}$. Use a common fixed chart, **identical on $t<r$**. The series argument on the whole chart gives a uniform restricted energy bound on $G'$ and
$$
           U'-U_*=-G' B_{\rm past}U_*,
       \qquad Z'_{j,n}-Z^*_{j,n}
                           =-G' B_{\rm past}Z^*_{j,n}.             \tag{SA12}
$$
The second expression is meaningful since the singularity is off the support. Its added field is energy, so the negative convention is unchanged. This proves the identity by uniqueness. The weak form on the changed chart uses actual real geometry or the same symmetric continuation.

For $c_2s<r/2$, $q\ge0$ and $\nu=\nu_j$, the normalization of (SA5) gives the more precise estimate
$$
   \left\|\sum_n a_n s^\nu(1+s|n|)^q
                     (Z'_{j,-n}-Z^*_{j,-n})\right\|_{H^1(\text{chart})}
                     \le C x (s/r)^\nu\|(a_n)\|_{\ell^2}.          \tag{SA13}
$$
Indeed apply the exterior-region synthesis at scale $r$ proved before (SA10), then use (SA12). On the graph portion $t=sv$, $1<v<2$, one also has
$$
 \left\|\sum_n a_n s^{1+\nu}(1+s|n|)^q
         (Q'_{j,-n}-Q^*_{j,-n})(sv,\ell)\right\|_{L^2(dv\,d\ell)}
                     \le C x(s/r)^\nu\|(a_n)\|_{\ell^2}.           \tag{SA14}
$$
Enlarge the band slightly within $t<r$. The difference solves the fixed homogeneous equation with zero graph trace there. The scaled boundary estimate on balls of radius comparable to $s$, summed with bounded overlap, gives the first derivative trace with factor $s^{-1/2}$ in $L^2(dt\,d\ell)$ from the volume energy, by Dirichlet Poincaré on face balls. Changing $dt$ to $dv$ costs a further $s^{-1/2}$, proving (SA14). The same pressure synthesis for $Q^*$ itself holds with the factor $x(s/r)^\nu$ replaced by one, by (SA5) on an enlarged volume band and the homogeneous equation off the edge.

The estimates (SA13)–(SA14) hold as well for the singular combinations extracting the **untransformed** rows: these are $\sum_{h\le j}(\nu_j/\nu_h)(T_n^{-1})_{jh} Z_{h,-n}$. In the exterior estimate at scale $r$, the additional coefficient factor $r^{\nu_j-\nu_h}(T_n^{-1})_{jh}$ costs at most $C(1+r|n|)^{\nu_j-\nu_h}$, absorbed before applying the inverse $G'$. Thus the power $(s/r)^{\nu_j}$ is retained even there. The same conclusion holds in a different real triangular convention if its change of rows has the bound $C(1+|n|)^{\nu_j-\nu_h}$.

In particular this applies to the unscaled negative convention used in (HL3) and (HT2) of mirror-helix-local.md and mirror-helix-transfer.md. In that convention set each less singular resonant integration constant to zero directly in the $\log t$ recursion after (AC8), at every $n$. A term at relative integer power $q$ has coefficient polynomial in $n$ of degree at most $q$, since every quadratic angular potential factor costs at least two orders. The same degree rule holds for the positive recursion (AC4). In the Green constant (AC10) the two relative powers sum to $\nu_j-\nu_h$, so the asserted bound on the triangular change follows for this convention and for its inverse by elimination. The extra constant factors in (HT2) are nonzero and fixed. Equivalently the two families of dual tests are exactly related by the corresponding triangular row changes: pair against all formal positive columns, then the difference has zero nonpositive expansion. Indeed a nonzero such expansion would have a first negative free power, detected by the corresponding positive power. At signed power zero the angular operator has no kernel. The difference is thus energy and vanishes by mixed uniqueness. This last argument uses the algebraic angular flux of the formal columns, without any assumption about surjectivity of an actual physical response.

In particular (SA5) and hence (SA7)–(SA9) at the new inner band hold uniformly about $U'$ by adding (SA13) to the seed bound. They use only the small form bound of the **past** changes and the higher derivative bounds of the **seed**. No high-order derivative estimate on a past narrow annulus is necessary. For the application to rows $j\ge10$ one has $\nu_j\ge14$. If $s\le r^3$ then the error factor of (SA13) and (SA14) is at most $x s^{28/3}$ for those rows.

## 9. Quantitative primal estimate on the unchanged inner tube

Here is a counterpart of (SA13) for ordinary fields in that tube. Let $Y$ solve the homogeneous equation of the fixed seed with its homogeneous conditions for $0<t<r$. Assume its energy there with $D$ azimuthal derivatives is bounded by $E_D$. Let $\beta>0$ be fixed and not of the form $\nu_j+a$ with $a$ a nonnegative integer. Use $D$ sufficiently large depending on $\beta$ and the desired finite derivative count $d$. Write $S_\beta(Y)$ for the sum in hatted coordinates from all $C_j(Y)$ with $\nu_j<\beta$, through **every** relative power $\nu_j+a<\beta$ of (AC4) including logarithms. Then on $1<v<2$ for $s<r/8$,
$$
 \begin{split}
  \mathcal L_D
      &= E_D+\sum_{\nu_j<\beta}\|C_j(Y)\|_{H^D_\ell},\\
  \left\|s\big(q_Y-q_{S_\beta(Y)}\big)(sv,\ell)
                   \right\|_{H^d_\ell L^2(dv)}
      &\le C_{\beta,d}(s/r)^\beta \mathcal L_D .                  \tag{SA15}
 \end{split}
$$
Here $q_{S_\beta(Y)}$ is the actual graph pressure of $\rho^{-1/2}S_\beta(Y)$, with the fixed seed metric. The same bound holds for the volume energy of $Y-\rho^{-1/2}S_\beta(Y)$ on $\mathcal A_s$ when $c_2s<r/4$, with enlarged fixed collars as needed. The term with the explicit coefficients in $\mathcal L_D$ is harmless when they are already small or zero.

For a proof set $v_*=t/r$, $\zeta=\log v_*$. Angular Poincaré and the dyadic estimate of rooms-oblique-any.md §2 give unweighted strip $H^2$ estimates for $\widehat Y$ over $t<3r/4$ with the needed $\ell$ derivatives, by $C E_D$. Their constants are independent of $r$: the angular derivatives are part of the given energy bounds, and the transverse balls in the dyadic estimate scale with $t$ inside the homogeneous region. Each explicit term of $S_\beta$ is proportional to $t^a$ times a log polynomial, $a>0$, and has bounded corresponding strip norms there controlled by the displayed coefficients, with sufficient derivatives. Put
$$
        w=\chi_0(v_*)\big(\widehat Y-S_\beta(Y)\big)
$$
with $\chi_0=1$ for $v_*<1/3$ and zero for $v_*\ge2/3$. For each fixed $r$ this is in $v_*^\beta H^2$ by (AC4) and the ordinary strip expansion, initially with an unspecified $r$-dependent bound. The remaining argument obtains a bound independent of $r$.

In the equation for $w$ on the full strip, keep the term $-t^2(B+A\partial_\ell^2)w$ on the right. The sum of all other terms is bounded in $v_*^\beta L^2$ by $C\mathcal L_D$, also with the needed azimuthal derivatives. Indeed the cutoff commutators are on a fixed $v_*$-annulus. The uncanceled reference powers of the explicit terms start strictly above $\beta$, so that $v_*^{-\beta}t^a|\log t|^b$, $a>\beta$, is bounded in strip $L^2$ uniformly in $r<1$ on the left half-strip. The graph error applied to the original solution uses the fixed highly vanishing seed coefficients of §2 of rooms-oblique-any.md and the already bounded unweighted strip derivatives. This gives the claimed estimate without differentiating any outer change.

For each positive $b=\beta,\beta-2,\beta-4,\dots$ the full-strip inverse at weight $b$ is bounded since $b$ avoids the angular spectrum. It gives
$$
 \|v_*^{-b}w\|_{H^j_\ell H^2(\zeta,\theta)}
     \le C\big[\mathcal L_D+
          r^2\|v_*^{-(b-2)}w\|_{H^{j+2}_\ell H^2(\zeta,\theta)}\big].
$$
There is no unknown free term in this inequality because $w$ already belongs to that weight on the entire strip for each fixed $r$. Iterate until the weight becomes nonpositive and use the unweighted bound. This proves the uniform estimate at weight $\beta$. The trace of the first strip derivative and division by $t$ for the normal give (SA15), and Cartesian gradients in the volume use the same estimate. For instance $D=d+10\lceil\beta\rceil+30$ allows more than two derivatives per step and the derivatives of the explicit coefficients used here.

In the setting of (SA12) take $Y=U'-U_*$. On a complex shift with a remaining width margin $\epsilon>0$, energy bounds for $D$ angular derivatives in the unchanged tube cost at most $C_D\epsilon^{-D}$ times the uniform energy bound on the wider strip. Indeed the local analytic angle shift is a literal translation there for real parameters and the identity of its derivatives with angular derivatives continues holomorphically. Apply the Cauchy estimate in the shift parameter. The coefficient norms of the difference can be handled on a narrower strip in the same way. Thus no negative power of $r$ from angular differentiation is needed for the analytic iterates. In the absence of a shift strip one may also obtain the input energy estimates by ordinary angular differentiation on a smaller fixed fraction of the tube, at the possible cost of powers of $r^{-1}$.

For example take the fixed first ten low rows $j\le9$ and $\beta=27/2$, strictly between $\nu_9$ and $\nu_{10}$ and off the exceptional set. After separating the low terms of the difference explicitly, the bound on the difference of normalized pressures $q/s$ on $t=sv$ is
$$
             C s^{-2}(s/r)^{27/2}\mathcal L_D
                          \le C s^7\mathcal L_D\qquad(s\le r^3).
                                                                    \tag{SA16}
$$
If both members agree on these rows, their coefficient part of the difference is identically zero. Otherwise the omitted explicit terms must be retained. Before division by $s^2$ their normalized $s q$ norms cost at most $C\sum_{j\le9}s^{\nu_j}\|C_j(Y)\|_{H^D}$ because all logs in (AC4) have a strictly higher accompanying power than the corresponding free term. The exponent $7$ in (SA16) is above six. This leaves room for a loss of six powers in a weak linearized response, provided the remaining coefficients and strip margins are actually controlled. The comparison does not establish that response's invertibility.

## 10. A projected leakage estimate with only the fixed seed at high regularity

For a sharper application of §9 suppose the comparison of current and seed low coefficients includes **index ten**, as it does when both approximate a much longer common list. Set
$$
      \beta=89/6,\qquad
      A=\sum_{i\le10}\|C_i(U'-U_*)\|_{H^D_\ell}.
$$
Take the norms at the working angular shifts and use a remaining strip margin to bound $E_D$ as in §9. The largest coefficient at index ten has $\nu_{10}=14<89/6<\nu_{11}$. Thus (SA15) gives
$$
  \left\| (q'-q_*)(sv,\ell)/s\right\|_{C^0_\ell L^2(1<v<2)}
      \le C\left[s^{-4/3} A+
                  s^{-2}(s/r)^\beta(E_D+A)\right]=:\eta_s .        \tag{SA17}
$$
Here $C$ is taken large enough, $q'$ and $q_*$ are the two pressures, and the explicit terms in $S_\beta$ were estimated by their leading powers, including logarithms as above. Take $d\ge1$ in (SA15). If $s\le r^B$, $B\ge178$, the second term costs at most $s^{\nu_9+1/12}(E_D+A)$ since $\nu_9=38/3$. If $A\le s^{14+1/12}$ the first term has the same power up to the constant. This inequality on $A$ is an explicit sufficient hypothesis when applying (SA17). It cannot be omitted merely on account of the normalization of higher rows.

Suppose $C_0(U_*)=0$ and apply the unprojected differential of the $i$th coefficient on the inner heights $s H(t/s,\ell)$. Use either the transformed or the ordinary row, or the bounded scaled triangular changes in §8. Denote the two differentials in these **unscaled** rows by $\mathcal D'_i,\mathcal D_i^*$. Then
$$
    \|(\mathcal D'_i-\mathcal D_i^*)H\|_{\ell^2_n}
      \le C s^{2-\nu_i}\left(\eta_s+x(s/r)^{\nu_i}\right)
                     \|H\|_{L^2_\ell L^\infty(1<v<2)} .            \tag{SA18}
$$
To see the powers, the graph formula has height $sH$, $dt=s\,dv$, primal pressure $s(q/s)$ and reciprocal pressure $s^{-1-\nu_i}(s^{1+\nu_i} Q)$. The common area factor is bounded on the two identical inner walls. Pair against any finite sequence of unit $\ell^2$ norm in $n$. Use (SA14) for the difference of test pressures and (SA14) plus its seed bound for the current test pressures. Cauchy–Schwarz in $v,\ell$ controls the term with changed primal by $\eta_s\|H\|_{L^2_\ell L^\infty_v}$ and the term with changed test by $C x(s/r)^{\nu_i}\|H\|_{L^2_\ell L^\infty_v}$ since $\|q_*/s\|_{C^0_\ell L^2_v}$ is bounded by the fixed seed expansion. This proves (SA18), also for the conjugate partner or any fixed shift of output order. For smooth radial profiles with bounded first derivatives, the profile norm on the right is bounded by the sum-in-square norm of the profile coefficients times a constant by $H^1_v\hookrightarrow L^\infty_v$ followed by Parseval. The proof transfers to shifted norms by conjugacy as in §5.

In particular choose $B\ge178$ with $\nu_9/B<\epsilon$. Under the just stated small-coefficient hypothesis and bounded $x$, for $i<10$,
$$
    \|(\mathcal D'_i-\mathcal D_i^*)H\|_{\ell^2}
          \le C\big[(1+E_D)s^{2+1/12}+s^{2-\epsilon}\big]
                                  \|H\|_{L^2_\ell L^\infty_v}.      \tag{SA19}
$$
This can be added to an estimate of the leakage of inner profiles at the **fixed** seed. In contrast for $i\ge10$ the strong normalization $s^{\nu_i-2}$ absorbs the prefactor of (SA18) and leaves only $\eta_s+x(s/r)^{\nu_i}$. In particular six additional inverse powers in a weak row are then permitted if $E_D$ grows at most as a small inverse power of $s$. This comparison requires the earlier outer displacements to stay outside $t<r$, with a fixed inverse margin and the specified angular continuations. It only transfers a linearized estimate. It does not by itself prove cancellation of low negative moments or convergence of an infinite iteration.
