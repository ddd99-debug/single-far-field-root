# Three scales for ordinary buried motion without prescribed moments

## OS1. The finite geometric statement

Take the MV2 choice and the ordinary motion of OM1, with no carrier. The incident field is exactly $e^{iz_{\rm phys}}$. We use a **fixed** nonzero real smooth profile $L(x,\sigma)$ compactly supported on a fixed positive radial interval, with the prescribed reflection parity. There is no condition on its radial moments. As in OM take the true graph change $tL(r/\eta,\sigma)$ and its mirror at a finite base, where $\eta=a^D$, $D>8$ fixed, $t=\eta^{B_*}$ with $B_*$ sufficiently large and fixed. The initial MV2 bases suffice. There is no subsequent retuning or reentrant restoration. On the exposed faces allow the entire neighborhood of MV4, taking $K>D+1$ sufficiently large in its definition. Take $B_*$ sufficiently large also for this choice. Put
$$
                \mathcal P=\inf_{\text{admissible }h}\Phi_{\rm new}(h)
$$
for the actual recalculated objectives. Use $h=0$ for the unshifted exposed face. The graph and height variables here are the physical ones of OM. Write
$$
       F(x,\sigma)=-xL(x,\sigma),\quad \nu=2/3,\quad
       C_\mu(\sigma)=\frac{2}{\alpha}
                  \int_0^\infty F(x,\sigma)x^\mu\,\frac{dx}{x},
                         \qquad\alpha=3\pi/2 .
$$
Only $C_\nu$ and $C_2$ matter for the classification. Vanishing of such a coefficient means identical vanishing as a function of the angle.

**Theorem OS.** There are constants $c,C>0$ such that
$$
                     \Phi_{\rm new}(0)\asymp t^2\eta^3 .
$$
With $R=a^3$ the following full-neighborhood bounds hold at every sufficiently small scale:
$$
\begin{array}{lll}
 C_\nu\ne0:&
       c\,t^2\eta^{10/3}R^{11/3}\le\mathcal P
                \le C\,t^2\eta^{10/3}a^{-4/3},\\[2mm]
 C_\nu=0,\quad C_2\ne0:&
       c\,t^2\eta^6 R^3\le\mathcal P
                \le C\,t^2\eta^6 a^{-4},\\[2mm]
 C_\nu=C_2=0:&
       c\,t^2\eta^7\le\mathcal P
                \le C\,t^2\eta^7 .
\end{array}                                                        \tag{OS.1}
$$
Thus the infimum is positive in all cases. The bounds distinguish all three powers in the two-scale limit. For instance as $D\to\infty$ after the fixed-$D$ small-$a$ estimates,
$$
                  \frac{\log(\mathcal P/t^2)}{\log\eta}
             \quad\text{has limiting values}\quad
                  10/3,\quad 6,\quad 7
$$
respectively, in the sense that the upper and lower limits at fixed $D$ are squeezed to those values. The same holds on suitable diagonal selections. The input profile is kept fixed. In particular a one-sign radial bump gives the first scale. All three cases occur since the two defining real moments are independent on an interval. One can realize the second by a linear combination of two separated bumps and the third by a nonzero combination of three. These are physical estimates on moving walls. They do not give one configuration supporting the full sequence of scales.

The second case is delicate. The first relevant large-radius harmonic in it is $x^{-2}\sin(2\phi)$, which vanishes on the exposed ray. Its correction of relative order two is also invisible to the transverse measurement there. It is the linear variation of the actual angular coefficient $b^2/\rho^2$ that detects this mode one order later.

## OS2. Energy and the leading harmonic

Use the weighted physical field and the chart of OM1, and write $V_\eta$ for the Eulerian derivative in (OM.2) with its normalization, so the first field change is $t\eta V_\eta$. The scaled energy norm and its inverse from RA3–RA4 are understood with smooth weights divided out for the physical equation. Any multiplier $\sqrt{\rho/b}$ used in a local estimate is restricted to the seam tube, where it and its inverse have uniformly bounded derivatives. In particular the norm for a global trace comparison is the norm of the **unweighted physical** field. The true Dirichlet data for the weighted $V_\eta$ on the two sides of the sector are
$$
     GF-\eta^2(\mathcal L G)x^2F/12+O(\eta^3),
                 \qquad x=r/\eta .                               \tag{OS.2}
$$
The errors have fixed scaled derivative bounds and compact radial support by (OM.4) and the initial volume choice. The first and second derivatives in the central chart give polynomial estimates for the actual field on fixed scaled annuli and $O(t^2\eta^{-2})$ in (RA.4) for the Taylor remainder in the pulled field, with the chart fixed at the exposed face. This is the argument of OM2, with the displacements tapered near the buried rays. The initial trace has size $O(a^\infty)$ in $L^2$ by RA3 and MV2.

All comparisons of the updated objective with the intersection trace in this chapter use
$$
         \Phi_{\rm new}(h)\asymp
            \|Y_{\rm new}|_{\Sigma(h)}\|_{L^2}^2.                \tag{OS.3}
$$
This follows by MV4–MV5 after the buried change. For detail, the central form perturbation costs $O(t\eta^{-1})$ by (RA.4) and the unchanged local energy bound, and the transported two columns satisfy (MV.7) by the polynomial $H^2$ bound on that same tube and the small $C^2$ chart cost $O(t\eta^{-2})$. There is no remote perturbation. Compose with the exposed maps as in OM5. The two columns need only be transported zero-trace functions with these estimates. The lower transfer in MV5 is checked explicitly for this situation in OM5. For the upper transfer the transposed Robin test solution has bounded energy after removing the two transported columns, and the remaining equation and conormal errors are bounded by (MV.7). The fixed smooth and right-angle charts on the layer remain uniformly controlled under the additional buried change. The mixed Rellich estimate and the transpose step of MV5 therefore give the same upper transfer as well. The exterior problem uses the true moved envelope pressure and the complete updated impedance.

Let $P_F(x,\phi,\sigma)$ be the strip-energy harmonic with both side values $F$ for each angle, as in OM3. Put $y=\log x$. In the variable $y$ the equation is $\mathcal D P_F=0$, with $\mathcal D=\partial_y^2+\partial_\phi^2$. It is symmetric about $\phi=\alpha/2$. Beyond the radial support its expansion toward infinity is
$$
        P_F(x,\phi,\sigma)=
              \sum_{j\ge1,\ j\ {\rm odd}}
                     C_{j\nu}(\sigma)x^{-j\nu}\sin(j\nu\phi).
                                                                    \tag{OS.4}
$$
Indeed the coefficient of $\sin(j\nu\phi)$ satisfies the one-dimensional equation with operator $\partial_y^2-(j\nu)^2$ and source $-(2/\alpha)j\nu(1-(-1)^j)F$, by two integrations by parts. The inverse kernel $-e^{-j\nu|y|}/(2j\nu)$ gives (OS.4). At zero one has the corresponding increasing powers beginning with $x^\nu$. These expansions and bounds hold after any fixed number of derivatives in $y,\phi,\sigma$ by geometric summation at positive distance from the support and the smooth strip problem on the compact part. In particular $P_F(\cdot,\pi/2,\cdot)\in L^2(dx\,d\sigma)$ and is nonzero by the multiplier in RX3.

Let $\mu$ be $\nu,2,10/3$ in the three cases, respectively, so $P_F=O(x^{-\mu})$ at infinity. Cut $G P_F(r/\eta,\phi,\sigma)$ off smoothly with a real radial $\chi_a$ equal to one below $a/16$ and zero above $a/8$. Use the same cutoff conventions as NS4. After conversion to physical variables and removal of the weight, the difference from $V_\eta$ has (RA.4) norm at most
$$
      C\left((\eta/a)^\mu+
        \eta^2\left[1+
          \left(\int_1^{a/\eta}x^{4-2\mu}\frac{dx}{x}\right)^{1/2}
                     \right]\right).                             \tag{OS.5}
$$
To see this, lift the remaining side datum of size $O(\eta^2)$ by a smooth rescaled lift supported on the working annulus away from the observation ray. Its energy costs $O(\eta^2)$. In the equation multiplied by $r^2$ the fixed cylindrical derivatives of $P_F$ in the perturbing terms are multiplied by $O(r^2)$, by OM3. The commutator on the cutoff annulus costs $O((\eta/a)^\mu)$. Integrate in $dy\,d\phi\,d\sigma$ against a unit-norm test as in NS4, using side Poincaré for its $L^2$ norm in this measure. The resulting dual norm is bounded by (OS.5). Apply (RA.5) and restore the lift. This proves the bound on the whole energy and hence on the global trace at the reference cut. It also bounds the cylindrical energy, including $r\partial_\sigma$ of the difference, on the inner tube by (RA.4) and side Poincaré with the lift removed.

At fixed $D>8$, (OS.5) is $O((\eta/a)^\mu)$ for $\mu=\nu,2$, since $a^2\sqrt{1+|\log(a/\eta)|}$ is bounded in the second case. It is $O(\eta^2)$ for $\mu=10/3$. All three are $o(\eta^{1/2})$. Thus at the reference cut
$$
     \|Y_{\rm new}\|_2
       =(1+o(1))t\eta^{3/2}
                       \|G P_F(x,\pi/2,\sigma)\|_{L^2(dx\,d\sigma)}
$$
by scaling the area and the old field approximation, with the Taylor remainder absorbed by the choice of $B_*$. This proves the unshifted claim by (OS.3).

## OS3. An admissible exposed correction and the upper bounds

We first sharpen (OS.5) in the case $C_\nu=C_2=0$. This is needed to gain a further half power in the full-face trace. In the notation of (NS.4) write $P=GP_F$, and solve on the infinite strip
$$
                 \mathcal D Q=-x^2(\mathcal L+\mathcal K)P,
            \qquad Q|_{0,\alpha}=-(\mathcal L G)x^2F/12 .
$$
Here $\mathcal K$ is expressed in the two coordinates rescaled by $\eta$, or equivalently by its degree-zero expression in cylindrical derivatives. We have
$$
              |Q|\le C\min(x^\nu,x^{-\nu})
$$
including the fixed derivatives in $y,\phi,\sigma$. Indeed subtract a smooth compact lift of the given values. The remaining source is $O(x^{2+\nu})$ at zero and $O(x^{2-10/3})$ at infinity with those derivatives. Both exponential decay rates exceed $\nu$. The sine basis and the one-dimensional inverse kernels of OS2 bound the $L^2(d\phi)$ norm and its fixed $y,\sigma$ derivatives by convolution with $C e^{-\nu|y|}$, giving the desired rates. The equation itself gives higher $\phi$ derivatives and one-dimensional Sobolev bounds.

Subtract $\chi_a(P+\eta^2 Q)$ instead of $\chi_a P$ in OS2. The side data left over cost $O(\eta^3)$ in a lifted energy norm. On the uncut part the residual after multiplication by $r^2$ is bounded by a constant times
$$
      \eta^3 x^3\min(x^\nu,x^{-10/3})
                   +\eta^4 x^2\min(x^\nu,x^{-\nu}) .
$$
Indeed the terms through relative order two cancel by the equation for $Q$, and higher perturbations on $P$ are $O(r^3)$ times bounded cylindrical derivatives by OM3. Perturbations on $\eta^2 Q$ cost at most $C\eta^2r^2$ times the corresponding profile bounds. Therefore the energy of the remaining error, by the same dual estimate, is at most
$$
    C\big(\eta^3+\eta^4(a/\eta)^{2-\nu}
                          +(\eta/a)^{10/3}+\eta^2(\eta/a)^\nu\big)
                                                     =o(\eta^{5/2}).
$$
The last two terms are the cutoff commutators. The measured trace of $\eta^2 Q$ has size $O(\eta^{5/2})$ by its $L^2(dx)$ decay. This proves the desired $O(\eta^{5/2})$ trace error after subtracting only $\chi_a P$.

In all cases take the following real exposed normal height in the reference face coordinates, extended by zero off the patch:
$$
            h_*(r,\sigma)=
             t\eta\,\chi_a(r)\,\chi^0(r/\eta^4)
                                 P_F(r/\eta,\pi/2,\sigma)/r .     \tag{OS.6}
$$
The cutoff $\chi^0$ is zero below one and one above two. Thus the graph is smooth, flat at the rim and has any required fixed norm at most $C t\eta^{-C}$ with fixed power. Increase $B_*$ so it belongs to the prescribed neighborhood. Its reflection is used on the other side.

On the support, the old weighted normal derivative is $-rG+O(r^3)$ up to errors smaller than every power, by MV2, OM2 at polynomial radii, or MV3 at a restored base. To justify this through the whole range, use the volume approximation in the initial region $r<a/4$ and the common Taylor jets of the two smooth comparisons. For any fixed required remainder order use the corresponding common polynomial on balls at radii comparable to $r$. The equation error of this polynomial and the comparison field difference to it are of the required Taylor orders by taking the polynomial through higher degree. Interior estimates lose a fixed power of $r^{-1}$, which absorbs all superpolynomial volume errors because $r\gtrsim\eta^4$. These arguments also give polynomial bounds on the second derivatives on the small normal displacements. The field variation there costs at most $C t\eta^{-C}$ for the first derivative by (RA.4) and interior balls, since these observations are separated from the two moved buried rays and the transport can be kept zero on this subcone.

Taylor expansion in the true normal coordinate now cancels the term $t\eta\chi_a G P_F$ on the exposed face except where the inner cutoff changes it. The conjugating factor is real and bounded above and below, and Taylor remainders cost at most $C t^2\eta^{-C}$ through these fixed orders. Outside the support the original trace estimates apply. In addition to the trace errors in OS2 and this section, all that remains after dividing the $L^2$ estimate by $t\eta$ is bounded by
$$
     C\left(
       \eta^{-\nu}(\eta^4)^{\nu+1/2}
       +\eta^{5/2}\left[1+
                \left(\int_1^{a/\eta} x^{4-2\mu} dx\right)^{1/2}
                  \right]\right)
$$
up to negligible Taylor and initial errors. The first term controls the omitted inner end, the second the $O(r^3)$ conormal correction multiplied by $P_F/r$. This bound is $O((\eta/a)^\mu)$ for $\mu=\nu,2$ and $O(\eta^{5/2})$ for $\mu=10/3$. The area changes are uniformly bounded. With (OS.3) we obtain all upper bounds of (OS.1) on the actual admissible exposed graphs. The third lower bound is the ordinary-velocity part of (OM.1).

## OS4. A second observation scale

Assume now that $\mu=\nu$ or $2$, so $C_\mu$ is nonzero. Use $R=a^3$, $\delta=\eta/R$, and new variables
$$
               X=r/R,\qquad y=\log X,\qquad
           V=\delta^{-\mu}V_\eta,\qquad
           V_0=G C_\mu X^{-\mu}\sin(\mu\phi).
$$
Let $\beta_0>0$ be a fixed constant larger than twice the outer radius of the support of $F$. Test on the interval $\beta_0\eta<r<a/16$ where the side data are zero. Use a real smooth cutoff $\vartheta$ supported there and equal to one on $2\beta_0\eta<r<a/32$, with bounded first two $y$ derivatives. In this range (OS.4)–(OS.5) give
$$
           V = V_0 + V_1 + V_2 .                                \tag{OS.7}
$$
Here $V_1$ is the scaled tail of the harmonic expansion and $V_2$ the error. For fixed cylindrical derivatives of the harmonic tail we have
$$
      |V_1|\le C\delta^{4/3} X^{-\mu-4/3},
                 \qquad \Im(\bar G V_1)=0.
$$
This follows since the next odd frequency is $\mu+4/3$. The error has $L^2(dy\,d\phi\,d\sigma)$ bound $C(R/a)^\mu$ together with its $y,\phi$ derivatives and $r\partial_\sigma$ times the field in the sense of (OM.5). In particular its trace on the inner observation ray on each fixed compact interval has that $L^2(dy\,d\sigma)$ bound. For $\mu=2$ we will use the stronger relative accuracy
$$
                    (R/a)^2+\delta^{4/3}=o(R).                   \tag{OS.8}
$$
This is the reason for using $R=a^3$, $D>8$. For $\mu=\nu$ only $o(1)$ is needed.

Use the even sector about $\alpha/2$ and an observation
$$
                  \delta_{\rm obs}=\tfrac12(
                              \delta_{\pi/2}+\delta_{\pi}).
$$
Both points give the same value for $V$ by reflection. Set
$$
         J(z)=\prod_{l=1,3,\ldots,39}
                             \big(z^2-(l\nu)^2\big).
$$
For any fixed smooth compact test $h_0(y,\sigma)$ take the strip-energy solution $\psi$ of
$$
              \mathcal D\psi=J(-\partial_y)h_0\,\delta_{\rm obs},
                       \qquad \psi|_{\phi=0,\alpha}=0 .
$$
As in OM3 this has piecewise smooth bounds up to the observation lines and exponential tails $O(e^{-20|y|})$ for the function and its first derivatives including fixed angular derivatives in $\sigma$. Indeed the even sector eliminates the even sine indices, the multiplier eliminates both tails for the first twenty odd indices, and the remaining rates exceed 20. In particular $J(4/3)\ne0$ and $J(1)\ne0$. The use of odd indices here is essential.

In the flattened equation multiplied by $r^2$, the angular coefficient has expansion
$$
         \frac{b^2}{\rho^2}
                =1-\frac{\sqrt2}{b}\,r(\sin\phi-\cos\phi)+O(r^2).
                                                                    \tag{OS.9}
$$
The scalar potential is real. All pure meridian coefficients are real, with their perturbations of $\mathcal D$ beginning in order two as in OM3. Terms involving angular variation of the chart start from degree six in the graph. More explicitly the Jacobian determinant of the transverse map is $1+O(r^4)$ and $\partial_\sigma$ at fixed physical meridians differs from that in the chart by $O(r^5)$ times $(\partial_y,\partial_\phi)$. Thus up to order $r^3$ the only perturbation involving angular derivatives in the multiplied equation is $r^2(b^2/\rho^2)\partial_\sigma^2$. The remaining mixed terms after the factor $r^2$ cost at most $C r^7$ in the corresponding cylindrical divergence coefficients, including differentiated factors. Even allowing the loss of $1/r$ on an angular field derivative in (OM.5) this is sufficient below. These estimates follow also by differentiating $u=X_{\rm phys}+B(V_{\rm phys},\sigma)$, $v=V_{\rm phys}+B(X_{\rm phys},\sigma)$ in the original physical chart of OM.

Define
$$
                  D_\mu(\sigma)=\omega' C_\mu+2\omega C_\mu'.
$$
Here prime denotes arclength derivative. In imaginary projection,
$\Im(\bar G\,\partial_\sigma^2(G C_\mu))=D_\mu$.
For $j=2$ if $\mu=\nu$, and $j=3$ if $\mu=2$, Green testing gives
$$
 \begin{split}
 &\int R^{-j}\Im(\bar G V(y,\pi/2,\sigma))
                            J(-\partial_y)h_0\,dy\,d\sigma\\
 &\quad=
 -R^{2-j}\int D_\mu X^{2-\mu}\sin(\mu\phi)\,\psi
 +\frac{\sqrt2}{b}R^{3-j}
             \int D_\mu X^{3-\mu}(\sin\phi-\cos\phi)
                                  \sin(\mu\phi)\,\psi+o(1).
 \end{split}                                                       \tag{OS.10}
$$
The integrals on the right are on the entire strip times the circle, with measure $dy\,d\phi\,d\sigma$.

Here are details justifying the divergent prefactor permitted in (OS.10). Test the real and imaginary equations against $\vartheta\psi$ with the projection by $\bar G$. Work in the cylindrical divergence form of OM3. The side values of the field are zero in the support of $\vartheta$. The commutators from the cutoff against $\mathcal D$ after division by $R^j$ tend to zero. At the inner transition $X\asymp\delta$ the bound is $C R^{-j}\delta^{20-\mu}$ by (OS.7) and the test decay. At the outer transition it is at most $C R^{-j}(R/a)^{20+\mu}$ by the same estimates. Both tend to zero. The same bounds suffice for derivatives falling on the cutoff in the other terms. The leading powers in the displayed integrals may be extended to the full strip since their lost tails have the same margins even with the $R^{-1}$ factor.

For the real meridian perturbations and potential, the contribution of $V_0+V_1$ vanishes in the imaginary pairing, as this part is $G$ times a real function. For the angular term integrate twice in $\sigma$ when estimating against $V_2$, or insert the explicitly differentiated $V_0,V_1$. With (OS.7) the $V_2$ terms through these estimates cost $O(R^{2-j}(R/a)^\mu)$. This follows by Cauchy–Schwarz with the fixed exponentially decaying tests times the powers of $X$, using the meridian first derivatives in the transverse divergence terms. The angular $V_1$ terms cost $O(R^{2-j}\delta^{4/3})$. These errors tend to zero by (OS.8) in the second case. The mixed chart terms are negligible by their stated order and the cylindrical energy bounds, and the angular remainder after (OS.9) acting on $V_0$ costs $O(R^{4-j})$. This proves (OS.10). In particular no coefficient of a low positive reentrant power has been set to zero in the physical solution.

## OS5. Two nonvanishing tests

For $\mu=\nu$, $j=2$, the second integral in (OS.10) tends to zero. The first can be evaluated using
$$
          \mathcal D\left(
           \frac{X^{2-\nu}\sin(\nu\phi)}{4(1-\nu)}
                  \right)= X^{2-\nu}\sin(\nu\phi).
$$
Integrate against $\psi$ and transfer $\mathcal D$ to it. The test decay justifies both endpoints and the side values vanish. This evaluates the limit on the observation ray. In the second case $\mu=2$, $j=3$, the entire term with prefactor $R^{-1}$ is **exactly zero**. Indeed $\sin(2\phi)$ is a Dirichlet eigenfunction orthogonal in the angular variable to the observation source at every $y$. Its projection against $\psi$ is the zero finite-energy solution on the line. Equivalently use $\mathcal D(-\sin(2\phi)/4)=\sin(2\phi)$ and observe that both ray values vanish.

For the next term take the angular zero-side solution
$$
           f''+f=(\sin\phi-\cos\phi)\sin(2\phi),\qquad
                              f(0)=f(3\pi/2)=0 .
$$
Directly,
$$
       f(\phi)=\frac{\phi(\sin\phi+\cos\phi)}4
           +\frac{\cos(3\phi)+\sin(3\phi)-\cos\phi}{16}
           +\left(\frac1{16}-\frac{3\pi}8\right)\sin\phi .
$$
In fact the right side of the equation is
$(\cos\phi-\cos(3\phi)-\sin(3\phi)-\sin\phi)/2$.
Thus $f(\pi/2)=f(\pi)=-\pi/4$. Transfer $\mathcal D$ from $X f(\phi)$ to $\psi$ to evaluate the remaining integral.

Write $V_{\rm obs}=V(y,\pi/2,\sigma)$. The actual normalized stationary comparison uses
$$
      T=R^{-j}\left\{\Im(\bar G V_{\rm obs})
                   -\frac{R^2X^2}{12}
                            \Im(\overline{\mathcal L G}V_{\rm obs})\right\}.
                                                                    \tag{OS.11}
$$
For $\mu=\nu$ the extra term contributes
$\omega' C_\nu X^{2-\nu}\sin(\nu\pi/2)/12$ in the pairing by (OS.7). For $\mu=2$ the entire additional pairing tends to zero since $V_0$ vanishes on the ray and the other two traces are $o(R)$ in fixed compact log intervals by (OS.7)–(OS.8). Consequently
$$
 \begin{split}
      \lim \int T J(-\partial_y) h_0\,dy\,d\sigma
          &=\int X^{j-\mu} J(j-\mu)\,
                                  E_\mu(\sigma) h_0\,dy\,d\sigma,\\
     E_\nu &=\sin(\nu\pi/2)\left(
             -\frac{\omega' C_\nu+2\omega C_\nu'}{4(1-\nu)}
                                +\frac{\omega'C_\nu}{12}\right),\\
     E_2 &=-\frac{\pi\sqrt2}{4b}
                             (\omega' C_2+2\omega C_2').
 \end{split}                                                       \tag{OS.12}
$$
The letter $E_\mu$ here denotes a coefficient and not an exterior domain. We used integration by parts in $y$ against a compactly supported $h_0$.

Neither applicable coefficient can be identically zero. If $E_\nu=0$, then on each interval where $\omega\ne0$ one has $C_\nu=\mathrm{const}\,|\omega|^{-(2+\nu)/6}$. Likewise $E_2=0$ would give $C_2=\mathrm{const}\,|\omega|^{-1/2}$. The fixed experiment has two simple zeros of $\omega$ and smooth $C_\mu$, forcing both constants to vanish on their intervals in either case. This contradicts the stated nonzero coefficient. Thus some fixed compact test $h_0$ gives a nonzero limit in (OS.12). This calculation is where the linear variation of the angular coefficient in the three-dimensional equation enters the answer.

## OS6. True nonlinear observation at the second scale

On the fixed compact interval of $y$ containing this test use the actual normal minimum of $Y_{\rm new}$ in $|\xi|<cR$ along the reference normal, in the sense of OM5. Its signed scalar is denoted by $S_R$. The old physical field at the center is smaller than every power of $a$. The weighted derivative there is
$$
         - R X G+R^3 X^3\mathcal L G/12+O(R^4).
$$
The variation at the center in the weighted field is $t\eta\delta^\mu V_{\rm obs}+O(t^2\eta^{-C})$. All fixed derivatives on a slightly smaller observation neighborhood have at most polynomial costs by (RA.4), local ball estimates and the separation of the physical rays. These facts hold by the same Taylor argument used in OS3 and the unshifted comparison in OM2. In particular the old second derivatives are bounded there, and the new change and its first two derivatives are small enough by increasing $B_*$. As in OM5 the stationarity equation has positive derivative at least $c' R^2$ in the smaller tube, and the unique minimum lies a distance at most $C t\eta^{-C}$ from zero.

Project as in (OM.10), with the **exact** positive normalization left outside the projected expression. There is a positive factor $b_R$ bounded above and below on the interval, such that
$$
         -\frac{S_R}{t\eta\delta^\mu R^j}
                       = b_R\,(T+o_{L^2}(1))+o_{L^2}(1).         \tag{OS.13}
$$
Indeed the Taylor shift of height in the normal direction is parallel to the old derivative at first order. Quadratic remainders, old value errors, and replacing the stationary direction by the old direction are negligible on the stated scale by the polynomial bounds and large $B_*$. Conjugation by $\sqrt{\rho/b}$ gives a positive factor since its normal derivative contributes only a real multiple of the value in the determinant. The size of the weighted derivative divided by $RX$ is comparable to $|G|$. After normalizing the leading powers the omitted derivative term in the projection costs $O(R^{3-j})\|V_{\rm obs}\|_{L^2}$ on the compact interval. This tends to zero for $j=2$ by (OS.7). For $j=3$ the ray trace is $o(R)$ as already proved. This establishes (OS.13) without multiplying an unbounded sequence by a factor tending to one inside a distributional limit.

By (OS.12), $\|T\|_2$ on this interval is bounded below by a fixed positive constant by Cauchy–Schwarz. Equation (OS.13) gives the corresponding lower bound for the normalized signed value. Every admissible exposed graph of the given neighborhood lies within the minimized range, since $K>D+1$. Its trace modulus is therefore at least $|S_R|$ there. The physical area is comparable to $R\,dy\,d\sigma$. Applying the lower comparison in (OS.3) proves
$$
               \mathcal P\ge c t^2\eta^2(\eta/R)^{2\mu}R^{2j+1}.
$$
For $\mu=\nu,j=2$ this is the first lower bound in (OS.1). For $\mu=2,j=3$ it is the second one. The powers in the claimed two-scale consequence follow directly from $R=a^3$ and $\eta=a^D$. At each fixed $D$ the constants and the threshold on $a$ can depend on the chosen profile. The argument neither excludes profiles changing with the scale nor changes the incoming experiment.
