# A further power gain with two real carriers of nearby directions

## GP1. The physical conclusion

Use the one-room mirror problem and actual initial MV2 chambers. Retain the five-jet, the pressure and the true coefficient-one incident wave of LG. All chamber quantities at displaced graphs are recalculated from their physical definitions including (5). We prove
$$
       \Phi_{\rm new}(0)\asymp t^2\eta^3,\qquad
     \inf_h \Phi_{\rm new}(h)\asymp t^2\eta^{21/2}.               \tag{GP.1}
$$
Here $t=\eta^{B_*}$ with $B_*$ sufficiently large for the fixed finite orders being protected, $\eta=a^D$, $D>4$ sufficiently large, and $h$ ranges over the whole admissible MV4 neighborhood of smooth flat exposed heights with its power sufficiently large. There is an actual height achieving the indicated upper bound. The buried wall is moved by an ordinary profile and an oscillation with a real compensating mean as in RC. The new feature is that the ratio of diagonal tensor entries is allowed to depend on the physical scale. The scaled mixed entry has a nonzero limit. Each mechanism separately, ordinary or oscillatory with its mean, has loss bounded below by $c t^2\eta^7$ over the entire exposed neighborhood.

For any $D>10$ in the stated range and $1/D<\kappa<1/10$, the loss at the selected height is
$$
                o(t^2\eta^{10}s^5),\qquad s=\eta^\kappa .
$$
This leaves the lower bound of RF intact since its nonzero hypothesis fails. The scale exponents refer to these particular inputs. They do not give a fixed room with infinitely many successful operations.

The angular and physical variables are as in LG, including $\sigma$ arclength, $x=r/\eta$, $y=\log x$, $o$ for the observation $\phi=\pi/2$, and $\alpha=3\pi/2$. A complex number records the two real components in the oriented orthonormal choice of RC with $G_1>0$. We use $\omega=\Im(\bar G G')$, $\mathcal L=1+1/(4b^2)+\partial_\sigma^2$, $\mathcal K$ of LG3. The letter $Q$ below denotes a strip profile. We cite RC for the actual local carrier expansion and give the changes required by the two directions and the shrinking supports.

## GP2. Terms of relative order three in the actual chart

On the buried wall and the reference exposed face respectively the two relevant derivatives in the weighted variable have expansions
$$
 \begin{split}
        p&=rG-r^3\mathcal L G/12+r^4 b_I+O(r^5),\\
        \partial_n\widetilde Z
          &=-rG+r^3\mathcal L G/12+r^4 b_O+O(r^5).
 \end{split}                                                      \tag{GP.2}
$$
Here $p=\partial_u\widetilde Y$ on the actual initial buried wall as in RC1, and its expansion is used at polynomial radii inside the comparison sector. The negligible $O(a^\infty)$ terms from that comparison can be included in the displayed remainder on these radii, in the finitely many scaled derivatives needed below. Use the smooth comparison and the true Taylor jets of RA and MV2, followed by the same local ball estimates as in RC1. On the cut itself one may replace the old normal derivative by this Taylor expansion with the same errors. The initial value on the cut is smaller than every power in the same region. Both fourth-degree derivative coefficients have the form
$$
            b_I=c_I G''+e_I G,\qquad
            b_O=c_O G''+e_O G                                \tag{GP.3}
$$
with real constants.

To verify (GP.3), before flattening use the symmetric transverse Taylor expansion in $(u,v)$ of the weighted field. Through degree four the polynomial is the one of NS2. There is no cubic term. At degree five the only inhomogeneous source in the transverse Laplace equation is the term from the linear part of the potential and angular coefficient applied to $-Guv$. Its coefficients are real linear combinations of $G$ and $G''$. The side data to cancel at degree five come just from the quartic graph coefficient against that leading polynomial. No angularly varying graph coefficient enters. In the symmetric transverse Dirichlet polynomial problem there is no free harmonic at degree five, since a homogeneous harmonic of that degree cannot vanish on both perpendicular straight rays. Thus the homogeneous degree-five polynomial is determined linearly by these data. Evaluating the derivatives on the graphs gives (GP.3). The graph slopes affect the normal factor only at relative degree four, and the angular dependence of the wall starts at still higher order. In particular $\Im(\bar G b_I)=c_I\omega'$ and $\Im(\bar G b_O)=c_O\omega'$.

The physical operator multiplied by $r^2$ in the flattened strip, with the smooth Jacobian multiplier as in OM3, has the form
$$
   \mathcal D+r^2\mathcal A_2+r^3\mathcal A_3+
                    r^4\mathcal A_4+O(r^5),\qquad
      \mathcal D=\partial_y^2+\partial_\phi^2,\quad
      \mathcal A_2=\mathcal L+\mathcal K .                       \tag{GP.4}
$$
These operators have order at most two in cylindrical derivatives, with coefficients independent of $y$. The remainder has that order with uniform coefficient bounds after the indicated factor. This is ordinary Taylor expansion as in OM3, RF2. In $\mathcal A_3$ all terms except
$$
             -(\sqrt2/b)(\sin\phi-\cos\phi)\partial_\sigma^2
$$
are real meridian or multiplication terms. Indeed $b^2/\rho^2=1-(\sqrt2/b)r(\sin\phi-\cos\phi)+O(r^2)$, and angular changes in the flattening are of much higher degree. We do not discard $\mathcal A_4$ in the error estimate.

## GP3. Canceling two successive transverse orders on the strip

Let $m=40$ and $\ell=32$. Use the Gaussian and the Mellin convention of LG2. Define a real radial function $f_*$ by its transform
$$
        f(z)=\widehat f_*(z)=(z+4)\sin(3\pi z)^8 e^{z^2}
$$
and set $F(x,\sigma)=\omega^m f_*(x)$. All functions below defined by entire transforms with vertical Gaussian bounds are real by conjugation symmetry. They decay with every power at either end, with all fixed derivatives, by inversion and contour shifts. The high multiplicity of the trigonometric zeros is convenient for the few pole cancellations needed here. It imposes no change in the physical incidence.

For $i=0,1$ write
$$
         U_i(x,\sigma)=\omega^{m-1}\omega' u_i(x),\qquad
              R_i=x(3+x\partial_x)(\omega U_i).
$$
Choose the first radial function by
$$
      \widehat{u_0/x}(z)
          =\frac{z-2-6m}{z+4}\,
                          \frac{(1+A_z) f(z)}{6(z+1)} .           \tag{GP.5}
$$
Here $A_z=A_z(\pi/2)=1/(2\cos(\pi z/2)-1)$ as in LG2. All apparent poles are removed by the zeros of $f$. Let $P$ be the harmonic strip solution of sides $F$, and let $Q$ be the second strip solution of (LG.5) with $B_c=iR_0/G_1$. Thus
$$
 \begin{split}
        \mathcal D P&=0,\qquad P|_{\rm sides}=F,\\
        \mathcal D Q&=-x^2\mathcal A_2(GP),\qquad
        Q|_{\rm sides}=-x^2(\mathcal L G)F/12+iR_0/G_1 .
 \end{split}
$$
The exact cancellation of the first transverse term is
$$
         \Im(\bar G Q_o)+\omega'x^2 P_o/12=0 .                  \tag{GP.6}
$$
Indeed the ordinary part in (OM.8) uses
$(z-2)\omega'\widehat F-6\omega\partial_\sigma\widehat F
        =(z-2-6m)\omega^m\omega'f(z)$.
The other part uses $\widehat R_0(z+2)=
     (z+4)\omega^m\omega'\widehat{u_0/x}(z)$.
The identity $-m_{\rm OM}(z)/A_{z+2}=(1+A_z)/(6(z+1))$ from LG2, with $m_{\rm OM}$ the Mellin multiplier there, gives (GP.6). Both summands in the transformed identity are separately nonzero.

Define the next strip field $W$ by
$$
        \mathcal D W=-x^3\mathcal A_3(G P),\qquad
        W|_{\rm sides}=x^3 b_I F+iR_1/G_1 .                      \tag{GP.7}
$$
We shall choose $u_1$ so that
$$
                   \Im(\bar G W_o)+c_O \omega' x^3 P_o=0.        \tag{GP.8}
$$
To see that this is possible first take $u_1=0$. For a Mellin variable $s$ define $B(s)$ by the following scalar forced angular problem. Solve
$$
 \begin{split}
   (\partial_\phi^2+s^2)V_s
       &=\frac{\sqrt2}{b}(1+2m)(\sin\phi-\cos\phi)
                            A_{s-3}(\phi) f(s-3),\\
       V_s(0)=V_s(\alpha)&=c_I f(s-3),\\
       B(s)&=V_s(\pi/2)+c_O A_{s-3} f(s-3) .
 \end{split}                                                      \tag{GP.9}
$$
Here $A_{s-3}(\phi)$ is the full cos-ratio of LG3. This problem describes the Mellin transform of the left side of (GP.8) for $u_1=0$, with the factor $\omega^m\omega'$ suppressed. Indeed $\Im(\bar G\partial_\sigma^2(G\omega^m))=(1+2m)\omega^m\omega'$, and every other term of $\mathcal A_3$ is parallel in this projection. The equal side values use (GP.3). Thus the required choice is
$$
            \widehat{u_1/x}(z)
                      =-\frac{B(z+2)}{(z+4)A_{z+2}} .            \tag{GP.10}
$$
It adds $A_s\cdot(s+2)\widehat{u_1/x}(s-2)$ to the scalar observation at $s$. This proves (GP.8) by the transform identity.

We check the asserted removability, decay and meaning of these formulas. At nonexceptional $s$ use a constant lift and the zero-side angular sine inverse for (GP.9). Its poles are simple at nonzero multiples of $2/3$. The trigonometric ratio $A_{s-3}(\phi)$ has only simple poles on the translated symmetric grid, also contained in $(1/3)\mathbb Z$. The factor $f(s-3)$ vanishes to order at least eight everywhere on that larger grid. Thus $B(s)$ is entire, still vanishing to order at least six on the grid. The reciprocal $1/A_s=2\cos(\pi s/2)-1$ is entire, and the additional factor $z+4$ in (GP.10) costs only one zero. Along fixed vertical strips the reciprocal grows at most exponentially in the imaginary part, absorbed by the Gaussian decay. The same estimates for the other quantities follow from the polynomial bounds on the angular inverse at large imaginary part by the sine expansion and the ordinary differential equation for $\phi$ derivatives. Apply these same rules to $P,Q,W$. In the transform of $P$ division by the cosine costs at most one order on that grid. For $Q$ and $W$ the shifted product factors $x^2,x^3$ preserve the grid, the angular inverse costs one further order and the given side data retain zeros of at least order five on the grid. Hence all three strip solutions have entire transforms with the same type of vertical Gaussian bounds and decay faster than every power in $x$ at both ends. They are the unique strip-energy solutions, by the zero-side energy test. The imaginary projections in the formulas mean the Mellin transforms of real pointwise expressions. No complex conjugation of the transform variable is involved.


## GP4. A physical tensor at the required powers

Expand the actual ratio as in RC1 through one further term:
$$
  \mu=p_2/p_1=\mu_0+r^2\mu_2+r^3\mu_3+O(r^4),\qquad
       \mu_0'=\omega/G_1^2 .
$$
The remainder obeys the same bounds after fixed cylindrical derivatives in the working range, by (GP.2) and the comparison there. The coefficients are fixed smooth and even. We use both displayed correction terms in the radial flux.

Take $L_\eta=|\log\eta|/40$ and a smooth nonnegative cutoff $\chi_\eta(y)$ equal to one on $|y|\le L_\eta$ and supported in $|y|<2L_\eta$, with uniformly bounded fixed derivatives. Write
$$
          Y_0(x)=\exp(-400\sqrt{1+y^2}),\qquad
      Z_\eta(\sigma)=\omega^\ell+\eta^4,\qquad
                   d_\eta=c\,\eta^{3/4},
$$
where $c>0$ is a sufficiently large fixed number below. $Y_0$ denotes this scalar envelope only. Implement the ordinary height $tL_\eta^{\rm ord}$ and the tensor of (RC.2) with entries
$$
 \begin{split}
       L_\eta^{\rm ord}&=-\chi_\eta^2 F/x ,\\
       X&=\eta^{1/4} Z_\eta Y_0\chi_\eta^2,\qquad
                               D_1=d_\eta^2 X ,\\
       U&=\chi_\eta^2\left\{U_0+\eta U_1-
              \eta^{1/4}\omega^{\ell-1}Y_0 G_1^2
                                         (2\mu_2+3r\mu_3)\right\}.
 \end{split}                                                      \tag{GP.11}
$$
Thus all the changes have support in $\eta^{1+1/20}<r<\eta^{1-1/20}$. The last term in $U$ is smooth through both zeros of $\omega$ and cancels the contributions of the first two terms of $\partial_r\mu$ from $X$ except for its small positive floor.

For every sufficiently small $\eta$ we have
$$
                 |rU|\le \tfrac12 d_\eta X .
$$
Indeed $x u_i/Y_0$ are bounded since the $u_i$ decay with all powers at both ends, and $|\omega|^{m-1}/Z_\eta$ is bounded since $m-1>\ell$. These two terms contribute at most $C\eta^{3/4}$ to $|rU|/X$. The last contributes at most $C\eta^{1-1/20-4/\ell}$ there since $|\omega|^{\ell-1}/Z_\eta\le C\eta^{-4/\ell}$. The exponent $1-1/20-4/32$ is strictly greater than $3/4$. This proves the bound after taking $c$ large. Use the smooth quotients after cancellation of $\chi_\eta^2$ on the support.

The two covectors
$$
                    \xi_+=(d_\eta,1),\qquad \xi_-=(-d_\eta,1)
$$
suffice for exact (RC.9). In fact the Hessians of the degree-one positive elliptic symbol $\ell_{\rm RC}(\xi)$ of RC3 are rank one with kernels $\xi_\pm$ and have $(r,r)$ entries $a_\pm$ bounded above and below by positive constants. The corresponding mixed entries are $\mp d_\eta a_\pm$, and the angular entries $d_\eta^2 a_\pm$. Take in (RC.8) the amplitudes
$$
           A_\pm=
           \sqrt{\frac{X}{2a_\pm}}\,
                          \sqrt{1\mp\frac{rU}{d_\eta X}} .
$$
Use $\chi_\eta$ in the first root and extend by zero outside the support. They are smooth by the strict relative bound and the formulas for the quotients. The two amplitudes interchange under the angular reflection and so do the cosines. Thus the actual oscillation is real, even and uses only these two directions. There is no prescription of an independent imaginary field.

For later estimates every fixed derivative of total order $k$ in $r,\sigma$ of these amplitudes has bound $C_k\eta^{-2k}$, with bounded zeroth order. To check this use cylindrical derivatives first. The functions $x u_i/Y_0$ and all fixed logarithmic derivatives are bounded with all radial powers. For $Z_\eta$ factors, derivatives of $\omega^q/Z_\eta$ cost at most $C_k\eta^{-4k/\ell}$ times the respective zeroth-order bounds used above. This follows from the quotient rule after writing $\omega=\eta^{4/\ell}v$ for $|\omega|\le1$ and separating $|v|\le1$ and $|v|\ge1$ in the rational derivatives. It holds also for $\sqrt{Z_\eta}$ by the same rescaling. Other coefficients are smooth with the fixed derivative bounds of the comparison on this tube. A radial derivative costs at most $C_k\eta^{-1-1/20}$ per order in changing from logarithmic radius. These estimates and the strict root margins prove the stated bound. The use of two nearly parallel waves is thus compatible with polynomial input costs.

## GP5. The effective real input to the required accuracy

We detail how (RC.3)–(RC.4) apply to (GP.11). The changes from RC3 are the polynomially enlarged annulus, the derivative bounds just proved and the separation of the frequencies. Let $N\ge20$ be a fixed desired accuracy order. Choose the frequency $\lambda$ with $b\lambda$ integral and $\lambda\asymp\eta^{-A}$, for a large fixed $A$. Use $q=\eta^2 t$ in (RC.8) and the actual real mean (RC.11) with the exact tensor (GP.11).

For the graph extension and for the oscillatory cutoffs use a fixed small multiple of $\eta^2$ as thickness. This is separated from the observation cone about the exposed ray, lies within the protected chart, and keeps the first form norm bounded by
$C(\|\nabla h\|_\infty+\eta^{-2}\|h\|_\infty)$ for a height $h$. The initial local energies are uniformly controlled by (RA.4), and the shape Taylor estimate (RC.6) holds in this norm by the same pulled form differentiation. All fixed derivatives of the true pressure and chart coefficients needed in the oscillatory construction have polynomial bounds as in RC1, with at worst $C_k\eta^{-2k}$ loss through $k$ derivatives by (GP.2) and fixed-order Taylor comparison. In particular $p_1\ge c_1\eta^{1+1/20}$ on the support, so its inverse costs only a fixed extra power through each fixed order.

In the first conormal expansion (RC.10) the covectors lie in a compact set away from zero. Every recursion in RC3 is therefore uniform in them. One can replace the derivative price $\eta^{-1}$ there by $\eta^{-2}$ throughout. For example, for an amplitude with derivatives through $k$ bounded by $C_k\eta^{-M-2k}$, at residual order $J$ a bound on the volume error through fixed order $k$ is
$$
               C_{J,k}\lambda^{1-J+k}\eta^{-M-2(J+2+k)}
$$
plus the cutoff error with exponential decay in $\lambda\eta^2$. This follows from the same tangential derivative count in the polynomial recursion and applies to the first data $A_\pm p$ after extracting the amplitude prefactor. The true inverse and interior or side estimates on balls of radius comparable to $\eta^2$ cost only fixed additional powers for the fixed orders of observation. For the second application to products the nonzero covectors are $\pm2\xi_\pm$, $\pm(\xi_++\xi_-)$ and $\pm(\xi_+-\xi_-)$. Normalize them to length one and use the frequencies $\lambda|\xi|$ instead of $\lambda$. They are at least $c'\lambda\eta^{3/4}$. Thus the same errors are smaller than any prescribed power on taking $J$ sufficiently large after $A>4$ and the other fixed choices. The compressed frequencies still satisfy exponential localization with the stated cutoff. The retained first conormal terms used in the products have derivative bounds of the same kind up to fixed polynomial prefactors. Indeed the gain between successive powers is $\lambda^{-1}\eta^{-2}$ in that series, so the maximum prefactor for any fixed number of subsequent amplitude derivatives can be taken independent of the first truncation order. This is the same successive localization as in RC4.

The zero-phase terms of orders zero through two are exactly those of RC4, by the formal transpose identity at the current covectors. It is a pointwise identity in each nonzero covector. The first-order terms cancel as there and the tensor at second order is precisely (GP.11). After the real mean subtraction the remaining boundary input is therefore (RC.3). For the higher zero-phase terms use the bound $C q\lambda^{2-j}\eta^{-2j}$ for order $j\ge3$ before a fixed finite number of derivatives, by the tangential derivative count, with $q=\eta^2t$. Their size through one derivative is at most $C t\eta^{A-6}$. A simple lift of thickness $\eta^2$ costs at most $C\eta^{-2}$ times this bound by the ordinary energy norm, which controls (RA.4). Thus all these omitted terms cost $o(t\eta^N)$ on choosing $A>N+12$.

For fixed $A$ the oscillation graph norm through each fixed order is at most $C_k\sqrt t\,\eta^{-C_k'}$ and the mean and ordinary heights at most $C_k t\eta^{-C_k'}$, with finite exponents independent of $B_*$. This follows from (RC.8), (RC.11), (GP.11) and the indicated lower bound for $p_1$. Thus the Taylor error (RC.6), divided by $t$, is $o(\eta^N)$ for sufficiently large $B_*$. The truncation orders for the localized expansions can be taken after this choice to handle every fixed loss above. Increasing $B_*$ also protects any required fixed finite graph orders and chart margins. This proves (RC.4) with the required accuracy and support, retaining exactly the physical effective value (RC.3). In particular the near-wall terms are absent on the observation cone. The actual buried changes, followed by the exposed changes used below, satisfy (MV.8) as in OM5 and LG4–LG6. All those verifications use only the small low-order graph norms and the fixed protected local-energy bounds, which hold here. In particular the full new pressure, metrics, area factors and impedance are used.

## GP6. The size and sign of the first surviving scalar

Normalize the effective side data of (RC.3) by $t\eta$, calling the result $f_\eta$. We claim
$$
 \begin{split}
  f_\eta={}&G F
     +\eta^2\big(-x^2(\mathcal L G)F/12+iR_0/G_1\big)
     +\eta^3\big(x^3 b_I F+iR_1/G_1\big)\\
     &+\eta^{15/4}iR_d/G_1+\eta^4 E_\eta,\\
      R_d={}& c^2(\ell+1)\omega^\ell\omega'\, xY_0(x).            \tag{GP.12}
 \end{split}
$$
The errors $E_\eta$ can be taken uniformly bounded by $C e^{-10|y|}$ with the fixed derivatives in $y,\sigma$ needed for the strip bounds below. Interpret the side data as zero outside their support. This expansion concerns the actual effective response, after the arbitrary-accuracy errors of GP5 have been separated.

Here are details. The ordinary motion gives the corresponding terms by (GP.2) since $-L_\eta^{\rm ord}=\chi_\eta^2F/x$. For the carrier write the radial and angular fluxes inside the divergence in (RC.3) as
$$
 J_r=p_1^2(X\partial_r\mu+r U\partial_\sigma\mu),\qquad
 J_\sigma=p_1^2(r U\partial_r\mu+D_1\partial_\sigma\mu).
$$
With $p_1^2=r^2G_1^2(1+O(r^2))$ use
$$
 \frac{\partial_r\mu}{r}=2\mu_2+3r\mu_3+O(r^2),\qquad
                   \partial_\sigma\mu=\mu_0'+O(r^2).
$$
The terms from $X(2\mu_2+3r\mu_3)$ cancel exactly against the last term of $U\mu_0'$ except for the floor of size $\eta^{1/4+4}Y_0$ times bounded polynomial factors in $x$. Thus
$$
 \begin{split}
  J_r/r^3&=\omega(U_0+\eta U_1)+O(\eta^2),\\
  J_\sigma/r^2&= c^2\eta^{7/4}\omega^{\ell+1}Y_0+O(\eta^2).
 \end{split}
$$
These estimates after inserting the cutoff, and extending by zero, hold through fixed cylindrical derivatives with errors bounded by $C\eta^2 e^{-12|y|}$. Indeed all the profiles $U_i$ are rapidly decreasing. The other terms involve $Y_0$ times fixed powers of $x$ of bounded degree. Removing its cutoff even through the displayed orders costs at most $C e^{-380 L_\eta}$ after allowing the indicated weights and the finitely many low powers of $x$. This is $O(\eta^{9})$. In the full tensor there is no denominator $Z_\eta$ left in these formulas. In $J_\sigma$ the term $rU\partial_r\mu$ has order $r^2$ times these same decaying factors. Differentiation of the smooth cutoff introduces bounded factors in $y$. The Taylor residuals from the actual initial field, after any needed fixed derivative order and division by the powers of $r$ here, have the same bounds from the fixed Taylor expansion on polynomial annuli. In particular the small-scale carriers have not introduced free high angular derivatives into the retained divergence.

The factor $q/(t\eta H_{\rm RC}p_1)$ preceding the divergence is $\eta(1+O(r^2))/(rG_1)$, with $H_{\rm RC}=1+O(r^4)$ as in RC. Thus after differentiation the radial contribution is $\eta^2(R_0+\eta R_1)/G_1$ up to $O(\eta^4)$ and the angular contribution is $\eta^{2+7/4}R_d/G_1$ up to the same error. This proves (GP.12). The angular derivative of the small positive diagonal entry, including the factor $\omega$, is the source of the first uncanceled term.

## GP7. Error on the full reference face

Let $V_d$ solve the harmonic strip problem with equal side values $iR_d/G_1$. It decays as $O(e^{-\nu |y|})$, $\nu=2/3$, by the sine inverse as in LG3. Its imaginary observation is
$$
                 \Im(\bar G (V_d)_o)
                  = c^2(\ell+1)\omega^\ell\omega'\,P_{xY_0,o},   \tag{GP.13}
$$
where $P_{xY_0}$ is the real harmonic solution of equal values $xY_0$. This function is not identically zero on the cut, by the nonzero Fourier multiplier $A_{i\xi}(\pi/2)$ on $L^2(dy)$ and the nonconstant angular factor.

In the weighted field, normalized by $t\eta$, use the model
$$
    G P+\eta^2 Q+\eta^3 W+\eta^{15/4}V_d+\eta^4 Z_\eta^* .         \tag{GP.14}
$$
The last term is included for an energy estimate, even though its trace is of lower order than the desired answer. Its profile has side values $E_\eta$ from (GP.12) and solves
$$
        \mathcal D Z_\eta^*
             =-x^4\mathcal A_4(GP)-x^2\mathcal A_2 Q .
$$
There is no first shift in the operator. The data have the exponential bounds of GP3 and GP6. By the constant side lift and sine inverse, $Z_\eta^*,V_d$ have bounds $C e^{-\nu|y|}$ with their necessary fixed derivatives, uniformly in $\eta$. For example take the $L^2$ norm in $\phi$ in the convolution with the sine inverse, giving the bound by $C e^{-\nu|y|}$ convolved with the given faster decay. Differentiate in $y,\sigma$ and use the equation for two more $\phi$ derivatives with one-dimensional embedding. The possible dependence of $Z_\eta^*$ on $\eta$ costs no derivative in the physical equation.

Use the cutoff of LG4 for (GP.14), one for $r<c_0a/2$ and zero outside $r<c_0a$ in the uniformly protected local energy tube. On the sides this matches (GP.12) exactly since the actual side data vanish before the cutoff. For the uncut model in the operator multiplied by $r^2$, the residual from the first three profiles after cancellation through relative order four costs $C\eta^5$ in cylindrical $L^2(dy\,d\phi\,d\sigma)$. Indeed the remainders are bounded by constants times
$$
                (r^5+\eta^2 r^3+\eta^3 r^2)e^{-20|y|}.
$$
The relative-four term of those equations was canceled by the last profile. The perturbations on the two slower-decaying profiles cost at most
$$
              C\eta^{15/4}a^2(\eta/a)^\nu
$$
by integrating $C\eta^{15/4} r^2 e^{-\nu|y|}$ on this tube. The additional commutators at the outer cutoff cost
$$
                  C\big((\eta/a)^{20}+\eta^{15/4}(\eta/a)^\nu\big).
$$
All these quantities are $o(\eta^{17/4})$ since $D>4$. The same bounds in the energy dual follow by side Poincaré for the tests as in LG4. The operator multiplier cancels against the transverse measure there. The smooth conjugating factor and Jacobian are included as in that proof. Apply (RA.5) after subtraction of the model with its cutoff. There is no exterior incident perturbation to add. The $L^2$ trace of the last profile term alone costs at most $C\eta^{4+1/2}$ since $e^{-\nu|y|}$ is in $L^2(dx)$. Thus the trace of the physical change on the full reference face has the approximation
$$
 (\rho/b)^{-1/2} t\eta\,\chi_a
       \big(G P+\eta^2 Q+\eta^3 W+\eta^{15/4} V_d\big)_o
              \quad\text{to }o(t\eta^{21/4})\text{ in }L^2.       \tag{GP.15}
$$
Here $\chi_a$ is the outer cutoff just used, the approximation is zero off its chart, and the formula includes the physical error estimate of GP5. The initial value itself is $O(a^\infty)$. In particular the reference trace norm is asymptotic to $t\eta^{3/2}\|G P_o\|_{L^2(dx\,d\sigma)}$, a strictly positive leading constant, proving the first estimate of (GP.1) by the physical transfer.

## GP8. Actual displaced height, lower bound and costs

By (GP.6) and (GP.8) the two expressions
$$
        B_2=Q_o+x^2(\mathcal L G)P_o/12,\qquad
        B_3=W_o+x^3 b_O P_o
$$
are parallel to $G$ pointwise. In this paragraph $B_2,B_3$ are profile functions, unrelated to the graph coefficients. Use the real exposed height
$$
          h_*=\frac{t\chi_*}{x}
                   \left(P_o+\eta^2\frac{\Re(\bar G B_2)}{|G|^2}
                          +\eta^3\frac{\Re(\bar G B_3)}{|G|^2}\right),
                                                                    \tag{GP.16}
$$
where $\chi_*$ is the outer cutoff $\chi_a$ multiplied by a cutoff vanishing for $r\le\eta^2$ and one for $r\ge2\eta^2$, with bounded derivatives in $\log r$. These are smooth heights flat at the rim with the reflected copy on the other side. All three profiles decay faster than any power at either end, so each fixed $C^k$ cost in the reference charts is at most $C_k t\eta^{-k}$ by scaled differentiation. They are in the prescribed ball for large $B_*$.

Taylor expand the true changed intersection field on this normal graph. The intersection does not change in this step, as in MV. In the weighted field (GP.2) gives linear cancellation of the terms $GP_o$, $B_2$ and $B_3$ at their indicated orders in (GP.15). Products of the conormal corrections at order two with the height corrections of order two or higher cost at most $O(\eta^4)$ in the scaled $L^2(dx\,d\sigma)$ norm after division by $t\eta$, by the rapid profile decay. This is also true of the $O(r^5)$ conormal remainder in (GP.2). Removing the inner end of these three profiles costs less than any prescribed power by the cutoff location $x\le2\eta$. The field change in the normal derivative has size $O(t\eta^{-C})$ on these observations by GP5, the energy bound and interior estimates in balls of radius comparable to $r$ in the observation cone. The same reasoning or the initial comparison bounds the second normal derivative of the total by $C\eta^{-C}$. Thus all nonlinear Taylor errors are negligible on increasing $B_*$ through a fixed finite threshold. No division by a normal derivative is made on the very edge. It follows that
$$
          \|Y_{\rm new}|_{\Sigma(h_*)}\|_2
               =(1+o(1))t\eta^{21/4}
                                    \|(V_d)_o\|_{L^2(dx\,d\sigma)}.
$$
Indeed the conjugation and area factors tend to one on the shrinking chart after the $r=\eta x$ change of variables with the factor $\eta$ in area removed. The two endpoint tails of the last profile are integrable by GP7. The uniform upper comparison in (MV.8) proves the upper bound of (GP.1).

For the lower bound take a fixed compact interval of $x>0$ witnessing (GP.13) in $L^2$. On that interval let $q_Z=\partial_n\widetilde Z$ denote the reference weighted conormal. Then
$$
                 -q_Z/r=G-\eta^2 x^2\mathcal L G/12
                                      -\eta^3 x^3 b_O+O(\eta^4).
$$
Project the weighted center trace of (GP.15) in the imaginary determinant with this last direction. The terms through relative order three vanish by (GP.6) and (GP.8). Products at order four or higher give $o(\eta^{15/4})$ after dividing by $t\eta$ in the scaled norm. Therefore on this interval,
$$
  \frac{\Im\!\left(\overline{(-q_Z/r)}
                              \widetilde Y_{\rm new}|_\Sigma\right)}
                  {t\eta^{19/4}}
              \longrightarrow \Im(\bar G(V_d)_o)
                                 \quad\text{in }L^2(dx\,d\sigma).  \tag{GP.17}
$$
The full-face error in (GP.15) loses the factor $\eta^{-1/2}$ in the scaled norm, exactly as required here.

As in OM5 the actual normal minimum on these observations exists in a neighborhood $|\xi|\le c_1\eta$ with a fixed sufficiently small $c_1$. One can equivalently minimize the weighted modulus for this lower bound. The old second derivative is bounded on the subcone by the high-order initial Taylor comparison. The true change through order two there costs $O(t\eta^{-C})$, as already proved. Hence the derivative of the real stationarity equation is bounded below by a fixed multiple of $\eta^2$, with a root of size $O(t\eta^{-C'})$. Its shift has zero linear contribution to (GP.17) since the old derivative is exactly parallel to the projecting direction up to the negligible initial comparison error. All quadratic errors are absorbed on increasing $B_*$. This gives a lower bound $c_2 t\eta^{19/4}$ for the norm of the minimum modulus in the scaled measure by (GP.13), since $|q_Z/r|$ is bounded above. Every tested graph in the MV4 ball is inside this interval in the normal direction by taking its smallness power large enough. Returning to the physical area gives the additional factor $\eta^{1/2}$. The lower comparison of (MV.8) proves the other half of (GP.1).

For the separate experiments take either the ordinary velocity alone or the carrier with its own real mean alone. The calculation up to relative order two is the same with its own data. The ordinary first model is $G P$ in the first case and zero in the second. The side values in the second equation are respectively $-x^2(\mathcal L G)F/12$ and $iR_0/G_1$. The higher side and equation errors through relative order two cost $O(\eta^3)$ in the normalized energy dual by (GP.12), the fast decay of the first model and a scaled lift. The second model in either case has at least the $e^{-\nu|y|}$ decay, so its cutoff and perturbation errors cost $O(\eta^2(\eta/a)^\nu)=o(\eta^{5/2})$. Thus the normalized trace estimate needed up to the first transverse order holds as in LG4. The two separate transverse observations are nonzero by GP3. Apply the same normal minimum argument on a fixed scaled interval witnessing each one, now at relative order two. This proves the asserted $c t^2\eta^7$ lower bounds.

Finally the exponent comparison with RF follows from $21/2>10+5\kappa$ in the stated range. In terms of the effective inputs the normalized coefficient at order $\eta^4$ in (RF.2) vanishes in the limit, since $\widehat F(-4)=0$ and $\widehat R_0(-2)=0$ by (GP.5). Indeed the integration by parts there gives precisely (GH.6) with the limit profiles. The full input remains genuinely physical by GP5. As with the earlier choices, arbitrary prescribed finite graph orders can be protected by taking the strength exponent large before taking $\eta$ small. These are finite members, and the estimates give neither a summable infinite continuation nor a zero of the nonlinear objective.
