# NKT48-6. Both ordered layer forms on the incident-null rigid-motion sector

Keep a fixed pure physical matching pair and all conventions of NKT48-5. For an orientation-preserving rigid motion $g(x)=Rx+b$ let $g_* f(x)=f(g^{-1}x)$ with the usual pushforward for measures, and take motions with
\[
      \max_{x\in\Gamma_A\cup\Gamma_B}|gx-x|\le\epsilon .
\]
This condition includes all translations in NKT48-5 and permits rotations. Allow independent finite complex movement measures $\mu_D$ for the two banks. Put
\[
 \widetilde Q_D=\int g_*Q_D\,d\mu_D(g),\quad
 V_D=\Phi^+*\widetilde Q_D,\quad
       \Phi^+(x)=e^{ik|x|}/(4\pi|x|),\quad
 \widetilde p_D=\int e^{ik(Rd)\cdot(x-b)}\,d\mu_D(g).
\]
Only the case $\widetilde p_D\equiv0$ on both banks is asserted below. This is exact complete incident annihilation, not a condition on a finite moment. Write $a_D$ for the displaced **scattered** amplitude of each movement combination; thus $V_D$ has far amplitude $-a_D$. For $D,E\in\{A,B\}$ define
$K_{DE}=\langle \widetilde Q_D,V_E\rangle$ conjugate-linear in the first entry, and let $C_D$ denote the open two-sided collar of width $\epsilon$ on either side of $\Gamma_D$.

There are uniform constants for all such movement measures and sufficiently small $\epsilon$ giving
\[
 \begin{split}
 K_{AB}&=0,\qquad K_{BA}=2ik\langle a_B,a_A\rangle_{S^2},\\
 \Re K_{DD}&\ge (1-C\epsilon)\|\nabla V_D\|_{C_D}^2,\qquad
       \Im K_{DD}=k\|a_D\|_{S^2}^2\le C\epsilon\|\nabla V_D\|_{C_D}^2. \tag{1}
 \end{split}
\]
Consequently the real part of the joint free-outgoing pairing on the sum or difference of the two loads is bounded below by
$(1-C'\epsilon)\sum_D\|\nabla V_D\|_{C_D}^2$.
No signed pressure self-pairing or matching low spectral term has been discarded.

## 1. Layer support and outgoing bounds

For each original body the exact layer $V_D^0=\Phi^+*Q_D$ is $p$ in $D$ and $-s_D$ outside, where $s_D$ is its true scattered wave. Indeed the piecewise function is continuous, the outside-minus-inside derivative jump is $-q_D$ and the actual exterior branch is outgoing. By the distributional equation and whole-space outgoing uniqueness it is the layer asserted. In the matched case $V_B^0-V_A^0=u$ including the zero extensions. Each moved layer therefore vanishes after summation on the core of $D$ at distance $>\epsilon$ from its wall. To check this geometric assertion, the motion bound holds on the whole convex hull by convexity of the norm of its affine displacement, and $|g^{-1}x-x|=|gx-x|$. For exterior points farther than $\epsilon$, membership in a moved body is impossible since the displacement bound holds on its entire material. Thus $V_D$ is zero inside the core and is outgoing Helmholtz beyond the outer parallel face. The integrated fields belong to local $H^1$, by integrating the uniformly locally bounded rigid translates of the two original continuous piecewise smooth fields. All pairings are valid as $H^{-1},H^1$ pairings locally.

We record the needed uniform outer estimate. For the outward parallel surface $\Gamma_{D,+\epsilon}$ and its outgoing exterior solution $r$ with trace $v$, on every fixed bounded exterior portion up to that surface
\[
     \|r\|_{L^2}+\|r_\infty\|_2\le C\|v\|_{L^2(\Gamma_{D,+\epsilon})},
       \qquad \Re\int_{\Gamma_{D,+\epsilon}}\bar v\,\partial_n r
                       \le C\|v\|_{L^2(\Gamma_{D,+\epsilon})}^2 .     \tag{2}
\]
Here $n$ points from the enlarged material to the exterior, and the signs are important. One proof uses transposition of the Dirichlet volume problem on a fixed containing ball with the exact outgoing boundary operator on its sphere. The zero-Dirichlet solution with an $L^2$ volume load has a uniform $H^1$ bound for this family. For detail, at $\epsilon=0$ the form on the truncated exterior is Fredholm by the outgoing sphere operator and compactness of the volume embedding; its real part differs from a coercive form by a bounded mass term. The spherical multiplier at degree $l$ is $k(h_l^{(1)})'(kR)/h_l^{(1)}(kR)$, with nonpositive real part by the decreasing positive polynomial formula for $|h_l^{(1)}|^2$ in NAB32-5, order at most $C(1+l)$ by the same derivative formula and the Hankel Wronskian. Uniqueness follows from radiation, Rellich and connectedness; the adjoint has the conjugate incoming condition. A smooth collar diffeomorphism taking the fixed wall to the parallel one is identity near the sphere and changes the forms by $O(\epsilon)$ in bounded form norm. The inverse is therefore uniformly bounded for both signs. Local $H^2$ regularity at the smooth Dirichlet wall for the adjoint volume problem gives an $L^2$ conormal bound by the load norm, uniform in these charts. Green duality against that solution proves the first volume bound in (2). Use a larger outer sphere if needed and interior estimates on a buffered fixed sphere, followed by Green representation, to bound the far amplitude. Finally the real energy formula for $r$ between the moving wall and that sphere gives the last inequality in (2) by the bounded mass and outer flux, subtracting the nonnegative gradient term. This works also for $H^{1/2}$ boundary data by density.

The zero inner face gives by normal integration
\[
 \|V_D\|_{C_D}^2\le C\epsilon^2\|\nabla V_D\|_{C_D}^2,\qquad
 \|V_D\|_{\Gamma_{D,+\epsilon}}^2\le C\epsilon\|\nabla V_D\|_{C_D}^2.
\]
Integration by parts takes $\Re K_{DD}$ to the collar energy minus the real exterior conormal form on the outer face. Apply (2) to prove the lower bound in (1). The estimates remain valid when the source has support at either exact parallel face, by taking slightly larger parallel offsets followed by a limit. The imaginary part is the far flux with the displayed positive sign by the convention conjugating the load. This proves the diagonal statements.

## 2. Both orderings and sharpness for the first translated response

The support of $\widetilde Q_A$ lies in the zero core of the outer summed layer, so $K_{AB}=0$. The full polarization of the imaginary part gives
$K_{BA}-\overline{K_{AB}}=2ik\langle a_B,a_A\rangle$.
Cauchy–Schwarz and the two diagonal inequalities prove the joint assertion. The reverse-order term is controlled even though it is not generally zero.

In particular take a **single** common movement measure $\mu$ and $w=\int g_*u\,d\mu=V_B-V_A$. It has compact support. Then
\[
       \mathcal E(w,w)\ge(1-C\epsilon)\sum_D\|\nabla V_D\|_{C_D}^2,\qquad
                \|w\|^2\le C\epsilon\|\nabla w\|^2 .                 \tag{3}
\]
The first inequality follows from the preceding load identity; the second follows by (2) and the collar bounds on a common fixed ball. In fact this part needs only that both incident fields vanish after displacement and that each original exterior is genuine. For a mixed input use the entire displaced incidence in place of $\widetilde p_D$ before applying it. 

For a prescribed nonzero vector $a_0\in\mathbb C^3$ require that the entire outgoing amplitude in this combination of the pure experiment be exactly
\[
                 ik(d-\theta)\cdot a_0\,a(\theta).
\]
The best gradient norm squared of $w$ under these two conditions still satisfies
\[
                 \lim_{\epsilon\downarrow0}\epsilon\inf\|\nabla w\|^2
                                   =T(a_0) .                        \tag{4}
\]
Indeed on the trimmed central shell $w=-V_A$ and by the prescribed amplitude and exterior uniqueness this equals the actual outgoing derivative
$L_{a_0}U_A$ there. The identity holds in the connected enlarged-inner exterior, the latter being the original one with a small parallel shift. At the inside face of each bank its trace thus tends to $-a_0\cdot n_D\,q_D$ by physical smoothness. It vanishes at the nonshell face. Normal Cauchy–Schwarz across the two collars gives the lower bound (1) of NKT48-2, now scaled by $\epsilon$. The translation-only construction NKT48-5 gives the matching upper bound and satisfies both exact conditions as genuine finite measures. This proves (4), without a bound on the norms of the rotation coefficients.

The estimates close a positivity question raised by the two ordered interactions: after subtracting the **complete** free component the local Gram is strongly positive and the radiative reverse-order term is small. At a purported match the carrier remains. Translation alone always has its one negative direction and the self-cost in NKT48-3. Neither (1) nor (4) forces the carrier to be absent. For rotations the full incident annihilation is no longer a single scalar condition, and it cannot be imposed automatically on a laboratory-fixed smooth admixture.
