# The unused logarithmic moment on the buried arm alone

## LM1. A fixed-envelope derivative

Use the notation of F1 and K1–K4 for the actual U room. In the chamber $p=-u,\ q=a$ in the scaled coordinates, with polar variables $r,\varphi$ from the $p$ axis towards the $q$ axis. The equation is
$$
   \Delta_{p,q}W+[b^2+(1+(q-p)/\sqrt2)^{-2}
                     (\partial_\theta^2+1/4)]W=0 .
$$
The two walls near the vertex are $q=h(-p,\theta)$ (buried) and $p=-h(q,\theta)$ (exposed), with the fixed first six coefficients of F. In particular their common cubic and quintic coefficients are $-1/4,-b^2/120$. The chamber uses the true normalized real mode pair and $y_m=y_m^Q$ is its free coefficient as in K1, in the notation identifying pairs with one complex coordinate. The superscript $E$ designates the actual fixed exterior calculation. Use a log-free exterior at all orders, as in U. It suffices to hold the exterior geometry fixed. The pressure rows to impose are now simply
$$
                   y_m-y_m^E=0,\qquad m=2,4,6,\ldots              \tag{LM.1}
$$
since the exterior obstruction equations are already solved. In particular $y_m^E=0$ at multiples of four. All corrections in these chapters are on the **buried** side including the retuning. The inequalities on $c=y_2^E$, $\omega=\Im(\bar c c')$ used below are those of W2 and L3, namely $|c|$ and $|\omega/\sin\theta|$ bounded below. Graphs and pairs are $J$-even. A derivative or step uses the same real frequency and the entire even doublet of U, with the odd gap untouched.

Let $F(s,\theta)=\dot h(-s,\theta)$, $s>0$, supported on $\delta<s<2\delta$, with **zero** positive variation. Thus $P=U=F/2$ in (K.6); $F$ here is a graph speed. Use the ordinary real moments $V_i=\int s^{-i}F\,ds$ and the additional real ones
$$
                             D_i=\int s^{-i}\log s\,F\,ds .
$$
The remaining log powers through the required finite order will be zero. Use any needed moment table of K2 with the indicated nonzero entries. The same construction works with nonzero $D_i$: after scaling, prescribe the moments for the powers of $\log t$ by the triangular inverse of the binomial change $\log s=\log\delta+\log t$. At index $i$ the profile costs $O(\delta^{i-1}(1+|\log\delta|)^C)$ times the amplitude. There are no changes of graph jets at zero.

**Theorem LM.** For every even $m\ge8$ the principal variation of the $m$th row of (LM.1), using (L.1) as in K–L, is onto the full pair of smooth even functions **while fixing all preceding rows**. Only the indices $D_{m-6},V_{m-2},V_{m-3},V_m$ are needed. The inverse is real linear with a finite angular derivative cost at each fixed grade, including on small closed complex strips with the stated nonvanishing margins. This is a principal variation with the *actual* errors of (K.5), not a zero-error assertion for the nonlinear variation. A second fact needed below is that the principal responses of these directions below $m$ vanish even **before** (L.1) provided $V_{m-2}$ is chosen as specified below.

## LM2. The singular coefficient at relative order four

Take the singular test of K3 starting with $r^{-m}\sin(m\varphi)\psi(\theta)$. For $m\ge8$ its first possible logarithm is at relative order four. Its log coefficient there is
$$
          L_m r^{4-m}\sin((m-4)\varphi)\psi,\qquad
       L_m=\frac{4}{\pi}\frac{b^2 m(m+2)(m-6)}
                                {120(m-1)(m-3)} .                 \tag{LM.2}
$$
Also $L_6=0$. We give the sign calculation, since the corresponding *regular* exterior coefficient alone does not justify this formula.

Temporarily use degree $\lambda=-m$ with initial angular function $\sin(\lambda\varphi)$, hence the negative of the desired test. Put $k_3=-1/4,k_5=-b^2/120$, $Y=\partial_\theta^2+1/4$ and $L_0=b^2+Y$. The relative first term is absent. At relative two the angular expression is
$$
      -\frac{\sin(\lambda\varphi)}{4(\lambda+1)}L_0\psi
         -\lambda k_3\cos((\lambda+2)\varphi)\psi .
$$
It cancels both traces and uses no free sine. The relative third problem is nonresonant. It has no effect at relative order four. At this order the residual in the first trace after particular inversion equals
$$
 \lambda\left[
      k_5\psi-\frac{k_3 L_0\psi}{2(\lambda+1)(\lambda+3)}
             -\frac{Y\psi}{8(\lambda+1)(\lambda+3)}
         \right]
    =-\frac{b^2\lambda(\lambda-2)(\lambda+6)}
                  {120(\lambda+1)(\lambda+3)}\psi .              \tag{LM.3}
$$
In detail, use the transverse ray variable $p$. The first two degrees give $\lambda k_5\psi-\lambda k_3 L_0\psi/[4(\lambda+1)]$. The cosine from inverting the lower operator on the relative second term gives $\lambda k_3 L_0\psi/[4(\lambda+3)]$. The quadratic part of the lower operator is $3(1-\sin2\varphi)Y/2$ times $r^2$. Its contribution on the ray is
$$
         \frac34\left[\frac1{12(\lambda+1)}-
                        \frac1{4(\lambda+3)}\right]Y\psi
$$
from cosines at $\lambda-2,\lambda+2$. The other terms have zero trace. All the indicated divisors are nonzero also for $\lambda=-6$. If $d$ denotes (LM.3), the opposite residual is $-d\cos((\lambda+4)\pi/2)$ by the relative even parity. Add the harmonic correction with suppressed radial factor $r^{\lambda+4}$,
$$
    -d\cos((\lambda+4)\varphi)
      +\frac{4d}{\pi}\{\log r\sin((\lambda+4)\varphi)
                              +\varphi\cos((\lambda+4)\varphi)\}.
$$
Its traces cancel the two residuals. A free sine can restore the parity convention. Negating the whole expression for the desired leading sign gives (LM.2). In particular the logarithm starts in a definite real scalar multiple of a lower singular test.

The test corrections can be chosen to have exchange parity $\tau_m(-1)^j$ at relative order $j\le6$, $\tau_m=(-1)^{m/2+1}$. Indeed $p\leftrightarrow q$ changes the sign of $q-p$. The two arm coefficients of degree $i$ differ by $(-1)^{i+1}$, and Taylor substitution of each has relative degree $i-1$. Thus the right sides and endpoint traces in each angular problem have the claimed parity, and we may project onto it. At relative five there is no log term since relative one vanishes in the equation and graph corrections. At relative six the log terms are exactly $L_m$ times the relative-two correction of the singular test of order $m-4$, in this parity convention. The log forcing and log traces are obtained by passing the relative-four log through the relative-two equation and graph displacement. The null sine at order $m-6$ has the **opposite** parity, and the forced problem has no kernel in the indicated parity. In particular no squared logarithm is needed at that order. These claims use only negative degrees through $6-m\le-2$.

## LM3. Two transport exponents on one face

Denote the operators of (L.3) at index $m$ by $M_j^m$. The increasing derivatives on the buried ray give the signed terms $-(-1)^j M_j^m(V_{m-j})$ in $(m\pi/2)\dot y_m$ after (L.1), as in (L.2). We need their log analogues at relative four and six. At relative four only the singular test logarithm contributes, by ordinary regular polynomials through six. The result at index $m$ is
$$
                     -L_m\, 2(m-4)y_2 D_{m-4} .                  \tag{LM.4}
$$
This holds before (L.1). At relative six, after (L.1), the regular solution has no log through degree eight. Indeed $d_Q=0$ makes the chamber recurrence through that order the negated reflection of the exterior recurrence, permitting its own sixth free harmonic: that harmonic with cubic graph corrections is compatible at degree eight by the relative-two calculation for a regular degree six. A free eighth harmonic does not affect compatibility. By LM2 the retained log term at relative six gives
$$
                       - L_m M_2^{m-4}(D_{m-6}).                 \tag{LM.5}
$$
The order-two expression also holds for $m-4=4$ by the singular correction of LM2 and regular degree-four term with $d_Q=0$, which give (L.3) directly. Differentiating a log factor itself gives no log, as does the correction in replacing $\log r$ by $\log s$. The log coefficient uses exactly the derivative product of the log coefficients of the test with the regular field, including the metric factors. A regular degree-eight log for $d_Q\ne0$ must be kept before (L.1), but its contribution at the top grade is proportional to this low discrepancy.

Set $D=D_{m-6}$ and
$$
                 V_{m-2}=-\frac{m-6}{m-2} L_{m-2}D .            \tag{LM.6}
$$
In degree $m-2$ this cancels (LM.4) with the parallel leading ordinary moment. $V_{m-3}$ does not enter that row by the missing relative one. All lower rows are untouched: the first log of a test is at least four relative powers down and that of a regular field at least six. For the small tests, the singularity $-2$ has no relative-two resonance at zero because the angular Dirichlet operator there is invertible, and the relative-two calculation for $-4$ is compatible. Thus no lower cylinder term changes in the principal map. These cancellations do not require (L.1).

In the top equation the principal terms after (L.1) are
$$
   -M_0^m(V_m)+ M_3^m(V_{m-3})-M_2^m(V_{m-2})
                                   - L_m M_2^{m-4}(D).          \tag{LM.7}
$$
Project by $\Im(\bar c\,\cdot)$. The parallel term disappears and $M_3^{m,\perp}=-\sqrt2 M_2^{m,\perp}$. By (L.3) and (LM.6), changing variables by an invertible scalar triangular matrix on $(V_{m-3},D)$ gives
$$
      \mathcal L_{\gamma_m} Z_1+\mathcal L_{\gamma_{m-4}} Z_2,\qquad
      \mathcal L_\gamma Z=\omega Z'-\gamma\omega'Z,
              \quad\gamma_k=(k-4)/6 .
$$
Here $L_m\ne0$ for every $m\ge8$. The difference of exponents is $2/3$, so a further constant invertible change gives
$$
                            \omega X'+\omega' Y .                \tag{LM.8}
$$
Given an even right side $f$, interpolate $Y=a+b_1\cos\theta$ so $\omega'Y=f$ at $0,\pi$. Both simple zeros have nonzero derivative. Then $(f-\omega'Y)/\omega$ is smooth odd periodic and has an even periodic primitive $X$. The same formula on a sufficiently small closed complex strip gives bounded estimates through any fixed derivative count using finitely many additional derivatives, by simple division and integration on bounded paths. The prescription is linear, and the remaining parallel component is solved by $V_m$ since $|c|>0$. Thus no high-grade scalar compatibility remains to be supplied by the exposed arm.

## LM4. A single pulsed high row

For $m\ge16$ even let $\mathcal P_\epsilon$ realize the four labels of LM, supported in $\epsilon<s<2\epsilon$, with (LM.6) imposed. Write $\mathfrak b$ for a smooth background, including the frame, $V$ for the three independent amplitudes. Let $\mathcal F_m^I$ denote (LM.1) through degree $m$ on the **retuned actual** doublet. On a sufficiently regular bounded neighborhood as in N3,
$$
  \mathcal F_m^I(\mathfrak b+\mathcal P_\epsilon V)
       =\mathcal F_m^I(\mathfrak b)+(0,\dots,0,\mathcal B_m(\mathfrak b)V)
                                         +O(\epsilon^{1/3}).      \tag{LM.9}
$$
Here $\mathcal B_m$ is the actual top K3 principal expression **before** (L.1), including the factor $2/(m\pi)$, with log moments as above. The estimate is in any fixed output order on choosing sufficiently high finite input orders. It applies as well in translated angular norms as in AS2–3, for strip widths with the stated margins. For small complex perturbations of the two real components use complexification, with $c,\omega$ in the inverse taken from the fixed exterior.

Indeed the smallest radial index is now $m-6$. The energy bound in the strong version (K.7) uses $\epsilon^{m-8}$ times fixed logs instead of $\epsilon^{m-7}$. The nonzero log moments only change the explicit finite part in the arm integral. The remainder and bulk bounds of K3 still give $O(\epsilon^{1/3})$ at first order. For nonlinear terms repeat N3 with the complex scalar disk
$$
             |z|\le c_1\epsilon^{8-m}(1+|\log\epsilon|)^{-C}.
$$
The annular displacement and scaled derivatives are small there as in N3. Its unscaled first derivative is bounded by a small constant. The background local energy in norm on the enlarged annulus is $O(\epsilon^2)$ and the same bound for the increment follows from the form, bordered inverse and retuning estimates. Angular derivatives satisfy the same bounds on nested charts. Extraction therefore gives $C\epsilon^{2-l}(1+|\log\epsilon|)^C$ for the actual coefficient of degree $l\le m$ on this disk. Cauchy bounds at parameter one charge the nonlinear part by
$$
                 C\epsilon^{2m-14-l}(1+|\log\epsilon|)^C
                  \le C\epsilon^{m-14}(1+|\log\epsilon|)^C .
$$
The coefficient extraction and energy estimates use only ellipticity and upper coefficient bounds as in K4, also for the translated problems where the annular shape and its fixed angular derivatives obey the same smallness estimates. In (LM.1) no nonlinear exterior test is formed from the upper rows. The lower principal changes vanish by LM3. This proves (LM.9).

The estimate makes no assertion of good dependence on $m$. In particular (LM.9) alone does not pay for controlling the residual in the open face.
