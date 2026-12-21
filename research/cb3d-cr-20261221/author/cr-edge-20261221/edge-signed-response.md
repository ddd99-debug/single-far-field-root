# Entire radial profiles realizing the two-sided table to high precision

## SR1. A finite linear problem on the real axis

Use ST–SK. Write $N=|n|$ for an input frequency, initially large, and fix a positive constant $A_*$, however small. The profiles below are entire functions of the **scaled signed** argument $t=N\xi$, of exponential type at most $A_*$. We prove that their response can replace that of the compact table to any fixed inverse power of $N$, in the actual two quadrants together. Fix the radial exponent $D>1$ in $\delta=N^{-D}$ for the compact table. All powers below can depend on $D,m$.

Use the real vector space of functions
$$
           H(t)=\int_{-A_*}^{A_*} e^{i\lambda t}v(\lambda)\,d\lambda,
        \qquad v\in C^\infty_c((-A_*,A_*)),\
                         v(-\lambda)=\overline{v(\lambda)} .      \tag{SR.1}
$$
They are rapidly decreasing on the real axis with all derivatives, by integration by parts. Consider a finite list of functionals consisting of jets at zero through an integer $L_0\ge m+4$ and integrals
$$
  \int_0^\infty
     [H(\pm t)-\mathcal J_{L_0}H(\pm t)]\,
        t^v(\log t)^p\, (t\partial_t)^a D_j(t)\,dt ,             \tag{SR.2}
$$
where $\mathcal J_{L_0}$ denotes the Taylor polynomial at zero, $v\ge1$ and $p,a\ge0$ are integers, and the $D_j$ are from (SK.6), for either side, both quadrants, all required degrees and both signs. Take real and imaginary parts where needed. Each integral converges by SK1. The image on (SR.1) is the **whole** image of the list on real compactly supported smooth functions. Indeed an annihilating real combination gives a distribution whose value on $e^{i\lambda t}$ is holomorphic on some strip about the real axis. Use the subtractions at zero and exponential decay at infinity to see this directly under the integral. Vanishing on (SR.1) implies that this holomorphic function is zero on $(-A_*,A_*)$ by complexification and arbitrary compactly supported test inputs there. It is then zero on the entire real axis. Fourier inversion on a smooth compactly supported input proves the claim: the exchanges are justified by the Taylor remainder estimate at zero, which costs at most a fixed power of $1+|\lambda|$ for real frequencies, and the exponential bounds at infinity. Conversely cutting off at increasing radii shows the image on (SR.1) belongs to that same finite-dimensional image. Fix a right inverse on the image using a finite basis of (SR.1). No lower bound for $A_*$ enters this surjectivity argument. Its constants can depend on $A_*$ and the list.

For the scaled profile $\psi_\delta(t/N)$ of any one compact label in ST3 choose $H_N$ in this fixed finite span with exactly the same list values. Its expansion coefficients in that span are bounded by
$$
                     C N^{B},                                    \tag{SR.3}
$$
where the exponent $B$ can be chosen depending on $D,m$ alone, **before** specifying how many tests, how many Taylor corrections in the arguments or how high an accuracy to use. To verify this, near zero, up to $t=cN\delta$, the compact template equals its fixed polynomial with the variable divided by $N$. The jets at zero are bounded and the difference inside (SR.2) vanishes there. On $cN\delta\le t\le1$ use (ST.4) and the worst allowed singular power $t^{-m-1}$, with any finite log powers, for all the derivatives $(t\partial_t)^a D_j$. The log powers cost at most an additional $C N$, with the constant allowed to depend on the final list. On $t\ge1$ use the exponential bounds. Thus $B=D+(D-1)(m+2)+4$ suffices after enlarging constants. This explains the order of choices. The very large constants of the finite right inverse need not be uniform over different grades.

## SR2. Comparison at a high input frequency

Let $\chi_c$ be a compact radial cutoff equal to one on a smaller common collar and supported entirely in the core. For any fixed integers $r_*,p_*>0$ we can arrange
$$
 \sum_k (1+|k|)^{r_*} e^{\kappa|k|}
  \left|\widehat{D\mathcal F_m
       [e^{in\theta}(\chi_c H_N(N\,\cdot)-\psi_\delta)]}(k)\right|
                \le C N^{-p_*}e^{\kappa|n|}.                    \tag{SR.4}
$$
The derivative here uses the chart (ST.1), the retuning and zero basis velocity. The list determining $H_N$ will be fixed independent of $N$ and of the current background in the stated neighborhoods.

First consider the individual free variations $\dot y_\mu$ for the difference of these two compactly supported changes. The coarse estimate (ST.7) applies separately to each such extraction by its proof. The profile norm there has at most a fixed polynomial cost $N^{B'}$ from (ST.4) and (SR.3), with exponent independent of the final accuracy. For
$$
                             |k-n|>\sqrt N
$$
we can therefore sum with any prescribed fixed number of polynomial weights and obtain any prescribed fixed inverse power by choosing the separation exponent of (ST.7) large enough. For detail, $1+|k|\le (1+N)(1+|k-n|)$, and summing $(1+|k-n|)^{-a+r}$ outside this range has cost $C_{a,r} N^{(1-a+r)/2}$ for $a>r+1$.

In the remaining band $K=|k|\asymp N$, use the test of SK. On the translation line $\Im\lambda=-\kappa\,\mathrm{sgn}(k)$ the field variation in (SK.5) costs at most $C N^{B''}e^{\kappa|n|}$ in local $L^2$, with $B''$ independent of the desired accuracy. Indeed the pulled-back energy derivative needs only the first derivative of the motion and the Eulerian correction uses the gradient of the baseline. Real retuning is bounded by the same polynomial. This also follows directly from the shifted bordered system. Thus by taking $J$ large the bulk term is smaller than any prescribed inverse power, times this angular factor. Choose the order $L$ in (SK.7) likewise. In the remaining integrals of (SK.6) one may omit the cutoff on $H_N$ with a rapidly small error by the exponential decay of the kernel, since $K\asymp N$. The change $t=Nx$ reduces them to linear combinations of the integrals of the difference
$$
                         H_N(\pm t)-\psi_\delta(\pm t/N)
$$
against $t^v(\log t)^p D_j(\alpha t)$ with $\alpha=K/N$. The outer powers of $K,N$ cost at most $C N^{m+1}$ allowing for all fixed powers of $\log N$. The signs cover the two rays independently. The difference has zero Taylor coefficients through $L_0$. Expand $D_j(\alpha t)$ in $\log\alpha$ at zero. Its coefficients are precisely the scaled derivatives in (SR.2). Match the corresponding finite list, including all logarithms from $\log x=\log t-\log N$. Every retained integral of the difference is then **zero**.

If the first omitted order is $P$, the remainder integral costs at most
$$
                         C_P N^{-P/2} N^B .                       \tag{SR.5}
$$
Indeed $|\log\alpha|\le C N^{-1/2}$. The scaled kernel derivatives for $1/2\le\alpha\le2$ obey the same bounds at zero and infinity. Subtract the common Taylor polynomial on each input separately. For the compact input the proof of (SR.3) applies with these bounds. For $H_N$ use its fixed finite basis with coefficients (SR.3), including the ordinary Taylor remainder near zero. This proves (SR.5) and allows $P$ to be chosen after the needed accuracy. The shifted angular coefficients in front are bounded with the input factor at most $e^{\kappa |n|}$.

Finally use the lower responses in SK2 inductively, starting at degree two. More explicitly, prescribe a large target inverse exponent for the individual coefficients at the largest degree. Prescribe a still larger exponent at every preceding even degree, increasing it by more than the total fixed differential order, powers of $K$, polynomial weights and a mode-count allowance in SK2. All these losses are fixed by $m$. Use $J,L,P$ sufficient for the largest of these finitely many requirements, and the union of the corresponding lists in SR1. At each degree the already obtained lower bound on the *rate of decay* in the weighted Fourier sum bounds every lower response on the shifted lines, including the required derivatives. Inserting these bounds into the inner cylinder identity and summing the $O(\sqrt N+1)$ near frequencies gives the stated rate at the new degree. The comparison jets through $m+3$ were matched identically by the list. The derivatives of the other rows of $\mathcal F_m$ are finite differential expressions in these free variations and jets, with multiplication by fixed smooth strip functions. A product is bounded in the weighted Fourier sum by convolution, using $e^{\kappa|i+j|}\le e^{\kappa|i|}e^{\kappa|j|}$, and the multiplier sum uses two additional fixed derivatives. Including these fixed losses gives (SR.4).

## SR3. Genuine analytic scalar velocities

The high-mode velocity actually used in place of $\chi_c H_N(N\xi)e^{in\theta}$ on the collar and on the entire positive arm is
$$
  H_N(N\xi)
    \left(\frac{z+i\,\mathrm{sgn}(n)y}
                {b\sqrt{R_c^2+\xi^{2L_1}}}\right)^{|n|}.          \tag{SR.6}
$$
The coordinates on the right are those of the **reference**. $L_1$ is a sufficiently large fixed positive integer. The denominator is positive on the real positive surface, including the poles, since these lie at $\xi>0$. On the signed collar $R_c=R_0(\xi)$ and the angular factor is $e^{in\theta-N\sigma_1(\xi)}$, where
$$
           \sigma_1(\xi)=\tfrac12\log(1+\xi^{2L_1}/R_0(\xi)^2).
$$
Use the fixed join cutoff on the negative side outside the smaller collar. The profile is real after combining conjugate modes; take the same $H_N$ for the two signs by matching both lists. Real even data are thereby respected.

The change from the compact $H_N$ costs arbitrarily high fixed inverse powers in (SR.4) by choosing $L_1$ large. To see this, at any fixed finite derivative order $j$ the scalar difference on the collar uses derivatives of $e^{-N\sigma_1}-1$ through $j$. Each is bounded by $C_j(1+N)^{j+1}|\xi|^{2L_1-j}$ for $j<2L_1$, by the real exponential bound and the product rule. For derivatives in $\xi$ of $H_N(N\xi)$ one has
$$
                 C_{j,M} N^{B+j}(1+N|\xi|)^{-M}
$$
with any $M$ by (SR.1)–(SR.3). Thus the difference costs $C_j N^{B+3j+1-2L_1}$ or less, apart from angular factors and the fixed cutoff terms away from zero. The angular factor costs at most $(1+N)^j e^{\kappa|n|}$ in the strip norm. Increase $L_1$ after fixing the number of derivatives needed for the bounded finite extraction into (SR.4), with two surplus angular derivatives. On compact parts off the collar $|\xi|$ has a positive lower bound. The angular base in (SR.6) has modulus at most one, its real derivatives on the reference cost fixed polynomial powers of $N$ even at the axis, and the radial factor and all its fixed derivatives beat those powers. This includes the negative join and the region where the earlier cutoff is removed. The translated fields use only low real form bounds away from the translated collar. We have therefore retained (SR.4) with this genuine velocity. The jets through six stay exactly zero.

Each high-mode scalar is analytic in a complex signed disk about zero. On a sufficiently small disk $|\xi|<r_a$ in an analytic reference chart, its modulus, including the angular factor on $|\Im\theta|\le \kappa'$ there, is at most
$$
                     C N^B\exp\big[
           N(\kappa'+A_*r_a+C r_a^{2L_1})\big].                 \tag{SR.7}
$$
This is the elementary bound from (SR.1) and the analytic formula for $\sigma_1$. Thus the extra exponent may be taken strictly below any fixed positive amount, by choosing the disk small. This is a single disk for all frequencies. On every compact positive reference patch the scalar likewise has an analytic continuation with bound $C N^B e^{\eta N}$ for any prescribed $\eta>0$ after choosing a sufficiently small complex neighborhood. Use the strict real positivity of the denominator and continuity of the base, whose real modulus is at most one, and the small imaginary part of $\xi$ in (SR.1). Fixed angular or real chart derivatives of these velocities cost at most polynomial powers of $N$ times their elementary strip weights. Polynomial radial costs on the real parameter are independent of any analyticity of the current **varied** physical wall.

## SR4. Small smoothing error for the entire table

Write $\mathcal W_\kappa$ for the space with norm $\sum_n e^{\kappa|n|}|v_n|$, on each of the finitely many scalar labels. Given any fixed integer $r_*>0$ and tolerance $\eta_*>0$, the high modes and finitely many low modes can be implemented so that for their linear map $\mathcal P$ into actual scalar changes,
$$
     D\mathcal F_m\,\mathcal P=\mathcal A_\xi+\mathcal E,\qquad
     \|\mathcal E\|_{\mathcal W_\kappa\to A_\kappa^{r_*}}
                                 \le\eta_* .                     \tag{SR.8}
$$
This is first an identity on finite angular lists. The bounds and linear extension on narrower strips suffice for infinite lists.

In fact choose $D$ in $\delta=N^{-D}$ large enough for (ST.6) summed with weights $(1+|k|)^{r_*}$ to give $C N^{-2}e^{\kappa|n|}$ for a single mode, using a sufficiently high separation power. The exponent $b_*$ of (ST.6) is independent of that power. Choose (SR.4) and (SR.6) with $p_*\ge2$. Then every mode with $|n|\ge N_0$ meets the required bound on increasing the fixed threshold $N_0$. Constants may depend on the profile list, but that list was fixed before the threshold. For $|n|<N_0$ choose a sufficiently small fixed compact scale for (ST.6) at those finitely many inputs. Replace each such scalar by an analytic approximation with the same factor as (SR.6) and a polynomial in $\xi$ vanishing through order six. This approximation is available in every prescribed finite real norm. Indeed divide the compact target in the collar by $\xi^7$ and by $e^{-|n|\sigma_1(\xi)}$, extend by zero outside its support and approximate on a real interval covering the whole positive arm and the signed collar by polynomials with the requisite derivatives. Polynomial approximation with derivatives follows by approximating the highest derivative and integrating with the fixed initial values. Multiply back by $\xi^7$ and the angular factor, taking the factor one for $n=0$. The small support can be chosen so that sufficiently small positive $\xi$ on the reference occurs only in the seam chart. Use the same joins on the negative collar. The resulting approximation has the required scalar norm at the shifted angles too, with fixed finite constants. AS2 then gives the small response error, including retuning. These real approximations and constants can be chosen uniformly near a fixed smooth rotational reference in the necessary finite real norms, by first using the limiting reference and then continuity. This proves (SR.8).

The order of the constants is useful. At fixed $m,r_*$ the integer derivative orders in these arguments are finite. The power $D$, the required high comparison orders and the exponent $B$ can be chosen before the large fixed background bounds used in the estimates. Thereafter (SR.8) holds uniformly for backgrounds with those bounds on the relevant closed strips and with the common low inverse neighborhoods. The constants and low-mode thresholds can be chosen independently of small $\kappa$ under these hypotheses. In particular the amplitudes of a real angular direction are never estimated by dividing by a shrinking analytic radius in the meridian variable.
