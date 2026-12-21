# Crossing the fixed-profile obstruction with nonvanishing inputs at many scales

## LG1. Result

Use the actual MV2 initial sequence, the motions and conventions of OM and the realized carriers RC. We use the single prescribed wave $e^{iz_{\rm phys}}$, including in the true moving pressure experiment. Write $\eta=a^D$, $D>4$ as there. For fixed smooth profiles of compact support in $0<x<\infty$ the RC and OM arguments work on any fixed larger annulus, by the same proof with constants depending on the two radii. The changes in constants enter before the choice of sufficiently small $a$. No observation is added in the following statement.

**Theorem LG.** There are finite actual members with smooth real motions at a sequence of scales $\eta\downarrow0$, strengths $t>0$ tending to zero and exposed heights $h$ in the MV4 neighborhood, with
$$
    \Phi_{\rm new}(0)\asymp t^2\eta^3,\qquad
       0<\Phi_{\rm new}(h)=o(t^2\eta^7).                          \tag{LG.1}
$$
Here the first loss is at the perturbed buried arm before changing the exposed face. The closed joins, connectedness and positive volume margin hold on all members. The changes can tend to zero in every fixed smooth norm. The height used to pass from the first to the second experiment has fixed-order costs
$$
                   \|h\|_{C^k}\le C_k t\eta^{-k}.
                                                               \tag{LG.2}
$$
Along the diagonal the rescaled ordinary input $F$ and the rescaled transverse input $R$ of (OM.11) both converge to **nonzero** profiles in every fixed derivative norm with every fixed power weight in $x$ at both ends. Moreover, if either mechanism is taken alone (including its own real compensation for the carrier), every exposed graph in that neighborhood has loss at least $c t^2\eta^7$ for a constant $c>0$ common to the sequence. Thus the gain in (LG.1) comes from actual interaction of two mechanisms. Neither mechanism has been scaled away in the limiting comparison. No uniform bound on the outer-to-inner radius ratio in the scaled inputs is imposed. The geometry together with $t,\eta$ can depend on the truncation order.

The proof first cancels the full transverse symbol, then realizes finite truncations. At no stage are the incoming plane or the coefficient in the impedance adjusted to improve the comparison. The result does not give a single geometry where the residual is zero.

## LG2. Exact transport cancellation on the logarithmic line

Use the Mellin transform of OM4 and write $y=\log x$. A rapidly decreasing profile here will mean smooth with **all** fixed derivatives decreasing faster than every power of $x$ and $1/x$ at infinity and zero respectively. Products by fixed powers, including powers lost in changing between $x$ and $y$ derivatives, preserve this class. We use the convention
$$
 \widehat H(z)=e^{z^2},\qquad
               H(e^y)=\frac1{2\sqrt\pi}e^{-y^2/4}.
$$
This letter denotes a profile, not the imaginary impedance. For the ordinary perturbation take
$$
  \widehat F(z,\sigma)=\omega^2(\sigma) f(z),\qquad
           f(z)=-\tfrac32\cos(3\pi z/4)\, e^{z^2}.
$$
Write $A_z=A_z(\pi/2)$ when the angular argument is omitted. Direct trigonometry gives the meromorphic identity
$$
       -\frac{m(z)}{A_{z+2}}
        =\frac{1+A_z}{6(z+1)},\qquad
       A_z=\frac1{2\cos(\pi z/2)-1}.
$$
Define
$$
       p(z)=\frac{(1+A_z) f(z)}{6(z+1)}
       =-\frac{\cos(\pi z/2)\cos(\pi z/4)}{2(z+1)}\,e^{z^2},
 \qquad V(z)=\frac{e^{z^2}+6p(z)}{z+4}.
$$
The zeros in the numerators remove the apparent poles at $-1,-4$ respectively. In particular $p(-4)=-e^{16}/6$. Every function so far after these removals has Gaussian decrease on each bounded vertical strip, allowing polynomial and exponential factors in $|\Im z|$. Inversion on the imaginary axis and shifting to arbitrary vertical lines thus give real rapidly decreasing profiles with those transforms, by conjugation symmetry and Fourier inversion.

The limiting diagonal and mixed entries in the conventions of (RC.2) are specified by
$$
       X=D_1=x\,\omega^2 H,\qquad
      \widehat{U/x}(z,\sigma)=\omega\omega'\,\frac{z-14}{6} V(z).
                                                               \tag{LG.3}
$$
In particular both diagonal entries are nonnegative. We do not assume unrestricted realization of the limiting tensor: the off-diagonal coefficient need not be bounded relative to the two diagonal entries at a zero of $\omega$. Finite positive realizations are supplied below.

For (OM.11), because $x^{-2}R$ has the factor $x^{-1}$ on the right, the radial derivative $3+x\partial_x$ becomes $z+4$ acting on the transforms of $X/x,U/x$. Substitution gives
$$
 \begin{split}
      \widehat R(z+2)
        &=\omega^2\omega'\left(-\frac{z+4}{6}e^{z^2}
            +(z+4)\frac{z-14}6 V(z)+3 e^{z^2}\right)\\
        &=(z-14)\omega^2\omega' p(z),\\
   (z-2)\omega'\widehat F-6\omega\partial_\sigma\widehat F
        &=(z-14)\omega^2\omega' f(z).
 \end{split}
$$
Consequently the **entire bracket of (OM.8)** is zero as a meromorphic identity. Both terms are nonzero functions. The negative odd evaluations still annihilate the full moment list (OM.9), which now does not force $R$ to vanish. This construction uses oscillation in the logarithmic radius, not a finite-mode pressure prescription.

## LG3. Finite truncations and the full strip solution

Write $P_F$ as in OM3. For a sequence indexed by $j$ truncate the scalar radial part of $F$ smoothly to $|y|<j+1$, equal to the original for $|y|<j$. Restore exactly the finitely many moments
$$
              \widehat F(\pm 2(2l+1)/3,\sigma)=0
     \quad\left(0\le l,\ 2(2l+1)/3\le 24+j\right) .                \tag{LG.4}
$$
They vanish in the original by the cosine. For this increasing list use a truncation radius $J_j\ge j$ in place of $j$ in the radial cutoff for $F$ only, determined after fixing the list. Restore the scalar part before multiplication by $\omega^2$. For each fixed list smooth compactly supported duals in $|y|<1$ exist because the distinct real exponentials are independent on every interval (use their weighted Gram matrix). For each fixed list the coefficients tend to zero with every exponential rate as $J_j$ increases. Take $J_j$ large enough for the correction and truncation error to be below $2^{-j}$ through all derivative and exponential weight orders up to $j$ (also including order 25). Thus $F_j$ converges in all the stated norms. Let $\chi_j$ be a smooth nonnegative cutoff equal to one on $|y|\le j+2$ with support in $|y|<j+3$ and bounded fixed derivatives. Use
$$
 X_j=D_{1,j}=x(\omega^2+j^{-2})H\chi_j^2
$$
and truncate $U$ in $|y|<j+1$, unchanged on $|y|\le j$. These data have the required even and odd parities, smooth diagonal square roots and strict margins on the support of the mixed terms for each fixed $j$. The square roots of $\omega^2+j^{-2}$ need not have uniform high derivatives, which is allowed here. By RC each truncation can be implemented for sufficiently small $\eta$ by a real carrier with its own real mean. Take the additional ordinary $P$ height of RC to be zero. Thus the profiles $B_{c,j}$ of OM2 have zero first component and $G_1 B_{c,j,2}=R_j$, the quantity from (OM.11). They converge with the same weighted bounds to $B_c=(0,R/G_1)$.

We specify an actual limiting observation without annihilating it by $J$. Use either both truncated profiles or their separate versions. Omit the subscript $j$ temporarily. In the infinite strip solve
$$
 \begin{split}
  \mathcal D P_F&=0,\qquad P_F|_{\rm sides}=F,\\
  \mathcal D Q&=-x^2\{\mathcal L(G P_F)+G\mathcal K P_F\},\\
  Q|_{\rm sides}&=-\tfrac1{12}x^2(\mathcal L G)F+B_c ,
 \end{split}                                                    \tag{LG.5}
$$
where $\mathcal K=-3 B_3\{\partial_{Z_1}(x^2\partial_{Z_2})+\partial_{Z_2}(x^2\partial_{Z_1})\}$ as in OM3. Here $Q$ is a complex profile, distinct from the room of the physical notation. In this proof subscript-free equations for the limit use the same definitions without truncation.

The unique finite-energy solutions satisfy
$$
         P_F=O(e^{-20|y|}),\qquad Q=O(e^{-2|y|/3})                \tag{LG.6}
$$
including each fixed set of derivatives in $y,\phi,\sigma$. They converge in these weighted bounds to the corresponding limits. For $P_F$ use the transform $A_z(\phi)\widehat F(z)$, shifting to $\Re z=\pm20$ by (LG.4). On fixed vertical strips the input transforms converge with all required polynomial weights in $\Im z$ by integration by parts and the exponential bounds for every fixed weight. At removable poles one can use small circles. The ratio of cosines and its derivatives in $\phi$ have polynomial bounds at large imaginary part uniformly on the closed strip of $\phi$. For $Q$ lift its smooth side data by linear interpolation in $\phi$. The lift and the remaining right hand side decay faster than $e^{-10|y|}$ with all fixed derivatives. The sine expansion for the zero-side problem gives the second estimate by convolution with $-e^{-\mu_l|y|}/(2\mu_l)$. For example the $L^2$ norm in $\phi$ is bounded by the convolution of $C e^{-2|y|/3}$ with the corresponding norm of the force by Parseval. This works also after fixed derivatives in $y,\sigma$ and for differences. The equation bounds two $\phi$ derivatives at a time, giving the full estimates by one-dimensional embedding and iteration. These arguments also give uniqueness by the strip energy test.

Define
$$
     T=\Im(\bar G Q)+\omega' x^2 P_F/12,\qquad T_o=T|_{\phi=\pi/2}.
$$
Its equation is (OM.6) with boundary values $R$. The transform of $T_o$ at $z+2$ for $\Re z=-2$ is exactly the bracket in (OM.8), **without the polynomial**, by the angular equation of OM4 and (LG.6). In (LG.5) the $\mathcal K$ term disappears in the imaginary pairing. By LG2 the limiting $T_o$ vanishes identically when both inputs are used. For each input alone its limiting $T_o$ is nonzero, since the corresponding term of the bracket is not identically zero. For either choice the convergence $T_{o,j}\to T_o$ holds in the full physical measure $dx\,d\sigma$ by (LG.6), since $dx=e^y dy$ and $2\cdot(2/3)>1$.

## LG4. Outgoing error on the whole face

Fix the truncation index $j$ for the moment. All estimates with a subscript $j$ take this limit first. Use the RC experiment, $N\ge12$, with $t=\eta^{B_*}$ at a sufficiently large fixed power for this index. Adapt the radial support constants of RC to the finite enlargement as in LG1. The following proof works unchanged with a single one of the inputs. On the full reference surface the physical difference in (RC.4) has the approximate value
$$
   (\rho/b)^{-1/2}t\eta\,\chi(r/a)
                      \big(GP_F+\eta^2 Q\big)_o                   \tag{LG.7}
$$
with error $o_j(t\eta^{7/2})$ in physical $L^2$. Here $\chi$ is a smooth cutoff equal to one for $r<c a/2$, zero outside $r<c a$, in a smaller tube than that of (OM.5). For subscript $o$ we always evaluate at $\phi=\pi/2$. The true initial total itself on this cut is $O(a^\infty)$ in the same norm by the initial energy comparison and its exterior trace. The local term of (RC.4) is absent throughout a fixed angular neighborhood of this ray. The trace error coming directly from the scaled norm in (RC.4) is bounded by the ordinary exterior trace estimate because the singular mode slots are zero on this face.

Here are details for $W$ in (RC.4). Make the approximation (LG.7) throughout the sector, not just on the ray. By (RC.1), (RC.5) the remaining side data have scaled first order bound $O_j(t\eta^4)$ including angular derivatives. They have a lift of energy $O_j(t\eta^4)$ next to the sides in fixed scaled annuli. This contributes at most that order to the energy dual by the uniform local estimate of RA. Work in the weighted variable, using smooth conjugation and the bounded Jacobian factor in tests. In the equation multiplied by $r^2$ the operator in the core is
$$
   \mathcal D+\eta^2 x^2(\mathcal L+\mathcal K)+\mathcal R .
$$
In cylindrical derivatives $\partial_y,\partial_\phi,\partial_\sigma$ through order two the term of degree two has coefficients $O(r^2)$ and the remainder has coefficients $O(r^3)$. Indeed the graph slopes at cubic order are $3B_3$ times the respective coordinate squares, with constant $B_3$. A transverse derivative costs $1/r$ and differentiation of those slopes costs one such power. Terms involving a derivative of $B$ in $\sigma$ have even higher order, and $b^2/\rho^2-1=O(r)$. This is the expansion in OM3.

Thus by (LG.5) the residual before differentiating the cutoff is bounded on $r<c a$ by
$$
 C_j t\big(\eta r^3 e^{-20|y|}+\eta^3 r^2 e^{-\nu|y|}\big),
                  \qquad \nu=2/3 .
$$
In the energy dual of (RA.5) we can take the $L^2(dy\,d\phi\,d\sigma)$ norm of this display. The multiplier $r^2$ cancels in the measure and the tests obey (OM.5) by side Poincaré. The two bounds are $O_j(t\eta^4)$ and $O_j(t\eta^3 a^2(\eta/a)^\nu)$ respectively. On the cutoff transition the extra cost is bounded by
$$
             C_j t\big(\eta(\eta/a)^{20}
                                 +\eta^3(\eta/a)^\nu\big)
                               =o_j(t\eta^{7/2})
$$
since $D>4$. All these calculations can be made off the vertex and passed to the limit by the displayed decay and the test energy estimate. The subtracted approximation has zero outgoing contribution outside the tube. Applying (RA.5) to the homogeneous-trace difference and taking the exterior trace proves the assertion.

## LG5. Removing the parallel response

Write
$$
    B_o=Q_o+x^2(\mathcal L G)P_{F,o}/12,\qquad
    \Pi B_o=G\,\Re(\bar G B_o)/|G|^2 .
$$
Then $\Im(\bar G B_o)=T_o$. Choose real cutoffs $\lambda_j(y)$ equal to one on $|y|\le j$, supported in $|y|<j+1$ with uniformly bounded fixed derivatives. Set
$$
 h=t\chi_*(r)\frac{P_{F,o}}x+
       t\eta^2\lambda_j(y)\frac{\Re(\bar G B_o)}{x |G|^2},          \tag{LG.8}
$$
a real normal height from the room into the exterior with its reflected copy. Here $\chi_*$ vanishes for $r\le\eta^2$, equals one for $2\eta^2\le r<c a/2$, and uses the same upper cutoff as (LG.7), with bounded derivatives in $\log r$. These are smooth changes flat at the join. They fit MV4 by choosing $B_*$ sufficiently large after fixing its neighborhood. The derivative of order $k$ of the first term is bounded by $C_k t\eta^{-k}$ for all sufficiently large $j$: shift to vertical lines of fixed real parts of absolute value greater than $k+2$, using (LG.4) for all sufficiently late $j$ and the uniform convergence argument of LG3. This absorbs powers at the lower cutoff too. The second term costs at most $C_{k,j}t\eta^{2-k}$, giving (LG.2) by taking $\eta$ small enough for the first $j$ orders.

Evaluate the new intersection total on this surface. This is precisely the same intersection solution as before applying (LG.8), since the motion changes the cut and leaves the intersection untouched. For $\eta^2\le r\le c a$ the old normal derivative in the weighted variable is
$$
         -rG+r^3\mathcal L G/12+O(r^4)+O(a^\infty).
$$
This follows by the polynomial comparison in OM2 with balls of radius comparable to $r$, and a sufficiently high fixed Taylor order. Losses on those balls are bounded by fixed powers of $\eta^{-1}$. The derivative of the physical change on this subcone is $O_j(t\eta^{-C})$ by (RC.4), the energy bound of (RA.5) for the lifted data of $W$ and interior estimates on those balls. The same reasoning bounds the second derivatives of the total by $O_j(\eta^{-C})$ throughout the short normal segments. Only a fixed finite exponent is needed, independent of the final large choice of $B_*$. Thus Taylor errors from the displacement and errors involving the change of derivative cost $O_j(t^2\eta^{-C'})$, negligible on increasing $B_*$. For the $O(r^4)$ term use (LG.6) with (LG.8) to obtain $O_j(t\eta^4)$ in $L^2(dx\,d\sigma)$. The uncovered part of $P_{F,o}$ at $x<2\eta$ is negligible even after multiplication by $\eta^{-2}$ by (LG.6).

Using the pulled area, with $dS/\eta\to dx\,d\sigma$ locally on the scaled chart since $\sigma$ is arclength, the resulting trace norms satisfy
$$
 \begin{split}
 \frac{\|Y_{\rm new}|_{\Sigma}\|_2}{t\eta^{3/2}}
         &\to \|G P_{F,o}\|_{L^2(dx\,d\sigma)},\\
 \frac{\|Y_{\rm new}|_{\Sigma_h}\|_2}{t\eta^{7/2}}
         &\to \|B_o-\lambda_j\Pi B_o\|_{L^2(dx\,d\sigma)} .
 \end{split}                                                     \tag{LG.9}
$$
Indeed the $-rG$ term cancels the leading trace, leaving precisely the displayed second-order coefficient. The chart factor and real conjugation tend uniformly to one on the shrinking tube. For tails use (LG.6), the global error in LG4 and dominated convergence. The actual loss on both surfaces satisfies (MV.8) uniformly as in OM5. In the upper inequality one may transfer the conormal by the same transpose on the energy trace, since the test after extension belongs to $H^1$ of the full boundary and the exterior conormal on these tests is bounded in $L^2$. This requires no smooth reentrant Taylor series of the altered total. Uniformity follows by making the chart and transported mode errors as small as needed for MV4–5, for each $j$ before taking the diagonal. This accounts for the changed exterior wave solution, conormal, area and impedance.

## LG6. Physical comparisons

With both inputs the second right hand norm in (LG.9) tends to zero as $j\to\infty$ by LG3, since $\Pi$ is a real orthogonal projection, the limiting transverse component vanishes, and the cutoff exhausts the line. The first right hand norm tends to a positive limit by the nonzero transform $A_z\widehat F$ on the observation ray. For either input alone fix a compact subinterval of $0<x<\infty$ witnessing the nonzero limiting $T_o$ of that input in $L^2$. For each fixed $j$, (LG.7) and (OM.10) on this interval give convergence of the locally minimized modulus divided by $t\eta^3$ in $L^2(dx\,d\sigma)$ to $|T_{o,j}|/|G|$. Indeed the error $o_j(t\eta^{7/2})$ in physical norm is $o_j(t\eta^3)$ in this scaled norm, while the terms parallel to $G$ disappear. The local derivative and Taylor control needed in OM5 holds as in LG5. Consequently for all sufficiently large $j$ and then small enough $a$, the lower bound for each separate input holds uniformly over the exposed height ball by the lower comparison (MV.8).

For each sufficiently large finite $j$ the combined inputs still have nonzero $F_j$ with compact radial support. By OM and RC, at sufficiently small $a$ the new loss is strictly positive throughout that ball. Choose $a$ from the initial sequence small enough for all the preceding estimates, errors tending to zero in (LG.9), and all graph changes tending to zero through the first $j$ orders by the RC choice of exponents. This diagonal selection proves LG. It neither takes a limit in an outgoing problem on a disconnected chamber nor supplies an unchanging initial geometry for infinitely many reductions. The two large losses removed in succession are the parallel term by (LG.8) and the leading transverse term by the noncompact-profile identity of LG2.
