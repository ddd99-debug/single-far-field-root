Run_id: 20261218T135136Z_fb7e7907be16. Statement: Under all hypotheses of Lemma 1, for either real rank and without a restriction on folds, the sign sets and trace tests of Lemma 1 obey (1), (1a), (2) and (2a). The flux pair is (3) and every admissible choice of weights and flux tests in Lemmas 4 and 5 satisfies the strengthened joint bounds (4) and (5) and their pooled versions. With the additional rank-one representation of Lemma 5, (6) is necessary at every indicated point. These are conditional tests, with no assertion of a universal violation.. Proof:
# Lemma 1. Two signs from the vortex and the walls

## statement

Take the frozen problem (problem.md at commit 5470be9b8d1fb3d2994d5fd1aa5dbeba6bec05aa) in the hypothetical matched case with exactly one lower axial eigenvalue. Use the following as hypotheses throughout, as allowed by instructions.txt, section I, from the frozen review-g4 and review-boundary theorems.

* With the incident wave exactly $p=e^{ikz}$, $k>0$, the smooth nested sound-soft materials $\bar A\subset B$ have connected exteriors and compact connected embedded one-sided boundaries. Both are bounded, connected and coaxial, meeting the axis in open material. The exterior totals agree outside $B$, with common scattered amplitude $f$ in units $e^{ikr}/r$. In $\Omega=B\setminus\bar A$ the smooth axial Helmholtz field $u=U_A|_\Omega$ vanishes on both walls. In azimuthal order zero the real Dirichlet spectrum has $\lambda_1<\lambda_2=\lambda_3=k^2<\lambda_4$, with positive unit ground state $v_1$ and full eigenspace $V=\operatorname{span}_{\mathbb R}(\Re u,\Im u)$ at $k^2$.
* In the open positive-radius shell meridian $M$, the only common zero $O$ is simple. Write $j_F=\Im(\bar F\nabla F)$ in meridian components. The stream $S_\rho=\rho(j_u)_z$, $S_z=-\rho(j_u)_\rho$ is zero on the meridian boundary, has strict sign $\varepsilon$ in $M$, and has $O$ as its only interior critical point. The continuous boundary quotient $u/v_1$ is nonzero, in particular on the open free axis intervals. For the material normal $\nu=(a,b)$ in $(\rho,z)$ order, take $\tau=(-b,a)$. The pressures $q_D=\partial_{\nu_D}u$ never vanish, including at the poles. On the open wall arcs $W_D=\Im(\bar q_D\partial_\tau q_D)$ satisfies $\varepsilon W_A>0$, $\varepsilon W_B<0$.

For $\eta>0$ set
\[
 X=u_z/k-iu,\quad Y=u_\rho/k,\quad Z=(X,Y,\eta u)^t,\quad
 A_0=|Z|,\quad n=Z/A_0,\quad h=2\Im(\bar X Y)/A_0^2.
\]
Then $\min_{\bar\Omega}A_0>0$. The axial functions $A_0\,l(h)$ belong to $H^1_0(\Omega)$ for real Lipschitz $l$ with $l(0)=0$. The sets $E_s=\{s h>0\}$ for $s=\pm1$ are nonempty open sets, independent of $\eta$, and $O\in E_\varepsilon$ in meridian notation.

## proof

At the walls $(X,Y)=(b,a)q_D/k$. At any free axis point $u\ne0$ by the quotient and positivity of $v_1$. In $M$ the only remaining risk is $O$, where simplicity makes the derivative pair nonzero. Compactness proves the lower bound. In signed radius $Y$ is smooth odd and $X,u$ are smooth even, by three-dimensional axial regularity. Thus $A_0$ is smooth and $h$ is Lipschitz as a three-dimensional axial function, vanishing on both walls and on the axis. This proves the trace assertion.

Differentiating gives
\[
 k^2 A_0^2 h=\partial_z(j_u)_\rho-\partial_\rho((j_u)_z-k|u|^2).
\]
At $O$ the terms containing $u$ vanish and
\[
 S_{\rho\rho}=S_{zz}=-\rho\Im(\overline{u_z}u_\rho)
 =-\rho k^2 A_0^2 h/2,\qquad S_{\rho z}=0.
\]
Simplicity makes the diagonal nonzero. The signed maximum of $\varepsilon S$ is attained at $O$ by the critical point hypothesis, proving the sign there.

For a fixed open arc point put $q=q_D$. In the normal direction,
\[
 k\partial_\nu X=b u_{\nu\nu}+a\partial_\tau q-ikq,\qquad
 k\partial_\nu Y=a u_{\nu\nu}-b\partial_\tau q .
\]
Indeed the mixed Hessian entry is $\partial_\tau q$ since the normal derivative of the field is its only gradient component on the wall and $\nu\cdot\partial_\tau\nu=0$. Consequently $\Im\partial_\nu(k^2\bar X Y)=-W_D+ka|q|^2$, the $u_{\nu\nu}$ contributions canceling. At signed distance $r$ along the material normal this yields
\[
 h=-2r(W_D/|q|^2-ka)+O(r^2).
\]
For $\varepsilon=1$ take a maximum-radius point of $B$. Here $a=1$, $W_B<0$ and $r<0$ on the shell side, giving $h<0$. For $\varepsilon=-1$ use a maximum-radius point of $A$, where $a=1$, $W_A<0$, $r>0$, giving $h>0$. Only the common numerator determines the strict signs for any choice of $\eta$.

# Lemma 2. Exact forms and a uniform positive gap on balanced pairs

## statement

All integrals below use full three-dimensional measures, in particular $dV=2\pi\rho\,d\rho\,dz$ on axial integrands. Write $Q(w)=\int_\Omega(|\nabla w|^2-k^2w^2)dV$ and use real axial tests. Put
\[
 C=\sum_j|\nabla Z_j|^2-|\nabla A_0|^2+|Y|^2/\rho^2
   =A_0^2|\nabla n|^2+|Y|^2/\rho^2 .
\]
For any real axial $L$ with $w=A_0L\in H^1_0(\Omega)$,
\[
 Q(w)=\int_\Omega(A_0^2|\nabla L|^2-C L^2)dV. \tag{1}
\]
Let $P$ have entries $P_{12}=-i,P_{21}=i$ and zeros elsewhere, and set $T=\sum_{r=\rho,z}(\partial_r n)^*P(\partial_r n)$. For $h_s=\max(s h,0)$,
\[
 Q(A_0h_s)=\int_{E_s}\big[(C-A_0^2/\rho^2)h^2-2A_0^2 hT\big]dV .\tag{1a}
\]
With orthogonal projections $P_1$ onto $\mathbb R v_1$, $P_V$ onto $V$, $P_>=I-P_1-P_V$, and $\delta_1=k^2-\lambda_1$, $\delta_4=\lambda_4-k^2$, one has
\[
 \int_\Omega C L^2dV+\delta_4\|P_>w\|^2
 \le \int_\Omega A_0^2|\nabla L|^2dV+\delta_1\|P_1w\|^2 .\tag{2}
\]
The polarized difference of right and left sides for any finite list is positive semidefinite.

For nonzero nonnegative axial $w_s\in H^1_0(\Omega)$ vanishing almost everywhere outside $E_s$, let
\[
 c=\frac{\langle w_+,v_1\rangle}{\langle w_-,v_1\rangle},\qquad
 m=\min_{\substack{v\in V\\\|v\|=1}}
 \left(\int_{E_+}(v_-)^2dV+\int_{E_-}(v_+)^2dV\right),
 \qquad v_\pm=\max(\pm v,0).
\]
Then $c>0$, $m>0$, and
\[
 Q(w_+)+c^2Q(w_-)\ \ge\
 \delta_4 m\,(\|w_+\|^2+c^2\|w_-\|^2)>0. \tag{2a}
\]
In particular at least one branch has Rayleigh quotient at least $k^2+\delta_4 m$. The two branches may use independently chosen $\eta$ and nonnegative Lipschitz functions of $h_s$ vanishing at zero, provided neither resulting function is zero. The conclusion even dispenses with any point value for these general tests.

## proof

Write $\Delta_0=\partial_{\rho\rho}+\rho^{-1}\partial_\rho+\partial_{zz}$. Differentiation gives $(\Delta_0+k^2)X=0$ and $(\Delta_0+k^2)Y=Y/\rho^2$. The product rule for $A_0^2$ yields $A_0(\Delta_0+k^2)A_0=C$. The second expression for $C$ uses $\Re(n^*\partial_r n)=0$. Expand $|\nabla(A_0L)|^2$ and integrate $\nabla A_0\cdot\nabla(A_0 L^2)$ by parts for smooth zero-trace $L$ to obtain (1). All coefficients in (1) are bounded since $Y=O(\rho)$. Both $A_0$ and $1/A_0$ are bounded Lipschitz multipliers, so $L\in H^1_0$ and density proves the identity, with smooth approximants averaged about the axis. Cutting a tube $\rho<r$ in the smooth calculation costs $O(r)$ at most in boundary flux by bounded first derivatives and the surface weight.

Now $h=n^*Pn$ and with $D=\operatorname{diag}(0,1,0)$,
\[
 \operatorname{div}(A_0^2\nabla n)=A_0^2Dn/\rho^2-Cn,\qquad
 \operatorname{div}(A_0^2\nabla h)=2A_0^2T+A_0^2 h/\rho^2-2Ch .
\]
Here divergence is three-dimensional on axial meridian vectors, and $DP+PD=P$. The second equality follows by the product rule. Test it with $s h_s$ on the cut shell. The tube term vanishes in the limit since $h=O(\rho)$ and the gradient is bounded. All products are integrable, in particular $h^2/\rho^2$ is bounded. The Lipschitz chain rule gives $-\int_{E_s}A_0^2|\nabla h|^2$ on the left. Substitution in (1) proves (1a).

Dirichlet expansion gives $Q(w)\ge-\delta_1\|P_1w\|^2+\delta_4\|P_>w\|^2$. In (2) replace each square by its bilinear form on each pair of list entries. Testing the difference against an arbitrary real coefficient vector is (2) for the corresponding linear combination. If the list uses several $\eta$, first fix one common $A_0$ and take $L_i=w_i/A_0$.

The two disjoint tests have zero mass and energy cross terms since a Sobolev gradient vanishes almost everywhere on its zero set. Positivity of $v_1$ gives $c>0$ and $w=w_+-c w_-$ is orthogonal to $v_1$. For the continuous choices $w_s=A_0 h_s$ it is nonzero at $O$, while every member of $V$ vanishes there. More generally the minimum defining $m$ exists by finite-dimensional compactness. Every unit $v\in V$ has a nonzero meridian gradient at $O$ by the simple vortex, hence both signs on open subsets of $E_\varepsilon$ near $O$. This gives $m>0$. If $P_Vw\ne0$ take $v=P_Vw/\|P_Vw\|$. In $\langle w,v\rangle$ discard the negative products and use Cauchy on the rest. This gives $\|P_Vw\|\le\sqrt{1-m}\|w\|$, also valid for zero projection. The spectral bound now gives (2a). Because $E_s$ does not change with $\eta$, the cross term and projection arguments apply to independent choices on each side.

# Lemma 3. The two material fluxes and local inward currents

## statement

For $F=X,Y$ let $\Gamma_F=\int_{\partial D}\nu\cdot j_F\,dS$, using the material normal. Both walls give the same value and
\[
 \Gamma_X=2\pi k\int_{-1}^1(1-\mu)^2|f(\mu)|^2d\mu>0,\qquad
 \Gamma_Y=2\pi k\int_{-1}^1(1-\mu^2)|f(\mu)|^2d\mu>0,\quad \mu=\omega_z. \tag{3}
\]
The local formulas are
\[
 \nu\cdot j_Y=-ab W_D/k^2,\qquad
 \nu\cdot j_X=ab W_D/k^2-b|q_D|^2/k .
\]
For each $F$ there is an open patch of the outer wall away from the axis with $\nu\cdot j_F<0$.

## proof

The local formulas follow by multiplying the normal derivative formulas of Lemma 1 by the conjugate wall values. The normal second derivative $u_{\nu\nu}$ is a real multiple of $q_D$, by the Helmholtz equation with zero trace in smooth normal coordinates. For the $Y$ formula the sign uses $\tau=(-b,a)$, opposite to the convention of the historical N-current.md (N29) and N-stream-squares.md. The fields are divided by $k$ here. The meridian currents have zero three-dimensional divergence by the two real-potential equations. The current of the smooth three-dimensional field $e^{i\varphi}Y$ has the additional term $\rho^{-1}|Y|^2 e_\varphi$, tangent to all the rotating surfaces used here. Bounded meridian currents cost no tube flux in the axis limit. Thus the two wall values agree even using only the shell.

For exterior transfer use the genuine waves $(\partial_z/k-i)U_A$ and $(\partial_{x_1}+i\partial_{x_2})U_A/k$. The specified plane is killed by both, leaving outgoing amplitudes $i(\mu-1)f$ and $i e^{i\varphi}\sqrt{1-\mu^2} f$. Differentiating the exterior expansion is justified by Green representation on a fixed enclosing sphere, whose kernels after removal of $e^{ikr}/r$ are smooth in direction and inverse radius. On a large sphere the flux of an outgoing field of amplitude $g$ tends to $k\int_{S^2}|g|^2d\omega$. This gives (3) with no normalization of the wall flux. The continuous $f$ is nonzero as a function, since zero would make the scattered field zero by outgoing uniqueness with zero far field and continuation, contrary to the trace of the plane. Both weights are positive on the open interval.

At a highest point of $B$ the normal is vertical upward. For a point on the axis use the continuous limiting formula, with $a=0$, bounded $W_B$ and nonzero $q_B$. This gives $\nu\cdot j_X<0$ also on a nearby open patch away from the axis. For $Y$, near a maximum-radius point the meridian is locally $\rho=\beta(z)$ with $a>0$ and $b=-a\beta'$. On the full generating arc the maximum set is compact away from the poles. Take the points of lowest and highest height on this set. Just below the former and just above the latter the respective local graphs have strictly smaller radius. The mean value theorem gives points of both signs of $b$ with $a>0$. Since $W_B$ has fixed strict sign, the $Y$ flux is negative on an open patch as well. This uses no strict curvature or absence of folds.

For clarity, add a smooth Herglotz incidence $\int_{S^2}e^{ikx\cdot\theta}a_0(\theta)d\theta$ in a separate comparison, and let $f_{\rm sc}$ denote the new scattered amplitude. The remainder after removing the original plane has outgoing and incoming coefficients
\[
 a_+=f_{\rm sc}+\frac{2\pi}{ik}a_0(\omega),\qquad
 a_-=-\frac{2\pi}{ik}a_0(-\omega).
\]
Indeed azimuthal integration about $\omega$ gives a smooth function of the polar cosine with endpoint values $2\pi a_0(\pm\omega)$, by even Taylor expansions about the poles. Integration by parts twice gives the formula with $O(r^{-2})$ remainder, and applied to plane derivatives gives the corresponding differentiated expansion. For the same Cartesian operators the two right sides of (3) become respectively
\[
 k\int_{S^2}\left((1-\mu)^2|a_+|^2-(1+\mu)^2|a_-|^2\right)d\omega,\qquad
 k\int_{S^2}(1-\mu^2)(|a_+|^2-|a_-|^2)d\omega.
\]
Incoming radial differentiation changes the sign and the mixed products have zero imaginary part. Wall-to-wall conservation persists whenever these waves extend across the shell. Only for axial incidence do we use the axial reductions. The positivity argument from the pure outgoing amplitudes no longer applies in general.

# Lemma 4. A positive subtraction independent of the flux test functions

## statement

Fix any $\eta>0$. Take a real axial $L>0$ almost everywhere in $\Omega$ with $w=A_0 L\in H^1_0(\Omega)$. Write
\[
 C_0=\sum_j|\nabla |Z_j||^2-|\nabla A_0|^2+|Y|^2/\rho^2,\qquad
 B(L)=\int_\Omega A_0^2|\nabla L|^2dV+\delta_1\|P_1w\|^2-\delta_4\|P_>w\|^2
 -\int_\Omega L^2(C_0+\eta^2|j_u|^2/|u|^2)dV .
\]
All current quotients at zeros are assigned zero. For $F=X,Y$ choose a real axial Lipschitz function $\sigma_F$ on the closed shell with traces zero on $A$, one on $B$, with finite
\[
 D_F=D_F(L,\sigma_F)=\int_\Omega |F|^2|\nabla\sigma_F|^2/L^2\,dV .
\]
They need not be constant on collars. Choose a relatively compact open patch $P_F$ of positive area on the negative-flux portion of $\partial B$ of Lemma 3 and an inward normal tube
\[
 x=y-r\nu_B(y),\qquad y\in P_F,\quad 0<r<r_F .
\]
Shrink the patches and tubes so $|F|$ is bounded below by a positive constant,
$j_F(x)\cdot\nu_B(y)\le-\kappa_F<0$, and the volume Jacobian $J(y,r)$ relative to $dS_y\,dr$ satisfies $J(y,r)\ge J_F>0$. Such choices exist by smoothness. Set
\[
 R_F(L)=\kappa_F^2 J_F\int_{P_F}\int_0^{r_F}
                    \frac{L(x)^2}{|F(x)|^2}\,dr\,dS_y,\qquad
 R(L)=R_X(L)+R_Y(L).
\]
Then $0<D_F<\infty$, $R(L)>0$ and
\[
 \frac{\Gamma_X^2}{D_X}+\frac{\Gamma_Y^2}{D_Y}\le B(L)-R(L)<B(L), \tag{4}
\]
\[
 t\Gamma_X+\Gamma_Y\le
 \sqrt{(B(L)-R(L))(t^2D_X+D_Y)}
 <\sqrt{B(L)(t^2D_X+D_Y)}\qquad(t>0). \tag{5}
\]
These use the same pair of physical currents for every admissible choice.

## proof

For a complex Sobolev entry $F$ the identity
$|\nabla F|^2=|\nabla |F||^2+|j_F|^2/|F|^2$ holds almost everywhere by real two-dimensional orthogonal decomposition at nonzero values and the zero-set gradient rule for the two real components. Also $|\nabla A_0|^2\le\sum_j|\nabla |Z_j||^2$ by the norm inequality. Thus $C_0\ge0$ and (2) gives
\[
 \mathcal E_X(L)+\mathcal E_Y(L)\le B(L),\qquad
 \mathcal E_F(L)=\int_\Omega L^2|j_F|^2/|F|^2\,dV .
\]
All these terms are finite by the bounded gradients and (1). The divergence identity gives $\int_\Omega j_F\cdot\nabla\sigma_F\,dV=\Gamma_F$, so Cauchy and (3) give $D_F>0$.

First replace $\sigma_F$ by $\sigma=\min(1,\max(0,\sigma_F))$. This preserves the flux integral and decreases or preserves the cost, now called $D'$. It suffices to prove the result with $D'$ since $0<D'\le D_F$. With $c=\Gamma_F/D'>0$, put
\[
 E=\frac{L}{|F|}j_F-c\frac{|F|}{L}\nabla\sigma.
\]
Use zero for the first term on $F=0$ and ignore the null set where $L$ is zero. Expanding the square yields $\int_\Omega|E|^2dV=\mathcal E_F(L)-\Gamma_F^2/D'$. On almost every inward segment,
\[
 \int_0^{r_F}\nabla\sigma(x)\cdot\nu_B(y)\,dr
 =1-\sigma(y-r_F\nu_B(y))\ge0,
\]
by the Lipschitz chain rule and the normal coordinates. Consequently, with $M(y)=\int_0^{r_F}L(x)^2/|F(x)|^2\,dr$,
\[
 \int_0^{r_F}\frac{L(x)}{|F(x)|}E(x)\cdot\nu_B(y)\,dr
 \le-\kappa_F M(y).
\]
By Fubini $M(y)$ is finite and positive almost everywhere. Cauchy now gives
$\int_0^{r_F}|E|^2 J\,dr\ge\kappa_F^2 J_F M(y)$.
Integration over the patch proves
$\Gamma_F^2/D_F+R_F(L)\le\mathcal E_F(L)$.
Summing proves (4), and two-dimensional Cauchy applied to $(\Gamma_X/\sqrt{D_X},\Gamma_Y/\sqrt{D_Y})$ and $(t\sqrt{D_X},\sqrt{D_Y})$ proves (5).

If $\sigma_F$ is constant in wall collars, strictness in the simpler uncorrected estimate also follows because equality would require $j_F=0$ almost everywhere in a collar where $L>0$ almost everywhere. Each sufficiently close full parallel surface carries the same nonzero flux by divergence. The displayed subtraction works for all admissible tests and remains positive upon optimization over $\sigma_F$ with $L$ fixed. A varying sequence of $L$ need not preserve this strict margin. For instance a legal choice of positive weight is
\[
 L=\sqrt{l(h)^2+\epsilon_0^2(v_1/A_0)^2},\quad \epsilon_0>0,\quad l(0)=0
\]
with Lipschitz $l$. It has the required trace, is bounded below on each compact interior set, and gives finite cost for tests constant near the walls. Single sign truncations alone are excluded from these denominators.

# Lemma 5. Pooling the inequalities and a rank-one comparison

## statement

Choose a finite family of positive weights $L_i$ as in Lemma 4 for the same field and any $\eta_i>0$. For $a_i>0$ set
\[
 \Lambda^2=\sum_i a_i L_i^2,\qquad
 \mathcal B=\sum_i a_i(B_i(L_i)-R(L_i)).
\]
Here $B_i$ uses the corresponding $\eta_i$ and the tubes in $R$ are common. Then (4) and the first inequality of (5) hold with costs evaluated at $\Lambda$ and with $\mathcal B$ replacing $B(L)-R(L)$.

In particular, suppose the same amplitude satisfies the rank-one conditions of frozen review-rank, Lemma 1. Use $|\alpha|=1$, $f=2i\bar\alpha H/k$, $H(-\mu)=\bar H(\mu)$, and
\[
 W(\rho,z)=\cos(kz+\arg\alpha)-
 \int_{-1}^1 H(\mu)J_0(k\rho\sqrt{1-\mu^2})e^{ik\mu z}\,d\mu
\]
on real points, with $W$ zero on both walls. Let $(\rho_j,z_j)$ be any open wall radius extremum. Set $\theta_j=kz_j+\arg\alpha$, $I_n=\int_{-1}^1\mu^n J_0^2(k\rho_j\sqrt{1-\mu^2})d\mu$, and
\[
 S_j=\cos^2\theta_j/I_0+\sin^2\theta_j/I_2,\qquad P_j=\sin^2\theta_j/I_0.
\]
For $D_X,D_Y$ evaluated at $\Lambda$ one necessarily has
\[
 \left(\frac{8\pi}{k}\right)^2
 \min_{P_j\le p_0\le S_j}
 \left\{\frac{(S_j+p_0)^2}{D_X}+\frac{(S_j-p_0)^2}{D_Y}\right\}
 \le\mathcal B . \tag{6}
\]
All these tests use the same $\alpha$.

## proof

The current integrals $\mathcal E_F$ and the corrections $R_F$ are linear in the squared weight. Thus the original proofs with $\Lambda$ give
$\sum_F \Gamma_F^2/D_F(\Lambda,\sigma_F)\le
 \sum_F(\mathcal E_F(\Lambda)-R_F(\Lambda))\le\mathcal B$.
The norm of a finite vector of $H^1_0$ functions is in $H^1_0$, so $\Lambda$ is admissible with any fixed $\eta$. As before, one uses finite costs. No independent choices of the currents are made.

Write $N=\int |H|^2$, $P_0=\int\mu^2 |H|^2$, with integrals on $[-1,1]$. By (3) and even intensity, $\Gamma_X=(8\pi/k)(N+P_0)$ and $\Gamma_Y=(8\pi/k)(N-P_0)$. At the radius extremum $\partial_z$ is tangent, so $W=W_z=0$. Put $K=J_0(k\rho_j\sqrt{1-\mu^2})e^{ik\mu z_j}$. The equations are
$\int HK=\cos\theta_j$ and $\int H i\mu K=-\sin\theta_j$.
The conjugated test kernels are orthogonal by oddness, with strictly positive squared norms $I_0,I_2$ since $J_0(0)=1$. Projection gives $N\ge S_j$, and testing $\mu H$ against $iK$ gives $P_0\ge P_j$. Also $P_j\le S_j$ and $P_0\le N$. For fixed $P_0$ the objective with $N$ in place of $S_j$ increases with $N\ge P_0$. If $P_0>S_j$ the value at $N=P_0$ is at least the value with both entries $S_j$. Otherwise take $N=S_j$ in the lower bound. The pooled estimate proves (6). This argument compares independent angular rows with the shell budget. Once true alignment and the two flux identities are already imposed with this very $H$, the row bound follows automatically.

# Theorem. Necessary spectral and physical inequalities on one axial doublet

## statement
Under all hypotheses of Lemma 1, for either real rank and without a restriction on folds, the sign sets and trace tests of Lemma 1 obey (1), (1a), (2) and (2a). The flux pair is (3) and every admissible choice of weights and flux tests in Lemmas 4 and 5 satisfies the strengthened joint bounds (4) and (5) and their pooled versions. With the additional rank-one representation of Lemma 5, (6) is necessary at every indicated point. These are conditional tests, with no assertion of a universal violation.

## proof
Apply Lemmas 1 and 2 to the common field. In particular (2a) rules out two nonpositive energies even when the tests use different normalizations. Lemma 3 identifies both fluxes for the prescribed single incident wave. Lemmas 4 and 5 use the same currents and prove all the remaining conclusions. The sign and spectral identities alone require no outgoing comparison. The proof of the joint upper bounds uses conservation and positive totals, hence also works with the corresponding positive wall totals for shell data satisfying the stated local and spectral hypotheses. Identifying those totals with the pure outgoing moments, then imposing the rank-one angular rows, is a separate physical step.


Use AGENTS.md to verify the above proof for the statement.