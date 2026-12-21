# Separating an ordinary velocity and a transverse carrier without radial moments

## OM1. The actual lower bound

Use the finite MV2 initial chambers before reentrant restoration, with the same angular symmetry, full chamber doublet, physical radius and fixed exterior. The argument also works at the restored MV2 bases. Keep the four-power coefficient fixed as in MV. Use RP2 coordinates in physical units
$$
    u=(\rho-b-x_{\rm phys})/\sqrt2,\quad v=(\rho-b+x_{\rm phys})/\sqrt2,
           \quad \sigma=b\theta,\qquad
    u=X+B(V,\sigma),\quad v=V+B(X,\sigma),\qquad
      (X,V)=(r\sin\phi,-r\cos\phi).
$$
Here the upper-case pair gives the flattened meridian, $B$ the signed graph, and the physical reentrant sector has $0<\phi<\alpha=3\pi/2$. The reference exposed ray has $\phi=\pi/2$. For the actual intersection total use $\widetilde Y=\sqrt{\rho/b}\,Y$. The common quadratic term of the local comparison and exterior is $-G(\sigma)uv$. Set
$$
         \mathcal L=1+\frac1{4b^2}+\partial_\sigma^2,\qquad
               \omega=\Im(\bar G G').
$$
Primes denote arclength derivatives. The choices of U2 and FA2 give nonvanishing $G$ and a direction derivative with just two simple zeros, at the reflection axes. Indeed the two leading functions in the normalization approximate a nonzero constant and a nonzero multiple of $\cos\theta$ in fixed smooth norms, with symmetry preserved. A constant real nonsingular basis change multiplies their determinant by a nonzero constant.

Take $\eta=a^D$ with $D>4$ fixed sufficiently large, and $t=\eta^{B_*}$ with fixed sufficiently large exponent. Consider the following single-scale perturbations.

1. Allow a real graph motion $tL(r/\eta,\sigma)$ on the buried wall together with its mirror, with any fixed smooth real $L$ compactly supported in a fixed positive annulus. Put $F(x,\sigma)=-x L(x,\sigma)$. There are **no moment conditions**. No spectral restoration is required.
2. The proof also handles a simultaneous real motion whose physical first and slow second variations have the input specified in OM2. In that input the additional complex side value is $t\eta^3 B_c(x,\sigma)$, and $R=\Im(\bar G B_c)$ is its transverse part. For type 1 alone take $B_c=0$. An independent prescribed load would not be a physical perturbation.

**Theorem OM.** For any such fixed profiles with $(F,R)\ne(0,0)$ there is a constant $c>0$ such that on every sufficiently late chamber after the buried motion, for every smooth flat exposed height $h$ in the low norm neighborhood of MV4,
$$
                \Phi_{\rm new}(h)\ \ge\ c\, t^2\eta^7.            \tag{OM.1}
$$
The ball uses $\|h\|_{C^2}\le a^K$ with $K$ sufficiently large. The pressure, area and impedance are recomputed on each graph with the same true external wave. Only a compact subannulus in $r/\eta$ is needed to witness the obstruction. Its location and the constants need not be uniform over changing profiles. No jet condition on the perturbed field is assumed.

The Mellin symbol of the transverse effect of a real velocity vanishes on an arithmetic progression where the independent transverse boundary effect remains visible. Even simultaneous choice of an arbitrary fixed real profile depending on angle and radius cannot cancel a nonzero compact transverse effect. The progression is used only on a limiting meromorphic identity, not to read unbounded moments of a physical approximation.

## OM2. Input and localization

The changes are smooth, small by sufficiently high powers of $\eta$ in $C^2$, supported on the buried annulus with its mirror. They have extensions away from the observed ray and are small in the supported forms of MV4. The intersection is fixed after this while the exposed graph moves. Put $x=r/\eta$, $y=\log x$. The term to be observed is $t\eta V_\eta$ in the weighted field. It solves the homogeneous physical equation of the original reentrant exterior with outgoing condition and no incident part, with boundary values supported on the annulus on both edges and equal by reflection. In the weighted variable the values of $V_\eta$ are
$$
 G F+\eta^2\left(-\frac{x^2}{12}(\mathcal L G)F+B_c\right)
                              +o(\eta^2).                         \tag{OM.2}
$$
The error is in scaled $C^1$ norms, and the functions are smooth with common compact radial support in $0<x<\infty$. On compact annuli in a fixed interior subcone about $\phi=\pi/2$ require
$$
    \widetilde Y_{\rm new}=\widetilde Y+t\eta V_\eta+o(t\eta^3)
                                                               \tag{OM.3}
$$
in scaled $C^1$ including first derivatives in the scaled meridian. Value accuracy with a polynomial loss on the first derivative also suffices if $B_*$ absorbs it below.

Here is a check for the ordinary velocity. On the initial chambers the local energy approximation on $V_{3a/4}$ in RA3 and MV2 is better than every power of $a$. It compares with the smooth chamber pair on the chamber part and $Z$ on the exterior. Their Taylor jets agree and their values are zero on the cut. At radii comparable to $\eta$ the actual weighted total has the common Taylor expansion to every fixed order in scaled smooth norms. Use balls of radius comparable to $\eta$, with boundary estimates on the buried side and interior estimates across the cut. For the latter subtract the common Taylor polynomial through sufficiently high degree. Its differential error has the corresponding Taylor bound, and the $L^2$ error is bounded by the physical energy approximation and smooth Taylor remainders. Only fixed powers of $\eta^{-1}$ are lost. In particular the trace on the reference ray is smaller than all powers. This also follows from MV3 at a restored base.

The graph derivative on $I$ is minus the velocity times the coordinate derivative. We have
$$
       \partial_u \widetilde Y|_{v=-r,I}
              = rG-\tfrac1{12}r^3 \mathcal L G+O(r^4).            \tag{OM.4}
$$
Indeed in the physical meridian the quartic particular term is $(\mathcal L G)uv(u^2+v^2)/12$. The degree-four pure harmonic permitted by mirror evenness is proportional to $\Re(u+iv)^4$ and does not affect the cubic side derivative. The graph starts at degree three. The analogous normal derivative on the exposed ray from the room to $E$ is $-r G+r^3\mathcal L G/12+O(r^4)$ with the weighted convention. Thus differentiation gives (OM.2) including its sign.

Extend the velocity into the tube away from the observation subcone, with $C^j$ cost $O_j(\eta^{-j})$. In the pulled form of RA3 the derivative and second derivative costs are $O(\eta^{-1})$ and $O(\eta^{-2})$ since the scaled norm controls ordinary energy in this tube. The reference field is bounded in that norm by RA3. Thus the inverse persists and two derivatives have polynomial costs by differentiation. Subtracting the transported gradient gives the outgoing Eulerian derivative with the data just calculated. In the observed subcone the transport is zero. The error after linear approximation is $O(t^2\eta^{-C})$ in scaled $C^1$ by interior estimates, with a finite fixed power $C$. Taking $B_*$ large gives (OM.3). These estimates also verify the hypotheses about form perturbations in MV4. They do not require a uniform ordinary energy inverse in the degenerating reservoir.

## OM3. A limit removing the low reentrant powers only from the tests

Use $\mathcal D=\partial_y^2+\partial_\phi^2$. On $r<c a$ the weighted field satisfies
$$
 \int\left(|V_\eta|^2+|\partial_yV_\eta|^2+
       |\partial_\phi V_\eta|^2+r^2|\partial_\sigma V_\eta|^2\right)
                       \,dy\,d\phi\,d\sigma\le C.                 \tag{OM.5}
$$
Lift (OM.2) in a fixed scaled annulus next to the sides. Its energy is bounded. The equation for the difference has bounded scaled dual norm by the local control in RA3. Apply (RA.5), and for the first integrand use side Poincaré for the difference from the lift. The smooth cofactor and changes of variables have uniform bounds.

Consequently on bounded rectangles
$$
              V_\eta\rightharpoonup G P_F,\qquad
   \mathcal D P_F=0,\quad P_F|_{\phi=0,\alpha}=F .
$$
Convergence is weak in $L^2(d\sigma;H^1(dy\,d\phi))$, hence also for traces on $\phi=\pi/2$. Exhaustion gives the global finite strip norm of the limit. In the weak equation the angular term tends to zero by its factor $r^2$ and (OM.5), the meridian perturbation tends to zero and side data converge to $G F$. The homogeneous difference has zero side values and vanishes by the strip energy test. This identifies every subsequence.

Define the real field
$$
  T_\eta=\eta^{-2}\Im(\bar G V_\eta)+
                     \tfrac1{12}\omega' x^2 P_F .
$$
We assume no uniform bound for $T_\eta$. Its side values are $R+o(1)$ on the input annulus, zero elsewhere. The limiting source for $\mathcal D T_\eta$ against zero-side tests will be
$$
        f=x^2\left(\frac{\omega'}3(\partial_y-2)P_F
                                  -2\omega\partial_\sigma P_F\right).
                                                               \tag{OM.6}
$$
Indeed the weighted equation in physical coordinates is given by
$\Delta_{u,v}+1+1/(4\rho^2)+(b^2/\rho^2)\partial_\sigma^2$.
After flattening, in the equation multiplied by $r^2$, the leading transverse part is $\mathcal D$, the angular and scalar part is $r^2\mathcal L$, and the order-$r^2$ meridian perturbation has **real coefficients independent of $\sigma$**. In scaled Cartesian coordinates $(Z_1,Z_2)=(X,V)/\eta$ it is
$$
       -3\eta^2 x^2 B_3
       \left\{\partial_{Z_1}(x^2\partial_{Z_2})+
                    \partial_{Z_2}(x^2\partial_{Z_1})\right\},
$$
where $B_3$ is the physical cubic. This follows from the off-diagonal entries $B'(V),B'(X)$ of the chart differential with determinant $1+O(r^4)$. In strip divergence form the transverse matrix is identity plus $r^2$ times a bounded real matrix in $\phi$ plus $O(r^3)$. One may multiply by the determinant to use this form. Angular differentiation at fixed physical $(u,v)$ becomes $\partial_\sigma$ plus $O(r^5)(\partial_y,\partial_\phi)$ since angular variation of the graph starts at degree six. The potential and angular coefficient errors are $O(r^3)$ in the multiplied equation with bounded differentiated quotients at the needed orders.

Divide by $\eta^2$ and take the imaginary pairing. The order-two transverse perturbation vanishes in the limit because $\Im(\bar G G)=0$ and $P_F$ is real. The angular and scalar contribution with the negative sign is
$-x^2(\omega'P_F+2\omega\partial_\sigma P_F)$ after angular integration by parts. Adding the explicit correction gives (OM.6) by $\mathcal D(x^2 P_F)=4x^2(1+\partial_y)P_F$. These calculations need first derivatives in $y,\phi$ only. For the pure angular term integrate twice in $\sigma$. In mixed terms the extra positive powers of $r$ absorb the factor $1/r$ permitted in (OM.5).

To justify an observation of this limit, set
$$
   J(\xi)=\xi\prod_{j=1}^{18}(\xi^2-(2j/3)^2).
$$
For arbitrary smooth compactly supported $h_0(y,\sigma)$ take the finite-energy solution
$$
      \mathcal D\psi=J(-\partial_y)h_0\,\delta_{\pi/2}(\phi),
                    \qquad \psi|_{\phi=0,\alpha}=0.
$$
The strip inverse exists by side Poincaré. This test and its first derivatives including fixed $\sigma$ derivatives have exponential tails of rate at least 12 in $|y|$. Indeed sine expansion gives the convolution on the line with $-e^{-\mu_j |y|}/(2\mu_j)$, $\mu_j=2j/3$, times the sine evaluation. Outside the support the first eighteen terms vanish by the two moment identities in the test. The rest converge with all derivatives at positive distance from the support in $y$. On compact rectangles $\psi$ is piecewise smooth up to the observation line with the first derivative jump, by the ODE or local regularity.

Use a cutoff identically one below $c a/2$ in $r$, zero above $c a$, with bounded $y$ derivatives. Green's identity testing $T_\eta$ against this cut off $\psi$ gives
$$
 \lim_{\eta\to0}
   \int T_\eta(y,\pi/2,\sigma)J(-\partial_y)h_0\,dy\,d\sigma
       =\int f\psi+\int_{\phi=0,\alpha} R\partial_N\psi .          \tag{OM.7}
$$
Here $N$ is the outward strip normal. The upper cutoff commutator on the unperturbed strip operator costs
$O(\eta^{-2}(\eta/a)^{12})=o(1)$ by (OM.5), also for the explicit correction since $x^2\le C\eta^{-2}$ in the range. The lower cutoff can first be taken to $-\infty$ on each member by integrability. In the perturbed weak equation the divided terms have bounds by a constant times the $L^2$ norms in (OM.5) paired with $x^2$ times the test and its fixed derivatives, using at most one transverse derivative of the test. These are uniformly integrable on the tails by exponential decay. Terms with an additional $r$ tend to zero. Approximation in the weak form and the standard trace inequality across the interior ray justify the test with its derivative jump. On each fixed compact rectangle the weak convergence and (OM.6) give the asserted limit. Thus no pressure or energy behavior at infinity of an infinitely extended chamber has been presumed.

There is a convenient ordinary strip solution realizing the right hand side. Let $Z_*$ solve
$$
        \mathcal D Z_*=J(\partial_y) f,\qquad
        Z_*|_{\phi=0,\alpha}=J(\partial_y)R
$$
with finite strip energy. To check the source belongs to $L^2$, outside the support of the data expand $P_F$ in the decreasing exponentials on the two ends by the same sine basis. Multiplication by $x^2$ shifts exponents by 2. All nondecaying terms have shifted exponents on the grid killed by $J$, including zero from degree $j=3$ at $+\infty$. The remaining terms decay exponentially with their fixed derivatives. Thus the specified solution exists by lifting and the strip energy inverse. It is smooth and exponentially decaying with fixed derivatives at both ends, for example by the same convolution, allowing polynomial factors at resonance. Now restrict $h_0$ in (OM.7) to $J(-\partial_y)h_1$ with arbitrary smooth compactly supported $h_1$. Test the equation for $Z_*$ against the finite-energy solution with source $h_0\delta_{\pi/2}$. This test already has the 12-rate bound, so all integrations by parts transferring $J$ off $f$ onto this test have zero end terms. The new test after the transfer is exactly $\psi$ by commutation on the strip. Thus the right hand side in (OM.7) is $\int Z_*(y,\pi/2,\sigma)h_0\,dy\,d\sigma$ for these choices. In particular if it vanishes for every $h_1$, then $J(\partial_y)Z_*|_{\phi=\pi/2}=0$. This forces the trace to vanish by Fourier transformation since it is in $L^2$ and the multiplier has only finitely many zeros. The second application of the polynomial avoids using integration by parts against growing powers paired with low decaying modes.

## OM4. The separating computation

If $Z_*$ has zero trace on the observation ray we prove $F=0$ and $R=0$. Use the transform
$\widehat f(z)=\int e^{-zy}f(e^y)\,dy$, writing $f$ with radial argument for this formula. The symmetric harmonic strip extension of $F$ has transform $A_z(\phi)\widehat F(z)$ on $\Re z=0$, where
$$
             A_z(\phi)=\frac{\cos(z(\phi-\alpha/2))}
                                  {\cos(z\alpha/2)}.
$$
The bracket $J(\partial_y+2)P_F$ decays at both ends sufficiently fast to take its transform also at $\Re z=-2$. In fact the exponents shifted by 2 on the growing side of $x^2 P_F$ are killed as in OM3, and the first unkilled terms there have strict decay for this product. Its transform before multiplication by $x^2$ is $J(z+2)A_z\widehat F(z)$ by continuation from the imaginary line, with removable poles. Transform the equation for $Z_*$ at $z+2$ with $\Re z=-2$. The right hand side is therefore
$$
 \frac{J(z+2)}{3} A_z(\phi)
                   \big((z-2)\omega'\widehat F-6\omega\partial_\sigma\widehat F\big).
$$
Solve the angular equation with its actual two side values. Since the action of $\partial_\phi^2+(z+2)^2$ on $A_z$ is $4(z+1)A_z$, the trace of $Z_*$ at the observation ray has transform
$$
 J(z+2)\left[
 m(z)\big((z-2)\omega'\widehat F(z)-6\omega\partial_\sigma\widehat F(z)\big)
                 + A_{z+2}(\pi/2)\widehat R(z+2)\right],           \tag{OM.8}
$$
where
$$
       m(z)=\frac{A_z(\pi/2)-A_{z+2}(\pi/2)}{12(z+1)}
             =\frac{\sin(\pi z)}{6(z+1)\sin(3\pi z/2)} .
$$
Use nonexceptional values first. The compact inputs have entire transforms, so if the trace vanishes the bracket in (OM.8) is identically zero as a meromorphic function, for each angle. One may first test against angular functions and then use smoothness. The polynomial has canceled from this identity. No transform of an uncontrolled physical field at a negative real argument is used.

Now set $z=-5-2j$, $j\ge0$. At every one of these points $m(z)=0$ and $A_{z+2}(\pi/2)\ne0$. It follows that
$$
              \int_0^\infty x^{2+2j}R(x,\sigma)\,dx=0,
                        \qquad j\ge0.                           \tag{OM.9}
$$
The polynomials in $x^2$ are dense on any compact positive interval, by ordinary polynomial approximation after this one-to-one change. Therefore $R=0$. For the other term evaluate the resulting differential equation on $\Re z=0$ away from isolated exceptional points. On any interval on which $\omega\ne0$ one has
$$
        \widehat F(z,\sigma)=c(z)|\omega(\sigma)|^{(z-2)/6}.
$$
Its boundedness at a simple zero forces $c(z)=0$. Hence $F=0$ by continuity and Fourier uniqueness. This proves the separation.

## OM5. Back to the normal minimum and the actual Robin problem

If $(F,R)\ne(0,0)$ choose a fixed compact smooth test $h_1$ giving a nonzero right hand side in (OM.7) with $h_0=J(-\partial_y)h_1$. Work just on a slightly larger fixed compact $y$ interval. Here we may minimize the modulus of the **physical** changed intersection total in the reference normals up to distance $c\eta$. For this paragraph use $S_\eta$ for the signed minimum value with the orientation of (MV.1). The comparison and (OM.3) give
$$
  -\frac{|G|\, S_\eta}{t\eta^3}
       = \big(1+O(\eta)\big)
          \left(\eta^{-2}\Im(\bar G V_\eta)
                  -\frac{x^2}{12}\Im(\overline{\mathcal L G}\,V_\eta)\right)
                   +o(1)                                         \tag{OM.10}
$$
in the following precise sense. The first factor is smooth with its reciprocal uniformly $1+O(\eta)$ and the last error tends to zero in $L^2(dy\,d\sigma)$ on the interval. We do not pass a variable factor through a distributional limit of unbounded functions.

Indeed $V_\eta$ is at most polynomially large there through any fixed finite order by interior ball estimates and (OM.5). The old value at the reference point is smaller than all powers. Its normal derivative in the weighted variable is as in OM2. At a small fixed multiple of $\eta$ the old second normal derivative remains bounded by the scaled Taylor comparison. The true first variation changes these estimates by $O(t\eta^{-C})$ for a fixed power through the needed derivatives. Interior estimates also give this bound for second derivatives from (OM.3) in an interior subcone, shrinking the observation neighborhood. With $B_*$ large the convexity argument (MV.5) thus applies locally, with lower bound $c'\eta^2$, and locates the minimum a distance $O(t\eta^{-C'})$ from zero. In the signed projection the first-order change in the normal variable is parallel to the old derivative, so it contributes zero. All quadratic errors are $O(t^2\eta^{-C''})$ with fixed finite loss, negligible compared with $t\eta^3$. Equivalently take the imaginary pairing with the old physical unit normal derivative, using its smooth closeness to the new unit direction and the stated displacement bound. The weight is positive at real points. Multiplication of the derivative by the weight adds a multiple of the old value, smaller than all powers. Substituting (OM.4) on the exposed side gives (OM.10) with the old exact positive normalization left outside, since the next term after dividing by $r$ costs $O(\eta^3)$ and the trace of $V_\eta$ is bounded in $L^2$. No bound on the pointwise size of $\eta^{-2}\Im(\bar G V_\eta)$ independent of $\eta$ was assumed.

The second term in parentheses tends weakly to $\omega' x^2 P_F/12$ by OM3. The parentheses thus have a pairing bounded away from zero by (OM.7). By Cauchy–Schwarz and the uniform lower bound on the scalar normalization,
$$
                \|S_\eta\|_{L^2(dy\,d\sigma)}
                                      \ge c t\eta^3 .
$$
The physical measure is comparable to $\eta\,dy\,d\sigma$ on this interval. Every tested graph lies in the minimized range by choosing $K>D+1$. Its true intersection trace therefore has $L^2$ norm at least $c t\eta^{7/2}$. No control at the very edge by the new perturbed Taylor expansion is required.

For clarity the lower inequality from MV5 remains uniform after the additional buried changes. Carry the original modes through both maps, using disjoint supports for the changes near the tested annulus or composing the maps. The carrier and ordinary supports can be kept a fixed scaled distance from the exposed ray. Ordinary initial mode energy in these supports is bounded by MV2 and (RA.3), and their $H^2$ costs at most a power by the local DD estimates. Thus the form changes are small in the scaled norm and the transported modes satisfy (MV.7) again. The regular parts therefore have the same uniform ordinary estimates in the proof of (MV.9). The local $C^2$ bounds, collar widths in the fixed layer, right angle and the chart sign margins are unchanged up to uniform constants. At each fixed member near the exact edge the extra perturbation vanishes; the energy decay argument of MV5 still applies. The physical intersection trace is in the energy trace class there. The lower comparison in (MV.8) requires only that class, using its Green identity with $W$ and the two impedance fields. This proves (OM.1). In particular this observation is a lower bound for the **actual** recalculated objective, not the loss of a linearized trace.

## OM6. Physical joint exclusion

Use RC on the MV2 **initial** finite members. Fix smooth compact profiles on $1<x<2$ for an ordinary component $tL$, its optional $t\eta^2 P$ correction and the tensor
$$
                  \begin{pmatrix}X&r U\\r U&D_1\end{pmatrix}
$$
of (RC.2) with the RC support and square-root conditions. Here $X,U,D_1$ denote tensor profiles, not meridian coordinates. Choose the constant phase for $G_1>0$ as in RC1. Use $\eta=a^D$, $D>4$, and the actual RC oscillations and mean subtraction with error power, say, $N=12$, enlarging the prescribed finite-order protection and $B_0$ if needed for MV4. Allow the whole range $\eta^{2B_0}\le t\le\eta^{B_0}$.

**Theorem OC.** If $L$ or either diagonal tensor entry is nonzero, (OM.1) holds for every sufficiently late member uniformly in this range, after **both** components of the motion. This includes ordinary velocities without oscillation, pure carriers with their real compensating mean, and both together, with no imposed measured mismatch or radial moment. If only $P$ is nonzero apply the ordinary result at height scale $t\eta^2$ instead. The conclusion is local in the allowed outer graph neighborhood and with fixed scaled profiles. The small positive bound is not a universal lower bound across these choices.

Indeed (RC.3) divided by $t\eta$ has exactly (OM.2) by (RC.1) and (RC.5). The isolated $P$ term adds a real multiple of $G$ in $B_c$ and disappears from $R$. In the notation of OM1 one has $G_1^2\mu_0'=\omega$ and $2 G_1^2\mu_2=-\omega'/6$, so the actual transverse input is
$$
        R=x\left[(3+x\partial_x)
                       \big(-\tfrac16\omega' X+\omega U\big)
                               +\partial_\sigma(\omega D_1)\right].
                                                               \tag{OM.11}
$$
The errors are controlled in scaled $C^1$ by RC1. Off the source supports, interior ball estimates on the remainder of (RC.4) give (OM.3) with room to spare. The physical chart bounds and simultaneous outgoing comparison are those in RC2–RC5. In particular no second wave was superposed. The proof of OM uses only the indicated physical outputs and works on any sequence in the range of $t$, giving uniformity by contradiction.

If (OM.9) holds, already the first of these moments at a simple zero of $\omega$ requires
$$
         0=\omega'\int_0^\infty x^3 (X/6+D_1)\,dx
$$
there. The full test does not require the tensor to touch either zero. Indeed (OM.9) gives $R\equiv0$. Multiply (OM.11) by $x$ and integrate in $x$. The radial divergence term vanishes exactly, giving $\partial_\sigma(\omega\int x^2D_1\,dx)=0$. The constant is zero at a zero of $\omega$. Nonnegativity forces $D_1=0$ first away from the zeros and then everywhere. Hence $U=0$ by the support condition. Compact radial support now forces $\omega' X=0$ by (OM.11). The real angular coefficient $\omega$ is analytic by FA2 and is not constant, so $\omega'$ is nonzero on a dense set. This proves $X=0$. OM4 then forces $L=0$. Thus even if the velocity and the oscillatory response are selected jointly to cancel many finite observations, no nontrivial fixed profiles of this form cancel the entire leading transverse signal.

All real mirror motions here are small supported diffeomorphisms of the actual smooth walls, including on the side where the envelope changes. At the seam the buried motions vanish in a neighborhood and the exposed graphs join flatly. Directed normals in (OM.4) and (RC.3) are coordinate derivatives for the specified height on the buried graph and derivatives from the room into the exterior at the observation. The conclusion is a test on finite, legal, one-room materials; it does not rule out other single-scale mechanisms, escaping profiles, multiscale compensation or other envelopes. Smoothness of a putative limiting material alone has not supplied a first nonzero fixed profile in this class.
