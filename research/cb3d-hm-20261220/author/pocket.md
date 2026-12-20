# Continuation to a bounded exterior pocket gives local dual rows for the actual pressure

HM author proof. Fix a single physical housing and the notation of ports.md. In this argument we do not send complex arcs to infinity, enlarge the housing or assume existence of a matched input. The negative pressure face $\Sigma$ may have arbitrary distant geometry. The sign of the pocket relative to the fluid matters.

## The local experiment

Let $B$ be a real ball meeting the interface only in one smooth piece of $\Sigma$, with its two sides in $E$ and $Q_-$, and $P=\Sigma\cap B$. Use smaller concentric balls to leave a fixed buffer. Suppose an analytic surface parametrization of a patch in $P$ has continuation through a finite chain of complex coordinate polydisks to an open **real** surface patch $P'$ on the $E$ side. Shrink all patches as necessary. Require the images in the chain to lie in a complex ball with the same center as $B$ and radius less than one eighth of its real radius. Only the parametrization needs to continue in this assumption. The physical field need not be regular across $P$. The model below realizes this condition with a fixed sized buffer.

Take a point $Y\in P'$ with $Z(Y)\ne0$, where $Z$ is the **true** total of the filled envelope, unit incident plane, no adjustable illumination. We give a sufficient test for existence of this point without any assumed pressure sign. There are rows $\psi_j$ supported on $\bar P$, determined by the geometric continuation and the choice of $Y$, satisfying, for some constants $C,C_1,c>0$,
$$
 \|\psi_j\|_2\le Ce^{C_1 j},\qquad
 \|T^*\psi_j\|_2\le Ce^{-c j},\qquad
 |\langle\beta,\psi_j\rangle-Z(Y)|\le Ce^{-c j}.
 \tag{P1}
$$
In particular, even with measurement restricted to this one patch,
$$
  \inf_{\|a\|_2\le M_0}\|Ta-\beta\|_{L^2(P)}
                \ \ge c_0(2+M_0)^{-C_2} .                         \tag{P2}
$$
Choose $j$ the least sufficiently large integer making $C(1+M_0)e^{-cj}\le |Z(Y)|/2$ and divide by the row norm. This concerns actual reachability without the second equation or a cap on all possible inputs. It is a power bound for this geometry, separate from (D).

## Why the row construction works

In $B$ define $W=Z$ on the exterior and $W=w_-[a]$ on the chamber side. There is no jump of trace, both traces being zero. With $r=\beta-Ta$ and $\Phi$ the outgoing fundamental solution for $-\Delta-1$, set
$$
             F=W+\mathcal S_P r,\qquad
             \mathcal S_P r(X)=\int_P\Phi(X-X')r(X')\,dS_{X'} .
$$
The source of $(\Delta+1)W$ is $+r$ on $P$ by integration on the two real sides. Thus $F$ is Helmholtz throughout $B$ and has $L^2(B)$ norm at most $C(1+\|a\|_2)$ by ports.md and the locally integrable squared volume kernel. Its trace on the first patch is $S r$, the single layer trace bounded in $L^2(P)$ by the Schur test. The trace formula follows by smoothing the density, using the local $H^{-1}$ bound on the surface distribution by the trace theorem and the interior $H^1$ bound for the potential, or by the same formula for smooth densities and continuity. At $Y$ it is $Z(Y)+s_Y r$ with $s_Y r=\mathcal S_P r(Y)$, a bounded functional since $Y$ is off the interface.

Here is a geometric algorithm yielding the rows using only a *local ball* restriction inverse. Take the closed complex Hilbert space $\mathcal H$ of $L^2(B)$ distributional Helmholtz solutions. Let $S_0$ restrict them to the starting patch and $e$ evaluate at $Y$. Then
$$
 |e H|\le C\|S_0 H\|_2^\alpha\|H\|_{\mathcal H}^{1-\alpha},
                         \qquad 0<\alpha<1 .                     \tag{P3}
$$
Indeed a cutoff supported in the outer three quarters of the ball and equal to one through its middle half gives a compact source in the outer annulus with $H^{-1}$ norm at most $C\|H\|_{\mathcal H}$ by the cutoff product rule. The outgoing convolution gives back the cutoff field. The distance roots over that annulus extend holomorphically to the indicated complex ball by taking the branch positive at its center. The squared distances have strictly positive real part there. The kernel and its source derivatives are uniformly bounded on a neighborhood of the support. This gives the claimed volume-norm control on the holomorphic extension.

Normalize the volume norm to one. On a compact starting real parameter rectangle the sup norm on a smaller rectangle is at most $C\|S_0 H\|_2^{1/2}$ by the uniform first derivative bound and integration on a disk of radius proportional to the value. The surface density is bounded below by the starting chart condition. In each variable in turn use a half disk with diameter inside that rectangle, and its reflection in the real axis. The two-constants inequality for log modulus bounds the function by a fixed power of its small real bound on a smaller complex disk. Indeed harmonic measure of the diameter has a positive lower bound there with limiting value one along the interior of the diameter. This first gives a bound on a complex-by-real product, then a complex bidisk. Along the continuation path use a finite cover by smaller balls and three circles on complex lines with center in a preceding small ball. Move centers by less than a quarter radius using ratios $1:2:4$ within charts, after a finite subdivision of the compact path. At chart changes work on a subball of the overlap. The finitely many powers give (P3). Zero data follow also by identity.

For $\lambda=e^{-2j}$ use
$$
        L_j=e(S_0^*S_0+\lambda)^{-1}S_0^* .
$$
Its norm is at most $Ce^j$ by minimizing $\|S_0 H-g\|^2+\lambda\|H\|^2$ and competing with zero. For $g=S_0H$ compete with $H$ instead. The minimizer has norm at most $\|H\|$ and the error has restriction norm at most $e^{-j}\|H\|$. Thus (P3) gives $|(L_j S_0-e)H|\le C e^{-\alpha j}\|H\|$.

Define $\langle r,\psi_j\rangle=L_j((Sr)|_{\rm start})-s_Y r$. Extend the Riesz representative by zero from $P$ to $\Sigma$. This linear construction uses neither the chamber inverse nor any putative matched input. It gives
$$
        |\langle\beta-Ta,\psi_j\rangle-Z(Y)|
                 \le Ce^{-\alpha j}(1+\|a\|).
$$
Taking $a=0$ and then arbitrarily large multiples of each unit input proves (P1), including the adjoint estimate. For $J$ symmetry average the rows with their reflections in the even problem since $Z,\beta$ are even and the chamber map intertwines the reflections. To keep local support use a $J$-invariant ball and patch.

## A legal return of the parametrization, with the entire edge jet retained

Keep $s=t+1/4$, $Y_0=y/b$, $Z_0=z/b$ and $L$ of (G). Choose its parameters strictly inside the bounds. On the positive signed side $s>0$ replace $X$ by
$$
 X_{\rm new}=X-\eta b L(s)
       (\sigma^2-Y_0^2-Z_0^2)\sqrt{4\sigma^2+Z_0^2}.
 \tag{P4}
$$
Use the positive real root. Leave $s\le0$ unchanged. Take $\sigma$ small and positive, then $\eta>0$ sufficiently small, with the scale $b$ chosen last. Both open signed sides are analytic. Infinite order agreement at the seam follows by flatness. The relative change is small even near the seam since $L(s)/s$ is bounded for fixed $\delta$. For fixed $\sigma$ the perturbation is small in $C^1$ as $\eta$ decreases. Geometry.md applies with strict margins including the fold, both rims, the entire hidden graph and both components. The signed side still varies in angle on a fixed orbit by taking $\eta$ small compared with the original nonzero variation there. Polynomial tangency to the jets again rules out all continuous rigid patches. At $b$ chosen by the same midpoint procedure the spectral bounds persist by the same box inclusions. The obstruction below applies at any fixed $b$ with the pocket thickness bound, irrespective of the full chamber spectrum.

Near the negative back pole the physical surface $\Sigma$ is now
$$
  x=-g+\eta b L(s)(\sigma^2-Y_0^2-Z_0^2)\sqrt{4\sigma^2+Z_0^2},
    \qquad s=1/4+\sqrt{1-Y_0^2-Z_0^2},
$$
with $g$ the *old* upper graph. In complex parameters $|Y_0|,|Z_0|<5\sigma$ the second formula has its regular branch and $g,L$ are analytic for small $\sigma$. A loop from zero winding once around $Z_0=2i\sigma$ only, avoiding the two branch points of the first root, changes just the sign in front of $\eta$. Approach from the origin to distance $\sigma/2$, circle at this radius and retrace. The path and small complex neighborhoods stay in the required small complex ball. Indeed the unmodified real pole has a ball of radius $c b$ meeting just this interface with $c>0$ independent of scale. It still works after shrinking for small perturbations. On this chain the image moves by $O(b\sigma)$ from the pole and the perturbation is $O(\eta b \sigma^3)$. Continue on the new determination to the real disk $Y_0^2+Z_0^2<\sigma^2$.

Over this disk the returned real sheet lies strictly to the **left** of the starting surface, hence in $E$. Together they bound an open pocket contained in $E$, Lipschitz since the difference has simple zero at the circle. Its maximal vertical thickness is at most $C\eta b\sigma^3$, taken strictly less than $\pi$. If $Z$ vanished throughout the returned sheet, the two real traces would give a Dirichlet mode on the pocket. The one-dimensional inequality on its vertical intervals makes the first eigenvalue strictly greater than one. Thus $Z$ would vanish in an open set and then throughout $E$, contradicting the nonzero incident wave and outgoing tail. Choose $Y$ in that disk where $Z(Y)\ne0$, for example the first such point in a fixed dense sequence. In fact any smaller open subdisk contains such points by real analyticity there. This finishes the construction.

The mechanism costs a fixed power of the norm even for smooth completions outside the little ball. The constants can depend on the completion through $Z$ and the chamber bound. Neither a uniform exponent in a degenerating family of charts nor a general obstruction on caps with single-valued continuation follows. The incident-wave input used in the pocket argument is only nonvanishing of the true exterior total. It would also work for other illuminations with that property.
