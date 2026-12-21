# A second physical scale after cancellation of the logarithmic Gaussian symbol

## GT1. A delayed transverse signal

Use LG1–LG6 on the actual MV2 initial chambers with RC and OM. Denote by $F_j,B_{c,j}$ the compact input profiles of LG3 and by $P_j,Q_j$ the corresponding solutions of (LG.5). In particular the optional buried height $t\eta^2P$ in RC1 is zero. Write $P_\infty,Q_\infty$ for the solutions for the limiting profiles. Use the same sole incoming plane and the same physical recalculation of the full impedance as there. All statements below concern the prescribed construction. They do not impose any imaginary mismatch at a remote point of the chamber.

**Theorem GT.** Despite the exact cancellation of the entire limiting transverse symbol in LG2, there is $c>0$ such that for all sufficiently large fixed $j$, then all sufficiently small admissible $a$ depending on $j$, **every** admissible MV4 exposed graph has
$$
             \Phi_{\rm new}(h)\ \ge\
                   c\,t^2\eta^{22/3} R^{11/3},
                       \qquad R=a^3,\quad \eta=a^D,\quad D>4 .    \tag{GT.1}
$$
Here $K>D+1$ can be used in the size neighborhood of MV4 and the exponent $B_*$ of $t=\eta^{B_*}$ can be taken sufficiently large as in LG. More generally $R=a^{1+\epsilon}$ for any fixed $0<\epsilon\le2$ is permitted, with constants and smallness thresholds allowed to depend on $\epsilon$. The diagonal can satisfy both (LG.1) and (GT.1). The constant in (GT.1) is common to the late truncations. This is a lower bound below the scale in (OM.1), not a restoration of the latter with a uniform positive coefficient.

The mechanism involves a real component unmeasured by the leading transverse symbol. It has an outward tail of indicial order $-2/3$. The variation of the direction of the original pressure along the seam makes this tail transverse again when propagated to a larger physical observation annulus. We give a second test in which the low powers themselves are eliminated at **every finite truncation**. Merely taking a formal limit in the leading symbol before going to a smaller scale of error would be invalid.

## GT2. The hidden coefficient

Write $\nu=2/3$, $\alpha=3\pi/2$. The second profile has an expansion
$$
        Q_j(x,\phi,\sigma)
            = K_j(\sigma)\,x^{-\nu}\sin(\nu\phi)
                         + O_j(x^{-2}),\qquad x\longrightarrow\infty,
                                                                    \tag{GT.2}
$$
with the needed fixed cylindrical derivatives and $K_j\to K_\infty$ smoothly. The same expansion holds for the limit. To see this, lift the side values of $Q_j$ with a function constant in $\phi$. This and the remaining source in (LG.5) are bounded with rapid enough decay, for instance $O(e^{-10|y|})$, $y=\log x$, by LG3. The lifted zero-side problem is symmetric about $\alpha/2$ because the data are equal, the sector and the operator $\mathcal K$ have the mirror symmetry, and the energy solution is unique. Use the sine expansion as in LG3 with the odd indices. The first coefficient is the convolution with $-e^{-\nu|y|}/(2\nu)$, hence has the indicated $e^{-\nu y}$ term at positive infinity, whose coefficient is a continuous integral of the source against $e^{\nu y}$. The remaining modes start at $2$ in the exponent and have $L^2(d\phi)$ bound by the convolution of $C e^{-2|y|}$ with the source norm. The same estimates hold after the fixed $y,\sigma$ derivatives. The equation gives the bounds in $\phi$ by differentiation and one-dimensional embedding. This proves (GT.2), convergence of its coefficients and their angular derivatives, and a remainder bound even uniform for sufficiently late $j$.

By LG2–LG3,
$$
          \Im(\bar G Q_\infty)_o+
                    \omega' x^2 P_{\infty,o}/12=0,
                        \qquad o:\phi=\pi/2 .
$$
Since $P_\infty=O(x^{-20})$ and $\sin(\nu\pi/2)\ne0$, this proves
$$
                   K_\infty=G C,\qquad C\ \text{real}.           \tag{GT.3}
$$
It does not imply $C=0$. In fact $C$ is nonzero at both simple zeros of $\omega$. Here is the calculation, including the normalization.

Fix such an angle $\sigma_0$. Use Mellin variable $s$ for $Q$ and $z=s-2$ for its forcing, with the transform convention of LG. Since $\widehat F(z,\sigma)=\omega^2 f(z)$, at $\sigma_0$ both $P_\infty$ and its first angular derivative vanish. Its second derivative has transform $2\omega'(\sigma_0)^2 A_z(\phi) f(z)$. Both side values in (LG.5) for $Q_\infty$ are zero at $\sigma_0$ since $F$ and the limiting $B_c=(0,R_{\rm carr}/G_1)$ vanish there by LG2. Here $R_{\rm carr}$ denotes the scalar $R$ of (OM.11), distinct from the observation radius $R$. Also $\mathcal K P_\infty=0$ at this angle. The angular equation therefore gives
$$
    \widehat Q_\infty(s,\phi,\sigma_0)
       =-\frac{2G(\sigma_0)\omega'(\sigma_0)^2 f(z)}{4(z+1)}
                                      (A_z(\phi)-A_s(\phi)).
                                                                    \tag{GT.4}
$$
Indeed $(\partial_\phi^2+s^2)A_z=4(z+1)A_z$ and both $A_z,A_s$ have unit boundary values. This computation holds first away from the discrete exceptional parameters on the strip of convergence and then by continuation. The pole at $s=-\nu$ is the coefficient in (GT.2) times $\sin(\nu\phi)$ by the integral at positive infinity. The residue of $A_s(\phi)$ there is $(2/\alpha)\sin(\nu\phi)$. Since $A_z(\phi)$ is regular at $z=-8/3$, we obtain
$$
           C(\sigma_0)
          =\left.\frac{2}{\alpha}\,
                \frac{2\omega'(\sigma_0)^2 f(z)}{4(z+1)}
                                     \right|_{z=-8/3}\ne0 .        \tag{GT.5}
$$
Indeed $f(-8/3)=-3e^{64/9}/2$. We have used no assertion of exact parallelism for $K_j$ at a finite index.

## GT3. The true field on the second annulus

Put $p=1+\epsilon\le3$, $R=a^p$, $\delta=\eta/R$. In the larger annulus and its continuation toward the cutoff use
$$
          X=r/R,\qquad y=\log X,\qquad
           \mathcal D=\partial_y^2+\partial_\phi^2 .
$$
Retain $x=r/\eta=X/\delta$ for evaluation of the input profiles. Let $W$ be the actual outgoing response in (RC.3), with the real two-component prescription reassembled as the physical complex field. Use its weighted version and the normalized solution
$$
                   V=\widetilde W/(t\eta^3\delta^\nu).
$$
On a tube $c_j\eta<r<c a$ it has zero side data and the homogeneous weighted physical equation. Here $c_j$ is a sufficiently large fixed number exceeding all support radii at the given truncation, and $c$ is sufficiently small for the model cutoff of LG4 to equal one. Realize RC with the stated power $N\ge12$ or increase it for any fixed derivative losses needed below. On a fixed compact $X$ interval inside the observation subcone about $\pi/2$ the local corrector of RC is absent. In particular
$$
             \widetilde Y_{\rm new}
                  =\widetilde Y+t\eta^3\delta^\nu V
                                      +o_j(t\eta^3\delta^\nu R^2) \tag{GT.6}
$$
in $L^2(dy\,d\sigma)$ on the observation. For the error use (RC.4), the fixed trace estimate and the conversion by $R^{-1/2}$ to this measure on compact intervals. The same comparison is available through the fixed low derivatives at polynomial costs by interior balls disjoint from the carrier supports, taking larger $N$ first. All little-oh terms with subscript $j$ in this proof mean $a\downarrow0$ for that fixed truncation.

The energy proof of LG4, before taking the trace, gives on this tube
$$
 \begin{split}
     V&=V_j^0+V_j^1+V_j^2,\\
     V_j^0&=K_j X^{-\nu}\sin(\nu\phi),\\
     |V_j^1|&\le C_j\left(
                       \delta^{2-\nu}X^{-2}
                      +\eta^{-2}\delta^{20-\nu}X^{-20}\right),\\
 \|V_j^2\|_{\rm cyl}
           &\le C_j\left(\eta\delta^{-\nu}
                         + (R/a)^\nu
                         +\eta^{-2}\delta^{-\nu}(\eta/a)^{20}\right)
                                  =o_j(1).                         \tag{GT.7}
 \end{split}
$$
The cylindrical norm is the square root of the integral in (OM.5) over this tube. For $V_j^1$ the bound holds also for the fixed derivatives in $y,\sigma,\phi$ used below. Indeed $V_j^0+V_j^1$ is exactly
$$
             \delta^{-\nu} Q_j(x,\phi,\sigma)+
                          \eta^{-2}\delta^{-\nu} G P_j(x,\phi,\sigma)
$$
there. Use (GT.2) and (LG.6). The remaining interior residual and cutoff errors in the energy proof of LG4 have bounds
$$
       C_j t\{\eta^4+\eta^3(\eta/a)^\nu+
                                    \eta(\eta/a)^{20}\}.
$$
The remaining lift of the side data is supported on the input annulus. Thus outside it (RA.4), with side Poincaré for the value in the cylindrical norm, gives the last line of (GT.7) after division. In particular we have used the explicit error bounds in LG4, not merely its final little-oh on the reference face. The displayed limits follow from $D>4$ and $1<p\le3$, which also give
$$
                        \eta^{-2}\delta^{20-\nu}\to0 .
$$
Consequently $V$ tends on compact $y$ intervals to $V_j^0$ in the $L^2$ norm with first meridian derivatives and in the trace norm at $\phi=\pi/2$.

## GT4. A test eliminating low powers before either limit

Choose a polynomial
$$
        J_*(z)=\prod_{l=1,3,\ldots,2m-1}\big(z^2-(l\nu)^2\big).
$$
Take $m$ large enough to give the decay rate $\Lambda>24$ below and $(p-1)\Lambda>2p+2$. For any smooth compact test $h_0(y,\sigma)$ let $\psi$ be the zero-side finite strip-energy solution
$$
         \mathcal D\psi=J_*(-\partial_y)h_0\,
                        (\delta_{\pi/2}+\delta_{\pi})/2 .
$$
By sine expansion only odd indices occur and the first $m$ of them vanish on the tails by evaluation at their two indicial roots. The rest decay at rate at least $(2m+1)\nu$, giving $O(e^{-\Lambda|y|})$ for the function and its first derivatives and fixed angular derivatives on the tails, by increasing $m$. The argument is the strip calculation of OM3 with the even reflection enforced. This choice has $J_*(2-\nu)\ne0$. Including **all** positive roots in this polynomial would incorrectly remove the desired next term at $2-\nu=4/3$.

Define the real observation
$$
        T_a=R^{-2}\Im(\bar G V_o)
                      -\tfrac1{12}X^2\Im(\overline{\mathcal L G} V_o).
                                                                    \tag{GT.8}
$$
The subscript $o$ is as in GT2. In the equation multiplied by $r^2$ the true local operator has the form
$$
             \mathcal D+r^2(\mathcal L+\mathcal K)+\mathcal R
$$
of LG4. The degree-zero meridian expression $\mathcal K$ here is in $X,\phi$ by homogeneity. It is real, with no angular derivative in $\sigma$. Use the cylindrical divergence form for meridian terms. By OM3 the remainder coefficients and their needed fixed derivatives are $O(r^3)$, with mixed terms from the angular variation of the chart higher still. The angular term can be integrated twice in $\sigma$ in the weak equation. In the mixed terms the positive extra powers from the first angularly varying graph term at order six more than pay for the permitted $1/r$ loss on an angular derivative of an energy field.

Test this equation against $\bar G\,\vartheta\psi$ in imaginary part and divide by $R^2$. Here $\vartheta$ is a real radial cutoff supported in the tube of GT3, one from $2c_j\eta$ to $c a/2$, with bounded first two $y$ derivatives. The side data of the field and the test are both zero in this region. Reflection gives the same field at the two observation rays. The result is
$$
 \begin{split}
   \lim_{a\downarrow0}\int T_a J_*(-\partial_y)h_0\,dy\,d\sigma
      ={}&-\int X^2\Im\big(\bar G(\mathcal L+\mathcal K)V_j^0\big)
                                             \,\psi\,dy\,d\phi\,d\sigma\\
         &-\frac1{12}\int X^2\Im(\overline{\mathcal L G}(V_j^0)_o)
                                     J_*(-\partial_y)h_0\,dy\,d\sigma .
 \end{split}                                                       \tag{GT.9}
$$

We verify the cutoff and convergence details, since they protect the two different limiting operations. The only terms with a large prefactor left in the Green calculation are the commutator of $\mathcal D$ with the cutoff, and the measured trace on the left. At the lower cutoff $X\asymp_j\delta$ the commutator costs at most
$$
                   C_j R^{-2}\eta^{-2}\delta^{\Lambda-\nu}
                                                        =o_j(1)
$$
using (GT.7), the test decay and the bounded length of this transition in $y$. At the upper cutoff $X\asymp a/R$ the profile terms and error in (GT.7) have bounded local energy, and $C_j R^{-2}(R/a)^\Lambda=o_j(1)$ suffices. In the remaining terms $r^2/R^2=X^2$. In the meridian part integrate by parts once using first derivatives of the field, the perturbation of the metric and the test, including the derivatives of $\vartheta$. Angular differentiation of the pure angular term can be moved to the test and the smooth coefficients. The two terms bounding $V_j^1$ then contribute at most $C_j(\delta^{2-\nu}+\eta^{-2}\delta^{20-\nu})$, since the tests decay faster than the indicated powers at both ends. The $V_j^2$ contribution is $o_j(1)$ by Cauchy–Schwarz with the same weights. The terms of order $O(r^3)$ after division by $R^2$ acting on $V_j^0$ tend to zero by the test decay and the factor $R$. For the other terms of the field use the same estimates with one more power of $X$ on the test. All surviving power integrals extend to the whole strip by the same tail bounds. The compactly tested second term of (GT.8) converges by the trace estimate in GT3. This proves (GT.9) for each fixed $j$.

In particular we never insert $K_j=G C$ in any expression multiplied by $R^{-2}$. A nonzero imaginary part of the finite coefficient in the projected leading power is harmless after the exact testing. For instance its own integral is proportional to $J_*(-\nu)=0$. The Green calculation eliminates uncontrolled returns from the outer part of the actual physical problem by the same test, before the division is used to infer any limit.

## GT5. The nonzero limit and normal comparison

Now take the limit of the **right side** of (GT.9) as $j\to\infty$. Use (GT.3). The meridian term and scalar potential have zero imaginary pairing because $C$ and the angular sine are real. The remaining angular term satisfies
$$
            \Im\big(\bar G\,\partial_\sigma^2(G C)\big)
                                      =\omega' C+2\omega C'.
$$
For its integral use
$$
       \mathcal D\left(\frac{X^{2-\nu}\sin(\nu\phi)}
                                  {4(1-\nu)}\right)
                       =X^{2-\nu}\sin(\nu\phi).
$$
This identity, the zero side values and the exponential test decay allow transfer of $\mathcal D$ to $\psi$. Since $-\Im(\overline{\mathcal L G}G)=\omega'$, the double limit of the left side of (GT.9) is
$$
 \int X^{2-\nu} J_*(2-\nu)\sin(\nu\pi/2)
     \left\{-\frac{\omega' C+2\omega C'}{4(1-\nu)}
                                +\frac{\omega'C}{12}\right\}
                                  h_0\,dy\,d\sigma .              \tag{GT.10}
$$
At either zero $\sigma_0$ the braced expression is
$-(2+\nu)\omega' C/(12(1-\nu))$, nonzero by (GT.5) and the simple-zero condition. Choose a fixed smooth compact test giving a nonzero value in (GT.10). Thus the pairing in (GT.9) is bounded away from zero by a fixed constant for all sufficiently late $j$ and then sufficiently small $a$ at each such $j$. In particular $\|T_a\|_{L^2(dy\,d\sigma)}$ on a fixed compact interval of $y$ has a common positive lower bound.

For that interval use the actual normal minimum of the changed total at scale $r=RX$. Its signed scalar is denoted by $S_R$ with the orientation of (MV.1). It exists in the small tube $|\xi|\le c'R$ by the local argument of OM5. More explicitly, the old trace at the center is smaller than all powers and its weighted normal derivative is
$$
                -RX G+ R^3 X^3\mathcal L G/12+O(R^4)
$$
by the MV2 comparison on polynomial radii as in OM2. Interior balls of comparable radii use the common Taylor polynomial of the two smooth comparisons to sufficiently high order. The true change and its first two derivatives on a smaller subcone cost $O_j(t\eta^{-C})$ for a fixed power by RC, (RA.5) and interior estimates. Thus the derivative of the real stationarity equation is bounded below by a fixed multiple of $R^2$ in that tube, after decreasing $c'$ and increasing the strength exponent. The actual minimum has height $O_j(t\eta^{-C'})$. In the determinant the first displacement term is parallel to the old conormal, and all quadratic errors are negligible relative to $t\eta^3\delta^\nu R^2$ after increasing $B_*$. As in OM5 keep the exact positive normalization outside. We have on the compact interval
$$
          -\frac{S_R}{t\eta^3\delta^\nu R^2}
                          = b_R\big(T_a+o_{L^2,j}(1)\big)
                                         +o_{L^2,j}(1),           \tag{GT.11}
$$
where $b_R$ is positive and bounded above and below by fixed constants. Indeed use (GT.6), the displayed weighted conormal and the fact that the trace $V_o$ has bounded $L^2$ norm there by (GT.7). The omitted conormal term divided by $RX$ and then by $R^2$ costs only $O(R)\|V_o\|_2$. The conjugating factor is real and bounded, and differentiating it in the imaginary determinant gives only a real multiple of the modulus squared. This proves (GT.11), without moving a varying multiplicative factor through (GT.9).

Every admissible exposed displacement is in the minimized range for large $K$. Its true trace has modulus at least $|S_R|$ there, and area comparable to $R\,dy\,d\sigma$. Apply the uniform lower transfer of OM5 for these actual motions. From (GT.11) we obtain the lower bound
$$
       c R \left(t\eta^3(\eta/R)^\nu R^2\right)^2
                                  =c t^2\eta^{22/3} R^{11/3}.
$$
This proves (GT.1), simultaneously with all smallness choices of the LG diagonal by taking $a$ sufficiently small at each fixed $j$.

## GT6. What an additional real height can remove

There is a genuine freedom that prevents reading (GT.1) as a universal obstruction to further compensation. Retain RC with the same tensor but allow the real additional height $t\eta^2 P(x,\sigma)$ there. It adds $-xG P$ to the side values for $Q$ in (LG.5). Thus its profile contribution is $G$ times the real harmonic strip solution for $-xP$, with no contribution to the leading imaginary symbol. Its outward $x^{-\nu}$ coefficient is
$$
              - G\frac{2}{\alpha}\int_0^\infty x^\nu P(x,\sigma)\,dx .
$$
This follows by projecting the harmonic equation on $\sin(\nu\phi)$ and using the convolution kernel $-e^{-\nu|y|}/(2\nu)$ with the two boundary terms. Fix a smooth real bump $b_0$ inside $1<x<2$ with $(2/\alpha)\int x^\nu b_0(x)\,dx=1$. The choice
$$
                        P(x,\sigma)=C(\sigma)b_0(x)
$$
is real, smooth and even in the angle, and cancels **the limiting** coefficient (GT.3). The parity follows from that of the actual profile data and the uniqueness of the strip solution. This is allowed physically by (RC.3) with no other change. The new higher Taylor errors belong to the same $O_j(t\eta^4)$ lift budget of LG4. The argument of LG3–LG6 for the leading combined cancellation still works after including this added harmonic in $Q$ and in the parallel height formula (LG.8). In particular the extra harmonic is $O(e^{-\nu |y|})$ with the fixed derivatives, so its transverse contribution vanishes and the truncation of its parallel correction tends to zero in $L^2(dx\,d\sigma)$. For the individual control comparisons the added real height can be included in the ordinary control, with the same leading transverse observation. It leaves the nonzero limiting leading inputs unchanged.

This removes the nonzero coefficient in (GT.10). At finite $j$ the coefficient need not be parallel to $G$, and this real choice is not claimed to cancel it exactly there. Even a cancellation of this test on the limiting profiles does not produce a single fixed finite room admitting infinite exact improvement.
