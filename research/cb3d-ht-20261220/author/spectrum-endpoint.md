# The critical logarithmic rate in the one-point physical matching tests

**Problem.** Fix arbitrary $k>0$, real unit $d$ and the sole coefficient-one incident plane $p=e^{ikd\cdot X}$. Does its complete complex FF4 determine every [legal smooth three-dimensional sound-soft material](../problem.md)? This note proves the equality endpoints missing from [spectrum-room.md](spectrum-room.md) and allows a logarithmic loss at those endpoints. In particular it gives an exact implication from one actual difference-room jet to the entire physical matching equation on a nonanalytic pair. We have not produced a pair attaining the jet. This is an author argument.

## 1. The endpoint statements

Keep the geometry and notation of [spectrum-room.md](spectrum-room.md), §§1,7. Work at **one exposed transverse point** $P$ with difference-room and common-fluid sector openings $\theta_Q,\theta_E$ respectively. The two openings sum to $\pi$. The graphs in their own normal coordinates at $P$ satisfy the following estimates, each with its own constants, on fixed small disks for all integers $N\ge1$:
\[
       |h(Y)-T_{N-1}h(Y)|
                  \le C^{N+1}\,[N!(\log(e+N))^N]^{1/\alpha}|Y|^N .        \tag{E1}
\]
No bound is assumed at other base points. In particular at $\alpha=1$ this is weaker than ordinary local Gevrey-2 control. There is no actual or formal analyticity assumption or mirror assumption.

* **I.** On either [half-turn template](core.md) take $\alpha=\max(1,\pi/(2\theta_Q))$. Then exact matching is equivalent to existence of $w\in H^1_0(Q;\mathbb C)$ solving $(\Delta+k^2)w=0$ in the true connected room $Q=B\setminus\overline A$ with
  \[
        \|w-U_A\|_{L^2(Q\cap B_r(P))}=O_N(r^N)\qquad\text{for every }N .     \tag{E2}
  \]
  In particular at an orthogonal crossing the single-point bound uses $\alpha=1$. When $w$ has smooth corner jets, equality of all hidden-face conormal jets at $P$ with the true $q_A$ in the same normal convention is sufficient. One may allow a different $w$ for each order in the fixed eigenspace. These last assertions follow as in §5 there.
* **II.** For arbitrary legal pairs at the exposed point take $\alpha=\pi/\theta_E$. Then equality of the two true one-sided field jets at $P$ is equivalent to equality of the complete physical columns. The frequency and actual illumination are unchanged in comparing those jets.

The main issue is local uniqueness at a critical rate. In contrast to the power estimate of the earlier argument we first obtain a gain in decay on a smaller cone. The logarithmic loss is handled by a weight with an integrated radial factor. The argument is real and allows a curved smooth Dirichlet face without any analytic reflection principle.

## 2. Local problem after the point estimate

Put $P=0$, $r=|X|$ and write
\[
                     \Psi_\alpha(t)=t^\alpha/\log t\qquad(t>e).
\]
In I let $V=w-U_A$ on the difference room and in II let $V=U_A-U_B$ on the local exposed common sector. The estimates of [spectrum-room.md](spectrum-room.md), §§2–3,7.1, give
\[
      \|V\|_{L^2(B_r\cap\mathcal D)}
                   \le C e^{-c\Psi_\alpha(1/r)} .                          \tag{E3}
\]
Here $\mathcal D$ is the indicated local sector with two smooth faces meeting transversely. In I, $V=0$ on its face $H=\partial A\cap B$. In II there is no boundary condition needed in the local vanishing step.

For precision the changes to those estimates are as follows. In the analytic cap construction take $n_j=2^j$, $r_j=\delta(n_j\log(e+n_j))^{-1/\alpha}$ as in [spectrum-germ.md](spectrum-germ.md), §7. The real error and the consecutive complex differences are $O(e^{-c n_j})$ and $n_j\asymp\Psi_\alpha(1/r)$ when $r\asymp r_j$. The zero-coefficient estimate is unchanged. This gives (E3) immediately in II and the trace bound $|U_A|=O(e^{-c\Psi_\alpha(1/r)})$ on $\Sigma=\partial B\cap G_A$ in I, using (E2) to get its zero formal jet. Lifting as in §3 there preserves the type of the estimate through two derivatives, since $\Psi_\alpha(t/2)\asymp\Psi_\alpha(t)$. In the tilted power estimate (C3), the cost of the weighted source in norm is bounded by
\[
                         C^{m+1}(m\log(e+m))^{m/\alpha}
\]
at integer power $m$. To verify this maximize $t^m\exp(-c\Psi_\alpha(t))$ for large $t$. With $u=t^\alpha/\log t$, we have $t^\alpha\le C u\log(e+u)$. Use $\log(e+u)\le\log(e+m)+u/(e+m)$ and absorb its extra growth in half the exponential, then maximize $u^{m/\alpha}e^{-cu/2}$. The remaining radial factor $r^5$ in the squared norm is integrable against $dr/r$. Choose $m=\lfloor\delta'\Psi_\alpha(1/r)\rfloor$ with $\delta'$ small, as in that power argument. This proves (E3) also in I. All cutoff limits at fixed power use only the flat norm assumption, not a derivative expansion of $w$.

We prove that a homogeneous Helmholtz solution in $\mathcal D$ with (E3) and the stated boundary information is zero locally. The proof uses only the smooth sector geometry near the point and (E3) from now on.

## 3. Inversion and the weight scales

Use Kelvin coordinates $Z=X/|X|^2$, $R_*=|Z|$ and $v(Z)=R_*^{-1} V(Z/R_*^2)$. Direct differentiation gives
\[
                  (\Delta_Z+k^2 R_*^{-4})v=0 .
\]
The image is an exterior sector which differs from its tangent wedge by bounded displacements of the planar sides. More precisely, if the original inward face normal at zero is $n$, its signed defining function in the new coordinates can be taken as $n\cdot Z+O(1)$ with gradient $n+O(R_*^{-1})$. This follows by multiplying the original smooth signed defining function at $Z/R_*^2$ by $R_*^2$ and using the quadratic error with its first derivative bound. Thus every corresponding face normal differs from the flat one by $O(R_*^{-1})$, and on the face $|n\cdot Z|$ is bounded. The Kelvin Jacobian and powers are polynomial, so (E3) gives
\[
          \|v\|_{L^2(L<R_*<2L)}\le C e^{-c L^\alpha/\log L}
                      \qquad(L\text{ large}),                             \tag{E4}
\]
always restricted to the actual inverted sector. On portions at fixed positive distance from the uncontrolled faces the estimate holds also for the first derivatives with a smaller exponent. Indeed one may test the equation with a fixed-width cutoff away from those faces and a slightly larger shell cutoff, using the zero trace on the controlled face if present. This is just Caccioppoli. The current proof will stay a fixed clearance from every uncontrolled face.

Use two different radial coordinates $\rho$ below. For $\alpha>1$ it is a transverse radius, possibly with a bounded translation, and for $\alpha=1$ it is $R_*$. In either case $\rho\le R_*+C$. The large target number $L$ will tend to infinity. Set
\[
       h(\rho)=1/\log\rho,\qquad
       H(\rho)=T_0 h(R)+\int_\rho^R h(t)\,\frac{dt}{t},\qquad
       H(L)=\delta L h(L) .                                                \tag{E5}
\]
Here $T_0\ge1$ is fixed, $\delta>0$ is small fixed, and the last condition chooses $R>4L$ for large $L$. Such a choice is possible because the integral diverges at infinity. We work on $\lambda L\le\rho\le R$ for small fixed $\lambda>0$. Then
\[
 \begin{gathered}
    H'=-h/\rho,\qquad H\ge T_0 h,\qquad
    H\le 2\delta L h(L),\qquad
    H\ge \tfrac12\delta Lh(L)\quad(L\le\rho\le 2L),\\
    H\le (T_0+2)h\quad(R/2\le\rho\le R),\qquad
    |H^{(j)}|\le C_j h/\rho^j\quad(j\ge1).
 \end{gathered}                                                            \tag{E6}
\]
For the second inequality differentiate $H-T_0 h$ and use $T_0 h(\lambda L)<1$. The other comparisons follow by integration on intervals of fixed radius ratio. On the whole working interval
\[
                       H/(\rho h)\le C\delta/\lambda                       \tag{E7}
\]
by monotonicity of $\rho h(\rho)$.

Our weights $\phi$ will have the following bounds with a small fixed amplitude $a>0$. Put $G=H+h$, $S=a h\rho^{\alpha-2}$ and $B_*=aG\rho^{\alpha-2}$. On their support we require
\[
  \begin{split}
    &|\nabla\phi|\asymp B_*\rho,\qquad
      |D^j\phi|\le C_j B_*\rho^{2-j}\quad(2\le j\le4),\\
    &D^2\phi(N,N)+D^2\phi(T,T)\ge cS
       \quad \left(N=\nabla\phi/|\nabla\phi|,\ |T|=1,\ T\perp N\right),\\
    &\partial_\nu\phi\le0\quad\text{on a true zero-trace face, if present}.
  \end{split}                                                              \tag{E8}
\]
Constants are uniform in $L,R$. The outward normal is that of the fluid under consideration. Notice the two different coefficient scales $S$ and $B_*$. The large factor $G/h$ is allowed to grow.

## 4. The weights

### 4.1. When $\alpha>1$

In II take orthonormal transverse coordinates in the tangent normal plane, with first positive ray the bisector of the common wedge. Its aperture is $\pi/\alpha$. In I this case means $\theta_Q<\pi/2$. Take the first positive ray along the tangent half-line of $H$ into the room and second axis the normal of $H$ pointing into the room. The tangent sector of the room is then $0<\vartheta<\theta_Q$ in these coordinates. In this subsection $H$ in a radial formula denotes (E5), not the face.

Let $Z_\perp$ be the transverse projection. In II put $Y=Z_\perp$. In I put $Y=Z_\perp-(0,D_0)$ with a fixed large positive shift $D_0$ to be specified. Let $\rho=|Y|$ and $\vartheta=\arg(Y_1+iY_2)$. Work where the signed tangent heights of $Z$ at the **uncontrolled** faces, positive on the fluid side of the tangent wedge, are larger than a fixed constant $B_0$. In II both such cutoffs are used. In I only the second, uncontrolled face is so cut. These heights use $Z_\perp$, before the translation. We take $B_0$ large compared to the geometric displacement bounds and $D_0$. Thus the cutoffs have fixed clearance from those faces. In II $|\vartheta|<\pi/(2\alpha)$ on the support. In I, the true controlled face requires $(Z_\perp)_2\ge-C$ in the room and the second height is $\sin\theta_Q (Z_\perp)_1-\cos\theta_Q (Z_\perp)_2$. On the working support and at large $\rho$ we have $-C_{D_0}/\rho\le\vartheta<\theta_Q=\pi/(2\alpha)$. This only doubles an angle in the choice of weight. No solution is reflected.

Set
\[
        \mathcal U(Y)=\rho^\alpha\cos(\alpha\vartheta),\qquad
        \phi=a\{\mathcal U(Y) H(\rho)+A \rho^\alpha h(\rho)\}.              \tag{E9}
\]
Here $A$ in the weight is a large positive scalar, independent of the material denoted by the same letter. In these computations $A$ is chosen before $D_0,T_0,B_0$. The two-dimensional harmonic function $\mathcal U$ has gradient of magnitude $\alpha\rho^{\alpha-1}$ with radial-frame components proportional to $(\cos(\alpha\vartheta),-\sin(\alpha\vartheta))$. In the gradient of $\phi/a$ the added radial term is
\[
          \rho^{\alpha-1}h\,[A(\alpha-h)-\cos(\alpha\vartheta)] .
\]
It is positive. This proves the gradient comparison, and the derivative upper bounds use (E6). The Hessian in the transverse plane is
\[
        D^2\phi/a=H D^2\mathcal U
                     +A D^2(\rho^\alpha h)+E,\qquad |E|\le C_\alpha h\rho^{\alpha-2}.
\]
Both transverse eigenvalues of $D^2(\rho^\alpha h)$ are bounded below by $c_\alpha h\rho^{\alpha-2}$ for large $\rho$, since the leading multipliers are $\alpha(\alpha-1)$ and $\alpha$. Take $A$ large enough to dominate $E$. The direction $N$ lies in the transverse plane and has angle $\psi$ from the radial vector between $-\alpha\vartheta$ and zero. Therefore
\[
        D^2\mathcal U(N,N)
             =\alpha(\alpha-1)\rho^{\alpha-2}
                               \cos(\alpha\vartheta+2\psi)\ge0 .
\]
Also $\mathcal U$ has zero transverse Laplacian. Since the weight is independent of the third coordinate, the Hessian trace on any plane containing $N$ is a convex combination of its value on $N$ alone and its transverse trace. Both have the lower bound in (E8).

For the outward normal sign in I, on the controlled face one has $(Z_\perp)_2=O(1)$ and $\nu=-(0,1,0)+O(1/R_*)$ in the chosen frame. Thus $\vartheta<0$ and $-\vartheta$ lies between $(D_0-C)/\rho$ and $C'(D_0+C)/\rho$ for large $\rho$. In fixed transverse coordinates the angle of $\nabla\mathcal U$ is $-(\alpha-1)\vartheta$. Its positive second component dominates $c_\alpha(D_0-C)\rho^{\alpha-2}$, while the loss from the true normal differs from the flat computation by at most $C_\alpha'\rho^{\alpha-2}$. Choose $D_0$ sufficiently large. The remaining radial term in the gradient dotted with $\nu$ has magnitude at most $C_{\alpha,A,D_0} h\rho^{\alpha-2}$, since the radial normal projection is $O_{D_0}(1/\rho)$. Take $T_0$ large to absorb this term by $H\ge T_0 h$. This proves the last line of (E8). No edge term occurs because the other face has a fixed clearance.

On a transition strip of fixed width $B_0$ to $B_0+1$ in an uncontrolled tangent height one has $|\mathcal U|\le C_{B_0,D_0}\rho^{\alpha-1}$. This is the distance to the corresponding ray times the gradient bound, including the bounded translation in I. In particular (E7) gives
\[
                   \phi\le a\,(A+C_{B_0,D_0}\delta/\lambda)\rho^\alpha h
                     \quad\text{on these strips}.                         \tag{E10}
\]

### 4.2. When $\alpha=1$

Only I requires this case. Write $x$ for the Kelvin coordinate along the inward normal to $H$, $y$ along the tangent ray of $H$ into the room and now $\rho=R_*$ the full radius. The sector opening is at least $\pi/2$. Use the cutoff $y>B_0$, with $B_0$ sufficiently large to stay a fixed distance from the other face. Indeed its inward tangent height is $\sin\theta_Q\,y-\cos\theta_Q\,x$ and $x\ge-C$ in the true room. Put
\[
               \phi=a\{(y+D_0 x/\rho)H(\rho)+A\rho h(\rho)\}.              \tag{E11}
\]
Here one can set $T_0=1$. The use of the full radius is important at exponent one. The radial correction no longer has uniformly positive radial second derivative, but it still has positive trace on every two-plane.

Write $\omega=Z/\rho$. The gradient divided by $a$ is
\[
         H e_y+\{A(1-h)-(y+D_0 x/\rho)/\rho\}h\,\omega
                                   +D_0 H \nabla(x/\rho) .
\]
For $A$ large the brace is positive of size comparable to $A$ and $e_y\cdot\omega\ge0$. The last term is bounded by $C D_0 H/\rho$, so the gradient estimate holds. The Hessian divided by $a$ is
\[
  \frac{A h}{\rho}
        \big[(1-h)(I-\omega\omega^t)+(-h+2h^2)\omega\omega^t\big]
      + O(h/\rho)+O(D_0 H/\rho^2+D_0 h/\rho^2).
\]
The first error has a constant independent of $A,D_0$. The trace of the square bracket on every two-plane is at least $1-O(h)$. Take $A$ large, then $D_0$ as below, then $\delta$ small relative to $\lambda$ and these constants. By (E7) the last errors are absorbed. This gives (E8), with its upper derivatives directly from (E6).

On the controlled face, $x=O(1)$, $\nu=-e_x+O(1/\rho)$ and $\omega\cdot\nu=O(1/\rho)$. The first two gradient terms above contribute at most $C H/\rho+C_A h/\rho$ in the normal direction for large $\rho$. The last contributes at most $-D_0 H/(2\rho)$. Choose $D_0$ large, using $H\ge h$. This proves the sign. On the transition strip $B_0\le y\le B_0+1$ the analogue of (E10) follows immediately from (E7).

### 4.3. Parameters

In either case choose a closed target angular subcone with nonempty interior and with a fixed positive angular margin from the uncontrolled faces. It may touch $H$ in I. In case I with $\alpha=1$ require in addition $y/R_*$ bounded below by a positive constant. We only need target directions with transverse radius comparable to $R_*$ in §4.1. On such a target, for $L\le\rho\le2L$ and $L$ large,
\[
                         \phi\ge a c_0\delta L^{\alpha+1}h(L)              \tag{E12}
\]
for some $c_0>0$ by (E6) and the strict cosine margin, or the $y$ condition in §4.2. On the inner transition $\lambda L\le\rho\le2\lambda L$ one has
\[
             \phi\le a C_0\lambda^\alpha\delta L^{\alpha+1}h(L)
                              +O_{A,\lambda}(a L^\alpha h(L)).
\]
The constant $C_0$ is independent of small $\lambda,\delta$ for all sufficiently large $L$. Choose $\lambda$ so small that $C_0\lambda^\alpha<c_0/4$, then $\delta>0$ small for (E7) in the derivative and strip estimates. Finally choose $a>0$ small. On all height transition strips and the outer transition $R/2\le\rho\le R$ the upper bound is now
\[
                          \phi\le c_2 R_*^\alpha/\log R_*                 \tag{E13}
\]
with $c_2$ as small as needed relative to the exponent in (E4) and its gradient estimate. This uses (E10), $H\le(T_0+2)h$ at the outer transition and $\rho\le R_*+C$. All parameters except $L,R$ are henceforth fixed.

## 5. The large-radius estimate

For the weights (E9), (E11) we claim
\[
     \int S|\nabla\phi|^2 |e^\phi f|^2
             \le C\int |e^\phi(\Delta+k^2 R_*^{-4})f|^2                   \tag{E14}
\]
for functions supported as above, compactly localized away from artificial boundaries, with zero trace on the true controlled face if present. Constants are independent of $L,R$ for large $L$. We give the absorption argument because a large ratio $H/h$ cannot be taken as a fixed constant.

Set $Z_0=e^\phi f$, $\mathcal S=\Delta+|\nabla\phi|^2$, $\mathcal B=-2\nabla\phi\cdot\nabla-\Delta\phi$. For the mixed term of $\|\mathcal S Z_0+\mathcal B Z_0\|^2$ use the identity in §4 of [spectrum-room.md](spectrum-room.md) at parameter one. Put
\[
                  g=D^2\phi(N,N)-c S/2
\]
where $c$ is the lower constant in (E8). Then $D^2\phi+g I$ is at least $cS/2$ tangential to the level surface and is bounded in norm by $C B_*$. Also $|\Delta g|+|\Delta^2\phi|\le C B_*/\rho^2$ by (E8) and the bounds $|\nabla^jN|\le C_j\rho^{-j}$ for $j=1,2$. Integrating $-g|\nabla Z_0|^2$ by parts as there yields a positive multiplication term $2c S|\nabla\phi|^2|Z_0|^2$. The boundary contribution is nonnegative by (E8). The term with $\mathcal S Z_0$ costs at most half its squared norm and $C\int B_*^2 |Z_0|^2$. The remaining multiplication errors are bounded by $C B_*/\rho^2$ times $|Z_0|^2$.

After completing the tangential square, the negative gradient cost is at most
\[
       C(B_*^2/S)|N\cdot\nabla Z_0|^2
             \le C \frac{B_*^2}{S|\nabla\phi|^2}
                      \left(|\mathcal B Z_0|^2+B_*^2|Z_0|^2\right).
\]
All the losses are absorbed at large $L$ since
\[
       \frac{B_*^2}{S|\nabla\phi|^2}\le\frac{C}{a h\rho^\alpha}
                    \longrightarrow0,\qquad
       \frac{B_*/\rho^2}{S|\nabla\phi|^2}\le
                    \frac{C}{a^2 h G \rho^{2\alpha}}\longrightarrow0 .
\]
Both limits are uniform for $\rho\ge\lambda L$. Also $S|\nabla\phi|^2\gtrsim a^3 h^3\rho^{3\alpha-4}$, so the squared lower-order cost $k^4 R_*^{-8}$ is harmless for $\alpha\ge1$. This proves (E14) by the same integrations, without assuming a fixed upper bound on $H/h$.

## 6. Gaining a power and concluding

Take $f$ equal to $v$ times the radial and height cutoffs already indicated, equal to one between the transition regions. More explicitly the radial inner cutoff rises on $[\lambda L,2\lambda L]$ and the outer falls on $[R/2,R]$; each height cutoff rises on $[B_0,B_0+1]$. The support stays away from any real edge of the inverted sector. The controlled boundary in case I is smooth there, with zero trace, so the integrations apply locally up to it by ordinary Dirichlet regularity. In the transverse-radius case initially also truncate the third coordinate at large absolute value. For fixed $L,R$ the weight is bounded and independent of that coordinate, and the extra errors vanish on removal by (E4) and its gradient version.

Since $v$ solves the homogeneous equation, only derivatives of the cutoffs contribute on the right. The strips in (E13) have uniformly bounded weighted error norm. Indeed sum the squared estimates on dyadic full-radius shells using (E4), choosing $c_2$ to absorb the maximum of the weight on each such shell. On the inner radial transition the weighted norm is at most
\[
                       C \exp\!\left(\tfrac12 a c_0\delta
                                         L^{\alpha+1}h(L)\right)
\]
for large $L$ by the choice in §4.3 and the unweighted shell bounds. On the target of (E12) all cutoffs are one at large $L$. The multiplication weight $S|\nabla\phi|^2$ there has a lower bound by a fixed inverse power of $L$. Thus (E14) gives
\[
        \|v\|_{L^2(\mathrm{target},\,L\le\rho\le 2L)}
                \le C\exp[-c' L^{\alpha+1}/\log L] .                       \tag{E15}
\]
This argument applies to every sufficiently large target scale. The auxiliary outer radius in (E5) may be extremely large, which is permitted because (E3) holds all the way to the point. The logarithmic divergence of the integral in (E5) is what supplies the additional power.

On returning to the original real sector, (E15) gives a bound $C\exp[-c''r^{-\alpha-1/2}]$ in annular $L^2$ on any of the indicated narrower target cones. Indeed on such directions $\rho\asymp R_*$, so finitely many dyadic transverse annuli suffice, and the Kelvin powers cost only polynomials. The gradients have the same bound on slightly smaller cones by Caccioppoli, including the true zero-trace boundary in I.

We finish with the strict-power weights (R8), (R13) in [spectrum-room.md](spectrum-room.md), §§4,5,7.2, with $\alpha<\sigma<\alpha+1/2$. Their required decay is only on their supports and slightly larger cones, precisely where the previous bound is available. For clarity, in II the translated angular sector of (R13) has positive linear height at both uncontrolled faces, so its transverse projection has length comparable to $r$ and direction strictly inside the tangent wedge. In I at acute room opening, the translated doubled sector has a positive margin from $\Sigma$, a transverse projection of comparable length and may meet $H$. On the real side its first transverse component is then bounded below by a positive multiple of $r$ by the acute angle and the height margin. In I at room opening at least $\pi/2$, the tilted support of (R8) has $y/r$ bounded below by a positive constant in the original coordinates corresponding to (E11). These margins are unchanged by Kelvin inversion up to the bounded translation error. One chooses the target of §4.3 to include a small enlargement of precisely this support, with the same controlled boundary allowed. Hence the cutoff argument of (R11) gives zero on an open subcone in every case.

Unique continuation proves the desired equality on the connected room in I and in the unbounded common fluid in II. In I this makes $U_A$ zero on $\Sigma$ and the true total of the $R$-invariant outer envelope on the common fluid. Exterior uniqueness for that envelope with the fixed $R$-invariant coefficient-one plane gives the identical FF4 columns as in [spectrum-room.md](spectrum-room.md), §5. This is where the physical experiment enters. There is no matching assumption in hidden fluid. This proves both endpoint statements.

## 7. Checks and limitations

The growth estimates use an initially homogeneous Helmholtz equation only after (E3) is available. The exponential cap estimates alone do not continue a trial room eigenfunction through an unknown wall. The controlled face in I is essential. It permits use of the weight on the full one-sided region through that face with a nonnegative boundary term; discarding the face would require the larger exponent of II. The sign in (E9) uses $H\ge T_0h$, which is why the constant at the outer end in (E5) is retained. At exponent one the transverse radial correction in (E9) would lose radial positivity, and the full radius in (E11) is necessary for the displayed proof.

The logarithmic integral is also relevant to the strength of a local theorem. In II on a straight sector of angle $\pi/\alpha$ write the transverse variable as $Z$ with the bisector along its positive real axis. For any $\epsilon>0$, with branches near small positive arguments, a nonzero holomorphic function there is
\[
     f(Z)=\exp\!\left[- Z^{-\alpha}
                            (\log Z^{-\alpha})^{-\epsilon}\right] .
\]
For sufficiently small $|Z|$ on the closed sector the real part of $Z^{-\alpha}(\log Z^{-\alpha})^{-\epsilon}$ is bounded below by
$c |Z|^{-\alpha}/(\log(1/|Z|))^{1+\epsilon}$. To check, write $Z^{-\alpha}=T e^{i\theta}$, $|\theta|\le\pi/2$. Its argument after the logarithmic factor is $\theta-\epsilon\arctan(\theta/\log T)$, with cosine at least $c_\epsilon/\log T$ for large $T$. Thus $e^{iks}f(Z)$, $s$ the straight longitudinal coordinate, solves three-dimensional Helmholtz and has the corresponding uniform decay, but is nonzero. In I at acute or right opening use the same function with $\alpha=\pi/(2\theta_Q)$ and the real ray along $H$, taking $e^{iks}\Im f(Z)$ to get the zero trace there. These local examples are smooth at the edge by the exponential bound and direct differentiation. They illustrate why a further logarithmic relaxation cannot follow from the homogeneous local decay argument alone. They are not global matched obstacles with the required plane.

The hypotheses of §1 are still quantitative conditions at a crossing point. The construction supplies neither a matching room jet nor a proof that its equality is impossible for all legal pairs. The very large outer radius in (E5) means that the finite-order bounds of [spectrum-room.md](spectrum-room.md), §8, for strict exponents must not be imported unchanged at the critical logarithmic rate.
