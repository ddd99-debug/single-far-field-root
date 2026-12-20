# Two actual levels within little-oh of the cubic scale

HM author theorem. Combine the tangent housing of gate-sign.md with the true mirror opening of throat-sign.md. Here we test **the full complex column of the pure plane**, including all its fixed real projections at once. The sign comparison and the reflection in throat-reflect.md are used on normalized actual fields. The result concerns two different spectral dimensions near one, not just two Rayleigh upper bounds.

## 1. Hypotheses and conclusion

Take one mouth $P_1=0$ and parameter $\epsilon$, at unit wavenumber. Use the first two items of throat.md §1 with $L=1$, including $MC\subset H$ for the actual positive chamber $C$. For simplicity take the physical positive chamber connected through the opening, as in the example. In addition assume the following outer housing.

1. A fixed bounded housing contains the pair. The outer sheets converge to the boundary of a smooth bounded body $D$ in $x>0$ tangent to the mirror at zero only, and its reflection. On an exterior collar off zero of every wall patch of $\partial D\setminus\{0\}$ the unbounded joint fluid and its true exposed wall converge smoothly to the outer fluid and wall there. The reflected version holds at $MD$. The open unbounded exteriors converge on compact subsets off the limiting walls: compact subsets of $E_*=\mathbb R^3\setminus(\bar D\cup M\bar D)$ are eventually in $E$, and compact subsets of the two open filled limit bodies are eventually missed. Assume $E_*$ connected.
2. Every genuine own negative wall away from the window is inside $\bar B_\epsilon$, the visible plane contains $r>\epsilon$, and the true mixed restriction and boundary decomposition are those of throat-sign.md. The entire chamber is kept in the positive half. Its passages, spectrum, topology and the scale of all its interior degenerations are unrestricted. The mixed domain has the individual regularity assumed there.

At a matching sequence with $\epsilon\to0$ both of the following are necessary.

* On $|X|=2\epsilon$ **every real projection** of the even continuation $\mathcal U$ of the negative-side total has $L^1(d\omega)$ norm growing faster than any inverse power of $\epsilon$, uniformly in the phase. The corresponding chamber restrictions have this growth in $L^2(C)$.
* There are numbers $\eta_\epsilon\to0$ such that the Dirichlet spectral projection of $C$ on
$$
                       [1-\eta_\epsilon\epsilon^3,\ 1+\eta_\epsilon\epsilon^3]
 \tag{S1}
$$
has rank at least two, also in the $J$-even subspace when that symmetry is imposed. In fact it captures the two-dimensional space of restrictions to $C$ of the real quadratures of the **same physical field**, up to $o(1)$ relative error in operator norm on that space.

## 2. The plane atom rules out a weak phase

The actual common exterior solutions, extended by zero from $E$, are bounded in $H^1$ on any fixed housing ball. Indeed otherwise normalize by a divergent volume $L^2$ norm on such a ball with a spare exterior annulus. The zero extensions have bounded energy by Caccioppoli and the exterior annulus representation, as in separator.md and gate-power.md. The normalized incident amplitude tends to zero. The imaginary flux and outgoing representation on the free annulus show that the normalized limit is outgoing with zero far field (equivalently use the optical theorem after normalization). The limit is zero on $E_*$ by Rellich and continuation, zero in the limiting bodies by the compact-set hypothesis, hence zero a.e., contradicting strong volume compactness. Without normalization the same argument extracts the actual incident plane plus an outgoing limit on $E_*$, zero on the limiting walls off the contact by boundary regularity. In particular the far fields stay bounded in $L^2$ and converge along the subsequence. There is no assumption on resolvent bounds inside the hidden chamber.

Write $w=\Re(\alpha\mathcal U)$, $|\alpha|=1$, even in $x$ outside $B_\epsilon$. Suppose $\int |w(2\epsilon\omega)|d\omega$ were bounded by some inverse power on a subsequence, even with varying phases. As in throat-far.md §3 use a real orthonormal spherical basis. Its degree-$l$ coefficients in radius are
$$
                     (d_{lj}+a_{lj})j_l(r)+b_{lj}y_l(r)
$$
where $d_{lj}=4\pi\Re(\alpha i^l)Y_{lj}(e_3)$ and $a,b$ are the real part and the negative imaginary part of the rotated outgoing coefficients. Their squared sum is bounded by the true far-field bound. The entire regular part is uniformly bounded on compact sets with all fixed derivatives by the plane-wave expansion and the $L^2$ Herglotz representation of the $a$ part. For the singular terms we have at $s=2\epsilon$
$$
               |b_{lj} y_l(s)|\le C\sqrt{l+1}\,\epsilon^{-P}
$$
for some fixed $P$ by the angular sup estimate for a harmonic and our assumed $L^1$ bound. The small-argument last-term estimate of throat-far.md, with a fixed compact radial interval in $(0,\infty)$ in the numerator, gives
$$
              |y_l(r)/y_l(s)|\le C (s/r)^{l+1}
$$
there, by the same finite Hankel formula. Thus all singular orders above a fixed $L>P+1$ tend to zero together on compact annuli. After extraction the real component converges locally off zero to an entire regular field plus finitely many singular Neumann harmonics. The regular field is a nonzero real plane component plus a smooth-space Helmholtz wave with an $L^2$ angular density. It cannot be identically zero: the two antipodal atoms of a real projection of the incident plane cannot be canceled by an $L^2$ density.

The limit is even in $x$ and vanishes on $\partial D\setminus\{0\}$ because it agrees with the projected exterior limit there from the open exterior side. If there is any singular term, multiply by $r^{l+1}$ for the highest singular degree $l$ and approach zero along this smooth wall. The leading harmonic is even and vanishes on the entire equator since the tangent plane is $x=0$. Its value and normal derivative therefore vanish on that plane, impossible. If no singular term occurs, the same argument at the lowest Taylor degree gives the identical contradiction. This proves the first growth claim on the small sphere.

Let $L_\epsilon=\int |w(2\epsilon\omega)|d\omega$ and $M_w=1+\sup_{|X|=1/2}|w|$. In fact
$$
                         M_w=o(\epsilon^n L_\epsilon)
                            \quad\text{for every fixed }n .
$$
Use the same estimates with $1+L_\epsilon$ in place of the power bound, splitting after any fixed $l>n+1$. Low coefficients are bounded by the far-field estimate independently of $\epsilon$. Hence (N3) of throat-sign.md applied to the two signs of this projection with $M_w$ gives
$$
       L_\epsilon\le C(M_w+\epsilon N),\qquad N=\|w_A\|_{L^2(C)},
       \qquad w_A=\Re(\alpha U_A).
$$
Here $w_A$ on the negative side agrees with $w$. In particular $N$ grows faster than any power and $M_w/N$ is smaller than every fixed power. All claims hold sequentially for arbitrary phases.

## 3. The small trace at the window

Write $v=w_A/N$. Apply the bounds preceding (N3) to the two signs, now with their **common** denominator $N$. On every fixed scaled ball, $V(X)=v(\epsilon X)/\epsilon$ is bounded in sup and in local energy through the two halves. Outside the scaled unit ball the negative continuation tends to zero smoothly on fixed annuli. Indeed the bounds give harmonic compactness, while each fixed spherical coefficient tends to zero by the far-field bound and the superpolynomial denominator, even with the factor $\epsilon^{-l-1}$ for a singular order.

We now use the two-sign proof of throat-reflect.md §§1–2, with one modification. The common normalization by $N$ gives the same local bounds (T1) there for both signs since each chamber norm is at most $N$. In its §1 the proof through the contradiction of two disjoint positive harmonic limits uses only these upper bounds, the local energy estimate and the maximum comparison. Thus after extraction one sign tends to zero on fixed scaled balls in sup and local energy. This assertion also allows both signs to tend to zero. For clarity, the two separate extensions have bounded local energy by the sign test with radial cutoffs. On the positive exterior of the scaled unit ball their limits are subharmonic with growth at most $C x+C/r$ and zero trace on the plane. If both survived, the first Dirichlet spherical moment divided by $r$ would have strictly positive limit for each by the convexity and shell lower bound in that proof. The rescalings at infinity would have two disjoint positive harmonic limits, impossible.

The remainder of the argument there through the estimate of the negative energy $A_-$ now applies **without any sign norm ratio**, since our common normalization gives precisely the required small opposite sign and the bounded other sign. Explicitly take the scaled positive chamber $C'$, the actual scaled negative fluid $D_-$ and $Z(X)=V(MX)$ on $C'$; the latter is permitted by the hidden-fluid hypothesis. In the notation
$$
 E_L(f,g)=\int_L(\nabla f\cdot\nabla g-\epsilon^2fg),
 \quad A_-=E_{D_-}(V,\chi V),
$$
where $\chi$ is a nonnegative radial cutoff one on $B_2$ and zero off $B_3$, testing on both sides by $\chi V$, then by the reflected positive-chamber test on the negative side, gives $A_-=E_{C'}(Z,\chi V)$. After choosing the negligible sign to be negative, the positive-part test with the actual negative-side $\chi V_+$ and the positive-side $\chi Z_+$ gives $A_-+E_{C'}(V,\chi Z)\le o(1)$. These tests have matching aperture traces and the latter inequality uses the convex truncation explained there. The two chamber expressions differ by $o(1)$ on the cutoff annulus by smooth decay of $Z$. Consequently the zero extension on the negative open half-ball has $H^1$ norm $o(1)$ on $B_2$, by the gradient bound and Poincaré from the observed annulus. Taking the plane trace yields in physical units
$$
                   \|v\|_{L^2(I)}=o(\epsilon^2).                 \tag{S2}
$$

## 4. The entire low spectral space

Put $L=-\Delta_C$ with the full Dirichlet form, and $\Pi=\mathbf1_{[0,2]}(L)$. If $g\in\operatorname{ran}\Pi$ has $L^2$ norm one, then
$$
        |(L+1)g|\le C_0,\qquad
        |g|\le C_0(1-e^{-x}),\qquad |\partial_\nu g|\le C_0\text{ on }I .
$$
Indeed $\|(L+1)^2g\|_2\le9$. Comparing the resolvent with the full-space positive Yukawa kernel as in separator.md §5 gives the first bound, uniformly in dimension of the spectral subspace. The second follows by comparison in the positive half-space, since $(-\Delta+1)(1-e^{-x})=1$. The final assertion uses Dirichlet regularity on the open flat aperture and then its one-sided linear barrier. For complex functions use real projections. None of these steps differentiates an unknown wall of the chamber.

By bilinear Green on $C$,
$$
           \left|\int_C v(L-1)g\right|
                 =\left|\int_I v\partial_\nu g\right|
                 \le C\epsilon\|v\|_{L^2(I)}
                 =o(\epsilon^3).
$$
The weak formula follows also by testing the equation of $v$ with $g$ and using the boundary term only on the aperture in testing the equation of $g$. The physical $v$ has zero trace on the real faces. Remove the finitely many smooth rims of the window by logarithmic cutoffs in energy, as in oblique.md §3. For each individual body $v$ is bounded, the removed gradient cost tends to zero, and the last boundary bound gives convergence on the open disks. Equivalently for piecewise smooth Lipschitz rooms use the full $L^2$ normal trace estimate of ports.md. Taking the supremum over this whole spectral band gives
$$
                 \|(L-1)\Pi v\|_2=o(\epsilon^3).              \tag{S3}
$$
The supremum and little-oh are uniform over normalized real phases by the preceding sequential arguments.

For completeness, $\|(1-\Pi)v\|_2=o(1)$. On $C$ use a cutoff $\theta$ zero on $B_{2\epsilon}$ and one off $B_{4\epsilon}$. The difference from $v$ is $O(\epsilon^{5/2})$ in $L^2$ by the scaled local estimates, and $\theta v\in H^1_0(C)$.
 Its equation residual $-2\nabla\theta\cdot\nabla v-v\Delta\theta$ has $L^2$ norm $O(\epsilon^{1/2})$ by the same local energy and the cutoff derivative bounds. The spectral theorem outside $[0,2]$ proves the claim. Now take $\eta_\epsilon$ decreasing sufficiently slowly in (S1) so (S3) divided by $\epsilon^3\eta_\epsilon$ tends to zero. The relative spectral error then tends to zero on every normalized real combination. The two real restrictions are independent, by continuation in the true own exterior and the nondecaying real projection of the plane. This proves injectivity of the projection on their two-dimensional real space, including the stated parity assertion.

In particular no single extremely well tuned sign-changing mode suffices under these outer hypotheses. A two-dimensional near-resonant cluster with the required scale, both returned physical phases and uncontrolled passages is still a real possibility as far as this spectral test is concerned.
