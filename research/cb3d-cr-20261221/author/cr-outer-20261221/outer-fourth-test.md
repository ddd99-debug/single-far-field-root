# A fourth-order obstruction when the angular diagonal disappears

## RK1. Statement on actual RC responses

Use the MV2 initial sequence and notation of RC, OM, RD, with $G_1>0$, and write $[v,w]=v_1w_2-v_2w_1$ for real pairs, extended bilinearly on transformed components. We use the two physical phases in one fixed rotated basis. In this chapter the leading angular diagonal of the carrier tensor is **zero**. The pointwise tensor inequality at the next powers still constrains the actual transverse signal.

Fix $D>4$, $\eta=a^D$, $x=r/\eta$, $y=\log x$, and $t=\eta^{B_*}$ with sufficiently large fixed $B_*$. The same statements hold for a range between two such fixed powers with uniform hypotheses. Use the true normal and area and recomputed pressure and impedance as in MV. Impose the following specific hypotheses on a sequence of real motions.

* The MV4–5 uniform comparisons hold on the original cut and all exposed heights in the indicated low neighborhood. The height ball can be made smaller by increasing its fixed power of $a$. As in RC the exposed change keeps the intersection fixed. In every fixed compact $y$ interval in a fixed subcone about $\phi_o=\pi/2$, the change of the weighted intersection total before the exposed motion equals $t\eta V_\eta+o(t\eta^5)$ through values and first derivatives there. This is required locally uniformly, with physical or scaled first derivatives. Here $V_\eta$ is a genuine weighted homogeneous Helmholtz response on the old sector $r<c a$, bounded in (OM.5), with equal side values $f_\eta$. It is sufficient to have (RC.4) with $N=12$, the norm bound (RD.21) and the bounded side lift of RD7. In this case $V_\eta=\widetilde W/(t\eta)$, and use interior ball estimates away from the local terms.
* The side values, extended by zero above the tube, have an expansion through $\eta^4$ with remainder $o(\eta^4)$ in $L^2(dy\,d\sigma)$. Denote the coefficients by $f_j$, $0\le j\le4$. They are the following real-pair coefficients from (RC.3). Use the common Taylor comparison of RD2, writing $P(r)=p_I/r$ and $N(r)=-p_\Sigma/r$ as series through degree four in $r$. Let $P_{(1)}$ denote the first component and $\mu=P_{(2)}/P_{(1)}$. In particular
$$
  P_0=N_0=G,\qquad P_1=N_1=0,\qquad
  P_2=N_2=-\mathcal L G/12,\qquad P_3=-N_3=\mathcal B G .         \tag{RK.1}
$$
Subscripts without parentheses on $P,N$ are series indices, unrelated to the names of ordinary heights in RD. The smooth fourth coefficients need not be evaluated. Use real smooth rapidly decreasing profiles in the sense of LG2 for every coefficient in
$$
  F_\eta=\sum_{j=0}^4\eta^j F^{[j]},\quad
  X_\eta=X+\eta X^{[1]}+\eta^2 X^{[2]},\quad
  U_\eta=U+\eta U^{[1]}+\eta^2 U^{[2]},\quad
  D_{1,\eta}=\eta^2 D^{[2]} .
$$
We abbreviate $F^{[0]}=F$. Formally put $r=\eta x$ and set
$$
    T_\eta=\begin{pmatrix}X_\eta&rU_\eta\\rU_\eta&D_{1,\eta}\end{pmatrix}.
$$
The $f_j$ are the coefficients through $\eta^4$ of
$$
  P(r) F_\eta+
    i\,\frac{\eta}{H_{\rm gr} r P_{(1)}(r)}
          \operatorname{div}_{r,\sigma}
            \left(r^2 P_{(1)}(r)^2 T_\eta \nabla_{r,\sigma}\mu(r)\right).
                                                               \tag{RK.2}
$$
Here $i$ times a real number means the second-coordinate vector, $\partial_r=r^{-1}\partial_y$ acts also on profiles, and $H_{\rm gr}=1+O(r^4)$ is the RC graph factor, irrelevant at these orders. The expression in (RK.2) is just division of (RC.3) by $t\eta$, with ordinary real height $-t F_\eta/x$.
* At every fixed $(x,\sigma)$ the tensor entries $X_\eta,U_\eta,D_{1,\eta}$ are the corresponding expansions through order two up to $o(\eta^2)$ of entries of actual tensors with nonnegative diagonals and $|r U_{\rm act}|\le\sqrt{X_{\rm act}D_{1,\rm act}}$. This is only pointwise in the expansion variables. We require no bound on $|U|/\sqrt{X}$ independent of radius.

Write $b_*$ for a simple zero of $\omega=\Im(\bar G G')$, with prime denoting physical arclength derivative. The name $b_*$ here is an angular location.

**Theorem RK.** If along any subsequence some allowed exposed graphs satisfy $\Phi_{\rm new}(h)=o(t^2\eta^{11})$, then at every simple zero $b_*$ one has, identically in $x$,
$$
      F=F'=F''=F^{[1]}=0,\qquad
      X=X^{[1]}=X^{[2]}=U=0,
 \qquad
   U'=\frac{X''}{12},\qquad D^{[2]}=\frac{x^2 X''}{72}.           \tag{RK.3}
$$
In particular if $F=\omega^2 f(x)$ with $f$ not identically zero, then for sufficiently late members and **all** the allowed graphs
$$
                       \Phi_{\rm new}(h)\ge c t^2\eta^{11}.        \tag{RK.4}
$$
The quantifier is over a fixed expansion with the stated error control. RY below realizes such a choice with the matching upper order. This test neither assumes that all ordinary moments vanish nor replaces physical values by a chosen truncation of a radiation map.

## RK2. Physical smallness implies four projected identities

Work on a compact $y$ interval. The old cut value is $O(a^\infty)$ there and its actual normal derivative in weighted coordinates is $-r N_{\rm true}$, up to $O(a^\infty)$, where
$$
           N_{\rm true}=\sum_{j=0}^4 \eta^j x^j N_j+O(\eta^5)
$$
is read from the smooth exterior comparison. The observation hypothesis and interior estimates give derivative differences $O(t\eta^{-C})$ for a fixed finite $C$. The second derivatives of the total in a smaller fixed subcone cost at most a fixed power of $1/\eta$. For the old field this uses the comparison in OM2. For the change one uses interior estimates on balls of radius comparable to $\eta$ and (OM.5). These fixed losses can be allowed for before choosing $B_*$ and the exposed height ball.

By the lower comparison in (MV.8) the trace on the shifted graph is $o(t\eta^5)$ in $L^2(dy\,d\sigma)$ if the loss in the theorem is that small. The area density is comparable to $\eta$ in these variables. On the old graph the new trace is $O(t\eta)$ in that norm by the trace consequence of (OM.5). Along each normal the difference from the value at zero has modulus at least $c\eta|h|$, by Taylor expansion, $|G|$ bounded below and the indicated small graph ball. It follows that $\|h\|_{L^2(dy\,d\sigma)}=O(t)$. Pair the graph value with $N_{\rm true}$ by the real determinant. The old normal derivative gives zero up to the comparison error, the perturbed derivative times $h$ costs $O(t^2\eta^{-C})$ in this norm, and the displacement remainder is bounded by $C t\|h\|_\infty\eta^{-C}$ after increasing $C$. Both are negligible by the choices above. Thus on the ray
$$
       \left[\sum_{j=0}^4\eta^j x^j N_j,V_{\eta,o}\right]
                       =o(\eta^4)\quad\text{locally in }L^2 .    \tag{RK.5}
$$
This is a necessary observation on the actual response, regardless of any low reentrant waves traveling back from the rest of the finite room.

## RK3. Passing to a meromorphic hierarchy without controlling returning waves

Use $L_\eta$ for the weighted operator in the flattened variables, multiplied by $r^2$ and by the meridian chart determinant, so its weak form is symmetric in $dy\,d\phi\,d\sigma$ with bilinear convention. In these coordinates
$$
        L_\eta=L_0+\sum_{m=2}^4 \eta^m x^m L_m+O(r^5),
              \qquad L_0=\partial_y^2+\partial_\phi^2 .           \tag{RK.6}
$$
All coefficients of each $L_m$ are independent of $y$, and the full products $x^m L_m$ are formally symmetric by expansion of the exact divergence form. The boundary conormal for this measure has the same type of expansion with leading outward strip derivative. The remainder and its fixed derivatives have the indicated bound on the tube. The operators of degrees two and three are precisely those in (RD.6), since the determinant is $1+O(r^4)$. Through degree four the only parts involving angular differentiation are real multiples of $\partial_\sigma^2$ with coefficients depending on $\phi$. The other parts are real meridian operators independent of $\sigma$. Indeed the graph coefficients through degree five are constant, the cross terms using $B_\sigma$ are of higher order, and the original lower angular operator is $(b/\rho)^2\partial_\sigma^2$.

Define meromorphic profiles $V_j$ by the angular equations
$$
 \begin{split}
   (\partial_\phi^2+w^2)\widehat V_j(w)
       &=-\sum_{m=2}^{j}L_m(w-m)\widehat V_{j-m}(w-m),\\
   \widehat V_j|_{\rm sides}&=\widehat f_j(w).                   \tag{RK.7}
 \end{split}
$$
Here $L_m(z)$ means substitution of $z$ for $\partial_y$. We claim (RK.5) implies
$$
        \sum_{j=0}^k [N_j,\widehat V_{k-j}(w-j,\phi_o)]=0
              \quad\text{meromorphically},\qquad 0\le k\le4.     \tag{RK.8}
$$
Only the profiles in (RK.7) will be transformed at exceptional radial arguments. We give details of the extraction so it does not require a formal expansion of the physical response on all scales.

First, the strip ODE with these prescribed side values gives meromorphic functions with poles on the grid of thirds. On vertical lines missing that grid they and fixed derivatives are rapidly decreasing in the imaginary part. Indeed the inputs are smooth rapidly decreasing in the radial sense of LG2, so their transforms are entire and have that property on bounded vertical strips by integration by parts in $y$. Use the constant side lift, the sine series estimate and the ODE as in RD3, inducting over the finite list. Invert each $V_j$ on $\Re w=1/6+j$. Thus it is smooth and grows at most like $e^{(j+1/6)y}$ including any fixed derivatives. It has the prescribed side data, and the shifted lines ensure the coefficient equations in (RK.6) are satisfied without contour shifts. These particular inversions need not represent physical waves.

For a real smooth compact test $h(y,\sigma)$, define
$$
          J_*(z)=\prod_{l=-80}^{80}(z-l/3)^6 ,
          \qquad H_*=J_*(-\partial_y)h .
$$
Take zero-side adjoint functions $Z_j$ on the full strip, using $N_j^\perp=(-N_{j,2},N_{j,1})$, by the following triangular equations:
$$
   L_0 Z_j=x^j N_j^\perp H_*\,\delta_{\phi_o}
             -\sum_{m=2}^{j}x^m L_m Z_{j-m}.                    \tag{RK.9}
$$
They can be chosen continuous at the interior ray, piecewise smooth up to it, with $O(e^{-10|y|})$ tails through every fixed one-sided derivative. To verify this construct their transforms recursively. Each transformed expression at $w$ contains the common scalar factor $J_*(j-w)$, since each radial shift changes $j,w$ by the same amount. After removing that factor the possible poles are at $\pm2l/3+q$, $l\ge1$, $0\le q\le j$ integer, of order at most $j+1$. The angular inverse is the same zero-side ODE. For an added delta source of strength $a$ at $\phi_o$, its sine expansion divides the coefficients $2a\sin(2l\phi_o/3)/\alpha$ by $w^2-(2l/3)^2$. It gives a continuous function with derivative jump $a$. For example the energy sum with weights $1+l^2$ converges, with at most polynomial costs away from the poles by separating $l\le 4(1+|w|)$ from the rest. The ODE on both sides gives the remaining one-sided derivative estimates. Applying an order-two operator to a continuous piecewise smooth function adds only a delta term, never a differentiated delta. These steps justify the same pole count and polynomial losses for the iterated problem, even for fixed additional $\sigma$ derivatives. Multiplying back by $J_*(j-w)$ removes all poles in $|\Re w|\le 11$. The test transform still gives arbitrary inverse polynomial decay in the imaginary part there, by the same bounds on nonexceptional contours and removability on the compact remainder. Inverting and shifting to $\Re w=\pm10$ proves the stated decay. Equations (RK.9) follow by shifting within the pole-free region for the finitely many occurrences of $w-m$. 

Use a smooth upper cutoff on $\sum_{j=0}^4\eta^j Z_j$ equal to one below $r=c a/2$, zero above $c a$, with bounded $y$ derivatives. Pair the actual homogeneous equation with this zero-side test. Equivalently move the operator onto the test and take the side integral of $f_\eta$ times the outward test conormal. This identity uses the derivative jump of the test at $\phi_o$, and follows by the weak formula on the two smooth substrips or by approximation. A lower cutoff can first be sent to zero by (OM.5), the decay just proved and the $L^2$ side data. The upper cutoff and its derivatives cost $O((\eta/a)^{10})=o(\eta^4)$, and we can omit the cutoff in the resulting expanded side integrals. The unused terms of (RK.6) and of the conormal, and products above total order four, cost $O(\eta^5)$ by the exponential estimates. More explicitly $x^j e^{-10|y|}$ is integrable and square integrable for $0\le j\le9$, and the differentiated tests pair with bounded $L^2$ bulk, ray and side values by (OM.5) and the side assumption. Remainders in the side expansion therefore cost $o(\eta^4)$.

By (RK.5) and (RK.9), the polynomial of degree four obtained from the side expression has each coefficient zero. To identify its coefficient of order $k$, apply the identical bilinear Green calculation on the full strip for the formal solutions $V_j$ and $Z_j$, using only products of total order $k$. There are no end contributions by the stated growth and decay. The interior terms for the formal solutions cancel by (RK.7), while those for the adjoint reduce by (RK.9) to
$$
            \int H_* \sum_{j=0}^k x^j [N_j,V_{k-j,o}]
                             \,dy\,d\sigma .
$$
The boundary coefficient is the same since these formal fields have traces $f_j$. Thus the displayed integral is zero for every compact test $h$. The function paired with $H_*$ is the inversion of the left side of (RK.8) on $\Re w=1/6+k$. After removing this exponential weight its transform is rapidly decreasing. The polynomial $J_*(\partial_y)$ annihilates the function but has no multiplier zero on that line. Fourier uniqueness proves (RK.8) there, then meromorphically. All angular conclusions hold pointwise by smoothness. No absence of incoming homogeneous terms from the finite outer geometry was assumed.

## RK4. Earlier orders at a zero of the direction derivative

Define $R_j$ to be the determinant with $G$ of the carrier summand of $f_j$ alone, namely the second summand of (RK.2). We work at $\sigma=b_*$ whenever angular quantities are evaluated without an indicated angle. By the actual pointwise tensor inequality,
$$
          X,D^{[2]}\ge0,\qquad x^2 U^2\le X D^{[2]}.              \tag{RK.10}
$$
The second projected identity of nontrivial order, $k=2$ in (RK.8), gives exactly (RG.3) with $R=R_2$ and
$$
             R_2=x(3+\partial_y)(-\omega' X/6+\omega U).
                                                               \tag{RK.11}
$$
For clarity, $V_0$ has transform $A_w G\widehat F$ and $V_1$ the corresponding harmonic transform for $F^{[1]}$. The real meridian part of $L_2$ acting on $V_0$ factors through $G$. The $\mathcal L$ part after pairing gives $\omega'\widehat F+2\omega\partial_\sigma\widehat F$ at $z=w-2$, times the ordinary angular response to $-A_z$. This response is $-(A_z-A_w)/(w^2-z^2)$ with zero sides. Adding the side $P_2 F$ with its $x^2$ factor and the observation term with $N_2=P_2$ gives precisely the multiplier of OM4. The new ordinary $G F^{[2]}$ is parallel and the carrier contributes $A_w(\phi_o)\widehat R_2(w)$.

The test $z=-5$, $w=-3$ now gives $\int x^2 R_2\,dx=0$ at all angles. At the chosen zero this is $\omega'\int x^3 X\,dx/6=0$. Consequently $X=0$ there at every $x$. Also $X'=0$ there by nonnegativity, and $U=0$ by (RK.10). It follows that $R_2=R_2'=0$ at this angle. The order-two identity therefore gives $F=0$ at the angle, using that $(z-2)\omega' m(z)$ is not the zero meromorphic function. Differentiating once, the remaining multiplier of $\widehat{F'}$ is $(z-8)\omega'm(z)$, so $F'=0$ too.

Next use $k=3$ in (RK.8). At this angle the direct third-order contribution from $F$ vanishes. In detail the meridian term of $L_3$ is real and the angular part pairs through $\omega' F+2\omega F'=0$ in the corresponding transform. The third pressure term and the side from $P_3$ vanish by $F=0$. The contribution from $F^{[1]}$ is the ordinary second-order formula with $z=w-2$. By (RD.3)–(RD.4) the carrier contribution there is
$$
 R_3=-x(3+\partial_y)(\omega' X^{[1]}/6).
$$
Indeed the original third term proportional to $X$ is zero, and $\omega U^{[1]}=0$. At $w=-3$ the ordinary multiplier is zero. Thus $\int x^3 X^{[1]}\,dx=0$ here. Pointwise nonnegativity of the actual radial entry with $X=0$ gives $X^{[1]}\ge0$. We infer $X^{[1]}=0$ and $X^{[2]}\ge0$ at this angle. The generic third identity now gives $F^{[1]}=0$ at the same angle, again by the ordinary multiplier. All angular vanishings in this paragraph are identities in $x$, so also apply to their entire transformed functions.

## RK5. The three angular multipliers at order four

Use $k=4$, $w=-3$ in (RK.8). The relevant even shifts give
$$
      w=-3,\qquad v=w-2=-5,\qquad u=w-4=-7,\qquad
         A_w(\phi_o)=A_v(\phi_o)=A_u(\phi_o)=-1.                  \tag{RK.12}
$$
We show that the only possible contribution at the chosen angle is
$-\widehat R_4(-3)$. All ODE calculations refer to the meromorphic identities, with removable observations evaluated by their limits.

First the contributions from $V_1$ via $L_3$ and $N_3$ vanish identically there before evaluation, by $F^{[1]}=0$ and $\omega=0$ as in RK4. This avoids substituting $w-3=-6$ in a possibly singular interior profile. The observed $N_4$ term is zero by $F=0$, as are the corresponding fourth and third ordinary side contributions. The $L_4$ term from $V_0$ vanishes in the determinant because its meridian part factors through $G$ and the angular part through $\omega' F+2\omega F'=0$.

It remains to check $L_2$ acting on $V_2$ and the direct order-two terms involving that profile or $F^{[2]}$. From the ODE,
$$
   \widehat V_2(v,\phi)=
       A_v(\phi)\widehat f_2(v)
       -\frac{A_u(\phi)-A_v(\phi)}{v^2-u^2}\,
                            \mathcal L(G\widehat F(u))
       +K_{v,u}(\phi)G\widehat F(u),                             \tag{RK.13}
$$
where $K_{v,u}$ is the zero-side angular inverse at $v$ applied to the real meridian forcing $-\mathcal K(u) A_u$. Its coefficients are independent of $\sigma$. The determinant of $G$ with this whole expression vanishes at the chosen angle, at every $\phi$, by RK4. Thus the meridian part of $L_2$ gives zero. The angular part applied to the last term in (RK.13) pairs to zero by $\omega' F+2\omega F'=0$. Applied to either of the first two terms it gives angular sources proportional to $A_v$ or $A_u$, with all arclength derivatives included in the scalar coefficients. The observed zero-side inverse at $w$ applied to $A_\lambda$, $\lambda=u$ or $v$, is
$$
         \frac{A_\lambda(\phi_o)-A_w(\phi_o)}{w^2-\lambda^2}=0 .
$$
In particular no angular second derivative of $R_2$ or fourth derivative of the leading field is discarded on the assumption of smallness.

At the ray, (RK.13) reduces to $A_v(\phi_o)G\widehat F^{[2]}(v)$ by (RK.12) and RK4. Its pairing with $N_2$ cancels the ordinary side term $A_w(\phi_o)P_2\widehat F^{[2]}(v)$ paired with $G$, since $P_2=N_2$. The term $G F^{[4]}$ is parallel. There is no shift one to act on $V_3$. This proves
$$
                     \int x^2 R_4(x,b_*)\,dx=0 .                 \tag{RK.14}
$$

## RK6. Positivity with the physical mixed factor

At the chosen angle put
$$
     A(x)=X''(x,b_*)/2,\qquad B(x)=U'(x,b_*).
$$
These letters refer to profiles, with $A\ge0$, and the actual inequality (RK.10) gives
$$
                           x^2 B^2\le A D^{[2]}                   \tag{RK.15}
$$
by taking the limit after division by $(\sigma-b_*)^2$. In particular $B=0$ where $A=0$. Expand (RK.2) one more order **at the angle**. The surviving terms are
$$
    R_4(x,b_*)=x\omega'
       \left[-\tfrac16(3+\partial_y)X^{[2]}+
                             D^{[2]}-\tfrac{x^2}{6}B\right].
                                                               \tag{RK.16}
$$
For the radial divergence the lower radial entries $X,X^{[1]}$ vanish there and $\mu'_0=0$, $2G_1^2\mu_2=-\omega'/6$. The mixed radial term with $\mu_2'$ is multiplied by $U=0$ there. For the angular divergence the two terms inside the arclength derivative at this order are $\omega D^{[2]}$ and $-x^2\omega' U/6$. The latter comes from $rU\partial_r\mu$ with $\partial_r\mu=2r\mu_2+O(r^2)$. Their values vanish before differentiation, but their derivatives give the two last terms in (RK.16). The prefactor corrections involving $P_{(1)}$ multiply only a vanishing lower expression. This calculation uses $rU$, not $U$ alone, in the physical tensor.

There is a second independent moment. Use the earlier $k=2$ identity at $z=-7$. It gives $\int x^4 R_2\,dx=0$ at all angles. Differentiate twice in $\sigma$ and use (RK.11) and the zeros from RK4. The coefficient of $(\sigma-b_*)^2$ in $-\omega'X/6+\omega U$ is $\omega'(B-A/6)$. Radial integration by parts gives the nonzero factor $2-5=-3$, so
$$
                         \int x^5(B-A/6)\,dx=0 .                  \tag{RK.17}
$$
Combining (RK.14), (RK.16), (RK.17) and dividing by the nonzero $\omega'$ gives
$$
 \begin{split}
     0&=\int x^3\left[X^{[2]}/6+D^{[2]}-x^2 B/6\right]dx\\
      &=\int x^3\left[X^{[2]}/6+
                          D^{[2]}-x^2 B^2/A\right]dx
                 +\int x^5(B-A/6)^2/A\,dx .                      \tag{RK.18}
 \end{split}
$$
The quotients are set to zero where $A=0$. The integrals exist by (RK.15). The right side is nonnegative by (RK.15) and $X^{[2]}\ge0$. Thus $X^{[2]}=0$ and $B=A/6$ everywhere by continuity, and $D^{[2]}=x^2 A/36$ as well, using (RK.18) after the substitution. It follows that $R_2''(x,b_*)=0$ identically. Differentiate the ordinary second symbol twice. Since $F=F'=0$ there, the multiplier for $\widehat{F''}$ is $(z-14)\omega' m(z)$. Therefore $F''=0$. This proves (RK.3). If $F=\omega^2 f$, its second derivative at this angle is $2(\omega')^2 f$. Nonzero $f$ contradicts (RK.3). Failure of the asserted uniform lower bound would give a subsequence of exactly the forbidden kind, proving (RK.4).

This fourth-order obstruction tests a whole class of varying finite-scale responses after the leading angular diagonal is removed. It does not address families without the specified expansions or families whose leading ordinary and mixed profiles are flatter at the angular zeros.
