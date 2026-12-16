# NVC46-8. A true infinite opening with positive limiting lower log speed is impossible at a regular curved compact end

Keep the genuine NVC46-2 hypotheses, including the same-side joint return, cleared real ray, degree-two ordinary compact companion and actual pair. Suppose the compact companion converges to $b_*$ where the first and second derivatives of the limiting physical compact profile are linearly independent. Then the following cannot all hold:
\[
          \phi(s)=\log y(e^s)\to-\infty,\qquad
          \phi(s)-s\to+\infty,\qquad \liminf_{s\to-\infty}\phi'(s)>0.
\]
The lower bound here is on logarithmic, not physical, return speed. The assertion does not assume that the anchor has no slowly varying tail.

## 1. An arbitrarily wide physical cone cannot lose energy exponentially

Use the actual physical log coordinates $x=e^{\tau-\eta}$, $y=e^{\tau+\eta}$, $Z=\sqrt{y-x}\,U$ on the joint determination. The edge $\eta=H(\tau)$ tends to infinity, $H(\tau)<|\tau|$ eventually, and
\[
       H'=\frac{\phi'(s)-1}{\phi'(s)+1},\qquad |H'|\le\rho<1
\]
since $\phi'$ is bounded above by NVC46-7 and bounded below here. Take $Y_\infty,w,G$ from NVC46-6, $P=Z/Y_\infty$. In these coordinates there is no chart error:
\[
 P_{\tau\tau}-w^{-1}(wP_\eta)_\eta=-k^2e^{2\tau}P,\qquad
              P(\tau,0)=P(\tau,H(\tau))=0.
\]
All energy identities at the regular axis hold with the logarithmic normalization justified in NVC46-6. The energy $E=\tfrac12\int_0^H w(P_\tau^2+P_\eta^2)$ is summed over both quadratures. The bound $G(\eta)\le\eta+\log4$ gives
$\int_0^H wP^2\le C(1+H)^2 E$. Consequently
\[
       E'=-H' B+o(1) E,\qquad B=\tfrac12(1-H'^2)w(H)P_\eta(H)^2
\]
where an additive term bounded by $o(1)E$ is meant, including the signed full frequency work. In particular $B\ge0$.

Use also the momentum
\[
 M(\tau)=\int_0^{H(\tau)} w\chi P_\tau P_\eta\,d\eta,\qquad
         \chi=\chi_0(\eta/H(\tau)).
\]
Take $0\le\chi_0\le1$, zero up to $1/3$ and one above $2/3$. Then $|M|\le E$ and $M'=B+O(o(1)E)$. Indeed the bulk coefficients from integration by parts are $(\chi w'-\chi_\eta w)/2$ for $P_\eta^2$ and $-(\chi w'+\chi_\eta w)/2$ for $P_\tau^2$, with the additional mixed term $w\chi_\tau P_\tau P_\eta$. They are all $o(w)$ on their support since $H\to\infty$ and $w'/w\to0$. The frequency term uses the same bound on $P$ as above. The moving endpoint uses $P_\tau=-H'P_\eta$ and gives exactly $B$. Thus for any late $t_0<t_1$,
\[
 (1-\rho)E(t_1)\le (1+\rho)E(t_0)+
                            \int_{t_0}^{t_1}o(1)E(t)\,dt .
\]
The small coefficient is uniform on each entire late tail. Apply Gronwall on it with $t_1$ then fixed there. Nonvanishing follows from the genuine analytic pair as in NEN45-1. This proves
\[
                E(t)\ge c_\delta e^{\delta t}\quad(t\ll0)
                                \quad\text{for every }\delta>0.       \tag{1}
\]

In particular the physical anchor pair cannot have exponentially small unit-window oscillations at any positive rate. Otherwise interpolation and the Abel extraction give $|f_{\rm axis}(u)|+|u f_{\rm axis}'(u)|\le C u^{\beta-1/2}$ for some $0<\beta<1/2$, as in NVC46-5. For $\eta\ge1$ the segment formula N327 (2) then gives
$|Z|+|Z_\tau|+|Z_\eta|\le C y^\beta$. In fact $u=x+(y-x)t\ge c y t$ on this interval, and $\int_0^1 t^{\beta-1}(1-t)^{-1/2}dt<\infty$. Both differentiated arguments have derivative bounded by $u$ and the differentiated cosine factors remain bounded. For $\eta\le1$ use the regular estimate after dividing by $\sqrt\eta$ as in NVC46-6. At the edge $y=e^{\phi(s)}\le C e^{c\tau}$ for some $c>0$ since $\phi'\ge c$ and $s=\tau-H\le\tau$. The energy would be at most $C(1+|\tau|)e^{2\beta c\tau}$, contrary to (1).

## 2. All admissible centers see a strictly ordered entire pair

By convergence of the compact companion and NEN45-4 (1), the limiting profile is real along its real parameter germ: otherwise an imaginary coordinate with a finite-order zero forces exponential convergence, just excluded. Hence take the real graph (2) of NVC46-7 by the two independent derivatives. The first component $a$ cannot have exponentially decaying unit-window oscillations, since the graph is locally Lipschitz and the error is $O(e^s)$.

We record a property of every nonconstant normalized limit in NVC46-7. Its real functions $f,g$ obey $g=\mathcal S f,\ g^2=\mathcal S(f^2)$, have at most polynomial times $e^{\epsilon|t|}$ growth with derivatives and $\epsilon=1/100$. As in NVC46-3,
\[
             (g-f)g'>0,\qquad (g-f)f'>0                           \tag{2}
\]
on the whole real line. The integrations in (5) of NVC46-2 are legitimate because the kernel tails allow both growth exponents. The reflected inverse identity also holds at these exponents. For example first cut $f$ or $f^2$ off smoothly outside $[-R,R]$. The first transform and its first derivative converge locally by dominated subtraction at the pole and exponential tails; globally the same bounds of any slightly larger exponential type below $1/2$ hold uniformly by the input derivative bounds. Apply the reflected transform by the same domination and pass to the limit of the identity on test functions.

Neither $f$ nor $g$ can have a finite limit at either real end. To see this use the positive primitive $J_{f,f}$ of NVC46-3, still valid with the stated growth. Here are the integrability details. For $u<v=u+w$ let $P_w(u)$ be that primitive kernel. Uniformly outside the null set of exceptional lags, it is bounded by
\[
                   C e^{-c_1(|u|+|v|)}
\]
with, for instance, $c_1=1/5$. Indeed its positive-tail representation bounds it by $C e^{-v/2}$ for $v\ge0$ and by an absolute constant everywhere. Its negative-tail representation bounds it for $u\le-1$ by
\[
     C\int_{-\infty}^u e^t (1+L(t+w))dt\le C e^u ,
\]
since $L$ is integrable. Combining the bounds with their geometric mean proves the stated estimate. The original kernel $K_w(u)$ has finite integrated exponential moments for the present exponents by its explicit three terms in NVC46-3. Thus all the differentiations are justified, and $J_{f,f}$ is a positive constant by the square identity and (2).

The kernel is bounded below by a fixed positive constant whenever $U\le u\le v\le U+1$ for a fixed sufficiently large $U$, directly by the positive integral from $u$ to infinity. Hence increments $|f(t+1)-f(t)|$ are uniformly bounded by a constant times $\sqrt{J_{f,f}}$ on every unit interval, by choosing the translated window. If $f$ tended to a finite limit at one end, the integrals of $|f'|$ on every translated fixed unit interval there would tend to zero by monotonicity. Sum the kernel estimate over unit squares using the uniform increment bound and a summable exponential majorant. It follows that $J_{f,f}$ would tend to zero there, a contradiction. The same applies to $g$ by reflection. In particular a profile with an exponentially decreasing sequence of unit-window $L^p$ deviations along a whole half-line cannot occur: overlapping means would tend to a common constant there, which for a monotone function gives a finite pointwise limit.

## 3. No escape of the maximizing windows

Let $D$ be the oscillation of $a$ in NVC46-7. For every sufficiently negative base $s$ choose a maximizer $r(s)$ of $D(t)e^{-\epsilon|s-t|}$ over a fixed final half-line $t\le s_0$. It exists by continuity and boundedness, and every choice tends to $-\infty$ as $s\to-\infty$. Indeed $D(t)e^{-\epsilon t}$ is unbounded toward $-\infty$ by §1, so a fixed sufficiently negative competitor eventually beats every center in any prescribed compact interval. The triangle inequality gives (3) of NVC46-7 at every such maximizer with a common lower constant by comparison with one fixed center of positive oscillation.

In fact $|r(s)-s|$ stays bounded. Otherwise take a sequence with that separation tending to infinity in one direction and apply NVC46-7 at its maximizing centers. For every fixed $t$ in the half-line from the center toward the base, the maximality inequality now yields
\[
                       D(r(s)+t)/D(r(s))\le e^{-\epsilon|t|}.
\]
The locally analytic limit would have exponentially decreasing deviations on that half-line, just excluded.

It follows that $a'$ cannot vanish arbitrarily late. If it did, take those zeros as bases, choose the maximizing centers, and pass to a sequence where the bounded offset tends to a real number. Local holomorphic convergence of the normalized first input gives a zero of $f'$ at that number, contradicting (2). Thus the actual $a$ is eventually strictly monotone. But $\alpha(r_n)<r_n$ for every sufficiently late center. The difference $a(\alpha(r_n))-a(r_n)$ has the sign opposite to $a'(r_n)$, whereas its normalization tends to $g(0)-f(0)$, strictly of the same sign as $f'(0)$ by (2). The normalized derivatives converge to that nonzero derivative. This final contradiction proves the exclusion.

The kernel argument allows unbounded affine limiting functions, which do satisfy the transformed quadratic identities. The contradiction uses the ordering of the actual earlier position $\alpha(r_n)$ and the fact that the maximizing centers do not escape in relative time. No unconditional positive lower logarithmic speed, terminal compact regularity or global single-sheet reduction has been proved.
