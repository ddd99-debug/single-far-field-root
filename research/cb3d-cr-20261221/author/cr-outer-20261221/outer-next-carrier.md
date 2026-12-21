# The next physical carrier term and a third-order repair

## RD1. Experiment and scope

Use the MV2 initial rooms and the exterior of RG1. We retain the unit physical incident wave $e^{iz_{\rm phys}}$, reflection $M$, auxiliary symmetry $J$, arclength $\sigma=b\theta$, and the rotated real coordinates of RC1 for the physical pair. This is a continuation of RC and LG. Letters $x=r/\eta$, $y=\log x$, $\alpha=3\pi/2$ and the ray subscript $o$ have the meaning of OM and LG. Use $D>4$ fixed, $\eta=a^D$, and $t=\eta^{B_*}$ with a sufficiently large fixed $B_*$ for any prescribed finite list of small graph costs. The buried sign is the one for the graph $u=B(-r,\sigma)$ in RC. The exposed height is a real normal height directed from the room into the exterior.

**Theorem RD.** There are actual buried motions formed by the ordinary profiles and compensated oscillations of RC, with radial supports
$$
       |\log (r/\eta)|\le 2|\log\eta|^{2/3},
$$
and actual exposed heights $h$ in the MV4 neighborhood, such that
$$
  \Phi_{\rm new}(0)\asymp t^2\eta^3,\qquad
             \Phi_{\rm new}(h)=o(t^2\eta^9),\qquad
   \|h\|_{C^k}\le C_k t\eta^{-k}                                \tag{RD.1}
$$
for every fixed $k$ in the last estimate. The quantities on the left use the physical recalculated envelope, both pressures, area and four-power impedance at each surface. The limiting profiles $F,R$ are the same nonzero ones as in LG2. They are retained with the finite positive tensor realizations below. Each mechanism alone still has the obstruction $c t^2\eta^7$ throughout the allowed outer height neighborhood. As in LG, by a diagonal selection one can make all graph changes tend to zero in every fixed smooth norm. The same proof gives (RC.4) with $N=12$ and $\|W\|_{\mathcal X}\le C t\eta$. No new incidence or remote data are introduced. We do not restore the original doublet after the motions.

There are two different issues at this order. The uncorrected LG tensor has a nonzero third-order transverse signal in the strip, even allowing a fresh ordinary velocity at the next power. But it can be removed by changing the angular diagonal at relative order $\eta$. The uniform physical inequality $|\eta x U|\le\sqrt{X D_1}$ is met **for the corrected, varying profiles**. RG still applies at the leading profile level if a single fixed positive radial coefficient is imposed. We first calculate and solve the strip equations, and then give the error bounds in the true outgoing problem.

## RD2. One more order at both walls

Use
$$
 \gamma=-\frac{\sqrt2}{b},\qquad
 \mathcal B=\frac{\gamma}{12}(\mathcal L-1)+5B_4 ,
$$
where $\mathcal L$ is as in RC1 and $B_j$ are the constant physical coefficients through order five of the signed wall $B$. In the wall comparison the next term in (RC.1), and the derivative on the opposite exposed side, are
$$
 \begin{split}
 p_I&= rG-r^3\mathcal L G/12+r^4\mathcal B G+O(r^5),\\
 p_\Sigma&=-rG+r^3\mathcal L G/12+r^4\mathcal B G+O(r^5).
 \end{split}                                                     \tag{RD.2}
$$
Here the buried derivative is $\partial_u$ of the weighted total, the exposed derivative the physical unit normal derivative of that weighted total. For the actual initial fields these estimates apply on the indicated polynomial annuli with errors $O(a^\infty)$ in addition, through fixed scaled and longitudinal derivatives. The comparison of MV2 and OM2 gives this by interior or smooth wall estimates, using one sufficiently high finite Taylor order for each required estimate. The costs on balls of radius comparable to $r$ are polynomial if $r$ is bounded below by a fixed power of $\eta$. In particular the comparison errors can be absorbed into the displayed remainders on all such annuli below.

To check the signs, the weighted equation in the physical meridian has lower part
$$
            \mathcal L+(u+v)\gamma(\mathcal L-1)+O(r^2)
$$
in its angular and scalar coefficients near the rim. The quadratic term is $-Guv$, the cubic term vanishes and the quartic particular term is as in OM2. The degree-five term is symmetric under interchange of $u,v$ by the common mirror-even Taylor expansion. Write it as
$$
 C_0(u^5+v^5)+C_1(u^4v+uv^4)+C_2(u^3v^2+u^2v^3).
$$
Substituting $u=B(v,\sigma)$ gives $C_0=B_4G$. The meridian Laplacian gives $20 C_0+2C_2=0$, $12 C_1+6 C_2=\gamma(\mathcal L-1)G$, hence $C_1=\mathcal B G$. The pure symmetric degree-four harmonic is proportional to $\Re(u+iv)^4$. Its side derivative shifted to the cubic graph costs $O(r^5)$. Changing the exposed coordinate derivative to the actual normal costs the same order by the zero trace and graph slope $O(r^2)$ in the comparison. The degree-four powers in the derivatives have **equal** signs. With $\omega=\Im(\bar G G')$, it follows that
$$
     \Im(\bar G\mathcal B G)=\gamma\omega'/12,\qquad
     \mu=\mu_0+r^2\mu_2+r^3\mu_3+O(r^4),\qquad
     G_1^2\mu_3=\gamma\omega'/12.                                \tag{RD.3}
$$

Write the profiles of LG2 as
$$
    F=\omega^2 f,\quad X=D_1=x\omega^2 H,\quad U=x\omega\omega' u_*,
 \quad
   \widehat f(z)=-\tfrac32\cos(3\pi z/4)e^{z^2},\quad
   \widehat H(z)=e^{z^2},\quad
   \widehat{u_*}(z)=(z-14)V(z)/6 ,
$$
with $V$ the entire function of LG2 and $H(e^y)=e^{-y^2/4}/(2\sqrt\pi)$. We seek a correction $D^{(1)}=x\omega^2 H\,d(x)$ to $D_1$ with multiplier $\eta$, while keeping $X,U$ unchanged through that power. Higher order corrections will be specified in RD6. The ordinary height is
$$
           t L+t\eta^2 P_2+t\eta^3 P_3,\qquad L=-F/x .
$$
Throughout the strip computations $P_2,P_3$ are real profiles. The superscript of $D^{(1)}$ denotes a correction, not a moment in RG.

Write $B_c=i R/G_1$ in the rotated coordinates as in LG3, with $R$ the LG profile (RG.1). Define
$$
     R_3=\frac{\gamma}{4}\omega' x^2(4+\partial_y)X
                            + x\partial_\sigma(\omega D^{(1)}).
                                                               \tag{RD.4}
$$
Then the data for the response (RC.3), divided by $t\eta$, through the new power are
$$
 GF+\eta^2\left[-x^2(\mathcal L G)F/12+B_c-xG P_2\right]
    +\eta^3\left[x^3(\mathcal B G)F+iR_3/G_1-xG P_3\right].        \tag{RD.5}
$$
Indeed in the carrier term the only new contribution from the original profiles comes from the radial derivative of $r^3\mu_3$ in (RD.3). It gives $3G_1^2\mu_3 x^2(4+\partial_y)X$ in the transverse determinant. The other radial terms start at least two orders later than the leading carrier effect, as $p_1/(rG_1)=1+O(r^2)$, $\mu_\sigma=\mu_0'+O(r^2)$, the mixed entry is $rU$, and the graph factor of RC1 is $1+O(r^4)$. The correction of the angular diagonal gives the second term of (RD.4). We justify the uniform use of this expansion in RD6–7.

## RD3. Two strip responses and an elementary transfer

Use the same flattened chart and $\mathcal D=\partial_y^2+\partial_\phi^2$ as in OM3. Through the third power the weighted operator multiplied by $r^2$ is
$$
 \mathcal D+\eta^2 x^2(\mathcal L+\mathcal K)
       +\eta^3 x^3\left[\gamma(\sin\phi-\cos\phi)(\mathcal L-1)
                            +\mathcal K_4\right]+O(r^4).          \tag{RD.6}
$$
Here $\mathcal K$ is the real order-two meridian operator of LG3. With $(Z_1,Z_2)=x(\sin\phi,-\cos\phi)$ the next meridian operator is
$$
  \mathcal K_4=-4B_4 x^{-1}
       \left\{\partial_{Z_1}((Z_1^3+Z_2^3)\partial_{Z_2})+
              \partial_{Z_2}((Z_1^3+Z_2^3)\partial_{Z_1})\right\}.
$$
Both operators have coefficients depending only on $\phi$ in cylindrical derivatives. Indeed the off-diagonal coefficient of the meridian matrix through this order is minus the sum of the two wall slopes, the diagonal and determinant errors start at degree four, and angular chart shifts involve derivatives of the signed graph starting at degree six. In the angular and scalar terms expand $(b/\rho)^2=1+\gamma(u+v)+O(r^2)$ with $u+v=r(\sin\phi-\cos\phi)+O(r^3)$. The remainder in (RD.6) has the indicated coefficient bounds through differential order two in $(y,\phi,\sigma)$, by the smooth chart and Taylor expansion. In particular no real meridian perturbation of degree one acts on a previous correction.

Take the finite strip energy responses $G P_F,\ Q,\ S$ with side values respectively the coefficients at $1,\eta^2,\eta^3$ of (RD.5), equal on the two sides, solving
$$
 \begin{split}
   \mathcal D P_F&=0,\qquad P_F|_{\rm sides}=F,\\
   \mathcal D Q&=-x^2(\mathcal L+\mathcal K)(G P_F),\\
   \mathcal D S&=-x^3\left[\gamma(\sin\phi-\cos\phi)(\mathcal L-1)
                            +\mathcal K_4\right](G P_F).
 \end{split}                                                    \tag{RD.7}
$$
Insertion of a normal height $t P_{F,o}/x$ adds the following terms to the observed pair at the two higher orders, by (RD.2):
$$
        C_2=Q_o+x^2(\mathcal L G)P_{F,o}/12,\qquad
        C_3=S_o+x^3(\mathcal B G)P_{F,o}.                         \tag{RD.8}
$$
All these calculations use the same physical arclength and the weighted pair. We will make $C_2=C_3=0$ on the entire logarithmic line, including the parallel components. This is a profile calculation. Passage to the actual fields is below.

Here are details of the transfer used repeatedly. Consider a real scalar strip problem $\mathcal D q=h$ with equal data $q=d_s$ on the two sides and smooth, bisector-even $h$. Real pairs are handled componentwise. The source and side data used below have entire radial transforms with estimates on vertical lines $w=p+i\tau$ of the following type for all fixed angular derivatives, including the $\phi$ derivatives of sources:
$$
 C(1+|w|)^M\exp\{(p-m)^2-\tau^2+C|\tau|\}.                       \tag{RD.9}
$$
The constants can change with the derivative order. We can allow a finite sum of such bounds, and take them on the lines $p=(2k+1)/3$, $k\in\mathbb Z$, provided on every bounded vertical strip there is corresponding Gaussian decay at large $|\tau|$. This grid keeps distance $1/3$ from the real numbers $2l/3$. All initial transforms have the full estimates. For instance
$$
    \widehat P_F(z,\phi)=-\tfrac32\omega^2
                       \cos(z(\phi-\alpha/2))e^{z^2}
$$
by the cosine in $\widehat f$ and the harmonic strip formula. The shifts by $x^m$ in (RD.7) give the values $m=2,3$. The functions of LG2 used in $R$, and $u_*$, satisfy (RD.9) before shifts with $m=0$ by their entire expressions with removable quotients. A real shift of finitely many units may equivalently be estimated directly from these expressions.

For an entire transform with these bounds, inversion by Fourier on a vertical line and shifting to a line at bounded distance from $m-y/2$ proves, in every fixed $y$ and angular derivative, a bound by
$$
           C(1+|y|)^M x^m e^{-y^2/4}.                            \tag{RD.10}
$$
Indeed the real exponent $p y+(p-m)^2$ is $my-y^2/4+(p-m+y/2)^2$. The horizontal integrations tend to zero for each finite shift. Conversely these inversions have the claimed transforms by Fourier uniqueness and analyticity. The inputs are thus smooth and rapidly decreasing. For data with a finite sum of the bounds use the sum or the weaker common estimate with an extra $e^{C|y|}$. Conjugation symmetry gives real inverses.

Existence and uniqueness for the strip follow by lifting the sides and using the side Poincaré inequality, as in LG3. Its transformed solution is meromorphic from the ODE $\partial_\phi^2+w^2$. To see the estimates, lift the equal sides by a constant in $\phi$, then invert the zero-side problem in the sine basis. The denominators are $w^2-(2l/3)^2$, $l\ge1$, with only simple possible poles. On the grid of (RD.9) both linear factors are separated from zero. At large $|\tau|$ the same holds on any bounded vertical strip. The resulting $L^2$ bounds in $\phi$ have only polynomial losses, and the ODE then bounds each subsequent derivative by induction and the one-dimensional embedding. This proves (RD.9) for the meromorphic solution on that grid, and Gaussian decay at large imaginary parts on bounded strips. Identification near the imaginary axis follows by Fourier transformation of the energy solution, or directly by inversion on that axis. Differentiation in $\sigma$ commutes with the strip problem for these data.

By symmetry only odd $l$ occur in pole residues. For the observed trace at $\pi/2$ the factors $\sin(l\pi/3)$ further remove all multiples of three. All remaining simple poles are canceled by the **entire** factor
$$
             A_w(\pi/2)^{-1}=2\cos(\pi w/2)-1 .                  \tag{RD.11}
$$
This follows also from the ratio of cosines in OM4. The product of (RD.11) with the observed transform is entire and still satisfies (RD.9) on the grid and the strip bounds. The same holds after adding any explicit observation with entire transform satisfying the same estimates. Thus a desired subtraction of such an observed response can be effected at strip level by adding equal side values with transform minus this product. The side-to-observation transfer for the harmonic strip is $A_w(\pi/2)$ on the imaginary axis. The realness and decay of the inverse side profiles follow by (RD.10). This argument concerns only the profiles of (RD.7), not division of a radiation trace by a formal symbol.

## RD4. A failure of the fixed tensor and its repair

For the moment set $P_2=P_3=0$. Write the real determinant as $[G,Z]=\Im(\bar G Z)$. In the radial transform this denotes the complex-linear extension of the **real** pairing of the two components. By LG2–3,
$$
                       [G,C_2]=0 .                               \tag{RD.12}
$$
For clarity the second entry in (RD.5) with the leading tensor is exactly the input of (LG.5). The Mellin bracket on the ray after projection is
$m(z)(z-14)\omega^2\omega'\widehat f(z)+A_{z+2}(\pi/2)\widehat R(z+2)$.
The formula $\widehat R(z+2)=(z-14)\omega^2\omega' p(z)$ of LG2 and $p=-m\widehat f/A_{z+2}$ give zero. The strip observations here are genuine finite-energy ones as in LG3.

First also put $d=0$. Let $P_f$ denote the harmonic extension of $f$, so $P_F=\omega^2 P_f$. Then $[G,S]=\omega^2\omega'\Psi$ where the real scalar response solves
$$
 \begin{split}
      \mathcal D\Psi&=-5\gamma x^3(\sin\phi-\cos\phi)P_f ,\\
      \Psi|_{\rm sides}
        &=\frac\gamma{12}x^3 f+
                         \frac\gamma4 x^2(4+\partial_y)(xH).
 \end{split}                                                     \tag{RD.13}
$$
Indeed $[G,(\mathcal L-1)(G P_F)]=\omega' P_F+2\omega\partial_\sigma P_F=5\omega^2\omega' P_f$, and the real meridian term pairs to zero. The sides follow from (RD.3)–(RD.5). Define
$$
                   C_*=\Psi_o+\gamma x^3 P_{f,o}/12 .
$$
The uncorrected third projection is $\omega^2\omega' C_*$. It is nonzero. To check it, evaluate the meromorphically continued strip calculation at $w=3$ for this third-order transform, so the transform of $P_f$ in the source is at zero and is the constant $\widehat f(0)$. The zero-side solution of $(\partial_\phi^2+9)q=\sin\phi-\cos\phi$ has zero observed value. In fact the particular term $(\sin\phi-\cos\phi)/8$ has equal side value $-1/8$, and adding $A_3(\phi)/8$ gives zero at $\pi/2$ since $A_3(\pi/2)=-1$. Thus the volume term contributes zero there. The $f$ side value cancels the explicit observation since $A_0(\pi/2)=1$, whereas the other side value gives
$$
                       \widehat C_*(3)=-5\gamma/4\ne0 .           \tag{RD.14}
$$
We used $\widehat H(0)=1$ and the shift to $w-2=1$ in the radial derivative. No divergent moment of a physical solution was taken. Even an extra ordinary profile at relative order $\eta$ would contribute at this transverse order with the multiplier $m(1)=0$ from OM4, for profiles admitting that meromorphic strip test. More explicitly its leading harmonic term is parallel to $G$, and two steps later its signed projection is the ordinary second-order formula with $z=w-2$. This assertion applies, for example, when that additional harmonic response has the rapid decay imposed on $P_F$ here.

For the repair set
$$
        \widehat{3x^2 H d}(w)=
                   -\big(2\cos(\pi w/2)-1\big)\widehat C_*(w).
                                                               \tag{RD.15}
$$
This determines a real $d$ since $H>0$. For $\Psi$ both the sides and the force have (RD.9) with $m=3$, as does the explicit summand of $C_*$. The transfer of RD3 therefore proves
$$
        |\partial_y^j d|\le C_j x(1+|y|)^{M_j}
                           \qquad (j=0,1,\ldots).                 \tag{RD.16}
$$
The new part of (RD.4) is $3\omega^2\omega' x^2 H d$. It adds to the third projected response a harmonic term with precisely this side value. By (RD.15), its observation cancels $\omega^2\omega' C_*$ identically. The calculation does not divide by $\omega$ or by its derivative at any angle.

## RD5. Real ordinary corrections and the hidden power

Now both $C_2,C_3$ are parallel to $G$ on the entire line. For each $j=2,3$ let $C_j^0$ be the corresponding expression after (RD.15) but before adding $P_2,P_3$. Set
$$
 \widehat{xP_j}(w,\sigma)=
       \big(2\cos(\pi w/2)-1\big)
              \left(\frac{\Re(\bar G C_j^0)}{|G|^2}\right)^{\!\wedge}
                      (w,\sigma) .                              \tag{RD.17}
$$
The real product inside the transform is formed on real $y,\sigma$. All sources and side terms used in the third equation retain (RD.9) with $m=3$, since the extra side has the entire transform in (RD.15) times a fixed smooth angular factor. The second equation has that estimate with $m=2$ by LG2. Thus (RD.17) gives real smooth profiles with (RD.10) for $xP_j$ with $m=j$, including fixed angular derivatives. The summands $-xG P_j$ in (RD.5) produce harmonic corrections, so (RD.8) now satisfies
$$
                          C_2=C_3=0 .                            \tag{RD.18}
$$
There is no physical choice of a complex pair of ordinary velocities. Each $P_j$ is a single real height and it acts in (RD.5) in the direction $-G$.

For any fixed $0<\nu<2$ the final strip solutions obey
$$
             Q,S=O(e^{-\nu |y|})                                 \tag{RD.19}
$$
with all fixed derivatives. Indeed in $|\Re w|<2$ the only possible poles of the symmetric solutions are at $w=\pm2/3$. Their residues are multiples of $\sin(2\phi/3)$, visible at $\pi/2$. They must vanish by (RD.18), since both explicit additions in (RD.8) are entire after radial transformation. The estimates of RD3 now allow shifting to any two nonexceptional lines in that strip with the desired decay. At $\pm2$ a hidden residue need not vanish. We do not continue (RD.19) past this power.

## RD6. Implementation by real oscillations

A positive tensor at each finite scale is essential. Define real auxiliary functions
$$
  a_0=\sqrt{xH}\,\omega,\qquad
  b_0=x^{3/2}\omega' u_*/\sqrt H ,
         \qquad a_0 b_0=x U .
$$
All their fixed derivatives in $y,\sigma$ have Gaussian bounds with at most a fixed exponential and polynomial cost in $|y|$, by (RD.9)–(RD.10) for $u_*$ and the explicit $H$. Use the following exact entries before cutoff:
$$
 \begin{split}
   X_\eta&=a_0^2+\eta^2(xH+b_0^2),\\
   D_{1,\eta}&=a_0^2+\eta a_0^2d+
                         \eta^2(xH+b_0^2+a_0^2d^2),\\
   T_{12,\eta}&=\eta a_0 b_0=rU .
 \end{split}                                                     \tag{RD.20}
$$
In particular the linear change of $D_1$ is exactly $D^{(1)}$. Set
$$
   a_*=\sqrt{xH}\sqrt{\omega^2+\eta^2},\qquad
   b_*=\frac{\omega b_0}{\sqrt{\omega^2+\eta^2}} .
$$
Represent the matrix as the sum of the rank-one matrices in the directions $(1,\pm1)$, each vector times its transpose, with respective multipliers $(a_*\pm\eta b_*)^2/4$, and two remaining diagonal matrices. The mixed waves contribute off-diagonal $\eta a_0 b_0$, and diagonal $(a_*^2+\eta^2 b_*^2)/2$ to both entries. The two remaining diagonal coefficients are strictly positive. The first is
$$
      \tfrac12 a_0^2+\tfrac12\eta^2 xH+
                              \eta^2(b_0^2-b_*^2/2)
$$
and in the second the first summand is replaced by
$a_0^2(1+2\eta d+2\eta^2d^2)/2$. Here $|b_*|\le |b_0|$ and $1+2v+2v^2\ge1/2$. This proves positivity with exact physical mixed entry even near the zeros of $\omega$. The coefficient $b_*$ is odd and $a_*$ even under $J$, so the mixed waves are interchanged and the diagonal roots are even.

Let $L_\eta=|\log\eta|^{2/3}$ and let $\chi_\eta(y)$ be a smooth even real cutoff, one on $|y|\le L_\eta$, zero on $|y|\ge 2L_\eta$, with uniformly bounded fixed derivatives. Multiply the wave amplitudes by $\chi_\eta$ and the ordinary heights by $\chi_\eta^2$. Each required rank-one wave is available from (RC.9). For the direction $(1,1)$ use covector $(1,-1)$ and conversely, and for the coordinate directions use the opposite coordinate covectors. Divide the indicated roots by the square root of the corresponding positive Hessian factor. Indeed the Hessian is symmetric and positive of rank one, killing precisely its covector by homogeneity. The factors and their inverses have bounded fixed physical derivatives in the small wall chart. For the mixed roots one uses the signed values $(a_*\pm\eta b_*)/2$. This explicit decomposition replaces the compact-subset assumption on the mixed support in RC1, which was only a sufficient condition for obtaining roots there. The new tensor is $\chi_\eta^2$ times (RD.20). Use the real compensating mean (RC.11) computed with these actual waves, this actual tensor and the actual $p_1$. All heights are real and even under $J$. Extend to the mirror wall by $M$.

We give details of the harmless polynomial losses in RC for this changing family, since a fixed-profile assertion alone would not imply this implementation. On the support $r=\eta^{1+o(1)}$, so $r>\eta^2$ and $r<\eta^{9/10}$ eventually. The kth physical tangential derivatives of the amplitudes are bounded by $C_k\eta^{-6(k+1)}$. Here and below such bounds hold for all sufficiently small $\eta$ at each fixed order. To verify the assertion, factor $\sqrt{xH}$ out of the roots. The ratios $b_0/\sqrt{xH}$, $d$ and all their fixed $y,\sigma$ derivatives cost at most $\eta^{-o(1)}$ by (RD.10),(RD.16). This costs no inverse Gaussian. Physical radial differentiation costs at most $\eta^{-1-o(1)}$ per derivative. For the angular quotient $\omega/\sqrt{\omega^2+\eta^2}$ the cost per derivative is at most $C_k\eta^{-1}$ by scaling the one-variable function. After division by $xH$ the remaining diagonal squares are at least $\eta^2/2$, and differentiating their roots through order $k$ costs at most an additional $\eta^{-2k}$ from the root, besides the differentiated inputs. These bounds, with slack, give the claim. Also $p_1\ge c r$ and the actual $p$ and $1/p_1$ obey the same crude derivative bounds, by (RD.2) on these polynomial annuli.

Use $\lambda b$ an integer nearest $b\eta^{-A}$ with $A=100$ and $q=t\eta^2$ as in RC. Take the chart thickness for material transport and the localized normal cutoff of RC3 a small fixed multiple of $\eta^2$. They miss the entire observation subcone about the exposed ray. We spell out why (RC.4) now holds with $N=12$.
* The WKB input $A_jp$ in (RC.10) with its $k$th derivatives costs at most $C_k\eta^{-6k-12}$, where $A_j$ is a wave amplitude. The uncanceled volume residual of order $J_*$ through fixed order $k$ therefore costs at most
$$
       C_{J_*,k}\lambda^{1-J_*+k}\eta^{-6(J_*+2+k)-12}
$$
apart from the cutoff term exponentially small in $\lambda\eta^2$. This uses the same tangential count as RC3, since the metric and wall of the initial member are unchanged. Further derivatives of the normal cutoff occur only in this exponential region. The RA3 inverse and local zero-value estimates on balls of radius comparable to $\eta^2$ thus give arbitrary fixed powers of accuracy by increasing $J_*$. Frequency prefactors are polynomial. For products at a nonzero covector the same construction applies once more. In fact each extra tangential derivative of a retained amplitude costs at most a factor $\eta^{-6}$ in the crude bounds, and each additional symbol term buys a factor $\lambda^{-1}\eta^{-6}$. The initial prefactor for such a product may cost a fixed power of $\eta^{-1}$ depending on $A$, immaterial to the second construction. As in RC4 one uses the conormal error from the first construction only in a first derivative bound for lifting, chosen arbitrarily small first.
* At zero covector a term of index $j\ge3$ costs at most $C_j q\lambda^{2-j}\eta^{-6(j+1)-18}$ including first derivatives. This follows directly from the two amplitudes and one $p$ in (RC.10), with at most $j+1$ tangential derivatives on them. A first derivative bound $e$ on boundary data here suffices for a lift of energy at most $C e\eta^{-2}$ by the same chart thickness. The sum through any fixed truncation therefore gives $o(t\eta^{12})$ after lifting and (RA.5). The retained part is exactly (RC.3), by the bilinear transpose calculation of RC4, with the new heights in place of $h_0$.
* In (RC.6) the costs now use $\eta^{-2}$ for the chart cutoff derivative. The oscillatory cost is bounded by $C\sqrt t\,\eta^{-2A}$, the remaining cost by $C t\eta^{-3A}$. In the second bound the leading multiplier carries $\lambda^2$ and the other terms of (RC.11) require at most three tangential derivatives and $1/p_1$, all within the spare $\eta^{-A}$. Thus $B_*>20A+40$ suffices for the remainder in (RC.6). Increase $B_*$ as needed for any required finite smooth graph costs. Each such norm of the heights is bounded by $\sqrt t$ times a fixed power of $1/\eta$ independent of $B_*$. Choose the WKB orders after $B_*$. All local inverse uses stay within the original $V_{3a/4}$ and the support conventions of (RA.5).

In addition, the actual effective data of $\widetilde W/(t\eta)$ differ from (RD.5) in the following controlled sense. Inside $|y|\le L_\eta$ the difference is $O(\eta^4)$ times a Gaussian bound of the form $C e^{-c y^2}$ with $c>0$ after reducing $c$, through first $y,\sigma$ derivatives. Indeed the entries (RD.20) are exact polynomial sums in $\eta$ with Gaussian coefficients by (RD.16), and the ordinary tails have the same type of bounds. Insert (RD.2)–(RD.3) in (RC.3), using $\partial_r=r^{-1}\partial_y$. All unused remainders cost at most the asserted order times a finite polynomial in $x,1/x,1+|y|$ before decreasing the Gaussian rate. Here the reciprocal pressure expansion uses $p_1/(rG_1)=1+O(r^2)$ with $G_1$ bounded below. The errors $O(a^\infty)$ of the initial comparison in these estimates can first be bounded by any required power of $r$ on the support. For $|y|>L_\eta$ both the data and the displayed profiles of (RD.5) are bounded through first derivatives by $C e^{-c y^2}$, including all cutoff derivatives. This tail is smaller than every power of $\eta$ in any fixed exponentially weighted integral. In particular no angular derivative of a singular individual root enters this last slow data estimate.

## RD7. A full-face error estimate

The effective data of $\widetilde W/(t\eta)$ are uniformly bounded in $H^1(dy\,d\sigma)$ by RD6. A lift into the tube by a fixed smooth angular function near each side has bounded physical energy. The two transverse derivatives in cylindrical coordinates have energy measure $dy\,d\phi\,d\sigma$ and the longitudinal part has the extra factor $r^2$. Vanishing off the small side-data region, the lift creates bounded form residual in $\mathcal X'$ by (RA.3)–(RA.4). Thus (RA.5) gives
$$
                      \|W\|_{\mathcal X}\le C t\eta .             \tag{RD.21}
$$

Choose $\nu<2$ in (RD.19) so close to two that
$$
                    \nu(1-1/D)>3/2 .
$$
Using a smooth upper cutoff $\chi(r/a)$ as in LG4, define the approximate weighted field throughout the sector by
$$
       t\eta\,\chi(r/a)\left(GP_F+\eta^2 Q+\eta^3 S\right) .      \tag{RD.22}
$$
Extend by zero outside its tube. We claim its difference from $\widetilde W$, after undoing the local weight for the norm, is $o(t\eta^{9/2})$ in $\mathcal X$. The mismatch of boundary data is $O(t\eta^5)$ through first derivatives in the $H^1(dy\,d\sigma)$ estimate just used, by RD6 and the rapid decay of the side profiles at the upper cutoff. Lift it as for (RD.21).

For the volume residual after multiplication by $r^2$ use (RD.6) and (RD.7). Before differentiating the cutoff a bound on $r<c a$ is
$$
              C t\left(\eta r^4 e^{-c' y^2}
                           +\eta^3 r^2 e^{-\nu |y|}\right).
$$
Indeed all terms through the two displayed corrections in (RD.6) acting on $G P_F$ have been matched, and the first perturbation acting on $Q,S$ is of coefficient size $O(r^2)$. Take the $L^2(dy\,d\phi\,d\sigma)$ norm to bound the scaled energy dual. The volume measure cancels the $r^2$ multiplier and the tests are controlled in the remaining measure by side Poincaré and (RA.3)–(RA.4). The two bounds are
$$
                   O(t\eta^5),\qquad
                   O\big(t\eta^3 a^2(\eta/a)^\nu\big)
$$
by integrating to $y=\log(ca/\eta)$ and using $\nu<2$. The cutoff commutator costs
$$
              O_L(t\eta(\eta/a)^L)
                 +O(t\eta^3(\eta/a)^\nu)=o(t\eta^{9/2})
$$
for sufficiently large $L$. At the vertex a lower cutoff may be sent to zero on each member by the decay of (RD.19), including the first derivatives, and side Poincaré for the tests. The outgoing condition is unchanged by (RD.22) off the tube. This proves the claim by (RA.5).

The local pieces in (RC.4) are absent on a fixed subcone of the observed ray. The same argument as in LG4, using the ordinary exterior trace estimate for the $\mathcal X$ error, therefore proves that the actual change on the full reference cut is given in weighted coordinates by (RD.22) with error $o(t\eta^{9/2})$ in physical $L^2$. Weights need only be used on the fixed chart and may be extended positively and smoothly by one away from it. The old reference value has error $O(a^\infty)$ by the initial comparison, hence negligible here for each fixed power in $t$.

## RD8. The exposed motion and the two separate tests

Use the smooth real height
$$
        h=t\,\chi(r/a)\chi_0(r/\eta^2)\frac{P_{F,o}}x             \tag{RD.23}
$$
on the chart and zero elsewhere, with $\chi_0$ zero below one and one above two. The rapid bounds on $P_F$ absorb all fixed powers of $x,1/x$ from derivatives and cutoffs, giving the last estimate of (RD.1). The new graph joins flatly, and its reflected copy uses the same prescription. Take $B_*$ large enough for MV4. This moves only the cut and the envelope, not the intersection whose total is being evaluated.

On $\eta^2\le r\le c a$ the comparison and (RD.2) apply for the old derivative with an additional error $O(a^\infty)$ if necessary. The scaled-norm errors, (RD.21) and (RC.4) give ordinary first derivatives of the physical change of cost $O(t\eta^{-C})$ on the short normal segments, by interior balls of radius comparable to $r$ inside the observation subcone. The same reasoning gives second derivatives of the total of cost $O(\eta^{-C})$, increasing $C$ if necessary. The near-wall terms do not meet these balls. Thus Taylor errors involving the change of derivative or a quadratic displacement cost at most $O(t^2\eta^{-C'})$ for some fixed finite $C'$ independent of $B_*$. This is negligible by increasing $B_*$. The $O(r^5)$ term of (RD.2) times the height costs $O(t\eta^5)$ in the scaled $L^2(dx\,d\sigma)$ norm. The uncovered part of $P_{F,o}$ at $x<2\eta$ is negligible to any fixed power by (RD.10).

Adding the displacement contribution to (RD.22) now cancels $G P_{F,o}$ and leaves exactly the two observed coefficients of (RD.8), both zero by (RD.18), with the common upper cutoff. The smooth weight tends uniformly to one in this shrinking tube and the area factors stay uniformly equivalent, with the unperturbed surface measure divided by $\eta$ tending locally to $dx\,d\sigma$. Hence
$$
 \frac{\|Y_{\rm new}|_\Sigma\|_2}{t\eta^{3/2}}
       \longrightarrow \|G P_{F,o}\|_{L^2(dx\,d\sigma)}>0,
            \qquad
       \|Y_{\rm new}|_{\Sigma_h}\|_2=o(t\eta^{9/2}).
$$
The first norm is positive by the nonzero Mellin transform of $P_{F,o}$. The pulled trace bounds use dominated convergence for the scaled profiles and the global error of RD7 for the remainder.

All graph displacements are supported off the passages with the smallness in any prescribed finite norm furnished in RD6 and (RD.23). Near the rim their sizes and slopes are smaller than required for the disjoint transports of the two wall pairs. In particular the buried supports are at distance $\ge c\eta^2$ from the exposed ray and the varied height there is $o(\eta^2)$. Use the actual maps of RC2 and MV4. The smooth material boundaries, topology, exterior connectedness and positive volume margin persist. For uniformity in the Robin estimates the original mode energies are bounded on the supports by MV2 and (RA.3). Their local $H^2$ costs on these supports are at most polynomial by MV2 and the right-angle estimates, or smooth wall estimates on polynomial balls in the buried annulus. The small $C^2$ and scaled form perturbations therefore preserve (MV.7) and the uniform inverse estimates exactly as in OM5 and LG5. The perturbed walls are unchanged sufficiently near the seam on each finite member. This is all that the local edge decay passage of MV5 needs there in addition to the uniform larger-region estimates. Consequently both bounds of (MV.8) apply uniformly, with the recalculated physical impedance and area, proving (RD.1).

For the separate tests use the ordinary height including its $P_2,P_3$ terms by itself, or the oscillations including their own mean by themselves. For the expansion through $Q$ only, use any $\nu_0<2/3$ with $\nu_0(1-1/D)>1/2$, allowed because $D>4$. No poles are crossed for this decay of the second profile. In RD7 the uncorrected third-order terms of the side data and volume equation now cost $O(t\eta^4)$ in the lift and dual estimates, and the cutoff costs $o(t\eta^{7/2})$ by $\nu_0$. This gives the two-term trace approximation at that accuracy. The isolated second transverse projections are just the nonzero ones in LG3, since the $P_2$ side contribution is parallel and a higher-order tensor correction does not enter. On a fixed compact interval of $0<x<\infty$ witnessing either nonzero projection, the signed minimum in the reference normal obeys (OM.10). Equivalently the derivative and Taylor bounds above allow minimizing in the normal variable up to distance $c\eta$ exactly as in OM5. Its modulus divided by $t\eta^3$ converges in scaled $L^2$ there to the absolute value of the corresponding second transverse projection divided by $|G|$, since the global error $o(t\eta^{7/2})$ has the requisite scaled accuracy. Thus the lower comparison in (MV.8) gives the asserted uniform $c t^2\eta^7$ for each separate input on every permitted exposed height.

## RD9. Verification of the effective-side tests of RF

This section checks the hypotheses (RF.1)–(RF.2) of the return calculation separately from the upper bound in (RD.1). Use $s=\eta^\kappa$ with $1/D<\kappa<4/5$. The supports of the buried changes lie below $\eta^{9/10}$ by RD6. In a fixed observation subcone at $r\asymp s$ take
$$
                  w=\widetilde W/(t\eta).
$$
It is an even homogeneous solution of the weighted equation on the original sector tube, with (OM.5) by (RD.21) and the lift and side Poincaré argument of RD7. In (RC.4) the local term is absent here and the norm error is $o(t\eta^{12})$. In the measure $d\log r\,d\phi\,d\sigma$ its $L^2$ cost is at most an additional factor $C/s$, by the ordinary local energy bound in (RA.4). It solves the homogeneous weighted equation in this tube. The old cut comparison has error $O(a^\infty)$ through first derivatives at these polynomial distances, so in particular $o(t\eta^{15})$ for each fixed $B_*$. This verifies (RF.1).

Write $f_\eta$ for the equal side values of $w$. Their expansion is (RD.5) with the error estimated in RD6. In particular the integral of $r^4(1+|\log r|^L)|f_\eta|$ in $dr\,d\sigma$ costs $O_L(\eta^5(1+|\log\eta|^L))$. For a smooth real angular test $\zeta$ the coefficient in the second test of (RF.2) is
$$
 \begin{split}
  \mathcal B_{\rm RF}(\zeta)
    &= 4\int x R\,\zeta\,dx\,d\sigma+
                     \frac23\int x^3\omega F\,\zeta'\,dx\,d\sigma\\
    &= 9 e^{16}\int \omega^2\omega'\,\zeta\,d\sigma .             \tag{RD.24}
 \end{split}
$$
Indeed $\Im(G\mathcal L(\bar G\zeta))=-\omega'\zeta-2\omega\zeta'$ and the first term there cancels the side contribution of $-x^2(\mathcal L G)F/12$ in (RD.5). The $P_2$ contribution is parallel. All higher terms are negligible by the weighted estimates of RD6. For the second equality integrate (RG.1) against $x$, giving $\int xR\,dx=3e^{16}\omega^2\omega'$ since $\widehat H(-4)=e^{16}$. Also $\int x^3 F\,dx=\omega^2\widehat f(-4)=3e^{16}\omega^2/2$. Integration by parts in $\sigma$ finishes (RD.24). This nonzero functional proves (RF.2). The constant phase used for the calculation cancels from both determinant expressions.

Thus the correction through (RD.18) keeps the RF input. Any lower conclusion from that test uses the RF argument, not just the two strip orders. The construction provides actual suppression through these orders, with no assertion of zero loss or of a common geometry on which arbitrarily many corrections can be made.
