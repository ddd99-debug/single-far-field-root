# NQR49-2. Exact kernel of the divided operator at a prescribed-plane match

Assume for this calculation a genuine strict match and use the notation of NQR49-1. Both bodies are then coaxial, by rotating the actual common field and using Cauchy uniqueness on every patch of the outer wall. Everything below is axial. Let $E$ be the full eigenspace of the shell with two zero Dirichlet traces at $k^2$, $m=\dim E$. For an axial mode $u$ define
\[
 \ell(u)=\int_{\partial B}\bar p\,\partial_{\nu_B}u\,dS
        =\int_{\partial A}\bar p\,\partial_{\nu_A}u\,dS .
\]
Green's identity gives the equality with material normals, retaining the full surface measure $2\pi\rho\,ds$. The actual total $u_*=U_A(\delta)|_\Omega$ is in $E$ and $\ell(u_*)=h=-a(d)\ne0$. Thus $E_0=\ker\ell$ has dimension $m-1$ without any simplicity assumption.

Define $\mathcal M=\ker(S_B-S_A)$ on axial angular distributions, and put $J=L_B-L_A$ using (4). Then
\[
 \ker J=P\mathcal M,\qquad
 \ker J=\ker(L_B+L_A^*+L_A^*P^2L_B).                              \tag{1}
\]
In fact $P$ is surjective on distributions on the closed interval. For instance solve $Pg=f$ by $g(\varphi)=f((\varphi-\varphi(1))/(1-t))$ for a smooth test $\varphi$. Its kernel is precisely $\mathbb C\delta$, and $P$ is injective on the smooth outputs. Apply (2), (3), (4) and (5) of NQR49-1 to get (1). In contrast to an $L^2$ inversion, division here costs exactly one kernel dimension.

There is a canonical injection
\[
 \ker J\hookrightarrow E_0,\qquad
 Pg\longmapsto u(g)-\ell(u(g))u_*/h,\quad
 u(g)=U_A(g)|_\Omega,\quad g\in\mathcal M.                      \tag{2}
\]
Indeed for every matching $g$ the genuine outer total equals the inner total in $G_B$, by Rellich and continuation. Both Dirichlet traces of $u(g)$ vanish, and its $B$ conormal is precisely the actual one. The map $g\mapsto u(g)$ is injective: vanishing on the open shell gives the vanishing of $U_A(g)$ throughout $G_A$, and an entire outgoing incident wave must be zero, whence $g=0$ by Fourier injectivity. The only ambiguity of a preimage in (2) is addition of a multiple of $\delta$. This proves (2). In particular $\dim\ker J\le m-1$ with all distributional modes included.

The image can be specified directly with full conormals. For $u\in E_0$ let $I_u=S_B^+\partial_{\nu_B}u$ inside $B$, where here $S_B^+$ means the outgoing free single layer with kernel $e^{ik|x-y|}/(4\pi|x-y|)$. Then $u$ lies in (2) if and only if $I_u$ extends to an entire Herglotz distribution wave. Necessity follows by the physical layer representation of the corrected incident $g_0=g-\ell(u(g))\delta/h$. Conversely, the wave $I$ extending $I_u$ gives $I-S_B^+\partial_{\nu_B}u$ outside $B$, with zero trace and the specified outer normal derivative by the jump relation. Glue it to $u$ on the shell. Equality of both Cauchy data makes this a solution in $G_A$, outgoing after subtraction of $I$ and zero on $A$. It is the true total for the angular distribution of $I$ for both walls, with restriction $u$. Hence (2) applies. This uses neither a meridional primitive nor a presumed missing toroidal period.

The reversed incident supplies a nonzero divided vector even if the backscatter vanishes. With $Cg(\theta)=\overline{g(-\theta)}$, conjugating the total gives $\psi=C S_A\delta=C S_B\delta=\delta_{-d}-ic\,Ca$. Then $u(\psi)=\bar u_*$ and
\[
 P\psi=2\delta_{-d}-ic\,P Ca\in\ker J,\qquad
 P\psi\longmapsto \bar u_*-\ell(\bar u_*)u_*/h.
 \tag{3}
\]
It is nonzero by the opposite atom. Consequently $m\ge2$. For $m=2$ the entire distribution kernel of the divided operator is exactly this line. There is no purely smooth density in that kernel even though $L_D$ is smoothing. The outgoing layer of its image on the physical $B$ wall has zero forward amplitude by the defining functional of $E_0$.

The same $E_0$ also occurs directly for a modification of the bounded shell. Impose zero Dirichlet on $B$ and on $A$ impose the trace $\alpha p$ and conormal functional $\tau\alpha$ of NQR49-1 with the material normal $\nu_A$. At $k^2$ any eigenfunction of this problem must have $\alpha=0$. Use the real Green boundary form against $u_*$: only the term proportional to $\alpha\bar h$ can remain on $A$, so $\alpha=0$. The remaining equations give exactly $E_0$. This holds for every finite real $\tau$. For the original problem no chamber mode has been discarded. The missing one is the original $u_*$ in $E=\mathbb C u_*\oplus E_0$.

The quotient therefore removes one physical resonance direction. Iterating the same one-pole argument on (3) as though it were an uncorrected opposite atom would drop a smooth but nonzero physical contribution. The field $Ca$ is nonzero by the optical identity. Even if that smooth contribution separately matched, it would have to be accounted for by (2).
