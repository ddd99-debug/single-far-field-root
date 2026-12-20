# Author-side check of accumulating helical loops

I checked (Y24)–(Y28) in [helix-loops.md](../hm-20261220/helix-loops.md), continuing the author check of (Y1)–(Y12) in [hm95-helix-check.md](hm95-helix-check.md). This is an author argument and countercheck, without an independent service verdict. I use the same coefficient convention and mixed inverse assumptions. The original tree and the reconnected positive room use the **respective** fixed mixed problems in [helix-limit.md](../hm-20261220/helix-limit.md) and [helix-tunnel.md](../hm-20261220/helix-tunnel.md).

**Finding.** The prescribed pairs of coefficients do give protected, simple, real-analytic loops of exact complex zeros of the mixed field, with the claimed summability on fixed meridians. There is an important qualification on other zeros. Each selected band has positive sign at its inner circle and negative sign at its outer circle. Between any consecutive selected bands one therefore gets **at least one additional zero on every meridian**. The proof does not determine simplicity or a global graph for those extra zeros. The second quadrature is nonzero at the selected endpoints and does not vanish identically on any open patch. Any statement of pointwise failure everywhere between the selected loops would be false. I reported this distinction to the principal author and checked the revised final paragraph of helix-loops §4, which now states it explicitly.

## 1. Finite targets, shifts and uniformity in the loop parameter

Write $b_i(\ell)$ for a target on the free-coefficient differences $a_i$ of helix-start and $T$ for the fixed finite triangular transformation including the row constants of (HT2). The latter operates in absolute Fourier order, followed by demodulation and the same two real components as in (Y3). In a stage ending at index $j$ take as the output the transformed difference $T(a-b)$ through $j$, followed by the weights of (Y5). The targets at indices through $K$ vanish. At the first substep all lower free-coefficient differences from their targets are zero. Triangularity leaves only the last transformed residual, with order-one unscaled bound depending on this fixed stage. That last residual may contain infinitely many Fourier coefficients. It is enough that the old graph and old outputs have the prescribed finite shifted derivative bounds. It need not be a trigonometric polynomial.

On a finite list of polynomial targets the shift identity is exact. At relative frequency $m$, rephase the shifted field and its conjugate companion in opposite directions. Both outputs, the original order $1+m$ and the conjugate partner from $1-m$, then transform by the same scalar $e^{\mathrm im\tau}$. Translate the targets too. This gives the same law for the difference, hence for its projection, synthesis and finite iterations. The weighted triangular maps commute with this translation. In (Y25) the targets involve only absolute characters $0,1,2$, hence only relative orders $-1,0,1$. Their norms on any fixed bounded strip, with any fixed number of derivatives, are uniformly bounded for $0<\epsilon\le1$. This uses no rotation of the apparatus or any new external illumination.

It is essential here to distinguish the residual in the new iteration from the discrepancy of the **actual pressure** from the analytic model. Even if the former is zero, the prescribed changes can contribute to the latter. Nevertheless the latter still has its first possible nonzero free term above $\nu_K>200$. At later substeps the low residuals are bounded by (Y8), and the targets of those low rows remain zero. For [mirror-helix-transfer.md](../hm-mirror-20261220/mirror-helix-transfer.md) (HT3) it suffices to expand through weight $89/6$ and to isolate the discrepancy at exponent 14. The nonzero prescribed target terms are well beyond this weight. More explicitly their contribution after dividing the pressure by its leading $t$ is $O(t^{\nu_{K+1}-2})$ or smaller to leading order, even if forced logarithms occur later. The tolerance error from the low rows still has the factor $s^{-4/3}$ in §4 of that file and is absorbed by the low residual after the first substep. On the scaled high block the worst cost of a discrepancy of relative order 12 is already bounded by the $s^6$ term of helix-limit §3 before polynomial losses. The exact first low negative moment from (HL11) handles its possible $s^{-2/3}$ term at row 9. No division by the target amplitude is used.

Consequently (Y7) and the derivative estimates of (Y9)–(Y10) apply with the same bounds at this fixed finite list. The weak-load identity in §4 of helix-limit computes a difference of outputs on the same chart near the vertex. Fixed targets drop out exactly. The complex ball of radius $s^{16}$, second derivative bound $s^{-40}$ and first scaled residual bound $s^{\nu_j-1}$ of (Y11) are unchanged after enlarging the initial scale. The translated finite contraction is the same one checked in §4 of the preceding author note. The unprojected tail is now the tail of a difference with uniformly bounded target norms, so the strip loss still gives (Y8).

For a starting family bounded in every fixed smooth norm on a common strip, only finitely many of those bounds are used first to fix the exponents in (Y6) and then the scales $B,R_0$. The through-$K$ seed and the ten-row control neighborhood of (Y3) stay the same. Enforce a common smaller low-ball margin. At any fixed $p$ a crude increment on a substep is bounded by $C_{p,j}R_l^{12+p}$ before using the small residual. The constants from all the pre-solve estimates at the next scale are polynomial in $R_l$ as in helix-limit §5. The sharpened bound for $l>0$ includes the factor $\exp(-\delta_{l-1} L_{l-1}/3)$ with the strip losses of (Y4). For every fixed $p$ this gives a uniform summable tail, even if $p$ is far above $d_j$. Thus the family after the first target is bounded in every fixed norm, and the second stage can use this fact in choosing scales common to the family. None of these arguments needs continuity of the resulting graph as a function of $\epsilon$. This allows the band radius to be chosen **after** the uniform estimates.

## 2. Checking the powers and resonances in (Y26)

For $a=3m+2$, $b=a+1$, put $\nu=\nu_a$, $\gamma=4/3$. Then
$$
  \nu=4m+10/3,\qquad \nu_b=4m+14/3,\qquad
  \nu_{b+1}=4m+6,\qquad
  \phi_a(\pi/4)=\phi_b(\pi/4)=
           (-1)^{m+1}\frac{\sqrt3}{2}\sqrt{2/\alpha}.
$$
Thus both factors dividing the two targets are nonzero. On $x=-(\varrho^2-1)/2$ one has $\xi=1,\eta=1+\delta$, $S=\delta$, $X_{\rm tr}=-\delta$, $t_0=\sqrt2\delta$ and $\theta=\pi/4$. Here $X_{\rm tr}$ denotes the straight transverse coordinate, distinct from $X=x/\delta$ in (Y24).

In the expansion of the **difference from (Y1)** all earlier coefficients vanish. In particular any resonances of $\nu_a,\nu_b$ with smaller exponents separated by four or its multiples have zero forcing from that discrepancy. The earlier integer terms of the actual field are taken with all the model's corrections and cancel under subtraction. The remaining two free terms lie $4/3$ apart, which is not an integer shift. The first possible potential correction to the $\nu$ term in the strip appears at $\nu+2$. The weight
$$
                \beta=\nu_b+1/4=\nu+19/12
$$
is below that power and below $\nu_{b+1}$. It is off the entire set $\{\nu_i+l:l\in\mathbb Z_{\ge0}\}$, since that set has denominator dividing three. Hence neither a relative first power nor a logarithm is forced through this weight in the conjugated difference. A flat change of chart with the common smooth bounds makes errors of arbitrarily high fixed order uniformly, by increasing the finite derivative count before applying Taylor's inequality. The strip estimate with higher annular derivatives gives the $O(t_0^\beta)$ remainder in value and after one logarithmic radial or angular derivative, as in focus-jets §3.

The model vanishes exactly along this ray. Restoring $\varrho^{-1/2}$, which is $1+O(t_0)$, gives the following more explicit expression for the two finite targets:
$$
 \delta^2 t_0^{-\nu} F(\delta,X_0,\ell)
   =(1+\delta)^{-1/2}
       \{\epsilon(\cos\ell+\mathrm i)-\mathrm i t_0^\gamma\}
       +O(t_0^{\gamma+1/4}).
$$
The same estimate holds for the differentiated remainder. Thus (Y26) holds with $\kappa=1/4$. A relative correction of order one arising from the cylindrical conjugation is present, accounted for in the term $O(\epsilon t_0)$ of (Y26).

## 3. Real root, sign, rank, and the rest of the zero set

For each finite target family the large leading exponent of the discrepancy implies at least the fixed low derivative bounds needed in (LC1)–(LC3) of [rooms-oblique-limit-check.md](../hm-rooms-20261220/rooms-oblique-limit-check.md). No smoothness of all orders of that finite-stage mixed field at the edge is assumed. After normalization, uniformly near $X=-1$,
$$
  F(\delta,X,\ell)=c(1-X^2)+O(\delta),\qquad c=\sqrt{2/\alpha}.
$$
This estimate includes the required bounded $X$ derivatives, with the differentiated leading term and the same error for one logarithmic radial or angular derivative. It follows from the analytic model through any fixed low orders and the uniform higher discrepancy estimate. Consequently the real zero near $-1$ exists for all angles on a common small interval. Its difference from $-1$, and the two indicated derivatives of this difference, are $O(\delta)$. On compact bands of positive radii the field is real analytic at these interior points of the mixed fluid, so the root is real analytic there.

Set $A=\delta^2 t_0^{-\nu}F(\delta,X_0,\ell)$ and let $D$ be the averaged $X$ derivative in helix-loops. Then $D=c_*+O(t_0)$ with $c_*=2c$ real and the same differentiated bounds. The exact real equations are
$$
 \delta^2t_0^{-\nu}(X_*-X_0)=-\frac{\Re A}{\Re D},\qquad
 \delta^2t_0^{-\nu}R=\Im A-\Re A\,\frac{\Im D}{\Re D}.
$$
They imply both lines of (Y27) with the indicated derivatives. For $u=t_0^\gamma/\epsilon\in[1/2,2]$ the second scaled expression divided by $\epsilon$ equals $1-u+o(1)$ and its logarithmic radial derivative equals $-\gamma u+o(1)$ uniformly. In particular the signs at $u=1/2,2$ are positive and negative respectively. There is one simple zero at every angle in this band. The first scaled expression divided by $\epsilon$ at $u=1$ equals $-\cos\ell/c_*+o(1)$, separating $\ell=0,\pi$ on the same fixed middle circle for small $\epsilon$.

At a zero, the derivative of the scaled expression for $R$ is its positive scale factor times the derivative of $R$. The determinant in variables $X,\delta$ of $(\Re F,\Im F)$ is $(\partial_X\Re F)(\partial_\delta R)$ along the projected branch, hence nonzero at the zero. The real and imaginary differentials of $U_{\rm mix}$ have rank two there since the changes of spatial coordinates and complex scalar factors are nonsingular for $\delta>0$. The implicit zero graph is periodic by uniqueness in the band and forms an embedded real analytic loop, as the azimuth itself parametrizes the circle without repeats modulo $2\pi$ and has nonzero tangential speed.

When the next successful band is inward of the preceding one, the outer boundary of the new band has negative $R$ and the inner boundary of the preceding band has positive $R$. There must be another zero between these circles on every meridian. This shows why the selected loops cannot be interpreted as an exhaustive description of the zeros. The endpoint signs alone already disprove vanishing on a full collar. Real analyticity of the residual on the connected punctured collar excludes vanishing on any open subset. Any competing full zero graph with the same edge and same slope has $X\to-1$ uniformly by compactness of the circle and smoothness, so it must equal $X_*$ in a sufficiently short collar.

## 4. Resetting the two rows and preserving the compact tests

Index the individual stages, including resets and intermediate zero stages, by $n=1,2,\ldots$. For a stage at index $j$ the available small norm is shifted $C^{d_j}$, $d_j=\lfloor\nu_j/2\rfloor>P_0$. Start a successful pair with all differences zero below $a$ at a stage end. Set $a_a$ to the specified finite polynomial and then $a_b$, holding $a_a$ at that same polynomial. Record one band with the uniform strict inequalities of §3. Reset $a_a$ with the system ending at $a$. At that time $a_b$ may have changed arbitrarily, since it was outside the reset system. Nevertheless the graph is smooth on the retained strip and the newly computed $a_b$ has finite bounds. Now reset $a_b$ with all earlier differences zero, then impose the zero row at $a+2$. This leaves the correct initial data at $a+3$. No pair requires the first reset to keep its later member. After the second reset and the intervening zero stage, both free coefficients remain zero at all subsequent stage ends.

The strict inequalities are stable in the $C^{P_0}$ graph topology for a fixed recorded band. The compact set lying over that band at $X$ near $-1$ is a positive distance inside the common mixed fluid, even when it includes a prospective reflected wall of the other obstacle. The changing part of the mixed graph lies on the inner side of the rim. The restricted solution varies continuously in energy by the resolvent identity (F16). Interior Helmholtz estimates on a slightly larger compact neighborhood give continuity in the required values and derivatives in physical coordinates. Thus the margins for the endpoint signs, the logarithmic derivative of the scaled residual, the uniform real-root interval and the angular separation at the middle circle persist in a ball of radius $\eta_r>0$ about the graph recording band $r$. Multipliers like $t_0^{-\nu}$ on this fixed band are finite. No uniform lower bound on the radii is used.

Let $\eta_*$ be a strict low-ball and geometry allowance. Before stage $n$ one may take its bound less than
$$
             2^{-n-3}\min\big(\{1,\eta_*\}\cup
             \{\eta_r\mid\text{band }r\text{ already recorded}\}\big).
$$
An empty list of bands is omitted from the minimum. For a band recorded just after stage $n_0$ the entire later sum is at most $2^{-n_0-3}\eta_r<\eta_r/2$. In particular the budget for the two assignments of any new pair may be fixed **before** selecting its small $\epsilon$. The next radius is then taken small using §1, with $2\epsilon$ chosen so that even the outer edge of the new band is below half the preceding inner radius. Use summable strip losses and a bound on each stage's first annular scale tending to zero, for example $2^{-n}$. The allowed differentiability orders tend to infinity even with resets, since each index is used only finitely many times in the stated schedule. The series of increments hence converges in every fixed smooth norm on a common positive strip. Continuity of the finite weighted coefficient maps on flat differences gives the exact model sequence at the limit, as in helix-limit §5.

At the limit the root on each sufficiently small recorded band is the unique branch on the common collar of (LC3). To see this, use the same short real $X$ interval throughout the finite-stage estimates, then shrink the final collar if necessary. The derivative and sign tests on that interval persist on each band by the chosen radii. If the final splicing collar is shortened further, discard the finitely many outer bands that are no longer completely inside it. Infinitely many protected loops remain.

## 5. Whole-annulus geometry and absence of rigid patches

The true unused exterior height at $\varrho=1+\delta$ can be set equal to $-\delta X_*$ on a collar of the full circle. It is positive and has the same smooth jets as the old exterior height. The difference $g$ is flat including angular derivatives. A cutoff at distance $w$ with derivatives $O_p(w^{-p})$ therefore costs arbitrarily little in any fixed $C^p$ as $w$ decreases. For example use Taylor's remainder on all derivatives of $g$ through $p$ with order $2p+2$. This permits any prescribed finite low-norm margin. The actual mixed problem on the negative side of this collar, the positive cap and the possible bore have not been moved by this change.

To test a rigid motion, put $f=-\delta X_*$ and use the tangency expression
$$
 B_x+\omega_y z-\omega_z y
 -(B_y+\omega_z f-\omega_x z)f_y
 -(B_z+\omega_x y-\omega_y f)f_z .
$$
On the projected outer annulus this function is real analytic, because $\rho>1$ gives interior evaluation of the mixed field and the real-root derivative does not vanish there. A zero on an open patch gives zero on the connected annulus. Smooth equality of all jets at the rim with $f_0=(y^2+z^2-1)/2$ would then make every jet there of the tangency expression for $f_0$ zero. That expression is the polynomial
$$
 B_x-B_y y-B_z z+(1+f_0)(\omega_y z-\omega_z y).
$$
Its cubic terms give $\omega_y=\omega_z=0$ and the remaining terms give $B=0$. For the actual graph the sole remaining condition is $\omega_x\partial_\ell f=0$. Nonconstant values of $X_*$ on the preserved middle circles, at the same radial position for angles $0,\pi$, force $\omega_x=0$. This excludes every nontrivial infinitesimal rigid symmetry on **any** projected open patch. It does not rely on a nonanalytic perturbation of that projected face.

The other portions still require the separate geometric controls. On a compact interval of positive distance inside the rim, the newly used annuli are locally finite by the stage scale bounds. The recurring low synthesis profiles use only finitely many angular frequencies there. The passive exponential from guide-iteration §5 therefore still separates from all the trigonometric factors. On the free splice interval the patch argument of mirror-tree applies with supports away from the retained projected annulus and with the boundary jets fixed. Any open patch meeting the seams contains an open subpatch in one of the protected or free regions. The small low norms and supports away from the stem, aperture and bore retain the geometry and the connected mixed domain of the respective earlier construction. The independent full-pressure tests (Y13) or (Y19) use the small central perturbation margin. The law (Y14) remains a statement along the corresponding apparatus family, with its stated finite-member lower-bound implications for sufficiently large members. The loops describe only the mixed field, not the true full-exterior solution of either obstacle.

## 6. Tangent disk and the zero sum

Fix an azimuth $\ell$. Write $e=e_\ell$, $O=(0,e)$ and $n=(-1,e)/\sqrt2$ in the coordinates $(x,u)$. This is the unit normal pointing into the fluid at the vertex of the chosen meridian. The model curve
$$
          \Gamma(\delta)=(-\delta-\delta^2/2,(1+\delta)e)
                       =O+\sqrt2\,\delta n+O(\delta^2)
$$
is normal into the fluid to first order. On a small real neighborhood the graph formed by the actual inner height and the smooth continuation to the outer height has a smooth fluid side $x<f$. For $\rho<1$ this side near the point is the original mixed side. For $\rho>1$ it lies in the union of the actual negative fluid, the visible Neumann plane and its even reflection. The $\rho=1$ portion with $x<0$ is also interior. Thus the reflected solution is defined on the whole open side. It is smooth up to the joined wall by the flat remainder and the even analytic model. The real trace of the continued part need not vanish. Only the continuation estimate of [tangent-disk.md](../hm-20261220/tangent-disk.md) §2 is used here, not its claim requiring two nodal faces.

For completeness, split $e^{-\mathrm i\ell}U_{\rm mix}$ into its real and imaginary components at real points with this **constant** phase. The two real Helmholtz solutions extend separately. For $|u|\le K_1|\delta|^2$ and $\Re(1/\delta)>C$ consider the complex point $\Gamma(\delta)+u e_x=P+\mathrm i Q$. Its real displacement in direction $n$ is $\sqrt2\Re\delta+O_{K_1}(|\delta|^2)$, and the part of $Q$ orthogonal to $n$ is $O_{K_1}(|\delta|^2)$. The singularity disk in real source space is $P+\{v\perp Q:|v|\le |Q|\}$, with the singleton interpretation at $Q=0$. Its transverse radius is $O(|\delta|)$ and its excursion normal to the wall is $O_{K_1}(|\delta|^2)$. The smooth boundary deviates from its tangent plane by $O(|\delta|^2)$ at the corresponding scale. Since $\Re\delta>C|\delta|^2$, a sufficiently large fixed $C$ allows one to enclose that disk with padding comparable to $|\delta|^2$ inside the fluid box of the tangent-disk proof.

The free kernel and each fixed number of derivatives on the box boundary have polynomial losses in $1/|\delta|$, uniformly as the observation point moves from $P$ to $P+\mathrm i Q$. Indeed for a real source $Y$, resolve $Y-P$ into its signed component $h$ parallel to $Q$ and perpendicular length $l$. The modulus of the complex squared distance at the fraction $\eta\in[0,1]$ is
$$
  \sqrt{h^2+(l-\eta|Q|)^2}\sqrt{h^2+(l+\eta|Q|)^2}
                 \ \ge\ c|\delta|^4 .
$$
At $Q=0$ use the real distance. The Green formulas on overlapping admissible boxes agree by continuation along the indicated segment. Subtract the corresponding component of the genuine analytic model **before** using these formulas. The real error in its value and first derivatives is $O_M(|\delta|^M)$ on the whole box for every fixed $M$ by the all-order jets on the smooth side. The fixed polynomial costs are absorbed by increasing $M$. Thus each difference extends as a uniformly flat holomorphic function on this complex region, including after a fixed displacement derivative. The model itself already extends across the rim.

Let $G_1,G_2$ denote the two resulting functions. The model is zero at $u=0$ on the curve, and its real derivative in $u$ is $c_*\delta+O(|\delta|^2)$ on the displayed displacement range by the quadratic leading term. Therefore, uniformly there,
$$
  G_1(\delta,u)=c_*\delta u+
              O(|\delta|^2|u|)+O_M(|\delta|^M)\qquad(M\text{ arbitrary}).
$$
On $|u|=K_1|\delta|^2$ the first term dominates for large $C$. There is exactly one simple zero by Rouché and the zeros give a single holomorphic function $u_*(\delta)$ on the tangent disk by uniqueness. For positive real $\delta$ it equals $\delta(X_*-X_0)$ by the actual real branch and its flatness. For any fixed $b>2$, repeat the comparison on the smaller circle of radius $|\delta|^b$ with $M>b+1$. This proves $u_*=O_b(|\delta|^b)$ near zero in the disk. The bounded quadratic estimate extends each such bound to the rest of the disk. As $G_2(\delta,0)$ is uniformly flat and $\partial_u G_2$ bounded, $G_2(\delta,u_*(\delta))/\delta^2$ is bounded and holomorphic there, agreeing with the true $R$ on the real interval.

Map the tangent disk by $z=2C\delta-1$. The resulting bounded holomorphic function is nonzero as a function for each fixed meridian, by the endpoint signs at arbitrarily small positive radii. Divide out the finite order at $z=0$ if necessary. For any finite list of its remaining zeros divide by the corresponding finite product of disk factors $(z-z_j)/(1-\bar z_j z)$. The quotient extends across the zeros and is bounded by the original supremum norm by taking circles of radius tending to one, since the finite product has boundary modulus one. Evaluating at zero gives a lower bound for $\prod |z_j|$ independent of the finite list. Consequently $\sum (1-|z_j|)\le\sum-\log |z_j|<\infty$ for any distinct zero sequence, including every such real sequence approaching the rim. On that real tail $1-|z_j|=2C\delta_j$, proving (Y28).

There is no tension between this necessary condition and the band construction. For the selected bands alone their separation gives geometric decay of the radii. The disk argument also constrains all intervening zeros on each fixed meridian. Neither the tangent disk nor the sector expansion allows use of the interior identity theorem at its boundary point $\delta=0$.
