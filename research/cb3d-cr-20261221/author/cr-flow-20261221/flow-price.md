# Sharp cumulative price on shrinking supports for the physical Robin loss

## RT1. Statements

Let $\tau=\sqrt{\Phi}$ for the actual two Robin solutions at fixed $O$ and fixed impedance. Use the circular orthogonal geometry, coordinates and real graph convention of RA. Write $r$ for the radius near the circle, so $r=-v$ on the buried graph. A motion of scale $\eta$ in this chapter means an arbitrary smooth real graph change supported in $0\le r<4\eta$, flat at the joined edge. Purely interior compact supports are allowed. We will consider both these motions by themselves and motions with the unique small remote three-control retuning of the exact doublet. For the latter, measure the central graph cost or include the remote parameters in the graph norms. The two conventions have comparable estimates below. No far-field testing or incoming wave is changed.

**Theorem RT.** On each path of [flow-excursion.md](flow-excursion.md), for each $1\le m\le k_0$, uniformly along the path,
$$
    c_m\,\tau\,\eta^{m+3/2}
      \le \sup_{\|h\|_{C^m}\le1}|D\Phi[h]|
      \le C_m\,\tau\,\eta^{m+3/2}.                              \tag{RT.1}
$$
The supremum here is over velocities of the indicated scale. Both bounds hold either without the spectral retuning or with it. No parity restriction is needed for the upper bound. The lower bound already holds for real even velocities compactly supported in the working annulus on the central chart. Moreover on the complete-doublet paths one may attain the same order with velocities tangent to the family of exact reentrant jet identities, allowing flat supports to the seam.

The upper bound holds throughout a small $C^2$ ball of changes of that scale from each initial RA room, including motions that detune the spectrum when no restoration is used. Consequently any two such graphs in the ball obey
$$
        |\tau(\xi_1)-\tau(\xi_0)|
                     \le C_m\eta^{m+3/2}\|\xi_1-\xi_0\|_{C^m}.   \tag{RT.2}
$$
Thus over each complete halving on the paths the actual length in $C^m$ has order $\tau_{\rm start}\eta^{-m-3/2}$. This is also a lower bound up to a constant for any motion in the same ball attaining that loss decrease by these supports. Constants refer to the fixed choices made in RX and are independent of the room index.

**Necessary condition for a single infinite string.** More generally, suppose a sequence of the indicated smooth one-room geometries tends smoothly to a legal smooth limit at fixed exterior and impedance, with positive $\tau_n\to0$. Suppose that from step $n$ onward the changes are all confined to a shrinking collar $r<4\eta_n$ in one fixed smooth chart, $\eta_n\to0$. Allow additionally remote controls only if they follow a smooth local three-control restoration of a complete doublet, with invertible control derivative at the limit and supports disjoint from that collar. Then for every fixed $m\ge1$
$$
             \tau_n\le C_m\eta_n^{m+3/2}
                                 \|\xi_n-\xi_\infty\|_{C^m},      \tag{RT.3}
$$
where the norm can be taken on just the central changes. For successive halvings by steps in these supports,
$$
             \|\xi_{n+1}-\xi_n\|_{C^m}
                      \ge c_m \tau_n\,\eta_n^{-m-3/2}.           \tag{RT.4}
$$
In particular $\tau_n=o(\eta_n^K)$ for every fixed $K$ and no subsequence can satisfy $\eta_n\le C\tau_n^\beta$ for any fixed $\beta>0$. Absolute summability also requires summability of the right side of (RT.4) for each $m$. The analogous statements apply to continuous paths sampled at the levels, with lengths bounding endpoint distances. The assertion applies, in particular, if smooth convergence follows from the proposed summable graph costs and the limit retains the stated geometry. There is no assumption of a uniform positive loss on all legal rooms.

## RT2. A mixed local estimate with arbitrary full-face data

We first prove an adjoint estimate. The chamber near the observed rim has a transverse quadrant in the chart of RP2. In this argument only the metric at the edge and bounded first derivatives of the metric are used. In flattened Cartesian transverse variables and arclength $\sigma$, the leading divergence matrix in the physical weak form is the identity at the edge and $I+O(r)$ near it, with mass coefficient $1+O(r)$. These estimates hold uniformly for the indicated small $C^2$ graph changes. Let $u$ be a locally finite-energy adjoint solution in the room, with zero buried value and Neumann data $b$ on the exposed face, measured in physical area. Assume there are fixed bounds
$$
          \|u\|_{H^1(r<R)}\le C,\qquad
                        \|b\|_{L^2(\Sigma)}\le C.                \tag{RT.5}
$$
Only the data near the rim enter here. The equation is homogeneous inside $r<R$. The radius $R$ may tend to zero. We prove
$$
              \|u\|_{H^1(r<s)}^2
                         \le C'\big((s/R)^{3/2}+s\big),
                               \qquad 0<s<R/2,                  \tag{RT.6}
$$
for sufficiently small $R$.

Let $E(s)$ be the integral of the leading positive form over $r<s$, without the mass term. The transverse angular variable $\phi$ runs from the zero side to the loaded side. The sharp elementary inequality
$$
      \int_0^{\pi/2}|u|^2 d\phi
                       \le\int_0^{\pi/2}|\partial_\phi u|^2d\phi
$$
holds at a.e. fixed $r,\sigma$ by odd or even reflection and interval Poincaré, since the value at $\phi=0$ is zero. This gives the volume bound $C s^2 E(s)$ for the squared $L^2$ norm. The analogous squared trace norm at $\phi=\pi/2$ for $r<s$ is at most $C s E(s)$ by the fundamental theorem in $\phi$. The weak energy identity on $r<s$ follows by testing with the conjugate times radial cutoffs tending to the characteristic function, at almost every radius. There is no boundary term at the circle. On $r=s$ the real part of the flux pairing is bounded by
$$
        (s/2)(1+C s) E'(s).
$$
Indeed the identity-metric part pairs $u$ with $\partial_r u$ in measure $s\,d\phi\,d\sigma$. Use the angular inequality just given and $2AB\le A^2+B^2$ on $|\partial_\phi u|/s,|\partial_r u|$ in $L^2$ there. The $O(s)$ matrix error costs $O(s^2)E'(s)$ by the same angular bound and includes the longitudinal mixed terms. Thus
$$
 E(s)\le \frac{s}{2}(1+C s)E'(s)+C s^2 E(s)+C\sqrt{s E(s)} .
$$
Absorb a small fixed multiple of $E(s)$ in the last term by Young's inequality, leaving $C's$. For small enough $R$ this gives $E'(s)\ge(3/2) E(s)/s-C''$. Integrate the resulting inequality for $s^{-3/2}E(s)$ between $s$ and $R/2$, using (RT.5) there. This proves (RT.6) including the mass bound. In particular for $s\le C_0 R^3$,
$$
                      \|u\|_{H^1(r<s)}\le C_1\sqrt s .           \tag{RT.7}
$$
The estimate retains the physical transverse volume density and makes no separation assumption on the external loading.

For the adjoint used here take the Robin form with adjoint impedance and right side $\int_\Sigma \psi\bar z$ against a test $z$, with $\|\psi\|_2\le1$. Its actual Neumann data are $b=\psi-C^*\gamma u$. On a fixed small family near a smooth legal limiting room, the bounded inverse and trace immediately give (RT.5) for a fixed small $R$. On the RA rooms take $R$ a small fixed multiple of $a$. The adjoint inverse satisfies (RA.5) in the same scaled space for the room problem, by duality of the uniformly invertible bounded form there, since there is no sphere restriction in the room. The trace map is uniformly bounded in those norms. Hence (RT.5) holds, including the boundary-data bound, with constants independent of mass and passage scales. The same conclusions hold on the varied charts below. In using (RT.7) on (RX.1)–(RX.2) take $D>4$ in $\eta=a^D$, allowed in RX2.

## RT3. Motion and payment on the same true rooms

On each RA initial room the two normalized modes and the two real-input Robin solutions have $H^1$ norm at most $C\eta^2$ in $r<C_1\eta$ for any fixed $C_1$. This follows from (RA.3), the $O(a^\infty)$ local energy agreement with the smooth comparison $w$ and the inverse comparison of RA3, since $w=O(r^2)$ with gradient $O(r)$. The exponent $D$ is fixed first. Use extensions of the buried motions equal to the signed graph chart near the rays and tapered to zero before $r=10\eta$, equal to that chart for $r<5\eta$. The taper derivative multiplies a function vanishing at zero. Thus a $C^1$ graph change costs a uniformly bounded multiple of its $C^1$ size in Lipschitz charts. A $C^2$ graph change costs a bounded multiple of its $C^2$ size there also in the second derivatives, by the two vanishing Taylor entries. The estimates are valid uniformly for motions supported all the way to zero with flat joins. These extensions respect the entire exposed face pointwise. Changing from the wider extension of RA4 only changes the diffeomorphism used for the computation. The physical sets and the level matrix zero condition are identical.

In the retuned chart this localization strengthens (RA.6) to
$$
 \begin{split}
    |\lambda(\xi)|&\le C\delta^2\eta^4\|\xi\|_{C^1},\\
    |\lambda'(\xi)[h]|&\le C\delta^2\eta^4\|h\|_{C^1}.             \tag{RT.8}
 \end{split}
$$
To prove it, use the bordered problem on the initial member with the localized extension. The unnormalized modes on the changed tube have energy norm $O(\delta\eta^2)$. With remote parameters fixed the pulled mode change in global energy is thus $O(\delta\eta^2\|\xi\|_{C^1})$ by the bordered inverse, on a small uniform $C^1$ ball. The level matrix derivative contains both local mode factors there, giving the first bound by the same three-control contraction as in RA4. The small remote change costs $O(|\lambda|)$ in unnormalized global energy. The modes on the tube consequently still have local norm $O(\delta\eta^2)$, after letting both changes act. Differentiate the level matrix with respect to the direct central motion and invert the uniformly bounded remote matrix to obtain the second bound. All supports are in the authorized charts.

The argument of RA4 gives the uniform adjoint and direct bounds used in RT2 on the entire ball, also with no retuning if desired. The current Robin solutions have energy at most $C\eta^2$ in the changed tube. Indeed their difference from the initial solutions in (RA.4) is at most $C\eta^2\|\xi\|_{C^1}$, since the central perturbation pairs the small local initial field with locally controlled tests, and the remote perturbation costs $O(\delta^{-2}|\lambda|)$ by (RA.4). The same proof works with the remote parameters absent.

At the current chart differentiate the pulled variational equation with respect to a velocity $h$. Its load is unchanged. Test by the adjoint of RT2. This gives, for each Robin component and an arbitrary unit $L^2$ face test,
$$
 \left|\int_\Sigma D f_i[h]\bar\psi\right|
     \le C\|h\|_{C^1}\eta^2\sqrt\eta
                        +C\delta^{-2}|\lambda'(\xi)[h]|.           \tag{RT.9}
$$
Indeed the first term is the local derivative of the volume form, estimated with the two local energies, and the second is its remote part when present. The impedance has no derivative since the entire exposed face is fixed. Here one may test in pulled or physical variables by the uniform metric bounds. For $m\ge1$,
$$
                   \|h\|_{C^1}\le C_m \eta^{m-1}\|h\|_{C^m}
$$
by integration in $r$ from the outer edge of the support, also on the first angular derivative when $m\ge2$. Thus (RT.9) and (RT.8) give
$$
                  \|D f_i[h]\|_2\le C_m\eta^{m+3/2}\|h\|_{C^m}.   \tag{RT.10}
$$
This proves the upper bound of (RT.1). Integration on the straight central segment inside the graph ball, recomputing the remote controls when present, proves (RT.2) by the Hilbert norm formula $\tau=\| (H^{1/2}f_i)_i\|$. This also covers endpoints with $\tau=0$.

Take the paths in RX with their reentrant corrections supported in $r<\eta/2$ in the central chart. This is allowed by the first-list scale and subsequent scales in RX5. Their central motions are contained in the stated ball. Along them $|\partial_t\Phi|\ge c t\eta^3$ and $\tau\asymp t\eta^{3/2}$, whereas $\|\partial_t \xi\|_{C^m}\le C_m\eta^{-m}$. This already proves the lower bound with an actual tangent to the exactly restored family. Moreover $\partial_t\xi=h_\eta+o(\eta^{B/3})$ in $C^m$ by RX5, so (RT.10) permits replacing that velocity by the central annular profile, with only the corresponding retuning. Omitting that retuning as well changes the derivative of $\Phi$ by at most $C\tau\eta^4\|h_\eta\|_{C^1}=O(\tau\eta^3)$ by (RT.8)–(RT.9), negligible compared with $\tau\eta^{3/2}$. Normalization of the annular direction now proves both lower bounds of (RT.1).

A true halving has $\tau$ drop $(1-1/\sqrt2)\tau_{\rm start}$, giving the lower price by (RT.2). On the constructed paths any portion from that level to a later level has length at most $C_m t_{\rm start}\eta^{-m}$ by the graph speed estimate including the remote terms. This gives the asserted upper price for a halving. The estimates are in the original graph coordinates with no step-dependent renormalization of costs.

## RT4. A restriction on any smooth limiting payment

In the setting of (RT.3), continuity of the physical Robin problem on the fixed graph neighborhood gives loss zero at the limit. Thus each limiting Robin solution is real and agrees with the corresponding component of the actual smooth-obstacle total in the room by the physical gluing equivalence. It vanishes on the two transverse smooth faces and is smooth to the corner as a restriction of that physical field. Its first differential vanishes there since it annihilates both distinct tangent planes. Its local energy norm in radius $C_1\eta_n$ is consequently $O(\eta_n^2)$. If retuning is used, the complete doublet at the limit is spanned by these two restrictions, since their true pressures are independent and the dimension is exactly two. The same local bound holds on its fixed normalized basis.

Use the limit as reference for the localized argument of RT3 with $\eta=\eta_n$. All inverse constants now concern one legal smooth graph neighborhood and one fixed spectrum if used. In particular the factors $\delta$ in the proof can be set to one, working in ordinary energy norms. The implicit restoration is unique locally, so the actual remote parameters at every sufficiently late step are the functions of the central changes used there. All later central graphs agree with the limit off the specified shrinking collar. Adjoints satisfy (RT.7) with $R$ fixed. Hence (RT.2) holds throughout this sufficiently late tail ball relative to the limit. Comparing step $n$ with the limit gives (RT.3), and comparing with the next step gives (RT.4). These estimates do not need any uniform inverse over the different finite constructions of RX.

This obstruction concerns **shrinking tail supports** and the specified retuning. It does not apply to independently varying remote controls or to a descent with a fixed-size active arm. Even for motions approaching the circle it leaves open the regime where the loss is smaller than every power of the remaining support size.
