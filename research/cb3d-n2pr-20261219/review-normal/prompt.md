Run_id: 20261219T035747Z_aef3534885d2. Statement: In the single-body setting of Lemma 1, write $\Pi_p$ for complex Hermitian projection onto $\mathbb Cp|_\Gamma$, $R=(I-\Pi_p)S$ and use the real quadratic form on $X$
\[
 Z[h]=\|Hh\|^2+k^2\|Rh\|^2.
\]
Its real operator is identity plus compact. Its real kernel has dimension one if some $\Re(\alpha U_D)$, $|\alpha|=1$, extends to an entire real Helmholtz solution, and zero otherwise. This is equivalent in the nonzero case to $\alpha f_D(\omega)=-\overline{\alpha f_D(-\omega)}$ for some such phase, with outgoing coefficient $f_D$ in front of $e^{ikr}/r$.

For two nested bodies as in Lemma 2 assume only that both walls are zero walls of the same $W=\Re(\alpha_0p)+H_\chi$, a real wave with $|\alpha_0|=1$ and real-analytic angular density $\chi$ in $H_\chi(x)=\int_{S^2}e^{ik\omega\cdot x}\chi(\omega)d\omega$. Then both real kernels are nonzero iff the full complex far fields match **with** $\Re(\alpha_0 U_D)=W$ on both exteriors. Use as a frozen theorem R430, the uniqueness up to scalar on one complete wall of the line of two antipodal atoms plus real-analytic diffuse density vanishing there. For calibrated doublets of Lemma 2, a match alone suffices for this condition with $\alpha_0=\alpha$. The eliminations of Lemma 3 on either wall thus exclude such a match regardless of shortness.. Proof:
# Lemma 1. Boundary operators on the full surface

## statement
Let $D$ be a bounded connected open sound-soft body with compact smooth connected embedded one-sided boundary $\Gamma$, connected exterior, rotational about the z-axis and meeting it. Fix $k>0$, $p=e^{ikz}$. Use the exterior Dirichlet total $U_D=p+u_D^s$ with outgoing correction $u_D^s$, $q=\partial_\nu U_D$, where $\nu$ points out of the material, $b=\nu_z$. Use $S=C+iJ$ for the layer and its trace with kernel $e^{ik|x-y|}/(4\pi |x-y|)$ split into real and imaginary kernels. Use $K_C^*,K_J^*$ for their observation-normal kernels on the wall, not conjugating any parameter. Set
\[
 T=2(K_C^*+kbJ),\qquad L=2(K_J^*-kbC),\qquad H=I+T.
\]
On the real axial space $X=L^2_{\rm ax}(\Gamma,dS;\mathbb R)$ the traces $C,J$ and $T,L$ are compact. On complexification $(H+iL)q=0$. If one adds an entire axial incident wave $G$, the corresponding right hand side is $2(\partial_\nu-ikb)G$.

## proof
Work before rotational restriction. In smooth local graphs the surface measure of balls of radius $h$ is $O(h^2)$ uniformly for small $h$ and $|\nu(x)\cdot(x-y)|=O(|x-y|^2)$. Compact embeddedness gives a uniform cutoff. Thus the four integral kernels are bounded by a constant times $1/|x-y|$. The norm of the part at distances below $h$ is $O(h)$ by dyadic summation and the two-sided Schur test in $L^2(dS)$. Smooth cutoffs away from zero give compact approximants. No square integrability of the singular kernel is needed. Rotation commutes with these operators, and on invariant functions the full measure is $2\pi\rho\,dl$ in meridian arclength, or $|\Gamma|\,dt$ in normalized cumulative area. This uses neither graphical height nor a divided normal at a pole. The quotient is an interval by the connected one-dimensional manifold description, with half-interval charts at the horizontal pole tangencies.

The standard smooth-surface single-layer jump formula gives
$\partial_\nu^\mp C=\pm I/2+K_C^*$ (upper signs for interior), $\partial_\nu J=K_J^*$. The sign follows also from $(\Delta+k^2)S h=-h\,dS$ and continuity, with average derivative the normal kernel. The sine kernel is smooth through the diagonal. These formulas extend from smooth densities by the standard trace and layer bounds, including $S:L^2\to H^1(\Gamma)$ and local $H^1$ up to the wall on either side. Exterior zero extension gives $U_D^0=p-Sq$ by the distributional equation and uniqueness for an entire outgoing solution. Hence $Sq=p$ inside. Apply $2(\partial_\nu^- -ikb)$ to obtain the result. The multiplier is on the observation side. For instance an added $-e_z$ plane produces $-4ikb e^{-ikz}$, nonzero near a pole. Smooth angular averages sufficiently close to this plane also give nonzero output by local $C^1$ approximation. The equation with zero right hand side has a nonzero physical solution for every such single wall by Cauchy uniqueness and the incident asymptotics.

# Lemma 2. The calibrated pair and the Neumann remainder

## statement
Take two such bodies $\bar A\subset B$ with common axis. Let $V$ be the full real axial Dirichlet eigenspace at $k^2$ on the shell, of dimension two. Write $\gamma_D$ for shell differentiation in the material outward direction. Assume
\[
 g_\xi=-\frac1{4\pi}\int_{\partial D}e^{-ik\omega\cdot y}\gamma_D\xi(y)\,dS_y
\]
has real rank one on $V$. Let $(W,v)$ be a real basis with $g_W=0$ and assume the calibration
\[
 W=P+\beta J_Ds_D^0,\quad P+iQ=\alpha p,\quad
 |\alpha|=1,\quad \beta\in\mathbb R\setminus\{0\},\quad
 r_D=\gamma_DW,\quad s_D^0=\gamma_Dv
\]
in the shell. Extend $W$ by this formula. Put $E=Q-\beta C_Bs_B^0$ in $B$. For any real $\gamma$, set $s_\gamma=\beta s_D^0+\gamma r_D$ at either wall. Then
\[
 Tr_D=r_D,\quad Lr_D=0,\quad
 Hs_\gamma=-2\partial_\nu^-(E-\gamma W),\quad
 Ls_\gamma-2r_D=2kb(E-\gamma W)|_{\partial D}.
\]
The last two left sides vanish together on even one material iff $E=\gamma W$ throughout $B$. Existence of such a $\gamma$ is equivalent to a match of complete complex far fields. In that case $\alpha q_D=r_D+i s_\gamma$ for the same $\gamma$ at both walls.

## proof
Shell Green representation gives $\xi^0=S_B\gamma_B\xi-S_A\gamma_A\xi$ by the distributional jumps and outgoing uniqueness, where the extension is zero on both complementary regions. Thus $g_\xi$ is common, as is $J_D\gamma_D\xi$ by the plane average for the sine kernel. In $A$ the formula for $E$ can therefore also use A. The real entire solution $W$ has zero traces and $S_Dr_D=W$ inside $D$, zero outside by interior Green representation. So $J_Dr_D=0$ everywhere. This also holds with any real interior Dirichlet mode and its normal trace, giving $Tn=n$, $Ln=0$ for every such trace $n$ by the jumps, since the interior normal derivative is $n$ and the trace of the layer is zero.

Inside $D$, $Cs_\gamma=Q-(E-\gamma W)$ and $Js_\gamma=W-P$. Now use $\partial_\nu P=-kbQ$, $\partial_\nu Q=kbP$ and $W=0$ on the wall in the two normal formulas. This gives the claimed signs. The first vanishing condition for $s_\gamma$ alone leaves a homogeneous Neumann solution at frequency $k$. Both give zero Cauchy data near a pole since $b\ne0$ there, hence zero by local zero extension and continuation throughout connected $B$. In particular at a match $Ts_\gamma=-s_\gamma$, $Ls_\gamma=2r_D$, while $H(\beta s_D^0)=-2\gamma r_D$.

For clarity, equality of the exterior fields outside $B$ follows from a match by Rellich and continuation. The restriction $u=U_A$ to the shell then has real components forming a basis, since dependence continues to the exterior of A and contradicts the incident sinusoid along the far axis. Thus for a unit $\alpha'$ one has $\alpha'u=cW+i(av+b'W)$ with real $ca\ne0$. Shell and exterior normal derivatives agree also on B by smooth continuation from A. Using the A representation in the shell gives $cW=\Re(\alpha'p)+aJ_As_A^0$ there and hence everywhere. Comparison at distant axis points gives $\alpha'=c\alpha$. Also $J_As_A^0$ is nontrivial since $g_v\ne0$ and the Herglotz transform is injective by Fourier uniqueness. So $a=c\beta$. The B representation inside gives $E=(b'/c)W$. Conversely for $E=\gamma W$ take $\xi=W+i(\beta v+\gamma W)$. Inside B, $S_B\gamma_B\xi=\alpha p$. Shell representation then gives $S_A\gamma_A\xi=\alpha p$ in A and the two layers coincide outside B. Continuity and exterior uniqueness give the physical totals $p-\bar\alpha S_D\gamma_D\xi$ in the respective exteriors, proving the claim.

# Lemma 3. Finite reduction

## statement
Let $\Pi$ project orthogonally onto the full real axial interior Dirichlet normal image $N$. Projection by $I-\Pi$ is an isomorphism from $\ker H$ onto $\ker(I+T_0)$, $T_0=(I-\Pi)T|_{N^\perp}$. These kernels are finite dimensional. For finite dimensional orthogonal projections $P_n\to I$ strongly and $Q_n=I-P_n$, $\delta_n=\|Q_nTQ_n\|\to0$. When $\delta_n<1$, the strict inequality
\[
 s_{\min}(P_n H P_n|_{\operatorname{ran}P_n})>
 \|P_nTQ_n\|\|Q_nTP_n\|/(1-\delta_n)
\]
implies invertibility of $H$.

## proof
The normal image is finite dimensional by the compact Dirichlet resolvent. By the interior calculation, $H|_N=2I$. A projected solution $h$ lifts uniquely to $h-\Pi Th/2$. Finite nullity follows from compactness. Compactness gives uniform convergence of $Q_n$ to zero on the image of the unit ball under $T$ and its Hilbert adjoint. One may use orthogonalized polynomials in $t$. In the block matrix the high block is invertible with norm of its inverse at most $1/(1-\delta_n)$ by the Neumann series. Eliminating it subtracts from the low block an operator of norm bounded by the right side. This proves the test without a symmetry assumption.

# Theorem. Single-wall characterization and simultaneous test

## statement
In the single-body setting of Lemma 1, write $\Pi_p$ for complex Hermitian projection onto $\mathbb Cp|_\Gamma$, $R=(I-\Pi_p)S$ and use the real quadratic form on $X$
\[
 Z[h]=\|Hh\|^2+k^2\|Rh\|^2.
\]
Its real operator is identity plus compact. Its real kernel has dimension one if some $\Re(\alpha U_D)$, $|\alpha|=1$, extends to an entire real Helmholtz solution, and zero otherwise. This is equivalent in the nonzero case to $\alpha f_D(\omega)=-\overline{\alpha f_D(-\omega)}$ for some such phase, with outgoing coefficient $f_D$ in front of $e^{ikr}/r$.

For two nested bodies as in Lemma 2 assume only that both walls are zero walls of the same $W=\Re(\alpha_0p)+H_\chi$, a real wave with $|\alpha_0|=1$ and real-analytic angular density $\chi$ in $H_\chi(x)=\int_{S^2}e^{ik\omega\cdot x}\chi(\omega)d\omega$. Then both real kernels are nonzero iff the full complex far fields match **with** $\Re(\alpha_0 U_D)=W$ on both exteriors. Use as a frozen theorem R430, the uniqueness up to scalar on one complete wall of the line of two antipodal atoms plus real-analytic diffuse density vanishing there. For calibrated doublets of Lemma 2, a match alone suffices for this condition with $\alpha_0=\alpha$. The eliminations of Lemma 3 on either wall thus exclude such a match regardless of shortness.

## proof
Use real inner products, taking the real part in the complex target. The operator is $H^\dagger H+k^2R^\dagger R$ and has the asserted form by compactness. Suppose $h$ is a nonzero real vector with $Hh=0$, $Sh=cp$ on the wall. Then $Sh=c(p-U_D)$ in the exterior by uniqueness. Inside D the field $Ch-\Re(cp)$ has zero trace and zero normal derivative because $\partial_\nu^-Ch=-kbJh$ and $Jh=\Im(cp)$ on the wall. Thus $Ch=\Re(cp)$ inside by Cauchy uniqueness. If $c=0$, $Ch$ vanishes on both sides and the jump gives $h=0$. For $c\ne0$, $Jh-\Im(cp)$ is an entire real solution equal outside to $\Re(ic U_D)$, nontrivial by the incident sinusoid.

Conversely let $W_D=\Re(\alpha U_D)$ extend entirely and $\alpha q=r+is$. Then $S r=W_D$ in D and zero outside by interior representation, $Jr=0$. Since $S(r+i s)=\alpha p$ inside, $Cs=\Im(\alpha p)$ and $Js=W_D-\Re(\alpha p)$. Thus $Hs=0$ and $Ss=-i\alpha p$ on the wall. This gives a nonzero real vector in the kernel. The real-linear map $h\mapsto c$ is injective by the zero case. Two independent values of $c$ would give two independent entire quadratures and hence an entire extension of $U_D-p$, which is outgoing and therefore zero. This contradicts the boundary condition.

For the angular characterization, the real scattered quadrature has outgoing and incoming coefficients $\alpha f_D/2$ and $\overline{\alpha f_D}/2$. Entire regularity requires the outgoing coefficient to be minus the antipodal incoming coefficient, by projecting onto spherical harmonics and using the outgoing/incoming ratio $(-1)^{l+1}$ of $j_l(kr)$. Conversely this relation gives precisely the two coefficients of $H_{ik\alpha f_D/(4\pi)}$ by the plane integral asymptotics. The difference vanishes outside a large ball by the radial expansion with both coefficients zero, hence throughout the exterior. The angular density is real analytic by the compact wall representation. This argument is the single-column test of frozen R413.

Now each exceptional quadrature for a wall shared with $W$ lies in the same line by R430. The hypotheses are exactly two nonzero antipodal atoms and real-analytic density on a complete bounded body's wall. By Fourier uniqueness the $+e_z,-e_z$ atom coefficients are proportional separately. Real-valuedness and unit phases make the factor a sign. Thus $\Re(\alpha_0 U_D)=W$ for both bodies. Their difference after multiplying by $\alpha_0$ has zero real part outside B and is outgoing. A real-valued outgoing solution is zero by the radiation condition and Rellich (apply this to the imaginary part after factoring out $i$). This proves the match. The reverse with the stated quadrature follows directly. For Lemma 2 the common entire $W$ has the required density by the plane average for $J$, and the matching representation gives the quadrature on the shell and by continuation. No common-wave conclusion is made from two arbitrary exceptional phases.


Use AGENTS.md to verify the above proof for the statement.