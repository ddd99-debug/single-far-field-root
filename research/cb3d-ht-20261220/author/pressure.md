# Actual two-phase conormals under sharp real shape perturbations

Author calculation for the half-turn crossing problem. Not an independent verification. All frequencies in this note are normalized to $1$. The incident wave is $p=\exp(iz)$ with coefficient exactly one. We write $R(x,y,z)=(-x,-y,z)$.

## Scope

Take **any fixed** smooth toroidal graph pair satisfying the transversality and connectedness conditions of route A. Require the Dirichlet level $1$ of the connected difference chamber $Q$ to be exactly double. No localization of the chamber in a box, rigid symmetry besides the pairing by $R$, or prescribed arc on an exposed wall is used. Write $\Sigma$ for its connected open outer face, $H$ for its open inner face. Take $O=A\cup RA$ and $E$ the entire connected exterior of $O$. Orient $n$ across $\Sigma$ from $Q$ to $E$. Put $W_+=w\in E_Q+iE_Q$ and $W_-=U_O[p]$, with traces zero on $\Sigma$. Their derivatives in the same $n$ direction are $\alpha,\beta$. Define
\[
 \Delta=\alpha-\beta,\qquad S=\alpha+\beta,\qquad
 \eta=\Im(\bar S\,d_\Sigma\Delta),\qquad J_f=\Im(\bar f\,d_\Sigma f).
\]
Here $\Delta$ as a scalar denotes the pressure difference. We use $\Delta_{\rm eucl}$ and $\Delta_\Sigma$ for Laplacians. No smoothness assertion across the edges is needed.

The following estimates are tests of physical reverse control. Fix an arbitrary finite budget $B>0$. In any prescribed finite smooth neighborhood of the reference pair, one can choose a **fixed** sufficiently close exactly double pair with real analytic open $\Sigma$ and the same infinite wall jets at the two seams, with the following two properties.

* The **nonlinear**, unlinearized pressure distance from the actual $\beta$ to the whole complex span of the two conormals is strictly positive on a fixed relatively compact measurement patch. In fact even collinearity over $\mathbb R$ between $\beta$ and any nonzero combination on the full face is impossible. There is no prescribed-plane match. The positive-distance estimate persists in a sufficiently small smooth neighborhood, for the full spectral cluster of dimension two.
* With all coefficients, their first-order changes and ordinary real shape velocities of size at most $B$ as specified below, there is also strictly positive distance of the actual **affine** residual $\Delta+D\Delta$ to zero when tested on the open outer face. This second assertion concerns every pair of initial coefficients, not a particular choice of $w$. The underlying construction gives fixed compact measurement sets and lower bounds of order $Nt_N$, where $t_N=N^{-K}$ is the final geometric ripple and $K$ is any fixed sufficiently large integer. The size estimates are non-numerical. Their thresholds may depend on $B$ and the preceding geometry.

These points do not bound the cost of nonlinear corrections erasing the imposed perturbations. In particular no assertion for all unperturbed double rooms is made. The motivation is to test whether actual physical errors can always be paid for by a bounded real two-phase solve. A rank test on arbitrary target data would not answer this.

## Spectral and shape conventions

Fix a real orthonormal frame of the two-dimensional spectral cluster. In nearby rooms use the orthogonal projections of the fixed frame after unitary volume pullback and orthonormalization. The contours for the projected resolvent stay away from the two neighboring eigenvalues. Each velocity is represented by a smooth compactly supported ambient vector field $X$ commuting equivariantly with $R$, in a fixed large ball. Its flow acts simultaneously on both bodies. This permits arbitrary independently specified scalar normal displacements on interior disks of the two faces of $Q$, transported by $R$ to the other chamber. Velocities moving a seam are also allowed. An intrinsic pair of smooth normal velocities on two transverse walls, paired by $R$, can be extended to such an ambient velocity. Locally extend the two prescribed scalar values and solve the two independent normal equations pointwise, using a partition of unity and finally averaging by the group. Put $b=X\cdot n$ on $\Sigma$. We test all velocities tangent to the exactly double level, meaning that the full $2\times2$ first variation of the compressed matrix vanishes. Allow arbitrary first-order changes of the two complex coefficients of $w$. The sum of the $C^{20}$ norm of $X$, the norms of both coefficient vectors and their variations is at most $B$. The norm can be replaced by any fixed higher smooth norm.

For self-containment, on any disk compactly contained in $H$ the three real rows
\[
         -\int b_H\,(\partial_{n_Q}\psi_i)(\partial_{n_Q}\psi_j),
                         \qquad 1\le i\le j\le 2,
\]
where $b_H=X\cdot n_Q$, are independent. A real quadratic relation would put the conormal pair in a finite union of lines; on a subdisk where one is nonzero the ratio would be constant, contradicting boundary Cauchy uniqueness for a nonzero combination. The rows follow by differentiating zero trace and applying Green's formula to each differentiated eigenfunction in the fixed basis. Motions for these rows are supported away from the edges. Use three fixed such disk controls to restore the level exactly by the implicit function theorem after all outer perturbations. They do not change $O$.

Here are continuity facts used in the argument. A diffeomorphism sufficiently close to the identity in $C^1$ preserves invertibility on the fixed spectral contour: the pulled-back energy and mass forms are continuous in operator norm from $H^1_0$ to its dual, and the inverse is locally a Neumann series. Equivalently use the volume pullback above, controlling one additional derivative. The spectral projection obtained by integrating along the contour and the finite matrix in the chosen frame are continuously differentiable for $C^2$ shape variables. Bulk convergence is in $H^1$ and is smooth locally on open faces by boundary estimates on smaller disks. The exterior problem can be truncated with the exact exterior spherical outgoing Dirichlet-to-Neumann condition and unchanged incident load. The truncated operator is invertible by the usual exterior Dirichlet theorem and Fredholm alternative, also for the Lipschitz envelope. Pullback and the same inverse argument apply. Thus on converging shapes in $C^{22}$ and converging velocities in $C^{19}$ all fields, and their shape variations in the material coordinates, converge with at least 14 continuous derivatives on smaller interior disks, by the ordinary local Dirichlet estimates and Sobolev embedding. No such estimate is required at the edge.

The Eulerian variations $V_\pm$ are homogeneous Helmholtz fields on their own open sides, with
\[
   V_\pm=-bq_\pm,\quad q_+=\alpha,\quad q_-=\beta,\quad
   d_\pm=\partial_n V_\pm,\qquad
   P_\pm=q_\pm+d_\pm-H_s b q_\pm
\]
on the open face. Here $H_s=\operatorname{div}_\Sigma n$. The interior equation is homogeneous because the full compressed matrix has zero first variation. $V_-$ is outgoing, with no variation of the plane. The pressures are differentiated at normal graph coordinates, removing tangential transport. Normal rotation contributes zero to the first conormal variation because the original tangential gradients vanish. The remaining evaluation term uses $\partial_n^2 W_\pm=-H_s q_\pm$. Hence $P_+-P_-=\Delta+D\Delta$. Off resonance the derivatives of the cluster basis need a volume forcing and are not used for this formula.

## Local transfer and probes

Work in an interior patch with signed normal distance $s$ from a fixed smooth surface. The $+$ domain has $s<0$ and the $-$ domain has $s>0$. Write $D_\sigma$ for the local Dirichlet-to-$n$-derivative map on each side, obtained using a smooth small bounded auxiliary domain agreeing on the patch and imposing Dirichlet zero on the rest of its wall. Make its first Dirichlet eigenvalue larger than 1 by containment in a small ball. Use cutoffs away from the rim of the patch. The maps are real and symmetric in surface measure, with a minus sign relative to the usual outward orientation on the exterior side. Remote data and other solver choices contribute smooth local terms.

For a real smooth phase $\phi$, $k_0=|d_\Sigma\phi|>0$, $\xi=\nabla_\Sigma\phi/k_0$, $K_n=\mathrm{II}(\xi,\xi)$ in the convention $\mathrm{II}(u,v)=\langle D_u n,v\rangle$, and $L_\xi f=\nabla_\xi f+\frac12(\operatorname{div}_\Sigma\xi)f$, one has for compactly supported amplitudes
\[
 D_\sigma(fe^{iN\phi})=e^{iN\phi}
 \left[\sigma Nk_0f+\tfrac12(K_n-H_s)f-i\sigma L_\xi f+O(N^{-1})\right]. \tag{a}
\]
The amplitude $f$ may be complex, with the negative-frequency expansion obtained by reversing $\xi$. We spell out the elementary local argument. In the collar with metric $g_s$, the operator is
$\partial_s^2+H_s(s)\partial_s+\Delta_{g_s}+1$.
Put $z=Ns$, and use $e^{iN\phi+\sigma k_0 z}\sum_{\ell=0}^{J}N^{-\ell} f_\ell(y,z)$ with $f_0=f$, $f_\ell(y,0)=0$ for $\ell>0$, and a cutoff in $s$ equal to one near the patch. Each new coefficient is a polynomial in $z$ obtained by inverting $\partial_z^2+2\sigma k_0\partial_z$ on polynomials of zero prescribed boundary value. This means solving for its derivative as a polynomial, then integrating from zero. At the first step the source is
\[
 -\sigma k_0 H_s f-i(2\nabla\phi\cdot\nabla f+\Delta_\Sigma\phi f)
 -2zk_0^2K_n f-2i\sigma z\,\nabla\phi\cdot\nabla k_0\, f .
\]
The first derivative of the solution at zero is exactly the order-zero term in (a). Higher coefficients are smooth differential expressions with the same compact support. Truncating at $J$ gives equation error $O(N^{1-J})$ in $L^2$ and $O(N^{2-J})$ in $H^1$ by exponential decay and Taylor's formula with polynomial factors in $z$. Fixed-domain elliptic regularity controls the conormal errors in $L^2$ and $H^1$, respectively. Any desired finite number of higher estimates follows by taking more terms. For the first two orders with a uniformly bounded $C^{12}$ amplitude one may take $J=4$ (at most ten tangential derivatives from the operator and recursion, and one additional derivative for the $H^1$ estimate). In particular the $O(N^{-1})$ in (a) has $O(1)$ norm in $H^1$. For smooth amplitudes uniformly bounded to all orders the full expansions hold uniformly in every fixed order. They give rapid off-support decay by the same proof.

Thus the same-side comparison on a patch of $H$ with normal from $A$ toward $Q$ has order-one variation proportional to the current conormal difference, since both sides there are exterior relative to that normal. At $\Sigma$ the local shape derivative on each side is $-D_\sigma(b q_\sigma)-H_s b q_\sigma$ modulo remote and smooth terms, giving jump symbol $-|\xi'|S b$ at covector $\xi'$. These statements follow by subtracting the auxiliary Dirichlet solution from the Eulerian variation. This argument includes any fixed finite-dimensional retuning and actual remote $R$-image movements, as long as the measured patch is separated from their support.

## Local formulas uniform under the actual pressure budget

Use a finite ripple $s=\delta_N=t_N h_N$ with $t_N=N^{-K}$ and $K\ge35$ fixed, larger if the initially prescribed smooth neighborhood requires it. In any fixed measurement disk let $h_N$ be a finite sum of $\chi\cos N\phi$ with nonstationary real phases and smooth amplitudes. Distinct phases are nonresonant on each tested disk, meaning the sum and difference have nonzero differentials. An additional error $o(t_N^2)$ in $C^{22}$ is harmless. In global constructions support cutoffs may approach the seam, but the same fixed local ripple formulas will hold eventually near every compact measurement set. All actual geometries converge in $C^{22}$ and all actual conormal and velocity data are pulled back by normal graph evaluation. Suppress $N$ in these data. Pass to subsequences on which the finite coefficients converge and $X$ converges at least in $C^{19}$.

On smaller disks there exist functions $Q_\sigma,Z_\sigma$ uniformly smooth to **all** orders, with $Q_\sigma$ converging in all fixed norms to the corresponding limiting $q_\sigma$, such that
\[
\begin{split}
 q_\sigma&=Q_\sigma-D_\sigma(\delta_N Q_\sigma)-H_s\delta_NQ_\sigma+e_\sigma,\\
 P_\sigma&=Q_\sigma+Z_\sigma-D_\sigma(bQ_\sigma)-H_s bQ_\sigma\\
 &\quad+\sum_{\chi,\phi}t_NNk_0\chi\big[
 \sigma(-P_\sigma+b K_n Q_\sigma)\cos N\phi
       +b(\nabla_\xi Q_\sigma)\sin N\phi\big]+o(t_NN)
\end{split} \tag{b}
\]
with the second remainder in $L^2$. Operators with inputs on a disk are cut off on a larger disk. Terms outside the smaller disk can be included in $Z_\sigma$. In the first line $e_\sigma$ is $O(t_N^2N^{10})$ in $C^1$, or one may use that bound in $H^2$ with an $L^\infty$ bound as well. The smooth items are local, not independent data substituted for the true incident field.

Here is a detailed justification. Extend the two actual fields in the missing normal strip if necessary using their normal Taylor polynomials through degree 6 at $s=\delta_N$. The equations hold with error bounded by $C|\delta_N|^5$ in this strip, using the bounded derivatives on both sides, also tangential derivatives of the jets by the chain rule. This can be seen by extending through degree 6 so every derivative through that order agrees at the moving graph, then expanding the equation through order four in $s$ there. For $H^2$ equation errors one can use the bound $C|\delta_N|^3$; the lower jets of the equation vanish, so there are no distributional jump terms. On the fixed half collar subtract the solution of this small forcing with zero boundary, using a cutoff farther from the observation disk. Subtract also the fixed $D_\sigma$ solution, meaning the field producing that conormal, for the actual trace at $s=0$ with a cutoff equal to one on a smaller disk. The remainder solves the homogeneous equation with zero trace there, and its conormal is uniformly smooth in every fixed norm on still smaller disks by boundary regularity and the uniform bulk bound. Use $Q_\sigma$ and $Z_\sigma$ for the two remainder conormals. The trace of $W_\sigma$ on the fixed surface tends to zero, hence the convergence of $Q_\sigma$.

Write $q=q_\sigma,d=d_\sigma,D=D_\sigma,\delta=\delta_N$. The trace and derivative at zero of $W_\sigma$ are $-\delta q$ and $q+H_s\delta q$ up to errors of order $O(t_N^2N^{10})$ through three tangential derivatives. The unit normal variation is $-\nabla_\Sigma\delta$ to first order, and $W_\sigma$ has zero moving Dirichlet value. Taylor errors and terms involving the difference between the moving and fixed curvature carry at least two displacement or gradient factors. Thus $q=Q_\sigma-D(\delta q)-H_s\delta q$ up to that error in $H^2$. Using the same computation first in $H^3$ with the unsimplified trace (one further tangential derivative available), $q-Q_\sigma=O(t_N N^4)$ in $H^3$. Replacing $\delta q$ by $\delta Q_\sigma$ therefore gives the first line of (b), using the $H^j\to H^{j-1}$ bound for the fixed local map for integer $j\ge1$. That bound follows, for example, by Dirichlet regularity and the trace theorem at the adjacent half-integer orders with input $H^{j\pm1/2}$ and interpolation, or by the boundary energy estimate at $j=1$ and tangent differentiation.

The trace of $V_\sigma$ on the fixed surface is $-bq-\delta d$ and its derivative there is
\[
 d-\nabla\delta\cdot\nabla(bq)
     -\delta[-H_s d+\Delta_\Sigma(bq)+bq]
\]
up to the same quadratic errors in the needed norms. This uses the normal rotation term even though the variation itself has nonzero boundary values. The moving mean curvature is $H_s-\Delta_\Sigma\delta-|\mathrm{II}|^2\delta$ to first order. With $Q=Q_\sigma$, inserting the two trace formulas into $P_\sigma$ leaves, in addition to the first four smooth or base terms of its line in (b), the following expression modulo $o(t_NN)$:
\[
 -D(\delta (Q+d))+D(bD(\delta Q))+D(bH_s\delta Q)
 +\nabla\delta\cdot\nabla(bQ)+bQ\Delta_\Sigma\delta+H_s bD(\delta Q).
\]
Here $O(t_N)$ terms are negligible, as are terms with at least two ripple factors and the finitely many differentiations used. For one summand of $\delta$, (a) gives
\[
  D(bD(\delta Q))=bD^2(\delta Q)-Q\nabla b\cdot\nabla\delta+O_{L^2}(t_N),\quad
 (D^2+\Delta_\Sigma)(\delta Q)
  =\sigma Nk_0(K_n-H_s)\delta Q+O_{L^2}(t_N).
\]
Indeed squaring the two leading expansion terms cancels the transport derivative from $\Delta_\Sigma$ because $L_\xi(k_0 f)+k_0 L_\xi f=2\nabla\phi\cdot\nabla f+(\Delta_\Sigma\phi) f$. The errors after one additional application use the $H^1$ bound following (a). This cancels the order-two term from curvature and the order-one terms with $\nabla b$. The remaining derivative of the amplitude is $-b\nabla\delta\cdot\nabla Q$. The in-phase coefficient is $\sigma(-Q-d+b(H_s+K_n)Q)$, as claimed. These computations use nested cutoff disks. Terms of a separated cutoff in $D$ are uniformly smooth locally for bounded input, and for the inner $D(\delta Q)$ they are rapidly decreasing on separated disks by (a).

## First, make the true pressure rows incompatible

On a fixed interior disk take a real double basis and let $f_1,f_2$ be their $n$-derivatives. Write $J_f=f_1 d_\Sigma f_2-f_2 d_\Sigma f_1$. Put $\alpha=a_1 f_1+a_2 f_2$ for arbitrary complex $a_1,a_2$. Three stages of actual small graph choices will give
\[
 \begin{array}{ll}
 {\rm (i)}& d_\Sigma\Re\beta\wedge d_\Sigma\Im\beta\ne0
                        \text{ somewhere on the disk},\\
 {\rm (ii)}& \Im(\bar\alpha\beta)\equiv0\text{ on the disk entails }a_1=a_2=0,\\
 {\rm (iii)}& uJ_f-vJ_\beta-d_\Sigma\Im(\bar\alpha\beta)\equiv0
                    \text{ on the disk entails }u=v=a_1=a_2=0
 \end{array} \tag{c}
\]
for independent real parameters $u,v$. In particular $\eta$ does not vanish identically for any $w$, since it is the last combination with $v=1,\ u=\Im(\bar a_1 a_2)$.

On **every** open disk the exterior pressure $\beta$ has no locally constant phase on any subdisk. Otherwise some real quadrature of $U_O$ would have zero Cauchy data there. Zero Cauchy continuation gives its vanishing to infinity, impossible for that quadrature of the unit plane with a decaying remainder. Thus $J_\beta$ is nonzero on a dense open set. The same argument using boundary uniqueness and the independence of the real eigenfunctions shows $J_f$ is nonzero on a dense open set.

Use outer ripples with compact support inside the open face, with genuine spectral compensation in $H$ as above. All comparisons below are on successively smaller fixed disks. Choose a phase whose differential is transverse to $J_\beta$ somewhere and a cutoff one there. The first line of (b) shows that the order $t_N N^2$ sine coefficient of $d_\Sigma\Re\beta\wedge d_\Sigma\Im\beta$ there is, up to sign, $k_0\chi\,d_\Sigma\phi\wedge J_\beta$. This forces (i) at all sufficiently large $N$. In detail test with a smooth compactly supported function times $\sin N\phi$ and divide by $t_N N^2$. The products made only of uniformly smooth $Q_\sigma$ terms tend to zero after testing by repeated integration by parts. Mixed products with one leading wave give half the stated coefficient in the limit by uniform convergence and oscillatory integration. Quadratic wave errors are negligible. These conventions for reading ripple coefficients apply in the rest of (c) as well.

Keep a disk with (i) and take two phases with independent gradients throughout the disk in a subsequent ripple, with cutoff one on its smaller central disk. Suppose (ii) fails along a sequence. Normalize $(a_1,a_2)$ to unit length and take a limit, so $\alpha=l\beta$ with $l$ real where $\beta\ne0$. In $\Im(\bar\alpha\beta)$ the $t_N N$ terms cancel identically, even before passage to the limit. The order $t_N$ sine coefficient from (a)–(b) is
\[
  \Im\left(-\overline{L_\xi(\chi\alpha)}\,\beta
                    +\bar\alpha L_\xi(\chi\beta)\right)
                =2\chi l J_\beta(\xi).
\]
Both directions must give zero, forcing $\alpha=0$ on a disk and contradicting Cauchy uniqueness. Thus (ii) holds for some finite choice and (i) persists by closeness.

Use two independent directions again, within a disk still satisfying (i). If (iii) fails along a sequence, normalize all six real coefficients jointly and take a limit. For a field $f$ on side $\sigma$ the order $t_N N^2$ quadrature in $J_f$ vanishes identically since it multiplies the imaginary part of a real multiple of $|f|^2$. Its order $t_N N$ cosine coefficient is
\[
         -\sigma k_0\chi\,\big[2J_f+\xi^\flat J_f(\xi)\big].
\]
For the double basis use $f=f_1+i f_2$. The differentiated mixed term in (iii) contributes
$-k_0\chi\,\xi^\flat C(\xi)$ with $C=\Im(\bar\beta d_\Sigma\alpha+\bar\alpha d_\Sigma\beta)$ by the sine formula in (ii) before the substitution $\alpha=l\beta$. Accordingly the two in-phase equations are
\[
     2D+\xi^\flat(D+C)(\xi)=0,\qquad D=uJ_f+vJ_\beta .
\]
Since the two covectors are linearly independent, this gives $D=C=0$. The original limiting relation and $D=0$ imply $-2vJ_\beta=d_\Sigma\Im(\bar\alpha\beta)$. Exterior differentiation forces $v=0$ by (i), since $d_\Sigma J_\beta=2d_\Sigma\Re\beta\wedge d_\Sigma\Im\beta$. Thus $u=0$ as well. The differential of the mixed imaginary part and $C$ now both vanish, yielding $\Im(\bar\alpha d_\Sigma\beta)=0$. By (i), $\alpha$ vanishes on an open disk, a contradiction. This proves (iii), retaining (ii) on its original disk by the positive minimum on its finite-dimensional unit sphere. No control velocity or pressure was replaced by an independently specified complex boundary data set in these steps.

## Affine pressure obstruction with ordinary real controls

After (c), make the whole connected open $\Sigma$ real analytic. Here and below a smooth periodic extension of the outer radial graph on the half strip exists by the original true-wall description. Apply the two-dimensional torus heat kernel to that extension for time $\epsilon\exp(-1/\sin^2\phi)$, evaluated pointwise after applying the constant-time operator. Inside the strip the Fourier series extends holomorphically locally since the complexified time has positive real part. At either endpoint flatness and smooth convergence in every fixed order follow by differentiating with respect to the time on the initial smooth function (the heat kernel has mass one and each time derivative applies a Laplacian). The correction is flat at both ends. Keep the other graph fixed, except for the compensating controls in $H$. The strictly positive gap persists by simple endpoint slopes. All open properties of (c) persist on the smaller fixed disks by continuity and finite-dimensional compactness. No analyticity on the seam itself is needed. The pressures and their derivatives on this connected face are real analytic by analytic elliptic boundary regularity for homogeneous Dirichlet data. One can also use the local argument in Lemma 2 of the fixed-geometry revision, in the frozen repository at 7321a5d2aca6ced62a99476d2f90f97a220bf9c5, review-comparisonv2: after analytic flattening, cutoff energy estimates for the tangential derivatives give $C_0 C^j j!$ bounds on each smaller patch from its original bulk $H^1$ norm. Differentiating the weak conormal and applying tangential Sobolev embedding yields the same factorial bounds there. The argument is local on each side.

Hence for every initial $w$ the set $\eta\ne0$ is open dense in this $\Sigma$. Also (ii) implies the actual, unlinearized complex pressure distance is positive, by compactness on the finite-dimensional unit sphere. Indeed any sequence $w$ with $\alpha\to\beta$ in $L^2$ on the fixed disk is bounded in coefficients by injectivity of the conormal map. The limiting $\beta$ cannot equal a combination by (ii) and its own nonvanishing on some subdisk. The same argument works for nearby clusters using the convergent real frames and pressures.

Use this analytic surface as a base and add one final ripple. Use the two coordinate phases $\theta,\phi$, interpreted modulo $2\pi$ for the integer-frequency oscillations. Take cutoff one on successively larger compact substrips exhausting the open face. For instance at step $j$ take a cutoff vanishing within $1/(2j)$ of both endpoints and equal to one at distances at least $1/j$ from them. Choose integer frequencies $N_j\to\infty$ sufficiently fast for all extensions and compensators to converge in $C^{22}$ and in the prescribed finite initial neighborhood. In particular for each $j$ one can take the normal graph with height $t_{N_j}(\cos N_j\theta+\cos N_j\phi)$ times that cutoff, convert to radial graphs by the implicit function theorem and retain the gap. The compensator on $H$ restores both levels. One may apply the same analytic smoothing with an arbitrarily small error $o(t_{N_j}^2)$ in $C^{22}$, restoring the spectrum once again. All local formulas above hold on each fixed open disk compactly inside the face for large $j$ with $\chi=1$.

We show there is a fixed compact substrip $L$ in the face and a constant $c>0$ such that for all sufficiently large $j$
\[
          \|P_+-P_-\|_{L^2(L)}\ \ge c\,N_jt_{N_j}                     \tag{d}
\]
for **all** allowed velocities, variations and coefficients with the prescribed bound. We measure by pullback, equivalently with comparable constants on the transported disk system. If false, exhausting by such substrips and taking subsequences gives velocities and coefficients converging as above for which the left side is $o(N_jt_{N_j})$ on every fixed compact patch. In particular in the limiting geometry the actual affine equations give $P_+=P_-=P$ on the entire open face.

We detail the dual test, since finite-rank or one-symbol reasoning alone does not imply (d). Take a small disk where $S\ne0$ in the limiting geometry. In (b) the jump of the base terms is uniformly smooth except for the following expression involving the actual scalar $b$:
\[
 T b=-D_+(b Q_+)+D_-(b Q_-)-H_s (Q_+-Q_-) b.
\]
Cut off the inputs on a larger patch, as in (b). Under the real $L^2$ pairing, the adjoint applied to a complex test $\ell$ is obtained by taking the real part of
\[
 -\overline{Q_+} D_+\ell+\overline{Q_-} D_-\ell-H_s(\overline{Q_+}-\overline{Q_-})\ell.
\]
For a real smooth test amplitude $\rho$ compactly supported on the disk, start with
$i(Q_++Q_-)\rho\cos N\phi$ or its sine version, taking either coordinate phase. Its adjoint has zero first-order term. To kill any residual scalar coefficients at powers $N^j$, starting at $j=0$, add at order $N^{j-1}$ the same two oscillations times the following amplitudes: their respective residual coefficients multiplied by
\[
          \frac{Q_++Q_-}{k_0|Q_++Q_-|^2}.
\]
This is legitimate by the uniform lower bound on the denominator on the disk. At each step all amplitudes remain compactly supported with all derivatives uniformly bounded by the local bounds on $Q_\sigma$. The recursion (a) through a fixed sufficiently large order makes the full adjoint $O(N^{-K-1})$ in $L^2$ on the input disk, including the separated part by the same collar proof. The tests have bounded $L^2$ norm and corrections of order $1/N$. Thus the entire first line of the jump of $P_\sigma$ in (b), including every allowed $b$, contributes $o(t_N N)$ by integration by parts and the adjoint estimate. No high derivatives of the actual $b$ are used for this cancellation.

Testing the second line of (b), the two phases separate, and the smooth real factor $K_n b S$ is killed by the perpendicular test. Dividing by $Nt_N$ and passing to the limit gives for the two directions
\[
   \Im(\bar S (P_++P_-))=0,\qquad
   b\,\Im(\bar S\nabla_\xi\Delta)=0 .
\]
The arbitrary real $\rho$ makes these pointwise equalities. The two gradients span, so $b\eta=0$ wherever $S\ne0$. By density this forces $b=0$ throughout $\Sigma$. The paired $R$-image velocity then also has zero normal component on $R\Sigma$. The limiting ambient field is tangent to both faces, and to their common edge by continuity. Its flow preserves the entire envelope and both faces. Indeed the smooth ambient ODE on each smooth sheet preserves tangency and uniqueness prevents crossing its edge. Consequently the Eulerian exterior variation is zero by uniqueness, so $P=\beta$.

The first equality now says that $\Im(\bar\alpha\beta)=0$ everywhere, which by (ii) forces $w=0$. But at $w=0$ its Eulerian derivative is just the linear combination from the coefficient variations, a true eigenfunction; $P_+=\beta$ would put $\beta$ in the conormal span, impossible. This proves (d) and completes the estimates.

## What the estimates use and leave unresolved

The two computed residual rows are those of a real Eulerian motion on a finite actual geometry with the full principal eigenspace, the true exterior pressure and the prescribed plane. Near-edge analysis is handled only through interior disks, a simultaneous exhaustion and the true global variational solutions. No claim that a separated transfer estimate controls touching faces uniformly is needed. The result gives a finite-amplitude, physical reverse test for bounded affine solves and an actual nonlinear exclusion on its stated pressure-separated neighborhoods. It is not an exclusion of an arbitrary unperturbed pair. The perturbation and its size can depend on the prior budget, and an unrestricted nonlinear motion could remove the imposed ripple. In particular this argument does not prove that a successful nonlinear family must follow an affine shape solve.
