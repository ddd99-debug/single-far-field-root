# NVC46-10. Infinite-aperture exclusion by a Hölder relative inverse, including zero log speed

Use NVC46-8, now **without** the lower logarithmic speed assumption. It suffices that on the negative real tail there is a selection $\alpha(s)$ of preimages under $\phi$ for which
\[
          d(s)=\exp(\alpha(s)-s),\qquad \phi(\alpha(s))=s,
\]
is uniformly Hölder of some positive exponent $\theta\le1$ on unit intervals. In particular a positive lower bound on the *physical* slope $dy/dx$ suffices, since $d'= (dy/dx)^{-1}-d$ there. The assertion includes some vanishing physical slopes. It does not require a complex inverse strip. The hypothesis is not automatic for arbitrary folds.

## 1. Normalized real pullbacks have a controlled negative Fourier part

By NVC46-9 there is no exponential loss of both anchors. The graph representation and its first scalar oscillation in NVC46-8 §2 therefore apply without change. Choose normalizations (3) of NVC46-7 with $\epsilon=1/100$ and $p$ arbitrarily large depending on $\theta$, say $p>10^5/\theta$. Use $P_1,P_2,\alpha_n$ as in that note. On each fixed compact window put
\[
          f_n=P_1,\quad g_n=P_1\circ\alpha_n,\quad
          z_n=f_n-i g_n,\quad w_n=f_n^2-i g_n^2 .
\]
We prove the following local estimates: $z_n,w_n$ have uniform $L^p,L^{p/2}$ bounds, and after smooth localization on a fixed large circle their negative Fourier projections are uniformly $C^\gamma$ for some $\gamma>2/p$. All statements are for real boundary data and the ordinary periodic Fourier projections. Constants may depend on the fixed window.

Equation (6) of NVC46-7 retains the same real meaning. With $Hf(s)=\operatorname{pv}\int f(r)/[\pi(s-r)]dr$, it gives
\[
          P_j\circ\alpha_n+H P_j = E_{j,n}
\]
where $H$ is localized to a larger interval. We first show $E_{j,n}$ uniformly $C^{\theta/4}$. To verify the kernel part use the displacement $v=z-t$, with $t$ the late variable in (6), and put $\delta=d(r_n+t)$. The integrand kernel is zero below $v=\log\delta$ and elsewhere
\[
      \frac{e^v}{1-\delta}\,
           K'\!\left(\frac{e^v-\delta}{1-\delta}\right).
\]
For $\delta\le1/4$ subtract the common local pole $-1/(\pi v)$. Near zero the remaining log kernel has size $O(1+|\log|v||)$, translation derivative $O(1/|v|)$ and parameter derivative of order at most logarithmic. The $L^{q'}$ translation difference on a fixed interval is $O(|t-t'|^{1/2})$ for $q=p/j$, by separating distances $\le 2|t-t'|$ and the complement. Away from zero both fixed derivatives are $O(e^v)$ on the negative tail before the lower cutoff and $O(e^{-v/2})$ on the positive tail. These estimates follow from the expansion of NEN45-3 §1 and the two converging end series. At the variable lower cutoff the only unsmoothed change is a truncated integral over a short interval in $e^v$ of length $O(|t-t'|^\theta)$, comparing at common $z$. Its loss against (5) of NVC46-7 is $O(|t-t'|^{\theta/2})$: in the variable $b=e^{z}$, on the bounded lower range the input has uniformly bounded $L^2(db)$ since the log-window norms grow at most polynomial times $e^{.02|z|}$. These facts and (5) give the asserted kernel regularity.

Here are the analogous bounds for the true residual in (6), needed since inverse differentiation is not available. The bounded error $b(u)$ in the unweighted axis Abel extraction of NVC46-2 §1 contributes a constant multiple of
\[
                  \sqrt{Y-X}\int_X^Y
                      \frac{b(u)}{\sqrt{(u-X)(Y-u)}}\,du ,
 \qquad Y=e^{r_n+t},\quad X=\delta Y.
\]
After scaling by $e^{r_n}$ the interval length is bounded above and below on each fixed window. The arcsine densities vary in $L^1$ by $O(\sqrt{|\Delta X|+|\Delta Y|})$ in the scaled endpoints, by separating strips of twice the displacement at the endpoints and differentiating in the interior. Thus the contribution before normalization is bounded in $C^{\theta/2}$ by $C e^{r_n/2}$. The cosine correction has before normalization the bound $C e^{2r_n}$ in the same norm. Indeed factor out $C e^{2r_n}$ as in NVC46-2 §1 and use a scaled integrand bounded by $C u^{-1/2}\sqrt{(u-X)_+(Y-u)_+}$ in scaled variables on a fixed bounded interval, times a bounded smooth factor. Its square roots vary uniformly by the square root of the endpoint displacement, and the actual unweighted axis field is held at the same integration variable. The remaining prefactors have the same or better bounds. Division by $h_n^j$ is harmless by (3) of NVC46-7. This proves the stated regularity of $E_{j,n}$.

The input estimates (5) of that note and the $L^q$ Hilbert transform give the stated norm control at both ends. Localizing by a smooth cutoff introduces a smooth commutator kernel. On negative frequencies $H=i$, so $P_j-iP_j\circ\alpha_n$ has uniformly Hölder negative part. This applies directly to $z_n$. To use $w_n$, first observe that $f_n$ is bounded in $C^{\theta/4}$ by $C h_n^{-1}$ from the original strip; $g_n$ has the same crude bound by the previous equation, the Hilbert estimate in Hölder classes, and a buffered localization. Interpolate with the uniform $L^p$ bound. For clarity a function with $C^\sigma$ bound $C/h$ and $L^p$ bound $C$ has sup at most $C'h^{-1/(1+p\sigma)}$ on smaller windows, by integrating on a short interval where its value is at least half a maximum. Apply this with $\sigma=\theta/4$. The second normalized input at either argument differs from the square of the first by a Taylor remainder bounded in sup by $C h_n(1+|P_1|)^3$, plus a term tending to zero in $C^\sigma$. For the latter term the true compact profile error is $O(e^s)$ including a log derivative. It is therefore Lipschitz as a function of the physical coordinate down to zero, before normalization, and the Hölder estimate on the scaled endpoints applies. The Taylor remainder tends to zero also in $C^{\sigma/4}$: its $C^\sigma$ seminorm is at most $C h_n(1+\sup |P_1|)^2/h_n$, and interpolate with its sup bound. We may thus take $\gamma=\theta/16$ for the two negative projections. No smallness of a derivative of the return map divided by its value was used.

## 2. A real square gives uniform compactness

With the Fourier convention above, the exact algebraic identity is
\[
              (1-i)w_n-\frac{i}{2}(1-i)^2 z_n^2
                                     =-i(f_n-g_n)^2 .                \tag{1}
\]
The negative part of $z_n^2$ is uniformly $C^{\gamma-1/p}$ on smaller windows. Indeed localize $z_n$ first, split into its two Fourier parts and use the ordinary Hilbert bound on $C^\gamma$. The only mixed product needed is $A B$ with $A\in C^\gamma$ and $B$ analytic in $L^p$. Its negative part is the commutator of the negative projection with $A$ applied to $B$. Apart from a smooth or finite-rank piece the kernel is proportional to $(A(x)-A(y))\cot((x-y)/2)$. For $|x-x'|=\delta$, on the union of the two $2\delta$ neighborhoods use Hölder's inequality and the bound by $C|x-y|^{\gamma-1}$, giving $C\delta^{\gamma-1/p}$. Off them the difference is bounded by $C(\delta^\gamma/|x-y|+\delta |x-y|^{\gamma-2})$, giving the same estimate. Further smooth cutoffs preserve the bound by the smooth kernel estimate. This proves the claim.

The right side of (1) is purely imaginary. After cutoff it is therefore bounded in the same Hölder norm by its negative part and mean. Hence $u_n=f_n-g_n$ is uniformly $C^{(\gamma-1/p)/2}$ since it is real continuous: for equal signs use the square-root inequality, for opposite signs split at a zero. Recover $f_n,g_n$ in that same class using the controlled negative projection of $z_n$ and the Hilbert transform applied to the real part of $(1-i)z_n$, which is $u_n$. The remaining imaginary part is $-(f_n+g_n)$. This gives local uniform compactness, with no loss at the unit normalization.

Pass to limits on all compact intervals. The pair $f,g$ satisfies $g=\mathcal S f,\ g^2=\mathcal S(f^2)$ by (6) of NVC46-7, using the Hölder bounds to subtract at the pole and (5) for both tails. The nonzero normalization is preserved. In particular the two equations are exact at the limit, with $S$ the *unshifted* kernel. The functions have local bounds of a positive Hölder order growing at most as $C(1+|t|)^C e^{\epsilon |t|}$. For a precise way to see the envelope, use the just-proved uniform compactness argument at the limiting equations on each translated window after dividing $f,g$ by $(1+|j|)e^{\epsilon|j|}$ at integer center $j$. The incoming $L^p$ bounds and outgoing $L^p$ bounds after that division are uniform by (5) and the exact kernel. The localized pole remainders are uniformly Hölder of any fixed order below $1-2/p$ and the two algebraic errors are zero. Thus all constants in the compactness argument are now uniform, including the Hilbert recovery using local means.

## 3. Regularity and strict ordering of the limiting traces

We detail why the limiting real orientation argument does not require a pre-existing differentiable limit. The lower inverse in the limit is the reflected convolution: reversing time and applying $\mathcal S$ interchanges $g$ and $f$, and also their squares. This follows by approximation in local Hölder spaces with the common small exponential envelope, using cutoffs and smoothing, then applying the two consecutive pole-subtracted integrals. Each acts continuously in positive Hölder order locally with the envelope by localization. Equivalently their smooth multipliers multiply to one on compactly supported smooth data, giving the same conclusion.

For the exact limiting functions, the negative projections of $z=f-i g$ and $w=f^2-i g^2$ after smooth cutoff are $C^{1,\beta}$ for some $\beta>0$. Indeed after removal of the Hilbert pole the logarithmic remainder has derivative given by a smooth multiple of the Hilbert kernel plus locally integrable logarithmic terms and smooth tails; it gains one derivative on $C^\beta$ inputs. This follows also by differentiating its local expansion from NEN45-3 §1. In (1) the negative part of $z^2$ is now locally $C^{1,\beta'}$ for any sufficiently small $\beta'>0$. To verify the mixed product assertion use the same commutator with $B$ locally bounded and $A\in C^{1,\beta}$. In real local coordinates its singular kernel after differentiating in $x$ is proportional to
\[
           \frac{A'(x)(x-y)-A(x)+A(y)}{(x-y)^2}.
\]
The numerator has order $1+\beta$, so this derivative is integrable. At displacement $\delta$ the near contribution is $O(\delta^\beta)$, and the far bound follows by differencing the Taylor remainders, with integrated cost $O(\delta^\beta(1+|\log\delta|))$. Thus $0<\beta'<\beta$ suffices. The same localization arguments apply. We conclude $u^2=(f-g)^2$ is locally $C^{1,\beta'}$.

For a nonnegative $C^{1,\beta'}$ function $V$ on an interval one has $|V'|\le C V^{\beta'/(1+\beta')}$ on smaller intervals, by testing the Taylor bound in the direction opposite its derivative. This yields the local Lipschitz bound on $V^{1/(1+\beta')}$, using regularization by $V+\delta$ and passage to zero. Consequently a continuous signed square root is locally $C^{(1+\beta')/2}$, again splitting at zeros. Hilbert recovery gives both $f$ and $g$ of order strictly greater than $1/2$. Wherever $f-g\ne0$, ordinary square-root differentiation and local Hilbert recovery give $C^{1,\beta'}$ after a harmless smaller choice of exponent.

There is no point $s$ where $f(s)=g(s)$. At such a point put $V(t)=(f(t)-f(s))^2$. Both $V$ and $\mathcal SV=(g-g(s))^2$ are $O(|t-s|^{1+\beta'})$ there. But differentiation at $s$ gives
\[
               (\mathcal SV)'(s)=\int_0^\infty
                          (tK'(t))' V(s+\log t)\,dt>0 .             \tag{2}
\]
For a direct derivative check write the convolution in the integration variable $s+\log t$. In a displacement of size $\delta$, outside distance $2|\delta|$ the difference quotient is dominated by the derivative kernel of order two times $V$, integrable by the displayed vanishing and the exponential tails. On the near interval subtract the value at each pole. The Hölder estimate for $f$ gives a variation of $V$ bounded by $C|\delta|^\lambda |t-t'|^\lambda$ there in log coordinates, $\lambda=(1+\beta')/2>1/2$. Thus that part after division is $O(|\delta|^{2\lambda-1}(1+|\log\delta|))$. This proves (2), contrary to the zero derivative. The kernel positivity is exactly NVC46-1.

The regular first derivatives and the direct and reflected identities now give $(g-f)g'>0$ and $(g-f)f'>0$ everywhere. Derivatives need not initially have the global growth estimates of NVC46-7. The primitive argument NVC46-8 §2 still applies: by monotonicity, the positive or negative derivative masses on unit intervals are bounded by the corresponding value increments, at most a polynomial times $e^{\epsilon |t|}$. The exponential bound for the primitive kernel gives local absolute convergence. For its derivative identity one can truncate the functions smoothly to constants outside $[-N,N]$ with the same increment bounds, apply the identity there, and pass to the limit using this exponential domination on the primitive and the two original value convolutions. Thus $J_{f,f}$ is a positive constant and a finite terminal limit at either end is again impossible.

## 4. Returning to the actual earlier point

Apply the maximizing-window argument NVC46-8 §3. It uses only the relative compactness and the impossibility of a finite limiting end, so the offsets from the maximizing centers stay bounded. To transfer strict orientation to the real input without differentiating convergence, there cannot be arbitrarily late pairs $a(s)=a(s+b)$ for $1\le b\le2$. Such pairs at the bases, after selection of maximizing windows and a convergent subsequence of offsets and $b$, contradict strict monotonicity of their nonconstant local uniform limit. By continuity the increments of the real trace on all these lengths on a final interval have one strict sign. Subdividing shows that the same holds for every length at least one contained in that interval. But the length $r_n-\alpha(r_n)$ tends to infinity, and the earlier minus later value must have the opposite sign to the unit forward increment. On normalization these differences tend to $g(0)-f(0)$ and $f(1)-f(0)$, which have the same strict sign. This contradiction proves the statement.

A real analytic map on a half-line can have folds or an inverse with no uniform Hölder bound for $d$. No positive lower bound on the derivatives at such returns follows merely from the holomorphy of the two-root chart. The full N remains open.
