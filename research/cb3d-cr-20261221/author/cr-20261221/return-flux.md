# Recovery of the hidden negative second degree by resonance

## RF1. Statement

Use the physical MV2 initial sequence with the fixed five-jet (RH.1), the same nonvanishing $G$, the one prescribed pure wave and the actual comparison (MV.8) on both moved graphs. Keep $D>4$, $\eta=a^D$ as in OM. Fix
$$
       1/D<\kappa<4/5,\qquad s=\eta^\kappa .
$$
Take $0<t\le\eta^{B_*}$ with sufficiently large fixed $B_*$. Require the initial comparison errors in the weighted values and first derivatives on the reference cut $s/2<r<3s$ to be $o(t\eta^{15})$. This holds for each fixed sufficiently large power $t=\eta^B$ at small enough $a$, or in a diagonal selection as in LG (take $a$ sufficiently small for each exponent).

Assume a real buried change in the mirror geometry with uniform MV4–5 bounds on the small new graphs. In the physical observation tube about $s\le r\le 2s$ and $\phi=\pi/2$, suppose the weighted change of the true intersection total is
$$
                  t\eta\,w+o(t\eta^{10}).                         \tag{RF.1}
$$
Here $w$ is an even weighted homogeneous Helmholtz solution on the old sector tube $r<c a$, with uniformly bounded norm as in (OM.5). The error in (RF.1) suffices in $L^2(d\log r\,d\phi\,d\sigma)$ on a slightly enlarged fixed subcone and enlarged scaled interval inside that tube. It solves the homogeneous weighted equation there. Require zero side values of $w$ for $r>\eta^{9/10}$. Nearer to the seam write its equal side values as $f_\eta(r,\sigma)$. They can vary with $\eta$. We will use
$$
 \begin{split}
   &\int r^4(1+|\log r|^{L}) |f_\eta|\,dr\,d\sigma=o(\eta^4)
       \qquad(L=0,1,\ldots),\\
  4\int r\,\Im(\bar G f_\eta)\,\zeta\,dr\,d\sigma
      &-\frac13\Im\int r^3 f_\eta \,\mathcal L(\bar G\zeta)\,dr\,d\sigma
             =\eta^4 \mathcal B(\zeta)+o(\eta^4),                 \tag{RF.2}
 \end{split}
$$
with a **nonzero** real functional $\mathcal B$ on smooth real angular tests. The integrals run over the side variable $r$ and the whole circle. This test uses the effective buried values alone. We impose no nonzero component on the observed cut, even in the limiting strip solution. In RC one takes $w=\widetilde W/(t\eta)$, without including the local near-wall terms. In general (RF.1) suffices on the indicated observation tube, and $w$ need not describe the change on any larger set.

**Theorem RF.** Under these hypotheses, for all sufficiently late members and all smooth exposed changes of the MV4 neighborhood, one has
$$
              \Phi_{\rm new}(h)\ge c\, t^2\eta^{10}s^5 .          \tag{RF.3}
$$
The power of the small outer graph ball is taken sufficiently large as in OM. The constant is uniform along the sequence for the stated bounds and a fixed test with nonzero value of $\mathcal B$. The result applies in particular to LG after the diagonal choices specified below. It is unaffected by adding bounded fixed profiles of ordinary height $t\eta^2 P$ in RC and permits higher corrections preserving (RF.1)–(RF.2). It requires no specified value of the $-2/3$ coefficient. Its use for LG concerns a scale on the **outside** of the ordinary and fast motions.

The projection in (RF.2) pairs with the regular degree-two branch. It measures a coefficient of degree $-2$ on the intervening annulus, without assuming a singularity at the actual vertex. The degree $-2$ itself is invisible on the cut. Its resonance four steps later forces a visible value which cannot be supplied by any growing regular degree-two wave entering from outside. We isolate this value by a bounded test on the intermediate scale.

## RF2. A two-ended expansion with weak angular control

Use $y=\log(r/s)$, $\alpha=3\pi/2$ and the flattened variables of RP2. The equation multiplied by $r^2$ has form
$$
 L_0+\sum_{m=2}^{N} r^m L_m+O(r^{N+1}),\qquad
                     L_0=\partial_y^2+\partial_\phi^2 .           \tag{RF.4}
$$
All operators have order at most two in $(y,\phi,\sigma)$ with smooth angular coefficients and uniform coefficient bounds for any fixed number of differentiated remainders. This follows by Taylor expansion of the chart as in RH2. The vanishing first shift uses the cubic graph and the conjugation. The old buried wall in this tube uses the smooth comparison graph of the initial member as in MV2. Only uniform fixed-order bounds and the common coefficients through order five are needed.

Fix $4/5<\lambda_1<\lambda_0<9/10$ and $1/D<\beta_0<\beta_1<\kappa$. Work first on $\eta^{\lambda_0}<r<\eta^{\beta_0}$ and shrink to the corresponding interval with indices $1$. There are no side data here. For every fixed $A>0$, we have on $s/2<r<3s$, up to $O(\eta^A)$,
$$
 w=\sum_p e^{p y}\left\{\sin(|p|\phi)c_p+
                       \sum_{m=2}^{N}r^m C_{pm}(y,\phi)c_p\right\},
 \qquad p=\pm 2(2j+1)/3,\quad j\ge0,                            \tag{RF.5}
$$
where the sum over $p$ is finite, and $N$ can be chosen sufficiently large in terms of $A,\beta_0$. The $C_{pm}$ are polynomials in $y$ with smooth coefficients in $\phi,\sigma$ acting by finite differential operators in $\sigma$. They are the homogeneous expansions in the actual chart with zero sides, with no extra free resonant sine at subsequent shifts. At resonance the logarithmic variable in this convention is $y$, not $\log r$. At the initial degree we use the positive sine also for negative $p$. We can take
$$
       \|c_p\|_{-L}\le C\min\{(s/\eta^{\lambda_1})^p,
                                     (s/\eta^{\beta_1})^p\}.       \tag{RF.6}
$$
The norms are negative Sobolev norms in $\sigma$ on the circle. $L$ may be as large as needed but finite. The expansion error is bounded in $H^1(dy\,d\phi;H^{-L}_\sigma)$, hence controls values on the observation ray in $L^2_y H^{-L}_\sigma$. This also suffices to integrate fluxes with a smooth radial weight.

To prove this, lift each free sine by inserting its series in (RF.4). At exponent $p+m$, the scalar angular operator on polynomials is $\partial_\phi^2+(\partial_y+p+m)^2$ with zero sides, acting on the polynomial part. Invert on the angular complement by degree descent. On a resonant sine integrate the polynomial equation with the constant of integration set to zero, since then $p+m\ne0$. Smoothness in $\phi$ up to the sides follows by the one-dimensional equation. This gives bounds for each fixed differential coefficient and the residual through order $N$, with losses of finitely many angular derivatives only.

Use a fixed number $J$ of equal shrinkages in the two exponents from index 0 to index 1, with $J\beta_0>A+1$. Take $N$ large enough that $N\beta_0>A+3$. Measure residual fields on each long strip in $H^1_{y,\phi}H^{-l}_\sigma$ with $l$ increased a fixed finite amount at each operation as necessary. Initially the norm is $O(1)$ by (OM.5). Suppose a field remaining after subtracting finite lifts has norm $O(\eta^b)$ on the current interval, $0\le b<A$. Its flat Laplacian has norm $O(\eta^{b+2\beta_0}+\eta^{A+2})$ in $H^{-1}_{y,\phi}H^{-l-2}_\sigma$. In fact the perturbation of the operator has coefficients $O(\eta^{2\beta_0})$ including first derivatives on this strip. One integration by parts on the zero-test boundary and the loss of two angular derivatives suffice. Each previous lift has residual $O(\eta^{A+2})$, since its leading exponent times its coefficient is bounded on this interval and any fixed logarithmic losses are absorbed. Solve away the flat Laplacian with zero data on all four sides. The solution has the same bound in the energy norm with the new angular index, by side Poincaré independent of length (or solve componentwise in a Hilbert basis).

The remaining harmonic field has energy $O(\eta^b)$ and zero side data in $\phi$. Expand in the symmetric sine basis. Each mode is a sum of its two exponentials. Their coefficients at their respective larger ends are bounded in the current negative norm, with sum of squared norms times $|p|$ at most $C\eta^{2b}$. Indeed the energy $|h'|^2+p^2|h|^2$ cancels the cross terms and integrates to these weights times $1-e^{-2|p|\text{length}}$. After the next shrinkage one may discard all $|p|$ above a fixed cutoff so large that the gained exponential decay on either end bounds the energy norm of the discard by $\eta^{A+1}$. The shrinkage is a fixed positive multiple of $|\log\eta|$. Replace each retained exponential by its full lift. The cost beyond the exponential in energy is $O(\eta^{b+\beta_0})$, even allowing any fixed powers of $|\log\eta|$, since corrections start with shift two. Their residuals meet the previous bound by the same end estimate. Thus on the smaller interval the remainder has gained at least $\beta_0$ in the exponent up to the target $A$. Iteration and addition of the retained coefficients give (RF.5) and (RF.6). There is no growing-order limit in this argument.

## RF3. The radial flux

Use $A>12$ in RF2, and increase $N$ if necessary. Build an approximate regular test $z$ by the same lift, starting with $r^2\sin(2\phi)\psi(\sigma)$, $\psi=\bar G\zeta$, using $\log r$ for its logarithms. It vanishes exactly on the sides, has residual $O(r^{N+3}(1+|\log r|^L))$ in the multiplied equation and is even. Use the weighted equation, self-transpose in $du\,dv\,d\sigma$ since $b^2/\rho^2$ is independent of $\sigma$ before flattening. In the physical transverse coordinates
$(u,v)=\widehat r(\sin\widehat\phi,-\cos\widehat\phi)$, the first two nonzero degrees are
$$
 \widehat r^2\sin(2\widehat\phi)\psi+
 \widehat r^4\left[-\sin(2\widehat\phi)\mathcal L\psi/12+
                              2B_3\cos(4\widehat\phi)\psi\right].
$$
This follows by substitution or RH2. The side conormal times parameter measure $dr\,d\sigma$ (so the area factor is included in the coefficient) is
$$
             -2r\psi+r^3\mathcal L\psi/6+O(r^4(1+|\log r|^L)).
$$
Indeed on the first side $v=-r$, $u=B(-r,\sigma)$, the principal derivative is $-\partial_u$, the tangent corrections have no terms through degree three since the slope is $O(r^2)$ and the other meridian derivative of the leading polynomial is $O(r^3)$. The other side follows by symmetry.

On a constant-$y$ surface write $\mathcal F(y)$ for the outward radial flux of $w\,\partial z-z\,\partial w$ integrated in $\phi,\sigma$, with coefficients and measure of the weighted equation. In these coordinates it is the integral of $w\partial_y z-z\partial_y w$ plus terms starting at $r^2$ with smooth Taylor coefficients multiplying the analogous first derivative products. Indeed the flattening has derivative $I+O(r^2)$ in the meridian, its $\sigma$ derivative is $O(r^3)$ or smaller, and the straight cylindrical measure cancels the inverse derivative factors. Use Green's formula from zero up to $y$, taking imaginary parts. It gives, on $0<y<\log 2$,
$$
                  \Im\mathcal F(y)=\eta^4\mathcal B(\zeta)
                                                +o(\eta^4).       \tag{RF.7}
$$
This holds also when integrated against any fixed smooth radial test. The side contribution moves to the other side with a minus sign and has the factor two of (RF.2). The residual pairs with $w$ at cost $O(s^{N+3}(1+|\log s|^L))$ by (OM.5), negligible by the choice of $N$. One may use smooth radial cutoffs in the weak formula, moving the derivative on $w$ onto the test where needed. The inner cutoff errors vanish by the positive degree of $z$ and (OM.5), with the actual side values of $w$ integrated against the displayed smooth conormal. This avoids a pointwise conormal assumption at the rim.

On this same interval insert (RF.5), Taylor expand the flux coefficients to order $N$ and use smooth tests to absorb every lost angular derivative. The terms in $\mathcal F$ are polynomials in $y$ times $e^{(p+2+m)y}$ with coefficients of size $O(s^{2+m}\|c_p\|_{-L}(1+|\log s|^L))$ for some fixed $L$ large enough, where $m\ge0$ is the total shift. The discarded remainders are $o(\eta^4)$. Extract the constant term with a smooth test supported inside $(0,\log 2)$, killing every other exponential polynomial including positive log powers at exponent zero. Such tests exist by the weighted Gram matrix, since exponentials times the indicated monomials for distinct exponent-degree pairs are independent, as is seen by applying the products of the other constant-coefficient annihilators. Exponents and log degrees can be fixed in advance independently of the geometry. To have exponent zero requires $p=-2,-6,-10,\ldots$. For $p\le-6$ the bound is
$$
                 O\big(\eta^{|p|\lambda_1}(1+|\log s|^L)\big)
                                      =o(\eta^4)
$$
by (RF.6). Only $p=-2,m=0$ remains. The Wronskian factor is $4$ and $\int_0^\alpha\sin^2(2\phi)d\phi=3\pi/4$. Hence
$$
       3\pi s^2 \left\langle \Im(\bar G c_{-2}),\zeta\right\rangle
                     =\eta^4\mathcal B(\zeta)+o(\eta^4).           \tag{RF.8}
$$
Here and throughout, angular products involving a weak coefficient are distributional tests with the smooth multiplier specified in the formula.

## RF4. Exact return coefficient at the physical observation

Compute the lift of $p=-2$ with starting term $\widehat r^{-2}\sin(2\widehat\phi)f$, where $f$ is an arbitrary angular coefficient. For (RF.5) multiply this lift by $s^2$ and put $f=c_{-2}$. Work in the physical meridian before straightening. The degree-zero term is
$$
                      2B_3 f+\sin(2\widehat\phi)\mathcal L f/4.
$$
The first summand cancels the displaced leading term on both buried sides, and the second solves the constant potential equation. They give zero in total with the displaced leading term also on the observed ray. The degree-one term is immaterial for the next computation because there is no shift one in the operator or displacement relative to a homogeneous degree.

For the degree-two term use
$\widehat r^2(k(\widehat\phi)+h\log(\widehat r/s)\sin(2\widehat\phi))$, suppressing $\sigma$. The free multiple of the resonant sine will have zero observation. The required side values are
$$
               k(0)=k(\alpha)=D_*=2B_5 f+B_3\mathcal L f/2 .
$$
Indeed the displaced terms through this order come from the fifth graph coefficient in the initial term and the cubic in the degree-zero term. On the observed ray the same displacement contributes $-D_*$: there $v=B(u,\sigma)$ and $u=r$, as opposed to $u=B(v,\sigma)$ and $v=-r$ on the first side. The odd cubic and fifth powers give the same signs. The quartic only enters the degree-one calculation. The physical and flattened radii on these graphs differ by a factor $1+O(r^4)$, which does not change these trace computations as the leading sine vanishes on the straight rays.

Write $\varphi=\widehat\phi$, $S=\sin(2\varphi)$, $P=3(\mathcal L-1)/(2b^2)$. Since $(u+v)^2=\widehat r^2(1-S)$, the angular equation is
$$
       k''+4k=-2B_3\mathcal L f
                   - S\mathcal L^2 f/4-(1-S)S P f-4hS .
$$
Integrate against $S$ on $[0,\pi/2]$ and $[0,3\pi/2]$. The left sides integrate to $2(k(\pi/2)+D_*)$ and $4D_*$. The terms in $S^2$ on the integrated right sides have ratio one to three. The integrals of $S,S^3$ on either interval are $1,2/3$ respectively. Subtracting a third of the long equation from the short one yields
$$
 \begin{split}
        k(\pi/2)-D_*
           &=\tfrac13\big(-8 B_5 f-4 B_3\mathcal L f
                                                       +2 P f/3\big)\\
           &=-\frac{16}{45 b^2} f.                               \tag{RF.9}
 \end{split}
$$
In particular **all angular derivatives have canceled**, and the log sine itself is zero at observation to this order. These calculations apply also to a distribution $f$ by duality. They give the shift-four coefficient in the flattened chart, independently of the choice of resonant normalization.

Let $d_*(r,\sigma)=-\partial_n\widetilde Z/r$ on the reference face, the weighted derivative taken from the actual exterior. It is smooth there up to the rim in the selected sequence, with $d_*=G+O(r^2)$ by OM2. Apply a second bounded test $l(y)$ to
$\Im(\overline{d_*}\,w_o)$ against $\zeta$, extracting exponent $2$ with log power zero from the product expansion on $0<y<\log 2$. The test is normalized to integrate $e^{2y}$ to one and to kill all other terms in the fixed finite list. Again take Taylor expansions through $N$ with errors negligible compared to $\eta^4 s^2$. The initial degree $2$ gives zero at the ray. To contribute otherwise requires $p=-2,-6,\ldots$. Every term with $p\le-6$ is $O(s^2\eta^{|p|\lambda_1})$ by (RF.6). For $p=-2$ the contributions at shifts zero and two of the observed field vanish, and $d_*$ has no term of degree one to multiply the shift-three term. Thus only (RF.9) remains. Combining with (RF.8) gives
$$
 \int l(y)\zeta(\sigma)\Im(\overline{d_*}w_o)\,dy\,d\sigma
   =-\frac{16}{135\pi b^2}\,\eta^4 s^2\mathcal B(\zeta)
                                                   +o(\eta^4s^2).
                                                                   \tag{RF.10}
$$
All tests here have bounded smooth norms for the fixed parameters of RF1. They do not require control of an analytic continuation in $\sigma$.

## RF5. Physical minimization and the two inputs of LG

The error in (RF.1) on the observation ray is $o(t\eta^{10})$ in $L^2(dy\,d\sigma)$, by Caccioppoli and the scaled trace estimate in the indicated interior subcone (use balls of radius comparable to $s$, costing $s^{-1}$ for unscaled derivatives). Fixed derivatives on a slightly smaller tube incur at most fixed polynomial losses by interior estimates. The field $w$ satisfies the same polynomial estimates by (OM.5). The initial comparison on the ray in RF1 uses $\widetilde Z=0$ and its actual derivative. In this tube the second derivatives of the old total have at most polynomial cost, also from the initial energy comparison. All these exponents can be fixed before $B_*$ is taken large.

Minimize the **weighted** modulus in the reference normal coordinate. On a small polynomial interval $|\xi|\le\eta^K$ with $K$ sufficiently large the new second derivative of half the squared modulus is bounded below by $c s^2$: the derivative at zero is $-r d_*+O(t\eta^{-C})$ and the value costs $O(t\eta^{-C})$, allowing a fixed power for the interior estimates. Use $B_*$ large after $K$. The minimum is interior at distance $O(t\eta^{-C'})$ from zero by the strict derivative bound. We include all tested graphs by making the MV4 ball sufficiently small in its fixed power of $a$. In the imaginary pairing with $\bar d_*$ the linear term from $-r d_*$ times the displacement is real. Thus the value at this minimum, denoted by $u_{\min}$, obeys
$$
       \Im(\bar d_* u_{\min})=
              t\eta\,\Im(\bar d_* w_o)+o(t\eta^5s^2)
                         \quad\text{in }L^2(dy\,d\sigma).
$$
Indeed the remaining Taylor cost is $O(t^2\eta^{-C''})$ for a fixed finite exponent, negligible by the last choice of $B_*$. Use (RF.10) with one witnessing $\zeta$ and Cauchy–Schwarz. The observed norm of $u_{\min}$ is at least $c t\eta^5s^2$. The conjugation is bounded above and below by positive constants and the physical area is comparable to $s\,dy\,d\sigma$ throughout this annulus, also on the graphs. Applying the lower bound of (MV.8) proves (RF.3).

In LG take (RC.4) with $N\ge12$, increasing it to absorb any needed losses. For each fixed truncation take $a$ small enough for the supports to lie below $\eta^{9/10}$. The errors in the scaled norm give (RF.1) by local energy control and the physical volume factor $s^2$. On this subcone the local carrier terms are absent. The bound (OM.5) is uniform for the diagonal: the lift of $f_\eta$ in a fixed strip of $\phi$ has energy controlled by its $H^1(d\log r\,d\sigma)$ norm with constants independent of the two annular endpoints. These norms are bounded by LG3 and (RC.1), (RC.5) after taking $\eta$ small enough at each fixed index. Apply the same uniform local control and (RA.5). The first requirement of (RF.2) holds by rapid decay and the same diagonal choice for the input errors, taking the first $j$ log powers at stage $j$.

In the second requirement, substitute (OM.2). Write $M_F=\int x^3F\,dx$ and $M_R=\int x R\,dx$ for the limiting profiles. The two terms with $\omega'$ cancel, by $\Im(\bar G\mathcal L G)=\omega'$ and $\Im(G\mathcal L(\bar G\zeta))=-\omega'\zeta-2\omega\zeta'$. Thus
$$
        \mathcal B(\zeta)
         =4\int M_R\zeta\,d\sigma+\tfrac23\int\omega M_F\zeta'\,d\sigma.
                                                                  \tag{RF.11}
$$
The extra ordinary height $t\eta^2 P$ contributes only parallel to $G$ at this order. The first two profile moments are continuous in the convergence of LG3. For the Gaussian construction $M_F=3 e^{16}\omega^2/2$ and $M_R=3 e^{16}\omega^2\omega'$ from (OM.11). Consequently $\mathcal B(\zeta)=9e^{16}\int\omega^2\omega'\zeta\,d\sigma$ is nonzero as a functional. This proves the claimed application.

There is a wider conclusion. If the two limiting profiles in (OM.8) have transforms entire by rapid decay, their bracket vanishes identically and (OM.11) holds with similarly decreasing smooth profiles, then evaluation at $z=-4$ gives
$$
       M_R=\tfrac23(\omega M_F)'=
                \left(\omega\int x^2D_1\,dx\right)' .
$$
Indeed $m(-4)=-1/27$, $A_{-2}=-1/3$ by removal of singularities on the observed ray. The last equality is radial integration by parts. Thus $\mathcal B(\zeta)=3\int M_R\zeta\,d\sigma$. For any nonnegative $D_1\not\equiv0$ this is nonzero, since $\omega$ has isolated simple zeros. Whenever the **physical** input estimates of RF1 and the same moment limits giving (RF.11) hold, these entire-symbol cancellations therefore still have the lower bound (RF.3). Degeneration of the limiting angular diagonal to zero and inner inputs extending beyond the tested annulus are two ways to leave the scope. Nothing here asserts that either way supplies a zero.
