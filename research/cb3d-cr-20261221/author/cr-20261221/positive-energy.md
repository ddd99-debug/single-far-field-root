# A physical positive energy test after disappearance of the angular diagonal

## PE1. Claims and actual hypotheses

Continue on the initial MV2 sequence in the fixed reference charts of RC and RF. Keep the moving-graph bounds of MV4–5, fixed prescribed wave, $\eta=a^D$, $D>4$, and $0<t\le\eta^{B_*}$ for sufficiently large $B_*$. We now use
$$
          s=\eta^{7/8},\qquad \eta^{21/20}\le r\le\eta^{19/20}
                    \quad\text{on the input supports}.
$$
Use the notation of RC for the real phase coordinates with $G_1>0$, $p=p_1+i p_2$ on the buried graph (the weighted coordinate pressure), $H$ the graph factor, $\mu=p_2/p_1$. In this chapter $p$ in a harmonic exponent denotes that exponent separately. Let $w=\widetilde W/(t\eta)$ satisfy (OM.5) with actual effective side values
$$
    f_\eta=-h_0 p/(t\eta)+
             \frac{i\eta}{H p_1}\operatorname{div}
                                  (p_1^2 T\nabla\mu).             \tag{PE.1}
$$
Here $h_0$ is real, $T$ is smooth symmetric positive semidefinite with entries $X,rU,D_1$ as in (RC.2), and the functions are supported as above, with equal reflected data. As usual $w$ is the weighted even homogeneous solution in the reference tube. We use these estimates and limits:

1. On the entire reference cut $0<r<3s$ the change of the true weighted total is $t\eta w_o$ up to $o(t\eta^{12})$ in physical $L^2$. The change has derivatives through order two bounded by $O(t\eta^{-C})$ on a fixed interior subcone for $\eta^4<r<3s$, and the old total has bounds $O(\eta^{-C})$ there. The initial comparison of the old weighted value and normal derivative with $0,\partial_n\widetilde Z$ on this latter interval costs $o(t\eta^{15})$. The fixed powers in these derivative bounds are taken before choosing $B_*$. Use a sufficiently small power ball of exposed heights, as in RF5.
2. On the input supports the pressure has the actual comparison expansion of (RD.2) continued through degree five with $O(r^6)$ errors, obtained as in RC1 by the common Taylor series with the true exterior. Require
$$
 \int r^6 |f_\eta|\,dr\,d\sigma=o(\eta^6),\qquad
 \int r^5 f_\eta\,dr=o(\eta^6)
                       \quad\text{weakly in }\sigma .            \tag{PE.2}
$$
The last assertion means against each fixed smooth test. In particular it holds if the inputs of (OM.2) converge with the indicated power weights and $\widehat F(-6)=0$ for the limiting ordinary profile.
3. On each compact interval in $0<x=r/\eta<\infty$, take $X,U,D_1$ bounded and converging uniformly to smooth profiles $X_0,U_0,D_0$. Let
$$
 R=x\left[(3+x\partial_x)(-\omega' X_0/6+\omega U_0)
                            +\partial_\sigma(\omega D_0)\right]  \tag{PE.3}
$$
be nonzero. There is **no** requirement that $D_0$ be nonzero. The limiting profiles need not satisfy a uniform relative bound on $U_0$.

**Theorem PE.** Every such physical sequence satisfies, uniformly over all sufficiently small admissible exposed heights at each member,
$$
                   \Phi_{\rm new}(h)\ge c\,t^2\eta^{14}s^5       \tag{PE.4}
$$
for all sufficiently late members. In particular cancellation of the entire leading symbol, of the flux in (RF.2), and of arbitrarily many low powers at both radial ends does not suffice to escape a power lower bound in this regime. One can use (PE.4) with the finite realizations in GH having **both limiting diagonals zero**.

The proof uses a piecewise regular complex test on the actual sectors. Its buried conormal selects the nonnegative energy of the phase ratio, cancelling **every ordinary real height** there. Its jump on the cut can be tested using only the transverse part of the trace. A regular degree-six moment and the resonant return control the radial terms which would otherwise have no determined sign.

## PE2. Small measured loss controls two outer flux coefficients

Suppose along a subsequence $\sqrt{\Phi_{\rm new}(h)}=o(t\eta^7 s^{5/2})$. Use the reference coordinate $dr\,d\sigma$ on the ray, uniformly equivalent to physical area on all the graphs. On $\eta^4<r<2s$ we claim
$$
             \|\Im(\overline{d_*} w_o)\|_{L^2(dr\,d\sigma)}
                                     =o(\eta^6 s^{5/2}).         \tag{PE.5}
$$
Here $d_*=-\partial_n\widetilde Z/r$ as in RF4. Indeed the new true total on the moved cut is $o(t\eta^7 s^{5/2})$ in $L^2$ by (MV.8), including the bounded smooth conjugation. Apply the normal minimization of RF5 throughout the indicated band, using $r\ge\eta^4$ and the lower bound $|d_*|\ge c$. It costs only fixed polynomial factors, with the curvature of half the weighted squared modulus bounded below by $c\eta^8$ on a sufficiently small polynomial normal interval. The derivative bound, then $B_*$ sufficiently large, ensure the pointwise minimum lies inside and its imaginary projection differs from that at zero by $O(t^2\eta^{-C'})$ plus the initial comparison errors. We use the derivative estimates on a slightly enlarged subcone, available at each of these radii. Integrate and use PE1, dividing by $t\eta$. This proves (PE.5) with no pointwise smallness assumption on the measured loss.

Use RF2 with $\lambda_0=47/50,\ \lambda_1=23/25$ and any fixed $\beta_0,\beta_1$ as there with $\beta_1<7/8$. The proof requires only strict separation of the powers and absence of data on this interval, so applies verbatim. Keep a finite high precision as in RF3. Take the even regular degree-six test starting with $r^6\sin(6\phi)\psi$, $\psi$ any smooth complex function, simply the displayed expression in the flattened chart. It is zero on the sides. Its multiplied residual costs $O(r^8)$ by (RF.4), its wall conormal with measure is $-6r^5\psi+O(r^7)$. Hence the full **complex** radial flux on $s<r<2s$ is $o(\eta^6)$, using (PE.2), $s^8=o(\eta^6)$ and (OM.5). In extracting the constant coefficient as in RF3, all modes other than $p=-6$ have zero contribution or $p\le-10$ and cost $O(\eta^{10\lambda_1})$. The factor for $p=-6$ is $12\int_0^\alpha\sin^2(6\phi)d\phi\ne0$. We conclude
$$
              s^6 c_{-6}=o(\eta^6)
                    \quad\text{against all smooth tests}.        \tag{PE.6}
$$
The fixed coefficients used below through the required finite shifts can be taken independent of the member, using the same initial comparison patch. Equivalently the argument gives (PE.6) for uniformly smooth families of tests when (PE.2) has that uniformity, as it does for convergent weighted profiles with the stated moment zero.

Now extract exponent $2$ at the cut as in RF4. By (PE.5) its imaginary projected size in the $dy\,d\sigma$ tests is $o(\eta^6s^2)$. The terms with $p\le-10$ cost $O(s^2\eta^{10\lambda_1})$, those with $p=-6$ cost $o(s^2\eta^6)$ by (PE.6), using the normalization with log variable $y$. By (RF.9) it follows that
$$
                 s^2\Im(\bar G c_{-2})=o(\eta^6)
                           \quad\text{against smooth tests}.     \tag{PE.7}
$$
In particular we used the actual fourth-shift observation rather than assuming a small degree-two radial flux from vanishing of its leading rescaled limit.

## PE3. A continuous piecewise test

We construct $z$ in the three sectors (the room, the exterior, the reflected room) up to $r=2s$, even by reflection. Use polynomials through degree six, with remainders as specified below. Derivatives in this construction are in the weighted equation, and **conormal densities** mean conormals times the area factors relative to $dr\,d\sigma$ in the chart. On the buried side the conormal of a field vanishing there is $-H\partial_u z$, by the graph formula. On the observed ray the jump is the sum of the outward conormal densities of the adjoining sectors. We will achieve:

* zero trace on the buried sides, with conormal density $-2H\bar p\mu+O(r^6)$ on the input supports;
* continuity at the cuts, with derivative jump a real multiple of $\overline{d_*}$ through order five up to $O(r^6)$, the real multiplier bounded by $Cr$;
* a multiplied equation residual $O(r^7)$ on each sector.

All coefficients have bounded fixed derivatives with the usual powers after radial differentiation. Only the first four shifts above degree two are used. We give the details since one cannot simply use different multiples of an analytic solution on three sectors without checking the jumps.

Use raw polar coordinates $\widehat r,\varphi$ as in RF4 for the following finite polynomials. A common degree-two start $\widehat r^2\sin(2\varphi) C$ has a polynomial completion through degree six vanishing to this order on all the signed arms. In fact use RH2 with $p=2$, $\Delta_2=0$. The degree-four and degree-five symmetric polynomials are as in RF3 and RD2. At degree six the nonresonant inversions are homogeneous polynomials and the freely added sine does not affect the traces. Vanishing through this order on the negative arms gives the same on the positive ones by substitution of the common Taylor graph. For precision the formula for the fifth degree of this test divided by two has coefficients $C_0=B_4 C$, $C_2=-10 C_0$, $C_1=\mathcal B_3 C$ in the order of RD2, where
$$
                  \mathcal B_3=\frac{-\sqrt2}{12b}
                                       (\mathcal L-1)+5B_4 .
$$
This follows by equating $\Delta_{u,v}$ at degree three and the boundary at degree five. In particular the inward coordinate derivative at the buried graph divided by $2r$ and the derivative from the room into the exterior on the positive graph divided by $-2r$ are respectively
$$
      D_\pm(C)= C-r^2\mathcal L C/12
                              \ \pm r^3\mathcal B_3 C+O(r^4),      \tag{PE.8}
$$
with plus for the buried derivative. Indeed the quartic sine term contributes $-r^2\mathcal L C/12$ after normalization and the cosine has no contribution there. Up to these displayed orders the surface density and normal factors do not affect the formulas since the slopes start at order two. The initial $p/r$ and $d_*$ have the same expansions for $C=G$.

Take $\zeta=\mu_0=G_2/G_1$, $C=\bar G\zeta$, and use the preceding polynomial with coefficient $C$ in the room and $2C$ in the exterior. In the room add a degree-four term $\widehat r^4 b_4\sin(4\varphi)$ and its degree-six correction
$$
 \widehat r^6\left[-\sin(4\varphi)\mathcal L b_4/20+
                                     4B_3 b_4\cos(6\varphi)\right].
$$
This solves through degree six, since $36-16=20$. At the first and second rays the displaced angles from $0,\pi/2$ are respectively $-B_3\widehat r^2+O(\widehat r^3)$ and $+B_3\widehat r^2+O(\widehat r^3)$, so it has zero trace through degree six at both. No analogous addition in the exterior is required.

Normalize both the buried conormal and the jump by dividing by $-2r$. Before adding terms of degrees five and six besides those just specified, the normalized values are
$$
      D_+(C)+2r^2 b_4+O(r^4),\qquad
                  -D_-(C)-2r^2 b_4+O(r^4).                      \tag{PE.9}
$$
The minus in the second comes from the factor two in the exterior and the opposite outward directions. Choose the complex $b_4$ so that the first agrees through order two with $H(\bar p/r)\mu$. This is possible since the order-zero values agree and order one is absent. The second is then a real multiple of $\overline{d_*}$ through order two. Indeed in (PE.8) the second-order coefficients of the two $D$'s coincide, the required complex directions of the normalized data also agree to that order, and the extra scalar factors at that order are real.

At degree five add $\widehat r^5 b_5\sin(5\varphi)$ in the room and $\widehat r^5 b_5\cos(5(\varphi-3\pi/4))/\cos(5\pi/4)$ in the exterior. These additions are harmonic, agree on the cut through degree six and vanish at the buried side through that order. Their contributions at order three in (PE.9) are **both** $5b_5/2$. In fact at the cut the room derivative of this addition vanishes to leading order and the exterior outward angular derivative is $-5 b_5$ after removal of the radial factor. Choose $b_5$ to make the first datum exact through order three. The second is a real multiple of $\overline{d_*}$ through the same order, since its third-order coefficient before the addition equals the first one by the opposite signs in (PE.8) and the minus in (PE.9). For the desired data the two third-order coefficients agree modulo $\bar G$ times real functions, since the normalized jump starts at $-C$ and the two physical pressure directions have opposite third coefficients. There is no cross term with a linear coefficient.

Finally add $\widehat r^6\sin(6\varphi)$ with independent coefficients in the room and exterior, reflecting the room as always. The exterior sine is even about $3\pi/4$. These terms have zero traces at the order in question, and their contributions to the fourth normalized coefficients are $3e_Q$ and $3(e_Q-e_E)$ respectively. This permits exact selection of the first datum and the required alignment of the second. In all these operations the pressure coefficients are the actual common jets, including the common fifth derivative order of the weighted fields' conormals, without requiring an arbitrary continuation away from the ray.

Pull the resulting polynomials to the flattened chart and truncate there through degree six. Then the traces agree **exactly** on each cut and vanish exactly on the sides by coefficient equality. The new conormal errors are $O(r^6)$ and the multiplied equation error is $O(r^7)$ by the finite polynomial calculation. This proves all the properties of the piecewise test.

## PE4. Green's formula and positivity

Integrate as in RF3 to the intermediate annulus. Terms at the two cuts from $z$ times a jump in the conormal of $w$ are absent because $w$ solves the equation there and $z$ is continuous. The residual and cut jump errors cost $O(s^7)=o(\eta^6)$ by (OM.5) and its transverse trace, using $dr=r\,d\log r$. In the imaginary part the parallel jump of size $O(r)$ pairs to $o(\eta^6)$ by (PE.5), with the portion below $\eta^4$ costing $O(\eta^8)$ by the same trace bound. The buried approximation error costs $o(\eta^6)$ by (PE.2).

Use a smooth radial average that extracts the constant term of the outer flux as in RF3. Although $z$ is now piecewise, its angular integrations on the sectors are bounded in precisely the RF2 norms. It has no logarithms. The term of degree $-2$ in $w$ contributes in the imaginary part only by a constant times the pairing of (PE.7) with $\zeta$, since the starts of the test are $\bar G\zeta$ and $2\bar G\zeta$. At degree $-6$ use (PE.6), also for all lower-shift corrections of that branch. The finitely many more negative contributing degrees cost $O(\eta^{10\lambda_1})$. All nonconstant terms are killed by the average. Thus the imaginary radial contribution is $o(\eta^6)$. The two reflected sides have equal contributions. Their common imaginary integral, to the stated accuracy, is exactly
$$
    \Im\int (-2 H\bar p\mu)\, f_\eta\,dr\,d\sigma
       =-2\eta\int\mu\,\operatorname{div}(p_1^2 T\nabla\mu)
       =2\eta\int p_1^2\,(\nabla\mu)^t T\nabla\mu .               \tag{PE.10}
$$
Here the ordinary height in (PE.1) drops out identically and the integrated data are compactly supported inside the coordinate band of $p_1>0$. In particular the last quantity is $o(\eta^6)$.

On every compact scaled interval $x\in[c_0,c_1]$ the pressure obeys $p_1\asymp\eta$ and
$$
        \mu_r=2r\mu_2+O(r^2),\qquad
        \mu_\sigma=\mu_0'+O(r^2),\qquad
       2G_1^2\mu_2=-\omega'/6,\quad G_1^2\mu_0'=\omega .
$$
Thus $\int(\nabla\mu)^t T\nabla\mu\,dx\,d\sigma=o(\eta^2)$ on that interval. By taking the limit, $D_0(\mu_0')^2=0$ everywhere, hence $D_0=0$ by density and continuity. Cauchy–Schwarz for the positive matrix gives
$$
    \|X\mu_r+rU\mu_\sigma\|_{L^2(dx\,d\sigma)}^2
          \le \sup X\int(\nabla\mu)^t T\nabla\mu\,dx\,d\sigma
          =o(\eta^2).
$$
Divide the expression inside the norm by $r$ and take the limit. This forces $-\omega'X_0/6+\omega U_0=0$ everywhere. Both terms in (PE.3) vanish, a contradiction. This proves (PE.4) by the subsequence test.

## PE5. Consequence for the growing moment restoration

In GH the ruling moment $\widehat F(-6)$ vanishes even before the truncation limit for late indices, as an odd strip root $-2(2l+1)/3$. For (PE.2) this eliminates the leading part of $\int r^5 f_\eta\,dr$ after division by $\eta^6$ using (OM.2). The higher terms are negligible by the diagonal choice, and the absolute bound follows the same way with one more power of $r$. Use (RC.4) at a power greater than 12 with the same prescription and larger exponents if necessary. Its local wall terms are absent on the reference ray and a fixed smaller subcone. The exterior trace and interior estimates give the hypotheses in PE1, since the smallest test radius is only $\eta^4$ and all comparison costs are polynomial there. Make these choices and the support inclusion of PE1 at each fixed truncation before selecting the diagonal, using the uniform weighted input bounds just as in RF5. The nonzero limit (PE.3) is the GH mixed input even though $X_0=D_0=0$. This proves the asserted physical application. The original input moments can be retained on this smaller diagonal. This argument only charges a fixed power, not a uniform lower bound as $t,\eta$ tend to zero. If the moment at $-6$ is released, its complex outer pairing in PE4 must be accounted for.
