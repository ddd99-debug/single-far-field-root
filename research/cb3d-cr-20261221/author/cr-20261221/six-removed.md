# Releasing the sixth radial moment by an angular phase test

## PF1. Result

Use PE1 but **remove** its last small moment in (PE.2). Assume instead
$$
       \eta^{-6}\int r^5 f_\eta(r,\sigma)\,dr
                \ \longrightarrow\ G(\sigma)h(\theta),\qquad
       h\ \text{real smooth},\quad h(0)=h(\pi)=0.                \tag{PF.1}
$$
Weak convergence on fixed smooth angular tests suffices. The error and first absolute bound in PE1 are unchanged. We keep fixed initial comparison graphs on the support of the expansion in the reference $ca$ tube. As in RC, the initial comparison on the supports may involve polynomial losses on $O(a^\infty)$ errors. These are absorbed there at all fixed orders used. Fix the phase in RC so that $G_1>0$.

**Theorem PF.** There are choices of the actual exterior in U2, PR and MV2, before the initial chambers and all profile choices, for which the lower bound (PE.4) holds with (PF.1). No upper bound on the size of $h$ independent of the sequence is needed. The test used below works for a neighborhood of the indicated low exterior coefficients at small fixed $b$, subject to the original compatibility and symmetry. The conclusion does not follow by perturbing a small right hand side in (PE.10).

In particular one need not impose a vanishing sixth moment anywhere in angle as a separate input for the following class. Assume $F,X_0,D_0,U_0$ are smooth rapidly decreasing limiting profiles as in LG2, satisfying the **whole** meromorphic cancellation of (OM.8) with (PE.3). Assume (PF.1)'s convergence with $h=\widehat F(-6)$, as holds with the weighted input convergence of LG3, and all other physical hypotheses of PE1 apart from its last small moment. Then the endpoint condition follows. Indeed (OM.9) still holds as a moment identity. Its first equation at either zero of $\omega$ forces
$\int x^3(X_0/6+D_0)\,dx=0$
there. The two nonnegative entries vanish there pointwise, so (PE.3) gives $R=0$ there. The full bracket at that angle gives $(z-2)\omega' m(z)\widehat F(z)=0$ there, hence the required endpoint zeros. In particular the theorem does not depend on the value of the limiting angular diagonal, on a fixed support ratio, on extending the actual sector solution through the vertex, or on assuming any fixed nonzero exterior-face mismatch.

The issue is that an unknown angular function multiplying a negative degree-six wave can now affect both flux and observation. We cancel its entire contribution after integration over angle. We give the details of the small-$b$ coefficient and of the angular endpoint argument.

## PF2. Dimensionless calculation of the first return from degree minus six

In this section and for the angular calculation below use unit of length $\ell=\sqrt2 b$, $B=b^2$, $X=\partial_\theta^2+1/4$ and $\Lambda=2(B+X)$. In particular $X$ here denotes a differential operator, not the tensor entry in PE. Let $R$ be raw meridian radius in these units, $\varphi$ the angle of RH2, $g=\sin\varphi-\cos\varphi$. The multiplied operator has lower term
$$
                     2R^2(B+(1+Rg)^{-2}X).
$$
Use $G$ with its old value, equivalently dividing the weighted comparison field in these units by $\ell^2$. The first side angle is
$$
             \delta(R)=\sum_{i=2}^8 d_i R^i+O(R^9),
       \quad d_2=-1/2,\quad d_3=-1/48,\quad d_4=-B/30 .
$$
The observation angle is $\pi/2-\delta(-R)$ through this order by the common signed Taylor graph. All these formulas use actual transverse polar radius, not graph parameter. The opposite reentrant side is at $3\pi/2-\delta(R)$. We give the algebra for two coefficients, with noncommuting $X$ and multiplication by the $d_i$ retained.

Use the initial sine $\sin(|p|\varphi)$, $p=-6$ or $2$. Write the formal raw solution as $R^p\sum R^j P_j$, $P_1=0$, with angular operators on the right-hand input. As in RI2 set
$$
 \begin{split}
 F_j&=-2B P_{j-2}
       -2\sum_{m=0}^{j-2}(-1)^m(m+1)g^m X P_{j-2-m},\\
 T_j&=-[R^j]\sum_{i<j} R^i P_i(\delta(R)).
 \end{split}                                                      \tag{PF.2}
$$
One only needs $j=2,3,4,5,6,8$. The missing seventh cannot enter the eighth, and $d_7$ cannot enter for the same reason. Through $j=6$, on each Fourier mode $n$ of $F_j$ divide by $(p+j)^2-n^2$ to form $V_j$. No nonzero mode at a zero denominator occurs. Add
$$
         (T_j-V_j(0))\{\cos(l\varphi)+
              \tan(3l\pi/4)\sin(l\varphi)\},\qquad l=|p+j|,
$$
where at $l=2\bmod4$ the discrepancy vanishes, and one retains only the particular solution plus the free resonant sine if specified. These formulas also apply at $l=0$. For $p=2$ include the free $\sin(6\varphi)$ at shift four, with coefficient $J$ when the initial coefficient is $G$. Thus the actual exterior with initial $G/2$ has coefficient $J/2$ in this convention. For $p=-6$ omit the free $\sin(2\varphi)$ at shift four.

For $p=2$ the actual compatibility at degree ten gives
$$
    0=\frac{16B}{105}J+\mathcal C_B G ,
$$
where $\mathcal C_B$ is $T_8-V_8(0)$ with the free sine omitted. Put $H_*=2d_5+d_6$. For $p=-6$ define the return operator
$$
   \mathcal D_B=
     \frac12\left(\int_0^{\pi/2}-\frac13\int_0^{3\pi/2}\right)
                         F_8\sin(2\varphi)\,d\varphi
                       -\frac43 T_8.                              \tag{PF.3}
$$
Indeed each lower-order angular polynomial has Fourier frequencies of the parity of its shift and is symmetric about $3\pi/4$. Its value at $\pi/2-\delta(-R)$ is its value at $\delta(-R)$ times the corresponding parity sign. This proves zero observation through shift six, and the displaced contribution at shift eight is $-T_8$. The log term at shift eight has zero ray value at this order. Applying the two sine integrals of RF4 gives (PF.3). The shift-seven term, possibly visible, cannot contribute at eight. Neither the ratio of raw to flattened radius, equal to $1+O(R^4)$ at these rays, nor the pressure direction $d_*=G+O(R^2)$ moves it to eight.

Here are explicit finite expressions, with $d_i$ acting by multiplication:
$$
\begin{split}
 \mathcal C_B={}& B^3/5670+B^2X/2835+2107B/12960+2B d_6/9\\
 &-29B X/5670+B X^2/5670-1/576-d_5/12-2d_8\\
 &+ H_*X/3-X H_*/9-353X/12960+X^2/810,\\
 \mathcal D_B={}&2B^3/75+4B^2X/75-193B/120+24B d_6/5\\
 &+14B X/45+2B X^2/75+1/144+d_5/3+8d_8\\
 &+4H_*X/5+4XH_*-7X/360+14X^2/45 .
\end{split}                                                       \tag{PF.4}
$$
For direct verification of the arithmetic the following are complete finite instructions. Store Fourier terms in $\exp(i n\varphi)$ and use convolution for multiplication. Start with coefficients $1/(2i),-1/(2i)$ at $|p|,-|p|$. In each $T_j$, for each $i<j$ and mode $n$ of $P_i$, multiply that mode's coefficient on the left by
$$
       -\sum_{m=0}^{\lfloor(j-i)/2\rfloor}\frac{(in)^m}{m!}
                         [R^{j-i}]\left(\sum d_k R^k\right)^m .
$$
Then use (PF.2), with the denominators and additions above. In (PF.3) the multiplier of a mode $n\ne0$ of the product is
$\{i^n-1-(i^{3n}-1)/3\}/(2in)$, and zero for the constant. As intermediate checks for $p=-6$,
$$
 \begin{split}
 P_2={}&3\cos4\varphi+(B+X)\sin(6\varphi)/10,\\
 P_4={}&(B/2+X/4)\cos4\varphi+(X/20)\cos8\varphi\\
          &+\{(B+X)^2/160+3X/16\}\sin6\varphi .
 \end{split}
$$
For $p=2$, $P_4$ apart from the free term is
$$
             X/12+\{(B+X)^2/96-3X/16\}\sin2\varphi
                                -(B/10+X/4)\cos4\varphi .
$$
Thus all identities can also be checked with just rational operations in a finite noncommutative polynomial ring. There is no numerical estimate of a pressure jet in these identities.

## PF3. The surviving outer flux as a linear differential expression

Suppose (PE.4) fails along a sequence and keep (PE.5). All radii in the next coefficient calculations are in the units of PF2. Use RF2 with the following choice of lifts. For $p=-6,-2$ take the raw lifts of PF2 and RF4 through the computed shifts, Taylor-expanded into the flattened chart. Continue their finite expansions in that chart. They have zero sides to the retained orders, and the free terms are fixed by this convention instead of the previous zero-sine convention. Use $\log(R/(s/\ell))$ for logarithms. This gives the same estimates since only finite polynomial bounds in the log variable are used. Write $a_{-j}$ for the coefficient of $R^{-j}\sin(j\varphi)$, thus $a_{-j}=(s/\ell)^j c_{-j}$ in these lifts. By the proof of (PE.6), using the degree-six regular test and (PF.1),
$$
              a_{-6}/\eta^6 \rightharpoonup
                        c_0 G h,\qquad c_0=\frac4{3\pi\ell^6}.     \tag{PF.5}
$$
The factor is $12/(9\pi)$ from the two negative conormals moved to the opposite side and the Wronskian, with the sixth moment expressed in units $\ell$. The argument of (PE.7) now gives instead
$$
    \Im\left[\bar G\left(-\frac{64B}{45}a_{-2}
                          +\mathcal D_B a_{-6}\right)\right]
                         =o(\eta^6)                              \tag{PF.6}
$$
weakly on angular tests. Here (RF.9) is multiplied by $\ell^4$, and (PF.3) is at exactly the same output degree. No other coefficient can contribute at this precision. The observed integral has the smallness in (PE.5), and projection at test exponent two includes the factor $(s/\ell)^2$. A shift-eight log has no ray term. We have not estimated the full complex value of $a_{-2}$.

In PE3 replace $\mu$ in the desired conormal by $\Psi(\mu)$ with an arbitrary fixed smooth real function $\Psi$. The pressure direction and (PE.1) stay unchanged. The algebra is identical with
$$
 \zeta(\theta)=\Psi(\mu_0(\theta)),\quad C=\bar G\zeta,\qquad
      \zeta_2=-\frac{\omega_\theta'}{6\,\omega_\theta}\zeta',
       \qquad \omega_\theta=\Im(\bar G G') .                      \tag{PF.7}
$$
Here primes in PF denote $\theta$ derivatives. The expression for $\zeta_2$, the degree-two coefficient of $\Psi(\mu)$ in the new units, follows from (RC.1) by multiplying the coefficient there by $\ell^2$. It is smooth for these tests. For the fixed selected $G$, every smooth even periodic $\zeta$ can be used since $\mu_0$ is strictly monotone between its two simple critical points at $0,\pi$. At an endpoint use the squared angle coordinate: smooth even functions are smooth in that coordinate up to zero by Taylor expansion with differentiated remainder, and $\mu_0$ has nonzero derivative in that coordinate. Extend smoothly past the endpoint of its compact range. In particular one can use $\zeta$ constant on the end neighborhoods.

Denote by $\mathcal A_B\zeta$ the real angular differential expression whose integral against $h$ gives the limit of the **imaginary outer flux** divided by $\eta^6 c_0$, after substitution of (PF.5) and (PF.6). Use the units of PF2 for the test and the transverse radial integration and use $d\theta$ for angular integration. The term of degree $-2$ gives
$$
     4\pi\int\zeta\,\Im(\bar G a_{-2})\,d\theta
$$
before substitution. Indeed each sector contributes $4\int_0^{\pi/2}\sin^2(2\varphi)d\varphi=\pi$ with weights $1,2,1$. Thus
$$
 \mathcal A_B\zeta =
    \frac{4\pi\,45}{64B}
         \Im\big(G\,\mathcal D_B^*(\bar G\zeta)\big)
                   +\mathcal P_B\zeta,                           \tag{PF.8}
$$
where star means transpose under angular integration. The second term is the constant radial flux pairing of the degree $-6$ lift with the test of PE3. In this term put its coefficient equal to $Gh$ and transfer all derivatives from $h$ by periodic integration by parts. Reference to a constant term is exact: it is extracted by the smooth average of PE4. For $p\le-10$ the contributions still tend to zero after division. Through shift four on the negative sixth branch there are no logarithms, so no factors of $\log s$ multiply (PF.5).

For clarity we specify completely the choices and bounds needed for $\mathcal P_B$, without having to evaluate numerical integrals of its bounded lower coefficients. Choose $e_Q$ to attain equality at the buried side through relative order four. Choose $e_E$ so that the normalized jump through order four is minus the conjugate of $d_*$ times the multiplier $H\Psi(\mu)$ through order two, times the corresponding real density factor if used, and choose its higher multiplier terms as follows. Use the required alignment already obtained through order three in PE3. At order four choose the new coefficient of the **real multiplier** to be zero in the normalized jump expressed relative to $\overline{d_*}$. The two lower pressure directions and the expansions start without a linear term. The unspecified multiplier at order three thus cannot enter at order four. Equivalently in the conormal of order four at the buried side omit terms parallel to $\bar G$ with real coefficient when computing the outer pairing. They do not affect that pairing: the leading negative sine has factor $G h$ and only its undifferentiated value enters against those terms. Such parallel terms must of course be included when setting the actual buried conormal in PE3.

Here are detailed bookkeeping bounds. Count one unit per angular derivative and two per occurrence of $\zeta_2$. In the constant outer flux use shifts from both lifts and the flattened metric summing to four. The negative lift through shift four in PF2 uses at most $j$ angular derivatives at shift $j$. The same holds for the regular common lift and its normalized side derivatives. The coefficient $b_4$ is a linear combination of terms consisting of derivatives of $\bar G$ and $\zeta$ of total order at most two and a multiple of $\bar G\zeta_2$, by (PE.9). Its shift-two correction has at most two additional derivatives. The coefficient $b_5$ cannot enter the constant term since it has shift three, with the first shift absent. The normalized pressure at relative order four uses derivatives of $G$ of order at most four and the free $J$ without derivatives, by the regular polynomial calculation. Thus $e_Q,e_E$, up to the parallel terms just discussed, have the same bound of four with the above count and include terms with $\bar J\zeta$. The chart through shift four has constant meridian coefficients since only the first five graph coefficients enter. Terms involving a $\theta$ derivative in the radial flux due to $\theta$ variation of the chart start beyond shift four. Taylor substitution of the flattened circles into the raw polynomials obeys the same count. This describes a finite recipe: pair each shift through four with all shifts of complementary total order, integrate the products in the fixed sector angles and integrate by parts in $\theta$. All coefficients in the recipe are bounded as $b\downarrow0$ in the dimensionless coordinates. The same bound holds after transposition with the count for **total** derivatives.

Consequently after taking imaginary parts, besides determinants with $J$ times $\zeta$, there are only terms consisting of a real bounded factor times
$$
  \Im(G^{(i)}\overline{G^{(j)}})\zeta^{(m)},\quad i+j+m\le4,
  \qquad
  \Im(G^{(i)}\overline{G^{(j)}})\zeta_2^{(m)},\quad i+j+m\le2 .
$$
In particular no derivative of $\zeta$ above order three survives, and there is no $\zeta_2''$ term. This argument does not assume a bound for a physical change of basis or its inverse: all the determinants transform by a common nonzero scalar, and $\omega_\theta'/\omega_\theta$ is invariant. In checking the angular equation we may therefore replace $(G,J)$ by the **same constant real nonsingular normalization** of both coefficient pairs and divide out this determinant factor. This does not change $\Psi(\mu)$ in the physical energy calculation.

## PF4. Selection and the small-$b$ limit of the angular equation

Use RG1 with a prescribed larger **finite** number of angular derivatives, say twelve. In dimensionless units we can arrange that as $b\downarrow0$, after the real normalization,
$$
 \begin{split}
       & G\to 1+i\cos\theta,\qquad J=O(1),\\
       & d_5,d_6,d_8\text{ are bounded and approach the set
                                     of constant functions}.
 \end{split}                                                       \tag{PF.9}
$$
For $G$ use $C^{12}$, for $J$ and the graph coefficients $C^6$ suffices. We explain the additional choices. In the preliminary rotational selection of U2 the controls of J and M2 lie in fixed compact balls with all the annular scales and direct jet cutoffs fixed before the final small $b$ and tube width. All wall jets under consideration are then bounded rotational jets in these units. The normalized exterior sixth coefficients are bounded by the same finite extraction E used for the sixth ratios in J and M2, with the normalized incident comparison from F3; the estimates are uniform on that compact family, and the tube errors can be chosen arbitrarily small at each $b$. Conversion to the polar convention uses only lower coefficients and a fixed length ratio. The finite solve M3 has uniformly bounded initial constants by U2. One can protect this finite list just as for the leading coefficient in RG1: the initial residual is $O(b)$ in any required fixed angular norms, the fixed-order motion and coefficient extraction losses are polynomial in bandwidth, and the summable costs in those orders can be made arbitrarily small by the starting bandwidth and then small $b$. The same finite continuity is available for the graph jets by protecting the requisite number of graph derivatives. All subsequent choices in N and the analytic approximation and freezing in FA2 can retain these bounds to a prescribed arbitrarily small tolerance at each fixed $b$, again by finite extraction in the translated estimates and the smallness choices there. The true pressure selection in PR and the location of the moving charts are unchanged by protecting these extra finite quantities. This uses neither a uniformly invertible outgoing problem on a limit reservoir nor a uniform analytic radius as $b\downarrow0$.

At any subsequential constant limit $H_0$ of $H_*$, (PF.4) for $p=2$ on the two components of the normalized $G$ gives
$$
        \frac{2H_0}{9}-\frac{353}{12960}
                       +\frac{1/4-3/4}{810}=0 ,
          \qquad H_0=\frac{361}{2880}.
$$
Here the two eigenvalues of $X$ are $1/4,-3/4$ and the common zero-order term drops out. Thus the limit is unique. We use (PF.9) only to choose one sufficiently small fixed member for the exterior experiment.

Consider (PF.8), in normalized determinant coordinates, multiplied by $64 B/(4\pi\,45)$. Its limiting operator on $0<\theta<\pi$ is
$$
  \cos\theta\,L\zeta-L(\cos\theta\,\zeta),\qquad
        L=\frac{131}{225} X+\frac{14}{45} X^2.                    \tag{PF.10}
$$
Indeed the multiplication part in (PF.4) drops out. The first-derivative-pair coefficient on $X$ is $(24/5)H_0-7/360=131/225$. The term with $\mathcal P_B$ has the additional small factor $B$. After division by $14/45$ the limit in (PF.10) is
$$
 4\sin\theta\,\zeta'''+6\cos\theta\,\zeta''
     +\frac{26}{35}\sin\theta\,\zeta'
     +\frac{48}{35}\cos\theta\,\zeta .                            \tag{PF.11}
$$
These constants follow by expanding $X^2=\partial_\theta^4+
\tfrac12\partial_\theta^2+1/16$.

For use at the ends, write the normalized differential expression as $\sum_{i=0}^3 A_i\zeta^{(i)}$. Put $\delta=\min(\theta,\pi-\theta)$ on the half-circle. The convergence to (PF.11) is uniform for $A_3/\sin\theta,A_2,\delta A_1,A_0$ with those same weights on the limiting coefficients. For the first term of (PF.8) use smooth coefficient convergence, evenness and the cancellation of the fourth derivative. For the second, before multiplication by $B$ the order-three coefficient is $O(\delta)$ since the determinant with one derivative is odd. In the $\zeta_2$ terms the coefficient of $\zeta_2'$ is likewise $O(\delta)$. After (PF.7) the cost is therefore bounded on $\zeta''$ and at most $O(1/\delta)$ on $\zeta'$, using the simple zeros with uniform normalized derivative margins. All remaining terms obey the stated bounds by PF3. This includes the possible angular derivatives of the nonconstant measured graph data. The equation is invariant under reflection of the half-circle to the other half in the sense that even input yields even output; this follows also from the reflection of the test construction.

## PF5. A monotone adjoint weight

We need a monotone solution of $\mathcal A_B\zeta=0$ in the open half-circle, without imposing smoothness of the solution at the two endpoints. Set $v=\pi/2-\theta$. First solve the limiting equation with initial data
$$
            \zeta(0)=\zeta_{vv}(0)=0,\qquad\zeta_v(0)=1
$$
in $v$. The equation is odd under simultaneous change of sign of $v,\zeta$, so the solution is odd. On $0\le v<\pi/2$ put $a_1=26/35$, $a_0=48/35$. Multiplying by the integrating factor for the third and second derivatives, and integrating the term with $\zeta_v$ by parts, gives
$$
 \zeta_{vv}+\frac{a_1}{4}\zeta=
 \frac{a_0-3a_1/2}{4(\cos v)^{3/2}}
             \int_0^v\sin u\,(\cos u)^{1/2}\zeta(u)\,du .
$$
The numerator $a_0-3a_1/2=9/35$ is positive. Until any first loss of positivity the right side is nonnegative. The variation-of-constants kernel for $\zeta_v$ is $\cos(\sqrt{a_1/4}(v-u))>0$ on this interval. Thus $\zeta_v\ge\cos(\sqrt{a_1/4}\,v)>0$ everywhere there.

For a uniform endpoint argument let $\delta$ be distance to the endpoint, $u=-\log\delta$, and use the column
$$
              V=(\zeta,\ \delta\zeta_\delta,\ \delta^2\zeta_{\delta\delta}) .
$$
The limiting constant coefficient matrix in $u$ at either end is
$$
              M=\begin{pmatrix}0&-1&0\\0&-1&-1\\0&0&-1/2\end{pmatrix}.
$$
In fact $\delta\zeta_{\delta\delta\delta}$ has leading term $-3\zeta_{\delta\delta}/2$ there. The limit equation (PF.11) has matrix error $O(\delta^2)$, with first-column error $O(\delta^2)$ also. For small $B$ and small fixed endpoint neighborhoods the actual matrix is uniformly close to $M$ by PF4, and its first column below the first row remains $O(\delta^2)$. The first two rows are exact. The last two components $W$ therefore obey
$$
             W'=(M_{22}+E(u))W+O(e^{-2u})V_1 ,
$$
where $M_{22}$ is the lower right block and $\|E\|$ can be made arbitrarily small. Here the prime denotes $d/du$. In fixed diagonal coordinates for $M_{22}$ its homogeneous propagator costs at most $C\exp[-(1/2-\epsilon)(u-u_0)]$ for arbitrary fixed small $\epsilon>0$, by the norm differential inequality. Since $|V_1'|\le |W|$, integration yields
$$
   \sup_{u\ge u_0}|V_1|\le C |V(u_0)|,\qquad
    |W(u)|\le C |V(u_0)| e^{-(1/2-\epsilon)(u-u_0)} .             \tag{PF.12}
$$
To see the absorption, bound the supremum on a finite interval by the initial value plus the integral of the propagator estimate applied to $W(u_0)$ and the forcing. The coefficient of the supremum on the right is $C e^{-2u_0}$, less than $1/2$ after shrinking the neighborhood. This proves (PF.12), also for the limiting equation.

For that limit the positive integral on the right of the formula for $\zeta_{vv}$ now has a finite strictly positive endpoint limit. Thus at the right end in $v$,
$$
     W\sim C\delta^{1/2}(-2,1),\qquad C>0
$$
by one integration; at the left end the sign is reversed. This dominance persists for the actual equation. Here are details to handle the unbounded length. In the basis $(-2,1),(1,0)$ write $W=w_1(-2,1)+w_2(1,0)$ after an optional overall sign change of $V$ at each end. The homogeneous diagonal rates are $-1/2,-1$. Choose $u_0$ large so $w_1(u_0)>c e^{-u_0/2}$, $|w_2(u_0)|<w_1(u_0)/4$ for the limiting solution, with $|V(u_0)|$ bounded. Then choose the exterior sufficiently close to the limit so the same bounds with slight slack hold for the perturbed solution with the same midpoint data, by continuous dependence on the compact middle interval. For $u\ge u_0$, the cone $|w_2|\le w_1/2$ and the lower bound
$$
              w_1(u)\ge\tfrac12 w_1(u_0)e^{-3(u-u_0)/4}
$$
persist. Indeed while they hold the forcing divided by $w_1$ is bounded by $C e^{-2u_0}/w_1(u_0)$ by (PF.12), as small as needed. Including the small matrix errors, each component then differs from its diagonal differential equation by less than $w_1/16$. This points strictly inward on both cone edges and gives $w_1'>-3 w_1/4$. This continuation proves the bounds, hence the derivative has the required strict sign at both ends. In the middle its sign persists by compact convergence. Changing the overall sign of $\zeta$ if needed, we now have $\zeta'/\mu_0'>0$ on the open interval.

By (PF.12) and the differential equation this solution is bounded, has endpoint limits, and satisfies $|\zeta^{(j)}|\le C\delta^{\alpha-j}$ for $j=1,2,3$ with, say, $\alpha=1/3$. The same estimate with $j=0$ holds for the difference from the appropriate limit. These estimates require no extension of the solution as a smooth function at either end.

## PF6. Smooth testing and the actual positive integral

Choose smooth even weights $\zeta_\epsilon$ equal to the last solution on $2\epsilon\le\theta\le\pi-2\epsilon$, constant on the two $\epsilon$ ends, by multiplying its derivative by nonnegative smooth cutoffs in $\delta/\epsilon$ and integrating from the middle. Extend by reflection. Write them as $\Psi_\epsilon(\mu_0)$, choosing the extensions of $\Psi_\epsilon$ constant past the two ends of the range. Then $\Psi_\epsilon'\ge0$ on the entire real line. In the transition layers $|\zeta_\epsilon^{(j)}|\le C\epsilon^{\alpha-j}$, $j=1,2,3$. By the coefficient bounds of PF4 and (PF.1),
$$
                    \int h\,\mathcal A_B\zeta_\epsilon\,d\theta
                                                      \to0 .
$$
Indeed the operator is zero in the middle. In a transition it costs at most $C_B(1+\epsilon^{\alpha-2})$, whereas $h=O(\epsilon)$ and the length is $O(\epsilon)$. On the constant ends only the bounded zero-order term remains. The constants may depend on the fixed small $b$.

For each **fixed** $\epsilon$ the physical Green formula of PE4 applies with the smooth multiplier just constructed. All errors there are $o_\epsilon(\eta^6)$, and the outer flux divided by $\eta^6$ is given by PF3. The two sides now give, up to fixed positive unit and reflection factors, the nonnegative quantity
$$
           2\eta\int \Psi_\epsilon'(\mu)\,p_1^2
                         (\nabla\mu)^t T\nabla\mu\,dr\,d\sigma .
$$
Its limsup after division by $\eta^6$ is bounded by a fixed constant times the absolute value of the preceding angular integral. The constant converting units does not depend on $\epsilon$. On each compact angular subinterval missing the two critical angles, and each fixed compact scaled radial subinterval, $\Psi_\epsilon'(\mu)$ is bounded below by a common positive constant for small enough $\epsilon$ and then late enough members. This follows by using a slightly larger compact angular interval on which the uncut derivative is strictly positive relative to $\mu_0'$, and the true convergence of the pressure ratio. By nonnegativity on the entire band we can restrict the integral to the two compact subintervals and then let $\epsilon$ decrease. This gives the $o(\eta^2)$ energy bound in PE4 in scaled variables on those subintervals. Thus $D_0=0$ and $-\omega'X_0/6+\omega U_0=0$ there as in PE4, and hence on the entire domain by continuity. This contradicts the nonzero (PE.3).

The theorem uses the outgoing comparison only on physical finite members selected before the inputs. The angular auxiliary differential equation chooses a test, not a new pressure. Its use neither alters the prescribed plane nor assumes that the motions admit any fixed globally continued limit. The conclusion still allows responses without (PE.1), with inputs spread past the intermediate annulus, or whose normalized nonzero limit is lost.
