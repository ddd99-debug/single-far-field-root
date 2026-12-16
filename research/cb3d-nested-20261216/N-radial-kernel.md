# N420. Explicit radial kernel price at slope 14/3 for angularly separated low ends

Continue in N353, NLS45-09 with physical positions $x=\psi(X),y=\psi(Y)$ and the single physical prescribed incidence. Write
\[
 r=1-|X|,\quad s=1-|Y|,\qquad r\le s\downarrow0,\qquad
                |X-Y|/s\longrightarrow\infty .                     \tag{1}
\]
For the estimate only, strict height ordering is unnecessary. Take the two N353 bent disk radii, with **fixed** small slope $k_b=10^{-3}$, increasing the shorter angular separation backwards, and start on the fixed remote anchor circle. Let their physical starts be $a,b$. On the first backward leg from $x$ put $\tau=\log((1-|Z|)/r)$ for the running disk point $Z$, and on the second use $s$ instead of $r$. For the actual full Riemann kernel of NAP36 on either single leg, denote its value by $\mathcal R(\tau)$. For $p=14/3$,
\[
       \limsup\int_0^{\tau_{\rm start}}
                    e^{-p\tau}|\partial_\tau\mathcal R|\,d\tau
                            \le 0.17 .                              \tag{2}
\]
Moreover the integrals with $p$ replaced by $4$ are bounded, so the endpoint prices times $e^{-p\tau_{\rm start}}$ vanish. If on one leg the terminal physical distance to the omitted continuum is $o(|x-y|)$, its left side in (2) tends to zero. The result is uniform along sequences satisfying (1) and uses the physical inverse map without a boundary regularity hypothesis.

## 1. Two elementary univalent estimates

We give the details because a continuation cost exponential with an unspecified constant in $\tau$ does not suffice. For a univalent meromorphic map $\psi$ of the unit disk let $Z=R e^{i\alpha}$ be the running point of a leg. Define
\[
 \chi(w)=e^{i\alpha}(R+w)/(1+Rw),\qquad
 G(w)=\frac{(1-R^2)e^{i\alpha}\psi'(Z)}
                     {\psi(\chi(w))-\psi(Z)}
          =w^{-1}+c_0+\sum_{j\ge1}c_j w^j .
\]
This reciprocal chart is univalent with a single simple pole at zero. Its coefficients satisfy $\sum j |c_j|^2\le1$, by taking the nonnegative enclosed area of $G(|w|=\rho)$, dividing by $\pi$ and sending $\rho$ to one. On $|w|\ge r_0$ in the unit disk,
\[
       |G(w)-c_0|\le 2/r_0,\qquad
       |G(w_1)-G(w_2)|\le 4/r_0.                                   \tag{3}
\]
Indeed after scaling $G(r_0 z)$ by $r_0$ and translating away its constant, any omitted finite value $c$ has $|c|\le2$. To see this invert after subtracting $c$; the resulting normalized univalent holomorphic function has second coefficient $c$. Its modulus is at most two by applying the same area calculation to the reciprocal of the odd univalent square root of the function at $z^2$. The square root is univalent since equality forces equal squares of the arguments and it is odd with only one zero. This also proves the bound for the boundary points in (3). For $|w|\le9/10$ the area inequality gives
\[
                  |G(w)-c_0-1/w|\le
                      \sqrt{-\log(1-|w|^2)}<1.30 .                 \tag{4}
\]

## 2. Logarithmic rates for the hypergeometric parameter

Consider the first leg and write $\xi=\psi(Z)$. Use the notation
\[
 A=(x-\xi)(y-b),\quad D=(x-y)(\xi-b),\quad
 \theta=A/D,\qquad 1-\theta=(x-b)(\xi-y)/D.
\]
The same estimates hold on the second by interchange. Apart from a fixed compact initial portion of the forward path, we have
\[
          \left|(\log(1-\theta))'\right|\le2.02,\qquad
               \Re(\log\theta)'\ge-2.3,                            \tag{5}
\]
where primes are in the backwards variable $\tau>0$. More precisely fix a sufficiently small outer collar for the running point and then take all sufficiently late members of (1). The pseudohyperbolic distance between $Z$ and the opposite start $b$ in disk coordinates can be made $>.999$ in this collar. The distance to the opposite terminal point tends uniformly to one by (1): with $u=1-R$, angular gap $\alpha_*$ of the original ends, the complementary square is $\le C u s/((u+s)^2+\alpha_*^2)$ or with $r$ in place of $s$, since the opposite bends do not reduce the angle except for a bounded overshoot near $\pi$. This bound tends to zero since $\alpha_*/s\to\infty$. In these expressions an angle means the shorter circular distance.

Write $w_j=\chi^{-1}(\phi(j))$ for any physical point on the legs in question and $c=(1\pm i k_b R)/(1+R)$ with the sign appropriate to the chosen bend. Direct differentiation gives
\[
    (\log(1-\theta))'=c(G(w_y)-G(w_b)),\qquad
    (\log\theta)'=c(G(w_x)-G(w_b)).
\]
Here $dZ/d\tau=-u e^{i\alpha}(1\pm i k_b R)$. Take the collar sufficiently small for $|c|\le.501$. The first bound follows from (3), and so does the second for $|w_x|\ge .9$. For smaller $|w_x|$ the outward direction gives $\Re(c/w_x)\ge0$. Indeed, in the local rotated frame write $X=e^{i\alpha}R_x e^{i\theta_0}$ with $|\theta_0|\le k_b(R_x-R)$; then
\[
                 1/w_x= (1-RR_x e^{i\theta_0})/
                                 (R_x e^{i\theta_0}-R).
\]
Both numerator and denominator have positive real parts and arguments bounded by $3k_b$ since $R_x-R\le1-RR_x$ and $R_x\le1$. Now use (4) and $|G(w_b)-c_0|\le2/.999$. This proves (5). On the remaining fixed compact part the log derivatives are bounded by fixed constants, using separation from the opposite start by the bends and from both endpoints by their approach to the continuum. The length in $\tau$ of this part is bounded independently of the sequence.

## 3. A scalar integral identity

Let $R_0(\tau)=F_0(\theta(\tau))$ be the continued zeroth hypergeometric factor of NAP36, and $\gamma=(\log(1-\theta))'$. Then
\[
        R_0'=\frac{\gamma}{4}
                  \left[-R_0+
                    \frac1{\theta(\tau)}
                         \int_0^\tau \theta(v)R_0'(v)\,dv\right].   \tag{6}
\]
In fact $\partial_\theta(\theta(1-\theta)\partial_\theta F_0)=F_0/4$. Integrate from the regular germ at zero and then integrate by parts. This proves (6) on the actual backward determination with any turns, and the expression at zero has the regular limit. By (5),
\[
 |R_0'(\tau)|\le .505
   \left(1+\int_0^\tau (1+e^{2.3(\tau-v)})|R_0'(v)|\,dv\right)
\]
up to the compact cut. Integrating with weight $e^{-q\tau}$ for $q=4$ or $14/3$, over this truncated interval, gives
\[
 \int e^{-q\tau}|R_0'|\,d\tau
 \le \frac{.505/q}{1-.505(1/q+1/(q-2.3))}.                         \tag{7}
\]
The denominators are positive; at $q=14/3$ the bound is less than $.161$. The same Volterra inequality gives $|R_0|+|R_0'|\le C e^{4\tau}$ pointwise there, with the integral at $4$ still bounded. At the compact cut the history term in (6) is bounded by $C e^{4\tau}$ as well by (5),(7). Propagating the first-order system or (6) over the bounded remaining interval preserves these bounds with a fixed factor. Hence its contribution at $p$ is $o(1)$. If $\operatorname{dist}(x,L)=o(|x-y|)$, on every fixed backward interval the physical path and its speed have displacement and size $O_\tau(\operatorname{dist}(x,L))$ by distortion. Then $\gamma=o(1)$ uniformly there. Apply (6) and the $4$ tail bound to obtain a zero limit.

## 4. Retaining all physical frequency terms

Put $\eta=|x-y|$. On the whole backward leg $|D|\asymp\eta$, $|D'|\le C\eta$ and $\eta(|\theta|+|\theta'|)\le C$ by bounded physical speed and clearance from $b$. On every fixed initial interval in $\tau$ the last upper bound improves to $o(1)$ since the low terminal physical speed and its finite-window displacement tend to zero. This follows from the same distortion comparison as above, and holds even for prime ends with no prescribed approach.

For each $j\ge1$ use the exact continued identity
\[
           A^j F_j(\theta)=
              D^j j\int_0^\tau(\theta(\tau)-\theta(v))^{j-1}
                                          R_0(v)\theta'(v)\,dv .
\]
This is NAP36 (4) on the actual single leg. Its absolute value and the absolute value of its derivative are bounded together by
\[
             C^j(1+j)^3\left(|R_0(\tau)|+
                                  \int_0^\tau |R_0(v)|\,dv\right).
\]
For $j=1$ include the derivative at the upper endpoint. The factors $\eta$ from $D,D'$ absorb each differentiated or undifferentiated $\theta$ factor. For each fixed $j$ these bounds on any fixed initial interval improve by $o(1)$ from the small displacement and speed. The expression in parentheses has bounded weighted integral at $4$ by (7) (use $|R_0|\le1+\int|R_0'|$) and grows at most as $C e^{4\tau}$. Summing with the actual factors $(h^2)^j/(j!)^2$ gives bounded integral at $4$ and vanishing contribution at $p>4$ by splitting into a compact interval and a tail. This proves (2) and the endpoint statements. It would not be valid to set $h=0$ in the physical equation merely because the low arguments can meet.

Only the separated angular regime (1) was used for the uniform first estimate of (5). If the two chart positions are within a bounded multiple of their larger depth, its proof no longer gives $2.02$.
