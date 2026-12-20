# A plane cannot be recovered by a remote cap of arbitrary height

HM author theorem. This is a nonperturbative test of (O4). The restriction is on the **entrance**, not on the mode conversion, resonances, height or slope of the terminal cap. In particular the argument need not identify any pole branch.

Use the step domain of guide-pole.md with $D$ the unit disk. A straight sleeve $0<x<H$ is present. Its side continues vertically up to a positive smooth graph $x=c(u)>H$ on $\bar D$, constant near the rim, where the height and the width of the constant collar are not fixed. Use the full space, the true outgoing end, Dirichlet $V$ on the exposed plane and vertical side, and the oblique graph condition (40) of rooms-oblique-step.md on the **whole** cap. Write $\mathcal P$ for the space of planar traces $\mathcal B V$ of all real-frequency pole vectors. At an invertible point put $\mathcal P=\{0\}$.

**Theorem.** Fix a compact positive frequency interval $K=[k_-,k_+]$. There are $H_*,c_*,C_*>0$ depending only on $K$ such that, for every $H\ge H_*$ and every cap as above, all $k\in K$ and $G\in\mathcal P$ satisfy
$$
   \|\Pi_{|n|>k_+}G\|_{L^2(D)}
        \le C_*e^{-c_* H}\|G\|_{L^2(D)} .                            \tag{L12}
$$
Here $\Pi$ is angular Fourier projection. In particular for all sufficiently large $H$, uniformly in all these parameters and all $d'\in S^1$,
$$
 \operatorname{dist}_{L^2(D)}(e^{ikd'\cdot u},\mathcal P)
       \ \ge\ \tfrac12\min_{\kappa\in K}
                  \|\Pi_{|n|>k_+}e^{i\kappa z}\|_{L^2(D)}>0 .         \tag{L13}
$$
Neither the cap nor the solution need respect any angular symmetry. The bounds persist, with arbitrarily small additive losses in relative units, for the corresponding thin smooth turns (39) around **each fixed** such step or compact continuous family. The proof does not prescribe a common thickness of those turns for all unbounded caps.

## 1. The two fluxes

Use $U$ for the chamber primitive obtained by integrating $V$ down from zero value on the terminal cap, $W$ for the primitive outgoing at the negative end, and $G=U-W$ in the chamber as in guide-plane.md. On the unit aperture write
$$
    v=V(0),\qquad u_0=U(0),\qquad
    u_0=G+K_k v,\quad
    K_k v(u)=\int_D\frac{e^{ik|u-w|}}{2\pi|u-w|}v(w)\,dw.
$$
The traces are well defined by the vertical integrals, which give $U\in H^1$ with zero side and cap traces. The operator $K_k$ is bounded on $L^2(D)$ uniformly in the stated frequencies by integration. Its imaginary quadratic form is strictly positive for nonzero $v$. Indeed
$$
  \Im(v,K_k v)=\frac{k}{8\pi^2}
       \int_{S^2}\left|\int_D e^{-ik\omega'\cdot u}v(u)\,du\right|^2d\omega,
$$
using first-slot conjugation and the spherical average of the exponential. Vanishing on the projected open disk forces the entire Fourier transform of $v$ to vanish. The chamber identity for $U$ gives
$$
                      \Im(v,u_0)=0                                 \tag{L14}
$$
by Green's formula and its zero side and cap. Thus $G=0$ implies $v=u_0=0$ and then $V=0$ by Cauchy uniqueness. This proof uses the actual radiation operator even at a guide cutoff.

Use a constructive scale for nonzero solutions by setting
$$
                      \|v\|_2^2+\|u_0\|_2^2=1 .
$$
Write $\lambda_j$ for the Dirichlet disk eigenvalues in all angular sectors, $b_j=\sqrt{\lambda_j-k^2}$ with negative imaginary branch below cutoff. Split into a fixed finite block $F=\{\lambda_j\le k_+^2\}$ and its complement $C$. The latter has $b_j\ge b_*>0$ uniformly. In the sleeve, in each mode,
$$
 V_j(x)=a_j e^{-b_j x}+w_j e^{b_j x},
 \qquad 2w_j=v_j+b_j u_{0,j},\quad 2a_j=v_j-b_j u_{0,j}.            \tag{L15}
$$
These formulas follow by differentiating the scalar equation for $U_j$. At a cutoff $V_j$ is constant and $U_j=u_{0,j}+x v_j$. Both $v$ and $w$ belong to the end space $X$ of guide-pole.md. Indeed $v\in X$ by the energy trace of $V$. At a fixed section inside the sleeve $V(x)$ also belongs to $X$, so the growing coefficients there are obtained by dividing $V_j(x)-v_j e^{-b_jx}$ by $e^{b_j x}-e^{-b_j x}$ on $C$. In particular $u_0\in H^1_0(D)$ by (L15). This is a membership statement so far.

Apply (A1) of aperture-cone.md, translated to the sleeve, with $s=1$. The side flux is zero because $n_x=0$. For clarity the vector $2\Re(\bar U_x\nabla U)-e_x(|\nabla U|^2-k^2|U|^2)$ is divergence free and has cap flux $n_x|\partial_\nu U|^2$. Weight by $(1+x)^{-2}$ and use the integrated energy identity for $U$ with weight $(1+x)^{-3}$ as in (A1). This gives
$$
 4\int_{x>0}\frac{|V-U/(1+x)|^2}{(1+x)^3}
 \le \|v\|_2^2+(k^2+1)\|u_0\|_2^2-\|\nabla u_0\|_2^2-2\Re(v,u_0)
 \le C_K.                                                         \tag{L16}
$$
The integral here and below is restricted to the chamber. One may apply the identity above $x=\eta>0$ then send $\eta$ to zero by (L15), since the growing tail decays exponentially at the aperture and the decreasing term converges in the required norms. At the upper corner use odd reflection in the horizontal cap and smooth Dirichlet side regularity. No bottom edge or cap regularity constant enters the estimate. Nonnegativity of the discarded pressure uses the graph order.

For $0<x<H$ integrate the derivative of $U/(1+x)$ from zero. Cauchy–Schwarz with (L16) gives
$$
 \|U(x)/(1+x)\|_2\le 1+C_K(1+x).
$$
It follows that $\int_{H/2}^{3H/4}\|V(x)\|_2^2 dx\le C_K(1+H)^3$. Now use the coefficient formula after (L15) at a section in this interval with squared norm bounded by that bound times $4/H$. The exponential division gives
$$
                       \|w_C\|_X\le C_K e^{-c_K H}.                 \tag{L17}
$$
Indeed the supremum of $(1+\lambda_j)^{1/4}e^{-b_j H/2}$ on $C$ decays exponentially with a positive rate independent of $k$. The polynomial factors are absorbed by decreasing that rate. This is where the energy control independent of the cap is needed. A long sleeve by itself does not bound the amplitude sent back by a resonating termination.

## 2. The outgoing end bounds all modes

Continuity of the derivative of $V$ across the aperture gives, using (L2),
$$
              (M+B)v=2B w.                                        \tag{L18}
$$
The equality follows on compactly supported smooth disk tests by the equation and holds in $X'$ by density. At a cutoff it states that the corresponding component of $Mv$ is zero. On the entire compact interval $M+B:X\to X'$ has bounded inverse, uniformly. The proof of (L4) applies at every real $k$, adding a positive finite correction on $F$ and using strict negativity of the imaginary part of $M$. Norm continuity through cutoffs uses the continuous branch for each of the finitely many exceptional diagonal entries, the bounded high-mode differences, and the half-space formula (L2). No inverse of $B$ is used on $F$.

The normalized $w_F$ are bounded by (L15). Thus (L17)–(L18) give a uniform $X$ bound on $v$. Along any sequence $H\to\infty$ we can take subsequences with $k$ and $w_F$ converging, $v$ converging strongly in $X$ and $u_0$ converging in $L^2(D)$, the last by (L16) or (L15). The norm kernels $K_k$ are continuous in $k$ by their formula. If $\|G\|_2$ tended to zero, the limits in (L14) would imply $v=0$, then $u_0=0$, contradicting normalization. Hence $\|G\|_2$ is bounded below by a positive constant for all sufficiently long sleeves.

Finally the angular degrees $|n|>k_+$ have $\lambda_j>k_+^2$ by the angular term in the energy. All operators $M,B,(M+B)^{-1},K_k$ respect those sectors because the aperture is round. Projecting (L18), then (L15) and $G=u_0-K_kv$, proves (L12) by (L17) and the uniform lower bound just proved. This projection argument is made **only at the aperture**. There is no commutation through the actual cap.

## 3. Physical implication

The norm of the omitted part of the plane does not depend on direction. It is continuous and positive throughout $K$: at each angular order $n>k_+$ the Taylor series contains a nonzero term of order $r^n$ when $k>0$. Apply (L12) to the orthogonal projection of the plane onto $\mathcal P$, whose norm is at most $\sqrt{\pi}$. This proves (L13) by the triangle inequality. For the smooth transfer, (41) and §6a of rooms-oblique-step.md give subsequential uniform convergence of sup-normalized primitive traces along any converging parameters and frequencies. A sup-normalized limit is nonzero in $L^2$, so the relative bounds transfer, including the case of a trivial limiting kernel where no such sequence is possible. The same contradiction works for a family as in (38)–(39) on the compact parameter space.

Equation (O4) is necessary for any genuine mirror pair with this physical restriction. Thus for sufficiently long entrances, each fixed family allows a positive thickness of rounded smooth turns for which the specified matching experiment fails. This applies even if top reshaping produces numerous poles. For an arbitrary planar illumination the last positive minimum can be zero. For a general opening there is no commuting angular projection, and at short lengths no exponentially small bound follows from (L16).
