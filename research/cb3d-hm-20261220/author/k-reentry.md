# True exterior of the material intersection and fixed tests of continuation

HM author contribution. Coordinates, matching sign and FF4 at unit wavenumber as in geometry.md and ports.md. Use the two-circle graph topology there, also with the changed graphs of window.md. Write $M(x,u)=(-x,u)$, $p=e^{iz}$ and $B=MA$. The open intersection $K=A\cap MA$ is a Lipschitz annular lens. It lies between the two graphs $f<x<-f$ where $f<0$. Its exterior $G_K$ is connected. In $x<0$ it equals $G_A$ there because $g>|f|$. It is partitioned into $E^-$ and $Q_-$ across the entire open face $\Sigma$. The other half is the reflection. In the plane outside $\bar K$ one can still go between the halves outside the larger circle, even on removing the closed disk $\bar I$. We use these geometric properties, transverse edges and the chamber trace bounds of ports.md. No other property of the positive chamber is needed in the following test.

## 1. The source equation in the real exterior of K

Let $Z_K$ and $Z=Z_O$ be the actual exterior totals for $p$. Both are even in $x$. Write $G_K[s]$ also for the outgoing solution of $-(\Delta+1)v=s$ in $G_K$ with homogeneous Dirichlet values on $K$. The argument using the outgoing sphere map in ports.md applies directly to compact loads continuous on $H^1$ tests zero at $K$, with the solution bounded in $H^1$ up to the obstacle on bounded truncations. This includes the $L^2$ sheet loads below, by zero extension across $K$ and the trace theorem on the sheets. We write $\delta_S$ for surface measure on $S$. Put
$$
 \begin{split}
 W_h&=Z_K+2G_K[h\delta_I],\\
 P_t&=G_K[t\delta_\Sigma+(t\circ M)\delta_{M\Sigma}],\\
 \mathcal Hh&=F_{W_h}-F_K,\qquad
 \mathcal Jt=F_{P_t},\qquad D=F_O-F_K .
 \end{split}                                                    \tag{K1}
$$
Here $F$ extracts the scattered or outgoing FF4 as appropriate. These depend on the true $K$, including its full boundary. The input $h$ on $I$ is an auxiliary load. The construction never adds a physical source in either original fluid.

Put $L=(1+C_-)/2$, a contraction by unitarity, and take any $\alpha\in L^2(I)$. Glue $Z$ in $E$ to $w_-(\alpha)$ in $Q_-$ and the reflection of that same field in $MQ_-$. The resulting even $V$ has trace zero on $\partial K$ and is locally $H^1$ up to that wall. Traces agree on both exposed faces and through $I$. For $-(\Delta+1)$ the weak load across a cut is the sum of the two outward derivatives, which at $\Sigma$ is $T\alpha-\beta$ and at $I$ is $2L\alpha$. These identities first hold on compact interior tests, also using Green's formula on the Lipschitz rooms. The Dirichlet parts on $K$ are killed by the test trace there. Density of interior tests in the zero-trace space gives the same equation up to the wall. There is no rim load. Hence
$$
 V=W_{L\alpha}+P_{T\alpha-\beta},\qquad
 D=\mathcal H L\alpha+\mathcal J(T\alpha-\beta),\qquad
 D=-\mathcal J\beta,\qquad \mathcal H L=-\mathcal J T .             \tag{K2}
$$
The last two identities use $\alpha=0$ and subtraction. In particular $W_{L\alpha}-Z=P_{\beta-T\alpha}$ throughout $E$.

There is a converse with no division by a mixed eigenvalue:
$$
              D\in\operatorname{ran}\mathcal H
        \quad\Longleftrightarrow\quad
              \beta\in\operatorname{ran}T.                           \tag{K3}
$$
Indeed if $D=\mathcal H h$, Rellich and continuation give $W_h=Z$ in $E$. So its restriction to $Q_-$ has zero values on $\Sigma$ and the $K$ wall, with outward derivative $h$ on $I$ by evenness. For a direct weak proof test the full equation by a mixed test in $Q_-$ extended evenly to $MQ_-$ and by zero elsewhere, then divide by two. Thus $\alpha=h-i W_h|_I$ gives this very restriction and $L\alpha=h$. The smooth interior equation across $\Sigma$ gives $T\alpha=\beta$ in the open face and hence in $L^2$. The forward construction gave the other direction. An actual mirror match still requires $C_+ C_-\alpha=\alpha$, with the genuine positive chamber and the actual input just found.

For completeness $\ker\mathcal J=T\ker L$. If $\mathcal Jt=0$, then $P_t=0$ in $E$. The same reflected weak test gives derivative zero on $I$, hence negative input $-iP_t|_I$ in $\ker L$. Its pressure is $t$ by the source equation. The opposite inclusion follows from (K2). This kernel is finite dimensional since $L$ differs from the identity by a compact trace map. Thus cancellation of $\mathcal J$ without the field argument in (K3) could lose modes.

## 2. Spherical duals for the full pressure test

Take $Y$ to be all even $L^2(S^2)$, even meaning reflection by $M$, with surface measure and inner products linear in the first variable. All statements restrict to $J$-even functions as well when that symmetry is retained. Bilinear outgoing reciprocity gives, for $q\in Y$,
$$
 \begin{split}
 \overline{\mathcal H^*q}&=2U_K[p_q]|_I,\qquad
 \overline{\mathcal J^*q}=2U_K[p_q]|_\Sigma,\\
 p_q(X)&=\int_{S^2}e^{-i\omega\cdot X}\overline{q(\omega)}\,d\omega .
 \end{split}                                                        \tag{K4}
$$
Here $U_K[\cdot]$ is the true total for a specified incident field, used only as a test. Indeed for outgoing $v=G_K[s]$ integrate against the total for $e^{-i\omega\cdot X}$. The source pairing equals the sphere integral of $v\partial_r U_K-U_K\partial_r v$, by weak Green and the two zero traces at $K$. Two outgoing parts give zero by the large-sphere limit. The remaining plane flux is exactly the FF4 of $v$, by applying the exterior free Green representation on that sphere and taking the far limit. This uses the sign for $-(\Delta+1)$ and the factor $1/(4\pi)$ in the fundamental solution. Reflection equates the two face contributions after integrating against $\bar q$.

The range of $\mathcal H$ is dense in $Y$. An annihilator would have $U_K[p_q]=0$ on $I$ and automatically zero normal derivative there by evenness. Hence the total vanishes everywhere in $G_K$. Then $p_q$ is entire and outgoing, so zero, and injectivity of the Fourier transform of a finite measure gives $q=0$. The map is injective as well. A zero output gives zero outgoing field by Rellich on the connected $G_K\setminus\bar I$, and then zero load by its equation. Both far maps are compact by their bounded local $H^1$ estimates followed by exterior sphere representation.

The spherical witnesses give actual whole-face witnesses in (5). Set $\psi=-\mathcal J^* q$. Then
$$
 \langle\beta,\psi\rangle=\langle D,q\rangle,\qquad
 T^*\psi=L^*\mathcal H^* q,\qquad
 \|T^*\psi\|\le\|\mathcal H^*q\|.                                   \tag{K5}
$$
These are comparisons in one direction. A small aperture trace is sufficient for a strong witness only when the numerator for the fixed physical $D$ is large relative to that trace. The proof of this fact on explicit geometries uses the next continuation test and k-price.md.

## 3. A fixed path returning to a known nonzero value

Define
$$
  \mathcal T_d=\{X=(-w,u)\in\mathbb C^3:\ \Re w>d+|\Im u|\}.
$$
Suppose $\bar K\cup\bar I$ is strictly inside $x>-d_0$, and $\bar O$ strictly inside $x>-d_2$ with $d_2>d_0$. A path of the following kind suffices.

* A compact analytically parametrized continuation path starts on a nonempty real arc of an interior smooth subpatch of $\Sigma$. More precisely the arc is on a real parameter segment in a complex neighborhood of the start, and the analytic map continues along a compact parameter path to an endpoint $X_*$. The arc need not parametrize a whole surface. For the estimate from a distant shell below we require $Z$ to have a fixed Helmholtz continuation through a smaller such subpatch meeting that arc, for example on any analytic patch with analytic zero boundary values. The pressure estimate alone does not require this extra hypothesis.
* The path is either real and contained in $G_K\setminus\bar I$ with $X_*\in E$, or is entirely in $\mathcal T_{d_0}$ with $X_*\in\mathcal T_{d_2}$. In either case $Z(X_*)\ne0$, using in the second case only the exterior branch defined below. One may concatenate if the real and complex neighborhoods agree on an open real set.

Indeed the zero extensions of $W_h,Z$ to $K,O$, respectively, differ from $p$ by outgoing fields with compact sources for $-(\Delta+1)$ supported in $\bar K\cup\bar I,\bar O$, respectively. The zero extension of $P_t$ across $K$ is outgoing with source supported in $\bar O$. The $H^{-1}(\mathbb R^3)$ norms of these sources are bounded by $C(1+\|h\|),C,C\|t\|$, respectively, using the fixed local $H^1$ estimates with a cutoff. Each outgoing field is the convolution of its source with $\Phi(X)=e^{i|X|}/(4\pi|X|)$ by entire outgoing uniqueness. Thus on compact subsets of $\mathcal T_{d_0}$, $W_h$ has holomorphic bounds $C(1+\|h\|)$, and on compact subsets of $\mathcal T_{d_2}$, $Z,P_t$ have bounds $C,C\|t\|$. For a source point $Y'$ in the indicated support take the principal square root of $(X-Y')\cdot(X-Y')$. Indeed for $X-Y'=A+iB$ to have squared norm in $(-\infty,0]$ one needs $A\perp B$, $|A|\le|B|$, which implies $|A_x|\le|B_u|$ by projecting $e_x$ onto $B^\perp$ if $B\ne0$, and directly otherwise. This contradicts the strict tube condition. Compactness gives the same conclusion for a support neighborhood and bounds for one source derivative, enough for the $H^{-1}$ estimate. All continuations agree with the real exterior on a real open subset of the deeper tube.

For $h=L\alpha$, write $N=2+\|\alpha\|$ and $\epsilon=\|T\alpha-\beta\|$. Then
$$
                \boxed{\ \epsilon\ge c N^{-C}.\ }                    \tag{K6}
$$
In fact (K2) gives $\|W_h\|_{L^2(\Sigma)}\le C\epsilon$ since $Z$ has zero trace and $P_t$ has the asserted local $H^1$ estimate. On the smaller real starting patch the first derivatives of $W_h$ are bounded by $CN$ by interior estimates. Thus $\sup|W_h|\le C\sqrt{N\epsilon}$ on a smaller arc, using a surface disk of radius proportional to the value divided by $N$. The interior real analyticity bounds on any compact subset of $G_K\setminus\bar I$ also give holomorphic bounds $CN$ on smaller complex neighborhoods. These follow, for example, by applying the harmonic Poisson formula after the lift to $e^t W_h$ in four variables. The tube version was just proved. Smallness on a fixed parameter segment propagates to $X_*$ with a fixed positive exponent. Explicitly, apply the subharmonic maximum inequality to $\log|W_h|$ along the analytic parametrization on a small half disk with diameter in the segment. On a smaller interior disk the diameter has harmonic measure bounded below by a positive constant. Continue along finitely many overlapping disks by the three-circle inequality. Thus for $0<\epsilon\le1$,
$$
                    |W_h(X_*)|\le C N\epsilon^\theta,\qquad \theta>0 .
$$
The zero-error version follows by identity. Yet $|W_h(X_*)-Z(X_*)|\le C_*\epsilon$ by (K2), by interior estimates in the real case and the deeper tube estimate for $P_t$ with analytic identity in the complex case. These two inequalities prove (K6). The fixed nonzero value of the true exterior is essential. It avoids moving the endpoint out to distances growing with the unknown budget.

A second estimate applies to arbitrary $h\in L^2(I)$, without $h\in\operatorname{ran}L$. Suppose $Z$ has the fixed continuation in the first bullet. Take a fixed open spherical shell $\mathscr S$ outside the enclosing ball. Then
$$
       \boxed{\ \|W_h-Z\|_{L^2(\mathscr S)}
                  \ \ge\ c(2+\|h\|)^{-C}.\ }                        \tag{K7}
$$
Write $N=2+\|h\|$ and denote the norm on the left by $\delta\le1$. The difference solves Helmholtz in $E$ and through the fixed subpatch, with local $H^1$ bounds $CN$ along all fixed compact chains there. Propagate the shell bound to the starting arc using finitely many interior balls. For example, the harmonic lift above has log-convex concentric ball mean squares in the log radius by homogeneous expansion, giving a fixed power at each step. The final interior supremum bound follows from mean value. The value on the arc is $W_h$, since $Z=0$. In the real case propagate also to $X_*$ through $E$. In the complex case first reach a real ball in $\mathcal T_{d_2}$, pass to a smaller complex ball by the harmonic Poisson formula using that real smallness, then propagate to $X_*$ inside the deeper tube by a finite chain using its holomorphic bounds. The three-circle inequality on complex lines gives the corresponding ball inequality. We obtain
$$
       \sup_{\rm arc}|W_h|+|(W_h-Z)(X_*)|\le C N\delta^\theta .
$$
Propagation of $W_h$ itself along the path as before proves (K7). At $\delta=0$ the same reasoning yields a contradiction directly.

## 4. Actual geometries

On (G) take $d_0=0.08b$, and $d_2$ larger than the enclosing radius. Use the curve $\gamma(t)=(-w(t),0,-ibt)$ of escape.md §2 on the positive real $t$ axis and its starting imaginary segment (rotate the parameter in the first bullet). It lies in $\mathcal T_{d_0}$ by (D3). In fact **the real parameter ray alone suffices**, since the incident has $p(\gamma(t))=e^{bt}$. For large fixed real $t$, $w(t)\asymp t^2$ is real positive and $\gamma(t)\in\mathcal T_{d_2}$. For real source points $Y'$ in a fixed neighborhood of $\bar O$ the distance root is $w+Y'_x+O(1)$ with bounded imaginary part and bounded first source derivative, by binomial expansion of the squared transverse contribution $O(t^2)$. Consequently
$$
               Z(\gamma(t))=e^{bt}+O(t^{-2}) .
$$
Fix one such point with nonzero value. The starting graph is analytic. Thus both (K6) and (K7) hold for every fixed scale of (G). This argument for the stated plane uses no rotated end or growing parameter. More generally for the end $w=c_2(T+\sqrt\lambda)^2$, $|u|\le C|T+\sqrt\lambda|$ and the separated path in escape.md, choose a fixed sufficiently large $\lambda=\rho e^{i\pi/4}$ in the deeper tube. After multiplying the exterior value by $e^{-iw}$ its plane contribution has modulus at least $\exp(c\rho-C\sqrt\rho)$ for any unit direction tangent to the mirror, and its scattered contribution is $O(1/\rho)$ by the same expansion. This also gives a fixed nonzero endpoint.

On the body of window.md take the **real** path $x=-(r^2-b^2)/(2b), y=0, z=r$ from the outer collar just beyond $b$ to a large fixed $r$. It stays outside $\bar K\cup\bar I$, initially belongs to $\Sigma$ and re-enters $E$ beyond the bounding ball. The unit plane has modulus one and the outgoing part tends to zero there. Thus (K6) and (K7) hold regardless of the back-pole germ or the interior $J$-symmetric interpolations. The same argument works for an arbitrary compact analytic re-entry of the stated kind. The continuation through the starting patch used in (K7) here and for (G) is the local analytic regularity theorem for an analytic elliptic operator with zero Dirichlet values on an analytic graph, applied away from all rims. No analytic regularity of the remaining wall is required.

There is no assertion for a merely local germ whose continuation hits $\bar K\cup\bar I$ or has no return to a known exterior branch. Changing the incident can cancel a fixed endpoint. For a real unbounded arc the endpoint argument survives whenever the true total is nonzero somewhere on its exterior continuation. For a complex end it requires actual control of the entire incident field. The two equations in (K2) remain valid regardless of that control for mirror-even incidents. In particular the one-window sources of window.md, though inside $K$, do not give $W_0$ by their location. They have not imposed the complete Dirichlet trace on $\partial K$, and the exact field for that datum is unique.
