# N-RL. Real relative comparison through all shell resonances

This is a partial result on the proposed method. The frequency $k>0$, both obstacles and the whole sphere are physical. No assumption on the number of shell modes, analyticity of the walls or existence of a nearby match enters. Real movements are applied to a forward problem. The displaced pair is not assumed to match. We keep the normalization, sign and conjugate-linear first slot of R2176, Proposition 444. Thus
\[
 c=k/(8\pi^2),\quad S_D=I+ic F_D,\quad
 R_t=S_B^*S_{A_t},\quad
 L_t=(R_t-R_t^*)/(2i)+\gamma(R_t-I)^*(R_t-I).                    \tag{1}
\]
Here $F_D$ is the angular far operator with $e^{ikr}/(4\pi r)$ convention. Fix $\gamma>0$ sufficiently large for Proposition 444 at the original pair only. Put $\Omega=B\setminus\bar A$, $E=\ker(-\Delta_{\Omega,D}-k^2)$, $m=\dim E$. For the axial application all results below may be applied in the invariant sector for axisymmetric movements, with $E,m$ then restricted to that sector. Indeed if $A$ is axial and the pure incident wave matches, $U_A=U_B$ throughout $G_B$ by Rellich and connectedness. The generator of axial rotations annihilates $U_A$, hence is tangent on the nonzero-pressure part of $\partial B$, dense by Cauchy uniqueness. It is tangent everywhere and preserves $\partial B$ by its flow, hence $B$ as well. None of the estimates divides by radius. In invariant coordinates the volume measure has weight $2\pi\rho$.

## NRL-1. The missing modes in the original positive form, and the full first variation

For angular $g\in L^2(S^2)$ write $Tg=U_A^g|_\Omega$ for the total field. Its image is dense in
\[
 \mathcal V=\{u\in H^1(\Omega):(\Delta+k^2)u=0,\ u|_{\partial A}=0\}.
\]
To see this, take an annihilating functional extended to $H^1(\Omega)$ and regard it as a compactly supported source in the exterior of $A$, by restricting test functions to the shell. Use bilinear distribution pairings here. Solve the exterior Dirichlet outgoing problem with this source. Its far coefficient is the pairing of the source with the total plane solution of incidence $-\theta$, by Green reciprocity. For $H^{-1}$ sources the assertion follows by the variational outgoing resolvent on a truncated exterior, or by smooth approximation in the dual of zero-trace tests there. In more detail, take a large sphere outside the source and impose the exact outgoing Dirichlet-to-Neumann operator there. The gradient form plus a positive mass and minus the spherical boundary form has coercive real part by the nonpositive real part of that operator. Subtraction of the bounded-domain mass term is compact, and outgoing uniqueness gives the required inverse. Pair with the total plane after a spatial cutoff equal to one on the shell, so all test functions have zero trace on $A$. The output vanishes by the hypothesis on $Tg$. Thus the outgoing solution is zero in $G_B$, and its restriction to the shell belongs to $H^1_0(\Omega)$. Testing its weak equation with a compactly supported extension of any $u\in\mathcal V$ gives zero by the homogeneous equation of $u$. This proves density. The map $T$ is injective since a vanishing total on the shell would make an entire Herglotz wave outgoing by unique continuation, hence zero. In the invariant sector use rotational averaging.

Let $P:\mathcal V\to E$ be spatial $L^2$ projection, $Q=I-P$. Take a large ball $H$ and use the zero extensions of the totals. Then $Wg=U_A^g-U_B^g$ equals $Tg$ on $\Omega$ and is the unique outgoing continuation from its trace on $\partial B$ into $G_B$. Thus $W$ extends from $Tg$ to $u\in\mathcal V$ by this recipe, bounded into $H^1(H)$ with inverse on its image given by restriction. R2176, (444.3) and the energy identity there give the following on this completion:
\[
 \langle g,L_0g\rangle=b_0(Tg),\qquad
 a\|Qu\|_{H^1}^2\le b_0(u)\le A_0\|Qu\|_{H^1}^2,\quad a>0.      \tag{2}
\]
For the upper bound after completion, first the energy identity is continuous on the extended field, and each $\phi\in E$ has zero energy and zero exterior far field. The continuous nonnegative form therefore kills $E$ including all cross terms. The lower bound follows by density and (444.3). This retains all shell resonances, even if no incident distribution realizes some of them.

Let $A_t$ be a real smooth motion supported by an ambient diffeomorphism in an arbitrarily small collar of $\partial A$ disjoint from $B$'s wall, with material-outward normal velocity $v$. This includes ordinary translations for sufficiently small real displacement. There are bounded forms $b_t$ on $\mathcal V$ depending $C^2$ on $t$ such that $\langle g,L_tg\rangle=b_t(Tg)$. On the entire shell space
\[
          b'_0(\phi)=-D_v(\phi),\qquad
 D_v(\phi)=c\int_{\partial A}v|\partial_{\nu_A}\phi|^2\,dS ,
                    \qquad \phi\in E .                           \tag{3}
\]

Here are details of the extension and sign. Pull the field for $A_t$ back to $G_A$. Its difference from the unperturbed total is the zero-trace outgoing solution of the pulled-back variational equation with forcing equal to the negative operator change on $U_A^g$. The operator change is supported in the collar, has norm $O(t)$ from local $H^1$ to the dual space, and is $C^2$ there. The truncated inverse used above persists by the Neumann series. Thus $F_{A_t}g-F_A g$ is a $C^2$ bounded function of $t$ as an operator of $Tg$ into far coefficients. The difference $F_Ag-F_Bg$ is already bounded in $Tg$ by the outgoing continuation. In
\[
 \langle g,L_tg\rangle
   = c\Re\langle S_Bg,(F_{A_t}-F_B)g\rangle
           +\gamma c^2\|(F_{A_t}-F_B)g\|^2 ,
\]
the term with $S_Bg$ times the far change is bounded in the same completion: for an outgoing difference with trace $f$ on $B$'s wall, Green pairing equals $\int_{\partial B}\overline{\partial_\nu U_B^g}\,f$. The outer pressure is bounded in $Tg$ because $U_B^g$ near that wall on the exterior side is $U_A^g-Wg$, and the normal trace of $U_A^g$ is controlled from the shell side in $H^{-1/2}$ by its homogeneous equation. This proves the extension.

For the derivative one may replace $S_Bg$ by $S_Ag$ with an error bounded by $C\|QTg\|\,\|Tg\|$, using (2) and the exterior trace estimate. The derivative of the squared norm has this same error bound. On true inputs the exterior shape derivative in fixed spatial coordinates has Dirichlet value $-v\partial_\nu U_A^g$ on $A$, by differentiating the pulled-back zero trace and subtracting the ambient transport. It solves the homogeneous outgoing equation by differentiation off the boundary. Green pairing on $A$ against its total thus gives $-D_v(Tg)$ including the displayed factor $c$. The normal derivative here is bounded in $L^2$ in terms of the $H^1$ norm on the shell by homogeneous boundary regularity in a smaller collar of $A$. This proves (3) by density. The sign also agrees with the spherical zero-order phase $S_{a,0}=\exp(-2ika)$ for radius $a$.

**Consequence.** If $v>0$ on the inner wall, $D_v$ is positive definite on $E$ by Cauchy uniqueness, and for every sufficiently small positive $t$ the negative index of $L_t$ is exactly $m$. The same holds for $v\ge0$ positive on an open patch. Indeed
\[
 b_t(u)=b_0(u)-t D_v(Pu)
       +O\big(t\|Qu\|\|Pu\|+t\|Qu\|^2+t^2\|u\|^2\big).            \tag{4}
\]
This is negative definite on $E$ and positive definite on $Q\mathcal V$. Density gives the same index on angular inputs. More generally for an arbitrary real translation, with $v=e\cdot\nu_A$, the index for small positive $t$ lies between $n_+(D_v)$ and $n_+(D_v)+n_0(D_v)$ on $E$. This follows by testing the positive eigenspace of $D_v$ and using (4) and absorption on the direct sum of $Q\mathcal V$ with the negative eigenspace. No first-order sign is assigned to a zero direction. In particular the shell derivative is the full matrix in R855, not a compression selected for favorable sign.

## NRL-2. Linear and sublinear negative branches at an arbitrary full resonance

For $v\ge0$ positive on an open patch write $-\alpha_j(t)$ for the $m$ negative eigenvalues in (1), with $\alpha_1\ge\cdots\ge\alpha_m>0$ for small positive $t$. Let $N=\ker L_0$ on angular $L^2$ and $r=\dim N\le m$. The $r$ positive eigenvalues of the form $g\mapsto D_v(Tg)$ restricted to $N$ are $d_1\ge\cdots\ge d_r$. Then
\[
 \alpha_j(t)/t\ \longrightarrow\
   \begin{cases}d_j&1\le j\le r,\\0&r<j\le m.\end{cases}          \tag{5}
\]
Indeed $T$ is compact on angular $L^2$ by the smooth entire incident kernel and the exterior solution map. The lower estimates follow from (4) on $N$. For an upper estimate choose a sequence with $\alpha_j(t)/t\to b>0$ and take weak limits of orthonormal eigenvectors for the first $j$ branches along a subsequence. The quotients are bounded by (4), and $\|QTg\|=O(\sqrt t)$ for normalized negative vectors. By compactness the limits $g_1,\ldots,g_j$ belong to $N$ with
\[
 D_v(T\textstyle\sum a_i g_i)\ge b\sum |a_i|^2
                \ge b\|\textstyle\sum a_i g_i\|^2 .
\]
They are independent. The min-max principle gives $j\le r$ and $b\le d_j$.

Suppose $\ell$ matched finite measures have independent atomic vectors. Then $r+\ell\le m$, by injectivity of $T$ on distributions (the incident Herglotz wave would otherwise be an entire outgoing solution). If $2n_t\log n_t=\log(1/t)$, then
\[
              \alpha_{r+\ell}(t)\ \ge\ C\,t/n_t^2
                   \qquad(t\downarrow0).                         \tag{6}
\]
For a direct proof take each measure truncated to spherical harmonic degree $\lfloor 3n_t\rfloor$. Its angular norm is $O(n_t)$ by the addition formula. Its image under $T$ differs from the original shell mode by $o(t)$ using the R2176 block bound $e^{-j\log j+C(j+1)}$ and the measure block norm $O((j+1)^{1/2})$. Add the $r$ vectors of an orthonormal basis of $N$. The images of this finite family converge to independent elements of $E$. For every linear combination with coefficient vector of unit norm, (4) is at most $-c_1 t$, and the squared angular norm is at most $c_2 n_t^2$. This proves (6).

In particular a genuine pure match has the two independent matched measures
\[
        \mu=\delta_d,\qquad \eta=\delta_{-d}+J(ic F_A\mu),
        \qquad Jf(\theta)=\overline{f(-\theta)}.
\]
These follow by conjugating the total wave, or $S_DJS_D=J$ for each true obstacle. Thus regardless of additional regular kernels or noncontinuable shell states, the $(r+1)$st and $(r+2)$nd branches are both $o(t)$ but bounded below by $C t/n_t^2$ in magnitude. This holds already on the axial block of an axisymmetric expansion.

If $\gamma_t^{\min}$ is the least nonnegative coefficient stabilizing the relative form at $t$, then the presence of even one matched measure with a nonzero atom implies
\[
                        t\gamma_t^{\min}\longrightarrow+\infty.   \tag{7}
\]
For each of these branches choose a simultaneous eigenvector of the unitary $R_t$, with eigenvalue $\zeta$. This is possible by finite-dimensionality and functional calculus. Every such $\zeta$ tends to $1$ because any weak limit of normalized negative eigenvectors belongs to $N$ and $R_t-I$ tends in norm to the compact $R_0-I$ which kills $N$. Now $-\alpha=\Im\zeta+\gamma|1-\zeta|^2$, so $|1-\zeta|/\alpha\to1$. Stabilization requires
$\gamma_t^{\min}\ge\gamma+\alpha/|1-\zeta|^2$. Use (5) with $j=r+1$. The conclusion concerns real expansion of $A$ and does not assert the same rate for a pure translation when its compressed velocity form is indefinite. This distinction matters in comparing (7) with 75-PM1.

## NRL-3. An exponentially small branch for the real axial displacement, seen only at a pure match

For this calculation move the inner body by the actual translation $A_t=A-td$ and keep $B$ fixed. With the fixed stabilizer in (1), put
\[
 W_d(\omega)=1-d\cdot\omega=\tfrac12|\omega-d|^2,\qquad
 H_t=W_d+L_t
\]
where $W_d$ acts by multiplication on incoming amplitude. Its quadratic form is the sum of the three squared first real translation derivatives of $e^{ik a\cdot(\omega-d)}g$ at $a=0$, divided by $2k^2$. This is a physical angular penalty, not another incidence. It is critical in two angular dimensions. The following two alternatives hold without a shell multiplicity restriction.

* If $\mu=\delta_d$ does not match, $H_t$ is uniformly coercive for both signs of small $t$ in the quadratic form
\[
     \mathcal N(g)^2=\left|\int_{S^2}g\right|^2+\int_{S^2}W_d|g|^2 .
\]
* If $\mu$ matches, $H_t$ is nonnegative for sufficiently small $t\le0$. For small positive $t$ it has precisely one negative eigenvalue $-\lambda_t$, simple, and
\[
      \log\frac{2}{\lambda_t}=\frac1{2\pi D t}+O(1),\qquad
      D=k\int_{S^2}(1-d\cdot\omega)|ic F_A\mu|^2\,d\omega>0.        \tag{8}
\]
The normalized eigenvector with integral one converges to $\delta_d$ in distributions. With the same normalization its $L^2$ norm diverges. The alternative includes the case of other matched inputs at the same frequency.

These statements hold for the actual real sphere operator. For an axial match the eigenvector is axial by simplicity, invariance and the integral normalization. In particular R998 has the first alternative even though the two genuine walls support the mixed state with an atom.

**Proof.** Write $K_t(\omega,\eta)$ for the smooth kernel of $L_t$. It depends smoothly on $t$ in every fixed kernel norm by the exact translation rule
\[
 S_{A_t}=e^{ikt M_d} S_A e^{-ikt M_d},\qquad M_d(\omega)=d\cdot\omega .
\]
The unperturbed $L_0$ is nonnegative including on smooth-kernel point tests by approximation. Proposition 444 gives $K_0(d,d)=0$ exactly in the matching case, and then $K_0(\omega,d)=K_0(d,\omega)=0$.

Set $a(g)=\int g$ and $r(g)^2=\int W_d|g|^2$. For any smooth kernel $K$ the mass-subtracted action uses
\[
 |\langle g,f\rangle-\overline{a(g)}f(d)|
                 \le C\,r(g)\|f\|_{C^1}
\]
by the pointwise Lipschitz bound and Cauchy-Schwarz. Applied to both variables, this estimates the absolute error in replacing $\langle g,Kg\rangle$ by $|a(g)|^2 K(d,d)$ by $C_K(|a(g)|r(g)+r(g)^2)$. In particular $\langle g,(L_t-L_0)g\rangle=O(|t|\mathcal N(g)^2)$. If $K_0(d,d)>0$, a failure of coercivity at zero on a sequence with unit $\mathcal N$ would force $r\to0$, $|a|\to1$ and $\langle g,L_0g\rangle\to0$, contradicting the estimate. This proves the first alternative.

At a match write $h=ic F_A\mu$. Then $S_B\mu=\mu+h$ and
\[
 (R_t-I)\mu=S_B^*\big[(e^{-iktW_d}-1)h\big],\quad
 K_t(d,d)=\int[-\sin(kt W_d)+2\gamma(1-\cos(kt W_d))]|h|^2.
\]
The isolated atom term in the pairing vanishes because the factor multiplying $h$ is zero at $d$. Thus $K_t(d,d)=-Dt+O(t^2)$. The scattered wave cannot vanish by Rellich and the nonzero incident trace, so $D>0$. All these kernel tests are legitimate on measures, including the squared difference since it is smoothing. For $t<0$, combining $L_0\ge0$ with the mass estimate for $L_t-L_0$ gives
\[
 \langle g,H_tg\rangle\ge (1-C|t|)r^2+
        (D|t|-Ct^2)|a|^2-C|t|r|a|\ge0
\]
for sufficiently small $|t|$. For either sign the form on $a=0$ is at least $(1-C|t|)r^2$. This gives at most one negative direction.

For $\lambda>0$ define
\[
 I_\lambda=\int_{S^2}\frac{d\omega}{W_d+\lambda}
       =2\pi\log\frac{2+\lambda}{\lambda},\qquad
 b_\lambda=\frac{1}{I_\lambda(W_d+\lambda)}.
\]
Then $\int b_\lambda=1$, and $\int |\omega-d|b_\lambda\,d\omega=O(I_\lambda^{-1})$ as $\lambda\downarrow0$. For $g=b_\lambda+u$ of integral one, $\int u=0$ and the cross term of $W_d+\lambda$ vanishes. The minimum
\[
 e(t,\lambda)=\min_{\int g=1}\langle g,(H_t+\lambda)g\rangle
\]
exists uniquely since the restriction to the mass-zero subspace is positive coercive in $L^2$ for fixed $\lambda$. On that subspace the quadratic term is at least $(1-C|t|)\|u\|_{W_d+\lambda}^2$. The vanishing row and column of $K_0$ imply, by a double Lipschitz difference in its two arguments,
\[
 \begin{aligned}
 \langle b_\lambda,L_t b_\lambda\rangle
     &=-Dt+O\big((|t|+I_\lambda^{-1})^2\big),\\
 |\langle u,L_t b_\lambda\rangle|
     &\le C(|t|+I_\lambda^{-1})r(u).
 \end{aligned}
\]
For the first line the contribution of $K_0$ is $O(I_\lambda^{-2})$ since its kernel is bounded by $C|\omega-d||\eta-d|$. For $K_t-K_0$ use its $O(|t|)$ Lipschitz bound after subtracting its diagonal value at $d$. In the second line use the zero mass of $u$ in the first variable. Completing the square yields
\[
          e(t,\lambda)=I_\lambda^{-1}-Dt+
                             O((|t|+I_\lambda^{-1})^2).            \tag{9}
\]
For small $t>0$, the choices $I_\lambda^{-1}=Dt/2$ and $2Dt$ give opposite signs. The negative spectrum is discrete since the perturbation of $W_d$ is compact. The codimension-one positive subspace shows that precisely one negative eigenvalue occurs. Its magnitude is bracketed by those two choices and satisfies $e(t,\lambda_t)=0$ since the eigenvector cannot have zero mass. Equation (9) gives (8). The minimizing $u$ has $r(u)\le C t$ there. Hence the mass-one eigenvector tends to the unit atom in distributions by the mass estimate and the first moment of $b_{\lambda_t}$. Its $L^2$ norm cannot remain bounded on a subsequence.

In fact (8) is not a consequence of any truncated list of shell modes or high angular channels. All those effects enter $K_t$ exactly. The two-dimensional zero of the physical incoming translation cost allows an exponentially small branch. Analyticity of the compact scattering kernel in the real displacement does not imply analyticity of that eigenvalue at the edge of the essential spectrum of $W_d$. This is a concrete limitation on applying analytic eigenvalue arguments to this weighted test.

## NRL-4. A real all-displacements countertest, through arbitrarily high orders

There is a physical obstruction to taking a coherent sum of matched pairs over small shifts and then applying a high-sector sign estimate to the summed input. For any fixed $k$ one can take two concentric balls $A\Subset B$ and arbitrarily small real translations $a$ about zero, with $A+a\Subset B+b$ for **all** selected $a,b$. For every pair of finite spherical polynomials $G,H$ there exists a smooth compactly supported family of regular angular inputs $g_a$ in that displacement ball satisfying
\[
 \begin{split}
 S_{A+a} g_a&=S_{B+a}g_a \qquad\text{for every }a,\\
 \int_{\mathbb R^3}g_a\,da&=G,\qquad
 \int_{\mathbb R^3} S_{A+a}g_a\,da
           =\int_{\mathbb R^3} S_{B+a}g_a\,da=H .                \tag{10}
 \end{split}
\]
In particular either $G$ or $H$ can be zero with the other in an arbitrarily high nonzero azimuthal sector. These are exact equalities for smooth Herglotz inputs. The construction does not solve the pure problem, where $g_a$ cannot be freely chosen.

Use the radii of the seed in R998, divided by $k$. To check the seed directly, write $b=a_0+2\pi$ and $x=a_0 b=(-15+\sqrt{160\pi^2-375})/4$ with $a_0>0$. Then $0<a_0<\pi$. At nondimensional radius $r$ the scattering eigenvalue of degree $j$ equals
$\sigma_j(r)=-h_j^{(2)}(r)/h_j^{(1)}(r)$ by imposing zero trace on the incoming and outgoing Hankel waves. The zero- and third-order outgoing functions are
\[
 h_0^{(1)}(r)=-i e^{ir}/r,\qquad
 h_3^{(1)}(r)=e^{ir}P(r)/r,\qquad
 P(r)=1+6i/r-15/r^2-15i/r^3 .
\]
The incoming functions are their complex conjugates. The degree-zero phase agrees at the two radii. Moreover
\[
 a_0^3 b^3\Im\big(P(a_0)\overline{P(b)}\big)
 =(b-a_0)\big(6x^2+45x-15(b-a_0)^2+225\big)=0 .
\]
Thus degree three has a common phase as well. The two common values $\sigma_0,\sigma_3$ are different since $\Re P(a_0)=1-15/a_0^2\ne0$.

Take a smooth radial bump supported in the prescribed displacement ball, normalized so that $\int e^{-ik\omega\cdot a}\zeta(a)\,da=1$ on the unit sphere. This is possible using a nonnegative sufficiently small bump and rescaling. Applying any polynomial in $-i\nabla_a/k$ realizes that polynomial on the unit sphere, without enlarging support. Put
\[
 g_a(\omega)=e^{-ik\omega\cdot a}
         \Big(\alpha(a)+\sum_{j=-3}^3 \beta_j(a)Y_{3j}(\omega)\Big).
\]
The true translation rule and common phases give individual agreement at every displacement, with the two terms multiplied by $\sigma_0,\sigma_3$ on output. Let $P_0,P_3$ solve $P_0+P_3=G,\ \sigma_0 P_0+\sigma_3 P_3=H$. They are spherical polynomials. Realize $P_0$ with $\alpha$ and $(4\pi/7)\overline{Y_{3j}}P_3$ with $\beta_j$ by the bump construction. The spherical harmonic addition formula gives (10). The displacement radius may be as small as desired and less than $\pi/k$ for the strict cross containments.

To see which high-sector assertion is refuted, form
\[
 \iint \langle g_a,(S_{B+a}^*S_{A+b}-I)g_b\rangle\,da\,db .
\]
It equals $\|H\|^2-\|G\|^2$ and its imaginary part vanishes. The squared norm of the integral of the individual output differences also vanishes. Yet $G$ may be nonzero in a single sector $|m|>k\sup_B\rho$ for the concentric pair. There is no shell mode in that sector by the centrifugal energy bound, so the usual fixed-pair stabilized form is strictly positive on $G$. Cross containments and the high sector of the sum do not permit replacing the double comparison by that fixed-pair form. The individual entries have low resonant components before summation.

For a genuine pure match, translated $\mu$ and its time reversal have much more rigid displacement dependence. The first input transforms by a scalar phase and the reversed outgoing part does so as well. Formula (10) allows independent smooth coefficients among multiple matching modes. Thus this countertest rules out the inference from aggregate high sectors and containment alone. It does not rule out a proof using the precise same singular carrier at every shift. On the other hand R998 is the physical mixed countertest to (5)–(7) as criteria of purity. Its reversal supplies a second independent atomic vector, so the slow branches are mandatory there too, while (8) separates the prescribed plane from that example.

## NRL-5. A finite comparison including every mode which has no incident angular representation

This clarifies which rates in (5)–(7) can be assigned without imposing a multiplicity or extension hypothesis. Use the fixed shell projections from NRL-1. For $\lambda>0$ form on all of $E$
\[
 C_\lambda(\phi)=\min_{P T g=\phi}
          \big(\langle g,L_0g\rangle+\lambda\|g\|^2\big).
\]
The constraint is onto by density. This is a positive quadratic form, the inverse matrix of
$(PT)(L_0+\lambda)^{-1}(PT)^*$ on $E$. This follows by orthogonal projection onto the minimum-norm representative for the $L_0+\lambda$ scalar product. It decreases to zero on all of $E$ as $\lambda\downarrow0$, since one can first approximate $\phi$ in $\mathcal V$ and then correct its projection by a fixed bounded right inverse of $PT$. Thus even modes with no incident distribution are retained.

For arbitrary real velocity $v$, $t>0$ small, the negative index of $L_t+\lambda I$ equals that of a finite form $J_{t,\lambda}$ on $E$ satisfying
\[
 |J_{t,\lambda}(\phi)-C_\lambda(\phi)+tD_v(\phi)|
        \le C\sqrt t\, C_\lambda(\phi)+C t^{3/2}\|\phi\|^2.         \tag{11}
\]
Here $\lambda$ is arbitrary and the constants are independent of it. Indeed (4) and (2), with Young's inequality on the mixed term, bound the error for any $g$ by $C\sqrt t \langle g,L_0 g\rangle +Ct^{3/2}\|PTg\|^2$. On $PTg=0$ strict coercivity follows after adding $\lambda I$. Minimize at fixed $PTg=\phi$ to define $J_{t,\lambda}$. Orthogonal splitting by this minimizer proves the index identity, and the two-sided bound proves (11). This is a comparison across all nearly resonant channels, without claiming the small-eigenvalue scale is uniform over the shell.

If $\phi=T\mu$ for any matched finite angular measure $\mu$, then with $2n\log n=\log(1/\lambda)$ one has
\[
 \lim_{\lambda\downarrow0}\frac{C_\lambda(\phi)}{\lambda n^2}
               =\frac1{4\pi}\sum_{\omega\in S^2}|\mu\{\omega\}|^2.   \tag{12}
\]
This holds for the constrained form without assuming that the atomic rank exhausts $E$. For an $L^2$ matched profile $g_0$, $C_\lambda(Tg_0)/\lambda\to\|g_0\|^2$ by testing with $g_0$ and taking weak limits of bounded minimizers. Conversely a bounded subsequence of $C_\lambda(\phi)/\lambda$ as $\lambda\downarrow0$ gives such a profile by compactness and (2).

For completeness, take $j_\pm=\lfloor n\pm C n/\log n\rfloor$ with $C$ large. Let $\Pi_j$ be projection through degree $j$. The upper block estimate in R2176, (444.4), gives
\[
 \|T(\mu-\Pi_{j_+}\mu)\|\le \sqrt\lambda\,e^{-2n}
\]
after increasing $C$. Indeed each degree-$l$ block of a measure has norm $O(\sqrt{l+1})$ and $j_+\log j_+\ge n\log n+(C-o(1))n$. Correct the projected constraint on $\Pi_{j_+}\mu$ using the fixed right inverse. This proves the upper bound $\lambda(\|\Pi_{j_+}\mu\|^2+o(1))$. If $g_\lambda$ minimizes, then $\|g_\lambda\|=O(n)$ and $\|Tg_\lambda-\phi\|\le O(n\sqrt\lambda)$ by (2). The same block estimate applies above $j_+$ to $g_\lambda$, allowing a larger constant. For the polynomial $u=\Pi_{j_+}(g_\lambda-\mu)$ the second bound of (444.4) controls the regular incident wave on a ball by $e^{C_0(j_++1)}O(n\sqrt\lambda)$ since the $W$ norm there is bounded by the shell norm. On a fixed ball about the expansion center, its degree-$l$ coefficient controls the incident density block with inverse cost at most $e^{l\log(l+1)+C_1(l+1)}$. Explicitly the incident block is $4\pi i^l j_l(kr)$ times that angular block; on a small fixed positive radial annulus $j_l(kr)$ is bounded below by a fixed multiple of $(kr)^l/(2l+1)!!$ by the power series. Thus after increasing the band constants,
$\|\Pi_{j_-}(g_\lambda-\mu)\|\le e^{-n}$.
This proves the lower bound $\lambda(\|\Pi_{j_-}\mu\|^2-o(1))$. Finally the spherical addition kernel of $\Pi_j$ divided by $(j+1)^2$ is bounded by $1/(4\pi)$ by Cauchy-Schwarz, equals that value on the diagonal and tends to zero off it. For distinct directions this last fact follows by the Christoffel-Darboux formula for Legendre polynomials and $|P_j|\le1$. Dominated convergence against the two copies of the finite measure proves (12).

Both (11) and (12) are compatible with a nonzero smooth angular correction. In (12) the leading term detects only atomic mass. In particular discarding the other entries of $C_\lambda$ because the designated incident direction is a point would be invalid.

## NRL-6. A true concentric example of the exponential threshold without a pure match at the crossing

This tests whether smooth physical geometry, the true unitary scattering law or an analytic real movement can by themselves preclude an exponential branch like (8). The weight in NRL-3 may be replaced by any fixed $\epsilon W_d$, $\epsilon>0$, with $I_\lambda=(2\pi/\epsilon)\log((2\epsilon+\lambda)/\lambda)$ and with numerator $\epsilon$ in place of $1$ in the coefficient of $1/t$ in (8).

Fix $k$ and use radii in units of $1/k$. Let $A_t,B$ be concentric balls of radii $a+t,b=a+\pi$ in these units, $a>0$. The walls move by a real analytic expansion. Fix $\gamma$ large as in (1) at $t=0$. For every sufficiently small **fixed** $\epsilon>0$, there exists $t_c>0$ with $A_{t_c}\Subset B$ such that
\[
 H_t^\epsilon=L_t+\epsilon W_d
\]
is nonnegative just below $t_c$ and has precisely one simple negative eigenvalue $-\lambda_t$ just above it. There is a constant $C_\epsilon>0$ such that
\[
 \log(2\epsilon/\lambda_t)=C_\epsilon/(t-t_c)+O(1)
                       \quad(t\downarrow t_c).
\]
The unweighted $L_{t_c}$ in this example is **not** nonnegative. This is the crucial distinction from NRL-3. No claim of a pure match is made. Indeed for the radii with $t>0$ there is no shell eigenvalue at $k^2$ in any sector by the one-dimensional Dirichlet bound on a radial interval of length less than $\pi$ after multiplying the radial function by radius.

**Proof.** The eigenvalues $\ell_j(t)$ of $L_t$ on the spherical harmonic spaces are
\[
 \ell_j(t)=2\sin x_j(\cos x_j+2\gamma\sin x_j),\qquad
 x_j=\int_{a+t}^{b}\frac{dr}{r^2|h_j^{(1)}(r)|^2}.
\]
Indeed the argument derivative of $h_j^{(1)}$ equals the displayed integrand by the Wronskian, and the relative phase is $e^{2ix_j}$. Here $\ell_0(t)=-\sin(2t)+2\gamma(1-\cos(2t))$.

For $j\ge1$ the radial denominator $r^2|h_j^{(1)}(r)|^2$ is a polynomial in $1/r^2$ with positive coefficients, constant one and linear coefficient $j(j+1)/2$. For example set $Y=r^2|h_j^{(1)}|^2$ and $q=1-j(j+1)/r^2$. The equation for $rh_j^{(1)}$ gives $Y'''+4qY'+2q'Y=0$. The spherical Hankel recurrence starting at $h_0,h_1$ gives a Laurent polynomial after canceling exponentials. Substituting shows that the odd powers vanish and the coefficients of $r^{-2s}$ obey
\[
    c_0=1,\qquad c_{s+1}=\frac{(2s+1)(j(j+1)-s(s+1))}{2(s+1)}c_s
\]
up to termination at $s=j$. Thus the integrand is increasing in $r$, and for $j\ge1$, $0<x_j\le x_1(0)<\pi$, $|x_j'|\le x_j/(\pi-t)$ for $t$ small nonnegative. Take $\gamma$ large enough so the bracket in $\ell_j$ is strictly positive throughout $[0,x_1(0)]$. It follows that $\ell_j(t)>0$ for $j\ge1$ and $|\ell'_j(t)|\le C\ell_j(t)$ uniformly there. The kernel of $L_t$ is smooth in all angular variables and in $t$ on a small compact interval, by the exact spherical phase formula or the smooth exterior Dirichlet solution map under radial scaling. In particular the $\ell_j(t)$ decrease in absolute value faster than any reciprocal power as $j\to\infty$.

Write $L_t^+$ for the part on degrees $j\ge1$. For mass-one angular inputs set
\[
 e(t)=\inf_{\int g=1}\langle g,H_t^\epsilon g\rangle
     =\frac{\ell_0(t)}{4\pi}+
       \inf_{\int g=1}
       \big(\epsilon\|\sqrt{W_d}g\|^2+\langle g,L_t^+g\rangle\big).
\]
Only the degree-zero part can be negative. To take the minimum in the natural completion, put $\mathscr H=L^2(W_d\,d\omega)$. Each $u\in\mathscr H$ represents the mass-one distribution
\[
   \mu_u(f)= f(d)+\int u(\omega)\big(f(\omega)-f(d)\big)\,d\omega
\]
for smooth tests $f$. Every such $u$ is an $\mathscr H$ limit of ordinary mass-one inputs: first truncate and then correct the mass with multiples of $b_\lambda$ of NRL-3 for the weight $\epsilon W_d$, which tend to zero in $\mathscr H$. The kernel terms are continuous in this representation by the two-variable mass estimate in NRL-3. The completed minimum therefore has a unique minimizer $u_t$ because the quadratic term on increments is bounded below by $\epsilon\|\,\cdot\,\|_{\mathscr H}^2$. The minimizer and minimum are smooth in $t$ by inversion of this uniformly coercive quadratic form.

The second infimum is nonnegative and at most $\epsilon/(4\pi)$ by the constant mass-one test. Its absolute derivative is at most $C\epsilon$ by the uniform estimate $|\ell'_j|\le C\ell_j$ and evaluation on the minimizer. That estimate passes to the completion by continuity or by the spectral expansion of smooth kernels. At $t=0$ the second infimum is strictly positive since a zero would require $u_0=0$ but $\delta_d$ has nonzero components of degree one. As $\ell'_0(0)=-2$, for small fixed $\epsilon$ the function $e(t)$ has a simple zero $t_c=O(\epsilon)>0$ with $e'(t_c)<0$.

We verify that the completed minimizing distribution has a nonzero atom at the crossing. Uniqueness implies $u_t$ is axial. The Euler equation in $\mathscr H$ is
\[
    \epsilon W_d u_t+L_t\mu_{u_t}-(L_t\mu_{u_t})(d)=0 .
\]
The kernel output is smooth and axial, so subtraction of its polar value makes it smoothly divisible by $1-d\cdot\omega$ on the sphere. This follows in polar tangent coordinates from smooth radial dependence on squared distance. Hence $u_t$ is smooth and $\mu_{u_t}=a_t\delta_d+u_t$ with $a_t=1-\int u_t$. These functions depend smoothly on $t$ in the smooth topology by the same equation. If $a_{t_c}=0$, then $u=u_{t_c}$ is an honest smooth mass-one minimizer of zero energy for the nonnegative operator $H_{t_c}^\epsilon$. Thus $H_{t_c}^\epsilon u=0$. For the Legendre moments $z_j=\int u(\omega)P_j(d\cdot\omega)\,d\omega$, which are rapidly decreasing, this gives
\[
 (j+1)(z_{j+1}-z_j)-j(z_j-z_{j-1})
                  =(2j+1)\ell_j(t_c)z_j/\epsilon,\quad j\ge1 .
\]
Summing twice from infinity shows for every large $L$ that
\[
 \sup_{j\ge L}|z_j|\le
 \Big(\epsilon^{-1}\sum_{i=L+1}^\infty i^{-1}
              \sum_{j=i}^\infty (2j+1)|\ell_j(t_c)|\Big)
          \sup_{j\ge L}|z_j|.
\]
The factor tends to zero. Hence the tail is zero, and the recurrence forces $z_0=0$, contradicting mass one.

Finally put $I_\lambda=\int(\epsilon W_d+\lambda)^{-1}$ and $b_\lambda=1/(I_\lambda(\epsilon W_d+\lambda))$. For mass-one $g$ write $w=g-u_t$, of mass $a_t$. The Euler equation gives exactly
\[
 \langle g,H_t^\epsilon g\rangle=e(t)+
   \epsilon\|\sqrt{W_d}w\|^2+
   \langle w-a_t\delta_d,L_t^+(w-a_t\delta_d)\rangle.
\]
Consequently the minimum with the additional term $\lambda\|g\|^2$ is
\[
              e(t)+|a_t|^2/I_\lambda+O(I_\lambda^{-2}) .          \tag{13}
\]
Indeed for the upper bound use $w=a_t b_\lambda$ and the double Lipschitz bound on the mass-zero kernel term. For the lower bound omit that nonnegative term. Completing the square in $\epsilon\|\sqrt{W_d}w\|^2+\lambda\|w+u_t\|^2$ gives a lower bound
$|a_t+\lambda\int u_t/(\epsilon W_d+\lambda)|^2/I_\lambda$
by weighted Cauchy-Schwarz. Smooth boundedness of $u_t$ makes its correction $O(\lambda)$. The estimates hold uniformly near the crossing. There is at most one negative eigenvalue since the form is positive on mass-zero vectors. For $e(t)<0$ one exists and its magnitude tends to zero by norm continuity. Equation (13) vanishes at $\lambda_t$ by the mass normalization. Expanding at $t_c$ gives the stated law with
$C_\epsilon=\epsilon |a_{t_c}|^2/(2\pi |e'(t_c)|)>0$.

This example keeps physical scatterers, a fixed frequency, real deformations and the complete relative spectrum. It excludes a proposed ban on exponential threshold laws based only on smooth motion and the outgoing problem. A contradiction via (8) would still have to use an additional fact about the **simultaneous** nonnegative unweighted comparison, the prescribed point direction and the real movement. No such fact follows from the example.
